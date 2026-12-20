<a id="readme-top"></a>

<p align="center"><a href="./README.md">Read in English</a></p>

<div align="center">

# Base de Conhecimento em Ciência de Dados

*Aprendizado estruturado em ciência de dados, dos fundamentos às aplicações especializadas.*

</div>

<div align="center">

[Visão Geral](#overview) · [Áreas de Estudo](#study-areas) · [Estrutura de Diretórios](#directory-structure)<br>
[Licença](#license) · [Contato](#contact)

</div>

---

<a id="overview"></a>

### Visão Geral

Este repositório reúne materiais de estudo estruturados para desenvolver competências práticas e analíticas em ciência de dados, desde programação em Python, preparação de dados e raciocínio estatístico até bancos de dados, aprendizado de máquina e aplicações especializadas. Cada área de estudo combina notebooks Jupyter com referências técnicas complementares, favorecendo o aprendizado autônomo, a análise reproduzível e o desenvolvimento de portfólio.

| Áreas de Estudo | Notebooks | Guias Técnicos |
| :---: | :---: | :---: |
| 11 | 139 | 140 |

O acervo reúne 140 guias técnicos, uma tabela t de Student e um livro complementar (142 PDFs no total). Todas as 11 áreas possuem READMEs bilíngues.

---

<a id="contents"></a>
<a id="setup"></a>
<a id="validation"></a>
<a id="usage"></a>
<a id="study-areas"></a>

### Áreas de Estudo

Consulte as [instruções de execução local](#local-execution) e os [limites da validação registrada](#validation-limits).

O acervo está organizado em 11 áreas de estudo, cada uma com um README bilíngue que apresenta seus tópicos e oferece acesso a notebooks, Guias Técnicos e recursos complementares.

> [!TIP]
> **Percurso de Aprendizagem Recomendado**
>
> Comece pelos recursos complementares e fundamentos de Python, depois explore análise de dados, estatística e bancos de dados antes de avançar para aprendizado de máquina e áreas especializadas. Abra o README de cada área e siga a sequência de notebooks e Guias Técnicos. Consulte as dependências, instruções de instalação, exercícios e notas de validação de cada área.

<a id="references"></a>
<a id="related-repositories"></a>
<a id="open-library"></a>

Seleção de leituras fundamentais e complementares para aprofundar os materiais de estudo. Consulte as referências por disciplina. Os links externos apontam para os recursos referenciados; materiais de terceiros hospedados permanecem sujeitos aos termos específicos de suas fontes; consulte a proveniência documentada e as condições de direitos ainda pendentes, quando aplicável.

| # | Área | Foco | Notebooks | Biblioteca Aberta |
|:---:|---|---|:---:|:---:|
| 00 | [Recursos Complementares](./00_supplementary_resources/README.pt-BR.md) | Ambientes de desenvolvimento, documentação, widgets e Polars. | 4 | [Leituras](./00_supplementary_resources/README.pt-BR.md#open-library) |
| 01 | [Programação Python](./01_python_programming/README.pt-BR.md) | Fundamentos de Python, coleções, NumPy, pandas e orientação a objetos. | 6 | [Leituras](./01_python_programming/README.pt-BR.md#open-library) |
| 02 | [Análise e Visualização de Dados](./02_data_analysis_visualization/README.pt-BR.md) | Análise exploratória, ETL, séries temporais e visualização. | 7 | [Leituras](./02_data_analysis_visualization/README.pt-BR.md#open-library) |
| 03 | [Estatística](./03_statistics/README.pt-BR.md) | Probabilidade, inferência, testes de hipóteses e modelos estatísticos. | 10 | [Leituras](./03_statistics/README.pt-BR.md#open-library) |
| 04 | [Bancos de Dados Relacionais e NoSQL](./04_relational_nosql_databases/README.pt-BR.md) | SQL, modelagem de dados e laboratórios opcionais de bancos de dados. | 10 | [Leituras](./04_relational_nosql_databases/README.pt-BR.md#open-library) |
| 05 | [Aprendizado de Máquina](./05_machine_learning/README.pt-BR.md) | Aprendizado de máquina clássico, avaliação e interpretabilidade. | 17 | [Leituras](./05_machine_learning/README.pt-BR.md#open-library) |
| 06 | [Processamento de Linguagem Natural](./06_natural_language_processing/README.pt-BR.md) | Processamento de textos, classificação, recuperação de informação e conceitos de PLN. | 17 | [Leituras](./06_natural_language_processing/README.pt-BR.md#open-library) |
| 07 | [Aprendizado Profundo](./07_deep_learning/README.pt-BR.md) | Redes neurais, treinamento, regularização e arquiteturas de atenção. | 20 | [Leituras](./07_deep_learning/README.pt-BR.md#open-library) |
| 08 | [Análise e Classificação de Imagens](./08_image_analysis_classification/README.pt-BR.md) | Processamento de imagens, extração de características, detecção e classificação. | 16 | [Leituras](./08_image_analysis_classification/README.pt-BR.md#open-library) |
| 09 | [Sistemas de Recomendação](./09_recommender_systems/README.pt-BR.md) | Filtragem colaborativa, ranqueamento de recomendações e avaliação. | 16 | [Leituras](./09_recommender_systems/README.pt-BR.md#open-library) |
| 10 | [Big Data e Processamento Distribuído](./10_big_data_distributed_processing/README.pt-BR.md) | MapReduce, Hadoop, Spark e fluxos de engenharia de dados. | 16 | [Leituras](./10_big_data_distributed_processing/README.pt-BR.md#open-library) |

<a id="validation-limits"></a>

> [!CAUTION]
> Os registros de execução e a disponibilidade de dados variam por área. A publicação não garante que todos os notebooks possam ser reexecutados a partir de um clone público. Os materiais apoiam o aprendizado e a demonstração de portfólio; o uso em produção exige validação independente.

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="directory-structure"></a>

### Estrutura de Diretórios

Cada área possui documentação bilíngue, notebooks e recursos complementares em PDF, além de datasets, outputs e dependências quando aplicável.

Para baixar todas as 11 áreas, clone o repositório integralmente:

```bash
git clone https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
```

Para baixar as disciplinas progressivamente, siga as instruções de Sparse Checkout no [README da área desejada](#study-areas). Se já utiliza Sparse Checkout e deseja todas as áreas, execute `git sparse-checkout disable` a partir da raiz do repositório; não é necessário clonar novamente.

<a id="local-execution"></a>

**Execução local:** siga o README da disciplina escolhida, crie um ambiente virtual isolado, instale as dependências declaradas e selecione no JupyterLab o kernel desse ambiente. O nome `python3` nos notebooks é genérico; confira `sys.executable` se houver dúvida. Execute a partir da pasta da disciplina e mantenha os laboratórios opcionais desativados na primeira execução. Cada área possui seu próprio `requirements.txt`. Siga as instruções da disciplina, não uma instalação combinada de todas as áreas. Laboratórios opcionais têm pré-requisitos separados e autorização explícita. As versões registradas nas validações não constituem garantia de instalação em outros sistemas.

<details>
<summary><strong>Árvore do repositório (diretórios selecionados)</strong></summary>

Notebooks, READMEs e `requirements.txt` foram omitidos dentro de cada área para concisão.

```text
data-science-knowledge-base/
├── .gitattributes
├── .gitignore
├── README.md
├── README.pt-BR.md
├── LICENSE-CODE.txt
├── 00_supplementary_resources/
│   ├── open_library/
│   ├── outputs/
│   └── reference_materials/
├── 01_python_programming/
│   ├── outputs/
│   └── reference_materials/
├── 02_data_analysis_visualization/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
├── 03_statistics/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
├── 04_relational_nosql_databases/
│   ├── datasets/
│   ├── infra/
│   ├── outputs/
│   ├── reference_materials/
│   └── sql/
├── 05_machine_learning/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
├── 06_natural_language_processing/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
├── 07_deep_learning/
│   ├── outputs/
│   └── reference_materials/
├── 08_image_analysis_classification/
│   └── reference_materials/
├── 09_recommender_systems/
│   ├── datasets/
│   ├── outputs/
│   └── reference_materials/
└── 10_big_data_distributed_processing/
    ├── datasets/
    ├── outputs/
    └── reference_materials/
```

</details>

<p align="right"><sub><a href="#readme-top">↑ Voltar ao topo</a></sub></p>

---

<a id="license"></a>

### Licença

Estas licenças aplicam-se apenas aos materiais sobre os quais o autor possui os direitos necessários; o código dos notebooks e o texto educacional podem ter licenças diferentes. Consulte também a [licença local do código](./LICENSE-CODE.txt).

<table>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a></td>
<td valign="middle"><strong>Código-fonte</strong> | Scripts e código original dos notebooks.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="https://github.com/eduardojr-pereira/design-system/blob/main/LICENSE.pt-BR.md#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a></td>
<td valign="middle"><strong>Conteúdo educacional</strong> | Explicações, READMEs e guias originais.</td>
</tr>
<tr>
<td align="center" valign="middle">Termos de terceiros</td>
<td valign="middle"><strong>Conteúdo externo</strong> | Datasets, imagens, marcas e outros recursos; aplicam-se seus respectivos termos.</td>
</tr>
</table>

Publique outputs reproduzíveis dos notebooks sempre que estiverem comprovados os direitos sobre os dados de origem, as condições de redistribuição dos dados derivados, a ausência de informações sensíveis e a integridade dos resultados. O único `.gitignore`, na raiz, não exclui `outputs/` globalmente; bloqueia explicitamente determinados resultados locais cuja proveniência ou direitos de redistribuição permanecem pendentes, além de modelos binários não revisados.

As regras de exclusão se aplicam a arquivos não rastreados; não removem nem protegem arquivos já rastreados pelo Git. Confira separadamente o estado de rastreamento e o diff em staging.

> [!CAUTION]
> **Aparecer no Git não significa estar aprovado para publicação.**

Antes de versionar qualquer novo dataset ou output gerado, verifique sua fonte e os direitos de uso (incluindo restrições sobre dados derivados), a presença indevida de informações pessoais ou sensíveis, a reprodutibilidade e a pertinência; aprove os arquivos específicos antes de adicioná-los ao staging. Use caminhos explícitos no Git e mantenha os arquivos históricos locais protegidos pelo `.gitignore` fora dos commits. Os dados publicados de terceiros seguem suas próprias licenças, não as licenças MIT/CC BY-NC do repositório. Consulte os registros de datasets das áreas [03](./03_statistics/README.pt-BR.md#dataset-provenance), [09](./09_recommender_systems/README.pt-BR.md#dataset-provenance) e [10](./10_big_data_distributed_processing/README.pt-BR.md#dataset-provenance) para conhecer as limitações identificadas. Os três arquivos de entrada da área 10 (flights.csv, airports.csv e crx_data.data) estão rastreados na cópia publicada; consulte os termos específicos das fontes, atribuições e limitações de proveniência ainda não resolvidas antes de reutilizar ou redistribuir.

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
