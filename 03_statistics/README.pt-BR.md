<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Estatística

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Da estatística descritiva e probabilidade à inferência estatística, métodos bayesianos e modelagem estatística avançada.*

</div>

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
> **Roteiro de estudo**
>
> 1. Configure o Python e confira o kernel. Organize os dados e explore medidas descritivas, dispersão e relações entre variáveis, sem confundir correlação com causalidade.
> 2. Estude amostragem, experimentos e distribuições de probabilidade. Use simulações para comparar resultados empíricos e teóricos.
> 3. Construa intervalos de confiança e teste hipóteses. Diferencie significância estatística de relevância prática, considerando tamanhos de efeito e testes múltiplos quando pertinente.
> 4. Explore a inferência bayesiana e a influência das distribuições a priori.
> 5. Ajuste modelos estatísticos, incluindo regressões de Poisson e logística, e avalie seus pressupostos e limitações. Compare AIC apenas para a mesma resposta e as mesmas observações, com verossimilhanças comparáveis. Consulte os guias técnicos durante o estudo.

<a id="dataset-provenance"></a>

#### Conjuntos de Dados e Resultados

A pasta `datasets/` contém dois arquivos CSV utilizados pelos notebooks e um CSV histórico preservado como referência de proveniência. Quando faltam evidências, esta documentação **não comprova autoria, integridade em relação à fonte ou autorização para redistribuição**.

| Arquivo versionado | Registros | Notebooks | Evidências de origem e limitações |
|---|---:|---|---|
| [`candidatos_sinteticos.csv`](./datasets/candidatos_sinteticos.csv) | 24 registros fictícios | 01 e 02 | Base sintética independente, construída por regras aritméticas determinísticas, sem dados históricos. Não representa pessoas ou populações reais. |
| [`tx_desocupacao_estados_br_original.csv`](./datasets/tx_desocupacao_estados_br_original.csv) | 27 unidades da Federação | Arquivo histórico; não lido pelo notebook 02 atual | Taxas estaduais selecionadas coincidem com as explicitamente informadas para o **2º trimestre de 2020** na notícia da [PNAD Contínua do IBGE](https://agenciadenoticias.ibge.gov.br/agencia-noticias/2012-agencia-de-noticias/noticias/28700-desemprego-avanca-em-11-estados-no-2-trimestre-amapa-e-para-tem-queda). A comparação integral com a tabela oficial, a cadeia de custódia e a autorização de redistribuição permanecem sem verificação nesta auditoria. |
| [`tx_desocupacao_estados_br.csv`](./datasets/tx_desocupacao_estados_br.csv) | 27 unidades da Federação | 02 | Cópia normalizada do arquivo anterior: removidos BOM UTF-8 e espaços excedentes, separador alterado de ponto e vírgula para vírgula; taxas históricas preservadas. |

O resumo de desocupação descreve a distribuição das taxas entre 27 unidades da Federação. Sua média simples (aproximadamente 13,44%) não é a taxa nacional de desocupação, cuja agregação exige os denominadores pertinentes da força de trabalho.

<a id="rights"></a>

<details>
<summary><strong>Proveniência e direitos de uso dos dados</strong></summary>

- Os CSVs históricos **já estavam publicados** antes desta revisão. Este documento **não autoriza de forma independente a redistribuição** de conteúdos de terceiros nem aplica MIT ou CC BY-NC do repositório a dados externos.
- **Registros de candidatos:** a base sintética independente substitui a dependência histórica na revisão publicada. A origem e os direitos da base anterior continuam sem comprovação; sua preservação privada e a eventual presença no histórico Git não equivalem a autorização de redistribuição.
- Sexo, idade, escolaridade e histórico de empregos são usados apenas como **variáveis ilustrativas**, sem inferência sobre populações reais. Os dados não sustentam afirmações sobre indivíduos identificáveis.
- As taxas do IBGE correspondem ao **2º trimestre de 2020**, não ao desemprego atual. A referência sustenta comparabilidade numérica histórica, mas não uma cadeia de proveniência ininterrupta nem a licença de qualquer arquivo derivado.

Execute os notebooks a partir de `03_statistics/` e preserve os CSVs em `datasets/`. Os exemplos escrevem os resultados gerados em `outputs/`; não sobrescreva os dados de entrada. Os hashes abaixo identificam a **cópia arquivada local conferida nesta documentação**, não são hashes oficiais das fontes.

| Arquivo de entrada local | SHA-256 dos bytes arquivados |
|---|---|
| `candidatos_sinteticos.csv` | `c6e249a3d335de0cd93e4721d1b96c689dc390917491432e1b4d28c266ae3c61` |
| `tx_desocupacao_estados_br_original.csv` | `1bbbec63b2b759efa1ce770dfafe4bdb672df71becbbba95027f77d72c665d59` |
| `tx_desocupacao_estados_br.csv` | `420d3f7f077f74dab0470fdc6f9d2b4d67f1e0152bb018781bab9d6c6eb692d0` |

Os direitos de origem e as limitações metodológicas prevalecem sobre a facilidade de acesso. Consulte o [escopo da licença de conteúdo](../LICENSE.md#cc-by-nc-4-0-pt-br).

</details>

<details>
<summary><strong>Resultados gerados</strong></summary>

As seções de exportação dos notebooks geram 24 tabelas CSV e 15 figuras PNG. A comparação histórica registrou uma correção científica em `10_comparacao_modelos.csv`. Uma revisão pontual posterior regenerou sete arquivos dos notebooks 01–02 com a base sintética independente, preservando os resultados de desocupação e os demais arquivos. Consulte a [pasta de resultados](./outputs/).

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

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| OpenIntro Statistics (4ª ed.) | Diez, Çetinkaya-Rundel & Barr | 2019 | [Online](https://www.openintro.org/book/os/index.php) |
| Think Stats (3ª ed.) | Allen B. Downey | 2025 | [Online](https://allendowney.github.io/ThinkStats/) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Think Bayes (2ª ed.) | Allen B. Downey | 2021 | [Online](https://allendowney.github.io/ThinkBayes2/) |

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/), [documentação 3.14](https://docs.python.org/3.14/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Inferência e Modelagem Estatística | [SciPy](https://docs.scipy.org/doc/scipy/), [Statsmodels](https://www.statsmodels.org/stable/) |
| Visualização de Dados | [Matplotlib](https://matplotlib.org/stable/) |
| Processamento de Imagens | [Pillow](https://pillow.readthedocs.io/) |

As dependências Python estão listadas no arquivo [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para conhecer as demais ferramentas. Pillow é usado para verificar a integridade dos arquivos PNG.

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 03_statistics
cd 03_statistics
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 03_statistics
cd 03_statistics
```

**Clone completo.** Abra `03_statistics` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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
python -m ipykernel install --user --name ds-03 --display-name "Data Science 03"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da Validação

Os resultados abaixo se referem a uma revisão anterior. Reexecute os dez notebooks para regenerar os resultados e confira separadamente a execução e as verificações científicas da revisão atual.

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução dos notebooks | **Aprovado** | 10/10 reexecutados localmente no JupyterLab |
| Resultados CSV | **Aprovado** | 23 equivalentes à referência; 1 correção científica intencional |
| Figuras PNG | **Aprovado** | 15/15 aprovadas na conferência de arquivos |
| Verificações do repositório | **Aprovado** | `git diff --check`; nenhum caminho pessoal encontrado na sanitização |

*Validação registrada em 16/11/2026, em uma revisão anterior. Os resultados se aplicam somente àquela revisão.*

#### Registros de Execução dos Notebooks

**Revisão pontual de 13/12/2026:** 19 células selecionadas dos notebooks 01–02 e duas células auxiliares foram executadas sem mensagens na saída de erro (stderr) nem erros. Sete arquivos foram regenerados, e os resultados independentes, incluindo os da PNAD, foram preservados. As células finais de exportação não foram reexecutadas e não houve nova execução integral dos notebooks.

Os notebooks publicados contêm registros de execução em 111 das 113 células de código, sem saídas de erro armazenadas. As células finais de exportação dos notebooks 01 e 02 não têm contador de execução registrado. Esses registros não comprovam uma nova execução integral nem validam todos os resultados atuais.

Os metadados dos notebooks registram Python 3.14.4, mas isso não estabelece uma versão mínima do Python nem garante compatibilidade. As versões mínimas das dependências não fixam todas as versões do ambiente.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

**Comparação de modelos.** A correção registrada acrescenta `tipo_resposta` a `10_comparacao_modelos.csv`, evitando uma classificação única de valores de AIC para respostas de contagem e binárias. A revisão de proveniência de 17/11 está documentada em [Conjuntos de Dados e Resultados](#dataset-provenance); a ressalva histórica no notebook 02 permanece inalterada.

Compare AIC apenas entre modelos ajustados à mesma resposta e às mesmas observações, com verossimilhanças comparáveis. O exemplo binomial negativo fixa alfa em 1,0; não se trata de uma comparação com parâmetro de dispersão estimado. O modelo logístico pertence a um grupo de resposta separado. Um AIC menor não comprova desempenho fora da amostra nem causalidade.

**Inferência estatística.** Intervalos de confiança frequentistas descrevem a cobertura de longo prazo do procedimento assumido; intervalos de credibilidade bayesianos expressam a probabilidade posterior condicionada ao modelo e à distribuição a priori. A simulação de cobertura do notebook 07 é independente da amostra de exemplo; o notebook 09 compara distribuições posteriores sintéticas assumidas.

**Amostragem e experimentos.** As amostras simples e intencionalmente seletiva são ambas sem reposição. O exemplo estratificado compara médias não ponderadas e médias ponderadas pelas proporções populacionais. Alguns CSVs explicitam eventos, contrastes, parâmetros de simulação e grupos de modelos comparáveis.

**Validação da exportação.** A rotina confere nomes de arquivos, estrutura CSV e integridade PNG antes de substituir os resultados existentes. A restauração cobre falhas comuns de substituição, mas não garante uma substituição atômica de todo o lote nem protege contra interrupções abruptas.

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
> Os registros de candidatos são fictícios; a proveniência e os direitos da base histórica continuam sem comprovação. As taxas do IBGE se referem ao 2º trimestre de 2020, não ao presente. Compare modelos apenas para a mesma resposta, as mesmas observações e verossimilhanças comparáveis. Consulte as condições de uso dos dados acima.
