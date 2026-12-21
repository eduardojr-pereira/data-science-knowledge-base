<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Deep Learning

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*From neural network fundamentals and optimization to convolutional and recurrent architectures, attention mechanisms and model evaluation.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Deep Learning Foundations](./01_fundamentos_deep_learning.ipynb) | [PDF](./reference_materials/01_fundamentos_deep_learning.pdf) |
| [02 - Tensors, TensorFlow and Keras](./02_tensores_tensorflow_keras.ipynb) | [PDF](./reference_materials/02_tensores_tensorflow_keras.pdf) |
| [03 - Data Preparation for Neural Networks](./03_preparacao_para_redes.ipynb) | [PDF](./reference_materials/03_preparacao_para_redes.pdf) |
| [04 - Neuron Models and the Perceptron](./04_neuronio_perceptron.ipynb) | [PDF](./reference_materials/04_neuronio_perceptron.pdf) |
| [05 - Loss Functions, Gradients and Optimization](./05_perdas_gradientes_otimizacao.ipynb) | [PDF](./reference_materials/05_perdas_gradientes_otimizacao.pdf) |
| [06 - Backpropagation, MLP and XOR](./06_backpropagation_mlp_xor.ipynb) | [PDF](./reference_materials/06_backpropagation_mlp_xor.pdf) |
| [07 - Sequential Models with Keras](./07_keras_sequential.ipynb) | [PDF](./reference_materials/07_keras_sequential.pdf) |
| [08 - Functional API and Multi-input Models](./08_keras_functional.ipynb) | [PDF](./reference_materials/08_keras_functional.pdf) |
| [09 - Model Evaluation and Baselines](./09_avaliacao_baselines.ipynb) | [PDF](./reference_materials/09_avaliacao_baselines.pdf) |
| [10 - Hyperparameters and Initialization](./10_hiperparametros_inicializacao.ipynb) | [PDF](./reference_materials/10_hiperparametros_inicializacao.pdf) |
| [11 - Regularization, Callbacks and Early Stopping](./11_regularizacao_callbacks.ipynb) | [PDF](./reference_materials/11_regularizacao_callbacks.pdf) |
| [12 - Model Persistence and Reproducibility](./12_persistencia_reproducibilidade.ipynb) | [PDF](./reference_materials/12_persistencia_reproducibilidade.pdf) |
| [13 - Convolutions and CNN Mathematics](./13_convolucao_cnn_matematica.ipynb) | [PDF](./reference_materials/13_convolucao_cnn_matematica.pdf) |
| [14 - Convolutional Networks in Practice](./14_cnn_na_pratica.ipynb) | [PDF](./reference_materials/14_cnn_na_pratica.pdf) |
| [15 - Data Augmentation and Robustness](./15_augmentation_robustez.ipynb) | [PDF](./reference_materials/15_augmentation_robustez.pdf) |
| [16 - Neural Architectures and Transfer Learning](./16_arquiteturas_transfer_learning.ipynb) | [PDF](./reference_materials/16_arquiteturas_transfer_learning.pdf) |
| [17 - Interpretability and Computer Vision](./17_interpretabilidade_visao.ipynb) | [PDF](./reference_materials/17_interpretabilidade_visao.pdf) |
| [18 - Recurrent Networks: RNN, LSTM and GRU](./18_rnn_lstm_gru.ipynb) | [PDF](./reference_materials/18_rnn_lstm_gru.pdf) |
| [19 - Sequences, Time Series and Sentiment](./19_sequencias_series_sentimentos.ipynb) | [PDF](./reference_materials/19_sequencias_series_sentimentos.pdf) |
| [20 - Attention Mechanisms and Transformers](./20_atencao_transformers.ipynb) | [PDF](./reference_materials/20_atencao_transformers.pdf) |

> [!TIP]
> **Suggested study sequence**
>
> 1. Set up the environment and study neural network fundamentals, tensors, the perceptron and backpropagation. Consult the technical guides throughout.
> 2. Compare simple baselines with multilayer networks; explore optimization while controlling preprocessing, data splits and random seeds.
> 3. Study initialization, hyperparameters, regularization, callbacks and model persistence. Inspect validation curves before interpreting the test set.
> 4. Explore convolution, data augmentation and interpretability.
> 5. Study recurrent networks, time series, attention and Transformers, preserving temporal order in forecasts. Use the same Python environment for optional TensorFlow/Keras laboratories, authorize them explicitly and distinguish trained models from demonstrations with random weights.

#### Datasets and Outputs

The notebooks use synthetic data and datasets supplied by scikit-learn. No external dataset is required. Optional neural laboratories should not download external model weights without explicit setup.

**Scope of the experiments.** Building a network, checking tensor shapes and running forward passes do not demonstrate end-to-end training. The MobileNetV2 transfer-learning procedure is documented only; no pretrained weights were downloaded or used.

<details>
<summary><strong>Generated outputs</strong></summary>

The eight core artifacts and the optional CNN training history from notebook 14 make up the nine versioned files below. Never load an untrusted serialized model.

| Notebook | File | Format |
| :---: | --- | :---: |
| [07](./07_keras_sequential.ipynb) | [`07_metricas_sequential.csv`](./outputs/07_metricas_sequential.csv) | CSV |
| [09](./09_avaliacao_baselines.ipynb) | [`09_metricas_baselines.csv`](./outputs/09_metricas_baselines.csv) | CSV |
| [10](./10_hiperparametros_inicializacao.ipynb) | [`10_resultados_grid_search.csv`](./outputs/10_resultados_grid_search.csv) | CSV |
| [11](./11_regularizacao_callbacks.ipynb) | [`11_regularizacao_resultado.csv`](./outputs/11_regularizacao_resultado.csv) | CSV |
| [12](./12_persistencia_reproducibilidade.ipynb) | [`12_pipeline_logistic_regression.joblib`](./outputs/12_pipeline_logistic_regression.joblib) | JOBLIB |
| [12](./12_persistencia_reproducibilidade.ipynb) | [`12_pipeline_metadata.json`](./outputs/12_pipeline_metadata.json) | JSON |
| [14](./14_cnn_na_pratica.ipynb) | [`14_historico_treinamento_cnn.csv`](./outputs/14_historico_treinamento_cnn.csv) | CSV |
| [17](./17_interpretabilidade_visao.ipynb) | [`17_mapa_saliencia_numerica.png`](./outputs/17_mapa_saliencia_numerica.png) | PNG |
| [19](./19_sequencias_series_sentimentos.ipynb) | [`19_previsoes_series_temporais.csv`](./outputs/19_previsoes_series_temporais.csv) | CSV |

The CSVs from notebooks 07, 09 and 11 contain results from scikit-learn MLP exercises, not Keras training histories. In notebook 10, `mean_test_score` and `std_test_score` refer to validation folds within the training set (GridSearchCV terminology), not the reserved test set. The experiments involve different tasks and metrics and should not be ranked together.

</details>

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Understanding Deep Learning | Simon J. D. Prince | 2023 | [Online](https://udlbook.github.io/udlbook/) |
| Dive into Deep Learning (2nd ed., online; version 2026.12.02 consulted on December 14, 2026) | Alexander J. Smola | 2026 | [Online](https://d2l.ai/) |

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Deep Learning | Goodfellow, Bengio & Courville | 2016 | [Online](https://www.deeplearningbook.org/) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/) |
| Data Analysis | [pandas](https://pandas.pydata.org/docs/) |
| Data Visualization | [Matplotlib](https://matplotlib.org/stable/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Model Persistence | [joblib](https://joblib.readthedocs.io/) |
| Deep Learning (optional) | [TensorFlow](https://www.tensorflow.org/guide), [Keras](https://keras.io/guides/) |

> [!NOTE]
> Core Python dependency versions are pinned in [`requirements.txt`](./requirements.txt). JupyterLab is installed separately. TensorFlow CPU and Keras are optional; the versions tested in the shared environment are documented under [Setup and Installation](#installation).

#### Additional references

- [Keras serialization and saving guide](https://keras.io/guides/serialization_and_saving/)

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 07_deep_learning
cd 07_deep_learning
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 07_deep_learning
cd 07_deep_learning
```

**Full clone.** Open `07_deep_learning` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt "jupyterlab==4.6.7"
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Check `sys.executable` in the selected kernel. These commands are an alternative setup, not a validation of Windows compatibility or authorization to run optional labs.

</details>

#### 3. Install dependencies and verify the environment

```bash
python -m pip install --only-binary=:all: -r requirements.txt "jupyterlab==4.6.7"
python -m pip check
```

#### 4. Start JupyterLab and verify the kernel

If you need a named kernel, register it before starting JupyterLab.

```bash
python -m ipykernel install --user --name ds-07 --display-name "Data Science 07"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

The following optional installation command is a candidate: use it only after checking compatible wheels and the authenticated installation plan in an isolated environment. Stop if binary-only resolution fails. A successful `pip check` does not by itself establish runtime compatibility.

```bash
python -m pip install --only-binary=:all: "tensorflow-cpu==2.22.0" "keras==3.16.0"
python -m pip check
```

<details>
<summary><strong>Unified environment and optional neural laboratories</strong></summary>

**Reference environment:** `kb-env`, Python 3.14.4, Linux x86_64, TensorFlow CPU 2.22.0, Keras 3.16.0, Protobuf 7.37.0 and wrapt 2.5.2. Core exercises and optional neural laboratories use the same kernel. Earlier saved outputs were produced with prerelease dependencies.

On December 13, 2026, targeted regression tests of 20 cells across 17 notebooks passed in an isolated environment using stable versions. The subsequent official update passed dependency checks and targeted tests of the shared environment. No new full execution of this study area, clean installation or validation on other platforms is claimed.

The `requirements.txt` file pins direct dependencies, not every transitive dependency. Check conflicts before installing packages into an existing environment and avoid indiscriminate upgrades or downgrades.

Choose core exercises only, neural execution, or neural execution with isolated export before starting a new server. Close the previous server and clear the existing authorization variables in a dedicated terminal in the study area directory. The following commands use Bash on Linux.

```bash
unset KBA_A07_NEURAL KBA_A07_EXPORT KBA_A07_NOTEBOOK_ROOT KBA_A07_EXPORT_DIR
```

For core-only mode, proceed directly to the launch step below. For neural CPU execution, set:

```bash
export KBA_A07_NEURAL=1
export KERAS_BACKEND=tensorflow CUDA_VISIBLE_DEVICES=-1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
```

Only for neural execution with isolated export, also set:

```bash
export KBA_A07_NOTEBOOK_ROOT="$(pwd -P)"
export KBA_A07_EXPORT_DIR="$(mktemp -d "${TMPDIR:-/tmp}/kba-a07-exports.XXXXXX")"
export KBA_A07_EXPORT=1
```

After all selected settings, launch JupyterLab once from the same shell:

```bash
python -m jupyterlab
```

Notebook 14 requires actual CNN training in the current session before exporting its history. Do not run its final export cell without neural training. To return to core-only mode, close the authorized server, unset the four authorization variables above and launch a new server.

The destination must be outside the notebook tree and any Git repository. Each export creates a new directory without overwriting versioned outputs. Run notebooks individually, restart the kernel before running all cells, and shut it down afterwards. Never load untrusted Joblib models. Actual MobileNetV2 transfer learning was not executed; no external weights were downloaded. These authorization commands are for Linux; adapt environment configuration on other compatible platforms.

</details>

---

<a id="validation"></a>

### Testing and Validation

<a id="validation-results"></a>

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

<details>
<summary><strong>Technical validation details</strong></summary>

**Notebook preservation.** All 74 code-cell sources and IDs were preserved in the manual stage.

**MLP convergence and evaluation.** Three convergence issues were resolved; the iteration limits and actual iteration counts were 1,500/179, 1,600/1,299 and 800/421. The regressor scales its target using training data only. All three experiments disable internal early stopping and retain the external test set.

**Model persistence.** Keras and Joblib persistence was demonstrated only with models created in the session. No historical binary was deserialized.

**Warnings and limitations.** The CNN output contains five memory-allocation warnings but no execution errors. Keras/NumPy deprecation warnings from earlier reruns remain a limitation of the version combination. Historical page locations for chapters 06–20 were not confirmed, and the PDFs were not revised in this stage. Clean installation, external generalization and actual transfer learning with pretrained weights were not evaluated.

**CNN training and evaluation.** The recorded experiment uses 160 synthetic 12×12 grayscale images with horizontal or vertical bars and noise, not MNIST, Fashion-MNIST or CIFAR. The training, validation and test sets contain 96, 24 and 40 images, respectively. The CSV records training and validation history only; accuracy on the separate 40-image test set is recorded in the notebook's standard output. The experiment does not establish generalization to real images or a direct comparison with the separate linear baseline.

**Time series forecasting.** Notebook 19 evaluates one-step-ahead forecasts using observed preceding values, with 46 chronological test targets. The published CSV yields an MAE of approximately 0.18873 for Ridge and 0.18949 for the last-value baseline. These nearly equal results do not demonstrate a meaningful improvement or recursive long-horizon forecasting.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the environment with `python -m pip check`. Select its kernel and the execution mode described under [installation](#installation), authorizing optional laboratories or isolated export only when necessary. Restart the kernel before running each notebook and examine the metrics, warnings, tables, plots and hashes. Models and training histories may be nondeterministic, so do not require byte-for-byte equality.

</details>

> [!CAUTION]
> Results are educational; they are not production-performance validation. Never deserialize untrusted `.joblib` files.

**Historical serialization traceability (notebook 12):** the historical export-cell output records Python 3.14.4, scikit-learn 1.9.1 and NumPy 2.5.4. The Joblib version is not established. The [published artifact](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/3f902438354cd571712bb69d91ce527e496ff5e6/07_deep_learning/outputs/12_pipeline_logistic_regression.joblib) is 1,409 bytes, Git blob `a554cb241754c2e11eccfe1fa913cf3a7b277b6a`. The scikit-learn version is also present in the binary bytes. This is a historical record, not a reproduced environment or dependency lock; it does not establish binary identity with a new execution. The historical model was not deserialized in this review.

Current published pair (baseline 789c68c): the 1,418-byte Joblib artifact has Git blob d10ca32c08384771407651b5a85040bc1620b58c and SHA-256 2a17e3bdddf825a54edb936a4604b0625ba9ed01dc936d35321de444cca024fe, matching the published JSON manifest. The manifest records Python 3.14.4, scikit-learn 1.10.0, NumPy 2.5.5 and Joblib 1.6.0. This is distinct from the historical artifact above. Byte integrity does not establish safe deserialization or independent reproduction.
