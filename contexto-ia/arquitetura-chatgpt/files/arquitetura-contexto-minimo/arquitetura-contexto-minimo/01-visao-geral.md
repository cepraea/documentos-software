---
id: ARQ-CMS-001
title: "Contexto mínimo e suficiente"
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

# Contexto mínimo e suficiente

O Obsidian mantém os documentos do projeto. Antes de iniciar uma tarefa no VS Code, um programa local seleciona os trechos necessários e prepara uma pasta temporária para o Codex ou o Claude Code. A decisão sobre o que incorporar continua com você.

```mermaid
flowchart TD
  H["Responsável pela tarefa"] -->|"objetivo e limites"| S["Seletor local no WSL"]
  O["Obsidian • notas aprovadas"] -->|"regras e critérios"| S
  G["Git • versão do código"] -->|"arquivos permitidos"| S
  S -->|"seleção registrada"| P["Pasta da tarefa"]
  P -->|"sessão A"| C["Codex no VS Code"]
  P -->|"sessão B"| K["Claude Code no VS Code"]
  C -->|"alterações"| V["Verificação independente"]
  K -->|"alterações"| V
  V -->|"evidências"| D["Decisão humana"]
```

## O que muda no trabalho diário

1. Na janela de revisão, você escolhe a ação proposta **Preparar contexto**, informa o objetivo e indica o requisito ou arquivo-alvo. O seletor reutiliza os limites e o aceite já definidos.
2. O agente começa com instruções curtas. Recebe apenas regras aplicáveis, critérios, trechos de apoio e arquivos de trabalho autorizados.
3. Você recebe as alterações, os resultados dos testes e uma explicação de por que cada fonte entrou. No uso normal, um agente trabalha por vez. As duas sessões do desenho são alternativas.

> **Estado da proposta.** A pesquisa foi aceita para identificar meios de busca e leitura. A seleção automática, o isolamento e os ganhos de consumo ainda precisam de implementação e ensaio. Esta proposta não altera o Ubuntu, o cofre, o Git ou as extensões.

[Diagrama vetorial](fluxo.svg)

## Leitura por assunto

- [02 · Onde cada informação fica](02-ambiente-wsl.md)
- [03 · Como uma nota se torna elegível](03-notas-e-aprovacao.md)
- [04 · O que entra em uma tarefa](04-ficha-da-tarefa.md)
- [05 · Como selecionar e quando parar](05-selecao-de-contexto.md)
- [06 · A mesma tarefa nos dois agentes](06-codex-e-claude-code.md)
- [07 · Limites de acesso e aprovação](07-permissoes.md)
- [08 · Uma tarefa do início ao fim](08-exemplo.md)
- [09 · Da alteração à decisão humana](09-verificacao.md)
- [10 · Contrato técnico do seletor](10-contrato-do-seletor.md)
- [11 · Verificação da proposta](11-testes.md)
- [12 · Como medir mínimo e suficiente](12-medicao.md)
- [13 · Ordem de implantação proposta](13-implantacao.md)
- [14 · Decisões e rastreabilidade](14-decisoes.md)
- [15 · Referências técnicas](15-fontes.md)

Os identificadores ARQ-CMS são propostos para esta coleção. Conferir colisões antes de integrá-la a um cadastro existente. Mantenha as notas como rascunho até a revisão humana.
