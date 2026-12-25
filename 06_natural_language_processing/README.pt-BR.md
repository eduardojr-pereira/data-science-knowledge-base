<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Processamento de Linguagem Natural

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

*Do processamento de textos e da recuperação de informação aos modelos de linguagem, mecanismos de atenção, geração aumentada por recuperação (RAG) e avaliação de métodos de PLN.*

</div>

---

<a id="contents"></a>

### Conteúdo

**Escopo dos exemplos locais.** Os notebooks ilustram representações baseadas em SVD, atenção com NumPy, amostragem de bigramas, recuperação com LSA e seleção extrativa de evidências. A execução registrada não utilizou Word2Vec, BERT, codificador de sentenças pré-treinado ou gerador neural. A lematização e a classificação morfossintática (POS) com spaCy e seu modelo em português são opcionais e foram validadas em ambiente isolado.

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
> 3. Estude recuperação de informação, sumarização extrativa e análise de sentimentos; compare pontuações de recuperação e modelos de referência para análise de sentimentos.
> 4. Explore embeddings, atenção, geração de texto, geração aumentada por recuperação (RAG) e memória conversacional em exemplos locais que não dependem de modelos neurais externos.
> 5. Avalie rankings, abstenção e limites de memória. Documente os pressupostos e as limitações relacionadas à privacidade, à segurança e ao tamanho dos corpora. Consulte os guias técnicos durante o estudo.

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

O corpus local contém oito frases demonstrativas. Os três arquivos CSV usam exemplos independentes definidos nos notebooks: uma matriz de contagem de termos de 3 por 6, três documentos candidatos à recuperação com pontuações de similaridade de cosseno e quatro pontuações de frequência de frases. Não representam avaliações de desempenho do corpus completo.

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
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Processamento de Linguagem Natural | [NLTK](https://www.nltk.org/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Processamento Linguístico (opcional) | [spaCy](https://spacy.io/usage) |
| Representações neurais (opcional) | [sentence-transformers](https://www.sbert.net/) |

As dependências da disciplina estão em [`requirements.txt`](./requirements.txt), que inclui o ambiente comum da raiz. As versões de referência estão em [`constraints.txt`](../constraints.txt). SciPy está disponível como dependência transitiva do scikit-learn, não como dependência declarada diretamente pela disciplina.

---

<a id="installation"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../CONTRIBUTING.md#setup-pt-br), utilizando a pasta desta disciplina. Se estiver na raiz de uma cópia que já contém a disciplina, acesse-a com o comando abaixo. Depois, siga as instruções específicas de instalação e de configuração do kernel.

```bash
cd 06_natural_language_processing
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

#### 2. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel identificado por um nome específico, registre-o antes de iniciar o JupyterLab.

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

Em ambiente isolado Linux x86_64 com Python 3.14.4, a homologação de 24/12/2026 verificou spaCy 3.8.21 com o modelo português 3.8.0 e, separadamente, a disponibilidade de sentence-transformers 6.3.0 com PyTorch CPU. Execute na pasta da disciplina, após instalar os requisitos convencionais.

```bash
python -m pip install -c ../constraints.txt --only-binary=:all: spacy
python -m pip install -c ../constraints.txt https://github.com/explosion/spacy-models/releases/download/pt_core_news_sm-3.8.0/pt_core_news_sm-3.8.0-py3-none-any.whl
python -m pip check
```

Em outro ambiente isolado, utilize o wheel CPU oficial registrado:

```bash
python -m pip install -c ../constraints.txt --only-binary=:all: "torch @ https://download-r2.pytorch.org/whl/cpu/torch-2.16.0%2Bcpu-cp314-cp314-manylinux_2_28_x86_64.whl#sha256=829879eec072385f61e5bd371a2e55fd8e6e23068e58eb6562ea5c933a3fd47e"
python -m pip install -c ../constraints.txt --only-binary=:all: sentence-transformers
python -m pip check
```

O notebook 14 verifica disponibilidade, não executa um encoder neural. Não baixe pesos adicionais para reproduzir os exemplos convencionais.

---

<a id="validation"></a>

### Testes e Validação

<a id="resultados-da-validação"></a>
<a id="ambiente-de-referência-e-evidências-r1r2"></a>

Consulte os [resultados, ambientes registrados e limites da validação](../VALIDATION.md#area-06-pt-br) desta disciplina. Os detalhes técnicos e os procedimentos de reprodução permanecem abaixo.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A revisão abrange preservação da negação, avaliação ROUGE simplificada, validação cruzada em exemplo pequeno de sentimentos, indexação LSA independente da consulta, abstenção heurística em RAG, validação da amostragem na geração de texto, limites de memória e pré-condições das métricas de ranking.

**Análise de sentimentos.** O notebook 10 ilustra uma limitação da validação cruzada leave-one-out em um corpus balanceado de apenas 12 exemplos: a classe da observação reservada é sempre minoritária na partição de treino. Tanto o modelo de referência da classe majoritária quanto o modelo de classificação com TF-IDF e regressão logística obtêm acurácia balanceada zero. Outro corpus desbalanceado de 12 exemplos, com duas partições estratificadas, produz acurácia de 0,667 e acurácia balanceada de 0,5 para ambos os modelos. Nenhum dos experimentos comprova generalização; as duas previsões após o ajuste com todo o primeiro corpus são apenas ilustrativas.

**Geração aumentada por recuperação.** A aula de RAG é uma demonstração de recuperação extrativa: o limiar lexical de 0,15 é heurístico e não calibrado, e a regra de devolução é específica do exemplo. A evidência recuperada não comprova correção factual.

**Memória e segurança.** O chatbot mantém estado limitado em memória por sessão; não valida armazenamento persistente nem controles de privacidade. O exemplo de segurança usa rótulos de confiança atribuídos manualmente, não um detector de injeção de prompt.

**Recuperação de informação.** Uma consulta totalmente fora do vocabulário não oferece evidência lexical. O notebook 07 retorna ranking vazio quando todos os escores são zero, enquanto o notebook 14 exibe candidatos empatados em zero para ilustração. Escores zero e desempate determinístico não demonstram relevância. Precision@k divide por k e Recall@k pelo total de documentos relevantes, conforme as validações de entrada do exemplo.

**Reconhecimento de entidades nomeadas e sumarização.** As pontuações de NER usam correspondência exata dos limites textuais e do tipo das entidades em um pequeno exemplo. As aulas de sumarização usam frequência, janela aproximada de Luhn, grafo semelhante ao TextRank e recall ROUGE-1 simplificado; sobreposição lexical não comprova fidelidade ou coerência do resumo.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente Python ativo:

```bash
python -m pip check
```

No JupyterLab, selecione o kernel correto e utilize **Restart Kernel → Run All Cells**. Inspecione tabelas, gráficos e arquivos exportados.

Reproduza a partir de uma cópia isolada da pasta da disciplina. As três células de exportação CSV validam arquivos temporários antes de substituir individualmente os arquivos de saída; compare os arquivos gerados com a referência registrada antes de substituir qualquer artefato publicado.

</details>

> [!CAUTION]
> Pequenos corpora didáticos não justificam alegações de desempenho em dados reais. O modelo português do spaCy foi validado; a disponibilidade de sentence-transformers foi verificada sem executar um codificador neural.

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../LICENSE.md#mit-pt-br), e o conteúdo educacional original sob a [CC BY-NC 4.0](../LICENSE.md#cc-by-nc-4-0-pt-br).

Os materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../LICENSE.md#portugues) para mais detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para reportar vulnerabilidades de segurança, siga a [Política de Segurança](../SECURITY.md#portugues).
