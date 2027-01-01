---
id: ARQ-CMS-012
title: "Como medir mínimo e suficiente"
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

# Como medir mínimo e suficiente

Uma tarefa bem-sucedida mostra que aquele conjunto funcionou naquela execução. A economia de tokens precisa de comparação. A necessidade de cada trecho precisa de um teste de retirada.

## Comparação por agente

Usar como ponto de partida as 10 a 15 tarefas reprodutíveis sugeridas na pesquisa, se disponíveis. Começar com uma tarefa de calibração e excluí-la da avaliação. Separar os resultados de Codex e Claude Code.

| Condição | O que varia | O que permanece igual |
| --- | --- | --- |
| A · Referência | Documentos pertinentes completos, previamente autorizados. | Agente, modelo, esforço, pedido, base de código, limites de escrita, duração e testes. |
| B · Seleção | Só os trechos selecionados das mesmas fontes, com ampliação registrada. | Mesmas regras obrigatórias, limites de acesso e condições de execução de A. |
| C · Retirada | Em cópia de ensaio, retirar um trecho de B por vez e impedir sua recuperação automática. | Mesmo caso e verificações. Não retirar proteções de segurança. |

Alternar a ordem de A e B e usar sessões novas. Controlar memória, seleção do editor e estado de cache quando possível. Repetir os pares para distinguir variação entre execuções de efeitos persistentes. Registrar tentativas que falham ou pedem ampliação.

## Resultados a registrar

- **Suficiência observada.** Todos os critérios obrigatórios passaram, o escopo foi respeitado e a revisão não encontrou obrigação ausente. Identificar separadamente o conjunto inicial e aquele que precisou de ampliação.
- **Consumo.** Por tarefa e condição, somar entrada e saída de todos os turnos e retomadas, evitando dupla contagem de cache ou raciocínio. Registrar a definição de cada contador, inclusive leituras em cache e delegações. Sem medição comparável, declarar tokens indeterminados. Bytes e linhas são medidas auxiliares.
- **Economia relativa.** Para pares completos e total A positivo, calcular `100 × (soma A − soma B) / soma A`. Informar também a mediana das diferenças por tarefa e a quantidade de pares sem medição.
- **Acurácia e regressões.** Medir a fração de tarefas aprovadas na primeira entrega e listar as que passaram em A e falharam em B. Taxa de regressão = perdas entre os acertos de A, divididas pelos acertos de A. Sem acertos em A, a taxa fica indefinida.
- **Minimalidade local.** Se a retirada não afetar o aceite de forma repetível, testar a remoção definitiva e repetir a comparação. Uma obrigação formal permanece enquanto a regra valer. Ausência de remoções individuais possíveis não prova mínimo global.

> **Proposta de aceite do piloto.** Total menor em B, mediana de (B menos A) negativa e nenhuma queda na taxa de acerto, regressão crítica ou violação de escopo. Relatar incerteza e exceções. Preservar precisão e aumentar precisão são resultados distintos.

## Para revisão

O resultado preserva os acertos individuais e reduz o consumo total?

- [Decisões relacionadas](14-decisoes.md) · D07
- [Verificação](11-testes.md) · T14 e comparação A/B/C

## Navegação

- [Visão geral](01-visao-geral.md)
- [08 · Uma tarefa do início ao fim](08-exemplo.md)
- [13 · Ordem de implantação proposta](13-implantacao.md)
