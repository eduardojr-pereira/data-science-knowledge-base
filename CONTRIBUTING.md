<a id="english"></a>

<div align="center">

# Contribution Guidelines

<p align="center"><a href="#portugues">Ler em português</a></p>

*How to contribute to this repository while maintaining technical quality, reproducibility and academic integrity.*

</div>

---

### Scope

Contributions to documentation, code and reproducibility are welcome. Respect the educational objectives, original references and [applicable licenses](./LICENSE.md#english).

---

### Development Environment

Use isolated virtual environments and consult each study area’s dependencies. Requirements are not necessarily a lockfile. The recorded JupyterLab minimum version does not guarantee security or compatibility.

---

<a id="setup"></a>

### Setup and Installation

Follow steps 1 and 2 to obtain the files and prepare the environment. Choose only one download option. The commands use study area 00 as an example; replace its directory name with the exact name of your selected study area. If you are already in that directory, skip the directory change. A compatible virtual environment can be reused across study areas; activate it instead of creating a new `.venv`.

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

After preparing the environment, follow the installation and kernel instructions in your study area's README. Steps 3 and 4 below illustrate the basic workflow; do not repeat them if you follow the area-specific instructions. Areas 06, 07 and 08 require their own installation commands, including when using Python directly on Windows.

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

If PowerShell blocks activation, leave its global policy unchanged. For the main exercises, use the virtual environment's Python directly instead of the commands that require activation. The example below applies to the default installation; use the specific alternatives in areas 06, 07 and 08:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

If you need to register a named kernel, use the same virtual environment interpreter in the area's kernel-registration command before starting JupyterLab. Check `sys.executable` in the selected kernel. These commands are an alternative setup, not a validation of Windows compatibility or authorization to run optional labs.

</details>

#### 3. Install dependencies and verify the environment

```bash
python -m pip install -r requirements.txt
python -m pip check
```

Dependency versions can vary between installations. If compatibility issues arise, consult the recorded environment under Testing and Validation.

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

*Como contribuir para este repositório preservando a qualidade técnica, a reprodutibilidade e a integridade acadêmica.*

</div>

---

### Escopo

Contribuições à documentação, ao código e à reprodutibilidade são bem-vindas. Respeite os objetivos educacionais, as referências originais e as [licenças aplicáveis](./LICENSE.md#portugues).

---

### Ambiente de Desenvolvimento

Use ambientes virtuais isolados e consulte as dependências de cada disciplina. Os requisitos não constituem necessariamente um lockfile. A versão mínima registrada do JupyterLab não garante segurança ou compatibilidade.

---

<a id="setup-pt-br"></a>

### Instalação e Configuração

Siga as etapas 1 e 2 para obter os arquivos e preparar o ambiente. Escolha apenas uma opção de download. Os comandos utilizam a disciplina 00 como exemplo; substitua o nome de sua pasta pelo nome exato da disciplina escolhida. Se já estiver nessa pasta, não execute novamente o comando de mudança de diretório. Um ambiente virtual compatível pode ser reutilizado entre disciplinas; nesse caso, basta ativá-lo, sem criar outro `.venv`.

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

Após preparar o ambiente, siga as instruções de instalação e de configuração do kernel no README da disciplina escolhida. As etapas 3 e 4 abaixo exemplificam o fluxo básico; não as repita se estiver seguindo as instruções da disciplina. As áreas 06, 07 e 08 exigem seus próprios comandos de instalação, inclusive ao utilizar diretamente o Python no Windows.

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

Se o PowerShell bloquear a ativação, não altere a política global. Para os exercícios principais, use diretamente o Python do ambiente virtual em vez dos comandos que exigem ativação. O exemplo abaixo se aplica à instalação padrão; utilize as alternativas específicas das áreas 06, 07 e 08:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m jupyterlab
```

Se precisar registrar um kernel com nome próprio, use o mesmo interpretador do ambiente virtual no comando de registro indicado pela disciplina antes de iniciar o JupyterLab. Confira `sys.executable` no kernel selecionado. Esses comandos são uma alternativa de configuração, não uma validação de compatibilidade com o Windows nem uma autorização para executar laboratórios opcionais.

</details>

#### 3. Instale as dependências e verifique o ambiente

```bash
python -m pip install -r requirements.txt
python -m pip check
```

As versões das dependências podem variar entre instalações. Se houver problemas de compatibilidade, consulte o ambiente de referência na seção Testes e Validação.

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
