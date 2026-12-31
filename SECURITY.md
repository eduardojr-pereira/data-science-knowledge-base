<a id="english"></a>

<div align="center">

# Security Policy

<p align="center"><a href="#portugues">Ler em português</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/actions/workflows/github-code-scanning/codeql"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/codeql_enabled.svg" alt="CodeQL — Enabled"></a>
<a href="https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/dependabot-quickstart"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/dependabot_enabled.svg" alt="Dependabot — Enabled"></a>
<a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/security/advisories/new"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/private_reporting_enabled.svg" alt="Private Reporting — Enabled"></a>
</p>

*How to report security concerns and help protect the integrity of this repository.*

</div>

---

### Scope

This policy covers security risks in the repository’s notebooks, educational materials, datasets, source code and software dependencies.

For bugs or academic corrections with no security impact, follow the [Contribution Guidelines](./CONTRIBUTING.md#english). If you suspect a security risk, use the private channel below.

---

### Safe Usage

- Review notebook cells before running them, especially shell commands, downloads and file operations.
- Check the source of datasets and models before loading them. Run unfamiliar code in an isolated environment without access to credentials or personal files.
- Check cells, saved outputs and metadata for secrets or personal data before sharing a notebook.

---

<a id="reporting-a-vulnerability"></a>

### Reporting Vulnerabilities

[Report a vulnerability privately on GitHub](https://github.com/eduardojr-pereira/data-science-knowledge-base/security/advisories/new). Include the following details when available.

| Field | What to include |
| --- | --- |
| Affected component | File, notebook cell, dependency, version or commit. |
| Description | What you observed and under which conditions. |
| Impact | Data, systems or users that could be affected. |
| Reproduction | Steps to reproduce the issue safely in an authorized environment. |
| Evidence | Redacted logs or screenshots and the CWE identifier, if known. |

> [!CAUTION]
> Keep vulnerability details out of public issues, discussions and pull requests. Remove credentials and sensitive data even from private reports.

---

### Vulnerability Management

Reports and dependency alerts are reviewed as time permits. We assess severity, whether the affected functionality is used and how exposed it is.

When selecting updates, we consider compatibility and the reproducibility of results. If a fix is unavailable, we track the issue and assess temporary measures, such as avoiding the affected functionality.

There is no guaranteed response time or bug bounty program.

Dependabot proposes Python version updates monthly, with at most one open Python version-update pull request per repository. Compatible updates for the same dependency are grouped across configured directories when supported. Security updates are handled separately. Review proposed changes in pull requests and validate compatibility and reproducibility before merging; do not merge automatically.

---

### Responsible Disclosure

Test only in authorized environments. Respect privacy, avoid disrupting services and share only what is needed to demonstrate the issue.

Coordinate public disclosure through the private report. If the issue involves third-party software, notify its maintainers privately when appropriate.

---

<a id="portugues"></a>

<div align="center">

# Política de Segurança

<p align="center"><a href="#english">Read in English</a></p>

<p align="center">
<a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/actions/workflows/github-code-scanning/codeql"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/codeql_enabled.svg" alt="CodeQL — Enabled"></a>
<a href="https://docs.github.com/en/code-security/tutorials/secure-your-dependencies/dependabot-quickstart"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/dependabot_enabled.svg" alt="Dependabot — Enabled"></a>
<a href="https://github.com/eduardojr-pereira/data-science-knowledge-base/security/advisories/new"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/security/private_reporting_enabled.svg" alt="Private Reporting — Enabled"></a>
</p>

*Como comunicar problemas de segurança e contribuir para a proteção e a integridade deste repositório.*

</div>

---

### Escopo

Esta política abrange riscos de segurança nos notebooks, materiais educacionais, conjuntos de dados, código-fonte e dependências de software do repositório.

Para relatar bugs ou propor correções acadêmicas sem impacto na segurança, siga as [Diretrizes de Contribuição](./CONTRIBUTING.md#portugues). Em caso de suspeita de risco à segurança, use o canal privado abaixo.

---

### Uso Seguro

- Revise as células antes de executá-las, especialmente comandos de terminal, downloads e operações com arquivos.
- Verifique a origem dos conjuntos de dados e modelos antes de carregá-los. Execute código desconhecido em um ambiente isolado, sem acesso a credenciais ou arquivos pessoais.
- Antes de compartilhar um notebook, confira se as células, as saídas salvas e os metadados contêm credenciais ou dados pessoais. Remova essas informações.

---

### Relato de Vulnerabilidades

[Comunique a vulnerabilidade em privado pelo GitHub](https://github.com/eduardojr-pereira/data-science-knowledge-base/security/advisories/new). Inclua as informações abaixo quando disponíveis.

| Campo | O que incluir |
| --- | --- |
| Componente afetado | Arquivo, célula do notebook, dependência, versão ou commit. |
| Descrição | O que você observou e em quais condições. |
| Impacto | Dados, sistemas ou usuários que podem ser afetados. |
| Reprodução | Etapas para reproduzir o problema com segurança em um ambiente autorizado. |
| Evidências | Logs ou capturas de tela sem dados sensíveis e o identificador CWE, se conhecido. |

> [!CAUTION]
> Não divulgue detalhes de vulnerabilidades em issues, discussões ou pull requests públicos. Remova credenciais e dados sensíveis até mesmo dos relatos privados.

---

### Gestão de Vulnerabilidades

Analisamos relatos e alertas de dependências conforme a disponibilidade. Avaliamos a gravidade do problema, o uso da funcionalidade afetada e seu grau de exposição.

Ao selecionar atualizações, consideramos a compatibilidade e a reprodutibilidade dos resultados. Enquanto não houver correção, acompanhamos o problema e avaliamos medidas temporárias, como evitar o uso da funcionalidade afetada.

Não há prazo garantido de resposta nem programa de recompensa por vulnerabilidades.

O Dependabot propõe atualizações de versões de dependências Python mensalmente, com no máximo um pull request aberto de atualização de versão Python por repositório. Atualizações compatíveis da mesma dependência são agrupadas entre os diretórios configurados quando houver suporte. As atualizações de segurança são tratadas separadamente. Revise as alterações propostas em pull requests e valide a compatibilidade e a reprodutibilidade antes do merge; não faça merge automático.

---

### Divulgação Responsável

Realize testes apenas em ambientes autorizados. Respeite a privacidade de outras pessoas, evite interromper serviços e compartilhe apenas o necessário para demonstrar o problema.

Combine a divulgação pública pelo canal privado do relato. Se o problema envolver software de terceiros, avise também os respectivos mantenedores em privado, quando apropriado.
