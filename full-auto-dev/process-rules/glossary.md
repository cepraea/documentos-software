# Glossário

> **Posicionamento deste documento:** definição dos termos utilizados no framework `full-auto-dev`. Não inclui termos genéricos de dicionário. Registra o significado específico do framework, a justificativa de seleção e as alternativas rejeitadas.
>
> **Documentos relacionados:** [Regras de Processo](full-auto-dev-process-rules.md), [Regras de Documentação](full-auto-dev-document-rules.md), [Lista de Agentes](agent-list.md), [Taxonomia de Termos de Defeitos](defect-taxonomy.md)

---

## 1. Termos Selecionados Intencionalmente

Termos escolhidos deliberadamente entre múltiplos sinônimos. Registra as alternativas não adotadas e o motivo da escolha.

| Termo | Inglês | Definição | Não adotado | Motivo |
| --- | --- | --- | --- | --- |
| Requisito (`要求`) | `requirement` | Condição que o sistema deve atender. Formalizado em sintaxe EARS | `要件` (exigência derivada) | `要求` é a origem (o que se demanda); `要件` é derivado (condição a satisfazer). Padronizado como `Requirements` = `要求` |
| Entrevista (`インタビュー`) | `interview` | Extração de requisitos por meio de perguntas estruturadas ao usuário | `ヒアリング` (*hearing*) | *Hearing* no japonês é empréstimo inadequado (*wasei-eigo*); em inglês significa audiência judicial ou audição |
| `status` | `status` | Valor que indica a posição atual no workflow | `state` | A distinção entre `state` (modo de existência) e `status` (posição de progresso) é desnecessária na prática; padronizado como `status` |
| `error` | `error` | Equívoco humano de percepção, julgamento ou operação; causa de um `fault` (IEEE 1044). Consulte a [Taxonomia de Defeitos](defect-taxonomy.md) | `誤り` (erro comum) | Padronizado em inglês; o termo cotidiano japonês tem baixa precisão técnica |
| `fault` | `fault` | Estado incorreto latente inserido em código, design ou especificação em decorrência de um `error`; não se manifesta até ser acionado (IEEE 1044, IEC 61508) | `フォールト`, `欠陥` | Padronizado em inglês; forma em katakana também rejeitada |
| `failure` | `failure` | Evento em que um `fault` se manifesta em tempo de execução e o sistema deixa de atender a um requisito (IEEE 1044, IEC 61508) | `フェイラー`, `故障`, `障害` | `故障` remete a hardware e `障害` é polissêmico; padronizado em inglês |
| `defect` | `defect` | Registro formal (`file_type`) de uma `failure` (ou `fault`) encontrada em testes ou operação. Cadeia causal: `error` → `fault` → `failure` → `defect` | `障害`, `bug`, `バグ`, `不具合` | `障害` causa confusão com `failure`/`incident` e foi abolido; padronizado em inglês |
| `incident` | `incident` | Evento não planejado com impacto no serviço em ambiente de produção (ITIL, ISO 20000). `file_type`: `incident-report` | `障害`, `インシデント` | Padronizado em inglês; forma em katakana também rejeitada |
| `hazard` | `hazard` | Fonte de perigo em que uma `failure` pode causar dano à vida, à propriedade ou ao ambiente (IEC 61508). Usado quando o processo condicional de Segurança Funcional está ativo | `ハザード` | Padronizado em inglês |
| `fault origin` | `fault origin` | Fase em que um `fault` foi introduzido. Classificado em 3 tipos: `requirements fault`, `design fault` e `implementation fault` (IEEE 1044). Usado na análise de causa raiz (RCA) de `defect` | — | Eixo de classificação para identificar a origem do `fault` na cadeia causal |
| `HARA` | `HARA` | *Hazard Analysis and Risk Assessment* (ISO 26262). Método de análise para identificar `hazard` em nível de sistema e derivar *safety goals*. Obrigatório quando Segurança Funcional está ativa | — | Análise top-down. Consulte a seção §7 da [Taxonomia de Defeitos](defect-taxonomy.md) |
| `FMEA` | `FMEA` | *Failure Mode and Effects Analysis* (IEC 60812). Método para analisar exaustivamente modos de `fault` e seus efeitos em nível de componente | — | Análise bottom-up. Executada após a definição do Ch3 |
| `FTA` | `FTA` | *Fault Tree Analysis* (IEC 61025). Método de busca reversa das causas de um *top event* específico via portas lógicas AND/OR | — | Análise top-down. Usada para analisar causas de `hazard` de alto risco ou `incident` grave |
| `interview-record` | Registro de entrevista | Registro estruturado da entrevista com o usuário (`file_type`) | `hearing-record` | Alinhado à seleção do termo `interview` acima |
| `disaster-recovery-plan` | Plano de recuperação de desastres | Definição de procedimentos de recuperação baseados em RPO/RTO (`file_type`) | `dr-plan` | Segue a regra de proibição de abreviações em namespaces |

## 2. Conceitos Específicos do Framework

Conceitos definidos por este framework que não constam em dicionários comuns.

| Termo | Definição |
| --- | --- |
| `STFB` | *Stable Top, Flexible Bottom* (topo estável, base flexível). Estrutura de capítulos de especificação baseada no Princípio de Dependências Estáveis (SDP): capítulos superiores são estáveis e abstratos; capítulos inferiores são mutáveis e concretos |
| `ANMS` | *AI-Native Minimal Spec*. Formato de especificação em arquivo Markdown único, voltado a projetos que cabem em 1 janela de contexto |
| `ANPS` | *AI-Native Plural Spec*. Formato de especificação em múltiplos arquivos Markdown + Common Block, voltado a projetos de médio porte |
| `ANGS` | *AI-Native Graph Spec*. Formato de especificação baseado em GraphDB + Git para projetos de grande porte, com Markdown atuando como camada de visualização |
| `Common Block` | Bloco de metadados comum a todos os `file_type`. Prova de identidade do arquivo (identificação, estado, workflow, contexto e proveniência) |
| `Form Block` | Bloco de campos estruturados específico de cada `file_type`. Interpretado (*parsed*) por agentes para decisões e ações |
| `Detail Block` | Zona de descrição detalhada. Corpo do conhecimento de domínio, lido por humanos e agentes para compreensão |
| `Footer` | Bloco de histórico de atualizações (*append-only*), voltado a auditoria |
| `In` | Entrada do agente. Arquivos já existentes no início da tarefa; imutáveis (somente leitura) |
| `Out` | Saída do agente. Artefato final entregue ao término da tarefa, correspondente às *End Conditions*; torna-se o `In` do agente seguinte |
| `Work` | Arquivos temporários de trabalho do agente. Devem ser excluídos após a conclusão do `Out` e nunca reutilizados |

## 3. Avaliação de Permissão para Abreviações

Registro das decisões sobre o uso de abreviações em namespaces (nomes de `file_type`). Regra geral: abreviações são proibidas (consulte §7 de `document-rules`), admitindo-se exceções apenas para siglas técnicas universais que melhorem legibilidade e concisão.

| Abreviação | Nome Oficial | Decisão | Motivo |
| --- | --- | :---: | --- |
| `WBS` | Work Breakdown Structure | Permitida | Termo universal em gestão de projetos; ninguém escreve "Work Breakdown Structure" por extenso |
| `SRS` | Software Requirements Specification | Permitida apenas em nome de agente | `srs-writer` é nome de agente (fora da regra de namespaces). Proibida em namespaces |
| `DR` | Disaster Recovery | Proibida | Renomeado para `disaster-recovery-plan` (3 palavras, dentro do limite) |
| `CR` | Change Request | Proibida | Campo renomeado para `change_request_status` |
| `HW` | Hardware | Permitida | Sigla universal de engenharia de sistemas embarcados/IoT; adotada em `hw-requirement-spec` por simetria e concisão junto a `ai-requirement-spec` |
| `AI` | Artificial Intelligence | Permitida | Termo de uso geral; utilizada em `ai-requirement-spec` |
| `FW` | Framework | Proibida | `framework-requirement-spec` tem 3 palavras (dentro do limite) e `FW` pode gerar ambiguidade com *Firmware* |

## 4. Distinção entre Pares Confusos

Esclarece a diferença entre conceitos semelhantes, porém distintos.

| Par | Distinção |
| --- | --- |
| Requisito (`要求`) vs. Solicitação de Mudança (`変更要求`) | Requisito = `requirement` (condição que o sistema deve atender). Solicitação de mudança = `change request` (pedido de alteração originado pelo usuário após aprovação da especificação). Apesar da semelhança na tradução, em inglês são termos distintos (`requirement` vs. `request`) |
| Especificação vs. Template | Especificação = artefato específico do projeto (`docs/spec/`). Template = modelo fornecido pelo framework (`process-rules/spec-template.md`) |
| Agente vs. Subagente | Agente = os 12 papéis registrados em `agent-list`. Subagente = processo filho disparado pelo Claude Code (o que inclui agentes) |
| `lead` vs. `organizer` | `lead` = agente orquestrador definido nas regras de processo. `organizer` = agente de travessia de grafo proposto no artigo sobre ANGS. Atualmente representam o mesmo papel em contextos diferentes |
| `document_status` vs. `{type}_status` | Ambos são `status`: `document_status` pertence ao Common Block (ciclo de vida documental: `draft`/`review`/`approved`/`archived`); `{type}_status` pertence ao Form Block (posição no workflow específico do domínio) |
| `fault` vs. `defect` | `fault` = estado incorreto latente no código (ainda não descoberto). `defect` = ticket formal registrado após a descoberta (`file_type`). Um `fault` descoberto é registrado como `defect` |
| `failure` vs. `incident` | `failure` = evento técnico de não atendimento a requisito (inclusive em testes). `incident` = evento operacional em que uma `failure` afeta o serviço em produção. Uma `failure` durante testes não é `incident` |
| `defect` vs. `incident` | `defect` = registro de descoberta em desenvolvimento/testes (`file_type: defect`, `owner: test-engineer`). `incident` = registro de ocorrência em produção (`file_type: incident-report`, `owner: lead`). Pertencem a fases diferentes |
| `hazard` vs. `risk` | `hazard` = fonte de perigo à vida ou propriedade (IEC 61508). `risk` = impacto sobre objetivos do projeto (`file_type: risk`). `hazard` é específico de Segurança Funcional; `risk` aplica-se a todos os projetos |
