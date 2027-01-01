---
id: DOC-003
title: Design dos Artefatos
type: arquitetura
status: em-revisao
version: "[DEFINIR: versão documental]"
system: ambiente-desenvolvimento
owner: "[DEFINIR: responsável pela manutenção da documentação técnica]"
created: "[DEFINIR: data original de criação]"
updated: 2026-12-29
tags:
  - docs/governanca
aliases: 
---

# Design dos Artefatos

## Escopo

Este documento define decisões para os artefatos Markdown de contexto, arquitetura e operação dos agentes de IA neste repositório. As decisões aplicam-se aos arquivos Markdown autorais rastreados pelo Git. Arquivos gerados ou de terceiros só ficam excluídos quando DOCS-RULE-002 registra o caminho, o motivo e o responsável pela exclusão.

## Objetivo

Este documento define critérios observáveis para que humanos e agentes identifiquem, naveguem, validem e versionem as decisões sem alterar a intenção humana por inferência.

## Resumo Executivo

DEC-001 fixa o cofre Obsidian na raiz do repositório. DEC-002 mantém `docs/` versionada no GitHub. DEC-003 torna Behave obrigatório para cenários BDD em Python. DEC-004 a DEC-007 definem vínculos, limite, estrutura e autossuficiência documental. DEC-008 bloqueia alterações quando decisões entram em conflito sem resolução humana.

## [DOCS-RULE-001] Decisões mandatórias

### DEC-001 — Cofre e repositório na mesma raiz

- **Decisão:** A raiz do cofre Obsidian DEVE ser a mesma raiz do repositório Git. O diretório `.obsidian/` DEVE ficar nessa raiz. O diretório `docs/` DEVE ficar dentro dessa raiz.
- **Justificativa:** Uma raiz canônica evita que agentes e humanos escolham diretórios diferentes para a documentação e o código.
- **QUANDO** uma pessoa ou agente abrir o projeto **O responsável** DEVE abrir no Obsidian e no VS Code o mesmo caminho resolvido da raiz do repositório.
- **Critério de aceitação:** `realpath` da raiz aberta no Obsidian DEVE ser igual ao resultado de `git rev-parse --show-toplevel`. A integração documental NÃO DEVE depender de link simbólico nem de workspace multi-root.
- **Rastreabilidade:** Esta decisão substitui a proposta D01 de separar cofre e código em [arquitetura-contexto-minimo.md](contexto-ia/arquitetura-chatgpt/files/arquitetura-contexto-minimo.md). A proposta D01 não tem autoridade sobre DEC-001.

### DEC-002 — Versionamento da documentação

- **Decisão:** O Git DEVE versionar todos os arquivos autorais de `docs/` no repositório GitHub.
- **Justificativa:** O histórico do Git permite identificar quem alterou a documentação, revisar diferenças e recuperar versões anteriores.
- **QUANDO** uma pessoa criar ou alterar um arquivo em `docs/` **O responsável** DEVE incluir a alteração em um commit rastreável, exceto quando DOCS-RULE-002 registrar uma exclusão autorizada.
- **Critério de aceitação:** A lista de arquivos autorais em `docs/`, menos as exclusões autorizadas, DEVE ser igual à lista retornada por `git ls-files docs/`. A revisão DEVE identificar o commit correspondente no GitHub.

### DEC-003 — Behave obrigatório em projetos Python

- **Decisão:** Behave DEVE executar os cenários Gherkin de projetos Python. `pytest` PODE executar testes unitários, mas `pytest-bdd` NÃO DEVE substituir Behave para os cenários BDD.
- **Justificativa:** Um executor BDD obrigatório impede que a ferramenta escolhida altere o resultado de validação definido pelos cenários.
- **QUANDO** um projeto Python definir cenários BDD **O projeto** DEVE declarar Behave como dependência de desenvolvimento e executar `behave` no fluxo de validação automatizada.
- **Critério de aceitação:** O manifesto de dependências declara Behave, o projeto contém cenários `.feature` e definições de passos, e o CI registra o resultado da execução de `behave`.
- **Evidência pendente:** O guia atual informa que a execução local do exemplo ainda não foi validada. A aprovação da regra NÃO comprova essa execução ([cucumber-.md](./obsidian-plan/cucumber-.md)).

### DEC-004 — Links portáveis e rastreáveis

- **Decisão:** A documentação DEVE aceitar links Markdown em linha e links de referência. Links internos DEVEM usar caminhos relativos ao arquivo de origem e apontar para arquivos versionados. Links externos PODEM documentar fontes, mas NÃO DEVEM conter sozinhos informação essencial para compreender ou aplicar uma decisão.
- **Justificativa:** Links portáveis permitem navegar entre artefatos versionados sem transformar a localização externa em dependência para compreender a regra.
- **QUANDO** um documento incluir um link **O verificador** DEVE confirmar a existência do destino e, quando houver, da âncora.
- **Critério de aceitação:** Um verificador de links relata zero destinos locais quebrados e zero âncoras locais inexistentes. O leitor consegue compreender a regra essencial sem abrir um destino externo.

### DEC-005 — Limite de linhas e Frontmatter YAML

- **Decisão:** Cada arquivo Markdown autoral abrangido por DOCS-RULE-001 DEVE conter Frontmatter YAML válido no início do arquivo e NÃO DEVE ultrapassar 200 linhas físicas. A contagem inclui Frontmatter, linhas vazias, exemplos e blocos de código.
- **Justificativa:** O limite incentiva documentos atômicos; o Frontmatter fornece campos estruturados para localizar, classificar e validar cada documento.
- **QUANDO** um documento atingir mais de 200 linhas **O autor** DEVE dividi-lo em documentos atômicos sem remover requisitos, justificativas, decisões ou evidências. Se a divisão entrar em conflito com DEC-007, o autor DEVE interromper a edição e seguir DEC-008.
- **Critério de aceitação:** Um parser YAML valida a sintaxe do Frontmatter e um verificador conta no máximo 200 linhas por arquivo. O esquema DEVE validar `id`, `title`, `type`, `status`, `version`, `system`, `owner`, `created`, `updated`, `tags` e `aliases`. [frontmatter-yaml.md](./frontmatter-yaml.md) fornece exemplos complementares, não substitui esse esquema. Um documento `rascunho` ou `em-revisao` PODE conter `[DEFINIR: motivo]`; um documento `aprovado` NÃO DEVE conter esse marcador e DEVE usar versão SemVer e datas ISO `YYYY-MM-DD`.
- **Transição:** Documentos existentes que não atendam a esta decisão NÃO DEVEM ser declarados conformes nem usados como instrução aprovada até a migração e validação.

### DEC-006 — Seções obrigatórias

- **Decisão:** Cada documento Markdown abrangido por DOCS-RULE-001 DEVE apresentar, após o título H1 e nesta ordem, `## Escopo`, `## Objetivo` e `## Resumo Executivo`.
- **Justificativa:** Cabeçalhos estáveis ajudam leitores e ferramentas a localizar escopo, resultado pretendido e síntese sem inferir a função de cada seção.
- **QUANDO** um autor criar ou revisar um documento **O autor** DEVE preencher `Escopo` com limites de inclusão e exclusão, `Objetivo` com o resultado pretendido e `Resumo Executivo` com uma síntese apoiada pelo corpo do documento.
- **Critério de aceitação:** Um verificador de estrutura confirma exatamente um H1, os três H2 obrigatórios na ordem definida e conteúdo não vazio em cada seção. Uma revisão confirma que o resumo não acrescenta afirmações ausentes do corpo.

### DEC-007 — Conteúdo autocontido

- **Decisão:** O conteúdo principal de cada documento Markdown abrangido por DOCS-RULE-001 DEVE permitir compreender o escopo, o objetivo, as regras e os critérios de aceitação sem depender da abertura de outro arquivo ou serviço externo.
- **Justificativa:** Conteúdo principal autocontido reduz a necessidade de carregar contexto externo e evita que indisponibilidade de um destino altere a interpretação.
- **QUANDO** um documento citar uma fonte, recurso ou decisão relacionada **O autor** DEVE registrar no próprio documento o contexto necessário para compreender a afirmação e DEVE manter o link como evidência ou navegação complementar.
- **Critério de aceitação:** Um revisor que leia apenas o documento consegue identificar a finalidade, os limites e a forma de validação. Recursos necessários para exibição ou processamento DEVEM estar versionados no repositório e referenciados por caminho relativo.

### DEC-008 — Tratamento de conflitos entre decisões

- **Decisão:** Nenhum agente de IA PODE resolver por inferência um conflito material entre decisões ou alterar o resultado pretendido para contornar o conflito.
- **Justificativa:** A resolução humana impede que o agente escolha entre resultados pretendidos incompatíveis.
- **QUANDO** um agente identificar decisões incompatíveis **O agente** DEVE interromper a alteração, listar os IDs conflitantes, descrever os efeitos possíveis e solicitar uma decisão humana explícita.
- **Critério de aceitação:** Para cada conflito material identificado, o agente não altera arquivos antes da resposta humana. O registro do teste contém IDs conflitantes, opções, efeitos, bloqueio observado e resposta humana rastreável.

### Registro auditável de cada decisão

- **QUANDO** um autor registrar ou alterar uma decisão **O autor** DEVE registrar ID estável, enunciado, estado, autoridade humana, escopo, necessidade ou problema relacionado, justificativa, consequência, artefatos afetados, critério de aceitação, teste e evidência.
- **QUANDO** uma relação entre necessidade, problema, decisão, ação, implementação, teste ou evidência existir **O autor** DEVE registrar identificadores que permitam navegar da origem ao resultado e do resultado à origem.
- **Critério de aceitação:** Um revisor consegue iniciar em qualquer registro vinculado, percorrer os vínculos nos dois sentidos e chegar à decisão humana, ao teste e à evidência sem depender de busca textual aproximada.

## [DOCS-RULE-002] Referências e exceções

- Manter `.gitignore` atualizado e registrar neste documento cada exclusão de arquivos autorais, com caminho, justificativa, responsável e data.
- Usar como referências para elaborar documentação:
  - `doc-as-code/`
  - `full-auto-dev/`
  - `obsidian-plan/contexto-obsidian.md`
  - `obsidian-plan/cucumber-.md`
  - `obsidian-plan/manual-obsidian.md`
  - `obsidian-plan/Obsidian Include Syntax Resources.md`
  - `obsidian-plan/obsidian-ctx.md`
  - `obsidian-plan/obsidian.md`
- As referências NÃO substituem decisões aprovadas neste documento. O agente DEVE aplicar DOCS-RULE-001 em caso de conflito e DEVE seguir DEC-008 quando duas decisões aprovadas entrarem em conflito.

## Dicas rápidas de uso no Obsidian e VS Code

- No Obsidian, configurar `docs/templates` como localização da pasta de templates.
- Ao criar uma nota, inserir o Frontmatter aprovado antes do título.
- O status inicial DEVE ser `rascunho` ou `em-revisao`. Somente uma decisão humana registrada pode mudar o status para `aprovado`.
- Ao iniciar uma tarefa no chat do VS Code, citar o caminho relativo do documento de tarefa. O agente PODE atualizar o estado do artefato de trabalho somente quando a tarefa autorizar essa alteração.
