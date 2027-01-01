---
id: DOC-002
title: Convenção para Registro de Históricos de Mensagens
type: guia
status: rascunho
version: 1.0.0
system: validacao-textual
owner: "@ia-gerado"
paths:
  - "validacao-textual/analise-validacao-textual.md"
created: 2026-12-29
updated: 2026-12-29
tags:
  - docs/guia
  - historico-conversacional
aliases: []
---

# Convenção para Registro de Históricos de Mensagens

## 1. Objetivo e escopo

Esta convenção define como registrar mensagens humanas e respostas de IA como evidência histórica identificável, navegável e auditável. A convenção separa o conteúdo de origem das classificações e conclusões produzidas durante a análise.
O registro abrange assunto, escopo, objetivo, necessidades, problemas, regras, ações, critérios de aceitação, verificações, validações e decisões explícitas.

## 2. Necessidades e problemas tratados

| ID | Necessidade ou problema |
| --- | --- |
| N-01 | O leitor precisa localizar uma mensagem sem depender de numeração repetida ou descontínua. |
| N-02 | O leitor precisa navegar da resposta à mensagem respondida e vice-versa. |
| N-03 | O leitor precisa distinguir texto original de análise posterior. |
| P-01 | Índices de exportação podem se repetir entre participantes ou omitir números. |
| P-02 | Objetivos, propostas, avaliações e decisões podem ser confundidos se forem registrados como uma única conclusão. |
| P-03 | Resumos sem referência de origem não permitem confirmar a interpretação. |

## 3. Regras normativas

1. **REG-01 — Integridade:** QUANDO O responsável registrar uma mensagem, O responsável DEVE preservar o conteúdo original sem inserir interpretações dentro do texto da mensagem.
2. **REG-02 — Identidade:** QUANDO O responsável registrar uma mensagem, O responsável DEVE atribuir um ID único, imutável e independente do índice original.
3. **REG-03 — Origem:** QUANDO O responsável atribuir um ID, O responsável DEVE preservar o índice, autor, data e hora originais disponíveis em campos separados.
4. **REG-04 — Resposta:** QUANDO uma mensagem responder a outra, O responsável DEVE registrar o ID da mensagem respondida.
5. **REG-05 — Proveniência:** QUANDO O responsável criar uma anotação analítica, O responsável DEVE apontar o ID da mensagem e o trecho de origem que sustenta a anotação.
6. **REG-06 — Separação:** QUANDO uma anotação não fizer parte do texto original, O responsável DEVE armazená-la em metadados ou em um registro analítico separado.
7. **REG-07 — Atomicidade:** QUANDO O responsável criar uma anotação, O responsável DEVE registrar uma única afirmação ou decisão por registro.
8. **REG-08 — Classificação:** QUANDO O responsável classificar um registro, O responsável DEVE escolher um único tipo primário da taxonomia da Seção 5.
9. **REG-09 — Inferência:** QUANDO a fonte não declarar um dado explicitamente, O responsável DEVE marcar a anotação como inferida e registrar a justificativa.
10. **REG-10 — Decisões:** QUANDO O responsável registrar uma decisão, O responsável DEVE identificar o decisor, o conteúdo decidido, a condição, a data e o estado de aprovação.
11. **REG-11 — Respostas da IA:** QUANDO a IA apresentar uma proposta ou avaliação, O responsável DEVE registrá-la como proposta ou avaliação até que uma mensagem humana confirme sua adoção.
12. **REG-12 — Verificabilidade:** QUANDO O responsável declarar um critério atendido, O responsável DEVE vincular o critério a uma evidência observável e a um método de verificação.
13. **REG-13 — Correções:** QUANDO O responsável corrigir metadados, O responsável DEVE manter o ID e registrar a alteração sem substituir o conteúdo original.
14. **REG-14 — Links:** QUANDO O responsável criar uma referência a uma mensagem ou artefato, O responsável DEVE usar um link relativo válido ou um destino interno estável.

## 4. IDs e campos mínimos

O responsável DEVE usar os prefixos `MSG-U-NNNN` para mensagens do utilizador e `MSG-IA-NNNN` para respostas da IA. O responsável DEVE incrementar a sequência separadamente por prefixo e nunca reutilizar IDs.
Cada registro de mensagem DEVE conter:

| Campo | Conteúdo |
| --- | --- |
| `id` | ID estável da mensagem. |
| `speaker` | `utilizador` ou `ia`. |
| `source_ref` | Índice e posição da mensagem na fonte, por exemplo `#1`, linhas ou âncora. |
| `timestamp` | Data e hora originais; usar `[DEFINIR: timestamp ausente]` quando a fonte não informar. |
| `reply_to` | ID da mensagem respondida; usar `null` quando não houver resposta identificável. |
| `content_ref` | Link para o texto original e sua localização. |

Cada anotação DEVE conter `annotation_id`, `message_id`, `type`, `statement`, `source_ref`, `status` e `relations`. O identificador da anotação DEVE seguir `ANN-NNNN`.

## 5. Taxonomia e granularidade

O responsável DEVE usar um destes tipos primários:

- `assunto`: tema geral compartilhado pelo histórico.
- `escopo`: limites do que a mensagem cobre ou exclui.
- `objetivo`: resultado pretendido por um participante.
- `necessidade`: capacidade ou informação necessária.
- `problema`: condição existente que impede ou dificulta o objetivo.
- `regra`: obrigação ou restrição normativa.
- `acao`: atividade solicitada, executada ou proposta; registrar o estado.
- `criterio_aceitacao`: condição observável para aceitar um resultado.
- `decisao`: escolha explícita feita por um participante.
- `avaliacao`: conclusão ou julgamento apresentado pela IA ou pelo utilizador.
- `verificacao`: inspeção de conformidade com requisito ou regra.
- `validacao`: demonstração de adequação ao objetivo ou uso pretendido.

Cada anotação DEVE identificar um único ator, uma única intenção ou afirmação e sua origem. O responsável DEVE dividir frases que contenham objetivos, ações ou decisões independentes em registros distintos.

## 6. Registro de decisões e estados

O responsável DEVE distinguir `proposta`, `pendente`, `aceita`, `rejeitada` e `substituída`. O responsável DEVE atribuir `aceita` ou `rejeitada` somente quando uma mensagem explícita identificar a decisão e seu decisor.
O responsável DEVE registrar separadamente:

- a decisão humana;
- a avaliação da IA;
- a proposta da IA;
- a confirmação humana de adoção ou rejeição.
Uma declaração de aprovação da IA não constitui aprovação humana, salvo se o utilizador delegar explicitamente essa autoridade.

## 7. Exemplos

### Exemplo válido

```markdown
## MSG-U-0001 — Utilizador — source #1 — 2026-12-28 00:24
[Conteúdo original preservado integralmente.]
<!-- Anotações em registro separado:
ANN-0001 | MSG-U-0001 | objetivo | Identificar possibilidades de análise, verificação e validação. | fonte: pedido inicial | status: explícito
-->
## MSG-IA-0001 — IA — source #1 — responde a MSG-U-0001
[Resposta original preservada integralmente.]
```

O exemplo mantém o índice original `#1` como referência, mas usa IDs distintos para as duas mensagens.

### Exemplo inválido

```markdown
## #1 — Conversa
O utilizador pede pesquisa e a IA aprova o projeto.
```

O exemplo é inválido porque combina dois participantes, duas mensagens e duas interpretações em um registro sem IDs, origem individual ou distinção entre pedido e decisão.

### Exemplo válido de decisão

```text
DEC-0001 | decisor: utilizador | fonte: MSG-U-0005
conteúdo: aprovar a pesquisa se ela identificar as ferramentas e os comandos usados para buscar informações
status: explícita; condição: critério atendido conforme avaliação registrada em MSG-IA-0006
```

### Exemplo inválido de decisão

```text
DEC-0001 | decisor: utilizador | status: aceita
fonte: MSG-IA-0010 | motivo: a IA propôs a arquitetura
```

O exemplo é inválido porque uma proposta da IA não comprova adoção pelo utilizador.

## 8. Critérios de aceitação

O registro atende à convenção somente quando:

1. Cada mensagem de utilizador e resposta da IA possui ID único.
2. Cada resposta aponta para a mensagem respondida quando a relação estiver explícita.
3. O conteúdo original permanece recuperável e separado das anotações.
4. Cada anotação tem um tipo, uma origem e uma granularidade atômica.
5. Cada objetivo, ação, critério e decisão possui ator e estado identificáveis.
6. Toda inferência está marcada e justificada.
7. Toda decisão aceita ou rejeitada possui decisor e evidência textual.
8. Todo link interno aponta para um registro existente.
9. Nenhuma anotação declara aprovação humana com base apenas em texto da IA.

## 9. Verificação e validação observáveis

| Mecanismo | Tipo | Evidência de aprovação |
| --- | --- | --- |
| Parser YAML | Verificação estrutural | Frontmatter e registros parseiam sem erro. |
| Validador de IDs | Verificação estrutural | Nenhum ID duplicado; todos seguem o padrão definido. |
| Verificador de referências | Verificação de links | Todo `reply_to`, `message_id`, `source_ref` e destino interno existe. |
| Comparação com a fonte | Verificação de integridade | O texto original coincide com a fonte, exceto cabeçalhos e formatação permitidos. |
| Revisão semântica | Validação humana | Cada anotação é sustentada pelo trecho citado e não transforma proposta em decisão. |
| Teste de amostra | Validação operacional | Um revisor localiza a fonte e reconstrói autor, objetivo e estado sem inferência não marcada. |

O validador DEVE falhar com erro explícito quando encontrar ID duplicado, referência inexistente, mensagem sem fonte ou decisão sem decisor. O revisor DEVE registrar resultado, data, responsável e evidência para cada critério.

## 10. Aplicação ao histórico de referência

- O histórico de referência contém o índice `#1` tanto na primeira mensagem do utilizador quanto na resposta da IA, seguido por índices posteriores descontínuos.
- O responsável DEVE preservar esses índices em `source_ref` e atribuir IDs independentes às mensagens.
- O histórico também registra uma mudança de objetivo: a conversa começa com a avaliação da pesquisa e depois direciona o trabalho para projetar a arquitetura do ambiente.
- O responsável DEVE representar essa mudança como objetivos ligados às mensagens de origem, sem reescrever o objetivo inicial como se fosse igual ao objetivo posterior.
- O responsável DEVE manter a mensagem do utilizador, a resposta da IA, a aprovação declarada pela IA e a escolha posterior do utilizador como registros separados e vinculados.
