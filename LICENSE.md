<a id="english"></a>

<p align="center"><a href="#portugues">Ler em português</a></p>

<div align="center">

# License

*Licensing terms for source code, educational content and third-party materials.*

</div>

---

<a id="mit"></a>

### Source Code — MIT

MIT License

Copyright (c) 2026 Eduardo Junior Pereira

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

---

<a id="cc-by-nc-4-0"></a>

### Educational Content — CC BY-NC 4.0

Original educational content is licensed under the [Creative Commons Attribution-NonCommercial 4.0 International License](https://creativecommons.org/licenses/by-nc/4.0/), only where the author holds the necessary rights.

---

### Licensing Scope and Third-Party Materials

These licenses apply only where the author holds the necessary rights; notebook code and educational prose may have different licenses. See also the [local code license](./LICENSE-CODE.txt).

<table>
<tr>
<td align="center" valign="middle"><a href="#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="MIT License"></a></td>
<td valign="middle"><strong>Source code</strong> | Scripts and original notebook code.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="CC BY-NC 4.0 License"></a></td>
<td valign="middle"><strong>Educational content</strong> | Original explanations, READMEs and guides.</td>
</tr>
<tr>
<td align="center" valign="middle">Third-party terms</td>
<td valign="middle"><strong>External content</strong> | Datasets, images, trademarks and other assets; their respective terms apply.</td>
</tr>
</table>

Publish reproducible notebook outputs whenever source-data rights, derived-data redistribution conditions, absence of sensitive information, and output integrity are established. The single root `.gitignore` does not exclude `outputs/` globally; it explicitly blocks certain local results whose provenance or redistribution rights remain unresolved, as well as unreviewed model binaries.

Ignore rules apply to untracked files; they do not remove or protect files already tracked by Git. Check the tracked state and staged diff separately.

> [!CAUTION]
> **Visible in Git does not mean approved for publication.**

Before committing any new dataset or generated output, review its source and usage rights (including derived-data restrictions), accidental personal/sensitive information, reproducibility and relevance; approve the specific files before staging. Use explicit Git paths and keep historical local files protected by `.gitignore` outside commits. Published third-party data are governed by their own license terms, not the repository’s MIT/CC BY-NC licenses. See the dataset registers for [area 03](./03_statistics/README.md#dataset-provenance), [area 09](./09_recommender_systems/README.md#dataset-provenance), and [area 10](./10_big_data_distributed_processing/README.md#dataset-provenance) for known limitations. The three Area 10 inputs (flights.csv, airports.csv and crx_data.data) are tracked in the published snapshot; consult their documented source-specific terms, attribution and unresolved provenance limitations before reuse or further redistribution.

A curated selection of core and further reading to deepen the study materials. Explore the references by study area. External links point to the referenced resources; hosted third-party materials remain subject to their source-specific terms; see the documented provenance and unresolved rights conditions where applicable.

---

<a id="portugues"></a>

<p align="center"><a href="#english">Read in English</a></p>

<div align="center">

# Licença

*Termos de licenciamento do código-fonte, conteúdo educacional e materiais de terceiros.*

</div>

---

### Código-fonte — MIT

O código-fonte original está licenciado sob a licença MIT. Consulte o [texto oficial em inglês](#mit).

---

### Conteúdo Educacional — CC BY-NC 4.0

O conteúdo educacional original está licenciado sob a [Creative Commons Atribuição-NãoComercial 4.0 Internacional](https://creativecommons.org/licenses/by-nc/4.0/deed.pt-br), somente quando o autor possui os direitos necessários.

---

### Licenciamento e Materiais de Terceiros

Estas licenças aplicam-se apenas aos materiais sobre os quais o autor possui os direitos necessários; o código dos notebooks e o texto educacional podem ter licenças diferentes. Consulte também a [licença local do código](./LICENSE-CODE.txt).

<table>
<tr>
<td align="center" valign="middle"><a href="#mit"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/mit.svg" alt="Licença MIT"></a></td>
<td valign="middle"><strong>Código-fonte</strong> | Scripts e código original dos notebooks.</td>
</tr>
<tr>
<td align="center" valign="middle"><a href="#cc-by-nc-4-0"><img src="https://raw.githubusercontent.com/eduardojr-pereira/design-system/main/assets/badges/licenses/cc_by_nc_4_0.svg" alt="Licença CC BY-NC 4.0"></a></td>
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

Seleção de leituras fundamentais e complementares para aprofundar os materiais de estudo. Consulte as referências por disciplina. Os links externos apontam para os recursos referenciados; materiais de terceiros hospedados permanecem sujeitos aos termos específicos de suas fontes; consulte a proveniência documentada e as condições de direitos ainda pendentes, quando aplicável.
