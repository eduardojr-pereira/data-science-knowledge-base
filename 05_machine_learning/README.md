<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Machine Learning

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*Supervised and unsupervised learning, from data preparation and experimental design to model evaluation and interpretability.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Machine Learning Fundamentals](./01_fundamentos_ml.ipynb) | [PDF](./reference_materials/01_fundamentos_ml.pdf) |
| [02 - Applied Mathematics](./02_matematica_aplicada.ipynb) | [PDF](./reference_materials/02_matematica_aplicada.pdf) |
| [03 - Experiment Methodology](./03_metodologia_experimentos.ipynb) | [PDF](./reference_materials/03_metodologia_experimentos.pdf) |
| [04 - Data Preparation and Pipelines](./04_preparacao_pipelines.ipynb) | [PDF](./reference_materials/04_preparacao_pipelines.pdf) |
| [05 - KNN](./05_knn.ipynb) | [PDF](./reference_materials/05_knn.pdf) |
| [06 - Naive Bayes](./06_naive_bayes.ipynb) | [PDF](./reference_materials/06_naive_bayes.pdf) |
| [07 - Logistic Regression](./07_regressao_logistica.ipynb) | [PDF](./reference_materials/07_regressao_logistica.pdf) |
| [08 - Support Vector Machines](./08_svm.ipynb) | [PDF](./reference_materials/08_svm.pdf) |
| [09 - Decision Trees and Ensembles](./09_arvores_ensembles.ipynb) | [PDF](./reference_materials/09_arvores_ensembles.pdf) |
| [10 - Classifier Evaluation](./10_avaliacao_classificadores.ipynb) | [PDF](./reference_materials/10_avaliacao_classificadores.pdf) |
| [11 - Validation and Optimization](./11_validacao_otimizacao.ipynb) | [PDF](./reference_materials/11_validacao_otimizacao.pdf) |
| [12 - Linear Regression](./12_regressao_linear.ipynb) | [PDF](./reference_materials/12_regressao_linear.pdf) |
| [13 - Nonlinear Regression](./13_regressao_nao_linear.ipynb) | [PDF](./reference_materials/13_regressao_nao_linear.pdf) |
| [14 - PCA and Dimensionality Reduction](./14_pca_reducao.ipynb) | [PDF](./reference_materials/14_pca_reducao.pdf) |
| [15 - K-means and Hierarchical Clustering](./15_kmeans_hierarquico.ipynb) | [PDF](./reference_materials/15_kmeans_hierarquico.pdf) |
| [16 - DBSCAN and Cluster Evaluation](./16_dbscan_avaliacao.ipynb) | [PDF](./reference_materials/16_dbscan_avaliacao.pdf) |
| [17 - Interpretability and Reproducibility](./17_interpretabilidade_reprodutibilidade.ipynb) | [PDF](./reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

> [!TIP]
> **Suggested study sequence**
>
> 1. Set up the environment and review the mathematical foundations and experimental methodology.
> 2. Prepare train/test splits and build preprocessing pipelines. Fit learned transformations within training folds to reduce data leakage.
> 3. Compare classification and regression models with baselines, using metrics appropriate to each task. Tune hyperparameters using training data only.
> 4. Explore dimensionality reduction with PCA and clustering with K-means, hierarchical methods and DBSCAN, considering feature scaling and clustering assumptions.
> 5. Evaluate the final model on reserved data, interpret the results and document random seeds, reproducibility conditions and limitations. Consult the technical guides throughout.

#### Datasets and Outputs

No mandatory input dataset is distributed in this study area. The notebooks generate or load examples from the installed libraries. The recorded isolated run required no new dataset downloads.

The examples use four datasets bundled with scikit-learn (Iris, Wine, Breast Cancer Wisconsin and Diabetes), along with synthetic and generated data. The [library's dataset documentation](https://scikit-learn.org/stable/datasets/toy_dataset.html) describes their origins, variables and usage conditions. These educational examples do not establish clinical or operational validity.

The Diabetes examples in notebooks 01, 09 and 12 use the library's default scaled input. Features are centered and scaled using the full dataset before splitting, a preprocessing limitation that does not by itself establish inflated metrics. For a protocol that keeps training and test data separate, load with `scaled=False` and fit learned transformations on training data or within training folds.

<details>
<summary><strong>Generated outputs</strong></summary>

The three files below were regenerated and checked in the recorded isolated run. Browse the [output directory](./outputs/).

| Notebook | File | Format |
| :---: | --- | :---: |
| [05](./05_knn.ipynb) | [`05_comparacao_knn.csv`](./outputs/05_comparacao_knn.csv) | CSV |
| [15](./15_kmeans_hierarquico.ipynb) | [`15_kmeans_sintetico.png`](./outputs/15_kmeans_sintetico.png) | PNG |
| [16](./16_dbscan_avaliacao.ipynb) | [`16_dbscan_sintetico.png`](./outputs/16_dbscan_sintetico.png) | PNG |

The KNN CSV reports mean balanced accuracy and its standard deviation across five stratified training folds for k = 1, 3, 7 and 15. These values are neither reserved-test scores nor confidence intervals.

The K-means and DBSCAN figures use separate synthetic visualization examples (180 and 240 observations, respectively). They do not directly depict the main evaluation experiments, which use 220 and 300 observations.

</details>

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| An Introduction to Statistical Learning with Applications in Python | James et al. | 2023 | [Online](https://www.statlearning.com/) |

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Think Bayes (2nd ed.) | Allen B. Downey | 2021 | [Online](https://allendowney.github.io/ThinkBayes2/) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Data Visualization | [Matplotlib](https://matplotlib.org/stable/) |
| Image Processing | [Pillow](https://pillow.readthedocs.io/en/stable/) |

Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for additional tools. Pillow is used to validate PNG exports.

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 05_machine_learning
cd 05_machine_learning
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 05_machine_learning
cd 05_machine_learning
```

**Full clone.** Open `05_machine_learning` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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

The JupyterLab requirement (4.6.7 or later, below 5) reflects the recorded security baseline, not a guarantee of security or successful installation on every platform.

The requirements specify version ranges, not a fully pinned environment or compatibility with every combination. R2 records scikit-learn 1.10.0. Consult the recorded environment and revalidate when package versions change.

#### 4. Start JupyterLab and verify the kernel

If you need a named kernel, register it before starting JupyterLab.

```bash
python -m ipykernel install --user --name ds-05 --display-name "Data Science 05"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

---

<a id="validation"></a>

### Testing and Validation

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

<details>
<summary><strong>Technical validation details</strong></summary>

**Model selection.** The revised workflow selects logistic regression thresholds on validation data and compares hyperparameter searches on training folds before consulting the reserved test set. The historical artifact comparison above applies only to the earlier version.

**Cluster evaluation.** For DBSCAN, report ARI both for all observations and for the subset excluding noise, including the denominator and coverage. The all-observation calculation treats `-1` as a label. Silhouette without noise is defined only when there are at least two clusters and fewer clusters than retained observations. Synthetic reference labels support descriptive comparisons, not unsupervised tuning or generalization claims.

**Classifier evaluation.** In notebook 07, the positive class is benign (label 1). The threshold is selected by validation F1 and fixed before the test evaluation. Binary precision, recall and F1 therefore refer to benign cases, not malignant-case detection. The test-set precision–recall curves in notebook 10 are descriptive and must not guide threshold selection.

**Interpretability.** Permutation importance in notebook 17 describes the development model on validation data, not the refitted final model. Metrics for artificial subgroups are omitted below the teaching threshold of five observations per class. This threshold does not certify statistical precision, fairness or causality.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active Python environment:

```bash
python -m pip check
```

In an isolated working copy, use JupyterLab to choose the appropriate kernel and **Restart Kernel → Run All Cells**. Inspect tables, plots and exported files.

</details>

> [!CAUTION]
> Educational experiments and fixed seeds do not establish real-world generalization. Avoid leakage and interpret results in the context of the dataset, experimental protocol and metric.
