<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Big Data & Distributed Processing

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*From Big Data architectures and MapReduce to Apache Spark, data engineering, machine learning pipelines and stream processing.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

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
> **Suggested study sequence**
>
> 1. Study Big Data architectures, Hadoop, HDFS and MapReduce. Verify the three input files and their hashes, set up the core environment and consult the technical guides throughout.
> 2. Explore Apache Spark, RDDs, DataFrames and SQL; distinguish local MapReduce simulations from actual Spark API execution.
> 3. Study partitioning, shuffle, skew, ETL and data quality. Reproduce joins with explicit schemas and compare Spark and pandas invariants.
> 4. Explore machine learning pipelines and temporal evaluation; preserve training/test separation in the flight experiments, interpret the limited baseline and review credit-data governance.
> 5. Study Structured Streaming and the integrative example. Enable optional local Spark laboratories explicitly, check real subprocess success markers and distinguish local results from multi-node cluster behavior.

<a id="dataset-provenance"></a>

#### Datasets and Outputs

The three input files below are included in the published snapshot. Their recorded provenance and source-specific usage conditions remain applicable.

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

The credit notebook examines the structure of the local 690-row snapshot, including missing-value markers and historical labels. It does not interpret anonymized or coded attributes or train a model for operational credit decisions. Preserve the documented provenance gaps and source-specific terms, and require explicit review before any new redistribution.

| File | SHA-256 of local copy |
|---|---|
| `flights.csv` | `1c627a069e38eff38094abd6a5251820e37af77396048531f1664f5112b53f38` |
| `airports.csv` | `5eaf5da8a3a8417a0c8261599ea05813c28eb72976accfa23eec4fc4f192fe8c` |
| `crx_data.data` | `fff49bc186cbddb3ace7371d40d9fbbb3af4f126019c13ff3f562249b1454f4d` |

**Do not infer a license from a matching filename, schema, row count, or possible upstream project.** The repository's [MIT code license](../LICENSE.md#mit) and [CC BY-NC 4.0 content license](../LICENSE.md#cc-by-nc-4-0) do not automatically apply to third-party datasets.

</details>

<details>
<summary><strong>Generated outputs</strong></summary>

The three published CSV summaries use records matched to the CC0-licensed `pnwflights14` source.

| Notebook | File | Format |
| :---: | --- | :---: |
| [12](./12_ml_features_pipelines.ipynb) | [`12_avaliacao_temporal.csv`](./outputs/12_avaliacao_temporal.csv) | CSV |
| [13](./13_ml_classificacao.ipynb) | [`13_metricas_classificacao_temporal.csv`](./outputs/13_metricas_classificacao_temporal.csv) | CSV |
| [16](./16_estudo_integrador.ipynb) | [`16_resumo_distancia_por_companhia.csv`](./outputs/16_resumo_distancia_por_companhia.csv) | CSV |

The logistic regression achieves **balanced accuracy of 0.500**, **ROC AUC of approximately 0.552** and **average precision of approximately 0.174** (test prevalence approximately 0.159). These limited predictive results are retained as an educational example, not a production-ready classifier. The carrier summary covers all 10,000 local flight records. See [data provenance](#dataset-provenance) for the fixed upstream commit.

**Temporal evaluation.** The experiment includes flights with observed arrival delays, valid dates and valid features: 9,925 of 10,000 records (75 excluded). Training uses 7,538 records through September 30, 2014; testing uses 2,387 records from October 1, 2014. The target is `arr_delay > 15` minutes; the only predictors are `carrier`, `origin` and `distance`, with preprocessing fitted on the training data. This experiment does not evaluate cancellations or establish external validity.

**Integrity of Reviewed Results**

The three published CSVs were reproduced locally and reconciled in the recorded validation. They are derived results, not inputs. Review Git tracking and ignore rules before any new release:

| Published derived output | Records | SHA-256 |
|---|---:|---|
| [`12_avaliacao_temporal.csv`](./outputs/12_avaliacao_temporal.csv) | 2 | `8306dfc074fcfe91cbc7e1da68c1211a82ec573fd0b78ebc1c9b635987a02074` |
| [`13_metricas_classificacao_temporal.csv`](./outputs/13_metricas_classificacao_temporal.csv) | 2 | `8306dfc074fcfe91cbc7e1da68c1211a82ec573fd0b78ebc1c9b635987a02074` |
| [`16_resumo_distancia_por_companhia.csv`](./outputs/16_resumo_distancia_por_companhia.csv) | 11 carriers; 10,000 flights | `df5250feb324f5330970808c00cf44db579787349f91f062debbdd66884e632b` |

**Classification results.** Notebooks 12 and 13 export identical summaries of the same temporal experiment, not independent validations. At the evaluated decision rule, both logistic regression and the training-majority baseline classify all 2,387 test records as non-delayed (379 observed delays; positive-class recall 0). The slight gains in ROC AUC and average precision reflect score ranking, not improved classification at that decision rule.

**Carrier summary.** This descriptive aggregation covers all 10,000 local records across 11 carrier codes. Counts and mean distances were independently reconciled against the published input during the recorded static review. These checks do not establish sample representativeness or model performance.

</details>

<a id="rights"></a>

##### Dataset Usage and Publication Review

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

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Mining of Massive Datasets (3rd ed.) | Leskovec, Rajaraman & Ullman | 2020 | [Resources](https://ai.stanford.edu/~jure/teaching.html) |

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| CS246: Mining Massive Data Sets | Stanford University | — | [Course](https://web.stanford.edu/class/cs246/) |

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Database Management | [SQLite](https://www.sqlite.org/docs.html) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Distributed Computing Concepts | [Apache Hadoop](https://hadoop.apache.org/docs/) |
| Distributed Data Processing (optional) | [Apache Spark](https://spark.apache.org/docs/latest/), [PySpark](https://spark.apache.org/docs/latest/api/python/), [Spark 4.1.4](https://spark.apache.org/docs/4.1.4/), [PySpark 4.1.4](https://spark.apache.org/docs/4.1.4/api/python/getting_started/index.html) |

> [!NOTE]
> Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for additional tools and requirements.

PySpark 4.1.4 and Java 17 were used for optional local Spark laboratories; Hadoop/HDFS examples are conceptual rather than a real cluster deployment.

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 10_big_data_distributed_processing
cd 10_big_data_distributed_processing
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 10_big_data_distributed_processing
cd 10_big_data_distributed_processing
```

**Full clone.** Open `10_big_data_distributed_processing` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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
python -m ipykernel install --user --name ds-10 --display-name "Data Science 10"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

Optional additional installation (only for the corresponding labs; check platform compatibility):

```bash
python -m pip install "pyspark==4.1.4" "py4j==0.10.9.9"
python -m pip check
```

The single `requirements.txt` file installs the core dependencies. The optional Spark versions are recorded in its comments and in the command above. Spark execution requires a compatible Java installation.

**Before running the notebooks,** check the three files in `datasets/` and their hashes under [Provenance](#dataset-provenance). The published snapshot includes the three audited input copies. Verify their hashes and preserve the applicable release-review requirements.

<details>
<summary><strong>Optional real Spark laboratories</strong></summary>

**Recorded local Spark environment (Linux):** use the same trusted environment selected in the kernel. The recorded run used Python 3.14.4, Java 17, PySpark 4.1.4 and Py4J 0.10.9.9.

```bash
java -version
python -m pip check
export RUN_SPARK_LABS=1
export SPARK_LAB_PYTHON="$(python -c 'import sys; print(sys.executable)')"
export SPARK_LOCAL_IP=127.0.0.1
python -m jupyterlab
```

Select the kernel from that same environment and run only trusted notebooks. Check for the `SPARK_LAB_OK_NN` output marker: explicitly enabling the laboratories is not evidence of successful execution. The laboratories run locally (`local[2]`). Start a new JupyterLab server after setting the authorization variables. To return to core exercises, stop the dedicated server and start another from a shell without `RUN_SPARK_LABS`, `SPARK_LAB_PYTHON` and `SPARK_LOCAL_IP`. Changes in another shell do not affect the environment of an already running server.

```bash
unset RUN_SPARK_LABS SPARK_LAB_PYTHON SPARK_LOCAL_IP
python -m jupyterlab
```

</details>

---

<a id="validation"></a>

### Testing and Validation

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Local notebook execution | **Passed** | 16/16 · no pending code cells or recorded errors |
| Local Spark laboratories (actual execution) | **Passed** | 9/9 · 06–10, 12, 13, 15–16 |
| CSV export checks | **Passed** | 3/3 · 12, 13, 16 |

*Validation recorded on December 13, 2026: 16 independent programmatic kernels, 63 code cells, 87 saved outputs, nine Spark laboratories and three reconciled CSVs, with zero saved errors. Subsequent targeted formatting adjustments preserve the abstract syntax tree (AST) and saved outputs.*

#### Saved outputs and execution environment

The December 13 execution record reports 87 saved outputs. A subsequent static inspection of the published snapshot found 63 code cells with execution counters, 85 output objects, no stored error outputs and all nine saved Spark success markers.

**Pending reconciliation:** the difference of two outputs must be checked against the original receipts and counting convention. The static inspection is not a new execution, and the later `lbfgs` update remains a targeted check.

<details>
<summary><strong>Technical validation details</strong></summary>

**Recorded environment.** Python 3.14.4, JupyterLab 4.6.7, ipykernel 7.4.0, Java 17.0.21.1, PySpark 4.1.4 and Py4J 0.10.9.9. A clean installation and manual kernel invocation were not demonstrated. Historical JVM/Hadoop/BLAS warnings and the warning about unencrypted kernel TCP transport were retained.

**Targeted solver update.** A later compatibility check replaced the deprecated `liblinear` solver with `lbfgs`, retaining the temporal split and features. All 2,387 test classifications were unchanged, while probabilities and ranking metrics differed slightly. The two classification CSVs and notebook previews were updated from the targeted computation; neither the export cells nor the full notebooks were rerun.

**Scope and limitations.** These records do not establish cluster scalability, multi-node fault tolerance, persistent streaming recovery or predictive generalization. Exercises and extensions were reviewed editorially, not run independently.

**Local Spark experiments.** These checks demonstrate API behavior and selected invariants. Notebook 08 checks the schema example for all 10,000 rows and an illustrative test fixture. Notebook 09 compares joins using the first 300 flight rows and a fixture. The Spark ML examples in notebooks 12 and 13 use separate synthetic data, not the temporal flight classifier. `local[2]` does not establish scalability or fault tolerance across multiple nodes.

**Structured Streaming.** The optional example reads four synthetic JSON events and checks three aggregates by window/event using an `availableNow` trigger, `complete` mode, an in-memory sink and a temporary checkpoint. It does not validate late arrivals across batches, persistent recovery or end-to-end exactly-once guarantees.

In a fresh environment, select the appropriate kernel and use **Restart Kernel → Run All Cells**. The optional Spark laboratories emit `SPARK_LAB_OK_NN` only after the actual subprocess succeeds.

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
