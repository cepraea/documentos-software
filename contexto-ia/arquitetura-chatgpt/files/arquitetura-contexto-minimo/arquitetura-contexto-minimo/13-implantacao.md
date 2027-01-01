---
id: ARQ-CMS-013
title: "Ordem de implantação proposta"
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

# Ordem de implantação proposta

Começar com um projeto, um requisito aprovado e dados fictícios. O primeiro marco é conseguir explicar cada trecho entregue ao agente e mostrar que uma informação externa à tarefa não foi exposta.

## Etapas e critérios de conclusão

| Ordem | Trabalho | Evidência para concluir |
| --- | --- | --- |
| 01 | Confirmar as três raízes permanentes e a área de execução. Registrar versões, modo de execução, pastas ativas e permissões de cada extensão. | Inventário datado. Nenhuma sobreposição. Acesso às extensões confirmado sem usar nova API. |
| 02 | Reservar identificadores e cadastrar um requisito, uma decisão, uma nota sem relação e um teste. | Registro de aprovação humana associado ao conteúdo exato. Consulta inversa do teste até a regra. |
| 03 | Criar a ação local Preparar contexto na janela de revisão. Desenvolver o índice e a seleção. | Mesmos dados produzem as mesmas seções. Repetir T01 a T09 com arquivos Markdown reais de teste. |
| 04 | Preparar a pasta isolada e a orientação curta. Ensaiar separadamente em cada extensão. | T10 e T11 demonstrados com arquivos fictícios. Nenhum acesso ao cofre completo. |
| 05 | Implementar a comparação externa, a invalidação por versão e a revisão. | T12 a T14 reproduzíveis. Uma falha impede incorporação automática. |
| 06 | Executar a comparação por agente e publicar os resultados para revisão. | Medições ou lacunas de telemetria identificadas, regressões listadas e decisão humana registrada. |

## Uso e retorno ao estado anterior

- **Mudança na documentação.** O autor edita a nota no Obsidian, submete a revisão e registra a aprovação. A seleção seguinte usa a versão aprovada. Uma sessão antiga não ganha autoridade sobre a nova versão.
- **Comandos do Claude.** Adaptar `/implementar-doc` para consumir a ficha liberada e `/documentar-codigo` para devolver uma sugestão. O responsável reserva o ID e a registra como `em-revisao`. O agente não modifica a nota aprovada.
- **Interrupção.** Preservar o manifesto, as evidências e a diferença de código em área privada. Descartar somente a pasta temporária identificada. Reiniciar com a revisão correta. Se houve integração no Git, qualquer reversão é uma decisão separada.

> **Fora da implantação inicial.** Conversão em massa de links, renomeação de notas, reconfiguração do agendamento diário, busca vetorial e exposição pública do acervo. Nenhuma dessas ações é necessária para ensaiar o mecanismo central.

## Para revisão

Quais evidências autorizam a passagem dos dados fictícios ao piloto?

- [Decisões relacionadas](14-decisoes.md) · D01 a D08
- [Verificação](11-testes.md) · T01 a T14

## Navegação

- [Visão geral](01-visao-geral.md)
- [07 · Limites de acesso e aprovação](07-permissoes.md)
- [11 · Verificação da proposta](11-testes.md)
