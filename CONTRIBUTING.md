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

### Development Environment

Use a virtual environment and check the requirements for your study area. Each area has its own `requirements.txt`. The repository root has none. Package versions may vary, and the minimum JupyterLab version alone cannot guarantee security or compatibility.

---

<a id="setup"></a>

### Setup and Installation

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

The reference environment (R25) uses Linux x86_64 and Python 3.14.4. Check your Python version before creating the environment and use a compatible interpreter. Fresh installations on macOS and Windows have not been validated. Optional labs have their own platform and authorization requirements.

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

Create a dedicated branch for the proposed change, keep modifications within its scope and review the diff before recording descriptive commits.

Open a pull request describing the contribution’s objectives, changes made, checks performed and any limitations.

To report vulnerabilities, consult the [security policy](./SECURITY.md#english).

---

### Documentation Standards

Maintain the organization of materials, consistency between English and Brazilian Portuguese versions, and accuracy of technical terminology.

Preserve academic references, attribution, data sources and methodological limitations.

Distinguish verified results from historical results, conceptual examples and procedures not yet executed.

Avoid unnecessary duplication and changes unrelated to the contribution’s objective.

---

### Publication Guidelines

Notebook results should be published with respect for data usage rights, information privacy, analytical integrity and reproducibility.

Before adding new datasets or results to the repository, check:

- Data sources and permissions for use and redistribution.
- The absence of improperly disclosed personal or sensitive information.
- The relevance and reproducibility of the results.

The `.gitignore` file excludes certain local files and unreviewed binary models without excluding `outputs/` globally. Since its rules do not apply to files already tracked by Git, review changes before each commit and stage only the intended files using explicit paths.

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

### Ambiente de Desenvolvimento

Use um ambiente virtual e confira as dependências da disciplina escolhida. Cada disciplina tem seu próprio `requirements.txt`. Esse arquivo não existe na raiz do repositório. As versões dos pacotes podem variar, e a versão mínima do JupyterLab, por si só, não garante segurança ou compatibilidade.

---

<a id="setup-pt-br"></a>

### Instalação e Configuração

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

O ambiente de referência (R25) utiliza Linux x86_64 e Python 3.14.4. Confira a versão do Python antes de criar o ambiente e use um interpretador compatível. Instalações do zero no macOS e no Windows ainda não foram validadas. Os laboratórios opcionais têm requisitos próprios de plataforma e autorização.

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

Crie uma branch dedicada à alteração proposta, mantenha as modificações restritas ao seu escopo e revise as diferenças antes de registrar commits descritivos.

Abra um pull request informando os objetivos da contribuição, as alterações realizadas, as verificações executadas e eventuais limitações.

Para comunicar vulnerabilidades, consulte a [política de segurança](./SECURITY.md#portugues).

---

### Padrões de Documentação

Mantenha a organização dos materiais, a consistência entre as versões em inglês e português brasileiro e a precisão da terminologia técnica.

Preserve as referências acadêmicas, as atribuições, as fontes de dados e as limitações metodológicas.

Diferencie resultados efetivamente verificados de resultados históricos, exemplos conceituais e procedimentos ainda não executados.

Evite duplicações desnecessárias e alterações que não estejam relacionadas ao objetivo da contribuição.

---

### Diretrizes de Publicação

A publicação de resultados dos notebooks deve respeitar os direitos de uso dos dados, preservar a privacidade das informações e garantir a integridade e a reprodutibilidade das análises.

Antes de incluir novos datasets ou resultados no repositório, verifique:

- A origem dos dados e as permissões de uso e redistribuição.
- A ausência de exposição indevida de informações pessoais ou sensíveis.
- A relevância e a reprodutibilidade dos resultados.

O arquivo `.gitignore` exclui determinados arquivos locais e modelos binários ainda não revisados, sem excluir globalmente o diretório `outputs/`. Como suas regras não se aplicam a arquivos já rastreados pelo Git, revise as alterações antes de cada commit e adicione apenas os arquivos destinados à publicação, utilizando caminhos explícitos.

> [!CAUTION]
> A presença de um arquivo no repositório não comprova que sua publicação esteja autorizada.

As informações sobre a origem dos dados e as limitações de redistribuição estão documentadas nas respectivas áreas de estudo.
