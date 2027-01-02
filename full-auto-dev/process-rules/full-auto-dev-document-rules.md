# Regras de Gestão Documental do `full-auto-dev` v0.0.0

**Versão:** 0.0.0 | **Data:** 2026-03-15

> **Status:** Pré-release (anterior à PoC). Será promovido para `v1.0.0` após a conclusão da PoC.

---

## 1. Visão Geral

Este documento define as regras de nomenclatura, estrutura, versionamento e *ownership* de todos os arquivos no framework `full-auto-dev`.

Todos os agentes DEVEM (*MUST*) seguir estas regras ao criar ou atualizar arquivos gerenciados.

Independentemente do formato de especificação utilizado pelo processo (`ANMS` / `ANPS` / `ANGS`), o formato de gestão documental definido neste documento (`Common Block`, `Form Block`, entre outros) aplica-se a todos os documentos gerenciados.

**Documento relacionado:** [Regras de Processo](full-auto-dev-process-rules.md) — Regras de processo como definição de fases, definição de agentes e gestão da qualidade.

### 1.1 Versionamento Deste Documento

A versão deste próprio documento é gerenciada no formato **MAJOR.MINOR.PATCH**.

| Nível | Alvo da alteração | Escopo de impacto | Reutilização de arquivos existentes |
| --- | --- | --- | :---: |
| **MAJOR** | Alteração estrutural no `Common Block` / `Footer` | Todos os arquivos gerenciados | Todos os arquivos exigem migração |
| **MINOR** | Alteração ou adição em `Form Block` | Apenas os arquivos do tipo correspondente | Apenas o tipo correspondente exige verificação |
| **PATCH** | Alteração em `Detail Block Guidance` / ajustes redacionais | Sem impacto | Utilizáveis como estão |

O campo `doc:schema_version` dos arquivos gerenciados registra apenas **MAJOR.MINOR** deste documento (omitindo `PATCH`).

**Status de release:**

| Versão | Condição | Significado |
| --- | --- | --- |
| `0.x.x` | Anterior à PoC | Fase de design; alterações livres permitidas, inclusive no `Common Block` |
| `1.0.0` | PoC concluída e validada | Versão oficial; alterações `MAJOR` exigem guia de migração |

### 1.2 Regras de Revisão das Convenções do Framework

Regras de revisão aplicáveis a todos os arquivos sob `process-rules/` (incluindo este documento).

**Arquivos abrangidos:**

| Arquivo | Conteúdo |
| --- | --- |
| `full-auto-dev-process-rules.md` | Regras de processo |
| `full-auto-dev-document-rules.md` | Regras de gestão documental (este documento) |
| `review-standards.md` | Convenção de critérios de revisão |
| `prompt-structure.md` | Convenção de estrutura de prompts |
| `agent-list.md` | Lista de agentes |
| `glossary.md` | Glossário |
| `porting-guide.md` | Conversão do framework para outras plataformas |
| `defect-taxonomy.md` | Taxonomia de termos relacionados a defeitos (cadeia causal, `fault origin` e termos de segurança funcional) |
| `spec-template.md` | Template de especificação |

**Categorias de revisão:**

| Categoria | Conteúdo da alteração | Aprovação | Análise de impacto |
| --- | --- | :---: | --- |
| **Breaking** | Alteração estrutural (adição/remoção/renomeação de seções, campos ou namespaces) | Aprovação do usuário obrigatória | Listar todos os arquivos impactados |
| **Non-breaking** | Correção ou esclarecimento de conteúdo (mantendo a estrutura existente) | Apenas relato ao usuário | Desnecessária |
| **Additive** | Nova adição (novo `file_type`, novo agente, novo termo) | Apenas relato ao usuário | Sem impacto sobre o existente |

**Procedimento de revisão:**

1. Identificar o conteúdo da alteração
2. Classificar a categoria (`Breaking` / `Non-breaking` / `Additive`)
3. No caso de `Breaking`:
   - Listar os arquivos impactados (convenções, prompts de agentes e artefatos do projeto)
   - Relatar o conteúdo da alteração e seus impactos ao usuário e solicitar aprovação
   - Após a aprovação, alterar a convenção
   - Atualizar os arquivos impactados
4. No caso de `Non-breaking` ou `Additive`:
   - Alterar a convenção
   - Relatar o conteúdo da alteração ao usuário

**Gestão de histórico:** o histórico de revisões das convenções do framework é gerenciado pelo Git. Como os arquivos de convenção estão fora do escopo do `Common Block`, `Footer` e `change_log` são desnecessários.

---

## 2. Estrutura de Diretórios

**Repositório do framework:** as regras canônicas ficam em `process-rules/`, os artigos em `essays/`, as pesquisas em `essays/research/`, os agentes em `.claude/agents/` e os comandos em `.claude/commands/`. O [README](../README.md) é o ponto de entrada.

**Projeto de destino:**

```text
{project-root}/
  CLAUDE.md                       # Configuração do projeto (referencia process-rules)
  user-order.md                   # Especificação de entrada do usuário (formato de 3 perguntas)
  src/                            # Código-fonte
  tests/                          # Código de testes
  infra/                          # IaC (Infrastructure as Code)
  project-management/             # Orquestração + artefatos de PM
    pipeline-state.md
    handoff/
    progress/
    old/
  docs/                           # Artefatos de design (entregáveis finais)
    spec/                         # Especificações
    api/                          # Definições OpenAPI
    security/                     # Modelo de ameaças, arquitetura de segurança
    observability/                # Design de observabilidade
    hardware/                     # Especificação de requisitos de HW (condicional)
    ai/                           # Especificação de requisitos de IA/LLM (condicional)
    framework/                    # Especificação de requisitos de framework (condicional)
    operations/                   # Runbooks e plano de DR (condicional)
    old/
  project-records/                # Registros de processo (trilha de auditoria)
    reviews/
    decisions/
    risks/
    defects/
    change-requests/
    traceability/
    security/                     # Resultados de varreduras de segurança (SAST/SCA/DAST/contêiner/manual)
    licenses/                     # Relatórios de licenças
    performance/                  # Relatórios de testes de desempenho
    improvement/                  # Retrospectivas e registros de melhoria
    incidents/                    # Registros de incident em produção (condicional)
    legal/                        # Resultados de pesquisa regulatória/legal (condicional)
    safety/                       # Registros de segurança funcional (condicional)
    snapshots/                    # Snapshots do projeto (zip etc.)
    old/
```

**Princípio de separação:**

| Diretório | Conteúdo armazenado | Principais usuários |
| --- | --- | --- |
| `project-management/` | Estado de orquestração, handoffs, progresso, WBS, custos | Agente `lead`, agente de PM |
| `docs/` | Especificações, documentos de API, design de segurança — "o que foi construído" | Todos os agentes, usuário, consumidores downstream |
| `project-records/` | Revisões, decisões, riscos, `defect`, CR — "como foi construído" | Auditores, revisores, stakeholders orientados a processo |

---

## 3. Regras de Nomenclatura de Arquivos

### 3.1 Diretrizes Gerais

- Estilo: apenas **`kebab-case`** (exceção: quando seguir padrões externos ou convenções da linguagem)
- Timestamp: **UTC**
- Sufixo de idioma: arquivos canônicos no idioma principal não possuem sufixo. Apenas traduções adicionais recebem `-{lang}.md` (consulte §12).

### 3.2 Documentos de Processo (`project-management/`)

Arquivos utilizados para gestão de pipeline, handoff entre agentes e acompanhamento de progresso.

**Formato:**

```text
{file_type}-{NNN}-{YYYYMMDD}-{HHMMSS}.md
```

| Arquivo | Exemplo de nomenclatura | Observações |
| --- | --- | --- |
| Estado do pipeline | `pipeline-state.md` | Singleton; sem número sequencial nem timestamp |
| Handoff | `handoff-001-20260314-102530.md` | Formato padrão |
| Relatório de progresso | `progress-001-20260314-150000.md` | Formato padrão |
| Log de custos | `cost-log.json` | JSON de série temporal; fora do `Common Block`. `owner`: `progress-monitor`, `consumed_by`: `lead` |
| Evolução de testes | `test-progress.json` | JSON de série temporal; fora do `Common Block`. `owner`: `test-engineer`, `consumed_by`: `progress-monitor` |
| `defect curve` | `defect-curve.json` | JSON de série temporal; fora do `Common Block`. `owner`: `test-engineer`, `consumed_by`: `progress-monitor` |
| WBS | `wbs.md` | Singleton |
| Plano de testes | `test-plan.md` | Singleton |
| Registro de entrevista | `interview-record.md` | Singleton; criado na fase `planning` |
| Registro de stakeholders | `stakeholder-register.md` | Singleton; processo recomendado |

### 3.3 Registros de Processo (`project-records/`)

Registros de revisões, decisões, riscos, `defect`, solicitações de mudança e rastreabilidade.

**Formato:**

```text
{file_type}-{NNN}-{YYYYMMDD}-{HHMMSS}.md
```

| Arquivo | Exemplo de nomenclatura | Observações |
| --- | --- | --- |
| Resultado de revisão | `review-003-20260314-153000.md` | Formato padrão |
| Registro de decisão | `decision-002-20260315-090000.md` | Formato padrão |
| Entrada de risco | `risk-001-20260314-120000.md` | Risco individual |
| Registro de riscos | `risk-register.md` | Singleton; registro consolidado |
| Ticket de `defect` | `defect-012-20260316-140000.md` | Formato padrão |
| Solicitação de mudança | `change-request-001-20260317-110000.md` | Formato padrão |
| Rastreabilidade | `traceability-matrix.md` | Singleton |
| Varredura de segurança | `security-scan-report-001-20260318-100000.md` | Formato padrão; tipo distinguido por `scan_type` |
| Relatório de licenças | `license-report.md` | Singleton |
| Relatório de teste de desempenho | `performance-report-001-20260320-140000.md` | Formato padrão |
| Registro de `incident` | `incident-report-001-20260320-100000.md` | Formato padrão; fase `operation` |

### 3.4 Especificações (`docs/spec/`)

Especificações de requisitos e design do projeto. Dependem do formato de especificação (`ANMS`/`ANPS`/`ANGS`).

**Formato:**

```text
{project-name}-spec.md            # ANMS (arquivo único)
{project-name}-spec-ch{N}.md      # ANPS (quando dividido por capítulos)
```

| Arquivo | Exemplo de nomenclatura | Observações |
| --- | --- | --- |
| Especificação ANMS | `my-app-spec.md` | Arquivo único |
| ANPS Ch1-2 | `my-app-spec-ch1-2.md` | Divisão por capítulos |
| ANPS Ch3 | `my-app-spec-ch3.md` | Divisão por capítulos |

### 3.5 Documentos Alocados na Raiz

Documentos de alta visibilidade posicionados na raiz do projeto.

| Arquivo | Exemplo de nomenclatura | Observações |
| --- | --- | --- |
| Especificação de entrada do usuário | `user-order.md` | Singleton; formato de 3 perguntas |
| Dashboard executivo | `executive-dashboard.md` | Singleton; resumo geral do estado do projeto |
| Relatório final | `final-report.md` | Singleton; criado na fase `delivery` |

### 3.6 Documentos Gerais (`docs/`)

Artefatos de design que não são a especificação principal, como definições de API e design de segurança.

**Formato:**

```text
{nome-que-expressa-o-conteudo}.{extensao}
```

| Arquivo | Exemplo de nomenclatura | Observações |
| --- | --- | --- |
| Definição OpenAPI | `openapi.yaml` | Segue padrão externo (OpenAPI 3.0) |
| Modelo de ameaças | `threat-model.md` | Com `Common Block` |
| Arquitetura de segurança | `security-architecture.md` | Com `Common Block` |
| Design de observabilidade | `observability-design.md` | Com `Common Block` |
| Diagrama de infraestrutura | Seção de `spec-architecture` (Ch3) | Usa o `Common Block` do documento que o contém |
| Manual do usuário | `user-manual.md` | Com `Common Block` |
| Runbook operacional | `runbook.md` | Com `Common Block` |
| Plano de recuperação de desastres | `disaster-recovery-plan.md` | Com `Common Block` |

### 3.7 Código-Fonte (`src/`)

**Formato:** seguir as convenções da linguagem e do framework adotados.

| Linguagem | Convenção | Exemplo |
| --- | --- | --- |
| TypeScript | Nomes de arquivo em `camelCase`, componentes em `PascalCase` | `userService.ts`, `UserCard.tsx` |
| Python | `snake_case` | `user_service.py` |
| Go | `snake_case` | `user_service.go` |
| Rust | `snake_case` | `user_service.rs` |

- **Fora do escopo** do `Common Block`
- A rastreabilidade é gerenciada em `project-records/traceability/traceability-matrix.md`

### 3.8 Código de Testes (`tests/`)

**Formato:** seguir as convenções do framework de testes.

| Tipo | Convenção | Exemplo |
| --- | --- | --- |
| Teste unitário | Nome do arquivo alvo + `.test` / `.spec` | `userService.test.ts` |
| Teste de integração | Alvo + `.integration.test` | `api.integration.test.ts` |
| Teste E2E | Nome do fluxo + `.e2e.test` | `login-flow.e2e.test.ts` |
| Teste de desempenho | Alvo + `.perf` | `api-latency.perf.js` (k6) |

- **Fora do escopo** do `Common Block`

### 3.9 Configuração e Infraestrutura (Raiz / `infra/`)

**Formato:** utilizar o nome padrão de cada ferramenta; não renomear.

| Arquivo | Localização | Observações |
| --- | --- | --- |
| `package.json` | Raiz | Padrão npm/yarn |
| `tsconfig.json` | Raiz | Padrão TypeScript |
| `.eslintrc.json` | Raiz | Padrão ESLint |
| `Dockerfile` | Raiz ou `infra/` | Padrão Docker |
| `docker-compose.yml` | Raiz ou `infra/` | Padrão Docker Compose |
| `*.tf` | `infra/` | Padrão Terraform |
| `.github/workflows/*.yml` | `.github/` | Padrão GitHub Actions |

- **Fora do escopo** do `Common Block`

### 3.10 Regras do Diretório `old/`

Comum a todos os diretórios `old/`:

- Localização: `{mesmo-diretorio}/old/`
- Adicionar data e hora ao nome do arquivo: `{nome-original-do-arquivo}-{YYYYMMDD}-{HHMMSS}.md`
- Manter o nome do arquivo original sem a parte de timestamp (para facilitar a identificação)

---

## 4. Estrutura de Blocos

Todos os arquivos `.md` gerenciados seguem a estrutura de 4 partes abaixo.

**Diagrama de blocos:**

```mermaid
graph TD
    A["Common Block<br/>Comum a todos os file_type<br/>Namespace doc:"]
    B["Form Block<br/>Específico por file_type<br/>Namespace dedicado"]
    C["Detail Block<br/>Zona de descrição detalhada<br/>Sem namespace"]
    D["Footer<br/>Histórico de atualizações<br/>Namespace doc:"]

    A -->|"Próximo"| B
    B -->|"Próximo"| C
    C -->|"Próximo"| D
```

O papel de cada bloco é claro: o `Common Block` identifica o arquivo; o `Form Block` define o formato padronizado específico do tipo de arquivo (estrutura que a IA deve seguir); o `Detail Block` descreve explicações detalhadas, justificativas e evidências; e o `Footer` rastreia o histórico de alterações. Um único arquivo pode conter múltiplos `Form Block`s (por exemplo, uma sequência de casos de teste).

### 4.1 Critérios de Posicionamento de Informações

A decisão sobre em qual bloco posicionar uma nova informação segue os critérios abaixo.

**Tabela de critérios de posicionamento:**

| Block | Teste de decisão | Natureza | Uso / Usuários |
| --- | --- | --- | --- |
| **Common Block** | "É o mesmo campo para todos os tipos de arquivo?" → Sim | Prova de identidade do arquivo (*identity*) | O próprio framework (descoberta e roteamento de arquivos) |
| **Form Block** | "Algum agente faz *parse* desse valor para decidir ou agir?" → Sim | Estado e métricas estruturados específicos do tipo de arquivo | Outros agentes (decisões, gates, dashboards) |
| **Detail Block** | "Trata-se de explicação detalhada, justificativa ou evidência?" → Sim | Corpo do conhecimento de domínio | Humanos + agentes (para compreensão; não para roteamento) |
| **Footer** | "Quando, quem e o que alterou?" → Sim | Histórico de alterações (*append-only*) | Auditoria (rastreabilidade, depuração) |

**Fluxograma de decisão:**

```mermaid
flowchart TD
    Start["Em qual Block posicionar<br/>uma nova informação?"] -->|"Iniciar decisão"| Q1{"Mesmo campo em todos<br/>os file_type?"}
    Q1 -->|"Sim"| Common["Common Block"]
    Q1 -->|"Não"| Q2{"Um agente faz parse para<br/>decidir ou agir?"}
    Q2 -->|"Sim"| Q3{"O valor é quantitativo<br/>ou enum?"}
    Q3 -->|"Sim"| Type["Form Block"]
    Q3 -->|"Não - qualitativo"| Split["Separar:<br/>enum no Form Block<br/>detalhes no Detail Block"]
    Q2 -->|"Não"| Q4{"Histórico de alterações?"}
    Q4 -->|"Sim"| Footer["Footer"]
    Q4 -->|"Não"| Detail["Detail Block"]
```

Este fluxograma demonstra o procedimento para decidir em qual bloco posicionar uma informação. O ponto mais propenso a dúvidas é a ramificação `Q2 → Q3`: o padrão em que "um agente utiliza a informação, mas ela é qualitativa", caso em que se separa o `enum` para o `Form Block` e os detalhes para o `Detail Block`.

**3 princípios em caso de dúvida:**

1. **Números e `enum`s vão no `Form Block`.** Se houver possibilidade de uso em dashboards ou gates, não os derive do `Detail Block`; mantenha-os normalizados no `Form Block`.
2. **Explicações qualitativas vão no `Detail Block`.** Porém, se algo "parece qualitativo, mas pode ser classificado por `enum`", separe o `enum` para o `Form Block` e os detalhes para o `Detail Block`.
3. **Na dúvida, incline-se ao `Form Block`.** Extrair informações de um `Detail Block` em formato livre é frágil. Tudo o que puder ser estruturado deve ser estruturado.

### 4.2 Exemplos Práticos de Decisão de Posicionamento

#### Exemplo 1: `threat-model.md` (Modelo de Ameaças)

O agente `security-reviewer` cria o modelo de ameaças; outros agentes o consultam para implementar.

| Informação | Candidatos | Decisão | Motivo |
| --- | --- | --- | --- |
| Finalidade do arquivo | Common? Form? | **Common** (`doc:purpose`) | Campo comum a todos os tipos de arquivo |
| Metodologia de análise de ameaças adotada (STRIDE, DREAD etc.) | Form? Detail? | **Form Block** (`threat-model:methodology`) | Agentes fazem *parse* para identificar a metodologia; também exibível no dashboard |
| Número total de ameaças identificadas | Form? Detail? | **Form Block** (`threat-model:threat_count`) | Métrica numérica agregada pelo `progress-monitor` |
| Número de ameaças Critical não mitigadas | Form? Detail? | **Form Block** (`threat-model:unmitigated_critical_count`) | Utilizado pelo `review-agent` em decisão de gate (falha se diferente de 0) |
| Detalhes por ameaça (vetor de ataque, impacto, mitigação) | Form? Detail? | **Detail Block** | Análise detalhada; não sofre *parse* para decisão |

**Ponto de decisão:** embora o "número total de ameaças" possa ser obtido contando as linhas da tabela no `Detail Block`, mantê-lo como valor numérico normalizado no `Form Block` garante leitura confiável por máquina.

#### Exemplo 2: `wbs.md` (WBS)

O agente `progress-monitor` gerencia a WBS; o `lead` a consulta para decisões de avanço de fase.

| Informação | Candidatos | Decisão | Motivo |
| --- | --- | --- | --- |
| Número total de tarefas | Form? Detail? | **Form Block** (`wbs:task_total`) | Entrada para cálculo da taxa de conclusão |
| Número de tarefas concluídas | Form? Detail? | **Form Block** (`wbs:task_completed`) | Exibido no dashboard |
| Detalhes de cada tarefa (responsável, duração, dependências) | Form? Detail? | **Detail Block** | Detalhes de tarefas são conhecimento de domínio |

**Ponto de decisão:** o caminho crítico fica no `Detail Block` e pode ser calculado pela tabela de tarefas.

#### Exemplo 3: `executive-dashboard.md` (Dashboard Executivo)

Resumo geral do projeto atualizado pelo `progress-monitor`, permitindo ao usuário compreender a situação num relance.

| Informação | Candidatos | Decisão | Motivo |
| --- | --- | --- | --- |
| Fase atual | Form? Detail? | **Form Block** (`executive-dashboard:phase`) | Sincronizado com `pipeline-state` |
| Taxa geral de conclusão do projeto | Form? Detail? | **Form Block** (`executive-dashboard:completion_pct`) | Métrica numérica |
| Status geral de saúde (`green`/`yellow`/`red`) | Form? Detail? | **Form Block** (`executive-dashboard:health`) | Utilizado pelo `lead` para decidir necessidade de reporte |
| Descrição do bloqueio atual | Form? Detail? | **Form Block** (`executive-dashboard:blocker`) | Escalonamento se o texto do bloqueio atual estiver preenchido |
| Resumo detalhado de cada fase | Form? Detail? | **Detail Block** | Texto resumido voltado à leitura humana |

**Ponto de decisão:** o `Form Block` do dashboard fica grande, e isso está correto, pois a razão de existir desse arquivo é justamente "agregar status estruturados".

#### Exemplo 4: `final-report.md` (Relatório Final)

Criado pelo `lead` na fase `delivery` como subsídio para o usuário decidir o encerramento do projeto.

| Informação | Candidatos | Decisão | Motivo |
| --- | --- | --- | --- |
| Taxa final de aprovação e cobertura de testes | Form? Detail? | **Detail Block** | Resumo de qualidade para aceite |
| Número de `defect`s não resolvidos | Form? Detail? | **Form Block** (`final-report:open_defect_count`) | Encerramento bloqueado se diferente de 0 |
| Avaliação de atingimento dos objetivos | Form? Detail? | **Separar**: `enum` (`final-report:goal_achievement`: `achieved`/`partially-achieved`/`not-achieved`) → **Form Block**; detalhes → **Detail Block** | Qualitativo, mas classificável por `enum` |
| Lista de pendências e débito técnico | Form? Detail? | **Detail Block** | Lista detalhada |
| Lições aprendidas (*Lessons Learned*) | Form? Detail? | **Detail Block** | Totalmente em escrita livre |

**Ponto de decisão:** a "avaliação de atingimento dos objetivos" parece qualitativa, mas deve ser separada com o `enum` no `Form Block` e a explicação detalhada no `Detail Block`.

#### Exemplo 5: `user-order.md` / `{project}-spec.md` (Especificação)

O agente `srs-writer` cria os Ch1-2 e o `architect` detalha os Ch3-6.

| Informação | Candidatos | Decisão | Motivo |
| --- | --- | --- | --- |
| Formato de especificação (`ANMS`/`ANPS`/`ANGS`) | Form? Detail? | **Form Block** (`spec-foundation:spec_format`) | Agentes decidem o método de leitura |
| Capítulos concluídos (dentro de Ch1-2) | Form? Detail? | **Form Block** (`spec-foundation:completed_chapters`) | O `architect` verifica se pode assumir o handoff; conceito distinto de `doc:document_status` (documento inteiro vs. capítulo) |
| Capítulos concluídos | Form? Detail? | **Form Block** (`spec-architecture:completed_chapters`) | O `architect` identifica o ponto de início do trabalho |
| Contagem de requisitos funcionais / não funcionais | Form? Detail? | **Form Block** (`spec-foundation:fr_count`, `spec-foundation:nfr_count`) | Denominador para cálculo de cobertura de rastreabilidade |
| Corpo completo dos Ch1-6 | Form? Detail? | **Detail Block** | Corpo da especificação seguindo formato ANMS/ANPS |

**Ponto de decisão:** `Common Block` + `Form Block` constituem os "metadados do arquivo de especificação"; a estrutura de capítulos ANMS constitui o "conteúdo da especificação". Metadados e conteúdo pertencem a camadas distintas e não configuram gestão duplicada.

#### Exemplo 6: `performance-report-NNN-*.md` (Relatório de Teste de Desempenho)

Criado pelo `test-engineer` após a execução do k6, comparando resultados com as metas de NFR.

| Informação | Candidatos | Decisão | Motivo |
| --- | --- | --- | --- |
| Número de cenários de teste | Form? Detail? | **Form Block** (`performance-report:scenario_count`) | Agregado no dashboard |
| Taxa de atingimento de NFR (`pass/total`) | Form? Detail? | **Form Block** (`performance-report:nfr_pass_rate`) | Formato `N/M`. A transição para `delivery` exige `M/M` |
| Latência P99 | Form? Detail? | **Form Block** (`performance-report:p99_latency_ms`) | Decisão de alerta por violação de SLA |
| Resultados detalhados por endpoint | Form? Detail? | **Detail Block** | Tabela de latência, throughput e taxa de erro |
| Parâmetros de configuração do script k6 | Form? Detail? | **Detail Block** | Registro das condições de teste (para reprodutibilidade) |

---

## 5. Especificação do `Common Block`

A ordem dos campos é fixa. Agentes NÃO DEVEM (*MUST NOT*) alterar a ordem dos campos nem omitir campos obrigatórios.

**Ordem dos campos (otimizada para o fluxo de leitura da IA):**

```text
── Identificação (o que é e como ler) ──
schema_version → file_type → form_block_cardinality → language
── Estado (pode ser manipulado?) ──
→ document_status
── Workflow (é minha tarefa?) ──
→ owner → commissioned_by → consumed_by
── Contexto (sobre o que trata?) ──
→ project → purpose → summary
── Referências (quais são os vínculos?) ──
→ related_docs
── Proveniência (quando e quem?) ──
→ created_by → created_at
```

**Definição dos campos:**

| Campo | Tipo | Obrigatório | Grupo | Descrição |
| --- | --- | --- | --- | --- |
| `schema_version` | `string` | Sim | Identificação | Versão do schema (atualmente `"0.0"`) |
| `file_type` | `enum` | Sim | Identificação | Um dos tipos de arquivo registrados (consulte o Capítulo 7) |
| `form_block_cardinality` | `enum`: `single` / `multiple` | Sim | Identificação | Indica se o `Form Block` deste arquivo é único ou múltiplo |
| `language` | `string` (ISO 639-1) | Sim | Identificação | Idioma de redação deste arquivo (ex.: `ja`, `en`, `vi`) |
| `document_status` | `enum`: `draft` / `review` / `approved` / `archived` | Sim | Estado | Status do ciclo de vida do documento |
| `owner` | `string` | Sim | Workflow | Agente com permissão de escrita |
| `commissioned_by` | `string` | Sim | Workflow | Gatilho de criação deste documento (valores: `user`, `lead`, `phase-{name}` ou `{agent-name}`) |
| `consumed_by` | `string` | Sim | Workflow | Próximo agente que consumirá este documento |
| `project` | `string` | Sim | Contexto | Nome do projeto |
| `purpose` | `string` | Sim | Contexto | Motivo da existência deste arquivo e ação esperada |
| `summary` | `string` | Sim | Contexto | Descrição concisa do conteúdo do arquivo |
| `related_docs` | `list` | Não | Referências | Referências para arquivos de entrada, saída ou próximos na sequência |
| `created_by` | `string` | Sim | Proveniência | Agente que criou o arquivo |
| `created_at` | `datetime` | Sim | Proveniência | Timestamp de criação em ISO 8601 (UTC) |

**Template do `Common Block`:**

```markdown
<!-- ============================================================
     COMMON BLOCK | DO NOT MODIFY STRUCTURE OR FIELD NAMES
     ============================================================ -->

## Identification

<!-- FIELD: schema_version | type: string | required: true -->

<doc:schema_version>0.0</doc:schema_version>

<!-- FIELD: file_type | type: enum | required: true -->

<doc:file_type>{file_type}</doc:file_type>

<!-- FIELD: form_block_cardinality | type: enum | values: single,multiple | required: true -->

<doc:form_block_cardinality>{single_or_multiple}</doc:form_block_cardinality>

<!-- FIELD: language | type: string (ISO 639-1) | required: true -->

<doc:language>{language_code}</doc:language>

## Document State

<!-- FIELD: document_status | type: enum | values: draft,review,approved,archived | required: true -->

<doc:document_status>draft</doc:document_status>

## Workflow

<!-- FIELD: owner | type: string | required: true -->

<doc:owner>{agent-name}</doc:owner>

<!-- FIELD: commissioned_by | type: string | required: true -->
<!-- Trigger for this document's creation: user, lead, phase-{name}, or {agent-name} -->

<doc:commissioned_by>{trigger}</doc:commissioned_by>

<!-- FIELD: consumed_by | type: string | required: true -->
<!-- Which agent will use this document next -->

<doc:consumed_by>{agent-name}</doc:consumed_by>

## Context

<!-- FIELD: project | type: string | required: true -->

<doc:project>{project-name}</doc:project>

<!-- FIELD: purpose | type: string | required: true -->
<!-- Tell the agent WHY this file exists and what action is expected -->

<doc:purpose>
{purpose}
</doc:purpose>

<!-- FIELD: summary | type: string | required: true -->

<doc:summary>
{summary}
</doc:summary>

## References

<!-- FIELD: related_docs | type: list | required: false -->

<doc:related_docs>
<doc:ref>{path-to-related-file}</doc:ref>
</doc:related_docs>

## Provenance

<!-- FIELD: created_by | type: string | required: true -->

<doc:created_by>{agent-name}</doc:created_by>

<!-- FIELD: created_at | type: datetime | required: true -->

<doc:created_at>{ISO-8601-timestamp}</doc:created_at>
```

**Subtags de `related_docs`:**

| Subtag | Significado |
| --- | --- |
| `<doc:ref>` | Referência geral (padrão) |
| `<doc:input>` | Arquivo consumido por este documento |
| `<doc:output>` | Arquivo gerado por este documento |
| `<doc:next>` | Próximo arquivo na sequência (por exemplo, o próximo `handoff`) |

---

## 6. Especificação do `Footer`

O `Footer` é comum a todos os tipos de arquivo. Os agentes DEVEM (*MUST*) acrescentar uma nova tag `<entry>` em `change_log` a cada escrita.

**Template do `Footer`:**

```markdown
<!-- ============================================================
     FOOTER | append change_log entry on every write
     ============================================================ -->

## Last Updated

<!-- FIELD: updated_by | type: string | required: true -->

<doc:updated_by>{agent-name}</doc:updated_by>

<!-- FIELD: updated_at | type: datetime | required: true -->

<doc:updated_at>{ISO-8601-timestamp}</doc:updated_at>

## Change Log

<!-- FIELD: change_log | type: list | append-only | DO NOT MODIFY OR DELETE EXISTING ENTRIES -->

<doc:change_log>
<entry at="{ISO-8601-timestamp}" by="{agent-name}" action="created" />
</doc:change_log>
```

**Regras do `change_log`:**

- Somente acréscimo (*append-only*): modificar ou excluir entradas existentes é estritamente proibido (*NEVER*)
- Cada operação de escrita DEVE (*MUST*) adicionar uma nova tag `<entry>`
- Descrever o conteúdo da alteração no atributo `action` (ex.: `"created"`, `"updated phase to 2"`, `"archived previous version to old/"`)

---

## 7. Tipos de Arquivo (Gerenciados com `Common Block`)

**Regra de nomenclatura de namespaces:** o namespace utiliza exatamente o nome do `file_type`. Abreviações são proibidas (ex.: ~~`cr:`~~ → `change-request:`). Por padrão, até 2 palavras, no máximo 3 palavras. `doc:` é reservado exclusivamente para `Common Block` + `Footer`. Quando uma categoria possui subtipos, a categoria vem primeiro (ex.: `spec-foundation:`, `spec-architecture:`).

| `file_type` | Namespace | Finalidade | Diretório | Singleton? |
| --- | --- | --- | --- | :---: |
| `pipeline-state` | `pipeline-state:` | Estado de orquestração do pipeline | `project-management/` | Sim |
| `handoff` | `handoff:` | Transferência de tarefas entre agentes | `project-management/handoff/` | Não |
| `progress` | `progress:` | Progresso e métricas do projeto | `project-management/progress/` | Não |
| `interview-record` | `interview-record:` | Registro de entrevista | `project-management/` | Sim |
| `wbs` | `wbs:` | WBS e gráfico de Gantt | `project-management/progress/` | Sim |
| `test-plan` | `test-plan:` | Plano de testes | `project-management/` | Sim |
| `review` | `review:` | Resultado de revisão de código/design | `project-records/reviews/` | Não |
| `decision` | `decision:` | Registro de decisão arquitetural | `project-records/decisions/` | Não |
| `risk` | `risk:` | Entradas de risco e registro consolidado | `project-records/risks/` | Não |
| `defect` | `defect:` | Rastreamento de `defect` | `project-records/defects/` | Não |
| `change-request` | `change-request:` | Gestão de solicitações de mudança | `project-records/change-requests/` | Não |
| `traceability` | `traceability:` | Rastreabilidade entre requisitos e testes | `project-records/traceability/` | Sim |
| `license-report` | `license-report:` | Relatório de compatibilidade de licenças | `project-records/licenses/` | Sim |
| `performance-report` | `performance-report:` | Relatório de resultados de testes de desempenho | `project-records/performance/` | Não |
| `spec-foundation` | `spec-foundation:` | Especificação Ch1-2 (Foundation e Requirements) | `docs/spec/` | Sim |
| `spec-architecture` | `spec-architecture:` | Especificação Ch3-6 (Architecture, Specification, Test Strategy e Design Principles) | `docs/spec/` | Sim |
| `threat-model` | `threat-model:` | Modelo de ameaças | `docs/security/` | Sim |
| `security-architecture` | `security-architecture:` | Arquitetura de segurança | `docs/security/` | Sim |
| `observability-design` | `observability-design:` | Design de observabilidade | `docs/observability/` | Sim |
| `hw-requirement-spec` | `hw-requirement-spec:` | Especificação de requisitos de HW (condicional; herda `external-dependency-spec`) | `docs/hardware/` | Sim |
| `ai-requirement-spec` | `ai-requirement-spec:` | Especificação de requisitos de IA/LLM (condicional; herda `external-dependency-spec`) | `docs/ai/` | Sim |
| `framework-requirement-spec` | `framework-requirement-spec:` | Especificação de requisitos de framework (condicional; herda `external-dependency-spec`) | `docs/framework/` | Sim |
| `executive-dashboard` | `executive-dashboard:` | Dashboard geral do projeto | Raiz | Sim |
| `final-report` | `final-report:` | Relatório final consolidado do projeto | Raiz | Sim |
| `user-order` | `user-order:` | Especificação de entrada do usuário (formato de 3 perguntas) | Raiz | Sim |
| `user-manual` | `user-manual:` | Manual de operação para usuários finais | `docs/` | Sim |
| `security-scan-report` | `security-scan-report:` | Resultados de varreduras de segurança (SAST/SCA/DAST/manual) | `project-records/security/` | Não |
| `runbook` | `runbook:` | Runbook operacional (operação diária e resposta a `incident`) | `docs/operations/` | Sim |
| `incident-report` | `incident-report:` | Registro de `incident` em produção e análise pós-incidente | `project-records/incidents/` | Não |
| `disaster-recovery-plan` | `disaster-recovery-plan:` | Plano de recuperação de desastres (RPO/RTO e procedimentos de restauração) | `docs/operations/` | Sim |
| `stakeholder-register` | `stakeholder-register:` | Registro de stakeholders (processo recomendado) | `project-management/` | Sim |
| `safety-analysis` | `safety-analysis:` | Análise de segurança funcional | `project-records/safety/` | Não |
| `legal-review` | `legal-review:` | Avaliação regulatória, legal ou de patentes | `project-records/legal/` | Não |
| `retrospective` | `retrospective:` | Registro de retrospectiva | `project-records/improvement/` | Não |

### `external-dependency-spec` (Template de Especificação de Requisitos de Dependência Externa)

Template comum de especificação de requisitos voltado a dependências externas (camada Framework da Clean Architecture). Os três `file_type` concretos abaixo herdam este template.

**Relação de herança:**

```text
external-dependency-spec (template abstrato)
  ├── hw-requirement-spec (dispositivos físicos: embarcados/IoT)
  ├── ai-requirement-spec (IA/LLM: serviços de inferência/geração)
  └── framework-requirement-spec (DB/Web/infra etc.: apenas quando a interface não for padrão)
```

**Estrutura comum de capítulos do `Detail Block` (herdada por todos os subtipos):**

| Capítulo | Conteúdo | Descrição |
| :---: | --- | --- |
| 1 | Objetivo | O que esta dependência externa viabiliza |
| 2 | Requisitos | Capacidades e desempenho demandados pelo SW |
| 3 | Definição de I/F | Fronteira da camada Adapter no lado do SW; corresponde ao Ch3 da SW Spec |
| 4 | Restrições | Limitações impostas pela dependência externa ao SW |
| 5 | Estratégia de substituição | Alternativas e impacto de migração; justificativa da abstração via DIP |
| 6 | Outros | Aquisição, custos, gestão de revisões etc. |

**Critério de aplicação:** na entrevista da fase `planning`, identifica-se "o que é dependência externa e o que é original nosso". Para dependências externas com baixo grau de padronização de I/F, cria-se uma `requirement-spec` dedicada. Quando o grau de padronização de I/F for alto (SQL padrão, API oficial de framework etc.), basta registrar o motivo da escolha em `project-records/decisions/`.

### 7.1 Tabela de Referência de Workflow

Valores padrão de `commissioned_by` (gatilho de criação) e `consumed_by` (próximo consumidor) para cada `file_type`. Os agentes devem preencher esses campos do `Common Block` conforme a tabela abaixo ao criar arquivos.

**Padrões de valor para `commissioned_by`:**

| Valor | Significado |
| --- | --- |
| `user` | Criado diretamente pelo usuário |
| `lead` | Criado pelo `lead` como parte de sua responsabilidade |
| `phase-{name}` | Acionado pela transição de fase definida nas regras de processo |
| `{agent-name}` | Acionado por evento de um agente específico |

**Nomes das fases:**

| Nome da fase | Significado |
| --- | --- |
| `phase-setup` | Setup e avaliação de processos |
| `phase-planning` | Planejamento (entrevista e especificação) |
| `phase-dependency-selection` | Avaliação, seleção e aquisição de dependências externas |
| `phase-design` | Design |
| `phase-implementation` | Implementação |
| `phase-testing` | Testes |
| `phase-delivery` | Entrega |
| `phase-operation` | Operação e manutenção |

**Tabela de referência de workflow:**

| `file_type` | `commissioned_by` | `consumed_by` | `owner` |
| --- | --- | --- | --- |
| `pipeline-state` | `lead` | Todos os agentes | `lead` |
| `handoff` | Na transição de fase (ex.: `phase-planning`) | `to-agent` | `lead` |
| `progress` | `phase-design` (atualizado a partir daí) | `lead`, usuário | `progress-monitor` |
| `interview-record` | `phase-planning` | `architect`, `lead` | `srs-writer` |
| `wbs` | `phase-design` | `progress-monitor`, `lead` | `progress-monitor` |
| `test-plan` | `phase-design` | `test-engineer`, `review-agent` | `test-engineer` |
| `review` | Gate de fase (ex.: `phase-planning`) | `lead`, agente avaliado | `review-agent` |
| `decision` | Agente que demandou a decisão | Todos os agentes | `lead` |
| `risk` | `phase-planning` | `risk-manager`, `lead` | `risk-manager` |
| `defect` | `test-engineer` | Agente responsável pela correção | `test-engineer` |
| `change-request` | `user` (somente solicitações originadas pelo usuário) | `change-manager`, `lead` | `change-manager` |
| `traceability` | `phase-implementation` | `review-agent` | `test-engineer` |
| `license-report` | `phase-implementation` | `lead`, `security-reviewer` | `license-checker` |
| `performance-report` | `phase-testing` | `review-agent`, `lead` | `test-engineer` |
| `spec-foundation` | `phase-planning` | `architect`, `review-agent` | `srs-writer` |
| `spec-architecture` | `phase-design` | Agentes de implementação, `review-agent` | `architect` |
| `threat-model` | `phase-design` | `architect`, agentes de implementação | `security-reviewer` |
| `security-architecture` | `phase-design` | `architect`, agentes de implementação | `security-reviewer` |
| `observability-design` | `phase-design` | Agentes de implementação | `architect` |
| `hw-requirement-spec` | `phase-design` | `architect` (design da camada Adapter), `test-engineer` (plano de testes de integração) | `architect` |
| `ai-requirement-spec` | `phase-design` | `architect` (design da camada Adapter), agentes de implementação | `architect` |
| `framework-requirement-spec` | `phase-design` | `architect` (design da camada Adapter), agentes de implementação | `architect` |
| `executive-dashboard` | `phase-setup` | Usuário, `lead` | `lead` |
| `final-report` | `phase-delivery` | Usuário | `lead` |
| `user-order` | `user` | `srs-writer` | `srs-writer` |
| `security-scan-report` | `phase-implementation` (e sob demanda daí em diante) | `review-agent`, `lead` | `security-reviewer` |
| `user-manual` | `phase-delivery` | Usuário | `lead` |
| `runbook` | `phase-delivery` | Equipe de operações | `lead` |
| `incident-report` | `phase-operation` (sob demanda) | `lead`, usuário | `lead` |
| `disaster-recovery-plan` | `phase-design` | Equipe de operações, `lead` | `architect` |
| `stakeholder-register` | `phase-setup` | Todos os agentes | `lead` |
| `safety-analysis` | phase-design ou phase-operation | `lead`, `security-reviewer` | `architect` |
| `legal-review` | phase-setup ou phase-design | `srs-writer`, usuário | `lead` |
| `retrospective` | Fim de fase ou sob demanda | Todos os agentes | `lead` |

---

## 8. Prefixos de Namespace

Os prefixos de namespace evitam colisões com tags padrão de HTML/XML e tornam os campos interpretáveis (*parseable*) mecanicamente. Consulte §7 para as regras de nomenclatura.

| Namespace | Local de uso | Exemplo |
| --- | --- | --- |
| `doc:` | `Common Block` + `Footer` (reservado) | `<doc:schema_version>0.0</doc:schema_version>` |
| `pipeline-state:` | `Form Block` de `pipeline-state` | `<pipeline-state:phase>2</pipeline-state:phase>` |
| `handoff:` | `Form Block` de `handoff` | `<handoff:from>srs-writer</handoff:from>` |
| `progress:` | `Form Block` de `progress` | `<progress:completion_pct>45</progress:completion_pct>` |
| `interview-record:` | `Form Block` de `interview-record` | `<interview-record:interview_status>completed</interview-record:interview_status>` |
| `wbs:` | `Form Block` de `wbs` | `<wbs:task_total>24</wbs:task_total>` |
| `test-plan:` | `Form Block` de `test-plan` | `<test-plan:test_level>unit,integration,e2e</test-plan:test_level>` |
| `review:` | `Form Block` de `review` | `<review:result>pass</review:result>` |
| `decision:` | `Form Block` de `decision` | `<decision:id>DEC-001</decision:id>` |
| `risk:` | `Form Block` de `risk` | `<risk:score>6</risk:score>` |
| `defect:` | `Form Block` de `defect` | `<defect:severity>high</defect:severity>` |
| `change-request:` | `Form Block` de `change-request` | `<change-request:impact_level>medium</change-request:impact_level>` |
| `traceability:` | `Form Block` de `traceability` | `<traceability:coverage_pct>85</traceability:coverage_pct>` |
| `license-report:` | `Form Block` de `license-report` | `<license-report:compatible_count>12</license-report:compatible_count>` |
| `performance-report:` | `Form Block` de `performance-report` | `<performance-report:nfr_pass_rate>10/10</performance-report:nfr_pass_rate>` |
| `spec-foundation:` | `Form Block` de `spec-foundation` | `<spec-foundation:fr_count>15</spec-foundation:fr_count>` |
| `spec-architecture:` | `Form Block` de `spec-architecture` | `<spec-architecture:completed_chapters>3,4</spec-architecture:completed_chapters>` |
| `threat-model:` | `Form Block` de `threat-model` | `<threat-model:threat_count>8</threat-model:threat_count>` |
| `security-architecture:` | `Form Block` de `security-architecture` | `<security-architecture:owasp_coverage>10/10</security-architecture:owasp_coverage>` |
| `observability-design:` | `Form Block` de `observability-design` | `<observability-design:log_format>structured-json</observability-design:log_format>` |
| `hw-requirement-spec:` | `Form Block` de `hw-requirement-spec` | `<hw-requirement-spec:interface_count>4</hw-requirement-spec:interface_count>` |
| `ai-requirement-spec:` | `Form Block` de `ai-requirement-spec` | `<ai-requirement-spec:model_capability>reasoning,code-generation</ai-requirement-spec:model_capability>` |
| `framework-requirement-spec:` | `Form Block` de `framework-requirement-spec` | `<framework-requirement-spec:framework_name>PostgreSQL</framework-requirement-spec:framework_name>` |
| `executive-dashboard:` | `Form Block` de `executive-dashboard` | `<executive-dashboard:health>green</executive-dashboard:health>` |
| `final-report:` | `Form Block` de `final-report` | `<final-report:goal_achievement>achieved</final-report:goal_achievement>` |
| `user-order:` | `Form Block` de `user-order` | `<user-order:format>ANMS</user-order:format>` |
| `security-scan-report:` | `Form Block` de `security-scan-report` | `<security-scan-report:scan_type>sast</security-scan-report:scan_type>` |
| `user-manual:` | `Form Block` de `user-manual` | `<user-manual:target_audience>end-user</user-manual:target_audience>` |
| `runbook:` | `Form Block` de `runbook` | `<runbook:last_drill_date>2026-03-15</runbook:last_drill_date>` |
| `incident-report:` | `Form Block` de `incident-report` | `<incident-report:severity>P1</incident-report:severity>` |
| `disaster-recovery-plan:` | `Form Block` de `disaster-recovery-plan` | `<disaster-recovery-plan:rto_hours>4</disaster-recovery-plan:rto_hours>` |
| `stakeholder-register:` | `Form Block` de `stakeholder-register` | `<stakeholder-register:stakeholder_count>5</stakeholder-register:stakeholder_count>` |
| `safety-analysis:` | `Form Block` de `safety-analysis` | `<safety-analysis:analysis_type>hara</safety-analysis:analysis_type>` |
| `legal-review:` | `Form Block` de `legal-review` | `<legal-review:review_scope>regulatory</legal-review:review_scope>` |
| `retrospective:` | `Form Block` de `retrospective` | `<retrospective:action_count>1</retrospective:action_count>` |

---

## 9. Especificação dos `Form Block`s

Cada `Form Block` posiciona-se entre o `Common Block` e o `Detail Block`. O prefixo de namespace corresponde ao `file_type`.

### 9.0 Metatemplate de Definição de `Form Block`

Ao definir um novo `Form Block`, DEVE-SE (*MUST*) seguir a estrutura de 2 seções abaixo.

**Metatemplate:**

```markdown
### 9.N {file_type} (Namespace: {namespace}:)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `{namespace}:{field_name}` | `{type}` | `{Sim/Não}` | `{Descrição}` | `{Valores de enum, faixas, condições de gatilho}` |

#### Detail Block Guidance

{Instruções sobre a estrutura de seções e o conteúdo que deve constar no Detail Block deste tipo de arquivo}
```

**Responsabilidades de cada seção:**

| Seção | Responsabilidade | Conteúdo descrito |
| --- | --- | --- |
| **Fields** | Definição da estrutura padronizada que a IA deve seguir | Nome do campo, tipo, obrigatoriedade, descrição, domínio (valores de `enum`, faixas numéricas) e restrições (condições de escalonamento, condições de gate etc.) |
| **Detail Block Guidance** | Restrições estruturais do `Detail Block` | Títulos de seções recomendados, conteúdo esperado em cada seção e formato de redação a adotar (formato ADR, tabela etc.) |

**Itens que não devem constar no metatemplate (gerenciados no `Common Block` ou em §7):**

| Informação | Local de gestão | Motivo |
| --- | --- | --- |
| `file_type`, `owner` | `Common Block` | Campos comuns a todos os tipos |
| `document_status` | `Common Block` | Campo comum a todos os tipos |
| `commissioned_by`, `consumed_by` | `Common Block` | Campos comuns a todos os tipos |
| `form_block_cardinality` | `Common Block` | Campo comum a todos os tipos |
| Namespace, singleton, diretório | Tabela de `file_type` em §7 | Informações de registro do tipo |

**Regras de preenchimento da coluna "Domínio / Restrições" da tabela `Fields`:**

- Valores de `enum`: listar separados por barra (ex.: `open / in-fix / closed`)
- Faixas numéricas: explicitar o intervalo (ex.: `0-100`)
- Condições de gatilho: descrever o resultado com `→` (ex.: `>= 6 → notificar o usuário`)
- Condições de gate: descrever no formato `= 0 required for phase transition`

---

### 9.1 `pipeline-state` (Namespace: `pipeline-state:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `pipeline-state:phase` | `int` | Sim | Fase atual | `0-7` |
| `pipeline-state:phase_label` | `string` | Sim | Nome legível da fase | — |
| `pipeline-state:step` | `string` | Sim | ID da etapa atual | — |
| `pipeline-state:step_label` | `string` | Sim | Descrição da etapa | — |
| `pipeline-state:phase_progress` | `string` | Sim | "Concluído/Total" da fase atual | — |
| `pipeline-state:active_agents` | `list` | Sim | Tarefas e horários de início dos agentes ativos | Formato de entrada abaixo |
| `pipeline-state:blocked` | `boolean` | Sim | O progresso está bloqueado? | `true / false` |
| `pipeline-state:blocked_by` | `string` | Não | Condição de bloqueio | — |
| `pipeline-state:needs_human` | `boolean` | Sim | Está aguardando o usuário? | `true / false` |
| `pipeline-state:human_action` | `string` | Não | Ação que o usuário precisa executar | — |
| `pipeline-state:current_gate` | `string` | Não | Quality gate ativo | — |
| `pipeline-state:gate_result` | `enum` | Não | Resultado do gate | `pending / pass / fail` |
| `pipeline-state:gate_fail_target` | `string` | Não | Fase de retorno em caso de falha no gate | — |
| `pipeline-state:latest_handoff` | `string` | Não | Caminho do arquivo de handoff mais recente | — |

**Formato de entrada para `active_agents`:**

```xml
<agent name="{agent-name}" task="{task-description}" started_at="{ISO-8601}" />
```

#### Detail Block Guidance

Registrar o log de transições de fase (tabela *append-only*) e notas livres.

---

### 9.2 `handoff` (Namespace: `handoff:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `handoff:id` | `string` | Sim | `handoff-NNN` | — |
| `handoff:from` | `string` | Sim | Agente remetente | — |
| `handoff:to` | `string` | Sim | Agente destinatário | — |
| `handoff:phase_transition` | `string` | Sim | Transição de fase `"N->N"` | — |
| `handoff:handoff_status` | `enum` | Sim | Status do handoff | `ready / in-progress / done / blocked / needs-human` |

#### Detail Block Guidance

Registrar entregáveis transferidos, necessidades de intervenção humana e resultados dos quality gates.

---

### 9.3 `review` (Namespace: `review:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `review:id` | `string` | Sim | `review-NNN` | — |
| `review:target` | `string` | Sim | Alvo da revisão (caminho de arquivo ou descrição) | — |
| `review:dimensions` | `string` | Sim | Dimensões R1-R6 aplicadas (ex.: `"R1"` ou `"R2,R4,R5"`) | — |
| `review:result` | `enum` | Sim | Resultado da revisão | `pass / fail` |
| `review:critical_count` | `int` | Sim | Quantidade de apontamentos `Critical` | `= 0 required for phase transition` |
| `review:high_count` | `int` | Sim | Quantidade de apontamentos `High` | `= 0 required for phase transition` |
| `review:medium_count` | `int` | Sim | Quantidade de apontamentos `Medium` | — |
| `review:low_count` | `int` | Sim | Quantidade de apontamentos `Low` | — |
| `review:gate_phase` | `string` | Não | Transição de fase controlada por esta revisão (ex.: `"1->2"`) | — |

#### Detail Block Guidance

Descrever os detalhes dos apontamentos da revisão (localização, severidade e proposta de correção). Regra de quality gate: a transição de fase exige `Critical = 0` e `High = 0`.

---

### 9.4 `decision` (Namespace: `decision:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `decision:id` | `string` | Sim | `DEC-NNN` | — |
| `decision:category` | `enum` | Sim | Categoria da decisão | `architecture / security / technology / process / requirement` |
| `decision:decision_status` | `enum` | Sim | Status da decisão | `proposed / approved / rejected / superseded` |
| `decision:approved_by` | `string` | Não | Aprovador (usuário ou `lead`); vazio se não aprovado | — |

#### Detail Block Guidance

Utilizar o formato ADR de Michael Nygard: `Status` / `Context` / `Decision` / `Consequences`.

---

### 9.5 `risk` (Namespace: `risk:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `risk:id` | `string` | Sim | `RISK-NNN` | — |
| `risk:probability` | `enum` | Sim | Probabilidade de ocorrência | `low(1) / medium(2) / high(3)` |
| `risk:impact` | `enum` | Sim | Impacto | `low(1) / medium(2) / high(3)` |
| `risk:score` | `int` | Sim | `probability × impact` | `1-9`; `>= 6 → notificar o usuário` |
| `risk:mitigation` | `string` | Sim | Medida de mitigação | — |
| `risk:risk_status` | `enum` | Sim | Status do risco | `open / mitigated / closed / accepted` |
| `risk:assigned_to` | `string` | Sim | Agente ou papel responsável pela mitigação | — |

#### Detail Block Guidance

Descrever a análise detalhada do risco (causas, cenários de impacto e detalhamento da mitigação). Regra de escalonamento: pontuação igual ou superior a 6 exige notificação ao usuário.

---

### 9.6 `progress` (Namespace: `progress:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `progress:phase` | `int` | Sim | Fase atual (sincronizada com `pipeline-state`) | `0-7` |
| `progress:completion_pct` | `int` | Sim | Taxa geral de conclusão do projeto | `0-100` |
| `progress:wbs_completed` | `string` | Sim | Quantidade de tarefas `"concluídas/total"` | — |
| `progress:test_pass_rate` | `string` | Não | `"aprovados/total"` (vazio antes da fase `implementation`) | — |
| `progress:coverage_pct` | `int` | Não | Percentual de cobertura de código (vazio antes da fase `design`) | `0-100` |
| `progress:defect_open_critical` | `int` | Sim | Quantidade de `defect`s `Critical` em aberto | — |
| `progress:defect_open_high` | `int` | Sim | Quantidade de `defect`s `High` em aberto | — |
| `progress:cost_spent_usd` | `number` | Sim | Custo de API já consumido | — |
| `progress:cost_budget_usd` | `number` | Sim | Orçamento de custo de API | `>= 80% → notificar o usuário` |

#### Detail Block Guidance

Descrever o texto de resumo do progresso, a situação de atingimento dos marcos recentes e a perspectiva para a próxima fase.

---

### 9.7 `defect` (Namespace: `defect:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `defect:id` | `string` | Sim | `DEF-NNN` | — |
| `defect:severity` | `enum` | Sim | `defect severity` | `critical / high / medium / low` |
| `defect:defect_status` | `enum` | Sim | `defect status` | `open / in-analysis / in-fix / in-retest / closed` |
| `defect:assigned_to` | `string` | Sim | Agente responsável pela correção | — |
| `defect:found_in_phase` | `int` | Sim | Fase em que o `defect` foi descoberto | `0-7` |
| `defect:related_requirement` | `string` | Não | ID do requisito (ex.: `FR-001`), quando rastreável | — |

#### Detail Block Guidance

Descrever os detalhes do `defect` (passos de reprodução, análise de causa raiz, conteúdo da correção e resultado do reteste). A transição de estados de `defect_status` segue o diagrama abaixo.

**Diagrama de transição de estados de `defect status`:**

```mermaid
stateDiagram-v2
    [*] --> open : Relato de defect
    state "in-analysis" as analyzing
    state "in-fix" as fixing
    state "in-retest" as retesting
    open --> analyzing : Agente responsável inicia análise
    analyzing --> fixing : Causa raiz identificada
    fixing --> retesting : Correção aplicada
    retesting --> closed : Reteste aprovado
    retesting --> fixing : Reteste reprovado
```

---

### 9.8 `change-request` (Namespace: `change-request:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `change-request:id` | `string` | Sim | `CR-NNN` | — |
| `change-request:cause` | `enum` | Sim | Causa da mudança (somente origem do usuário) | `requirement-addition / requirement-change / scope-change` |
| `change-request:impact_level` | `enum` | Sim | Nível de impacto | `high → aprovação do usuário obrigatória / medium / low` |
| `change-request:change_request_status` | `enum` | Sim | Status da solicitação de mudança | `submitted / analyzing / approved / rejected / implemented` |
| `change-request:approved_by` | `string` | Não | Aprovador; vazio enquanto indefinido | — |

#### Detail Block Guidance

Descrever os detalhes da mudança (justificativa, escopo de impacto e plano de ação). Regra de escalonamento: `impact_level = high` exige aprovação do usuário.

---

### 9.9 `traceability` (Namespace: `traceability:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `traceability:scope` | `string` | Sim | Escopo coberto por esta matriz | — |
| `traceability:requirement_count` | `int` | Sim | Número total de requisitos rastreados | — |
| `traceability:covered_count` | `int` | Sim | Número de requisitos que possuem 1 ou mais testes | — |
| `traceability:coverage_pct` | `int` | Sim | Cobertura de rastreabilidade | `0-100` |

#### Detail Block Guidance

Descrever a matriz de rastreabilidade no `Detail Block`. A definição de colunas da matriz é a seguinte:

| Coluna | Descrição |
| --- | --- |
| ID do Requisito | `FR-NNN` ou `NFR-NNN` |
| Requisito | Descrição curta |
| Referência de Design | Seção da especificação ou referência de ADR |
| Implementação | Caminho de arquivo ou módulo |
| IDs de Teste | Identificadores de teste separados por vírgula |
| Status | `covered / partial / uncovered` |

---

### 9.10 `interview-record` (Namespace: `interview-record:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `interview-record:interview_status` | `enum` | Sim | Status da entrevista | `not-started / in-progress / completed` |
| `interview-record:session_count` | `int` | Sim | Número de sessões realizadas | — |
| `interview-record:open_question_count` | `int` | Sim | Número de perguntas em aberto | `= 0 required for planning → design transition` |

#### Detail Block Guidance

Registrar cada sessão (perguntas, respostas e acordos) em formato de tabela. Posicionar a lista de pendências ao final.

---

### 9.11 `wbs` (Namespace: `wbs:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `wbs:task_total` | `int` | Sim | Número total de tarefas | — |
| `wbs:task_completed` | `int` | Sim | Número de tarefas concluídas | — |
| `wbs:task_in_progress` | `int` | Sim | Número de tarefas em andamento | — |
| `wbs:task_blocked` | `int` | Sim | Número de tarefas bloqueadas | `>= 1 → notificar o lead` |
| `wbs:completion_pct` | `int` | Sim | Taxa de conclusão da WBS | `0-100` |

#### Detail Block Guidance

Descrever a tabela da WBS (ID da tarefa, nome da tarefa, agente responsável, dependências, status, estimativa e realizado). Recomenda-se incluir gráfico de Gantt (`Mermaid gantt`).

---

### 9.12 `test-plan` (Namespace: `test-plan:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `test-plan:test_level` | `string` | Sim | Níveis de teste (separados por vírgula) | `unit / integration / e2e / performance` |
| `test-plan:coverage_target_pct` | `int` | Sim | Meta de cobertura | `0-100` |
| `test-plan:pass_rate_target_pct` | `int` | Sim | Meta de taxa de aprovação | `0-100` |
| `test-plan:test_case_count` | `int` | Sim | Número total de casos de teste planejados | — |
| `test-plan:environment` | `string` | Sim | Visão geral do ambiente de testes | — |

#### Detail Block Guidance

Descrever escopo e diretrizes por nível de teste, lista de casos de teste (ID, requisito alvo, resumo e resultado esperado), configuração do ambiente de testes e estratégia de dados de teste.

---

### 9.13 `spec-foundation` (Namespace: `spec-foundation:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `spec-foundation:spec_format` | `enum` | Sim | Formato da especificação | `ANMS / ANPS / ANGS` |
| `spec-foundation:fr_count` | `int` | Sim | Número total de requisitos funcionais | — |
| `spec-foundation:nfr_count` | `int` | Sim | Número total de requisitos não funcionais | — |
| `spec-foundation:completed_chapters` | `string` | Sim | Capítulos concluídos (separados por vírgula) | `1 / 2` |

#### Detail Block Guidance

Descrever o Ch1 da especificação (*Foundation*: visão geral do projeto, escopo, definições de termos e premissas) e o Ch2 (*Requirements*: lista de requisitos funcionais `FR-NNN`, lista de requisitos não funcionais `NFR-NNN` e matriz de priorização de requisitos). Seguir a estrutura de `spec-template.md`.

---

### 9.14 `spec-architecture` (Namespace: `spec-architecture:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `spec-architecture:completed_chapters` | `string` | Sim | Capítulos concluídos (separados por vírgula) | `3 / 4 / 5 / 6` |
| `spec-architecture:component_count` | `int` | Sim | Número de componentes arquiteturais | — |
| `spec-architecture:api_endpoint_count` | `int` | Não | Número de endpoints definidos em OpenAPI | — |
| `spec-architecture:migration_count` | `int` | Não | Número de migrações do modelo de dados | — |

#### Detail Block Guidance

Descrever o Ch3 (*Architecture*: diagrama de arquitetura do sistema, definição de camadas, design de componentes e modelo de dados), Ch4 (*Specification*: especificação de API, diagramas de sequência e diagramas de transição de estados), Ch5 (*Test Strategy*: diretrizes de teste e metas de cobertura) e Ch6 (*Design Principles*: princípios de design adotados e pontos de aplicação). Seguir a estrutura de `spec-template.md`.

---

### 9.15 `threat-model` (Namespace: `threat-model:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `threat-model:methodology` | `enum` | Sim | Metodologia de modelagem de ameaças | `STRIDE / PASTA / other` |
| `threat-model:threat_count` | `int` | Sim | Número de ameaças identificadas | — |
| `threat-model:mitigated_count` | `int` | Sim | Número de ameaças com mitigação implementada | — |
| `threat-model:unmitigated_critical_count` | `int` | Sim | Número de ameaças `Critical` não mitigadas | `= 0 required for implementation transition` |

#### Detail Block Guidance

Descrever a tabela de ameaças (ID da ameaça, classificação STRIDE, cenário de ataque, impacto, mitigação e status), o diagrama de fluxo de dados (DFD) e a definição de fronteiras de confiança.

---

### 9.16 `security-architecture` (Namespace: `security-architecture:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `security-architecture:owasp_coverage` | `string` | Sim | Cobertura de contramedidas do OWASP Top 10 | Formato `"N/10"` |
| `security-architecture:auth_method` | `string` | Sim | Método de autenticação | — |
| `security-architecture:encryption_at_rest` | `boolean` | Sim | Existência de criptografia em repouso | `true / false` |
| `security-architecture:encryption_in_transit` | `boolean` | Sim | Existência de criptografia em trânsito | `true / false` |

#### Detail Block Guidance

Descrever design de autenticação e autorização, diretrizes de criptografia, estratégia de validação de entradas, lista de contramedidas individuais para o OWASP Top 10 e política de gestão de segredos.

---

### 9.17 `security-scan-report` (Namespace: `security-scan-report:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `security-scan-report:scan_type` | `enum` | Sim | Tipo de varredura | `sast / sca / dast / secret-scan / container-scan / manual` |
| `security-scan-report:tool_name` | `string` | Sim | Nome da ferramenta utilizada | — |
| `security-scan-report:finding_critical` | `int` | Sim | Quantidade de achados `Critical` | `= 0 required for delivery transition` |
| `security-scan-report:finding_high` | `int` | Sim | Quantidade de achados `High` | `= 0 required for delivery transition` |
| `security-scan-report:finding_medium` | `int` | Sim | Quantidade de achados `Medium` | — |
| `security-scan-report:finding_low` | `int` | Sim | Quantidade de achados `Low` | — |

#### Detail Block Guidance

Descrever lista de achados (ID do achado, severidade, CWE/CVE, localização e status de correção), escopo da varredura e resumo da configuração da ferramenta.

---

### 9.18 `observability-design` (Namespace: `observability-design:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `observability-design:log_format` | `enum` | Sim | Formato dos logs | `structured-json / plain-text` |
| `observability-design:metrics_type` | `string` | Sim | Tipos de métricas (separados por vírgula) | `RED / USE / custom` |
| `observability-design:tracing_enabled` | `boolean` | Sim | Existência de tracing distribuído | `true / false` |
| `observability-design:alert_count` | `int` | Sim | Número de regras de alerta definidas | — |

#### Detail Block Guidance

Descrever design de logs (definição de níveis, estrutura e rotação), design de métricas (definição de métricas RED e pontos de instrumentação), design de tracing (método de propagação e taxa de amostragem), design de alertas (condições, destinatários e escalonamento) e design de dashboards.

---

### 9.19 `hw-requirement-spec` (Namespace: `hw-requirement-spec:`)

> Herda `external-dependency-spec`. Processo condicional (somente quando integração com HW está ativa).

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `hw-requirement-spec:device_type` | `string` | Sim | Tipo de dispositivo (ex.: `sensor`, `actuator`, `SBC`) | — |
| `hw-requirement-spec:interface_count` | `int` | Sim | Número de interfaces entre SW e HW | — |
| `hw-requirement-spec:interface_protocol` | `string` | Sim | Protocolos de comunicação (separados por vírgula) | — |
| `hw-requirement-spec:safety_relevant` | `boolean` | Sim | Relacionado à segurança funcional? | `true → HARA/FMEA obrigatórios` |

#### Detail Block Guidance

Seguir a estrutura comum de capítulos de `external-dependency-spec` (Objetivo, Requisitos, Definição de I/F, Restrições, Estratégia de substituição, Outros). Incluir pinagem, diagramas de temporização e características elétricas na Definição de I/F.

---

### 9.20 `ai-requirement-spec` (Namespace: `ai-requirement-spec:`)

> Herda `external-dependency-spec`. Processo condicional (somente quando integração com IA/LLM está ativa).

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `ai-requirement-spec:model_capability` | `string` | Sim | Capacidades exigidas do modelo (separadas por vírgula) | — |
| `ai-requirement-spec:latency_target_ms` | `int` | Não | Meta de latência de inferência (milissegundos) | — |
| `ai-requirement-spec:cost_per_request_usd` | `number` | Não | Meta de custo unitário por requisição (USD) | — |
| `ai-requirement-spec:fallback_strategy` | `string` | Sim | Estratégia de fallback | — |

#### Detail Block Guidance

Seguir a estrutura comum de capítulos de `external-dependency-spec`. Incluir diretrizes de design de prompts (alocados sob `src/`), critérios de seleção de modelos, métricas de avaliação (precisão, latência e custo) e procedimentos de fallback.

---

### 9.21 `framework-requirement-spec` (Namespace: `framework-requirement-spec:`)

> Herda `external-dependency-spec`. Processo condicional (somente quando definição de requisitos de framework está ativa).

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `framework-requirement-spec:framework_name` | `string` | Sim | Nome do framework | — |
| `framework-requirement-spec:version_constraint` | `string` | Sim | Restrição de versão | — |
| `framework-requirement-spec:interface_standard` | `enum` | Sim | Grau de padronização da I/F | `standard / non-standard / mixed` |
| `framework-requirement-spec:migration_risk` | `enum` | Sim | Risco de migração | `low / medium / high` |

#### Detail Block Guidance

Seguir a estrutura comum de capítulos de `external-dependency-spec`. Incluir especificação detalhada de I/Fs não padronizadas, diretrizes de design da camada Adapter e estratégia de acompanhamento de atualizações de versão. Quando `interface_standard = standard`, não é necessário criar este arquivo, bastando registrar o motivo da seleção em `decision` (consulte §7).

---

### 9.22 `executive-dashboard` (Namespace: `executive-dashboard:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `executive-dashboard:health` | `enum` | Sim | Saúde do projeto | `green / yellow / red` |
| `executive-dashboard:phase` | `string` | Sim | Nome da fase atual | — |
| `executive-dashboard:completion_pct` | `int` | Sim | Taxa geral de conclusão | `0-100` |
| `executive-dashboard:risk_top` | `string` | Não | Resumo do maior risco (1 linha) | — |
| `executive-dashboard:blocker` | `string` | Não | Bloqueio atual (vazio se não houver) | — |

#### Detail Block Guidance

Descrever de forma concisa um resumo voltado ao usuário (progresso recente, próximo marco, principais riscos e situação de custos). Não incluir detalhes técnicos (referenciar `progress` / `pipeline-state`).

---

### 9.23 `final-report` (Namespace: `final-report:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `final-report:goal_achievement` | `enum` | Sim | Grau de atingimento dos objetivos do projeto | `achieved / partially-achieved / not-achieved` |
| `final-report:total_cost_usd` | `number` | Sim | Custo total de API | — |
| `final-report:total_defect_count` | `int` | Sim | Quantidade acumulada de `defect`s | — |
| `final-report:open_defect_count` | `int` | Sim | Quantidade de `defect`s não resolvidos | `= 0 required for project close` |
| `final-report:lesson_count` | `int` | Sim | Quantidade de lições aprendidas | — |

#### Detail Block Guidance

Descrever o balanço geral do projeto (avaliação de atingimento de objetivos, atendimento ao escopo e resumo de qualidade), análise de custos (consumo por fase), lições aprendidas (*Lessons Learned*) e pendências/recomendações.

---

### 9.24 `user-order` (Namespace: `user-order:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `user-order:format` | `enum` | Sim | Formato de especificação selecionado | `ANMS / ANPS / ANGS` |
| `user-order:question_count` | `int` | Sim | Número de perguntas respondidas no formato de 3 perguntas | `3` (fixo) |

#### Detail Block Guidance

Registrar as respostas do usuário às 3 perguntas (1. O que deseja construir?, 2. Por quê?, 3. Outras preferências). O agente `srs-writer` valida este arquivo e o utiliza como entrada para `spec-foundation`.

---

### 9.25 `license-report` (Namespace: `license-report:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `license-report:total_dependency_count` | `int` | Sim | Número total de bibliotecas dependentes | — |
| `license-report:compatible_count` | `int` | Sim | Número de licenças compatíveis | — |
| `license-report:incompatible_count` | `int` | Sim | Número de licenças incompatíveis | `= 0 required for delivery transition` |
| `license-report:unknown_count` | `int` | Sim | Número de licenças desconhecidas | `= 0 required for delivery transition` |

#### Detail Block Guidance

Descrever tabela de bibliotecas dependentes (nome da biblioteca, versão, licença, parecer de compatibilidade e obrigatoriedade de atribuição), critérios de compatibilidade e texto de atribuição (para `NOTICE`/`THIRD-PARTY-LICENSES`).

---

### 9.26 `performance-report` (Namespace: `performance-report:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `performance-report:test_tool` | `string` | Sim | Nome da ferramenta de teste de desempenho | — |
| `performance-report:scenario_count` | `int` | Sim | Número de cenários de teste | — |
| `performance-report:nfr_pass_rate` | `string` | Sim | Taxa de aprovação de NFR | Formato `"N/M"`; `= M/M required for delivery transition` |
| `performance-report:p99_latency_ms` | `int` | Não | Latência P99 (milissegundos) | — |
| `performance-report:throughput_rps` | `number` | Não | Throughput (requisições/segundo) | — |

#### Detail Block Guidance

Descrever tabela de resultados por cenário (nome do cenário, ID de NFR, meta, valor medido e aprovação/reprovação), perfil de carga, análise de gargalos e recomendações de melhoria.

---

### 9.27 `user-manual` (Namespace: `user-manual:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `user-manual:target_audience` | `string` | Sim | Público-alvo | — |
| `user-manual:chapter_count` | `int` | Sim | Número de capítulos | — |
| `user-manual:screenshot_count` | `int` | Não | Número de capturas de tela | — |

#### Detail Block Guidance

Descrever procedimento de instalação, guia básico de operação (correspondente aos principais fluxos de usuário), referência de configurações, FAQ e solução de problemas (*troubleshooting*).

---

### 9.28 `runbook` (Namespace: `runbook:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `runbook:procedure_count` | `int` | Sim | Número de procedimentos operacionais | — |
| `runbook:last_drill_date` | `string` | Não | Data do último simulado (ISO 8601) | — |
| `runbook:environment` | `string` | Sim | Ambiente alvo | — |

#### Detail Block Guidance

Descrever procedimentos de operação diária (deploy, backup, rotação), procedimentos de resposta a `incident` (fluxos de resposta por alerta), fluxos de escalonamento e procedimentos de verificação de recuperação. Redigir cada procedimento com passos numerados.

---

### 9.29 `incident-report` (Namespace: `incident-report:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `incident-report:incident_id` | `string` | Sim | `INC-NNN` | — |
| `incident-report:severity` | `enum` | Sim | `incident severity` | `P1 / P2 / P3 / P4` |
| `incident-report:incident_status` | `enum` | Sim | `incident status` | `open / investigating / mitigated / resolved / closed` |
| `incident-report:detected_at` | `string` | Sim | Data e hora da detecção (ISO 8601) | — |
| `incident-report:resolved_at` | `string` | Não | Data e hora da resolução (ISO 8601); vazio se não resolvido | — |
| `incident-report:duration_minutes` | `int` | Não | Tempo de impacto (minutos); preencher após resolução | — |

#### Detail Block Guidance

Descrever linha do tempo (sequência cronológica detecção → resposta → resolução), escopo de impacto, análise de causa raiz (RCA), medidas preventivas de recorrência e alterações relacionadas (commits de correção e mudanças de configuração).

---

### 9.30 `disaster-recovery-plan` (Namespace: `disaster-recovery-plan:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `disaster-recovery-plan:rto_hours` | `int` | Sim | Tempo objetivo de recuperação (horas) | — |
| `disaster-recovery-plan:rpo_hours` | `int` | Sim | Ponto objetivo de recuperação (horas) | — |
| `disaster-recovery-plan:backup_strategy` | `string` | Sim | Resumo da estratégia de backup | — |
| `disaster-recovery-plan:last_test_date` | `string` | Não | Data do último teste realizado (ISO 8601) | — |

#### Detail Block Guidance

Descrever lista de cenários de desastre (cenário, impacto e procedimento de recuperação), procedimentos de backup e restauração, procedimentos de failover, prioridade de recuperação (por camadas/tiers) e plano de comunicação.

---

### 9.31 `stakeholder-register` (Namespace: `stakeholder-register:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `stakeholder-register:stakeholder_count` | `int` | Sim | Número de stakeholders registrados | — |
| `stakeholder-register:communication_plan_defined` | `boolean` | Sim | O plano de comunicação está definido? | `true / false` |

#### Detail Block Guidance

Descrever tabela de stakeholders (nome/papel, interesses, nível de influência, frequência de comunicação e meio de contato) e matriz RACI (recomendada).

---

### 9.32 `safety-analysis` (Namespace: `safety-analysis:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `safety-analysis:analysis_type` | `enum` | Sim | Método empregado | `hara / fmea / fta` |

#### Detail Block Guidance

Registrar escopo, pressupostos, evidências, resultados e ações. O `lead` solicita FTA operacional ao `architect` com base no `incident-report`.

---

### 9.33 `legal-review` (Namespace: `legal-review:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `legal-review:review_scope` | `string` | Sim | Escopo da avaliação | — |

#### Detail Block Guidance

Registrar fontes, jurisdição, conclusões, limitações e pendências de validação especializada.

---

### 9.34 `retrospective` (Namespace: `retrospective:`)

#### Fields

| Campo | Tipo | Obrigatório | Descrição | Domínio / Restrições |
| --- | --- | --- | --- | --- |
| `retrospective:action_count` | `int` | Sim | Quantidade de ações acordadas | `>= 0` |

#### Detail Block Guidance

Registrar fontes, causas, ações, responsáveis e critérios de verificação.

---

## 10. Regras de Versionamento

O versionamento é determinado pelo **status** do documento no momento da alteração.

**Regras por status:**

```text
draft     → Atualizar o rascunho no próprio arquivo
review    → Retornar a draft antes de alterar o conteúdo e repetir a revisão
approved  → Arquivar a versão atual em old/ e criar nova versão em draft
archived  → Preservar o arquivo arquivado
```

**Arquivos singleton** (`pipeline-state.md`, `risk-register.md`, `traceability-matrix.md`):

- Sempre atualizados por sobrescrita
- Histórico rastreado por entradas no `change_log` e pelo Git

---

## 11. Modelo de Ownership

Cada arquivo possui exatamente um agente `owner`. Apenas o `owner` pode modificar os campos do `Common Block` e do `Form Block`.

| `owner` | Arquivo (`file_type`) | Escopo de escrita |
| --- | --- | --- |
| `lead` | `pipeline-state` | Controle total; somente o `lead` escreve neste arquivo |
| `lead` | `executive-dashboard` | Controle total do dashboard geral do projeto |
| `lead` | `final-report` | Controle total do relatório final consolidado do projeto |
| `lead` | `decision` | Controle total dos registros de decisão |
| `srs-writer` | `user-order` | Validação e complementação; preenchimento inicial feito pelo usuário |
| `srs-writer` | `interview-record` | Controle total do registro de entrevista |
| `srs-writer` | `spec-foundation` | `Common` + `Form` + `Detail` da especificação Ch1-2 |
| `architect` | `spec-architecture` | `Common` + `Form` + `Detail` da especificação Ch3-6 |
| `architect` | `observability-design` | Controle total do design de observabilidade |
| `architect` | `hw-requirement-spec` | Controle total da especificação de requisitos de HW (processo condicional) |
| `architect` | `ai-requirement-spec` | Controle total da especificação de requisitos de IA/LLM (processo condicional) |
| `architect` | `framework-requirement-spec` | Controle total da especificação de requisitos de framework (processo condicional) |
| `review-agent` | `review` | Controle total dos documentos de revisão |
| `progress-monitor` | `progress` | Controle total dos dados de progresso e custos |
| `progress-monitor` | `wbs` | Controle total da WBS e do gráfico de Gantt |
| `risk-manager` | `risk` | Controle total das entradas de risco |
| `change-manager` | `change-request` | Controle total dos documentos de solicitação de mudança |
| `test-engineer` | `test-plan` | Controle total do plano de testes |
| `test-engineer` | `defect` | Controle total dos tickets de `defect` |
| `test-engineer` | `traceability` | Controle total da matriz de rastreabilidade |
| `test-engineer` | `performance-report` | Controle total dos relatórios de testes de desempenho |
| `security-reviewer` | `threat-model` | Controle total do modelo de ameaças |
| `security-reviewer` | `security-architecture` | Controle total do design de segurança |
| `security-reviewer` | `security-scan-report` | Controle total dos resultados de varreduras de segurança (SAST/SCA/DAST/manual) |
| `license-checker` | `license-report` | Controle total do relatório de licenças |
| `lead` | `user-manual` | Controle total do manual para usuários finais |
| `lead` | `runbook` | Controle total do runbook operacional |
| `lead` | `incident-report` | Controle total dos registros de `incident` |
| `architect` | `disaster-recovery-plan` | Controle total do plano de recuperação de desastres |
| `lead` | `stakeholder-register` | Controle total do registro de stakeholders |
| `lead` | `handoff` | Criação do registro e atualização do estado recebido do agente `to` |
| `architect` | `safety-analysis` | Controle do registro |
| `lead` | `legal-review` | Controle do registro |
| `lead` | `retrospective` | Controle do registro |

**Exceção para o `Detail Block`:** qualquer agente PODE (*MAY*) acrescentar informações ao `Detail Block` de um arquivo do qual não seja `owner`, desde que registre o acréscimo no `change_log`.

**Ownership de `handoff`:** o `lead` cria o arquivo e atualiza `handoff_status`. Os agentes `from` e `to` enviam ao `lead` as informações de entrega e recebimento.

---

## 12. Política de Idiomas

### 12.1 Visão Geral

O design linguístico é estruturado em 3 camadas.

| Camada | Alvo | Como o idioma é definido |
| --- | --- | --- |
| Camada do framework | `process-rules/`, `essays/` | Edição canônica em português do Brasil, independente do idioma escolhido por um projeto consumidor |
| Camada de configuração do projeto | Configuração de idioma em `CLAUDE.md` | Selecionado pelo usuário no início do projeto |
| Camada de arquivo | `doc:language` do `Common Block` | Cada arquivo declara seu próprio idioma |

### 12.2 Configuração de Idioma do Projeto

Definir os itens abaixo em `CLAUDE.md` (propostos pela IA na fase `setup`):

- **`project_language`:** idioma principal (ISO 639-1: `ja`, `en`, `vi` etc.)
- **`translation_languages`:** lista de idiomas de tradução (vazio = projeto monolíngue)

### 12.3 Nomenclatura de Arquivos e Sufixos de Idioma

| Modo | Condição | Regra de nomenclatura |
| --- | --- | --- |
| Monolíngue | `translation_languages` está vazio | Sem sufixo (ex.: `threat-model.md`) |
| Multilíngue | `translation_languages` contém 1 ou mais idiomas | Idioma principal: sem sufixo; versão traduzida: `-{lang}.md` (ex.: `threat-model-en.md`) |

Os arquivos no idioma principal nunca possuem sufixo. Os agentes sempre leem e escrevem nos arquivos sem sufixo.

### 12.4 Regras de Idioma por Elemento

| Elemento | Idioma | Personalizável | Motivo |
| --- | --- | :---: | --- |
| Nomes de campos e prefixos de namespace | Fixo em inglês | Não | Capacidade de *parse* mecânico |
| Comentários HTML (anotações `FIELD`) | Fixo em inglês | Não | Capacidade de *parse* mecânico |
| Valores de campos do `Common Block` (`purpose`, `summary` etc.) | Idioma principal do projeto | Sim | Lidos por humanos e agentes |
| Nomes de campos do `Form Block` | Fixo em inglês | Não | Capacidade de *parse* mecânico |
| Valores de campos do `Form Block` | Idioma principal do projeto | Sim | Dependente do conteúdo |
| `Detail Block` | Idioma principal do projeto | Sim | Escrita livre |
| Identificadores de código-fonte (variáveis e funções) | Fixo em inglês | Não | Convenção internacional |
| Comentários de código | Idioma principal do projeto | Sim | Alinhamento ao idioma da equipe |
| Prompts de agentes (`.claude/agents/`) | Idioma principal do projeto | Sim | Garantir consistência no idioma de saída |

### 12.5 Idioma dos Documentos do Framework

Os documentos canônicos em `process-rules/` e `essays/` são mantidos em português do Brasil, sem sufixo de idioma. Os nomes dos campos, namespaces, comandos e identificadores técnicos permanecem estáveis. Traduções futuras usam o sufixo do idioma de destino e referenciam a fonte canônica. O agente `framework-translation-verifier` só se aplica quando houver traduções ativas.

### 12.6 Não Adoção de Subpastas por Idioma

Subpastas separadas por idioma (`ja/`, `en/`) não são adotadas. Motivo: operações como "ler todos os resultados de revisão" exigiriam que o agente percorresse múltiplos diretórios, reduzindo a eficiência de processamento. Os idiomas são diferenciados por sufixo dentro do mesmo diretório.

---

## 13. Escopo de Aplicação do `Common Block`

**Princípio de decisão:** "É um documento Markdown gerenciado pelos agentes?" → Sim → `Common Block` obrigatório.

**Teste em uma linha (*One-line test*):** *"Is this a Markdown document that **our agents own and manage**?"* → Sim → `Common Block` obrigatório.

### 13.1 Condições em que o `Common Block` é Obrigatório (quando todas forem atendidas)

1. O formato do arquivo é `.md` (Markdown)
2. Agentes do framework gerenciam sua criação e atualização
3. Nenhuma ferramenta externa impõe a estrutura do arquivo

### 13.2 Condições em que o `Common Block` é Dispensado (quando qualquer uma for atendida)

1. **Formato imposto por ferramenta externa** — a estrutura do arquivo é determinada por ferramenta externa ao framework (`.claude/agents/*.md`, `.claude/commands/*.md`, `openapi.yaml`, `Dockerfile`, `*.tf`, `.github/workflows/*.yml`)
2. **Dados JSON de série temporal** — consumidos por programas para plotagem de gráficos etc. (`cost-log.json`, `test-progress.json`, `defect-curve.json`)
3. **Código-fonte e código de testes** — seguem convenções da linguagem e do framework (`src/`, `tests/`)
4. **Configuração do projeto** — template gerenciado diretamente pelo usuário (`CLAUDE.md`)

### 13.3 Tabela de Aplicação

| Gerenciado com `Common Block` | Fora do escopo do `Common Block` |
| --- | --- |
| Os 34 tipos registrados no Capítulo 7 | Formatos externos, séries temporais JSON, código, configurações e `CLAUDE.md` conforme §13.2 |

---

## 14. Justificativas de Design

| Decisão | Justificativa |
| --- | --- |
| Separação em 3 diretórios | Separa orquestração (PM), entregáveis (`docs`) e registros de processo; quem não se interessa por processo pode ignorar `project-records/` |
| Tags customizadas em estilo XML com namespace | Evita colisões com HTML, permite *parse* por expressão regular e permanece legível por humanos em renderizadores Markdown |
| `change_log` somente acréscimo (*append-only*) | Garante a integridade da trilha de auditoria; agentes não podem reescrever o histórico |
| `pipeline-state` singleton | Fonte única da verdade sobre "em que ponto estamos agora" |
| Controle de escrita baseado em `owner` | Evita edições concorrentes conflitantes e deixa clara a responsabilidade sobre cada arquivo |
| Exclusão de JSON do `Common Block` | Dados de série temporal são consumidos programaticamente para gráficos; adicionar estrutura MD não traz benefícios |
| Timestamps em UTC | Elimina ambiguidade de fuso horário em operações multiagente |
| Versionamento baseado em status | Rascunhos são documentos vivos (sobrescrita permitida); documentos aprovados exigem preservação de histórico |
| Independência do formato de especificação | Estas regras governam a gestão documental do processo, sendo ortogonais à escolha de formato de especificação (`ANMS`/`ANPS`/`ANGS`); contudo, o `Common Block` também se aplica às especificações (coexistindo com o formato escolhido) |
| Critério de aplicação do `Common Block` | Expandido do critério anterior (apenas documentos de processo) para "todos os documentos MD gerenciados por agentes", excluindo apenas formatos de ferramentas externas, JSON e código |
| Alocar `process-rules/` no repositório do framework | Documentos de regras são imutáveis entre projetos e devem ser gerenciados separadamente dos artefatos de PM específicos de cada projeto |
| Regras de nomenclatura por categoria | Documentos de processo, especificações, documentos gerais, código e configurações seguem convenções distintas; forçar unificação seria artificial |

---

## Referências

1. Regras de Processo do `full-auto-dev` — `process-rules/full-auto-dev-process-rules.md`
2. Martin, R.C. *"The Clean Architecture"* — Princípio de Dependências Estáveis (SDP)
3. Nygard, M. *"Documenting Architecture Decisions"* — Referência para o formato ADR
