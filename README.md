<a id="readme-top"></a>
<a id="overview"></a>

<div align="center">

# Data Science Knowledge Base

<p align="center"><a href="./README.pt-BR.md">Ler em português</a></p>

*A structured collection of 137 notebooks and technical references in Brazilian Portuguese, organized into 11 study areas covering programming, statistics, data analysis, machine learning and specialized applications.*

</div>

<p align="center"><a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/wiki/Home"><strong>Explore the Wiki</strong></a></p>

---

<a id="contents"></a>
<a id="study-areas"></a>
<a id="references"></a>
<a id="related-repositories"></a>
<a id="open-library"></a>

### Study Areas

Each study area provides notebooks, technical guides and curated reading, supported by bilingual documentation.

> [!TIP]
> **Recommended Learning Path**
>
> Follow the study areas in numerical order, from foundational concepts to specialized applications.

| Study Area | Open Library |
| --- | :---: |
| **[00 — Supplementary Resources](./00_supplementary_resources/README.md)**<br>Development environments and scientific documentation. | [Reading](./00_supplementary_resources/README.md#open-library) |
| **[01 — Python Programming](./01_python_programming/README.md)**<br>Python foundations, collections, NumPy, pandas and OOP. | [Reading](./01_python_programming/README.md#open-library) |
| **[02 — Data Analysis & Visualization](./02_data_analysis_visualization/README.md)**<br>Exploratory analysis, ETL, time series and visualization. | [Reading](./02_data_analysis_visualization/README.md#open-library) |
| **[03 — Statistics](./03_statistics/README.md)**<br>Probability, inference, hypothesis testing and statistical models. | [Reading](./03_statistics/README.md#open-library) |
| **[04 — Relational & NoSQL Databases](./04_relational_nosql_databases/README.md)**<br>SQL, data modeling and optional database laboratories. | [Reading](./04_relational_nosql_databases/README.md#open-library) |
| **[05 — Machine Learning](./05_machine_learning/README.md)**<br>Classical machine learning, evaluation and interpretability. | [Reading](./05_machine_learning/README.md#open-library) |
| **[06 — Natural Language Processing](./06_natural_language_processing/README.md)**<br>Text processing, classification, information retrieval and NLP concepts. | [Reading](./06_natural_language_processing/README.md#open-library) |
| **[07 — Deep Learning](./07_deep_learning/README.md)**<br>Neural networks, training, regularization and attention architectures. | [Reading](./07_deep_learning/README.md#open-library) |
| **[08 — Image Analysis & Classification](./08_image_analysis_classification/README.md)**<br>Image processing, feature extraction, detection and classification. | [Reading](./08_image_analysis_classification/README.md#open-library) |
| **[09 — Recommender Systems](./09_recommender_systems/README.md)**<br>Collaborative filtering, recommendation ranking and evaluation. | [Reading](./09_recommender_systems/README.md#open-library) |
| **[10 — Big Data & Distributed Processing](./10_big_data_distributed_processing/README.md)**<br>MapReduce, Hadoop, Spark and data-engineering workflows. | [Reading](./10_big_data_distributed_processing/README.md#open-library) |

<a id="validation-limits"></a>
<a id="validation"></a>

See the [validation results and limitations](./VALIDATION.md#english) for all study areas.

> [!CAUTION]
> Notebook reproducibility depends on data availability and the execution environment. These materials are intended for learning; production use requires independent validation.

---

<a id="directory-structure"></a>

### Directory Structure

Clone the complete repository:

```bash
git clone https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
```

<a id="local-execution"></a>
<a id="usage"></a>
<a id="setup"></a>

Consult the [setup guide](./CONTRIBUTING.md#setup) and the instructions specific to each study area.

The root [`requirements.txt`](./requirements.txt) installs the common environment. Each study area incorporates the common environment dependencies and declares its own dependencies; reference versions are centralized in [`constraints.txt`](./constraints.txt). The validated reference uses Python 3.14.4 on Linux x86_64. Specialized optional laboratories have additional requirements described in their respective study areas.

<details>
<summary><strong>Repository tree (selected directories)</strong></summary>

Notebooks, READMEs and `requirements.txt` are omitted within each area for brevity.

```text
data-science-knowledge-base/
├── .gitattributes
├── .gitignore
├── README.md
├── README.pt-BR.md
├── LICENSE.md
├── SECURITY.md
├── CONTRIBUTING.md
├── VALIDATION.md
├── requirements.txt
├── constraints.txt
├── CITATION.cff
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

---

<a id="license"></a>

### Licensing

The original source code is licensed under the [MIT License](./LICENSE.md#mit), and the original educational content under [CC BY-NC 4.0](./LICENSE.md#cc-by-nc-4-0).

Third-party materials remain subject to their respective licensing terms. See the [License](./LICENSE.md#english) for details.

---

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](./CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](./SECURITY.md#english).
