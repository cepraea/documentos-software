---
id: REF-EXM-001
title: Exemplos Validos e Invalidos de Catalogacao e Consulta
type: guia
status: ativo
version: 2.0.0
system: validacao-textual
owner: "@davis"
paths:
  - "docs/ref-exemplos.md"
created: 2027-01-01
updated: 2027-01-01
tags:
  - docs/referencia
  - exemplos
aliases: []
---

# Exemplos Validos e Invalidos de Catalogacao e Consulta

> Voltar ao nucleo normativo: [Guia Unificado de Catalogacao](./guia-catalogacao-historicos.md)

## 1. Marcacao no Markdown de Origem

### Valido (ancora em linha propria, texto original preservado)
```markdown
> Navegacao analitica: [Registro do historico](./registro-hist-20261228-avt.yml)

<a id="msg-u-0001"></a>
## MSG-U-0001 — Utilizador — source #1 — 2026-12-28 00:24:02

<a id="assunto-ass-0001"></a>
**Assunto [pesquisa/avaliacao]: Solicitacao de identificacao de possibilidades de avaliacao**
Leia o conteudo do texto anexado, e identifique as possibilidades de analise, verificacao e validacao.
```

### Invalido (ancoras empilhadas e ancora inline em lista)
```markdown
<a id="assunto-ass-0010"></a>
<a id="assunto-ass-0011"></a>
1. <a id="assunto-ass-0012"></a>Item da lista original
```
*Motivo da reprovacao:* viola `CAT-04` (`ASS-005` e `ASS-019`).

## 2. Registro de Assunto (`topics`)

### Valido (chave canonica, proposicao real e `sustains` por ID)
```yaml
- topic_id: ASS-0025
  history_id: HIST-20261228-avt
  message_id: MSG-IA-0005
  timestamp: "[DEFINIR: timestamp ausente]"
  subject_key: governanca/veracidade-conclusao
  semantic_title: Diferenca entre prevencao e deteccao de relatos falsos
  epistemic_role: contesta
  epistemic_status: avaliacao_ia
  claim: O script entregue nao recebe o relato do agente para confronta-lo com registros de execucao.
  sustains:
    - target: ANN-0026
      relation: evidencia
  source_ref:
    path: ./conversa-chatgpt.md
    anchor: assunto-ass-0025
    structural_path: MSG-IA-0005 > 3. Onde ocorreram os principais desvios > 3.3. Substituicao da prevencao pela deteccao
    locator: 3.3. Substituicao da prevencao pela deteccao
  relations:
    - target_history: HIST-20261228-avt
      target_topic: ASS-0119
      relation: contesta
```

### Invalido (titulo numerado, `mesmo_assunto` e copia de `definition`)
```yaml
- topic_id: ASS-0025
  semantic_title: "3.3. Substituicao da prevencao pela deteccao"
  timestamp: 2026-12-28T01:38
  sustains:
    - target: "Correspondencia entre relatos de conclusao e evidencias de execucao"
      relation: fundamenta
  relations:
    - target_history: HIST-20261228-avt
      target_topic: ASS-0119
      relation: mesmo_assunto
```
*Motivo da reprovacao:* viola `CAT-03` (timestamp sem aspas), `CAT-05` (titulo numerado), `CAT-07` (`sustains` copiando `definition`) e `CAT-08` (`mesmo_assunto` proibido).

## 3. Registro de Decisao Humana (`annotations`)

### Valido
```yaml
- annotation_id: ANN-0020
  message_id: MSG-U-0004
  topic_ids:
    - ASS-0080
  subject_keys:
    - arquitetura/projeto
  type: decisao
  statement: O utilizador escolhe projetar a arquitetura usando o SSOT do Obsidian e a pesquisa aprovada.
  source_ref:
    path: ./conversa-chatgpt.md
    anchor: assunto-ass-0080
    locator: "Assunto [arquitetura/projeto]: Selecao do projeto e das duas fontes"
    excerpt: "Projetar a arquitetura do ambiente de desenvolvimento utilizando este documento e a pesquisa aprovada como fontes."
  status: explicita
  epistemic_status: decisao_humana
  supported_by:
    - ref: ASS-0080
      relation: evidencia
  decisor: utilizador
  condicao: Uso combinado do documento SSOT e da pesquisa aprovada.
  data: "2026-12-28T02:38:59"
  estado_aprovacao: aceita
  relations: []
```

## 4. Saida Esperada da Consulta CLI (`consultar_contexto.py`)

```text
$ python3 scripts/consultar_contexto.py --key "contexto/minimo-suficiente" --limit 3
# subject_key: contexto/minimo-suficiente (21 ocorrencias em 3 historicos)
- [2026-12-28T01:32:40] HIST-20261228-avt#ASS-0120 (define | regra_usuario) -> O pedido define contexto frugal como o minimo suficiente para executar a tarefa. | ./conversa-chagpt.md#assunto-ass-0002
- [2026-12-28T02:56] HIST-20261226-cucumber#ASS-0434 (especifica | fato_documentado) -> ...
```
