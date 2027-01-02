---
id: ADR-000
type: architecture
description:
title: "{{title}}"
version: 1.0.0
system: nome-do-sistema
owner: "@seu-usuario"
status: rascunho
created:
  "{ date }":
updated:
  "{ date }":
priority: mandatory
tags:
  - docs/adr
  - arquitetura
superseded_by: ""
depends_on: []
related: []
paths:
  - src/**/*.ts
aliases: []
---

# {{title}}

## 1. Contexto e Problema

Qual cenário técnico ou limitação motivou esta decisão?
Descreva o cenário técnico atual, restrições e o problema que precisa ser resolvido.

## 2. Decisão Tomada

O que foi decidido de forma direta e acionável para a implementação.
Por que essa abordagem resolve o problema melhor que as alternativas.

## 3. Alternativas Descartadas

* **Opção A (Escolhida):** breve descrição. Motivo pelo qual não foi escolhida.
* **Opção B:** Motivo pelo qual não foi escolhida. breve descrição.

## 4. Diretrizes para o Código

* **Obrigatório fazer:** Padrão ou biblioteca que deve ser usado a partir de agora.
* **O que fazer:** regras obrigatórias ao escrever código nos `paths` listados.
* **O que evitar:** antipadrões ou bibliotecas proibidas por esta decisão.
* **Proibido fazer:** Antipadrões ou abordagens que não devem mais ser introduzidas.

## 5. Consequências

* **Positivas:** ganhos de desempenho, manutenção ou segurança.
* **Negativas / Trade-offs:** complexidade adicional ou limitações aceitas.
