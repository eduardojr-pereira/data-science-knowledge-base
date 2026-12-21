<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Programação Python

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Dos fundamentos de Python à programação orientada a objetos, computação numérica, visualização e análise prática de dados.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Fundamentos de Python](./01_fundamentos_python.ipynb) | [PDF](./reference_materials/01_fundamentos_python.pdf) |
| [02 - Listas, Tuplas e Laços](./02_listas_tuplas_e_lacos.ipynb) | [PDF](./reference_materials/02_colecoes_e_lacos.pdf) |
| [03 - Dicionários e Funções](./03_dicionarios_e_funcoes.ipynb) | [PDF](./reference_materials/03_dicionarios_e_funcoes.pdf) |
| [04 - NumPy e Matplotlib](./04_numpy_e_matplotlib.ipynb) | [NumPy](./reference_materials/04_numpy.pdf) · [Matplotlib](./reference_materials/05_matplotlib.pdf) |
| [05 - pandas](./05_pandas.ipynb) | [PDF](./reference_materials/06_pandas.pdf) |
| [06 - Classes e Objetos](./06_classes_e_objetos.ipynb) | [PDF](./reference_materials/07_orientacao_a_objetos.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Configure o ambiente Python e selecione o kernel.
> 2. Explore a sintaxe, as coleções, o controle de fluxo e as funções reutilizáveis, incluindo testes com casos-limite.
> 3. Pratique operações vetorizadas nos eixos do NumPy e compare os gráficos gerados com Matplotlib.
> 4. Leia, combine e reorganize dados CSV e Excel com pandas, trate valores ausentes e confira os resultados gerados.
> 5. Desenvolva classes e verifique se seus objetos respeitam as regras definidas. Consulte os guias técnicos para revisar cada tópico.

#### Conjuntos de Dados e Resultados

Não é necessário obter conjuntos de dados externos. O notebook 05 gera dados ilustrativos para os exercícios de leitura e transformação de arquivos.

<details>
<summary><strong>Resultados gerados</strong></summary>

O notebook 05 cria e valida arquivos CSV e Excel temporários e exporta os dez arquivos de demonstração abaixo na seção **Exportação de resultados**. Ao repetir a exportação, a rotina valida os novos arquivos antes de substituir os resultados existentes e tenta restaurar o diretório anterior em caso de falha na substituição. Use uma cópia de trabalho isolada.

O exercício de imputação de oito linhas é independente do CSV de vendas simuladas de 40 linhas. O notebook 04 exibe os gráficos do Matplotlib no próprio notebook, sem exportar imagens separadas.

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [05](./05_pandas.ipynb) | [Cidades (separador ponto e vírgula)](./outputs/cidades_ponto_virgula.csv) | CSV |
| [05](./05_pandas.ipynb) | [Matriz numérica](./outputs/matriz_numerica.csv) | CSV |
| [05](./05_pandas.ipynb) | [Matriz transformada](./outputs/matriz_transformada.csv) | CSV |
| [05](./05_pandas.ipynb) | [Movimentações financeiras](./outputs/movimentacoes_financeiras.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Movimentações tratadas](./outputs/movimentacoes_tratadas.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Planilha com múltiplas abas](./outputs/planilha_multiplas_abas.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Estoque de produtos](./outputs/produtos_estoque.csv) | CSV |
| [05](./05_pandas.ipynb) | [Receitas e despesas](./outputs/receitas_despesas.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Resultado do exercício de imputação](./outputs/resultado.xlsx) | XLSX |
| [05](./05_pandas.ipynb) | [Vendas simuladas](./outputs/vendas_simuladas.csv) | CSV |

O CSV de vendas simuladas utiliza intencionalmente a codificação Windows-1252 (`cp1252`). Leia-o com `encoding="cp1252"`.

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Think Python (3ª ed.) | Allen B. Downey | 2024 | [Online](https://allendowney.github.io/ThinkPython/) |
| Introduction to Scientific Programming with Python | Joakim Sundnes | 2020 | [PDF](../00_supplementary_resources/open_library/sundnes_2020_introduction_to_scientific_programming_with_python.pdf) · [Fonte](https://link.springer.com/book/10.1007/978-3-030-50356-7) |

Se você baixou apenas esta disciplina, consulte a fonte online ou adicione `00_supplementary_resources` a partir da raiz do repositório para acessar o PDF local.

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Python Notes for Professionals | GoalKicker / Stack Overflow contributors | — | [Online](https://goalkicker.com/PythonBook/) |
| Annotated Algorithms in Python | Massimo Di Pierro | — | [Recursos](https://github.com/mdipierro/nlib) |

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
| Visualização de Dados | [Matplotlib](https://matplotlib.org/stable/) |
| Manipulação de Planilhas | [openpyxl](https://openpyxl.readthedocs.io/) |

As dependências diretas, incluindo o JupyterLab, estão listadas no arquivo [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para conhecer as demais ferramentas.

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 01_python_programming
cd 01_python_programming
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 01_python_programming
cd 01_python_programming
```

**Clone completo.** Abra `01_python_programming` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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
python -m ipykernel install --user --name ds-01 --display-name "Data Science 01"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

O ambiente básico não exige OpenCV, TensorFlow ou scikit-surprise. Mantenha as dependências de outras áreas em ambientes separados quando houver conflitos.

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 6/6 reexecutados no JupyterLab local |
| Resultados gerados | **Aprovado** | 10/10 auditados (5 CSV, 5 Excel) |
| Comparação histórica | **Aprovado** | 9 arquivos analiticamente equivalentes; 1 mudança intencional em `resultado.xlsx` |
| Inspeção das saídas armazenadas | **Aprovado** | Nenhum caminho local sensível identificado na inspeção registrada |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Registros de Execução dos Notebooks

Os seis notebooks publicados contêm registros de execução de 201 células de código, sem saídas de erro armazenadas. São registros de execuções anteriores, não uma nova validação da revisão atual.

Os metadados dos notebooks registram Python 3.14.4, mas isso não estabelece uma versão mínima do Python nem garante compatibilidade. As versões dos pacotes não estão integralmente fixadas e podem variar entre instalações.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A auditoria anterior verificou a estrutura dos arquivos, os cálculos e a consistência com as versões anteriores dos resultados.

No exercício de imputação de oito linhas (`resultado.xlsx`), as duas quantidades de produtos ausentes são preenchidas com a média arredondada das quantidades observadas: 25 unidades cada. As quantidades são armazenadas como números inteiros, e um indicador booleano identifica os valores imputados. A receita original permanece inalterada, sem ser recalculada a partir das quantidades imputadas.

O CSV de vendas simuladas de 40 linhas tem suas próprias verificações de receita. O notebook 05 também verifica as dimensões e transformações de matrizes, os nomes das abas do Excel, o saldo ilustrativo de movimentações (2.340) e as duas quantidades imputadas.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Verifique o ambiente Python ativo:

```bash
python -m pip check
```

Em uma cópia de trabalho isolada, selecione o kernel correto no JupyterLab e escolha **Restart Kernel → Run All Cells**. Inspecione as asserções, tabelas, gráficos e arquivos exportados conforme o notebook.

</details>

> [!CAUTION]
> Os exemplos e arquivos exportados são ilustrativos, não registros financeiros ou de vendas reais. Os resultados podem depender das versões dos pacotes e da interface utilizada.
