<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Recursos Complementares

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Ferramentas essenciais para análises de dados reprodutíveis, abrangendo ambientes Python, Markdown, notebooks interativos e análise de dados com Polars.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Ambiente Python e JupyterLab](./01_ambiente_python_e_jupyterlab.ipynb) | [PDF](./reference_materials/ambientes_python_e_jupyterlab.pdf) |
| [02 - Markdown e Documentação Científica](./02_markdown_e_documentacao_cientifica.ipynb) | [PDF](./reference_materials/markdown_e_documentacao.pdf) |
| [03 - Widgets e Interatividade](./03_widgets_e_interatividade.ipynb) | [PDF](./reference_materials/widgets_e_interatividade.pdf) |
| [04 - Polars e Análise de Dados](./04_polars_e_analise_de_dados.ipynb) | [PDF](./reference_materials/polars_e_analise_de_dados.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Configure o Python e o JupyterLab e confira o interpretador e o kernel.
> 2. Estude os notebooks em ordem, usando os guias técnicos como referência.
> 3. Documente um notebook com Markdown e conecte um controle interativo com ipywidgets a uma análise de dados.
> 4. Compare as transformações de dados com Polars e pandas.

#### Conjuntos de Dados e Resultados

Todos os exemplos usam dados sintéticos criados para fins didáticos. Não é necessário obter conjuntos de dados externos.

<details>
<summary><strong>Resultados gerados</strong></summary>

O notebook 04 demonstra operações com arquivos CSV e Parquet temporários e gera os seis arquivos abaixo na seção **Exportação de resultados**. A rotina valida os novos resultados antes de substituir os arquivos existentes e tenta restaurá-los em caso de falha na substituição. Execute o notebook na pasta da disciplina e evite gravações simultâneas.

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Receita por categoria e mês](./outputs/polars_receita_categoria_mes.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Receita mensal](./outputs/polars_receita_mensal.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Receita por região](./outputs/polars_receita_por_regiao.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Unidades por produto](./outputs/polars_unidades_por_produto.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Dados de vendas de exemplo](./outputs/polars_vendas_exemplo.csv) | CSV |
| [04](./04_polars_e_analise_de_dados.ipynb) | [Dados de vendas de exemplo](./outputs/polars_vendas_exemplo.parquet) | Parquet |

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Pro Git (2ª ed.) | Scott Chacon & Ben Straub | 2014 | [Online](https://git-scm.com/book/en/v2.html) |
| The Turing Way: A Handbook for Reproducible, Ethical and Collaborative Research | The Turing Way Community | — | [Online](https://book.the-turing-way.org/) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Introduction to Scientific Programming with Python | Joakim Sundnes | 2020 | [PDF](./open_library/sundnes_2020_introduction_to_scientific_programming_with_python.pdf) · [Fonte](https://link.springer.com/book/10.1007/978-3-030-50356-7) |

<a id="rights"></a>

**Atribuição.** Joakim Sundnes, *Introduction to Scientific Programming with Python* (Springer, 2020), [DOI](https://doi.org/10.1007/978-3-030-50356-7), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O PDF oficial é compartilhado sem alterações, com os avisos originais preservados. A obra mantém sua própria licença, que não comprova permissão para reutilizar materiais de terceiros com créditos específicos.

- [Markdown Guide](https://www.markdownguide.org/) — referência comunitária sobre a sintaxe Markdown.

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/), [ipywidgets](https://ipywidgets.readthedocs.io/) |
| Documentação Científica | [Markdown](https://github.github.com/gfm/) |
| Análise de Dados | [Polars](https://docs.pola.rs/), [pandas](https://pandas.pydata.org/docs/), [NumPy](https://numpy.org/doc/stable/) |
| Visualização de Dados | [Matplotlib](https://matplotlib.org/stable/) |

As dependências Python estão listadas no arquivo [`requirements.txt`](./requirements.txt).

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 00_supplementary_resources
cd 00_supplementary_resources
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 00_supplementary_resources
cd 00_supplementary_resources
```

**Clone completo.** Abra `00_supplementary_resources` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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

As versões das dependências podem variar entre instalações. Se houver problemas de compatibilidade, consulte o ambiente de referência na seção Testes e Validação.

#### 4. Inicie o JupyterLab e confira o kernel

Inicie o JupyterLab na pasta da disciplina para que os caminhos relativos dos dados e resultados funcionem corretamente.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook 01. Use `ipykernel` para registrar um kernel com nome próprio apenas se necessário.

O `pyarrow` não é necessário para os exemplos atuais. Algumas conversões entre Polars e pandas podem exigir essa dependência.

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 4/4 reexecutados no JupyterLab local |
| Widgets interativos | **Aprovado** | Notebook 03 testado no JupyterLab local |
| Resultados gerados | **Aprovado** | 6/6 arquivos (5 CSV, 1 Parquet) |
| Integridade e consistência dos dados | **Aprovado** | Dimensões, esquemas, equivalência CSV/Parquet e verificações das agregações de vendas |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Registros de Execução dos Notebooks

Os quatro notebooks publicados contêm registros de execução das 57 células de código, sem saídas de erro armazenadas. São registros de execuções anteriores, não uma nova validação nem garantia dos mesmos resultados em outros sistemas.

<details>
<summary><strong>Ambiente de referência</strong></summary>

Python 3.14.4 · JupyterLab 4.6.7 · ipykernel 7.4.0 · ipywidgets 8.1.9 · NumPy 2.5.5 · pandas 3.1.2 · Polars 2.2.0.

Essas versões documentam o ambiente de referência, sem constituir requisitos exatos de instalação ou uma lista completa de dependências.

</details>

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A validação anterior confirmou que a receita líquida coincidia entre a tabela de vendas e os resumos por região, mês e categoria/mês. O notebook 04 prepara as tabelas, verifica seus esquemas e sua igualdade antes da exportação e compara o total de unidades por produto. Os resultados esperados são **oito registros de vendas, 24 unidades vendidas e receita líquida de 630,00**.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Verifique o ambiente Python ativo:

```bash
python -m pip check
```

No JupyterLab, selecione o kernel correto e escolha **Restart Kernel → Run All Cells**. Inspecione as tabelas, os gráficos, os controles interativos e os arquivos exportados conforme o notebook.

</details>

> [!CAUTION]
> Os valores de vendas são ilustrativos, não observações reais. Verifique novamente a exibição dos widgets ao usar outra interface ou outro ambiente.
