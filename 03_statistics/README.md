<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Statistics

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*From descriptive statistics and probability to statistical inference, Bayesian methods and advanced statistical modeling.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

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
> **Suggested study sequence**
>
> 1. Set up Python and check the kernel. Organize data and explore descriptive measures, dispersion and relationships; correlation does not imply causation.
> 2. Study sampling, experiments and probability distributions. Use simulations to compare empirical and theoretical results.
> 3. Construct confidence intervals and test hypotheses. Distinguish statistical from practical significance, considering effect sizes and multiple tests where relevant.
> 4. Explore Bayesian inference and the influence of prior distributions.
> 5. Fit statistical models, including Poisson and logistic regression, and assess their assumptions and limitations. Compare AIC only for the same response and observations with comparable likelihoods. Consult the technical guides throughout.

<a id="dataset-provenance"></a>

#### Datasets and Outputs

The `datasets/` directory contains two CSV files used by the notebooks and one historical CSV kept as a reference for provenance. Where evidence is missing, this documentation **does not establish ownership, source integrity or permission to redistribute**.

| Tracked file | Observations | Notebook uses | Source evidence and limitations |
|---|---:|---|---|
| [`candidatos_sinteticos.csv`](./datasets/candidatos_sinteticos.csv) | 24 fictional records | 01 and 02 | Independent synthetic teaching fixture, built with deterministic arithmetic rules without historical records. Does not represent real people or populations. |
| [`tx_desocupacao_estados_br_original.csv`](./datasets/tx_desocupacao_estados_br_original.csv) | 27 Brazilian federation units | Historical archive; not read by the current notebook 02 | Selected state-level rates match those explicitly reported for 2020 Q2 in [IBGE's PNAD Contínua report](https://agenciadenoticias.ibge.gov.br/agencia-noticias/2012-agencia-de-noticias/noticias/28700-desemprego-avanca-em-11-estados-no-2-trimestre-amapa-e-para-tem-queda). Full comparison against the official table, chain of custody and redistribution permission remain unverified in this audit. |
| [`tx_desocupacao_estados_br.csv`](./datasets/tx_desocupacao_estados_br.csv) | 27 federation units | 02 | Normalized copy of the preceding file: UTF-8 BOM removed, surrounding whitespace trimmed, and delimiter changed from semicolon to comma; historical rates remain unchanged. |

The unemployment summary describes the distribution of rates across 27 federation units. Its unweighted mean (approximately 13.44%) is not the national unemployment rate, which requires aggregation using the relevant labour-force denominators.

<a id="rights"></a>

<details>
<summary><strong>Dataset provenance and usage rights</strong></summary>

- The historical CSVs were **already public** before this review. This document **does not independently authorize redistribution** of third-party content or apply repository MIT or CC BY-NC terms to external data.
- **Candidate records:** the independent synthetic fixture replaces the historical dependency in the published revision. The former data remain of unresolved provenance and rights; private preservation and possible presence in Git history do not grant redistribution permission.
- Candidate sex, age, education and employment-history fields are used only as **illustrative variables**, with no inference about real populations. No external population estimates or identifiable individual claims are supported.
- The IBGE figures refer to **2020 Q2**, not current unemployment. The source reference supports historical numerical comparability, not an unbroken provenance trail or a license for every archived derivative.

Run the notebooks from `03_statistics/` and keep all files in `datasets/` unchanged. Examples write generated results to `outputs/`; do not overwrite input CSVs. The hashes below identify the **local archive snapshot checked for this documentation**; they are not official-source checksums.

| Local input | SHA-256 of archived bytes |
|---|---|
| `candidatos_sinteticos.csv` | `c6e249a3d335de0cd93e4721d1b96c689dc390917491432e1b4d28c266ae3c61` |
| `tx_desocupacao_estados_br_original.csv` | `1bbbec63b2b759efa1ce770dfafe4bdb672df71becbbba95027f77d72c665d59` |
| `tx_desocupacao_estados_br.csv` | `420d3f7f077f74dab0470fdc6f9d2b4d67f1e0152bb018781bab9d6c6eb692d0` |

Source rights and methodological limitations take precedence over convenience of access. See the repository’s [content-license scope](../LICENSE.md#cc-by-nc-4-0).

</details>

<details>
<summary><strong>Generated outputs</strong></summary>

The notebook export sections generate 24 CSV tables and 15 PNG figures. The historical comparison recorded a scientific correction to `10_comparacao_modelos.csv`. A later targeted review regenerated seven files from notebooks 01–02 using the independent synthetic dataset, preserving the unemployment results and all other files. Browse the [output directory](./outputs/).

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

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| OpenIntro Statistics (4th ed.) | Diez, Çetinkaya-Rundel & Barr | 2019 | [Online](https://www.openintro.org/book/os/index.php) |
| Think Stats (3rd ed.) | Allen B. Downey | 2025 | [Online](https://allendowney.github.io/ThinkStats/) |

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Think Bayes (2nd ed.) | Allen B. Downey | 2021 | [Online](https://allendowney.github.io/ThinkBayes2/) |

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Statistical Inference and Modeling | [SciPy](https://docs.scipy.org/doc/scipy/), [Statsmodels](https://www.statsmodels.org/stable/) |
| Data Visualization | [Matplotlib](https://matplotlib.org/stable/) |
| Image Processing | [Pillow](https://pillow.readthedocs.io/) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for additional tools. Pillow is used to check PNG integrity.

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 03_statistics
cd 03_statistics
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 03_statistics
cd 03_statistics
```

**Full clone.** Open `03_statistics` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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
python -m ipykernel install --user --name ds-03 --display-name "Data Science 03"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

---

<a id="validation"></a>

### Testing and Validation

#### Validation Results

The results below refer to a previous revision. Re-run all ten notebooks to regenerate the outputs and verify the current execution and scientific checks separately.

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 10/10 re-executed locally in JupyterLab |
| CSV results | **Passed** | 23 equivalent to baseline; 1 intentional scientific correction |
| PNG figures | **Passed** | 15/15 passed file checks |
| Repository checks | **Passed** | `git diff --check`; no personal paths found in sanitization |

*Validation recorded on November 16, 2026, for a previous revision. Results apply to that revision only.*

#### Recorded Notebook Execution

**Targeted review, December 13, 2026:** 19 selected cells from notebooks 01–02 and two capture cells ran without standard error output (stderr) or errors. Seven files were regenerated, and independent outputs, including PNAD results, were preserved. The final export cells were not rerun, and no complete notebook rerun took place.

The published notebooks contain execution records for 111 of 113 code cells and no stored error outputs. The final export cells in notebooks 01 and 02 have no recorded execution counter. These records do not establish a new complete run or validate every current output.

Notebook metadata records Python 3.14.4, but this is not a minimum Python requirement or a guarantee of compatibility. Minimum dependency versions do not define a fully pinned environment.

<details>
<summary><strong>Technical validation details</strong></summary>

**Model comparison.** The recorded correction adds `tipo_resposta` to `10_comparacao_modelos.csv` so AIC values for count and binary responses are not ranked together. The November 17 provenance review is documented under [Datasets and Outputs](#dataset-provenance); the historical caveat inside notebook 02 remains unchanged.

Compare AIC only for models fitted to the same response and observations with comparable likelihoods. The negative-binomial example fixes alpha at 1.0; it is not a comparison with an estimated dispersion parameter. The logistic model belongs to a separate response group. A lower AIC does not establish out-of-sample performance or causality.

**Statistical inference.** Frequentist confidence intervals describe long-run coverage under the assumed procedure; Bayesian credible intervals describe posterior probability conditional on the model and prior. The coverage simulation in notebook 07 is independent of its example sample; notebook 09 compares assumed synthetic posterior distributions.

**Sampling and experiments.** The simple and deliberately selective samples both use sampling without replacement. The stratified example compares unweighted means and means weighted by population shares. Selected CSV schemas identify statistical events, contrasts, simulation parameters and comparable model groups.

**Export validation.** The export routine checks file names, CSV structure and PNG integrity before replacing existing results. Rollback covers ordinary replacement failures, not atomic replacement of the entire batch or abrupt interruption.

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
> Candidate records are fictional; the former dataset's provenance and rights remain unresolved. IBGE rates refer to 2020 Q2, not the present. Compare models only on the same response and observations with comparable likelihoods. See the dataset usage conditions above.
