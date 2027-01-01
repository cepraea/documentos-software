---
id: ARQ-CMS-003
title: "Como uma nota se torna elegível"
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

# Como uma nota se torna elegível

O seletor lê o cabeçalho YAML, a área de propriedades no início de cada nota. A aprovação vale para uma versão específica do conteúdo. Uma edição posterior precisa ser reconhecida antes de orientar outra implementação.

## Exemplo de nota fictícia no cofre

```markdown
---
id: REQ-022
title: Consulta por identificador
type: requisito
status: aprovado
version: "1.0.0"
system: catalogo
owner: "responsavel-exemplo"
created: 2026-12-26
updated: 2026-12-27
paths: ["src/catalogo/busca.py"]
requires: ["ADR-014#REG-01"]
tags: ["docs/requisito"]
aliases: []
---

# Consulta por identificador

## RN-01 Correspondência
A consulta deve comparar o identificador inteiro.

## CA-01 Resultado observável
Buscar A1 em uma coleção que contém somente A10 deve retornar vazio.
```

## Contrato proposto para a seleção

- **Identidade.** A chave é o par `system + id`. Exigir uma única nota corrente por chave na pasta do projeto. Arquivar históricos fora dessa pasta e impedir a reutilização do ID. Cada versão tem um resumo SHA-256 do conteúdo para detectar mudanças.
- **Elegibilidade.** Exigir `status: aprovado` e registro humano correspondente a sistema, ID, versão e resumo, com autor e data, em área protegida. O resumo identifica bytes. O registro humano identifica a decisão. Documento legado sem esse registro fica disponível para revisão.
- **Alcance.** `paths` indica os caminhos de código aos quais a nota se aplica. O sistema de seleção interpreta esse campo. A permissão de escrita é definida separadamente pela tarefa.
- **Dependência.** `requires` é uma extensão proposta. Cada valor aponta a uma seção obrigatória no mesmo sistema. Um link Markdown comum serve à navegação humana. Não amplia a leitura automaticamente.

> **Portabilidade.** Usar nomes de nota em minúsculas com hífens e links relativos com extensão `.md`. Os códigos de seção são chaves de busca, independentes das âncoras do editor. Manter títulos naturais e admitir várias seções na mesma nota. As 50 a 150 linhas sugeridas no texto servem como orientação editorial.

## Para revisão

Como impedir que uma alteração posterior à aprovação entre na tarefa?

- [Decisões relacionadas](14-decisoes.md) · D02
- [Verificação](11-testes.md) · T02 a T05

## Navegação

- [Visão geral](01-visao-geral.md)
- [10 · Contrato técnico do seletor](10-contrato-do-seletor.md)
- [04 · O que entra em uma tarefa](04-ficha-da-tarefa.md)
