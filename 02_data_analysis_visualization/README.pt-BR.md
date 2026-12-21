<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Análise e Visualização de Dados

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Análise exploratória, preparação de dados com ETL, análise comparativa, séries temporais e visualização estática e interativa.*

</div>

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
> **Roteiro de estudo**
>
> 1. Configure o ambiente e explore os notebooks em ordem, identificando valores ausentes e duplicados.
> 2. Prepare e transforme os dados por meio de extração, transformação e carga (ETL).
> 3. Compare grupos, filtros e critérios de agregação, conferindo os denominadores.
> 4. Investigue padrões temporais e explore diferentes tipos de gráficos estáticos.
> 5. Interprete os resultados, desenvolva e compare visualizações interativas. Consulte os guias técnicos a cada etapa.

#### Conjuntos de Dados e Resultados

Os quatro arquivos CSV em `datasets/` contêm dados sintéticos elaborados para fins didáticos. As contagens correspondem às linhas dos arquivos originais, antes do tratamento. A execução dos notebooks preserva esses arquivos.

| Conjunto de dados | Registros | Finalidade |
| --- | :---: | --- |
| [clima_sintetico.csv](./datasets/clima_sintetico.csv) | 180 | Indicadores climáticos |
| [reclamacoes_sinteticas.csv](./datasets/reclamacoes_sinteticas.csv) | 160 | Reclamações e tempos de resposta |
| [regioes_exemplo.csv](./datasets/regioes_exemplo.csv) | 4 | Referência e metas regionais |
| [vendas_exemplo.csv](./datasets/vendas_exemplo.csv) | 49 | Transações de vendas ilustrativas |

O exercício de ETL remove uma duplicata exata, conforme a hipótese didática documentada (49 registros passam a 48). Regiões ausentes permanecem em uma categoria não informada. Um preço unitário ausente significa que a respectiva receita é desconhecida, não zero; por isso, os resumos incluem apenas a receita conhecida.

<details>
<summary><strong>Resultados gerados</strong></summary>

Os notebooks exportam os dez arquivos abaixo. Os arquivos auxiliares de iframe do Plotly em `outputs/iframe_figures/` são usados para exibição e não fazem parte desse conjunto.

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

**Como visualizar os gráficos interativos**

- Abra os arquivos HTML baixados em um navegador, sem depender da prévia do GitHub.
- Os dois gráficos independentes do Plotly e as duas exportações do Bokeh incluem seus recursos JavaScript.
- O arquivo `grafico_v2_cdn.html` precisa de acesso à internet, assim como a exportação do Altair (Vega, Vega-Lite e Vega-Embed). Os iframes geográficos também dependem de geometrias TopoJSON remotas; JavaScript incorporado, por si só, não garante mapas offline.
- Oito arquivos HTML auxiliares versionados são referenciados pelas saídas salvas dos notebooks. Preserve seus caminhos relativos; reexecutar as células correspondentes regenera esses arquivos. O Plotly usa iframes HTML explícitos com nomes fixos em `outputs/iframe_figures/`: dois gráficos da mesma célula usam arquivos distintos, sem alterar o renderizador global. Se a exibição incorporada falhar, abra o HTML correspondente no navegador.
- Para testar a exibição opcional do Bokeh no primeiro exemplo, descomente `output_notebook()` e `show(p)` no JupyterLab. Como alternativa, abra o HTML após executar a seção de exportação.

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Python for Data Analysis (3ª ed.) | Wes McKinney | 2022 | [Online](https://wesmckinney.com/book/) |
| Fundamentals of Data Visualization | Claus O. Wilke | 2019 | [Online](https://clauswilke.com/dataviz/) |

<a id="rights"></a>

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/), [documentação 3.14](https://docs.python.org/3.14/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), IPython, ipykernel, [nbformat](https://nbformat.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Preparação de Dados | [scikit-learn](https://scikit-learn.org/stable/) |
| Visualização Estática | [Matplotlib](https://matplotlib.org/stable/), [Seaborn](https://seaborn.pydata.org/) |
| Visualização Interativa | [Plotly](https://plotly.com/python/), [Bokeh](https://docs.bokeh.org/), [Altair](https://altair-viz.github.io/) |
| Processamento de Imagens | Pillow |

As dependências Python estão listadas no arquivo [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para conhecer as demais ferramentas. O scikit-learn auxilia os exercícios complementares de ETL, e Pillow é usado na validação das exportações PNG.

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 02_data_analysis_visualization
cd 02_data_analysis_visualization
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 02_data_analysis_visualization
cd 02_data_analysis_visualization
```

**Clone completo.** Abra `02_data_analysis_visualization` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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

#### 4. Inicie o JupyterLab e confira o kernel

Se precisar de um kernel com nome próprio, registre-o antes de iniciar o JupyterLab.

```bash
python -m ipykernel install --user --name ds-02 --display-name "Data Science 02"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

Os requisitos especificam versões mínimas e um limite superior para o Altair, sem fixar todas as versões do ambiente. Verifique novamente a compatibilidade quando atualizar os pacotes.

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 7/7 reexecutados no JupyterLab (confirmado pelo autor) |
| Auditoria dos CSVs | **Aprovado** | 3/3 equivalentes à revisão anterior do Git |
| Verificação dos arquivos de imagem e HTML | **Aprovado** | Assinatura PNG e 6 HTMLs finais não vazios conferidos |
| Inspeção das saídas armazenadas | **Aprovado** | Nenhuma saída sensível detectada na auditoria registrada |
| Interatividade no navegador | **Pendente** | A validação dos arquivos não comprova o comportamento visual ou interativo em outro ambiente |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Registros de Execução dos Notebooks

Os sete notebooks publicados contêm registros de execução das 95 células de código, sem saídas de erro armazenadas. Os resultados de exportação salvos documentam verificações de CSV, PNG e HTML. Esses registros não constituem uma nova validação; renderização no navegador, segurança e interatividade exigem verificação separada.

Os metadados dos notebooks registram Python 3.14.4, mas isso não estabelece uma versão mínima do Python nem garante compatibilidade. Consulte os requisitos e as evidências de validação registradas ao reproduzir os exemplos.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A auditoria anterior verificou a equivalência dos CSVs, a assinatura do PNG e se os seis arquivos HTML finais existiam e continham dados. Antes da publicação dos resultados, os notebooks revisados conferem o conteúdo dos CSVs, decodificam o PNG e inspecionam a estrutura e as referências a scripts externos dos seis arquivos HTML. Essas verificações de arquivos não comprovam a renderização no navegador, a interatividade nem a segurança.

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
> Os conjuntos de dados são sintéticos. Verifique novamente a renderização no navegador e o comportamento interativo ao mudar de ambiente.
