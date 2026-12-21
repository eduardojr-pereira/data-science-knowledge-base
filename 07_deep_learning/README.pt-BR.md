<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Aprendizado Profundo

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Dos fundamentos e da otimização de redes neurais às arquiteturas convolucionais e recorrentes, mecanismos de atenção e avaliação de modelos.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Fundamentos, história e aplicações de Deep Learning](./01_fundamentos_deep_learning.ipynb) | [PDF](./reference_materials/01_fundamentos_deep_learning.pdf) |
| [02 - Tensores, TensorFlow e Keras](./02_tensores_tensorflow_keras.ipynb) | [PDF](./reference_materials/02_tensores_tensorflow_keras.pdf) |
| [03 - Preparação de dados para redes neurais](./03_preparacao_para_redes.ipynb) | [PDF](./reference_materials/03_preparacao_para_redes.pdf) |
| [04 - Neurônio artificial, ativações e perceptron](./04_neuronio_perceptron.ipynb) | [PDF](./reference_materials/04_neuronio_perceptron.pdf) |
| [05 - Funções de perda, gradientes e otimização](./05_perdas_gradientes_otimizacao.ipynb) | [PDF](./reference_materials/05_perdas_gradientes_otimizacao.pdf) |
| [06 - Backpropagation, MLP e problema XOR](./06_backpropagation_mlp_xor.ipynb) | [PDF](./reference_materials/06_backpropagation_mlp_xor.pdf) |
| [07 - Keras Sequential: regressão e classificação](./07_keras_sequential.ipynb) | [PDF](./reference_materials/07_keras_sequential.pdf) |
| [08 - Keras Functional e arquiteturas flexíveis](./08_keras_functional.ipynb) | [PDF](./reference_materials/08_keras_functional.pdf) |
| [09 - Avaliação neural, baselines e comparações justas](./09_avaliacao_baselines.ipynb) | [PDF](./reference_materials/09_avaliacao_baselines.pdf) |
| [10 - Hiperparâmetros, inicialização e treinamento](./10_hiperparametros_inicializacao.ipynb) | [PDF](./reference_materials/10_hiperparametros_inicializacao.pdf) |
| [11 - Regularização, BatchNorm, Dropout e callbacks](./11_regularizacao_callbacks.ipynb) | [PDF](./reference_materials/11_regularizacao_callbacks.pdf) |
| [12 - Persistência de modelos e reprodutibilidade](./12_persistencia_reproducibilidade.ipynb) | [PDF](./reference_materials/12_persistencia_reproducibilidade.pdf) |
| [13 - Fundamentos matemáticos de convolução e CNNs](./13_convolucao_cnn_matematica.ipynb) | [PDF](./reference_materials/13_convolucao_cnn_matematica.pdf) |
| [14 - CNNs na prática: MNIST, Fashion-MNIST e CIFAR](./14_cnn_na_pratica.ipynb) | [PDF](./reference_materials/14_cnn_na_pratica.pdf) |
| [15 - Data augmentation e avaliação robusta em visão](./15_augmentation_robustez.ipynb) | [PDF](./reference_materials/15_augmentation_robustez.pdf) |
| [16 - Arquiteturas clássicas e transferência de aprendizado](./16_arquiteturas_transfer_learning.ipynb) | [PDF](./reference_materials/16_arquiteturas_transfer_learning.pdf) |
| [17 - Interpretabilidade visual e detecção de objetos](./17_interpretabilidade_visao.ipynb) | [PDF](./reference_materials/17_interpretabilidade_visao.pdf) |
| [18 - Redes recorrentes, LSTM e GRU](./18_rnn_lstm_gru.ipynb) | [PDF](./reference_materials/18_rnn_lstm_gru.pdf) |
| [19 - Modelos sequenciais: séries temporais e sentimentos](./19_sequencias_series_sentimentos.ipynb) | [PDF](./reference_materials/19_sequencias_series_sentimentos.pdf) |
| [20 - Atenção, Transformers e tendências em Deep Learning](./20_atencao_transformers.ipynb) | [PDF](./reference_materials/20_atencao_transformers.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Configure o ambiente e estude os fundamentos das redes neurais, tensores, perceptron e retropropagação. Consulte os guias técnicos ao longo do percurso.
> 2. Compare modelos de referência simples com redes multicamadas e explore a otimização, controlando o pré-processamento, as partições dos dados e as sementes aleatórias.
> 3. Estude inicialização, hiperparâmetros, regularização, callbacks e persistência de modelos. Examine as curvas de validação antes de interpretar o conjunto de teste.
> 4. Explore convolução, aumento de dados e interpretabilidade.
> 5. Estude redes recorrentes, séries temporais, atenção e Transformers, preservando a ordem temporal nas previsões. Utilize o mesmo ambiente Python para os laboratórios opcionais de TensorFlow/Keras, autorize sua execução explicitamente e diferencie modelos treinados de demonstrações com pesos aleatórios.

#### Conjuntos de Dados e Resultados

Os notebooks utilizam dados sintéticos e conjuntos de dados disponibilizados pelo scikit-learn. Não é necessário obter datasets externos. Os laboratórios neurais opcionais não devem baixar pesos externos sem configuração explícita.

**Escopo dos experimentos.** Construir uma rede, conferir as dimensões dos tensores e realizar a propagação direta não equivale a treinar um modelo de ponta a ponta. O procedimento de aprendizado por transferência com MobileNetV2 é apenas documentado; nenhum peso pré-treinado foi baixado ou utilizado.

<details>
<summary><strong>Resultados gerados</strong></summary>

Os oito artefatos dos exercícios principais e o histórico de treinamento da CNN do laboratório opcional do notebook 14 compõem os nove arquivos versionados abaixo. Nunca carregue um modelo serializado de origem não confiável.

| Notebook | Arquivo | Formato |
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

Os CSVs dos notebooks 07, 09 e 11 registram resultados dos exercícios de MLP com scikit-learn, não históricos de treinamento do Keras. No notebook 10, `mean_test_score` e `std_test_score` referem-se às partições de validação do conjunto de treino (terminologia do GridSearchCV), não ao conjunto de teste independente. Os experimentos envolvem tarefas e métricas distintas e não devem ser comparados diretamente.

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Understanding Deep Learning | Simon J. D. Prince | 2023 | [Online](https://udlbook.github.io/udlbook/) |
| Dive into Deep Learning (2ª ed., online; versão 2026.12.02 consultada em 14/12/2026) | Alexander J. Smola | 2026 | [Online](https://d2l.ai/) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Deep Learning | Goodfellow, Bengio & Courville | 2016 | [Online](https://www.deeplearningbook.org/) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/), [documentação 3.14](https://docs.python.org/3.14/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Visualização de Dados | [Matplotlib](https://matplotlib.org/stable/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Persistência de Modelos | [joblib](https://joblib.readthedocs.io/) |
| Aprendizado Profundo (opcional) | [TensorFlow](https://www.tensorflow.org/guide), [Keras](https://keras.io/guides/) |

> [!NOTE]
> As versões das dependências principais de Python estão fixadas em [`requirements.txt`](./requirements.txt). O JupyterLab é instalado separadamente. TensorFlow CPU e Keras são opcionais; as versões testadas no ambiente compartilhado estão descritas em [Instalação e Configuração](#installation).

#### Referências complementares

- [Guia de serialização e persistência do Keras](https://keras.io/guides/serialization_and_saving/)

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 07_deep_learning
cd 07_deep_learning
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 07_deep_learning
cd 07_deep_learning
```

**Clone completo.** Abra `07_deep_learning` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt "jupyterlab==4.6.7"
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Confira `sys.executable` no kernel selecionado. Esses comandos são uma alternativa de configuração, não uma validação de compatibilidade com o Windows nem uma autorização para executar laboratórios opcionais.

</details>

#### 3. Instale as dependências e verifique o ambiente

```bash
python -m pip install --only-binary=:all: -r requirements.txt "jupyterlab==4.6.7"
python -m pip check
```

#### 4. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel com nome próprio, registre-o antes de iniciar o JupyterLab.

```bash
python -m ipykernel install --user --name ds-07 --display-name "Data Science 07"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

O comando abaixo é uma opção de instalação ainda sujeita à conferência dos pacotes binários compatíveis e do plano de instalação autenticado, em ambiente isolado. Interrompa se não for possível instalar exclusivamente a partir de binários. Um `pip check` bem-sucedido, por si só, não comprova compatibilidade de execução.

```bash
python -m pip install --only-binary=:all: "tensorflow-cpu==2.22.0" "keras==3.16.0"
python -m pip check
```

<details>
<summary><strong>Ambiente unificado e laboratórios neurais opcionais</strong></summary>

**Ambiente de referência:** `kb-env`, Python 3.14.4, Linux x86_64, TensorFlow CPU 2.22.0, Keras 3.16.0, Protobuf 7.37.0 e wrapt 2.5.2. Os exercícios principais e os laboratórios neurais opcionais utilizam o mesmo kernel. Os resultados históricos foram produzidos com versões preliminares das dependências.

Em 13 de dezembro de 2026, os testes de regressão de 20 células em 17 notebooks foram aprovados em ambiente isolado com versões estáveis. A atualização oficial posterior passou nas verificações das dependências e nos testes pontuais do ambiente compartilhado. Isso não representa nova execução integral da disciplina, instalação do zero ou validação em outras plataformas.

O arquivo `requirements.txt` fixa as versões das dependências diretas, não de todas as dependências transitivas. Verifique conflitos antes de instalar pacotes em um ambiente existente e evite atualizar ou rebaixar versões indiscriminadamente.

Escolha entre os exercícios principais, a execução neural ou a execução neural com exportação isolada antes de iniciar outro servidor. Encerre o servidor anterior e remova as variáveis de autorização existentes em um terminal dedicado na pasta da disciplina. Os comandos a seguir utilizam Bash no Linux.

```bash
unset KBA_A07_NEURAL KBA_A07_EXPORT KBA_A07_NOTEBOOK_ROOT KBA_A07_EXPORT_DIR
```

Para o núcleo, prossiga diretamente ao lançamento abaixo. Para execução neural em CPU, defina:

```bash
export KBA_A07_NEURAL=1
export KERAS_BACKEND=tensorflow CUDA_VISIBLE_DEVICES=-1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
export TF_NUM_INTRAOP_THREADS=1 TF_NUM_INTEROP_THREADS=1
```

Somente para execução neural com exportação isolada, defina também:

```bash
export KBA_A07_NOTEBOOK_ROOT="$(pwd -P)"
export KBA_A07_EXPORT_DIR="$(mktemp -d "${TMPDIR:-/tmp}/kba-a07-exports.XXXXXX")"
export KBA_A07_EXPORT=1
```

Após todas as configurações escolhidas, inicie o JupyterLab uma única vez no mesmo terminal:

```bash
python -m jupyterlab
```

O notebook 14 exige treinamento real da CNN na sessão atual antes de exportar seu histórico. Não execute a célula final de exportação desse notebook sem treino neural. Para retornar ao núcleo, encerre o servidor autorizado, remova as quatro flags/variáveis acima e inicie outro servidor.

O destino deve ser externo à árvore do notebook e a qualquer repositório Git. Cada exportação cria um diretório novo, sem sobrescrever os outputs versionados. Execute os notebooks individualmente, reinicie o kernel antes de executar todas as células e encerre-o ao terminar. Não carregue modelos Joblib de origem não confiável. A transferência real com MobileNetV2 não foi executada; nenhum peso externo foi baixado. Os comandos de autorização acima foram definidos para Linux; adapte a configuração do ambiente em outros sistemas compatíveis.

</details>

---

<a id="validation"></a>

### Testes e Validação

<a id="resultados-da-validação"></a>

#### Evidências registradas de escopo integral (12/12/2026)

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Notebooks e células de código | **Aprovado** | 20/20 · 74/74 · kernel `kb-env` |
| Laboratórios neurais | **Aprovado** | 17 notebooks com execução neural em CPU |
| Artefatos | **Aprovado no escopo** | 9 hashes registrados; 8 arquivos verificados centralmente; Joblib apenas por hash local |
| Histórico CNN | **Aprovado** | 12 épocas finitas após treino real; 100% no teste sintético delimitado |

*Validação registrada em 12/12/2026. Os contadores de execução e resultados salvos foram conferidos com o código-fonte e as reexecuções locais; não comprovam, de forma independente, a invocação manual do kernel.*

#### Verificações posteriores no ambiente estável

Em 13/12/2026, foram realizados testes de regressão de 20 células em 17 notebooks e verificações do ambiente compartilhado descrito na seção de instalação. Não houve uma nova execução integral nem teste de instalação do zero.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

**Preservação dos notebooks.** O código-fonte e os identificadores das 74 células foram preservados na etapa manual.

**Convergência e avaliação das MLPs.** Os três problemas de convergência foram resolvidos; os limites e os números de iterações efetivas foram 1.500/179, 1.600/1.299 e 800/421. O modelo de regressão padroniza o alvo usando somente os dados de treino. Os três experimentos desativam o early stopping interno e preservam o conjunto de teste externo.

**Persistência de modelos.** A persistência com Keras e Joblib foi demonstrada apenas com modelos criados na sessão. Nenhum binário histórico foi desserializado.

**Avisos e limitações.** A saída da CNN contém cinco avisos de alocação de memória, sem erros de execução. Os avisos de depreciação do Keras/NumPy observados em reexecuções anteriores continuam sendo uma limitação da combinação de versões. As localizações históricas das páginas dos capítulos 06–20 não foram confirmadas e os PDFs não foram revisados nesta etapa. A instalação do zero, a generalização externa e o aprendizado por transferência com pesos pré-treinados não foram avaliados.

**Treinamento e avaliação da CNN.** O experimento registrado utiliza 160 imagens sintéticas de 12×12 pixels em escala de cinza, com barras horizontais ou verticais e ruído, não MNIST, Fashion-MNIST ou CIFAR. Os conjuntos de treino, validação e teste contêm, respectivamente, 96, 24 e 40 imagens. O CSV registra apenas o histórico de treino e validação; a acurácia no teste independente de 40 imagens consta na saída padrão do notebook. O experimento não comprova generalização em imagens reais nem permite comparação direta com o modelo linear de referência do outro experimento.

**Previsão de séries temporais.** O notebook 19 avalia previsões de um passo à frente com valores anteriores observados, para 46 alvos de teste em ordem cronológica. O CSV publicado apresenta MAE aproximado de 0,18873 para Ridge e 0,18949 para o modelo de referência baseado no último valor observado. Os resultados quase iguais não demonstram melhoria relevante nem previsão recursiva de longo horizonte.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente com `python -m pip check`. Selecione o kernel e o modo de execução descrito na [instalação](#installation), autorizando os laboratórios opcionais ou a exportação isolada apenas quando necessário. Reinicie o kernel antes de executar cada notebook e examine métricas, avisos, tabelas, gráficos e hashes. Modelos e históricos de treinamento podem ser não determinísticos; não exija igualdade byte a byte.

</details>

> [!CAUTION]
> Os resultados são didáticos; não constituem validação de desempenho em produção. Nunca desserialize arquivos `.joblib` de origem não confiável.

**Rastreabilidade histórica da serialização (notebook 12):** a saída histórica da célula de exportação registra Python 3.14.4, scikit-learn 1.9.1 e NumPy 2.5.4. A versão do Joblib não está estabelecida. O [artefato publicado](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/3f902438354cd571712bb69d91ce527e496ff5e6/07_deep_learning/outputs/12_pipeline_logistic_regression.joblib) tem 1.409 bytes e blob Git `a554cb241754c2e11eccfe1fa913cf3a7b277b6a`. A versão do scikit-learn também consta nos bytes do binário. Trata-se de registro histórico, não de ambiente reproduzido ou lock de dependências; não comprova identidade binária com uma nova execução. Nenhuma desserialização do modelo histórico foi realizada nesta revisão.

Par atualmente publicado (baseline 789c68c): o artefato Joblib de 1.418 bytes tem blob Git d10ca32c08384771407651b5a85040bc1620b58c e SHA-256 2a17e3bdddf825a54edb936a4604b0625ba9ed01dc936d35321de444cca024fe, coincidente com o manifesto JSON publicado. O manifesto registra Python 3.14.4, scikit-learn 1.10.0, NumPy 2.5.5 e Joblib 1.6.0. Trata-se de artefato distinto do histórico acima. Integridade dos bytes não comprova desserialização segura nem reprodução independente.
