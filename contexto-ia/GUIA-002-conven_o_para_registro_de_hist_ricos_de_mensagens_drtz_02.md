---
id: DOC-002
title: Convenção para Registro de Históricos de Mensagens
type: guia
status: rascunho
version: 1.4.0
system: validacao-textual
owner: "@ia-gerado"
paths:
  - "validacao-textual/analise-validacao-textual.md"
created: 2026-12-29
updated: 2027-01-01
tags:
  - docs/guia
  - historico-conversacional
aliases:
  - DRTZ-02
  - GUIA-002
---

# Convenção para Registro de Históricos de Mensagens

## 1. Objetivo e escopo

Esta convenção define como registrar mensagens humanas e respostas de IA como evidência histórica identificável, navegável, auditável e rastreável entre múltiplos arquivos, datas e horários. A convenção separa o conteúdo de origem das classificações e conclusões produzidas durante a análise, fecha a arquitetura documental em exatamente três arquivos físicos com schemas fechados, estabelece o vínculo obrigatório entre mensagens, assuntos semânticos (`ASS-NNNN`), chaves canônicas (`subject_key`) e anotações analíticas (`ANN-NNNN`), e define o protocolo fechado de execução, interpretação e autocorreção controlada do validador automatizado.
O registro abrange assunto, escopo, objetivo, necessidades, problemas, regras, ações, critérios de aceitação, verificações, validações e decisões explícitas.

## 2. Necessidades e problemas tratados

| ID | Necessidade ou problema |
| --- | --- |
| N-01 | O leitor precisa localizar uma mensagem sem depender de numeração repetida ou descontínua. |
| N-02 | O leitor precisa navegar da resposta à mensagem respondida e vice-versa. |
| N-03 | O leitor precisa distinguir texto original de análise posterior. |
| N-04 | O leitor precisa encontrar todos os trechos que tratam de um mesmo assunto mesmo quando distribuídos em arquivos, dias e horários diferentes. |
| P-01 | Índices de exportação podem se repetir entre participantes ou omitir números. |
| P-02 | Objetivos, propostas, avaliações e decisões podem ser confundidos se forem registrados como uma única conclusão. |
| P-03 | Resumos sem referência de origem não permitem confirmar a interpretação. |
| P-04 | Anotações soltas, espelhamento mecânico 1:1 com assuntos, relações redundantes `mesmo_assunto` e títulos copiados de seções locais inflam o contexto e quebram a busca transversal. |

## 3. Regras normativas

1. **REG-01 — Integridade:** QUANDO O responsável registrar uma mensagem, O responsável DEVE preservar o conteúdo original sem inserir interpretações ou links de navegação arbitrários dentro do texto da mensagem.
2. **REG-02 — Identidade:** QUANDO O responsável registrar uma mensagem, O responsável DEVE atribuir um ID único, imutável e independente do índice original.
3. **REG-03 — Origem e tipagem temporal:** QUANDO O responsável atribuir um ID, O responsável DEVE preservar o índice, autor, data e hora originais disponíveis em campos separados. Todo campo `timestamp` (em `messages`, `topics` e `occurrences` do catálogo) DEVE ser serializado como **string entre aspas** em ISO 8601 (ou `"[DEFINIR: timestamp ausente]"`), evitando conversão automática para objetos de data pelo parser YAML.
4. **REG-04 — Resposta:** QUANDO uma mensagem responder a outra, O responsável DEVE registrar o ID da mensagem respondida em `reply_to`.
5. **REG-05 — Proveniência estruturada:** QUANDO O responsável criar uma anotação analítica, O responsável DEVE apontar o ID da mensagem e preencher `source_ref` como objeto estruturado contendo `path`, `anchor`, `locator` e `excerpt` (trecho literal exato da fonte).
6. **REG-06 — Separação:** QUANDO uma anotação não fizer parte do texto original, O responsável DEVE armazená-la em metadados ou em um registro analítico separado.
7. **REG-07 — Atomicidade e seletividade:** QUANDO O responsável criar uma anotação, O responsável DEVE registrar uma única afirmação ou decisão por registro. É PROIBIDO gerar anotações por espelhamento mecânico 1:1 de todos os `topics`: `annotations` DEVE registrar apenas atos analíticos relevantes do histórico (objetivos, mudanças de escopo, decisões, regras, critérios de aceitação, problemas críticos, avaliações, verificações e validações), sem repetir literalmente o campo `claim` de cada assunto.
8. **REG-08 — Classificação:** QUANDO O responsável classificar um registro, O responsável DEVE escolher um único tipo primário da taxonomia da Seção 5.
9. **REG-09 — Inferência:** QUANDO a fonte não declarar um dado explicitamente, O responsável DEVE marcar a anotação como inferida e registrar a justificativa.
10. **REG-10 — Decisões:** QUANDO O responsável registrar uma decisão, O responsável DEVE identificar o decisor, o conteúdo decidido, a condição, a data e o estado de aprovação.
11. **REG-11 — Respostas da IA:** QUANDO a IA apresentar uma proposta ou avaliação, O responsável DEVE registrá-la como proposta ou avaliação até que uma mensagem humana confirme sua adoção.
12. **REG-12 — Verificabilidade:** QUANDO O responsável declarar um critério atendido, O responsável DEVE vincular o critério a uma evidência observável e a um método de verificação.
13. **REG-13 — Correções:** QUANDO O responsável corrigir metadados, O responsável DEVE manter o ID e registrar a alteração sem substituir o conteúdo original.
14. **REG-14 — Links:** QUANDO O responsável criar uma referência a uma mensagem ou artefato, O responsável DEVE usar um link relativo válido ou um destino interno estável.
15. **REG-15 — Identidade do histórico (`history_id`) e distinção de versões:** QUANDO O responsável criar um arquivo de registro YAML para uma conversa ou documento histórico, O responsável DEVE atribuir um `history_id` único e estável no formato `HIST-YYYYMMDD-<slug>` na seção `conversation`, garantindo referência sem colisão entre arquivos (`<history_id>#<id>`). Arquivos que compartilhem o mesmo `source_url` representam versões diferentes da mesma conversa e NÃO DEVEM ser tratados como históricos independentes.
16. **REG-16 — Vínculo obrigatório Anotação–Assunto:** QUANDO O responsável criar uma anotação analítica (`ANN-NNNN`), O responsável DEVE registrar os campos `topic_ids` (lista de `ASS-NNNN` que originam ou sustentam a anotação) e `subject_keys` (lista das chaves semânticas canônicas afetadas), eliminando anotações soltas vinculadas apenas a texto livre.
17. **REG-17 — Explicitação de sustentação e força probatória:** QUANDO O responsável registrar uma anotação dos tipos `avaliacao`, `verificacao`, `validacao`, `decisao` ou `regra`, O responsável DEVE declarar `supported_by` (lista de `ASS-NNNN`, `ANN-NNNN` ou evidências externas com predicado de sustentação) e `epistemic_status`, impedindo que títulos de seção ou propostas da IA sejam tratados como fatos ou decisões sustentadas.
18. **REG-18 — Ciclo de vida e localização do catálogo canônico:** QUANDO O responsável catalogar o **primeiro** histórico de um sistema (definido pelo valor de `system` no frontmatter), O responsável DEVE inicializar o catálogo compartilhado na **raiz do sistema** (`<raiz-sistema>/catalogo-assuntos-canonicos.yml`) se ele ainda não existir, ou atualizá-lo caso já exista. O catálogo DEVE manter sincronismo exato 1:1 de `occurrences` com todos os `topics` de cada histórico registrado. É PROIBIDO criar um catálogo isolado dentro de subpastas de conversas individuais quando houver raiz de sistema declarada.
19. **REG-19 — Arquitetura física e schema fechado:** A catalogação de um histórico DEVE produzir exatamente três artefatos físicos sob schemas fechados:
    - o arquivo Markdown de origem marcado (preservando o nome da fonte);
    - o índice YAML do histórico (`registro-historico-mensagens.yml`, ou nome equivalente vinculado em `> Navegação analítica:`), contendo exclusivamente as chaves raiz `conversation`, `messages`, `topics`, `annotations` e `verification`;
    - o catálogo compartilhado `<raiz-sistema>/catalogo-assuntos-canonicos.yml`, contendo exclusivamente as chaves raiz `system`, `updated` e `subjects`. É PROIBIDO replicar `claim` ou `content_ref` dentro do catálogo.
20. **REG-20 — Protocolo fechado de validação, autocorreção controlada e parada obrigatória:** SEMPRE que O responsável (humano ou agente de IA) criar ou alterar qualquer índice YAML ou marcação de histórico, O responsável DEVE executar `validar_registros.py` sobre o(s) arquivo(s) do escopo da tarefa. QUANDO o script retornar `RESULTADO: REPROVADO` (código de saída `1`), O responsável DEVE seguir o ciclo fechado da Seção 9.1 (interpretar códigos de erro → aplicar correções estritamente permitidas no escopo da tarefa → reexecutar o script até obter `RESULTADO: APROVADO (0 erros)` ou atingir o limite de 3 ciclos). É PROIBIDO encerrar a tarefa com `REPROVADO` sem relatório de parada, alterar `validar_registros.py`/`GUIA-001`/`GUIA-002` para forçar aprovação, ou modificar históricos fora do escopo autorizado sem consentimento humano explícito.

## 4. IDs e campos mínimos (schema fechado)

O responsável DEVE usar os prefixos `MSG-U-NNNN` para mensagens do utilizador e `MSG-IA-NNNN` para respostas da IA. O responsável DEVE incrementar a sequência separadamente por prefixo e nunca reutilizar IDs.

### 4.1. Campos obrigatórios de `conversation`

| Campo | Conteúdo |
| --- | --- |
| `history_id` | Identificador único do histórico no padrão `HIST-YYYYMMDD-<slug>` (ex.: `HIST-20261228-avt`). |
| `system` | Nome do sistema compartilhado que delimita o escopo do catálogo canônico. |
| `title` | Título descritivo do histórico. |
| `source_url` | URL ou identificador único da conversa de origem (usado para distinguir versões da mesma conversa de históricos independentes). |
| `date_range` | Intervalo temporal coberto pelas mensagens (`start` e `end` como strings entre aspas em ISO 8601). |
| `source_file` | Caminho relativo para o arquivo Markdown de origem. |
| `canonical_catalog` | Caminho relativo para `<raiz-sistema>/catalogo-assuntos-canonicos.yml`. |
| `subject` | *(Opcional)* Síntese geral do tema da conversa. |
| `scope` | *(Opcional)* Lista de itens de escopo cobertos pelo histórico. |
| `objective_current` | *(Opcional)* Objetivo vigente ao final do histórico. |
| `objective_evolution` | *(Opcional)* Evolução cronológica dos objetivos por mensagem. |

### 4.2. Campos obrigatórios de cada mensagem (`messages`)

| Campo | Conteúdo |
| --- | --- |
| `id` | ID estável da mensagem. |
| `speaker` | `utilizador` ou `ia`. |
| `source_ref` | Índice e posição da mensagem na fonte, por exemplo `#1`, linhas ou âncora. |
| `timestamp` | Data e hora originais como string entre aspas; usar `"[DEFINIR: timestamp ausente]"` quando a fonte não informar. |
| `reply_to` | ID da mensagem respondida; usar `null` quando não houver resposta identificável. |
| `content_ref` | Link para o texto original e sua localização. |

### 4.3. Campos obrigatórios de cada anotação (`annotations`)

O identificador da anotação DEVE seguir `ANN-NNNN`. Cada anotação DEVE conter exclusivamente os campos aplicáveis abaixo:

| Campo | Conteúdo |
| --- | --- |
| `annotation_id` | ID estável da anotação (`ANN-NNNN`). |
| `message_id` | ID da mensagem de origem (`MSG-U-NNNN` ou `MSG-IA-NNNN`). |
| `topic_ids` | Lista de IDs `ASS-NNNN` que originam ou sustentam a anotação. |
| `subject_keys` | Lista de chaves canônicas (`dominio/tema`) vinculadas à anotação. |
| `type` | Um único tipo primário da taxonomia da Seção 5. |
| `statement` | Afirmação ou decisão atômica (não pode ser cópia literal de `claim`). |
| `source_ref` | Objeto fechado contendo `path`, `anchor`, `locator` e `excerpt` (trecho literal exato na fonte). |
| `status` | Estado operacional ou de registro. |
| `epistemic_status` | Natureza verificável do conteúdo (obrigatório para `avaliacao`, `verificacao`, `validacao`, `decisao` e `regra`). |
| `supported_by` | Lista de objetos `{ref, relation}` indicando o que fundamenta, evidencia ou condiciona a afirmação. |
| `relations` | Lista de IDs relacionados (`ANN-NNNN` ou `<history_id>#ANN-NNNN`). |
| `limitacao` | *(Opcional)* Restrição explícita de validade (ex.: `nao_e_decisao_humana`, `sem_execucao_local`). |
| `decisor`, `condicao`, `data`, `estado_aprovacao` | Obrigatórios sempre que `type: decisao` (conforme REG-10). |

### 4.4. Estrutura fechada de `verification` (no índice YAML)

```yaml
verification:
  validated_at: "2027-01-01T00:30:00-03:00"
  validator: "validar_registros.py"
  responsible: "@revisor"
  status: pendente # aprovado | reprovado | pendente
  checks:
    - check_id: CHK-01
      name: "schema_fechado"
      result: ok # ok | erro | alerta
      evidence: "Todas as chaves raiz e campos obrigatórios conferidos."
```

### 4.5. Estrutura fechada do catálogo (`catalogo-assuntos-canonicos.yml`)

```yaml
system: validacao-textual
updated: "2027-01-01"
subjects:
  - subject_key: "isolamento/restricao-acesso-arquivos"
    definition: "Mecanismos físicos ou lógicos que restringem o acesso dos agentes a arquivos fora do escopo da tarefa."
    aliases:
      - "dev-containers"
      - "isolamento-filesystem"
    occurrences:
      - history_id: HIST-20261228-avt
        topic_id: ASS-0010
        timestamp: "2026-12-28T01:32:40"
        epistemic_role: especifica
```

## 5. Taxonomia e granularidade

O responsável DEVE usar um destes tipos primários em `annotations`:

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
> Navegação analítica: [Registro de mensagens](./registro-historico-mensagens.yml)

<a id="msg-u-0001"></a>
## MSG-U-0001 — Utilizador — source #1 — 2026-12-28 00:24
[Conteúdo original preservado integralmente.]

<a id="msg-ia-0001"></a>
## MSG-IA-0001 — IA — source #1 — responde a MSG-U-0001 — [DEFINIR: timestamp ausente]
[Resposta original preservada integralmente.]
```

O exemplo mantém o índice original `#1` como referência, usa IDs distintos para as duas mensagens e não insere links extras no corpo da mensagem.

### Exemplo inválido

```markdown
## #1 — Conversa
O utilizador pede pesquisa e a IA aprova o projeto.
```

O exemplo é inválido porque combina dois participantes, duas mensagens e duas interpretações em um registro sem IDs, origem individual ou distinção entre pedido e decisão.

### Exemplo válido de decisão

```text
DEC-0001 | decisor: utilizador | fonte: MSG-U-0005 | topic_ids: [ASS-0023]
conteúdo: aprovar a pesquisa se ela identificar as ferramentas e os comandos usados para buscar informações
status: explícita; estado_aprovacao: aceita; condição: critério atendido conforme avaliação registrada em MSG-IA-0006
```

### Exemplo inválido de decisão

```text
DEC-0001 | decisor: utilizador | status: aceita
fonte: MSG-IA-0010 | motivo: a IA propôs a arquitetura
```

O exemplo é inválido porque uma proposta da IA não comprova adoção pelo utilizador.

## 8. Critérios de aceitação

O registro atende à convenção somente quando:

1. Cada mensagem de utilizador e resposta da IA possui ID único e `timestamp` serializado como string entre aspas.
2. Cada resposta aponta para a mensagem respondida quando a relação estiver explícita.
3. O conteúdo original permanece recuperável e separado das anotações, sem links extras inseridos no corpo das mensagens.
4. Cada anotação tem um tipo, `source_ref` estruturado (`path`, `anchor`, `locator`, `excerpt`) e granularidade atômica, sem espelhamento mecânico 1:1 com `topics`.
5. Cada objetivo, ação, critério e decisão possui ator e estado identificáveis.
6. Toda inferência está marcada e justificada.
7. Toda decisão aceita ou rejeitada possui decisor, condição, data, estado de aprovação e evidência textual.
8. Todo link interno aponta para um registro existente (incluindo `relations` de `topics` e `annotations`).
9. Nenhuma anotação declara aprovação humana com base apenas em texto da IA.
10. O arquivo YAML respeita o schema fechado (REG-19), incluindo `verification`, `history_id`, `system`, `source_url`, `date_range` e referência válida a `<raiz-sistema>/catalogo-assuntos-canonicos.yml`.
11. Toda anotação (`ANN-NNNN`) está vinculada a `topic_ids` e `subject_keys` existentes, com `supported_by` e `epistemic_status` preenchidos quando aplicável.
12. Todas as `subject_keys` utilizadas existem no catálogo compartilhado, o catálogo respeita o schema fechado da Seção 4.5 e suas `occurrences` estão 100% sincronizadas com os `topics` do índice.

## 9. Verificação e validação observáveis

| Mecanismo | Tipo | Evidência de aprovação |
| --- | --- | --- |
| Parser YAML e schema fechado | Verificação estrutural | Índice (incluindo `verification` e `annotations[].source_ref`) e catálogo parseiam sem erro e não contêm chaves não autorizadas. |
| Validador de IDs e tipagem temporal | Verificação estrutural | Nenhum ID duplicado; todos seguem o padrão definido e todo `timestamp` é `str` (nunca `datetime` sem aspas). |
| Verificador de referências e relações | Verificação de links | Todo `reply_to`, `message_id`, `source_ref`, `topics[].relations` (sem `mesmo_assunto`) e `annotations[].relations` existe. |
| Validador de âncoras no Markdown | Verificação estrutural | Nenhuma âncora empilhada consecutivamente, nenhuma âncora em bloco de código cercado ou *inline* em lista, e correspondência exata com `topics`. |
| Validador de chaves e sincronismo do catálogo | Verificação estrutural | 100% das `subject_key` e `occurrences` do catálogo coincidem exatamente com os `topics` do índice (`topic_id`, `timestamp`, `epistemic_role`). |
| Detector de cópia de títulos e definições | Verificação semântica automatizada | Nenhum `semantic_title` coincide com cabeçalhos numerados/genéricos e nenhum `sustains[].target` copia a `definition` do catálogo. |
| Detector de espelhamento 1:1 | Verificação semântica automatizada | `annotations` não espelha mecanicamente 1:1 todos os `topics` nem repete literalmente `claim` em `statement`. |
| Verificador de vínculo `ANN` ↔ `ASS` | Verificação referencial | Toda `ANN-NNNN` aponta para ao menos um `topic_id` existente e toda `subject_key` da anotação aparece nos `topics` citados. |
| Comparação com a fonte | Verificação de integridade | O texto original coincide com a fonte, exceto frontmatter, navegação do topo, cabeçalhos `MSG-*` e marcações `ASS-*`. |
| Revisão semântica | Validação humana | Cada anotação é sustentada pelo trecho citado e não transforma proposta em decisão. |
| Consulta transversal de regressão | Validação operacional | Uma consulta por `subject_key` retorna todas as ocorrências do tema em arquivos, datas e horários diferentes, ordenadas cronologicamente com seu `epistemic_role` e `claim`. |

O validador DEVE falhar com erro explícito quando encontrar ID duplicado, chave fora do schema, `timestamp` sem aspas, âncora empilhada, relação `mesmo_assunto`, `sustains[].target` copiando definição do catálogo, referência inexistente, dessincronismo com o catálogo, mensagem sem fonte, decisão sem decisor ou espelhamento 1:1. O revisor DEVE registrar resultado, data, responsável e evidência para cada critério na seção `verification`.

### 9.1. Protocolo fechado de validação e autocorreção controlada (`REG-20`)

Ao executar `python3 ./contexto-ia/validar_registros.py "<caminho/registro-historico-mensagens.yml>"`, o responsável DEVE cumprir rigorosamente o fluxo abaixo:

1. **Execução obrigatória:** rodar o validador sobre o(s) índice(s) do escopo da tarefa. Quando a tarefa atualizar `catalogo-assuntos-canonicos.yml`, recomenda-se rodar a checagem de leitura nos demais índices do sistema para detectar regressões transversais.
2. **Interpretação da saída:**
   - **Código `0` (`RESULTADO: APROVADO (0 erros)`):** registrar a execução em `verification` (`validated_at`, `validator: validar_registros.py`, `checks`), mantendo `status: pendente` até a revisão semântica humana, e concluir a entrega.
   - **Código `1` (`RESULTADO: REPROVADO`):** ler todos os códigos `[REG-*]` e `[ASS-*]` retornados e classificá-los conforme a tabela abaixo.
3. **Ciclo de autocorreção (máximo de 3 ciclos):** para todos os erros classificados como **autocorrigíveis** dentro do histórico da tarefa atual, o agente DEVE aplicar as correções diretamente nos arquivos YAML (ou marcações de âncora permitidas) e reexecutar `validar_registros.py` sem precisar aguardar novo comando do utilizador.
4. **Proibições invioláveis durante a autocorreção:**
   - NUNCA editar `validar_registros.py`, `GUIA-001` ou `GUIA-002` para forçar aprovação.
   - NUNCA alterar o conteúdo original das mensagens no Markdown.
   - NUNCA renumerar, excluir ou reutilizar IDs já publicados (`history_id`, `MSG-*`, `ASS-*`, `ANN-*`).
   - NUNCA alterar `verification.status` para `aprovado` sem revisão humana.
5. **Parada obrigatória (*hard stop*):** o agente DEVE interromper a correção e apresentar relatório estruturado ao utilizador sempre que ocorrer qualquer uma das condições:
   - erro encontrado em **outro histórico fora do escopo da tarefa atual** (reportar os arquivos reprovados e aguardar autorização explícita, salvo se a tarefa inicial já autorizou migração/adequação global);
   - erro que exija juízo humano ou evidência ausente (ex.: `REG-10` sem evidência de decisor na fonte, colisão de `source_url` em `REG-15`, ou ambiguidade semântica em `ASS-012`);
   - persistência de erro após **3 ciclos** consecutivos de autocorreção.

#### Tabela de decisão para códigos de erro `[REG-*]`

| Código de erro | Ação obrigatória no histórico da tarefa |
| --- | --- |
| `YAML`, `REG-03`, `REG-04`, `REG-05`, `REG-07`, `REG-08`, `REG-16`, `REG-17`, `REG-18`, `REG-19` | **Autocorrigir:** corrigir sintaxe YAML, colocar aspas em `timestamp`, ajustar `reply_to`/`source_ref`, eliminar espelhamento 1:1, vincular `topic_ids`/`subject_keys`/`supported_by`, sincronizar `occurrences` no catálogo e remover chaves fora do schema fechado. |
| `REG-14` (alvo local quebrado em `relations`) | **Autocorrigir** se o alvo correto for inequívoco no mesmo histórico; caso contrário, **parada obrigatória**. |
| `REG-02` (ID duplicado já publicado), `REG-10` (decisão sem evidência de decisor/condição na fonte), `REG-14` (arquivo-fonte ausente no disco), `REG-15` (colisão de `source_url`) | **Parada obrigatória (*hard stop*):** não inventar dados nem renumerar IDs publicados; reportar evidência ao utilizador. |

*(Para códigos `[ASS-*]`, aplicar a tabela da Seção 4.1 de `GUIA-001`.)*

## 10. Aplicação ao histórico de referência

- O histórico de referência contém o índice `#1` tanto na primeira mensagem do utilizador quanto na resposta da IA, seguido por índices posteriores descontínuos.
- O responsável DEVE preservar esses índices em `source_ref` e atribuir IDs independentes às mensagens.
- O histórico também registra uma mudança de objetivo: a conversa começa com a avaliação da pesquisa e depois direciona o trabalho para projetar a arquitetura do ambiente.
- O responsável DEVE representar essa mudança como objetivos ligados às mensagens de origem, sem reescrever o objetivo inicial como se fosse igual ao objetivo posterior.
- O responsável DEVE manter a mensagem do utilizador, a resposta da IA, a aprovação declarada pela IA e a escolha posterior do utilizador como registros separados e vinculados.