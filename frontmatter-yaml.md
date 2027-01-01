---
id: DOC-004
title: Frontmatter YAML
type: guia
status: em-revisao
version: "[DEFINIR: versão documental]"
system: ambiente-desenvolvimento
owner: "[DEFINIR: responsável pela manutenção técnica]"
created: "[DEFINIR: data original de criação]"
updated: 2026-12-29
tags:
  - docs/governancia
aliases: []
---

# Frontmatter YAML

## Escopo

Este documento reúne exemplos de Frontmatter YAML e excertos de fontes sobre metadados e relações entre artefatos no Obsidian. Os exemplos não substituem o esquema normativo definido em [docs.md](./docs.md).

## Objetivo

Este documento apresenta referências rastreáveis para estruturar metadados e relações entre documentos.

## Resumo Executivo

O Frontmatter YAML registra metadados no início do arquivo. Os exemplos deste documento ilustram identificadores e relações; o leitor deve validar cada documento pelo esquema normativo de [docs.md](./docs.md).

Para implantar rastreabilidade bidirecional usando YAML frontmatter no Obsidian (sem depender de wikilinks, mantendo compatibilidade com editores como o VS Code), você deve padronizar metadados de relacionamento no cabeçalho de cada nota e automatizar a exibição dos vínculos reversos com consultas dinâmicas.
**Fonte dos trechos sobre relacionamentos e Dataview abaixo:** [analise-validacao-textual.md](<contexto-ia/arquitetura-chatgpt/analise-validacao-textual.md>) — “Rastreabilidade Bidirecional no YAML frontmatter”, linhas 1185–1243.

1. Estrutura de Caminhos e Metadados (YAML Frontmatter)
Utilize caminhos relativos ou a partir da raiz do cofre (vault) nos campos do frontmatter. Isso garante que agentes ou ferramentas externas leiam o caminho exato do arquivo enquanto o Obsidian reconhece o vínculo.
Exemplo no documento de origem (docs/adr/ADR-001.md):

```yaml
---
id: ADR-001
type: adr
status: accepted
specs:
  - docs/specs/SPEC-001.md
  - docs/specs/SPEC-002.md
---
```

```yaml
---
id: SPEC-001
type: spec
adrs:
  - docs/adr/ADR-001.md
tasks:
  - docs/tasks/TASK-010.md
---
```

1. Consulta Dinâmica no Obsidian (Dataview)
Para evitar a manutenção manual dos links nos dois sentidos e eliminar o risco de dessincronização, declare o vínculo apenas no documento filho (ex.: SPEC aponta para ADR) e exiba os filhos automaticamente no documento pai usando o plugin Dataview.
Insira o bloco abaixo no corpo do arquivo pai (ADR-001.md):

````markdown
## Especificações Vinculadas

```dataview
TABLE status AS "Status"
FROM "docs/specs"
WHERE contains(adrs, this.file.path)
```
````

* Como funciona: A função contains(adrs, this.file.path) compara o caminho completo do arquivo atual com a lista declarada no campo adrs de outras notas.
* Vantagem: Não exige [[wikilinks]] no YAML, mantendo o Markdown puro e legível para qualquer parser externo.

. Padronização com Templates e Linting
Para garantir que a rastreabilidade não quebre por erros de digitação:
• Templates (Templater ou Core Templates): Crie modelos pré-configurados para cada nível hierárquico já com as chaves YAML obrigatórias.
• Validação (Linter ou Frontmatter Markdown Links): Caso queira que o grafo nativo do Obsidian reconheça caminhos em texto puro no YAML sem usar colchetes duplos, ative o plugin comunitário Frontmatter Markdown Links ou utilize um script simples em Python/Node no seu fluxo de trabalho para validar se todos os caminhos listados no YAML existem no diretório.
Se você quiser, posso fornecer:
• Um script de validação em Python para checar automaticamente se os caminhos no YAML estão íntegros e sincronizados
• A configuração completa das consultas Dataview para uma hierarquia específica (ex.: ADR -> SPEC -> TASK)
Qual dessas opções ajuda mais no seu fluxo atual?
Para tornar esse template de ADR compatível com rastreabilidade bidirecional no Obsidian e legível por agentes no VS Code, você deve ajustar a sintaxe de datas e adicionar campos explícitos para os artefatos filhos (specs e tasks).
1. Template Atualizado e Corrigido
O seu template atual possui um erro de sintaxe YAML nos campos created e updated (o Obsidian interpreta { date }: como um objeto aninhado, não como uma string de data). Além disso, adicionar chaves diretas para os documentos derivados facilita a leitura por ferramentas externas.
```yaml
---
id: ADR-000
type: architecture
title: "{{title}}"
description: ""
version: 1.0.0
system: nome-do-sistema
owner: "@seu-usuario"
status: rascunho
created: "{{date}}"
updated: "{{date}}"
priority: mandatory
tags:
  - docs/adr
  - arquitetura
# Rastreabilidade Vertical (Ciclo de Vida)
specs: []
tasks: []
# Rastreabilidade Horizontal (Dependências e Governança)
superseded_by: ""
depends_on: []
related: []
# Escopo de Código
applies_to:
  - "**/*"
paths:
  - src/**/*.ts
aliases: []
---
```
Use o código com cuidado.
2. Como Operar a Bidirecionalidade Nesse Schema
Para evitar inconsistências entre arquivos sem usar [[wikilinks]], divida a responsabilidade entre o YAML e o corpo da nota:
• No documento filho (ex.: SPEC-001.md): Declare o caminho relativo exato da ADR pai no campo `depends_on` (ou em um campo `adrs`):
```yaml
depends_on:
  - docs/adr/ADR-000.md
```
Use o código com cuidado.
• No documento pai (ADR-000.md): Você tem duas opções para o campo specs no YAML:
	• Automação via Agente (Claude Code / Codex): Instrua o agente a preencher o caminho docs/specs/SPEC-001.md na lista specs: da ADR sempre que criar ou alterar uma especificação vinculada.
	• Visualização Dinâmica no Obsidian (Dataview): Deixe a lista `specs:` vazia (ou use-a apenas se o agente mantiver) e insira a consulta abaixo no rodapé do seu template de ADR para listar automaticamente tudo o que aponta para ela:
````markdown
## Artefatos Vinculados
```dataview
TABLE id AS "ID", type AS "Tipo", status AS "Status"
WHERE contains(depends_on, this.file.path) OR contains(related, this.file.path)
```
````
Use o código com cuidado.
3. Ajustes Recomendados nos Campos Existentes
• name vs. title: Seu template tem ambos vazios/genéricos. Remova name se não for usado por nenhum script específico, mantendo apenas title para evitar redundância e economizar tokens de contexto.
• applies_to vs. paths: Ambos definem globs de arquivos de código. Se não houver ferramentas distintas consumindo cada chave, consolide em apenas paths para manter o frontmatter enxuto.
Você gostaria de:
• Adaptar os templates de SPEC e TASK para espelhar exatamente essa estrutura de chaves?
• Criar uma regra de instrução (system prompt / CLAUDE.md) para obrigar os agentes no VS Code a sincronizar esses caminhos automaticamente?
## Excertos identificados nas fontes

| Fonte e localização | Excertos literais |
| --- | --- |
| [manual-obsidian.md](<./obsidian-plan/manual-obsidian.md>) · §1, linhas 31–35 | “Os metadados são armazenados em um bloco YAML frontmatter delimitado por três traços (---) nas primeiras linhas do arquivo, exibidos visualmente como um formulário editável.”<br>“Tipos de dados. O Obsidian reconhece formatos específicos: Texto, Lista (array), Número, Caixa de seleção (booleano), Data, Data e hora e Tags.”<br>“Propriedades padrão. O sistema já traz suporte nativo para tags (etiquetas), aliases (nomes alternativos para links) e cssclasses (estilos visuais personalizados).” |
| [Obsidian Include Syntax Resources.md](<./obsidian-plan/Obsidian Include Syntax Resources.md>) · §1, linhas 72–74 | “Os metadados são armazenados em um bloco **YAML frontmatter** delimitado por três traços (`---`) nas primeiras linhas do arquivo, exibidos visualmente como um formulário editável.” |
| [obsidian-ctx.md](<./obsidian-plan/obsidian-ctx.md>) · §2.2, linhas 396–398 | “Os metadados ficam em um bloco *YAML frontmatter* delimitado por `---` no início do arquivo e são exibidos como formulário editável:” |
| [obsidian.md](<./obsidian-plan/obsidian.md>) · §1.2, linhas 69–73 | “No Obsidian, os metadados (chamados nativamente de *Properties* ou Propriedades) funcionam como dados estruturados armazenados em um bloco *YAML frontmatter* delimitado por três traços (`---`) nas primeiras linhas do arquivo, exibidos visualmente como um formulário editável:” |
| [analise-validacao-textual.md](<contexto-ia/arquitetura-chatgpt/analise-validacao-textual.md>) · §2.2, linhas 941–944 | “Os metadados ficam em um bloco *YAML frontmatter* delimitado por `---` no início do arquivo e são exibidos como formulário editável:” |
**Fonte:** [analise-validacao-textual.md](<contexto-ia/arquitetura-chatgpt/analise-validacao-textual.md>) · “Preenchimento Rigoroso do Frontmatter YAML”, linhas 1402–1418.

```yaml
---
id: <PREFIXO-NNN>
title: <Título Claro Técnico e>
type: <api | requisito | adr>
status: em-revisao
version: 1.0.0
system: <nome-do-modulo-ou-sistema>
owner: "@ia-gerado"
paths:
  - "<caminho-exato-do-arquivo-analisado>"
created: 2026-12-27
updated: 2026-12-27
tags:
  - docs/<tipo>
  - engenharia-reversa
aliases: []
---
```

**Fonte:** [analise-validacao-textual.md](<contexto-ia/arquitetura-chatgpt/analise-validacao-textual.md>) · “Governança de Metadados (Frontmatter YAML)”, linhas 1449–1458.
> - **`status: aprovado`**: Fonte da verdade. Siga rigorosamente todas as regras, contratos e restrições descritas no documento.
> - **`status: rascunho` ou `em-revisao`**: **Pare antes de codar.** Avise o desenvolvedor que a especificação ainda não foi aprovada e aguarde confirmação explícita para prosseguir.
> - **`status: obsoleto`**: Ignore completamente este documento.
> - **`paths`**: Verifique se os arquivos que serão criados ou editados correspondem aos padrões glob listados nesta propriedade.
**[contexto-obsidian.md](<./obsidian-plan/contexto-obsidian.md>) ·** “Metadados” descreve dados do pacote obtidos por `dpkg -s` (Etapa 2, linhas 65–88), não propriedades YAML de notas. Nenhum trecho desse arquivo foi copiado como Frontmatter YAML.
