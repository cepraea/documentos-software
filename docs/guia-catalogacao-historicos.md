---
id: GUIA-CAT-001
title: Guia Unificado de Catalogacao de Historicos Conversacionais
type: guia
status: ativo
version: 2.0.0
system: validacao-textual
owner: "@davis"
paths:
  - "docs/guia-catalogacao-historicos.md"
  - "taxonomia-assuntos.yml"
  - "scripts/*.py"
created: 2027-01-01
updated: 2027-01-01
tags:
  - docs/governanca
  - historico-conversacional
aliases:
  - DRTZ-01
  - DRTZ-02
  - GUIA-001
  - GUIA-002
---

# Guia Unificado de Catalogacao de Historicos Conversacionais

## 1. Objetivo e Arquitetura do Cofre

Transformar historicos de conversas entre humanos e agentes de IA em evidencia integra, navegavel, auditavel e recuperavel em poucos tokens — unificando em um unico nucleo normativo as regras de integridade conversacional (`GUIA-002`) e de indexacao semantica granular (`GUIA-001`). Este cofre Obsidian e o proprio repositorio Git de conhecimento, separado de repositorios de codigo de produto.

| Artefato | Responsavel | Versionado no Git | Papel operacional |
| --- | --- | :---: | --- |
| `<conversa>.md` | Humano / Agente | Sim | Fonte original preservada com ancoras `MSG-*` e `ASS-*`. |
| `registro-<history_id>.yml` | Agente | Sim | Indice de mensagens, `topics`, `annotations` seletivas e `verification`. |
| `taxonomia-assuntos.yml` | Script + Agente | Sim | Vocabulario canonico enxuto (`subject_key`, `definition`, `aliases`), sem `occurrences`. |
| `indice-historicos.sqlite` | `compilar_indice.py` | Nao | Indice relacional reconstruivel para consultas transversais rapidas. |

*(Compatibilidade: indices legados nomeados `registro-historico-mensagens.yml` continuam suportados pelos scripts.)*

## 2. Mapa de Modulos de Referencia (Camada N2)

Carregue os modulos abaixo apenas quando necessario para a etapa em execucao:

- [Referencia de Schemas](./ref-schemas.md) — Campos obrigatorios, tipos fechados, taxonomias e tabelas SQLite.
- [Operacao dos Scripts](./ref-operacao-scripts.md) — Comandos exatos, codigos de saida, ciclo de autocorrecao e tabela de erros.
- [Exemplos de Conformidade](./ref-exemplos.md) — Modelos validos e invalidos de Markdown, YAML, decisoes e consultas CLI.

## 3. Regras Normativas Obrigatorias

1. **CAT-01 — Integridade da fonte:** Preserve integralmente o texto original das mensagens. No Markdown marcado, sao permitidos apenas frontmatter, bloco unico `> Navegacao analitica:` no topo, cabecalhos `MSG-*` e ancoras/rotulos `ASS-*` em linha propria.
2. **CAT-02 — Identidade global e imutabilidade:** Atribua `history_id` (`HIST-YYYYMMDD-<slug>`), `MSG-U-NNNN` / `MSG-IA-NNNN`, `ASS-NNNN` e `ANN-NNNN` sem nunca reutilizar IDs. Em scripts e links entre historicos, use sempre a referencia composta `<history_id>#<id>`. Arquivos com o mesmo `source_url` sao versoes da mesma conversa, nao historicos independentes.
3. **CAT-03 — Proveniencia temporal e resposta:** Registre `timestamp` sempre como string ISO 8601 entre aspas (ou `"[DEFINIR: timestamp ausente]"`). Registre `reply_to` com o ID da mensagem respondida (`null` apenas quando nao houver resposta identificavel).
4. **CAT-04 — Ancoragem sem fragmentacao:** Insira `<a id="assunto-ass-nnnn"></a>` em linha propria antes do titulo ou bloco. E proibido empilhar ancoras consecutivas, inserir ancoras *inline* em listas ou dentro de blocos cercados. Para tabelas e blocos de codigo com multiplos assuntos, use no maximo uma ancora antes do bloco e decomponha apenas no YAML via `locator`.
5. **CAT-05 — Identificacao semantica sem copia de titulos:** E proibido usar cabecalhos numerados (`1.`, `2.1.`) ou rotulos genericos (`Conclusao`, `Estado atual`, `Parecer preliminar`) em `semantic_title`. Preserve o titulo original em `source_ref.locator` e a trilha local com `>` apenas em `source_ref.structural_path`.
6. **CAT-06 — Chave canonica transversal:** Atribua a todo `ASS-NNNN` uma `subject_key` em `kebab-case` (`dominio/tema` ou `dominio/tema/subtema`), consultando `taxonomia-assuntos.yml` antes de criar nova chave. Reutilize exatamente a mesma chave em conversas, datas e arquivos distintos.
7. **CAT-07 — Sustentacao explicita:** Declare `claim`, `epistemic_role`, `epistemic_status` e `sustains` em todo `ASS-NNNN`. E proibido preencher `sustains[].target` copiando a `definition` da taxonomia; aponte para IDs rastreaveis (`ANN-*`, `ASS-*`, `REQ-*`, `ADR-*`, `DEC-*`) ou proposicao concreta da conversa.
8. **CAT-08 — Relacoes direcionadas:** Use `topics[].relations` apenas para vinculos logicos direcionados (`detalha`, `fundamenta`, `depende_de`, `contesta`, `revisa`, `substitui`, `evidencia`, `valida`). E proibido registrar `mesmo_assunto` (o agrupamento transversal pertence ao SQLite compilado).
9. **CAT-09 — Seletividade analitica e autoridade humana:** E proibido espelhamento mecanico 1:1 entre `topics` e `annotations`. Registre em `annotations` apenas atos relevantes, sempre com `topic_ids`, `subject_keys` e `source_ref` estruturado (`path`, `anchor`, `locator`, `excerpt`). Propostas/avaliacoes da IA nunca equivalem a decisao humana; toda `decisao` exige `decisor`, `condicao`, `data` e `estado_aprovacao`.
10. **CAT-10 — Schema fechado e compilacao automatica:** Respeite estritamente os campos de [Referencia de Schemas](./ref-schemas.md). Nunca edite manualmente listas de ocorrencias ou o arquivo SQLite; reconstrua ambos via `scripts/compilar_indice.py`.
11. **CAT-11 — Ciclo fechado de validacao e parada:** Toda criacao ou alteracao de registro so termina apos `validar_registros.py` retornar `RESULTADO: APROVADO (0 erros)` e `compilar_indice.py` atualizar o indice sem erros. Em caso de reprovacao, siga o ciclo de ate 3 tentativas e os criterios de parada de [Operacao dos Scripts](./ref-operacao-scripts.md) — Seção 3.

## 4. Fluxo Operacional Padrao

1. **Consultar taxonomia:** leia `taxonomia-assuntos.yml` (ou execute `python3 scripts/consultar_contexto.py --list-keys`) para reutilizar chaves existentes.
2. **Marcar e registrar:** aplique as marcacoes no Markdown e grave `registro-<history_id>.yml` sob schema fechado.
3. **Validar (portao bloqueante):** execute `python3 scripts/validar_registros.py "<arquivo.yml>"` e corrija desvios dentro das regras de `CAT-11`.
4. **Compilar indice transversal:** execute `python3 scripts/compilar_indice.py --root .` para regenerar `indice-historicos.sqlite` e sincronizar `taxonomia-assuntos.yml`.
5. **Consultar em poucos tokens:** use `python3 scripts/consultar_contexto.py` para recuperar assuntos, decisoes e evidencias sem abrir os arquivos YAML completos.

## 5. Rastreabilidade de Normas Substituidas

| Regra unificada | Origem anterior |
| --- | --- |
| `CAT-01`, `CAT-02`, `CAT-03` | `GUIA-002` (`REG-01`–`REG-04`, `REG-13`–`REG-15`), `GUIA-001` (`ASS-004`, `ASS-006`, `ASS-008`, `ASS-011`) |
| `CAT-04`, `CAT-05`, `CAT-06`, `CAT-07`, `CAT-08` | `GUIA-001` (`ASS-001`–`ASS-003`, `ASS-005`, `ASS-007`, `ASS-009`–`ASS-010`, `ASS-012`–`ASS-019`) |
| `CAT-09`, `CAT-10`, `CAT-11` | `GUIA-002` (`REG-05`–`REG-12`, `REG-16`–`REG-20`), `GUIA-001` (`ASS-020`) |
