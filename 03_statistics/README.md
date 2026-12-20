<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Statistics

*Probability, statistical inference, hypothesis testing, and modeling.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Develop statistical reasoning from data organization and descriptive measures to probability, sampling, confidence intervals, hypothesis tests and Bayesian inference. The notebooks connect simulations and analytical methods to model assumptions, uncertainty and interpretation, including correlation and regression, Poisson and logistic models.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Data Organization and Frequencies](./01_fundamentos_e_organizacao_de_dados.ipynb) | [PDF](./reference_materials/01_fundamentos_e_organizacao_de_dados.pdf) |
| [02 - Descriptive Statistics and Dispersion](./02_estatistica_descritiva_e_dispersao.ipynb) | [PDF](./reference_materials/02_estatistica_descritiva_e_dispersao.pdf) |
| [03 - Correlation and Variable Relationships](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [PDF](./reference_materials/03_correlacao_e_relacoes_entre_variaveis.pdf) |
| [04 - Sampling and Experiments](./04_amostragem_e_experimentos.ipynb) | [PDF](./reference_materials/04_amostragem_e_experimentos.pdf) |
| [05 - Probability Fundamentals](./05_fundamentos_de_probabilidade.ipynb) | [PDF](./reference_materials/05_fundamentos_de_probabilidade.pdf) |
| [06 - Probability Distributions](./06_distribuicoes_de_probabilidade.ipynb) | [PDF](./reference_materials/06_distribuicoes_de_probabilidade.pdf) |
| [07 - Statistical Inference and Confidence Intervals](./07_inferencia_e_intervalos_de_confianca.ipynb) | [Guide](./reference_materials/07_inferencia_e_intervalos_de_confianca.pdf) · [Student’s t table](./reference_materials/tabela_t.pdf) — source and redistribution rights remain under review. |
| [08 - Hypothesis Testing](./08_testes_de_hipoteses.ipynb) | [PDF](./reference_materials/08_testes_de_hipoteses.pdf) |
| [09 - Bayesian Inference](./09_inferencia_bayesiana.ipynb) | [PDF](./reference_materials/09_inferencia_bayesiana.pdf) |
| [10 - Advanced Statistical Models](./10_modelos_estatisticos_avancados.ipynb) | [PDF](./reference_materials/10_modelos_estatisticos_avancados.pdf) |

> [!TIP]
> **Recommended Learning Path**
>
> 1. Configure the Python environment and verify the kernel; review the guides as you progress.
> 2. Summarize data and examine dispersion and relationships without confusing correlation with causality.
> 3. Simulate sampling and probability distributions; compare empirical results with theoretical expectations.
> 4. Construct confidence intervals, conduct hypothesis tests and distinguish statistical from practical significance; consider effect sizes and multiplicity where relevant.
> 5. Vary Bayesian priors and inspect model assumptions; compare AIC only for the same response, observations and comparable likelihoods.

<a id="dataset-provenance"></a>

#### Datasets

The `datasets/` directory contains two CSV inputs used by the notebooks and one archived historical CSV retained for provenance comparison. Dataset documentation **does not establish ownership, source integrity, or redistribution permission** where evidence is missing.

| Tracked file | Observations | Notebook uses | Source evidence and limitations |
|---|---:|---|---|
| [`candidatos_sinteticos.csv`](./datasets/candidatos_sinteticos.csv) | 24 fictional records | 01 and 02 | Independent synthetic teaching fixture, built with deterministic arithmetic rules without historical records. Does not represent real people or populations. |
| [`tx_desocupacao_estados_br_original.csv`](./datasets/tx_desocupacao_estados_br_original.csv) | 27 Brazilian federation units | Historical archive; not read by the current notebook 02 | Selected state-level rates match those explicitly reported for 2020 Q2 in [IBGE's PNAD Contínua report](https://agenciadenoticias.ibge.gov.br/agencia-noticias/2012-agencia-de-noticias/noticias/28700-desemprego-avanca-em-11-estados-no-2-trimestre-amapa-e-para-tem-queda). Full comparison against the official table, chain of custody and redistribution permission remain unverified in this audit. |
| [`tx_desocupacao_estados_br.csv`](./datasets/tx_desocupacao_estados_br.csv) | 27 federation units | 02 | Normalized copy of the preceding file: UTF-8 BOM removed, surrounding whitespace trimmed, and delimiter changed from semicolon to comma; historical rates remain unchanged. |

The unemployment summary describes the distribution of rates across 27 federation units. Its unweighted mean (approximately 13.44%) is not the national unemployment rate, which requires aggregation using the relevant labour-force denominators.

<details>
<summary><strong>Generated Outputs</strong></summary>

The final export sections write 24 CSV tables and 15 PNG figures. In the historical comparison, `10_comparacao_modelos.csv` received a scientific correction. In this revision, seven outputs of notebooks 01–02 were regenerated using the independent synthetic fixture; the unemployment output and other files were preserved. Browse the [output directory](./outputs/).

| Notebook | File | Format |
| :---: | --- | :---: |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_escolaridade_barras.png`](./outputs/01_escolaridade_barras.png) | PNG |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_escolaridade_pareto.csv`](./outputs/01_escolaridade_pareto.csv) | CSV |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_escolaridade_por_sexo.csv`](./outputs/01_escolaridade_por_sexo.csv) | CSV |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_frequencia_sexo.csv`](./outputs/01_frequencia_sexo.csv) | CSV |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_histograma_idades.png`](./outputs/01_histograma_idades.png) | PNG |
| [02](./02_estatistica_descritiva_e_dispersao.ipynb) | [`02_histograma_boxplot_idades.png`](./outputs/02_histograma_boxplot_idades.png) | PNG |
| [02](./02_estatistica_descritiva_e_dispersao.ipynb) | [`02_resumo_idades.csv`](./outputs/02_resumo_idades.csv) | CSV |
| [02](./02_estatistica_descritiva_e_dispersao.ipynb) | [`02_resumo_taxas_desocupacao.csv`](./outputs/02_resumo_taxas_desocupacao.csv) | CSV |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_ajuste_linear.csv`](./outputs/03_ajuste_linear.csv) | CSV |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_ajuste_linear.png`](./outputs/03_ajuste_linear.png) | PNG |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_correlacao_por_grupo.csv`](./outputs/03_correlacao_por_grupo.csv) | CSV |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_dados_sinteticos_correlacao.csv`](./outputs/03_dados_sinteticos_correlacao.csv) | CSV |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_dispersao_linear.png`](./outputs/03_dispersao_linear.png) | PNG |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_relacao_mono_nao_linear.png`](./outputs/03_relacao_mono_nao_linear.png) | PNG |
| [04](./04_amostragem_e_experimentos.ipynb) | [`04_comparativo_amostragem.csv`](./outputs/04_comparativo_amostragem.csv) | CSV |
| [04](./04_amostragem_e_experimentos.ipynb) | [`04_resumo_experimento.csv`](./outputs/04_resumo_experimento.csv) | CSV |
| [05](./05_fundamentos_de_probabilidade.ipynb) | [`05_exemplo_bayes.csv`](./outputs/05_exemplo_bayes.csv) | CSV |
| [05](./05_fundamentos_de_probabilidade.ipynb) | [`05_frequencia_acumulada_dado.png`](./outputs/05_frequencia_acumulada_dado.png) | PNG |
| [05](./05_fundamentos_de_probabilidade.ipynb) | [`05_probabilidades_eventos.csv`](./outputs/05_probabilidades_eventos.csv) | CSV |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_binomial.png`](./outputs/06_binomial.png) | PNG |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_lei_grandes_numeros.csv`](./outputs/06_lei_grandes_numeros.csv) | CSV |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_lei_grandes_numeros.png`](./outputs/06_lei_grandes_numeros.png) | PNG |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_normal.png`](./outputs/06_normal.png) | PNG |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_poisson.png`](./outputs/06_poisson.png) | PNG |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_probabilidades_modelos.csv`](./outputs/06_probabilidades_modelos.csv) | CSV |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_teorema_central_limite.png`](./outputs/06_teorema_central_limite.png) | PNG |
| [07](./07_inferencia_e_intervalos_de_confianca.ipynb) | [`07_distribuicao_bootstrap.png`](./outputs/07_distribuicao_bootstrap.png) | PNG |
| [07](./07_inferencia_e_intervalos_de_confianca.ipynb) | [`07_medias_bootstrap.csv`](./outputs/07_medias_bootstrap.csv) | CSV |
| [07](./07_inferencia_e_intervalos_de_confianca.ipynb) | [`07_resumo_intervalos.csv`](./outputs/07_resumo_intervalos.csv) | CSV |
| [08](./08_testes_de_hipoteses.ipynb) | [`08_correcao_multiplos_testes.csv`](./outputs/08_correcao_multiplos_testes.csv) | CSV |
| [08](./08_testes_de_hipoteses.ipynb) | [`08_frequencias_esperadas.csv`](./outputs/08_frequencias_esperadas.csv) | CSV |
| [08](./08_testes_de_hipoteses.ipynb) | [`08_resumo_testes.csv`](./outputs/08_resumo_testes.csv) | CSV |
| [08](./08_testes_de_hipoteses.ipynb) | [`08_tabela_contingencia_observada.csv`](./outputs/08_tabela_contingencia_observada.csv) | CSV |
| [09](./09_inferencia_bayesiana.ipynb) | [`09_comparacao_posterior.csv`](./outputs/09_comparacao_posterior.csv) | CSV |
| [09](./09_inferencia_bayesiana.ipynb) | [`09_prior_posterior_beta.png`](./outputs/09_prior_posterior_beta.png) | PNG |
| [09](./09_inferencia_bayesiana.ipynb) | [`09_sensibilidade_prior.csv`](./outputs/09_sensibilidade_prior.csv) | CSV |
| [10](./10_modelos_estatisticos_avancados.ipynb) | [`10_comparacao_modelos.csv`](./outputs/10_comparacao_modelos.csv) | CSV |
| [10](./10_modelos_estatisticos_avancados.ipynb) | [`10_diagnostico_poisson.csv`](./outputs/10_diagnostico_poisson.csv) | CSV |
| [10](./10_modelos_estatisticos_avancados.ipynb) | [`10_diagnostico_residuos_poisson.png`](./outputs/10_diagnostico_residuos_poisson.png) | PNG |

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

```text
03_statistics/
├── 01_fundamentos_e_organizacao_de_dados.ipynb
├── 02_estatistica_descritiva_e_dispersao.ipynb
├── 03_correlacao_e_relacoes_entre_variaveis.ipynb
├── 04_amostragem_e_experimentos.ipynb
├── 05_fundamentos_de_probabilidade.ipynb
├── 06_distribuicoes_de_probabilidade.ipynb
├── 07_inferencia_e_intervalos_de_confianca.ipynb
├── 08_testes_de_hipoteses.ipynb
├── 09_inferencia_bayesiana.ipynb
├── 10_modelos_estatisticos_avancados.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   ├── candidatos_sinteticos.csv
│   ├── tx_desocupacao_estados_br.csv
│   └── tx_desocupacao_estados_br_original.csv
├── outputs/
│   ├── 01_escolaridade_barras.png
│   ├── 01_escolaridade_pareto.csv
│   ├── 01_escolaridade_por_sexo.csv
│   ├── 01_frequencia_sexo.csv
│   ├── 01_histograma_idades.png
│   ├── 02_histograma_boxplot_idades.png
│   ├── 02_resumo_idades.csv
│   ├── 02_resumo_taxas_desocupacao.csv
│   ├── 03_ajuste_linear.csv
│   ├── 03_ajuste_linear.png
│   ├── 03_correlacao_por_grupo.csv
│   ├── 03_dados_sinteticos_correlacao.csv
│   ├── 03_dispersao_linear.png
│   ├── 03_relacao_mono_nao_linear.png
│   ├── 04_comparativo_amostragem.csv
│   ├── 04_resumo_experimento.csv
│   ├── 05_exemplo_bayes.csv
│   ├── 05_frequencia_acumulada_dado.png
│   ├── 05_probabilidades_eventos.csv
│   ├── 06_binomial.png
│   ├── 06_lei_grandes_numeros.csv
│   ├── 06_lei_grandes_numeros.png
│   ├── 06_normal.png
│   ├── 06_poisson.png
│   ├── 06_probabilidades_modelos.csv
│   ├── 06_teorema_central_limite.png
│   ├── 07_distribuicao_bootstrap.png
│   ├── 07_medias_bootstrap.csv
│   ├── 07_resumo_intervalos.csv
│   ├── 08_correcao_multiplos_testes.csv
│   ├── 08_frequencias_esperadas.csv
│   ├── 08_resumo_testes.csv
│   ├── 08_tabela_contingencia_observada.csv
│   ├── 09_comparacao_posterior.csv
│   ├── 09_prior_posterior_beta.png
│   ├── 09_sensibilidade_prior.csv
│   ├── 10_comparacao_modelos.csv
│   ├── 10_diagnostico_poisson.csv
│   └── 10_diagnostico_residuos_poisson.png
└── reference_materials/
    ├── 01_fundamentos_e_organizacao_de_dados.pdf
    ├── 02_estatistica_descritiva_e_dispersao.pdf
    ├── 03_correlacao_e_relacoes_entre_variaveis.pdf
    ├── 04_amostragem_e_experimentos.pdf
    ├── 05_fundamentos_de_probabilidade.pdf
    ├── 06_distribuicoes_de_probabilidade.pdf
    ├── 07_inferencia_e_intervalos_de_confianca.pdf
    ├── 08_testes_de_hipoteses.pdf
    ├── 09_inferencia_bayesiana.pdf
    ├── 10_modelos_estatisticos_avancados.pdf
    └── tabela_t.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| OpenIntro Statistics (4th ed.) | Diez, Çetinkaya-Rundel & Barr | 2019 | [Online](https://www.openintro.org/book/os/index.php) |
| Think Stats (3rd ed.) | Allen B. Downey | 2025 | [Online](https://allendowney.github.io/ThinkStats/) |

#### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Think Bayes (2nd ed.) | Allen B. Downey | 2021 | [Online](https://allendowney.github.io/ThinkBayes2/) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programming and notebook development

> [`NumPy`](https://numpy.org/doc/stable/) · [`pandas`](https://pandas.pydata.org/docs/)
>
> Numerical computing and data analysis

> [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`Statsmodels`](https://www.statsmodels.org/stable/)
>
> Statistical inference and modeling

> [`Matplotlib`](https://matplotlib.org/stable/) · [`Pillow`](https://pillow.readthedocs.io/)
>
> Data visualization and PNG integrity checks

> [!NOTE]
> Python dependencies are listed in [`requirements.txt`](./requirements.txt). Additional tools and installation requirements are described in [Setup and Installation](#installation).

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
git sparse-checkout set 03_statistics
cd 03_statistics
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 03_statistics
cd 03_statistics
```

If you already cloned the full repository, simply open `03_statistics`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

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
python -m ipykernel install --user --name ds-03 --display-name "Data Science 03"
```

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

#### Historical validation results

The historical results below predate the current revisions. Re-run all ten notebooks to regenerate the outputs; the current execution and scientific checks must be confirmed separately. Export validation checks file names, CSV structure and PNG integrity before promotion; rollback covers ordinary replacement failures, not an atomic batch or abrupt interruption. The simple and deliberately selective samples both use sampling without replacement; the stratified example compares unweighted and population-share-weighted means. Selected CSV schemas identify statistical events, contrasts, simulation parameters and comparable model groups.

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 10/10 re-executed locally in JupyterLab |
| CSV results | **Passed** | 23 equivalent to baseline; 1 intentional scientific correction |
| PNG figures | **Passed** | 15/15 passed file checks |
| Repository checks | **Passed** | `git diff --check`; no personal paths found in sanitization |

*Recorded validation: November 16, 2026. Historical evidence, not a new execution audit.*

**Supplementary review, 13 December 2026:** 19 selected cells from 01–02 and two capture cells ran without stderr or errors; seven files were regenerated. Independent outputs, including PNAD, were preserved. Final export cells were not rerun and no new complete notebook run was performed.

The published notebooks contain 111 non-null execution counters across 113 code cells and no stored error outputs. The final export cells in notebooks 01 and 02 have no recorded execution counter. This static evidence does not establish a new complete run or validation of every current output.

The notebook metadata records Python 3.14.4. The dependency minimums do not constitute a locked environment, and the recorded Python version is not a minimum requirement or a guarantee of compatibility.

<details>
<summary><strong>Technical validation details</strong></summary>

The recorded output correction adds `tipo_resposta` to `10_comparacao_modelos.csv`. AIC values for count and binary responses must not be ranked together. The November 17 provenance review is documented under [Datasets](#dataset-provenance); the historical caveat inside notebook 02 remains unchanged.

Compare AIC only for models fitted to the same response and observations with comparable likelihoods. The negative-binomial example fixes alpha at 1.0; it is not a comparison with an estimated dispersion parameter. The logistic model belongs to a separate response group. A lower AIC does not establish out-of-sample performance or causality.

Frequentist confidence intervals describe long-run coverage under the assumed procedure; Bayesian credible intervals describe posterior probability conditional on the model and prior. The coverage simulation in notebook 07 is independent of its example sample; notebook 09 compares assumed synthetic posterior distributions.

Run the notebooks from `03_statistics/` and keep all files in `datasets/` unchanged. Examples write generated results to `outputs/`; do not overwrite input CSVs. The hashes below identify the **local archive snapshot checked for this documentation**; they are not official-source checksums.

| Local input | SHA-256 of archived bytes |
|---|---|
| `candidatos_sinteticos.csv` | `c6e249a3d335de0cd93e4721d1b96c689dc390917491432e1b4d28c266ae3c61` |
| `tx_desocupacao_estados_br_original.csv` | `1bbbec63b2b759efa1ce770dfafe4bdb672df71becbbba95027f77d72c665d59` |
| `tx_desocupacao_estados_br.csv` | `420d3f7f077f74dab0470fdc6f9d2b4d67f1e0152bb018781bab9d6c6eb692d0` |

Source rights and methodological limitations take precedence over convenience of access. See the repository’s [content-license scope](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#cc-by-nc-4-0).

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active Python environment:

```bash
python -m pip check
```

In an isolated working copy, start JupyterLab in `03_statistics/`, choose the appropriate kernel and use **Restart Kernel → Run All Cells**. Inspect assertions, tables, plots and exported files. Preserve the archived inputs and published outputs separately.

</details>

> [!CAUTION]
> Current candidate records are entirely fictional; provenance and rights of the former data remain unresolved. Do not interpret IBGE 2020 Q2 rates as current. Compare models only on compatible responses and likelihoods. See dataset usage conditions in License.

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

<details>
<summary><strong>Dataset Publication and Usage Rights</strong></summary>

- The historical CSVs were **already public** before this review. This document **does not independently authorize redistribution** of third-party content or apply repository MIT or CC BY-NC terms to external data.
- **Candidate records:** the independent synthetic fixture replaces the historical dependency in the published revision. The former data remain of unresolved provenance and rights; private preservation and possible presence in Git history do not grant redistribution permission.
- Candidate sex, age, education and employment-history fields are used only as **illustrative variables**, with no inference about real populations. No external population estimates or identifiable individual claims are supported.
- The IBGE figures refer to **2020 Q2**, not current unemployment. The source reference supports historical numerical comparability, not an unbroken provenance trail or a license for every archived derivative.

</details>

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
