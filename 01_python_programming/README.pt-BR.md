<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Programação Python

*Dos fundamentos de Python à análise de dados e orientação a objetos.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Esta área desenvolve habilidades de programação Python para ciência de dados, partindo da sintaxe básica, coleções e controle de fluxo até funções reutilizáveis, operações vetorizadas com NumPy, gráficos com Matplotlib, preparação de dados com pandas e orientação a objetos. Os exemplos conectam esses conceitos a tarefas práticas, como leitura de CSV e Excel, transformação de tabelas e tratamento de valores ausentes.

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
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente e selecione o kernel correto.
> 2. Estude os fundamentos, as coleções e as funções; teste funções com casos-limite.
> 3. Explore eixos e vetorização no NumPy e compare os gráficos produzidos com Matplotlib.
> 4. Pratique junções com pandas e processamento de CSV/Excel, conferindo os resultados gerados.
> 5. Implemente classes e teste suas invariantes; consulte os Guias Técnicos para revisar cada tópico.

#### Conjuntos de Dados

Nenhum conjunto de dados externo é necessário. O notebook 05 cria seus próprios dados ilustrativos para os exercícios de leitura de arquivos e transformação.

<details>
<summary><strong>Resultados Gerados</strong></summary>

O notebook 05 cria arquivos CSV/Excel intermediários em um diretório temporário, valida-os e exporta os dez arquivos definitivos de demonstração em **Exportação de resultados**. Uma nova exportação valida o lote preparado antes de substituir esses arquivos; utilize uma cópia de trabalho isolada. Se a promoção falhar, a rotina de exportação tenta restaurar o diretório anterior de resultados. O exercício de imputação de oito linhas é independente do CSV de vendas simuladas de 40 linhas. O notebook 04 exibe as figuras do Matplotlib no próprio notebook, sem exportar imagens separadas.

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

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

```text
01_python_programming/
├── 01_fundamentos_python.ipynb
├── 02_listas_tuplas_e_lacos.ipynb
├── 03_dicionarios_e_funcoes.ipynb
├── 04_numpy_e_matplotlib.ipynb
├── 05_pandas.ipynb
├── 06_classes_e_objetos.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── outputs/
│   ├── cidades_ponto_virgula.csv
│   ├── matriz_numerica.csv
│   ├── matriz_transformada.csv
│   ├── movimentacoes_financeiras.xlsx
│   ├── movimentacoes_tratadas.xlsx
│   ├── planilha_multiplas_abas.xlsx
│   ├── produtos_estoque.csv
│   ├── receitas_despesas.xlsx
│   ├── resultado.xlsx
│   └── vendas_simuladas.csv
└── reference_materials/
    ├── 01_fundamentos_python.pdf
    ├── 02_colecoes_e_lacos.pdf
    ├── 03_dicionarios_e_funcoes.pdf
    ├── 04_numpy.pdf
    ├── 05_matplotlib.pdf
    ├── 06_pandas.pdf
    └── 07_orientacao_a_objetos.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Think Python (3ª ed.) | Allen B. Downey | 2024 | [Online](https://allendowney.github.io/ThinkPython/) |
| Introduction to Scientific Programming with Python | Joakim Sundnes | 2020 | [PDF](../00_supplementary_resources/open_library/sundnes_2020_introduction_to_scientific_programming_with_python.pdf) · [Fonte](https://link.springer.com/book/10.1007/978-3-030-50356-7) |

Em um clone esparso que contém somente esta área, utilize a fonte online ou adicione `00_supplementary_resources` a partir da raiz do repositório para acessar o PDF local.

#### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Python Notes for Professionals | GoalKicker / Stack Overflow contributors | — | [Online](https://goalkicker.com/PythonBook/) |
| Annotated Algorithms in Python | Massimo Di Pierro | — | [Recursos](https://github.com/mdipierro/nlib) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

### Tecnologias Utilizadas

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/)
>
> Programação e automação

> [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/) · [`ipykernel`](https://ipykernel.readthedocs.io/)
>
> Desenvolvimento em notebooks

> [`NumPy`](https://numpy.org/doc/stable/) · [`pandas`](https://pandas.pydata.org/docs/)
>
> Análise de dados e computação numérica

> [`Matplotlib`](https://matplotlib.org/stable/)
>
> Visualização de dados

> [`openpyxl`](https://openpyxl.readthedocs.io/)
>
> Leitura e gravação de planilhas

> [!NOTE]
> As dependências diretas dos notebooks estão listadas em [`requirements.txt`](./requirements.txt). O JupyterLab está incluído nos requisitos. Ferramentas adicionais e requisitos de instalação são descritos em [Instalação e Configuração](#installation).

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
git sparse-checkout set 01_python_programming
cd 01_python_programming
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 01_python_programming
cd 01_python_programming
```

Se já clonou o repositório integralmente, basta acessar `01_python_programming`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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
python -m ipykernel install --user --name ds-01 --display-name "Data Science 01"
```

O ambiente básico não exige OpenCV, TensorFlow ou scikit-surprise. Mantenha as dependências de outras áreas em ambientes separados quando houver conflitos.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da validação histórica

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 6/6 reexecutados no JupyterLab local |
| Resultados gerados | **Aprovado** | 10/10 auditados (5 CSV, 5 Excel) |
| Comparação histórica | **Aprovado** | 9 arquivos analiticamente equivalentes; 1 mudança intencional em `resultado.xlsx` |
| Inspeção das saídas armazenadas | **Aprovado** | Nenhum caminho local sensível identificado na inspeção registrada |

*Validação registrada: 16/11/2026. Evidência histórica da versão anterior, não validação dos notebooks revisados.*

Os notebooks publicados contêm registros de execução para os seis notebooks (201 células de código), sem saídas de erro armazenadas. Esses registros não constituem uma nova execução independente da revisão atual.

Os metadados dos notebooks publicados registram Python 3.14.4. As versões dos pacotes não estão integralmente fixadas; instalações podem resolver versões diferentes. Esses metadados não estabelecem uma versão mínima do Python nem garantem compatibilidade.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A auditoria anterior verificou a estrutura dos arquivos, os cálculos e a consistência com os resultados anteriormente versionados. Em `resultado.xlsx`, as quantidades de produtos imputadas são inteiras e um indicador booleano distingue os valores imputados das observações. No exercício de imputação de oito linhas, as duas quantidades ausentes são preenchidas pela média observada arredondada (25 unidades cada). A receita original permanece inalterada e não é recalculada a partir das quantidades imputadas. O exercício é independente do CSV de vendas simuladas de 40 linhas, cujos cálculos de receita são verificados separadamente. O notebook 05 também verifica dimensões e transformações de matrizes, cálculos de receita de vendas, nomes das abas do Excel, saldo ilustrativo de movimentações (2.340) e as duas quantidades imputadas.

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
