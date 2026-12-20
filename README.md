<a id="readme-top"></a>

<p align="center"><a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Data Science Knowledge Base

*Structured learning in data science, from foundational methods to specialized applications.*

</div>

<div align="center">

[Overview](#overview) · [Study Areas](#study-areas) · [Directory Structure](#directory-structure)<br>
[License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

This repository brings together structured study materials for developing practical and analytical skills in data science, from Python programming, data preparation and statistical reasoning to databases, machine learning and specialized applications. Each study area combines Jupyter notebooks with complementary technical references, supporting independent learning, reproducible analysis and portfolio development.

| Study Areas | Notebooks | Technical Guides |
| :---: | :---: | :---: |
| 11 | 139 | 140 |

The collection includes 140 technical guides, a Student’s t table and one supplementary book (142 PDFs in total). All 11 areas have bilingual READMEs.

> [!NOTE]
> Notebooks and most study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>
<a id="setup"></a>
<a id="validation"></a>
<a id="usage"></a>
<a id="study-areas"></a>

### Study Areas

See the [local execution instructions](#local-execution) and [recorded validation limitations](#validation-limits).

The collection is organized into 11 study areas, each with a dedicated bilingual README that introduces its topics and provides access to notebooks, technical guides and supporting resources.

> [!TIP]
> **Recommended Learning Path**
>
> Start with supplementary resources and Python foundations, then explore data analysis, statistics and databases before progressing to machine learning and specialized areas. Open each area's README and follow its notebook sequence and technical guides. Consult the area-specific dependencies, installation instructions, exercises and validation notes.

<a id="references"></a>
<a id="related-repositories"></a>
<a id="open-library"></a>

A curated selection of core and further reading to deepen the study materials. Explore the references by study area. External links point to the referenced resources; hosted third-party materials remain subject to their source-specific terms; see the documented provenance and unresolved rights conditions where applicable.

| # | Area | Focus | Notebooks | Open Library |
|:---:|---|---|:---:|:---:|
| 00 | [Supplementary Resources](./00_supplementary_resources/README.md) | Development environments, documentation, widgets and Polars. | 4 | [Reading](./00_supplementary_resources/README.md#open-library) |
| 01 | [Python Programming](./01_python_programming/README.md) | Python foundations, collections, NumPy, pandas and OOP. | 6 | [Reading](./01_python_programming/README.md#open-library) |
| 02 | [Data Analysis & Visualization](./02_data_analysis_visualization/README.md) | Exploratory analysis, ETL, time series and visualization. | 7 | [Reading](./02_data_analysis_visualization/README.md#open-library) |
| 03 | [Statistics](./03_statistics/README.md) | Probability, inference, hypothesis testing and statistical models. | 10 | [Reading](./03_statistics/README.md#open-library) |
| 04 | [Relational & NoSQL Databases](./04_relational_nosql_databases/README.md) | SQL, data modeling and optional database laboratories. | 10 | [Reading](./04_relational_nosql_databases/README.md#open-library) |
| 05 | [Machine Learning](./05_machine_learning/README.md) | Classical machine learning, evaluation and interpretability. | 17 | [Reading](./05_machine_learning/README.md#open-library) |
| 06 | [Natural Language Processing](./06_natural_language_processing/README.md) | Text processing, classification, retrieval and NLP concepts. | 17 | [Reading](./06_natural_language_processing/README.md#open-library) |
| 07 | [Deep Learning](./07_deep_learning/README.md) | Neural networks, training, regularization and attention architectures. | 20 | [Reading](./07_deep_learning/README.md#open-library) |
| 08 | [Image Analysis & Classification](./08_image_analysis_classification/README.md) | Image processing, feature extraction, detection and classification. | 16 | [Reading](./08_image_analysis_classification/README.md#open-library) |
| 09 | [Recommender Systems](./09_recommender_systems/README.md) | Collaborative filtering, recommendation ranking and evaluation. | 16 | [Reading](./09_recommender_systems/README.md#open-library) |
| 10 | [Big Data & Distributed Processing](./10_big_data_distributed_processing/README.md) | MapReduce, Hadoop, Spark and data-engineering workflows. | 16 | [Reading](./10_big_data_distributed_processing/README.md#open-library) |

<a id="validation-limits"></a>

> [!CAUTION]
> Recorded execution histories and data availability vary by area. Publication does not guarantee that every notebook can be rerun from a public clone. The materials support learning and portfolio demonstration; production use requires independent validation.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="directory-structure"></a>

### Directory Structure

Each area contains its own bilingual documentation, notebooks and complementary PDF resources, with datasets, outputs and dependencies where applicable.

To download all 11 areas, clone the full repository:

```bash
git clone https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
```

For progressive downloads, follow the Sparse Checkout instructions in the [README of your chosen area](#study-areas) instead. If you already use Sparse Checkout and want all areas, run `git sparse-checkout disable` from the repository root; there is no need to clone again.

<a id="local-execution"></a>

**Local execution:** follow the README of your chosen area, create an isolated virtual environment, install the declared dependencies and select that environment’s kernel in JupyterLab. The notebook kernel name `python3` is generic; check `sys.executable` if unsure. Run from the area directory and leave optional labs disabled on the first run. Each study area has its own `requirements.txt`. Use the area-specific instructions, not a combined installation of all areas. Optional laboratories have separate prerequisites and explicit opt-in. Recorded validation versions do not guarantee installation on other platforms.

<details>
<summary><strong>Repository tree (selected directories)</strong></summary>

Notebooks, READMEs and `requirements.txt` are omitted within each area for brevity.

```text
data-science-knowledge-base/
├── .gitattributes
├── .gitignore
├── README.md
├── README.pt-BR.md
├── LICENSE-CODE.txt
├── 00_supplementary_resources/
│   ├── open_library/
│   ├── outputs/
│   └── reference_materials/
├── 01_python_programming/
│   ├── outputs/
│   └── reference_materials/
├── 02_data_analysis_visualization/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
├── 03_statistics/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
├── 04_relational_nosql_databases/
│   ├── datasets/
│   ├── infra/
│   ├── outputs/
│   ├── reference_materials/
│   └── sql/
├── 05_machine_learning/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
├── 06_natural_language_processing/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
├── 07_deep_learning/
│   ├── outputs/
│   └── reference_materials/
├── 08_image_analysis_classification/
│   └── reference_materials/
├── 09_recommender_systems/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
└── 10_big_data_distributed_processing/
    ├── datasets/
    ├── outputs/
    └── reference_materials/
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

These licenses apply only where the author holds the necessary rights; notebook code and educational prose may have different licenses. See also the [local code license](./LICENSE-CODE.txt).

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a></td>
<td valign="middle"><strong>Source code</strong> | Scripts and original notebook code.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a></td>
<td valign="middle"><strong>Educational content</strong> | Original explanations, READMEs and guides.</td>
</tr>
<tr>
<td align="center" valign="middle">Third-party terms</td>
<td valign="middle"><strong>External content</strong> | Datasets, images, trademarks and other assets; their respective terms apply.</td>
</tr>
</table>

Publish reproducible notebook outputs whenever source-data rights, derived-data redistribution conditions, absence of sensitive information, and output integrity are established. The single root `.gitignore` does not exclude `outputs/` globally; it explicitly blocks certain local results whose provenance or redistribution rights remain unresolved, as well as unreviewed model binaries.

Ignore rules apply to untracked files; they do not remove or protect files already tracked by Git. Check the tracked state and staged diff separately.

> [!CAUTION]
> **Visible in Git does not mean approved for publication.**

Before committing any new dataset or generated output, review its source and usage rights (including derived-data restrictions), accidental personal/sensitive information, reproducibility and relevance; approve the specific files before staging. Use explicit Git paths and keep historical local files protected by `.gitignore` outside commits. Published third-party data are governed by their own license terms, not the repository’s MIT/CC BY-NC licenses. See the dataset registers for [area 03](./03_statistics/README.md#dataset-provenance), [area 09](./09_recommender_systems/README.md#dataset-provenance), and [area 10](./10_big_data_distributed_processing/README.md#dataset-provenance) for known limitations. The three Area 10 inputs (flights.csv, airports.csv and crx_data.data) are tracked in the published snapshot; consult their documented source-specific terms, attribution and unresolved provenance limitations before reuse or further redistribution.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let’s talk about data science.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="Email" height="48"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="48"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="48"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="48"></a>

<a href="mailto:eduardojr.pereira@gmail.com">Email</a> · <a href="https://www.linkedin.com/in/eduardo-jr-pereira/">LinkedIn</a> · <a href="https://github.com/eduardojr-pereira">GitHub</a> · <a href="https://discord.com/users/533043855122235393">Discord</a>

</div>

<!-- EP-FOOTER:END -->
