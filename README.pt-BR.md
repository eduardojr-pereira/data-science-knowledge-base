<a id="readme-top"></a>
<a id="overview"></a>

<div align="center">

# Base de Conhecimento em Ciência de Dados

<p align="center"><a href="./README.md">Read in English</a></p>

*Acervo estruturado de 137 notebooks e referências técnicas em português brasileiro, organizado em 11 áreas de estudo que abrangem programação, estatística, análise de dados, aprendizado de máquina e aplicações especializadas.*

</div>

---

<a id="contents"></a>
<a id="study-areas"></a>
<a id="references"></a>
<a id="related-repositories"></a>
<a id="open-library"></a>

### Áreas de Estudo

Cada área de estudo reúne notebooks, guias técnicos e leituras selecionadas, com documentação bilíngue.

> [!TIP]
> **Percurso de Aprendizagem Recomendado**
>
> Siga as áreas de estudo em ordem numérica, dos fundamentos às aplicações especializadas.

| # | Área | Foco | Notebooks | Biblioteca Aberta |
|:---:|---|---|:---:|:---:|
| 00 | [Recursos Complementares](./00_supplementary_resources/README.pt-BR.md) | Ambientes de desenvolvimento e documentação científica. | 2 | [Leituras](./00_supplementary_resources/README.pt-BR.md#open-library) |
| 01 | [Programação Python](./01_python_programming/README.pt-BR.md) | Fundamentos de Python, coleções, NumPy, pandas e orientação a objetos. | 6 | [Leituras](./01_python_programming/README.pt-BR.md#open-library) |
| 02 | [Análise e Visualização de Dados](./02_data_analysis_visualization/README.pt-BR.md) | Análise exploratória, ETL, séries temporais e visualização. | 7 | [Leituras](./02_data_analysis_visualization/README.pt-BR.md#open-library) |
| 03 | [Estatística](./03_statistics/README.pt-BR.md) | Probabilidade, inferência, testes de hipóteses e modelos estatísticos. | 10 | [Leituras](./03_statistics/README.pt-BR.md#open-library) |
| 04 | [Bancos de Dados Relacionais e NoSQL](./04_relational_nosql_databases/README.pt-BR.md) | SQL, modelagem de dados e laboratórios opcionais de bancos de dados. | 10 | [Leituras](./04_relational_nosql_databases/README.pt-BR.md#open-library) |
| 05 | [Aprendizado de Máquina](./05_machine_learning/README.pt-BR.md) | Aprendizado de máquina clássico, avaliação e interpretabilidade. | 17 | [Leituras](./05_machine_learning/README.pt-BR.md#open-library) |
| 06 | [Processamento de Linguagem Natural](./06_natural_language_processing/README.pt-BR.md) | Processamento de textos, classificação, recuperação de informação e conceitos de PLN. | 17 | [Leituras](./06_natural_language_processing/README.pt-BR.md#open-library) |
| 07 | [Aprendizado Profundo](./07_deep_learning/README.pt-BR.md) | Redes neurais, treinamento, regularização e arquiteturas de atenção. | 20 | [Leituras](./07_deep_learning/README.pt-BR.md#open-library) |
| 08 | [Análise e Classificação de Imagens](./08_image_analysis_classification/README.pt-BR.md) | Processamento de imagens, extração de características, detecção e classificação. | 16 | [Leituras](./08_image_analysis_classification/README.pt-BR.md#open-library) |
| 09 | [Sistemas de Recomendação](./09_recommender_systems/README.pt-BR.md) | Filtragem colaborativa, ranqueamento de recomendações e avaliação. | 16 | [Leituras](./09_recommender_systems/README.pt-BR.md#open-library) |
| 10 | [Big Data e Processamento Distribuído](./10_big_data_distributed_processing/README.pt-BR.md) | MapReduce, Hadoop, Spark e fluxos de trabalho em engenharia de dados. | 16 | [Leituras](./10_big_data_distributed_processing/README.pt-BR.md#open-library) |

<a id="validation-limits"></a>
<a id="validation"></a>

Consulte os [resultados e limitações das validações](./VALIDATION.md#portugues) de todas as disciplinas.

> [!CAUTION]
> A reprodutibilidade dos notebooks depende da disponibilidade dos dados e do ambiente de execução. Os materiais são destinados ao aprendizado; o uso em produção requer validação independente.

---

<a id="directory-structure"></a>

### Estrutura de Diretórios

Clone o repositório completo:

```bash
git clone https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
```

<a id="local-execution"></a>
<a id="usage"></a>
<a id="setup"></a>

Consulte o [guia de instalação](./CONTRIBUTING.md#setup-pt-br) e as instruções específicas de cada disciplina.

O [`requirements.txt`](./requirements.txt) da raiz instala o ambiente comum. Cada disciplina incorpora as dependências do ambiente comum e declara suas dependências próprias; as versões de referência estão em [`constraints.txt`](./constraints.txt). O ambiente de referência homologado utiliza Python 3.14.4 em Linux x86_64. Os laboratórios opcionais especializados possuem requisitos adicionais descritos nas respectivas disciplinas.

<details>
<summary><strong>Árvore do repositório (diretórios selecionados)</strong></summary>

Para simplificar a apresentação, os notebooks, READMEs e arquivos `requirements.txt` de cada disciplina foram omitidos.

```text
data-science-knowledge-base/
├── .gitattributes
├── .gitignore
├── README.md
├── README.pt-BR.md
├── LICENSE.md
├── SECURITY.md
├── CONTRIBUTING.md
├── VALIDATION.md
├── requirements.txt
├── constraints.txt
├── CITATION.cff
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

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](./LICENSE.md#mit-pt-br), e o conteúdo educacional original sob a [CC BY-NC 4.0](./LICENSE.md#cc-by-nc-4-0-pt-br).

Os materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](./LICENSE.md#portugues) para mais detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](./CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para comunicar vulnerabilidades de segurança, siga a [Política de Segurança](./SECURITY.md#portugues).
