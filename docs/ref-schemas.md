---
id: REF-SCH-001
title: Referencia de Schemas Fechados (YAML e SQLite)
type: guia
status: ativo
version: 2.0.0
system: validacao-textual
owner: "@davis"
paths:
  - "docs/ref-schemas.md"
  - "taxonomia-assuntos.yml"
  - "scripts/validar_registros.py"
  - "scripts/compilar_indice.py"
created: 2027-01-01
updated: 2027-01-01
tags:
  - docs/referencia
  - schemas
aliases: []
---

# Referencia de Schemas Fechados (YAML e SQLite)

> Voltar ao nucleo normativo: [Guia Unificado de Catalogacao](./guia-catalogacao-historicos.md)

Este modulo define os campos exatos permitidos pela regra `CAT-10`. Qualquer chave fora das tabelas abaixo reprova a validacao automatizada.

## 1. Indice do Historico (`registro-<history_id>.yml`)

**Chaves raiz permitidas (exatamente 5):** `conversation`, `messages`, `topics`, `annotations`, `verification`.

### 1.1. `conversation`
- **Obrigatorios:** `history_id` (`^HIST-\d{8}-[a-z0-9-]+$`), `system`, `title`, `source_url`, `date_range` (`start` e `end` como string ISO 8601 entre aspas), `source_file`, `canonical_catalog` (caminho relativo para `taxonomia-assuntos.yml` ou legado `catalogo-assuntos-canonicos.yml`).
- **Opcionais:** `subject`, `scope`, `objective_current`, `objective_evolution`.

### 1.2. `messages`
- **Todos obrigatorios:** `id` (`MSG-U-NNNN` ou `MSG-IA-NNNN`), `speaker` (`utilizador` ou `ia`), `source_ref`, `timestamp` (string ISO 8601 entre aspas ou `"[DEFINIR: timestamp ausente]"`), `reply_to` (ID anterior ou `null`), `content_ref` (`./arquivo.md#msg-...`).

### 1.3. `topics`
- **Obrigatorios:** `topic_id` (`ASS-NNNN`), `history_id`, `message_id`, `timestamp` (string entre aspas), `subject_key` (`^[a-z0-9-]+(/[a-z0-9-]+){1,2}$`), `semantic_title`, `epistemic_role`, `epistemic_status`, `claim`, `sustains`, `source_ref`, `relations`.
- **Opcional:** `canonical_path` (taxonomia de dominio separada por `>`, sem titulos locais).
- **Subcampos de `source_ref`:** `path`, `anchor` (`assunto-ass-nnnn`), `structural_path`, `locator`.
- **Subcampos de `sustains[]`:** `target` (ID rastreavel ou proposicao concreta; proibida copia de `definition`), `relation`.
- **Subcampos de `relations[]`:** `target_history`, `target_topic`, `relation` (proibido `mesmo_assunto`).

### 1.4. `annotations`
- **Obrigatorios:** `annotation_id` (`ANN-NNNN`), `message_id`, `topic_ids` (lista nao vazia), `subject_keys` (subconjunto das chaves dos `topic_ids` citados), `type`, `statement`, `source_ref` (`path`, `anchor`, `locator`, `excerpt`), `status`, `relations`.
- **Condicionais obrigatorios:**
  - Para `avaliacao`, `verificacao`, `validacao`, `decisao` e `regra`: `epistemic_status` e `supported_by` (`[{ref, relation}]`, nao vazio).
  - Para `decisao`: `decisor`, `condicao`, `data` (string entre aspas) e `estado_aprovacao` (`proposta`, `pendente`, `aceita`, `rejeitada`, `substituida`).
- **Opcional:** `limitacao`.

### 1.5. `verification`
- **Todos obrigatorios:** `validated_at` (string ISO 8601), `validator` (`validar_registros.py`), `responsible`, `status` (`aprovado`, `reprovado`, `pendente`), `checks` (lista de `{check_id, name, result, evidence}` com `result` em `ok`, `erro`, `alerta`).

## 2. Vocabularios Controlados

| Campo | Valores permitidos |
| --- | --- |
| `epistemic_role` | `define`, `delimita`, `especifica`, `propoe`, `fundamenta`, `evidencia`, `verifica`, `valida`, `contesta`, `restringe`, `decide`, `substitui`, `questiona` |
| `epistemic_status` | `fato_documentado`, `evidencia_observavel`, `hipotese`, `proposta_ia`, `avaliacao_ia`, `decisao_humana`, `regra_usuario`, `lacuna_aberta` |
| `annotations[].type` | `assunto`, `escopo`, `objetivo`, `necessidade`, `problema`, `regra`, `acao`, `criterio_aceitacao`, `decisao`, `avaliacao`, `verificacao`, `validacao` |
| `topics[].relations[].relation` | `detalha`, `fundamenta`, `depende_de`, `contesta`, `revisa`, `substitui`, `evidencia`, `valida`, `condiciona` |

## 3. Taxonomia Enxuta (`taxonomia-assuntos.yml`)

Chaves raiz fechadas: `system`, `updated` (string ISO), `subjects`.
Cada item em `subjects` contem **exclusivamente**: `subject_key`, `definition` e `aliases` (lista). E proibido armazenar `occurrences`, `claim` ou `content_ref` neste arquivo.

## 4. Indice Compilado (`indice-historicos.sqlite`)

Gerado integralmente por `scripts/compilar_indice.py` (nao versionado no Git):
- `meta`: metadados de compilacao e totais globais.
- `histories`: registro de cada historico (`history_id`, `source_url`, `source_file`, `yaml_path`, `verification_status`).
- `messages`: mensagens com chave global `<history_id>#<id>`.
- `subjects`: copia da `taxonomia-assuntos.yml`.
- `topics`, `topic_sustains`, `topic_relations`: todas as unidades semanticas, sustentacoes e relacoes direcionadas indexadas por `subject_key`, `history_id` e `timestamp`.
- `annotations`, `annotation_topics`, `annotation_subjects`, `annotation_support`: camada analitica e decisoria indexada por tipo, decisor e estado.
