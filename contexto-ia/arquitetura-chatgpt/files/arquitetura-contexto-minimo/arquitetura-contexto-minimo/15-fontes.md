---
id: ARQ-CMS-015
title: "Referências técnicas"
type: arquitetura
status: rascunho
version: "0.1.0"
system: ambiente-desenvolvimento
owner: "a-definir"
created: 2026-12-28
updated: 2026-12-28
tags:
  - docs/arquitetura
  - contexto-minimo
aliases: []
---

# Referências técnicas

As fontes oficiais complementam os dois documentos fornecidos nos pontos que mudam a arquitetura. O comportamento das versões instaladas deve ser conferido no piloto. Links consultados em 28/12/2026.

## Obsidian e VS Code

- **F1 ·** [Obsidian — Propriedades](https://obsidian.md/help/properties) e [Busca](https://obsidian.md/help/plugins/search). Propriedades YAML e filtros de consulta para autoria. A seleção do projeto usa um leitor próprio e pode funcionar com a interface fechada.
- **F2 ·** [VS Code — Trabalho no WSL](https://code.visualstudio.com/docs/remote/wsl) e [Obsidian — Links internos](https://obsidian.md/help/links). Referências para abrir o projeto no Linux e preservar a navegação das notas.

## OpenAI Codex

- **F3 ·** [Descoberta das instruções em AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md). A descoberta segue a hierarquia até o diretório de trabalho e pode usar um arquivo de substituição. O limite padrão de 32 KiB dessa cadeia não é o orçamento de tokens da sessão.
- **F4 ·** [Aprovações e isolamento](https://learn.chatgpt.com/docs/agent-approvals-security) e [Comandos da extensão](https://learn.chatgpt.com/docs/developer-commands?surface=ide). Permissões de execução e autorização humana cumprem funções diferentes. Conferir também o contexto automático do editor.

## Anthropic Claude Code

- **F5 ·** [Memória, importações e regras por caminho](https://code.claude.com/docs/en/memory). Uma regra externa ligada por atalho simbólico tem condições específicas. A documentação informa que, após autorizar a importação externa, só carregam por essa via as regras sem `paths`. Não depender desse mecanismo para filtrar o cofre.
- **F6 ·** [Ferramentas disponíveis e busca](https://code.claude.com/docs/en/tools-reference). A documentação distingue a busca por `Bash` no WSL das condições em que aparecem `Glob` e `Grep`.
- **F7 ·** [Guia da extensão para VS Code](https://code.claude.com/docs/en/vs-code-guide). Seleção de texto, arquivo em foco e saída de terminal podem usar canais distintos.
- **F8 ·** [Permissões](https://code.claude.com/docs/en/permissions). Regras textuais de terminal não constituem por si mesmas uma fronteira de acesso aos arquivos.

## Ambiente isolado

- **F9 ·** [VS Code — Montagem da pasta de trabalho](https://code.visualstudio.com/remote/advancedcontainers/change-default-source-mount). Configurar explicitamente a origem do espaço de trabalho para evitar disponibilizar a raiz Git inteira.
- **F10 ·** [Docker — Montagem de diretórios do host](https://docs.docker.com/engine/storage/bind-mounts/). Conferir o modo somente leitura e eventuais montagens internas. A lista efetiva de acessos deve ser testada.

## Para revisão

Qual comportamento documentado precisa ser confirmado na instalação local?

- [Decisões relacionadas](14-decisoes.md) · D04 e D05
- [Verificação](11-testes.md) · T10, T11 e T14

## Navegação

- [Visão geral](01-visao-geral.md)
- [06 · A mesma tarefa nos dois agentes](06-codex-e-claude-code.md)
- [07 · Limites de acesso e aprovação](07-permissoes.md)
