<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Aprendizado de Máquina

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Aprendizado supervisionado e não supervisionado, da preparação dos dados e do planejamento experimental à avaliação e interpretabilidade dos modelos.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Fundamentos de Aprendizado de Máquina](./01_fundamentos_ml.ipynb) | [PDF](./reference_materials/01_fundamentos_ml.pdf) |
| [02 - Matemática Aplicada](./02_matematica_aplicada.ipynb) | [PDF](./reference_materials/02_matematica_aplicada.pdf) |
| [03 - Metodologia de Experimentos](./03_metodologia_experimentos.ipynb) | [PDF](./reference_materials/03_metodologia_experimentos.pdf) |
| [04 - Preparação de Dados e Pipelines](./04_preparacao_pipelines.ipynb) | [PDF](./reference_materials/04_preparacao_pipelines.pdf) |
| [05 - KNN](./05_knn.ipynb) | [PDF](./reference_materials/05_knn.pdf) |
| [06 - Naive Bayes](./06_naive_bayes.ipynb) | [PDF](./reference_materials/06_naive_bayes.pdf) |
| [07 - Regressão Logística](./07_regressao_logistica.ipynb) | [PDF](./reference_materials/07_regressao_logistica.pdf) |
| [08 - SVM](./08_svm.ipynb) | [PDF](./reference_materials/08_svm.pdf) |
| [09 - Árvores de Decisão e Ensembles](./09_arvores_ensembles.ipynb) | [PDF](./reference_materials/09_arvores_ensembles.pdf) |
| [10 - Avaliação de Classificadores](./10_avaliacao_classificadores.ipynb) | [PDF](./reference_materials/10_avaliacao_classificadores.pdf) |
| [11 - Validação e Otimização](./11_validacao_otimizacao.ipynb) | [PDF](./reference_materials/11_validacao_otimizacao.pdf) |
| [12 - Regressão Linear](./12_regressao_linear.ipynb) | [PDF](./reference_materials/12_regressao_linear.pdf) |
| [13 - Regressão Não Linear](./13_regressao_nao_linear.ipynb) | [PDF](./reference_materials/13_regressao_nao_linear.pdf) |
| [14 - PCA e Redução de Dimensionalidade](./14_pca_reducao.ipynb) | [PDF](./reference_materials/14_pca_reducao.pdf) |
| [15 - K-means e Agrupamento Hierárquico](./15_kmeans_hierarquico.ipynb) | [PDF](./reference_materials/15_kmeans_hierarquico.pdf) |
| [16 - DBSCAN e Avaliação de Agrupamentos](./16_dbscan_avaliacao.ipynb) | [PDF](./reference_materials/16_dbscan_avaliacao.pdf) |
| [17 - Interpretabilidade e Reprodutibilidade](./17_interpretabilidade_reprodutibilidade.ipynb) | [PDF](./reference_materials/17_interpretabilidade_reprodutibilidade.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Configure o ambiente e revise os fundamentos matemáticos e a metodologia experimental.
> 2. Prepare as divisões de treino e teste e construa pipelines de pré-processamento. Ajuste as transformações aprendidas nas partições de treino para reduzir o vazamento de dados.
> 3. Compare modelos de classificação e regressão com modelos de referência, usando métricas adequadas a cada tarefa. Ajuste hiperparâmetros apenas com dados de treino.
> 4. Explore a redução de dimensionalidade com PCA e os agrupamentos com K-means, métodos hierárquicos e DBSCAN, considerando a escala dos atributos e os pressupostos dos agrupamentos.
> 5. Avalie o modelo final nos dados reservados, interprete os resultados e documente as sementes aleatórias, condições de reprodutibilidade e limitações. Consulte os guias técnicos durante o estudo.

#### Conjuntos de Dados e Resultados

Não há conjunto de dados de entrada obrigatório distribuído nesta disciplina. Os notebooks geram ou carregam exemplos das bibliotecas instaladas. A execução isolada registrada não exigiu novos downloads de dados.

Os exemplos utilizam quatro conjuntos de dados incluídos no scikit-learn (Iris, Wine, Breast Cancer Wisconsin e Diabetes), além de dados sintéticos e gerados. A [documentação dos conjuntos de dados da biblioteca](https://scikit-learn.org/stable/datasets/toy_dataset.html) descreve suas origens, variáveis e condições de uso. Esses exemplos educacionais não comprovam validade clínica ou operacional.

Os exemplos do conjunto Diabetes nos notebooks 01, 09 e 12 usam a entrada escalonada padrão da biblioteca. A centralização e o escalonamento dos atributos utilizam o conjunto completo antes da divisão, uma limitação do pré-processamento que, por si só, não comprova métricas infladas. Para um protocolo que mantém treino e teste separados, carregue os dados com `scaled=False` e ajuste as transformações aprendidas nos dados ou nas partições de treino.

<details>
<summary><strong>Resultados gerados</strong></summary>

Os três arquivos abaixo foram regenerados e conferidos na execução isolada registrada. Consulte a [pasta de resultados](./outputs/).

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [05](./05_knn.ipynb) | [`05_comparacao_knn.csv`](./outputs/05_comparacao_knn.csv) | CSV |
| [15](./15_kmeans_hierarquico.ipynb) | [`15_kmeans_sintetico.png`](./outputs/15_kmeans_sintetico.png) | PNG |
| [16](./16_dbscan_avaliacao.ipynb) | [`16_dbscan_sintetico.png`](./outputs/16_dbscan_sintetico.png) | PNG |

O CSV do KNN apresenta a média da acurácia balanceada e seu desvio-padrão entre cinco partições estratificadas de validação cruzada no treino, para k = 1, 3, 7 e 15. Esses valores não são métricas do teste reservado nem intervalos de confiança.

As figuras de K-means e DBSCAN usam exemplos sintéticos de visualização independentes (180 e 240 observações, respectivamente). Não representam diretamente os experimentos principais de avaliação, que utilizam 220 e 300 observações.

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| An Introduction to Statistical Learning with Applications in Python | James et al. | 2023 | [Online](https://www.statlearning.com/) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Think Bayes (2ª ed.) | Allen B. Downey | 2021 | [Online](https://allendowney.github.io/ThinkBayes2/) |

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
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Visualização de Dados | [Matplotlib](https://matplotlib.org/stable/) |
| Processamento de Imagens | [Pillow](https://pillow.readthedocs.io/en/stable/) |

As dependências Python estão listadas no arquivo [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para conhecer as demais ferramentas. Pillow é usado na validação das exportações PNG.

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 05_machine_learning
cd 05_machine_learning
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 05_machine_learning
cd 05_machine_learning
```

**Clone completo.** Abra `05_machine_learning` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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

O requisito do JupyterLab (4.6.7 ou posterior, inferior a 5) segue a referência de segurança registrada, sem garantir segurança ou instalação bem-sucedida em todas as plataformas.

Os requisitos especificam intervalos de versões, sem fixar todo o ambiente ou garantir compatibilidade com todas as combinações. A revisão R2 registra scikit-learn 1.10.0. Consulte o ambiente de referência e refaça a validação quando as versões dos pacotes mudarem.

#### 4. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel com nome próprio, registre-o antes de iniciar o JupyterLab.

```bash
python -m ipykernel install --user --name ds-05 --display-name "Data Science 05"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da Validação — R2

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 notebooks, 60 células de código — evidências combinadas R1/R2; 3 notebooks reexecutados na R2, 14 preservam evidências R1; nenhum erro registrado (scikit-learn 1.10.0). |
| CSV KNN e PNG K-Means | **Aprovado** | Idênticos byte a byte aos artefatos históricos |
| PNG DBSCAN | **Aprovado** | Regenerado; ruído identificado por marcador e legenda |

A R2 atualiza a API do solver e da regularização da regressão logística, explicita os denominadores do ARI e complementa as soluções dos exercícios. Apenas os três notebooks afetados (03, 07 e 16) foram reexecutados no mesmo ambiente, sem erros ou avisos registrados. Os outros 14 mantêm as evidências de execução da R1. Os dez grupos de testes complementares passaram. A figura regenerada do DBSCAN é idêntica em pixels à da R1. Esses registros e testes pontuais não comprovam generalização externa.

**Ambiente de referência:** Python 3.14.4 (metadados dos notebooks); scikit-learn 1.10.0, pandas 3.1.2 e NumPy 2.5.5 (saída armazenada do notebook 17). Essas versões não constituem um lockfile completo. Reproduza os resultados em uma cópia de trabalho isolada e compare as saídas antes de substituir arquivos publicados.

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 executados por kernel Jupyter isolado |
| CSV de comparação KNN | **Aprovado** | Numericamente equivalente à referência |
| Figuras de agrupamento | **Aprovado** | 2/2 PNGs idênticos byte a byte à referência |

*Validação registrada em 16/11/2026, em uma revisão anterior. As evidências da R2 estão documentadas acima; a figura regenerada do DBSCAN difere do arquivo histórico, embora seja idêntica em pixels à da R1.*

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

**Seleção de modelos.** O fluxo revisado seleciona os limiares da regressão logística nos dados de validação e compara buscas de hiperparâmetros nas partições de treino antes de consultar o teste reservado. A comparação histórica dos arquivos acima refere-se exclusivamente à versão anterior.

**Avaliação de agrupamentos.** Para o DBSCAN, informe o ARI de todas as observações e, separadamente, do subconjunto sem ruído, incluindo denominador e cobertura. O cálculo com todas as observações trata `-1` como um rótulo. O coeficiente de silhueta sem ruído só é definido quando há pelo menos dois agrupamentos e menos agrupamentos que observações mantidas. Os rótulos sintéticos de referência permitem comparações descritivas, não ajuste não supervisionado nem alegações de generalização.

**Avaliação de classificadores.** No notebook 07, a classe positiva é benigna (rótulo 1). O limiar é escolhido pelo F1 na validação e mantido fixo antes da avaliação no teste. A precisão, o recall e o F1 binários referem-se, portanto, a casos benignos, não à detecção de malignidade. As curvas precisão–recall no conjunto de teste do notebook 10 são descritivas e não devem orientar a seleção do limiar.

**Interpretabilidade.** A importância dos atributos por permutação no notebook 17 descreve o modelo em desenvolvimento nos dados de validação, não o modelo final retreinado. As métricas de subgrupos artificiais são omitidas abaixo do mínimo didático de cinco observações por classe. Esse limite não certifica precisão estatística, equidade ou causalidade.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente Python ativo:

```bash
python -m pip check
```

Em uma cópia de trabalho isolada, no JupyterLab, selecione o kernel correto e utilize **Restart Kernel → Run All Cells**. Inspecione tabelas, gráficos e arquivos exportados.

</details>

> [!CAUTION]
> Experimentos didáticos e sementes fixas não comprovam generalização para populações reais. Evite vazamento de dados e interprete resultados no contexto do conjunto de dados, protocolo experimental e métrica.
