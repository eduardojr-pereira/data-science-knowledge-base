<a id="english"></a>

<div align="center">

# Validation

<p align="center"><a href="#portugues">Ler em português</a></p>

*Recorded validation evidence, execution environments and limitations across the 11 study areas.*

</div>

---

### Validation Scope

The 11 study areas currently cover 137 notebooks. The results come from runs on different dates and revisions. In each record, “current revision” refers to the version examined at the time.

<details>
<summary><strong>Results by study area</strong></summary>

- [00 — Supplementary Resources](#area-00)
- [01 — Python Programming](#area-01)
- [02 — Data Analysis & Visualization](#area-02)
- [03 — Statistics](#area-03)
- [04 — Relational & NoSQL Databases](#area-04)
- [05 — Machine Learning](#area-05)
- [06 — Natural Language Processing](#area-06)
- [07 — Deep Learning](#area-07)
- [08 — Image Analysis & Classification](#area-08)
- [09 — Recommender Systems](#area-09)
- [10 — Big Data & Distributed Processing](#area-10)

</details>

Each result applies to the check described. Inspecting saved outputs or testing selected cells covers only part of a full notebook run. The records identify which optional labs ran and which checks remain open.

---

### Reference Environment

The study areas report using Python 3.14.4. Package versions and kernels vary across areas and revisions. Check the relevant record and study area README before reproducing a result. Fresh installations and other platforms require separate verification.

The current architecture centralizes reference versions in [`constraints.txt`](./constraints.txt) and the common environment in [`requirements.txt`](./requirements.txt). Historical records below describe their original environments.

The [structural validation workflow](./.github/workflows/ci.yml) defines checks for notebook and PDF structure, Markdown and HTML, local paths and anchors, bilingual structure, manifests and source preservation. It does not execute notebooks, build PDFs or certify external availability. See the [contribution guide](./CONTRIBUTING.md#setup) for the validation environment. Describing the workflow does not establish a successful hosted run.

#### Dependency architecture validation — December 24, 2026

| Verification | Result |
| --- | --- |
| Notebook reproduction before the architecture change | 137/137 passed, including separately tested optional modes |
| Environment logging and initialization checks | 194/194 passed across 137 notebooks |
| Conventional dependency sufficiency | 61/61 notebooks passed in five independently installed study-area environments (00, 04, 06, 09, 10) |
| Removed direct declarations | Seven; SciPy remains transitive in areas 06 and 10 |

The reference platform is Linux x86_64 with Python 3.14.4. Specialized CPU environments were tested separately; this does not establish GPU or cross-platform compatibility. Constraints govern package resolution, not installation of every listed package.

The editorial link audit checked 92 distinct external URLs: 82 returned HTTP 200, nine returned other HTTP responses (403, 406 or 503), and one failed certificate verification. No HTTP 404 or 410 was observed. These results describe the audited snapshot before the OpenIntro and OpenCV URL adjustments; they do not certify subsequent availability or external anchors.

Saved scientific outputs retain their historical provenance. Newly added version-reporting cells identify the environment when executed; they do not retroactively identify the environment that produced earlier outputs. The 16 revised Big Data initialization cells also require execution to refresh their saved records. Validation runs were performed on copies, not by overwriting the published notebooks.

---

### Reproduction and Interpretation

Follow the [setup guide](./CONTRIBUTING.md#setup) and the instructions for your study area. Work in an isolated copy to preserve published files. Check the kernel and dependencies, then compare outputs and warnings with the recorded run. Enable optional labs only when authorized and after meeting their prerequisites.

> [!CAUTION]
> Successful execution, saved outputs and matching hashes do not establish scientific validity, independent reproduction, security or production readiness.

---

<a id="area-00"></a>

### 00 — Supplementary Resources

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 4/4 re-executed in local JupyterLab |
| Interactive widgets | **Passed** | Notebook 03 tested in local JupyterLab |
| Generated outputs | **Passed** | 6/6 files (5 CSV, 1 Parquet) |
| Data integrity and consistency | **Passed** | Dimensions, schemas, CSV/Parquet equivalence and sales aggregation checks |

*Validation recorded on November 16, 2026, for a previous revision. Results apply to that revision only. Notebooks 03 and 04 and their associated outputs have since been retired; the current area contains two notebooks.*

#### Recorded Notebook Execution

At the recorded revision, the four notebooks contained execution records for all 57 code cells and no stored error outputs. These records describe past runs; they do not constitute a new validation or guarantee the same results on other systems.

[Technical details and reproduction procedures](./00_supplementary_resources/README.md#validation)

---

<a id="area-01"></a>

### 01 — Python Programming

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 6/6 re-executed in local JupyterLab |
| Generated outputs | **Passed** | 10/10 audited (5 CSV, 5 Excel) |
| Historical comparison | **Passed** | 9 analytically equivalent files; 1 intentional change in `resultado.xlsx` |
| Output scan | **Passed** | No sensitive local paths identified in the recorded scan |

*Validation recorded on November 16, 2026, for a previous revision. Results apply to that revision only.*

#### Recorded Notebook Execution

The six published notebooks contain execution records for 201 code cells and no stored error outputs. These records describe past runs, not a new validation of the current revision.

Notebook metadata records Python 3.14.4, but this is not a minimum Python requirement or a guarantee of compatibility. Package versions are not fully pinned and may vary between installations.

[Technical details and reproduction procedures](./01_python_programming/README.md#validation)

---

<a id="area-02"></a>

### 02 — Data Analysis & Visualization

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 7/7 re-executed in JupyterLab (author-confirmed) |
| CSV audit | **Passed** | 3/3 equivalent to the prior Git revision |
| PNG and HTML files | **Passed** | PNG signature and 6 nonempty final HTML files checked |
| Output scan | **Passed** | No sensitive saved output detected in the recorded audit |
| Browser interactivity | **Pending** | File validation does not establish visual or interactive behavior in a new environment |

*Validation recorded on November 16, 2026, for a previous revision. Results apply to that revision only.*

#### Recorded Notebook Execution

The seven published notebooks contain execution records for all 95 code cells, with no stored error outputs. Saved export results document CSV, PNG and HTML checks. These records do not constitute a new validation; browser rendering, security and interactivity require separate verification.

Notebook metadata records Python 3.14.4, but this is not a minimum Python requirement or a guarantee of compatibility. Consult the requirements and recorded validation evidence when reproducing the examples.

**File check (`d12c6f4`).** Of the six final HTML exports, `altair_produtos.html` and `grafico_v2_cdn.html` load scripts from a CDN. The other four contain no external script tags. Browser rendering and interaction still require a separate check.

[Technical details and reproduction procedures](./02_data_analysis_visualization/README.md#validation)

---

<a id="area-03"></a>

### 03 — Statistics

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

**File check (`d12c6f4`).** All 27 rows in the normalized unemployment CSV match the archived copy after removing the byte order mark, trimming fields and converting delimiters. The candidate file contains 24 synthetic records. These checks establish consistency between repository files only. The historical source and redistribution questions remain open.

[Technical details and reproduction procedures](./03_statistics/README.md#validation)

---

<a id="area-04"></a>

### 04 — Relational & NoSQL Databases

#### Validation Results

The validation record distinguishes four scopes:

- **Local exercises:** 10 notebooks and 75 code cells ran in the `kb-env` kernel without recorded errors, with live services disabled. Eight of the 10 CSV files were preserved; two changed as intended (rollback and sharding).
- **Historical labs:** recorded PostgreSQL, MongoDB and Cassandra tests, with the limitations in the table below.
- **Incremental labs:** later tests checked the revised safeguards and recovery paths on isolated real PostgreSQL, MongoDB and Cassandra services.
- **Infrastructure:** on December 14, 2026, tests passed for all three pinned images. These infrastructure-only tests did not extend the historical notebook execution claims or establish that the images were free of vulnerabilities.

The published notebooks contain execution records for all 75 code cells and no stored error outputs. These records alone do not establish execution of the optional live branches.

| Verification | Status | Result |
| --- | :---: | --- |
| Core notebooks (current revision) | **Passed** | 10/10 notebooks; 75 code cells; no errors |
| Core CSVs (current revision) | **Passed** | 8 preserved; 2 expected changes (rollback and sharding) |
| PostgreSQL (05, historical) | **Passed** | Connection, CHECK, SAVEPOINT, transfer and rollback; temporary table, no COMMIT |
| MongoDB (07–08, historical) | **Passed** | CRUD, aggregation, compound index and query-plan inspection |
| MongoDB topology (09, historical) | **Passed** | Inspection only; standalone server |
| Cassandra (10, historical) | **Passed** | Single-node lab: dedicated keyspace, two tables, inserts and CQL queries |
| PostgreSQL (incremental) | **Passed** | Verified isolated target, temporary table, rollback and two SQL executions; total balance conserved |
| MongoDB (incremental) | **Passed** | Positive/negative healthcheck, compensation after real writes, aggregation and index creation; no performance claim |
| Cassandra (incremental) | **Passed** | Single-node consistency ONE, C1/C2 content and order, compensation after real write |
| Disposable environments (incremental) | **Passed** | Three isolated projects cleaned up; historical container IDs and states preserved |

*Historical validation: November 17, 2026. Incremental validation: Python 3.14.4, Psycopg 3.3.10, PyMongo 4.20.3 and Cassandra Driver 3.30.1. Client-injected failures after real writes do not demonstrate physical network failures.*

[Technical details and reproduction procedures](./04_relational_nosql_databases/README.md#validation)

---

<a id="area-05"></a>

### 05 — Machine Learning

#### Validation Results — R2

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 17/17 notebooks, 60 code cells — combined R1/R2 execution evidence; 3 notebooks re-executed in R2, 14 retain R1 evidence; no recorded errors (scikit-learn 1.10.0). |
| KNN CSV and K-Means PNG | **Passed** | Byte-identical to the historical artifacts |
| DBSCAN PNG | **Passed** | Regenerated; noise has an explicit marker and legend |

R2 updates the solver and regularization API for logistic regression, reports ARI denominators and expands exercise solutions. Only the three affected notebooks (03, 07 and 16) were rerun in the same environment, with no recorded errors or warnings. The other 14 retain R1 execution evidence. All ten supplementary test groups passed. The regenerated DBSCAN figure is pixel-identical to R1. These execution records and targeted tests do not establish external generalization.

**Recorded environment:** Python 3.14.4 (notebook metadata); scikit-learn 1.10.0, pandas 3.1.2 and NumPy 2.5.5 (saved output from notebook 17). These versions do not constitute a complete lockfile. Reproduce the results in an isolated working copy and compare outputs before replacing published files.

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 17/17 executed by an isolated Jupyter kernel |
| KNN comparison CSV | **Passed** | Numerically equivalent to the baseline |
| Clustering figures | **Passed** | 2/2 PNGs byte-identical to the baseline |

*Validation recorded on November 16, 2026, for an earlier revision. The R2 evidence is documented above; the regenerated DBSCAN figure differs from the historical artifact, even though it is pixel-identical to R1.*

[Technical details and reproduction procedures](./05_machine_learning/README.md#validation)

---

<a id="area-06"></a>

### 06 — Natural Language Processing

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 17/17 re-executed in an isolated local environment |
| CSV output audit | **Passed** | 3/3 matched the previous baseline |

*Validation recorded on November 16, 2026, for a previous revision. Results apply to that revision only.*

#### Recorded Environment and R1/R2 Evidence

**Environment check, December 12, 2026:** Python 3.14.4, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, NLTK 3.10.4, pandas 3.1.2, JupyterLab 4.6.7 and ipykernel 7.4.0; required imports, Snowball Stemmer and `pip check` passed. Optional spaCy/model and neural encoder were not provisioned.

**R1/R2 validation, December 12, 2026:**

| Verification | Status | Result |
| --- | :---: | --- |
| Saved notebook code cells | **Passed** | 17 notebooks, 43 code cells with sequential counters, nonempty outputs and no error outputs |
| Targeted functional tests | **Passed** | 18/18 groups in the local environment |
| Independent stdout replay | **Passed** | 18/18 cells in six affected notebooks; saved stdout matched |
| CSV round-trip and regression | **Passed** | 3/3 files reported byte-identical to the authenticated collection baseline and both local reproductions; no pre-collection hash available. |

During R2, 11 notebooks were preserved byte-for-byte from R1. The targeted tests and stdout replay in R2 produced no standard error output (stderr). The three CSV files have an authenticated collection baseline, but no pre-collection hash. Optional models, real-world generalization and clean-environment installation were not validated.

Static inspection confirms 43 sequential execution counters, nonempty saved outputs and no stored error outputs. These records do not independently establish manual kernel invocation or a new runtime test.

[Technical details and reproduction procedures](./06_natural_language_processing/README.md#validation)

---

<a id="area-07"></a>

### 07 — Deep Learning

#### Recorded full-scope evidence (December 12, 2026)

| Verification | Status | Result |
| --- | :---: | --- |
| Notebooks and code cells | **Passed** | 20/20 · 74/74 · `kb-env` kernel |
| Neural laboratories | **Passed** | 17 notebooks with actual CPU neural execution |
| Artifacts | **Passed within scope** | 9 hashes recorded; 8 files centrally verified; Joblib local hash only |
| CNN training history | **Passed** | 12 finite epochs after actual training; 100% on the bounded synthetic test |

*Validation recorded on December 12, 2026. Saved execution counters and outputs were checked against the source code and local reruns; they do not independently establish manual kernel invocation.*

#### Follow-up checks in the stable environment

On December 13, 2026, targeted regression tests covered 20 cells in 17 notebooks, along with checks of the shared environment described under Installation. This was not a new full execution or a clean-installation test.

[Technical details and reproduction procedures](./07_deep_learning/README.md#validation)

---

<a id="area-08"></a>

### 08 — Image Analysis & Classification

#### P36 validation — December 12–13, 2026

| Verification | Status | Result |
| --- | :---: | --- |
| Targeted functional and application controls | **Passed** | 20/20; seven diagnostic figures reviewed |
| CNN optional laboratory | **Passed** | CPU, 3,826 parameters, two epochs, 60/20 synthetic split; test accuracy 1.0 vs majority baseline 0.5 |
| ONNX optional laboratory | **Passed** | ONNX 1.23.2 / Runtime 1.32.0; CPU; maximum absolute error vs NumPy 0.0 |
| dlib optional laboratory | **Passed** | dlib 20.0.1, locally built from official source for Python 3.14.4 (CPU); one candidate on the sample image, zero on the blank control; no ground truth; optional execution remains disabled |

**Recorded environment and execution.** The results above apply to the earlier run in `~/kb-env` (Python 3.14.4, scikit-image 0.26.0, OpenCV 5.1.0, TensorFlow CPU 2.22.0-rc0 and Keras nightly). On December 13, 2026, all 16 notebooks (41 code cells) ran in separate local kernels without execution errors. The three optional laboratories also passed in separate copies with explicit authorization. Saved outputs correspond to the default runs, with optional execution disabled; optional results are documented separately.

The November results remain historical. These tests do not establish performance on real images, biometric accuracy, pretrained-model validation or successful clean or cross-platform installation. The PDFs were not reviewed in this stage.

**Local dlib build.** The dlib 20.0.1 wheel built locally from official source (CPU, no GUI) was verified by hash. Availability on other platforms has not been established. The core notebooks do not require this build, and there is no automatic installation.

**Stable environment update.** The earlier full run used prerelease versions. On December 13, 2026, the official `~/kb-env` adopted TensorFlow CPU 2.22.0, Keras 3.16.0, Protobuf 7.37.0 and wrapt 2.5.2. Targeted CNN and ONNX execution tests passed in the updated environment (synthetic accuracy 1.0 and arithmetic error 0.0). All 159 other distribution versions were preserved and `pip check` passed. The full 16-notebook run and the optional dlib evidence predate this update; the saved outputs were retained, not presented as a new full run.

**Saved execution records.** A subsequent static review found 41/41 saved execution counters across 16 notebooks, no stored error outputs and all three optional execution flags disabled. This inspection does not reproduce the optional tests or authenticate their original receipts.

#### Historical Validation — November 2026

| Verification | Status | Result |
| --- | :---: | --- |
| Main notebook execution | **Passed** | 16/16 · author local run, 14 Nov |
| Core revalidation | **Passed** | 16/16 · isolated copies; 02 and 11 rerun locally |
| Separate optional functional tests | **Passed** | 3/3 · dlib, TensorFlow, ONNX |
| Integrated optional laboratories | **Passed** | 13, 14, 15 · saved local results |

*Validation recorded in November 2026, following the initial review on November 14. These results describe earlier executions, not a new execution audit.*

**File check (`d12c6f4`).** All 41 code cells across 16 notebooks have saved execution counters. The dlib, CNN and ONNX flags are disabled. The stable environment checks covered CNN and ONNX only. The full run and dlib test belong to the earlier environment.

[Technical details and reproduction procedures](./08_image_analysis_classification/README.md#validation)

---

<a id="area-09"></a>

### 09 — Recommender Systems

#### Validation Results

| Verification | Status | Result |
| --- | :---: | --- |
| Independent Jupyter kernel execution | **Passed** | 16/16 notebooks · 103 code cells · 0 errors and 0 recorded stderr streams |
| Regenerated files | **Passed** | 32/32; 17 identical to historical files; 15 differences reconciled within the scope of the corrections |
| Manual JupyterLab UI execution | **Not verified** | Local programmatic execution; not equivalent to manual execution or a clean installation |
| Scientific review | **Partial** | Targeted tests and local reproduction; full PDF review deferred |

*Validation recorded on December 12, 2026 (Brazil time): Python 3.14.4, NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, scikit-learn 1.10.0, JupyterLab 4.6.7 and ipykernel 7.4.0. Results apply to the candidate revision, not the previously published version. Historical V4 records remain separately preserved.*

#### Published files and evaluation limits

The December 12 validation applies to the corrected candidate revision. A subsequent static review of the published snapshot found 16 notebooks with 103 non-null execution counters, no stored error outputs and no recorded stderr streams. This does not constitute a new execution or authenticate the original validation receipt. Establish the identity of the candidate and published snapshot before attributing the earlier run to the current files.

**File check (`d12c6f4`).** All 16 notebook files have identical Git blob IDs in `e964e87`, `789c68c` and `d12c6f4`. The 103 code cells have saved execution counters, with no saved errors or stderr streams. Linking these files to the December 12 run still requires the original candidate manifest.

[Technical details and reproduction procedures](./09_recommender_systems/README.md#validation)

---

<a id="area-10"></a>

### 10 — Big Data & Distributed Processing

**Targeted solver update.** A later compatibility check replaced the deprecated `liblinear` solver with `lbfgs`, retaining the temporal split and features. All 2,387 test classifications were unchanged, while probabilities and ranking metrics differed slightly. The two classification CSVs and notebook previews were updated from the targeted computation; the subsequent validation reproduced all three CSVs.

**Historical warnings.** The earlier recorded run retained JVM/Hadoop/BLAS warnings and a warning about unencrypted kernel TCP transport. These are historical observations, not a claim that the later validation reproduced them.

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

**File check (`d12c6f4`).** The 16 notebook files have identical Git blob IDs in `e964e87`, `789c68c` and `d12c6f4`. Summing the lengths of the code cells’ `outputs` arrays yields 85 objects in each revision. Nine are stderr streams. No object has type `error`. The historical count of 87 remains unresolved.

[Technical details and reproduction procedures](./10_big_data_distributed_processing/README.md#validation)

---

<a id="portugues"></a>

<div align="center">

# Validação

<p align="center"><a href="#english">Read in English</a></p>

*Evidências de validação, ambientes de execução registrados e limitações das 11 disciplinas.*

</div>

---

### Escopo da Validação

As 11 disciplinas reúnem atualmente 137 notebooks. Os resultados vieram de execuções em datas e revisões diferentes. Em cada registro, “revisão atual” indica a versão examinada na época.

<details>
<summary><strong>Resultados por disciplina</strong></summary>

- [00 — Recursos Complementares](#area-00-pt-br)
- [01 — Programação Python](#area-01-pt-br)
- [02 — Análise e Visualização de Dados](#area-02-pt-br)
- [03 — Estatística](#area-03-pt-br)
- [04 — Bancos de Dados Relacionais e NoSQL](#area-04-pt-br)
- [05 — Aprendizado de Máquina](#area-05-pt-br)
- [06 — Processamento de Linguagem Natural](#area-06-pt-br)
- [07 — Aprendizado Profundo](#area-07-pt-br)
- [08 — Análise e Classificação de Imagens](#area-08-pt-br)
- [09 — Sistemas de Recomendação](#area-09-pt-br)
- [10 — Big Data e Processamento Distribuído](#area-10-pt-br)

</details>

Cada resultado vale para a verificação descrita. Uma inspeção das saídas salvas ou um teste de células selecionadas cobre apenas parte do que uma execução completa avalia. Os registros indicam quais laboratórios opcionais foram executados e quais verificações seguem pendentes.

---

### Ambiente de Referência

As disciplinas registram o uso do Python 3.14.4. As versões dos pacotes e os kernels variam conforme a disciplina e a revisão. Antes de reproduzir um resultado, consulte o registro correspondente e o README da disciplina. A compatibilidade com uma instalação do zero ou em outra plataforma exige verificação própria.

A arquitetura atual centraliza as versões de referência em [`constraints.txt`](./constraints.txt) e o ambiente comum em [`requirements.txt`](./requirements.txt). Os registros históricos abaixo descrevem seus ambientes originais.

O [workflow de validação estrutural](./.github/workflows/ci.yml) prevê conferências de estrutura de notebooks e PDFs, Markdown e HTML, caminhos e âncoras locais, organização bilíngue, manifestos e preservação das fontes. Não executa notebooks, não gera PDFs nem certifica disponibilidade externa. Consulte o [guia de contribuição](./CONTRIBUTING.md#setup-pt-br) para o ambiente de validação. A descrição do workflow não comprova uma execução hospedada.

#### Validação da arquitetura de dependências — 24/12/2026

| Verificação | Resultado |
| --- | --- |
| Reprodução dos notebooks antes da mudança de arquitetura | 137/137 aprovados, incluindo modos opcionais testados separadamente |
| Verificações de registro de ambiente e inicialização | 194/194 aprovadas em 137 notebooks |
| Suficiência das dependências convencionais | 61/61 notebooks aprovados em cinco ambientes de disciplinas instalados independentemente (00, 04, 06, 09, 10) |
| Declarações diretas removidas | Sete; SciPy permanece transitivo nas disciplinas 06 e 10 |

A plataforma de referência é Linux x86_64 com Python 3.14.4. Os ambientes especializados em CPU foram testados separadamente; isso não comprova compatibilidade com GPU ou outras plataformas. As restrições governam a resolução de pacotes, sem instalar todos os pacotes listados.

A auditoria editorial de links verificou 92 URLs externas distintas: 82 retornaram HTTP 200, nove retornaram outras respostas HTTP (403, 406 ou 503) e uma apresentou falha na verificação do certificado. Não houve HTTP 404 ou 410. Esses resultados descrevem o recorte auditado antes dos ajustes nas URLs do OpenIntro e OpenCV; não certificam a disponibilidade posterior nem as âncoras externas.

As saídas científicas salvas preservam sua proveniência histórica. As novas células de registro de versões identificam o ambiente quando executadas, sem atribuir retroativamente esse ambiente às saídas anteriores. As 16 células de inicialização revisadas de Big Data também precisam ser executadas para atualizar seus registros salvos. As validações foram realizadas em cópias, sem sobrescrever os notebooks publicados.

---

### Reprodução e Interpretação

Siga o [guia de instalação](./CONTRIBUTING.md#setup-pt-br) e as instruções da disciplina. Trabalhe em uma cópia isolada e preserve os arquivos publicados. Confira o kernel e as dependências. Compare os resultados e avisos com o registro da execução. Ative laboratórios opcionais apenas com autorização e após cumprir os pré-requisitos.

> [!CAUTION]
> A execução bem-sucedida, os resultados salvos e a correspondência de hashes não comprovam validade científica, reprodução independente, segurança ou prontidão para produção.

---

<a id="area-00-pt-br"></a>

### 00 — Recursos Complementares

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 4/4 reexecutados no JupyterLab local |
| Widgets interativos | **Aprovado** | Notebook 03 testado no JupyterLab local |
| Resultados gerados | **Aprovado** | 6/6 arquivos (5 CSV, 1 Parquet) |
| Integridade e consistência dos dados | **Aprovado** | Dimensões, esquemas, equivalência CSV/Parquet e verificações das agregações de vendas |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão. Os notebooks 03 e 04 e suas respectivas saídas foram descontinuados; a disciplina atual contém dois notebooks.*

#### Registros de Execução dos Notebooks

Na revisão registrada, os quatro notebooks continham registros de execução das 57 células de código, sem saídas de erro armazenadas. São registros de execuções anteriores, não uma nova validação nem garantia dos mesmos resultados em outros sistemas.

[Detalhes técnicos e procedimentos de reprodução](./00_supplementary_resources/README.pt-BR.md#validation)

---

<a id="area-01-pt-br"></a>

### 01 — Programação Python

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 6/6 reexecutados no JupyterLab local |
| Resultados gerados | **Aprovado** | 10/10 auditados (5 CSV, 5 Excel) |
| Comparação histórica | **Aprovado** | 9 arquivos analiticamente equivalentes; 1 mudança intencional em `resultado.xlsx` |
| Inspeção das saídas | **Aprovado** | Nenhum caminho local sensível identificado na inspeção registrada |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Registros de Execução dos Notebooks

Os seis notebooks publicados contêm registros de execução de 201 células de código, sem saídas de erro armazenadas. São registros de execuções anteriores, não uma nova validação da revisão atual.

Os metadados dos notebooks registram Python 3.14.4, mas isso não estabelece uma versão mínima do Python nem garante compatibilidade. As versões dos pacotes não estão integralmente fixadas e podem variar entre instalações.

[Detalhes técnicos e procedimentos de reprodução](./01_python_programming/README.pt-BR.md#validation)

---

<a id="area-02-pt-br"></a>

### 02 — Análise e Visualização de Dados

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 7/7 reexecutados no JupyterLab (confirmado pelo autor) |
| Auditoria dos CSVs | **Aprovado** | 3/3 equivalentes à revisão anterior do Git |
| Arquivos PNG e HTML | **Aprovado** | Assinatura PNG e 6 HTMLs finais não vazios conferidos |
| Inspeção das saídas | **Aprovado** | Nenhuma saída sensível detectada na auditoria registrada |
| Interatividade no navegador | **Pendente** | A validação dos arquivos não comprova o comportamento visual ou interativo em outro ambiente |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Registros de Execução dos Notebooks

Os sete notebooks publicados contêm registros de execução das 95 células de código, sem saídas de erro armazenadas. Os resultados de exportação salvos documentam verificações de CSV, PNG e HTML. Esses registros não constituem uma nova validação; renderização no navegador, segurança e interatividade exigem verificação separada.

Os metadados dos notebooks registram Python 3.14.4, mas isso não estabelece uma versão mínima do Python nem garante compatibilidade. Consulte os requisitos e as evidências de validação registradas ao reproduzir os exemplos.

**Conferência dos arquivos (`d12c6f4`).** Dos seis arquivos HTML finais, `altair_produtos.html` e `grafico_v2_cdn.html` carregam scripts de uma CDN. Os outros quatro não têm tags de script com origem externa. A renderização e a interação ainda precisam ser testadas no navegador.

[Detalhes técnicos e procedimentos de reprodução](./02_data_analysis_visualization/README.pt-BR.md#validation)

---

<a id="area-03-pt-br"></a>

### 03 — Estatística

#### Resultados da Validação

Os resultados abaixo se referem a uma revisão anterior. Reexecute os dez notebooks para regenerar os resultados e confira separadamente a execução e as verificações científicas da revisão atual.

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 10/10 reexecutados localmente no JupyterLab |
| Resultados CSV | **Aprovado** | 23 equivalentes à referência; 1 correção científica intencional |
| Figuras PNG | **Aprovado** | 15/15 aprovadas na conferência de arquivos |
| Verificações do repositório | **Aprovado** | `git diff --check`; nenhum caminho pessoal encontrado na sanitização |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Registros de Execução dos Notebooks

**Revisão pontual de 13/12/2026:** 19 células selecionadas dos notebooks 01–02 e duas células auxiliares foram executadas sem mensagens na saída de erro (stderr) nem erros. Sete arquivos foram regenerados, e os resultados independentes, incluindo os da PNAD, foram preservados. As células finais de exportação não foram reexecutadas e não houve nova execução integral dos notebooks.

Os notebooks publicados contêm registros de execução em 111 das 113 células de código, sem saídas de erro armazenadas. As células finais de exportação dos notebooks 01 e 02 não têm contador de execução registrado. Esses registros não comprovam uma nova execução integral nem validam todos os resultados atuais.

Os metadados dos notebooks registram Python 3.14.4, mas isso não estabelece uma versão mínima do Python nem garante compatibilidade. As versões mínimas das dependências não fixam todas as versões do ambiente.

**Conferência dos arquivos (`d12c6f4`).** As 27 linhas do CSV de desocupação coincidem com a cópia arquivada após remover a marca de ordem de bytes, aparar espaços e converter os delimitadores. O arquivo de candidatos contém 24 registros sintéticos. A comparação confirma apenas a consistência entre os arquivos do repositório. Permanecem em aberto as questões de origem e redistribuição dos dados históricos.

[Detalhes técnicos e procedimentos de reprodução](./03_statistics/README.pt-BR.md#validation)

---

<a id="area-04-pt-br"></a>

### 04 — Bancos de Dados Relacionais e NoSQL

#### Resultados da Validação

Os registros de validação distinguem quatro escopos:

- **Exercícios locais:** 10 notebooks e 75 células de código executados no kernel `kb-env`, sem erros registrados e com os serviços externos desativados. Dos 10 arquivos CSV, oito foram preservados e dois foram atualizados conforme as correções de rollback e sharding.
- **Laboratórios históricos:** testes registrados de PostgreSQL, MongoDB e Cassandra, com as limitações descritas na tabela abaixo.
- **Laboratórios incrementais:** testes posteriores verificaram os mecanismos de proteção e recuperação revisados em serviços reais isolados de PostgreSQL, MongoDB e Cassandra.
- **Infraestrutura:** em 14/12/2026, os testes passaram nas três imagens fixadas. Esses testes de infraestrutura não ampliam as evidências históricas de execução dos notebooks nem comprovam que as imagens estão livres de vulnerabilidades.

Os notebooks publicados contêm registros de execução das 75 células de código, sem saídas de erro armazenadas. Esses registros, por si só, não comprovam a execução dos laboratórios opcionais.

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Notebooks principais (revisão atual) | **Aprovado** | 10/10 notebooks; 75 células de código; nenhum erro |
| CSVs principais (revisão atual) | **Aprovado** | 8 preservadas; 2 alterações previstas (rollback e sharding) |
| PostgreSQL (05, histórico) | **Aprovado** | Conexão, CHECK, SAVEPOINT, transferência e rollback; tabela temporária, sem COMMIT |
| MongoDB (07–08, histórico) | **Aprovado** | CRUD, agregação, índice composto e inspeção do plano de consulta |
| Topologia MongoDB (09, histórico) | **Aprovado** | Apenas inspeção; servidor standalone |
| Cassandra (10, histórico) | **Aprovado** | Laboratório em nó único: keyspace exclusivo, duas tabelas, inserções e consultas CQL |
| PostgreSQL (incremental) | **Aprovado** | Destino isolado verificado, tabela temporária, rollback e duas execuções SQL; soma dos saldos preservada |
| MongoDB (incremental) | **Aprovado** | Healthcheck positivo/negativo, compensação após escritas reais, agregação e criação de índice; sem alegação de desempenho |
| Cassandra (incremental) | **Aprovado** | Nó único, consistência ONE, conteúdo e ordem de C1/C2, compensação após escrita real |
| Ambientes descartáveis (incremental) | **Aprovado** | Três projetos isolados limpos; IDs e estados dos containers históricos preservados |

*Validação histórica: 17/11/2026. Validação incremental: Python 3.14.4, Psycopg 3.3.10, PyMongo 4.20.3 e Cassandra Driver 3.30.1. Falhas injetadas no cliente após escritas reais não demonstram falhas físicas de rede.*

[Detalhes técnicos e procedimentos de reprodução](./04_relational_nosql_databases/README.pt-BR.md#validation)

---

<a id="area-05-pt-br"></a>

### 05 — Aprendizado de Máquina

#### Resultados da Validação — R2

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 notebooks, 60 células de código — evidências combinadas R1/R2; 3 notebooks reexecutados na R2, 14 preservam evidências R1; nenhum erro registrado (scikit-learn 1.10.0). |
| CSV KNN e PNG K-Means | **Aprovado** | Idênticos byte a byte aos artefatos históricos |
| PNG DBSCAN | **Aprovado** | Regenerado; ruído identificado por marcador e legenda |

A R2 atualiza a API do solver e da regularização da regressão logística, explicita os denominadores do ARI e complementa as soluções dos exercícios. Apenas os três notebooks afetados (03, 07 e 16) foram reexecutados no mesmo ambiente, sem erros ou avisos registrados. Os outros 14 mantêm as evidências de execução da R1. Os dez grupos de testes complementares passaram. A figura regenerada do DBSCAN é idêntica em pixels à da R1. Esses registros e testes pontuais não comprovam generalização externa.

**Ambiente de referência:** Python 3.14.4 (metadados dos notebooks); scikit-learn 1.10.0, pandas 3.1.2 e NumPy 2.5.5 (saída armazenada do notebook 17). Essas versões não constituem um lockfile completo. Reproduza os resultados em uma cópia de trabalho isolada e compare as saídas antes de substituir arquivos publicados.

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 executados por kernel Jupyter isolado |
| CSV de comparação KNN | **Aprovado** | Numericamente equivalente à referência |
| Figuras de agrupamento | **Aprovado** | 2/2 PNGs idênticos byte a byte à referência |

*Validação registrada em 16/11/2026, em uma revisão anterior. As evidências da R2 estão documentadas acima; a figura regenerada do DBSCAN difere do arquivo histórico, embora seja idêntica em pixels à da R1.*

[Detalhes técnicos e procedimentos de reprodução](./05_machine_learning/README.pt-BR.md#validation)

---

<a id="area-06-pt-br"></a>

### 06 — Processamento de Linguagem Natural

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 reexecutados em ambiente local isolado |
| Auditoria dos resultados CSV | **Aprovado** | 3/3 equivalentes à referência anterior |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Ambiente de Referência e Evidências R1/R2

**Verificação do ambiente em 12/12/2026:** Python 3.14.4, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, NLTK 3.10.4, pandas 3.1.2, JupyterLab 4.6.7 e ipykernel 7.4.0; imports obrigatórios, Snowball Stemmer e `pip check` aprovados. spaCy/modelo e encoder neural não foram provisionados.

**Validação R1/R2 em 12/12/2026:**

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Células de código salvas | **Aprovado** | 17 notebooks, 43 células de código com contadores sequenciais, saídas não vazias e sem outputs de erro |
| Testes funcionais direcionados | **Aprovado** | 18/18 grupos no ambiente local |
| Reprodução independente de stdout | **Aprovado** | 18/18 células em seis notebooks afetados; stdout salvo coincidente |
| Releitura e regressão CSV | **Aprovado** | 3/3 arquivos relatados como idênticos byte a byte à referência autenticada da coleta e às duas reproduções locais; sem hash anterior à coleta. |

Durante a R2, 11 notebooks da R1 foram preservados byte a byte. Os testes pontuais e a reprodução de stdout na R2 não produziram mensagens na saída de erro (stderr). Os três arquivos CSV têm uma referência autenticada da coleta, mas não um hash anterior à coleta. Modelos opcionais, generalização em dados reais e instalações do zero não foram validados.

A inspeção estática confirma 43 contadores sequenciais de execução, saídas salvas não vazias e nenhuma saída de erro armazenada. Esses registros não comprovam de forma independente a invocação manual do kernel nem constituem novo teste de execução.

[Detalhes técnicos e procedimentos de reprodução](./06_natural_language_processing/README.pt-BR.md#validation)

---

<a id="area-07-pt-br"></a>

### 07 — Aprendizado Profundo

#### Evidências registradas de escopo integral (12/12/2026)

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Notebooks e células de código | **Aprovado** | 20/20 · 74/74 · kernel `kb-env` |
| Laboratórios neurais | **Aprovado** | 17 notebooks com execução neural em CPU |
| Artefatos | **Aprovado no escopo** | 9 hashes registrados; 8 arquivos verificados centralmente; Joblib apenas por hash local |
| Histórico CNN | **Aprovado** | 12 épocas finitas após treino real; 100% no teste sintético delimitado |

*Validação registrada em 12/12/2026. Os contadores de execução e resultados salvos foram conferidos com o código-fonte e as reexecuções locais; não comprovam, de forma independente, a invocação manual do kernel.*

#### Verificações posteriores no ambiente estável

Em 13/12/2026, foram realizados testes de regressão de 20 células em 17 notebooks e verificações do ambiente compartilhado descrito na seção de instalação. Não houve uma nova execução integral nem teste de instalação do zero.

[Detalhes técnicos e procedimentos de reprodução](./07_deep_learning/README.pt-BR.md#validation)

---

<a id="area-08-pt-br"></a>

### 08 — Análise e Classificação de Imagens

#### Validação P36 — 12–13 de dezembro de 2026

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Controles funcionais e de aplicação direcionados | **Aprovado** | 20/20; sete figuras diagnósticas revisadas |
| Laboratório opcional CNN | **Aprovado** | CPU, 3.826 parâmetros, duas épocas, divisão sintética 60/20; acurácia 1,0 vs. modelo de referência majoritário 0,5 |
| Laboratório opcional ONNX | **Aprovado** | ONNX 1.23.2 / Runtime 1.32.0; CPU; erro absoluto máximo vs NumPy 0,0 |
| Laboratório opcional dlib | **Aprovado** | dlib 20.0.1, compilado localmente a partir do código-fonte oficial para Python 3.14.4 (CPU); uma face candidata na imagem demonstrativa, zero no controle vazio; sem referência anotada; execução opcional permanece desativada |

**Ambiente e execução registrados.** Os resultados acima se referem à execução anterior em `~/kb-env` (Python 3.14.4, scikit-image 0.26.0, OpenCV 5.1.0, TensorFlow CPU 2.22.0-rc0 e Keras nightly). Em 13/12/2026, os 16 notebooks (41 células de código) foram executados em kernels locais separados, sem erros. Os três laboratórios opcionais também foram aprovados em cópias separadas com ativação explícita. Os resultados salvos correspondem às execuções padrão, com os laboratórios desativados; os resultados opcionais são registrados separadamente.

Os resultados de novembro permanecem históricos. Esses testes não comprovam desempenho em imagens reais, acurácia biométrica, validação de modelos pré-treinados ou instalação do zero em diferentes plataformas. Os PDFs não foram revisados nesta etapa.

**Compilação local do dlib.** O pacote binário (wheel) do dlib 20.0.1, compilado localmente a partir do código-fonte oficial (CPU, sem interface gráfica), foi verificado por hash. Sua disponibilidade em outras plataformas não foi demonstrada. Os notebooks principais não exigem essa compilação e não há instalação automática.

**Atualização do ambiente estável.** A execução integral anterior utilizou versões preliminares das dependências. Em 13/12/2026, o `~/kb-env` oficial adotou TensorFlow CPU 2.22.0, Keras 3.16.0, Protobuf 7.37.0 e wrapt 2.5.2. Os testes direcionados de execução da CNN e do ONNX foram aprovados no ambiente atualizado (acurácia sintética de 1,0 e erro aritmético de 0,0). As versões das outras 159 distribuições foram preservadas e o `pip check` foi aprovado. A execução integral dos 16 notebooks e as evidências do laboratório dlib são anteriores à atualização; os resultados salvos foram preservados, sem representar uma nova execução integral.

**Registros de execução salvos.** Uma revisão estática posterior encontrou 41/41 contadores de execução salvos nos 16 notebooks, nenhuma saída de erro armazenada e as três variáveis de execução opcional desativadas. Essa inspeção não reproduz os testes opcionais nem autentica seus registros originais.

#### Validação Histórica — novembro de 2026

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks principais | **Aprovado** | 16/16 · execução local do autor, 14/11 |
| Revalidação do núcleo | **Aprovado** | 16/16 · cópias isoladas; 02 e 11 reexecutados localmente |
| Testes funcionais opcionais isolados | **Aprovado** | 3/3 · dlib, TensorFlow, ONNX |
| Laboratórios opcionais integrados | **Aprovado** | 13, 14, 15 · resultados locais salvos |

*Validação registrada em novembro de 2026, após a revisão inicial de 14/11. Os resultados descrevem execuções anteriores, não uma nova auditoria de execução.*

**Conferência dos arquivos (`d12c6f4`).** As 41 células de código dos 16 notebooks têm contadores de execução salvos. As opções de dlib, CNN e ONNX estão desativadas. No ambiente estável, os testes direcionados cobriram CNN e ONNX. A execução completa e o teste de dlib ocorreram no ambiente anterior.

[Detalhes técnicos e procedimentos de reprodução](./08_image_analysis_classification/README.pt-BR.md#validation)

---

<a id="area-09-pt-br"></a>

### 09 — Sistemas de Recomendação

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução em kernels Jupyter independentes | **Aprovado** | 16/16 notebooks · 103 células de código · 0 erros e 0 stderr registrados |
| Arquivos gerados novamente | **Aprovado** | 32/32; 17 idênticos aos históricos; 15 diferenças reconciliadas no escopo das correções |
| Execução manual pela interface JupyterLab | **Não verificado** | Execução programática local; não equivale à execução manual ou à instalação limpa |
| Revisão científica | **Parcial** | Testes direcionados e reprodução local; revisão integral dos PDFs reservada |

*Validação registrada em 12/12/2026 (horário do Brasil): Python 3.14.4, NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, scikit-learn 1.10.0, JupyterLab 4.6.7 e ipykernel 7.4.0. Os resultados se aplicam à revisão candidata, não à versão anteriormente publicada. Os registros históricos V4 permanecem preservados separadamente.*

#### Arquivos publicados e limites da avaliação

A validação de 12/12 refere-se à versão candidata com as correções. A inspeção estática posterior da versão publicada identificou 16 notebooks com 103 contadores de execução não nulos, nenhuma saída de erro armazenada e nenhum registro de stderr. Isso não representa nova execução nem autenticação do registro original de validação. Confirme a identidade entre a versão candidata e a publicada antes de atribuir a execução anterior aos arquivos atuais.

**Conferência dos arquivos (`d12c6f4`).** Os 16 notebooks têm os mesmos identificadores de blob Git em `e964e87`, `789c68c` e `d12c6f4`. As 103 células de código têm contadores de execução, sem erros salvos ou registros de stderr. Para vincular esses arquivos à execução de 12 de dezembro, ainda é necessário o manifesto original da versão candidata.

[Detalhes técnicos e procedimentos de reprodução](./09_recommender_systems/README.pt-BR.md#validation)

---

<a id="area-10-pt-br"></a>

### 10 — Big Data e Processamento Distribuído

**Atualização pontual do solver.** Uma verificação posterior de compatibilidade substituiu o solver descontinuado `liblinear` por `lbfgs`, preservando a divisão temporal e os atributos. As 2.387 classificações de teste permaneceram iguais; as probabilidades e métricas de ordenação diferiram ligeiramente. Os dois CSVs de classificação e as prévias dos notebooks foram atualizados com os resultados do cálculo direcionado. A validação reproduziu os três CSVs.

**Avisos históricos.** A execução anteriormente registrada preservava avisos da JVM/Hadoop/BLAS e um aviso sobre o transporte TCP não criptografado do kernel. São observações históricas, não uma afirmação de que a validação posterior as reproduziu.

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução local dos notebooks | **Aprovado** | 16/16 · sem células pendentes ou erros registrados |
| Laboratórios Spark locais (execução efetiva) | **Aprovado** | 9/9 · 06–10, 12, 13, 15–16 |
| Verificação de exportações CSV | **Aprovado** | 3/3 · 12, 13, 16 |

*Validação registrada em 13/12/2026: 16 kernels independentes acionados programaticamente, 63 células de código, 87 saídas salvas, nove laboratórios Spark e três CSVs reconciliados, sem erros registrados nas saídas. Os ajustes pontuais de formatação posteriores preservam a árvore sintática abstrata (AST) e as saídas salvas.*

#### Saídas salvas e ambiente de execução

O registro de execução de 13/12 informa 87 saídas salvas. Uma inspeção estática posterior da versão publicada encontrou 63 células de código com contadores de execução, 85 objetos de saída, nenhuma saída de erro armazenada e os nove marcadores de sucesso do Spark.

**Reconciliação pendente:** a diferença de duas saídas deve ser conferida com os registros originais e a convenção de contagem. A inspeção estática não constitui nova execução, e a atualização posterior para `lbfgs` permanece uma verificação direcionada.

**Conferência dos arquivos (`d12c6f4`).** Os 16 notebooks têm os mesmos identificadores de blob Git em `e964e87`, `789c68c` e `d12c6f4`. A soma dos tamanhos das listas `outputs` das células de código resulta em 85 objetos por revisão. Nove são fluxos de stderr. Nenhum objeto é do tipo `error`. A diferença em relação às 87 saídas históricas continua em aberto.

[Detalhes técnicos e procedimentos de reprodução](./10_big_data_distributed_processing/README.pt-BR.md#validation)
