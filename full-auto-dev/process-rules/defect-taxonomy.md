# Taxonomia de defeitos

## 1. Contexto e Objetivo

No desenvolvimento de software existem muitos termos para expressar "defeitos", cujos significados variam conforme o contexto. Este documento referencia as normas IEEE 1044, IEC 61508, ISO 26262 e ITIL para definir de maneira unívoca os termos relacionados a defeitos utilizados no framework `full-auto-dev`.

**Princípio de design:** como os termos japoneses equivalentes a "incidente/falha/defeito/avaria" (`障害`, `不具合`, `故障`) são polissêmicos, este framework **utiliza diretamente os termos em inglês** para eliminar qualquer ambiguidade.

---

## 2. Modelo de Cadeia Causal (IEEE 1044 / IEC 61508)

**Cadeia causal:**

```mermaid
flowchart LR
    Error["Error<br/>Erro humano"]
    Fault["Fault<br/>Estado incorreto latente"]
    Failure["Failure<br/>Manifestação de requisito não atendido"]
    Incident["Incident<br/>Impacto no serviço em produção"]
    Hazard["Hazard<br/>Fonte de perigo à segurança"]

    Error -->|"Causa"| Fault
    Fault -->|"Manifesta-se em execução"| Failure
    Failure -->|"Impacto em produção"| Incident
    Failure -->|"Condição que causa dano<br/>à vida ou propriedade"| Hazard
```

Um `Error` gera um `Fault`; quando o `Fault` se manifesta, torna-se uma `Failure`; quando a `Failure` impacta o serviço em produção, torna-se um `Incident`. Quando a `Failure` possui condições capazes de causar danos à vida humana ou à propriedade, é denominada `Hazard` (no contexto de Segurança Funcional).

---

## 3. Definições de Termos

### 3.1 Termos na Cadeia Causal (Conceitos Técnicos)

| Termo | Norma de referência | Definição | Exemplo concreto |
| --- | --- | --- | --- |
| **Error** | IEEE 1044 | Equívoco humano de percepção, julgamento ou operação; causa de um `Fault` | Interpretar incorretamente a condição de limite de um array e escrever código com erro *off-by-one* |
| **Fault** | IEEE 1044, IEC 61508 | Estado incorreto inserido em código, design ou especificação como resultado de um `Error`; é latente e não se manifesta até que condições específicas de execução sejam satisfeitas | Erro na condição de limite `if (i <= array.length)` (existe no código, mas ainda não foi executado) |
| **Failure** | IEEE 1044, IEC 61508 | Evento em que um `Fault` se manifesta em tempo de execução e o sistema deixa de atender a um requisito (funcional ou não funcional) | O *off-by-one* acima é executado e lança uma `ArrayIndexOutOfBoundsException` |

### 3.2 Fault Origin (Classificação pela Fase de Introdução)

Os `Fault`s são classificados em três tipos conforme a fase em que foram introduzidos. Identificar o `fault origin` na análise de causa raiz (*root cause analysis*) de um `Defect` determina qual artefato deve ser corrigido (especificação, design ou código).

| Termo | Norma de referência | Definição | Exemplo concreto |
| --- | --- | --- | --- |
| **Requirements Fault** | IEEE 1044 | `Fault` introduzido nos requisitos ou especificação; a própria especificação está incorreta ou incompleta | O requisito era "bloquear o login após 3 falhas", mas não constava na especificação ou foi escrito erroneamente como "5 vezes" |
| **Design Fault** | IEEE 1044 | `Fault` introduzido no design; a especificação está correta, mas o design está incorreto | A especificação está correta, mas o diagrama de sequência alocou a decisão de bloqueio na camada de UI em vez da camada de DB |
| **Implementation Fault** | IEEE 1044 | `Fault` introduzido na implementação (= *coding fault*); o design está correto, mas o código está incorreto | O design está correto, mas escreveu-se `failCount > 3` em vez de `failCount >= 3` |

**Correspondência entre Fault Origin e alvo de correção:**

| Fault Origin | Alvo de correção | Escopo de impacto |
| --- | --- | --- |
| Requirements Fault | Especificação Ch1-2 (`spec-foundation`) | Propaga-se para design, implementação e testes; maior custo |
| Design Fault | Especificação Ch3-4 (`spec-architecture`) | Propaga-se para implementação e testes |
| Implementation Fault | Código-fonte (`src/`) | Propaga-se para testes; menor custo |

### 3.3 Systematic Fault vs. Random Hardware Fault (IEC 61508)

A norma IEC 61508 divide os `Fault`s em duas grandes categorias: determinísticos e probabilísticos.

| Termo | Norma de referência | Definição | Existe em SW? |
| --- | --- | --- | :---: |
| **Systematic Fault** | IEC 61508 | `Fault` determinístico originado de um `error` humano; abrange requisitos, design e implementação; reproduz-se invariavelmente sob as mesmas condições | Sim |
| **Random Hardware Fault** | IEC 61508 | `Fault` probabilístico originado de degradação física de HW (envelhecimento, radiação etc.); manifesta-se apenas de forma probabilística | Não (não é um conceito próprio de SW) |

**Todos os `fault`s de software são `systematic fault`s.** Como o software não se degrada fisicamente, não existem `random hardware fault`s em SW. Ou seja, todo `fault` de SW origina-se inevitavelmente de um `error` humano e reproduz-se sempre sob as mesmas entradas e estados. Isso significa que "uma `failure` de SW que não pode ser reproduzida indica apenas que suas condições ainda não foram suficientemente identificadas".

### 3.4 Termos de Registro e Gestão (Conceitos de Processo)

| Termo | Norma de referência | Definição | `file_type` | Fase |
| --- | --- | --- | --- | --- |
| **Defect** | IEEE 1044 | Registro formal de uma `Failure` (ou `Fault`) descoberta em testes ou operação; inclui passos de reprodução, severidade, causa raiz e correção | `defect` | `testing`, `implementation` |
| **Incident** | ITIL, ISO 20000 | Interrupção não planejada de serviço ou degradação de qualidade ocorrida em ambiente de produção; registra todo o ciclo: detecção → investigação → mitigação → resolução → análise pós-incidente | `incident-report` | `operation` |

### 3.5 Termos Específicos de Segurança Funcional

| Termo | Norma de referência | Definição | Pré-condição |
| --- | --- | --- | --- |
| **Hazard** | IEC 61508, ISO 26262 | Fonte de perigo em que uma `Failure` pode causar dano à vida humana, integridade física, propriedade ou meio ambiente; o `Hazard` em si ainda não é um acidente (`Accident`) | Somente quando o processo condicional "Segurança Funcional (HARA/FMEA)" estiver ativo |
| **Risk (segurança)** | IEC 61508 | Probabilidade de ocorrência do `Hazard` × Exposição × Controlabilidade; conceito distinto do risco de projeto (`file_type: risk`) | Idem |
| **ASIL** | ISO 26262 | *Automotive Safety Integrity Level*; nível de integridade de segurança baseado na avaliação de `Risk` (A a D). Fora do setor automotivo, utiliza-se `SIL` (IEC 61508) | Idem |
| **HARA** | ISO 26262 | *Hazard Analysis and Risk Assessment*; método de análise para identificar `Hazard`s e avaliar `Risk`s | Idem |
| **FMEA** | IEC 60812 | *Failure Mode and Effects Analysis*; método para analisar sistematicamente os modos de ocorrência de `Fault`s e seus efeitos | Idem |

---

## 4. Diagrama Detalhado da Cadeia Causal

**Cadeia causal completa de Error até Accident (com classificação por fault origin):**

```mermaid
flowchart TD
    subgraph Origin["Camada de Origem"]
        Error["Error<br/>Erro humano<br/>Falha de percepção, julgamento ou operação"]
    end

    subgraph Latent["Camada Latente (Todos Systematic Fault)"]
        ReqFault["Requirements Fault<br/>Fault introduzido na especificação"]
        DesFault["Design Fault<br/>Fault introduzido no design"]
        ImpFault["Implementation Fault<br/>Fault introduzido no código"]
    end

    subgraph Manifest["Camada Manifesta"]
        Failure["Failure<br/>Evento de não atendimento a requisito<br/>Manifestado em teste ou produção"]
    end

    subgraph Record["Camada de Registro"]
        Defect["Defect<br/>Registro formal de problema<br/>file_type: defect"]
        IncidentRec["Incident<br/>Registro de impacto em produção<br/>file_type: incident-report"]
    end

    subgraph Safety["Camada de Segurança Funcional"]
        Hazard["Hazard<br/>Fonte de perigo<br/>à vida ou propriedade"]
        Accident["Accident<br/>Ocorrência real de dano"]
    end

    Error -->|"Introduzido na especificação"| ReqFault
    Error -->|"Introduzido no design"| DesFault
    Error -->|"Introduzido na codificação"| ImpFault
    ReqFault -->|"Manifesta-se sob condição de execução"| Failure
    DesFault -->|"Manifesta-se sob condição de execução"| Failure
    ImpFault -->|"Manifesta-se sob condição de execução"| Failure
    Failure -->|"Descoberto durante testes"| Defect
    Failure -->|"Ocorrido em produção"| IncidentRec
    Failure -->|"Se relacionado à segurança"| Hazard
    Hazard -->|"Se proteções forem insuficientes"| Accident

    style Origin fill:#FFE0B2,stroke:#333,color:#000
    style Latent fill:#FFF9C4,stroke:#333,color:#000
    style Manifest fill:#FFCDD2,stroke:#333,color:#000
    style Record fill:#C8E6C9,stroke:#333,color:#000
    style Safety fill:#E1BEE7,stroke:#333,color:#000
```

A cadeia causal é composta por 5 camadas: laranja (origem) → amarelo (latente) → vermelho (manifesta) → verde (registro) → roxo (segurança). Todos os `fault`s da camada latente são `systematic fault`s (`fault`s determinísticos oriundos de `error` humano) e são classificados em três tipos conforme o `fault origin`: `requirements`, `design` e `implementation`. O desenvolvimento de SW comum opera das camadas de origem até registro; a camada de segurança é adicionada apenas quando Segurança Funcional está ativa.

---

## 5. Distinção entre Pares Confusos

### 5.1 Fault vs. Defect

| Aspecto | Fault | Defect |
| --- | --- | --- |
| Natureza | Estado técnico (latente) | Registro gerencial (documento) |
| Local de existência | No código ou no design | `project-records/defects/` |
| Visibilidade | Invisível até ser descoberto em testes | Visível a partir do momento do registro |
| Relação | Quando um `Fault` é descoberto e registrado... | → torna-se um `Defect` |

### 5.2 Failure vs. Incident

| Aspecto | Failure | Incident |
| --- | --- | --- |
| Escopo | Evento técnico (em testes ou em produção) | Evento operacional (apenas em ambiente de produção) |
| Local de ocorrência | Ambiente de testes, desenvolvimento ou produção | Apenas ambiente de produção |
| Destino de registro | Em testes → `Defect`; em produção → `Incident` | `file_type: incident-report` |
| Relação | Todo `Incident` é uma `Failure`, mas... | uma `Failure` durante testes não é um `Incident` |

### 5.3 Defect vs. Incident

| Aspecto | Defect | Incident |
| --- | --- | --- |
| Fase | `implementation`, `testing` | `operation` |
| `owner` | `test-engineer` | `lead` |
| Objetivo | Correção do `Fault` e prevenção de recorrência | Restauração do serviço e análise pós-incidente |
| `file_type` | `defect` (`DEF-NNN`) | `incident-report` (`INC-NNN`) |
| Relação | Pode ser aberto a partir da investigação de causa raiz de um `Incident` | A investigação de causa raiz de um `Incident` pode originar novos `Defect`s |

### 5.4 Hazard vs. Risk (de Projeto)

| Aspecto | Hazard | Risk (`file_type: risk`) |
| --- | --- | --- |
| Norma de referência | IEC 61508, ISO 26262 | PMBOK, CMMI-RSKM |
| Objeto | Danos à vida humana, propriedade ou meio ambiente | Impacto nos objetivos do projeto (cronograma, custo, qualidade) |
| Fórmula de avaliação | Probabilidade de ocorrência × Exposição × Controlabilidade | Probabilidade de ocorrência × Impacto (pontuação 1–9) |
| Condição de aplicação | Somente quando o processo condicional "Segurança Funcional" estiver ativo | Todos os projetos (processo obrigatório) |
| Destino de registro | `project-records/safety/` | `project-records/risks/` |

---

## 6. Regras de Uso de Termos no Framework

### 6.1 Regras Básicas

1. **Utilizar diretamente os termos em inglês.** Não traduzir `Error`, `Fault`, `Failure`, `Defect`, `Incident` e `Hazard` para o idioma local.
2. **Não utilizar termos genéricos como "pane", "problema", "avaria" ou "bug" (`障害`, `不具合`, `故障`, `バグ`).** Eliminar termos polissêmicos e referenciar de forma unívoca pelos termos em inglês.
3. **O significado deve ser determinado pelo termo, e não pelo contexto.** Usar "tratamento de `Incident`" em vez de "tratamento de falha/incidente genérico" e "ticket de `Defect`" em vez de "ticket de problema".

### 6.2 Correspondência com `file_type`

| Termo | `file_type` | Formato de ID | Destino de registro |
| --- | --- | --- | --- |
| `Defect` | `defect` | `DEF-NNN` | `project-records/defects/` |
| `Incident` | `incident-report` | `INC-NNN` | `project-records/incidents/` |
| `Hazard` | (Registrado em `project-records/safety/` como resultado da análise HARA/FMEA) | — | `project-records/safety/` |

### 6.3 Termos Utilizados na Análise de Causa Raiz de Defect

Ao descrever a causa raiz no `Detail Block` de um `Defect`, estruture o texto utilizando os termos da cadeia causal:

```markdown
## Root Cause Analysis

- **Failure**: Retorno de erro 500 durante o login
- **Fault**: Ausência de verificação de null em `auth-service.ts:42`
- **Fault Origin**: implementation fault (o design especificava guarda contra null; lapso durante a codificação)
- **Error**: O desenvolvedor deixou passar um campo nullable na resposta OAuth
- **Correção**: Adicionar verificação de null e retornar 401 quando não autenticado
- **Prevenção de recorrência**: Adicionar regra de lint aplicando strict null check ao tipo de resposta OAuth
```

Descrever na ordem `Failure` (o que aconteceu) → `Fault` (onde o código está incorreto) → `Fault Origin` (em qual fase — especificação/design/implementação — foi introduzido) → `Error` (por que isso ocorreu) aumenta a precisão na identificação do alvo de correção e das medidas preventivas.

**Decisão de correção conforme o Fault Origin:**

| Fault Origin | Artefato a ser corrigido | Dimensão do `review-agent` |
| --- | --- | --- |
| Requirements Fault | `spec-foundation` (Ch1-2) → propaga-se para todos os artefatos posteriores | `R1` (Qualidade de requisitos) |
| Design Fault | `spec-architecture` (Ch3-4) → propaga-se para implementação e testes | `R2` (Princípios de design) |
| Implementation Fault | `src/` (código-fonte) → propaga-se para testes | `R3` (Qualidade de codificação) |

---

## 7. Métodos de Análise de Segurança Funcional (HARA / FMEA / FTA)

Define os três métodos de análise utilizados quando o processo condicional "Segurança Funcional" está ativo.

### 7.1 Visão Geral e Escolha dos Métodos

| Método | Norma de referência | Objetivo | Abordagem |
| --- | --- | --- | --- |
| **HARA** | ISO 26262 | Identificar `hazard`s em nível de sistema e derivar *safety goals* | *Top-down*: função → modo de falha → `hazard` → avaliação de risco → atribuição de ASIL/SIL |
| **FMEA** | IEC 60812 | Analisar exaustivamente modos de `fault` e efeitos em nível de componente | *Bottom-up*: cada peça/módulo → modo de falha → efeito → RPN (Severidade × Ocorrência × Detecção) |
| **FTA** | IEC 61025 | Investigar causas de forma reversa a partir de um evento indesejado específico (*top event*) | *Top-down*: *top event* → decomposição lógica de causas via portas AND/OR → cálculo de probabilidade de eventos básicos |

### 7.2 Critérios de Adoção e Momento de Execução

**Fluxo de execução da análise de segurança:**

```mermaid
flowchart TD
    Start["Segurança Funcional ativa<br/>Definido na fase setup"]
    HARA_Exec["Execução de HARA<br/>Início da fase design<br/>Antes do detalhamento do Ch3"]
    SG["Derivação de Safety Goal<br/>Atribuição de ASIL/SIL"]
    FMEA_Q{"Arquitetura<br/>Ch3 definida?"}
    FMEA_Exec["Execução de FMEA<br/>Fase design<br/>Após definição do Ch3"]
    FTA_Q{"Causa de hazard de<br/>alto risco é complexa?"}
    FTA_Exec["Execução de FTA<br/>Fase design<br/>Após HARA"]
    SR["Safety Requirement<br/>Adicionado ao Ch2 NFR da especificação"]
    Verify["Verificação dos requisitos de segurança<br/>Fase testing"]

    Start -->|"Obrigatório"| HARA_Exec
    HARA_Exec -->|"Lista de Hazards"| SG
    SG -->|"Safety Goal"| SR
    SG -->|"Decisão"| FMEA_Q
    FMEA_Q -->|"Sim"| FMEA_Exec
    FMEA_Q -->|"Não"| Ch3["Concluir definição do Ch3"]
    Ch3 -->|"Arquitetura definida"| FMEA_Exec
    FMEA_Exec -->|"Resultado da avaliação RPN"| SR
    SG -->|"Decisão"| FTA_Q
    FTA_Q -->|"Sim"| FTA_Exec
    FTA_Q -->|"Não"| SR
    FTA_Exec -->|"Estrutura causal"| SR
    OpsIncident["Incidente grave em operation"] -->|"Causa complexa"| OpsFTA["FTA operacional pelo architect a pedido do lead"]
    OpsFTA -->|"Causas e contramedidas"| Postmortem["Atualizar análise pós-incidente"]
    SR -->|"Derivação de casos de teste"| Verify

    style Start fill:#E1BEE7,stroke:#333,color:#000
    style HARA_Exec fill:#FFCDD2,stroke:#333,color:#000
    style FMEA_Exec fill:#FFE0B2,stroke:#333,color:#000
    style FTA_Exec fill:#FFF9C4,stroke:#333,color:#000
    style SR fill:#C8E6C9,stroke:#333,color:#000
    style Verify fill:#BBDEFB,stroke:#333,color:#000
```

A análise de segurança parte da HARA, enquanto FMEA e FTA aprofundam seus resultados. A HARA é obrigatória; FMEA e FTA são executadas de forma condicional.

**Critérios de adoção:**

| Método | Critério de adoção | Momento de decisão | Responsável |
| --- | --- | --- | --- |
| **HARA** | **Obrigatória em todos os projetos** com Segurança Funcional ativa | Fase `setup` (confirmada simultaneamente à ativação de Segurança Funcional) | `architect` (com apoio de `security-reviewer`) |
| **FMEA** | Executada quando HARA está ativa **e** a arquitetura (Ch3) foi definida; SW-FMEA só faz sentido após a definição da divisão modular | Fase `design` (após definição do Ch3) | `architect` |
| **FTA** | Quando qualquer uma das condições ocorrer: (a) análise causal de `hazard` classificado na HARA como **ASIL C ou superior** (ou SIL 3 ou superior); (b) necessidade de visualizar padrões em que **múltiplos `fault`s independentes se combinam em condição AND para gerar um `hazard`**; (c) na fase `operation`, **análise de causa raiz de `incident` grave** cuja cadeia causal seja complexa demais apenas para a RCA de `defect` | Fase `design` (após HARA) ou fase `operation` (na ocorrência de `incident`) | `architect` (`design` e `operation`, a pedido do `lead`) |

### 7.3 Detalhamento da HARA

**Objetivo:** identificar todos os `hazard`s que o sistema pode provocar e atribuir um *safety goal* a cada `hazard`.

**Entradas:** `spec-foundation` (Ch1-2: requisitos funcionais e não funcionais), `interview-record` (conhecimento de domínio).

**Saídas:** lista de `Hazard`s, lista de *Safety Goals*, atribuição de ASIL/SIL, *Safety Requirements* (adicionados ao Ch2 NFR de `spec-foundation`).

**Procedimento:**

1. Listar as funções do sistema (a partir da lista de FR do Ch2 de `spec-foundation`)
2. Identificar os *failure modes* de cada função ("O que acontece se esta função operar incorretamente, parar ou agir de forma não intencional?")
3. Identificar os `hazard`s causados por cada *failure mode* ("Qual é o impacto para a vida humana, propriedade ou meio ambiente?")
4. Avaliar o `risk` de cada `hazard` (probabilidade de ocorrência × exposição × controlabilidade)
5. Atribuir o nível de integridade de segurança (ISO 26262: ASIL A a D; IEC 61508: SIL 1 a 4)
6. Derivar um *safety goal* para cada `hazard`
7. Derivar *safety requirements* a partir dos *safety goals* e adicioná-los aos NFRs do Ch2 de `spec-foundation`

**Destino de registro:** `project-records/safety/safety-analysis-{NNN}-{YYYYMMDD}-{HHMMSS}.md` (`analysis_type: hara`).

### 7.4 Detalhamento da FMEA

**Objetivo:** analisar exaustivamente os modos de `fault` e seus efeitos para cada componente da arquitetura, descobrindo fragilidades de design.

**Entradas:** `spec-architecture` (Ch3: design de componentes), resultados da HARA (*safety goals*).

**Saídas:** tabela FMEA (componente × *failure mode* × efeito × severidade × ocorrência × detecção × RPN), recomendações de melhoria de design.

**Procedimento:**

1. Listar cada componente/módulo da arquitetura
2. Identificar os *failure modes* de cada componente
3. Avaliar o efeito de cada *failure mode* (local / sistêmico / segurança)
4. Calcular `RPN` (*Risk Priority Number*) = Severidade (S) × Ocorrência (O) × Detecção (D)
5. Propor melhorias de design para itens cujo RPN ultrapasse o limiar
6. Refletir as melhorias em `spec-architecture`

Use notas inteiras de 1 a 10 para severidade (S), ocorrência (O) e dificuldade de detecção (D). Como escala inicial do framework, 1 corresponde a efeito desprezível, ocorrência remota ou detecção praticamente certa. A nota 10 corresponde, respectivamente, a efeito catastrófico, ocorrência muito frequente ou ausência de controle de detecção. Antes de pontuar, documente critérios para os valores intermediários e evidências por componente. Adote a escala exigida pelo projeto quando aplicável, recalibrando os limiares.

**Referência de limiares de RPN:**

| Faixa de RPN | Nível de risco | Ação |
| --- | --- | --- |
| 1–50 | Low | Manter estado atual; apenas registrar |
| 51–100 | Medium | Avaliar melhoria; tratar na próxima iteração de design |
| 101–200 | High | Melhoria obrigatória; tratar ainda dentro da fase `design` |
| 201+ | Critical | Ação imediata; considerar redesenho da arquitetura |

**Destino de registro:** `project-records/safety/safety-analysis-{NNN}-{YYYYMMDD}-{HHMMSS}.md` (`analysis_type: fmea`).

### 7.5 Detalhamento da FTA

**Objetivo:** investigar de forma reversa as causas de um evento indesejado específico (*top event*) por meio de estrutura lógica AND/OR, identificando causas raiz e probabilidades de ocorrência.

**Entradas:** resultados da HARA (`hazard` de alto risco) ou `incident-report` (`incident` grave).

**Saídas:** diagrama de Árvore de Falhas (*Fault Tree*, em Mermaid), lista e probabilidades de eventos básicos, análise de conjuntos de corte (*cut sets*).

**Procedimento:**

1. Definir o *Top Event* (ex.: "Freio de emergência não aciona")
2. Decompor as causas diretas do *Top Event* usando portas lógicas AND/OR
3. Decompor as causas recursivamente até alcançar eventos básicos (causas que não podem mais ser decompostas)
4. Quantificar cada evento básico somente quando houver dados e hipóteses justificáveis. Para falha sistemática de software, analisar o gatilho, a exposição e as barreiras. Sem evidência que sustente um valor, registrar `não quantificado`, manter a análise qualitativa e explicitar a limitação no resultado agregado.
5. Identificar os conjuntos de corte mínimos (*minimal cut sets* — menor combinação de eventos básicos que provoca o *top event*)
6. Refletir os resultados em melhorias de design ou em medidas preventivas contra recorrência de `incident`

**Exemplo de diagrama Fault Tree (Mermaid):**

```mermaid
flowchart TD
    TOP["Top Event<br/>Freio de emergência não aciona"]
    OR1{"OR"}
    AND1{"AND"}
    BE1["Failure do sensor<br/>P=1e-4"]
    BE2["Fault de SW<br/>Error no cálculo de distância"]
    BE3["Failure do atuador<br/>P=1e-5"]
    BE4["Perda de comunicação<br/>P=1e-6"]

    TOP -->|"Decomposição causal"| OR1
    OR1 -->|"Caminho 1"| AND1
    OR1 -->|"Caminho 2"| BE3
    OR1 -->|"Caminho 3"| BE4
    AND1 -->|"Condição 1"| BE1
    AND1 -->|"Condição 2"| BE2
```

O *Top Event* é estruturado por portas OR (ocorre por qualquer um dos caminhos) e portas AND (ocorre apenas quando todas as condições se verificam simultaneamente). Caminhos com portas AND permitem reduzir a probabilidade de ocorrência por meio de design redundante.

**Destino de registro:** `project-records/safety/safety-analysis-{NNN}-{YYYYMMDD}-{HHMMSS}.md` (`analysis_type: fta`).

### 7.6 Termos Específicos de Segurança Funcional

| Termo | Definição | Contexto de uso |
| --- | --- | --- |
| **Safety Goal** | Requisito de segurança de mais alto nível para um `Hazard`; sua violação conduz a um `Accident` | Saída da HARA |
| **Safety Requirement** | Requisito concreto para concretizar um `Safety Goal`; adicionado aos NFRs do Ch2 da especificação | Especificação e design |
| **Safe State** | Estado do sistema em que não existe `Hazard` ou o nível de `Risk` é aceitável | Design e testes |
| **FTTI** | *Fault Tolerant Time Interval*; tempo máximo tolerável entre a ocorrência de um `Fault` e a concretização de um `Hazard` | Design |
| **RPN** | *Risk Priority Number* (Severidade × Ocorrência × Detecção); quantifica a prioridade de risco de um `fault` na FMEA | FMEA |
| **Cut Set** | Combinação de eventos básicos que provoca o *top event* na *Fault Tree*; os conjuntos de corte mínimos são o foco do design de segurança | FTA |
| **ASIL** | *Automotive Safety Integrity Level* (ISO 26262); 4 níveis de A (mais baixo) a D (mais alto) | HARA |
| **SIL** | *Safety Integrity Level* (IEC 61508); 4 níveis de 1 (mais baixo) a 4 (mais alto); utilizado fora do setor automotivo | HARA |

---

## 8. Reflexo no Glossário (`glossary.md`)

O conteúdo deste documento já foi refletido no [Glossário do framework](glossary.md).

- Registro de `error`, `fault`, `failure`, `defect` (alterado), `incident`, `hazard` e `fault origin` na seção §1
- Registro de `fault vs defect`, `failure vs incident`, `defect vs incident` e `hazard vs risk` na seção §4

---

## 9. Impacto em Todos os Documentos do Framework

Classificação dos pontos que exigem substituição de termos genéricos de "pane/incidente" (`障害`) pelos termos em inglês:

| Expressão atual | Substituição | Arquivos afetados |
| --- | --- | --- |
| `障害票` (ticket de falha) | `defect` ticket (`defect 票`) | `process-rules`, `document-rules`, `CLAUDE.md` |
| `障害カーブ` (curva de falhas) | `defect curve` | `process-rules`, `document-rules`, `full-auto-dev.md` |
| `障害修正` (correção de falha) | correção de `defect` (`defect 修正`) | `CLAUDE.md` |
| `障害対応手順` (procedimento de resposta a falhas) | procedimento de resposta a `incident` (`incident 対応手順`) | `document-rules` (`runbook`) |
| `障害オープン数` (total de falhas abertas) | número de `defect` abertos (`defect open 数`) | `process-rules` |
| `障害の重大度` (severidade da falha) | `defect severity` | `document-rules` |
| `障害ステータス` (status da falha) | `defect status` | `document-rules` |
| `障害報告` (relatório de falha) | relatório de `defect` (`defect 報告`) | `document-rules` |
| `障害検出` (detecção de falha) | detecção de `defect` (`defect 検出`) | `process-rules` |
| `インシデント記録` (registro de incidente) | `incident report` | `document-rules`, `README` |
| `インシデント管理` (gestão de incidentes) | `incident management` | `full-auto-dev.md` |
