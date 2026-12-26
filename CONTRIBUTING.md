<a id="english"></a>

<div align="center">

# Contribution Guidelines

<p align="center"><a href="#portugues">Ler em português</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/issues"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/issues_open.svg" alt="Issues — Open"></a>
<a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/pulls"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/prs_welcome.svg" alt="PRs — Welcome"></a>
</p>

*How to contribute to this repository while maintaining technical quality, reproducibility and academic integrity.*

</div>

---

### Scope

Contributions to documentation, code and reproducibility are welcome. Respect the educational objectives, original references and [applicable licenses](./LICENSE.md#english).

---

<a id="development-environment"></a>
<a id="setup"></a>

### Setup and Installation

Use a virtual environment. The root `requirements.txt` installs the common environment; each study area includes it and declares its own dependencies. Reference versions are centralized in `constraints.txt`. Install from the complete repository, preserving its directory structure. The reference constraints are specific to Python 3.14.4 on Linux x86_64 and do not guarantee compatibility on other platforms.

Repository structural validation uses a separate environment declared in [`.github/validation/requirements.txt`](./.github/validation/requirements.txt), subject to `constraints.txt`. From the root of a complete, clean checkout, use a virtual environment outside the source tree. Install with `python -m pip install -r .github/validation/requirements.txt`, run `python -m pip check`, and follow the [CI workflow](./.github/workflows/ci.yml) for the entry point and report outside the source tree. This procedure does not replace scientific reproduction.

Already in your study area's directory? Skip to step 2. Otherwise, choose one option below. Replace `00_supplementary_resources` with the folder listed for your [study area](./README.md#study-areas).

#### 1. Get the study files (Git 2.26 or later)

**First download — full clone (study area 00 example).** Run these commands from a directory outside any existing copy of this repository.

```bash
git clone https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
cd 00_supplementary_resources
```

**First download — selective clone.** Sparse checkout and partial clone keep this study area and the root files in your working tree without checking out the other areas. With `--depth 1`, only the latest commit of the cloned branch is included; earlier revisions are available on GitHub. Use an up-to-date Git release; 2.26 is the minimum version for these commands, not a security recommendation.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 00_supplementary_resources
cd 00_supplementary_resources
```

**Existing sparse checkout.** Add this area from the repository root without removing areas already downloaded.

```bash
git sparse-checkout add 00_supplementary_resources
cd 00_supplementary_resources
```

**Existing full clone.** Do not clone again. Open `00_supplementary_resources` in your existing copy. If you use sparse checkout, browse cross-references on GitHub until you add those areas locally.

#### 2. Prepare the virtual environment

The reference environment uses Linux x86_64 and Python 3.14.4. Check your Python version before creating the environment and use a compatible interpreter. Fresh installations on macOS and Windows have not been validated. Optional labs have their own platform and authorization requirements.

If you already have a compatible virtual environment, activate it and skip the creation commands. Otherwise, create one in the study area directory using the instructions for your system.

**Linux / macOS**

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
```

<details>
<summary><strong>Windows PowerShell alternative</strong></summary>

```powershell
py --version
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, keep the global policy unchanged. For areas 06, 07 and 08, use the Windows commands in the area's README. For the other areas, the following commands cover steps 3 and 4 for the core exercises.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

If you need to register a named kernel, use the same virtual environment interpreter in the area's kernel-registration command before starting JupyterLab. Check `sys.executable` in the selected kernel. These commands are an alternative setup, not a validation of Windows compatibility or authorization to run optional labs.

</details>

#### 3. Install dependencies and verify the environment

Run these commands in the study area directory. Areas [06](./06_natural_language_processing/README.md#installation), [07](./07_deep_learning/README.md#installation), [08](./08_image_analysis_classification/README.md#installation) have their own instructions. If you followed your area’s README, skip steps 3 and 4.

```bash
python -m pip install -r requirements.txt
python -m pip check
```

If you encounter a compatibility issue, compare your package versions with the [recorded validation environments](./VALIDATION.md#english) and the README for your study area.

#### 4. Start JupyterLab and verify the kernel

Start JupyterLab from this study area directory so relative paths to data and outputs work correctly.

```bash
python -m jupyterlab
```

Select the kernel for your active environment and check `sys.executable` in the notebook. Register a named kernel with `ipykernel` only if needed.

---

### Contribution Workflow

Before proposing a change, review existing [issues](https://github.com/eduardojr-pereira/data-science-knowledge-base/issues) and [pull requests](https://github.com/eduardojr-pereira/data-science-knowledge-base/pulls) to avoid duplication. To report vulnerabilities, follow the [Security Policy](./SECURITY.md#english).

#### Issues

Use descriptive titles and provide enough information to understand, assess and, where applicable, reproduce the issue.

Recommended structure:

| Field | Content |
| --- | --- |
| Context | Background and materials involved. |
| Description | Problem or proposed improvement. |
| Expected behavior | Expected behavior or outcome. |
| Additional information | Relevant environment details, evidence and references, where applicable. |

#### Pull Requests

Create a dedicated branch, keep changes within the proposed scope and review the diff before committing. Stage only the intended files using explicit paths and use descriptive commit messages.

Recommended structure:

| Field | Content |
| --- | --- |
| Summary | Purpose and motivation of the contribution. |
| Changes | Main changes introduced. |
| Validation | Checks performed, results and any limitations. |

Link the pull request to the corresponding issue when applicable.

#### GitHub CLI

Contributions can also be submitted from the terminal using the [GitHub CLI](https://cli.github.com/).

To open an issue:

```bash
gh issue create --title "Title" --body "Description"
```

To open a pull request from a published branch:

```bash
gh pr create --base main --title "Title" --body "Description"
```

Follow the recommended structures above when writing the respective descriptions.

---

### Documentation Standards

Maintain the organization of materials, consistency between English and Brazilian Portuguese versions, and accuracy of technical terminology.

Preserve academic references, attribution, data sources and methodological limitations.

Distinguish verified results from historical results, conceptual examples and procedures not yet executed.

Avoid unnecessary duplication of academic content and documentation.

---

### Publication Guidelines

Notebook results should be published with respect for data usage rights, information privacy, analytical integrity and reproducibility.

Before adding new datasets or results to the repository, check:

- Data sources and permissions for use and redistribution.
- The absence of improperly disclosed personal or sensitive information.
- The relevance and reproducibility of the results.

The `.gitignore` file excludes certain local files and unreviewed binary models without excluding `outputs/` globally. Its rules do not apply to files already tracked by Git; tracked materials must also be reviewed for publication.

> [!CAUTION]
> The presence of a file in the repository does not establish permission to publish it.

Information about data sources and redistribution limitations is documented in the corresponding study areas.

---

<a id="portugues"></a>

<div align="center">

# Diretrizes de Contribuição

<p align="center"><a href="#english">Read in English</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/issues"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/issues_open.svg" alt="Issues — Open"></a>
<a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/pulls"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/contributions/prs_welcome.svg" alt="PRs — Welcome"></a>
</p>

*Como contribuir para este repositório preservando a qualidade técnica, a reprodutibilidade e a integridade acadêmica.*

</div>

---

### Escopo

Contribuições à documentação, ao código e à reprodutibilidade são bem-vindas. Respeite os objetivos educacionais, as referências originais e as [licenças aplicáveis](./LICENSE.md#portugues).

---

<a id="ambiente-de-desenvolvimento"></a>
<a id="setup-pt-br"></a>

### Instalação e Configuração

Use um ambiente virtual. O `requirements.txt` da raiz instala o ambiente comum; cada disciplina o inclui e declara suas dependências próprias. As versões de referência estão centralizadas em `constraints.txt`. Instale a partir do repositório completo, preservando sua estrutura de diretórios. As restrições de referência são específicas do Python 3.14.4 em Linux x86_64 e não garantem compatibilidade em outras plataformas.

A validação estrutural do repositório utiliza ambiente independente, declarado em [`.github/validation/requirements.txt`](./.github/validation/requirements.txt), sujeito a `constraints.txt`. A partir da raiz do repositório completo (checkout limpo), utilize um ambiente virtual fora da árvore de fontes. Instale com `python -m pip install -r .github/validation/requirements.txt`, execute `python -m pip check` e siga o [workflow de CI](./.github/workflows/ci.yml) para o ponto de entrada e o relatório externo à árvore. Esse procedimento não substitui a reprodução científica.

Já está na pasta da disciplina? Vá direto para a etapa 2. Caso contrário, escolha uma das opções abaixo. Substitua `00_supplementary_resources` pelo nome da pasta da [disciplina escolhida](./README.pt-BR.md#study-areas).

#### 1. Obtenha os arquivos da disciplina (Git 2.26 ou posterior)

**Primeiro download — clone completo (exemplo da disciplina 00).** Execute estes comandos em um diretório fora de qualquer cópia existente deste repositório.

```bash
git clone https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
cd 00_supplementary_resources
```

**Primeiro download — clone seletivo.** Com sparse checkout e partial clone, a cópia de trabalho contém os arquivos da raiz e desta disciplina, sem incluir as demais áreas. Com `--depth 1`, apenas o commit mais recente da branch clonada é incluído; as revisões anteriores podem ser consultadas no GitHub. Use uma versão atualizada do Git; 2.26 é a versão mínima para esses comandos, não uma recomendação de segurança.

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/eduardojr-pereira/data-science-knowledge-base.git
cd data-science-knowledge-base
git sparse-checkout set 00_supplementary_resources
cd 00_supplementary_resources
```

**Sparse checkout existente.** Na raiz do repositório, adicione esta disciplina sem remover as que já foram baixadas.

```bash
git sparse-checkout add 00_supplementary_resources
cd 00_supplementary_resources
```

**Clone completo existente.** Não clone novamente. Abra `00_supplementary_resources` na sua cópia local. Se estiver usando sparse checkout, consulte as referências a outras disciplinas no GitHub até adicioná-las à cópia local.

#### 2. Prepare o ambiente virtual

O ambiente de referência utiliza Linux x86_64 e Python 3.14.4. Confira a versão do Python antes de criar o ambiente e use um interpretador compatível. Instalações do zero no macOS e no Windows ainda não foram validadas. Os laboratórios opcionais têm requisitos próprios de plataforma e autorização.

Se já tiver um ambiente virtual compatível, basta ativá-lo. Caso contrário, crie um na pasta da disciplina seguindo as instruções do seu sistema.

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

Se o PowerShell bloquear a ativação, mantenha a política global. Nas disciplinas 06, 07 e 08, use os comandos para Windows do README correspondente. Nas demais, os comandos abaixo cobrem as etapas 3 e 4 dos exercícios principais.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Se precisar registrar um kernel com nome próprio, use o mesmo interpretador do ambiente virtual no comando de registro indicado pela disciplina antes de iniciar o JupyterLab. Confira `sys.executable` no kernel selecionado. Esses comandos são uma alternativa de configuração, não uma validação de compatibilidade com o Windows nem uma autorização para executar laboratórios opcionais.

</details>

#### 3. Instale as dependências e verifique o ambiente

Execute os comandos na pasta da disciplina. As disciplinas [06](./06_natural_language_processing/README.pt-BR.md#installation), [07](./07_deep_learning/README.pt-BR.md#installation), [08](./08_image_analysis_classification/README.pt-BR.md#installation) têm instruções próprias. Se já seguiu o README da sua disciplina, pule as etapas 3 e 4.

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Se houver problemas de compatibilidade, compare as versões dos pacotes com os [ambientes registrados na validação](./VALIDATION.md#portugues) e consulte o README da disciplina.

#### 4. Inicie o JupyterLab e confira o kernel

Inicie o JupyterLab na pasta da disciplina para que os caminhos relativos dos dados e resultados funcionem corretamente.

```bash
python -m jupyterlab
```

Selecione o kernel do ambiente ativo e confira `sys.executable` no notebook. Use `ipykernel` para registrar um kernel com nome próprio apenas se necessário.

---

### Fluxo de Contribuição

Antes de propor uma alteração, consulte as [issues](https://github.com/eduardojr-pereira/data-science-knowledge-base/issues) e os [pull requests](https://github.com/eduardojr-pereira/data-science-knowledge-base/pulls) existentes para evitar duplicações. Para comunicar vulnerabilidades, siga a [Política de Segurança](./SECURITY.md#portugues).

#### Issues

Utilize títulos objetivos e forneça informações suficientes para compreender, avaliar e, quando aplicável, reproduzir o problema.

Estrutura recomendada:

| Campo | Conteúdo |
| --- | --- |
| Context | Contexto e materiais envolvidos. |
| Description | Descrição do problema ou da melhoria proposta. |
| Expected behavior | Comportamento ou resultado esperado. |
| Additional information | Ambiente, evidências e referências relevantes, quando aplicável. |

#### Pull Requests

Crie uma branch dedicada, mantenha as alterações restritas ao escopo proposto e revise as diferenças antes de registrar commits. Adicione apenas os arquivos pretendidos, utilizando caminhos explícitos, e empregue mensagens de commit descritivas.

Estrutura recomendada:

| Campo | Conteúdo |
| --- | --- |
| Summary | Objetivo e motivação da contribuição. |
| Changes | Principais alterações realizadas. |
| Validation | Verificações executadas, resultados e eventuais limitações. |

Quando aplicável, vincule o pull request à issue correspondente.

#### GitHub CLI

As contribuições também podem ser realizadas pelo terminal, utilizando o [GitHub CLI](https://cli.github.com/).

Para abrir uma issue:

```bash
gh issue create --title "Title" --body "Description"
```

Para abrir um pull request a partir de uma branch publicada:

```bash
gh pr create --base main --title "Title" --body "Description"
```

Utilize as estruturas recomendadas acima no corpo das respectivas contribuições.

---

### Padrões de Documentação

Mantenha a organização dos materiais, a consistência entre as versões em inglês e português brasileiro e a precisão da terminologia técnica.

Preserve as referências acadêmicas, as atribuições, as fontes de dados e as limitações metodológicas.

Diferencie resultados efetivamente verificados de resultados históricos, exemplos conceituais e procedimentos ainda não executados.

Evite duplicações desnecessárias de conteúdo acadêmico e documentação.

---

### Diretrizes de Publicação

A publicação de resultados dos notebooks deve respeitar os direitos de uso dos dados, preservar a privacidade das informações e garantir a integridade e a reprodutibilidade das análises.

Antes de incluir novos datasets ou resultados no repositório, verifique:

- A origem dos dados e as permissões de uso e redistribuição.
- A ausência de exposição indevida de informações pessoais ou sensíveis.
- A relevância e a reprodutibilidade dos resultados.

O arquivo `.gitignore` exclui determinados arquivos locais e modelos binários ainda não revisados, sem excluir globalmente o diretório `outputs/`. Suas regras não se aplicam a arquivos já rastreados pelo Git, que também devem ser avaliados antes da publicação.

> [!CAUTION]
> A presença de um arquivo no repositório não comprova que sua publicação esteja autorizada.

As informações sobre a origem dos dados e as limitações de redistribuição estão documentadas nas respectivas áreas de estudo.
