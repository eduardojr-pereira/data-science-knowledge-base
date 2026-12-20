<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Big Data and Distributed Processing

*A hands-on learning path from MapReduce and data engineering to Spark, streaming and reproducible machine learning.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Study distributed-data concepts, Hadoop/HDFS and MapReduce simulations, then work with Spark architecture, RDDs, DataFrames, SQL, partitioning, ETL, machine-learning pipelines and streaming concepts. The core notebooks run locally; optional Spark laboratories execute actual APIs on a single machine. Flight and credit examples emphasize data quality, temporal evaluation and governance rather than production-scale performance.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Big Data Foundations and Architecture](./01_fundamentos_big_data.ipynb) | [PDF](./reference_materials/01_fundamentos_big_data.pdf) |
| [02 - Hadoop, HDFS, and Data Locality](./02_hdfs_hadoop.ipynb) | [PDF](./reference_materials/02_hdfs_hadoop.pdf) |
| [03 - MapReduce: Map, Shuffle, Reduce](./03_mapreduce_fundamentos.ipynb) | [PDF](./reference_materials/03_mapreduce_fundamentos.pdf) |
| [04 - MapReduce Applied to Flights](./04_mapreduce_voos.ipynb) | [PDF](./reference_materials/04_mapreduce_voos.pdf) |
| [05 - TF-IDF and MapReduce](./05_tfidf_mapreduce.ipynb) | [PDF](./reference_materials/05_tfidf_mapreduce.pdf) |
| [06 - Apache Spark Architecture](./06_spark_arquitetura.ipynb) | [PDF](./reference_materials/06_spark_arquitetura.pdf) |
| [07 - Spark RDD](./07_spark_rdd.ipynb) | [PDF](./reference_materials/07_spark_rdd.pdf) |
| [08 - DataFrames and Explicit Schemas](./08_dataframes_esquemas.ipynb) | [PDF](./reference_materials/08_dataframes_esquemas.pdf) |
| [09 - Spark SQL and Joins](./09_spark_sql_joins.ipynb) | [PDF](./reference_materials/09_spark_sql_joins.pdf) |
| [10 - Partitioning, Shuffle, and Data Skew](./10_particionamento_shuffle.ipynb) | [PDF](./reference_materials/10_particionamento_shuffle.pdf) |
| [11 - ETL and Data Quality](./11_etl_qualidade.ipynb) | [PDF](./reference_materials/11_etl_qualidade.pdf) |
| [12 - Features and Machine-Learning Pipelines](./12_ml_features_pipelines.ipynb) | [PDF](./reference_materials/12_ml_features_pipelines.pdf) |
| [13 - Classification and Evaluation](./13_ml_classificacao.ipynb) | [PDF](./reference_materials/13_ml_classificacao.pdf) |
| [14 - Credit Data and Governance](./14_dados_credito_governanca.ipynb) | [PDF](./reference_materials/14_dados_credito_governanca.pdf) |
| [15 - Structured Streaming Concepts](./15_spark_streaming_conceitos.ipynb) | [PDF](./reference_materials/15_spark_streaming_conceitos.pdf) |
| [16 - Integrative Case Study](./16_estudo_integrador.ipynb) | [PDF](./reference_materials/16_estudo_integrador.pdf) |

> [!TIP]
> **Recommended Learning Path**
>
> 1. Verify the three input files and their hashes; configure the core environment and consult the guides.
> 2. Compare local MapReduce simulations, RDDs and DataFrames; explain partitioning, shuffle and skew.
> 3. Reproduce ETL and joins with explicit schemas and compare Spark and pandas invariants.
> 4. Preserve temporal train/test separation in the flight experiments; interpret the weak baseline and credit-data governance limits.
> 5. Activate the optional Spark environment deliberately; verify real subprocess markers and distinguish local results from multi-node cluster behavior.

<a id="dataset-provenance"></a>

#### Datasets

The three input files below are tracked in the published snapshot. Their recorded provenance and source-specific license conditions remain applicable.

| Dataset | Notebooks | Rows × columns | Source and license |
|---|---|---|---|
| [`flights.csv`](./datasets/flights.csv) | 01, 04, 08–13, 16 | 10,000 × 16 | Chester Ismay, [pnwflights14, commit 0a122d9](https://github.com/ismayc/pnwflights14/tree/0a122d90c17075aad22ecedfade7d581310e0fcc); [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [`airports.csv`](./datasets/airports.csv) | 09 | 1,397 × 7 | OpenFlights, via Hadley Wickham, [nycflights13 0.1](https://cran.r-project.org/src/contrib/Archive/nycflights13/nycflights13_0.1.tar.gz); [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) and [DbCL 1.0](https://opendatacommons.org/licenses/dbcl/1-0/) |
| [`crx_data.data`](./datasets/crx_data.data) | 14 | 690 × 16 | Quinlan, J. R. (1987), [Credit Approval, UCI](https://doi.org/10.24432/C5FS30); [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

<details>
<summary><strong>Provenance and integrity</strong></summary>

- **Flights:** the November 19, 2026 audit matched all 10,000 records, including duplicate multiplicities, against the 162,049 records in the fixed upstream source. The [`DESCRIPTION` at that commit](https://github.com/ismayc/pnwflights14/blob/0a122d90c17075aad22ecedfade7d581310e0fcc/DESCRIPTION) declares CC0 according to the audit record; the original sampling method is unknown. The November 24 copy matches the audited hash.
- **Airports:** the historical package published July 22, 2014 declares CC0 and identifies [OpenFlights](https://openflights.org/data.php) as the source downloaded June 27, 2014. Full comparison of `airports.rda` with the CSV on November 24, 2026: 1,397 rows, seven columns, 9,779 values, four decimal-rounding differences below 1e-10 and no substantive differences. The CSV represents the historical database; to preserve upstream terms, redistribution adopts ODbL/DbCL (currently declared by OpenFlights). The complete intermediate chain of custody is unknown. Historical data, not a current airport directory.
- **Credit:** J. R. Quinlan, [Credit Approval, UCI](https://doi.org/10.24432/C5FS30), CC BY 4.0. The renamed local file was validated for schema, 690 records and 16 fields; full upstream byte identity was not demonstrated in this remediation. The exercise is educational and does not support real credit decisions. The source licence requires attribution and indication of changes where applicable; the review does not establish new redistribution clearance for the local copy.

The credit notebook profiles the structural contract of the local 690-row snapshot, including missing-value markers and historical labels; it does not infer the semantic meaning of anonymized/coded attributes or train an operational credit-decision model. Keep provenance gaps and source-specific terms visible, and require explicit review for new redistribution.

| File | SHA-256 of local copy |
|---|---|
| `flights.csv` | `1c627a069e38eff38094abd6a5251820e37af77396048531f1664f5112b53f38` |
| `airports.csv` | `5eaf5da8a3a8417a0c8261599ea05813c28eb72976accfa23eec4fc4f192fe8c` |
| `crx_data.data` | `fff49bc186cbddb3ace7371d40d9fbbb3af4f126019c13ff3f562249b1454f4d` |

**Do not infer a license from a matching filename, schema, row count, or possible upstream project.** The repository's [MIT code license](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#mit) and [CC BY-NC 4.0 content license](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#cc-by-nc-4-0) do not automatically apply to third-party datasets.

</details>

<details>
<summary><strong>Generated Outputs</strong></summary>

Three published CSV summaries use source records matched to the CC0-licensed `pnwflights14` dataset.

| Notebook | File | Format |
| :---: | --- | :---: |
| [12](./12_ml_features_pipelines.ipynb) | [`12_avaliacao_temporal.csv`](./outputs/12_avaliacao_temporal.csv) | CSV |
| [13](./13_ml_classificacao.ipynb) | [`13_metricas_classificacao_temporal.csv`](./outputs/13_metricas_classificacao_temporal.csv) | CSV |
| [16](./16_estudo_integrador.ipynb) | [`16_resumo_distancia_por_companhia.csv`](./outputs/16_resumo_distancia_por_companhia.csv) | CSV |

The logistic-regression model has **balanced accuracy 0.500**, **ROC AUC approximately 0.552**, and **average precision approximately 0.174** (test prevalence approximately 0.159). These weak predictive results are retained as a transparent teaching example, **not** a production-ready classifier. The carrier summary accounts for all 10,000 local flight records. See [data provenance](#dataset-provenance) for the fixed upstream commit.

The temporal experiment conditions on flights with observed arrival delay, valid dates and features: 9,925 of 10,000 rows (75 excluded). Training uses 7,538 records through September 30, 2014; testing uses 2,387 records from October 1, 2014. The target is arr_delay > 15 minutes; only carrier, origin and distance are predictors, with preprocessing fitted on training data. This does not evaluate cancellations or establish external validity.

**Reviewed Output Integrity**

The three published CSVs were reproduced locally and reconciled in the recorded validation; they are not inputs. Review Git tracking and ignore rules before any new release:

| Published derived output | Records | SHA-256 |
|---|---:|---|
| [`12_avaliacao_temporal.csv`](./outputs/12_avaliacao_temporal.csv) | 2 | `8306dfc074fcfe91cbc7e1da68c1211a82ec573fd0b78ebc1c9b635987a02074` |
| [`13_metricas_classificacao_temporal.csv`](./outputs/13_metricas_classificacao_temporal.csv) | 2 | `8306dfc074fcfe91cbc7e1da68c1211a82ec573fd0b78ebc1c9b635987a02074` |
| [`16_resumo_distancia_por_companhia.csv`](./outputs/16_resumo_distancia_por_companhia.csv) | 11 carriers; 10,000 flights | `df5250feb324f5330970808c00cf44db579787349f91f062debbdd66884e632b` |

Notebooks 12 and 13 export identical summaries of the same temporal experiment, not independent validations. Both the logistic regression and the training-majority baseline classify all 2,387 test records as non-delayed at the evaluated decision rule (379 observed delays; positive-class recall 0). The slight ROC AUC and average-precision gains concern score ranking, not improved classification at that rule.

The carrier summary is a descriptive aggregation of all 10,000 local records across 11 carrier codes. Counts and mean distances were independently reconciled against the published input in the recorded static review; this does not establish sampling representativeness or model performance.

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

```text
10_big_data_distributed_processing/
├── 01_fundamentos_big_data.ipynb
├── 02_hdfs_hadoop.ipynb
├── 03_mapreduce_fundamentos.ipynb
├── 04_mapreduce_voos.ipynb
├── 05_tfidf_mapreduce.ipynb
├── 06_spark_arquitetura.ipynb
├── 07_spark_rdd.ipynb
├── 08_dataframes_esquemas.ipynb
├── 09_spark_sql_joins.ipynb
├── 10_particionamento_shuffle.ipynb
├── 11_etl_qualidade.ipynb
├── 12_ml_features_pipelines.ipynb
├── 13_ml_classificacao.ipynb
├── 14_dados_credito_governanca.ipynb
├── 15_spark_streaming_conceitos.ipynb
├── 16_estudo_integrador.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   ├── airports.csv
│   ├── crx_data.data
│   └── flights.csv
├── outputs/
│   ├── 12_avaliacao_temporal.csv
│   ├── 13_metricas_classificacao_temporal.csv
│   └── 16_resumo_distancia_por_companhia.csv
└── reference_materials/
    ├── 01_fundamentos_big_data.pdf
    ├── 02_hdfs_hadoop.pdf
    ├── 03_mapreduce_fundamentos.pdf
    ├── 04_mapreduce_voos.pdf
    ├── 05_tfidf_mapreduce.pdf
    ├── 06_spark_arquitetura.pdf
    ├── 07_spark_rdd.pdf
    ├── 08_dataframes_esquemas.pdf
    ├── 09_spark_sql_joins.pdf
    ├── 10_particionamento_shuffle.pdf
    ├── 11_etl_qualidade.pdf
    ├── 12_ml_features_pipelines.pdf
    ├── 13_ml_classificacao.pdf
    ├── 14_dados_credito_governanca.pdf
    ├── 15_spark_streaming_conceitos.pdf
    └── 16_estudo_integrador.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Mining of Massive Datasets (3rd ed.) | Leskovec, Rajaraman & Ullman | 2020 | [Resources](https://ai.stanford.edu/~jure/teaching.html) |

#### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| CS246: Mining Massive Data Sets | Stanford University | — | [Course](https://web.stanford.edu/class/cs246/) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programming and notebook development

> [`NumPy`](https://numpy.org/doc/stable/) · [`pandas`](https://pandas.pydata.org/docs/) · [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`scikit-learn`](https://scikit-learn.org/stable/) · [`SQLite`](https://www.sqlite.org/docs.html)
>
> Data processing and modeling

> [`Apache Hadoop`](https://hadoop.apache.org/docs/)
>
> Distributed computing concepts

> [`Apache Spark`](https://spark.apache.org/docs/latest/) · [`PySpark`](https://spark.apache.org/docs/latest/api/python/) · [Spark 4.1.4](https://spark.apache.org/docs/4.1.4/) · [PySpark 4.1.4](https://spark.apache.org/docs/4.1.4/api/python/getting_started/index.html)
>
> Optional local Spark laboratories

> [!NOTE]
> Python dependencies are listed in [`requirements.txt`](./requirements.txt). Additional tools and installation requirements are described in [Setup and Installation](#installation).

PySpark 4.1.4 and Java 17 were used for optional local Spark laboratories; Hadoop/HDFS examples are conceptual rather than a real cluster deployment.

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
git sparse-checkout set 10_big_data_distributed_processing
cd 10_big_data_distributed_processing
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 10_big_data_distributed_processing
cd 10_big_data_distributed_processing
```

If you already cloned the full repository, simply open `10_big_data_distributed_processing`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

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
python -m ipykernel install --user --name ds-10 --display-name "Data Science 10"
```

Optional additional installation (only for the corresponding labs; check platform compatibility):

```bash
python -m pip install "pyspark==4.1.4" "py4j==0.10.9.9"
python -m pip check
```

The single requirements.txt installs the core; optional Spark versions are recorded in comments and in the command above. Spark execution requires compatible Java.

**Before running the notebooks**, check the three files in `datasets/` and their hashes in [Provenance](#dataset-provenance). The published snapshot includes the three audited input copies; verify their hashes and preserve the applicable release-review requirements.

<details>
<summary><strong>Optional real Spark laboratories</strong></summary>

**Optional real Spark labs (Linux):** use the same trusted environment selected in the kernel (Python 3.14.4, Java 17, PySpark 4.1.4 and Py4J 0.10.9.9 in the recorded run).

```bash
java -version
python -m pip check
export RUN_SPARK_LABS=1
export SPARK_LAB_PYTHON="$(python -c 'import sys; print(sys.executable)')"
export SPARK_LOCAL_IP=127.0.0.1
python -m jupyterlab
```

Select the kernel from that same environment. Run trusted notebooks only. Check the `SPARK_LAB_OK_NN` output marker; opt-in alone does not establish success. Labs run locally (`local[2]`). Start a new JupyterLab server after setting the opt-in variables. To return to the core mode, stop the dedicated server and launch a new one from a shell without `RUN_SPARK_LABS`, `SPARK_LAB_PYTHON` and `SPARK_LOCAL_IP`. Changing another shell does not modify an existing server environment.

```bash
unset RUN_SPARK_LABS SPARK_LAB_PYTHON SPARK_LOCAL_IP
python -m jupyterlab
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

#### Validation results

| Verification | Status | Result |
| --- | :---: | --- |
| Local notebook execution | **Passed** | 16/16 · no pending code cells or recorded errors |
| Real local Spark laboratories | **Passed** | 9/9 · 06–10, 12, 13, 15–16 |
| CSV export checks | **Passed** | 3/3 · 12, 13, 16 |

*Recorded local validation: December 13, 2026. 16 independent programmatic kernels, 63 code cells, 87 saved outputs, nine Spark labs and three reconciled CSVs; zero saved errors. Subsequent focal formatting preserves AST and outputs.*

The December 13 execution record reports 87 saved outputs. A subsequent static inspection of the published snapshot found 63 code cells with execution counters, 85 output objects, no stored error outputs and all nine stored Spark success markers. Reconcile the output-count difference against the original receipts and counting convention. This inspection is not a new execution; the later lbfgs update remains a targeted check.

<details>
<summary><strong>Technical validation details</strong></summary>

Recorded environment: Python 3.14.4, JupyterLab 4.6.7, ipykernel 7.4.0, Java 17.0.21.1, PySpark 4.1.4 and Py4J 0.10.9.9. No clean installation or manual kernel invocation was demonstrated. Historical JVM/Hadoop/BLAS and unencrypted kernel TCP transport warnings were retained. A subsequent targeted compatibility check replaced the deprecated liblinear solver with lbfgs, keeping the temporal split and features unchanged. All 2,387 test classifications were unchanged; probabilities and ranking metrics differed slightly. The two classification CSVs and notebook previews were updated from the targeted computation; export cells and the full notebooks were not rerun. No cluster scalability, multi-node failure tolerance, persistent streaming recovery or predictive generalization is inferred. Exercises and extensions were reviewed editorially, not each run independently.

The local Spark checks are bounded API and invariant demonstrations. Notebook 08 checks the full 10,000-row schema example and a fixture; notebook 09 compares joins on the first 300 flight rows and a fixture. Spark ML examples in notebooks 12 and 13 use separate synthetic data, not the temporal flight classifier. `local[2]` does not establish multi-node scalability or fault tolerance.

The optional Structured Streaming example reads four synthetic JSON events, checks three window/event aggregates, uses an availableNow trigger, complete mode, an in-memory sink and a temporary checkpoint. It does not validate late arrivals across batches, persistent recovery or end-to-end exactly-once guarantees.

When using a fresh environment, choose the correct kernel and run **Restart Kernel → Run All Cells**. The optional Spark labs produce an explicit `SPARK_LAB_OK_NN` marker only after the real subprocess succeeds.

#### Data Integrity and Git Protection

The root [`.gitignore`](../.gitignore) and Git tracking state must be checked before release. The three required inputs are tracked in the published snapshot. From the area directory, verify their hashes:

```bash
sha256sum datasets/flights.csv datasets/airports.csv datasets/crx_data.data
```

As a cross-platform alternative, run the following in the active Python environment:

```bash
python -c "import hashlib, sys; from pathlib import Path; print('\n'.join(f'{hashlib.sha256(Path(path).read_bytes()).hexdigest()} {path}' for path in sys.argv[1:]))" datasets/flights.csv datasets/airports.csv datasets/crx_data.data
```

Compare with the provenance table; do not use `git add -f` to bypass other exclusions.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active environment with `python -m pip check`. Reproduce in an isolated copy of the area, preserving relative paths and filenames. Select the appropriate kernel and restart it before running all cells; follow the installation instructions for optional labs. The export cells may replace individual CSVs; verify the new outputs against the recorded hashes and metrics before considering any publication. Individual replacement does not provide a transaction across all three files. Document differences.

</details>

> [!CAUTION]
> Local Spark execution does not certify multi-node fault tolerance, production streaming or predictive generalization. The credit dataset is educational and must not be used for real credit decisions.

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

**Data licenses:** `flights.csv`: CC0 1.0, source Chester Ismay; `crx_data.data`: Credit Approval by J. R. Quinlan (1987), UCI, CC BY 4.0, renamed local file; upstream byte identity not demonstrated; `airports.csv`: data © OpenFlights, via Hadley Wickham’s nycflights13 0.1, [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) for the database and [DbCL 1.0](https://opendatacommons.org/licenses/dbcl/1-0/) for contents. Retain attribution and applicable share-alike terms for derivative databases; produced works must carry required attribution. See the sources and full license texts linked in [Provenance](#dataset-provenance). The repository’s author-owned licenses do not replace these terms.



<details>
<summary><strong>Publication Review Checklist</strong></summary>

Before any local dataset or derivative is approved for a public commit, document and verify:

- **Provenance:** original publisher, exact download URL, acquisition date, version, and chain of custody.
- **Integrity:** schema, record counts, hashes or record-level comparison where feasible, and all local transformations.
- **Rights:** dataset-specific license/terms, attribution requirements, redistribution and commercial-use restrictions, and rights to transformed copies.
- **Privacy and suitability:** personal or location-related fields, especially street addresses, plus any necessary redaction or exclusion.
- **Reproducibility:** exact filenames, expected columns, preprocessing steps, environment, and a test with the intended public inputs.
- **Approval:** an explicit publication decision and corresponding updates to this register and `.gitignore` (if publication is authorized).

**Historical record of November 24, 2026:** prior publication decision retained as history. The December 13 remediation does not authorize a new commit or redistribution; rights and Git status require release review. Current Git tracking does not establish redistribution rights or authorize new commits or releases.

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
