<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Recommender Systems

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*From content-based and collaborative filtering to latent factor models, hybrid recommendation, personalized ranking and evaluation.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Introduction and Recommender-System Taxonomy](./01_introducao_taxonomia.ipynb) | [PDF](./reference_materials/01_introducao_taxonomia.pdf) |
| [02 - Interaction Data, Feedback and Exploration](./02_dados_interacoes.ipynb) | [PDF](./reference_materials/02_dados_interacoes.pdf) |
| [03 - Popularity Models and Baselines](./03_popularidade_baselines.ipynb) | [PDF](./reference_materials/03_popularidade_baselines.pdf) |
| [04 - Content-Based Filtering](./04_filtragem_conteudo.ipynb) | [PDF](./reference_materials/04_filtragem_conteudo.pdf) |
| [05 - User-Based Collaborative Filtering](./05_similaridade_usuarios.ipynb) | [PDF](./reference_materials/05_similaridade_usuarios.pdf) |
| [06 - Item-Based Collaborative Filtering](./06_similaridade_itens.ipynb) | [PDF](./reference_materials/06_similaridade_itens.pdf) |
| [07 - KNN and Sparse Matrices](./07_knn_matrizes_esparsas.ipynb) | [PDF](./reference_materials/07_knn_matrizes_esparsas.pdf) |
| [08 - Sparsity, Bias and Similarity Shrinkage](./08_esparsidade_regularizacao.ipynb) | [PDF](./reference_materials/08_esparsidade_regularizacao.pdf) |
| [09 - Matrix Factorization and SVD](./09_svd_fatoracao.ipynb) | [PDF](./reference_materials/09_svd_fatoracao.pdf) |
| [10 - Explicit-Feedback Rating Prediction](./10_feedback_explicito_modelo.ipynb) | [PDF](./reference_materials/10_feedback_explicito_modelo.pdf) |
| [11 - Rating Evaluation: MAE, RMSE and Experimental Design](./11_avaliacao_mae_rmse.ipynb) | [PDF](./reference_materials/11_avaliacao_mae_rmse.pdf) |
| [12 - Top-K Ranking and Offline Metrics](./12_metricas_ranking.ipynb) | [PDF](./reference_materials/12_metricas_ranking.pdf) |
| [13 - Cold Start, Diversity and Coverage](./13_cold_start_diversidade.ipynb) | [PDF](./reference_materials/13_cold_start_diversidade.pdf) |
| [14 - Hybrid Recommender Systems and Re-ranking](./14_sistemas_hibridos.ipynb) | [PDF](./reference_materials/14_sistemas_hibridos.pdf) |
| [15 - Reproducible Pipelines and Persistence](./15_pipeline_reproduzivel.ipynb) | [PDF](./reference_materials/15_pipeline_reproduzivel.pdf) |
| [16 - Integrated Study: MovieLens and Synthetic Book Feedback](./16_estudo_integrador_movielens_livros.ipynb) | [PDF](./reference_materials/16_estudo_integrador_movielens_livros.pdf) |

> [!TIP]
> **Suggested study sequence**
>
> 1. Review recommendation fundamentals, interactions, feedback and popularity. Check the MovieLens files and their usage conditions; consult the technical guides throughout.
> 2. Compare content-based and collaborative filtering, neighborhood methods and similarity. Examine interaction sparsity and distinguish unobserved ratings from observed values.
> 3. Study sparse matrices, KNN, regularization and latent factors; check overlap and regularization assumptions.
> 4. Predict ratings and evaluate MAE, RMSE and Top-K metrics. Define separate training, validation and test sets, and compare only compatible protocols with explicit candidate sets and coverage.
> 5. Explore cold start, diversity, coverage, hybrid ranking and reproducibility. Examine exposure bias and review provenance and usage rights of each exported artifact, including the separate fictional-book example.

<a id="dataset-provenance"></a>

#### Datasets and Outputs

This repository includes two CSV files from MovieLens Latest Small, developed by GroupLens Research at the University of Minnesota. The [official dataset README](https://files.grouplens.org/datasets/movielens/ml-latest-small-README.html) describes the snapshot generated on September 26, 2018. The repository includes `movies.csv` and `ratings.csv` only; `links.csv` and `tags.csv` from the official archive are not included.

GroupLens describes Latest Small as a development dataset that may change, rather than a fixed shared research benchmark.

| Dataset | Rows | Purpose |
| --- | ---: | --- |
| [`movies.csv`](./datasets/movies.csv) | 9,742 | Titles and genres |
| [`ratings.csv`](./datasets/ratings.csv) | 100,836 | Explicit user–movie ratings |

The two published files record 610 active users and 9,724 rated movies (18 catalog movies have no rating). Ratings range from 0.5 to 5, and the active user–rated item matrix has a density of approximately 1.70%. An unobserved interaction is not a zero rating.

<details>
<summary><strong>Provenance and integrity</strong></summary>

| Published file | Rows | Columns | SHA-256 of published bytes |
|---|---:|---|---|
| [`movies.csv`](./datasets/movies.csv) | 9,742 | `movieId`, `title`, `genres` | `5a5f32dd9bb3797b8e728a1b98958789d2b13f294a69fdfbc5727f8a9611aa07` |
| [`ratings.csv`](./datasets/ratings.csv) | 100,836 | `userId`, `movieId`, `rating`, `timestamp` | `aa289ca83157595d0df6aea1be6a4ded676ddc4385472e8313a8ed9805352646` |

The hashes were calculated from the study area archive and verified against the **Git blobs published in commit `4ff0a4a`**. Record counts and schemas agree with the official documentation, but there has been **no independent byte-for-byte comparison with the original GroupLens download**. The exact download date and acquisition steps remain unverified. These checks establish the integrity of the local/published files, not official upstream checksums.

</details>

The notebooks use relative paths such as `Path("datasets")`. Start JupyterLab in `09_recommender_systems/`. The experiments illustrate recommendation techniques, not production performance.

<details>
<summary><strong>Generated outputs</strong></summary>

The 32 versioned files below contain descriptive summaries, evaluation results and provenance records, including two independent fictional-book CSVs. Descriptive rankings are not held-out metrics. Reruns may overwrite local results; reproduce in an isolated copy and review each new file before staging to preserve the published outputs.

| Notebook | File | Format |
| :---: | --- | :---: |
| [01](./01_introducao_taxonomia.ipynb) | [`01_resumo_movielens.csv`](./outputs/01_resumo_movielens.csv) | CSV |
| [02](./02_dados_interacoes.ipynb) | [`02_atividade_usuarios.csv`](./outputs/02_atividade_usuarios.csv) | CSV |
| [02](./02_dados_interacoes.ipynb) | [`02_popularidade_itens.csv`](./outputs/02_popularidade_itens.csv) | CSV |
| [03](./03_popularidade_baselines.ipynb) | [`03_ranking_popularidade_suavizada.csv`](./outputs/03_ranking_popularidade_suavizada.csv) | CSV |
| [04](./04_filtragem_conteudo.ipynb) | [`04_similares_por_conteudo.csv`](./outputs/04_similares_por_conteudo.csv) | CSV |
| [05](./05_similaridade_usuarios.ipynb) | [`05_vizinhos_pearson_observado.csv`](./outputs/05_vizinhos_pearson_observado.csv) | CSV |
| [05](./05_similaridade_usuarios.ipynb) | [`05_vizinhos_usuarios.csv`](./outputs/05_vizinhos_usuarios.csv) | CSV |
| [06](./06_similaridade_itens.ipynb) | [`06_similares_item_item.csv`](./outputs/06_similares_item_item.csv) | CSV |
| [06](./06_similaridade_itens.ipynb) | [`06_similares_itens_pearson_observado.csv`](./outputs/06_similares_itens_pearson_observado.csv) | CSV |
| [07](./07_knn_matrizes_esparsas.ipynb) | [`07_knn_usuarios.csv`](./outputs/07_knn_usuarios.csv) | CSV |
| [07](./07_knn_matrizes_esparsas.ipynb) | [`07_knn_usuarios_sem_autorreferencia.csv`](./outputs/07_knn_usuarios_sem_autorreferencia.csv) | CSV |
| [08](./08_esparsidade_regularizacao.ipynb) | [`08_efeito_regularizacao.csv`](./outputs/08_efeito_regularizacao.csv) | CSV |
| [09](./09_svd_fatoracao.ipynb) | [`09_rmse_fatores_observados_holdout.csv`](./outputs/09_rmse_fatores_observados_holdout.csv) | CSV |
| [09](./09_svd_fatoracao.ipynb) | [`09_top_latente_demonstrativo.csv`](./outputs/09_top_latente_demonstrativo.csv) | CSV |
| [10](./10_feedback_explicito_modelo.ipynb) | [`10_metricas_temporais_segmentadas.csv`](./outputs/10_metricas_temporais_segmentadas.csv) | CSV |
| [10](./10_feedback_explicito_modelo.ipynb) | [`10_predicoes_teste.csv`](./outputs/10_predicoes_teste.csv) | CSV |
| [11](./11_avaliacao_mae_rmse.ipynb) | [`11_bootstrap_mae_temporal.csv`](./outputs/11_bootstrap_mae_temporal.csv) | CSV |
| [11](./11_avaliacao_mae_rmse.ipynb) | [`11_mae_temporal_por_segmento.csv`](./outputs/11_mae_temporal_por_segmento.csv) | CSV |
| [11](./11_avaliacao_mae_rmse.ipynb) | [`11_metricas_baselines.csv`](./outputs/11_metricas_baselines.csv) | CSV |
| [12](./12_metricas_ranking.ipynb) | [`12_metricas_topk_exemplo.csv`](./outputs/12_metricas_topk_exemplo.csv) | CSV |
| [12](./12_metricas_ranking.ipynb) | [`12_metricas_topk_por_usuario_temporal.csv`](./outputs/12_metricas_topk_por_usuario_temporal.csv) | CSV |
| [12](./12_metricas_ranking.ipynb) | [`12_resumo_topk_temporal.csv`](./outputs/12_resumo_topk_temporal.csv) | CSV |
| [13](./13_cold_start_diversidade.ipynb) | [`13_comparacao_diversidade_mmr.csv`](./outputs/13_comparacao_diversidade_mmr.csv) | CSV |
| [13](./13_cold_start_diversidade.ipynb) | [`13_diversidade_topk.csv`](./outputs/13_diversidade_topk.csv) | CSV |
| [13](./13_cold_start_diversidade.ipynb) | [`13_ranking_mmr_diversidade.csv`](./outputs/13_ranking_mmr_diversidade.csv) | CSV |
| [14](./14_sistemas_hibridos.ipynb) | [`14_ranking_hibrido_demonstrativo.csv`](./outputs/14_ranking_hibrido_demonstrativo.csv) | CSV |
| [14](./14_sistemas_hibridos.ipynb) | [`14_ranking_hibrido_personalizado_treino.csv`](./outputs/14_ranking_hibrido_personalizado_treino.csv) | CSV |
| [15](./15_pipeline_reproduzivel.ipynb) | [`15_manifesto_ranking.json`](./outputs/15_manifesto_ranking.json) | JSON |
| [15](./15_pipeline_reproduzivel.ipynb) | [`15_verificacao_reprodutibilidade.json`](./outputs/15_verificacao_reprodutibilidade.json) | JSON |
| [16](./16_estudo_integrador_movielens_livros.ipynb) | [`16_ranking_livros_sintetico.csv`](./outputs/16_ranking_livros_sintetico.csv) | CSV |
| [16](./16_estudo_integrador_movielens_livros.ipynb) | [`16_resumo_feedback_livros_sintetico.csv`](./outputs/16_resumo_feedback_livros_sintetico.csv) | CSV |
| [15](./15_pipeline_reproduzivel.ipynb) | [`ranking_popularidade.csv`](./outputs/ranking_popularidade.csv) | CSV |

**Synthetic Book-Feedback Teaching Example**

Notebook [`16_estudo_integrador_movielens_livros.ipynb`](./16_estudo_integrador_movielens_livros.ipynb) creates a fictional book catalog and interactions in Python. It does **not** use or publish a third-party book dataset. In this example only, `0` denotes an interaction without an explicit rating, and scores 1–10 denote explicit ratings. These records do not describe real readers.

The two CSVs produced by notebook 16 passed individual content and provenance review and are included in the repository. The root `.gitignore` still excludes the historical Book-Crossing-derived files (`16_ranking_livros_amostra.csv` and `16_resumo_feedback_livros.csv`) pending clearance of reuse rights. Review all other new outputs before staging.

These independent teaching examples contain 12 interactions: nine explicit ratings and three interactions without ratings. The published hashes identify these files only and confer no rights over historical third-party data.

**Reviewed synthetic outputs (SHA-256 of the publication candidates):**

| Output | Rows | SHA-256 |
|---|---:|---|
| [`16_ranking_livros_sintetico.csv`](./outputs/16_ranking_livros_sintetico.csv) | 5 fictional books | `ba8e2513cf5152e798d9be0545ae5993d45989324255cad862c9a61783c8c043` |
| [`16_resumo_feedback_livros_sintetico.csv`](./outputs/16_resumo_feedback_livros_sintetico.csv) | 1 aggregate record (12 interactions) | `15600176828031a28080ca67d31a307b168fc458eab6baa3e6896dff4de55193` |

The two files are derived exclusively from fictional book records created in the notebook, not MovieLens or Book-Crossing book ratings. They illustrate recommendation methods, not evidence of recommendation effectiveness.

</details>

<a id="rights"></a>

##### MovieLens Usage Terms

The included MovieLens files follow the GroupLens usage terms below. The synthetic book records in notebook 16 are original teaching examples; private historical source materials are not redistributed.

<details>
<summary><strong>Upstream Usage Terms</strong></summary>

The dataset is **not** covered by this repository's MIT code license or CC BY-NC content license. Consult the [official GroupLens usage license](https://files.grouplens.org/datasets/movielens/ml-latest-small-README.html) before reuse, including for derived tables. Its conditions include:

- Acknowledge the dataset in resulting publications (citation below).
- Do not state or imply endorsement by GroupLens or the University of Minnesota.
- Redistribution, including transformed files, is permitted only under the same dataset usage conditions.
- Obtain prior permission from a GroupLens faculty member for commercial or revenue-bearing uses.

Treat published derived rankings, predictions and summaries in `outputs/` as potentially subject to these upstream terms; the mere presence of files in Git does not create new rights.

**Recommended citation:** Harper, F. M., & Konstan, J. A. (2015). *The MovieLens Datasets: History and Context*. ACM Transactions on Interactive Intelligent Systems. https://doi.org/10.1145/2827872

</details>

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Recommendation Systems | Google for Developers | — | [Course](https://developers.google.com/machine-learning/recommendation) |
| Dive into Deep Learning — recommender systems chapters (1st ed.) | Zhang et al. | 2023 | [Online](https://en-v2.d2l.ai/chapter_recommender-systems/index.html) |

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Recommenders — examples and best practices | Recommenders contributors | — | [Resources](https://recommenders-team.github.io/recommenders/intro.html) |

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Data Visualization | [Matplotlib](https://matplotlib.org/stable/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Recommender Systems (optional) | [Surprise](https://surprise.readthedocs.io/) |

> [!NOTE]
> Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for additional tools and requirements.

Surprise is optional; the core notebooks do not require it. The zero-filled `TruncatedSVD` demonstration is not factorization optimized on observed ratings.

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 09_recommender_systems
cd 09_recommender_systems
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 09_recommender_systems
cd 09_recommender_systems
```

**Full clone.** Open `09_recommender_systems` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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
python -m ipykernel install --user --name ds-09 --display-name "Data Science 09"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

Installed package versions may differ from those recorded in the December 12, 2026 validation. Dependency ranges do not constitute a fully locked environment.

**Before running the notebooks:** `datasets/ratings.csv` and `datasets/movies.csv` are included when cloning this repository. Notebook 16 generates its own synthetic book catalog and interactions; no additional book files are needed. Do not commit private academic materials or datasets of uncertain redistribution status.

---

<a id="validation"></a>

### Testing and Validation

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

<details>
<summary><strong>Technical validation details</strong></summary>

Successful execution establishes that cells completed in the tested environment, not scientific validity, freedom from data leakage or production predictive performance.

**Evaluation principles.** Imputed zeros are not observed ratings (05–09); `TruncatedSVD` is not a substitute for factorization trained on observed ratings (09); MAE and RMSE do not replace Top-K ranking metrics (11–12); and full-dataset signals must not be reused as training information in held-out evaluation (14).

**Matrix factorization.** After a random split, the example selects the 250 most popular items from the training set. RMSE is calculated for 5,801 test pairs with both user and item known (28.76% of the full 20,168-interaction holdout). The catalog filter excludes 14,366 interactions, and one pair in the filtered test is cold. On this same subset, RMSE is 0.8246 for the factor model and 0.9640 for the training-mean baseline. These are not results for the full holdout or for cold-start recommendation.

**Temporal evaluation.** Notebook 10 separates the random-test prediction export from evaluation using a global timestamp cutoff (80,669 training and 20,167 test interactions). Only 1,310 test interactions (6.50%) have both IDs known in training. The temporal table includes overall and segmented errors and fallback strategies for unknown IDs. The random and temporal protocols differ and are not directly comparable with the known-user/item subset used in factorization or the per-user chronological ranking protocol.

**Top-10 ranking and coverage.** The per-user chronological evaluation requires at least five distinct training items and treats observed test ratings of at least 4 as proxies for positives. Of the 610 training-eligible users, 590 have eligible observed positives and were evaluated (96.72% coverage); 19 have no observed positives and one has no eligible positives. Mean P@10, conditional R@10 and NDCG@10 are 0.0500, 0.0403 and 0.0643, respectively. Across the same 590 users, mean recall using all observed test positives is 0.0394. Report coverage alongside conditional metrics. This is an offline proxy without exposure logs, not a measure of user satisfaction. The single-user example is illustrative and was selected using test positives.

**Bootstrap estimates.** Notebook 11 uses exploratory bootstrap resampling by user: 116 test users, 20,167 interactions and 500 replicates. The MAE difference between the item-mean and global-mean baselines is −0.0443, with a percentile interval of [−0.0710, −0.0159]. This interval is conditional on the observed test data and does not establish future performance.

**Diversity and hybrid recommendation.** The MMR example compares genre diversity using a fixed set of 100 candidates (K=10, lambda=0.8); mean pairwise Jaccard distance changes from 0.7679 to 0.7825. The hybrid example uses training interactions and excludes previously seen items. The observed candidate set is only a proxy for historical availability, and the metadata history remains unverified. Both rankings are descriptive, not evidence of improved satisfaction or held-out effectiveness.

#### Dataset Reproducibility and Integrity

Run the notebooks from `09_recommender_systems/`, retaining the filenames and the current CSV schemas (some evaluation artifacts have additional or clarified fields). To check the checked-in data without changing any file:

```bash
sha256sum datasets/movies.csv datasets/ratings.csv
```

As a cross-platform alternative, run the following in the active Python environment:

```bash
python -c "import hashlib, sys; from pathlib import Path; print('\n'.join(f'{hashlib.sha256(Path(path).read_bytes()).hexdigest()} {path}' for path in sys.argv[1:]))" datasets/movies.csv datasets/ratings.csv
```

Compare these values with the table. A matching SHA-256 validates your copy against the **repository snapshot**, not against an independently obtained GroupLens archive. Use explicit train/validation/test separation when interpreting recommendation metrics, and consult the [installation](#installation) and validation sections on this page.

**Ranking reproducibility.** Notebook 15 records hashes of the input snapshot, serialized ranking and saved code-cell sources. The reported byte-identical recomputation applies to the descriptive popularity ranking in the recorded environment, not the live kernel state, a full dependency lock or held-out model performance.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active environment with `python -m pip check`. Follow the [installation instructions](#installation). Reproduce in an isolated copy of the area, retaining the original data and notebook filenames. Save the intended code, select the appropriate kernel, restart it and run in order from the area directory, then inspect results, warnings and hashes. Reruns may overwrite outputs in that copy. Compare with the published snapshot before considering any separately authorized staging. Document differences.

</details>

> [!CAUTION]
> Execution without errors does not prove scientific validity, leakage freedom or production performance. MovieLens and its derivatives remain subject to GroupLens terms; see [usage terms](#rights).
