<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Python Programming

*From Python fundamentals to data analysis and object-oriented programming.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

This study area develops Python programming skills for data science, progressing from basic syntax, collections and control flow to reusable functions, vectorized NumPy operations, Matplotlib charts, pandas data preparation and object-oriented design. The examples connect programming concepts to practical tasks such as reading CSV and Excel files, transforming tables and handling missing values.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Python Fundamentals](./01_fundamentos_python.ipynb) | [PDF](./reference_materials/01_fundamentos_python.pdf) |
| [02 - Lists, Tuples and Loops](./02_listas_tuplas_e_lacos.ipynb) | [PDF](./reference_materials/02_colecoes_e_lacos.pdf) |
| [03 - Dictionaries and Functions](./03_dicionarios_e_funcoes.ipynb) | [PDF](./reference_materials/03_dicionarios_e_funcoes.pdf) |
| [04 - NumPy and Matplotlib](./04_numpy_e_matplotlib.ipynb) | [NumPy](./reference_materials/04_numpy.pdf) · [Matplotlib](./reference_materials/05_matplotlib.pdf) |
| [05 - pandas](./05_pandas.ipynb) | [PDF](./reference_materials/06_pandas.pdf) |
| [06 - Classes and Objects](./06_classes_e_objetos.ipynb) | [PDF](./reference_materials/07_orientacao_a_objetos.pdf) |

> [!TIP]
> **Recommended Learning Path**
>
> 1. Configure the environment and select the correct kernel.
> 2. Study the fundamentals, collections and functions; test functions with boundary cases.
> 3. Explore NumPy axes and vectorization, and compare the resulting Matplotlib plots.
> 4. Practice pandas merges and CSV/Excel processing, checking the generated outputs.
> 5. Implement classes and test their invariants; use the Technical Guides to review each topic.

#### Datasets

No external input dataset is required. Notebook 05 creates its own illustrative data for file-reading and transformation exercises.

<details>
<summary><strong>Generated Outputs</strong></summary>

Notebook 05 creates intermediate CSV/Excel files in a temporary directory, validates them and exports the ten final demonstration files in **Exportação de resultados**. Re-running the export validates a staged batch before replacing these files; use an isolated working copy. If promotion fails, the export routine attempts to restore the previous output directory. The eight-row imputation exercise is independent of the 40-row simulated sales CSV. Notebook 04 displays its Matplotlib figures inline rather than exporting separate images.

| Notebook | File | Format |
| :---: | --- | :---: |
| [05](./05_pandas.ipynb) | [Cities (semicolon-separated)](./outputs/cidades_ponto_virgula.csv) | CSV |
| [05](./05_pandas.ipynb) | [Numerical matrix](./outputs/matriz_numerica.csv) | CSV |
| [05](./05_pandas.ipynb) | [Transformed matrix](./outputs/matriz_transformada.csv) | CSV |
| [05](./05_pandas.ipynb) | [Financial transactions](./outputs/movimentacoes_financeiras.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Cleaned financial transactions](./outputs/movimentacoes_tratadas.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Multi-sheet workbook](./outputs/planilha_multiplas_abas.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Product inventory](./outputs/produtos_estoque.csv) | CSV |
| [05](./05_pandas.ipynb) | [Revenue and expenses](./outputs/receitas_despesas.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Imputation exercise result](./outputs/resultado.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Simulated sales](./outputs/vendas_simuladas.csv) | CSV |

The simulated sales CSV intentionally uses Windows-1252 (`cp1252`) encoding. Read it with `encoding="cp1252"`.

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

```text
01_python_programming/
├── 01_fundamentos_python.ipynb
├── 02_listas_tuplas_e_lacos.ipynb
├── 03_dicionarios_e_funcoes.ipynb
├── 04_numpy_e_matplotlib.ipynb
├── 05_pandas.ipynb
├── 06_classes_e_objetos.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── outputs/
│   ├── cidades_ponto_virgula.csv
│   ├── matriz_numerica.csv
│   ├── matriz_transformada.csv
│   ├── movimentacoes_financeiras.xlsx
│   ├── movimentacoes_tratadas.xlsx
│   ├── planilha_multiplas_abas.xlsx
│   ├── produtos_estoque.csv
│   ├── receitas_despesas.xlsx
│   ├── resultado.xlsx
│   └── vendas_simuladas.csv
└── reference_materials/
    ├── 01_fundamentos_python.pdf
    ├── 02_colecoes_e_lacos.pdf
    ├── 03_dicionarios_e_funcoes.pdf
    ├── 04_numpy.pdf
    ├── 05_matplotlib.pdf
    ├── 06_pandas.pdf
    └── 07_orientacao_a_objetos.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Think Python (3rd ed.) | Allen B. Downey | 2024 | [Online](https://allendowney.github.io/ThinkPython/) |
| Introduction to Scientific Programming with Python | Joakim Sundnes | 2020 | [PDF](../00_supplementary_resources/open_library/sundnes_2020_introduction_to_scientific_programming_with_python.pdf) · [Source](https://link.springer.com/book/10.1007/978-3-030-50356-7) |

For a sparse checkout containing only this area, use the online source or add `00_supplementary_resources` from the repository root to access the local PDF.

#### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Python Notes for Professionals | GoalKicker / Stack Overflow contributors | — | [Online](https://goalkicker.com/PythonBook/) |
| Annotated Algorithms in Python | Massimo Di Pierro | — | [Resources](https://github.com/mdipierro/nlib) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/)
>
> Programming and automation

> [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Notebook development

> [`NumPy`](https://numpy.org/doc/stable/) · [`pandas`](https://pandas.pydata.org/docs/)
>
> Data analysis and numerical computing

> [`Matplotlib`](https://matplotlib.org/stable/)
>
> Data visualization

> [`openpyxl`](https://openpyxl.readthedocs.io/)
>
> Spreadsheet input and output

> [!NOTE]
> Direct notebook dependencies are listed in [`requirements.txt`](./requirements.txt). JupyterLab is included in the requirements. Additional tools and installation requirements are described in [Setup and Installation](#installation).

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

Run the steps in order. If you already have a compatible Python environment, activate it and skip creating `.venv`. Follow the option in step 1 that matches your existing checkout.

**1. Download only this area (Git 2.26 or later)**

On your first visit, use Sparse Checkout and Partial Clone to download this area's contents, retaining the root files and a shallow history (`--depth 1`, only the latest commit of the cloned branch). Consult historical references on GitHub; the stated Git minimum is functional, not a security recommendation:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 01_python_programming
cd 01_python_programming
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 01_python_programming
cd 01_python_programming
```

If you already cloned the full repository, simply open `01_python_programming`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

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

The JupyterLab minimum reflects the recorded security baseline; it does not guarantee comprehensive security or clean installation on every platform.

**4. Select the environment and start JupyterLab**

```bash
python -m jupyterlab
```

Select the kernel associated with the active environment and verify `sys.executable` in the notebook. Start JupyterLab in the area directory to keep relative data and output paths consistent. If you need a named kernel, run the optional command below before starting JupyterLab:

```bash
python -m ipykernel install --user --name ds-01 --display-name "Data Science 01"
```

The basic environment does not require OpenCV, TensorFlow or scikit-surprise. Keep the dependencies of other study areas in separate environments when they conflict.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

#### Historical validation results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 6/6 re-executed in local JupyterLab |
| Generated outputs | **Passed** | 10/10 audited (5 CSV, 5 Excel) |
| Historical comparison | **Passed** | 9 analytically equivalent files; 1 intentional change in `resultado.xlsx` |
| Saved output scan | **Passed** | No sensitive local paths identified in the recorded scan |

*Recorded validation: November 16, 2026. Historical evidence for the earlier version, not validation of the revised notebooks.*

The published notebooks contain execution records for all six notebooks (201 code cells), with no stored error outputs. These records do not constitute an independent rerun of the current revision.

The published notebook metadata records Python 3.14.4. Package versions are not fully pinned; installations may resolve different versions. This metadata is not a minimum Python requirement or a guarantee of compatibility.

<details>
<summary><strong>Technical validation details</strong></summary>

The prior audit checked file structure, calculations and consistency against the previously versioned results. In `resultado.xlsx`, imputed product quantities are integers and a Boolean indicator distinguishes imputed values from observations. In the eight-row imputation exercise, the two missing quantities are filled with the rounded observed mean (25 units each). Revenue remains unchanged and is not recalculated from the imputed quantities. This exercise is separate from the 40-row simulated sales CSV, whose revenue arithmetic is checked independently. Notebook 05 also checks matrix dimensions and transformations, sales revenue arithmetic, Excel sheet names, the illustrative transaction balance (2,340) and the two imputed quantities.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active Python environment:

```bash
python -m pip check
```

In an isolated working copy, select the correct kernel in JupyterLab and choose **Restart Kernel → Run All Cells**. Inspect assertions, tables, plots and exported files as appropriate to the notebook.

</details>

> [!CAUTION]
> The examples and exports are illustrative, not real financial or sales records. Results may depend on package versions and the selected frontend.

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
