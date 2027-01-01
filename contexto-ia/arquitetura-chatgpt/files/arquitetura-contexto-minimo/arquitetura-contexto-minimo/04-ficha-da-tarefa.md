---
id: ARQ-CMS-004
title: "O que entra em uma tarefa"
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

# O que entra em uma tarefa

O seletor é um programa local proposto em Python, separado dos agentes. Sua entrada é uma tarefa delimitada. Sua saída é uma relação reproduzível de documentos, seções e arquivos, cada um com o motivo de inclusão.

## Ficha de trabalho

Exemplo fictício. A interface futura pode preencher os campos a partir do pedido e do cadastro do projeto. O responsável confirma o escopo se houver mais de uma interpretação que mude o resultado.

```yaml
tarefa: TAR-007
sistema: catalogo
acao: corrigir
objetivo: "Evitar que a busca de A1 retorne A10"
requisitos: ["REQ-022"]
aceite: ["REQ-022#CA-01"]
leitura: ["src/catalogo/busca.py", "tests/test_busca.py"]
escrita: ["src/catalogo/busca.py"]
restricoes: ["Preservar a assinatura da função"]
```

O controle associa a ficha a um agente, à revisão Git de base, à política vigente e aos testes de aceite. A lista de escrita precisa estar contida na de leitura para arquivos existentes. Um pedido de consulta pode ter escrita vazia. Uma correção requer alvo e critério observável. O agente não pode ampliar os campos por conta própria.

## Três níveis de contexto

| Nível | Conteúdo | Quando chega ao agente |
| --- | --- | --- |
| N0 · Orientação | `AGENTS.md` curto e uma referência em `CLAUDE.md`. | Na abertura da sessão. Explica onde começar e quando parar. |
| N1 · Tarefa | `contexto/tarefa.md` com objetivo, ação, limites, arquivos permitidos e índice das seções. | Primeira leitura explícita. Omite o catálogo completo e os corpos das demais notas. |
| N2 · Evidência | `contexto/trechos/` com as regras, critérios e dependências selecionados. Código e testes visíveis ficam nos seus caminhos relativos. | O agente consulta os trechos e os símbolos necessários antes de editar. Uma lacuna justificada pode exigir outra seleção. |

## Registro fora da sessão

O manifesto completo guarda ID da execução, revisão, regras do seletor, referência de cada aprovação, seção, versão, resumo do trecho, relação que o trouxe, caminhos, tamanhos e autorizações. Guarda também pedidos de ampliação e razões para recusas, sem reproduzir dados privados.

> **Visibilidade e consumo são medidas diferentes.** Um arquivo presente na pasta pode nunca ser lido. Uma busca pode examinar muitos bytes e devolver poucas linhas ao modelo. Registrar separadamente o que ficou disponível, o que foi retornado e o que a extensão efetivamente contabilizou.

## Para revisão

É possível ligar cada trecho a uma finalidade da tarefa?

- [Decisões relacionadas](14-decisoes.md) · D02 e D03
- [Verificação](11-testes.md) · T01 e T08

## Navegação

- [Visão geral](01-visao-geral.md)
- [08 · Uma tarefa do início ao fim](08-exemplo.md)
- [10 · Contrato técnico do seletor](10-contrato-do-seletor.md)
