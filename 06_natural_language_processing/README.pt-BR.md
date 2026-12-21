<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Processamento de Linguagem Natural

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Do processamento de textos e recuperação de informação aos modelos de linguagem, mecanismos de atenção, RAG e avaliação de métodos de PLN.*

</div>

---

<a id="contents"></a>

### Conteúdo

**Escopo dos exemplos locais.** Os notebooks ilustram representações baseadas em SVD, atenção com NumPy, amostragem de bigramas, recuperação com LSA e seleção extrativa de evidências. A execução registrada não utilizou Word2Vec, BERT, codificador de sentenças pré-treinado ou gerador neural. A lematização e a classificação morfossintática (POS) com spaCy e seu modelo em português são opcionais e não foram executadas no ambiente registrado.

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Fundamentos de PLN](./01_fundamentos_pln.ipynb) | [PDF](./reference_materials/01_fundamentos_pln.pdf) |
| [02 - Processamento de Textos e Regex](./02_textos_regex.ipynb) | [PDF](./reference_materials/02_textos_regex.pdf) |
| [03 - Tokenização e Normalização](./03_tokenizacao_normalizacao.ipynb) | [PDF](./reference_materials/03_tokenizacao_normalizacao.pdf) |
| [04 - Stemming, Lematização e POS](./04_stemming_lematizacao_pos.ipynb) | [PDF](./reference_materials/04_stemming_lematizacao_pos.pdf) |
| [05 - Reconhecimento de Entidades Nomeadas](./05_reconhecimento_entidades.ipynb) | [PDF](./reference_materials/05_reconhecimento_entidades.pdf) |
| [06 - Bag of Words, TF-IDF e N-gramas](./06_bow_tfidf_ngramas.ipynb) | [PDF](./reference_materials/06_bow_tfidf_ngramas.pdf) |
| [07 - Similaridade e Recuperação](./07_similaridade_recuperacao.ipynb) | [PDF](./reference_materials/07_similaridade_recuperacao.pdf) |
| [08 - Sumarização por Frequência e Luhn](./08_sumarizacao_frequencia_luhn.ipynb) | [PDF](./reference_materials/08_sumarizacao_frequencia_luhn.pdf) |
| [09 - Sumarização por Grafos e Avaliação](./09_sumarizacao_grafos_avaliacao.ipynb) | [PDF](./reference_materials/09_sumarizacao_grafos_avaliacao.pdf) |
| [10 - Classificação de Sentimentos](./10_classificacao_sentimentos.ipynb) | [PDF](./reference_materials/10_classificacao_sentimentos.pdf) |
| [11 - Word Embeddings](./11_word_embeddings.ipynb) | [PDF](./reference_materials/11_word_embeddings.pdf) |
| [12 - Transformers, Atenção e BERT](./12_transformers_atencao_bert.ipynb) | [PDF](./reference_materials/12_transformers_atencao_bert.pdf) |
| [13 - Modelos de Linguagem e Geração](./13_modelos_linguagem_geracao.ipynb) | [PDF](./reference_materials/13_modelos_linguagem_geracao.pdf) |
| [14 - Sentence Embeddings e Busca](./14_sentence_embeddings_busca.ipynb) | [PDF](./reference_materials/14_sentence_embeddings_busca.pdf) |
| [15 - RAG](./15_rag.ipynb) | [PDF](./reference_materials/15_rag.pdf) |
| [16 - Chatbots, Memória e Personalização](./16_chatbots_memoria_personalizacao.ipynb) | [PDF](./reference_materials/16_chatbots_memoria_personalizacao.pdf) |
| [17 - Avaliação e Segurança em PLN](./17_avaliacao_seguranca_pln.ipynb) | [PDF](./reference_materials/17_avaliacao_seguranca_pln.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Configure o ambiente local e explore limpeza, normalização, tokenização, stemming, lematização e reconhecimento de entidades nomeadas. Preserve negações relevantes.
> 2. Construa representações textuais com Bag of Words e TF-IDF.
> 3. Estude recuperação de informação, sumarização extrativa e análise de sentimentos; compare pontuações de recuperação e modelos de referência.
> 4. Explore embeddings, atenção, geração de texto, geração aumentada por recuperação (RAG) e memória conversacional em exemplos locais que não dependem de modelos neurais externos.
> 5. Avalie rankings, abstenção e limites de memória. Documente os pressupostos e as limitações de privacidade, segurança e dos pequenos corpora. Consulte os guias técnicos durante o estudo.

#### Conjuntos de Dados e Resultados

O [corpus demonstrativo](./datasets/corpus_demo.txt) é um pequeno arquivo de texto local utilizado nos exemplos didáticos de PLN. Outros exemplos usam pequenos corpora definidos nos notebooks. Nenhum deles constitui um conjunto de avaliação representativo.

<details>
<summary><strong>Resultados gerados</strong></summary>

Os notebooks de representação textual, recuperação e sumarização por frequência exportam os três arquivos CSV abaixo. Consulte a [pasta de resultados](./outputs/).

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [06](./06_bow_tfidf_ngramas.ipynb) | [`06_bag_of_words_exemplo.csv`](./outputs/06_bag_of_words_exemplo.csv) | CSV |
| [07](./07_similaridade_recuperacao.ipynb) | [`07_ranking_recuperacao.csv`](./outputs/07_ranking_recuperacao.csv) | CSV |
| [08](./08_sumarizacao_frequencia_luhn.ipynb) | [`08_scores_sumarizacao.csv`](./outputs/08_scores_sumarizacao.csv) | CSV |

O corpus local contém oito frases demonstrativas. Os três arquivos CSV usam exemplos independentes definidos nos notebooks: uma matriz de contagem de termos de 3 por 6, três candidatos de recuperação com pontuações de similaridade de cosseno e quatro pontuações de frequência de frases. Não representam avaliações de desempenho do corpus completo.

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Speech and Language Processing (3rd ed., draft) | Dan Jurafsky & James H. Martin | 2026 | [Online](https://web.stanford.edu/~jurafsky/slp3/) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| LLM Course | Hugging Face | — | [Curso](https://huggingface.co/learn/llm-course/) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/), [documentação 3.14](https://docs.python.org/3.14/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Processamento de Linguagem Natural | [NLTK](https://www.nltk.org/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Processamento Linguístico (opcional) | [spaCy](https://spacy.io/usage) |

As versões dos pacotes principais de PLN estão fixadas no arquivo [`requirements.txt`](./requirements.txt). JupyterLab e ipykernel são instalados separadamente nas versões registradas na etapa 3 de [Instalação e Configuração](#installation). Python 3.14.4 é a versão registrada, não um mínimo validado. A compatibilidade com outros ambientes e instalações do zero ainda não foi verificada.

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 06_natural_language_processing
cd 06_natural_language_processing
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 06_natural_language_processing
cd 06_natural_language_processing
```

**Clone completo.** Abra `06_natural_language_processing` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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
.\.venv\Scripts\python.exe -m pip install -r requirements.txt jupyterlab==4.6.7 ipykernel==7.4.0
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Confira `sys.executable` no kernel selecionado. Esses comandos são uma alternativa de configuração, não uma validação de compatibilidade com o Windows nem uma autorização para executar laboratórios opcionais.

</details>

#### 3. Instale as dependências e verifique o ambiente

```bash
python -m pip install -r requirements.txt jupyterlab==4.6.7 ipykernel==7.4.0
python -m pip check
```

#### 4. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel com nome próprio, registre-o antes de iniciar o JupyterLab.

```bash
python -m ipykernel install --user --name ds-06 --display-name "Data Science 06"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

spaCy e modelos linguísticos são opcionais e não fazem parte do fluxo principal.

Os requisitos principais não incluem torch, transformers ou sentence-transformers; as demonstrações locais não exigem download de pesos de modelos neurais.

---

<a id="validation"></a>

### Testes e Validação

<a id="resultados-da-validação"></a>

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 reexecutados em ambiente local isolado |
| Auditoria dos resultados CSV | **Aprovado** | 3/3 equivalentes à referência anterior |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Ambiente de Referência e Evidências R1/R2

**Verificação do ambiente em 12/12/2026:** Python 3.14.4, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, NLTK 3.10.4, pandas 3.1.2, JupyterLab 4.6.7 e ipykernel 7.4.0; imports obrigatórios, Snowball Stemmer e `pip check` aprovados. spaCy/modelo e encoder neural não foram provisionados.

**Validação R1/R2 em 12/12/2026:**

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Células de código salvas | **Aprovado** | 17 notebooks, 43 células de código com contadores sequenciais, saídas não vazias e sem outputs de erro |
| Testes funcionais direcionados | **Aprovado** | 18/18 grupos no ambiente local |
| Reprodução independente de stdout | **Aprovado** | 18/18 células em seis notebooks afetados; stdout salvo coincidente |
| Releitura e regressão CSV | **Aprovado** | 3/3 arquivos relatados como idênticos byte a byte à referência autenticada da coleta e às duas reproduções locais; sem hash anterior à coleta. |

Durante a R2, 11 notebooks da R1 foram preservados byte a byte. Os testes pontuais e a reprodução de stdout na R2 não produziram mensagens na saída de erro (stderr). Os três arquivos CSV têm uma referência autenticada da coleta, mas não um hash anterior à coleta. Modelos opcionais, generalização em dados reais e instalações do zero não foram validados.

A inspeção estática confirma 43 contadores sequenciais de execução, saídas salvas não vazias e nenhuma saída de erro armazenada. Esses registros não comprovam de forma independente a invocação manual do kernel nem constituem novo teste de execução.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A revisão abrange preservação da negação, avaliação ROUGE simplificada, validação cruzada em exemplo pequeno de sentimentos, indexação LSA independente da consulta, abstenção heurística em RAG, validação da amostragem de geração, limites de memória e pré-condições das métricas de ranking.

**Análise de sentimentos.** O notebook 10 ilustra uma limitação da validação cruzada leave-one-out em um corpus balanceado de apenas 12 exemplos: o rótulo reservado é sempre a classe minoritária na partição de treino. Tanto o modelo de referência da classe majoritária quanto TF-IDF com regressão logística obtêm acurácia balanceada zero. Outro corpus desbalanceado de 12 exemplos, com duas partições estratificadas, produz acurácia de 0,667 e acurácia balanceada de 0,5 para ambos os modelos. Nenhum dos experimentos comprova generalização; as duas previsões após o ajuste com todo o primeiro corpus são apenas ilustrativas.

**Geração aumentada por recuperação.** A aula de RAG é uma demonstração de recuperação extrativa: o limiar lexical de 0,15 é heurístico e não calibrado, e a regra de devolução é específica do exemplo. A evidência recuperada não comprova correção factual.

**Memória e segurança.** O chatbot mantém estado limitado em memória por sessão; não valida armazenamento persistente nem controles de privacidade. O exemplo de segurança usa rótulos de confiança atribuídos manualmente, não um detector de injeção de prompt.

**Recuperação de informação.** Uma consulta totalmente fora do vocabulário não oferece evidência lexical. O notebook 07 retorna ranking vazio quando todos os escores são zero, enquanto o notebook 14 exibe candidatos empatados em zero para ilustração. Escores zero e desempate determinístico não demonstram relevância. Precision@k divide por k e Recall@k pelo total de documentos relevantes, conforme as validações de entrada do exemplo.

**Reconhecimento de entidades nomeadas e sumarização.** As pontuações de NER usam correspondência exata de posição e tipo das entidades em um pequeno exemplo. As aulas de sumarização usam frequência, janela aproximada de Luhn, grafo semelhante ao TextRank e recall ROUGE-1 simplificado; sobreposição lexical não comprova fidelidade ou coerência do resumo.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente Python ativo:

```bash
python -m pip check
```

No JupyterLab, selecione o kernel correto e utilize **Restart Kernel → Run All Cells**. Inspecione tabelas, gráficos e arquivos exportados.

Reproduza a partir de uma cópia isolada da pasta da disciplina. As três células de exportação CSV validam arquivos temporários antes de substituir resultados individuais; compare os arquivos gerados com a referência registrada antes de substituir qualquer artefato publicado.

</details>

> [!CAUTION]
> Pequenos corpora didáticos não justificam alegações de desempenho em dados reais. Modelos neurais externos e pesos opcionais do spaCy não foram validados na execução local registrada.
