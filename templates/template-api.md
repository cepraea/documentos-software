---
id: API-001
title: Nome do Recurso ou Endpoint
type: api
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-servico
owner: "@seu-usuario"
paths:
  - "src/api/**/*.ts"
  - "src/routes/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/api
  - contrato
aliases: []
---

# {{title}}

## Visão Geral

Objetivo deste endpoint e regras de negócio principais.

## Contrato do Endpoint

- **Método e Rota:** `POST /api/v1/recurso`
- **Autenticação:** Bearer Token (JWT) / Escopo necessário: `recurso:write`
- **Rate Limit:** 60 requisições/minuto

### Parâmetros e Payload (Request)

```json
{
  "campo_obrigatorio": "string",
  "quantidade": 10
}
```

- `campo_obrigatorio` (string, obrigatório): regra de validação (ex.: mínimo 3 caracteres).
- `quantidade` (integer, opcional, padrão `1`): deve ser maior que zero.

### Respostas (Response)

- **`201 Created` (Sucesso):**

```json
{
  "id": "uuid-v4",
  "status": "criado"
}
```

- **`400 Bad Request`:** payload inválido ou falha de validação.
- **`401 Unauthorized`:** token ausente ou expirado.

## Critérios de Aceite / Testes

- [ ] Deve retornar `400` se `quantidade` for negativa.
- [ ] Deve persistir o registro e disparar evento de auditoria.
