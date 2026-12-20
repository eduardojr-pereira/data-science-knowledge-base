<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Data Analysis & Visualization

*Exploratory analysis, ETL, time series, and interactive visualization.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

This study area covers the analytical workflow from exploratory data analysis and ETL (extract, transform, load) to comparative aggregation, time series, visual interpretation and interactive charts. Using synthetic sales, complaints and weather data, the notebooks demonstrate data preparation, defensible comparisons and the communication of findings through static and interactive visualizations.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents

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
> **Recommended Learning Path**
>
> 1. Configure the environment and run the notebooks in sequence.
> 2. Inspect the datasets, duplicates and missing values before applying ETL.
> 3. Vary grouping levels and filters; check the denominators used in comparisons.
> 4. Explore temporal patterns and compare static visual encodings.
> 5. Interpret the practical analyses and compare interactive charts; consult the guides at each stage.

#### Datasets

The four CSV inputs are provided in `datasets/`. They are illustrative, not empirical observations; the counts below refer to rows in the raw files, before cleaning. Notebook execution preserves these inputs.

| Dataset | Rows | Purpose |
| --- | :---: | --- |
| [clima_sintetico.csv](./datasets/clima_sintetico.csv) | 180 | Weather indicators |
| [reclamacoes_sinteticas.csv](./datasets/reclamacoes_sinteticas.csv) | 160 | Complaints and response times |
| [regioes_exemplo.csv](./datasets/regioes_exemplo.csv) | 4 | Regional reference and targets |
| [vendas_exemplo.csv](./datasets/vendas_exemplo.csv) | 49 | Illustrative sales transactions |

The ETL exercise removes one exact duplicate under a documented teaching assumption (49 raw records → 48). Missing regions are retained as an unknown category; one missing unit price makes its revenue unknown, not zero. Revenue summaries therefore report known revenue, not complete revenue.

<details>
<summary><strong>Generated Outputs</strong></summary>

The ten final outputs are exported in the corresponding notebooks. The Plotly `iframe` HTML files under `outputs/iframe_figures/` are auxiliary rendering artifacts, not part of this curated set.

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

The two standalone Plotly charts and two Bokeh exports embed their JavaScript resources. `grafico_v2_cdn.html` requires internet access; the Altair export requires internet access for Vega, Vega-Lite and Vega-Embed. The geographic iframe examples also require remote TopoJSON geometry. Open the downloaded HTML files in a browser rather than relying on GitHub preview.

Eight auxiliary HTML files are currently tracked and referenced by the saved notebook outputs. Preserve their relative paths; rerunning the corresponding cells regenerates these files. If an embedded view fails, open the corresponding downloaded HTML in a browser. Embedded JavaScript does not guarantee offline rendering of geographic maps.

The Bokeh notebook display is optional in the first example: uncomment `output_notebook()` and `show(p)` if you want to test it in JupyterLab. Alternatively, open the exported HTML after running the export section.

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

```text
02_data_analysis_visualization/
├── 01_analise_exploratoria_de_dados.ipynb
├── 02_etl_e_preparacao_de_dados.ipynb
├── 03_agrupamentos_e_analise_comparativa.ipynb
├── 04_analise_de_series_temporais.ipynb
├── 05_visualizacao_com_matplotlib_e_seaborn.ipynb
├── 06_analises_praticas_e_interpretacao.ipynb
├── 07_visualizacao_interativa_com_plotly_e_bokeh.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   ├── clima_sintetico.csv
│   ├── reclamacoes_sinteticas.csv
│   ├── regioes_exemplo.csv
│   └── vendas_exemplo.csv
├── outputs/
│   ├── altair_produtos.html
│   ├── auditoria_v2.csv
│   ├── bokeh_interativo.html
│   ├── bokeh_produtos.html
│   ├── grafico_v2_cdn.html
│   ├── painel_comparativo.html
│   ├── receita_interativa.html
│   ├── receita_mensal.csv
│   ├── resumo_por_regiao.csv
│   ├── temperatura_diaria.png
│   └── iframe_figures/
│       ├── figure_13.html
│       ├── figure_17.html
│       ├── figure_2.html
│       ├── figure_3.html
│       ├── figure_5.html
│       ├── figure_6.html
│       ├── figure_7.html
│       └── figure_8.html
└── reference_materials/
    ├── 01_analise_exploratoria_de_dados.pdf
    ├── 02_etl_e_preparacao_de_dados.pdf
    ├── 03_agrupamentos_e_analise_comparativa.pdf
    ├── 04_analise_de_series_temporais.pdf
    ├── 05_visualizacao_com_matplotlib_e_seaborn.pdf
    ├── 06_analises_praticas_e_interpretacao.pdf
    └── 07_visualizacao_interativa_com_plotly_e_bokeh.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Python for Data Analysis (3rd ed.) | Wes McKinney | 2022 | [Online](https://wesmckinney.com/book/) |
| Fundamentals of Data Visualization | Claus O. Wilke | 2019 | [Online](https://clauswilke.com/dataviz/) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/)
>
> Programming and notebook development

> [`pandas`](https://pandas.pydata.org/docs/) · [`NumPy`](https://numpy.org/doc/stable/)
>
> Data preparation and numerical computing

> [`Matplotlib`](https://matplotlib.org/stable/) · [`Seaborn`](https://seaborn.pydata.org/)
>
> Static and statistical visualization

> [`Plotly`](https://plotly.com/python/) · [`Bokeh`](https://docs.bokeh.org/) · [`Altair`](https://altair-viz.github.io/)
>
> Interactive and declarative visualization

> [`scikit-learn`](https://scikit-learn.org/stable/) · [`nbformat`](https://nbformat.readthedocs.io/)
>
> Additional environment dependencies

> [!NOTE]
> Python dependencies are listed in [`requirements.txt`](./requirements.txt). Additional tools and installation requirements are described in [Setup and Installation](#installation).
>
> scikit-learn supports the supplementary ETL exercises; Pillow validates PNG exports, and IPython supports notebook display. ipykernel and nbformat support the notebook environment.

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
git sparse-checkout set 02_data_analysis_visualization
cd 02_data_analysis_visualization
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 02_data_analysis_visualization
cd 02_data_analysis_visualization
```

If you already cloned the full repository, simply open `02_data_analysis_visualization`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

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

**4. Select the environment and start JupyterLab**

```bash
python -m jupyterlab
```

Select the kernel associated with the active environment and verify `sys.executable` in the notebook. Start JupyterLab in the area directory to keep relative data and output paths consistent. If you need a named kernel, run the optional command below before starting JupyterLab:

```bash
python -m ipykernel install --user --name ds-02 --display-name "Data Science 02"
```

The requirements specify minimum versions (and an Altair upper bound), not a locked environment. Recheck compatibility if package versions change.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

#### Historical validation results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 7/7 re-executed in JupyterLab (author-confirmed) |
| CSV audit | **Passed** | 3/3 equivalent to the prior Git revision |
| Image and HTML file checks | **Passed** | PNG signature and 6 nonempty final HTML files checked |
| Saved output scan | **Passed** | No sensitive saved output detected in the recorded audit |
| Browser interactivity | **Pending** | File validation does not establish visual or interactive behavior in a new environment |

*Recorded historical validation: November 16, 2026 (previous revision).*

#### Subsequent execution evidence

The published notebooks contain execution counters for all 95 code cells across seven notebooks, with no stored error outputs. Saved export results report CSV, PNG and HTML checks. Browser rendering, security and interactive behavior are not established by these records and require separate verification.

The published notebook metadata records Python 3.14.4. This is a recorded environment detail, not a minimum Python requirement or a guarantee of compatibility. Consult the requirements and recorded validation evidence when reproducing the examples.

<details>
<summary><strong>Technical validation details</strong></summary>

The recorded output audit checked CSV equivalence, the PNG file signature and the existence and nonempty content of the six final HTML exports. The revised notebooks validate candidate CSV content, decode the PNG and inspect the structure and external script references of the six HTML candidates before publishing. Browser rendering, interactive behavior and security require separate verification; structural file checks do not establish them.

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
> The datasets are synthetic. Plotly displays explicit HTML iframes with fixed filenames under `outputs/iframe_figures/`; two plots in the same cell no longer share a file. This does not change the global renderer. Verify visual and interactive behavior when changing environments.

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
