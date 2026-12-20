<a id="readme-top"></a>

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<div align="center">

# Estatística

*Probabilidade, inferência estatística, testes de hipóteses e modelagem.*

</div>

<div align="center">

[Visão Geral](#overview) · [Conteúdo](#contents) · [Biblioteca Aberta](#open-library) · [Tecnologias](#technologies)  
[Instalação](#installation) · [Validação](#validation) · [Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Desenvolva o raciocínio estatístico desde a organização de dados e as medidas descritivas até probabilidade, amostragem, intervalos de confiança, testes de hipóteses e inferência bayesiana. Os notebooks relacionam simulações e métodos analíticos a pressupostos, incerteza e interpretação, incluindo correlação, regressão e modelos de Poisson e logísticos.

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Fundamentos e Organização de Dados](./01_fundamentos_e_organizacao_de_dados.ipynb) | [PDF](./reference_materials/01_fundamentos_e_organizacao_de_dados.pdf) |
| [02 - Estatística Descritiva e Dispersão](./02_estatistica_descritiva_e_dispersao.ipynb) | [PDF](./reference_materials/02_estatistica_descritiva_e_dispersao.pdf) |
| [03 - Correlação e Relações entre Variáveis](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [PDF](./reference_materials/03_correlacao_e_relacoes_entre_variaveis.pdf) |
| [04 - Amostragem e Experimentos](./04_amostragem_e_experimentos.ipynb) | [PDF](./reference_materials/04_amostragem_e_experimentos.pdf) |
| [05 - Fundamentos de Probabilidade](./05_fundamentos_de_probabilidade.ipynb) | [PDF](./reference_materials/05_fundamentos_de_probabilidade.pdf) |
| [06 - Distribuições de Probabilidade](./06_distribuicoes_de_probabilidade.ipynb) | [PDF](./reference_materials/06_distribuicoes_de_probabilidade.pdf) |
| [07 - Inferência e Intervalos de Confiança](./07_inferencia_e_intervalos_de_confianca.ipynb) | [Guia](./reference_materials/07_inferencia_e_intervalos_de_confianca.pdf) · [Tabela t de Student](./reference_materials/tabela_t.pdf) — fonte e direitos de redistribuição em revisão. |
| [08 - Testes de Hipóteses](./08_testes_de_hipoteses.ipynb) | [PDF](./reference_materials/08_testes_de_hipoteses.pdf) |
| [09 - Inferência Bayesiana](./09_inferencia_bayesiana.ipynb) | [PDF](./reference_materials/09_inferencia_bayesiana.pdf) |
| [10 - Modelos Estatísticos Avançados](./10_modelos_estatisticos_avancados.ipynb) | [PDF](./reference_materials/10_modelos_estatisticos_avancados.pdf) |

> [!TIP]
> **Percurso de Aprendizagem Recomendado**
>
> 1. Configure o ambiente Python e confira o kernel; consulte os guias durante o estudo.
> 2. Resuma os dados e examine dispersão e relações sem confundir correlação com causalidade.
> 3. Simule amostragens e distribuições de probabilidade; compare resultados empíricos com expectativas teóricas.
> 4. Construa intervalos de confiança, realize testes e diferencie significância estatística de relevância prática; considere tamanhos de efeito e multiplicidade quando pertinentes.
> 5. Varie as distribuições a priori e examine os pressupostos dos modelos; compare AIC apenas entre modelos com a mesma resposta, mesmas observações e verossimilhanças comparáveis.

<a id="dataset-provenance"></a>

#### Conjuntos de Dados

A pasta `datasets/` contém dois CSVs de entrada utilizados pelos notebooks e um CSV histórico arquivado para comparação de proveniência. A documentação dos datasets **não comprova autoria, integridade em relação à fonte ou autorização para redistribuição** quando faltam evidências.

| Arquivo versionado | Registros | Notebooks | Evidências de origem e limitações |
|---|---:|---|---|
| [`candidatos_sinteticos.csv`](./datasets/candidatos_sinteticos.csv) | 24 registros fictícios | 01 e 02 | Base sintética independente, construída por regras aritméticas determinísticas, sem dados históricos. Não representa pessoas ou populações reais. |
| [`tx_desocupacao_estados_br_original.csv`](./datasets/tx_desocupacao_estados_br_original.csv) | 27 unidades da Federação | Arquivo histórico; não lido pelo notebook 02 atual | Taxas estaduais selecionadas coincidem com as explicitamente informadas para o **2º trimestre de 2020** na notícia da [PNAD Contínua do IBGE](https://agenciadenoticias.ibge.gov.br/agencia-noticias/2012-agencia-de-noticias/noticias/28700-desemprego-avanca-em-11-estados-no-2-trimestre-amapa-e-para-tem-queda). A comparação integral com a tabela oficial, a cadeia de custódia e a autorização de redistribuição permanecem sem verificação nesta auditoria. |
| [`tx_desocupacao_estados_br.csv`](./datasets/tx_desocupacao_estados_br.csv) | 27 unidades da Federação | 02 | Cópia normalizada do arquivo anterior: removidos BOM UTF-8 e espaços excedentes, separador alterado de ponto e vírgula para vírgula; taxas históricas preservadas. |

O resumo de desocupação descreve a distribuição das taxas entre 27 unidades da Federação. Sua média simples (aproximadamente 13,44%) não é a taxa nacional de desocupação, cuja agregação exige os denominadores pertinentes da força de trabalho.

<details>
<summary><strong>Resultados Gerados</strong></summary>

As seções finais de exportação gravam 24 tabelas CSV e 15 figuras PNG. Na comparação histórica, `10_comparacao_modelos.csv` recebeu uma correção científica. Nesta revisão, sete outputs dos notebooks 01–02 foram regenerados com a base sintética independente; o resultado de desocupação e os demais arquivos foram preservados. Consulte a [pasta de resultados](./outputs/).

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_escolaridade_barras.png`](./outputs/01_escolaridade_barras.png) | PNG |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_escolaridade_pareto.csv`](./outputs/01_escolaridade_pareto.csv) | CSV |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_escolaridade_por_sexo.csv`](./outputs/01_escolaridade_por_sexo.csv) | CSV |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_frequencia_sexo.csv`](./outputs/01_frequencia_sexo.csv) | CSV |
| [01](./01_fundamentos_e_organizacao_de_dados.ipynb) | [`01_histograma_idades.png`](./outputs/01_histograma_idades.png) | PNG |
| [02](./02_estatistica_descritiva_e_dispersao.ipynb) | [`02_histograma_boxplot_idades.png`](./outputs/02_histograma_boxplot_idades.png) | PNG |
| [02](./02_estatistica_descritiva_e_dispersao.ipynb) | [`02_resumo_idades.csv`](./outputs/02_resumo_idades.csv) | CSV |
| [02](./02_estatistica_descritiva_e_dispersao.ipynb) | [`02_resumo_taxas_desocupacao.csv`](./outputs/02_resumo_taxas_desocupacao.csv) | CSV |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_ajuste_linear.csv`](./outputs/03_ajuste_linear.csv) | CSV |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_ajuste_linear.png`](./outputs/03_ajuste_linear.png) | PNG |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_correlacao_por_grupo.csv`](./outputs/03_correlacao_por_grupo.csv) | CSV |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_dados_sinteticos_correlacao.csv`](./outputs/03_dados_sinteticos_correlacao.csv) | CSV |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_dispersao_linear.png`](./outputs/03_dispersao_linear.png) | PNG |
| [03](./03_correlacao_e_relacoes_entre_variaveis.ipynb) | [`03_relacao_mono_nao_linear.png`](./outputs/03_relacao_mono_nao_linear.png) | PNG |
| [04](./04_amostragem_e_experimentos.ipynb) | [`04_comparativo_amostragem.csv`](./outputs/04_comparativo_amostragem.csv) | CSV |
| [04](./04_amostragem_e_experimentos.ipynb) | [`04_resumo_experimento.csv`](./outputs/04_resumo_experimento.csv) | CSV |
| [05](./05_fundamentos_de_probabilidade.ipynb) | [`05_exemplo_bayes.csv`](./outputs/05_exemplo_bayes.csv) | CSV |
| [05](./05_fundamentos_de_probabilidade.ipynb) | [`05_frequencia_acumulada_dado.png`](./outputs/05_frequencia_acumulada_dado.png) | PNG |
| [05](./05_fundamentos_de_probabilidade.ipynb) | [`05_probabilidades_eventos.csv`](./outputs/05_probabilidades_eventos.csv) | CSV |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_binomial.png`](./outputs/06_binomial.png) | PNG |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_lei_grandes_numeros.csv`](./outputs/06_lei_grandes_numeros.csv) | CSV |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_lei_grandes_numeros.png`](./outputs/06_lei_grandes_numeros.png) | PNG |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_normal.png`](./outputs/06_normal.png) | PNG |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_poisson.png`](./outputs/06_poisson.png) | PNG |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_probabilidades_modelos.csv`](./outputs/06_probabilidades_modelos.csv) | CSV |
| [06](./06_distribuicoes_de_probabilidade.ipynb) | [`06_teorema_central_limite.png`](./outputs/06_teorema_central_limite.png) | PNG |
| [07](./07_inferencia_e_intervalos_de_confianca.ipynb) | [`07_distribuicao_bootstrap.png`](./outputs/07_distribuicao_bootstrap.png) | PNG |
| [07](./07_inferencia_e_intervalos_de_confianca.ipynb) | [`07_medias_bootstrap.csv`](./outputs/07_medias_bootstrap.csv) | CSV |
| [07](./07_inferencia_e_intervalos_de_confianca.ipynb) | [`07_resumo_intervalos.csv`](./outputs/07_resumo_intervalos.csv) | CSV |
| [08](./08_testes_de_hipoteses.ipynb) | [`08_correcao_multiplos_testes.csv`](./outputs/08_correcao_multiplos_testes.csv) | CSV |
| [08](./08_testes_de_hipoteses.ipynb) | [`08_frequencias_esperadas.csv`](./outputs/08_frequencias_esperadas.csv) | CSV |
| [08](./08_testes_de_hipoteses.ipynb) | [`08_resumo_testes.csv`](./outputs/08_resumo_testes.csv) | CSV |
| [08](./08_testes_de_hipoteses.ipynb) | [`08_tabela_contingencia_observada.csv`](./outputs/08_tabela_contingencia_observada.csv) | CSV |
| [09](./09_inferencia_bayesiana.ipynb) | [`09_comparacao_posterior.csv`](./outputs/09_comparacao_posterior.csv) | CSV |
| [09](./09_inferencia_bayesiana.ipynb) | [`09_prior_posterior_beta.png`](./outputs/09_prior_posterior_beta.png) | PNG |
| [09](./09_inferencia_bayesiana.ipynb) | [`09_sensibilidade_prior.csv`](./outputs/09_sensibilidade_prior.csv) | CSV |
| [10](./10_modelos_estatisticos_avancados.ipynb) | [`10_comparacao_modelos.csv`](./outputs/10_comparacao_modelos.csv) | CSV |
| [10](./10_modelos_estatisticos_avancados.ipynb) | [`10_diagnostico_poisson.csv`](./outputs/10_diagnostico_poisson.csv) | CSV |
| [10](./10_modelos_estatisticos_avancados.ipynb) | [`10_diagnostico_residuos_poisson.png`](./outputs/10_diagnostico_residuos_poisson.png) | PNG |

</details>

<details>
<summary><strong>Estrutura de Diretórios</strong></summary>

```text
03_statistics/
├── 01_fundamentos_e_organizacao_de_dados.ipynb
├── 02_estatistica_descritiva_e_dispersao.ipynb
├── 03_correlacao_e_relacoes_entre_variaveis.ipynb
├── 04_amostragem_e_experimentos.ipynb
├── 05_fundamentos_de_probabilidade.ipynb
├── 06_distribuicoes_de_probabilidade.ipynb
├── 07_inferencia_e_intervalos_de_confianca.ipynb
├── 08_testes_de_hipoteses.ipynb
├── 09_inferencia_bayesiana.ipynb
├── 10_modelos_estatisticos_avancados.ipynb
├── README.md
├── README.pt-BR.md
├── requirements.txt
├── datasets/
│   ├── candidatos_sinteticos.csv
│   ├── tx_desocupacao_estados_br.csv
│   └── tx_desocupacao_estados_br_original.csv
├── outputs/
│   ├── 01_escolaridade_barras.png
│   ├── 01_escolaridade_pareto.csv
│   ├── 01_escolaridade_por_sexo.csv
│   ├── 01_frequencia_sexo.csv
│   ├── 01_histograma_idades.png
│   ├── 02_histograma_boxplot_idades.png
│   ├── 02_resumo_idades.csv
│   ├── 02_resumo_taxas_desocupacao.csv
│   ├── 03_ajuste_linear.csv
│   ├── 03_ajuste_linear.png
│   ├── 03_correlacao_por_grupo.csv
│   ├── 03_dados_sinteticos_correlacao.csv
│   ├── 03_dispersao_linear.png
│   ├── 03_relacao_mono_nao_linear.png
│   ├── 04_comparativo_amostragem.csv
│   ├── 04_resumo_experimento.csv
│   ├── 05_exemplo_bayes.csv
│   ├── 05_frequencia_acumulada_dado.png
│   ├── 05_probabilidades_eventos.csv
│   ├── 06_binomial.png
│   ├── 06_lei_grandes_numeros.csv
│   ├── 06_lei_grandes_numeros.png
│   ├── 06_normal.png
│   ├── 06_poisson.png
│   ├── 06_probabilidades_modelos.csv
│   ├── 06_teorema_central_limite.png
│   ├── 07_distribuicao_bootstrap.png
│   ├── 07_medias_bootstrap.csv
│   ├── 07_resumo_intervalos.csv
│   ├── 08_correcao_multiplos_testes.csv
│   ├── 08_frequencias_esperadas.csv
│   ├── 08_resumo_testes.csv
│   ├── 08_tabela_contingencia_observada.csv
│   ├── 09_comparacao_posterior.csv
│   ├── 09_prior_posterior_beta.png
│   ├── 09_sensibilidade_prior.csv
│   ├── 10_comparacao_modelos.csv
│   ├── 10_diagnostico_poisson.csv
│   └── 10_diagnostico_residuos_poisson.png
└── reference_materials/
    ├── 01_fundamentos_e_organizacao_de_dados.pdf
    ├── 02_estatistica_descritiva_e_dispersao.pdf
    ├── 03_correlacao_e_relacoes_entre_variaveis.pdf
    ├── 04_amostragem_e_experimentos.pdf
    ├── 05_fundamentos_de_probabilidade.pdf
    ├── 06_distribuicoes_de_probabilidade.pdf
    ├── 07_inferencia_e_intervalos_de_confianca.pdf
    ├── 08_testes_de_hipoteses.pdf
    ├── 09_inferencia_bayesiana.pdf
    ├── 10_modelos_estatisticos_avancados.pdf
    └── tabela_t.pdf
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="open-library"></a>

### Biblioteca Aberta

#### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| OpenIntro Statistics (4ª ed.) | Diez, Çetinkaya-Rundel & Barr | 2019 | [Online](https://www.openintro.org/book/os/index.php) |
| Think Stats (3ª ed.) | Allen B. Downey | 2025 | [Online](https://allendowney.github.io/ThinkStats/) |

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

> [`NumPy`](https://numpy.org/doc/stable/) · [`pandas`](https://pandas.pydata.org/docs/)
>
> Computação numérica e análise de dados

> [`SciPy`](https://docs.scipy.org/doc/scipy/) · [`Statsmodels`](https://www.statsmodels.org/stable/)
>
> Inferência e modelagem estatística

> [`Matplotlib`](https://matplotlib.org/stable/) · [`Pillow`](https://pillow.readthedocs.io/)
>
> Visualização de dados e verificações de integridade de PNG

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
git sparse-checkout set 03_statistics
cd 03_statistics
```

Se já utiliza Sparse Checkout, execute a partir da raiz do repositório para adicionar esta área sem remover as anteriores:

```bash
git sparse-checkout add 03_statistics
cd 03_statistics
```

Se já clonou o repositório integralmente, basta acessar `03_statistics`. No Sparse Checkout, os arquivos de outras disciplinas não são disponibilizados localmente até que sejam adicionadas; consulte as referências cruzadas no GitHub quando necessário. Não repita o `git clone`.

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
python -m ipykernel install --user --name ds-03 --display-name "Data Science 03"
```

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="validation"></a>

### Testes e Validação

#### Resultados históricos da validação

Os resultados históricos abaixo antecedem as revisões atuais. Reexecute os dez notebooks para regenerar os outputs; a execução e os controles científicos atuais devem ser confirmados separadamente. A exportação valida nomes, estrutura CSV e integridade PNG antes da promoção; a restauração cobre falhas ordinárias de substituição, não atomicidade do lote ou interrupção abrupta. As amostras simples e intencionalmente seletiva são ambas sem reposição; o exemplo estratificado compara médias não ponderadas e ponderadas pelas proporções populacionais. Alguns CSVs explicitam eventos, contrastes, parâmetros de simulação e grupos de modelos comparáveis.

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 10/10 reexecutados localmente no JupyterLab |
| Resultados CSV | **Aprovado** | 23 equivalentes à referência; 1 correção científica intencional |
| Figuras PNG | **Aprovado** | 15/15 aprovadas na conferência de arquivos |
| Verificações do repositório | **Aprovado** | `git diff --check`; nenhum caminho pessoal encontrado na sanitização |

*Validação registrada: 16/11/2026. Evidência histórica, não uma nova auditoria de execução.*

**Revisão complementar de 13/12/2026:** 19 células selecionadas de 01–02 e duas células auxiliares executadas sem stderr ou erros; sete arquivos regenerados. Os outputs independentes, incluindo PNAD, foram preservados. As células finais de exportação não foram reexecutadas e não houve nova execução integral dos notebooks.

Os notebooks publicados contêm 111 contadores de execução não nulos em 113 células de código e nenhuma saída de erro armazenada. As células finais de exportação dos notebooks 01 e 02 não possuem contador de execução registrado. Essa evidência estática não comprova nova execução integral nem validação de todas as saídas atuais.

Os metadados dos notebooks registram Python 3.14.4. Os limites mínimos das dependências não constituem um ambiente com versões fixadas, e a versão registrada de Python não é requisito mínimo nem garantia de compatibilidade.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A correção registrada acrescenta `tipo_resposta` a `10_comparacao_modelos.csv`. Valores de AIC de respostas de contagem e binárias não devem formar um ranking único. A revisão de proveniência de 17/11 está documentada em [Conjuntos de Dados](#dataset-provenance); a ressalva histórica no notebook 02 permanece inalterada.

Compare AIC apenas entre modelos ajustados à mesma resposta e às mesmas observações, com verossimilhanças comparáveis. O exemplo binomial negativo fixa alfa em 1,0; não se trata de uma comparação com parâmetro de dispersão estimado. O modelo logístico pertence a um grupo de resposta separado. Um AIC menor não comprova desempenho fora da amostra nem causalidade.

Intervalos de confiança frequentistas descrevem a cobertura de longo prazo sob o procedimento assumido; intervalos de credibilidade bayesianos descrevem probabilidade posterior condicionada ao modelo e à distribuição a priori. A simulação de cobertura do notebook 07 é independente da amostra de exemplo; o notebook 09 compara distribuições posteriores sintéticas assumidas.

Execute os notebooks a partir de `03_statistics/` e preserve os CSVs em `datasets/`. Os exemplos escrevem os resultados gerados em `outputs/`; não sobrescreva os dados de entrada. Os hashes abaixo identificam a **cópia arquivada local conferida nesta documentação**, não são hashes oficiais das fontes.

| Arquivo de entrada local | SHA-256 dos bytes arquivados |
|---|---|
| `candidatos_sinteticos.csv` | `c6e249a3d335de0cd93e4721d1b96c689dc390917491432e1b4d28c266ae3c61` |
| `tx_desocupacao_estados_br_original.csv` | `1bbbec63b2b759efa1ce770dfafe4bdb672df71becbbba95027f77d72c665d59` |
| `tx_desocupacao_estados_br.csv` | `420d3f7f077f74dab0470fdc6f9d2b4d67f1e0152bb018781bab9d6c6eb692d0` |

Os direitos de origem e as limitações metodológicas prevalecem sobre a facilidade de acesso. Consulte o [escopo da licença de conteúdo](https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0).

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente Python ativo:

```bash
python -m pip check
```

Em uma cópia de trabalho isolada, inicie o JupyterLab em `03_statistics/`, selecione o kernel apropriado e utilize **Restart Kernel → Run All Cells**. Inspecione as asserções, tabelas, gráficos e arquivos exportados. Preserve separadamente as entradas arquivadas e os resultados publicados.

</details>

> [!CAUTION]
> Os candidatos atuais são inteiramente fictícios; a proveniência e os direitos da base histórica permanecem indefinidos. Não interprete as taxas do IBGE do 2º trimestre de 2020 como atuais. Compare modelos apenas com respostas e verossimilhanças compatíveis. Consulte as condições de uso em Licença.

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

<details>
<summary><strong>Direitos de Uso dos Datasets</strong></summary>

- Os CSVs históricos **já estavam publicados** antes desta revisão. Este documento **não autoriza de forma independente a redistribuição** de conteúdos de terceiros nem aplica MIT ou CC BY-NC do repositório a dados externos.
- **Registros de candidatos:** a base sintética independente substitui a dependência histórica na revisão publicada. A origem e os direitos da base anterior continuam sem comprovação; sua preservação privada e a eventual presença no histórico Git não equivalem a autorização de redistribuição.
- Sexo, idade, escolaridade e histórico de empregos são usados apenas como **variáveis ilustrativas**, sem inferência sobre populações reais. Os dados não sustentam afirmações sobre indivíduos identificáveis.
- As taxas do IBGE correspondem ao **2º trimestre de 2020**, não ao desemprego atual. A referência sustenta comparabilidade numérica histórica, mas não uma cadeia de proveniência ininterrupta nem a licença de qualquer arquivo derivado.

</details>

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
