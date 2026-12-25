<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Image Analysis & Classification

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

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
| Image Processing | [scikit-image](https://scikit-image.org/docs/stable/), [OpenCV 4.13.0](https://docs.opencv.org/4.13.0/), [OpenCV 5.x](https://docs.opencv.org/5.x/) |
| Machine Learning | [scikit-learn](https://scikit-learn.org/stable/) |
| Object Detection (optional) | [dlib](https://dlib.net/) |
| Deep Learning (optional) | [TensorFlow CPU](https://www.tensorflow.org/guide) 2.22.0, [Keras](https://keras.io/guides/) 3.16.0 |
| Model Inference (optional) | [ONNX](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/docs/) |

> [!NOTE]
> Study-area dependencies are listed in [`requirements.txt`](./requirements.txt), which includes the common root environment. Reference versions are centralized in [`constraints.txt`](../constraints.txt).

---

<a id="installation"></a>

### Setup and Installation

Follow steps 1 and 2 of the [general setup guide](../CONTRIBUTING.md#setup), using this study area's directory. If you are at the root of a copy that already contains this area, enter it with the command below. Then follow the area-specific installation and kernel instructions.

```bash
cd 08_image_analysis_classification
```

**Windows without activation:** If virtual environment activation is blocked, use these commands instead of the installation and JupyterLab launch commands in the steps below. Verify the kernel as described in step 2.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

#### 1. Install dependencies and verify the environment

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Reference versions, including JupyterLab, are centralized in `../constraints.txt`. They do not guarantee security or compatibility on every platform. Use an isolated environment and check compatibility before running the notebooks.

#### 2. Start JupyterLab and verify the kernel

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

During validation on December 24, 2026 (Linux x86_64, Python 3.14.4), dlib 20.0.1 was built locally from the official PyPI source distribution with CUDA and FFmpeg disabled. Verify the source SHA-256 before building: `7cb2a09467de032332c743bc967007f016598c66c9c9ebc54a5b66d3d9e46d54`. The resulting local wheel had SHA-256 `23955267d7d37b94981a38633a4570ac7bdb5a1ec1c7fe200f52490e84d31e53`; new builds may produce different hashes. Do not use unverified third-party wheels.

To reproduce the CPU build, run from the study area directory with Python 3.14.4, GCC/G++ 15.2.0 and an activated academic environment. The temporary build environment is independent. The commands below reconstruct the validated procedure; they are not a new execution.

```bash
BUILD=$(mktemp -d)
python -m venv "$BUILD/venv"
"$BUILD/venv/bin/python" -m pip install cmake==4.5.1 setuptools==84.2.1 wheel==0.48.0 packaging==26.4
"$BUILD/venv/bin/python" -m pip download --no-deps --no-binary=:all: --no-build-isolation --index-url https://pypi.org/simple -d "$BUILD" dlib==20.0.1
printf '%s  %s\n' '7cb2a09467de032332c743bc967007f016598c66c9c9ebc54a5b66d3d9e46d54' "$BUILD/dlib-20.0.1.tar.gz" | sha256sum -c -
tar -xzf "$BUILD/dlib-20.0.1.tar.gz" -C "$BUILD"
mkdir -p "$BUILD/wheels"
(
  cd "$BUILD/dlib-20.0.1"
  export PATH="$BUILD/venv/bin:$PATH"
  "$BUILD/venv/bin/python" setup.py bdist_wheel --dist-dir "$BUILD/wheels" --no DLIB_USE_CUDA --no DLIB_USE_FFMPEG
)
sha256sum "$BUILD"/wheels/*.whl
python -m pip install -c ../constraints.txt "$BUILD"/wheels/*.whl
python -m pip check
python -c 'import dlib; assert not dlib.DLIB_USE_CUDA; print(dlib.__version__)'
```

```bash
python -m pip install -c ../constraints.txt --only-binary=:all: tensorflow-cpu keras
# ONNX
python -m pip install -c ../constraints.txt --only-binary=:all: onnx onnxruntime
python -m pip check
```


Select the kernel of your isolated virtual environment (for example, `.venv`). OpenCV and scikit-image are required in the notebooks that import them. The optional laboratories in notebooks 13–15 are disabled by default; install only the compatible packages needed for the selected laboratory. No packages are installed automatically.

| Notebook | Technology | Execution flag |
| :---: | --- | --- |
| 13 | dlib | `EXECUTAR_DLIB` |
| 14 | TensorFlow/Keras | `EXECUTAR_CNN` |
| 15 | ONNX and ONNX Runtime | `EXECUTAR_ONNX` |

Check compatibility with your Python version and platform. Use only authorized, compatible packages or locally verified artifacts. The [validation records](#optional-validation) describe the tested environment and do not guarantee compatibility with other configurations. If a dependency is unavailable, leave the laboratory disabled and record it as unexecuted.

Enable the corresponding flag only for deliberate manual execution in a temporary copy, after checking the active virtual-environment interpreter. Do not change the published notebooks, publish enabled flags or replace the original default results with optional-run outputs. A skipped laboratory is not a successful run. Verify other platforms and environment configurations separately.

---

<a id="validation"></a>

### Testing and Validation

<a id="current-p36-focused-validation--december-12-2026"></a>
<a id="p36-validation--december-1213-2026"></a>
<a id="historical-validation--november-2026"></a>

See this study area's [validation results, recorded environments and limitations](../VALIDATION.md#area-08). Technical details and reproduction procedures remain below.

<details>
<summary><strong>Technical validation details</strong></summary>

#### Technical Evidence — November 2026

**Image processing and notebook execution.** After the November 14 review, all core notebooks were rerun in isolated copies (**16/16 passed**). The author also confirmed local execution without errors of the scientific corrections to notebooks [02](./02_pixels_amostragem_quantizacao.ipynb) and [11](./11_deteccao_facial_pipeline.ipynb). Notebook 02 distinguishes spatial resampling from **2-bit and 4-bit intensity quantization**, with reconstruction comparisons. Notebook 11 safely handles invalid or zero-area XYXY boxes in the **intersection over union (IoU)** calculation.

**Object and face detection.** Haar detections use XYWH boxes; convert them to XYXY before using notebook 11's IoU function. It rejects malformed, non-finite or inverted boxes and returns zero when the union has zero area. The example boxes are synthetic. Candidate detections on demonstration images do not establish detection accuracy or biometric identification performance.

**Visual classification.** The digits examples compare distinct pipelines: HOG + LinearSVC and scaled pixels + RBF SVC use the same recorded stratified split, whereas PCA + LDA uses a different seed. The differences are descriptive; they do not isolate the effect of the features. PCA + LDA illustrates the mathematics of face descriptors using digits, not a face-recognition benchmark or an empirical validation of LBPH.

**Evaluation and fairness.** The bootstrap examples illustrate how resampling by person preserves within-person dependence in the grouped example, unlike independent resampling of observations. Small samples and synthetic labels cannot support demographic fairness conclusions or a general coverage guarantee.

#### Integrated optional laboratories — December 2026

All three laboratories passed in default and active modes in an isolated CPU environment containing the common dependencies (18 executed cells).

| Notebook | New integrated experiment | Observed result and scientific scope |
|---|---|---|
| [13 — dlib](./13_hog_dlib_detectores.ipynb) | HOG frontal-face detector | dlib **20.0.1**; one candidate on the sample image; zero on an empty control. **No ground truth or face-recognition accuracy**. |
| [14 — CNN](./14_cnn_transfer_learning_visual.ipynb) | Small CNN trained from scratch | TensorFlow **2.22.0**; **2 epochs**, 60 training and 20 test synthetic samples; 1.0 synthetic test accuracy. **No pretrained weights, real-image benchmark, or validated transfer learning**. |
| [15 — ONNX](./15_onnx_inferencia_moderna.ipynb) | ONNX computational graph performing arithmetic on an image tensor | ONNX Runtime **1.32.0**, `CPUExecutionProvider`; maximum numerical difference from NumPy **0.0**. **Not an image-classification model**. |

An unavailable optional environment must not be counted as a successful laboratory run. The notebooks retain outputs from default runs; optional results are documented separately. No external datasets, mandatory exported artifacts, model-weight downloads or new `outputs/` files are required. These demonstrations do not establish production accuracy, robustness, fairness or biometric identification.

**CNN training and ONNX inference.** The optional CNN trains from scratch on 80 synthetic RGB images with horizontal or vertical stripes: 60 training images, 20 test images, two epochs and no separate validation split. The recorded 100% accuracy applies only to this example. The ONNX exercise checks tensor layout and arithmetic agreement with NumPy, not visual classification or pretrained inference.


</details>

<a id="optional-validation"></a>

See the [validation records](../VALIDATION.md#area-08). Use an isolated specialized environment containing the common dependencies and keep laboratories disabled by default.

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active environment with `python -m pip check`. In JupyterLab, select the kernel for your virtual environment and restart it before running all cells. For optional labs, follow the setup instructions and compare your results with the [validation records](#optional-validation). Document any differences.

</details>

> [!CAUTION]
> No laboratory establishes biometric identification accuracy, fairness or robustness on real-world images. Keep optional labs disabled by default and distinguish a skipped lab from successful execution.

---

<a id="license"></a>

### Licensing

The original source code is licensed under the [MIT License](../LICENSE.md#mit), and the original educational content under [CC BY-NC 4.0](../LICENSE.md#cc-by-nc-4-0).

Third-party materials remain subject to their respective licensing terms. See the [License](../LICENSE.md#english) for details.

---

### Contributions and Security

Contributions are welcome. Please consult the [Contribution Guidelines](../CONTRIBUTING.md#english) before submitting issues or pull requests.

To report security vulnerabilities, please follow the [Security Policy](../SECURITY.md#english).
