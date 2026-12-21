<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Relational & NoSQL Databases

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*Relational modeling, SQL queries and transactions, document databases and distributed data models with MongoDB and Cassandra.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Database Fundamentals](./01_fundamentos_bancos_dados.ipynb) | [PDF](./reference_materials/01_fundamentos_bancos_dados.pdf) |
| [02 - Relational Modeling and Normalization](./02_modelagem_relacional_normalizacao.ipynb) | [PDF](./reference_materials/02_modelagem_relacional_normalizacao.pdf) |
| [03 - SQL Fundamentals and Queries](./03_sql_fundamentos_consultas.ipynb) | [PDF](./reference_materials/03_sql_fundamentos_consultas.pdf) |
| [04 - Advanced SQL and Optimization](./04_sql_avancado_otimizacao.ipynb) | [PDF](./reference_materials/04_sql_avancado_otimizacao.pdf) |
| [05 - Transactions and PostgreSQL](./05_transacoes_postgresql.ipynb) | [PDF](./reference_materials/05_transacoes_postgresql.pdf) |
| [06 - NoSQL and Distributed Systems](./06_nosql_sistemas_distribuidos.ipynb) | [PDF](./reference_materials/06_nosql_sistemas_distribuidos.pdf) |
| [07 - MongoDB Fundamentals and CRUD](./07_mongodb_fundamentos_crud.ipynb) | [PDF](./reference_materials/07_mongodb_fundamentos_crud.pdf) |
| [08 - MongoDB Aggregations and Indexes](./08_mongodb_agregacoes_indices.ipynb) | [PDF](./reference_materials/08_mongodb_agregacoes_indices.pdf) |
| [09 - MongoDB Replication and Sharding](./09_mongodb_replicacao_sharding.ipynb) | [PDF](./reference_materials/09_mongodb_replicacao_sharding.pdf) |
| [10 - Cassandra Data Modeling and CQL](./10_cassandra_modelagem_cql.ipynb) | [PDF](./reference_materials/10_cassandra_modelagem_cql.pdf) |

> [!TIP]
> **Suggested study sequence**
>
> 1. Set up the core environment and study relational modeling and normalization. Keep external database labs disabled.
> 2. Run local SQL queries, explore optimization and inspect the results.
> 3. Explore transactions and rollback, comparing relational and NoSQL design choices.
> 4. Practice document queries, CRUD, aggregation and indexing.
> 5. Compare replication and sharding concepts, partition keys and Cassandra data modeling with CQL. Use the technical guides throughout. Optional labs remain subject to the conditions under Setup and Installation.

#### Datasets and Outputs

The local exercises use two illustrative input files.

| Dataset | Records | Purpose |
| --- | :---: | --- |
| [Sensor readings](./datasets/leituras_sensores.csv) | 72 | Relational tables and SQL queries |
| [Synthetic users](./datasets/usuarios_sinteticos.json) | 6 | Document-model exercises |

<details>
<summary><strong>Generated outputs</strong></summary>

The ten CSV files contain results from the local exercises, not evidence of external-service labs. Browse the [output directory](./outputs/).

The rollback CSV records the SQLite checks: 72 rows before and after, complete state preserved and an invalid transfer rejected. The sharding and Cassandra examples illustrate key choices and logical partitions, not measurements from a distributed deployment.

| Notebook | File | Format |
| :---: | --- | :---: |
| [01](./01_fundamentos_bancos_dados.ipynb) | [`01_comparacao_modelos.csv`](./outputs/01_comparacao_modelos.csv) | CSV |
| [02](./02_modelagem_relacional_normalizacao.ipynb) | [`02_sensores_comodos.csv`](./outputs/02_sensores_comodos.csv) | CSV |
| [03](./03_sql_fundamentos_consultas.ipynb) | [`03_temperatura_media_por_sensor.csv`](./outputs/03_temperatura_media_por_sensor.csv) | CSV |
| [04](./04_sql_avancado_otimizacao.ipynb) | [`04_ultima_leitura_por_sensor.csv`](./outputs/04_ultima_leitura_por_sensor.csv) | CSV |
| [05](./05_transacoes_postgresql.ipynb) | [`05_validacao_rollback.csv`](./outputs/05_validacao_rollback.csv) | CSV |
| [06](./06_nosql_sistemas_distribuidos.ipynb) | [`06_comparacao_familias_nosql.csv`](./outputs/06_comparacao_familias_nosql.csv) | CSV |
| [07](./07_mongodb_fundamentos_crud.ipynb) | [`07_usuarios_sinteticos_resumo.csv`](./outputs/07_usuarios_sinteticos_resumo.csv) | CSV |
| [08](./08_mongodb_agregacoes_indices.ipynb) | [`08_interesses_contagem_local.csv`](./outputs/08_interesses_contagem_local.csv) | CSV |
| [09](./09_mongodb_replicacao_sharding.ipynb) | [`09_avaliacao_chaves_sharding.csv`](./outputs/09_avaliacao_chaves_sharding.csv) | CSV |
| [10](./10_cassandra_modelagem_cql.ipynb) | [`10_particoes_logicas_exemplo.csv`](./outputs/10_particoes_logicas_exemplo.csv) | CSV |

</details>

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Database Design (2nd ed.) | Adrienne Watt & Nelson Eng | 2014 | [Online](https://opentextbc.ca/dbdesign01/) |

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| PostgreSQL for Beginners | Luzanov, Rogov & Levshin | 2018 | [Online](https://postgrespro.com/media/2018/02/26/introbook_en_v4.pdf) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Data Visualization | [Matplotlib](https://matplotlib.org/stable/) |
| Local Database | [SQLite](https://www.sqlite.org/docs.html) |
| Relational Database (optional lab) | [PostgreSQL](https://www.postgresql.org/docs/) |
| Document Database (optional lab) | [MongoDB](https://www.mongodb.com/docs/) |
| Wide-Column Database (optional lab) | [Apache Cassandra](https://cassandra.apache.org/doc/latest/) |
| Lab Infrastructure (optional) | [Docker Compose](https://docs.docker.com/compose/) |

Core dependencies, including declared Matplotlib visualization support, are listed in [`requirements.txt`](./requirements.txt). Optional drivers are documented as comments and installed separately for the selected lab only when authorized. See [Setup and Installation](#installation) for restrictions on external services.

#### Additional References

- [Python sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html) · [Python 3.14 reference](https://docs.python.org/3.14/library/sqlite3.html)

---

<a id="installation"></a>

### Setup and Installation

> [!CAUTION]
> Optional live labs are disabled by default; use a dedicated disposable project only. The Windows virtual-environment instructions apply to the core notebooks, not to the live-lab procedure.

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 04_relational_nosql_databases
cd 04_relational_nosql_databases
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 04_relational_nosql_databases
cd 04_relational_nosql_databases
```

**Full clone.** Open `04_relational_nosql_databases` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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
python -m ipykernel install --user --name ds-04 --display-name "Data Science 04"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

> [!CAUTION]
> Never connect to shared or production databases. The following laboratories require verified isolation and explicit confirmation.

<details>
<summary><strong>Optional live-database labs</strong></summary>

Notebooks run local examples without external services by default. The optional labs require a local Docker Engine accessible at `/var/run/docker.sock`, Docker Compose and permission to inspect that daemon. Do not bypass the isolation guard on an incompatible platform. MongoDB and Cassandra in this Compose file do not configure authentication; loopback binding does not protect against other local processes. Use only a trusted disposable environment.

> [!CAUTION]
> The Compose file now pins PostgreSQL 16.16, MongoDB 7.0.50 and Cassandra 5.0.9 by immutable multi-platform index digests. On 14 December 2026, all three passed local Linux/AMD64 image identity, health, TCP connectivity, synthetic CRUD and cleanup tests, with isolation checks using an administrative Docker transport. No notebook live branch was executed in this round. The native unprivileged Python guard remained blocked by Docker socket permissions; the image layers have not undergone a vulnerability scan. Keep live labs disabled until these remaining security and access conditions are resolved and the native guard can verify isolation. Do not run JupyterLab as root or bypass the guard. The commands below document the procedure, not authorization to execute it.

**Optional drivers**

Only after the pending security and native-access conditions above are resolved, and after checking platform compatibility, install only the driver for the selected lab.

```bash
python -m pip install "psycopg[binary]>=3.2,<4"  # PostgreSQL
```

```bash
python -m pip install "pymongo>=4.6,<5"  # MongoDB
```

```bash
python -m pip install "cassandra-driver>=3.29,<4"  # Cassandra
```

After installing that driver, check the environment:

```bash
python -m pip check
```

Only after the remaining security and native-access conditions are resolved, in a **verified, isolated study environment** (never a shared or production database), use the selected installed driver and start **one service at a time** from the `04_relational_nosql_databases/` directory:

```bash
# PostgreSQL: configure POSTGRES_USER, POSTGRES_DB and POSTGRES_PASSWORD before up.
export EP04_LAB_PROJECT="ep04-lab-$(python -c 'import secrets; print(secrets.token_hex(4))')"
docker --host unix:///var/run/docker.sock compose -p "$EP04_LAB_PROJECT" -f infra/compose.yaml --profile postgres up -d
# Replace postgres with mongo or cassandra to run the corresponding lab.
```

For PostgreSQL, export `POSTGRES_USER`, `POSTGRES_DB` and a user-chosen strong `POSTGRES_PASSWORD` in the shell that starts Compose and JupyterLab. The example `.env` file is a template, not a kernel configuration. Do not commit credentials. Use a fresh unique hexadecimal project suffix for each disposable lab; do not reuse existing volumes. Check that the selected port is available and that the network and volumes are dedicated. Wait until the selected service is healthy and verify isolation before starting a new JupyterLab process with the explicit opt-in below, keeping `EP04_LAB_PROJECT` exported in the same shell. The guard checks local Docker metadata, image, health, network, port and volumes; it does not establish every stored row’s provenance. On failure, do not connect.

```bash
RUN_LIVE_DB=1 EP04_LAB_CONFIRM=SIM python -m jupyterlab
```

To shut down the selected service without deleting its data volume, run:

```bash
docker --host unix:///var/run/docker.sock compose -p "$EP04_LAB_PROJECT" -f infra/compose.yaml --profile postgres down
# Change the profile to mongo or cassandra as appropriate; do not add -v.
```

Volumes and successfully created persistent objects remain after shutdown; do not reuse the project for another lab.

The standalone scripts are reference examples, not the guarded notebook transactions. `sql/03_postgres.sql` commits a transfer in a persistent table and is not idempotent; do not rerun it to reset balances. `sql/04_cassandra.cql` creates a persistent named keyspace and tables. Run either only after the remaining infrastructure security and access conditions are resolved and explicit isolation checks are completed in a dedicated disposable database; do not execute them automatically during core validation.

A MongoDB `ping` proves neither replica-set election nor sharding; PostgreSQL isolation tests require concurrent sessions; Cassandra `SimpleStrategy` with replication factor 1 is a single-node illustration, not a production deployment. Review the [documented lab limitations](#validation) before relying on these experiments.

</details>

---

<a id="validation"></a>

### Testing and Validation

#### Validation Results

The validation record distinguishes four scopes:

- **Local exercises:** 10 notebooks and 75 code cells ran in the `kb-env` kernel without recorded errors, with live services disabled. Eight of the 10 CSV files were preserved; two changed as intended (rollback and sharding).
- **Historical labs:** recorded PostgreSQL, MongoDB and Cassandra tests, with the limitations in the table below.
- **Incremental labs:** later tests checked the revised safeguards and recovery paths on isolated real PostgreSQL, MongoDB and Cassandra services.
- **Infrastructure:** on December 14, 2026, tests passed for all three pinned images. These infrastructure-only tests did not extend the historical notebook execution claims or establish that the images were free of vulnerabilities.

The published notebooks contain execution records for all 75 code cells and no stored error outputs. These records alone do not establish execution of the optional live branches.

| Verification | Status | Result |
| --- | :---: | --- |
| Core notebook execution (current revision) | **Passed** | 10/10 notebooks; 75 code cells; no errors |
| Core CSV exports (current revision) | **Passed** | 8 preserved; 2 expected changes (rollback and sharding) |
| PostgreSQL (05) (historical) | **Passed** | Connection, CHECK, SAVEPOINT, transfer and rollback; temporary table, no COMMIT |
| MongoDB (07–08) (historical) | **Passed** | CRUD, aggregation, compound index and query-plan inspection |
| MongoDB topology (09) (historical) | **Passed** | Inspection only; standalone server |
| Cassandra (10) (historical) | **Passed** | Single-node lab: dedicated keyspace, two tables, inserts and CQL queries |
| PostgreSQL (incremental) | **Passed** | Verified isolated target, temporary table, rollback and two SQL executions; total balance conserved |
| MongoDB (incremental) | **Passed** | Positive/negative healthcheck, compensation after real writes, aggregation and index creation; no performance claim |
| Cassandra (incremental) | **Passed** | Single-node consistency ONE, C1/C2 content and order, compensation after real write |
| Disposable environments (incremental) | **Passed** | Three isolated projects cleaned up; historical container IDs and states preserved |

*Historical validation: November 17, 2026. Incremental validation: Python 3.14.4, Psycopg 3.3.10, PyMongo 4.20.3 and Cassandra Driver 3.30.1. Client-injected failures after real writes do not demonstrate physical network failures.*

<details>
<summary><strong>Technical validation details</strong></summary>

The previous editorial review corrected and validated ten technical guides.

- **PostgreSQL:** the notebook uses a temporary table and rolls back changes. The standalone SQL script is a separate persistent example.
- **MongoDB:** notebooks 07–08 create uniquely named persistent lab collections; notebook 09 only inspects the server.
- **Cassandra:** the lab creates a dedicated persistent keyspace.

If an acknowledged creation is followed by a failure, the code attempts to clean up only the newly created object. Ambiguous creation or failed cleanup requires manual inspection. Successfully created objects remain for inspection.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

For a core rerun, stop the dedicated live-lab JupyterLab session and launch a new server with `RUN_LIVE_DB`, `EP04_LAB_CONFIRM` and `EP04_LAB_PROJECT` unset. Keep live labs disabled. Changes in another shell do not modify the existing server environment.

```bash
unset RUN_LIVE_DB EP04_LAB_CONFIRM EP04_LAB_PROJECT
python -m jupyterlab
```

Check the active Python environment:

```bash
python -m pip check
```

In an isolated working copy, choose the appropriate kernel and **Restart Kernel → Run All Cells**. Inspect tables, plots and exported files.

</details>

> [!CAUTION]
> Author-run isolated tests do not establish independent reproduction, production performance or distributed fault tolerance. The MongoDB server was standalone (no live replica-set election or sharding); Cassandra ran on one node (no distributed replication or resilience demonstrated). Do not run live labs against shared or production databases.
