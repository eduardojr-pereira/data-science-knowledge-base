<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Análise e Visualização de Dados

*Análise exploratória, ETL, séries temporais e visualização interativa.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Esta área aborda o fluxo analítico, da análise exploratória e ETL (extração, transformação e carga) até agrupamentos comparativos, séries temporais, interpretação visual e gráficos interativos. Com dados sintéticos de vendas, reclamações e clima, os notebooks demonstram preparação de dados, comparações criteriosas e comunicação de resultados por meio de visualizações estáticas e interativas.

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Análise Exploratória de Dados](./01_analise_exploratoria_de_dados.ipynb) | [PDF](./reference_materials/01_analise_exploratoria_de_dados.pdf) |
| [02 - ETL e Preparação de Dados](./02_etl_e_preparacao_de_dados.ipynb) | [PDF](./reference_materials/02_etl_e_preparacao_de_dados.pdf) |
| [03 - Agrupamentos e Análise Comparativa](./03_agrupamentos_e_analise_comparativa.ipynb) | [PDF](./reference_materials/03_agrupamentos_e_analise_comparativa.pdf) |
| [04 - Análise de Séries Temporais](./04_analise_de_series_temporais.ipynb) | [PDF](./reference_materials/04_analise_de_series_temporais.pdf) |
| [05 - Visualização com Matplotlib e Seaborn](./05_visualizacao_com_matplotlib_e_seaborn.ipynb) | [PDF](./reference_materials/05_visualizacao_com_matplotlib_e_seaborn.pdf) |
| [06 - Análises Práticas e Interpretação](./06_analises_praticas_e_interpretacao.ipynb) | [PDF](./reference_materials/06_analises_praticas_e_interpretacao.pdf) |
| [07 - Visualização Interativa com Plotly e Bokeh](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [PDF](./reference_materials/07_visualizacao_interativa_com_plotly_e_bokeh.pdf) |

> [!TIP]
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente e execute os notebooks em sequência.
> 2. Inspecione os dados, as duplicatas e os valores ausentes antes de aplicar ETL.
> 3. Varie os níveis de agrupamento e os filtros; confira os denominadores das comparações.
> 4. Explore padrões temporais e compare as formas de representação visual estática.
> 5. Interprete as análises práticas e compare os gráficos interativos; consulte os guias a cada etapa.

#### Conjuntos de Dados

Os quatro CSVs de entrada estão em `datasets/`. São ilustrativos, não observações empíricas; as contagens abaixo correspondem às linhas dos arquivos brutos, antes da limpeza. A execução dos notebooks preserva essas entradas.

| Conjunto de dados | Registros | Finalidade |
| --- | :---: | --- |
| [clima_sintetico.csv](./datasets/clima_sintetico.csv) | 180 | Indicadores climáticos |
| [reclamacoes_sinteticas.csv](./datasets/reclamacoes_sinteticas.csv) | 160 | Reclamações e tempos de resposta |
| [regioes_exemplo.csv](./datasets/regioes_exemplo.csv) | 4 | Referência e metas regionais |
| [vendas_exemplo.csv](./datasets/vendas_exemplo.csv) | 49 | Transações de vendas ilustrativas |

O exercício de ETL remove uma duplicata exata sob hipótese didática documentada (49 registros brutos → 48). A região ausente é preservada em uma categoria não informada; um preço unitário ausente torna a respectiva receita desconhecida, não zero. Os resumos apresentam, portanto, receita conhecida, não receita total completa.

<details>
<summary><strong>Resultados Gerados</strong></summary>

Os dez resultados definitivos são exportados nos respectivos notebooks. Os HTMLs `iframe` do Plotly em `outputs/iframe_figures/` são arquivos auxiliares de renderização e não integram esse conjunto de resultados.

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [02](./02_etl_e_preparacao_de_dados.ipynb) | [Receita conhecida mensal](./outputs/receita_mensal.csv) | CSV |
| [02](./02_etl_e_preparacao_de_dados.ipynb) | [Resumo por região](./outputs/resumo_por_regiao.csv) | CSV |
| [02](./02_etl_e_preparacao_de_dados.ipynb) | [Auditoria de ETL](./outputs/auditoria_v2.csv) | CSV |
| [05](./05_visualizacao_com_matplotlib_e_seaborn.ipynb) | [Temperatura diária](./outputs/temperatura_diaria.png) | PNG |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Gráfico interativo de receita conhecida](./outputs/receita_interativa.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Painel comparativo](./outputs/painel_comparativo.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Gráfico de produtos com Bokeh](./outputs/bokeh_produtos.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Gráfico interativo com Bokeh](./outputs/bokeh_interativo.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Gráfico de produtos com Altair](./outputs/altair_produtos.html) | HTML |
| [07](./07_visualizacao_interativa_com_plotly_e_bokeh.ipynb) | [Gráfico Plotly (CDN)](./outputs/grafico_v2_cdn.html) | HTML |

Os dois gráficos independentes do Plotly e as duas exportações Bokeh incorporam seus recursos JavaScript. O arquivo `grafico_v2_cdn.html` exige acesso à internet; a exportação Altair exige acesso à internet para Vega, Vega-Lite e Vega-Embed. Os exemplos geográficos em iframe também exigem geometrias TopoJSON remotas. Abra os HTMLs baixados em um navegador, em vez de depender da prévia do GitHub.

Oito arquivos HTML auxiliares estão atualmente versionados e são referenciados pelas saídas salvas do notebook. Preserve seus caminhos relativos; reexecutar as células correspondentes regenera esses arquivos. Se uma visualização incorporada falhar, abra o HTML correspondente baixado em um navegador. JavaScript incorporado não garante renderização offline dos mapas geográficos.

A exibição do Bokeh no notebook é opcional no primeiro exemplo: descomente `output_notebook()` e `show(p)` se desejar testá-la no JupyterLab. Como alternativa, abra o HTML exportado após executar a seção de exportação.

</details>

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

```text
02_data_analysis_visualization/
├── 01_analise_exploratoria_de_dados.ipynb
├── 02_etl_e_preparacao_de_dados.ipynb
├── 03_agrupamentos_e_analise_comparativa.ipynb
├── 04_analise_de_series_temporais.ipynb
├── 05_visualizacao_com_matplotlib_e_seaborn.ipynb
├── 06_analises_praticas_e_interpretacao.ipynb
├── 07_visualizacao_interativa_com_plotly_e_bokeh.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   ├── clima_sintetico.csv
│   ├── reclamacoes_sinteticas.csv
│   ├── regioes_exemplo.csv
│   └── vendas_exemplo.csv
├── outputs/
│   ├── altair_produtos.html
│   ├── auditoria_v2.csv
│   ├── bokeh_interativo.html
│   ├── bokeh_produtos.html
│   ├── grafico_v2_cdn.html
│   ├── painel_comparativo.html
│   ├── receita_interativa.html
│   ├── receita_mensal.csv
│   ├── resumo_por_regiao.csv
│   ├── temperatura_diaria.png
│   └── iframe_figures/
│       ├── figure_13.html
│       ├── figure_17.html
│       ├── figure_2.html
│       ├── figure_3.html
│       ├── figure_5.html
│       ├── figure_6.html
│       ├── figure_7.html
│       └── figure_8.html
└── reference_materials/
    ├── 01_analise_exploratoria_de_dados.pdf
    ├── 02_etl_e_preparacao_de_dados.pdf
    ├── 03_agrupamentos_e_analise_comparativa.pdf
    ├── 04_analise_de_series_temporais.pdf
    ├── 05_visualizacao_com_matplotlib_e_seaborn.pdf
    ├── 06_analises_praticas_e_interpretacao.pdf
    └── 07_visualizacao_interativa_com_plotly_e_bokeh.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Python for Data Analysis (3ª ed.) | Wes McKinney | 2022 | [Online](https://wesmckinney.com/book/) |
| Fundamentals of Data Visualization | Claus O. Wilke | 2019 | [Online](https://clauswilke.com/dataviz/) |

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="technologies"></a>

### Tecnologias Utilizadas

> [`Python`](https://docs.python.org/3/) · [Python 3.14](https://docs.python.org/3.14/) · [`JupyterLab`](https://jupyterlab.readthedocs.io/en/stable/)
>
> Programação e desenvolvimento em notebooks

> [`pandas`](https://pandas.pydata.org/docs/) · [`NumPy`](https://numpy.org/doc/stable/)
>
> Preparação de dados e computação numérica

> [`Matplotlib`](https://matplotlib.org/stable/) · [`Seaborn`](https://seaborn.pydata.org/)
>
> Visualização estática e estatística

> [`Plotly`](https://plotly.com/python/) · [`Bokeh`](https://docs.bokeh.org/) · [`Altair`](https://altair-viz.github.io/)
>
> Visualização interativa e declarativa

> [`scikit-learn`](https://scikit-learn.org/stable/) · [`nbformat`](https://nbformat.readthedocs.io/)
>
> Dependências adicionais do ambiente

> [!NOTE]
> As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Ferramentas adicionais e requisitos de instalação são descritos em [Instalação e Configuração](#installation).
>
> O scikit-learn auxilia os exercícios complementares de ETL; Pillow valida as exportações PNG e IPython auxilia a exibição no notebook. ipykernel e nbformat dão suporte ao ambiente de notebooks.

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
git sparse-checkout set 02_data_analysis_visualization
cd 02_data_analysis_visualization
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 02_data_analysis_visualization
cd 02_data_analysis_visualization
```

Se já clonou o repositório integralmente, basta acessar `02_data_analysis_visualization`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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

**4. Selecione o ambiente e inicie o JupyterLab**

```bash
python -m jupyterlab
```

Selecione o kernel associado ao ambiente ativo e confira `sys.executable` no notebook. Inicie o JupyterLab na pasta da área para manter os caminhos relativos dos dados e saídas. Se precisar de um kernel nomeado, execute o comando opcional abaixo antes de iniciar o JupyterLab:

```bash
python -m ipykernel install --user --name ds-02 --display-name "Data Science 02"
```

Os requisitos especificam versões mínimas (e um limite superior para Altair), não um ambiente com versões travadas. Verifique novamente a compatibilidade se as versões dos pacotes mudarem.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

#### Resultados históricos da validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 7/7 reexecutados no JupyterLab (confirmado pelo autor) |
| Auditoria dos CSVs | **Aprovado** | 3/3 equivalentes à revisão anterior do Git |
| Verificação dos arquivos de imagem e HTML | **Aprovado** | Assinatura PNG e 6 HTMLs finais não vazios conferidos |
| Inspeção das saídas armazenadas | **Aprovado** | Nenhuma saída sensível detectada na auditoria registrada |
| Interatividade no navegador | **Pendente** | A validação dos arquivos não comprova o comportamento visual ou interativo em outro ambiente |

*Validação histórica registrada: 16/11/2026 (revisão anterior).*

#### Evidências posteriores de execução

Os notebooks publicados contêm contadores de execução nas 95 células de código dos sete notebooks, sem saídas de erro armazenadas. Os resultados de exportação salvos registram verificações de CSV, PNG e HTML. Renderização no navegador, segurança e comportamento interativo não são comprovados por esses registros e exigem verificação separada.

Os metadados dos notebooks publicados registram Python 3.14.4. Trata-se de um detalhe do ambiente registrado, não de um requisito mínimo de Python ou garantia de compatibilidade. Consulte os requisitos e as evidências de validação registradas ao reproduzir os exemplos.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A auditoria de resultados registrada verificou a equivalência dos CSVs, a assinatura do PNG e a existência e o conteúdo não vazio dos seis HTMLs definitivos. Os notebooks revisados conferem o conteúdo dos CSVs candidatos, decodificam o PNG e inspecionam a estrutura e as referências a scripts externos dos seis HTMLs candidatos antes da publicação. Renderização no navegador, comportamento interativo e segurança exigem verificação separada; as verificações estruturais dos arquivos não os comprovam.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Verifique o ambiente Python ativo:

```bash
python -m pip check
```

Em uma cópia de trabalho isolada, selecione o kernel correto no JupyterLab e escolha **Restart Kernel → Run All Cells**. Inspecione as asserções, tabelas, gráficos e arquivos exportados. Teste separadamente a renderização no navegador e os controles interativos, incluindo visualizações que dependem de rede. Reexecutar células de exportação pode substituir resultados existentes.

</details>

> [!CAUTION]
> Os conjuntos de dados são sintéticos. O Plotly exibe iframes HTML explícitos com nomes fixos em `outputs/iframe_figures/`; duas figuras da mesma célula não compartilham um arquivo. Isso não modifica o renderer global. Verifique o comportamento visual e interativo ao mudar de ambiente.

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
