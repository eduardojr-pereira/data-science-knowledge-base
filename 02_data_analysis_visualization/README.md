<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Data Analysis & Visualization

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*Exploratory data analysis, ETL, comparative analysis, time series and static and interactive data visualization.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Exploratory Data Analysis](./01_analise_exploratoria_de_dados.ipynb) | [PDF](./reference_materials/01_analise_exploratoria_de_dados.pdf) |
| [02 - ETL and Data Preparation](./02_etl_e_preparacao_de_dados.ipynb) | [PDF](./reference_materials/02_etl_e_preparacao_de_dados.pdf) |
| [03 - Grouping and Comparative Analysis](./03_agrupamentos_e_analise_comparativa.ipynb) | [PDF](./reference_materials/03_agrupamentos_e_analise_comparativa.pdf) |
| [04 - Time Series Analysis](./04_analise_de_series_temporais.ipynb) | [PDF](./reference_materials/04_analise_de_series_temporais.pdf) |
| [05 - Matplotlib and Seaborn Visualization](./05_visualizacao_com_matplotlib_e_seaborn.ipynb) | [PDF](./reference_materials/05_visualizacao_com_matplotlib_e_seaborn.pdf) |
| [06 - Practical Analysis and Interpretation](./06_analises_praticas_e_interpretacao.ipynb) | [PDF](./reference_materials/06_analises_praticas_e_interpretacao.pdf) |
| [07 - Interactive Visualization with Plotly and Bokeh](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [PDF](./reference_materials/07_visualizacao_interativa_com_plotly_e_bokeh.pdf) |

> [!TIP]
> **Suggested study sequence**
>
> 1. Set up the environment and work through the notebooks in order, exploring missing values and duplicates.
> 2. Prepare and transform data through extraction, transformation and loading (ETL).
> 3. Compare groups, filters and aggregation methods, checking the denominators.
> 4. Investigate temporal patterns and explore different static chart types.
> 5. Interpret the results and develop and compare interactive visualizations. Use the technical guides at each stage.

#### Datasets and Outputs

The four CSV files in `datasets/` contain synthetic data created for learning. Row counts refer to the original files, before cleaning. Running the notebooks preserves these files.

| Dataset | Rows | Purpose |
| --- | :---: | --- |
| [clima_sintetico.csv](./datasets/clima_sintetico.csv) | 180 | Weather indicators |
| [reclamacoes_sinteticas.csv](./datasets/reclamacoes_sinteticas.csv) | 160 | Complaints and response times |
| [regioes_exemplo.csv](./datasets/regioes_exemplo.csv) | 4 | Regional reference and targets |
| [vendas_exemplo.csv](./datasets/vendas_exemplo.csv) | 49 | Illustrative sales transactions |

The ETL exercise removes one exact duplicate under a documented teaching assumption (49 records become 48). Missing regions remain in an unknown category. One missing unit price means its revenue is unknown, not zero; the summaries therefore include only known revenue.

<details>
<summary><strong>Generated outputs</strong></summary>

The notebooks export the ten files below. The auxiliary Plotly iframe files in `outputs/iframe_figures/` are used for display and are not included in this set.

| Notebook | File | Format |
| :---: | --- | :---: |
| [02](./02_etl_e_preparacao_de_dados.ipynb) | [Monthly known revenue](./outputs/receita_mensal.csv) | CSV |
| [02](./02_etl_e_preparacao_de_dados.ipynb) | [Regional summary](./outputs/resumo_por_regiao.csv) | CSV |
| [02](./02_etl_e_preparacao_de_dados.ipynb) | [ETL audit](./outputs/auditoria_v2.csv) | CSV |
| [05](./05_visualizacao_com_matplotlib_e_seaborn.ipynb) | [Daily temperature](./outputs/temperatura_diaria.png) | PNG |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Interactive known-revenue chart](./outputs/receita_interativa.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Comparative dashboard](./outputs/painel_comparativo.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Bokeh product chart](./outputs/bokeh_produtos.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Interactive Bokeh chart](./outputs/bokeh_interativo.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Altair product chart](./outputs/altair_produtos.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Plotly chart (CDN)](./outputs/grafico_v2_cdn.html) | HTML |

**Viewing interactive charts**

- Open the downloaded HTML files in a browser rather than relying on GitHub preview.
- The two standalone Plotly charts and two Bokeh exports include their JavaScript resources.
- `grafico_v2_cdn.html` needs internet access, as does the Altair export (Vega, Vega-Lite and Vega-Embed). Geographic iframes also need remote TopoJSON geometry; embedded JavaScript alone does not guarantee offline maps.
- Eight tracked auxiliary HTML files are referenced by saved notebook outputs. Preserve their relative paths; rerunning the corresponding cells regenerates them. Plotly uses explicit HTML iframes with fixed filenames under `outputs/iframe_figures/`: two plots in one cell use distinct files without changing the global renderer. If an embedded view fails, open the corresponding downloaded HTML in a browser.
- To test the optional Bokeh display in the first example, uncomment `output_notebook()` and `show(p)` in JupyterLab. Alternatively, open the HTML after running the export section.

</details>

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Python for Data Analysis (3rd ed.) | Wes McKinney | 2022 | [Online](https://wesmckinney.com/book/) |
| Fundamentals of Data Visualization | Claus O. Wilke | 2019 | [Online](https://clauswilke.com/dataviz/) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), IPython, ipykernel, [nbformat](https://nbformat.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Data Preparation | [scikit-learn](https://scikit-learn.org/stable/) |
| Static Visualization | [Matplotlib](https://matplotlib.org/stable/), [Seaborn](https://seaborn.pydata.org/) |
| Interactive Visualization | [Plotly](https://plotly.com/python/), [Bokeh](https://docs.bokeh.org/), [Altair](https://altair-viz.github.io/) |
| Image Processing | Pillow |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for additional tools. scikit-learn supports supplementary ETL exercises, and Pillow is used to validate PNG exports.

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 02_data_analysis_visualization
cd 02_data_analysis_visualization
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 02_data_analysis_visualization
cd 02_data_analysis_visualization
```

**Full clone.** Open `02_data_analysis_visualization` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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

#### 4. Start JupyterLab and verify the kernel

If you need a named kernel, register it before starting JupyterLab.

```bash
python -m ipykernel install --user --name ds-02 --display-name "Data Science 02"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

The requirements specify minimum versions (and an Altair upper bound), not a locked environment. Recheck compatibility if package versions change.

---

<a id="validation"></a>

### Testing and Validation

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 7/7 re-executed in JupyterLab (author-confirmed) |
| CSV audit | **Passed** | 3/3 equivalent to the prior Git revision |
| Image and HTML file checks | **Passed** | PNG signature and 6 nonempty final HTML files checked |
| Saved output scan | **Passed** | No sensitive saved output detected in the recorded audit |
| Browser interactivity | **Pending** | File validation does not establish visual or interactive behavior in a new environment |

*Validation recorded on November 16, 2026, for a previous revision. Results apply to that revision only.*

#### Recorded Notebook Execution

The seven published notebooks contain execution records for all 95 code cells, with no stored error outputs. Saved export results document CSV, PNG and HTML checks. These records do not constitute a new validation; browser rendering, security and interactivity require separate verification.

Notebook metadata records Python 3.14.4, but this is not a minimum Python requirement or a guarantee of compatibility. Consult the requirements and recorded validation evidence when reproducing the examples.

<details>
<summary><strong>Technical validation details</strong></summary>

The previous audit checked CSV equivalence, the PNG file signature and whether all six final HTML exports existed and were nonempty. Before publishing results, the revised notebooks check CSV content, decode the PNG and inspect the structure and external script references of all six HTML files. These file checks do not establish browser rendering, interactive behavior or security.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active Python environment:

```bash
python -m pip check
```

In an isolated working copy, select the correct kernel in JupyterLab and choose **Restart Kernel → Run All Cells**. Inspect assertions, tables, plots and exported files. Test browser rendering and interactive controls separately, including network-dependent views. Rerunning export cells may replace existing outputs.

</details>

> [!CAUTION]
> The datasets are synthetic. Recheck browser rendering and interactive behavior when changing environments.
