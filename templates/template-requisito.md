---
id: REQ-001
title: Nome Funcional do Requisito
type: requisito
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-modulo
owner: "@seu-usuario"
paths:
  - "src/modules/modulo/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/requisito
aliases: []
---

# {{title}}

## Descrição Funcional

Como [perfil de usuário], quero [ação desejada] para que [benefício/valor de negócio].

## Regras de Negócio

1. **RN01:** detalhe a condição ou cálculo exato.
2. **RN02:** especifique exceções ou bloqueios.

## Requisitos Não Funcionais

- **Desempenho:** tempo máximo de resposta esperado (ex.: `< 200ms`).
- **Segurança / Privacidade:** restrições de acesso ou mascaramento de dados (LGPD).

## Critérios de Aceite (Dado / Quando / Então)

- **Cenário 1: Fluxo Principal**
  - **Dado** que o usuário possui permissão válida,
  - **Quando** executar a ação X com dados válidos,
  - **Então** o sistema deve registrar Y e retornar confirmação.
- **Cenário 2: Tratamento de Erro**
  - **Dado** um dado inválido ou fora do prazo,
  - **Quando** tentar submeter,
  - **Então** o sistema deve bloquear e exibir a mensagem Z.

## Rastreabilidade

- **ADRs relacionados:** [ADR-001](../adr/adr-001-exemplo.md)
- **APIs impactadas:** [API-001](../api/api-001-exemplo.md)
```

---