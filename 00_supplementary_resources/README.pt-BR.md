<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Recursos Complementares

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Fundamentos para fluxos de trabalho reprodutíveis em ciência de dados, abrangendo ambientes Python, documentação científica com Markdown, notebooks interativos e análise de dados com Polars.*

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
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente Python e verifique o interpretador e o kernel ativos.
> 2. Estude os notebooks em sequência, consultando os Guias Técnicos junto aos exemplos.
> 3. Documente um notebook com Markdown.
> 4. Conecte um controle ipywidgets a uma análise de dados.
> 5. Compare transformações de dados com Polars e pandas.

#### Conjuntos de Dados e Resultados

Os notebooks utilizam dados sintéticos gerados para fins educacionais, sem depender de datasets externos.

<details>
<summary><strong>Resultados Gerados</strong></summary>

O notebook 04 utiliza arquivos CSV e Parquet temporários nas demonstrações e gera os seis arquivos abaixo na seção **Exportação de resultados**. Os resultados são preparados e validados antes da substituição dos arquivos existentes. Execute o notebook na pasta da disciplina, sem gravações concorrentes. Em caso de falha, a rotina tenta restaurar os arquivos substituídos.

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

**Biblioteca Aberta — material de terceiros.** Joakim Sundnes, *Introduction to Scientific Programming with Python* (Springer, 2020), [DOI](https://doi.org/10.1007/978-3-030-50356-7), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). PDF oficial redistribuído sem modificações; os avisos originais foram preservados. A licença geral do repositório não substitui a licença da obra. A licença da edição não comprova direitos sobre materiais de terceiros com créditos próprios.

- [Markdown Guide](https://www.markdownguide.org/) — referência comunitária sobre a sintaxe Markdown.

As [condições de licenciamento](../LICENSE.md#portugues) do repositório aplicam-se apenas aos materiais sobre os quais o autor possui os direitos necessários. Os materiais de terceiros permanecem sujeitos aos seus próprios termos.

---

<a id="technologies"></a>

### Tecnologias

As ferramentas a seguir auxiliam no desenvolvimento, na documentação e na execução dos notebooks.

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

Siga as etapas abaixo para preparar o ambiente e executar os notebooks. Se já utiliza um ambiente Python compatível com esta base de conhecimento, basta ativá-lo. O mesmo ambiente pode ser reutilizado entre disciplinas com requisitos compatíveis.

**1. Baixe somente esta área (Git 2.26 ou posterior)**

No primeiro acesso, use Sparse Checkout e Partial Clone para baixar o conteúdo desta disciplina, mantendo os arquivos da raiz e um histórico raso (`--depth 1`, apenas o commit mais recente da branch clonada). Consulte referências históricas no GitHub; o mínimo de Git indicado é funcional, não uma recomendação de segurança:

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 00_supplementary_resources
cd 00_supplementary_resources
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 00_supplementary_resources
cd 00_supplementary_resources
```

Se já clonou o repositório integralmente, basta acessar `00_supplementary_resources`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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

As versões das dependências podem variar entre instalações. Consulte o ambiente de referência ao investigar problemas de compatibilidade.

**4. Selecione o ambiente e inicie o JupyterLab**

```bash
python -m jupyterlab
```

Selecione o kernel Python associado ao ambiente ativo e confira `sys.executable` no Notebook 01. Registre um kernel nomeado com `ipykernel` somente se necessário. Inicie o JupyterLab na pasta da área para manter os caminhos relativos dos dados e saídas.

O `pyarrow` não é necessário para os exemplos atuais. Algumas conversões entre Polars e pandas podem exigir essa dependência.

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da validação histórica

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 4/4 reexecutados e aprovados no JupyterLab local |
| Widgets interativos | **Aprovado** | Notebook 03 testado no JupyterLab local |
| Resultados gerados | **Aprovado** | 6/6 arquivos (5 CSV, 1 Parquet) |
| Integridade e consistência dos dados | **Aprovado** | Dimensões, esquemas, equivalência CSV/Parquet e verificações das agregações de vendas |

*Validação registrada: 16/11/2026 (revisão anterior). Esses resultados históricos se aplicam apenas àquela revisão.*

#### Evidências posteriores de execução

Os quatro notebooks publicados apresentam registros de execução nas 57 células de código, sem saídas de erro armazenadas. Esses registros correspondem ao ambiente utilizado e não garantem os mesmos resultados em outros sistemas.

<details>
<summary><strong>Ambiente de Referência</strong></summary>

Python 3.14.4 · JupyterLab 4.6.7 · ipykernel 7.4.0 · ipywidgets 8.1.9 · NumPy 2.5.5 · pandas 3.1.2 · Polars 2.2.0.

Estas são as versões registradas, não requisitos estritos de instalação nem um inventário completo de dependências.

</details>

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A validação anterior conciliou a **receita líquida ilustrativa de 630,00** entre a tabela de vendas e os resumos por região, mês e categoria/mês. O notebook 04 prepara e verifica a igualdade e o esquema de cada tabela antes de publicar os resultados, e compara o total de unidades por produto. Os resultados esperados para o conjunto de dados ilustrativo incluem oito registros de vendas, 24 unidades vendidas e receita líquida total de 630,00.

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
> Os exemplos utilizam **dados sintéticos**, não observações reais de vendas. A renderização dos widgets depende da integração com a interface e deve ser verificada em outro ambiente.
