---
id: DOC-004
title: Diretrizes para Registro Granular de Assuntos
type: guia
status: rascunho
version: 0.5.0
system: validacao-textual
owner: "[DEFINIR: responsável pela manutenção]"
paths:
  - "arquitetura-chatgpt/analise-validacao-textual.md"
  - "arquitetura-chatgpt/files/registro-historico-mensagens.yml"
created: 2026-12-31
updated: 2027-01-01
tags:
  - docs/governanca
  - historico-conversacional
aliases:
  - DRTZ-01
  - GUIA-001
---

# Diretrizes para Registro Granular de Assuntos

## Escopo

Estas diretrizes definem como identificar, classificar semanticamente e registrar cada unidade temática distinta de um documento de histórico. As diretrizes abrangem a marcação do documento Markdown de origem, o registro correspondente no índice YAML e o agrupamento transversal de assuntos em comum entre arquivos, dias e horários diferentes. As diretrizes não determinam, por si só, a execução da catalogação de documentos existentes.

## Objetivo

O responsável deve permitir que uma pessoa ou agente identifique o conteúdo semântico de cada unidade temática, compreenda exatamente o que ela sustenta e localize todas as ocorrências do mesmo assunto ao longo de múltiplos históricos, navegando entre o índice YAML e o Markdown de origem sem ler os documentos inteiros.

## Resumo Executivo

Cada unidade temática distinta deve ter um ID local estável (`ASS-NNNN`), uma chave semântica canônica transversal (`subject_key`), uma declaração explícita do que o trecho sustenta (`claim`, `epistemic_role`, `epistemic_status` e `sustains`), uma marcação legível junto ao conteúdo e exatamente um registro correspondente em `topics` no índice YAML. O agrupamento de ocorrências de uma mesma `subject_key` é responsabilidade exclusiva do catálogo compartilhado (`catalogo-assuntos-canonicos.yml`), enquanto `relations` registra apenas vínculos lógicos direcionados. Exemplos, tabelas, listas e blocos de código permanecem associados ao assunto que desenvolvem, salvo quando apresentarem outro assunto canônico independente.

## 1. Definições

| Termo | Definição |
| --- | --- |
| Unidade temática | Trecho contínuo que desenvolve um assunto identificável, distinto de outros assuntos no mesmo documento. |
| Ocorrência de assunto (`ASS-NNNN`) | Registro de um trecho específico em uma mensagem e arquivo determinados, identificado por âncora local única. |
| Assunto canônico (`subject_key`) | Identificador semântico estável e independente de arquivo, data, horário ou título editorial, usado para agrupar todas as ocorrências do mesmo tema ao longo de múltiplos históricos. |
| Trilha estrutural (`structural_path`) | Caminho hierárquico de cabeçalhos dentro do documento de origem (ex.: `Pedido para Pesquisa > Divulgação Progressiva`), usado exclusivamente para localização e contexto editorial. |
| Sustentação (`sustains`) | Declaração explícita da proposição nuclear do trecho (`claim`) e do objeto concreto do domínio (anotação `ANN-*`, tópico `ASS-*`, requisito, decisão, critério, hipótese ou evidência) que o trecho define, fundamenta, restringe, contesta, verifica, valida ou substitui. |
| Marcação de assunto | Âncora estável e rótulo legível inseridos no Markdown para identificar e localizar uma unidade temática. |
| Registro de assunto | Entrada YAML que classifica uma unidade temática, explicita o que ela sustenta e aponta para sua origem. |
| Fonte | Documento Markdown que contém o texto original da unidade temática. |

## 2. Regras normativas

1. **ASS-001 — Cobertura:** QUANDO o responsável catalogar um documento **O responsável** DEVE criar um registro para cada unidade temática distinta do documento.
2. **ASS-002 — Granularidade:** QUANDO um título, subtítulo ou bloco independente tratar de um assunto distinto **O responsável** DEVE registrá-lo como unidade temática própria.
3. **ASS-003 — Agrupamento:** QUANDO uma tabela, lista, exemplo ou bloco de código desenvolver o assunto do trecho que o contém **O responsável** DEVE mantê-lo no registro desse assunto, salvo se o conteúdo introduzir um assunto canônico independente.
4. **ASS-004 — Identidade:** QUANDO o responsável criar um registro de assunto **O responsável** DEVE atribuir um ID único no padrão `ASS-NNNN` e nunca reutilizar esse ID.
5. **ASS-005 — Marcação no Markdown:** QUANDO o responsável identificar uma unidade temática **O responsável** DEVE inserir junto ao início do trecho, em linha própria, a âncora `<a id="assunto-ass-nnnn"></a>` e um título ou rótulo legível que nomeie o assunto.
6. **ASS-006 — Preservação:** QUANDO o responsável inserir marcações **O responsável** DEVE preservar o conteúdo original e não deve transformar uma interpretação em declaração da fonte.
7. **ASS-007 — Registro YAML:** QUANDO o responsável marcar uma unidade temática **O responsável** DEVE criar uma entrada correspondente em `topics` no índice YAML.
8. **ASS-008 — Proveniência e tipagem temporal:** QUANDO o responsável criar uma entrada em `topics` **O responsável** DEVE registrar o histórico de origem (`history_id`), a mensagem de origem (`message_id`), o carimbo de tempo (`timestamp` sempre como string entre aspas em ISO 8601 ou `"[DEFINIR: timestamp ausente]"`), o caminho da fonte, a âncora, a trilha estrutural e o localizador do trecho.
9. **ASS-009 — Resumo e fidelidade:** QUANDO o responsável descrever um assunto **O responsável** DEVE resumir apenas o conteúdo sustentado pelo trecho citado e distinguir propostas, avaliações, decisões e fatos documentados.
10. **ASS-010 — Relações:** QUANDO duas unidades temáticas tiverem relação lógica explícita **O responsável** DEVE registrar os IDs relacionados; o responsável NÃO DEVE inferir relações sem evidência.
11. **ASS-011 — Estabilidade:** QUANDO o responsável mover ou renomear uma unidade temática **O responsável** DEVE preservar seu ID e atualizar os localizadores afetados.
12. **ASS-012 — Estado incompleto:** QUANDO a fonte não permitir identificar ou classificar um assunto com segurança **O responsável** DEVE registrar `[DEFINIR: motivo]` e não deve inventar informação.
13. **ASS-013 — Proibição de cópia mecânica de títulos:** QUANDO o responsável (humano ou IA) criar um registro em `topics` **O responsável** NÃO DEVE usar cópia literal de cabeçalhos numerados (`1.`, `2.1.`) ou títulos puramente editoriais/genéricos (`Conclusão`, `Parecer preliminar`, `Estado atual`, `Entregas`, `Referências`, `Resultado consolidado`) como identificador semântico do assunto. O cabeçalho original DEVE ser preservado em `source_ref.locator` e no Markdown, enquanto o assunto semântico DEVE ser nomeado pelo seu conteúdo de domínio em `semantic_title`.
14. **ASS-014 — Chave canônica transversal obrigatória:** QUANDO o responsável registrar qualquer ocorrência `ASS-NNNN` **O responsável** DEVE atribuir uma `subject_key` normalizada no padrão `dominio/tema` ou `dominio/tema/subtema` (letras minúsculas, sem acentos, `kebab-case`), reutilizando exatamente a mesma `subject_key` sempre que o mesmo assunto reaparecer em outra mensagem, dia, horário ou arquivo.
15. **ASS-015 — Uso restrito do separador `>`:** O responsável DEVE restringir o uso de `>` a dois papéis mutuamente exclusivos e em campos separados:
    - em `source_ref.structural_path`: para registrar a hierarquia editorial do trecho naquele arquivo específico;
    - em `canonical_path` (opcional): exclusivamente para exibir a taxonomia de domínio correspondente à `subject_key` (ex.: `contexto > divulgacao-progressiva > isolamento-de-arquivos`), sendo PROIBIDO misturar nomes de seções locais, números de etapas (`etapa 4`, `Átomo 1`) ou nomes de documentos na trilha canônica.
16. **ASS-016 — Declaração obrigatória de sustentação:** QUANDO o responsável registrar um assunto **O responsável** DEVE declarar:
    - `claim`: a proposição central sustentada pelo trecho (evitando verbos puramente editoriais como *"agrupa"*, *"lista"* ou *"apresenta"* quando o trecho contiver tese, regra, risco, critério ou evidência);
    - `epistemic_role`: o papel funcional do trecho dentro do vocabulário controlado (`define`, `delimita`, `especifica`, `propoe`, `fundamenta`, `evidencia`, `verifica`, `valida`, `contesta`, `restringe`, `decide`, `substitui`, `questiona`);
    - `epistemic_status`: a natureza verificável do conteúdo (`fato_documentado`, `evidencia_observavel`, `hipotese`, `proposta_ia`, `avaliacao_ia`, `decisao_humana`, `regra_usuario`, `lacuna_aberta`);
    - `sustains`: lista de objetos `{target, relation}` apontando para um identificador rastreável (`ANN-NNNN`, `ASS-NNNN`, `REQ-*`, `ADR-*`, `DEC-*`, `A01`–`A46`, `AUD-*`) ou, na ausência de ID, para uma proposição ou objeto específico da conversa. É PROIBIDO preencher `sustains[].target` com cópia da `definition` genérica da `subject_key` no catálogo canônico.
17. **ASS-017 — Relações lógicas direcionadas (proibição de `mesmo_assunto`):** O agrupamento de ocorrências que compartilham a mesma `subject_key` é função exclusiva do catálogo compartilhado (`catalogo-assuntos-canonicos.yml`). É PROIBIDO registrar relações do tipo `mesmo_assunto` em `topics[].relations`. O campo `relations` DEVE conter exclusivamente vínculos lógicos direcionados e explícitos dentro do vocabulário controlado (`detalha`, `fundamenta`, `contesta`, `revisa`, `substitui`, `evidencia`, `valida`, `depende_de`), preservando `target_history` e `target_topic` válidos.
18. **ASS-018 — Granularidade orientada à semântica e tratamento de blocos estruturados:** QUANDO uma única seção sob um mesmo cabeçalho desenvolver múltiplos assuntos canônicos distintos **O responsável** DEVE criar registros `ASS-NNNN` separados com suas respectivas `subject_key`. QUANDO esse conteúdo estiver dentro de bloco de código cercado (` ``` ` ou `~~~`) ou de uma **tabela**, o responsável DEVE inserir **no máximo uma única âncora** antes do bloco ou tabela (nunca dentro do bloco e nunca empilhando múltiplas âncoras antes da tabela), decompondo os assuntos internos apenas no YAML apontando para a mesma âncora com `locator` específico (ex.: `A25–A26 (bloco Pedido para Pesquisa)`). O responsável NÃO DEVE transformar linhas individuais de tabela descritiva ou microfrases em registros `ASS-NNNN` separados.
19. **ASS-019 — Proibição de empilhamento de âncoras e de navegação arbitrária:** O responsável NÃO DEVE inserir duas ou mais âncoras `<a id="assunto-..."></a>` consecutivas (mesmo separadas por linhas em branco) sem um bloco de conteúdo real entre elas. No Markdown marcado, são permitidos **exclusivamente** o bloco único de navegação analítica no topo do documento (`> Navegação analítica: ...`), os cabeçalhos normalizados de mensagem (`## MSG-...`) e as marcações de assunto (`<a id="assunto-..."></a>` e rótulo quando sem título), sendo PROIBIDO inserir links de navegação extras no corpo das mensagens.
20. **ASS-020 — Schema fechado para `topics`:** Cada entrada em `topics` DEVE conter exclusivamente os campos declarados na Seção 3.2 (`topic_id`, `history_id`, `message_id`, `timestamp`, `subject_key`, `canonical_path`, `semantic_title`, `epistemic_role`, `epistemic_status`, `claim`, `sustains`, `source_ref`, `relations`), sendo PROIBIDO adicionar campos extras não previstos neste guia.

## 3. Estruturas obrigatórias

### 3.1. Marcação no Markdown

O responsável DEVE colocar a âncora em linha própria imediatamente antes do título existente ou do primeiro parágrafo da unidade temática. O responsável NÃO DEVE inserir âncoras *inline* dentro de itens de lista, dentro de blocos de código cercados ou empilhadas antes de tabelas. O responsável DEVE preservar o título original quando o título já existir no documento.

```markdown
<a id="assunto-ass-0018"></a>
### 3.3. Substituição da prevenção pela detecção
```

QUANDO um bloco independente não possuir título que identifique o assunto, o responsável DEVE adicionar um rótulo visível contendo a `subject_key` entre colchetes, sem substituir ou alterar o conteúdo original.

```markdown
<a id="assunto-ass-0023"></a>
**Assunto [governanca/criterio-aprovacao-pesquisa]: Escopo e critério condicional de aprovação da pesquisa**
Texto original preservado integralmente.
```

### 3.2. Registro no índice YAML (schema fechado)

Cada entrada em `topics` DEVE conter exclusivamente os campos abaixo (com `canonical_path` opcional):

```yaml
topics:
  - topic_id: ASS-0018
    history_id: HIST-20261228-avt
    message_id: MSG-IA-0002
    timestamp: "[DEFINIR: timestamp ausente]"
    subject_key: "governanca/veracidade-conclusao"
    canonical_path: "governanca > controle-agentes > veracidade-da-conclusao"
    semantic_title: "Diferença entre prevenir, detectar e bloquear falsas declarações de conclusão (A31.13)"
    epistemic_role: contesta
    epistemic_status: avaliacao_ia
    claim: "A métrica e o script entregues não impedem falsas declarações do agente porque o verificador não confronta o relato do agente com os registros de execução."
    sustains:
      - target: "ANN-0009"
        relation: "fundamenta"
      - target: "A31.13"
        relation: "contesta"
    source_ref:
      path: "./analise-validacao-textual.md"
      anchor: "assunto-ass-0018"
      structural_path: "3. Onde ocorreram os principais desvios > 3.3. Substituição da prevenção pela detecção"
      locator: "3.3. Substituição da prevenção pela detecção"
    relations:
      - target_history: "HIST-20261228-avt"
        target_topic: "ASS-0010"
        relation: "contesta"
```

O campo `source_ref.locator` DEVE apontar para título, subtítulo ou outro marcador estrutural estável. Números de linha PODEM ser registrados como apoio, mas NÃO DEVEM ser o único localizador.

### 3.3. Exemplos de conformidade para orientação da IA

#### Exemplo inválido (cópia da definição do catálogo em `sustains` + relação redundante `mesmo_assunto`)

```yaml
- topic_id: ASS-0114
  subject_key: "isolamento/restricao-acesso-arquivos"
  sustains:
    - target: "Mecanismos físicos ou lógicos de restrição do acesso dos agentes a arquivos fora do escopo"
      relation: "especifica"
  relations:
    - target_history: "HIST-20261228-avt"
      target_topic: "ASS-0125"
      relation: "mesmo_assunto"
```

*Motivo da reprovação:* copia a definição genérica do catálogo em `sustains[].target` (violando ASS-016) e duplica em `relations` o agrupamento `mesmo_assunto` que pertence exclusivamente ao catálogo compartilhado (violando ASS-017).

#### Exemplo válido (sustentação concreta + relação lógica direcionada)

```yaml
- topic_id: ASS-0010
  history_id: HIST-20261228-avt
  message_id: MSG-U-0002
  timestamp: "2026-12-28T01:32:40"
  subject_key: "isolamento/restricao-acesso-arquivos"
  canonical_path: "isolamento > acesso-arquivos > dev-containers"
  semantic_title: "Uso de Dev Containers para restringir acesso e impor exibição gradual de arquivos"
  epistemic_role: especifica
  epistemic_status: regra_usuario
  claim: "Dev Containers devem ser investigados como mecanismo físico de limitação de acesso a arquivos para garantir exibição gradual de informações (A25–A26)."
  sustains:
    - target: "ANN-0004"
      relation: "especifica"
  source_ref:
    path: "./analise-validacao-textual.md"
    anchor: "assunto-ass-0010"
    structural_path: "Pedido para Pesquisa > Objetivo Central 2 > Configurações para Divulgação Progressiva"
    locator: "A25–A26 (bloco Pedido para Pesquisa)"
  relations:
    - target_history: "HIST-20261228-avt"
      target_topic: "ASS-0006"
      relation: "detalha"
```

## 4. Procedimento de catalogação

1. O responsável DEVE identificar o `history_id` e os limites de cada mensagem antes de classificar seus assuntos.
2. O responsável DEVE consultar o catálogo compartilhado de assuntos canônicos na raiz do sistema (`<raiz-sistema>/catalogo-assuntos-canonicos.yml`) antes de criar novas chaves `subject_key`.
3. O responsável DEVE percorrer títulos, subtítulos e blocos sem título, separando unidades que apresentem assuntos semânticos independentes sem fragmentar linhas individuais de tabelas descritivas nem empilhar âncoras.
4. O responsável DEVE extrair para cada unidade a `subject_key`, o `semantic_title` (sem cópia mecânica de cabeçalhos numerados ou genéricos), o `claim`, o `epistemic_role`, o `epistemic_status` e os vínculos concretos em `sustains` (sem copiar definições do catálogo).
5. O responsável DEVE registrar em `relations` apenas vínculos lógicos direcionados (`detalha`, `fundamenta`, `contesta`, `revisa`, `substitui`, `evidencia`, `valida`, `depende_de`), deixando o agrupamento por assunto exclusivamente no catálogo.
6. O responsável DEVE atribuir IDs novos sem alterar IDs já publicados, inserir a marcação no Markdown e criar a entrada YAML com o mesmo ID.
7. O responsável DEVE executar o validador automatizado (`validar_registros.py`) sobre o índice produzido e, caso receba `RESULTADO: REPROVADO`, seguir integralmente o ciclo fechado de autocorreção controlada e parada obrigatória definido em **`REG-20` (`GUIA-002`)** até obter `RESULTADO: APROVADO (0 erros)`.

### 4.1. Tratamento obrigatório de erros `[ASS-*]` retornados pelo validador

| Código de erro | Natureza | Ação obrigatória no histórico da tarefa |
| --- | --- | --- |
| `ASS-005`, `ASS-007`, `ASS-018`, `ASS-019` | Marcação/âncora no Markdown ou vínculo YAML↔âncora | **Autocorrigir:** mover âncora para linha própria fora de bloco de código, eliminar empilhamento ou sincronizar `topics` sem alterar o texto original. |
| `ASS-008`, `ASS-013`, `ASS-014`, `ASS-016`, `ASS-017`, `ASS-020` | Tipagem de `timestamp`, título mecânico/genérico, `subject_key`, `sustains` copiando `definition`, `mesmo_assunto` ou schema fechado | **Autocorrigir no YAML:** aplicar aspas em `timestamp`, reescrever `semantic_title` pelo domínio, ajustar `subject_key` em `kebab-case`, apontar `sustains` para ID/objeto concreto, remover `mesmo_assunto` e remover chaves não autorizadas. |
| `ASS-004` (ID duplicado já publicado) ou `ASS-012` (ambiguidade que altera sentido) | Risco de corrupção de identidade ou interpretação sem base | **Parada obrigatória (*hard stop*):** não renumerar IDs publicados nem inventar classificação; registrar `[DEFINIR: motivo]` e reportar ao utilizador. |

## 5. Critérios de aceitação

O documento catalogado atende a estas diretrizes somente quando:

1. Cada unidade temática distinta possui uma marcação (ou referência válida a âncora única de bloco cercado/tabela) e uma entrada YAML correspondente.
2. Cada ID `ASS-NNNN` aparece exatamente uma vez em `topics` e sua âncora existe na fonte.
3. Nenhuma âncora de assunto da fonte fica sem registro YAML, nenhum registro YAML aponta para âncora inexistente e não existem duas âncoras consecutivas sem conteúdo entre elas.
4. Cada registro aponta para um `history_id` e uma mensagem existentes, traz `timestamp` como string entre aspas e informa `source_ref.structural_path` e `source_ref.locator` válidos.
5. Cada `claim` corresponde ao conteúdo indicado e distingue texto original, proposta, avaliação, decisão e fato documentado.
6. Um revisor consegue localizar a unidade temática, identificar seu assunto semântico e compreender o que ela sustenta sem ler o documento inteiro.
7. Nenhum registro em `topics` possui `semantic_title` iniciado por numeração posicional (`^\d+(\.\d+)*\.?\s`) ou reduzido a rótulo estrutural genérico sem objeto de domínio.
8. 100% dos registros em `topics` respeitam o schema fechado (ASS-020), possuem `subject_key` válida em `kebab-case`, `epistemic_role`, `epistemic_status`, `claim` não vazio e `sustains` apontando para alvos concretos (nunca copiando a `definition` do catálogo).
9. Nenhuma entrada em `topics[].relations` utiliza `mesmo_assunto`; todo agrupamento transversal ocorre exclusivamente via `catalogo-assuntos-canonicos.yml`.

## 6. Limites de interpretação

As diretrizes exigem cobertura completa das unidades temáticas, não um registro separado para cada frase ou linha de tabela. O responsável DEVE criar unidades separadas quando um trecho contínuo contiver assuntos canônicos independentes. QUANDO a separação puder alterar o sentido original O responsável DEVE preservar o trecho e registrar a ambiguidade para decisão humana.