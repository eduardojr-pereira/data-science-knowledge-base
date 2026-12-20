<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Supplementary Resources

*Development environments, interactive notebooks, and data analysis.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

This study area establishes the foundations for reproducible data science workflows, covering Python environment management, scientific documentation with Markdown, interactive notebook development with JupyterLab and ipywidgets, and efficient data analysis with Polars.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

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

#### Datasets

No external input dataset is required. The notebooks generate their own synthetic examples for educational purposes.

<details>
<summary><strong>Generated Outputs</strong></summary>

Notebook 04 uses temporary CSV/Parquet files for intermediate demonstrations and exports the six final files in its **Exportação de resultados** section. Re-running this section stages and validates all six results before replacing the corresponding files. Start the notebook in the area directory; do not run concurrent writers. If file replacement fails, the export routine attempts to restore previously replaced files.

| Notebook | File | Format |
| :---: | --- | :---: |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Revenue by category and month](./outputs/polars_receita_categoria_mes.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Monthly revenue](./outputs/polars_receita_mensal.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Revenue by region](./outputs/polars_receita_por_regiao.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Units by product](./outputs/polars_unidades_por_produto.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Example sales data](./outputs/polars_vendas_exemplo.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Example sales data](./outputs/polars_vendas_exemplo.parquet) | Parquet |

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

```text
00_supplementary_resources/
├── 01_ambiente_python_e_jupyterlab.ipynb
├── 02_markdown_e_documentacao_cientifica.ipynb
├── 03_widgets_e_interatividade.ipynb
├── 04_polars_e_analise_de_dados.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── open_library/
│   └── sundnes_2020_introduction_to_scientific_programming_with_python.pdf
├── outputs/
│   ├── polars_receita_categoria_mes.csv
│   ├── polars_receita_mensal.csv
│   ├── polars_receita_por_regiao.csv
│   ├── polars_unidades_por_produto.csv
│   ├── polars_vendas_exemplo.csv
│   └── polars_vendas_exemplo.parquet
└── reference_materials/
    ├── ambientes_python_e_jupyterlab.pdf
    ├── markdown_e_documentacao.pdf
    ├── polars_e_analise_de_dados.pdf
    └── widgets_e_interatividade.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Pro Git (2nd ed.) | Scott Chacon & Ben Straub | 2014 | [Online](https://git-scm.com/book/en/v2.html) |
| The Turing Way: A Handbook for Reproducible, Ethical and Collaborative Research | The Turing Way Community | — | [Online](https://book.the-turing-way.org/) |

#### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Introduction to Scientific Programming with Python | Joakim Sundnes | 2020 | [PDF](./open_library/sundnes_2020_introduction_to_scientific_programming_with_python.pdf) · [Source](https://link.springer.com/book/10.1007/978-3-030-50356-7) |

The Sundnes PDF is hosted in this area under CC BY 4.0; see the [License](#license) section.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/)
>
> Programming and automation

> [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`Markdown`](https://github.github.com/gfm/) · [`ipywidgets`](https://ipywidgets.readthedocs.io/) · [`ipykernel`](https://ipykernel.readthedocs.io/) · [`IPython`](https://ipython.readthedocs.io/)
>
> Interactive notebooks and documentation

> [`Polars`](https://docs.pola.rs/) · [`pandas`](https://pandas.pydata.org/docs/) · [`NumPy`](https://numpy.org/doc/stable/)
>
> Data analysis and numerical computing

> [`Matplotlib`](https://matplotlib.org/stable/)
>
> Data visualization

> [!NOTE]
> Python dependencies are listed in [`requirements.txt`](./requirements.txt). Additional tools and installation requirements are described in [Setup and Installation](#installation).

<details>
<summary><strong>Additional References</strong></summary>

- [Markdown Guide](https://www.markdownguide.org/) — community reference for Markdown syntax.

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

Run the steps in order. If you already have a compatible Python environment dedicated to this knowledge base, activate it and skip creating `.venv`. Reuse the same environment across study areas when compatible. Follow the option in step 1 that matches your existing checkout.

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

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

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

The four published notebooks contain recorded execution counts for all 57 code cells, with no stored error outputs. These records reflect a specific local environment and do not independently establish reproducibility or compatibility with other systems.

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

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

These licenses apply only where the author holds the necessary rights; notebook code and educational prose may have different licenses. See also the [local code license](../LICENSE-CODE.txt).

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

**Open Library — third-party material.** Joakim Sundnes, *Introduction to Scientific Programming with Python* (Springer, 2020), [DOI](https://doi.org/10.1007/978-3-030-50356-7), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Official PDF redistributed unchanged; original notices are preserved. The repository's general licenses do not supersede the book's license. The edition's licence does not establish rights in separately credited third-party material.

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
