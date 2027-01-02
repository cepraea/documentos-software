---
id: REF-SCR-001
title: Operacao dos Scripts, Portao de Validacao e Tratamento de Erros
type: guia
status: ativo
version: 2.1.0
system: validacao-textual
owner: "@davis"
paths:
  - "docs/ref-operacao-scripts.md"
  - "scripts/validar_registros.py"
  - "scripts/compilar_indice.py"
  - "scripts/consultar_contexto.py"
created: 2027-01-01
updated: 2027-01-01
tags:
  - docs/referencia
  - automacao
  - validacao
aliases: []
---

# Operacao dos Scripts, Portao de Validacao e Tratamento de Erros

> Voltar ao nucleo normativo: [Guia Unificado de Catalogacao](./guia-catalogacao-historicos.md)

## 1. Comandos Oficiais (executar na raiz do cofre)

### 1.1. Validar um historico ou todos os historicos do cofre
```bash
python3 scripts/validar_registros.py "caminho/para/registro-hist-20261228-avt.yml"
python3 scripts/validar_registros.py --all .
```

### 1.2. Compilar o banco SQLite e atualizar a taxonomia enxuta
```bash
python3 scripts/compilar_indice.py --root .
python3 scripts/compilar_indice.py --root . --dry-run
```
- Le todos os arquivos `registro-*.yml`, `*.registro.yml` e `registro-historico-mensagens.yml` do cofre.
- Atualiza `taxonomia-assuntos.yml` preservando definicoes/aliases existentes (importando definicoes de `catalogo-assuntos-canonicos.yml` caso ele exista na primeira migracao) e gera `indice-historicos.sqlite` de forma atomica.

### 1.3. Consultar contexto transversal em poucos tokens (zero dependencias externas)
```bash
python3 scripts/consultar_contexto.py --stats
python3 scripts/consultar_contexto.py --list-keys --min-histories 2
python3 scripts/consultar_contexto.py --key "contexto/minimo-suficiente"
python3 scripts/consultar_contexto.py --decisoes --estado aceita --prefix "arquitetura/" --format md
python3 scripts/consultar_contexto.py --ref "HIST-20261228-avt#ASS-0010"
python3 scripts/consultar_contexto.py --search "Codespaces" --limit 10
```
- Use `--format compact` (padrao, minimo de tokens), `--format md` ou `--format json`.
- Se `indice-historicos.sqlite` nao existir, execute `compilar_indice.py --root .` antes de consultar.

## 2. Codigos de Saida (Exit Codes)

| Codigo | Significado | Acao imediata do agente |
| :---: | --- | --- |
| `0` | Aprovado / execucao concluida sem erros | Prosseguir para a proxima etapa do fluxo. |
| `1` | Reprovado / erro de conformidade ou conflito de dados | Ler os codigos `[REG-*]`, `[ASS-*]` ou `[COMP-*]` e aplicar a Seção 3. |
| `2` | Erro de uso, argumento invalido ou dependencia ausente (ex.: `PyYAML`) | Corrigir sintaxe do comando ou reportar ambiente sem alterar dados. |

## 3. Protocolo Fechado de Autocorrecao e Parada (`CAT-11` / legado `REG-20`)

Quando `validar_registros.py` ou `compilar_indice.py` retornar codigo `1` no historico da tarefa atual:

1. **Ler e agrupar** todas as linhas `ERRO` pelo codigo entre colchetes.
2. **Classificar** cada erro conforme a tabela da Seção 4 (*Autocorrigir* vs. *Parada obrigatoria*).
3. **Corrigir** somente os arquivos YAML/marcacoes permitidos do historico em trabalho.
4. **Reexecutar** `validar_registros.py` e, apos `0 erros`, executar `compilar_indice.py --root .`.
5. **Teto de tentativas:** maximo de **3 ciclos** de correcao. Persistindo erro no 3o ciclo, executar parada obrigatoria e reportar o diagnostico literal.

### Proibicoes Inviolaveis durante a Correcao
- Nunca alterar `scripts/*.py` ou `docs/*.md` para silenciar erros.
- Nunca reescrever o texto original das mensagens no Markdown.
- Nunca renumerar, excluir ou reutilizar IDs ja publicados (`history_id`, `MSG-*`, `ASS-*`, `ANN-*`).
- Nunca gravar `verification.status: aprovado` sem revisao humana explicita.
- **Historicos fora do escopo:** se `--all` ou `compilar_indice.py` acusar erro em outro historico legado fora da tarefa atual, **pare e reporte** os arquivos reprovados aguardando autorizacao humana (salvo quando o pedido inicial ja autorizar migracao global).

## 4. Tabela de Decisao por Codigo de Erro

| Codigo | Causa detectada | Acao do agente |
| --- | --- | --- |
| `[YAML]` | Erro de sintaxe YAML no indice ou taxonomia | **Autocorrigir** sintaxe/aspas no arquivo em edicao e revalidar. |
| `[ASS-004]` / `[REG-02]` | ID invalido ou duplicado | **Autocorrigir** apenas se for rascunho inedito; se o ID ja estiver publicado, **parar e reportar**. |
| `[ASS-005]` / `[ASS-018]` / `[ASS-019]` | Ancora *inline*, dentro de codigo ou empilhada | **Autocorrigir** posicionamento da ancora no Markdown sem alterar texto original. |
| `[ASS-007]` / `[ASS-008]` | Ancora orfa, `history_id`/`message_id` divergente ou campo ausente | **Autocorrigir** no YAML e conferir correspondencia com a fonte. |
| `[ASS-013]` | `semantic_title` numerado ou generico proibido | **Autocorrigir** renomeando pelo conteudo de dominio; manter titulo original em `locator`. |
| `[ASS-014]` / `[REG-18]` | `subject_key` invalida ou ausente em `taxonomia-assuntos.yml` | **Autocorrigir**: reutilizar chave existente ou registrar nova chave com `definition` curta na taxonomia. |
| `[ASS-016]` | `claim`/`sustains` invalido ou copiando `definition` da taxonomia | **Autocorrigir** apontando `sustains[].target` para ID rastreavel ou proposicao concreta. |
| `[ASS-017]` | Uso de `mesmo_assunto` ou destino local inexistente em `relations` | **Autocorrigir** removendo `mesmo_assunto` e corrigindo alvos quebrados. |
| `[ASS-020]` / `[REG-19]` | Campo fora do schema fechado ou ausente | **Autocorrigir** adequando exatamente a [Referencia de Schemas](./ref-schemas.md). |
| `[REG-03]` | `timestamp` sem aspas ou formato invalido | **Autocorrigir** envolvendo o valor ISO 8601 entre aspas (ou `"[DEFINIR: timestamp ausente]"`). |
| `[REG-04]` / `[REG-05]` / `[REG-16]` / `[REG-17]` | `reply_to`, `topic_ids`, `subject_keys`, `source_ref` ou `supported_by` inconsistentes | **Autocorrigir** a partir da fonte literal preservada. |
| `[REG-07]` | Espelhamento mecanico 1:1 entre `topics` e `annotations` | **Autocorrigir** filtrando `annotations` apenas para atos analiticos/decisorios relevantes. |
| `[REG-10]` | Decisao sem `decisor`, `condicao`, `data` ou `estado_aprovacao` | **Autocorrigir** se explicito na fonte; se ambiguo, **parar e pedir decisao humana**. |
| `[REG-14]` | Caminho relativo quebrado (Markdown ou taxonomia ausente) | **Parar e reportar** o caminho esperado vs. arquivos existentes no disco. |
| `[COMP-01]` / `[COMP-02]` | `history_id` ou `source_url` duplicado entre arquivos distintos na compilacao | **Parar e reportar** conflito de versoes da mesma conversa para decisao humana. |
