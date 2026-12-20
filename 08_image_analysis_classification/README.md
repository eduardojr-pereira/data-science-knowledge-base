<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Image Analysis and Classification

*A progressive path through image processing, classical descriptors, classification, detection and responsible evaluation.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Explore image representation, sampling, filtering, segmentation and feature extraction before studying visual classification, detection, face analysis and neural-network inference. The notebooks combine synthetic and built-in images with reproducible local experiments; opt-in dlib, TensorFlow and ONNX laboratories demonstrate specific capabilities without establishing biometric accuracy or real-world robustness.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents


**Environment and execution:** select the kernel of your own isolated virtual environment (for example, `.venv`). OpenCV and scikit-image are required in chapters that import them. dlib, TensorFlow and ONNX are optional and disabled by default in notebooks 13–15; set `EXECUTAR_DLIB`, `EXECUTAR_CNN` or `EXECUTAR_ONNX` only for deliberate manual execution in disposable copies, without modifying the published notebooks. No automatic installation. Historical environments and validation results below are not installation requirements.

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - Computer Vision Foundations](./01_fundamentos_visao_computacional.ipynb) | [PDF](./reference_materials/01_fundamentos_visao_computacional.pdf) |
| [02 - Pixels, Sampling and Quantization](./02_pixels_amostragem_quantizacao.ipynb) | [PDF](./reference_materials/02_pixels_amostragem_quantizacao.pdf) |
| [03 - Color Spaces, Histograms and Contrast](./03_cores_histogramas_realce.ipynb) | [PDF](./reference_materials/03_cores_histogramas_realce.pdf) |
| [04 - Filtering, Smoothing and Noise](./04_filtragem_ruido.ipynb) | [PDF](./reference_materials/04_filtragem_ruido.pdf) |
| [05 - Edges, Gradients and Mathematical Morphology](./05_bordas_gradientes_morfologia.ipynb) | [PDF](./reference_materials/05_bordas_gradientes_morfologia.pdf) |
| [06 - Thresholding, Segmentation and Connected Components](./06_limiarizacao_segmentacao_contornos.ipynb) | [PDF](./reference_materials/06_limiarizacao_segmentacao_contornos.pdf) |
| [07 - Geometric Transformations and Interpolation](./07_geometria_interpolacao.ipynb) | [PDF](./reference_materials/07_geometria_interpolacao.pdf) |
| [08 - Histogram of Oriented Gradients (HOG)](./08_descritores_hog.ipynb) | [PDF](./reference_materials/08_descritores_hog.pdf) |
| [09 - SVM, OCR and Visual Classification](./09_svm_ocr_classificacao.ipynb) | [PDF](./reference_materials/09_svm_ocr_classificacao.pdf) |
| [10 - Object Detection with Haar Cascades](./10_detector_haar_cascade.ipynb) | [PDF](./reference_materials/10_detector_haar_cascade.pdf) |
| [11 - Face Detection: Pipelines and Detection Quality](./11_deteccao_facial_pipeline.ipynb) | [PDF](./reference_materials/11_deteccao_facial_pipeline.pdf) |
| [12 - Eigenfaces, Fisherfaces and LBPH](./12_eigenfaces_fisherfaces_lbph.ipynb) | [PDF](./reference_materials/12_eigenfaces_fisherfaces_lbph.pdf) |
| [13 - HOG, dlib and Trainable Detectors](./13_hog_dlib_detectores.ipynb) | [PDF](./reference_materials/13_hog_dlib_detectores.pdf) |
| [14 - CNNs and Transfer Learning for Visual Classification](./14_cnn_transfer_learning_visual.ipynb) | [PDF](./reference_materials/14_cnn_transfer_learning_visual.pdf) |
| [15 - ONNX, Visual Inference and Modern Models](./15_onnx_inferencia_moderna.ipynb) | [PDF](./reference_materials/15_onnx_inferencia_moderna.pdf) |
| [16 - Evaluation, Robustness, Privacy and Reproducibility](./16_avaliacao_etica_reproducibilidade.ipynb) | [PDF](./reference_materials/16_avaliacao_etica_reproducibilidade.pdf) |

> [!TIP]
> **Recommended Learning Path**
>
> 1. Configure the core environment; review pixel representation and compare spatial resampling with intensity quantization.
> 2. Experiment with filters, thresholds, morphology, interpolation and HOG; inspect the effect on image features.
> 3. Compare classifiers only under compatible protocols; distinguish detection from identification and check box formats and IoU.
> 4. Use the guides to review assumptions, and run optional laboratories only with explicit opt-in in a compatible isolated virtual environment.
> 5. Document the distinction between synthetic experiments and real-image evaluation, including fairness and privacy limits.

#### Datasets

**No external dataset is mandatory, and no local `datasets/` files need to be distributed.** Notebooks 01, 08, 09 and 12 use scikit-learn `load_digits()`; notebooks 02–07, 10, 13 and 14 use scikit-image demonstration images (`camera()`, `astronaut()`, `coins()`, etc.); the remaining notebooks use synthetic arrays or NumPy examples. These built-in teaching examples must not be presented as real-world model-validation datasets.

See the original dataset and image documentation ([scikit-learn digits](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html), [scikit-image data](https://scikit-image.org/docs/stable/api/skimage.data.html)). Third-party image and dataset terms apply also to embedded notebook figures.

<details>
<summary><strong>Generated Outputs</strong></summary>

No separate output artifacts are required. Figures and numeric results are embedded in notebooks. Notebook 02 distinguishes spatial resampling and intensity quantization; its reconstruction errors refer to the specific demonstration image and are not compression-file size measurements. No empty output directory is required.

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

```text
08_image_analysis_classification/
├── 01_fundamentos_visao_computacional.ipynb
├── 02_pixels_amostragem_quantizacao.ipynb
├── 03_cores_histogramas_realce.ipynb
├── 04_filtragem_ruido.ipynb
├── 05_bordas_gradientes_morfologia.ipynb
├── 06_limiarizacao_segmentacao_contornos.ipynb
├── 07_geometria_interpolacao.ipynb
├── 08_descritores_hog.ipynb
├── 09_svm_ocr_classificacao.ipynb
├── 10_detector_haar_cascade.ipynb
├── 11_deteccao_facial_pipeline.ipynb
├── 12_eigenfaces_fisherfaces_lbph.ipynb
├── 13_hog_dlib_detectores.ipynb
├── 14_cnn_transfer_learning_visual.ipynb
├── 15_onnx_inferencia_moderna.ipynb
├── 16_avaliacao_etica_reproducibilidade.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
└── reference_materials/
    ├── 01_fundamentos_visao_computacional.pdf
    ├── 02_pixels_amostragem_quantizacao.pdf
    ├── 03_cores_histogramas_realce.pdf
    ├── 04_filtragem_ruido.pdf
    ├── 05_bordas_gradientes_morfologia.pdf
    ├── 06_limiarizacao_segmentacao_contornos.pdf
    ├── 07_geometria_interpolacao.pdf
    ├── 08_descritores_hog.pdf
    ├── 09_svm_ocr_classificacao.pdf
    ├── 10_detector_haar_cascade.pdf
    ├── 11_deteccao_facial_pipeline.pdf
    ├── 12_eigenfaces_fisherfaces_lbph.pdf
    ├── 13_hog_dlib_detectores.pdf
    ├── 14_cnn_transfer_learning_visual.pdf
    ├── 15_onnx_inferencia_moderna.pdf
    └── 16_avaliacao_etica_reproducibilidade.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Computer Vision: Algorithms and Applications (2nd ed.) | Richard Szeliski | 2022 | [Online](https://szeliski.org/Book/) |

#### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Programming Computer Vision with Python | Jan Erik Solem | 2012 | [Reference](https://www.oreilly.com/library/view/programming-computer-vision/9781449341916/) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programming and notebook development

> [`NumPy`](https://numpy.org/doc/stable/) · [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`Matplotlib`](https://matplotlib.org/stable/)
>
> Scientific computing and visualization

> [`scikit-image`](https://scikit-image.org/docs/stable/) · [`scikit-learn`](https://scikit-learn.org/stable/) · [`OpenCV 4.x`](https://docs.opencv.org/4.x/) · [OpenCV 5.x](https://docs.opencv.org/5.x/)
>
> Image processing and classification

> [`dlib`](https://dlib.net/) · [`TensorFlow`](https://www.tensorflow.org/guide) · [`Keras`](https://keras.io/guides/) · [`ONNX Runtime`](https://onnxruntime.ai/docs/)
>
> Optional isolated laboratories

> [!NOTE]
> Python dependencies are listed in [`requirements.txt`](./requirements.txt). Additional tools and installation requirements are described in [Setup and Installation](#installation).

The optional laboratories are integrated into notebooks 13–15 and disabled by default. In the same virtual environment as the kernel, deliberately install only the optional dependencies needed: dlib, TensorFlow/Keras or ONNX/ONNX Runtime. Check compatibility with your Python and platform; historical test versions are references, not installation guarantees. See the [recorded laboratory procedures](#optional-validation).

For optional laboratories, first verify the required packages in the same isolated environment as the notebook kernel: dlib (13), TensorFlow/Keras (14), or ONNX and ONNX Runtime (15). Use only compatible, authorized packages or locally verified artifacts. Do not execute the archived environment activation commands as current setup instructions. If a dependency is unavailable, leave the laboratory disabled and record it as not executed.

Run optional laboratories only in disposable notebook copies, with the corresponding flag explicitly enabled and the active virtual-environment interpreter verified. Do not publish the enabled flag or replace the canonical default outputs with optional-run outputs. A skipped lab is not a pass. Other platforms and environment layouts must be verified separately.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

For a fresh installation, create your own virtual environment as described below. If you already have a compatible isolated Python environment, activate it and skip creating `.venv`. Follow the option in step 1 that matches your existing checkout.

**1. Download only this area (Git 2.26 or later)**

On your first visit, use Sparse Checkout and Partial Clone to download this area's contents, retaining the root files and a shallow history (`--depth 1`, only the latest commit of the cloned branch). Consult historical references on GitHub; the stated Git minimum is functional, not a security recommendation:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 08_image_analysis_classification
cd 08_image_analysis_classification
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 08_image_analysis_classification
cd 08_image_analysis_classification
```

If you already cloned the full repository, simply open `08_image_analysis_classification`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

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
.\.venv\Scripts\python.exe -m pip install -r requirements.txt ipykernel
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Check `sys.executable` in the selected kernel. This alternative does not authorize optional labs or establish Windows compatibility.

</details>

**3. Install dependencies and verify the environment**

```bash
python -m pip install -r requirements.txt ipykernel
python -m pip check
```

The JupyterLab minimum reflects the recorded security baseline; it does not guarantee comprehensive security or clean installation on every platform.

JupyterLab is declared in the requirements; ipykernel is installed alongside them. The core dependencies are unpinned; this is not a validated cross-platform lockfile. Record the resolved versions and check compatibility before running the notebooks.

**4. Select the environment and start JupyterLab**

```bash
python -m jupyterlab
```

Select the kernel associated with the active environment and verify `sys.executable` in the notebook. Start JupyterLab in the area directory to keep relative data and output paths consistent. If you need a named kernel, run the optional command below before starting JupyterLab:

```bash
python -m ipykernel install --user --name ds-08 --display-name "Data Science 08"
```

Notebook 10 reads `haarcascade_frontalface_default.xml` from the installed OpenCV package via `cv2.data.haarcascades`; it does not require webcam access, downloading data or using personal biometric data. Validate installed package compatibility on your platform.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

<a id="current-p36-focused-validation--december-12-2026"></a>

#### P36 validation — December 12–13, 2026

| Verification | Status | Result |
| --- | :---: | --- |
| Focused functional and application controls | Passed | 20/20; seven diagnostic figures reviewed |
| CNN optional laboratory | Passed | CPU, 3,826 parameters, two epochs, 60/20 synthetic split; test accuracy 1.0 vs majority baseline 0.5 |
| ONNX optional laboratory | Passed | ONNX 1.23.2 / Runtime 1.32.0; CPU; maximum absolute error vs NumPy 0.0 |
| dlib optional laboratory | Passed | dlib 20.0.1, locally built from official source for Python 3.14.4 (CPU); one candidate on the sample image, zero on the blank control; no ground truth; opt-in remains disabled |

These are bounded results from the earlier execution in `~/kb-env` (Python 3.14.4, scikit-image 0.26.0, OpenCV 5.1.0, TensorFlow CPU 2.22.0-rc0 and Keras nightly). On December 13, 2026, all 16 notebooks (41 code cells) ran in separate local kernels without execution errors; the three optional laboratories also passed in separate opt-in copies. Saved outputs correspond to the default runs, with opt-in disabled; the optional results are reported above. The November results below remain historical. This is not a real-image classification or biometric benchmark, a pretrained-model validation, a clean or cross-platform installation test, or a PDF review.

The dlib 20.0.1 wheel locally built from official source (CPU, no GUI) was hash-verified; availability on other platforms is not established. Core notebooks do not require this build and no automatic installation is performed.

The earlier full execution used prerelease versions. On December 13, 2026, the official `~/kb-env` adopted TensorFlow CPU 2.22.0, Keras 3.16.0, Protobuf 7.37.0 and wrapt 2.5.2. Targeted CNN and ONNX runtime tests passed on the updated environment (synthetic accuracy 1.0 and arithmetic error 0.0); 159 other distribution versions were preserved and `pip check` passed. The 16-notebook full run and dlib opt-in evidence predate this update; saved outputs were retained, not represented as a new full run.

A subsequent static documentation review found 41/41 saved code-cell execution counters across 16 notebooks, no stored error outputs, and all three optional flags disabled. This inspection does not reproduce the optional tests or authenticate their original receipts.

#### Historical validation results — November 2026

| Verification | Status | Result |
| --- | :---: | --- |
| Main notebook execution | **Passed** | 16/16 · author local run, 14 Nov |
| Core revalidation | **Passed** | 16/16 · isolated copies; 02 and 11 rerun locally |
| Separate optional smoke tests | **Passed** | 3/3 · dlib, TensorFlow, ONNX |
| Integrated optional laboratories | **Passed** | 13, 14, 15 · saved local results |

*Recorded validation: November 2026 (initial review November 14). Historical evidence, not a new execution audit.*

<details>
<summary><strong>Technical validation details</strong></summary>

#### Scientific finalization — November 2026

Following the original November 14 review recorded below, the complete core was executed again in isolated notebook copies (**16/16 passed**). The scientific corrections to notebooks [02](./02_pixels_amostragem_quantizacao.ipynb) and [11](./11_deteccao_facial_pipeline.ipynb) were also executed locally without errors, as confirmed by the author. Notebook 02 now distinguishes spatial resampling from **2-bit and 4-bit intensity quantization**, with reconstruction comparisons. Notebook 11 handles invalid or zero-area XYXY boxes safely in the **intersection over union (IoU)** calculation.

Haar detections use XYWH boxes; convert to XYXY before using notebook 11's IoU function. The function rejects malformed, non-finite or inverted boxes and returns zero for a zero-area union. The example boxes are synthetic. Candidate detections on demonstration images do not establish detection accuracy or biometric identification performance.

The digits examples compare distinct pipelines: HOG + LinearSVC and scaled pixels + RBF SVC use the same recorded stratified split, whereas PCA + LDA uses a different seed. Differences are descriptive, not an isolated estimate of feature effects. The PCA + LDA example illustrates the mathematical idea of face descriptors on digits; it is not a face-recognition benchmark or an empirical validation of LBPH.

The bootstrap examples are illustrative: resampling by person preserves within-person dependence in the grouped fixture, unlike independent observation resampling. Small samples and synthetic labels do not support demographic fairness conclusions or a general coverage guarantee.

Executable, optional laboratories were added directly to notebooks 13–15. Historically they ran from the main Python kernel by invoking their respective isolated environments; these are the saved historical results:

| Notebook | New integrated experiment | Observed result and scientific scope |
|---|---|---|
| [13 — dlib](./13_hog_dlib_detectores.ipynb) | HOG frontal-face detector in `~/dlib-env` | dlib **20.0.1**; one candidate on the sample image; zero on an empty control. **No ground truth or face-recognition accuracy**. |
| [14 — CNN](./14_cnn_transfer_learning_visual.ipynb) | Small CNN trained from scratch in `~/deep-learning-env` | TensorFlow **2.22.0-rc0**; **2 epochs**, 60 training and 20 test synthetic samples; 1.0 synthetic test accuracy. **No pretrained weights, real-image benchmark, or validated transfer learning**. |
| [15 — ONNX](./15_onnx_inferencia_moderna.ipynb) | ONNX arithmetic image-tensor graph evaluated in `~/onnx-env` | ONNX Runtime **1.32.0**, `CPUExecutionProvider`; maximum numerical difference from NumPy **0.0**. **Not an image-classification model**. |

The laboratory cells are optional; the environments listed above describe the historical runs; failure to locate an optional environment is **not** proof of a successful laboratory run. The notebooks contain saved outputs from the default runs; optional laboratory results are documented separately. No external datasets, mandatory exported artifacts, model-weight downloads, or new `outputs/` files are required. All results are educational demonstrations, not evidence of production-level accuracy, robustness, fairness, or biometric identification.

The optional CNN trains from scratch on 80 synthetic RGB images with vertical or horizontal stripes: 60 training and 20 test images, two epochs, no separate validation split. The recorded 100% test accuracy is specific to this fixture. The ONNX exercise checks tensor layout and arithmetic agreement with NumPy, not visual classification or pretrained inference.

**Historical note:** the separate smoke tests below describe the earlier November 14 validation, before these three laboratories were integrated into the notebooks. Those earlier tests remain documented for reproducibility.

</details>

<a id="optional-validation"></a>

<details>
<summary><strong>Historical optional laboratory checks (archival procedures)</strong></summary>

#### Reproducible verification of optional laboratories — November 14, 2026

The following **three separate smoke tests were executed by the author** after the core notebook review. They verify basic installation and inference in isolated Python environments; they **do not** demonstrate model training, prediction accuracy, or performance on real-world images. These checks were run outside the notebooks and did not modify their executable cells.

| Notebook | Isolated environment | Observed evidence | Scope |
|---|---|---|---|
| 13 — dlib | `~/dlib-env` · dlib 20.0.1 | `fhog_object_detector`, zero detections on a blank 128×128 RGB image | Detector initialization and execution; **not** face-detection accuracy |
| 14 — TensorFlow/Keras | `~/deep-learning-env` · Python 3.14.4 · TensorFlow 2.22.0-rc0 · CPU | A four-layer CNN was built (3,826 parameters) and returned shape `(1, 2)` with probabilities `[0.17734568, 0.82265437]` | Synthetic forward pass of an **untrained** network |
| 15 — ONNX Runtime | `~/onnx-env` · `CPUExecutionProvider` | Input `[[1., 2., 3.]]` → output `[[3., 5., 7.]]`, matching NumPy | ONNX graph loading and CPU inference; **not** image-model inference |

These were separate tests: the standard `jupyter-env` was used for the main notebook cells; TensorFlow was checked using the registered `Python 3.14 — Deep Learning` kernel. The optional dependencies do **not** need to be installed together or added to `requirements.txt`.

**A. TensorFlow/Keras — notebook 14 (run in `deep-learning-env`):**

```bash
source "$HOME/deep-learning-env/bin/activate"
python -c 'import tensorflow as tf; print(tf.__version__, tf.config.list_physical_devices())'
```

In a new temporary notebook cell using the Deep Learning kernel, or in a Python session within that environment:

```python
import tensorflow as tf
import numpy as np

model = tf.keras.Sequential([
    tf.keras.Input(shape=(32, 32, 3)),
    tf.keras.layers.Conv2D(8, 3, activation="relu"),
    tf.keras.layers.MaxPooling2D(),
    tf.keras.layers.Flatten(),
    tf.keras.layers.Dense(2, activation="softmax"),
])
model.summary()
y = model(tf.random.uniform((1, 32, 32, 3)), training=False).numpy()
assert y.shape == (1, 2)
assert np.isfinite(y).all()
assert np.allclose(y.sum(axis=1), 1, atol=1e-5)
print("Output shape:", y.shape, "Probabilities:", y)
```

A `ModuleNotFoundError` for `skimage` when running the **full** notebook in `deep-learning-env` means that environment does not contain the standard image-processing dependencies; it does not invalidate this separate TensorFlow check. Do not use `Run All` with the wrong kernel.

**B. ONNX Runtime — notebook 15 (run in `onnx-env`):**

```bash
source "$HOME/onnx-env/bin/activate"
python -m pip check
```

```python
import numpy as np
import onnx
import onnxruntime as ort
from onnx import TensorProto, helper

x = helper.make_tensor_value_info("X", TensorProto.FLOAT, [1, 3])
y = helper.make_tensor_value_info("Y", TensorProto.FLOAT, [1, 3])
a = helper.make_tensor("two", TensorProto.FLOAT, [1], [2.0])
b = helper.make_tensor("one", TensorProto.FLOAT, [1], [1.0])
graph = helper.make_graph([
    helper.make_node("Mul", ["X", "two"], ["tmp"]),
    helper.make_node("Add", ["tmp", "one"], ["Y"]),
], "onnx_smoke_test", [x], [y], initializer=[a, b])
model = helper.make_model(graph, opset_imports=[helper.make_operatorsetid("", 13)])
model.ir_version = 9
onnx.checker.check_model(model)
session = ort.InferenceSession(model.SerializeToString(), providers=["CPUExecutionProvider"])
data = np.array([[1., 2., 3.]], dtype=np.float32)
output = session.run(None, {"X": data})[0]
assert output.shape == (1, 3) and np.allclose(output, data * 2 + 1)
print("Providers:", session.get_providers(), "Output:", output)
```

**C. dlib — notebook 13 (run in `dlib-env`):**

```bash
source "$HOME/dlib-env/bin/activate"
python -m pip check
```

```python
import dlib
import numpy as np

detector = dlib.get_frontal_face_detector()
blank_image = np.zeros((128, 128, 3), dtype=np.uint8)
faces = detector(blank_image, 0)
assert len(faces) == 0
print("dlib:", dlib.__version__, "Detector:", type(detector).__name__, "Faces:", len(faces))
```

**Interpretation:** the author confirmed all 16 principal notebooks ran locally in JupyterLab on November 14, 2026, and subsequently confirmed these three independent smoke tests. This is not an independent reproduction or a benchmark. To recheck the main notebooks, select their standard Python kernel, then **Restart Kernel → Run All Cells**, inspecting outputs, plots, dependencies, and warnings.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active environment with `python -m pip check`. Select the kernel of your own virtual environment in JupyterLab and restart it before running all cells. For optional labs, follow current setup instructions and consult the [recorded validation](#optional-validation); do not run historical commands. Inspect actual outputs and document differences.

</details>

> [!CAUTION]
> No laboratory establishes biometric identification accuracy, fairness or robustness on real-world images. Keep optional labs disabled by default and distinguish a skipped lab from successful execution.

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
