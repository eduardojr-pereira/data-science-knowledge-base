<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Supplementary Resources

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*Foundations for reproducible data science workflows, covering Python environments, scientific documentation with Markdown, interactive notebooks and data analysis with Polars.*

</div>

---

<a id="contents"></a>

### Contents

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Python Environment and JupyterLab](./01_ambiente_python_e_jupyterlab.ipynb) | [PDF](./reference_materials/ambientes_python_e_jupyterlab.pdf) |
| [02 - Markdown and Scientific Documentation](./02_markdown_e_documentacao_cientifica.ipynb) | [PDF](./reference_materials/markdown_e_documentacao.pdf) |
| [03 - Widgets and Interactivity](./03_widgets_e_interatividade.ipynb) | [PDF](./reference_materials/widgets_e_interatividade.pdf) |
| [04 - Polars and Data Analysis](./04_polars_e_analise_de_dados.ipynb) | [PDF](./reference_materials/polars_e_analise_de_dados.pdf) |

> [!TIP]
> **Recommended Learning Path**
>
> 1. Configure the Python environment and verify the active interpreter and kernel.
> 2. Study the notebooks in sequence, consulting the Technical Guides alongside the examples.
> 3. Document a notebook using Markdown.
> 4. Connect an ipywidgets control to a data analysis.
> 5. Compare data transformations using Polars and pandas.

#### Datasets and Outputs

The notebooks use synthetic data generated for educational purposes, without requiring external datasets.

<details>
<summary><strong>Generated Outputs</strong></summary>

Notebook 04 uses temporary CSV and Parquet files for demonstrations and generates the six files below in its **Exportação de resultados** section. Results are prepared and validated before existing files are replaced. Run the notebook from the study area directory and avoid concurrent writes. If replacement fails, the export routine attempts to restore the affected files.

| Notebook | File | Format |
| :---: | --- | :---: |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Revenue by category and month](./outputs/polars_receita_categoria_mes.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Monthly revenue](./outputs/polars_receita_mensal.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Revenue by region](./outputs/polars_receita_por_regiao.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Units by product](./outputs/polars_unidades_por_produto.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Example sales data](./outputs/polars_vendas_exemplo.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Example sales data](./outputs/polars_vendas_exemplo.parquet) | Parquet |

</details>

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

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

**Open Library — third-party material.** Joakim Sundnes, *Introduction to Scientific Programming with Python* (Springer, 2020), [DOI](https://doi.org/10.1007/978-3-030-50356-7), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Official PDF redistributed unchanged; original notices are preserved. The repository's general licenses do not supersede the book's license. The edition's licence does not establish rights in separately credited third-party material.

- [Markdown Guide](https://www.markdownguide.org/) — community reference for Markdown syntax.

The repository's [licensing terms](../LICENSE.md) apply only to materials for which the author holds the necessary rights. Third-party materials remain subject to their own terms.

---

<a id="technologies"></a>

### Technologies

The following tools support the development, documentation and execution of the notebooks.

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

Follow the steps below to prepare the environment and run the notebooks. If you already have a compatible Python environment for this knowledge base, simply activate it. The same environment can be reused across study areas with compatible requirements.

**1. Download only this area (Git 2.26 or later)**

On your first visit, use Sparse Checkout and Partial Clone to download this area's contents, retaining the root files and a shallow history (`--depth 1`, only the latest commit of the cloned branch). Consult historical references on GitHub; the stated Git minimum is functional, not a security recommendation:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 00_supplementary_resources
cd 00_supplementary_resources
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 00_supplementary_resources
cd 00_supplementary_resources
```

If you already cloned the full repository, simply open `00_supplementary_resources`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

**2. Create and activate a virtual environment — Linux/macOS**

The reference environment recorded in revision R25 is Linux x86_64 with Python 3.14.4. Windows and macOS are setup alternatives, not platforms with validated clean installations. Check the interpreter version before creating the environment; select an installed interpreter compatible with the area requirements if needed. Optional labs have separate platform and authorization conditions.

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

If PowerShell policy blocks activation, do not change the global policy. From the area directory, use the environment interpreter directly for core steps 3 and 4 (instead of the `python` commands below):

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Check `sys.executable` in the selected kernel. This alternative does not authorize optional labs or establish Windows compatibility.

</details>

**3. Install dependencies and verify the environment**

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Dependency versions may differ between installations. Consult the recorded environment when investigating compatibility issues.

**4. Select the environment and start JupyterLab**

```bash
python -m jupyterlab
```

Select the Python kernel associated with the active environment and verify `sys.executable` in Notebook 01. Register a named kernel with `ipykernel` only if needed. Start JupyterLab in the area directory to keep relative data and output paths consistent.

`pyarrow` is not required for the current examples. Some conversions between Polars and pandas may require it.

---

<a id="validation"></a>

### Testing and Validation

#### Historical validation results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 4/4 re-executed and approved in local JupyterLab |
| Interactive widgets | **Passed** | Notebook 03 tested in local JupyterLab |
| Generated outputs | **Passed** | 6/6 files (5 CSV, 1 Parquet) |
| Data integrity and consistency | **Passed** | Dimensions, schemas, CSV/Parquet equivalence and sales aggregation checks |

*Recorded validation: November 16, 2026 (previous revision). These historical results apply only to that revision.*

#### Subsequent execution evidence

The four published notebooks contain execution records for all 57 code cells, with no stored error outputs. These records reflect the environment used and do not guarantee the same results on other systems.

<details>
<summary><strong>Recorded Environment</strong></summary>

Python 3.14.4 · JupyterLab 4.6.7 · ipykernel 7.4.0 · ipywidgets 8.1.9 · NumPy 2.5.5 · pandas 3.1.2 · Polars 2.2.0.

These are recorded versions, not strict installation requirements or a complete dependency inventory.

</details>

<details>
<summary><strong>Technical validation details</strong></summary>

The previous validation reconciled the **630.00 illustrative net revenue** across the source sales table and the regional, monthly and category/month summaries. Notebook 04 stages and checks equality and schemas of each table before publishing the results, and compares the total units by product. The expected results for the illustrative dataset include eight sales records, 24 units sold and a total net revenue of 630.00.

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
> These examples use **synthetic data**, not real-world sales observations. Widget rendering depends on frontend integration and should be rechecked in a different environment.
