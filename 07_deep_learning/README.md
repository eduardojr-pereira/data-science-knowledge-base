<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Deep Learning

*A progressive, reproducible course in neural-network foundations, model evaluation, CNNs, RNNs and attention.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Study neural networks from tensor operations, optimization and backpropagation to multilayer, convolutional, recurrent and attention-based architectures. Compare baselines, regularization, model persistence and temporal evaluation; the core exercises and optional TensorFlow/Keras laboratories distinguish mathematical demonstrations from actual training and from pretrained-model inference.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents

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
> **Recommended Learning Path**
>
> 1. Configure the core environment; use the guides while progressing from tensors to backpropagation.
> 2. Compare a simple baseline with neural architectures; control preprocessing, data splits and random seeds.
> 3. Vary initialization, regularization and callbacks; inspect validation curves before interpreting the test set.
> 4. Study convolution, augmentation, recurrent networks and attention; preserve temporal ordering in forecasting.
> 5. Use the same Python environment and explicitly authorize optional TensorFlow/Keras laboratories; distinguish trained models from demonstrations with random weights.

#### Datasets

No mandatory external dataset is included. The notebooks use synthetic examples or datasets distributed with scikit-learn; optional neural labs should not download external model weights without explicit setup.

The experiments use synthetic data and bundled scikit-learn datasets. Architecture construction, shape checks and forward passes are not equivalent to end-to-end training. The MobileNetV2 transfer-learning procedure is documentary; no pretrained weights were downloaded or used in that experiment.

<details>
<summary><strong>Generated Outputs</strong></summary>

Nine versioned artifacts: eight core artifacts and the optional CNN training history from notebook 14. Never load an untrusted serialized model.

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

The CSVs for notebooks 07, 09 and 11 report scikit-learn MLP exercises, not Keras training histories. In notebook 10, mean_test_score and std_test_score refer to validation folds within training data (GridSearchCV terminology), not the reserved holdout. The experiments use distinct tasks and metrics and should not be ranked together.

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

```text
07_deep_learning/
├── 01_fundamentos_deep_learning.ipynb
├── 02_tensores_tensorflow_keras.ipynb
├── 03_preparacao_para_redes.ipynb
├── 04_neuronio_perceptron.ipynb
├── 05_perdas_gradientes_otimizacao.ipynb
├── 06_backpropagation_mlp_xor.ipynb
├── 07_keras_sequential.ipynb
├── 08_keras_functional.ipynb
├── 09_avaliacao_baselines.ipynb
├── 10_hiperparametros_inicializacao.ipynb
├── 11_regularizacao_callbacks.ipynb
├── 12_persistencia_reproducibilidade.ipynb
├── 13_convolucao_cnn_matematica.ipynb
├── 14_cnn_na_pratica.ipynb
├── 15_augmentation_robustez.ipynb
├── 16_arquiteturas_transfer_learning.ipynb
├── 17_interpretabilidade_visao.ipynb
├── 18_rnn_lstm_gru.ipynb
├── 19_sequencias_series_sentimentos.ipynb
├── 20_atencao_transformers.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── outputs/
│   ├── 07_metricas_sequential.csv
│   ├── 09_metricas_baselines.csv
│   ├── 10_resultados_grid_search.csv
│   ├── 11_regularizacao_resultado.csv
│   ├── 12_pipeline_logistic_regression.joblib
│   ├── 12_pipeline_metadata.json
│   ├── 14_historico_treinamento_cnn.csv
│   ├── 17_mapa_saliencia_numerica.png
│   └── 19_previsoes_series_temporais.csv
└── reference_materials/
    ├── 01_fundamentos_deep_learning.pdf
    ├── 02_tensores_tensorflow_keras.pdf
    ├── 03_preparacao_para_redes.pdf
    ├── 04_neuronio_perceptron.pdf
    ├── 05_perdas_gradientes_otimizacao.pdf
    ├── 06_backpropagation_mlp_xor.pdf
    ├── 07_keras_sequential.pdf
    ├── 08_keras_functional.pdf
    ├── 09_avaliacao_baselines.pdf
    ├── 10_hiperparametros_inicializacao.pdf
    ├── 11_regularizacao_callbacks.pdf
    ├── 12_persistencia_reproducibilidade.pdf
    ├── 13_convolucao_cnn_matematica.pdf
    ├── 14_cnn_na_pratica.pdf
    ├── 15_augmentation_robustez.pdf
    ├── 16_arquiteturas_transfer_learning.pdf
    ├── 17_interpretabilidade_visao.pdf
    ├── 18_rnn_lstm_gru.pdf
    ├── 19_sequencias_series_sentimentos.pdf
    └── 20_atencao_transformers.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Understanding Deep Learning | Simon J. D. Prince | 2023 | [Online](https://udlbook.github.io/udlbook/) |
| Dive into Deep Learning (2nd ed., online; version 2026.12.02 consulted on December 14, 2026) | Alexander J. Smola | 2026 | [Online](https://d2l.ai/) |

#### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Deep Learning | Goodfellow, Bengio & Courville | 2016 | [Online](https://www.deeplearningbook.org/) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programming and notebook development

> [`NumPy`](https://numpy.org/doc/stable/) · [`pandas`](https://pandas.pydata.org/docs/) · [`Matplotlib`](https://matplotlib.org/stable/)
>
> Numerical computing and visualization

> [`scikit-learn`](https://scikit-learn.org/stable/) · [`joblib`](https://joblib.readthedocs.io/)
>
> Machine learning and persistence

> [`TensorFlow`](https://www.tensorflow.org/guide) · [`Keras`](https://keras.io/guides/)
>
> Optional neural laboratories

> [!NOTE]
> Core Python dependencies are pinned in [`requirements.txt`](./requirements.txt); JupyterLab is installed separately. TensorFlow CPU and Keras are optional, with the tested shared-runtime versions documented under [Setup and Installation](#installation).

<details>
<summary><strong>Additional References</strong></summary>

- [Deep Learning Book](https://www.deeplearningbook.org/)
- [Keras serialization and saving guide](https://keras.io/guides/serialization_and_saving/)

</details>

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
git sparse-checkout set 07_deep_learning
cd 07_deep_learning
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 07_deep_learning
cd 07_deep_learning
```

If you already cloned the full repository, simply open `07_deep_learning`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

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
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt "jupyterlab==4.6.7"
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Check `sys.executable` in the selected kernel. This alternative does not authorize optional labs or establish Windows compatibility.

</details>

**3. Install dependencies and verify the environment**

```bash
python -m pip install --only-binary=:all: -r requirements.txt "jupyterlab==4.6.7"
python -m pip check
```

**4. Select the environment and start JupyterLab**

```bash
python -m jupyterlab
```

Select the kernel associated with the active environment and verify `sys.executable` in the notebook. Start JupyterLab in the area directory to keep relative data and output paths consistent. If you need a named kernel, run the optional command below before starting JupyterLab:

```bash
python -m ipykernel install --user --name ds-07 --display-name "Data Science 07"
```

Optional additional installation (candidate command; run only after checking compatible wheels and the authenticated installation plan in an isolated environment). Stop if binary-only resolution fails. A successful `pip check` alone does not establish runtime compatibility.

```bash
python -m pip install --only-binary=:all: "tensorflow-cpu==2.22.0" "keras==3.16.0"
python -m pip check
```

<details>
<summary><strong>Unified environment and optional neural laboratories</strong></summary>

**Validated environment:** `kb-env`, Python 3.14.4, Linux x86_64, TensorFlow CPU 2.22.0, Keras 3.16.0, Protobuf 7.37.0 and wrapt 2.5.2. Core exercises and neural laboratories use the same kernel. Earlier saved outputs were produced with prerelease dependencies. On December 13, 2026, targeted regression of 20 cells in 17 notebooks passed in an isolated environment with the stable versions; the subsequent official update passed dependency checks and targeted shared-runtime tests. No new full A07 execution, clean installation or other-platform validation is claimed. `requirements.txt` pins direct dependencies, not a full transitive lock. Check conflicts before installing into an existing environment; do not indiscriminately upgrade or downgrade packages.

Choose core-only, neural-only or neural plus isolated export before launching a new server. Stop the previous server and clear old authorization flags in a dedicated shell in the discipline directory. The commands below are for Bash/Linux.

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

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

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

*Recorded validation: December 12, 2026. Saved counters and outputs reconciled with sources and local replay; not independent proof of manual kernel invocation.*

Stable-runtime follow-up (December 13, 2026): targeted regression of 20 cells across 17 notebooks and shared-runtime checks, as described under Installation. This was not a new full execution or clean-installation test.

<details>
<summary><strong>Technical validation details</strong></summary>

All 74 code sources and cell IDs were preserved in the manual stage. Three MLP convergence problems were resolved; iteration limits/actual counts were 1,500/179, 1,600/1,299 and 800/421. The regressor scales its target using training data only; all three experiments disable internal early stopping and preserve the external test set. The CNN uses 96/24/40 synthetic training/validation/test images; the linear baseline is a different experiment. Keras and Joblib persistence were demonstrated only with models created in the session; no historical binary was deserialized. CNN output contains five memory-allocation warnings, without execution errors. Internal Keras/NumPy deprecation warnings from earlier replay remain a version-combination limitation. Historical page locations for chapters 06–20 were not confirmed. Clean installation, external generalization and actual pretrained transfer learning were not evaluated. PDFs were not remediated in this stage.

The recorded CNN experiment uses 160 synthetic 12×12 grayscale images with horizontal or vertical bars and noise, not MNIST, Fashion-MNIST or CIFAR. The CSV contains training and validation history only; the separate 40-image test accuracy is recorded in notebook stdout. No real-image generalization or direct comparison against the separate linear experiment is established.

Notebook 19 evaluates one-step-ahead forecasts with observed preceding values, on 46 chronological test targets. The published CSV yields MAE about 0.18873 (Ridge) and 0.18949 (last-value baseline); these nearly equal results do not demonstrate a meaningful improvement or recursive long-horizon forecasting.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the environment with `python -m pip check`. Use its kernel, choose the execution mode as described in [installation](#installation) and authorize labs or isolated export only when needed; restart and run each notebook, inspect metrics, warnings, tables, plots and hashes. Do not require binary equality of potentially nondeterministic models or training histories.

</details>

> [!CAUTION]
> Results are educational; they are not production-performance validation. Never deserialize untrusted `.joblib` files.

**Historical serialization traceability (notebook 12):** the historical export-cell output records Python 3.14.4, scikit-learn 1.9.1 and NumPy 2.5.4. The Joblib version is not established. The [published artifact](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/3f902438354cd571712bb69d91ce527e496ff5e6/07_deep_learning/outputs/12_pipeline_logistic_regression.joblib) is 1,409 bytes, Git blob `a554cb241754c2e11eccfe1fa913cf3a7b277b6a`. The scikit-learn version is also present in the binary bytes. This is a historical record, not a reproduced environment or dependency lock; it does not establish binary identity with a new execution. The historical model was not deserialized in this review.

Current published pair (baseline 789c68c): the 1,418-byte Joblib artifact has Git blob d10ca32c08384771407651b5a85040bc1620b58c and SHA-256 2a17e3bdddf825a54edb936a4604b0625ba9ed01dc936d35321de444cca024fe, matching the published JSON manifest. The manifest records Python 3.14.4, scikit-learn 1.10.0, NumPy 2.5.5 and Joblib 1.6.0. This is distinct from the historical artifact above. Byte integrity does not establish safe deserialization or independent reproduction.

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
