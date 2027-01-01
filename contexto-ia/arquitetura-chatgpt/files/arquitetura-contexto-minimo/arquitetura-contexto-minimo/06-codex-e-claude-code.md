---
id: ARQ-CMS-006
title: "A mesma tarefa nos dois agentes"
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

# A mesma tarefa nos dois agentes

Ambos começam na raiz preparada da tarefa. O contrato comum é localizar o alvo, consultar as mesmas fontes e devolver evidências. Cada extensão pode realizar essas operações de uma forma diferente.

## Instrução de projeto proposta

Conteúdo ilustrativo para `AGENTS.md` na raiz da pasta da tarefa. A configuração de autoria existente fica preservada no repositório original.

```markdown
# Trabalho no projeto
1. Leia contexto/tarefa.md e identifique o alvo e os critérios.
2. Consulte os trechos obrigatórios indicados e localize o símbolo no alvo.
3. Se faltar uma regra, informe o critério afetado e a informação necessária.
4. Altere somente os arquivos de escrita autorizados.
5. Informe o que mudou, quais testes executou e o que ficou pendente.
6. Não aprove documentos, não edite controles e não publique alterações.
```

| Operação | Codex no VS Code | Claude Code no VS Code |
| --- | --- | --- |
| Carregar orientação | Conferir a pasta inicial, instruções globais e eventuais `AGENTS.override.md`. | Usar `CLAUDE.md` contendo apenas `@AGENTS.md`. Conferir se a importação está ativa. |
| Localizar um símbolo | Via `exec_command`, se disponível, `rg -n -F 'def buscar' src/catalogo/busca.py`. | No WSL, prever `Bash` com `grep` ou `find`. Usar `Grep` e `Glob` se expostos na sessão. |
| Ler o trecho | Por exemplo, `sed -n '18,32p' src/catalogo/busca.py` após a localização. | `Read` com início e quantidade delimitados, ou comando permitido equivalente. |
| Propor mudança | Edição pelo mecanismo disponível, como `apply_patch`. | Leitura do alvo seguida de `Edit`, conforme permissões da sessão. |

## Impedir entradas acidentais

- No Codex, conferir `/ide-context` quando disponível. No Claude Code, verificar **Attach Selection** e **Attach Open File**. No piloto, desativar os anexos automáticos disponíveis e manter o terminal sem dados alheios à tarefa.
- Conferir instruções pessoais, memórias, ferramentas conectadas e modo de aprovação. Registrar diferenças de versão. Usar uma conversa nova por tarefa e por condição de teste.
- Reservar `.claude/rules/` para orientações locais pequenas, quando necessárias. Importar em `CLAUDE.md` somente o núcleo curto. Não importar o acervo.

> **Por que mudar a ponte do texto original?** As regras externas do Claude Code acessadas por link simbólico têm restrições para `paths`. O campo `status` de uma nota também não funciona como autorização nativa. Por isso, o seletor verifica as propriedades antes da sessão. Ver fontes F3 a F7.

## Para revisão

O que cada agente carrega antes da primeira leitura dirigida?

- [Decisões relacionadas](14-decisoes.md) · D04
- [Verificação](11-testes.md) · T10 e T14

## Navegação

- [Visão geral](01-visao-geral.md)
- [04 · O que entra em uma tarefa](04-ficha-da-tarefa.md)
- [15 · Referências técnicas](15-fontes.md)
