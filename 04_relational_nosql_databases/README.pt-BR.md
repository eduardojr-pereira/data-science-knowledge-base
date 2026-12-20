<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Bancos de Dados Relacionais e Não Relacionais

*Modelagem relacional, SQL, NoSQL e laboratórios opcionais com bancos reais.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Estude modelagem relacional, normalização, consultas SQL e transações antes de comparar modelos NoSQL, operações documentais no MongoDB, conceitos de replicação e sharding e modelagem Cassandra com CQL. Os exercícios principais executam localmente; laboratórios opcionais separados conectam-se a serviços isolados para demonstrar operações específicas, não comportamento distribuído em escala de produção.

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
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente principal; mantenha os laboratórios externos desativados na primeira execução.
> 2. Estude modelos relacionais e normalização, execute consultas SQL locais e confira os resultados.
> 3. Explore rollback de transações e compare escolhas de modelagem relacional e NoSQL pelos exercícios locais.
> 4. Compare consultas documentais, agregação, índices, chaves de partição e CQL nos exemplos fornecidos.
> 5. Consulte guias; execute laboratórios opcionais apenas em serviços isolados e verificados, conforme as instruções de instalação.

#### Conjuntos de Dados

Os exercícios locais utilizam dois arquivos de entrada ilustrativos.

| Conjunto de dados | Registros | Finalidade |
| --- | :---: | --- |
| [Leituras de sensores](./datasets/leituras_sensores.csv) | 72 | Tabelas relacionais e consultas SQL |
| [Usuários sintéticos](./datasets/usuarios_sinteticos.json) | 6 | Exercícios de modelagem documental |

<details>
<summary><strong>Resultados Gerados</strong></summary>

Os dez CSVs são resultados locais do núcleo; não são evidências dos laboratórios com serviços externos. Consulte a [pasta de resultados](./outputs/).

O CSV de rollback registra as verificações locais do SQLite (72 registros antes e depois, estado integral preservado e transferência inválida rejeitada). Os CSVs de sharding e Cassandra descrevem escolhas ilustrativas de chaves e partições lógicas, não medições de uma implantação distribuída.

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

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

```text
04_relational_nosql_databases/
├── 01_fundamentos_bancos_dados.ipynb
├── 02_modelagem_relacional_normalizacao.ipynb
├── 03_sql_fundamentos_consultas.ipynb
├── 04_sql_avancado_otimizacao.ipynb
├── 05_transacoes_postgresql.ipynb
├── 06_nosql_sistemas_distribuidos.ipynb
├── 07_mongodb_fundamentos_crud.ipynb
├── 08_mongodb_agregacoes_indices.ipynb
├── 09_mongodb_replicacao_sharding.ipynb
├── 10_cassandra_modelagem_cql.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   ├── leituras_sensores.csv
│   └── usuarios_sinteticos.json
├── infra/
│   ├── .env.example
│   ├── compose.yaml
│   └── lab_guard.py
├── outputs/
│   ├── 01_comparacao_modelos.csv
│   ├── 02_sensores_comodos.csv
│   ├── 03_temperatura_media_por_sensor.csv
│   ├── 04_ultima_leitura_por_sensor.csv
│   ├── 05_validacao_rollback.csv
│   ├── 06_comparacao_familias_nosql.csv
│   ├── 07_usuarios_sinteticos_resumo.csv
│   ├── 08_interesses_contagem_local.csv
│   ├── 09_avaliacao_chaves_sharding.csv
│   └── 10_particoes_logicas_exemplo.csv
├── reference_materials/
│   ├── 01_fundamentos_bancos_dados.pdf
│   ├── 02_modelagem_relacional_normalizacao.pdf
│   ├── 03_sql_fundamentos_consultas.pdf
│   ├── 04_sql_avancado_otimizacao.pdf
│   ├── 05_transacoes_postgresql.pdf
│   ├── 06_nosql_sistemas_distribuidos.pdf
│   ├── 07_mongodb_fundamentos_crud.pdf
│   ├── 08_mongodb_agregacoes_indices.pdf
│   ├── 09_mongodb_replicacao_sharding.pdf
│   └── 10_cassandra_modelagem_cql.pdf
└── sql/
    ├── 01_schema_sqlite.sql
    ├── 02_analises.sql
    ├── 03_postgres.sql
    └── 04_cassandra.cql
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Database Design (2ª ed.) | Adrienne Watt & Nelson Eng | 2014 | [Online](https://opentextbc.ca/dbdesign01/) |

#### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| PostgreSQL for Beginners | Luzanov, Rogov & Levshin | 2018 | [Online](https://postgrespro.com/media/2018/02/26/introbook_en_v4.pdf) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

### Tecnologias

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programação e desenvolvimento de notebooks

> [`SQLite`](https://www.sqlite.org/docs.html) · [`pandas`](https://pandas.pydata.org/docs/) · [`Matplotlib`](https://matplotlib.org/stable/)
>
> Bancos locais, análise tabular e suporte declarado à visualização

> [`PostgreSQL`](https://www.postgresql.org/docs/) · [`MongoDB`](https://www.mongodb.com/docs/) · [`Apache Cassandra`](https://cassandra.apache.org/doc/latest/) · [`Docker Compose`](https://docs.docker.com/compose/)
>
> Laboratórios opcionais com bancos externos

> [!NOTE]
> As dependências Python do núcleo estão declaradas em [`requirements.txt`](./requirements.txt). Os drivers opcionais estão documentados como comentários e são instalados separadamente apenas para o laboratório escolhido. Os serviços externos continuam opcionais. Consulte [Instalação e Configuração](#installation).

<details>
<summary><strong>Referências Complementares</strong></summary>

- [Documentação de sqlite3 no Python](https://docs.python.org/3/library/sqlite3.html) · [Referência Python 3.14](https://docs.python.org/3.14/library/sqlite3.html)

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="installation"></a>

### Instalação e Configuração

> Laboratórios reais opcionais: desativados por padrão; use exclusivamente projeto descartável dedicado. As instruções de ambiente virtual para Windows aplicam-se ao núcleo, não ao procedimento dos laboratórios reais.

Execute as etapas na ordem. Se já possui um ambiente Python compatível, ative-o e pule a criação de `.venv`. Escolha a opção da etapa 1 conforme o clone existente.

**1. Baixe somente esta área (Git 2.26 ou posterior)**

No primeiro acesso, use Sparse Checkout e Partial Clone para baixar o conteúdo desta disciplina, mantendo os arquivos da raiz e o um histórico raso (`--depth 1`, apenas o commit mais recente da branch clonada). Consulte referências históricas no GitHub; o mínimo de Git indicado é funcional, não uma recomendação de segurança:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 04_relational_nosql_databases
cd 04_relational_nosql_databases
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 04_relational_nosql_databases
cd 04_relational_nosql_databases
```

Se já clonou o repositório integralmente, basta acessar `04_relational_nosql_databases`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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

O piso de JupyterLab corresponde à referência de segurança registrada; não garante segurança integral nem instalação limpa em todas as plataformas.

**4. Selecione o ambiente e inicie o JupyterLab**

```bash
python -m jupyterlab
```

Selecione o kernel associado ao ambiente ativo e confira `sys.executable` no notebook. Inicie o JupyterLab na pasta da área para manter os caminhos relativos dos dados e saídas. Se precisar de um kernel nomeado, execute o comando opcional abaixo antes de iniciar o JupyterLab:

```bash
python -m ipykernel install --user --name ds-04 --display-name "Data Science 04"
```

Instalação adicional opcional: execute somente o comando do driver do laboratório selecionado após verificar a compatibilidade da plataforma e a revisão de segurança pendente dos laboratórios:

```bash
python -m pip install "psycopg[binary]>=3.2,<4"  # PostgreSQL
```

```bash
python -m pip install "pymongo>=4.6,<5"  # MongoDB
```

```bash
python -m pip install "cassandra-driver>=3.29,<4"  # Cassandra
```

Depois de instalar o driver selecionado:

```bash
python -m pip check
```

> [!CAUTION]
> Laboratórios reais opcionais: desativados por padrão; use exclusivamente projeto descartável dedicado.

<details>
<summary><strong>Laboratórios opcionais com bancos reais</strong></summary>

Por padrão, os notebooks executam exemplos locais sem serviços externos. Os laboratórios opcionais exigem Docker Engine local acessível em `/var/run/docker.sock`, Docker Compose e permissão para inspecionar esse daemon. Não contorne a guarda de isolamento em plataformas incompatíveis. MongoDB e Cassandra neste Compose não configuram autenticação; o vínculo a loopback não protege contra outros processos locais. Utilize somente ambiente descartável confiável.

> [!CAUTION]
> O Compose agora fixa PostgreSQL 16.16, MongoDB 7.0.50 e Cassandra 5.0.9 por digests imutáveis dos índices multiplataforma. Em 14/12/2026, os três passaram nos testes locais Linux/AMD64 de identidade da imagem, saúde, conectividade TCP, CRUD com dados fictícios e limpeza, com verificações de isolamento por transporte administrativo do Docker. Nenhum ramo real dos notebooks foi executado nesta rodada. A guarda Python nativa sem privilégios permaneceu bloqueada pelas permissões do socket Docker; as camadas das imagens não passaram por análise de vulnerabilidades. Mantenha os laboratórios reais desativados até resolver essas condições de segurança e acesso e a guarda nativa conseguir verificar o isolamento. Não execute o JupyterLab como root nem contorne a guarda. Os comandos abaixo documentam o procedimento, não uma autorização para executá-lo.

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

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da validação

Revisão local: 10 notebooks e 75 células de código executados no kernel `kb-env`, sem erros registrados. Das 10 exportações CSV, oito foram preservadas e duas foram atualizadas conforme as correções de rollback e sharding. A execução local manteve os serviços externos desativados. Uma validação incremental posterior verificou as novas guardas e os mecanismos de recuperação em serviços reais isolados de PostgreSQL, MongoDB e Cassandra. Os testes exclusivos de infraestrutura de 14/12/2026 passaram nas três imagens fixadas; não ampliam as alegações históricas de execução dos notebooks nem comprovam imagens livres de vulnerabilidades.

Os notebooks publicados contêm contadores de execução nas 75 células de código e nenhuma saída de erro armazenada. Esta é uma evidência estática e não comprova independentemente a execução dos ramos reais opcionais.

Os resultados históricos e incrementais são distinguidos abaixo:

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

A revisão editorial anterior corrigiu e validou dez Guias Técnicos. O notebook PostgreSQL usa tabela temporária e desfaz alterações por rollback; o script SQL independente é um exemplo persistente separado. Os notebooks MongoDB 07–08 criam coleções persistentes exclusivas de laboratório; o notebook 09 apenas inspeciona o servidor. O Cassandra cria um keyspace persistente exclusivo. Após criação confirmada seguida de falha, o código tenta limpar somente aquele objeto. Criação ambígua ou falha de limpeza exige inspeção manual; objetos bem-sucedidos permanecem para inspeção.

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

