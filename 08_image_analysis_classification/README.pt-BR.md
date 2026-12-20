<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Análise e Classificação de Imagens

*Um percurso progressivo por processamento de imagens, descritores clássicos, classificação, detecção e avaliação responsável.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Explore representação de imagens, amostragem, filtragem, segmentação e extração de atributos antes de estudar classificação visual, detecção, análise facial e inferência neural. Os notebooks combinam imagens sintéticas e imagens das bibliotecas com experimentos locais reproduzíveis; laboratórios opcionais com opt-in de dlib, TensorFlow e ONNX demonstram capacidades específicas sem comprovar acurácia biométrica ou robustez em dados reais.

---

<a id="contents"></a>

### Conteúdo


**Ambiente e execução:** selecione o kernel do seu ambiente virtual isolado (`.venv`, por exemplo). OpenCV e scikit-image são obrigatórios nos capítulos que os importam. dlib, TensorFlow e ONNX são opcionais e desativados por padrão nos notebooks 13–15; altere a flag `EXECUTAR_DLIB`, `EXECUTAR_CNN` ou `EXECUTAR_ONNX` somente para execução manual deliberada em cópias descartáveis, sem modificar os notebooks publicados. Não há instalação automática. As validações e os ambientes históricos registrados abaixo não são requisitos de instalação.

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
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente principal; revise a representação de pixels e compare reamostragem espacial com quantização de intensidades.
> 2. Experimente filtros, limiares, morfologia, interpolação e HOG; examine o efeito nos atributos das imagens.
> 3. Compare classificadores apenas sob protocolos compatíveis; diferencie detecção de identificação e confira formatos das caixas e IoU.
> 4. Use guias para revisar pressupostos e execute laboratórios opcionais apenas com opt-in explícito em ambiente virtual isolado e compatível.
> 5. Documente a diferença entre experimentos sintéticos e avaliação com imagens reais, incluindo limites de equidade e privacidade.

#### Conjuntos de Dados

**Não há dataset externo obrigatório e não há arquivos próprios a disponibilizar em `datasets/`.** Os notebooks 01, 08, 09 e 12 utilizam `load_digits()` do scikit-learn; os notebooks 02–07, 10, 13 e 14 utilizam imagens de demonstração do `scikit-image` (por exemplo, `camera()`, `astronaut()` e `coins()`); os demais utilizam arrays sintéticos ou exemplos NumPy. Os dados de exemplo são carregados pelas bibliotecas instaladas e não devem ser confundidos com uma base para validar modelos em ambientes reais.

Consulte a documentação original dos dados e imagens ([digits do scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_digits.html), [dados do scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html)). Os termos das imagens e bases de terceiros também se aplicam às figuras incorporadas nos notebooks.

<details>
<summary><strong>Resultados Gerados</strong></summary>

Não são necessários artefatos de saída separados. Figuras e resultados numéricos estão incorporados nos notebooks. O notebook 02 distingue reamostragem espacial e quantização de intensidades; seus erros de reconstrução referem-se à imagem demonstrativa específica e não medem tamanho de arquivos comprimidos. Não é necessário criar uma pasta de resultados vazia.

</details>

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Computer Vision: Algorithms and Applications (2ª ed.) | Richard Szeliski | 2022 | [Online](https://szeliski.org/Book/) |

#### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Programming Computer Vision with Python | Jan Erik Solem | 2012 | [Referência](https://www.oreilly.com/library/view/programming-computer-vision/9781449341916/) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

### Tecnologias

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programação e desenvolvimento de notebooks

> [`NumPy`](https://numpy.org/doc/stable/) · [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`Matplotlib`](https://matplotlib.org/stable/)
>
> Computação científica e visualização

> [`scikit-image`](https://scikit-image.org/docs/stable/) · [`scikit-learn`](https://scikit-learn.org/stable/) · [`OpenCV 4.x`](https://docs.opencv.org/4.x/) · [OpenCV 5.x](https://docs.opencv.org/5.x/)
>
> Processamento e classificação de imagens

> [`dlib`](https://dlib.net/) · [`TensorFlow`](https://www.tensorflow.org/guide) · [`Keras`](https://keras.io/guides/) · [`ONNX Runtime`](https://onnxruntime.ai/docs/)
>
> Laboratórios isolados opcionais

> [!NOTE]
> As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Ferramentas adicionais e requisitos de instalação são descritos em [Instalação e Configuração](#installation).

Os laboratórios opcionais estão integrados aos notebooks 13–15 e desativados por padrão. No mesmo ambiente virtual do kernel, instale deliberadamente apenas as dependências opcionais necessárias: dlib, TensorFlow/Keras ou ONNX/ONNX Runtime. Confira a compatibilidade com seu Python e sistema; as versões dos testes históricos são referências, não garantia de instalação. Consulte os [procedimentos registrados](#optional-validation).

Para os laboratórios opcionais, confira primeiro os pacotes necessários no mesmo ambiente isolado do kernel: dlib (13), TensorFlow/Keras (14) ou ONNX e ONNX Runtime (15). Utilize somente pacotes compatíveis e autorizados ou artefatos locais verificados. Não execute os comandos de ativação dos ambientes arquivados como instruções atuais. Se uma dependência estiver indisponível, mantenha o laboratório desativado e registre-o como não executado.

Execute os laboratórios opcionais somente em cópias descartáveis dos notebooks, com a flag correspondente explicitamente habilitada e o interpretador do ambiente virtual ativo verificado. Não publique a flag habilitada nem substitua os outputs padrão canônicos pelos resultados opcionais. Laboratório ignorado não é aprovado. Outras plataformas e layouts de ambiente devem ser verificados separadamente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

### Instalação e Configuração

Para uma instalação nova, crie um ambiente virtual próprio conforme as instruções abaixo. Se já possui um ambiente Python compatível e isolado, ative-o e pule a criação de `.venv`. Escolha a opção da etapa 1 conforme o clone existente.

**1. Baixe somente esta área (Git 2.26 ou posterior)**

No primeiro acesso, use Sparse Checkout e Partial Clone para baixar o conteúdo desta disciplina, mantendo os arquivos da raiz e o um histórico raso (`--depth 1`, apenas o commit mais recente da branch clonada). Consulte referências históricas no GitHub; o mínimo de Git indicado é funcional, não uma recomendação de segurança:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 08_image_analysis_classification
cd 08_image_analysis_classification
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 08_image_analysis_classification
cd 08_image_analysis_classification
```

Se já clonou o repositório integralmente, basta acessar `08_image_analysis_classification`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

**2. Crie e ative o ambiente virtual — Linux/macOS**

O ambiente de referência registrado na revisão R25 é Linux x86_64 com Python 3.14.4. Windows e macOS são alternativas de instalação, não plataformas com instalação limpa validada. Confira a versão do interpretador antes de criar o ambiente; se necessário, selecione um interpretador instalado compatível com os requisitos da disciplina. Laboratórios opcionais têm condições próprias de plataforma e autorização.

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

Se a política do PowerShell impedir a ativação, não altere a política global. A partir da pasta da disciplina, use diretamente o interpretador do ambiente para as etapas 3 e 4 do núcleo (em vez dos comandos com `python` abaixo):

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt ipykernel
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Confira `sys.executable` no kernel selecionado. Essa alternativa não autoriza laboratórios opcionais nem comprova compatibilidade em Windows.

</details>

**3. Instale as dependências e verifique o ambiente**

```bash
python -m pip install -r requirements.txt ipykernel
python -m pip check
```

O piso de JupyterLab corresponde à referência de segurança registrada; não garante segurança integral nem instalação limpa em todas as plataformas.

O JupyterLab está declarado nos requisitos; o ipykernel é instalado juntamente com eles. As dependências principais não têm versões fixadas; não se trata de um lockfile multiplataforma validado. Registre as versões efetivamente instaladas e confira a compatibilidade antes de executar os notebooks.

**4. Selecione o ambiente e inicie o JupyterLab**

```bash
python -m jupyterlab
```

Selecione o kernel associado ao ambiente ativo e confira `sys.executable` no notebook. Inicie o JupyterLab na pasta da área para manter os caminhos relativos dos dados e saídas. Se precisar de um kernel nomeado, execute o comando opcional abaixo antes de iniciar o JupyterLab:

```bash
python -m ipykernel install --user --name ds-08 --display-name "Data Science 08"
```

No notebook 10, o arquivo `haarcascade_frontalface_default.xml` é obtido via `cv2.data.haarcascades`, da instalação local do OpenCV. Não se exige webcam, download externo nem dados biométricos privados. A compatibilidade de versões deve ser verificada no ambiente efetivamente utilizado.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

<a id="validação-focal-atual-p36--12-de-dezembro-de-2026"></a>

#### Validação P36 — 12–13 de dezembro de 2026

| Verificação | Estado | Resultado |
| --- | :---: | --- |
| Controles funcionais e de aplicação focados | Aprovado | 20/20; sete figuras diagnósticas revisadas |
| Laboratório opcional CNN | Aprovado | CPU, 3.826 parâmetros, duas épocas, divisão sintética 60/20; acurácia 1,0 vs baseline majoritário 0,5 |
| Laboratório opcional ONNX | Aprovado | ONNX 1.23.2 / Runtime 1.32.0; CPU; erro absoluto máximo vs NumPy 0,0 |
| Laboratório opcional dlib | Aprovado | dlib 20.0.1, compilado localmente a partir do código-fonte oficial para Python 3.14.4 (CPU); uma face candidata na imagem demonstrativa, zero no controle vazio; sem ground truth; opt-in permanece desativado |

São resultados delimitados da execução anterior em `~/kb-env` (Python 3.14.4, scikit-image 0.26.0, OpenCV 5.1.0, TensorFlow CPU 2.22.0-rc0 e Keras nightly). Em 13 de dezembro de 2026, os 16 notebooks (41 células de código) foram executados em kernels locais separados, sem erros de execução; os três laboratórios opcionais também passaram em cópias separadas com opt-in. Os outputs salvos correspondem às execuções padrão, com opt-in desativado; os resultados opcionais são registrados acima. Os resultados de novembro abaixo permanecem históricos. Isso não equivale a benchmark de classificação de imagens reais ou biometria, validação de modelos pré-treinados, teste de instalação limpa ou multiplataforma, nem revisão de PDFs.

O wheel dlib 20.0.1 compilado localmente a partir do código-fonte oficial (CPU, sem GUI) foi verificado por hash; a disponibilidade em outras plataformas não foi demonstrada. Os notebooks básicos não exigem essa compilação e não há instalação automática.

A execução integral anterior utilizou versões pré-estáveis. Em 13 de dezembro de 2026, o `~/kb-env` oficial adotou TensorFlow CPU 2.22.0, Keras 3.16.0, Protobuf 7.37.0 e wrapt 2.5.2. Os testes direcionados de runtime CNN e ONNX passaram no ambiente atualizado (acurácia sintética 1,0 e erro aritmético 0,0); as versões das outras 159 distribuições foram preservadas e o `pip check` passou. A execução integral dos 16 notebooks e a evidência opt-in dlib precedem essa atualização; os outputs salvos foram preservados, sem alegar nova execução integral.

Uma revisão documental estática posterior encontrou 41/41 contadores de execução salvos em 16 notebooks, nenhum output de erro e as três flags opcionais desativadas. Essa inspeção não reproduz os testes opcionais nem autentica seus recibos originais.

#### Resultados históricos da validação — novembro de 2026

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks principais | **Aprovado** | 16/16 · execução local do autor, 14/11 |
| Revalidação do núcleo | **Aprovado** | 16/16 · cópias isoladas; 02 e 11 reexecutados localmente |
| Testes isolados opcionais | **Aprovado** | 3/3 · dlib, TensorFlow, ONNX |
| Laboratórios opcionais integrados | **Aprovado** | 13, 14, 15 · resultados locais salvos |

*Validação registrada: novembro de 2026 (revisão inicial em 14/11). Evidência histórica, não uma nova auditoria de execução.*

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

#### Finalização científica — novembro de 2026

Após a revisão original de 14/11 documentada abaixo, o núcleo completo foi reexecutado em cópias isoladas (**16/16 aprovados**). As correções científicas dos notebooks [02](./02_pixels_amostragem_quantizacao.ipynb) e [11](./11_deteccao_facial_pipeline.ipynb) também foram executadas localmente sem erros, conforme confirmação do autor. O notebook 02 agora distingue reamostragem espacial de **quantização de intensidades em 2 e 4 bits**, com comparações de reconstrução. O notebook 11 trata com segurança caixas XYXY inválidas ou sem área no cálculo de **interseção sobre união (IoU)**.

As detecções Haar utilizam caixas XYWH; converta para XYXY antes de usar a função IoU do notebook 11. A função rejeita caixas malformadas, não finitas ou invertidas e retorna zero para união de área nula. As caixas do exemplo são fictícias. Detecções candidatas em imagens demonstrativas não comprovam acurácia de detecção ou desempenho de identificação biométrica.

Os exemplos de dígitos comparam pipelines distintos: HOG + LinearSVC e pixels escalonados + SVC RBF utilizam a mesma divisão estratificada registrada, enquanto PCA + LDA usa outra semente. As diferenças são descritivas, não uma estimativa isolada do efeito dos atributos. PCA + LDA ilustra em dígitos a ideia matemática de descritores faciais; não é benchmark de reconhecimento facial nem validação empírica do LBPH.

Os exemplos de bootstrap são ilustrativos: a reamostragem por pessoa preserva a dependência intrapessoa no exemplo agrupado, ao contrário da reamostragem independente de observações. Amostras pequenas e rótulos sintéticos não sustentam conclusões sobre equidade demográfica nem garantia geral de cobertura.

Historicamente, os laboratórios integrados aos notebooks 13–15 chamavam ambientes separados a partir do kernel principal. Estes são os resultados históricos salvos:

| Notebook | Novo experimento integrado | Resultado observado e alcance científico |
|---|---|---|
| [13 — dlib](./13_hog_dlib_detectores.ipynb) | Detector facial HOG em `~/dlib-env` | dlib **20.0.1**; uma face candidata na imagem demonstrativa; zero no controle vazio. **Sem ground truth ou medida de acurácia de reconhecimento facial**. |
| [14 — CNN](./14_cnn_transfer_learning_visual.ipynb) | CNN pequena treinada do zero em `~/deep-learning-env` | TensorFlow **2.22.0-rc0**; **2 épocas**, 60 amostras sintéticas de treino e 20 de teste; acurácia 1,0 no teste sintético. **Sem pesos pré-treinados, avaliação em imagens reais ou transfer learning validado**. |
| [15 — ONNX](./15_onnx_inferencia_moderna.ipynb) | Grafo aritmético ONNX com tensor de imagem em `~/onnx-env` | ONNX Runtime **1.32.0**, `CPUExecutionProvider`; diferença numérica máxima em relação ao NumPy **0,0**. **Não é um classificador de imagens**. |

As células são opcionais; os ambientes indicados acima descrevem as execuções históricas; ausência de ambiente opcional **não** equivale à execução aprovada do laboratório. Os notebooks contêm outputs salvos das execuções padrão; os resultados dos laboratórios opcionais são documentados separadamente. Não são necessários datasets externos, artefatos exportados obrigatórios, downloads de pesos ou novos arquivos em `outputs/`. Os resultados são demonstrações didáticas, não comprovação de acurácia, robustez, justiça de modelo em produção ou identificação biométrica.

A CNN opcional treina do zero em 80 imagens RGB sintéticas com listras verticais ou horizontais: 60 imagens de treino e 20 de teste, duas épocas, sem divisão de validação separada. A acurácia registrada de 100% é específica desse exemplo. O exercício ONNX verifica o layout do tensor e a concordância aritmética com NumPy, não classificação visual ou inferência pré-treinada.

**Nota histórica:** os testes isolados descritos abaixo documentam a validação anterior, em 14/11, antes da integração dos três laboratórios aos notebooks. Permanecem registrados para reprodutibilidade.

</details>

<a id="optional-validation"></a>

<details>
<summary><strong>Verificações históricas dos laboratórios opcionais (procedimentos de arquivo)</strong></summary>

#### Procedimentos reproduzíveis dos laboratórios opcionais — 14 de novembro de 2026

Os **três testes complementares abaixo foram executados pelo autor**, separadamente, após a revisão dos notebooks principais. Eles comprovam instalação funcional e inferência básica em ambientes Python isolados; **não** comprovam treinamento, acurácia preditiva nem desempenho em imagens reais. Os testes foram feitos fora dos notebooks, sem modificar suas células executáveis.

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

Estas licenças se aplicam apenas aos materiais sobre os quais o autor possui os direitos necessários; o código e o texto educacional de um mesmo notebook podem ter licenças diferentes. Consulte também a [licença local do código](../LICENSE-CODE.txt).

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a></td>
<td valign="middle"><strong>Código-fonte</strong> | Scripts e código original dos notebooks.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a></td>
<td valign="middle"><strong>Conteúdo educacional</strong> | Textos originais, READMEs e guias.</td>
</tr>
<tr>
<td align="center" valign="middle">Termos de terceiros</td>
<td valign="middle"><strong>Conteúdo externo</strong> | Conjuntos de dados, imagens, marcas e outros recursos; aplicam-se os respectivos termos.</td>
</tr>
</table>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contato

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="Logo EP" height="90"></a>

Vamos trocar ideias sobre ciência de dados.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="E-mail" height="48"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="48"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="48"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="48"></a>

<a href="mailto:eduardojr.pereira@gmail.com">E-mail</a> · <a href="https://www.linkedin.com/in/eduardo-jr-pereira/">LinkedIn</a> · <a href="https://github.com/eduardojr-pereira">GitHub</a> · <a href="https://discord.com/users/533043855122235393">Discord</a>

</div>

<!-- EP-FOOTER:END -->
