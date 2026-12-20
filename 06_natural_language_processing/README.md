<a id="readme-top"></a>

<p align="center"><a href="../README.md#study-areas">← Study Areas</a> | <a href="./README.pt-BR.md">Ler em português</a></p>

<div align="center">

# Natural Language Processing

*Text preprocessing, language representations, and NLP applications.*

</div>

<div align="center">

[Overview](#overview) · [Contents](#contents) · [Open Library](#open-library) · [Technologies](#technologies)  
[Installation](#installation) · [Validation](#validation) · [License](#license) · [Contact](#contact)

</div>

---

<a id="overview"></a>

### Overview

Explore natural language processing from text cleaning, tokenization and linguistic analysis to vector representations, retrieval, summarization and sentiment classification. The later notebooks introduce embeddings, attention, language generation, RAG and conversational memory through local educational demonstrations; evaluate their assumptions, ranking metrics, privacy and safety limits before extrapolating to real applications.

The local neural-language concepts are demonstrated through SVD-based representations, NumPy attention, bigram sampling, LSA retrieval and extractive evidence selection. The run does not execute Word2Vec, BERT, a pretrained sentence encoder or a neural text generator. Lemmatization/POS using spaCy and its Portuguese model are optional and were not executed in the recorded environment.

> [!NOTE]
> Notebooks and study PDFs are written in Brazilian Portuguese. This README provides navigation and documentation in English.

---

<a id="contents"></a>

### Contents

#### Notebooks and Learning Materials

| Notebook | Technical Guide |
| --- | :---: |
| [01 - NLP Fundamentals](./01_fundamentos_pln.ipynb) | [PDF](./reference_materials/01_fundamentos_pln.pdf) |
| [02 - Text Processing and Regex](./02_textos_regex.ipynb) | [PDF](./reference_materials/02_textos_regex.pdf) |
| [03 - Tokenization and Normalization](./03_tokenizacao_normalizacao.ipynb) | [PDF](./reference_materials/03_tokenizacao_normalizacao.pdf) |
| [04 - Stemming, Lemmatization and POS](./04_stemming_lematizacao_pos.ipynb) | [PDF](./reference_materials/04_stemming_lematizacao_pos.pdf) |
| [05 - Named Entity Recognition](./05_reconhecimento_entidades.ipynb) | [PDF](./reference_materials/05_reconhecimento_entidades.pdf) |
| [06 - Bag of Words, TF-IDF and N-grams](./06_bow_tfidf_ngramas.ipynb) | [PDF](./reference_materials/06_bow_tfidf_ngramas.pdf) |
| [07 - Similarity and Retrieval](./07_similaridade_recuperacao.ipynb) | [PDF](./reference_materials/07_similaridade_recuperacao.pdf) |
| [08 - Frequency and Luhn Summarization](./08_sumarizacao_frequencia_luhn.ipynb) | [PDF](./reference_materials/08_sumarizacao_frequencia_luhn.pdf) |
| [09 - Graph Summarization and Evaluation](./09_sumarizacao_grafos_avaliacao.ipynb) | [PDF](./reference_materials/09_sumarizacao_grafos_avaliacao.pdf) |
| [10 - Text Classification and Sentiment](./10_classificacao_sentimentos.ipynb) | [PDF](./reference_materials/10_classificacao_sentimentos.pdf) |
| [11 - Word Embeddings](./11_word_embeddings.ipynb) | [PDF](./reference_materials/11_word_embeddings.pdf) |
| [12 - Transformers, Attention and BERT](./12_transformers_atencao_bert.ipynb) | [PDF](./reference_materials/12_transformers_atencao_bert.pdf) |
| [13 - Language Models and Generation](./13_modelos_linguagem_geracao.ipynb) | [PDF](./reference_materials/13_modelos_linguagem_geracao.pdf) |
| [14 - Sentence Embeddings and Search](./14_sentence_embeddings_busca.ipynb) | [PDF](./reference_materials/14_sentence_embeddings_busca.pdf) |
| [15 - Retrieval-Augmented Generation (RAG)](./15_rag.ipynb) | [PDF](./reference_materials/15_rag.pdf) |
| [16 - Chatbots, Memory and Personalization](./16_chatbots_memoria_personalizacao.ipynb) | [PDF](./reference_materials/16_chatbots_memoria_personalizacao.pdf) |
| [17 - NLP Evaluation and Safety](./17_avaliacao_seguranca_pln.ipynb) | [PDF](./reference_materials/17_avaliacao_seguranca_pln.pdf) |

> [!TIP]
> **Recommended Learning Path**
>
> 1. Configure the local environment and use the guides throughout the sequence.
> 2. Compare text normalization, tokenization, stemming, lemmatization and entity recognition; preserve meaningful negation.
> 3. Build bag-of-words and TF-IDF representations; compare retrieval scores and extractive summaries.
> 4. Evaluate sentiment baselines and explore embeddings, attention, generation and retrieval-augmented examples without requiring external neural models.
> 5. Test ranking, abstention and memory boundaries; document privacy, safety and small-corpus limitations.

#### Datasets

The [demonstration corpus](./datasets/corpus_demo.txt) is a small local text file for educational NLP examples. Other examples use small in-notebook corpora; they are not representative evaluation datasets.

<details>
<summary><strong>Generated Outputs</strong></summary>

These three CSVs are exported by the notebooks on text representation, retrieval and frequency-based summarization. Browse the [output directory](./outputs/).

| Notebook | File | Format |
| :---: | --- | :---: |
| [06](./06_bow_tfidf_ngramas.ipynb) | [`06_bag_of_words_exemplo.csv`](./outputs/06_bag_of_words_exemplo.csv) | CSV |
| [07](./07_similaridade_recuperacao.ipynb) | [`07_ranking_recuperacao.csv`](./outputs/07_ranking_recuperacao.csv) | CSV |
| [08](./08_sumarizacao_frequencia_luhn.ipynb) | [`08_scores_sumarizacao.csv`](./outputs/08_scores_sumarizacao.csv) | CSV |

The local corpus contains eight demonstration sentences. The three CSV exports use separate in-notebook fixtures: a 3-by-6 term-count matrix, three retrieval candidates with cosine scores, and four sentence-frequency scores. They are not corpus-wide benchmarks.

</details>

<details>
<summary><strong>Directory Structure</strong></summary>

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

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="open-library"></a>

### Open Library

#### Core Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| Speech and Language Processing (3rd ed., draft) | Dan Jurafsky & James H. Martin | 2026 | [Online](https://web.stanford.edu/~jurafsky/slp3/) |

#### Further Reading

| Work | Author(s) | Year | Access |
|---|---|:---:|---|
| LLM Course | Hugging Face | — | [Course](https://huggingface.co/learn/llm-course/) |

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="technologies"></a>

### Technologies

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programming and notebook development

> [`NumPy`](https://numpy.org/doc/stable/) · [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`pandas`](https://pandas.pydata.org/docs/)
>
> Numerical computing and data analysis

> [`NLTK`](https://www.nltk.org/) · [`scikit-learn`](https://scikit-learn.org/stable/)
>
> Text processing and machine learning

> [`spaCy`](https://spacy.io/usage)
>
> Optional linguistic tools

> [!NOTE]
> Core NLP packages are pinned in [`requirements.txt`](./requirements.txt). JupyterLab and ipykernel are installed separately at the recorded versions in step 3 of [Setup and Installation](#installation). Python 3.14.4 is the recorded environment, not a proven minimum; compatibility with other environments and a clean installation has not been validated.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="installation"></a>

### Setup and Installation

Run the steps in order. If you already have a compatible Python environment, activate it and skip creating `.venv`. Follow the option in step 1 that matches your existing checkout.

**1. Download only this area (Git 2.26 or later)**

On your first visit, use Sparse Checkout and Partial Clone to download this area's contents, retaining the root files and a shallow history (`--depth 1`, only the latest commit of the cloned branch). Consult historical references on GitHub; the stated Git minimum is functional, not a security recommendation:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 06_natural_language_processing
cd 06_natural_language_processing
```

If you already use Sparse Checkout, run the following from the repository root to add this area without removing previous ones:

```bash
git sparse-checkout add 06_natural_language_processing
cd 06_natural_language_processing
```

If you already cloned the full repository, simply open `06_natural_language_processing`. With Sparse Checkout, other areas' files are not available locally until added; consult cross-references on GitHub when needed. Do not repeat `git clone`.

**2. Create and activate a virtual environment — Linux/macOS**

The reference environment recorded in revision R25 is Linux x86_64 with Python 3.14.4. Windows and macOS are setup alternatives, not platforms with validated clean installations. Check the interpreter version before creating the environment; select an installed interpreter compatible with the area requirements if needed. Optional labs have separate platform and authorization conditions.

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

<details>
<summary><strong>Windows PowerShell alternative</strong></summary>

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell policy blocks activation, do not change the global policy. From the area directory, use the environment interpreter directly for core steps 3 and 4 (instead of the `python` commands below):

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt jupyterlab==4.6.7 ipykernel==7.4.0
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Check `sys.executable` in the selected kernel. This alternative does not authorize optional labs or establish Windows compatibility.

</details>

**3. Install dependencies and verify the environment**

```bash
python -m pip install -r requirements.txt jupyterlab==4.6.7 ipykernel==7.4.0
python -m pip check
```

**4. Select the environment and start JupyterLab**

```bash
python -m jupyterlab
```

Select the kernel associated with the active environment and verify `sys.executable` in the notebook. Start JupyterLab in the area directory to keep relative data and output paths consistent. If you need a named kernel, run the optional command below before starting JupyterLab:

```bash
python -m ipykernel install --user --name ds-06 --display-name "Data Science 06"
```

spaCy and its language models are optional and are not required for the core workflow.

The core requirements do not include torch, transformers or sentence-transformers; the local demonstrations do not require downloading neural model weights.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="validation"></a>

### Testing and Validation

<a id="validation-results"></a>

#### Historical validation results

| Verification | Status | Result |
| --- | :---: | --- |
| Notebook execution | **Passed** | 17/17 re-executed in an isolated local environment |
| CSV output audit | **Passed** | 3/3 matched the previous baseline |

*Recorded validation: November 16, 2026. Historical evidence, not a new execution audit.*

**Preflight on December 12, 2026:** Python 3.14.4, NumPy 2.5.5, SciPy 1.18.1, scikit-learn 1.10.0, NLTK 3.10.4, pandas 3.1.2, JupyterLab 4.6.7 and ipykernel 7.4.0; required imports, Snowball Stemmer and `pip check` passed. Optional spaCy/model and neural encoder were not provisioned.

**Candidate validation on December 12, 2026 (R1/R2):**

| Verification | Status | Result |
| --- | :---: | --- |
| Saved notebook code cells | **Passed** | 17 notebooks, 43 code cells with sequential counters, nonempty outputs and no error outputs |
| Targeted functional tests | **Passed** | 18/18 groups in the local environment |
| Independent stdout replay | **Passed** | 18/18 cells in six affected notebooks; saved stdout matched |
| CSV round-trip and regression | **Passed** | 3/3 files reported byte-identical to the authenticated collection baseline and both local reproductions; no pre-collection hash available. |

Saved outputs and counters are evidence, not independent proof of manual kernel invocation. Eleven notebooks were preserved byte-for-byte from R1 during R2. The R2 targeted tests and replay emitted no stderr. The three CSVs have an authenticated collection baseline, not a pre-collection hash. Optional models, real-world generalization and clean-environment installation were not validated.

Static inspection of the published notebooks confirms 43 sequential code-cell counters, nonempty saved outputs and no stored error outputs; this is not a new runtime test.

<details>
<summary><strong>Technical validation details</strong></summary>

The review covers negation retention, simplified ROUGE evaluation, cross-validation on a very small sentiment dataset, query-independent LSA indexing, heuristic RAG abstention, generation sampling validation, conversation-memory limits and ranking metric preconditions.

Notebook 10 illustrates a failure mode of leave-one-out validation on a tiny balanced corpus (12 examples): the held-out label is always the minority in the training fold, and both the majority baseline and the TF-IDF/logistic model have balanced accuracy 0. A separate imbalanced 12-example fixture with two stratified folds yields accuracy 0.667 and balanced accuracy 0.5 for both models. Neither experiment establishes generalization; the two predictions after fitting on the full first corpus are illustrative only.

The RAG lesson is an extractive retrieval demonstration: the 0.15 lexical threshold is heuristic and uncalibrated, and the return-policy rule is fixture-specific. Retrieved evidence is not proof of factual correctness. The chatbot example keeps bounded in-memory session state; it does not validate persistent storage or privacy controls. The security example uses manually assigned trust labels, not a prompt-injection detector.

A fully out-of-vocabulary query provides no lexical evidence. Notebook 07 returns no ranking for all-zero scores, while notebook 14 displays tied zero-score candidates for illustration. Zero scores and deterministic tie-breaking do not establish relevance. Precision@k divides by k and Recall@k by the number of relevant documents, subject to the example's input checks.

NER scores use exact span-and-type matches on a tiny fixture. The summarization lessons use frequency scores, an approximate Luhn window, a TextRank-like graph and simplified ROUGE-1 recall; lexical overlap does not establish summary faithfulness or coherence.

</details>

<details>
<summary><strong>Reproduce the validation</strong></summary>

Check the active Python environment:

```bash
python -m pip check
```

In JupyterLab, choose the appropriate kernel and **Restart Kernel → Run All Cells**. Inspect tables, plots and exported files.

Reproduce from an isolated copy of the area directory. The three CSV export cells validate temporary files before replacing individual outputs; compare the generated files against the recorded baseline before replacing any published artifact.

</details>

> [!CAUTION]
> Small educational corpora do not justify real-world performance claims. External neural models and optional spaCy model weights were not validated in the recorded local run.

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="license"></a>

### License

These licenses apply only where the author holds the necessary rights; notebook code and educational prose may have different licenses. See also the [local code license](../LICENSE-CODE.txt).

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a></td>
<td valign="middle"><strong>Source code</strong> | Scripts and original notebook code.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a></td>
<td valign="middle"><strong>Educational content</strong> | Original explanations, READMEs and guides.</td>
</tr>
<tr>
<td align="center" valign="middle">Third-party terms</td>
<td valign="middle"><strong>External content</strong> | Datasets, images, trademarks and other assets; their respective terms apply.</td>
</tr>
</table>

<p align="right"><sub><a href="#readme-top">↑ Back to top</a></sub></p>

---

<a id="contact"></a>

<!-- EP-FOOTER:START -->
### Contact

<div align="center">

<a href="https://eduardojr-pereira.github.io/data-science-portfolio/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/logos/logo_initials.png" alt="EP logo" height="90"></a>

Let’s talk about data science.

<a href="mailto:eduardojr.pereira@gmail.com"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/gmail_icon.svg" alt="Email" height="48"></a>&nbsp;&nbsp;
<a href="https://www.linkedin.com/in/eduardo-jr-pereira/"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/linkedin_icon.svg" alt="LinkedIn" height="48"></a>&nbsp;&nbsp;
<a href="https://github.com/eduardojr-pereira"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/github_icon.svg" alt="GitHub" height="48"></a>&nbsp;&nbsp;
<a href="https://discord.com/users/533043855122235393"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/icons/discord_icon.svg" alt="Discord" height="48"></a>

<a href="mailto:eduardojr.pereira@gmail.com">Email</a> · <a href="https://www.linkedin.com/in/eduardo-jr-pereira/">LinkedIn</a> · <a href="https://github.com/eduardojr-pereira">GitHub</a> · <a href="https://discord.com/users/533043855122235393">Discord</a>

</div>

<!-- EP-FOOTER:END -->
