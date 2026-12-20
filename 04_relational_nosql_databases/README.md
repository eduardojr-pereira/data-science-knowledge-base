<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Relational and NoSQL Databases

*Relational modeling, SQL, NoSQL, and optional live-database labs.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Study relational modeling, normalization, SQL queries and transactions before comparing NoSQL models, MongoDB document operations, replication and sharding concepts, and Cassandra data modeling with CQL. The core exercises run locally; separate optional laboratories connect to isolated database services to demonstrate selected operations, not production-scale distributed behavior.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents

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
> **Recommended Learning Path**
>
> 1. Configure the core environment; keep external database labs disabled for the initial run.
> 2. Study relational models and normalization, then execute local SQL queries and inspect their results.
> 3. Explore transaction rollback and compare relational and NoSQL design choices using the local exercises.
> 4. Compare document queries, aggregation, indexing, partition keys and CQL using the provided examples.
> 5. Consult guides; run optional labs only on verified isolated services, following the installation instructions.

#### Datasets

The local exercises use two illustrative input files.

| Dataset | Records | Purpose |
| --- | :---: | --- |
| [Sensor readings](./datasets/leituras_sensores.csv) | 72 | Relational tables and SQL queries |
| [Synthetic users](./datasets/usuarios_sinteticos.json) | 6 | Document-model exercises |

<details>
<summary><strong>Generated Outputs</strong></summary>

The ten CSVs are local core results; they are not evidence of the external-service laboratories. Browse the [output directory](./outputs/).

The rollback CSV records the local SQLite checks (72 rows before and after, complete state preserved and invalid transfer rejected). The sharding and Cassandra CSVs describe illustrative key choices and logical partitions, not distributed deployment measurements.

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

<details>
<summary><strong>Directory Structure</strong></summary>

```text
04_relational_nosql_databases/
├── 01_fundamentos_bancos_dados.ipynb
├── 02_modelagem_relacional_normalizacao.ipynb
├── 03_sql_fundamentos_consultas.ipynb
├── 04_sql_avancado_otimizacao.ipynb
├── 05_transacoes_postgresql.ipynb
├── 06_nosql_sistemas_distribuidos.ipynb
├── 07_mongodb_fundamentos_crud.ipynb
├── 08_mongodb_agregacoes_indices.ipynb
├── 09_mongodb_replicacao_sharding.ipynb
├── 10_cassandra_modelagem_cql.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   ├── leituras_sensores.csv
│   └── usuarios_sinteticos.json
├── infra/
│   ├── .env.example
│   ├── compose.yaml
│   └── lab_guard.py
├── outputs/
│   ├── 01_comparacao_modelos.csv
│   ├── 02_sensores_comodos.csv
│   ├── 03_temperatura_media_por_sensor.csv
│   ├── 04_ultima_leitura_por_sensor.csv
│   ├── 05_validacao_rollback.csv
│   ├── 06_comparacao_familias_nosql.csv
│   ├── 07_usuarios_sinteticos_resumo.csv
│   ├── 08_interesses_contagem_local.csv
│   ├── 09_avaliacao_chaves_sharding.csv
│   └── 10_particoes_logicas_exemplo.csv
├── reference_materials/
│   ├── 01_fundamentos_bancos_dados.pdf
│   ├── 02_modelagem_relacional_normalizacao.pdf
│   ├── 03_sql_fundamentos_consultas.pdf
│   ├── 04_sql_avancado_otimizacao.pdf
│   ├── 05_transacoes_postgresql.pdf
│   ├── 06_nosql_sistemas_distribuidos.pdf
│   ├── 07_mongodb_fundamentos_crud.pdf
│   ├── 08_mongodb_agregacoes_indices.pdf
│   ├── 09_mongodb_replicacao_sharding.pdf
│   └── 10_cassandra_modelagem_cql.pdf
└── sql/
    ├── 01_schema_sqlite.sql
    ├── 02_analises.sql
    ├── 03_postgres.sql
    └── 04_cassandra.cql
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Database Design (2nd ed.) | Adrienne Watt & Nelson Eng | 2014 | [Online](https://opentextbc.ca/dbdesign01/) |

#### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| PostgreSQL for Beginners | Luzanov, Rogov & Levshin | 2018 | [Online](https://postgrespro.com/media/2018/02/26/introbook_en_v4.pdf) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programming and notebook development

> [`SQLite`](https://www.sqlite.org/docs.html) · [`pandas`](https://pandas.pydata.org/docs/) · [`Matplotlib`](https://matplotlib.org/stable/)
>
> Local databases, tabular analysis and declared visualization support

> [`PostgreSQL`](https://www.postgresql.org/docs/) · [`MongoDB`](https://www.mongodb.com/docs/) · [`Apache Cassandra`](https://cassandra.apache.org/doc/latest/) · [`Docker Compose`](https://docs.docker.com/compose/)
>
> Optional external database laboratories

> [!NOTE]
> Core Python dependencies are declared in [`requirements.txt`](./requirements.txt). Optional drivers are documented there as comments and installed separately only for the selected lab. External database services remain optional. See [Setup and Installation](#installation).

<details>
<summary><strong>Additional References</strong></summary>

- [Python sqlite3 documentation](https://docs.python.org/3/library/sqlite3.html) · [Python 3.14 reference](https://docs.python.org/3.14/library/sqlite3.html)

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

> Optional live labs are disabled by default; use a dedicated disposable project only. The Windows virtual-environment instructions apply to the core notebooks, not to the live-lab procedure.

Run the steps in order. If you already have a compatible Python environment, activate it and skip creating `.venv`. Follow the option in step 1 that matches your existing checkout.

**1. Download only this area (Git 2.26 or later)**

On your first visit, use Sparse Checkout and Partial Clone to download this area's contents, retaining the root files and a shallow history (`--depth 1`, only the latest commit of the cloned branch). Consult historical references on GitHub; the stated Git minimum is functional, not a security recommendation:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 04_relational_nosql_databases
cd 04_relational_nosql_databases
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 04_relational_nosql_databases
cd 04_relational_nosql_databases
```

If you already cloned the full repository, simply open `04_relational_nosql_databases`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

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
python -m ipykernel install --user --name ds-04 --display-name "Data Science 04"
```

Optional additional installation: run only the driver command for the selected lab after checking platform compatibility and the pending lab security review:

```bash
python -m pip install "psycopg[binary]>=3.2,<4"  # PostgreSQL
```

```bash
python -m pip install "pymongo>=4.6,<5"  # MongoDB
```

```bash
python -m pip install "cassandra-driver>=3.29,<4"  # Cassandra
```

After installing the selected driver:

```bash
python -m pip check
```

> [!CAUTION]
> Never connect to shared or production databases. The following laboratories require verified isolation and explicit confirmation.

<details>
<summary><strong>Optional live-database labs</strong></summary>

Notebooks run local examples without external services by default. The optional labs require a local Docker Engine accessible at `/var/run/docker.sock`, Docker Compose and permission to inspect that daemon. Do not bypass the isolation guard on an incompatible platform. MongoDB and Cassandra in this Compose file do not configure authentication; loopback binding does not protect against other local processes. Use only a trusted disposable environment.

> [!CAUTION]
> The Compose file now pins PostgreSQL 16.16, MongoDB 7.0.50 and Cassandra 5.0.9 by immutable multi-platform index digests. On 14 December 2026, all three passed local Linux/AMD64 image identity, health, TCP connectivity, synthetic CRUD and cleanup tests, with isolation checks using an administrative Docker transport. No notebook live branch was executed in this round. The native unprivileged Python guard remained blocked by Docker socket permissions; the image layers have not undergone a vulnerability scan. Keep live labs disabled until these remaining security and access conditions are resolved and the native guard can verify isolation. Do not run JupyterLab as root or bypass the guard. The commands below document the procedure, not authorization to execute it.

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

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

#### Validation

Current local revision: 10 notebooks and 75 code cells executed in the `kb-env` kernel, with no recorded errors. Of the 10 CSV exports, eight were preserved and two changed as intended (rollback and sharding). The local run kept live services disabled. A subsequent incremental run verified the changed safeguards and recovery paths on isolated real PostgreSQL, MongoDB and Cassandra services. Historical results are distinguished below. The 14 December 2026 infrastructure-only tests passed for all three pinned images; they do not extend the historical notebook execution claims or establish a vulnerability-free image.

The published notebooks contain execution counters for all 75 code cells and no stored error outputs. This is static evidence and does not independently establish execution of optional live branches.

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

The earlier editorial review corrected and validated ten Technical Guides. The PostgreSQL notebook uses a temporary table and rolls back changes; the standalone SQL script is a separate persistent example. MongoDB notebooks 07–08 create uniquely named persistent lab collections; notebook 09 only inspects the server. Cassandra creates a dedicated persistent keyspace. On acknowledged creation followed by failure, the code attempts cleanup only of that object. Inspect ambiguous creation or failed cleanup manually; successful objects remain for inspection.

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

