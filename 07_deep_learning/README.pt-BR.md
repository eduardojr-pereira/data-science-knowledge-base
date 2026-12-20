<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Deep Learning

*Um percurso progressivo e reproduzível por fundamentos de redes neurais, avaliação, CNNs, RNNs e atenção.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Estude redes neurais desde operações com tensores, otimização e retropropagação até arquiteturas multicamadas, convolucionais, recorrentes e baseadas em atenção. Compare baselines, regularização, persistência e avaliação temporal; os exercícios principais e laboratórios opcionais TensorFlow/Keras distinguem demonstrações matemáticas de treinamento real e de inferência com modelos pré-treinados.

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
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente principal; consulte os guias ao avançar de tensores à retropropagação.
> 2. Compare um baseline simples com arquiteturas neurais; controle preparação, partições e sementes aleatórias.
> 3. Varie inicialização, regularização e callbacks; examine curvas de validação antes de interpretar o teste.
> 4. Estude convolução, aumento de dados, redes recorrentes e atenção; preserve a ordem temporal nas previsões.
> 5. Use o mesmo ambiente Python e autorize explicitamente os laboratórios TensorFlow/Keras; diferencie treinamento de demonstrações com pesos aleatórios.

#### Conjuntos de Dados

Não há dataset externo obrigatório. Os notebooks utilizam exemplos sintéticos ou conjuntos de dados fornecidos pelo scikit-learn; os laboratórios neurais opcionais não devem baixar pesos externos sem configuração explícita.

Os experimentos usam dados sintéticos e datasets integrados ao scikit-learn. Construção de arquiteturas, verificações de dimensões e passes diretos não equivalem a treinamento integral. O procedimento de transferência MobileNetV2 é documental; não foram baixados nem utilizados pesos pré-treinados nesse experimento.

<details>
<summary><strong>Resultados Gerados</strong></summary>

Nove artefatos versionados: oito artefatos principais e o histórico de treinamento CNN opcional do notebook 14. Nunca carregue um modelo serializado não confiável.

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

Os CSVs dos notebooks 07, 09 e 11 registram exercícios MLP do scikit-learn, não históricos de treinamento Keras. No notebook 10, mean_test_score e std_test_score referem-se aos folds de validação dentro do treino (terminologia do GridSearchCV), não ao teste reservado. Os experimentos utilizam tarefas e métricas distintas e não devem ser ranqueados conjuntamente.

</details>

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Understanding Deep Learning | Simon J. D. Prince | 2023 | [Online](https://udlbook.github.io/udlbook/) |
| Dive into Deep Learning (2ª ed., online; versão 2026.12.02 consultada em 14/12/2026) | Alexander J. Smola | 2026 | [Online](https://d2l.ai/) |

#### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Deep Learning | Goodfellow, Bengio & Courville | 2016 | [Online](https://www.deeplearningbook.org/) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

### Tecnologias

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programação e desenvolvimento de notebooks

> [`NumPy`](https://numpy.org/doc/stable/) · [`pandas`](https://pandas.pydata.org/docs/) · [`Matplotlib`](https://matplotlib.org/stable/)
>
> Computação numérica e visualização

> [`scikit-learn`](https://scikit-learn.org/stable/) · [`joblib`](https://joblib.readthedocs.io/)
>
> Aprendizado de máquina e persistência

> [`TensorFlow`](https://www.tensorflow.org/guide) · [`Keras`](https://keras.io/guides/)
>
> Laboratórios neurais opcionais

> [!NOTE]
> As dependências Python principais estão fixadas em [`requirements.txt`](./requirements.txt); o JupyterLab é instalado separadamente. TensorFlow CPU e Keras são opcionais, com versões do runtime compartilhado testado descritas em [Instalação e Configuração](#installation).

<details>
<summary><strong>Referências Complementares</strong></summary>

- [Deep Learning Book](https://www.deeplearningbook.org/)
- [Guia de serialização e persistência do Keras](https://keras.io/guides/serialization_and_saving/)

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

### Instalação e Configuração

Execute as etapas na ordem. Se já possui um ambiente Python compatível, ative-o e pule a criação de `.venv`. Escolha a opção da etapa 1 conforme o clone existente.

**1. Baixe somente esta área (Git 2.26 ou posterior)**

No primeiro acesso, use Sparse Checkout e Partial Clone para baixar o conteúdo desta disciplina, mantendo os arquivos da raiz e o um histórico raso (`--depth 1`, apenas o commit mais recente da branch clonada). Consulte referências históricas no GitHub; o mínimo de Git indicado é funcional, não uma recomendação de segurança:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 07_deep_learning
cd 07_deep_learning
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 07_deep_learning
cd 07_deep_learning
```

Se já clonou o repositório integralmente, basta acessar `07_deep_learning`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt "jupyterlab==4.6.7"
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Confira `sys.executable` no kernel selecionado. Essa alternativa não autoriza laboratórios opcionais nem comprova compatibilidade em Windows.

</details>

**3. Instale as dependências e verifique o ambiente**

```bash
python -m pip install --only-binary=:all: -r requirements.txt "jupyterlab==4.6.7"
python -m pip check
```

**4. Selecione o ambiente e inicie o JupyterLab**

```bash
python -m jupyterlab
```

Selecione o kernel associado ao ambiente ativo e confira `sys.executable` no notebook. Inicie o JupyterLab na pasta da área para manter os caminhos relativos dos dados e saídas. Se precisar de um kernel nomeado, execute o comando opcional abaixo antes de iniciar o JupyterLab:

```bash
python -m ipykernel install --user --name ds-07 --display-name "Data Science 07"
```

Instalação adicional opcional (comando candidato; execute somente após conferir wheels compatíveis e o plano de instalação autenticado em ambiente isolado). Interrompa se a resolução exclusivamente binária falhar. Um `pip check` bem-sucedido, isoladamente, não comprova compatibilidade de runtime.

```bash
python -m pip install --only-binary=:all: "tensorflow-cpu==2.22.0" "keras==3.16.0"
python -m pip check
```

<details>
<summary><strong>Ambiente unificado e laboratórios neurais opcionais</strong></summary>

**Ambiente validado:** `kb-env`, Python 3.14.4, Linux x86_64, TensorFlow CPU 2.22.0, Keras 3.16.0, Protobuf 7.37.0 e wrapt 2.5.2. Os laboratórios e o núcleo usam o mesmo kernel. Os outputs históricos foram produzidos com dependências pré-estáveis. Em 13 de dezembro de 2026, a regressão direcionada de 20 células em 17 notebooks passou em ambiente isolado com as versões estáveis; a atualização oficial posterior passou nos controles de dependências e testes direcionados de runtime compartilhado. Não se afirma nova execução integral da A07, instalação limpa ou validação em outras plataformas. `requirements.txt` fixa dependências diretas; não é um lock integral das transitivas. Em ambiente existente, verifique conflitos antes de instalar; não atualize ou rebaixe pacotes indiscriminadamente.

Escolha núcleo, execução neural ou execução neural com exportação isolada antes de iniciar um novo servidor. Encerre o servidor anterior e, em um terminal dedicado na pasta da disciplina, limpe as autorizações antigas. Os comandos abaixo são para Bash/Linux.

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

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

*Validação registrada: 12/12/2026. Contadores e outputs salvos reconciliados com as fontes e com replay local; não constituem prova independente da invocação manual do kernel.*

Verificação posterior do runtime estável (13/12/2026): regressão direcionada de 20 células em 17 notebooks e verificações do runtime compartilhado, conforme a instalação. Não foi uma nova execução integral nem teste de instalação limpa.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

Foram preservadas as fontes e os IDs das 74 células na etapa manual. Os três problemas de convergência das MLPs foram resolvidos; os limites e iterações efetivas foram 1.500/179, 1.600/1.299 e 800/421. O modelo de regressão padroniza o alvo somente no treino; os três experimentos desativam o early stopping interno e preservam o teste externo. A CNN usa treino/validação/teste de 96/24/40 imagens sintéticas; o baseline linear pertence a experimento distinto. Persistência Keras e Joblib foi demonstrada apenas com modelos criados na sessão; nenhum binário histórico foi desserializado. A saída CNN contém cinco avisos de alocação de memória, sem erro de execução. Avisos internos de depreciação Keras/NumPy observados em replay anterior permanecem como ressalva da combinação de versões. Localizações de páginas históricas dos capítulos 06–20 não foram confirmadas. A instalação limpa, a generalização externa e a transferência real com pesos pré-treinados não foram avaliadas. Os PDFs não foram remediados nesta etapa.

O experimento CNN registrado utiliza 160 imagens sintéticas 12×12 em escala de cinza, com barras horizontais ou verticais e ruído, não MNIST, Fashion-MNIST ou CIFAR. O CSV contém apenas histórico de treino e validação; a acurácia no teste separado de 40 imagens consta no stdout do notebook. Não há comprovação de generalização em imagens reais nem comparação direta com o experimento linear distinto.

O notebook 19 avalia previsões de um passo à frente com valores anteriores observados, em 46 alvos cronológicos de teste. O CSV publicado resulta em MAE aproximado de 0,18873 (Ridge) e 0,18949 (baseline último valor); os resultados quase iguais não demonstram melhoria relevante nem previsão recursiva de longo horizonte.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente com `python -m pip check`. Use o kernel do ambiente ativo, escolha o modo de execução conforme a [instalação](#installation) e autorize laboratórios ou exportação isolada apenas quando necessário; reinicie e execute cada notebook, examine métricas, warnings, tabelas, gráficos e hashes. Não exija identidade binária de modelos ou históricos de treino potencialmente não determinísticos.

</details>

> [!CAUTION]
> Os resultados são didáticos; não constituem validação de desempenho em produção. Nunca desserialize arquivos `.joblib` de origem não confiável.

**Rastreabilidade histórica da serialização (notebook 12):** a saída histórica da célula de exportação registra Python 3.14.4, scikit-learn 1.9.1 e NumPy 2.5.4. A versão do Joblib não está estabelecida. O [artefato publicado](https://github.com/eduardojr-pereira/data-science-knowledge-base/blob/3f902438354cd571712bb69d91ce527e496ff5e6/07_deep_learning/outputs/12_pipeline_logistic_regression.joblib) tem 1.409 bytes e blob Git `a554cb241754c2e11eccfe1fa913cf3a7b277b6a`. A versão do scikit-learn também consta nos bytes do binário. Trata-se de registro histórico, não de ambiente reproduzido ou lock de dependências; não comprova identidade binária com uma nova execução. Nenhuma desserialização do modelo histórico foi realizada nesta revisão.

Par atualmente publicado (baseline 789c68c): o artefato Joblib de 1.418 bytes tem blob Git d10ca32c08384771407651b5a85040bc1620b58c e SHA-256 2a17e3bdddf825a54edb936a4604b0625ba9ed01dc936d35321de444cca024fe, coincidente com o manifesto JSON publicado. O manifesto registra Python 3.14.4, scikit-learn 1.10.0, NumPy 2.5.5 e Joblib 1.6.0. Trata-se de artefato distinto do histórico acima. Integridade dos bytes não comprova desserialização segura nem reprodução independente.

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
