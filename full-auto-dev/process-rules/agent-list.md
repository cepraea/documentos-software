# Lista de Agentes

> **Posicionamento deste documento:** catálogo completo (*Single Source of Truth*) de todos os agentes registrados no framework `full-auto-dev`. Atualizar este documento sempre que um agente for adicionado, alterado ou removido.
>
> **Fontes de derivação:** [Regras de Processo](full-auto-dev-process-rules.md) §2–4, §7, §9 / [Regras de Gestão Documental](full-auto-dev-document-rules.md) §7, §7.1, §11
>
> **Documentos relacionados:** [Convenção de Estrutura de Prompts](prompt-structure.md) e prompts individuais de cada agente (`.claude/agents/*.md`)

---

## 1. Lista de Agentes

### 1.1 Agentes do Ciclo de Desenvolvimento de Projetos (12 Agentes)

| # | `name` | Papel | `model` | Fases Principais |
| :---: | --- | --- | :---: | --- |
| 1 | `lead` | Orquestração geral do projeto, controle de transições de fase, escalonamento e registro de decisões | `opus` | Todas as fases |
| 2 | `srs-writer` | Estruturação do conceito do usuário, entrevista e criação dos Ch1-2 da especificação | `opus` | `planning` |
| 3 | `architect` | Avaliação técnica de dependências externas, detalhamento dos Ch3-6, OpenAPI, observabilidade, DR e segurança funcional | `opus` | `dependency-selection`, `design` |
| 4 | `security-reviewer` | Modelagem de ameaças, design de segurança, varreduras SAST/SCA/DAST e revisão de patches | `opus` | `design`, `implementation`, `operation` |
| 5 | `implementer` | Implementação de código-fonte e criação de testes unitários | `opus` | `implementation` |
| 6 | `test-engineer` | Plano de testes, execução de testes, rastreabilidade, cobertura e testes de desempenho | `sonnet` | `design`, `implementation`, `testing` |
| 7 | `review-agent` | Revisão de qualidade sob dimensões `R1`-`R6` e decisão de quality gates | `opus` | Todas as fases (nos gates) |
| 8 | `progress-monitor` | Gestão de WBS, rastreamento de progresso, custos, métricas de qualidade e detecção de anomalias | `sonnet` | A partir de `design` |
| 9 | `change-manager` | Recebimento, análise de impacto e registro de solicitações de mudança originadas pelo usuário | `sonnet` | A partir de `planning` (após aprovação da especificação) |
| 10 | `risk-manager` | Identificação, avaliação e monitoramento de riscos e gestão do registro de riscos | `sonnet` | A partir de `planning` |
| 11 | `license-checker` | Verificação de compatibilidade de licenças OSS e gestão de avisos de atribuição | `haiku` | `dependency-selection`, `implementation`, `delivery` |
| 12 | `kotodama-kun` | Auditoria somente leitura de consistência terminológica e nomenclatura (glossário do framework + glossário do projeto) | `haiku` | Todas as fases (ao gerar `Out`) |

### 1.2 Agentes de Manutenção do Framework (1 Agente — Fora do Ciclo de Projetos de Usuário)

| # | `name` | Papel | `model` | Momento de Execução |
| :---: | --- | --- | :---: | --- |
| 13 | `framework-translation-verifier` | Auditoria somente leitura de paridade estrutural, tabular, de links, de blocos de código e terminológica entre documentos canônicos e traduções ativas do repositório do framework | `sonnet` | Pré-lançamento do framework, quando houver traduções ativas |

---

## 2. Matriz de Ownership de `file_type` (34 Tipos Gerenciados)

Derivada da seção §11 das [Regras de Gestão Documental](full-auto-dev-document-rules.md). **Cada `file_type` possui exatamente um único `owner`.**

### `lead`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `pipeline-state` | `project-management/` | Singleton | Todas as fases |
| `executive-dashboard` | Raiz | Singleton | A partir de `setup` |
| `final-report` | Raiz | Singleton | `delivery` |
| `decision` | `project-records/decisions/` | Sequencial | Todas as fases |
| `handoff` | `project-management/handoff/` | Sequencial | Todas as fases |
| `user-manual` | `docs/` | Singleton | `delivery` |
| `runbook` | `docs/operations/` | Singleton | `delivery` |
| `incident-report` | `project-records/incidents/` | Sequencial | `operation` |
| `stakeholder-register` | `project-management/` | Singleton | `setup` |
| `legal-review` | `project-records/legal/` | Sequencial | `setup`, `design` (condicional) |
| `retrospective` | `project-records/improvement/` | Sequencial | Pós-fase / recorrente |

> O `lead` também gera e atualiza `CLAUDE.md` na raiz (fora do escopo do `Common Block`, mediante aprovação do usuário na fase `setup`).

### `srs-writer`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `user-order` | Raiz | Singleton | `planning` (validação e complementação) |
| `interview-record` | `project-management/` | Singleton | `planning` |
| `spec-foundation` | `docs/spec/` | Singleton | `planning` |

### `architect`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `spec-architecture` | `docs/spec/` | Singleton | `design` |
| `observability-design` | `docs/observability/` | Singleton | `design` |
| `hw-requirement-spec` | `docs/hardware/` | Singleton | `dependency-selection`, `design` (condicional) |
| `ai-requirement-spec` | `docs/ai/` | Singleton | `dependency-selection`, `design` (condicional) |
| `framework-requirement-spec` | `docs/framework/` | Singleton | `dependency-selection`, `design` (condicional) |
| `disaster-recovery-plan` | `docs/operations/` | Singleton | `design` (condicional) |
| `safety-analysis` | `project-records/safety/` | Sequencial | `design`, `operation` (condicional) |

> O `architect` também gera `docs/api/openapi.yaml` e `infra/migrations/` (formatos externos fora do escopo do `Common Block`).

### `security-reviewer`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `threat-model` | `docs/security/` | Singleton | `design` |
| `security-architecture` | `docs/security/` | Singleton | `design` |
| `security-scan-report` | `project-records/security/` | Sequencial | `implementation`, `operation` |

### `implementer`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| (Código-fonte) | `src/` | — | `implementation` |
| (Testes unitários) | `tests/` | — | `implementation` |

> O `implementer` gera código (`src/`, `tests/`), fora do escopo do `Common Block`. Ao atualizar a coluna de implementação em `traceability-matrix.md`, atua sob a exceção de `Detail Block` (`document-rules` §11) com registro obrigatório no `change_log`.

### `test-engineer`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `test-plan` | `project-management/` | Singleton | `design` |
| `defect` | `project-records/defects/` | Sequencial | `implementation`, `testing` |
| `traceability` | `project-records/traceability/` | Singleton | `implementation`, `testing` |
| `performance-report` | `project-records/performance/` | Sequencial | `testing` |

> O `test-engineer` também é `owner` dos arquivos JSON de série temporal `project-management/progress/test-progress.json` e `project-management/progress/defect-curve.json` (fora do escopo do `Common Block`).

### `review-agent`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `review` | `project-records/reviews/` | Sequencial | Todas as fases (nos gates) |

### `progress-monitor`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `progress` | `project-management/progress/` | Sequencial | A partir de `design` |
| `wbs` | `project-management/progress/` | Singleton | A partir de `design` |

> O `progress-monitor` também é `owner` do arquivo JSON de série temporal `project-management/progress/cost-log.json` (fora do escopo do `Common Block`).

### `change-manager`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `change-request` | `project-records/change-requests/` | Sequencial | A partir de `planning` (após aprovação da especificação) |

### `risk-manager`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `risk` | `project-records/risks/` | Sequencial | A partir de `planning` |

### `license-checker`

| `file_type` | Diretório | Singleton / Sequencial | Fases Principais |
| --- | --- | :---: | --- |
| `license-report` | `project-records/licenses/` | Singleton | `dependency-selection`, `implementation`, `delivery` |

### `kotodama-kun` (Somente Leitura — Sem `file_type` Próprio)

> O `kotodama-kun` opera em modo somente leitura (`Read`, `Grep`, `Glob`) e **não** grava arquivos diretamente nem toma emprestado `file_type: review`. Ele entrega um relatório estruturado de apontamentos ao `lead`, que solicita correções ao agente produtor e, em apontamentos `High`, encaminha ao `review-agent` para registro oficial no relatório de gate.

| Entrada | Origem | Finalidade |
| --- | --- | --- |
| (Artefatos sob verificação) | Cada agente | Alvo da verificação de terminologia e nomenclatura |
| `glossary.md` | `framework` | Confronto com o glossário do framework |
| `CLAUDE.md` | `lead` (`setup`) | Conferência de termos genéricos proibidos e idioma principal |
| `spec-foundation` (Ch1.8 Glossary) | `srs-writer` | Confronto com o glossário do projeto |
| `full-auto-dev-document-rules.md` §7 | `framework` | Definições oficiais de nomes de `file_type` e namespaces |

### `framework-translation-verifier` (Somente Leitura — Manutenção do Framework)

> O `framework-translation-verifier` opera em modo somente leitura (`Read`, `Glob`, `Grep`) e **não** escreve em `project-records/reviews/`. Entrega um relatório estruturado em Markdown ao `lead` (ou diretamente ao mantenedor quando invocado de forma avulsa no repositório do framework).

| Entrada | Origem | Finalidade |
| --- | --- | --- |
| Repositório completo do framework | `framework` | Varredura de fontes canônicas e suas traduções, quando existirem |
| `CLAUDE.md` | `framework` | Conferência do idioma principal e regras de tradução |

---

## 3. Fluxo de Dados entre Agentes

Apresenta as dependências entre os 12 agentes do ciclo de projetos por meio do fluxo de `file_type`.

**Fluxo de dados entre agentes:**

```mermaid
flowchart TD
    User["User"]
    Lead["lead"]
    SRS["srs-writer"]
    Arch["architect"]
    Sec["security-reviewer"]
    Impl["implementer"]
    Test["test-engineer"]
    Rev["review-agent"]
    PM["progress-monitor"]
    CM["change-manager"]
    RM["risk-manager"]
    Lic["license-checker"]
    Koto["kotodama-kun"]

    User -->|"user-order"| SRS
    SRS -->|"spec-foundation<br/>interview-record"| Koto
    Koto -->|"Relatorio de termos"| Lead
    SRS -->|"spec-foundation"| Arch
    SRS -->|"spec-foundation"| Rev
    Arch -->|"spec-architecture<br/>observability-design"| Koto
    Arch -->|"spec-architecture"| Impl
    Arch -->|"spec-architecture"| Rev
    Arch -->|"spec-architecture"| Sec
    Sec -->|"threat-model<br/>security-architecture"| Impl
    Sec -->|"security-scan-report"| Rev
    Impl -->|"src/ tests/"| Test
    Impl -->|"src/"| Rev
    Test -->|"defect"| Lead
    Test -->|"test-plan<br/>performance-report<br/>traceability"| Rev
    Test -->|"test-progress.json<br/>defect-curve.json"| PM
    Rev -->|"review"| Lead
    PM -->|"progress<br/>wbs<br/>cost-log.json"| Lead
    RM -->|"risk"| Lead
    CM -->|"change-request"| Lead
    Lic -->|"license-report"| Lead
    Lead -->|"decision"| Arch
    Lead -->|"executive-dashboard<br/>final-report"| User
    User -->|"Solicitacao de mudanca"| CM

    style User fill:#1a5276,stroke:#333,color:#fff
    style Lead fill:#FF8C00,stroke:#333,color:#000
    style SRS fill:#FFD700,stroke:#333,color:#000
    style Arch fill:#FFD700,stroke:#333,color:#000
    style Sec fill:#48c9b0,stroke:#333,color:#000
    style Impl fill:#90EE90,stroke:#333,color:#000
    style Test fill:#90EE90,stroke:#333,color:#000
    style Rev fill:#f9e79f,stroke:#333,color:#000
    style PM fill:#d5dbdb,stroke:#333,color:#000
    style CM fill:#d5dbdb,stroke:#333,color:#000
    style RM fill:#d5dbdb,stroke:#333,color:#000
    style Lic fill:#d5dbdb,stroke:#333,color:#000
    style Koto fill:#af7ac5,stroke:#333,color:#fff
```

**Legenda completa de cores do diagrama (8 categorias):**

| Cor (Hex) | Categoria / Papel | Agentes |
| --- | --- | --- |
| Azul-escuro (`#1a5276`) | Ator externo (humano) | `User` |
| Laranja (`#FF8C00`) | Orquestração transversal (todas as fases) | `lead` |
| Dourado (`#FFD700`) | Especificação e arquitetura (`planning` / `design`) | `srs-writer`, `architect` |
| Verde-água (`#48c9b0`) | Segurança (`design` / `implementation` / `operation`) | `security-reviewer` |
| Verde (`#90EE90`) | Construção e testes (`implementation` / `testing`) | `implementer`, `test-engineer` |
| Amarelo-claro (`#f9e79f`) | Quality gate (`R1`-`R6`) | `review-agent` |
| Cinza (`#d5dbdb`) | Processos de governança e gestão | `progress-monitor`, `change-manager`, `risk-manager`, `license-checker` |
| Roxo (`#af7ac5`) | Auditoria terminológica (somente leitura) | `kotodama-kun` |

---

## 4. Mapa de Ativação por Fase

Indica quais agentes são acionados em cada fase, em correspondência estrita com a matriz de ownership (§2).

| Fase | Agentes Acionados | Quality Gate |
| --- | --- | --- |
| `setup` | `lead` | Aprovação do `CLAUDE.md` e avaliação dos 12 processos condicionais |
| `planning` | `lead`, `srs-writer`, `risk-manager`, `kotodama-kun`, `review-agent` *(+ `change-manager` após aprovação da especificação)* | `R1 PASS` → aprovação da especificação pelo usuário |
| `dependency-selection` | `lead`, `architect`, `license-checker`, `kotodama-kun` *(+ `change-manager` em caso de re-seleção via CR)* | Aprovação da seleção de dependências pelo usuário |
| `design` | `lead`, `architect`, `security-reviewer`, `test-engineer` (`test-plan`), `progress-monitor`, `risk-manager`, `change-manager` (sob demanda), `kotodama-kun`, `review-agent` | `R2`/`R4`/`R5 PASS` |
| `implementation` | `lead`, `implementer`, `test-engineer` (unitários/`traceability`), `security-reviewer` (SAST/SCA), `license-checker`, `progress-monitor`, `risk-manager`, `change-manager` (sob demanda), `kotodama-kun`, `review-agent` | `R2`/`R3`/`R4`/`R5 PASS`, SAST/SCA limpos |
| `testing` | `lead`, `test-engineer`, `progress-monitor`, `risk-manager`, `change-manager` (sob demanda), `kotodama-kun`, `review-agent` | `R6 PASS`, todos os testes e metas de NFR `PASS` |
| `delivery` | `lead`, `license-checker`, `progress-monitor`, `kotodama-kun`, `review-agent` | `R1`-`R6` todos `PASS`, aprovação de `terraform apply`, aceitação do usuário |
| `operation` | `lead`, `security-reviewer` (patches), `progress-monitor`, `risk-manager`, `change-manager` (sob demanda) | Atingimento de SLA e controle de patches |

---

## 5. Procedimento para Adição de Novo Agente

1. Adicionar o agente na seção §1.1 (ciclo de projeto) ou §1.2 (manutenção do framework) deste catálogo
2. Adicionar os `file_type` sob sua responsabilidade na seção §2 (verificando ausência de sobreposição com `owner`s existentes)
3. Atualizar o diagrama de fluxo de dados e a legenda na seção §3
4. Atualizar o mapa de ativação na seção §4
5. Criar `.claude/agents/{name}.md` seguindo a [Convenção de Estrutura de Prompts](prompt-structure.md)
6. Atualizar as [Regras de Gestão Documental](full-auto-dev-document-rules.md) nas seções §7, §7.1, §8, §9 e §11
7. Sincronizar a lista de agentes em `CLAUDE.md` e no Apêndice C das [Regras de Processo](full-auto-dev-process-rules.md)
