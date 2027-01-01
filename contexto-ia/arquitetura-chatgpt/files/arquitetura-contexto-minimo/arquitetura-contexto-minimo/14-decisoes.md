---
id: ARQ-CMS-014
title: "Decisões e rastreabilidade"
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

# Decisões e rastreabilidade

Os códigos D01 a D08 identificam decisões propostas para revisão. As siglas O e R identificam as duas fontes descritas ao final. A coluna de origem permite voltar ao documento do Obsidian e aos itens da pesquisa. A coluna final indica como cada decisão poderá ser contestada ou confirmada.

| Decisão proposta | Origem e justificativa | Como avaliar |
| --- | --- | --- |
| D01 · Separar cofre e código no WSL | O §1.1 e §5.1. Evita confundir o cofre ativo com o repositório de exemplo. | Parte 02 e etapa 01. Conferir os caminhos resolvidos. |
| D02 · Selecionar por ID, estado, caminho e dependência | O §2 e §3. R A08–A13. Uma ocorrência textual ajuda a localizar, mas não concede aprovação. | Partes 03–05. T01 a T06 e T09. |
| D03 · Carregar orientação curta e trechos por tarefa | O §4.2 e §5.4. R A23, A24 e A37. Substitui a orientação de consultar todas as especificações por seleção explícita. | Partes 04–06. T08, T10 e T14. |
| D04 · Distribuir instruções por um único núcleo | O §5.2–5.4. R A41–A46. A ponte só importa as regras de início. As ferramentas disponíveis podem variar no WSL. | Parte 06. F3 a F7. T10 e T14. |
| D05 · Evitar atalhos amplos para o cofre | O §5.1–5.2. R A25–A31. A raiz de documentos e a pasta de regras têm funções distintas. | Parte 07. F5, F8 a F10. T07 e T11. |
| D06 · Verificar fora do agente e preservar a decisão humana | O §5.3–5.4. R A31.03–A31.13. Separa autor da alteração, verificador e responsável pelo aceite. | Parte 09. T12 e T13. |
| D07 · Medir suficiência e redução por agente | R A32–A40. Uma contagem de linhas não comprova economia de tokens. | Parte 12. Medir em A, B e C, por tarefa. |
| D08 · Manter o índice reconstruível | O §3, §4.5 e §6. R A21–A24. Evita centralizar a verdade em um índice ou exigir migração de todo o acervo. | Parte 10 e etapa 03. Reconstruir após renomear uma nota de teste. |

## Procedência e autoridade

**O · Documento fornecido.** “Fonte Única de Verdade (SSOT) — Obsidian Nativo no Ubuntu/WSL, Metadados YAML e Integração com VS Code, Claude Code e Codex”, referência de 27/12/2026. A descrição operacional é a informada pelo autor. Os caminhos e a instalação não foram reinspecionados.

**R · Pesquisa fornecida.** “Arquitetura, Governança e Contexto Frugal para OpenAI Codex e Anthropic Claude Code no VS Code”, no arquivo `Texto colado(20261228-032344).txt`. A aprovação comunicada pelo usuário alcança a identificação de ferramentas e comandos. As demais recomendações da pesquisa foram tratadas como propostas a avaliar.

## Para revisão

Qual fonte motivou a decisão e qual evidência mudaria a conclusão?

- Decisões desta nota · D01 a D08
- [Verificação](11-testes.md) · T01 a T14

## Navegação

- [Visão geral](01-visao-geral.md)
- [03 · Como uma nota se torna elegível](03-notas-e-aprovacao.md)
- [10 · Contrato técnico do seletor](10-contrato-do-seletor.md)
- [15 · Referências técnicas](15-fontes.md)
