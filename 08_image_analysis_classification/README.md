<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Image Analysis & Classification

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a>

*From computer vision fundamentals and digital image processing to feature extraction, object detection, visual classification and model evaluation.*

</div>

---

<a id="contents"></a>

### Contents

> [!NOTE]
> Notebooks and technical guides are written in Brazilian Portuguese.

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
> **Suggested study sequence**
>
> 1. Set up the environment and study digital image representation, pixels, spatial sampling and intensity quantization.
> 2. Explore color spaces, filtering, morphology, segmentation and geometric transformations; inspect the effects of thresholds and interpolation.
> 3. Extract features using HOG, study SVM and compare visual classifiers only under compatible evaluation protocols.
> 4. Distinguish face detection from identification, check bounding-box formats and IoU, and explore CNNs and ONNX inference in optional laboratories only with explicit authorization in a compatible isolated environment.
> 5. Evaluate the assumptions, robustness, fairness, privacy and reproducibility of the examples. Distinguish synthetic experiments from real-image evaluation, and consult the technical guides throughout.

#### Datasets and Outputs

The notebooks use the built-in datasets and illustrative examples below. No external dataset or local `datasets/` files are required.

| Source | Notebooks |
| --- | :---: |
| scikit-learn — `load_digits()` | 01, 08, 09, 12 |
| scikit-image — demonstration images (`camera()`, `astronaut()`, `coins()`, etc.) | 02–07, 10, 13, 14 |
| Synthetic arrays and NumPy examples | 11, 15, 16 |

These teaching examples are not real-world model-validation datasets.

Consult the original dataset and image documentation ([scikit-learn digits](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html), [scikit-image data](https://scikit-image.org/docs/stable/api/skimage.data.html)). Third-party image and dataset terms also apply to figures embedded in the notebooks.

Figures and numerical results are embedded in the notebooks. Notebook 02 distinguishes spatial resampling from intensity quantization; its reconstruction errors apply to the specific demonstration image, not to compressed file size. No separate output artifacts or empty output directory are needed.

<a id="open-library"></a>

#### Open Library

##### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Computer Vision: Algorithms and Applications (2nd ed.) | Richard Szeliski | 2022 | [Online](https://szeliski.org/Book/) |

##### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Programming Computer Vision with Python | Jan Erik Solem | 2012 | [Reference](https://www.oreilly.com/library/view/programming-computer-vision/9781449341916/) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Technologies

| Category | Technologies |
| --- | --- |
| Programming | [Python](https://docs.python.org/3/), [3.14 documentation](https://docs.python.org/3.14/) |
| Interactive Computing | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Numerical Computing | [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/) |
| Data Visualization | [Matplotlib](https://matplotlib.org/stable/) |
| Image Processing | [scikit-image](https://scikit-image.org/docs/stable/), [OpenCV 4.x](https://docs.opencv.org/4.x/), [OpenCV 5.x](https://docs.opencv.org/5.x/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Object Detection (optional) | [dlib](https://dlib.net/) |
| Deep Learning (optional) | [TensorFlow](https://www.tensorflow.org/guide), [Keras](https://keras.io/guides/) |
| Model Inference (optional) | [ONNX Runtime](https://onnxruntime.ai/docs/) |

> [!NOTE]
> Python dependencies are listed in [`requirements.txt`](./requirements.txt). See [Setup and Installation](#installation) for additional tools and requirements.

---

<a id="installation"></a>

### Setup and Installation

Choose the download option that fits your local setup. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

#### 1. Get the study files (Git 2.26 or later)

**New clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 08_image_analysis_classification
cd 08_image_analysis_classification
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 08_image_analysis_classification
cd 08_image_analysis_classification
```

**Full clone.** Open `08_image_analysis_classification` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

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
.\.venv\Scripts\python.exe -m pip install -r requirements.txt ipykernel
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Check `sys.executable` in the selected kernel. These commands are an alternative setup, not a validation of Windows compatibility or authorization to run optional labs.

</details>

#### 3. Install dependencies and verify the environment

```bash
python -m pip install -r requirements.txt ipykernel
python -m pip check
```

The minimum JupyterLab version reflects the recorded security baseline, not a guarantee of security or successful installation on every platform.

JupyterLab is included in the requirements, and ipykernel is installed alongside them. The core dependencies are not pinned; this is not a validated cross-platform dependency lock. Record the installed versions and check compatibility before running the notebooks.

#### 4. Start JupyterLab and verify the kernel

If you need a named kernel, register it before starting JupyterLab.

```bash
python -m ipykernel install --user --name ds-08 --display-name "Data Science 08"
```

Start JupyterLab in the study area directory to preserve relative paths to data and outputs.

```bash
python -m jupyterlab
```

Select the kernel for the active environment and check `sys.executable` in the notebook.

Notebook 10 reads `haarcascade_frontalface_default.xml` from the installed OpenCV package via `cv2.data.haarcascades`; it does not require webcam access, downloading data or using personal biometric data. Validate installed package compatibility on your platform.

#### Optional Laboratories

Select the kernel of your isolated virtual environment (for example, `.venv`). OpenCV and scikit-image are required in the notebooks that import them. The optional laboratories in notebooks 13–15 are disabled by default; install only the compatible packages needed for the selected laboratory. No packages are installed automatically.

| Notebook | Technology | Execution flag |
| :---: | --- | --- |
| 13 | dlib | `EXECUTAR_DLIB` |
| 14 | TensorFlow/Keras | `EXECUTAR_CNN` |
| 15 | ONNX and ONNX Runtime | `EXECUTAR_ONNX` |

Check Python and platform compatibility. Use only authorized, compatible packages or locally verified artifacts. The historical environments and versions in the [recorded procedures](#optional-validation) are not installation requirements or guarantees. Do not run archived activation commands. If a dependency is unavailable, leave the laboratory disabled and record it as unexecuted.

Enable the corresponding flag only for deliberate manual execution in a temporary copy, after checking the active virtual-environment interpreter. Do not change the published notebooks, publish enabled flags or replace the original default results with optional-run outputs. A skipped laboratory is not a successful run. Verify other platforms and environment configurations separately.

---

<a id="validation"></a>

### Testing and Validation

<a id="current-p36-focused-validation--december-12-2026"></a>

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

<details>
<summary><strong>Technical validation details</strong></summary>

#### Technical Evidence — November 2026

**Image processing and notebook execution.** After the November 14 review, all core notebooks were rerun in isolated copies (**16/16 passed**). The author also confirmed local execution without errors of the scientific corrections to notebooks [02](./02_pixels_amostragem_quantizacao.ipynb) and [11](./11_deteccao_facial_pipeline.ipynb). Notebook 02 distinguishes spatial resampling from **2-bit and 4-bit intensity quantization**, with reconstruction comparisons. Notebook 11 safely handles invalid or zero-area XYXY boxes in the **intersection over union (IoU)** calculation.

**Object and face detection.** Haar detections use XYWH boxes; convert them to XYXY before using notebook 11's IoU function. It rejects malformed, non-finite or inverted boxes and returns zero when the union has zero area. The example boxes are synthetic. Candidate detections on demonstration images do not establish detection accuracy or biometric identification performance.

**Visual classification.** The digits examples compare distinct pipelines: HOG + LinearSVC and scaled pixels + RBF SVC use the same recorded stratified split, whereas PCA + LDA uses a different seed. The differences are descriptive; they do not isolate the effect of the features. PCA + LDA illustrates the mathematics of face descriptors using digits, not a face-recognition benchmark or an empirical validation of LBPH.

**Evaluation and fairness.** The bootstrap examples illustrate how resampling by person preserves within-person dependence in the grouped example, unlike independent resampling of observations. Small samples and synthetic labels cannot support demographic fairness conclusions or a general coverage guarantee.

**Integrated optional laboratories.** Notebooks 13–15 include executable optional laboratories. The historical runs invoked their respective isolated environments from the main Python kernel. Their recorded results follow:

| Notebook | New integrated experiment | Observed result and scientific scope |
|---|---|---|
| [13 — dlib](./13_hog_dlib_detectores.ipynb) | HOG frontal-face detector in `~/dlib-env` | dlib **20.0.1**; one candidate on the sample image; zero on an empty control. **No ground truth or face-recognition accuracy**. |
| [14 — CNN](./14_cnn_transfer_learning_visual.ipynb) | Small CNN trained from scratch in `~/deep-learning-env` | TensorFlow **2.22.0-rc0**; **2 epochs**, 60 training and 20 test synthetic samples; 1.0 synthetic test accuracy. **No pretrained weights, real-image benchmark, or validated transfer learning**. |
| [15 — ONNX](./15_onnx_inferencia_moderna.ipynb) | ONNX arithmetic image-tensor graph evaluated in `~/onnx-env` | ONNX Runtime **1.32.0**, `CPUExecutionProvider`; maximum numerical difference from NumPy **0.0**. **Not an image-classification model**. |

The environments above describe historical runs. An unavailable optional environment must not be counted as a successful laboratory run. The notebooks retain outputs from default runs; optional results are documented separately. No external datasets, mandatory exported artifacts, model-weight downloads or new `outputs/` files are required. These demonstrations do not establish production accuracy, robustness, fairness or biometric identification.

**CNN training and ONNX inference.** The optional CNN trains from scratch on 80 synthetic RGB images with horizontal or vertical stripes: 60 training images, 20 test images, two epochs and no separate validation split. The recorded 100% accuracy applies only to this example. The ONNX exercise checks tensor layout and arithmetic agreement with NumPy, not visual classification or pretrained inference.

**Historical note.** The separate basic functional tests below were recorded on November 14, before the three optional laboratories were integrated into the notebooks. They remain documented for reproducibility.

</details>

<a id="optional-validation"></a>

<details>
<summary><strong>Historical optional laboratory checks (archival procedures)</strong></summary>

##### Reproducible verification of optional laboratories — November 14, 2026

The author executed the following **three separate basic functional tests** after reviewing the core notebooks. They verify basic installation and inference in isolated Python environments, not model training, prediction accuracy or performance on real-world images. The tests ran outside the notebooks without modifying their executable cells.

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
