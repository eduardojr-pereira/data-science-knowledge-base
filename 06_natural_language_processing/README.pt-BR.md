<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Processamento de Linguagem Natural

*Pré-processamento textual, representações linguísticas e aplicações de PLN.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Explore o processamento de linguagem natural desde a limpeza, tokenização e análise linguística de textos até representações vetoriais, recuperação, sumarização e classificação de sentimentos. Os notebooks finais introduzem embeddings, atenção, geração de linguagem, RAG e memória conversacional por demonstrações didáticas locais; avalie pressupostos, métricas de ranking, privacidade e limites de segurança antes de extrapolar para aplicações reais.

Os conceitos de linguagem neural são demonstrados localmente com representações por SVD, atenção em NumPy, amostragem de bigramas, recuperação LSA e seleção extrativa de evidências. A execução não utiliza Word2Vec, BERT, encoder de sentenças pré-treinado ou gerador neural. A lematização e a classificação morfossintática com spaCy e seu modelo em português são opcionais e não foram executadas no ambiente registrado.

---

<a id="contents"></a>

### Conteúdo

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
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente local e use os guias ao longo da sequência.
> 2. Compare normalização, tokenização, stemming, lematização e reconhecimento de entidades; preserve negações relevantes.
> 3. Construa representações bag-of-words e TF-IDF; compare escores de recuperação e sumários extrativos.
> 4. Avalie referências de classificação de sentimentos e explore embeddings, atenção, geração e exemplos com recuperação sem exigir modelos neurais externos.
> 5. Teste ranking, abstenção e limites de memória; documente privacidade, segurança e limitações dos pequenos corpora.

#### Conjuntos de Dados

O [corpus demonstrativo](./datasets/corpus_demo.txt) é um pequeno arquivo de texto local para exemplos didáticos de PLN. Outros exemplos utilizam pequenos corpora nos próprios notebooks; não são conjuntos de avaliação representativos.

<details>
<summary><strong>Resultados Gerados</strong></summary>

Estes três CSVs são exportados pelos notebooks de representação textual, recuperação e sumarização por frequência. Consulte a [pasta de resultados](./outputs/).

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [06](./06_bow_tfidf_ngramas.ipynb) | [`06_bag_of_words_exemplo.csv`](./outputs/06_bag_of_words_exemplo.csv) | CSV |
| [07](./07_similaridade_recuperacao.ipynb) | [`07_ranking_recuperacao.csv`](./outputs/07_ranking_recuperacao.csv) | CSV |
| [08](./08_sumarizacao_frequencia_luhn.ipynb) | [`08_scores_sumarizacao.csv`](./outputs/08_scores_sumarizacao.csv) | CSV |

O corpus local contém oito frases demonstrativas. Os três CSVs exportados usam exemplos independentes definidos nos notebooks: uma matriz de contagens de 3 por 6, três candidatos de recuperação com escores de cosseno e quatro escores de frequência de frases. Não são benchmarks do corpus completo.

</details>

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

```text
06_natural_language_processing/
├── 01_fundamentos_pln.ipynb
├── 02_textos_regex.ipynb
├── 03_tokenizacao_normalizacao.ipynb
├── 04_stemming_lematizacao_pos.ipynb
├── 05_reconhecimento_entidades.ipynb
├── 06_bow_tfidf_ngramas.ipynb
├── 07_similaridade_recuperacao.ipynb
├── 08_sumarizacao_frequencia_luhn.ipynb
├── 09_sumarizacao_grafos_avaliacao.ipynb
├── 10_classificacao_sentimentos.ipynb
├── 11_word_embeddings.ipynb
├── 12_transformers_atencao_bert.ipynb
├── 13_modelos_linguagem_geracao.ipynb
├── 14_sentence_embeddings_busca.ipynb
├── 15_rag.ipynb
├── 16_chatbots_memoria_personalizacao.ipynb
├── 17_avaliacao_seguranca_pln.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   └── corpus_demo.txt
├── outputs/
│   ├── 06_bag_of_words_exemplo.csv
│   ├── 07_ranking_recuperacao.csv
│   └── 08_scores_sumarizacao.csv
└── reference_materials/
    ├── 01_fundamentos_pln.pdf
    ├── 02_textos_regex.pdf
    ├── 03_tokenizacao_normalizacao.pdf
    ├── 04_stemming_lematizacao_pos.pdf
    ├── 05_reconhecimento_entidades.pdf
    ├── 06_bow_tfidf_ngramas.pdf
    ├── 07_similaridade_recuperacao.pdf
    ├── 08_sumarizacao_frequencia_luhn.pdf
    ├── 09_sumarizacao_grafos_avaliacao.pdf
    ├── 10_classificacao_sentimentos.pdf
    ├── 11_word_embeddings.pdf
    ├── 12_transformers_atencao_bert.pdf
    ├── 13_modelos_linguagem_geracao.pdf
    ├── 14_sentence_embeddings_busca.pdf
    ├── 15_rag.pdf
    ├── 16_chatbots_memoria_personalizacao.pdf
    └── 17_avaliacao_seguranca_pln.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Speech and Language Processing (3rd ed., draft) | Dan Jurafsky & James H. Martin | 2026 | [Online](https://web.stanford.edu/~jurafsky/slp3/) |

#### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| LLM Course | Hugging Face | — | [Curso](https://huggingface.co/learn/llm-course/) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

### Tecnologias

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programação e desenvolvimento de notebooks

> [`NumPy`](https://numpy.org/doc/stable/) · [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`pandas`](https://pandas.pydata.org/docs/)
>
> Computação numérica e análise de dados

> [`NLTK`](https://www.nltk.org/) · [`scikit-learn`](https://scikit-learn.org/stable/)
>
> Processamento de textos e aprendizado de máquina

> [`spaCy`](https://spacy.io/usage)
>
> Ferramentas linguísticas opcionais

> [!NOTE]
> Os pacotes principais de PLN têm versões fixadas em [`requirements.txt`](./requirements.txt). JupyterLab e ipykernel são instalados separadamente nas versões registradas na etapa 3 de [Instalação e Configuração](#installation). Python 3.14.4 é o ambiente registrado, não um mínimo comprovado; a compatibilidade com outros ambientes e a instalação limpa não foram validadas.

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
git sparse-checkout set 06_natural_language_processing
cd 06_natural_language_processing
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 06_natural_language_processing
cd 06_natural_language_processing
```

Se já clonou o repositório integralmente, basta acessar `06_natural_language_processing`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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
.\.venv\Scripts\python.exe -m pip install -r requirements.txt jupyterlab==4.6.7 ipykernel==7.4.0
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Confira `sys.executable` no kernel selecionado. Essa alternativa não autoriza laboratórios opcionais nem comprova compatibilidade em Windows.

</details>

**3. Instale as dependências e verifique o ambiente**

```bash
python -m pip install -r requirements.txt jupyterlab==4.6.7 ipykernel==7.4.0
python -m pip check
```

**4. Selecione o ambiente e inicie o JupyterLab**

```bash
python -m jupyterlab
```

Selecione o kernel associado ao ambiente ativo e confira `sys.executable` no notebook. Inicie o JupyterLab na pasta da área para manter os caminhos relativos dos dados e saídas. Se precisar de um kernel nomeado, execute o comando opcional abaixo antes de iniciar o JupyterLab:

```bash
python -m ipykernel install --user --name ds-06 --display-name "Data Science 06"
```

spaCy e modelos linguísticos são opcionais e não fazem parte do fluxo principal.

Os requisitos principais não incluem torch, transformers ou sentence-transformers; as demonstrações locais não exigem download de pesos de modelos neurais.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

<a id="resultados-da-validação"></a>

#### Resultados históricos da validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 reexecutados em ambiente local isolado |
| Auditoria dos resultados CSV | **Aprovado** | 3/3 equivalentes à referência anterior |

*Validação registrada: 16/11/2026. Evidência histórica, não uma nova auditoria de execução.*

**Preflight de 12/12/2026:** Python 3.14.4, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, NLTK 3.10.4, pandas 3.1.2, JupyterLab 4.6.7 e ipykernel 7.4.0; imports obrigatórios, Snowball Stemmer e `pip check` aprovados. spaCy/modelo e encoder neural não foram provisionados.

**Validação do candidato em 12/12/2026 (R1/R2):**

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Células de código salvas | **Aprovado** | 17 notebooks, 43 células de código com contadores sequenciais, saídas não vazias e sem outputs de erro |
| Testes funcionais direcionados | **Aprovado** | 18/18 grupos no ambiente local |
| Reprodução independente de stdout | **Aprovado** | 18/18 células em seis notebooks afetados; stdout salvo coincidente |
| Releitura e regressão CSV | **Aprovado** | 3/3 arquivos relatados como idênticos byte a byte à referência autenticada da coleta e às duas reproduções locais; sem hash anterior à coleta. |

Saídas salvas e contadores são evidências, não prova independente da invocação manual do kernel. Onze notebooks foram preservados byte a byte da R1 durante a R2. Os testes direcionados e a reprodução R2 não emitiram stderr. Os três CSVs têm referência autenticada da coleta, não hash anterior à coleta. Modelos opcionais, generalização em dados reais e instalação em ambiente limpo não foram validados.

A inspeção estática dos notebooks publicados confirma 43 contadores sequenciais nas células de código, saídas salvas não vazias e nenhum output de erro armazenado; isso não constitui novo teste de execução.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A revisão abrange preservação da negação, avaliação ROUGE simplificada, validação cruzada em exemplo pequeno de sentimentos, indexação LSA independente da consulta, abstenção heurística em RAG, validação da amostragem de geração, limites de memória e pré-condições das métricas de ranking.

O notebook 10 ilustra uma limitação da validação leave-one-out em um corpus balanceado muito pequeno (12 exemplos): o rótulo retido é sempre a classe minoritária no fold de treino, e tanto o baseline majoritário quanto TF-IDF/logística obtêm balanced accuracy zero. Outro corpus de 12 exemplos, desbalanceado, com dois folds estratificados, produz accuracy 0,667 e balanced accuracy 0,5 para ambos os modelos. Nenhum experimento comprova generalização; as duas previsões após ajustar todo o primeiro corpus são apenas ilustrativas.

A aula de RAG é uma demonstração de recuperação extrativa: o limiar lexical de 0,15 é heurístico e não calibrado, e a regra de devolução é específica do exemplo. A evidência recuperada não comprova correção factual. O chatbot mantém estado limitado em memória por sessão; não valida persistência nem controles de privacidade. O exemplo de segurança usa rótulos de confiança atribuídos manualmente, não um detector de injeção de prompt.

Uma consulta totalmente fora do vocabulário não oferece evidência lexical. O notebook 07 retorna ranking vazio quando todos os escores são zero, enquanto o notebook 14 exibe candidatos empatados em zero para ilustração. Escores zero e desempate determinístico não demonstram relevância. Precision@k divide por k e Recall@k pelo total de documentos relevantes, conforme as validações de entrada do exemplo.

Os escores de NER usam correspondência exata de posição e tipo em um pequeno exemplo. As aulas de sumarização usam frequência, janela aproximada de Luhn, grafo semelhante ao TextRank e recall ROUGE-1 simplificado; sobreposição lexical não comprova fidelidade ou coerência do resumo.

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
