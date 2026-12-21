<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Sistemas de Recomendação

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

<a id="license"></a>

<a href="../LICENSE.md#mit-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a>&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;<a href="../LICENSE.md#cc-by-nc-4-0-pt-br"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a>

*Da filtragem baseada em conteúdo e da filtragem colaborativa aos modelos de fatores latentes, recomendação híbrida, rankings personalizados e avaliação.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Introdução e taxonomia de sistemas de recomendação](./01_introducao_taxonomia.ipynb) | [PDF](./reference_materials/01_introducao_taxonomia.pdf) |
| [02 - Dados de interação, feedback e exploração](./02_dados_interacoes.ipynb) | [PDF](./reference_materials/02_dados_interacoes.pdf) |
| [03 - Popularidade e modelos de referência](./03_popularidade_baselines.ipynb) | [PDF](./reference_materials/03_popularidade_baselines.pdf) |
| [04 - Filtragem baseada em conteúdo](./04_filtragem_conteudo.ipynb) | [PDF](./reference_materials/04_filtragem_conteudo.pdf) |
| [05 - Filtragem colaborativa baseada em usuários](./05_similaridade_usuarios.ipynb) | [PDF](./reference_materials/05_similaridade_usuarios.pdf) |
| [06 - Filtragem colaborativa baseada em itens](./06_similaridade_itens.ipynb) | [PDF](./reference_materials/06_similaridade_itens.pdf) |
| [07 - KNN e matrizes esparsas](./07_knn_matrizes_esparsas.ipynb) | [PDF](./reference_materials/07_knn_matrizes_esparsas.pdf) |
| [08 - Esparsidade, vieses e encolhimento da similaridade](./08_esparsidade_regularizacao.ipynb) | [PDF](./reference_materials/08_esparsidade_regularizacao.pdf) |
| [09 - Fatoração de matrizes e SVD](./09_svd_fatoracao.ipynb) | [PDF](./reference_materials/09_svd_fatoracao.pdf) |
| [10 - Predição de notas com feedback explícito](./10_feedback_explicito_modelo.ipynb) | [PDF](./reference_materials/10_feedback_explicito_modelo.pdf) |
| [11 - Avaliação de notas: MAE, RMSE e desenho experimental](./11_avaliacao_mae_rmse.ipynb) | [PDF](./reference_materials/11_avaliacao_mae_rmse.pdf) |
| [12 - Ranking Top-K e métricas offline](./12_metricas_ranking.ipynb) | [PDF](./reference_materials/12_metricas_ranking.pdf) |
| [13 - Partida a frio, diversidade e cobertura](./13_cold_start_diversidade.ipynb) | [PDF](./reference_materials/13_cold_start_diversidade.pdf) |
| [14 - Sistemas híbridos e reordenação](./14_sistemas_hibridos.ipynb) | [PDF](./reference_materials/14_sistemas_hibridos.pdf) |
| [15 - Pipelines reproduzíveis e persistência](./15_pipeline_reproduzivel.ipynb) | [PDF](./reference_materials/15_pipeline_reproduzivel.pdf) |
| [16 - Estudo integrador: MovieLens e feedback sintético de livros](./16_estudo_integrador_movielens_livros.ipynb) | [PDF](./reference_materials/16_estudo_integrador_movielens_livros.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Estude os fundamentos da recomendação, dados de interação, feedback e popularidade. Confira os arquivos do MovieLens e suas condições de uso e consulte os guias técnicos ao longo do percurso.
> 2. Compare filtragem baseada em conteúdo, filtragem colaborativa, métodos de vizinhança e similaridade. Examine a esparsidade das interações e diferencie notas não observadas de valores observados.
> 3. Estude matrizes esparsas, KNN, regularização e fatores latentes; confira a sobreposição e os pressupostos de regularização.
> 4. Preveja avaliações e interprete MAE, RMSE e métricas Top-K. Defina conjuntos separados de treino, validação e teste, comparando apenas protocolos compatíveis com candidatos e cobertura explícitos.
> 5. Explore cold start, diversidade, cobertura, rankings híbridos e reprodutibilidade. Examine o viés de exposição e revise a proveniência e os direitos de uso dos artefatos exportados, incluindo o exemplo independente de livros fictícios.

<a id="dataset-provenance"></a>

#### Conjuntos de Dados e Resultados

O repositório inclui dois arquivos CSV do MovieLens Latest Small, desenvolvido pelo GroupLens Research, da Universidade de Minnesota. O [README oficial](https://files.grouplens.org/datasets/movielens/ml-latest-small-README.html) descreve a versão gerada em 26 de setembro de 2018. São disponibilizados apenas `movies.csv` e `ratings.csv`; os arquivos `links.csv` e `tags.csv` do pacote oficial não estão incluídos.

A GroupLens descreve o Latest Small como um conjunto de dados voltado ao desenvolvimento e sujeito a mudanças, não como uma referência fixa para pesquisas compartilhadas.

| Dataset | Registros | Finalidade |
| --- | ---: | --- |
| [`movies.csv`](./datasets/movies.csv) | 9.742 | Títulos e gêneros |
| [`ratings.csv`](./datasets/ratings.csv) | 100.836 | Avaliações explícitas de usuários para filmes |

Os dois arquivos publicados registram 610 usuários ativos e 9.724 filmes avaliados (18 filmes do catálogo não possuem notas). As notas variam de 0,5 a 5, e a densidade da matriz de usuários ativos por itens avaliados é de aproximadamente 1,70%. Uma interação não observada não equivale a uma nota zero.

<details>
<summary><strong>Proveniência e integridade</strong></summary>

| Arquivo publicado | Linhas | Colunas | SHA-256 dos bytes publicados |
|---|---:|---|---|
| [`movies.csv`](./datasets/movies.csv) | 9.742 | `movieId`, `title`, `genres` | `5a5f32dd9bb3797b8e728a1b98958789d2b13f294a69fdfbc5727f8a9611aa07` |
| [`ratings.csv`](./datasets/ratings.csv) | 100.836 | `userId`, `movieId`, `rating`, `timestamp` | `aa289ca83157595d0df6aea1be6a4ded676ddc4385472e8313a8ed9805352646` |

Os hashes foram calculados a partir do acervo da disciplina e conferidos com os **objetos Git publicados no commit `4ff0a4a`**. As quantidades de registros e os esquemas coincidem com a documentação oficial, mas **não houve comparação independente, byte a byte, com o download original da GroupLens**. A data exata e o processo de obtenção não foram comprovados. Os valores verificam a integridade dos arquivos locais e publicados, não correspondem a checksums oficiais da fonte.

</details>

Os notebooks utilizam caminhos relativos, como `Path("datasets")`. Inicie o JupyterLab na pasta `09_recommender_systems/`. Os experimentos ilustram técnicas de recomendação, não desempenho em produção.

<details>
<summary><strong>Resultados gerados</strong></summary>

Os 32 arquivos versionados abaixo incluem resumos descritivos, resultados de avaliação e registros de proveniência, entre eles dois CSVs independentes de livros fictícios. Rankings descritivos não são métricas fora da amostra. Reexecuções podem sobrescrever os resultados locais; reproduza em uma cópia isolada e revise cada novo arquivo antes de adicioná-lo ao commit, preservando os resultados publicados.

| Notebook | Arquivo | Formato |
| :---: | --- | :---: |
| [01](./01_introducao_taxonomia.ipynb) | [`01_resumo_movielens.csv`](./outputs/01_resumo_movielens.csv) | CSV |
| [02](./02_dados_interacoes.ipynb) | [`02_atividade_usuarios.csv`](./outputs/02_atividade_usuarios.csv) | CSV |
| [02](./02_dados_interacoes.ipynb) | [`02_popularidade_itens.csv`](./outputs/02_popularidade_itens.csv) | CSV |
| [03](./03_popularidade_baselines.ipynb) | [`03_ranking_popularidade_suavizada.csv`](./outputs/03_ranking_popularidade_suavizada.csv) | CSV |
| [04](./04_filtragem_conteudo.ipynb) | [`04_similares_por_conteudo.csv`](./outputs/04_similares_por_conteudo.csv) | CSV |
| [05](./05_similaridade_usuarios.ipynb) | [`05_vizinhos_pearson_observado.csv`](./outputs/05_vizinhos_pearson_observado.csv) | CSV |
| [05](./05_similaridade_usuarios.ipynb) | [`05_vizinhos_usuarios.csv`](./outputs/05_vizinhos_usuarios.csv) | CSV |
| [06](./06_similaridade_itens.ipynb) | [`06_similares_item_item.csv`](./outputs/06_similares_item_item.csv) | CSV |
| [06](./06_similaridade_itens.ipynb) | [`06_similares_itens_pearson_observado.csv`](./outputs/06_similares_itens_pearson_observado.csv) | CSV |
| [07](./07_knn_matrizes_esparsas.ipynb) | [`07_knn_usuarios.csv`](./outputs/07_knn_usuarios.csv) | CSV |
| [07](./07_knn_matrizes_esparsas.ipynb) | [`07_knn_usuarios_sem_autorreferencia.csv`](./outputs/07_knn_usuarios_sem_autorreferencia.csv) | CSV |
| [08](./08_esparsidade_regularizacao.ipynb) | [`08_efeito_regularizacao.csv`](./outputs/08_efeito_regularizacao.csv) | CSV |
| [09](./09_svd_fatoracao.ipynb) | [`09_rmse_fatores_observados_holdout.csv`](./outputs/09_rmse_fatores_observados_holdout.csv) | CSV |
| [09](./09_svd_fatoracao.ipynb) | [`09_top_latente_demonstrativo.csv`](./outputs/09_top_latente_demonstrativo.csv) | CSV |
| [10](./10_feedback_explicito_modelo.ipynb) | [`10_metricas_temporais_segmentadas.csv`](./outputs/10_metricas_temporais_segmentadas.csv) | CSV |
| [10](./10_feedback_explicito_modelo.ipynb) | [`10_predicoes_teste.csv`](./outputs/10_predicoes_teste.csv) | CSV |
| [11](./11_avaliacao_mae_rmse.ipynb) | [`11_bootstrap_mae_temporal.csv`](./outputs/11_bootstrap_mae_temporal.csv) | CSV |
| [11](./11_avaliacao_mae_rmse.ipynb) | [`11_mae_temporal_por_segmento.csv`](./outputs/11_mae_temporal_por_segmento.csv) | CSV |
| [11](./11_avaliacao_mae_rmse.ipynb) | [`11_metricas_baselines.csv`](./outputs/11_metricas_baselines.csv) | CSV |
| [12](./12_metricas_ranking.ipynb) | [`12_metricas_topk_exemplo.csv`](./outputs/12_metricas_topk_exemplo.csv) | CSV |
| [12](./12_metricas_ranking.ipynb) | [`12_metricas_topk_por_usuario_temporal.csv`](./outputs/12_metricas_topk_por_usuario_temporal.csv) | CSV |
| [12](./12_metricas_ranking.ipynb) | [`12_resumo_topk_temporal.csv`](./outputs/12_resumo_topk_temporal.csv) | CSV |
| [13](./13_cold_start_diversidade.ipynb) | [`13_comparacao_diversidade_mmr.csv`](./outputs/13_comparacao_diversidade_mmr.csv) | CSV |
| [13](./13_cold_start_diversidade.ipynb) | [`13_diversidade_topk.csv`](./outputs/13_diversidade_topk.csv) | CSV |
| [13](./13_cold_start_diversidade.ipynb) | [`13_ranking_mmr_diversidade.csv`](./outputs/13_ranking_mmr_diversidade.csv) | CSV |
| [14](./14_sistemas_hibridos.ipynb) | [`14_ranking_hibrido_demonstrativo.csv`](./outputs/14_ranking_hibrido_demonstrativo.csv) | CSV |
| [14](./14_sistemas_hibridos.ipynb) | [`14_ranking_hibrido_personalizado_treino.csv`](./outputs/14_ranking_hibrido_personalizado_treino.csv) | CSV |
| [15](./15_pipeline_reproduzivel.ipynb) | [`15_manifesto_ranking.json`](./outputs/15_manifesto_ranking.json) | JSON |
| [15](./15_pipeline_reproduzivel.ipynb) | [`15_verificacao_reprodutibilidade.json`](./outputs/15_verificacao_reprodutibilidade.json) | JSON |
| [16](./16_estudo_integrador_movielens_livros.ipynb) | [`16_ranking_livros_sintetico.csv`](./outputs/16_ranking_livros_sintetico.csv) | CSV |
| [16](./16_estudo_integrador_movielens_livros.ipynb) | [`16_resumo_feedback_livros_sintetico.csv`](./outputs/16_resumo_feedback_livros_sintetico.csv) | CSV |
| [15](./15_pipeline_reproduzivel.ipynb) | [`ranking_popularidade.csv`](./outputs/ranking_popularidade.csv) | CSV |

**Exemplo Didático Sintético de Feedback de Livros**

O notebook [`16_estudo_integrador_movielens_livros.ipynb`](./16_estudo_integrador_movielens_livros.ipynb) cria, em Python, um catálogo de livros fictícios e interações simuladas. **Não** utiliza nem publica bases de livros de terceiros. Somente nesse exemplo, `0` indica uma interação sem avaliação explícita, e as notas de 1 a 10 representam avaliações explícitas. Os registros não descrevem leitores reais.

Os dois CSVs gerados no notebook 16 passaram por revisão individual de conteúdo e proveniência e foram incluídos no repositório. O `.gitignore` da raiz continua bloqueando os arquivos históricos derivados de Book-Crossing (`16_ranking_livros_amostra.csv` e `16_resumo_feedback_livros.csv`) até que os direitos de reutilização sejam comprovados. Revise também os demais resultados novos antes de versioná-los.

Esses exemplos didáticos independentes contêm 12 interações: nove avaliações explícitas e três interações sem nota. Os hashes publicados identificam somente esses arquivos e não conferem direitos sobre dados históricos de terceiros.

**Arquivos sintéticos revisados (SHA-256):**

| Arquivo | Registros | SHA-256 |
|---|---:|---|
| [`16_ranking_livros_sintetico.csv`](./outputs/16_ranking_livros_sintetico.csv) | 5 livros fictícios | `ba8e2513cf5152e798d9be0545ae5993d45989324255cad862c9a61783c8c043` |
| [`16_resumo_feedback_livros_sintetico.csv`](./outputs/16_resumo_feedback_livros_sintetico.csv) | 1 resumo (12 interações) | `15600176828031a28080ca67d31a307b168fc458eab6baa3e6896dff4de55193` |

Os dois arquivos derivam exclusivamente de registros fictícios criados no notebook, não de avaliações de livros do MovieLens ou Book-Crossing. São exemplos de técnicas de recomendação, não evidências de eficácia.

</details>

<a id="rights"></a>

##### Condições de Uso do MovieLens

Os arquivos MovieLens incluídos seguem os termos de uso da GroupLens descritos abaixo. Os registros de livros do notebook 16 são exemplos didáticos sintéticos originais; materiais históricos privados não são redistribuídos.

<details>
<summary><strong>Condições de Uso da Fonte</strong></summary>

Os dados **não** estão cobertos pela licença MIT do código nem pela CC BY-NC do conteúdo didático autoral deste repositório. Consulte os [termos oficiais da GroupLens](https://files.grouplens.org/datasets/movielens/ml-latest-small-README.html) antes de reutilizar ou derivar arquivos. Entre as condições estão:

- Reconhecer o uso do dataset nas publicações resultantes (referência abaixo).
- Não alegar nem sugerir endosso da GroupLens ou da Universidade de Minnesota.
- Redistribuir arquivos, inclusive transformações, somente sob as mesmas condições de uso do dataset.
- Obter autorização prévia de um membro docente do projeto GroupLens para uso comercial ou gerador de receita.

Rankings, predições e resumos derivados publicados em `outputs/` também podem estar sujeitos às condições da fonte. A mera presença de arquivos no Git não concede novos direitos de uso.

**Referência recomendada:** Harper, F. M., & Konstan, J. A. (2015). *The MovieLens Datasets: History and Context*. ACM Transactions on Interactive Intelligent Systems. https://doi.org/10.1145/2827872

</details>

<a id="open-library"></a>

#### Biblioteca Aberta

##### Leituras Fundamentais

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Recommendation Systems | Google for Developers | — | [Curso](https://developers.google.com/machine-learning/recommendation) |
| Dive into Deep Learning — recommender systems chapters (1ª ed.) | Zhang et al. | 2023 | [Online](https://en-v2.d2l.ai/chapter_recommender-systems/index.html) |

##### Leituras Complementares

| Obra | Autor(es) | Ano | Acesso |
|---|---|:---:|---|
| Recommenders — examples and best practices | Recommenders contributors | — | [Recursos](https://recommenders-team.github.io/recommenders/intro.html) |

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/), [documentação 3.14](https://docs.python.org/3.14/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Computação Numérica | [NumPy](https://numpy.org/doc/stable/), [SciPy](https://docs.scipy.org/doc/scipy/) |
| Análise de Dados | [pandas](https://pandas.pydata.org/docs/) |
| Visualização de Dados | [Matplotlib](https://matplotlib.org/stable/) |
| Aprendizado de Máquina | [scikit-learn](https://scikit-learn.org/stable/) |
| Sistemas de Recomendação (opcional) | [Surprise](https://surprise.readthedocs.io/) |

> [!NOTE]
> As dependências Python estão listadas em [`requirements.txt`](./requirements.txt). Consulte [Instalação e Configuração](#installation) para conferir as demais ferramentas e os requisitos.

Surprise é opcional; os notebooks principais não dependem dele. A demonstração `TruncatedSVD` com preenchimento por zero não é fatoração otimizada sobre notas observadas.

---

<a id="installation"></a>

### Instalação e Configuração

Escolha a opção de download adequada à sua instalação. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Novo clone.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 09_recommender_systems
cd 09_recommender_systems
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 09_recommender_systems
cd 09_recommender_systems
```

**Clone completo.** Abra `09_recommender_systems` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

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
python -m ipykernel install --user --name ds-09 --display-name "Data Science 09"
```

Inicie o JupyterLab na pasta da disciplina para preservar os caminhos relativos dos dados e dos resultados.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook.

As versões instaladas podem diferir daquelas registradas na validação de 12/12/2026. Os intervalos de versões das dependências não constituem um ambiente com todas as versões fixadas.

**Antes de executar os notebooks:** `datasets/ratings.csv` e `datasets/movies.csv` já acompanham o clone do repositório. O notebook 16 cria seu próprio catálogo e interações fictícias de livros; nenhum outro arquivo é necessário. Não versione materiais acadêmicos privados nem datasets com direitos de redistribuição indefinidos.

---

<a id="validation"></a>

### Testes e Validação

#### Resultados da Validação

| Verificação | Status | Resultado |
| --- | :---: | --- |
| Execução em kernels Jupyter independentes | **Aprovado** | 16/16 notebooks · 103 células de código · 0 erros e 0 stderr registrados |
| Arquivos gerados novamente | **Aprovado** | 32/32; 17 idênticos aos históricos; 15 diferenças reconciliadas no escopo das correções |
| Execução manual pela interface JupyterLab | **Não verificado** | Execução programática local; não equivale à execução manual ou à instalação limpa |
| Revisão científica | **Parcial** | Testes direcionados e reprodução local; revisão integral dos PDFs reservada |

*Validação registrada em 12/12/2026 (horário do Brasil): Python 3.14.4, NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, scikit-learn 1.10.0, JupyterLab 4.6.7 e ipykernel 7.4.0. Os resultados se aplicam à revisão candidata, não à versão anteriormente publicada. Os registros históricos V4 permanecem preservados separadamente.*

#### Arquivos publicados e limites da avaliação

A validação de 12/12 refere-se à versão candidata com as correções. A inspeção estática posterior da versão publicada identificou 16 notebooks com 103 contadores de execução não nulos, nenhuma saída de erro armazenada e nenhum registro de stderr. Isso não representa nova execução nem autenticação do registro original de validação. Confirme a identidade entre a versão candidata e a publicada antes de atribuir a execução anterior aos arquivos atuais.

<details>
<summary><strong>Detalhes técnicos da validação</strong></summary>

A execução sem erros confirma que as células foram concluídas no ambiente testado, não a validade científica, a ausência de vazamento de dados ou o desempenho preditivo em produção.

**Princípios de avaliação.** Zeros imputados não são notas observadas (05–09); `TruncatedSVD` não substitui a fatoração treinada sobre notas observadas (09); MAE e RMSE não substituem as métricas de ranking Top-K (11–12); e informações do conjunto completo de dados não devem ser reaproveitadas no treinamento de uma avaliação fora da amostra (14).

**Fatoração de matrizes.** Após uma divisão aleatória, o exemplo seleciona os 250 filmes mais populares do conjunto de treino. O RMSE é calculado sobre 5.801 pares de usuários e itens conhecidos (28,76% das 20.168 interações do conjunto de teste completo). O filtro de catálogo exclui 14.366 interações, e um par no teste filtrado contém usuário ou item desconhecido. Nesse mesmo subconjunto, o RMSE é de 0,8246 para o modelo de fatores e 0,9640 para a média do treino. Não são resultados do conjunto de teste completo nem de cold start.

**Avaliação temporal.** O notebook 10 separa as predições exportadas do teste aleatório da avaliação por corte temporal global (80.669 interações de treino e 20.167 de teste). Apenas 1.310 interações de teste (6,50%) têm ambos os identificadores conhecidos no treino. A tabela temporal apresenta erros globais e segmentados, incluindo estratégias alternativas para identificadores desconhecidos. Os protocolos aleatório e temporal são distintos e não podem ser comparados diretamente com a fatoração no subconjunto de usuários e itens conhecidos nem com o ranking cronológico por usuário.

**Ranking Top-10 e cobertura.** A avaliação cronológica por usuário exige pelo menos cinco itens distintos no treino e considera as notas observadas no teste iguais ou superiores a 4 como aproximação de interações positivas. Dos 610 usuários elegíveis pelo treino, 590 apresentam positivos observados elegíveis e são avaliados (96,72% de cobertura); 19 não têm positivos observados e um não possui positivos elegíveis. As médias de P@10, R@10 condicional e NDCG@10 são, respectivamente, 0,0500, 0,0403 e 0,0643. Para os mesmos 590 usuários, o recall médio, considerando todos os positivos observados no teste, é de 0,0394. Apresente a cobertura junto às métricas condicionais. Trata-se de uma aproximação offline sem registros de exposição, não de uma medida de satisfação. O exemplo de um único usuário é ilustrativo e foi selecionado pelos positivos do teste.

**Estimativas por bootstrap.** O notebook 11 utiliza reamostragem exploratória por usuário, com 116 usuários de teste, 20.167 interações e 500 replicações. A diferença de MAE entre a média por item e a média global é de −0,0443, com intervalo percentil de [−0,0710; −0,0159]. O intervalo é condicionado ao teste observado e não comprova desempenho futuro.

**Diversidade e recomendação híbrida.** O exemplo MMR compara a diversidade de gêneros em um conjunto fixo de 100 candidatos (K=10, lambda=0,8); a distância média de Jaccard entre pares passa de 0,7679 para 0,7825. O exemplo híbrido utiliza interações de treino e exclui itens já vistos. O conjunto observado é apenas uma aproximação da disponibilidade histórica, e o histórico dos metadados não foi verificado. Ambos os rankings são descritivos, não evidência de maior satisfação ou eficácia fora da amostra.

#### Reprodutibilidade e Integridade dos Dados

Execute os notebooks a partir de `09_recommender_systems/`, preservando os nomes e os esquemas atuais dos CSVs (alguns artefatos de avaliação têm campos adicionais ou esclarecidos). Confira os arquivos publicados sem modificá-los:

```bash
sha256sum datasets/movies.csv datasets/ratings.csv
```

Como alternativa multiplataforma, execute no ambiente Python ativo:

```bash
python -c "import hashlib, sys; from pathlib import Path; print('\n'.join(f'{hashlib.sha256(Path(path).read_bytes()).hexdigest()} {path}' for path in sys.argv[1:]))" datasets/movies.csv datasets/ratings.csv
```

Compare os valores com a tabela. Um SHA-256 igual comprova integridade em relação à **cópia publicada no repositório**, não ao download original da GroupLens. Para interpretar métricas de recomendação, mantenha separação explícita entre treino, validação e teste e consulte as seções de [instalação](#installation) e validação desta página.

**Reprodutibilidade do ranking.** O notebook 15 registra hashes da cópia de entrada, do ranking serializado e do código-fonte salvo nas células. A reexecução relatada como idêntica byte a byte refere-se ao ranking descritivo de popularidade no ambiente registrado, não ao estado do kernel, à fixação integral das dependências ou ao desempenho fora da amostra.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Confira o ambiente ativo com `python -m pip check`. Siga as [instruções de instalação](#installation). Reproduza os experimentos em uma cópia isolada da disciplina, mantendo os dados e os nomes originais dos notebooks. Salve o código pretendido, selecione o kernel apropriado, reinicie-o e execute os notebooks em ordem a partir da pasta da disciplina. Depois, confira os resultados, avisos e hashes. As reexecuções podem sobrescrever os resultados dessa cópia. Compare-os com a versão publicada antes de adicionar qualquer arquivo ao commit, mediante autorização específica. Documente as diferenças.

</details>

> [!CAUTION]
> Execução sem erros não comprova validade científica, ausência de vazamento ou desempenho em produção. MovieLens e seus derivados permanecem sujeitos aos termos do GroupLens; consulte as [condições de uso](#rights).
