<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Big Data e Processamento Distribuído

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Das arquiteturas de Big Data e do MapReduce ao Apache Spark, engenharia de dados, pipelines de aprendizado de máquina e processamento de fluxos de dados.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Fundamentos de Big Data e Arquiteturas](./01_fundamentos_big_data.ipynb) | [PDF](./reference_materials/01_fundamentos_big_data.pdf) |
| [02 - Hadoop, HDFS e Localidade](./02_hdfs_hadoop.ipynb) | [PDF](./reference_materials/02_hdfs_hadoop.pdf) |
| [03 - MapReduce: Map, Shuffle e Reduce](./03_mapreduce_fundamentos.ipynb) | [PDF](./reference_materials/03_mapreduce_fundamentos.pdf) |
| [04 - MapReduce Aplicado a Voos](./04_mapreduce_voos.ipynb) | [PDF](./reference_materials/04_mapreduce_voos.pdf) |
| [05 - TF-IDF e MapReduce](./05_tfidf_mapreduce.ipynb) | [PDF](./reference_materials/05_tfidf_mapreduce.pdf) |
| [06 - Arquitetura Apache Spark](./06_spark_arquitetura.ipynb) | [PDF](./reference_materials/06_spark_arquitetura.pdf) |
| [07 - Spark RDD](./07_spark_rdd.ipynb) | [PDF](./reference_materials/07_spark_rdd.pdf) |
| [08 - DataFrames e Esquemas Explícitos](./08_dataframes_esquemas.ipynb) | [PDF](./reference_materials/08_dataframes_esquemas.pdf) |
| [09 - Spark SQL e Joins](./09_spark_sql_joins.ipynb) | [PDF](./reference_materials/09_spark_sql_joins.pdf) |
| [10 - Particionamento, Shuffle e Assimetria de Carga](./10_particionamento_shuffle.ipynb) | [PDF](./reference_materials/10_particionamento_shuffle.pdf) |
| [11 - ETL e Qualidade dos Dados](./11_etl_qualidade.ipynb) | [PDF](./reference_materials/11_etl_qualidade.pdf) |
| [12 - Features e Pipelines de Aprendizado de Máquina](./12_ml_features_pipelines.ipynb) | [PDF](./reference_materials/12_ml_features_pipelines.pdf) |
| [13 - Classificação e Avaliação](./13_ml_classificacao.ipynb) | [PDF](./reference_materials/13_ml_classificacao.pdf) |
| [14 - Dados de Crédito e Governança](./14_dados_credito_governanca.ipynb) | [PDF](./reference_materials/14_dados_credito_governanca.pdf) |
| [15 - Conceitos de Structured Streaming](./15_spark_streaming_conceitos.ipynb) | [PDF](./reference_materials/15_spark_streaming_conceitos.pdf) |
| [16 - Estudo Integrador](./16_estudo_integrador.ipynb) | [PDF](./reference_materials/16_estudo_integrador.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Estude arquiteturas de Big Data, Hadoop, HDFS e MapReduce. Confira os três arquivos de entrada e seus hashes, configure o ambiente principal e consulte os guias técnicos ao longo do percurso.
> 2. Explore Apache Spark, RDDs, DataFrames e SQL; diferencie as simulações locais de MapReduce da execução efetiva das APIs do Spark.
> 3. Estude particionamento, shuffle, desequilíbrio de carga (skew), ETL e qualidade dos dados. Reproduza junções com esquemas explícitos e compare as propriedades verificadas no Spark e no pandas.
> 4. Explore pipelines de aprendizado de máquina e avaliação temporal; preserve a separação entre treino e teste nos experimentos de voos, interprete o desempenho limitado do modelo de referência e revise a governança dos dados de crédito.
> 5. Estude Structured Streaming e o exemplo integrador. Ative explicitamente os laboratórios Spark locais, confira os marcadores de sucesso dos subprocessos e diferencie resultados locais do comportamento de clusters com múltiplos nós.

<a id="dataset-provenance"></a>

#### Conjuntos de Dados e Resultados

Os três arquivos de entrada abaixo integram a versão publicada. A proveniência registrada e as condições de uso específicas das fontes permanecem aplicáveis.

| Dataset | Notebooks | Registros × colunas | Fonte e licença |
|---|---|---|---|
| [`flights.csv`](./datasets/flights.csv) | 01, 04, 08–13, 16 | 10.000 × 16 | Chester Ismay, [pnwflights14, commit 0a122d9](https://github.com/ismayc/pnwflights14/tree/0a122d90c17075aad22ecedfade7d581310e0fcc); [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/) |
| [`airports.csv`](./datasets/airports.csv) | 09 | 1.397 × 7 | OpenFlights, via Hadley Wickham, [nycflights13 0.1](https://cran.r-project.org/src/contrib/Archive/nycflights13/nycflights13_0.1.tar.gz); [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) e [DbCL 1.0](https://opendatacommons.org/licenses/dbcl/1-0/) |
| [`crx_data.data`](./datasets/crx_data.data) | 14 | 690 × 16 | Quinlan, J. R. (1987), [Credit Approval, UCI](https://doi.org/10.24432/C5FS30); [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

<details>
<summary><strong>Proveniência e integridade</strong></summary>

- **Voos:** a auditoria de 19/11/2026 confirmou os 10.000 registros, incluindo multiplicidades, nos 162.049 registros da fonte fixa. O [`DESCRIPTION` do commit](https://github.com/ismayc/pnwflights14/blob/0a122d90c17075aad22ecedfade7d581310e0fcc/DESCRIPTION) declara CC0 conforme o registro da auditoria; o método original de seleção da amostra é desconhecido. O hash da cópia apresentada em 24/11 coincide com o auditado.
- **Aeroportos:** o pacote histórico publicado em 22/07/2014 declara CC0 e identifica [OpenFlights](https://openflights.org/data.php) como fonte coletada em 27/06/2014. Comparação integral do objeto `airports.rda` com o CSV em 24/11/2026: 1.397 linhas, sete colunas, 9.779 valores, quatro diferenças de arredondamento decimal inferiores a 1e-10 e nenhuma divergência substantiva. O CSV é uma representação da base histórica; para preservar os termos da fonte, a redistribuição adota ODbL/DbCL (licenças declaradas atualmente pelo OpenFlights). Não se conhece toda a cadeia de custódia intermediária. Dados históricos, não um cadastro aeroportuário atual.
- **Crédito:** J. R. Quinlan, [Credit Approval, UCI](https://doi.org/10.24432/C5FS30), CC BY 4.0. O arquivo local renomeado foi validado quanto ao esquema, 690 registros e 16 campos; identidade binária integral upstream não demonstrada nesta remediação. O exercício tem finalidade didática e não fundamenta decisões reais. A licença da fonte exige atribuição e indicação de alterações, quando aplicável; a revisão não comprova nova autorização para redistribuir a cópia local.

O notebook de crédito examina a estrutura da cópia local de 690 registros, incluindo marcadores de valores ausentes e rótulos históricos. Não interpreta o significado dos atributos anonimizados ou codificados nem treina um modelo para decisões operacionais de crédito. Preserve as lacunas de proveniência e os termos específicos das fontes; qualquer nova redistribuição exige revisão explícita.

| Arquivo | SHA-256 da cópia local |
|---|---|
| `flights.csv` | `1c627a069e38eff38094abd6a5251820e37af77396048531f1664f5112b53f38` |
| `airports.csv` | `5eaf5da8a3a8417a0c8261599ea05813c28eb72976accfa23eec4fc4f192fe8c` |
| `crx_data.data` | `fff49bc186cbddb3ace7371d40d9fbbb3af4f126019c13ff3f562249b1454f4d` |

**Não se deve deduzir uma licença pela semelhança de nomes, esquemas, número de linhas ou possível projeto de origem.** As licenças [MIT para código](../LICENSE.md#mit-pt-br) e [CC BY-NC 4.0 para conteúdo](../LICENSE.md#cc-by-nc-4-0-pt-br) deste repositório não se estendem automaticamente a datasets de terceiros.

</details>

<details>
<summary><strong>Resultados gerados</strong></summary>

Os três resumos CSV publicados utilizam registros correspondentes à fonte `pnwflights14`, licenciada sob CC0.

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [12](./12_ml_features_pipelines.ipynb) | [`12_avaliacao_temporal.csv`](./outputs/12_avaliacao_temporal.csv) | CSV |
| [13](./13_ml_classificacao.ipynb) | [`13_metricas_classificacao_temporal.csv`](./outputs/13_metricas_classificacao_temporal.csv) | CSV |
| [16](./16_estudo_integrador.ipynb) | [`16_resumo_distancia_por_companhia.csv`](./outputs/16_resumo_distancia_por_companhia.csv) | CSV |

A regressão logística apresenta **acurácia balanceada de 0,500**, **ROC AUC de aproximadamente 0,552** e **average precision de aproximadamente 0,174** (prevalência no teste de aproximadamente 0,159). O desempenho preditivo limitado é mantido como exemplo didático, não como classificador adequado à produção. O resumo por companhia cobre todos os 10.000 voos locais. Consulte a [proveniência dos dados](#dataset-provenance) para identificar o commit da fonte.

**Avaliação temporal.** O experimento inclui voos com atraso de chegada observado, datas e atributos válidos: 9.925 de 10.000 registros (75 excluídos). O treino utiliza 7.538 registros até 30/09/2014, e o teste utiliza 2.387 a partir de 01/10/2014. O alvo é `arr_delay > 15` minutos; os únicos preditores são `carrier`, `origin` e `distance`, com pré-processamento ajustado nos dados de treino. O experimento não avalia cancelamentos nem estabelece validade externa.

**Integridade dos Resultados Revisados**

Os três CSVs publicados foram reproduzidos localmente e reconciliados na validação registrada. São resultados derivados, não arquivos de entrada. Confira o rastreamento e as regras de exclusão do Git antes de qualquer nova publicação:

| Resultado derivado publicado | Registros | SHA-256 |
|---|---:|---|
| [`12_avaliacao_temporal.csv`](./outputs/12_avaliacao_temporal.csv) | 2 | `8306dfc074fcfe91cbc7e1da68c1211a82ec573fd0b78ebc1c9b635987a02074` |
| [`13_metricas_classificacao_temporal.csv`](./outputs/13_metricas_classificacao_temporal.csv) | 2 | `8306dfc074fcfe91cbc7e1da68c1211a82ec573fd0b78ebc1c9b635987a02074` |
| [`16_resumo_distancia_por_companhia.csv`](./outputs/16_resumo_distancia_por_companhia.csv) | 11 companhias; 10.000 voos | `df5250feb324f5330970808c00cf44db579787349f91f062debbdd66884e632b` |

**Resultados da classificação.** Os notebooks 12 e 13 exportam resumos idênticos do mesmo experimento temporal, não de validações independentes. Na regra de decisão avaliada, a regressão logística e o modelo de referência baseado na classe majoritária do treino classificam todos os 2.387 registros de teste como voos sem atraso (379 atrasos observados; recall da classe positiva igual a zero). Os pequenos ganhos em ROC AUC e average precision dizem respeito à ordenação dos escores, não à melhoria da classificação nessa regra.

**Resumo por companhia.** A agregação descritiva cobre os 10.000 registros locais, distribuídos entre 11 códigos de companhia. As contagens e distâncias médias foram reconciliadas de forma independente com a entrada publicada durante a inspeção estática registrada. Essa conferência não estabelece representatividade da amostra nem desempenho de modelo.

</details>

<a id="rights"></a>

##### Condições de Uso e Revisão de Publicação

**Licenças dos dados:** `flights.csv`: CC0 1.0, fonte Chester Ismay; `crx_data.data`: Credit Approval de J. R. Quinlan (1987), UCI, CC BY 4.0, arquivo local renomeado; identidade binária upstream não demonstrada; `airports.csv`: dados © OpenFlights, via nycflights13 0.1 de Hadley Wickham, [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/) para a base e [DbCL 1.0](https://opendatacommons.org/licenses/dbcl/1-0/) para o conteúdo. Preserve atribuições e termos de compartilhamento pela mesma licença quando aplicáveis a bases derivadas; trabalhos produzidos devem trazer a atribuição exigida. Consulte as fontes e os textos integrais vinculados na seção [Proveniência](#dataset-provenance). Nenhuma licença autoral deste repositório substitui esses termos.

<details>
<summary><strong>Checklist para Autorização de Publicação</strong></summary>

Antes de aprovar o commit público de qualquer dataset local ou derivado, documentar e conferir:

- **Proveniência:** publicador original, URL exata de aquisição, data, versão e histórico de custódia.
- **Integridade:** esquema, quantidade de registros, hashes ou comparação de registros quando possível e todas as transformações locais.
- **Direitos:** licença e termos específicos, exigências de atribuição, restrições de redistribuição e uso comercial e direitos sobre dados transformados.
- **Privacidade e adequação:** campos pessoais ou de localização, especialmente endereços, e eventuais medidas de anonimização ou exclusão.
- **Reprodutibilidade:** nomes dos arquivos, colunas esperadas, pré-processamento, ambiente e testes com as entradas destinadas ao público.
- **Aprovação:** decisão explícita de publicação e atualização deste registro e do `.gitignore`, se a publicação for autorizada.

**Registro histórico de 24/11/2026:** decisão de publicação anterior preservada como histórico. A remediação de 13/12/2026 não autoriza novo commit ou redistribuição; direitos e estado Git exigem revisão de release. A presença atual no Git não comprova direitos de redistribuição nem autoriza novos commits ou releases.

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Mining of Massive Datasets (3ª ed.) | Leskovec, Rajaraman & Ullman | 2020 | [Recursos](https://ai.stanford.edu/~jure/teaching.html) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| CS246: Mining Massive Data Sets | Stanford University | — | [Curso](https://web.stanford.edu/class/cs246/) |

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/), [documentação 3.14](https://docs.python.org/3.14/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Gerenciamento de Bancos de Dados | [SQLite](https://www.sqlite.org/docs.html) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Conceitos de Computação Distribuída | [Apache Hadoop](https://hadoop.apache.org/docs/) |
| Processamento Distribuído de Dados (opcional) | [Apache Spark](https://spark.apache.org/docs/latest/), [PySpark](https://spark.apache.org/docs/latest/api/python/), [Spark 4.1.4](https://spark.apache.org/docs/4.1.4/), [PySpark 4.1.4](https://spark.apache.org/docs/4.1.4/api/python/getting_started/index.html) |

> [!NOTE]
> As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para conferir as demais ferramentas e os requisitos.

PySpark 4.1.4 e Java 17 foram utilizados em laboratórios Spark locais opcionais; os exemplos Hadoop/HDFS são conceituais, não implantação real de cluster.

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 10_big_data_distributed_processing
cd 10_big_data_distributed_processing
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 10_big_data_distributed_processing
cd 10_big_data_distributed_processing
```

**Clone completo.** Abra `10_big_data_distributed_processing` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Confira `sys.executable` no kernel selecionado. Esses comandos são uma alternativa de configuração, não uma validação de compatibilidade com o Windows nem uma autorização para executar laboratórios opcionais.

</details>

#### 3. Instale as dependências e verifique o ambiente

```bash
python -m pip install -r requirements.txt
python -m pip check
```

#### 4. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel com nome próprio, registre-o antes de iniciar o JupyterLab.

```bash
python -m ipykernel install --user --name ds-10 --display-name "Data Science 10"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

Instalação adicional opcional (somente para os laboratórios correspondentes; verifique a compatibilidade da plataforma):

```bash
python -m pip install "pyspark==4.1.4" "py4j==0.10.9.9"
python -m pip check
```

O arquivo `requirements.txt` reúne as dependências principais. As versões opcionais do Spark estão registradas nos comentários do arquivo e no comando acima. A execução do Spark exige uma instalação compatível do Java.

**Antes de executar os notebooks,** confira os três arquivos em `datasets/` e os respectivos hashes na seção [Proveniência](#dataset-provenance). A versão publicada contém os três arquivos de entrada auditados. Verifique os hashes e preserve os requisitos de revisão aplicáveis a novas publicações.

<details>
<summary><strong>Laboratórios Spark reais opcionais</strong></summary>

**Ambiente registrado dos laboratórios Spark locais (Linux):** utilize o mesmo ambiente confiável selecionado no kernel. A execução registrada utilizou Python 3.14.4, Java 17, PySpark 4.1.4 e Py4J 0.10.9.9.

```bash
java -version
python -m pip check
export RUN_SPARK_LABS=1
export SPARK_LAB_PYTHON="$(python -c 'import sys; print(sys.executable)')"
export SPARK_LOCAL_IP=127.0.0.1
python -m jupyterlab
```

Selecione o kernel desse mesmo ambiente e execute apenas notebooks confiáveis. Confira o marcador `SPARK_LAB_OK_NN` na saída: a ativação explícita dos laboratórios, por si só, não comprova sucesso. Os laboratórios são executados localmente (`local[2]`). Inicie um novo servidor JupyterLab após definir as variáveis de autorização. Para retornar aos exercícios principais, encerre o servidor dedicado e inicie outro a partir de um terminal sem `RUN_SPARK_LABS`, `SPARK_LAB_PYTHON` e `SPARK_LOCAL_IP`. Alterações em outro terminal não modificam o ambiente de um servidor já em execução.

```bash
unset RUN_SPARK_LABS SPARK_LAB_PYTHON SPARK_LOCAL_IP
python -m jupyterlab
```

</details>

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução local dos notebooks | **Aprovado** | 16/16 · sem células pendentes ou erros registrados |
| Laboratórios Spark locais (execução efetiva) | **Aprovado** | 9/9 · 06–10, 12, 13, 15–16 |
| Verificação de exportações CSV | **Aprovado** | 3/3 · 12, 13, 16 |

*Validação registrada em 13/12/2026: 16 kernels independentes acionados programaticamente, 63 células de código, 87 saídas salvas, nove laboratórios Spark e três CSVs reconciliados, sem erros registrados nas saídas. Os ajustes pontuais de formatação posteriores preservam a árvore sintática abstrata (AST) e as saídas salvas.*

#### Saídas salvas e ambiente de execução

O registro de execução de 13/12 informa 87 saídas salvas. Uma inspeção estática posterior da versão publicada encontrou 63 células de código com contadores de execução, 85 objetos de saída, nenhuma saída de erro armazenada e os nove marcadores de sucesso do Spark.

**Reconciliação pendente:** a diferença de duas saídas deve ser conferida com os registros originais e a convenção de contagem. A inspeção estática não constitui nova execução, e a atualização posterior para `lbfgs` permanece uma verificação direcionada.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

**Ambiente registrado.** Python 3.14.4, JupyterLab 4.6.7, ipykernel 7.4.0, Java 17.0.21.1, PySpark 4.1.4 e Py4J 0.10.9.9. Não foram demonstradas instalação do zero nem invocação manual do kernel. Os avisos históricos de JVM/Hadoop/BLAS e de transporte TCP não criptografado do kernel foram preservados.

**Atualização pontual do solver.** Uma verificação posterior de compatibilidade substituiu o solver descontinuado `liblinear` por `lbfgs`, preservando a divisão temporal e os atributos. As 2.387 classificações de teste permaneceram iguais; as probabilidades e métricas de ordenação diferiram ligeiramente. Os dois CSVs de classificação e as prévias dos notebooks foram atualizados com os resultados do cálculo direcionado. As células de exportação e os notebooks completos não foram reexecutados.

**Escopo e limitações.** Os registros não demonstram escalabilidade de clusters, tolerância a falhas em múltiplos nós, recuperação persistente em streaming ou generalização preditiva. Exercícios e extensões foram revisados editorialmente, não executados individualmente.

**Experimentos locais com Spark.** Os controles demonstram o comportamento das APIs e verificam propriedades específicas. O notebook 08 confere o exemplo de esquema com as 10.000 linhas e um conjunto de teste ilustrativo. O notebook 09 compara junções nas primeiras 300 linhas dos voos e em outro exemplo de teste. Os exemplos Spark ML dos notebooks 12 e 13 utilizam dados sintéticos separados, não o classificador temporal de voos. A execução `local[2]` não demonstra escalabilidade ou tolerância a falhas em múltiplos nós.

**Structured Streaming.** O exemplo opcional lê quatro eventos JSON sintéticos e verifica três agregações por janela/evento, com o gatilho `availableNow`, modo `complete`, destino em memória e checkpoint temporário. Não valida chegadas atrasadas entre lotes, recuperação persistente ou garantias de processamento exatamente uma vez de ponta a ponta.

Em um ambiente novo, selecione o kernel apropriado e utilize **Restart Kernel → Run All Cells**. Os laboratórios Spark opcionais emitem o marcador `SPARK_LAB_OK_NN` apenas após a conclusão bem-sucedida do subprocesso.

#### Integridade dos Dados e Proteção no Git

O estado do [`.gitignore` da raiz](../.gitignore) e do rastreamento Git deve ser conferido antes de publicação. Os três datasets necessários estão rastreados na cópia publicada. Confira os hashes na raiz da área:

```bash
sha256sum datasets/flights.csv datasets/airports.csv datasets/crx_data.data
```

Como alternativa multiplataforma, execute no ambiente Python ativo:

```bash
python -c "import hashlib, sys; from pathlib import Path; print('\n'.join(f'{hashlib.sha256(Path(path).read_bytes()).hexdigest()} {path}' for path in sys.argv[1:]))" datasets/flights.csv datasets/airports.csv datasets/crx_data.data
```

Compare com a tabela de proveniência; não use `git add -f` para contornar outras proteções.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente ativo com `python -m pip check`. Reproduza em uma cópia isolada da disciplina, preservando caminhos relativos e nomes dos arquivos. Selecione o kernel apropriado e reinicie-o antes de executar todas as células; siga as instruções de instalação dos laboratórios opcionais. As células de exportação podem substituir CSVs individuais; confira os novos resultados em relação aos hashes e métricas registrados antes de considerar qualquer publicação. A substituição individual não constitui transação dos três arquivos. Documente diferenças.

</details>

> [!CAUTION]
> A execução local do Spark não certifica tolerância a falhas multinó, streaming em produção ou generalização preditiva. O conjunto de crédito é didático e não deve ser utilizado para decisões reais de crédito.
