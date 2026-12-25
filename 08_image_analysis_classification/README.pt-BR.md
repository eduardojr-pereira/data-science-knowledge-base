<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Análise e Classificação de Imagens

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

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
| Processamento de Imagens | [scikit-image](https://scikit-image.org/docs/stable/), [OpenCV 4.13.0](https://docs.opencv.org/4.13.0/), [OpenCV 5.x](https://docs.opencv.org/5.x/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Detecção de Objetos (opcional) | [dlib](https://dlib.net/) |
| Aprendizado Profundo (opcional) | [TensorFlow CPU](https://www.tensorflow.org/guide) 2.22.0, [Keras](https://keras.io/guides/) 3.16.0 |
| Inferência de Modelos (opcional) | [ONNX](https://onnx.ai/), [ONNX Runtime](https://onnxruntime.ai/docs/) |

> [!NOTE]
> As dependências da disciplina estão em [`requirements.txt`](./requirements.txt), que inclui o ambiente comum da raiz. As versões de referência estão em [`constraints.txt`](../constraints.txt).

---

<a id="installation"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../CONTRIBUTING.md#setup-pt-br), utilizando a pasta desta disciplina. Se estiver na raiz de uma cópia que já contém a disciplina, acesse-a com o comando abaixo. Depois, siga as instruções específicas de instalação e de configuração do kernel.

```bash
cd 08_image_analysis_classification
```

**Windows sem ativação:** Se a ativação do ambiente virtual estiver bloqueada, utilize estes comandos em vez dos comandos de instalação e abertura do JupyterLab nas etapas abaixo. Confira o kernel conforme indicado na etapa 2.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install -r requirements.txt
python -m pip check
```

As versões de referência, incluindo JupyterLab, estão centralizadas em `../constraints.txt`. Elas não garantem segurança nem compatibilidade em todas as plataformas. Use um ambiente isolado e verifique a compatibilidade antes de executar os notebooks.

#### 2. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel identificado por um nome específico, registre-o antes de iniciar o JupyterLab.

```bash
python -m ipykernel install --user --name ds-08 --display-name "Data Science 08"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

No notebook 10, o arquivo `haarcascade_frontalface_default.xml` é obtido via `cv2.data.haarcascades`, da instalação local do OpenCV. Não é necessário utilizar webcam, baixar dados externos ou fornecer dados biométricos pessoais. A compatibilidade de versões deve ser verificada no ambiente efetivamente utilizado.

#### Laboratórios Opcionais

Na homologação de 24/12/2026 (Linux x86_64, Python 3.14.4), o dlib 20.0.1 foi compilado localmente a partir da distribuição fonte oficial do PyPI, com CUDA e FFmpeg desativados. Confira o SHA-256 da fonte antes de compilar: `7cb2a09467de032332c743bc967007f016598c66c9c9ebc54a5b66d3d9e46d54`. O wheel local resultante teve SHA-256 `23955267d7d37b94981a38633a4570ac7bdb5a1ec1c7fe200f52490e84d31e53`; novas compilações podem produzir hashes diferentes. Não utilize wheels de terceiros não verificados.

Para reproduzir a compilação em CPU, execute a partir do diretório da disciplina, com Python 3.14.4, GCC/G++ 15.2.0 e um ambiente acadêmico já ativado. O ambiente temporário de compilação é independente. O comando abaixo é uma reconstrução do procedimento homologado, não uma nova execução.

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


Selecione o kernel do seu ambiente virtual isolado (por exemplo, `.venv`). OpenCV e scikit-image são obrigatórios nos notebooks que os importam. Os laboratórios opcionais dos notebooks 13–15 ficam desativados por padrão; instale apenas os pacotes compatíveis necessários ao laboratório escolhido. Não há instalação automática.

| Notebook | Tecnologia | Variável de execução |
| :---: | --- | --- |
| 13 | dlib | `EXECUTAR_DLIB` |
| 14 | TensorFlow/Keras | `EXECUTAR_CNN` |
| 15 | ONNX e ONNX Runtime | `EXECUTAR_ONNX` |

Verifique a compatibilidade com sua versão do Python e sua plataforma. Utilize apenas pacotes compatíveis e autorizados ou artefatos locais verificados. Os [registros de validação](#optional-validation) descrevem o ambiente testado e não garantem compatibilidade com outras configurações. Se faltar uma dependência, mantenha o laboratório desativado e registre que ele não foi executado.

Habilite a variável correspondente somente para executar intencionalmente o laboratório em uma cópia temporária, após conferir o interpretador do ambiente virtual ativo. Não modifique os notebooks publicados, nem publique variáveis habilitadas ou substitua os resultados padrão originais pelos resultados opcionais. Um laboratório não executado não conta como aprovado. Verifique separadamente outras plataformas e configurações de ambiente.

---

<a id="validation"></a>

### Testes e Validação

<a id="validação-focal-atual-p36--12-de-dezembro-de-2026"></a>
<a id="validação-p36--1213-de-dezembro-de-2026"></a>
<a id="validação-histórica--novembro-de-2026"></a>

Consulte os [resultados, ambientes registrados e limites da validação](../VALIDATION.md#area-08-pt-br) desta disciplina. Os detalhes técnicos e os procedimentos de reprodução permanecem abaixo.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

#### Evidências Técnicas — novembro de 2026

**Processamento de imagens e execução dos notebooks.** Após a revisão de 14/11, todos os notebooks principais foram reexecutados em cópias isoladas (**16/16 aprovados**). O autor também confirmou a execução local, sem erros, das correções científicas dos notebooks [02](./02_pixels_amostragem_quantizacao.ipynb) e [11](./11_deteccao_facial_pipeline.ipynb). O notebook 02 distingue reamostragem espacial de **quantização de intensidades em 2 e 4 bits**, com comparações de reconstrução. O notebook 11 trata caixas XYXY inválidas ou sem área no cálculo de **razão entre a interseção e a união (IoU)**.

**Detecção de objetos e faces.** As detecções Haar utilizam caixas XYWH; converta-as para XYXY antes de aplicar a função IoU do notebook 11. A função rejeita caixas malformadas, com coordenadas não finitas ou limites invertidos, e retorna zero quando a união tem área nula. As caixas do exemplo são sintéticas. Detecções candidatas em imagens demonstrativas não comprovam acurácia de detecção ou desempenho de identificação biométrica.

**Classificação visual.** Os exemplos de dígitos comparam fluxos de processamento distintos: HOG + LinearSVC e pixels escalonados + SVC RBF utilizam a mesma divisão estratificada registrada, enquanto PCA + LDA utiliza outra semente. As diferenças são descritivas e não isolam o efeito das características. PCA + LDA ilustra a matemática dos descritores faciais utilizando dígitos; não constitui uma avaliação de reconhecimento facial nem validação empírica do LBPH.

**Avaliação e equidade.** Os exemplos de bootstrap ilustram como a reamostragem por pessoa preserva a dependência entre observações do mesmo indivíduo, ao contrário da reamostragem independente. Amostras pequenas e rótulos sintéticos não sustentam conclusões de equidade demográfica nem uma garantia geral de cobertura.

#### Laboratórios opcionais integrados — dezembro de 2026

Os três laboratórios passaram em modo padrão e ativo, em ambiente isolado de CPU com as dependências comuns (18 células executadas).

| Notebook | Novo experimento integrado | Resultado observado e alcance científico |
|---|---|---|
| [13 — dlib](./13_hog_dlib_detectores.ipynb) | Detector facial HOG | dlib **20.0.1**; uma face candidata na imagem demonstrativa; nenhuma detecção na imagem de controle vazia. **Sem anotações de referência (ground truth) ou medida de acurácia de reconhecimento facial**. |
| [14 — CNN](./14_cnn_transfer_learning_visual.ipynb) | CNN pequena treinada do zero | TensorFlow **2.22.0**; **2 épocas**, 60 amostras sintéticas de treino e 20 de teste; acurácia 1,0 no teste sintético. **Sem pesos pré-treinados, avaliação em imagens reais ou validação de aprendizado por transferência**. |
| [15 — ONNX](./15_onnx_inferencia_moderna.ipynb) | Grafo computacional ONNX que realiza operações aritméticas sobre um tensor de imagem | ONNX Runtime **1.32.0**, `CPUExecutionProvider`; diferença numérica máxima em relação ao NumPy **0,0**. **Não é um classificador de imagens**. |

Um ambiente opcional indisponível não pode ser considerado um laboratório aprovado. Os notebooks preservam as saídas das execuções padrão; os resultados opcionais são documentados separadamente. Não são necessários conjuntos de dados externos, artefatos exportados obrigatórios, downloads de pesos ou novos arquivos em `outputs/`. As demonstrações não comprovam acurácia, robustez, equidade ou identificação biométrica em produção.

**Treinamento da CNN e inferência com ONNX.** A CNN opcional é treinada do zero em 80 imagens RGB sintéticas com listras horizontais ou verticais: 60 imagens de treino, 20 de teste, duas épocas e nenhum conjunto de validação separado. A acurácia registrada de 100% se aplica apenas a esse exemplo. O exercício ONNX verifica a organização do tensor e a concordância aritmética com NumPy, não a classificação visual nem a inferência com um modelo pré-treinado.


</details>

<a id="optional-validation"></a>

Consulte os [registros de validação](../VALIDATION.md#area-08-pt-br). Utilize um ambiente especializado isolado que inclua as dependências comuns e mantenha os laboratórios desativados por padrão.

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente ativo com `python -m pip check`. No JupyterLab, selecione o kernel do seu ambiente virtual e reinicie-o antes de executar todas as células. Para os laboratórios opcionais, siga as instruções de instalação e compare seus resultados com os [registros de validação](#optional-validation). Documente eventuais diferenças.

</details>

> [!CAUTION]
> Nenhum laboratório comprova acurácia de identificação biométrica, equidade ou robustez em imagens reais. Mantenha os laboratórios opcionais desativados por padrão e diferencie laboratório ignorado de execução bem-sucedida.

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../LICENSE.md#mit-pt-br), e o conteúdo educacional original sob a [CC BY-NC 4.0](../LICENSE.md#cc-by-nc-4-0-pt-br).

Os materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../LICENSE.md#portugues) para mais detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para reportar vulnerabilidades de segurança, siga a [Política de Segurança](../SECURITY.md#portugues).
