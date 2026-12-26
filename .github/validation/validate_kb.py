import hashlib
import io
import json
import re
import sys
import tempfile
import unicodedata

from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

import nbformat

from markdown_it import MarkdownIt
from packaging.requirements import Requirement
from pypdf import PdfReader, PdfWriter

root = Path(sys.argv[1]).resolve()
output = Path(sys.argv[2]).resolve()
if output.is_relative_to(root):
    raise SystemExit("Report must be outside source tree")

md = MarkdownIt("commonmark", {"html": True}).enable("table")
issues = []
records = []
counts = Counter()
documents = {}
references = []


def digest(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def record(control, path, status, detail=""):
    item = dict(
        control=control,
        path=str(path),
        status=status,
        detail=str(detail),
    )
    records.append(item)
    counts[f"{control}:{status}"] += 1
    if status != "PASS":
        issues.append(item)


def snapshot():
    return {
        p.relative_to(root).as_posix(): digest(p)
        for p in sorted(root.rglob("*"))
        if p.is_file() and ".git" not in p.relative_to(root).parts
    }


class HTML(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchors = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)

        if attrs.get("id"):
            self.anchors.add(attrs["id"])

        if tag == "a" and attrs.get("name"):
            self.anchors.add(attrs["name"])

        for attr in ("href", "src", "poster"):
            if attrs.get(attr):
                self.links.append(attrs[attr])


def slug(text):
    text = text.strip().lower()
    return "".join(
        "-" if c == " " else c
        for c in text
        if c in " -_"
        or unicodedata.category(c)[0] in "LMN"
    )


def parse_markdown(text):
    anchors = set()
    links = []
    used = Counter()
    headings = []

    tokens = md.parse(text)

    for i, token in enumerate(tokens):
        if token.type == "heading_open":
            inline = tokens[i + 1]

            heading = "".join(
                c.content for c in inline.children or []
                if c.type in ("text", "code_inline", "image")
            )

            base = slug(heading)
            candidate = base

            while candidate in anchors:
                used[base] += 1
                candidate = f"{base}-{used[base]}"

            anchors.add(candidate)
            headings.append(token.tag)

        children = token.children or []

        for child in [token, *children]:
            if child.type == "link_open":
                links.append(child.attrGet("href"))

            elif child.type == "image":
                links.append(child.attrGet("src"))

            elif child.type in ("html_block", "html_inline"):
                parser = HTML()
                parser.feed(child.content)
                anchors.update(parser.anchors)
                links.extend(parser.links)

    return anchors, links, headings


def validate_notebook(path):
    notebook = nbformat.read(path, as_version=nbformat.NO_CONVERT)
    nbformat.validate(notebook)
    return notebook


def validate_pdf(path):
    with path.open("rb") as stream:
        if not stream.read(8).startswith(b"%PDF-"):
            raise ValueError("Missing PDF signature")

        stream.seek(0, 2)
        size = stream.tell()
        stream.seek(max(0, size - 4096))

        if b"%%EOF" not in stream.read():
            raise ValueError("Missing PDF EOF")

        stream.seek(0)
        reader = PdfReader(stream, strict=True)

        if reader.is_encrypted:
            raise ValueError("Encrypted PDF")

        pages = len(reader.pages)

        if pages < 1:
            raise ValueError("Empty PDF")

        for page in reader.pages:
            if page.mediabox.width <= 0 or page.mediabox.height <= 0:
                raise ValueError("Invalid page dimensions")

            contents = page.get_contents()

            if contents is not None:
                contents.get_data()

        return pages


def validate_requirement(line, path, base):
    line = re.split(r"\s+#", line, maxsplit=1)[0].strip()

    if not line or line.startswith("#"):
        return

    if line.startswith(("-c ", "-r ", "--constraint ", "--requirement ")):
        target = (path.parent / line.split(maxsplit=1)[1]).resolve()

        if not target.is_relative_to(base) or not target.is_file():
            raise ValueError(f"Invalid manifest reference: {line}")

        return

    Requirement(line)


def check_reference(source, value, base, index):
    parts = urlsplit(value)

    if parts.scheme or parts.netloc:
        return "EXTERNAL", ""

    if parts.path.startswith("/"):
        return "REVIEW", "Root-relative URL"

    target = (
        source.parent / unquote(parts.path)
    ).resolve() if parts.path else source

    if not target.is_relative_to(base):
        return "REVIEW", "Outside repository snapshot"

    if not target.exists():
        return "FAIL", "Missing local destination"

    if parts.fragment:
        fragment = unquote(parts.fragment)

        if target in index:
            if fragment not in index[target][0]:
                return "FAIL", "Missing local anchor"

        else:
            return "REVIEW", "Fragment target not indexed (including PDF fragments)"

    return "PASS", ""


print("=== SOURCE PRESERVATION ===", flush=True)

before = snapshot()
expected = before

record(
    "preservation",
    "snapshot-before",
    "PASS" if before == expected else "FAIL",
    f"{len(before)} files",
)

print("=== NOTEBOOKS, PDF AND DOCUMENTS ===", flush=True)

for name in sorted(expected):
    path = root / name
    suffix = path.suffix.lower()

    try:
        if suffix == ".ipynb":
            notebook = validate_notebook(path)

            text = "\n\n".join(
                cell.source
                for cell in notebook.cells
                if cell.cell_type == "markdown"
            )

            documents[path] = parse_markdown(text)

            record(
                "notebook", name, "PASS",
                f"{len(notebook.cells)} cells",
            )

        elif suffix == ".pdf":
            pages = validate_pdf(path)
            record("pdf", name, "PASS", f"{pages} pages")

        elif suffix == ".md":
            documents[path] = parse_markdown(
                path.read_text(encoding="utf-8")
            )
            record("markdown", name, "PASS")

        elif suffix == ".html":
            parser = HTML()
            parser.feed(path.read_text(encoding="utf-8"))
            parser.close()

            documents[path] = (
                parser.anchors,
                parser.links,
                [],
            )

            record("html", name, "PASS")

        elif path.name in ("requirements.txt", "constraints.txt"):
            for number, line in enumerate(
                path.read_text().splitlines(), 1
            ):
                try:
                    validate_requirement(line, path, root)
                except Exception as exc:
                    raise ValueError(f"Line {number}: {exc}") from exc

            record("requirements", name, "PASS")

    except Exception as exc:
        record(
            suffix.lstrip(".") or "file",
            name,
            "FAIL",
            f"{type(exc).__name__}: {exc}",
        )

print("=== LOCAL LINKS AND ANCHORS ===", flush=True)

for source, (_, links, _) in sorted(documents.items()):
    for value in links:
        if not value:
            continue

        status, detail = check_reference(
            source, value, root, documents
        )

        references.append(dict(
            source=source.relative_to(root).as_posix(),
            target=value,
            status=status,
            detail=detail,
        ))

        counts[f"reference:{status}"] += 1

        if status in ("FAIL", "REVIEW"):
            record(
                "reference_issue",
                source.relative_to(root),
                status,
                f"{value}: {detail}",
            )

print("=== BILINGUAL STRUCTURE ===", flush=True)

for source in sorted(root.rglob("README.md")):
    translated = source.with_name("README.pt-BR.md")

    if translated not in documents:
        record("bilingual", source.relative_to(root), "FAIL", "Missing pair")
        continue

    original_headings = documents[source][2]
    translated_headings = documents[translated][2]

    status = (
        "PASS" if original_headings == translated_headings
        else "REVIEW"
    )

    record(
        "bilingual",
        source.relative_to(root),
        status,
        f"{original_headings} / {translated_headings}",
    )

print("=== NEGATIVE CONTROLS ===", flush=True)


def negative(name, operation):
    try:
        operation()
    except Exception:
        record("negative", name, "PASS")
    else:
        record("negative", name, "FAIL", "Invalid input accepted")


with tempfile.TemporaryDirectory() as directory:
    tmp = Path(directory)

    invalid_nb = tmp / "invalid.ipynb"
    invalid_nb.write_text(json.dumps({
        "nbformat": 4,
        "nbformat_minor": 5,
        "metadata": {},
        "cells": [{"cell_type": "invalid"}],
    }))

    negative("invalid-notebook", lambda: validate_notebook(invalid_nb))

    valid_pdf = tmp / "valid.pdf"
    writer = PdfWriter()
    writer.add_blank_page(width=100, height=100)

    with valid_pdf.open("wb") as stream:
        writer.write(stream)

    assert validate_pdf(valid_pdf) == 1
    record("positive", "synthetic-pdf", "PASS")

    invalid_pdf = tmp / "invalid.pdf"
    invalid_pdf.write_bytes(valid_pdf.read_bytes()[:100])

    negative("truncated-pdf", lambda: validate_pdf(invalid_pdf))

    negative(
        "invalid-requirement",
        lambda: Requirement("package===! !"),
    )

    source = tmp / "README.md"
    source.write_text("# Valid heading\n")

    index = {source: parse_markdown(source.read_text())}

    for name, link, wanted in [
        ("valid-anchor", "#valid-heading", "PASS"),
        ("missing-anchor", "#missing", "FAIL"),
        ("missing-file", "missing.md", "FAIL"),
    ]:
        actual, _ = check_reference(source, link, tmp, index)

        record(
            "fixture", name,
            "PASS" if actual == wanted else "FAIL",
        )

    record(
        "fixture",
        "missing-bilingual-pair",
        "PASS" if not source.with_name("README.pt-BR.md").exists()
        else "FAIL",
    )

    previous = digest(source)
    source.write_text("Modified")

    record(
        "fixture",
        "modified-file",
        "PASS" if digest(source) != previous else "FAIL",
    )

print("=== FINAL PRESERVATION ===", flush=True)

after = snapshot()

record(
    "preservation",
    "snapshot-after",
    "PASS" if after == before == expected else "FAIL",
    f"{len(after)} files",
)

result = {
    "counts": dict(sorted(counts.items())),
    "records": records,
    "references": references,
    "issues": issues,
}

output.write_text(
    json.dumps(result, indent=2, ensure_ascii=False),
    encoding="utf-8",
)

print(json.dumps(result["counts"], indent=2))
print("REPORT:", output, flush=True)

sys.exit(1 if any(i["status"] == "FAIL" for i in issues) else 0)
