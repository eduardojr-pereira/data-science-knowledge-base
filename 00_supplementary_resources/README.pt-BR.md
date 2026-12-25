<a id="readme-top"></a>

<a id="overview"></a>

<div align="center">

# Recursos Complementares

<p align="center"><a href="../README.pt-BR.md#study-areas">← Áreas de Estudo</a> | <a href="./README.md">Read in English</a></p>

*Ferramentas essenciais para fluxos de trabalho reprodutíveis em ciência de dados, abrangendo ambientes Python, JupyterLab e documentação científica com Markdown.*

</div>

---

<a id="contents"></a>

### Conteúdo

#### Notebooks e Materiais de Estudo

| Notebook | Guia Técnico |
| --- | :---: |
| [01 - Ambiente Python e JupyterLab](./01_ambiente_python_e_jupyterlab.ipynb) | [PDF](./reference_materials/ambientes_python_e_jupyterlab.pdf) |
| [02 - Markdown e Documentação Científica](./02_markdown_e_documentacao_cientifica.ipynb) | [PDF](./reference_materials/markdown_e_documentacao.pdf) |

> [!TIP]
> **Roteiro de estudo**
>
> 1. Configure o Python e o JupyterLab e confira o interpretador e o kernel.
> 2. Estude os notebooks em ordem, usando os guias técnicos como referência.
> 3. Documente um notebook com Markdown, registrando o ambiente e os procedimentos de reprodução.

#### Conjuntos de Dados e Resultados

Todos os exemplos usam dados sintéticos criados para fins didáticos. Não é necessário obter conjuntos de dados externos.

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

<a id="rights"></a>

**Atribuição.** Joakim Sundnes, *Introduction to Scientific Programming with Python* (Springer, 2020), [DOI](https://doi.org/10.1007/978-3-030-50356-7), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). O PDF oficial é compartilhado sem alterações, com os avisos originais preservados. A obra mantém sua própria licença, que não concede, por si só, permissão para reutilizar materiais de terceiros com créditos específicos.

- [Markdown Guide](https://www.markdownguide.org/) — referência comunitária sobre a sintaxe Markdown.

---

<a id="technologies"></a>

### Tecnologias

| Categoria | Tecnologias |
| --- | --- |
| Programação | [Python](https://docs.python.org/3/) |
| Computação Interativa | [JupyterLab](https://jupyterlab.readthedocs.io/en/stable/), [IPython](https://ipython.readthedocs.io/), [ipykernel](https://ipykernel.readthedocs.io/) |
| Documentação Científica | [Markdown](https://github.github.com/gfm/) |
| Análise de Dados | [NumPy](https://numpy.org/doc/stable/) |

As dependências da disciplina estão em [`requirements.txt`](./requirements.txt), que inclui o ambiente comum da raiz. As versões de referência estão em [`constraints.txt`](../constraints.txt).

---

<a id="installation"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 do [guia geral de instalação](../CONTRIBUTING.md#setup-pt-br), utilizando a pasta desta disciplina. Se estiver na raiz de uma cópia que já contém a disciplina, acesse-a com o comando abaixo. Depois, siga as instruções específicas de instalação e de configuração do kernel.

```bash
cd 00_supplementary_resources
```

#### 1. Instale as dependências e verifique o ambiente

```bash
python -m pip install -r requirements.txt
python -m pip check
```

As versões de referência são fixadas em `../constraints.txt`; o ambiente histórico abaixo não define a instalação atual.

#### 2. Inicie o JupyterLab e confira o kernel

Inicie o JupyterLab na pasta da disciplina para manter a consistência dos caminhos relativos.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook 01. Use `ipykernel` para registrar um kernel com nome próprio apenas se necessário.

---

<a id="validation"></a>

### Testes e Validação

<a id="resultados-da-validação"></a>
<a id="registros-de-execução-dos-notebooks"></a>

Consulte os [resultados, ambientes registrados e limites da validação](../VALIDATION.md#area-00-pt-br) desta disciplina. Os detalhes técnicos e os procedimentos de reprodução permanecem abaixo.

<details>
<summary><strong>Ambiente registrado</strong></summary>

Python 3.14.4 · JupyterLab 4.6.7 · ipykernel 7.4.0 · NumPy 2.5.5 · pandas 3.1.2.

Essas versões documentam o ambiente registrado, sem constituir requisitos exatos de instalação ou uma lista completa de dependências.

</details>

<details>
<summary><strong>Reproduzir a validação</strong></summary>

Verifique o ambiente Python ativo:

```bash
python -m pip check
```

No JupyterLab, selecione o kernel correto e escolha **Restart Kernel → Run All Cells**. Confira o interpretador, o kernel, os resultados das verificações de pacotes e a renderização do Markdown, conforme o notebook.

</details>

---

<a id="license"></a>

### Licenciamento

O código-fonte original é licenciado sob a [Licença MIT](../LICENSE.md#mit-pt-br), e o conteúdo educacional original sob a [CC BY-NC 4.0](../LICENSE.md#cc-by-nc-4-0-pt-br).

Os materiais de terceiros permanecem sujeitos aos respectivos termos de licenciamento. Consulte a [Licença](../LICENSE.md#portugues) para mais detalhes.

---

### Contribuições e Segurança

Contribuições são bem-vindas. Consulte as [Diretrizes de Contribuição](../CONTRIBUTING.md#portugues) antes de abrir issues ou pull requests.

Para reportar vulnerabilidades de segurança, siga a [Política de Segurança](../SECURITY.md#portugues).
