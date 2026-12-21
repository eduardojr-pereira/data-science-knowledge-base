<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Bancos de Dados Relacionais e NoSQL

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Modelagem relacional, consultas e transações SQL, bancos documentais e modelos de dados distribuídos com MongoDB e Cassandra.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Fundamentos de Bancos de Dados](./01_fundamentos_bancos_dados.ipynb) | [PDF](./reference_materials/01_fundamentos_bancos_dados.pdf) |
| [02 - Modelagem Relacional e Normalização](./02_modelagem_relacional_normalizacao.ipynb) | [PDF](./reference_materials/02_modelagem_relacional_normalizacao.pdf) |
| [03 - SQL: Fundamentos e Consultas](./03_sql_fundamentos_consultas.ipynb) | [PDF](./reference_materials/03_sql_fundamentos_consultas.pdf) |
| [04 - SQL Avançado e Otimização](./04_sql_avancado_otimizacao.ipynb) | [PDF](./reference_materials/04_sql_avancado_otimizacao.pdf) |
| [05 - Transações e PostgreSQL](./05_transacoes_postgresql.ipynb) | [PDF](./reference_materials/05_transacoes_postgresql.pdf) |
| [06 - NoSQL e Sistemas Distribuídos](./06_nosql_sistemas_distribuidos.ipynb) | [PDF](./reference_materials/06_nosql_sistemas_distribuidos.pdf) |
| [07 - MongoDB: Fundamentos e CRUD](./07_mongodb_fundamentos_crud.ipynb) | [PDF](./reference_materials/07_mongodb_fundamentos_crud.pdf) |
| [08 - MongoDB: Agregações e Índices](./08_mongodb_agregacoes_indices.ipynb) | [PDF](./reference_materials/08_mongodb_agregacoes_indices.pdf) |
| [09 - MongoDB: Replicação e Sharding](./09_mongodb_replicacao_sharding.ipynb) | [PDF](./reference_materials/09_mongodb_replicacao_sharding.pdf) |
| [10 - Cassandra: Modelagem de Dados e CQL](./10_cassandra_modelagem_cql.ipynb) | [PDF](./reference_materials/10_cassandra_modelagem_cql.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Configure o ambiente principal e estude modelagem relacional e normalização. Mantenha os laboratórios externos desativados.
> 2. Execute consultas SQL locais, explore a otimização e confira os resultados.
> 3. Estude transações e rollback, comparando decisões de modelagem relacional e NoSQL.
> 4. Pratique consultas documentais, operações CRUD, agregações e índices.
> 5. Compare os conceitos de replicação e sharding, chaves de partição e modelagem de dados no Cassandra com CQL. Consulte os guias técnicos durante o estudo. Os laboratórios opcionais continuam sujeitos às condições da seção Instalação e Configuração.

#### Conjuntos de Dados e Resultados

Os exercícios locais utilizam dois arquivos de entrada ilustrativos.

| Conjunto de dados | Registros | Finalidade |
| --- | :---: | --- |
| [Leituras de sensores](./datasets/leituras_sensores.csv) | 72 | Tabelas relacionais e consultas SQL |
| [Usuários sintéticos](./datasets/usuarios_sinteticos.json) | 6 | Exercícios de modelagem documental |

<details>
<summary><strong>Resultados gerados</strong></summary>

Os dez arquivos CSV contêm resultados dos exercícios locais, não evidências dos laboratórios com serviços externos. Consulte a [pasta de resultados](./outputs/).

O CSV de rollback registra as verificações do SQLite: 72 registros antes e depois, estado integral preservado e transferência inválida rejeitada. Os exemplos de sharding e Cassandra ilustram escolhas de chaves e partições lógicas, não medições de uma implantação distribuída.

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [01](./01_fundamentos_bancos_dados.ipynb) | [`01_comparacao_modelos.csv`](./outputs/01_comparacao_modelos.csv) | CSV |
| [02](./02_modelagem_relacional_normalizacao.ipynb) | [`02_sensores_comodos.csv`](./outputs/02_sensores_comodos.csv) | CSV |
| [03](./03_sql_fundamentos_consultas.ipynb) | [`03_temperatura_media_por_sensor.csv`](./outputs/03_temperatura_media_por_sensor.csv) | CSV |
| [04](./04_sql_avancado_otimizacao.ipynb) | [`04_ultima_leitura_por_sensor.csv`](./outputs/04_ultima_leitura_por_sensor.csv) | CSV |
| [05](./05_transacoes_postgresql.ipynb) | [`05_validacao_rollback.csv`](./outputs/05_validacao_rollback.csv) | CSV |
| [06](./06_nosql_sistemas_distribuidos.ipynb) | [`06_comparacao_familias_nosql.csv`](./outputs/06_comparacao_familias_nosql.csv) | CSV |
| [07](./07_mongodb_fundamentos_crud.ipynb) | [`07_usuarios_sinteticos_resumo.csv`](./outputs/07_usuarios_sinteticos_resumo.csv) | CSV |
| [08](./08_mongodb_agregacoes_indices.ipynb) | [`08_interesses_contagem_local.csv`](./outputs/08_interesses_contagem_local.csv) | CSV |
| [09](./09_mongodb_replicacao_sharding.ipynb) | [`09_avaliacao_chaves_sharding.csv`](./outputs/09_avaliacao_chaves_sharding.csv) | CSV |
| [10](./10_cassandra_modelagem_cql.ipynb) | [`10_particoes_logicas_exemplo.csv`](./outputs/10_particoes_logicas_exemplo.csv) | CSV |

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Database Design (2ª ed.) | Adrienne Watt & Nelson Eng | 2014 | [Online](https://opentextbc.ca/dbdesign01/) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| PostgreSQL for Beginners | Luzanov, Rogov & Levshin | 2018 | [Online](https://postgrespro.com/media/2018/02/26/introbook_en_v4.pdf) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/), [documentação 3.14](https://docs.python.org/3.14/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Visualização de Dados | [Matplotlib](https://matplotlib.org/stable/) |
| Banco de Dados Local | [SQLite](https://www.sqlite.org/docs.html) |
| Banco de Dados Relacional (laboratório opcional) | [PostgreSQL](https://www.postgresql.org/docs/) |
| Banco de Dados Documental (laboratório opcional) | [MongoDB](https://www.mongodb.com/docs/) |
| Banco de Dados de Colunas Largas (laboratório opcional) | [Apache Cassandra](https://cassandra.apache.org/doc/latest/) |
| Infraestrutura de Laboratórios (opcional) | [Docker Compose](https://docs.docker.com/compose/) |

As dependências dos exercícios principais, incluindo o suporte declarado de visualização com Matplotlib, estão listadas no arquivo [`requirements.txt`](./requirements.txt). Os drivers opcionais estão documentados como comentários e são instalados separadamente para o laboratório escolhido, somente quando autorizado. Consulte [Instalação e Configuração](#installation) para conhecer as restrições dos serviços externos.

#### Referências Complementares

- [Documentação de sqlite3 no Python](https://docs.python.org/3/library/sqlite3.html) · [Referência Python 3.14](https://docs.python.org/3.14/library/sqlite3.html)

---

<a id="installation"></a>

### Instalação e Configuração

> [!CAUTION]
> Os laboratórios com bancos de dados reais ficam desativados por padrão. Use apenas um projeto descartável dedicado. As instruções de ambiente virtual para Windows aplicam-se ao núcleo, não ao procedimento dos laboratórios reais.

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 04_relational_nosql_databases
cd 04_relational_nosql_databases
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 04_relational_nosql_databases
cd 04_relational_nosql_databases
```

**Clone completo.** Abra `04_relational_nosql_databases` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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

A versão mínima do JupyterLab segue a referência de segurança registrada, sem garantir segurança ou instalação bem-sucedida em todas as plataformas.

#### 4. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel com nome próprio, registre-o antes de iniciar o JupyterLab.

```bash
python -m ipykernel install --user --name ds-04 --display-name "Data Science 04"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

> [!CAUTION]
> Nunca use bancos compartilhados ou de produção. Os laboratórios a seguir exigem isolamento verificado e confirmação explícita.

<details>
<summary><strong>Laboratórios opcionais com bancos reais</strong></summary>

Por padrão, os notebooks executam exemplos locais sem serviços externos. Os laboratórios opcionais exigem Docker Engine local acessível em `/var/run/docker.sock`, Docker Compose e permissão para inspecionar esse daemon. Não contorne a guarda de isolamento em plataformas incompatíveis. MongoDB e Cassandra neste Compose não configuram autenticação; o vínculo a loopback não protege contra outros processos locais. Utilize somente ambiente descartável confiável.

> [!CAUTION]
> O Compose agora fixa PostgreSQL 16.16, MongoDB 7.0.50 e Cassandra 5.0.9 por digests imutáveis dos índices multiplataforma. Em 14/12/2026, os três passaram nos testes locais Linux/AMD64 de identidade da imagem, saúde, conectividade TCP, CRUD com dados fictícios e limpeza, com verificações de isolamento por transporte administrativo do Docker. Nenhum ramo real dos notebooks foi executado nesta rodada. A guarda Python nativa sem privilégios permaneceu bloqueada pelas permissões do socket Docker; as camadas das imagens não passaram por análise de vulnerabilidades. Mantenha os laboratórios reais desativados até resolver essas condições de segurança e acesso e a guarda nativa conseguir verificar o isolamento. Não execute o JupyterLab como root nem contorne a guarda. Os comandos abaixo documentam o procedimento, não uma autorização para executá-lo.

**Drivers opcionais**

Somente após resolver as condições de segurança e acesso nativo descritas acima e verificar a compatibilidade da plataforma, instale apenas o driver do laboratório selecionado.

```bash
python -m pip install "psycopg[binary]>=3.2,<4"  # PostgreSQL
```

```bash
python -m pip install "pymongo>=4.6,<5"  # MongoDB
```

```bash
python -m pip install "cassandra-driver>=3.29,<4"  # Cassandra
```

Após instalar o driver, confira o ambiente:

```bash
python -m pip check
```

Somente após resolver as condições restantes de segurança e acesso nativo, em **ambiente isolado de estudos e previamente verificado** (nunca bases compartilhadas ou de produção), utilize o driver selecionado já instalado e inicie **um serviço de cada vez**, a partir de `04_relational_nosql_databases/`:

```bash
# PostgreSQL: configure POSTGRES_USER, POSTGRES_DB e POSTGRES_PASSWORD antes de iniciar.
export EP04_LAB_PROJECT="ep04-lab-$(python -c 'import secrets; print(secrets.token_hex(4))')"
docker --host unix:///var/run/docker.sock compose -p "$EP04_LAB_PROJECT" -f infra/compose.yaml --profile postgres up -d
# Substitua postgres por mongo ou cassandra para o laboratório correspondente.
```

Para PostgreSQL, exporte `POSTGRES_USER`, `POSTGRES_DB` e uma `POSTGRES_PASSWORD` forte definida pelo usuário no shell que inicia Compose e JupyterLab. O arquivo `.env` de exemplo é um modelo, não uma configuração do kernel. Não versione credenciais. Use um sufixo hexadecimal novo e exclusivo para cada projeto descartável; não reutilize volumes existentes. Confira se a porta selecionada está livre e se a rede e os volumes são dedicados. Aguarde o serviço selecionado ficar saudável e confirme o isolamento antes de iniciar um novo processo JupyterLab com a autorização explícita abaixo, mantendo `EP04_LAB_PROJECT` exportada no mesmo shell. A guarda verifica metadados Docker locais, imagem, saúde, rede, porta e volumes; não comprova a proveniência de cada dado. Se falhar, não conecte.

```bash
RUN_LIVE_DB=1 EP04_LAB_CONFIRM=SIM python -m jupyterlab
```

Para desligar o serviço selecionado sem apagar seu volume de dados, execute:

```bash
docker --host unix:///var/run/docker.sock compose -p "$EP04_LAB_PROJECT" -f infra/compose.yaml --profile postgres down
# Altere o perfil para mongo ou cassandra conforme necessário; não use -v.
```

Os volumes e objetos persistentes criados com sucesso permanecem após o desligamento; não reutilize o projeto para outro laboratório.

Os scripts independentes são exemplos de referência, não as transações protegidas dos notebooks. `sql/03_postgres.sql` confirma uma transferência com COMMIT em tabela persistente e não é idempotente; não o reexecute para restaurar saldos. `sql/04_cassandra.cql` cria keyspace nomeado e tabelas persistentes. Execute-os apenas após resolver as condições restantes de segurança e acesso à infraestrutura e concluir verificações explícitas de isolamento em banco descartável dedicado; não os execute automaticamente na validação do núcleo.

O `ping` do MongoDB não comprova eleição de replica set nem sharding; testar isolamento no PostgreSQL exige sessões concorrentes; `SimpleStrategy` com fator de replicação 1 no Cassandra é apenas um exemplo de nó único, não uma implantação de produção. Consulte as [limitações documentadas dos laboratórios](#validation).

</details>

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da Validação

Os registros de validação distinguem quatro escopos:

- **Exercícios locais:** 10 notebooks e 75 células de código executados no kernel `kb-env`, sem erros registrados e com os serviços externos desativados. Dos 10 arquivos CSV, oito foram preservados e dois foram atualizados conforme as correções de rollback e sharding.
- **Laboratórios históricos:** testes registrados de PostgreSQL, MongoDB e Cassandra, com as limitações descritas na tabela abaixo.
- **Laboratórios incrementais:** testes posteriores verificaram os mecanismos de proteção e recuperação revisados em serviços reais isolados de PostgreSQL, MongoDB e Cassandra.
- **Infraestrutura:** em 14/12/2026, os testes passaram nas três imagens fixadas. Esses testes de infraestrutura não ampliam as evidências históricas de execução dos notebooks nem comprovam que as imagens estão livres de vulnerabilidades.

Os notebooks publicados contêm registros de execução das 75 células de código, sem saídas de erro armazenadas. Esses registros, por si só, não comprovam a execução dos laboratórios opcionais.

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks principais (revisão atual) | **Aprovado** | 10/10 notebooks; 75 células de código; nenhum erro |
| Exportações CSV principais (revisão atual) | **Aprovado** | 8 preservadas; 2 alterações previstas (rollback e sharding) |
| PostgreSQL (05) (histórico) | **Aprovado** | Conexão, CHECK, SAVEPOINT, transferência e rollback; tabela temporária, sem COMMIT |
| MongoDB (07–08) (histórico) | **Aprovado** | CRUD, agregação, índice composto e inspeção do plano de consulta |
| Topologia MongoDB (09) (histórico) | **Aprovado** | Apenas inspeção; servidor standalone |
| Cassandra (10) (histórico) | **Aprovado** | Laboratório em nó único: keyspace exclusivo, duas tabelas, inserções e consultas CQL |
| PostgreSQL (incremental) | **Aprovado** | Destino isolado verificado, tabela temporária, rollback e duas execuções SQL; soma dos saldos preservada |
| MongoDB (incremental) | **Aprovado** | Healthcheck positivo/negativo, compensação após escritas reais, agregação e criação de índice; sem alegação de desempenho |
| Cassandra (incremental) | **Aprovado** | Nó único, consistência ONE, conteúdo e ordem de C1/C2, compensação após escrita real |
| Ambientes descartáveis (incremental) | **Aprovado** | Três projetos isolados limpos; IDs e estados dos containers históricos preservados |

*Validação histórica: 17/11/2026. Validação incremental: Python 3.14.4, Psycopg 3.3.10, PyMongo 4.20.3 e Cassandra Driver 3.30.1. Falhas injetadas no cliente após escritas reais não demonstram falhas físicas de rede.*

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A revisão editorial anterior corrigiu e validou dez guias técnicos.

- **PostgreSQL:** o notebook usa uma tabela temporária e desfaz as alterações por rollback. O script SQL independente é um exemplo persistente separado.
- **MongoDB:** os notebooks 07–08 criam coleções persistentes com nomes exclusivos para os laboratórios; o notebook 09 apenas inspeciona o servidor.
- **Cassandra:** o laboratório cria um keyspace persistente exclusivo.

Quando uma criação confirmada é seguida de falha, o código tenta remover apenas o objeto recém-criado. Criações ambíguas ou falhas de limpeza exigem inspeção manual. Os objetos criados com sucesso permanecem disponíveis para inspeção.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Para reexecutar o núcleo, encerre a sessão JupyterLab dedicada ao laboratório real e inicie um novo servidor com `RUN_LIVE_DB`, `EP04_LAB_CONFIRM` e `EP04_LAB_PROJECT` não definidas. Mantenha os laboratórios reais desativados. Alterações em outro terminal não modificam o ambiente do servidor existente.

```bash
unset RUN_LIVE_DB EP04_LAB_CONFIRM EP04_LAB_PROJECT
python -m jupyterlab
```

Confira o ambiente Python ativo:

```bash
python -m pip check
```

Em uma cópia de trabalho isolada, selecione o kernel correto e utilize **Restart Kernel → Run All Cells**. Inspecione tabelas, gráficos e arquivos exportados.

</details>

> [!CAUTION]
> Testes isolados realizados pelo autor não comprovam reprodução independente, desempenho em produção ou tolerância a falhas distribuída. O MongoDB era standalone (sem eleição de replica set ou sharding real); o Cassandra operou em nó único (sem replicação ou resiliência distribuída demonstrada). Nunca execute laboratórios reais em bases compartilhadas ou de produção.
