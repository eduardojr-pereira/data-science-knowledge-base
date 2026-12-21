<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Análise e Classificação de Imagens

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Dos fundamentos da visão computacional e do processamento digital de imagens à extração de características, detecção de objetos, classificação visual e avaliação de modelos.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Fundamentos de visão computacional](./01_fundamentos_visao_computacional.ipynb) | [PDF](./reference_materials/01_fundamentos_visao_computacional.pdf) |
| [02 - Pixels, amostragem e quantização](./02_pixels_amostragem_quantizacao.ipynb) | [PDF](./reference_materials/02_pixels_amostragem_quantizacao.pdf) |
| [03 - Espaços de cores, histogramas e contraste](./03_cores_histogramas_realce.ipynb) | [PDF](./reference_materials/03_cores_histogramas_realce.pdf) |
| [04 - Filtragem, suavização e ruído](./04_filtragem_ruido.ipynb) | [PDF](./reference_materials/04_filtragem_ruido.pdf) |
| [05 - Bordas, gradientes e morfologia matemática](./05_bordas_gradientes_morfologia.ipynb) | [PDF](./reference_materials/05_bordas_gradientes_morfologia.pdf) |
| [06 - Limiarização, segmentação e componentes conectados](./06_limiarizacao_segmentacao_contornos.ipynb) | [PDF](./reference_materials/06_limiarizacao_segmentacao_contornos.pdf) |
| [07 - Transformações geométricas e interpolação](./07_geometria_interpolacao.ipynb) | [PDF](./reference_materials/07_geometria_interpolacao.pdf) |
| [08 - Histograma de gradientes orientados — HOG](./08_descritores_hog.ipynb) | [PDF](./reference_materials/08_descritores_hog.pdf) |
| [09 - SVM, reconhecimento de caracteres e classificação visual](./09_svm_ocr_classificacao.ipynb) | [PDF](./reference_materials/09_svm_ocr_classificacao.pdf) |
| [10 - Detecção de objetos com Haar Cascade](./10_detector_haar_cascade.ipynb) | [PDF](./reference_materials/10_detector_haar_cascade.pdf) |
| [11 - Detecção facial: fluxos e qualidade da detecção](./11_deteccao_facial_pipeline.ipynb) | [PDF](./reference_materials/11_deteccao_facial_pipeline.pdf) |
| [12 - Eigenfaces, Fisherfaces e LBPH](./12_eigenfaces_fisherfaces_lbph.ipynb) | [PDF](./reference_materials/12_eigenfaces_fisherfaces_lbph.pdf) |
| [13 - HOG, dlib e detectores treináveis](./13_hog_dlib_detectores.ipynb) | [PDF](./reference_materials/13_hog_dlib_detectores.pdf) |
| [14 - CNNs e transferência de aprendizado em classificação visual](./14_cnn_transfer_learning_visual.ipynb) | [PDF](./reference_materials/14_cnn_transfer_learning_visual.pdf) |
| [15 - ONNX, inferência visual e modelos modernos](./15_onnx_inferencia_moderna.ipynb) | [PDF](./reference_materials/15_onnx_inferencia_moderna.pdf) |
| [16 - Avaliação, robustez, privacidade e reprodutibilidade](./16_avaliacao_etica_reproducibilidade.ipynb) | [PDF](./reference_materials/16_avaliacao_etica_reproducibilidade.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Configure o ambiente e estude a representação digital de imagens, pixels, amostragem espacial e quantização de intensidades.
> 2. Explore espaços de cores, filtragem, morfologia, segmentação e transformações geométricas; examine os efeitos dos limiares e da interpolação.
> 3. Extraia características com HOG, estude SVM e compare classificadores visuais apenas sob protocolos de avaliação compatíveis.
> 4. Diferencie detecção facial de identificação, confira os formatos das caixas delimitadoras e a IoU e explore CNNs e inferência com ONNX nos laboratórios opcionais, somente com ativação explícita em ambiente isolado e compatível.
> 5. Avalie os pressupostos, a robustez, a equidade, a privacidade e a reprodutibilidade dos exemplos. Diferencie experimentos sintéticos de avaliações com imagens reais e consulte os guias técnicos ao longo do percurso.

#### Conjuntos de Dados e Resultados

Os notebooks utilizam os conjuntos de dados das bibliotecas e os exemplos ilustrativos abaixo. Não é necessário obter dados externos ou arquivos locais em `datasets/`.

| Fonte | Notebooks |
| --- | :---: |
| scikit-learn — `load_digits()` | 01, 08, 09, 12 |
| scikit-image — imagens demonstrativas (`camera()`, `astronaut()`, `coins()`, entre outras) | 02–07, 10, 13, 14 |
| Arrays sintéticos e exemplos NumPy | 11, 15, 16 |

Esses exemplos didáticos não devem ser confundidos com conjuntos de dados destinados à validação de modelos em condições reais.

Consulte a documentação original dos conjuntos de dados e imagens ([digits do scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html), [dados do scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html)). Os termos de uso das imagens e dos dados de terceiros também se aplicam às figuras incorporadas nos notebooks.

As figuras e os resultados numéricos estão incorporados aos notebooks. O notebook 02 distingue reamostragem espacial de quantização de intensidades; os erros de reconstrução se referem à imagem demonstrativa, não ao tamanho dos arquivos comprimidos. Não são necessários artefatos separados nem uma pasta de resultados vazia.

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Computer Vision: Algorithms and Applications (2ª ed.) | Richard Szeliski | 2022 | [Online](https://szeliski.org/Book/) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Programming Computer Vision with Python | Jan Erik Solem | 2012 | [Referência](https://www.oreilly.com/library/view/programming-computer-vision/9781449341916/) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/), [documentação 3.14](https://docs.python.org/3.14/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/) |
| Visualização de Dados | [Matplotlib](https://matplotlib.org/stable/) |
| Processamento de Imagens | [scikit-image](https://scikit-image.org/docs/stable/), [OpenCV 4.x](https://docs.opencv.org/4.x/), [OpenCV 5.x](https://docs.opencv.org/5.x/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Detecção de Objetos (opcional) | [dlib](https://dlib.net/) |
| Aprendizado Profundo (opcional) | [TensorFlow](https://www.tensorflow.org/guide), [Keras](https://keras.io/guides/) |
| Inferência de Modelos (opcional) | [ONNX Runtime](https://onnxruntime.ai/docs/) |

> [!NOTE]
> As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para conferir as demais ferramentas e os requisitos.

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 08_image_analysis_classification
cd 08_image_analysis_classification
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 08_image_analysis_classification
cd 08_image_analysis_classification
```

**Clone completo.** Abra `08_image_analysis_classification` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

#### 2. Prepare o ambiente virtual

O ambiente de referência (R25) utiliza Linux x86_64 e Python 3.14.4. Confira a versão do Python antes de criar o ambiente e use um interpretador compatível. Instalações do zero no macOS e no Windows ainda não foram validadas. Os laboratórios opcionais têm requisitos próprios de plataforma e autorização.

**Linux / macOS**

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

<details>
<summary><strong>Alternativa no Windows PowerShell</strong></summary>

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a ativação, não altere a política global. Na pasta desta disciplina, use diretamente o Python do ambiente virtual para as etapas 3 e 4 dos exercícios principais:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt ipykernel
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Confira `sys.executable` no kernel selecionado. Esses comandos são uma alternativa de configuração, não uma validação de compatibilidade com o Windows nem uma autorização para executar laboratórios opcionais.

</details>

#### 3. Instale as dependências e verifique o ambiente

```bash
python -m pip install -r requirements.txt ipykernel
python -m pip check
```

A versão mínima do JupyterLab corresponde à referência de segurança registrada, mas não garante segurança integral nem instalação bem-sucedida em todas as plataformas.

O JupyterLab está incluído nos requisitos e o ipykernel é instalado juntamente com eles. As dependências principais não têm versões fixadas; não se trata de uma especificação de dependências validada para várias plataformas. Registre as versões instaladas e confira a compatibilidade antes de executar os notebooks.

#### 4. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel com nome próprio, registre-o antes de iniciar o JupyterLab.

```bash
python -m ipykernel install --user --name ds-08 --display-name "Data Science 08"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

No notebook 10, o arquivo `haarcascade_frontalface_default.xml` é obtido via `cv2.data.haarcascades`, da instalação local do OpenCV. Não se exige webcam, download externo nem dados biométricos privados. A compatibilidade de versões deve ser verificada no ambiente efetivamente utilizado.

#### Laboratórios Opcionais

Selecione o kernel do seu ambiente virtual isolado (por exemplo, `.venv`). OpenCV e scikit-image são obrigatórios nos notebooks que os importam. Os laboratórios opcionais dos notebooks 13–15 ficam desativados por padrão; instale apenas os pacotes compatíveis necessários ao laboratório escolhido. Não há instalação automática.

| Notebook | Tecnologia | Variável de execução |
| :---: | --- | --- |
| 13 | dlib | `EXECUTAR_DLIB` |
| 14 | TensorFlow/Keras | `EXECUTAR_CNN` |
| 15 | ONNX e ONNX Runtime | `EXECUTAR_ONNX` |

Confira a compatibilidade com o Python e a plataforma. Utilize somente pacotes compatíveis e autorizados ou artefatos locais verificados. Os ambientes e versões dos [procedimentos registrados](#optional-validation) são históricos, não requisitos ou garantias de instalação. Não execute os comandos históricos de ativação. Se faltar uma dependência, mantenha o laboratório desativado e registre que ele não foi executado.

Habilite a variável correspondente apenas para execução manual deliberada em uma cópia temporária, após conferir o interpretador do ambiente virtual ativo. Não modifique os notebooks publicados, nem publique variáveis habilitadas ou substitua os resultados padrão originais pelos resultados opcionais. Um laboratório não executado não conta como aprovado. Verifique separadamente outras plataformas e configurações de ambiente.

---

<a id="validation"></a>

### Testes e Validação

<a id="validação-focal-atual-p36--12-de-dezembro-de-2026"></a>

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

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

#### Evidências Técnicas — novembro de 2026

**Processamento de imagens e execução dos notebooks.** Após a revisão de 14/11, todos os notebooks principais foram reexecutados em cópias isoladas (**16/16 aprovados**). O autor também confirmou a execução local, sem erros, das correções científicas dos notebooks [02](./02_pixels_amostragem_quantizacao.ipynb) e [11](./11_deteccao_facial_pipeline.ipynb). O notebook 02 distingue reamostragem espacial de **quantização de intensidades em 2 e 4 bits**, com comparações de reconstrução. O notebook 11 trata caixas XYXY inválidas ou sem área no cálculo de **interseção sobre união (IoU)**.

**Detecção de objetos e faces.** As detecções Haar utilizam caixas XYWH; converta-as para XYXY antes de aplicar a função IoU do notebook 11. A função rejeita caixas malformadas, com valores não finitos ou invertidos, e retorna zero quando a união tem área nula. As caixas do exemplo são sintéticas. Detecções candidatas em imagens demonstrativas não comprovam acurácia de detecção ou desempenho de identificação biométrica.

**Classificação visual.** Os exemplos de dígitos comparam fluxos de processamento distintos: HOG + LinearSVC e pixels escalonados + SVC RBF utilizam a mesma divisão estratificada registrada, enquanto PCA + LDA utiliza outra semente. As diferenças são descritivas e não isolam o efeito das características. PCA + LDA ilustra a matemática dos descritores faciais utilizando dígitos; não constitui uma avaliação de reconhecimento facial nem validação empírica do LBPH.

**Avaliação e equidade.** Os exemplos de bootstrap ilustram como a reamostragem por pessoa preserva a dependência entre observações do mesmo indivíduo, ao contrário da reamostragem independente. Amostras pequenas e rótulos sintéticos não sustentam conclusões de equidade demográfica nem uma garantia geral de cobertura.

**Laboratórios opcionais integrados.** Historicamente, os laboratórios dos notebooks 13–15 eram executados em ambientes separados acionados a partir do kernel principal. Seus resultados registrados são apresentados abaixo:

| Notebook | Novo experimento integrado | Resultado observado e alcance científico |
|---|---|---|
| [13 — dlib](./13_hog_dlib_detectores.ipynb) | Detector facial HOG em `~/dlib-env` | dlib **20.0.1**; uma face candidata na imagem demonstrativa; zero no controle vazio. **Sem referência anotada ou medida de acurácia de reconhecimento facial**. |
| [14 — CNN](./14_cnn_transfer_learning_visual.ipynb) | CNN pequena treinada do zero em `~/deep-learning-env` | TensorFlow **2.22.0-rc0**; **2 épocas**, 60 amostras sintéticas de treino e 20 de teste; acurácia 1,0 no teste sintético. **Sem pesos pré-treinados, avaliação em imagens reais ou aprendizado por transferência validado**. |
| [15 — ONNX](./15_onnx_inferencia_moderna.ipynb) | Grafo aritmético ONNX com tensor de imagem em `~/onnx-env` | ONNX Runtime **1.32.0**, `CPUExecutionProvider`; diferença numérica máxima em relação ao NumPy **0,0**. **Não é um classificador de imagens**. |

Os ambientes acima descrevem execuções históricas. Um ambiente opcional indisponível não pode ser considerado um laboratório aprovado. Os notebooks preservam as saídas das execuções padrão; os resultados opcionais são documentados separadamente. Não são necessários conjuntos de dados externos, artefatos exportados obrigatórios, downloads de pesos ou novos arquivos em `outputs/`. As demonstrações não comprovam acurácia, robustez, equidade ou identificação biométrica em produção.

**Treinamento da CNN e inferência com ONNX.** A CNN opcional é treinada do zero em 80 imagens RGB sintéticas com listras horizontais ou verticais: 60 imagens de treino, 20 de teste, duas épocas e nenhum conjunto de validação separado. A acurácia registrada de 100% se aplica apenas a esse exemplo. O exercício ONNX verifica a organização do tensor e a concordância aritmética com NumPy, não a classificação visual nem a inferência com um modelo pré-treinado.

**Nota histórica.** Os testes básicos de funcionamento abaixo foram registrados em 14/11, antes da integração dos três laboratórios aos notebooks. Permanecem documentados para reprodutibilidade.

</details>

<a id="optional-validation"></a>

<details>
<summary><strong>Verificações históricas dos laboratórios opcionais (procedimentos de arquivo)</strong></summary>

##### Procedimentos reproduzíveis dos laboratórios opcionais — 14 de novembro de 2026

O autor realizou os **três testes básicos de funcionamento** abaixo separadamente, após a revisão dos notebooks principais. Eles verificam a instalação funcional e a inferência básica em ambientes Python isolados, não o treinamento, a acurácia preditiva ou o desempenho em imagens reais. Os testes ocorreram fora dos notebooks, sem modificar suas células executáveis.

| Notebook | Ambiente isolado | Evidência observada | Limitação |
|---|---|---|---|
| 13 — dlib | `~/dlib-env` · dlib 20.0.1 | `fhog_object_detector`, nenhuma detecção numa imagem RGB vazia de 128×128 | Inicialização e execução; **não** mede acurácia de detecção facial |
| 14 — TensorFlow/Keras | `~/deep-learning-env` · Python 3.14.4 · TensorFlow 2.22.0-rc0 · CPU | CNN de quatro camadas construída (3.826 parâmetros), saída `(1, 2)` e probabilidades `[0.17734568, 0.82265437]` | Inferência sintética de uma rede **não treinada** |
| 15 — ONNX Runtime | `~/onnx-env` · `CPUExecutionProvider` | Entrada `[[1., 2., 3.]]` → saída `[[3., 5., 7.]]`, igual ao NumPy | Carregamento do grafo e inferência em CPU; **não** avalia modelo de imagens |

Os ambientes permaneceram separados: o `jupyter-env` executava as células principais, enquanto o TensorFlow foi testado com o kernel `Python 3.14 — Deep Learning`. Não é necessário instalar as dependências opcionais juntas nem adicioná-las ao `requirements.txt` principal.

**A. TensorFlow/Keras — notebook 14 (ambiente `deep-learning-env`):**

```bash
source "$HOME/deep-learning-env/bin/activate"
python -c 'import tensorflow as tf; print(tf.__version__, tf.config.list_physical_devices())'
```

Em uma célula temporária do JupyterLab com o kernel Deep Learning, ou numa sessão Python desse ambiente:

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
print("Formato da saída:", y.shape, "Probabilidades:", y)
```

Um `ModuleNotFoundError` relacionado a `skimage`, ao executar **todo** o notebook com `deep-learning-env`, indica apenas que o ambiente de TensorFlow não contém as bibliotecas principais de processamento de imagens. Não invalida o teste isolado do TensorFlow. Evite `Run All` com o kernel inadequado.

**B. ONNX Runtime — notebook 15 (ambiente `onnx-env`):**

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
print("Provedores:", session.get_providers(), "Saída:", output)
```

**C. dlib — notebook 13 (ambiente `dlib-env`):**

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

**Interpretação:** o autor confirmou que os 16 notebooks principais foram executados localmente no JupyterLab em 14/11/2026, além destes três testes independentes de funcionamento. Isso não equivale a reprodução externa nem a benchmark. Para reavaliar os notebooks principais, selecione o kernel Python padrão e use **Restart Kernel → Run All Cells**, conferindo resultados, gráficos, dependências e avisos.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente ativo com `python -m pip check`. Selecione o kernel do seu ambiente virtual no JupyterLab e reinicie-o antes de executar todas as células. Para os laboratórios opcionais, consulte as instruções atuais de instalação e as [validações registradas](#optional-validation); não execute comandos históricos. Examine os resultados reais e documente diferenças.

</details>

> [!CAUTION]
> Nenhum laboratório comprova acurácia de identificação biométrica, equidade ou robustez em imagens reais. Mantenha os laboratórios opcionais desativados por padrão e diferencie laboratório ignorado de execução bem-sucedida.
