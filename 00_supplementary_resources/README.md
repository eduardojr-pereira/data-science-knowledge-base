<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Supplementary Resources

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

*Essential tools for reproducible data science workflows, covering Python environments, JupyterLab and scientific documentation with Markdown.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Python Environment and JupyterLab](./01_ambiente_python_e_jupyterlab.ipynb) | [PDF](./reference_materials/ambientes_python_e_jupyterlab.pdf) |
| [02 - Markdown and Scientific Documentation](./02_markdown_e_documentacao_cientifica.ipynb) | [PDF](./reference_materials/markdown_e_documentacao.pdf) |

> [!TIP]
> **Suggested study sequence**
>
> 1. Set up Python and JupyterLab, then check the interpreter and kernel.
> 2. Work through the notebooks in order, using the technical guides as references.
> 3. Document a notebook with Markdown, recording the environment and reproduction steps.

#### Datasets and Outputs

All examples use synthetic data created for learning. No external datasets are needed.

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Pro Git (2nd ed.) | Scott Chacon & Ben Straub | 2014 | [Online](https://git-scm.com/book/en/v2.html) |
| The Turing Way: A Handbook for Reproducible, Ethical and Collaborative Research | The Turing Way Community | — | [Online](https://book.the-turing-way.org/) |

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Introduction to Scientific Programming with Python | Joakim Sundnes | 2020 | [PDF](./open_library/sundnes_2020_introduction_to_scientific_programming_with_python.pdf) · [Source](https://link.springer.com/book/10.1007/978-3-030-50356-7) |

<a id="rights"></a>

**Attribution.** Joakim Sundnes, *Introduction to Scientific Programming with Python* (Springer, 2020), [DOI](https://doi.org/10.1007/978-3-030-50356-7), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The official PDF is shared unchanged, with its original notices intact. The book retains its own license, which does not establish permission to reuse separately credited third-party material.

- [Markdown Guide](https://www.markdownguide.org/) — community reference for Markdown syntax.

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Scientific Documentation | [Markdown](https://github.github.com/gfm/) |
| Data Analysis | [NumPy](https://numpy.org/doc/stable/) |

Study-area dependencies are listed in [`requirements.txt`](./requirements.txt), which includes the common root environment. Reference versions are centralized in [`constraints.txt`](../constraints.txt).

---

<a id="installation"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../CONTRIBUTING.md#setup), using this study area's directory. If you are at the root of a copy that already contains this area, enter it with the command below. Then follow the area-specific installation and kernel instructions.

```bash
cd 00_supplementary_resources
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Reference versions are pinned in `../constraints.txt`; the historical environment below does not define the current installation.

#### 2. Start JupyterLab and verify the kernel

Start JupyterLab from this study area directory to keep relative paths consistent.

```bash
python -m jupyterlab
```

Select the kernel for your active environment and check `sys.executable` in notebook 01. Register a named kernel with `ipykernel` only if needed.

---

<a id="validation"></a>

### Testing and Validation

<a id="validation-results"></a>
<a id="recorded-notebook-execution"></a>

See this study area's [validation results, recorded environments and limitations](../VALIDATION.md#area-00). Technical details and reproduction procedures remain below.

<details>
<summary><strong>Recorded Environment</strong></summary>

Python 3.14.4 · JupyterLab 4.6.7 · ipykernel 7.4.0 · NumPy 2.5.5 · pandas 3.1.2.

These versions document the recorded environment; they are not exact installation requirements or a complete dependency list.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active Python environment:

```bash
python -m pip check
```

In JupyterLab, select the correct kernel and choose **Restart Kernel → Run All Cells**. Inspect the interpreter, kernel, package checks and Markdown rendering as appropriate to the notebook.

</details>

---

<a id="license"></a>

### Licensing

The original source code is licensed under the [MIT License](../LICENSE.md#mit), and the original educational content under [CC BY-NC 4.0](../LICENSE.md#cc-by-nc-4-0).

Third-party materials remain subject to their respective licensing terms. See the [License](../LICENSE.md#english) for details.

---

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](../CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](../SECURITY.md#english).
