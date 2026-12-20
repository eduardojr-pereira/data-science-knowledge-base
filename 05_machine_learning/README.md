<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Machine Learning

*Classical models, robust evaluation, and interpretability.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Develop a disciplined machine learning workflow, from experimental design and preprocessing pipelines to supervised classification, regression, dimensionality reduction and clustering. Compare baselines, choose evaluation metrics that match the task, tune models using training data and examine interpretability and reproducibility while keeping model selection separate from reserved test data and examining preprocessing limitations.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents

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
> **Recommended Learning Path**
>
> 1. Configure the environment and review experimental design, mathematics and preprocessing before model training.
> 2. Recreate train/test splits and use pipelines to fit learned preprocessing within training folds and reduce leakage risks.
> 3. Compare classifiers and regressors with baselines; choose metrics and tune hyperparameters using training data only.
> 4. Explore PCA, K-means, hierarchical clustering and DBSCAN; examine scaling and cluster assumptions.
> 5. Evaluate the final model on reserved data, document seeds and limitations, and use guides to review the methods.

#### Datasets

No mandatory input dataset is distributed in this area. The notebooks generate or load educational examples from the installed libraries; the recorded isolated run required no new dataset downloads.

Examples use scikit-learn's bundled Iris, Wine, Breast Cancer Wisconsin and Diabetes datasets, as well as synthetic fixtures and generated datasets. See the [library's dataset documentation](https://scikit-learn.org/stable/datasets/toy_dataset.html) for origin, variables and usage conditions. These educational benchmarks are not clinical or operational validation.

The Diabetes examples (01, 09 and 12) use the library’s default scaled input. Its feature centering and scaling use the full dataset before splitting. This is a preprocessing limitation, not evidence by itself of inflated metrics. For a strictly split-aware protocol, load with `scaled=False` and fit any learned transformations on training data or within training folds.

<details>
<summary><strong>Generated Outputs</strong></summary>

The three final artifacts were regenerated and checked in the recorded isolated run. Browse the [output directory](./outputs/).

| Notebook | File | Format |
| :---: | --- | :---: |
| [05](./05_knn.ipynb) | [`05_comparacao_knn.csv`](./outputs/05_comparacao_knn.csv) | CSV |
| [15](./15_kmeans_hierarquico.ipynb) | [`15_kmeans_sintetico.png`](./outputs/15_kmeans_sintetico.png) | PNG |
| [16](./16_dbscan_avaliacao.ipynb) | [`16_dbscan_sintetico.png`](./outputs/16_dbscan_sintetico.png) | PNG |

The KNN CSV reports mean balanced accuracy and standard deviation across five stratified training folds for k = 1, 3, 7 and 15. These are not holdout scores or confidence intervals.

The K-means and DBSCAN PNGs are separate synthetic visualization fixtures (180 and 240 observations, respectively), not direct plots of the main 220- and 300-observation evaluation experiments.

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

```text
05_machine_learning/
├── 01_fundamentos_ml.ipynb
├── 02_matematica_aplicada.ipynb
├── 03_metodologia_experimentos.ipynb
├── 04_preparacao_pipelines.ipynb
├── 05_knn.ipynb
├── 06_naive_bayes.ipynb
├── 07_regressao_logistica.ipynb
├── 08_svm.ipynb
├── 09_arvores_ensembles.ipynb
├── 10_avaliacao_classificadores.ipynb
├── 11_validacao_otimizacao.ipynb
├── 12_regressao_linear.ipynb
├── 13_regressao_nao_linear.ipynb
├── 14_pca_reducao.ipynb
├── 15_kmeans_hierarquico.ipynb
├── 16_dbscan_avaliacao.ipynb
├── 17_interpretabilidade_reprodutibilidade.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   └── .gitkeep
├── outputs/
│   ├── 05_comparacao_knn.csv
│   ├── 15_kmeans_sintetico.png
│   └── 16_dbscan_sintetico.png
└── reference_materials/
    ├── 01_fundamentos_ml.pdf
    ├── 02_matematica_aplicada.pdf
    ├── 03_metodologia_experimentos.pdf
    ├── 04_preparacao_pipelines.pdf
    ├── 05_knn.pdf
    ├── 06_naive_bayes.pdf
    ├── 07_regressao_logistica.pdf
    ├── 08_svm.pdf
    ├── 09_arvores_ensembles.pdf
    ├── 10_avaliacao_classificadores.pdf
    ├── 11_validacao_otimizacao.pdf
    ├── 12_regressao_linear.pdf
    ├── 13_regressao_nao_linear.pdf
    ├── 14_pca_reducao.pdf
    ├── 15_kmeans_hierarquico.pdf
    ├── 16_dbscan_avaliacao.pdf
    └── 17_interpretabilidade_reprodutibilidade.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| An Introduction to Statistical Learning with Applications in Python | James et al. | 2023 | [Online](https://www.statlearning.com/) |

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

> [`NumPy`](https://numpy.org/doc/stable/) · [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`pandas`](https://pandas.pydata.org/docs/)
>
> Numerical computing and data preparation

> [`scikit-learn`](https://scikit-learn.org/stable/)
>
> Machine learning and evaluation

> [`Matplotlib`](https://matplotlib.org/stable/) · [`Pillow`](https://pillow.readthedocs.io/en/stable/)
>
> Data visualization and PNG validation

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
git sparse-checkout set 05_machine_learning
cd 05_machine_learning
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 05_machine_learning
cd 05_machine_learning
```

If you already cloned the full repository, simply open `05_machine_learning`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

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

The JupyterLab minimum (4.6.7, below 5) reflects the recorded security baseline; it does not guarantee comprehensive security or clean installation on every platform.

The requirements specify version ranges, not a locked environment or a guarantee of compatibility with every allowed combination. R2 records scikit-learn 1.10.0; consult the reference environment and revalidate when versions change.

**4. Select the environment and start JupyterLab**

```bash
python -m jupyterlab
```

Select the kernel associated with the active environment and verify `sys.executable` in the notebook. Start JupyterLab in the area directory to keep relative data and output paths consistent. If you need a named kernel, run the optional command below before starting JupyterLab:

```bash
python -m ipykernel install --user --name ds-05 --display-name "Data Science 05"
```

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

#### Current revision evidence (R2)

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 17/17 notebooks, 60 code cells — combined R1/R2 execution evidence; 3 notebooks re-executed in R2, 14 retain R1 evidence; no recorded errors (scikit-learn 1.10.0). |
| KNN CSV and K-Means PNG | **Passed** | Byte-identical to the historical artifacts |
| DBSCAN PNG | **Passed** | Regenerated; noise has an explicit marker and legend |

R2 updates the logistic regression solver/regularization API, reports ARI denominators and expands exercise solutions. The three affected notebooks (03, 07 and 16) were re-executed in the same environment with no recorded errors or warnings; the other fourteen retain the R1 execution evidence. All ten supplementary test groups passed; the regenerated DBSCAN PNG is pixel-identical to R1. These are execution and targeted test results, not proof of external generalization.

Recorded environment evidence: Python 3.14.4 (notebook metadata); scikit-learn 1.10.0, pandas 3.1.2 and NumPy 2.5.5 (notebook 17 saved output). This is not a complete lockfile. Reproduce in an isolated working copy and compare outputs before replacing published artifacts.

#### Historical validation results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 17/17 executed by an isolated Jupyter kernel |
| KNN comparison CSV | **Passed** | Numerically equivalent to the baseline |
| Clustering figures | **Passed** | 2/2 PNGs byte-identical to the baseline |

*Recorded validation: November 16, 2026. Historical evidence only. The current R2 validation is documented above; the regenerated DBSCAN figure differs from the historical artifact.*

<details>
<summary><strong>Technical validation details</strong></summary>

The revised workflow selects logistic thresholds on validation data and compares hyperparameter searches on training folds before consulting the reserved test set. The historical artifact comparison above applies only to the earlier version.

For DBSCAN, report ARI for all observations and separately for the non-noise subset, including its denominator and coverage. The all-observation calculation treats label `-1` as a label. Silhouette excluding noise is defined only when there are at least two clusters and fewer clusters than retained observations. Synthetic reference labels support descriptive comparison, not unsupervised tuning or generalization claims.

In notebook 07 the positive class is benign (label 1). The threshold is chosen by validation F1, then frozen before test evaluation. The reported binary precision, recall and F1 refer to benign cases, not malignant-case detection. Test-set precision–recall curves in notebook 10 are descriptive and must not guide threshold selection.

Permutation importance in notebook 17 describes the development model on validation data, not the refitted final model. Artificial subgroup metrics are omitted below the teaching support threshold of five observations per class; this does not certify statistical precision, fairness or causality.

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
