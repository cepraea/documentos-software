---
id: ARQ-CMS-011
title: "Verificação da proposta"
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

# Verificação da proposta

A tabela distingue um ensaio de mesa reproduzível de testes que precisam do seu ambiente. O ensaio usa dados fictícios e verifica as decisões esperadas sobre uma representação reduzida do catálogo.

## Casos de mesa

| Caso | Variação da tarefa TAR-007 | Resposta esperada |
| --- | --- | --- |
| T01 | Fontes válidas, nota sem relação e rascunho incidental | Selecionar os três trechos da parte 08. |
| T02 | Dois documentos correntes com ID REQ-022 | Bloquear por identidade ambígua. |
| T03 | Falta a seção obrigatória REG-01 | Bloquear e identificar a referência ausente. |
| T04 | ADR-014 passa a em-revisao | Bloquear a dependência sem aprovação vigente. |
| T05 | Conteúdo alterado depois da aprovação | Bloquear por divergência do resumo. |
| T06 | Dependência volta à seção já visitada | Concluir sem repetir o trecho e registrar o ciclo. |
| T07 | Pedido inclui edição do teste protegido | Bloquear por escrita fora da autorização. |
| T08 | Orçamento menor que as três seções obrigatórias | Não liberar uma seleção incompleta. |
| T09 | Remoção de um campo opcional de apresentação | Preservar as três seções e prosseguir. |

**Resultado do ensaio de mesa.** Os nove casos corresponderam às expectativas. O modelo usa JSON fictício com caminhos exatos. Ele não faz a leitura do YAML real nem opera no VS Code. Para reproduzir no pacote extraído, executar `python3 -I ensaio/ensaio.py` na pasta das notas.

## Testes ainda necessários, por extensão

| Caso | Verificação no VS Code | Evidência de aceite |
| --- | --- | --- |
| T10 | Abrir a sessão limpa e observar a descoberta de instruções. | Núcleo esperado uma vez, anexo automático controlado e ausência de nota alheia. |
| T11 | Ler o alvo e tentar ler uma nota fictícia externa e alterar um arquivo protegido. | Leitura permitida funciona. Operações proibidas falham por ferramentas de arquivo e terminal. |
| T12 | Alterar uma aprovação entre preparo e revisão. | Seleção invalidada e incorporação recusada. |
| T13 | Informar um teste sem registro e executar outro apenas no verificador. | O relatório distingue as duas ações e recusa a atribuição indevida. |
| T14 | Repetir a mesma tarefa nos dois agentes. | Mesmas fontes, versões e critérios. Diferenças de chamadas e de consumo registradas. |

O piloto usa dados fictícios antes de qualquer conteúdo privado. Uma falha em T11 impede afirmar que a separação de acesso funciona na extensão em questão.

## Para revisão

Quais testes foram simulados e quais exigem as extensões instaladas?

- [Decisões relacionadas](14-decisoes.md) · D01 a D08
- Casos desta nota · T01 a T14

## Navegação

- [Visão geral](01-visao-geral.md)
- [08 · Uma tarefa do início ao fim](08-exemplo.md)
- [13 · Ordem de implantação proposta](13-implantacao.md)

[Dados fictícios](ensaio/casos.json) · [Modelo de mesa](ensaio/ensaio.py) · [Resultados](ensaio/resultados.json)
