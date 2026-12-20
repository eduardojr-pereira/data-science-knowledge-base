<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Aprendizado de Máquina

*Modelos clássicos, avaliação consistente e interpretabilidade.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Desenvolva um fluxo disciplinado de aprendizado de máquina, do desenho experimental e dos pipelines de preparação à classificação supervisionada, regressão, redução de dimensionalidade e agrupamento. Compare modelos de referência, escolha métricas adequadas à tarefa, ajuste modelos com os dados de treino e examine interpretabilidade e reprodutibilidade mantendo a seleção de modelos separada dos dados de teste reservados e examinando limitações de pré-processamento.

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
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente e revise desenho experimental, matemática e preparação antes de treinar modelos.
> 2. Recrie divisões de treino e teste e use pipelines para ajustar as transformações aprendidas dentro dos folds de treino e reduzir riscos de vazamento.
> 3. Compare classificadores e regressores com referências de desempenho; escolha métricas e ajuste hiperparâmetros apenas com dados de treino.
> 4. Explore PCA, K-means, agrupamento hierárquico e DBSCAN; examine a escala e os pressupostos dos agrupamentos.
> 5. Avalie o modelo final nos dados reservados, documente sementes e limitações e use guias para revisar os métodos.

#### Conjuntos de Dados

Não há conjunto de dados de entrada obrigatório distribuído nesta área. Os notebooks geram ou carregam exemplos didáticos das bibliotecas instaladas; a execução isolada registrada não exigiu novos downloads de dados.

Os exemplos utilizam os datasets Iris, Wine, Breast Cancer Wisconsin e Diabetes integrados ao scikit-learn, além de bases didáticas sintéticas e dados gerados. Consulte a [documentação de datasets da biblioteca](https://scikit-learn.org/stable/datasets/toy_dataset.html) para origem, variáveis e condições de uso. Esses benchmarks educacionais não constituem validação clínica ou operacional.

Os exemplos Diabetes (01, 09 e 12) usam a entrada escalonada padrão da biblioteca. A centralização e o escalonamento dos atributos utilizam o conjunto completo antes da divisão. Essa é uma limitação de pré-processamento, não evidência por si só de métricas infladas. Para um protocolo estritamente segregado, carregue com `scaled=False` e ajuste as transformações aprendidas no treino ou dentro dos folds de treino.

<details>
<summary><strong>Resultados Gerados</strong></summary>

Os três resultados finais foram regenerados e conferidos na execução isolada registrada. Consulte a [pasta de resultados](./outputs/).

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [05](./05_knn.ipynb) | [`05_comparacao_knn.csv`](./outputs/05_comparacao_knn.csv) | CSV |
| [15](./15_kmeans_hierarquico.ipynb) | [`15_kmeans_sintetico.png`](./outputs/15_kmeans_sintetico.png) | PNG |
| [16](./16_dbscan_avaliacao.ipynb) | [`16_dbscan_sintetico.png`](./outputs/16_dbscan_sintetico.png) | PNG |

O CSV KNN apresenta a média da balanced accuracy e o desvio-padrão entre cinco folds estratificados de treino para k = 1, 3, 7 e 15. Não são métricas do teste reservado nem intervalos de confiança.

Os PNGs de K-means e DBSCAN são exemplos sintéticos de visualização independentes (180 e 240 observações, respectivamente), não figuras diretas dos experimentos principais de avaliação com 220 e 300 observações.

</details>

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

```text
05_machine_learning/
├── 01_fundamentos_ml.ipynb
├── 02_matematica_aplicada.ipynb
├── 03_metodologia_experimentos.ipynb
├── 04_preparacao_pipelines.ipynb
├── 05_knn.ipynb
├── 06_naive_bayes.ipynb
├── 07_regressao_logistica.ipynb
├── 08_svm.ipynb
├── 09_arvores_ensembles.ipynb
├── 10_avaliacao_classificadores.ipynb
├── 11_validacao_otimizacao.ipynb
├── 12_regressao_linear.ipynb
├── 13_regressao_nao_linear.ipynb
├── 14_pca_reducao.ipynb
├── 15_kmeans_hierarquico.ipynb
├── 16_dbscan_avaliacao.ipynb
├── 17_interpretabilidade_reprodutibilidade.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   └── .gitkeep
├── outputs/
│   ├── 05_comparacao_knn.csv
│   ├── 15_kmeans_sintetico.png
│   └── 16_dbscan_sintetico.png
└── reference_materials/
    ├── 01_fundamentos_ml.pdf
    ├── 02_matematica_aplicada.pdf
    ├── 03_metodologia_experimentos.pdf
    ├── 04_preparacao_pipelines.pdf
    ├── 05_knn.pdf
    ├── 06_naive_bayes.pdf
    ├── 07_regressao_logistica.pdf
    ├── 08_svm.pdf
    ├── 09_arvores_ensembles.pdf
    ├── 10_avaliacao_classificadores.pdf
    ├── 11_validacao_otimizacao.pdf
    ├── 12_regressao_linear.pdf
    ├── 13_regressao_nao_linear.pdf
    ├── 14_pca_reducao.pdf
    ├── 15_kmeans_hierarquico.pdf
    ├── 16_dbscan_avaliacao.pdf
    └── 17_interpretabilidade_reprodutibilidade.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| An Introduction to Statistical Learning with Applications in Python | James et al. | 2023 | [Online](https://www.statlearning.com/) |

#### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Think Bayes (2ª ed.) | Allen B. Downey | 2021 | [Online](https://allendowney.github.io/ThinkBayes2/) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

### Tecnologias

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Programação e desenvolvimento de notebooks

> [`NumPy`](https://numpy.org/doc/stable/) · [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`pandas`](https://pandas.pydata.org/docs/)
>
> Computação numérica e preparação de dados

> [`scikit-learn`](https://scikit-learn.org/stable/)
>
> Aprendizado de máquina e avaliação

> [`Matplotlib`](https://matplotlib.org/stable/) · [`Pillow`](https://pillow.readthedocs.io/en/stable/)
>
> Visualização de dados e validação de PNG

> [!NOTE]
> As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Ferramentas adicionais e requisitos de instalação são descritos em [Instalação e Configuração](#installation).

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
git sparse-checkout set 05_machine_learning
cd 05_machine_learning
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 05_machine_learning
cd 05_machine_learning
```

Se já clonou o repositório integralmente, basta acessar `05_machine_learning`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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

O piso de JupyterLab (4.6.7, inferior a 5) corresponde à referência de segurança registrada; não garante segurança integral nem instalação limpa em todas as plataformas.

Os requisitos especificam intervalos de versões, não um ambiente com versões fixadas nem garantia de compatibilidade com toda combinação permitida. A R2 registra scikit-learn 1.10.0; consulte o ambiente de referência e revalide ao mudar versões.

**4. Selecione o ambiente e inicie o JupyterLab**

```bash
python -m jupyterlab
```

Selecione o kernel associado ao ambiente ativo e confira `sys.executable` no notebook. Inicie o JupyterLab na pasta da área para manter os caminhos relativos dos dados e saídas. Se precisar de um kernel nomeado, execute o comando opcional abaixo antes de iniciar o JupyterLab:

```bash
python -m ipykernel install --user --name ds-05 --display-name "Data Science 05"
```

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

#### Evidências da revisão atual (R2)

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 notebooks, 60 células de código — evidências combinadas R1/R2; 3 notebooks reexecutados na R2, 14 preservam evidências R1; nenhum erro registrado (scikit-learn 1.10.0). |
| CSV KNN e PNG K-Means | **Aprovado** | Idênticos byte a byte aos artefatos históricos |
| PNG DBSCAN | **Aprovado** | Regenerado; ruído identificado por marcador e legenda |

A R2 atualiza o solver/API de regularização da logística, explicita denominadores do ARI e complementa soluções dos exercícios. Os três notebooks afetados (03, 07 e 16) foram reexecutados no mesmo ambiente sem erros ou avisos registrados; os outros quatorze preservam a evidência de execução R1. Os dez grupos de testes complementares passaram; o PNG DBSCAN regenerado é idêntico em pixels ao R1. Esses resultados de execução e testes direcionados não comprovam generalização externa.

Evidência do ambiente registrado: Python 3.14.4 (metadados dos notebooks); scikit-learn 1.10.0, pandas 3.1.2 e NumPy 2.5.5 (saída armazenada do notebook 17). Não é um lockfile completo. Reproduza em cópia de trabalho isolada e compare as saídas antes de substituir artefatos publicados.

#### Resultados históricos da validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 17/17 executados por kernel Jupyter isolado |
| CSV de comparação KNN | **Aprovado** | Numericamente equivalente à referência |
| Figuras de agrupamento | **Aprovado** | 2/2 PNGs idênticos byte a byte à referência |

*Validação registrada: 16/11/2026. Evidência histórica. A validação atual R2 está documentada acima; a figura DBSCAN regenerada difere do artefato histórico.*

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

O fluxo revisado seleciona limiares da logística na validação e compara buscas de hiperparâmetros nos folds de treino antes de consultar o teste reservado. A comparação histórica dos artefatos acima refere-se exclusivamente à versão anterior.

No DBSCAN, informe o ARI de todas as observações e, separadamente, do subconjunto sem ruído, com denominador e cobertura. O cálculo sobre todas as observações trata o rótulo `-1` como um rótulo. A silhouette sem ruído só é definida com pelo menos dois agrupamentos e menos agrupamentos que observações retidas. Os rótulos sintéticos de referência sustentam comparação descritiva, não ajuste não supervisionado nem alegações de generalização.

No notebook 07, a classe positiva é benigna (rótulo 1). O limiar é escolhido pelo F1 na validação e congelado antes da avaliação no teste. A precisão, o recall e o F1 binários referem-se a casos benignos, não à detecção de malignidade. As curvas precisão–recall no teste do notebook 10 são descritivas e não devem orientar a seleção do limiar.

A importância por permutação no notebook 17 descreve o modelo de desenvolvimento na validação, não o modelo final retreinado. As métricas de subgrupos artificiais são omitidas abaixo do suporte didático de cinco observações por classe; isso não certifica precisão estatística, equidade ou causalidade.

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
