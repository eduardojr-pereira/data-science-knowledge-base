<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Big Data e Processamento Distribuído

*Um percurso prático por MapReduce, engenharia de dados, Spark, streaming e aprendizado de máquina reproduzível.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Estude conceitos de dados distribuídos, Hadoop/HDFS e simulações de MapReduce e avance para arquitetura Spark, RDDs, DataFrames, SQL, particionamento, ETL, pipelines de aprendizado de máquina e conceitos de streaming. Os notebooks principais executam localmente; laboratórios Spark opcionais utilizam APIs reais em uma única máquina. Os exemplos de voos e crédito enfatizam qualidade de dados, avaliação temporal e governança, não desempenho em escala de produção.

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
> **Percurso de Aprendizagem Recomendado**
>
> 1. Confira os três arquivos de entrada e seus hashes; configure o ambiente principal e consulte os guias.
> 2. Compare simulações locais de MapReduce, RDDs e DataFrames; explique particionamento, shuffle e skew.
> 3. Reproduza ETL e joins com esquemas explícitos e compare invariantes de Spark e pandas.
> 4. Preserve a separação temporal de treino e teste nos experimentos de voos; interprete o baseline fraco e os limites de governança de crédito.
> 5. Ative deliberadamente o ambiente Spark opcional; confira os marcadores reais do subprocesso e diferencie resultados locais de comportamento de cluster multinó.

<a id="dataset-provenance"></a>

#### Conjuntos de Dados

Os três arquivos de entrada abaixo estão rastreados na cópia publicada. A proveniência registrada e as condições de licença específicas das fontes permanecem aplicáveis.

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

O notebook de crédito perfila o contrato estrutural da cópia local de 690 registros, incluindo marcadores de ausência e rótulos históricos; não infere o significado semântico de atributos codificados nem treina um modelo operacional de decisão de crédito. Preserve lacunas de proveniência e termos específicos das fontes, exigindo revisão explícita para nova redistribuição.

| Arquivo | SHA-256 da cópia local |
|---|---|
| `flights.csv` | `1c627a069e38eff38094abd6a5251820e37af77396048531f1664f5112b53f38` |
| `airports.csv` | `5eaf5da8a3a8417a0c8261599ea05813c28eb72976accfa23eec4fc4f192fe8c` |
| `crx_data.data` | `fff49bc186cbddb3ace7371d40d9fbbb3af4f126019c13ff3f562249b1454f4d` |

**Não se deve deduzir uma licença pela semelhança de nomes, esquemas, número de linhas ou possível projeto de origem.** As licenças [MIT para código](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#mit) e [CC BY-NC 4.0 para conteúdo](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0) deste repositório não se estendem automaticamente a datasets de terceiros.

</details>

<details>
<summary><strong>Resultados Gerados</strong></summary>

Três resumos CSV publicados utilizam registros de entrada correspondentes à fonte `pnwflights14`, licenciada sob CC0.

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [12](./12_ml_features_pipelines.ipynb) | [`12_avaliacao_temporal.csv`](./outputs/12_avaliacao_temporal.csv) | CSV |
| [13](./13_ml_classificacao.ipynb) | [`13_metricas_classificacao_temporal.csv`](./outputs/13_metricas_classificacao_temporal.csv) | CSV |
| [16](./16_estudo_integrador.ipynb) | [`16_resumo_distancia_por_companhia.csv`](./outputs/16_resumo_distancia_por_companhia.csv) | CSV |

A regressão logística apresenta **balanced accuracy de 0,500**, **ROC AUC de aproximadamente 0,552** e **average precision de aproximadamente 0,174** (prevalência no teste de aproximadamente 0,159). É um desempenho preditivo fraco, mantido como exemplo didático transparente, **não** como classificador adequado à produção. O resumo por companhia cobre os 10.000 voos locais. Consulte a [proveniência dos dados](#dataset-provenance) para o commit público fixo.

O experimento temporal é condicionado a voos com atraso de chegada observado, datas e atributos válidos: 9.925 de 10.000 registros (75 excluídos). O treino utiliza 7.538 registros até 30/09/2014; o teste utiliza 2.387 a partir de 01/10/2014. O alvo é arr_delay > 15 minutos; somente carrier, origin e distance são preditores, com pré-processamento ajustado no treino. Isso não avalia cancelamentos nem estabelece validade externa.

**Integridade dos Outputs Revisados**

Os três CSVs publicados foram reproduzidos localmente e reconciliados na validação registrada; não são entradas. Confira o rastreamento e as regras do Git antes de qualquer novo release:

| Output derivado publicado | Registros | SHA-256 |
|---|---:|---|
| [`12_avaliacao_temporal.csv`](./outputs/12_avaliacao_temporal.csv) | 2 | `8306dfc074fcfe91cbc7e1da68c1211a82ec573fd0b78ebc1c9b635987a02074` |
| [`13_metricas_classificacao_temporal.csv`](./outputs/13_metricas_classificacao_temporal.csv) | 2 | `8306dfc074fcfe91cbc7e1da68c1211a82ec573fd0b78ebc1c9b635987a02074` |
| [`16_resumo_distancia_por_companhia.csv`](./outputs/16_resumo_distancia_por_companhia.csv) | 11 companhias; 10.000 voos | `df5250feb324f5330970808c00cf44db579787349f91f062debbdd66884e632b` |

Os notebooks 12 e 13 exportam resumos idênticos do mesmo experimento temporal, não validações independentes. A regressão logística e o baseline majoritário do treino classificam os 2.387 registros de teste como sem atraso na regra avaliada (379 atrasos observados; recall positivo zero). Os pequenos ganhos de ROC AUC e average precision referem-se à ordenação dos escores, não à melhoria da classificação nessa regra.

O resumo por companhia é uma agregação descritiva dos 10.000 registros locais entre 11 códigos de companhia. Contagens e distâncias médias foram reconciliadas de forma independente com a entrada publicada na inspeção estática registrada; isso não estabelece representatividade amostral nem desempenho de modelo.

</details>

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

```text
10_big_data_distributed_processing/
├── 01_fundamentos_big_data.ipynb
├── 02_hdfs_hadoop.ipynb
├── 03_mapreduce_fundamentos.ipynb
├── 04_mapreduce_voos.ipynb
├── 05_tfidf_mapreduce.ipynb
├── 06_spark_arquitetura.ipynb
├── 07_spark_rdd.ipynb
├── 08_dataframes_esquemas.ipynb
├── 09_spark_sql_joins.ipynb
├── 10_particionamento_shuffle.ipynb
├── 11_etl_qualidade.ipynb
├── 12_ml_features_pipelines.ipynb
├── 13_ml_classificacao.ipynb
├── 14_dados_credito_governanca.ipynb
├── 15_spark_streaming_conceitos.ipynb
├── 16_estudo_integrador.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   ├── airports.csv
│   ├── crx_data.data
│   └── flights.csv
├── outputs/
│   ├── 12_avaliacao_temporal.csv
│   ├── 13_metricas_classificacao_temporal.csv
│   └── 16_resumo_distancia_por_companhia.csv
└── reference_materials/
    ├── 01_fundamentos_big_data.pdf
    ├── 02_hdfs_hadoop.pdf
    ├── 03_mapreduce_fundamentos.pdf
    ├── 04_mapreduce_voos.pdf
    ├── 05_tfidf_mapreduce.pdf
    ├── 06_spark_arquitetura.pdf
    ├── 07_spark_rdd.pdf
    ├── 08_dataframes_esquemas.pdf
    ├── 09_spark_sql_joins.pdf
    ├── 10_particionamento_shuffle.pdf
    ├── 11_etl_qualidade.pdf
    ├── 12_ml_features_pipelines.pdf
    ├── 13_ml_classificacao.pdf
    ├── 14_dados_credito_governanca.pdf
    ├── 15_spark_streaming_conceitos.pdf
    └── 16_estudo_integrador.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Mining of Massive Datasets (3ª ed.) | Leskovec, Rajaraman & Ullman | 2020 | [Recursos](https://ai.stanford.edu/~jure/teaching.html) |

#### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| CS246: Mining Massive Data Sets | Stanford University | — | [Curso](https://web.stanford.edu/class/cs246/) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

### Tecnologias

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programação e desenvolvimento de notebooks

> [`NumPy`](https://numpy.org/doc/stable/) · [`pandas`](https://pandas.pydata.org/docs/) · [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`scikit-learn`](https://scikit-learn.org/stable/) · [`SQLite`](https://www.sqlite.org/docs.html)
>
> Processamento de dados e modelagem

> [`Apache Hadoop`](https://hadoop.apache.org/docs/)
>
> Conceitos de computação distribuída

> [`Apache Spark`](https://spark.apache.org/docs/latest/) · [`PySpark`](https://spark.apache.org/docs/latest/api/python/) · [Spark 4.1.4](https://spark.apache.org/docs/4.1.4/) · [PySpark 4.1.4](https://spark.apache.org/docs/4.1.4/api/python/getting_started/index.html)
>
> Laboratórios Spark locais opcionais

> [!NOTE]
> As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Ferramentas adicionais e requisitos de instalação são descritos em [Instalação e Configuração](#installation).

PySpark 4.1.4 e Java 17 foram utilizados em laboratórios Spark locais opcionais; os exemplos Hadoop/HDFS são conceituais, não implantação real de cluster.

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
git sparse-checkout set 10_big_data_distributed_processing
cd 10_big_data_distributed_processing
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 10_big_data_distributed_processing
cd 10_big_data_distributed_processing
```

Se já clonou o repositório integralmente, basta acessar `10_big_data_distributed_processing`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Confira `sys.executable` no kernel selecionado. Essa alternativa não autoriza laboratórios opcionais nem comprova compatibilidade em Windows.

</details>

**3. Instale as dependências e verifique o ambiente**

```bash
python -m pip install -r requirements.txt
python -m pip check
```

**4. Selecione o ambiente e inicie o JupyterLab**

```bash
python -m jupyterlab
```

Selecione o kernel associado ao ambiente ativo e confira `sys.executable` no notebook. Inicie o JupyterLab na pasta da área para manter os caminhos relativos dos dados e saídas. Se precisar de um kernel nomeado, execute o comando opcional abaixo antes de iniciar o JupyterLab:

```bash
python -m ipykernel install --user --name ds-10 --display-name "Data Science 10"
```

Instalação adicional opcional (somente para os laboratórios correspondentes; verifique a compatibilidade da plataforma):

```bash
python -m pip install "pyspark==4.1.4" "py4j==0.10.9.9"
python -m pip check
```

O requirements.txt único instala o núcleo; as versões Spark opcionais estão registradas como comentários e no comando acima. A execução Spark exige Java compatível.

**Antes de executar os notebooks**, confira os três arquivos em `datasets/` e os hashes da seção [Proveniência](#dataset-provenance). A cópia publicada contém os três arquivos de entrada auditados; confira os hashes e preserve os requisitos aplicáveis de revisão de release.

<details>
<summary><strong>Laboratórios Spark reais opcionais</strong></summary>

**Laboratórios Spark reais opcionais (Linux):** use o mesmo ambiente confiável selecionado no kernel (Python 3.14.4, Java 17, PySpark 4.1.4 e Py4J 0.10.9.9 na execução registrada).

```bash
java -version
python -m pip check
export RUN_SPARK_LABS=1
export SPARK_LAB_PYTHON="$(python -c 'import sys; print(sys.executable)')"
export SPARK_LOCAL_IP=127.0.0.1
python -m jupyterlab
```

Selecione o kernel desse mesmo ambiente. Execute somente notebooks confiáveis. Confira `SPARK_LAB_OK_NN` no output; o opt-in isoladamente não comprova sucesso. Os laboratórios são locais (`local[2]`). Inicie um novo servidor JupyterLab após definir as variáveis de autorização. Para retornar ao núcleo, encerre o servidor dedicado e inicie outro a partir de um terminal sem `RUN_SPARK_LABS`, `SPARK_LAB_PYTHON` e `SPARK_LOCAL_IP`. Alterações em outro terminal não modificam o ambiente de um servidor existente.

```bash
unset RUN_SPARK_LABS SPARK_LAB_PYTHON SPARK_LOCAL_IP
python -m jupyterlab
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução local dos notebooks | **Aprovado** | 16/16 · sem células pendentes ou erros registrados |
| Laboratórios Spark locais reais | **Aprovado** | 9/9 · 06–10, 12, 13, 15–16 |
| Verificação de exportações CSV | **Aprovado** | 3/3 · 12, 13, 16 |

*Validação local registrada: 13/12/2026. 16 kernels programáticos independentes, 63 células de código, 87 outputs, nove laboratórios Spark e três CSVs reconciliados; zero erros salvos. A formatação focal posterior preserva AST e outputs.*

O registro de execução de 13/12 informa 87 outputs salvos. Inspeção estática posterior da cópia publicada encontrou 63 células de código com contadores, 85 objetos de output, nenhum output de erro armazenado e os nove marcadores Spark salvos. Reconciliar a diferença de contagem com os recibos originais e a convenção de contagem. Esta inspeção não constitui nova execução; a atualização posterior para lbfgs permanece uma verificação dirigida.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

Ambiente registrado: Python 3.14.4, JupyterLab 4.6.7, ipykernel 7.4.0, Java 17.0.21.1, PySpark 4.1.4 e Py4J 0.10.9.9. Não foi demonstrada instalação limpa nem invocação manual do kernel. Avisos históricos JVM/Hadoop/BLAS e de transporte TCP sem criptografia foram preservados. Uma verificação dirigida posterior de compatibilidade substituiu o solver liblinear descontinuado por lbfgs, mantendo a divisão temporal e os atributos. As 2.387 classificações de teste permaneceram iguais; as probabilidades e métricas de ordenação diferiram ligeiramente. Os dois CSVs de classificação e as prévias dos notebooks foram atualizados a partir do cálculo dirigido; as células de exportação e os notebooks integrais não foram reexecutados. Não se infere escalabilidade, recuperação persistente em streaming, tolerância a falhas multinó ou generalização. Exercícios e extensões foram revisados editorialmente, não executados individualmente.

Os controles Spark locais são demonstrações delimitadas de APIs e invariantes. O notebook 08 confere o exemplo integral de esquema de 10.000 linhas e uma fixture; o 09 compara joins nas primeiras 300 linhas de voos e uma fixture. Os exemplos Spark ML dos notebooks 12 e 13 usam dados sintéticos separados, não o classificador temporal de voos. `local[2]` não estabelece escalabilidade nem tolerância a falhas multinó.

O exemplo opcional de Structured Streaming lê quatro eventos JSON sintéticos, confere três agregações por janela/evento, usa o trigger availableNow, modo complete, destino em memória e checkpoint temporário. Não valida chegadas atrasadas entre lotes, recuperação persistente nem garantias de exatamente uma vez ponta a ponta.

Em ambiente novo, selecione o kernel correto e execute **Restart Kernel → Run All Cells**. Os laboratórios Spark opcionais só apresentam o marcador `SPARK_LAB_OK_NN` após sucesso efetivo do subprocesso.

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
