<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Supplementary Resources

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*Essential tools for reproducible data science workflows, covering Python environments, Markdown, interactive notebooks and data analysis with Polars.*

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
| [03 - Widgets and Interactivity](./03_widgets_e_interatividade.ipynb) | [PDF](./reference_materials/widgets_e_interatividade.pdf) |
| [04 - Polars and Data Analysis](./04_polars_e_analise_de_dados.ipynb) | [PDF](./reference_materials/polars_e_analise_de_dados.pdf) |

> [!TIP]
> **Suggested study sequence**
>
> 1. Set up Python and JupyterLab, then check the interpreter and kernel.
> 2. Work through the notebooks in order, using the technical guides as references.
> 3. Document a notebook with Markdown and connect an ipywidgets control to a data analysis.
> 4. Compare data transformations in Polars and pandas.

#### Datasets and Outputs

All examples use synthetic data created for learning. No external datasets are needed.

<details>
<summary><strong>Generated outputs</strong></summary>

Notebook 04 demonstrates CSV and Parquet operations using temporary files and exports the six files below in **Exportação de resultados**. The export routine validates the new results before replacing existing files and attempts to restore affected files if replacement fails. Run the notebook from this study area directory and avoid simultaneous writes.

| Notebook | File | Format |
| :---: | --- | :---: |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Revenue by category and month](./outputs/polars_receita_categoria_mes.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Monthly revenue](./outputs/polars_receita_mensal.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Revenue by region](./outputs/polars_receita_por_regiao.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Units by product](./outputs/polars_unidades_por_produto.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Example sales data](./outputs/polars_vendas_exemplo.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Example sales data](./outputs/polars_vendas_exemplo.parquet) | Parquet |

</details>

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
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/), [ipywidgets](https://ipywidgets.readthedocs.io/) |
| Scientific Documentation | [Markdown](https://github.github.com/gfm/) |
| Data Analysis | [Polars](https://docs.pola.rs/), [pandas](https://pandas.pydata.org/docs/), [NumPy](https://numpy.org/doc/stable/) |
| Data Visualization | [Matplotlib](https://matplotlib.org/stable/) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt).

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 00_supplementary_resources
cd 00_supplementary_resources
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 00_supplementary_resources
cd 00_supplementary_resources
```

**Full clone.** Open `00_supplementary_resources` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

#### 2. Prepare the virtual environment

The reference environment (R25) uses Linux x86_64 and Python 3.14.4. Check your Python version before creating the environment and use a compatible interpreter. Fresh installations on macOS and Windows have not been validated. Optional labs have their own platform and authorization requirements.

**Linux / macOS**

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

<details>
<summary><strong>Windows PowerShell alternative</strong></summary>

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, leave its global policy unchanged. From this directory, use the virtual environment's Python directly for the main exercises in steps 3 and 4:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Check `sys.executable` in the selected kernel. These commands are an alternative setup, not a validation of Windows compatibility or authorization to run optional labs.

</details>

#### 3. Install dependencies and verify the environment

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Dependency versions can vary between installations. If compatibility issues arise, consult the recorded environment under Testing and Validation.

#### 4. Start JupyterLab and verify the kernel

Start JupyterLab from this study area directory so relative paths to data and outputs work correctly.

```bash
python -m jupyterlab
```

Select the kernel for your active environment and check `sys.executable` in notebook 01. Register a named kernel with `ipykernel` only if needed.

`pyarrow` is not required for the current examples. Some conversions between Polars and pandas may require it.

---

<a id="validation"></a>

### Testing and Validation

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 4/4 re-executed in local JupyterLab |
| Interactive widgets | **Passed** | Notebook 03 tested in local JupyterLab |
| Generated outputs | **Passed** | 6/6 files (5 CSV, 1 Parquet) |
| Data integrity and consistency | **Passed** | Dimensions, schemas, CSV/Parquet equivalence and sales aggregation checks |

*Validation recorded on November 16, 2026, for a previous revision. Results apply to that revision only.*

#### Recorded Notebook Execution

The four published notebooks contain execution records for all 57 code cells and no stored error outputs. These records describe past runs; they do not constitute a new validation or guarantee the same results on other systems.

<details>
<summary><strong>Recorded Environment</strong></summary>

Python 3.14.4 · JupyterLab 4.6.7 · ipykernel 7.4.0 · ipywidgets 8.1.9 · NumPy 2.5.5 · pandas 3.1.2 · Polars 2.2.0.

These versions document the recorded environment; they are not exact installation requirements or a complete dependency list.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

The previous validation confirmed that net revenue matched across the source sales table and the regional, monthly and category/month summaries. Notebook 04 prepares the tables, checks their schemas and equality before exporting, and compares total units by product. The expected results are **eight sales records, 24 units sold and net revenue of 630.00**.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active Python environment:

```bash
python -m pip check
```

In JupyterLab, select the correct kernel and choose **Restart Kernel → Run All Cells**. Inspect tables, plots, interactive controls and exported files as appropriate to the notebook.

</details>

> [!CAUTION]
> The sales figures are illustrative, not real-world observations. Recheck widget rendering when using a different frontend or environment.
