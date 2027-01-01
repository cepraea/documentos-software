---
id: ARQ-CMS-009
title: "Da alteração à decisão humana"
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

# Da alteração à decisão humana

A execução produz uma proposta de mudança. O verificador usa uma cópia limpa da versão inicial, aplica somente as diferenças admitidas e executa os testes de aceitação em um ambiente separado do agente.

## Ciclo de verificação

1. **Conferir a base.** Recalcular as referências de código e documentos e consultar as aprovações vigentes. Se uma delas mudou, invalidar a seleção e preservar a proposta para revisão.
2. **Conferir as alterações.** Comparar o estado inicial com a árvore final da pasta de trabalho, incluindo arquivos novos, removidos, renomeados e ignorados. Rejeitar caminhos externos, atalhos, tipos de arquivo inesperados e mudanças fora da lista permitida.
3. **Reproduzir.** Aplicar o conjunto admitido a uma cópia limpa. Executar os testes de aceite protegidos em ambiente descartável e sem segredos. O código proposto também precisa de isolamento durante a verificação.
4. **Confrontar.** Para cada afirmação de execução feita pelo agente, procurar um evento correspondente, com execução, comando, alvo, resultado e momento. Registrar à parte os testes realizados pelo verificador.
5. **Decidir.** Entregar diferenças, critérios cobertos, falhas, lacunas e registros ao responsável. Somente ele autoriza incorporação ao Git ou publicação de nova versão documental.

## Estados da entrega

| Resultado | Condição | Ação |
| --- | --- | --- |
| `PENDENTE` | Execução ainda sem documentação suficiente ou teste indisponível. | Preservar o trabalho e obter a evidência faltante. |
| `BLOQUEADA` | Escopo violado, conflito material, base desatualizada ou controle comprometido. | Não incorporar. Reabrir a seleção ou a autorização. |
| `CORRIGIR` | Teste falhou com escopo e base válidos. | Entregar ao agente só o erro pertinente e retomar E2. |
| `EM_REVISAO` | Verificações técnicas concluídas com sucesso e relato adequado. | Aguardar decisão humana identificada. |

Uma decisão humana identificada conclui a revisão como `ACEITA` ou `DEVOLVIDA`. O registro liga tarefa, versão de código, fontes, alterações, teste, resultado e decisão. A consulta inversa parte do teste ou da nota para localizar as tarefas afetadas.

> **Exemplo de evidência.** Se o agente disser “executei o teste” sem um registro verificável, a afirmação fica sem comprovação. Um teste posterior aprovado pelo verificador comprova somente a execução posterior. O sistema pode recusar o aceite do relato. Não promete impedir a geração de uma frase falsa.

## Para revisão

Como distinguir um teste executado pelo agente de um teste feito pelo verificador?

- [Decisões relacionadas](14-decisoes.md) · D06
- [Verificação](11-testes.md) · T12 e T13

## Navegação

- [Visão geral](01-visao-geral.md)
- [07 · Limites de acesso e aprovação](07-permissoes.md)
- [13 · Ordem de implantação proposta](13-implantacao.md)
