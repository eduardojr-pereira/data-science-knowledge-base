<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Python Programming

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*From Python fundamentals to object-oriented programming, numerical computing, data visualization and practical data analysis.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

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
> **Suggested study sequence**
>
> 1. Set up Python and select the appropriate kernel.
> 2. Explore syntax, collections and control flow, and test reusable functions with boundary cases.
> 3. Practice vectorized operations along NumPy axes and compare the resulting Matplotlib plots.
> 4. Read, merge and reshape CSV and Excel data with pandas, handle missing values and check the generated results.
> 5. Develop classes and check that their objects satisfy the rules you define. Use the technical guides to review each topic.

#### Datasets and Outputs

No external datasets are needed. Notebook 05 generates illustrative data for reading and transforming files.

<details>
<summary><strong>Generated outputs</strong></summary>

Notebook 05 creates and validates temporary CSV and Excel files, then exports the ten demonstration files below in **Exportação de resultados**. When you rerun the export, the routine validates the new files before replacing the existing results and attempts to restore the previous output directory if replacement fails. Use an isolated working copy.

The eight-row imputation exercise is separate from the 40-row simulated sales CSV. Notebook 04 displays Matplotlib plots inline without exporting separate image files.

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

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Think Python (3rd ed.) | Allen B. Downey | 2024 | [Online](https://allendowney.github.io/ThinkPython/) |
| Introduction to Scientific Programming with Python | Joakim Sundnes | 2020 | [PDF](../00_supplementary_resources/open_library/sundnes_2020_introduction_to_scientific_programming_with_python.pdf) · [Source](https://link.springer.com/book/10.1007/978-3-030-50356-7) |

If you downloaded only this study area, use the online source or add `00_supplementary_resources` from the repository root to access the local PDF.

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Python Notes for Professionals | GoalKicker / Stack Overflow contributors | — | [Online](https://goalkicker.com/PythonBook/) |
| Annotated Algorithms in Python | Massimo Di Pierro | — | [Resources](https://github.com/mdipierro/nlib) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Data Visualization | [Matplotlib](https://matplotlib.org/stable/) |
| Spreadsheet Processing | [openpyxl](https://openpyxl.readthedocs.io/) |

Direct dependencies, including JupyterLab, are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for additional tools.

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 01_python_programming
cd 01_python_programming
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 01_python_programming
cd 01_python_programming
```

**Full clone.** Open `01_python_programming` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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

The minimum JupyterLab version reflects the recorded security baseline, not a guarantee of security or successful installation on every platform.

#### 4. Start JupyterLab and verify the kernel

If you need a named kernel, register it before starting JupyterLab.

```bash
python -m ipykernel install --user --name ds-01 --display-name "Data Science 01"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

The basic environment does not require OpenCV, TensorFlow or scikit-surprise. Keep the dependencies of other study areas in separate environments when they conflict.

---

<a id="validation"></a>

### Testing and Validation

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 6/6 re-executed in local JupyterLab |
| Generated outputs | **Passed** | 10/10 audited (5 CSV, 5 Excel) |
| Historical comparison | **Passed** | 9 analytically equivalent files; 1 intentional change in `resultado.xlsx` |
| Saved output scan | **Passed** | No sensitive local paths identified in the recorded scan |

*Validation recorded on November 16, 2026, for a previous revision. Results apply to that revision only.*

#### Recorded Notebook Execution

The six published notebooks contain execution records for 201 code cells and no stored error outputs. These records describe past runs, not a new validation of the current revision.

Notebook metadata records Python 3.14.4, but this is not a minimum Python requirement or a guarantee of compatibility. Package versions are not fully pinned and may vary between installations.

<details>
<summary><strong>Technical validation details</strong></summary>

The previous audit checked file structure, calculations and consistency with earlier versions of the results.

In the eight-row imputation exercise (`resultado.xlsx`), the two missing product quantities are filled with the rounded mean of observed quantities: 25 units each. Quantities are stored as integers, and a Boolean indicator identifies the imputed values. Original revenue remains unchanged; it is not recalculated using imputed quantities.

The separate 40-row simulated sales CSV has its own revenue checks. Notebook 05 also checks matrix dimensions and transformations, Excel sheet names, the illustrative transaction balance (2,340) and the two imputed quantities.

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
> The examples and exports are illustrative, not actual financial or sales records. Results may depend on package versions and the selected frontend.
