---
id: ARQ-CMS-008
title: "Uma tarefa do início ao fim"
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

# Uma tarefa do início ao fim

Exemplo fictício de manutenção de um catálogo. O pedido é corrigir a busca para que o identificador A1 não encontre A10. O exemplo ilustra o fluxo e não cria uma regra do seu produto.

## O que você digitaria

> “Corrija a busca de REQ-022 no sistema catalogo. Preserve a assinatura de buscar. Altere apenas src/catalogo/busca.py. Demonstre o resultado para A1 e A10.”

A ficha da parte 04 representa esse pedido. O cadastro do projeto associa o alvo a um teste de apoio. O seletor registra por que cada item é oferecido ou excluído.

| Candidato | Decisão | Motivo |
| --- | --- | --- |
| `REQ-022#RN-01` | Incluir | Exige igualdade do identificador completo. |
| `REQ-022#CA-01` | Incluir | Define o que observar ao procurar A1 quando só há A10. |
| `ADR-014#REG-01` | Incluir | Dependência explícita. O contrato fictício representa ausência de resultado por lista vazia. |
| `src/catalogo/busca.py` | Ler e editar cópia | Alvo autorizado. A consulta começa no símbolo `buscar`. |
| `tests/test_busca.py` | Ler cópia | Teste de apoio. A suíte de aceite permanece fora da sessão. |
| `ADR-014#REG-02` e `REQ-099` | Excluir | Outra seção da mesma decisão e outra nota, ambas sem vínculo com o pedido. |
| `ADR-015` em revisão | Excluir | Nota incidental sem aprovação. Seria bloqueante se fosse uma dependência obrigatória. |

## O que o agente recebe

```text
TAR-007 • catalogo • corrigir
Alvo editável   src/catalogo/busca.py
Apoio           tests/test_busca.py
Obrigatórios    REQ-022#RN-01, REQ-022#CA-01, ADR-014#REG-01
Restrição       preservar a assinatura de buscar
Aceite          CA-01 e verificação da assinatura
```

Na pasta proposta, o índice liga cada ID ao trecho. Por exemplo, `REQ-022#CA-01` leva a `contexto/trechos/req-022-ca-01.md`. O agente localiza a função, consulta apenas a região necessária e propõe a alteração. O verificador testa o caso negativo, uma correspondência exata e a preservação da assinatura.

**Se faltar informação.** Se o contrato de retorno não estiver disponível, o seletor aponta `ADR-014#REG-01` e bloqueia a edição. Se faltar apenas um apelido da nota, registra a ausência e prossegue. Nenhuma dessas situações justifica expor o cofre completo.

## Para revisão

A mesma decisão contém uma seção útil e outra que pode ser excluída?

- [Decisões relacionadas](14-decisoes.md) · D02 e D03
- [Verificação](11-testes.md) · T01, T03 e T06

## Navegação

- [Visão geral](01-visao-geral.md)
- [03 · Como uma nota se torna elegível](03-notas-e-aprovacao.md)
- [05 · Como selecionar e quando parar](05-selecao-de-contexto.md)
