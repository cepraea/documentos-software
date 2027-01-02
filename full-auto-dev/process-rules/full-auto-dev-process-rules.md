# Regras de Processo do `full-auto-dev`

> **Escopo de aplicação:** estas regras de processo foram projetadas como um processo abrangente capaz de atender a qualquer desenvolvimento de software, desde projetos de pequeno porte (como um aplicativo de dados) até sistemas críticos de missão (como sistemas operacionais ou controle de foguetes). Em projetos pequenos, basta omitir os processos desnecessários na fase `setup`. Como é difícil adicionar processos posteriormente, adota-se a estratégia de defini-los de forma abrangente desde o início e reduzi-los em escala conforme cada projeto.
>
> **Versão alvo:** Claude Code (versão mais recente em fevereiro de 2026 — compatível com Opus 4.6 / Sonnet 4.6)
>
> **Pré-requisitos:** assinatura Claude Pro/Team/Enterprise ou conta na Anthropic API
>
> **Posicionamento deste documento:** regras de processo do framework `full-auto-dev`. Estruturado com base nos recursos oficiais do Claude Code, mas inclui recursos experimentais como Agent Teams. Consulte sempre a [documentação oficial do Claude Code](https://code.claude.com/docs/en/overview) para as especificações mais recentes.
>
> **Documento relacionado:** [Regras de Gestão Documental](full-auto-dev-document-rules.md) v0.0.0 — Regras de gestão documental como nomenclatura de arquivos, estrutura de blocos e versionamento. Promoção prevista para `v1.0.0` após conclusão da PoC.

---

## Sumário

**Parte 1: Visão Geral**

- [Capítulo 1: Visão Geral e Filosofia Básica](#capítulo%201%20visão%20geral%20e%20filosofia%20básica)
  - 1.1 Objetivo deste manual
  - 1.2 Arquitetura geral
  - 1.3 Principais recursos do Claude Code como pré-requisito
- [Capítulo 2: Visão Geral das Fases de Desenvolvimento](#capítulo%202%20visão%20geral%20das%20fases%20de%20desenvolvimento)
  - 2.1 Definição dos nomes das fases
  - 2.2 Fluxo das fases de desenvolvimento
- [Capítulo 3: Framework de Gestão de Processos](#capítulo%203%20framework%20de%20gestão%20de%20processos)
  - 3.1 Visão geral das categorias de processos
  - 3.2 Processos obrigatórios (comuns a todos os projetos)
  - 3.3 Processos recomendados (médio porte ou superior)
  - 3.4 Critérios e momentos de decisão para processos condicionais

**Parte 2: Detalhamento das Fases**

- [Capítulo 4: Workflow de Desenvolvimento](#capítulo%204%20workflow%20de%20desenvolvimento)
  - 4.1 Fase `setup`: avaliação de processos condicionais (obrigatória)
  - 4.2 Fase `planning`: planejamento — da entrevista à criação dos Ch1-2 da especificação
  - 4.3 Fase `dependency-selection`: seleção de dependências externas — avaliação, seleção e aquisição (condicional)
  - 4.4 Fase `design`: design — detalhamento dos Ch3-6 da especificação, segurança e WBS
  - 4.5 Fase `implementation`: implementação — desenvolvimento paralelo e testes
  - 4.6 Fase `testing`: testes — testes de integração, testes de desempenho e monitoramento de qualidade
  - 4.7 Fase `delivery`: entrega — deploy, relatório final e testes de aceitação
  - 4.8 Fase `operation`: operação e manutenção — `incident management`, gestão de patches e operação de monitoramento (condicional)

**Parte 3: Configuração e Preparação**

- [Capítulo 5: Construção do Ambiente](#capítulo%205%20construção%20do%20ambiente)
  - 5.1 Instalação do Claude Code
  - 5.2 Extensão do VS Code
  - 5.3 Ativação do Agent Teams
  - 5.4 Configuração de servidores MCP
  - 5.5 Estrutura de projeto recomendada (versão completa)
- [Capítulo 6: Design do `CLAUDE.md` (O Cérebro do Projeto)](#capítulo%206%20design%20do%20claudemd%20o%20cérebro%20do%20projeto)
  - 6.1 Template do `CLAUDE.md`
  - 6.2 Pontos-chave de design do `CLAUDE.md`
- [Capítulo 7: Definição de Agentes](#capítulo%207%20definição%20de%20agentes) (→ [Lista de Agentes](agent-list.md), [Convenção de Estrutura de Prompts](prompt-structure.md), [Glossário](glossary.md))
- [Capítulo 8: Definição de Comandos Customizados](#capítulo%208%20definição%20de%20comandos%20customizados)
  - 8.1 Comando de início do desenvolvimento totalmente automatizado (`full-auto-dev`)
  - 8.2 Comando de verificação de progresso (`check-progress`)
  - 8.3 Comando de retrospectiva (`retrospective`)

**Parte 4: Qualidade e Operação**

- [Capítulo 9: Framework de Gestão da Qualidade](#capítulo%209%20framework%20de%20gestão%20da%20qualidade)
  - 9.1 Review gates graduais
  - 9.2 Dimensões de revisão (R1 a R6)
  - 9.3 Tabela de critérios de qualidade
  - 9.4 KPIs por fase
- [Capítulo 10: Modo Headless e Integração CI/CD](#capítulo%2010%20modo%20headless%20e%20integração%20cicd)
  - 10.1 Fundamentos do modo headless
  - 10.2 Integração com GitHub Actions
- [Capítulo 11: Deploy e Observabilidade](#capítulo%2011%20deploy%20e%20observabilidade)
  - 11.1 Processo de deploy
  - 11.2 Design de observabilidade (*Observability*)
  - 11.3 Checklist de release em produção

**Parte 5: Materiais de Referência**

- [Capítulo 12: Solução de Problemas (*Troubleshooting*)](#capítulo%2012%20solução%20de%20problemas%20troubleshooting)
  - 12.1 Problemas comuns e soluções
  - 12.2 Diretrizes de gestão de custos
- [Capítulo 13: Boas Práticas e Precauções](#capítulo%2013%20boas%20práticas%20e%20precauções)
  - 13.1 Boas práticas
  - 13.2 Precauções e restrições
- [Capítulo 14: Tutorial Prático (Desenvolvendo um Aplicativo Web Quase Totalmente no Automático)](#capítulo%2014%20tutorial%20prático%20desenvolvendo%20um%20aplicativo%20web%20quase%20totalmente%20no%20automático)
  - 14.1 a 14.6 Passo a passo de desenvolvimento de um aplicativo web de gestão de tarefas

**Apêndices**

- [Apêndice A: Diagrama de Comunicação entre Agentes](#apêndice%20a%20diagrama%20de%20comunicação%20entre%20agentes)
- [Apêndice A: Diagrama de Comunicação entre Agentes](#apêndice%20a%20diagrama%20de%20comunicação%20entre%20agentes)
- [Apêndice B: Schema de Dados de Gestão de Progresso](#apêndice%20b%20schema%20de%20dados%20de%20gestão%20de%20progresso)
- [Apêndice C: Referência Rápida](#apêndice%20c%20referência%20rápida)

---

## Parte 1: Visão Geral

### Capítulo 1: Visão Geral e Filosofia Básica

#### 1.1 Objetivo Deste Manual

Este manual é um guia prático de procedimentos para automatizar quase totalmente o processo de desenvolvimento de software utilizando o Claude Code. "Quase totalmente automatizado" refere-se a uma abordagem na qual o trabalho humano (do usuário) restringe-se apenas às três atividades críticas abaixo, delegando todas as demais etapas ao Claude Code e ao seu conjunto de subagentes.

**Atividades sob responsabilidade do usuário (apenas 3):**

1. Apresentar a necessidade ou o conceito do software (o que deseja construir)
2. Tomar decisões importantes necessárias ao desenvolvimento do software (decisões em pontos de bifurcação)
3. Executar os testes finais de aceitação do software (validação e aprovação do produto concluído)

**Atividades sob responsabilidade do Claude Code (todo o restante):**

- Elaboração do plano de desenvolvimento (WBS/gráfico de Gantt), gestão de pessoal (IA), gestão de recursos e acompanhamento de progresso
- Criação da especificação (Ch1-2: Foundation e Requirements, escolhendo o formato entre ANMS/ANPS/ANGS), design de segurança e detalhamento da especificação (Ch3-6: Architecture, Specification, Test Strategy e Design Principles)
- Implementação de software, testes unitários de módulos, testes de integração, testes de sistema e testes de desempenho
- Monitoramento da curva de execução de testes e da `defect curve`
- Alocação adicional de recursos/pessoal (IA) em gargalos e áreas frágeis
- Revisão gradual de cada artefato (incluindo princípios de engenharia de software, concorrência e desempenho)
- Gestão de mudanças, gestão de riscos, verificação de licenças e gestão de registros de auditoria
- Geração de documentação de API e varreduras de segurança SAST/SCA
- Build de contêineres, configuração de IaC, deploy e smoke tests
- Verificação das configurações de observabilidade (logs, métricas e alertas)
- Quaisquer outras atividades executáveis por IA

#### 1.2 Arquitetura Geral

**Visão geral do desenvolvimento totalmente automatizado:**

```mermaid
flowchart TB
    subgraph Human["Usuário (Humano)"]
        H1["Apresentação do conceito"]
        H2["Decisões importantes"]
        H3["Testes de aceitação"]
    end

    subgraph ClaudeCode["Camada de Orquestração Claude Code"]
        Lead["Lead Agent<br/>Opus 4.6"]
        Plan["Subagente Plan"]
        Explore["Subagente Explore"]
    end

    subgraph AgentTeam["Camada de Execução Agent Teams"]
        SRS_Agent["srs-writer<br/>Criação de especificação"]
        Arch_Agent["architect<br/>Design"]
        Sec_Agent["security-reviewer<br/>Segurança"]
        Impl_Agent["implementer<br/>Implementação"]
        Test_Agent["test-engineer<br/>Testes"]
        Review_Agent["review-agent<br/>Revisão"]
        PM_Agent["progress-monitor<br/>Gestão de progresso"]
        Change_Agent["change-manager<br/>Gestão de mudanças"]
        Risk_Agent["risk-manager<br/>Gestão de riscos"]
        License_Agent["license-checker<br/>Licenças"]
        Koto_Agent["kotodama-kun<br/>Checagem de termos"]
    end

    subgraph Tools["Integração com Ferramentas Externas MCP"]
        Git["Git/GitHub"]
        Jira["Jira/Gestão de tarefas"]
        Docs["Google Docs"]
        Slack["Notificações Slack"]
    end

    H1 -->|"1 Entrada do conceito"| Lead
    Lead -->|"2 Solicita plano"| Plan
    Plan -->|"3 Solicita aprovação do plano"| H2
    H2 -->|"4 Aprovação ou ajustes"| Lead
    Lead -->|"5 Distribui tarefas"| AgentTeam
    SRS_Agent -->|"6 Cria especificação Ch1-2"| Arch_Agent
    Arch_Agent -->|"7 Detalha Ch3-6 e design"| Impl_Agent
    Sec_Agent -->|"8 Requisitos de segurança"| Impl_Agent
    Impl_Agent -->|"9 Submete código"| Test_Agent
    Test_Agent -->|"10 Resultados de testes"| Review_Agent
    Review_Agent -->|"11 Relatório de qualidade"| PM_Agent
    PM_Agent -->|"12 Relatório de progresso"| Lead
    Lead -->|"13 Relatório de conclusão"| H3
    AgentTeam -->|"14 Uso de ferramentas"| Tools
    Explore -->|"15 Investigação de codebase"| Lead
```

Este diagrama ilustra o fluxo de informações no desenvolvimento quase totalmente automatizado. O usuário atua apenas em três pontos — apresentação inicial do conceito (1), decisões importantes como aprovação do plano (3-4) e testes finais de aceitação (13) — enquanto o Lead Agent do Claude Code coordena todas as demais etapas.

#### 1.3 Principais Recursos do Claude Code como Pré-Requisito

| Recurso | Descrição | Cenário de uso |
| --- | --- | --- |
| Subagentes | Agentes filhos que executam tarefas especializadas em contextos independentes | Execução individual de tarefas de desenvolvimento |
| Agent Teams (experimental) | Múltiplos agentes trabalhando em paralelo com comunicação mútua | Desenvolvimento paralelo em larga escala |
| Subagente `Plan` | Agente integrado especializado na elaboração de planos | Criação de WBS e plano de desenvolvimento |
| Subagente `Explore` | Agente integrado especializado na investigação de bases de código | Compreensão de código existente |
| Modo Headless (`-p`) | Execução em lote sem interação | Integração CI/CD e pipelines de automação |
| `CLAUDE.md` | Arquivo de configuração na raiz do projeto | Definição de regras específicas do projeto |
| MCP (*Model Context Protocol*) | Integração com ferramentas e serviços externos | Integração com Git, Jira, Slack etc. |
| Checkpoints | Salvamento automático do estado do código e reversão | Experimentação segura |
| Git Worktree (`--worktree`) | Trabalho paralelo em branches independentes | Desenvolvimento paralelo por funcionalidade |
| Skills (`.claude/skills/`) | Pacotes reutilizáveis de conhecimento de domínio | Compartilhamento de know-how entre equipes |

> **Atenção:** o recurso Agent Teams é experimental e exige a definição da variável de ambiente `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1`. Sua estabilidade e especificações podem sofrer alterações futuras.

---

### Capítulo 2: Visão Geral das Fases de Desenvolvimento

#### 2.1 Definição dos Nomes das Fases

**Definição dos nomes das fases:**

| Nome da fase | Número | Significado | Nome de referência nas regras documentais |
| --- | :---: | --- | --- |
| `setup` | 0 | Setup e avaliação de processos | `phase-setup` |
| `planning` | 1 | Planejamento (entrevista e especificação) | `phase-planning` |
| `dependency-selection` | 2 | Seleção de dependências externas (condicional) | `phase-dependency-selection` |
| `design` | 3 | Design | `phase-design` |
| `implementation` | 4 | Implementação | `phase-implementation` |
| `testing` | 5 | Testes | `phase-testing` |
| `delivery` | 6 | Entrega | `phase-delivery` |
| `operation` | 7 | Operação e manutenção (condicional) | `phase-operation` |

A numeração serve apenas para conveniência sequencial; no campo `commissioned_by` das regras de gestão documental, referencia-se pelo nome da fase (`phase-{name}`).

**Condições de ativação das fases condicionais:**

| Fase | Condição de ativação | Condição de dispensa (*skip*) | Detalhes |
| --- | --- | --- | --- |
| `dependency-selection` | Integração com HW, integração com IA/LLM ou definição de requisitos de framework estiver ativa | Nenhuma dependência externa se enquadrar nos processos condicionais | Consulte §3.4 |
| `operation` | O serviço será operado em produção ou exigirá manutenção pós-release | Projeto do tipo entrega fechada (conclui-se ao entregar os artefatos) | Consulte §3.4 |

A seleção do formato de especificação (`ANMS`/`ANPS`/`ANGS`) também é realizada na fase `setup` (consulte §4.1).

#### 2.2 Fluxo das Fases de Desenvolvimento

**Fluxo das fases de desenvolvimento:**

```mermaid
flowchart TD
    subgraph Phase0["Fase 0: Avaliação de Processos"]
        P0A["IA: validação de user-order.md<br/>proposta de CLAUDE.md com idioma<br/>seleção do formato ANMS/ANPS/ANGS"]
        P0B["Usuário: confirmação e aprovação de CLAUDE.md<br/>idioma, processos condicionais e formato"]
        P0A -->|"Relato da avaliação"| P0B
    end

    subgraph Phase1["Fase 1: Planejamento"]
        P1A["Usuário: apresentação do conceito"]
        P1H["IA: entrevista estruturada<br/>incluindo identificação de dependências externas"]
        P1HU["Usuário: confirmação da entrevista"]
        P1B["IA: criação da especificação Ch1-2"]
        P1C["IA: revisão de Ch1-2 (R1)"]
        P1A -->|"Conceito"| P1H
        P1H -->|"Resultado da entrevista"| P1HU
        P1HU -->|"Confirmação OK"| P1B
        P1B -->|"Ch1-2 concluído"| P1C
    end

    subgraph Phase2["Fase 2: Seleção de Dependências Externas (Condicional)"]
        P2S1["IA: pesquisa de candidatos e avaliação técnica<br/>verificação de custos e licenças"]
        P2S2["Usuário: aprovação da seleção"]
        P2S3["IA: conclusão da requirement-spec"]
        P2S1 -->|"Avaliação concluída"| P2S2
        P2S2 -->|"Aprovado"| P2S3
    end

    subgraph Phase3["Fase 3: Design"]
        P3DA["IA: detalhamento da especificação Ch3-6"]
        P3DB["IA: design de segurança"]
        P3DC["IA: WBS e gestão de riscos"]
        P3DE["IA: OpenAPI e design de observabilidade"]
        P3DD["IA: revisão de design (R2/R4/R5)"]
        P3DA -->|"Design concluído"| P3DD
        P3DB -->|"Design concluído"| P3DD
        P3DC -->|"Design concluído"| P3DD
        P3DE -->|"Design concluído"| P3DD
    end

    subgraph Phase4["Fase 4: Implementação"]
        P4A["IA: implementação de código<br/>em paralelo com Git worktree"]
        P4B["IA: testes unitários"]
        P4C["IA: revisão de código (R2-R5)"]
        P4D["IA: SCA e varredura de segredos"]
        P4A -->|"Implementação concluída"| P4B
        P4B -->|"Testes aprovados"| P4C
        P4C -->|"PASS"| P4D
    end

    subgraph Phase5["Fase 5: Testes"]
        P5TA["IA: testes de integração"]
        P5TB["IA: testes de sistema"]
        P5TG["IA: testes de desempenho"]
        P5TC["IA: revisão de testes (R6)"]
        P5TA -->|"Integração OK"| P5TB
        P5TB -->|"Sistema OK"| P5TG
        P5TG -->|"Desempenho OK"| P5TC
    end

    subgraph Phase6["Fase 6: Entrega"]
        P6A["IA: revisão final (R1-R6)"]
        P6B["IA: deploy e smoke tests"]
        P6C["IA: relatório final"]
        P6D["Usuário: testes de aceitação"]
        P6A -->|"PASS final"| P6B
        P6B -->|"Deploy OK"| P6C
        P6C -->|"Entrega do relatório"| P6D
    end

    Phase0 -->|"Aprovação"| Phase1
    Phase1 -->|"R1 PASS"| Phase2
    Phase2 -->|"Seleção concluída"| Phase3
    Phase3 -->|"R2/R4/R5 PASS"| Phase4
    Phase4 -->|"Varreduras OK"| Phase5
    Phase5 -->|"R6 PASS"| Phase6

    subgraph Phase7["Fase 7: Operação e Manutenção (Condicional)"]
        P7A["IA: transição operacional e criação de runbook"]
        P7B["IA/Humano: monitoramento e resposta a incident"]
        P7C["IA: patches de manutenção e atualização de dependências"]
        P7D["IA: desativação do sistema e EOL"]
        P7A -->|"Início da operação"| P7B
        P7B -->|"Operação contínua"| P7C
        P7C -->|"Decisão de EOL"| P7D
    end

    Phase6 -->|"Aceitação concluída"| Phase7
    Phase6 -.->|"Projetos de entrega fechada<br/>encerram aqui"| End["Projeto Concluído"]
    Phase7 -->|"EOL concluído"| End
```

---

### Capítulo 3: Framework de Gestão de Processos

Este capítulo referencia ISO/IEC 12207, CMMI e PMBOK para organizar os processos aplicáveis conforme a natureza do projeto. **Consulte este capítulo antes de iniciar o projeto (na fase `setup`) para definir quais processos serão aplicados.**

#### 3.1 Visão Geral das Categorias de Processos

| Categoria | Descrição |
| --- | --- |
| **Obrigatório** | Executado em todos os projetos, independentemente de porte ou tipo |
| **Recomendado** | Executado em projetos de médio porte ou superior (referência: duração superior a 1 mês ou 3 ou mais módulos independentes) |
| **Condicional** | Executado somente quando atendidos os critérios de decisão definidos na seção 3.4 |

---

#### 3.2 Processos Obrigatórios (Comuns a Todos os Projetos)

##### 3.2.1 Gestão de Mudanças (*Change Management*)

**Normas de referência:** CMMI-CM, PMBOK Gestão da Integração, ISO/IEC 12207

Processo que controla todas as alterações de requisitos e design ocorridas após a aprovação da especificação.

**Fluxo de gestão de mudanças:**

```mermaid
flowchart LR
    CR["Recebimento da<br/>solicitação de mudança CR"]
    IA["Análise de impacto<br/>escopo, esforço e testes"]
    Review{"Decisão do<br/>usuário"}
    Impl["Implementação e<br/>atualização de testes"]
    Record["Registro da mudança<br/>atualização de log"]
    Reject["Rejeitada<br/>registro do motivo"]

    CR -->|"Recebida"| IA
    IA -->|"Análise concluída"| Review
    Review -->|"Aprovada"| Impl
    Review -->|"Rejeitada"| Reject
    Impl -->|"Concluída"| Record
```

**Agente responsável:** `change-manager` (consulte `agent-list.md`)

**Saída:** `project-records/change-requests/change-request-{NNN}-{YYYYMMDD}-{HHMMSS}.md` (ticket de solicitação de mudança)

**Atenção:** `change-request` trata apenas mudanças originadas pelo usuário. Mudanças técnicas originadas pela IA (correções de `defect`, melhorias de design, trocas de dependências) são gerenciadas via `defect` ou `decision`.

##### 3.2.2 Gestão de Riscos (*Risk Management*)

**Normas de referência:** CMMI-RSKM, PMBOK Gestão de Riscos

**Matriz de avaliação de riscos:**

| Probabilidade / Impacto | Low (1) | Medium (2) | High (3) |
| --- | --- | --- | --- |
| **High (3)** | 3 Observar | 6 Ação necessária | 9 Ação imediata |
| **Medium (2)** | 2 Aceitável | 4 Observar | 6 Ação necessária |
| **Low (1)** | 1 Aceitável | 2 Aceitável | 3 Observar |

Pontuações iguais ou superiores a 6 devem ser reportadas ao usuário pelo Lead Agent para aprovação das medidas de mitigação.

**Registro de riscos:** `project-records/risks/risk-register.md` (singleton em Markdown com `Common Block` + `Form Block` `risk:`)

O registro de riscos é mantido em formato Markdown sob gestão de `Common Block`. As informações agregadas das entradas individuais de risco (`risk-{NNN}-*.md`) são listadas em tabela no `Detail Block`. Consulte §7 e §9.5 de `document-rules` para detalhes.

**Agente responsável:** `risk-manager` (consulte `agent-list.md`)

##### 3.2.3 Gestão de Rastreabilidade

**Normas de referência:** CMMI-RD/TS, ISO/IEC 12207, AUTOSAR

Mantém a rastreabilidade bidirecional desde o ID do requisito até o ID do caso de teste. O `srs-writer` atribui os IDs de requisitos, o `architect` anota `(traces: FR-xxx)` nos cenários Gherkin do Ch4 da especificação, e o `test-engineer` atualiza a matriz durante a implementação dos testes.

**Matriz de rastreabilidade:** `project-records/traceability/traceability-matrix.md` (singleton em Markdown com `Common Block` + `Form Block` `traceability:`)

A matriz é gerenciada em formato Markdown sob controle de `Common Block`. O `Detail Block` contém a tabela de rastreabilidade (ID do Requisito / Requisito / Referência de Design / Implementação / IDs de Teste / Status). Consulte §7 e §9.9 de `document-rules` para detalhes.

##### 3.2.4 Gestão de Problemas (*Issue/Defect Management*)

**Norma de referência:** ISO/IEC 12207 Processo de Resolução de Problemas

**Transição de estados do ticket de `defect`:**

```mermaid
stateDiagram-v2
    [*] --> Open: Detecção de defect
    Open --> InAnalysis: Atribuição de responsável
    InAnalysis --> InFix: Causa raiz identificada
    InFix --> InRetest: Correção concluída
    InRetest --> Closed: Reteste aprovado
    InRetest --> InFix: Reteste reprovado
    Closed --> [*]
```

**Saída:** `project-records/defects/defect-{NNN}-{YYYYMMDD}-{HHMMSS}.md` (ticket de `defect` com `Common Block` + `Form Block` `defect:`): inclui passos de reprodução, severidade, causa raiz e medidas preventivas de recorrência. Registra `DEF-NNN` no campo `defect:id`.

##### 3.2.5 Gestão de Licenças

Rastreia as licenças das bibliotecas OSS utilizadas e verifica a compatibilidade.

| Tipo de licença | Uso comercial | Atribuição | Obrigação de abrir o código-fonte |
| --- | --- | --- | --- |
| MIT / BSD / Apache 2.0 | Permitido | Necessária | Nenhuma |
| LGPL | Permitido (apenas linkagem dinâmica) | Necessária | Parcial |
| GPL v2/v3 | Requer verificação | Necessária | Sim |
| AGPL | Requer verificação | Necessária | Sim (inclusive via rede) |

**Agente responsável:** `license-checker` (consulte `agent-list.md`). **Saída:** `project-records/licenses/license-report.md`.

##### 3.2.6 Gestão de Registros de Auditoria (*Audit Log Management*)

**Normas de referência:** ISO 27001, ISO/IEC 12207 Processo de Auditoria

**Itens registrados:** histórico de commits Git (registro de operações em arquivos), registros de aprovação do usuário para decisões importantes (`project-records/decisions/`) e registros de execução de varreduras de segurança e verificação de licenças.

**Formato do registro de decisão (`project-records/decisions/decision-{NNN}-{YYYYMMDD}-{HHMMSS}.md`):**

- Número da decisão, data, conteúdo decidido e contexto
- Alternativas consideradas e justificativa da escolha
- Registro da aprovação do usuário

##### 3.2.7 Gestão de Custos (*Token Cost Management*)

O agente `progress-monitor` acompanha o consumo de tokens de API e notifica o usuário ao atingir 80% do orçamento.

**Formato de acompanhamento de custos (`project-management/progress/cost-log.json`):**

```json
{
  "cost_log": [
    {
      "date": "2026-03-01",
      "phase": "design",
      "model": "claude-opus-4-6",
      "input_tokens": 125000,
      "output_tokens": 8500,
      "estimated_cost_usd": 2.34
    }
  ],
  "budget_usd": 100.0,
  "spent_usd": 2.34
}
```

##### 3.2.8 Varredura de Segurança SAST/SCA

**Normas de referência:** OWASP SAMM, NIST SP 800-218 (SSDF)

Integra ferramentas de análise estática (SAST) e varredura de vulnerabilidades em dependências (SCA) ao pipeline de CI/CD, complementando a revisão manual de segurança.

**Guia de seleção de ferramentas:**

| Categoria | Exemplos de ferramentas | Momento de execução |
| --- | --- | --- |
| SAST | CodeQL (integrado ao GitHub Actions), SonarQube | Merge de PR e conclusão da fase `implementation` |
| SCA | `npm audit`, `pip-audit`, OWASP Dependency-Check | Adição de dependências e conclusão da fase `implementation` |
| Varredura de segredos | `truffleHog`, `git-secrets` | Hook de pré-commit e conclusão da fase `implementation` |
| Varredura de contêineres | Trivy, Grype | Build de contêineres e fase `delivery` |

**Exemplo de integração do CodeQL no GitHub Actions:**

```yaml
- name: Initialize CodeQL
  uses: github/codeql-action/init@v3
  with:
    languages: javascript-typescript

- name: Run CodeQL Analysis
  uses: github/codeql-action/analyze@v3
```

**Responsável:** o agente `security-reviewer` consolida os resultados com a revisão manual e os registra em `project-records/security/security-scan-report-{NNN}-{YYYYMMDD}-{HHMMSS}.md` (com `Common Block` + `Form Block` `security-scan-report:`, diferenciando `sast`/`sca`/`dast`/`manual` em `scan_type`).

---

#### 3.3 Processos Recomendados (Projetos de Médio Porte ou Superior)

Referência para médio porte ou superior: duração de desenvolvimento acima de 1 mês ou 3 ou mais módulos independentes.

##### 3.3.1 Gestão de Releases

**Normas de referência:** ITIL, PMBOK

**Checklist de decisão de release (`project-management/release-checklist.md`):**

```markdown
- [ ] Todos os requisitos funcionais implementados (confronto com o Ch2 da especificação concluído)
- [ ] Taxa de aprovação de testes unitários >= 95%
- [ ] Taxa de aprovação de testes de integração = 100%
- [ ] Cobertura de código >= 80%
- [ ] Testes de desempenho: todas as metas numéricas de NFR atingidas
- [ ] Varreduras de segurança com zero achados Critical/High (incluindo SAST/SCA)
- [ ] Relatório de revisão com zero apontamentos Critical/High
- [ ] Relatório de licenças verificado
- [ ] Documentação de API (`openapi.yaml`) atualizada
- [ ] Build da imagem de contêiner e smoke tests concluídos
- [ ] Configurações de observabilidade (logs, métricas e alertas) verificadas
- [ ] Procedimento de rollback verificado
- [ ] Release notes elaboradas
```

##### 3.3.2 Gestão de Comunicação

**Norma de referência:** PMBOK Gestão das Comunicações

**Template para adição ao `CLAUDE.md`:**

```markdown
## Plano de Comunicação

- Diário: o `progress-monitor` atualiza `project-management/progress/daily-report.md`
- Ao concluir cada fase: o Lead Agent envia um relatório resumido ao usuário
- Em caso de anomalia (risco com pontuação >= 6 ou consumo de 80% do orçamento): notificar o usuário imediatamente
```

##### 3.3.3 Melhoria de Processos e Prevenção de Recorrência (CAR / OPF)

**Normas de referência:** CMMI-CAR, CMMI-OPF

Ao final de cada fase ou quando houver alta incidência de `defect`s, realiza-se uma retrospectiva refletindo as melhorias no `CLAUDE.md` e nas definições de agentes. Caso seja necessária alteração nas próprias regras documentais (`process-rules/`), exige-se aprovação do usuário. Consulte o comando `retrospective` no Capítulo 8, seção 8.3, para o modo de execução.

##### 3.3.4 Controle de Versão de Documentos

**Norma de referência:** ISO/IEC 12207 Processo de Documentação

- Convenção de nomenclatura: o documento vigente mantém o nome definido em `full-auto-dev-document-rules.md` §3. O versionamento segue os estados da §10 e os arquivos descontinuados seguem a §3.10.
- Documentos obsoletos são movidos para `old/` no mesmo diretório, registrando a data de descontinuação e o documento sucessor (consulte a regra do diretório `old/` em `document-rules` §3.10)

##### 3.3.5 Criação de Documentação e Manuais do Usuário

**Norma de referência:** ISO/IEC 26514 User Documentation

Em sistemas com usuários finais, elaborar os seguintes documentos na fase `delivery`:

- Manual do usuário (`docs/user-manual.md`): instruções de operação, FAQ e solução de problemas
- Referência de API (aproveitando `docs/api/openapi.yaml`)
- Guia do administrador (configuração e procedimentos operacionais para administradores)

##### 3.3.6 Treinamento e Transferência de Conhecimento

Quando houver necessidade de capacitar usuários finais ou a equipe de operações, elaborar o plano de treinamento e os materiais educativos na fase `delivery`.

##### 3.3.7 Gestão de Stakeholders

**Norma de referência:** PMBOK Gestão das Partes Interessadas

Em projetos de grande porte (com múltiplos stakeholders humanos envolvidos), criar o registro de stakeholders na fase `setup`, definindo nível de influência, nível de interesse e estratégia de comunicação de cada stakeholder.

##### 3.3.8 Versionamento de API e Compatibilidade Retroativa

Em sistemas que expõem APIs externas, definir na fase `design`:

- Estratégia de versionamento (caminho na URL vs. cabeçalho HTTP)
- Política de aviso de descontinuação (*deprecation*) e período de migração para mudanças disruptivas (*breaking changes*)
- Escopo de garantia de compatibilidade retroativa

---

#### 3.4 Critérios e Momentos de Decisão para Processos Condicionais

**Momento de decisão:** na fase `setup` (logo após a leitura de `user-order.md`), o Lead Agent realiza a avaliação e ativa os processos aplicáveis adicionando-os ao `CLAUDE.md`.

##### 3.4.1 Lista de Critérios de Decisão

| Processo | Condições para inclusão (basta atender a 1) | Momento de decisão |
| --- | --- | --- |
| **Pesquisa regulatória/legal** | • Trata dados pessoais<br>• Área médica ou de saúde<br>• Envolve finanças ou pagamentos<br>• Fornece serviços de telecomunicações<br>• Voltado ao mercado da UE<br>• Sistema público ou governamental | Fase `setup`, **antes** da criação da especificação<br>(decisão prioritária) |
| **Pesquisa de patentes** | • Implementação própria de algoritmos/métodos inovadores<br>• Incorporação de modelos de IA<br>• Nova lógica de negócios em finanças ou e-commerce<br>• Venda ou oferta comercial a terceiros | Fase `design`, **antes** do início do design<br>(na seleção de algoritmos) |
| **Pesquisa de tendências tecnológicas** | • Duração de desenvolvimento >= 6 meses<br>• Último release de biblioteca prevista há mais de 1 ano<br>• Domínios de rápida evolução (IA/ML, cloud-native etc.)<br>• EOL de dependência principal previsto durante o projeto | Fase `setup`, na seleção da stack tecnológica<br>(reavaliado no início de cada fase em projetos longos) |
| **Segurança funcional (HARA/FMEA/FTA)** | • Impacto direto na vida ou integridade física (equipamentos médicos, automotivos, industriais)<br>• Exigência de conformidade com IEC 61508 / ISO 26262 / IEC 62304 etc.<br>• Impacto grave em infraestrutura crítica<br>• Risco de perda patrimonial severa em sistemas financeiros críticos | Fase `setup`, na apresentação do conceito<br>(**decisão de máxima prioridade**; requisitos de segurança definidos antes da especificação) |
| **Acessibilidade (WCAG 2.1)** | • Aplicação web<br>• Voltado ao mercado da UE (diretiva EAA em vigor integral desde junho de 2025)<br>• Sistema público ou governamental<br>• Público de usuários diversificado | Fase `setup`, **antes** da criação da especificação<br>(incluir como NFR no Ch2 da especificação) |
| **Integração com HW** | • Sistema embarcado ou IoT<br>• Controle de dispositivos físicos<br>• Execução em hardware dedicado<br>• Uso de protótipos de HW ou placas de desenvolvimento<br>• Comunicação com sensores ou atuadores | Fase `setup`, **antes** da criação da especificação<br>(incluir requisitos de HW nos NFRs; disponibilidade de HW dita o cronograma) |
| **Integração com IA/LLM** | • Incorporação de IA/LLM como funcionalidade do aplicativo<br>• Necessidade de engenharia de prompts<br>• Uso de inferências de modelos na lógica de negócios<br>• Comparação e seleção entre múltiplos provedores de IA | Fase `setup`, **antes** da criação da especificação<br>(estrutura de custos e capacidades do modelo definem a arquitetura) |
| **Definição de requisitos de framework** | • Uso de framework com I/F não padronizada<br>• Restrições específicas do framework impactam fortemente a arquitetura<br>• Previsão futura de substituição do framework<br>• Risco de EOL ou alteração de licença do framework | Fase `setup`, na seleção da stack tecnológica<br>(para frameworks com I/F padrão, basta o registro de `decision`) |
| **Gestão de processo produtivo de HW** | • Integração com HW com produção em massa<br>• Necessidade de gestão da cadeia de suprimentos<br>• Necessidade de inspeção de recebimento e controle de lotes | Fase `setup`<br>(avaliação adicional quando integração com HW está ativa) |
| **Internacionalização/localização do produto (`i18n`/`l10n`)** | • Suporte multilíngue é requisito do produto<br>• Suporte a idiomas RTL (direita para a esquerda)<br>• Localização de formatos de data/hora, moeda e números | Fase `setup`<br>(incluir como NFR no Ch2 da especificação) |
| **Obtenção de certificações** | • Necessidade de certificação oficial (CE, FCC, certificação médica etc.)<br>• Elaboração de dossiês para organismos certificadores<br>• Gestão de mudanças pós-certificação (gatilhos de recertificação) | Fase `setup`<br>(avaliado em conjunto com pesquisa regulatória) |
| **Operação e manutenção** | • Operação do serviço em ambiente de produção<br>• Necessidade de correções de `defect` e patches pós-release<br>• Garantia de SLA (disponibilidade e tempo de resposta) | Fase `setup`<br>(decisão de ativação da fase `operation`) |

##### 3.4.2 Processo de Avaliação na Fase `setup`

Na fase `setup` do comando `full-auto-dev`, o Lead Agent avalia automaticamente os itens abaixo (consulte Capítulo 8, seção 8.1):

1. **Segurança funcional:** se aplicável, **solicitar confirmação imediata ao usuário** e definir os requisitos de segurança antes da criação da especificação. Criar `project-records/safety/` e incluir na fase `design` a HARA (obrigatória), a FMEA (após definição do Ch3) e a FTA (quando houver `hazard` de alto risco). Para detalhes dos métodos e critérios de adoção, consulte a seção §7 da [Taxonomia de Termos de Defeitos](defect-taxonomy.md).
2. **Pesquisa regulatória/legal:** se aplicável, adicionar ao `CLAUDE.md`, incluir requisitos regulatórios nos requisitos não funcionais do Ch2 e registrar a análise em `project-records/legal/` conforme o tipo `legal-review`.
3. **Pesquisa de patentes:** se aplicável, incluir a tarefa de pesquisa de patentes na WBS antes do início da fase `design`. Registrar em `project-records/legal/legal-review-{NNN}-{YYYYMMDD}-{HHMMSS}.md`.
4. **Pesquisa de tendências tecnológicas:** se aplicável, adicionar etapa de verificação de tendências tecnológicas na WBS no início de cada fase. Criar `docs/tech-watch.md`.
5. **Acessibilidade:** se aplicável, incluir requisito de conformidade WCAG 2.1 AA nos NFRs do Ch2 da especificação e nos critérios de checagem R1 do `review-agent`.
6. **Integração com HW:** se aplicável, adicionar ao `CLAUDE.md` e incluir requisitos de HW na entrevista da fase `planning`. Executar avaliação e seleção de dependências externas na fase `dependency-selection`, concluir os Ch3-6 de `docs/hardware/hw-requirement-spec.md` na fase `design` e incluir o design da camada HW Adapter no Ch3 da SW Spec. Incluir testes de integração HW-SW na fase `testing`.
7. **Integração com IA/LLM:** se aplicável, adicionar ao `CLAUDE.md` e incluir requisitos de IA (capacidade, custo, latência) na entrevista da fase `planning`. Executar avaliação e seleção de dependências externas na fase `dependency-selection`, concluir os Ch3-6 de `docs/ai/ai-requirement-spec.md` na fase `design` e incluir o design da camada AI Adapter no Ch3 da SW Spec.
8. **Definição de requisitos de framework:** se aplicável, adicionar ao `CLAUDE.md`, executar avaliação e seleção na fase `dependency-selection` e concluir os Ch3-6 de `docs/framework/framework-requirement-spec.md` na fase `design`. Para frameworks com I/F padrão, basta registrar o motivo da escolha em `project-records/decisions/`.
9. **Gestão de processo produtivo de HW:** incluir quando integração com HW estiver ativa com produção em massa. Adicionar gestão de cadeia de suprimentos e inspeção de recebimento na WBS.
10. **Internacionalização/localização do produto (`i18n`/`l10n`):** se aplicável, incluir requisitos de `i18n` nos NFRs do Ch2 da especificação e incluir o design de catálogos de mensagens na fase `design`.
11. **Obtenção de certificações:** além da pesquisa regulatória, incluir na WBS a preparação de documentos exigidos e o atendimento ao organismo certificador. Criar `project-records/legal/certification/`.
12. **Operação e manutenção:** ativar a fase `operation` em caso de operação em produção. Incluir RPO/RTO, estratégia de backup e estrutura de monitoramento na fase `design`.

---

## Parte 2: Detalhamento das Fases

### Capítulo 4: Workflow de Desenvolvimento

#### 4.1 Fase `setup`: Avaliação de Processos Condicionais (Obrigatória)

A fase `setup` é o **primeiro passo** do desenvolvimento totalmente automatizado e deve ser executada obrigatoriamente antes da elaboração da especificação.

Como **validação de `user-order.md`**, verifica-se o preenchimento dos itens obrigatórios abaixo:

- O que deseja construir (*What*) e por quê (*Why*)

"Outras preferências" é opcional, mas deve ser considerado na validação quando preenchido. Havendo itens ausentes, complementá-los em diálogo com o usuário antes de prosseguir.

Após a validação, propor o **`CLAUDE.md`** com base em `user-order.md` (stack tecnológica, convenções de código, diretrizes de segurança, estratégia de branches, **configurações de idioma** e **formato de especificação**).

**Seleção do formato de especificação:**

Selecionar o formato de especificação conforme o porte do projeto:

| Nível | Sigla | Nome Oficial | Critério de decisão |
| :---: | --- | --- | --- |
| 1 | `ANMS` | AI-Native Minimal Spec | O projeto inteiro cabe em 1 janela de contexto |
| 2 | `ANPS` | AI-Native Plural Spec | Não cabe em 1 janela, mas dispensa GraphDB |
| 3 | `ANGS` | AI-Native Graph Spec | Grande porte (uso de GraphDB) |

Registrar o resultado na seção "Seleção do Formato de Especificação" do `CLAUDE.md`.

**Configurações de idioma:**

- **Idioma principal do projeto** (ISO 639-1): idioma padrão de todos os documentos e prompts de agentes
- **Idiomas de tradução** (opcional): lista de idiomas para os quais gerar versões traduzidas (vazio = projeto monolíngue)

Após a aprovação do usuário, criar o `CLAUDE.md` e avaliar a necessidade dos processos condicionais segundo os critérios da seção 3.4 do Capítulo 3.

Relatar o resultado da avaliação ao usuário e solicitar confirmação quanto à ativação dos processos adicionais. Após a confirmação, atualizar a seção de processos condicionais no `CLAUDE.md` e avançar para a fase `planning`.

#### 4.2 Fase `planning`: Planejamento — Da Entrevista à Criação dos Ch1-2 da Especificação

##### 4.2.1 Ação do Usuário: Apresentação do Conceito

O usuário descreve o conceito em `user-order.md` respondendo a três perguntas.

**Estrutura de `user-order.md` (formato de 3 perguntas):**

- **O que você quer construir?** (obrigatório) — descrever livremente o produto ou objetivo desejado
- **Por quê?** (obrigatório) — contexto, problema e motivação
- **Outras preferências** (opcional) — forma de disponibilização (web, mobile etc.), integrações, público-alvo etc.

Detalhes como nome do projeto, stack tecnológica e requisitos de qualidade são propostos pela IA no `CLAUDE.md` durante a fase `setup`. O usuário precisa concentrar-se apenas em "o que quer construir".

##### 4.2.2 Ação da IA: Entrevista Estruturada

As três respostas de `user-order.md` não bastam para redigir uma especificação. A IA conduz uma entrevista estruturada com o usuário para aprofundar os requisitos.

**Dimensões da entrevista:**

| Dimensão | O que a IA pergunta | Objetivo |
| --- | --- | --- |
| Aprofundamento de domínio | "O que significa o termo X?" / "Quem são os usuários?" | Estabelecer glossário (*Glossary*) e personas |
| Fronteiras de escopo | "O item X está incluído ou fora de escopo?" | Clarificar o *In/Out* de escopo |
| Casos de borda (*edge cases*) | "O que deve ocorrer no cenário X?" | Descobrir fluxos de exceção |
| Prioridade | "O que entra no MVP? O que pode ficar para depois?" | Priorização de requisitos |
| Restrições | "Quais são as restrições de orçamento, prazo e tecnologia?" | Levantar restrições (*Constraints*) |
| Compromissos aceitos | "Em quais pontos a perfeição não é necessária?" | Explicitar limitações (*Limitations*) |
| Requisitos não funcionais | "Qual a carga esperada? Qual o nível de segurança?" | Concretizar NFRs |
| Identificação de dependências externas | "Haverá uso de HW, IA ou frameworks especiais? Até onde vamos desenvolver internamente?" | Clarificar a fronteira entre domínio (original) e camada Framework (dependência externa), subsidiando a decisão sobre processos condicionais (HW, IA/LLM, framework) |
| **Identificação da fronteira de domínio** | "Qual é a lógica central específica deste projeto?" / "Esta teoria/algoritmo pertence ao seu domínio ou é apenas uma biblioteca externa?" / "Onde está a fronteira entre regras de negócio e preocupações técnicas?" | **Entrada para a classificação de camadas da Clean Architecture.** Um mesmo conceito (ex.: teoria de controle vetorial) pode estar na camada Domain em um projeto e na camada Framework em outro. Errar essa fronteira inverte dependências e colapsa a arquitetura; exige modelagem rigorosa e classificação precisa |

**Regras da entrevista:**

- A IA não deve fazer muitas perguntas de uma só vez (limite de 3 a 5 perguntas por rodada)
- Avançar resumindo e confirmando as respostas do usuário
- Encerrar quando o usuário considerar suficiente
- Registrar o resultado de forma estruturada em `project-management/interview-record.md`

##### 4.2.3 Ação do Usuário: Confirmação do Registro de Entrevista

Apresentar ao usuário o registro de entrevista elaborado pela IA para confirmar:

- Se a intenção foi compreendida corretamente
- Se há omissões de aspectos importantes
- Se as prioridades estão corretas

Após a confirmação, avançar para a apresentação de mocks/amostras conforme necessário.

##### 4.2.4 Ação da IA: Apresentação de Mock / Amostra / PoC (Recomendado)

Palavras isoladas nem sempre permitem ao usuário visualizar o resultado. Especialmente em projetos com interface gráfica, é indispensável criar mocks ou amostras com base na entrevista e iterar com o feedback do usuário.

**Tipos de artefatos de demonstração (selecionar conforme o projeto):**

| Tipo | Finalidade | Exemplos |
| --- | --- | --- |
| Mock de UI / Wireframe | Confirmar estrutura de telas e fluxo operacional | Diagrama Mermaid, mock HTML, desenho ASCII |
| Amostra de modelo de dados | Confirmar relacionamentos entre entidades | Diagrama ER, JSON de exemplo |
| Amostra de API | Confirmar interfaces (I/F) | Trecho OpenAPI, exemplos `cURL` |
| Código de PoC | Validar viabilidade técnica | Protótipo da funcionalidade central |
| Mapa de histórias de usuário | Confirmar visão geral de funcionalidades e prioridades | Diagrama Mermaid |

**Regras de iteração:**

1. A IA cria o mock ou amostra com base no resultado da entrevista
2. Apresenta ao usuário e solicita feedback ("Corresponde ao que você imaginou?", "O que está diferente?")
3. Incorpora o feedback e ajusta o artefato
4. Avança para a redação da especificação quando o usuário aprovar ("está como imaginei")
5. Registra o mock ou amostra como material de referência em `interview-record.md`

**Condição de dispensa:** projetos sem UI (ferramentas CLI, processamento em lote, bibliotecas) não necessitam de mock de UI, mas amostras de API ou de modelo de dados continuam válidas.

##### 4.2.5 Ação da IA: Geração Automática dos Ch1-2 da Especificação

Criar os Ch1-2 da especificação usando `interview-record.md` e `user-order.md` como entradas.

```bash
claude "Leia user-order.md e inicie o desenvolvimento quase totalmente automatizado.
Primeiro, conduza a entrevista estruturada.
Após concluir a entrevista, consulte process-rules/spec-template.md e
crie a especificação (Ch1-2: Foundation e Requirements) em docs/spec/ (seguindo o formato ANMS/ANPS/ANGS escolhido na fase setup).
Em seguida, execute a revisão sob a dimensão R1 com o review-agent;
após o PASS, apresente um resumo da especificação e destaque quaisquer pontos que exijam decisões importantes."
```

##### 4.2.6 Ponto de Decisão do Usuário: Aprovação da Especificação

- Os requisitos funcionais estão completos e sem excessos?
- Os requisitos não funcionais são adequados (desempenho, segurança e acessibilidade)?
- A priorização está correta?

#### 4.3 Fase `dependency-selection`: Seleção de Dependências Externas — Avaliação, Seleção e Aquisição (Condicional)

Executada quando qualquer um dos processos de integração com HW, integração com IA/LLM ou definição de requisitos de framework estiver ativo. Se todos estiverem inativos, pular diretamente para a fase `design`.

Executar os passos abaixo para cada dependência externa identificada na entrevista da fase `planning`.

##### 4.3.1 Processo de Avaliação e Seleção

```bash
claude "Com base nos resultados da entrevista, conduza a avaliação e seleção de dependências externas:
1. Extraia do registro de entrevista os requisitos para dependências externas e crie um rascunho da requirement-spec (Ch1 Objetivo e Ch2 Requisitos)
2. Pesquise produtos, serviços e bibliotecas candidatos que atendam às condições e elabore a lista de candidatos
3. Realize avaliação técnica dos candidatos (matriz comparativa funcional, resultados de PoC/benchmark)
4. Faça a análise de custos (custo inicial, custo operacional, TCO)
5. Verifique a compatibilidade de licenças (usando o agente license-checker)
6. Apresente os resultados da avaliação ao usuário e solicite aprovação da seleção
7. Após aprovação, complete os Ch3-6 da requirement-spec (definição de I/F, restrições, estratégia de substituição e outros)
8. Caso haja necessidade de aquisição, verifique o cronograma de disponibilidade e reflita-o na WBS"
```

##### 4.3.2 Artefatos

| Artefato | Descrição | Local de armazenamento |
| --- | --- | --- |
| `requirement-spec` (HW/IA/Framework) | Especificação de requisitos baseada no template `external-dependency-spec` | `docs/hardware/`, `docs/ai/`, `docs/framework/` |
| Registro de `decision` da seleção | Comparativo de candidatos, matriz de avaliação e justificativa | `project-records/decisions/` |
| Revisão de licenças | Verificação de compatibilidade de licenças das dependências | `project-records/licenses/` |
| Cronograma de disponibilidade | Lead time de aquisição e data prevista de disponibilização | Refletido na WBS |

##### 4.3.3 Ponto de Decisão do Usuário: Aprovação da Seleção

Apresentar ao usuário as informações abaixo para obter aprovação:

- Lista de candidatos e matriz de avaliação
- Candidato recomendado e justificativa
- Comparativo de custos (TCO)
- Riscos (*vendor lock-in*, EOL, mudança de licença)
- Substituibilidade (grau de abstração via DIP)

**Nunca confirmar a seleção de uma dependência externa sem aprovação do usuário.** Decisões ligadas a custo e *vendor lock-in* enquadram-se nos "Critérios para Decisões Importantes" do `CLAUDE.md`.

##### 4.3.4 Nova Seleção via Solicitação de Mudança (CR)

Caso seja necessário trocar uma dependência externa após a aprovação da especificação (descontinuação de modelo, fim de fabricação de HW, alteração de licença etc.), emitir uma CR via `change-manager` e retornar a esta fase para nova seleção, com `impact_level=high` (aprovação obrigatória do usuário).

#### 4.4 Fase `design`: Design — Detalhamento dos Ch3-6 da Especificação, Segurança e WBS

Assim que os Ch1-2 da especificação forem aprovados, iniciar automaticamente a fase de design.

**Subfase crítica: Classificação de Camadas (pré-requisito para a criação do Ch3)**

Antes de detalhar o Ch3 (*Architecture*), utilizar o resultado da entrevista da fase `planning` (especialmente a "Identificação da fronteira de domínio") para classificar explicitamente todos os componentes do projeto nas 4 camadas da Clean Architecture (`Entity` / `Use Case` / `Adapter` / `Framework`). Essa classificação fundamenta os diagramas de componentes e dependências do Ch3.

Critérios de classificação:

- **Entity (Domínio):** lógica central e regras de negócio exclusivas do projeto; sem dependências externas
- **Use Case:** orquestração das regras de negócio; regras específicas da aplicação que operam as `Entity`s
- **Adapter:** interface de acoplamento com o exterior; converte a linguagem do domínio para a linguagem externa
- **Framework:** UI, banco de dados, APIs externas e bibliotecas; deve ser substituível

Atenção: um mesmo conceito (ex.: teoria de controle vetorial) pode pertencer à camada `Entity` em um projeto e à camada `Framework` em outro. O critério é: "Para o propósito deste projeto, este conceito é essência ou meio?"

```bash
claude "Os Ch1-2 da especificação foram aprovados. Execute os itens abaixo em paralelo:
1. Detalhe o Ch3 (Architecture) da especificação em docs/spec/ (realize previamente a classificação de camadas e explicite a divisão em 4 camadas dos componentes no início do Ch3)
2. Detalhe o Ch4 (Specification) em docs/spec/ utilizando Gherkin
3. Defina o Ch5 (Test Strategy) em docs/spec/
4. Configure o Ch6 (Design Principles Compliance) em docs/spec/
5. Gere a especificação OpenAPI 3.0 em docs/api/openapi.yaml
6. Crie o design de segurança em docs/security/
7. Crie o design de observabilidade em docs/observability/observability-design.md
8. Crie a WBS e o gráfico de Gantt em project-management/progress/wbs.md
9. Crie o registro de riscos com o risk-manager
10. [Se integração com HW estiver ativa] Crie docs/hardware/hw-requirement-spec.md e inclua o design da camada HW Adapter no Ch3 da SW Spec
11. [Se integração com IA/LLM estiver ativa] Crie docs/ai/ai-requirement-spec.md e inclua o design da camada AI Adapter no Ch3 da SW Spec, definindo templates de prompt, schemas de entrada/saída e restrições de custo
12. [Se definição de requisitos de framework estiver ativa] Crie docs/framework/framework-requirement-spec.md e inclua o design da camada Adapter no Ch3 da SW Spec
13. [Se segurança funcional estiver ativa] Execute em sequência (detalhes em defect-taxonomy.md §7):
    a. Execute a HARA e registre lista de hazards, safety goals e atribuição ASIL/SIL em project-records/safety/safety-analysis-{NNN}-{YYYYMMDD}-{HHMMSS}.md (ANTES de detalhar o Ch3)
    b. Adicione os safety requirements aos NFRs do Ch2 de spec-foundation
    c. Após definir o Ch3, execute a FMEA e registre em project-records/safety/safety-analysis-{NNN}-{YYYYMMDD}-{HHMMSS}.md
    d. Havendo hazards de ASIL C ou superior (SIL 3 ou superior), execute a FTA e registre em project-records/safety/safety-analysis-{NNN}-{YYYYMMDD}-{HHMMSS}.md
14. Execute a revisão de design sob as dimensões R2/R4/R5 com o review-agent e avance somente após PASS
Ao concluir, apresente o resumo do design e da WBS."
```

**Exemplo de saída de WBS (`Mermaid gantt`):**

```mermaid
gantt
    title Cronograma de Desenvolvimento
    dateFormat  YYYY-MM-DD
    axisFormat  %m/%d

    section Fase0_Avaliacao
    Validacao de user-order.md        : done, p0a, 2026-03-01, 1d
    Proposta e aprovacao CLAUDE.md    : done, p0a2, after p0a, 1d
    Avaliacao processos condicionais  : done, p0b, after p0a2, 1d

    section Fase1_Planejamento
    Criacao especificacao Ch1-2       : done, p1b, after p0b, 2d
    Revisao Ch1-2 (R1)                : done, p1c, after p1b, 1d
    Aprovacao da especificacao        : milestone, p1d, after p1c, 0d

    section Fase2_Selecao
    Avaliacao e selecao dependencias  : p2s, after p1d, 2d
    Aprovacao da selecao              : milestone, p2m, after p2s, 0d

    section Fase3_Design
    Detalhamento especificacao Ch3-6  : p3a, after p2m, 3d
    Geracao especificacao OpenAPI     : p3e, after p2m, 2d
    Design de seguranca               : p3b, after p2m, 2d
    Design de observabilidade         : p3f, after p2m, 1d
    WBS e gestao de riscos            : p3c, after p2m, 1d
    Revisao de design (R2/R4/R5)      : p3d, after p3a, 1d

    section Fase4_Implementacao
    Implementacao modulo A            : p4a, after p3d, 5d
    Implementacao modulo B            : p4b, after p3d, 4d
    Testes unitarios                  : p4c, after p4a, 3d
    Revisao de codigo (R2-R5)         : p4d, after p4c, 2d
    SCA e varredura de segredos       : p4e, after p4d, 1d

    section Fase5_Testes
    Testes de integracao              : p5a, after p4e, 3d
    Testes de sistema                 : p5b, after p5a, 2d
    Testes de desempenho              : p5g, after p5b, 1d
    Revisao de testes (R6)            : p5c, after p5g, 1d

    section Fase6_Entrega
    Revisao final (R1-R6)             : p6a, after p5c, 1d
    Build de conteiner e deploy       : p6b, after p6a, 1d
    Criacao do relatorio final        : p6c, after p6b, 1d
    Testes de aceitacao               : milestone, p6d, after p6c, 0d
```

#### 4.5 Fase `implementation`: Implementação — Desenvolvimento Paralelo e Testes

##### 4.5.1 Estratégia de Branches Git

Na implementação paralela com Agent Teams, siga rigorosamente a estratégia de branches abaixo para evitar conflitos.

**Fluxo da estratégia de branches:**

```mermaid
flowchart TD
    main["main<br/>(Produção - commit direto proibido)"]
    develop["develop<br/>(Branch de integração)"]
    fa["feature/auth-module<br/>(Responsável: Agente A)"]
    fb["feature/dashboard-module<br/>(Responsável: Agente B)"]
    fix["fix/DEF-001-login-error<br/>(Correção de defect)"]
    release["release/v1.0.0<br/>(Preparação de release)"]

    main -->|"Ramificação"| develop
    develop -->|"Ramificação"| fa
    develop -->|"Ramificação"| fb
    develop -->|"Ramificação"| fix
    fa -->|"Merge via PR após PASS"| develop
    fb -->|"Merge via PR após PASS"| develop
    fix -->|"Merge via PR após PASS"| develop
    develop -->|"Ramificação"| release
    release -->|"Merge"| main
```

- Cada agente de implementação trabalha em sua própria branch `feature/` dedicada
- O merge em `develop` é permitido somente após `PASS` do `review-agent`
- O merge em `main` ocorre via branch `release/`, após a conclusão dos testes de aceitação

##### 4.5.2 Implementação Paralela com Agent Teams

```bash
claude "Com base na especificação, inicie a implementação paralela com Agent Teams.
O Implementation Agent implementa o código sob src/ (cada agente utilizando sua própria branch dedicada via Git worktree),
o Test Agent cria e executa testes sob tests/,
o Review Agent conduz a revisão de código (dimensões R2/R3/R4/R5) e
o PM Agent acompanha o progresso.
Cada agente deve concentrar-se nos módulos atribuídos na especificação,
separando diretórios de responsabilidade para evitar conflitos de arquivos.
[Se integração com HW estiver ativa] Implemente a camada Adapter em src/adapters/hw/ conforme a definição de I/F do Ch3 de hw-requirement-spec.md; caso o HW ainda não tenha chegado, utilize mocks ou simuladores.
[Se integração com IA/LLM estiver ativa] Implemente a camada AI Adapter em src/adapters/ai/ conforme a definição de I/F do Ch3 de ai-requirement-spec.md; aloque os templates de prompt em src/prompts/.
[Se definição de requisitos de framework estiver ativa] Implemente a camada Adapter correspondente conforme a definição de I/F do Ch3 de framework-requirement-spec.md."
```

##### 4.5.3 Desenvolvimento Paralelo com Git Worktree

```bash
# Terminal 1: Módulo A (branch feature/auth-module)
claude --worktree -p "Implemente o Módulo A (módulo de autenticação) conforme a especificação.
Trabalhe na branch feature/auth-module e, ao concluir, abra um PR para develop"

# Terminal 2: Módulo B (branch feature/dashboard-module)
claude --worktree -p "Implemente o Módulo B (dashboard) conforme a especificação.
Trabalhe na branch feature/dashboard-module e, ao concluir, abra um PR para develop"
```

#### 4.6 Fase `testing`: Testes — Testes de Integração, Testes de Desempenho e Monitoramento de Qualidade

##### 4.6.1 Execução Automática de Testes

```bash
claude "A implementação de todos os módulos foi concluída. Execute os passos abaixo:
1. Crie e execute os testes de integração
2. Crie e execute testes de sistema (nível de API e nível E2E) dentro do possível
3. Testes de desempenho: execute cenários k6 com base nas metas numéricas de NFR do Ch2 da especificação (tempo de resposta, conexões simultâneas etc.)
3a. [Se integração com HW estiver ativa] Testes de integração HW-SW: execute testes em dispositivo real conforme a definição de I/F do Ch3 de hw-requirement-spec.md e verifique a disponibilidade e configuração das ferramentas de teste
3b. [Se integração com IA/LLM estiver ativa] Testes de integração de IA: execute testes de integração da camada Adapter conforme o Ch3 de ai-requirement-spec.md, validando se precisão, latência e custo do modelo atendem aos requisitos
3c. [Se definição de requisitos de framework estiver ativa] Testes de integração de framework: execute testes de integração da camada Adapter conforme o Ch3 de framework-requirement-spec.md
4. Atualize a curva de execução de testes e a defect curve
5. Execute a revisão do código de testes (dimensão R6) com o review-agent
6. Gere o relatório de cobertura
7. Avalie se os critérios de qualidade foram atendidos
8. Caso haja problemas, tente a correção automática e reporte problemas graves ao usuário"
```

##### 4.6.2 Execução de Testes de Desempenho

Validar por meio de testes de carga reais as metas numéricas definidas nos requisitos não funcionais (NFR).

**Exemplo de cenário de teste de desempenho em k6 (`tests/performance/load-test.js`):**

```javascript
import http from "k6/http";
import { check, sleep } from "k6";

export const options = {
  // Especificação Ch2 NFR-002: resposta em até 200ms com 100 usuários simultâneos
  stages: [
    { duration: "30s", target: 50 },
    { duration: "1m", target: 100 },
    { duration: "30s", target: 0 },
  ],
  thresholds: {
    http_req_duration: ["p(95)<200"], // NFR-002: P95 abaixo de 200ms
    http_req_failed: ["rate<0.01"], // Taxa de erro inferior a 1%
  },
};

export default function () {
  const res = http.get("http://localhost:3000/api/tasks");
  check(res, { "status was 200": (r) => r.status === 200 });
  sleep(1);
}
```

**Registro dos resultados do teste de desempenho (`project-records/performance/performance-report-{NNN}-{YYYYMMDD}-{HHMMSS}.md`):**

- Tabela comparativa entre ID do NFR, meta e valor medido
- Veredito `PASS`/`FAIL`
- Identificação de gargalos (em caso de `FAIL`)

##### 4.6.3 Monitoramento Automático da Curva de Execução de Testes

**Formato de dados da curva de execução de testes (`test-progress.json`):**

```json
{
  "test_progress": [
    {
      "date": "2026-03-05",
      "planned": 50,
      "executed": 12,
      "passed": 10,
      "failed": 2
    },
    {
      "date": "2026-03-06",
      "planned": 50,
      "executed": 28,
      "passed": 25,
      "failed": 3
    },
    {
      "date": "2026-03-07",
      "planned": 50,
      "executed": 45,
      "passed": 42,
      "failed": 3
    },
    {
      "date": "2026-03-08",
      "planned": 50,
      "executed": 50,
      "passed": 48,
      "failed": 2
    }
  ]
}
```

**Visualização da curva de execução de testes (Mermaid):**

```mermaid
xychart-beta
    title "Curva de Execução de Testes"
    x-axis ["03/05", "03/06", "03/07", "03/08"]
    y-axis "Número de testes" 0 --> 55
    bar [50, 50, 50, 50]
    line [12, 28, 45, 50]
```

##### 4.6.4 Monitoramento Automático da `defect curve`

**Formato de dados da `defect curve` (`defect-curve.json`):**

```json
{
  "defect_curve": [
    { "date": "2026-03-05", "found_cumulative": 5, "fixed_cumulative": 2 },
    { "date": "2026-03-06", "found_cumulative": 12, "fixed_cumulative": 8 },
    { "date": "2026-03-07", "found_cumulative": 15, "fixed_cumulative": 13 },
    { "date": "2026-03-08", "found_cumulative": 16, "fixed_cumulative": 16 }
  ]
}
```

**Visualização da `defect curve` (Mermaid):**

```mermaid
xychart-beta
    title "defect curve (Acumulado Encontrados / Corrigidos)"
    x-axis ["03/05", "03/06", "03/07", "03/08"]
    y-axis "Quantidade de defects (acumulado)" 0 --> 20
    line [5, 12, 15, 16]
    line [2, 8, 13, 16]
```

##### 4.6.5 Alocação Automática de Recursos Adicionais em Gargalos

Quando o PM Agent detecta uma anomalia, o Lead Agent executa automaticamente as ações abaixo:

1. Identifica a área problemática (em qual módulo ou funcionalidade os `defect`s estão concentrados)
2. Aciona subagentes adicionais concentrados na área problemática
3. Promove o modelo se necessário (`sonnet` → `opus`)
4. Reexecuta os testes após as correções

#### 4.7 Fase `delivery`: Entrega — Deploy, Relatório Final e Testes de Aceitação

##### 4.7.1 Revisão Final e Roteamento em Caso de `FAIL`

```bash
claude "Os testes foram concluídos. Execute a revisão final de todos os artefatos (dimensões R1 a R6) com o review-agent.
Em caso de FAIL, retorne à fase correspondente segundo a dimensão do apontamento para correção:
- Apontamento R1 → corrigir especificação Ch1-2 (equivalente à fase planning)
- Apontamento de design R2/R4/R5 → corrigir especificação Ch3-4 (equivalente à fase design)
- Apontamento de implementação R3/R5 → corrigir código (equivalente à fase implementation)
- Apontamento de testes R6 → corrigir testes (equivalente à fase testing)
Assim que tudo obtiver PASS, inicie o deploy."
```

##### 4.7.2 Build de Contêineres e Deploy

```bash
claude "A revisão final obteve PASS. Execute os procedimentos de deploy abaixo:
1. Verifique e construa o Dockerfile, validando a integridade da imagem de contêiner
2. Verifique a configuração de IaC em infra/ (Terraform etc.) e exiba o diff (solicite confirmação do usuário antes do apply)
3. Execute o deploy (Blue/Green deploy ou canary release)
4. Smoke tests: execute automaticamente a verificação de conectividade nos principais endpoints
5. Valide o procedimento de rollback e registre-o em project-records/release/rollback-procedure.md
6. [Se integração com HW estiver ativa] Execute o método de deploy no HW (flash/JTAG/OTA etc.) e valide o funcionamento no dispositivo real
7. [Se integração com IA/LLM estiver ativa] Verifique a conexão de produção ao serviço de IA (chaves de API e endpoints) e realize testes de precisão de inferência em produção"
```

> **Importante:** o `apply` de IaC (aplicação de alterações de infraestrutura) exige sempre confirmação prévia do usuário. Trata-se de uma salvaguarda contra alterações não intencionais na infraestrutura.

##### 4.7.3 Verificação de Observabilidade

```bash
claude "Verifique a observabilidade após o deploy:
1. Confronte o design em docs/observability/observability-design.md com a configuração efetiva
2. Confirme se os logs estruturados estão sendo emitidos em JSON válido
3. Confirme se as métricas (Rate/Error/Duration) estão instrumentadas
4. Confirme se as regras de alerta (taxa de erro > 1% e violação de latência de SLA) estão configuradas
5. Corrija eventuais divergências e atualize docs/observability/"
```

##### 4.7.4 Geração Automática do Relatório Final

```bash
claude "Execute as etapas finais abaixo:
1. Realize a verificação final de licenças com o license-checker
2. Crie o relatório final em final-report.md contendo:
   - Visão geral do projeto e lista de funcionalidades implementadas
   - Resumo dos resultados de testes (cobertura e taxa de aprovação)
   - Resultados dos testes de desempenho (atingimento de NFRs)
   - Estado final da curva de execução de testes e da defect curve
   - Resumo dos resultados de revisão (R1 a R6)
   - Resultados da avaliação de segurança (incluindo SAST/SCA)
   - Confirmação da versão final da documentação de API (openapi.yaml)
   - Resultado da verificação das configurações de observabilidade
   - Problemas conhecidos e restrições
3. Crie o roteiro de procedimentos para os testes de aceitação"
```

##### 4.7.5 Ação do Usuário: Testes de Aceitação

- Todas as funcionalidades solicitadas foram implementadas?
- O comportamento está conforme o esperado?
- O desempenho está dentro do aceitável (conferência dos resultados de testes de desempenho)?
- Existe alguma preocupação de segurança?
- A documentação de API está atualizada?

#### 4.8 Fase `operation`: Operação e Manutenção — `incident management`, Gestão de Patches e Operação de Monitoramento (Condicional)

Ativada após a fase `delivery` em projetos que serão operados em produção. Dispensada em projetos do tipo entrega fechada (encerrados após entregar os artefatos ao usuário).

##### 4.8.1 Transição para Operação (*Transition to Operations*)

Após a conclusão dos testes de aceitação da fase `delivery`, executar as atividades de transferência abaixo:

- **Criação do runbook operacional (`runbook`):** registrar procedimentos operacionais diários, rotinas de manutenção periódica e procedimentos de resposta a `incident` em `docs/operations/runbook.md`
- **Plano operacional de monitoramento e alertas:** com base no design de observabilidade (`observability-design.md`) elaborado na fase `design`, definir a estrutura concreta de monitoramento, escala de plantão (*on-call*) e SLAs de resposta a alertas
- **Critério de transferência:** confirmar que a equipe de operações compreende o runbook e detém o conhecimento necessário para a operação inicial

##### 4.8.2 Gestão de Incidentes (*Incident Management*)

**Normas de referência:** ITIL Incident Management, práticas de SRE

Processo de resposta a `incident`s ocorridos em produção (indisponibilidade, degradação de desempenho, violação de segurança, inconsistência de dados etc.):

1. **Detecção:** identificar o `incident` por meio de alerta de monitoramento ou relato de usuário
2. **Triagem:** classificar a severidade (`P1`: indisponibilidade total do serviço; `P2`: `partial failure`; `P3`: degradação de desempenho; `P4`: problema menor)
3. **Resposta:** aplicar ação imediata (*workaround*, rollback etc.)
4. **Recuperação:** identificar a causa raiz e implementar solução definitiva
5. **Análise pós-incidente (*Post-mortem*):** registrar o histórico do `incident`, causa raiz e medidas preventivas em `project-records/incidents/incident-report-{NNN}-{YYYYMMDD}-{HHMMSS}.md`

**Critérios de escalonamento:**

- `P1`/`P2`: notificar imediatamente o usuário (*service owner*)
- `P3`: notificar no próximo relatório periódico
- `P4`: apenas registrar

##### 4.8.3 Manutenção e Gestão de Patches (*Maintenance & Patch Management*)

**Norma de referência:** ISO/IEC 14764 Software Maintenance

- **Patches de segurança:** ao descobrir vulnerabilidade em biblioteca dependente, gerar um `security-scan-report` e priorizar a aplicação do patch (`Critical`/`High`: até 48 horas; `Medium`: até 1 semana; `Low`: próxima atualização periódica)
- **Correção de `defect`:** registrar `failure`s descobertas em produção como `defect` e executar o ciclo correção → testes → release
- **Atualização periódica de dependências:** utilizar ferramentas automatizadas como Renovate ou Dependabot para manter dependências atualizadas; gerenciar mudanças disruptivas (*breaking changes*) como `change-request`
- **Manutenção periódica:** documentar no `runbook` e executar rotinas periódicas como *vacuum* de banco de dados, rotação de logs e renovação de certificados

##### 4.8.4 Recuperação de Desastres e Continuidade de Negócios (DR/BCP)

**Normas de referência:** ISO 22301 Business Continuity, AWS Well-Architected Framework

Com base em RPO (*Recovery Point Objective*) e RTO (*Recovery Time Objective*) definidos na fase `design`, gerenciar:

- **Estratégia de backup:** definir e executar intervalos de backup e políticas de retenção que atendam ao RPO
- **Procedimentos de restauração:** documentar procedimentos que atendam ao RTO em `docs/operations/disaster-recovery-plan.md` e realizar simulados periódicos
- **Plano de continuidade de negócios:** elaborar planos para cenários como `failure` na região principal de nuvem ou indisponibilidade de fornecedor crítico

##### 4.8.5 Desativação e Migração do Sistema (EOL)

Executado ao término do ciclo de vida do sistema:

- **Plano de desativação:** definir data de encerramento, destino da migração de dados e cronograma de comunicação aos usuários
- **Migração de dados:** planejar, executar e validar a migração dos dados para o sistema sucessor
- **Encerramento do serviço:** descontinuar o serviço gradualmente até o desligamento definitivo
- **Arquivamento:** arquivar código-fonte, documentos de design e registros operacionais em `project-records/snapshots/`

---

## Parte 3: Configuração e Preparação

### Capítulo 5: Construção do Ambiente

#### 5.1 Instalação do Claude Code

O Claude Code é uma ferramenta de codificação agêntica que opera no terminal. Instale-o por um dos métodos abaixo.

**macOS (Homebrew):**

```bash
brew install claude-code
```

**Windows (WinGet):**

```bash
winget install Anthropic.ClaudeCode
```

**Instalação nativa (macOS/Linux/Windows):**

Utilize o instalador nativo descrito na [documentação oficial do Claude Code](https://code.claude.com/docs/en/overview). A instalação nativa atualiza-se automaticamente em segundo plano.

> **Atenção:** a instalação via npm (`npm install -g @anthropic-ai/claude-code`) foi descontinuada (*deprecated*). Utilize um dos métodos acima.

**Primeira execução após a instalação:**

```bash
cd /path/to/your/project
claude
```

Na primeira execução será solicitado login. Autentique-se com sua conta Claude Pro/Team/Enterprise ou com uma chave de API do Anthropic Console.

#### 5.2 Extensão do VS Code (Recomendado)

Com a extensão do VS Code, ficam disponíveis na IDE a visualização inline de diffs, revisão de planos e histórico de conversas.

1. Pesquise por `"Claude Code"` no Marketplace de extensões do VS Code e instale-a
2. Na paleta de comandos (`Cmd+Shift+P` / `Ctrl+Shift+P`), selecione `"Claude Code: Open in New Tab"`

#### 5.3 Ativação do Agent Teams

Como o Agent Teams é um recurso experimental, é necessário habilitá-lo explicitamente:

```bash
export CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1
```

Para tornar a configuração permanente, adicione a linha ao arquivo de configuração do seu shell (`.bashrc`, `.zshrc` etc.).

#### 5.4 Configuração de Servidores MCP

Crie o arquivo `.mcp.json` na raiz do projeto para definir as integrações com ferramentas externas.

**Arquivo de configuração MCP (`.mcp.json`):**

```json
{
  "mcpServers": {
    "github": {
      "type": "http",
      "url": "https://api.githubcopilot.com/mcp/",
      "headers": {
        "Authorization": "Bearer ${GITHUB_MCP_TOKEN}"
      }
    },
    "slack": {
      "type": "http",
      "url": "https://mcp.slack.com/mcp",
      "oauth": {
        "clientId": "1601185624273.8899143856786",
        "callbackPort": 3118
      }
    }
  }
}
```

Selecione os servidores MCP conforme a stack do projeto. O ecossistema MCP conta com mais de 1.000 servidores comunitários, permitindo integração com Jira, Google Drive, Sentry, Puppeteer (testes visuais) etc.
Consulte o [repositório oficial de servidores MCP](https://github.com/modelcontextprotocol/servers) para a lista de servidores configuráveis.

#### 5.5 Estrutura de Projeto Recomendada (Versão Completa)

**Estrutura de diretórios do projeto:**

```text
project_root/
  CLAUDE.md                       ... Configuração do projeto (mais importante)
  final-report.md                 ... Relatório final (fase delivery)
  .mcp.json                       ... Configuração de servidores MCP
  user-order.md                   ... O que construir (usuário responde a 3 perguntas)
  process-rules/
    spec-template.md             ... Modelo de especificação em português do Brasil
  essays/                         ... Artigos e pesquisas em português do Brasil
    anms-essay.md                 ... Ensaio sobre a especificação minimalista
    angs-essay.md                 ... Ensaio sobre a especificação em grafo
    research/                     ... Relatórios de pesquisa
  .claude/
    agents/                       ... Definições de agentes customizados
      lead.md                     ... Lead do projeto (orquestrador)
      srs-writer.md               ... Agente de criação da especificação (Ch1-2)
      architect.md                ... Agente de detalhamento da especificação (Ch3-6)
      security-reviewer.md        ... Agente de design de segurança
      implementer.md              ... Agente de implementação (src/ + testes unitários)
      test-engineer.md            ... Agente engenheiro de testes
      review-agent.md             ... Agente de revisão (princípios SW, concorrência e desempenho)
      progress-monitor.md         ... Agente de gestão de progresso
      change-manager.md           ... Agente de gestão de mudanças
      risk-manager.md             ... Agente de gestão de riscos
      license-checker.md          ... Agente de verificação de licenças
      kotodama-kun.md             ... Verificador de terminologia e nomenclatura
      framework-translation-verifier.md ... Manutenção opcional quando houver traduções
    commands/                     ... Comandos slash customizados
      full-auto-dev.md            ... Início do desenvolvimento automatizado (setup a delivery)
      check-progress.md           ... Verificação de progresso
      retrospective.md            ... Retrospectiva e prevenção de recorrência (recomendado)
    settings.json                 ... Configurações do projeto
  docs/
    api/                          ... Documentação de API (especificação OpenAPI)
    security/                     ... Documentos de design de segurança
    spec/                         ... Especificação formal gerada pela IA (ANMS/ANPS/ANGS)
    observability/                ... Documento de design de observabilidade
  project-management/
    progress/                     ... Relatórios de progresso, WBS e gestão de custos
    test-plan.md                  ... Plano de testes
  project-records/
    reviews/                      ... Relatórios de revisão (saída do review-agent)
    change-requests/              ... Solicitações e registro de gestão de mudanças (obrigatório)
    risks/                        ... Registro e relatórios de riscos (obrigatório)
    decisions/                    ... Registros de decisões importantes (obrigatório)
    defects/                      ... Tickets de defect (obrigatório)
    traceability/                 ... Rastreabilidade requisitos ↔ design ↔ testes (obrigatório)
    licenses/                     ... Relatório de licenças (obrigatório)
    performance/                  ... Resultados de testes de desempenho
    release/                      ... Checklist de decisão de release (recomendado)
    improvement/                  ... Retrospectivas e registros de melhoria de processos (recomendado)
    legal/                        ... Registros de pesquisa regulatória e de patentes (condicional)
    safety/                       ... Documentos de análise de segurança funcional (condicional)
  src/                            ... Código-fonte
  tests/                          ... Código de testes
  infra/                          ... IaC (Terraform/Pulumi etc.)
  .github/
    workflows/                    ... Workflows do GitHub Actions
```

Esta estrutura baseia-se nas convenções reconhecidas e utilizadas automaticamente pelo Claude Code. Em especial, o `CLAUDE.md` é carregado automaticamente no início de cada sessão, sendo o arquivo mais importante na definição das regras do projeto.

---

### Capítulo 6: Design do `CLAUDE.md` (O Cérebro do Projeto)

O `CLAUDE.md` é um arquivo Markdown posicionado na raiz do projeto que o Claude Code carrega automaticamente ao iniciar uma sessão. No desenvolvimento quase totalmente automatizado, esse arquivo atua como o "cérebro" de todo o projeto.

**Importante:** o `CLAUDE.md` não precisa ser preenchido manualmente pelo usuário; ele é **proposto pela IA na fase `setup` com base em `user-order.md`**. O usuário apenas revisa e aprova a proposta. O template abaixo serve de modelo para a IA gerar essa proposta.

#### 6.1 Template do `CLAUDE.md`

**Template do `CLAUDE.md`:**

> **Atenção:** o bloco abaixo é um exemplo de template. Utilize o `CLAUDE.md` na raiz do repositório como fonte oficial mais recente.

```markdown
# Projeto: [Nome do Projeto]

## Visão Geral do Projeto

[Descreva aqui o conceito apresentado pelo usuário]

## Diretrizes de Desenvolvimento

- Este projeto avança por meio de desenvolvimento quase totalmente automatizado
- As confirmações com o usuário limitam-se apenas a decisões importantes
- Decisões técnicas menores são tomadas de forma autônoma pelo Claude Code
- As especificações são geradas em docs/spec/ (escolhendo o formato ANMS/ANPS/ANGS conforme o porte do projeto). Os demais artefatos de design são gerados em Markdown sob docs/
- Documentos de processo (estado do pipeline, handoff, progresso) são gerados em project-management/
- Registros de processo (revisões, decisões, riscos, defect, CR, rastreabilidade) são gerados em project-records/
- O código fica em src/, os testes em tests/ e a IaC (Infrastructure as Code) em infra/
- **Os prompts de IA/LLM do produto ficam sob src/ (gerenciados no mesmo nível do código-fonte).** Os prompts que operam o projeto ficam sob .claude/ (camada meta). Não misturar
- Para regras operacionais, consulte:
  - process-rules/full-auto-dev-process-rules.md (Regras de processo)
  - process-rules/full-auto-dev-document-rules.md v0.0.0 (Regras de gestão documental)

## Configurações de Idioma

- Idioma principal do projeto: pt (português do Brasil)
- Idiomas de tradução: [] (projeto monolíngue)

## Stack Tecnológica

- Linguagem: [ex.: TypeScript]
- Framework: [ex.: Next.js 15]
- Banco de dados: [ex.: PostgreSQL]
- Framework de testes: [ex.: Vitest]
- Testes de desempenho: [ex.: k6]
- Contêineres: [ex.: Docker / docker-compose]
- IaC: [ex.: Terraform]
- CI/CD: [ex.: GitHub Actions]
- Observabilidade: [ex.: OpenTelemetry + Grafana]

## Estratégia de Branches

- Branch principal: main (commit direto proibido)
- Branch de desenvolvimento: develop (branch de integração)
- Branch de funcionalidade: feature/{numero-da-issue}-{descricao} (ramificada de develop)
- Branch de correção de defect: fix/{numero-da-issue}-{descricao}
- Branch de release: release/v{versao} (ramificada de develop)
- Merge de PR: develop → main permitido somente após PASS do review-agent
- Implementação paralela com Agent Teams: utilizar git worktree, com cada agente em branch dedicada

## Convenções de Código

- [Regras específicas do projeto]
- Seguir a configuração do ESLint
- Adicionar comentários JSDoc em todas as funções públicas
- Realizar tratamento explícito de erros
- Usar logs estruturados (formato JSON); console.log é proibido
- **Convenções de prompts de IA/LLM** (quando integração com IA/LLM estiver ativa):
  - Alocar os templates de prompts do produto em `src/prompts/` ou `src/ai/prompts/` (conforme convenção da linguagem)
  - Explicitar o schema de entrada e saída (definição de tipos esperados) em cada prompt
  - Criar testes de prompt (pares entrada → saída esperada) em tests/
  - Não misturar prompts que operam o projeto (.claude/agents/, .claude/commands/) com prompts do produto (src/)

## Requisitos de Segurança

- Contramedidas contra OWASP Top 10 são obrigatórias
- Usar JWT para autenticação
- Validar obrigatoriamente todas as entradas
- Usar consultas parametrizadas contra SQL Injection
- SAST: CodeQL (executado automaticamente via GitHub Actions)
- SCA: npm audit / Snyk (executar obrigatoriamente ao adicionar dependências)
- Varredura de segredos: git-secrets ou truffleHog (hook de pré-commit)

## Diretrizes de Testes

- Meta de cobertura: 80% ou superior
- Testes unitários: toda a lógica de negócios (taxa de aprovação >= 95%)
- Testes de integração: endpoints de API (taxa de aprovação = 100%)
- Testes E2E: principais fluxos de usuário
- Testes de desempenho: validar metas numéricas de NFR com k6

## Documentação de API

- Gerar em formato OpenAPI 3.0 sob docs/api/
- O agente architect gera simultaneamente ao detalhamento do Ch3 da especificação
- Após concluir a implementação, o test-engineer valida a consistência com os endpoints

## Requisitos de Observabilidade

- Logs: formato JSON estruturado, 4 níveis (DEBUG/INFO/WARN/ERROR)
- Métricas: instrumentar métricas RED (Rate/Error/Duration) em todas as APIs
- Tracing: rastreamento de requisições com OpenTelemetry
- Alertas: acionar alerta se taxa de erro > 1% ou latência P99 exceder o SLA

## Configuração de Agent Teams

Ao trabalhar com Agent Teams, utilizar as definições de papéis abaixo:

- **SRS Agent**: cria a especificação (Ch1-2: Foundation e Requirements) em docs/spec/ (no formato ANMS/ANPS/ANGS escolhido na fase setup) e estrutura o conceito do usuário
- **Architect Agent**: detalha os Ch3-6 da especificação em docs/spec/ e gera a especificação OpenAPI em docs/api/
- **Security Agent**: cria o design de segurança em docs/security/ e realiza revisão de vulnerabilidades no código implementado
- **Implementation Agent**: implementa o código em src/ seguindo os documentos de design
- **Test Agent**: cria e executa testes em tests/ e gera relatórios de cobertura
- **Review Agent**: publica relatórios de revisão em project-records/reviews/, avalia sob as dimensões R1 a R6 (princípios SW, concorrência e desempenho) e bloqueia a transição de fase até zerar apontamentos Critical/High
- **PM Agent**: publica relatórios de progresso em project-management/progress/ e gerencia WBS, defect curve e custos

## Critérios para Decisões Importantes

Solicitar confirmação ao usuário nos seguintes casos:

- Escolhas fundamentais de arquitetura
- Seleção de serviços ou APIs externos
- Alterações significativas no modelo de segurança
- Decisões que afetem orçamento ou cronograma
- Casos em que ambiguidades nos requisitos permitam múltiplas interpretações
- Ocorrência de risco com pontuação >= 6
- Alcance de 80% do orçamento de custos
- Solicitações de mudança com nível de impacto High

O Claude Code pode decidir de forma autônoma nos seguintes casos:

- Seleção de versão específica de bibliotecas
- Diretrizes de refatoração de código
- Design de casos de teste
- Estruturação de documentos
- Método de correção de defect

## Configurações de Processos Obrigatórios (consulte o Capítulo 3)

- Gestão de mudanças: mudanças após aprovação da especificação passam pelo agente change-manager
- Gestão de riscos: criar registro de riscos ao concluir a fase planning e atualizá-lo no início de cada fase
- Rastreabilidade: registrar o mapeamento ID de Requisito → ID de Design → ID de Teste em project-records/traceability/
- Gestão de problemas: registrar cada defect em project-records/defects/ e executar análise de causa raiz
- Gestão de licenças: executar o agente license-checker ao adicionar dependências
- Registros de auditoria: registrar decisões importantes em project-records/decisions/
- Gestão de custos: registrar o consumo de tokens de API em project-management/progress/cost-log.json

## Processos Condicionais (decididos na fase setup; consulte Capítulo 3, seção 3.4)

# Ativar os itens abaixo somente quando a condição correspondente existir

# Pesquisa regulatória/legal: [Ativo/Inativo] - Motivo: [Descrever]

# Pesquisa de patentes: [Ativo/Inativo] - Motivo: [Descrever]

# Pesquisa de tendências tecnológicas: [Ativo/Inativo] - Motivo: [Descrever]

# Segurança funcional (HARA/FMEA): [Ativo/Inativo] - Motivo: [Descrever]

# Acessibilidade (WCAG 2.1): [Ativo/Inativo] - Motivo: [Descrever]

# Gestão de processo produtivo de HW: [Ativo/Inativo] - Motivo: [Descrever]

# Internacionalização/localização do produto (i18n/l10n): [Ativo/Inativo] - Motivo: [Descrever]

# Obtenção de certificações: [Ativo/Inativo] - Motivo: [Descrever]

# Operação e manutenção: [Ativo/Inativo] - Motivo: [Descrever]
```

Este template deve ser versionado no controle de versão e compartilhado por toda a equipe.

#### 6.2 Pontos-Chave de Design do `CLAUDE.md`

1. **Especificidade:** evitar instruções vagas; redigir regras concretas
2. **Clareza nos critérios de decisão:** explicitar os casos em que se deve perguntar ao usuário e os casos em que a IA decide sozinha
3. **Definição de papéis do Agent Teams:** delimitar responsabilidades e fronteiras de arquivos de cada agente (evitando conflitos)
4. **Explicitação da estratégia de branches:** definir nomenclatura de branches e regras de merge para desenvolvimento paralelo
5. **Versionamento:** gerenciar o próprio `CLAUDE.md` no Git e atualizá-lo ao longo do projeto
6. **Melhoria contínua via retrospectivas:** incorporar as medidas preventivas identificadas após executar o comando `retrospective`

---

### Capítulo 7: Definição de Agentes

Para a lista de agentes, *ownership*, fluxo de dados e ativação por fase, consulte a [Lista de Agentes](agent-list.md).

Para a convenção de estrutura de prompts (S0-S6: Identity / Activation / Ownership / Procedure / Rules / Exception), consulte a [Convenção de Estrutura de Prompts](prompt-structure.md).

Para a definição individual do prompt de cada agente, consulte `.claude/agents/*.md`, que constitui a fonte única da verdade (*Single Source of Truth*) para cada agente.

Para definições de termos, justificativas de escolha e regras de permissão de abreviações, consulte o [Glossário](glossary.md).

---

### Capítulo 8: Definição de Comandos Customizados

Definir workflows usados com frequência como comandos slash permite disparar fluxos complexos com um único comando.

#### 8.1 Comando de Início do Desenvolvimento Totalmente Automatizado

Execute `/full-auto-dev`. A definição canônica do comando está em [`.claude/commands/full-auto-dev.md`](../.claude/commands/full-auto-dev.md).

#### 8.2 Comando de Verificação de Progresso

Execute `/check-progress` conforme a [definição do comando](../.claude/commands/check-progress.md).

#### 8.3 Comando de Retrospectiva

Execute `/retrospective` conforme a [definição do comando](../.claude/commands/retrospective.md).

---

## Parte 4: Qualidade e Operação

### Capítulo 9: Framework de Gestão da Qualidade

#### 9.1 Review Gates Graduais

**Fluxo de review gates (indicando explicitamente o destino de retorno em caso de `FAIL`):**

```mermaid
flowchart TD
    Spec1["Especificação Ch1-2 concluída"]
    Spec1_Review{"Revisão R1<br/>PASS?"}
    Spec2["Especificação Ch3-6 + OpenAPI + Observabilidade concluídos"]
    Spec2_Review{"Revisão R2/R4/R5<br/>PASS?"}
    Impl["Implementação + SCA concluídos"]
    Code_Review{"Revisão R2/R3/R4/R5<br/>PASS?"}
    UT["Testes unitários concluídos"]
    UT_Gate{"Aprovação de testes<br/>unitários >= 95%?"}
    IT["Testes de integração concluídos"]
    IT_Gate{"Aprovação de testes<br/>de integração = 100%?"}
    PerfT["Testes de desempenho"]
    Perf_Gate{"Metas numéricas<br/>de NFR atingidas?"}
    ST["Testes de sistema concluídos"]
    TR{"Revisão de testes R6<br/>PASS?"}
    Final["Revisão final R1-R6"]
    R1Fail["Corrigir especificação Ch1-2<br/>Equivalente à Fase 1"]
    R2Fail["Corrigir especificação Ch3-4<br/>Equivalente à Fase 3"]
    R3Fail["Corrigir código<br/>Equivalente à Fase 4"]
    R6Fail["Corrigir testes<br/>Equivalente à Fase 5"]
    Deploy["Deploy e<br/>smoke tests"]
    Done["Pronto para entrega"]

    Spec1 -->|"Solicitar revisão"| Spec1_Review
    Spec1_Review -->|"Sim"| Spec2
    Spec1_Review -->|"Não"| R1Fail
    R1Fail -->|"Após correção"| Spec1
    Spec2 -->|"Solicitar revisão"| Spec2_Review
    Spec2_Review -->|"Sim"| Impl
    Spec2_Review -->|"Não"| R2Fail
    R2Fail -->|"Após correção"| Spec2
    Impl -->|"Solicitar revisão"| Code_Review
    Code_Review -->|"Sim"| UT
    Code_Review -->|"Não"| R3Fail
    R3Fail -->|"Após correção"| Impl
    UT -->|"Avaliar resultado"| UT_Gate
    UT_Gate -->|"Sim"| IT
    UT_Gate -->|"Não - corrigir e retestar"| Impl
    IT -->|"Avaliar resultado"| IT_Gate
    IT_Gate -->|"Sim"| PerfT
    IT_Gate -->|"Não - corrigir e retestar"| Impl
    PerfT -->|"Avaliar resultado"| Perf_Gate
    Perf_Gate -->|"Sim"| ST
    Perf_Gate -->|"Não - eliminar gargalo"| Impl
    ST -->|"Revisar testes"| TR
    TR -->|"Sim"| Final
    TR -->|"Não"| R6Fail
    R6Fail -->|"Após correção"| ST
    Final -->|"Apontamento R1"| R1Fail
    Final -->|"Apontamento design R2/R4/R5"| R2Fail
    Final -->|"Apontamento código R3/R5"| R3Fail
    Final -->|"Apontamento R6"| R6Fail
    Final -->|"Tudo PASS"| Deploy
    Deploy -->|"Smoke tests OK"| Done
```

Cada review gate é executado automaticamente pelo `review-agent`, bloqueando o avanço para a fase seguinte até que os apontamentos `Critical` e `High` sejam zerados.

#### 9.2 Dimensões de Revisão (R1 a R6)

Seis dimensões aplicadas pelo `review-agent`. **Consulte `process-rules/review-standards.md` (Convenção de Critérios de Revisão) para o checklist detalhado.** Abaixo segue um resumo de cada dimensão.

| Dimensão | Conteúdo | Alvo de aplicação |
| --- | --- | --- |
| **R1: Qualidade de Requisitos** | Completude, testabilidade, contradições, expressões ambíguas, consistência terminológica e acessibilidade (WCAG) | Especificação Ch1-2 |
| **R2: Princípios de Design de SW** | SOLID (SRP/OCP/LSP/ISP/DIP), DRY, KISS, YAGNI, SoC, SLAP, LOD, CQS, POLA, PIE, CA, Naming e Prompt Engineering (quando houver integração com IA/LLM) | Especificação Ch3-4 e código |
| **R3: Qualidade de Codificação** | Completude do tratamento de erros, validação de entradas e programação defensiva | Código |
| **R4: Concorrência e Transição de Estados** | Deadlocks (ordem de aquisição de recursos, locks prolongados), race conditions (*Check-Then-Act*, DB *Read-Modify-Write*, disputa de Promises) e glitches (atualizações não atômicas, exposição de estados intermediários) | Especificação Ch3-4 e código |
| **R5: Desempenho** | Complexidade algorítmica ($O(n^2)$ ou pior), consultas N+1, vazamentos de memória, serialização desnecessária, otimização de rede/front-end (*overfetching*, re-renderizações desnecessárias) | Especificação Ch3-4 e código |
| **R6: Qualidade de Testes** | Independência dos testes, valores de contorno, fluxos de exceção, testes instáveis (*flaky*), cobertura de requisitos e abrangência de NFRs nos testes de desempenho | Código de testes |

#### 9.3 Tabela de Critérios de Qualidade

| Indicador | Critério | Método de medição |
| --- | --- | --- |
| Taxa de aprovação de testes unitários | >= 95% | Resultado de execução do framework de testes |
| Taxa de aprovação de testes de integração | 100% | Resultado de execução do framework de testes |
| Cobertura de código | >= 80% | Ferramenta de cobertura (ex.: `c8`, `istanbul`) |
| Testes de desempenho | Todas as metas numéricas de NFR atingidas | Resultados de testes de desempenho (k6 etc.) |
| Vulnerabilidades de segurança | `Critical`/`High`: 0 ocorrências | Security Agent + resultados de varreduras SAST/SCA |
| Apontamentos de revisão | `Critical`/`High`: 0 ocorrências | Saída do `review-agent` |
| Conformidade com convenções de código | 0 violações | Resultado de execução do linter (ESLint etc.) |

#### 9.4 KPIs por Fase (*Key Performance Indicators*)

Define os KPIs essenciais de cada fase. O `progress-monitor` reflete esses KPIs no `executive-dashboard` ao final de cada fase.

| Fase | KPI | Meta / Critério | Método de medição |
| --- | --- | --- | --- |
| `setup` | Taxa de avaliação de processos condicionais | Todos os 12 itens avaliados | Seção de processos condicionais no `CLAUDE.md` |
| `setup` | Aprovação do `CLAUDE.md` | Aprovado pelo usuário | Registro de confirmação do usuário |
| `planning` | Taxa de atribuição de IDs de requisitos | 100% (todos FR/NFR com ID) | Lista de requisitos no Ch2 da especificação |
| `planning` | Taxa de aprovação R1 | `Critical`/`High`: 0 ocorrências | Relatório do `review-agent` |
| `planning` | Conclusão do feedback de mock/amostra | Usuário confirma "está como imaginei" | `interview-record` |
| `planning` | Aprovação da especificação | Aprovado pelo usuário | Registro de confirmação do usuário |
| `dependency-selection` | Taxa de avaliação de candidatos | Lista e avaliação concluídas para todas as dependências externas | `requirement-spec` |
| `dependency-selection` | Taxa de aprovação de seleção | Aprovado pelo usuário | Registro de `decision` |
| `design` | Taxa de conclusão dos Ch3-6 | Todos os 4 capítulos concluídos | Especificação Ch3-6 |
| `design` | Taxa de aprovação R2/R4/R5 | `Critical`/`High`: 0 ocorrências | Relatório do `review-agent` |
| `design` | Conclusão da WBS | Caminho crítico identificado | `wbs.md` |
| `design` | Conclusão do registro de riscos | Todos os riscos avaliados | `risk-register.md` |
| `implementation` | Progresso de implementação de código | Tarefas da WBS concluídas / total | `wbs.md` |
| `implementation` | Taxa de aprovação de testes unitários | >= 95% | Framework de testes |
| `implementation` | Cobertura de código | >= 80% | Ferramenta de cobertura |
| `implementation` | Taxa de aprovação SCA/SAST | `Critical`/`High`: 0 ocorrências | `security-scan-report` |
| `testing` | Taxa de aprovação de testes de integração | 100% | Framework de testes |
| `testing` | Taxa de atingimento de NFR em desempenho | 100% | `performance-report` |
| `testing` | Número de `defect`s abertos (`Critical`/`High`) | 0 ocorrências | Agregação de `defect`s |
| `testing` | Convergência da `defect curve` | Tendência de queda em novas detecções | `defect-curve.json` |
| `delivery` | Revisão final `PASS` | `PASS` em todas as dimensões R1-R6 | Relatório do `review-agent` |
| `delivery` | Aprovação nos testes de aceitação | Aprovação do usuário | `final-report` |
| `delivery` | Conclusão do deploy | Aprovação nos smoke tests | Log de deploy |
| `operation` | Taxa de atingimento de SLA | Atender metas de disponibilidade e tempo de resposta | Métricas de monitoramento |
| `operation` | Quantidade de `incident`s / MTTR | `P1`/`P2` em queda; MTTR em redução | Agregação de `incident-report` |
| `operation` | Taxa de aplicação de patches | `Critical`: <= 48h; `High`: <= 1 semana | `security-scan-report` |
| `operation` | Atualização de dependências | Principais dependências dentro da última versão *minor* | Varredura periódica SCA |

---

### Capítulo 10: Modo Headless e Integração CI/CD

#### 10.1 Fundamentos do Modo Headless

A flag `-p` permite executar o Claude Code sem interação, viabilizando chamadas automatizadas em pipelines de CI/CD e scripts.

```bash
# Execução headless pontual
claude -p "Execute todos os testes sob src/ e gere o resultado em formato JSON"

# Especificando o formato de saída
claude -p "Relate os resultados dos testes" --output-format json
```

#### 10.2 Integração com GitHub Actions

Ao integrar o Claude Code a pipelines de CI/CD, siga os princípios de segurança abaixo.

**Princípios de segurança:**

- Proibir execução direta de scripts via `curl | sh` (risco de execução sem revisão prévia do conteúdo)
- Utilizar a GitHub Action oficial (`anthropics/claude-code-action` etc.)
- Minimizar credenciais com autenticação OIDC (*OpenID Connect*)
- Declarar permissões mínimas explícitas no campo `permissions:`
- Armazenar segredos no GitHub Secrets e rotacioná-los periodicamente

**Exemplo de workflow do GitHub Actions (`.github/workflows/claude-review.yml`):**

```yaml
name: Claude Code Auto Review
on:
  pull_request:
    types: [opened, synchronize]

jobs:
  security-scan:
    runs-on: ubuntu-latest
    permissions:
      contents: read
      security-events: write
    steps:
      - uses: actions/checkout@v4

      - name: Run CodeQL Analysis
        uses: github/codeql-action/init@v3
        with:
          languages: javascript, typescript

      - name: Autobuild
        uses: github/codeql-action/autobuild@v3

      - name: Perform CodeQL Analysis
        uses: github/codeql-action/analyze@v3

      - name: Install project dependencies
        run: npm ci

      - name: Run npm audit
        run: npm audit --audit-level=high

  claude-review:
    if: github.event.pull_request.head.repo.full_name == github.repository
    runs-on: ubuntu-latest
    needs: security-scan
    permissions:
      contents: read
      pull-requests: read
      issues: read
      id-token: write
    steps:
      - uses: actions/checkout@v4

      - name: Run Claude Code Review
        uses: anthropics/claude-code-action@v1
        with:
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          prompt: Revise as alterações do pull request e relate problemas de segurança, desempenho e convenções de código.
```

> Pré-requisitos e configuração do aplicativo do GitHub estão na [documentação oficial da integração](https://code.claude.com/docs/en/github-actions).

---

### Capítulo 11: Deploy e Observabilidade

#### 11.1 Processo de Deploy

O release em produção requer três pilares: conteinerização, IaC e deploy gradual.

##### 11.1.1 Conteinerização

**Exemplo de boas práticas em `Dockerfile`:**

```dockerfile
# Build multi-stage para minimizar o tamanho da imagem
FROM node:20-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production
COPY . .
RUN npm run build

FROM node:20-alpine AS runner
WORKDIR /app
# Execução com usuário não-root (requisito de segurança)
RUN addgroup --system --gid 1001 nodejs
RUN adduser --system --uid 1001 nextjs
COPY --from=builder --chown=nextjs:nodejs /app/.next ./.next
COPY --from=builder /app/node_modules ./node_modules
USER nextjs
EXPOSE 3000
CMD ["node", "server.js"]
```

**Varredura de segurança de contêiner (Trivy):**

```bash
# Varredura de vulnerabilidades da imagem de contêiner
trivy image --severity HIGH,CRITICAL myapp:latest
```

##### 11.1.2 IaC (*Infrastructure as Code*)

O `apply` de IaC **deve ser executado sempre após confirmação do usuário**.

```bash
# Verificação de diferenças (execução segura)
terraform plan -out=tfplan

# Execução do apply após confirmação do usuário
terraform apply tfplan
```

**Organização dos arquivos de IaC:**

```text
infra/
  main.tf                  ... Definição dos recursos principais
  variables.tf             ... Definição de variáveis
  outputs.tf               ... Definição de saídas
  migrations/              ... Arquivos de migração de banco de dados
    V001__initial_schema.sql
    V002__add_users_table.sql
```

##### 11.1.3 Deploy Gradual

```mermaid
flowchart LR
    Build["Build do contêiner"] -->|"Varredura de imagem OK"| Smoke["Smoke tests<br/>(ambiente de staging)"]
    Smoke -->|"Conectividade OK"| Canary["Canary release<br/>(5% do tráfego)"]
    Canary -->|"Taxa de erro normal"| Full["Full release<br/>(100% do tráfego)"]
    Full -->|"Monitoramento de SLA"| Monitor["Monitoramento em produção"]
    Canary -->|"Anomalia detectada"| Rollback["Rollback"]
    Full -->|"Anomalia detectada"| Rollback
```

**Smoke tests (verificações mínimas):**

```bash
# Verificação de conectividade dos principais endpoints
curl -f http://localhost:3000/health || exit 1
curl -f http://localhost:3000/api/status || exit 1
echo "Smoke tests passed"
```

##### 11.1.4 Procedimento de Rollback

Definir previamente o procedimento de rollback para casos de falha de deploy e registrá-lo em `project-records/release/rollback-procedure.md`.

**Template de documento de procedimento de rollback:**

```markdown
# Procedimento de Rollback

## Condições de Gatilho

- Falha nos smoke tests
- Taxa de erro > 1% persistindo por 5 minutos ou mais
- Latência P99 excedendo o SLA (ex.: 500ms) por 5 minutos ou mais

## Passos

1. Decisão imediata (em até 5 minutos): confirmar com o usuário (responsável operacional) a execução do rollback
2. Interrupção do canary: redirecionar o tráfego de volta à versão anterior
3. Verificação de estado: confirmar retorno da taxa de erro e da latência aos níveis normais
4. Investigação de causa: analisar logs e traces para identificar a causa raiz
5. Abrir um ticket de defect em project-records/defects/

## Comandos de Rollback

[Descrever conforme a ferramenta de IaC/deploy adotada]
```

#### 11.2 Design de Observabilidade (*Observability*)

Os três pilares da observabilidade (logs, métricas e tracing) são definidos na etapa de design (fase `design`) e incorporados no código na fase `implementation`.

##### 11.2.1 Logs Estruturados

**Princípios de design de logs:**

- Formato: log estruturado em JSON (`console.log` é proibido)
- Níveis: 4 níveis (`DEBUG` / `INFO` / `WARN` / `ERROR`)
- Campos obrigatórios: `timestamp`, `level`, `service`, `traceId`, `message`

**Exemplo de log estruturado:**

```json
{
  "timestamp": "2026-03-01T12:00:00.000Z",
  "level": "ERROR",
  "service": "auth-service",
  "traceId": "abc123def456",
  "userId": "usr_001",
  "message": "Login failed: invalid credentials",
  "error": {
    "code": "AUTH_INVALID_CREDENTIALS",
    "stack": "..."
  }
}
```

**Proibição de registro de informações sensíveis em logs:**

- Nunca incluir senhas, tokens ou credenciais nos logs
- Aplicar mascaramento a dados pessoais (endereços de e-mail etc.)

##### 11.2.2 Métricas (Indicadores RED)

Instrumentar as métricas RED abaixo em todos os endpoints de API.

| Métrica | Descrição | Exemplo |
| --- | --- | --- |
| Rate (taxa de requisições) | Número de requisições por unidade de tempo | `http_requests_total` |
| Errors (taxa de erros) | Proporção de respostas de erro | `http_errors_total` |
| Duration (latência) | Distribuição do tempo de processamento das requisições | `http_request_duration_seconds` |

**Exemplo de instrumentação OpenTelemetry (Node.js):**

```javascript
import { metrics } from "@opentelemetry/api";

const meter = metrics.getMeter("api-service");
const requestCounter = meter.createCounter("http_requests_total");
const requestDuration = meter.createHistogram("http_request_duration_seconds");

// Instrumentação via middleware
app.use((req, res, next) => {
  const start = Date.now();
  res.on("finish", () => {
    requestCounter.add(1, { method: req.method, status: res.statusCode });
    requestDuration.record((Date.now() - start) / 1000, { method: req.method });
  });
  next();
});
```

##### 11.2.3 Tracing Distribuído

```javascript
import { trace } from "@opentelemetry/api";

const tracer = trace.getTracer("auth-service");

async function login(email, password) {
  return tracer.startActiveSpan("auth.login", async (span) => {
    try {
      span.setAttribute("user.email_hash", hashEmail(email));
      const result = await authenticate(email, password);
      span.setStatus({ code: SpanStatusCode.OK });
      return result;
    } catch (error) {
      span.recordException(error);
      span.setStatus({ code: SpanStatusCode.ERROR });
      throw error;
    } finally {
      span.end();
    }
  });
}
```

##### 11.2.4 Design de Alertas

Definir as regras de alerta na fase `design` em `docs/observability/observability-design.md`.

**Exemplos de regras de alerta:**

| Nome do alerta | Condição | Prioridade | Ação |
| --- | --- | --- | --- |
| `HighErrorRate` | Taxa de erro > 1% (persistindo por 5 min) | Critical | Investigação imediata e avaliação de rollback |
| `HighLatency` | P99 > latência de SLA (persistindo por 5 min) | High | Investigação de gargalos |
| `LowDiskSpace` | Uso de disco > 85% | Medium | Verificação da rotação de logs |
| `AgentTimeout` | Agente sem resposta por mais de 30 min | High | `progress-monitor` reporta ao Lead Agent |

#### 11.3 Checklist de Release em Produção

Verificar todos os itens abaixo antes do deploy na fase `delivery`.

```markdown
# Checklist de Release em Produção

## Quality Gates

- [ ] Revisão final (R1 a R6): zero apontamentos Critical/High
- [ ] Taxa de aprovação de testes unitários >= 95%
- [ ] Taxa de aprovação de testes de integração = 100%
- [ ] Cobertura de código >= 80%
- [ ] Testes de desempenho: todas as metas numéricas de NFR atingidas

## Segurança

- [ ] SAST (CodeQL): zero achados Critical/High
- [ ] SCA (npm audit etc.): zero achados Critical/High
- [ ] Varredura de segredos: nenhuma detecção
- [ ] Varredura de contêineres (Trivy etc.): zero achados Critical/High
- [ ] Relatório de licenças verificado

## Deploy

- [ ] Build da imagem de contêiner bem-sucedido
- [ ] Diff de IaC verificado e aprovado pelo usuário
- [ ] Smoke tests (staging) aprovados
- [ ] Procedimento de rollback verificado e documentado

## Observabilidade

- [ ] Logs estruturados sendo emitidos corretamente
- [ ] Métricas RED instrumentadas em todas as APIs
- [ ] Regras de alerta configuradas
- [ ] Funcionamento dos dashboards verificado

## Documentação

- [ ] Documentação de API (openapi.yaml) atualizada
- [ ] Relatório final (final-report.md) concluído
- [ ] Roteiro de testes de aceitação concluído
- [ ] Release notes elaboradas
```

---

## Parte 5: Materiais de Referência

### Capítulo 12: Solução de Problemas (*Troubleshooting*)

#### 12.1 Problemas Comuns e Soluções

| Problema | Causa | Solução |
| --- | --- | --- |
| Subagente comporta-se de forma diferente da esperada | Campo `description` pouco claro na definição do agente | Reescrever `description` de forma concreta e específica |
| Conflitos de arquivos no Agent Teams | Múltiplos agentes editando o mesmo arquivo | Separar claramente os diretórios de responsabilidade no `CLAUDE.md` |
| Estouro da janela de contexto | Conversa longa acumulando informações em excesso | Compactar a conversa com `/compact` ou delegar a subagentes recebendo apenas os resultados |
| Testes instáveis (*Flaky*) | Processamento assíncrono ou dependência de temporização | Revisar sob a dimensão R4 (concorrência) e adicionar regras de estabilização ao Test Agent |
| Estouro de custos | Uso excessivo do modelo Opus ou paralelismo elevado no Agent Teams | Adotar Sonnet como padrão e reservar Opus para decisões críticas |
| Falha ao recuperar de um checkpoint | Estado complexo do Git | Pressionar `Esc` duas vezes para reverter ou usar o comando `/rewind` |
| Revisão não obtém `PASS` | Apontamentos `Critical`/`High` permanecem abertos | Corrigir conforme as propostas dos apontamentos e solicitar nova revisão |
| Espera circular entre agentes | Agentes mutuamente dependentes aguardando ao mesmo tempo | Conferir detecção de anomalia do `progress-monitor` e reiniciar o agente à força pelo Lead Agent |
| Testes de desempenho abaixo da meta | Existência de gargalos | Identificar os gargalos nos resultados do k6 e solicitar correção sob a dimensão R5 (desempenho) |
| Falha no build do contêiner | Erro de configuração no `Dockerfile` | Solicitar correção ao `architect` junto com o resultado da varredura de contêiner |

#### 12.2 Diretrizes de Gestão de Custos

No Agent Teams, cada agente consome tokens de forma independente. Diretrizes para otimização de custos:

1. **Escolha de modelo:** utilizar `sonnet` por padrão (melhor custo-benefício) e reservar `opus` para decisões complexas como arquitetura, segurança e revisão de qualidade
2. **Limite de agentes simultâneos:** recomenda-se manter de 3 a 5 agentes simultâneos no Agent Teams; acima disso, a relação custo-benefício diminui
3. **Gestão de contexto:** usar `/compact` oportunamente para comprimir contexto desnecessário
4. **Acompanhamento de custos:** registrar o consumo de tokens de API em `project-management/progress/cost-log.json` e agir ao atingir 80% do orçamento

---

### Capítulo 13: Boas Práticas e Precauções

#### 13.1 Boas Práticas

1. **Melhorar continuamente o `CLAUDE.md`:** acrescentar regras e padrões descobertos durante o projeto, refletindo os resultados do comando `retrospective`
2. **Aproveitar o Git:** o Claude Code integra-se estreitamente ao Git; faça commits frequentes combinados com checkpoints para avançar com segurança
3. **Respeitar rigorosamente a estratégia de branches:** no desenvolvimento paralelo com Agent Teams, combinar branches `feature/` e `worktree` evita conflitos de arquivos
4. **Construir confiança gradualmente:** começar por tarefas pequenas para observar o comportamento do Claude Code e ampliar gradualmente o escopo delegado
5. **Escrever definições de agentes concretas:** descrições (`description`) ambíguas provocam acionamento incorreto de agentes
6. **Delimitar fronteiras de arquivos com clareza:** no Agent Teams, separar claramente os diretórios de cada agente evita conflitos de escrita
7. **Padrão `Plan → Execute`:** antes de acionar o Agent Teams, planejar com `/plan` e repassar à equipe após revisão é o padrão mais eficaz
8. **Não pular review gates:** avançar com apontamentos `Critical`/`High` abertos multiplica o retrabalho nas fases seguintes
9. **Implementar observabilidade junto com o código:** adicionar logs, métricas e tracing posteriormente na fase `implementation` tende a introduzir falhas de design
10. **Sempre confirmar alterações de IaC:** alterações em infraestrutura são difíceis de reverter; execute-as somente após aprovação do usuário

#### 13.2 Precauções e Restrições

1. **Agent Teams é um recurso experimental:** suas especificações podem mudar; teste suficientemente antes de usar em produção
2. **Autonomia total não é garantida:** o Claude Code ocasionalmente solicitará confirmação ao usuário; trata-se de uma decisão de design voltada à segurança, não pressuponha execução 100% desassistida
3. **Consciência de custos:** a execução paralela no Agent Teams eleva o consumo de tokens; recomenda-se estimar custos previamente
4. **A validação final de segurança cabe a humanos:** revisões de segurança por IA são úteis, mas sistemas críticos exigem verificação final por especialistas humanos em segurança
5. **Gestão de privilégios em integrações externas:** ao conectar serviços externos via MCP, configure o menor escopo de permissões possível
6. **Limites dos testes de sistema:** testes E2E com interação de UI ou que dependam de infraestrutura real podem ser difíceis de executar apenas com o Claude Code; utilize MCP como Puppeteer ou validação manual pelo usuário quando necessário
7. **Cautela na aplicação de IaC:** alterações de infraestrutura como `terraform apply` devem sempre passar por aprovação do usuário, com atenção redobrada a alterações de schema em bancos de dados de produção
8. **Evolução de versões de modelos:** este manual foi escrito para Opus 4.6 / Sonnet 4.6; caso as versões dos modelos mudem, consulte os IDs de modelo mais recentes na documentação oficial

---

### Capítulo 14: Tutorial Prático (Desenvolvendo um Aplicativo Web Quase Totalmente no Automático)

#### 14.1 Passo 1: Preparação do Projeto

```bash
mkdir my-web-app
cd my-web-app
git init
git checkout -b develop
```

#### 14.2 Passo 2: Criar `user-order.md`

**`user-order.md`:**

```markdown
# O que eu quero construir

## O que você quer construir?
Um aplicativo web para gerenciar tarefas de equipe. Quero criar tarefas, atribuir responsáveis, definir prazos e visualizar o progresso em um dashboard.

## Por quê?
A gestão de tarefas da equipe está centralizada em planilhas Excel de forma personalista e ninguém sabe o que cada pessoa está fazendo. Não há visibilidade do progresso.

## Outras preferências
Quero usar via web. Seria ótimo poder consultar também pelo celular. Previsto para uso interno por cerca de 5 a 20 pessoas.
```

#### 14.3 Passo 3: Revisar a Proposta de `CLAUDE.md`

Ao executar `/full-auto-dev`, a IA lê `user-order.md` na fase `setup` e propõe um `CLAUDE.md` adequado ao projeto (incluindo stack tecnológica, convenções de código, diretrizes de segurança e estratégia de branches). Revise o conteúdo e aprove-o.

#### 14.4 Passo 4: Posicionar Agentes e Comandos

Aloque as definições de agentes do Capítulo 7 em `.claude/agents/` e os comandos do Capítulo 8 em `.claude/commands/`. Em especial, **não se esqueça de incluir `architect.md`** (indispensável para detalhar os Ch3-6 da especificação e gerar a especificação OpenAPI).

#### 14.5 Passo 5: Iniciar o Desenvolvimento Totalmente Automatizado

```bash
claude
> /full-auto-dev
```

A partir daí, o Claude Code executa automaticamente:

1. `setup`: validação de `user-order.md` → proposta de `CLAUDE.md` → avaliação de processos condicionais → confirmação do usuário
2. `planning`: criação dos Ch1-2 da especificação com base em `user-order.md` + `process-rules/spec-template.md` → revisão R1 → solicitação de aprovação da especificação ao usuário
3. `dependency-selection`: avaliação e seleção de dependências externas (condicional — se integração com HW, IA/LLM ou requisitos de framework estiverem ativos) → aprovação do usuário
4. `design`: elaboração paralela de detalhamento dos Ch3-6, especificação OpenAPI, design de segurança, design de observabilidade e WBS → revisão de design
5. `implementation`: implementação de código e testes em paralelo segundo a estratégia de branches Git → revisão de código → varreduras SCA e de segredos
6. `testing`: garantia de qualidade monitorando curva de execução de testes e `defect curve` → testes de desempenho → revisão de testes
7. `delivery`: revisão final → build de contêiner, deploy e smoke tests → elaboração do relatório final e convite ao usuário para os testes de aceitação

O usuário participa apenas na confirmação da fase `setup`, aprovação da especificação, aprovação do `apply` de IaC e testes de aceitação (além de eventuais decisões importantes ao longo do percurso).

#### 14.6 Passo 6: Testes de Aceitação

Seguindo o roteiro de testes de aceitação produzido pelo Claude Code, o usuário realiza a verificação final. Caso encontre problemas, solicita ajustes e o Claude Code executa a correção automaticamente.

---

## Apêndices

### Apêndice A: Diagrama de Comunicação entre Agentes

**Fluxo de comunicação do Agent Teams:**

```mermaid
sequenceDiagram
    participant User as Usuário
    participant Lead as Lead Agent
    participant SRS as SRS Agent
    participant Arch as Architect Agent
    participant Sec as Security Agent
    participant Impl as Implementation Agent
    participant Test as Test Agent
    participant Review as Review Agent
    participant PM as PM Agent

    User->>Lead: Apresentação do conceito
    Lead->>SRS: Solicita criação da especificação Ch1-2
    SRS->>Lead: Reporta conclusão dos Ch1-2
    Lead->>Review: Solicita revisão R1 dos Ch1-2
    Review->>Lead: Reporta resultado da revisão (PASS)
    Lead->>User: Solicita aprovação da especificação
    User->>Lead: Aprova especificação

    par Fase de Design em Paralelo
        Lead->>Arch: Solicita detalhamento Ch3-6 + OpenAPI + design de observabilidade
        Lead->>Sec: Solicita design de segurança
        Lead->>PM: Solicita WBS
    end

    Arch->>Sec: Compartilha definição de interfaces de API
    Sec->>Arch: Compartilha requisitos de segurança
    Arch->>Lead: Reporta conclusão de Ch3-6 + OpenAPI
    Lead->>Review: Solicita revisão R2/R4/R5 de Ch3-4
    Review->>Lead: Reporta resultado da revisão (PASS)

    par Fase de Implementação em Paralelo
        Lead->>Impl: Solicita implementação de módulos (branch feature/)
        Lead->>Test: Solicita preparação de testes
    end

    Impl->>Test: Notifica conclusão do Módulo A
    Test->>Impl: Reporta pontos de falha nos testes
    Impl->>Test: Notifica conclusão das correções
    Test->>Review: Reporta aprovação de todos os testes
    Review->>Lead: Reporta conclusão da revisão de código (R2-R5)
    Lead->>Sec: Solicita varredura SCA
    Sec->>Lead: Reporta resultado (0 Critical/High)
    Lead->>Test: Solicita testes de desempenho
    Test->>Lead: Reporta resultado (NFRs atingidos)
    PM->>Lead: Reporta conclusão de todas as etapas
    Lead->>Review: Solicita revisão final R1-R6
    Review->>Lead: Reporta revisão final (PASS)
    Lead->>User: Solicita confirmação do diff de IaC
    User->>Lead: Aprova apply de IaC
    Lead->>Lead: Executa deploy e smoke tests
    Lead->>User: Entrega relatório final e solicita testes de aceitação
```

---

### Apêndice B: Schema de Dados de Gestão de Progresso

**Definição do schema JSON de gestão de progresso (`status-schema.json`):**

```json
{
  "project_status": {
    "project_name": "string",
    "last_updated": "ISO8601 datetime",
    "current_phase": "setup | planning | dependency-selection | design | implementation | testing | delivery | operation",
    "overall_progress_percent": "number (0-100)",
    "wbs": {
      "total_tasks": "number",
      "completed_tasks": "number",
      "in_progress_tasks": "number",
      "blocked_tasks": "number"
    },
    "test_metrics": {
      "total_test_cases": "number",
      "executed": "number",
      "passed": "number",
      "failed": "number",
      "skipped": "number",
      "coverage_percent": "number"
    },
    "performance_metrics": {
      "nfr_total": "number",
      "nfr_passed": "number",
      "p95_latency_ms": "number",
      "error_rate_percent": "number"
    },
    "defect_metrics": {
      "total_found": "number",
      "total_fixed": "number",
      "open_critical": "number",
      "open_high": "number",
      "open_medium": "number",
      "open_low": "number"
    },
    "review_metrics": {
      "critical_open": "number",
      "high_open": "number",
      "medium_open": "number",
      "low_open": "number"
    },
    "security_metrics": {
      "sast_critical": "number",
      "sast_high": "number",
      "sca_critical": "number",
      "sca_high": "number"
    },
    "cost_metrics": {
      "budget_usd": "number",
      "spent_usd": "number",
      "percent_used": "number"
    },
    "risk_items": [
      {
        "id": "string",
        "description": "string",
        "severity": "critical | high | medium | low",
        "mitigation": "string"
      }
    ],
    "next_actions": ["string"]
  }
}
```

O PM Agent atualiza `project-management/progress/progress-report.json` de acordo com este schema. O Lead Agent consulta esses dados para acompanhar o progresso geral.

---

### Apêndice C: Referência Rápida

#### Lista de Principais Comandos

| Comando | Finalidade |
| --- | --- |
| `claude` | Iniciar o Claude Code em modo interativo |
| `claude -p "instrução"` | Execução pontual em modo headless |
| `claude --worktree` | Iniciar em um Git Worktree independente |
| `claude --agent agent-name` | Iniciar atuando como o agente especificado |
| `claude --resume` | Retomar a sessão anterior |
| `/plan` | Alternar para modo de planejamento |
| `/compact` | Comprimir o contexto da conversa |
| `/rewind` | Reverter para um checkpoint |
| `/model` | Alternar o modelo utilizado |
| `/init` | Executar análise inicial do projeto |
| `/full-auto-dev` | Iniciar o desenvolvimento quase totalmente automatizado (`setup` a `delivery`) |
| `/check-progress` | Verificar e relatar o progresso do desenvolvimento |
| `/retrospective` | Realizar retrospectiva e aplicar medidas preventivas (recomendado) |

#### Lista de Agentes Customizados

| Nome do agente | Papel | Modelo | Categoria |
| --- | --- | --- | --- |
| `srs-writer` | Criação dos Ch1-2 da especificação (Foundation e Requirements) | `opus` | Core |
| `architect` | Detalhamento dos Ch3-6 da especificação, especificação OpenAPI e design de migrações | `opus` | Core |
| `security-reviewer` | Design de segurança, revisão de vulnerabilidades e SCA | `opus` | Core |
| `test-engineer` | Criação e execução de testes, testes de desempenho e medição de cobertura | `sonnet` | Core |
| `review-agent` | Revisão sob princípios de engenharia de SW, concorrência e desempenho (R1 a R6) | `opus` | Core |
| `progress-monitor` | Gestão de progresso, WBS, métricas de qualidade, custos e monitoramento de agentes | `sonnet` | Core |
| `change-manager` | Recebimento, análise de impacto e registro de solicitações de mudança | `sonnet` | Gestão de processos |
| `risk-manager` | Identificação, avaliação e gestão de mitigações de riscos | `sonnet` | Gestão de processos |
| `license-checker` | Verificação de compatibilidade de licenças OSS | `haiku` | Gestão de processos |

#### Variáveis de Ambiente

| Variável | Descrição |
| --- | --- |
| `CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1` | Habilita o Agent Teams |
| `ANTHROPIC_API_KEY` | Chave de API (para uso em CI/CD) |

#### Recursos Oficiais

| Recurso | Link |
| --- | --- |
| Documentação do Claude Code | [Documentação oficial do Claude Code](https://code.claude.com/docs/en/overview) |
| GitHub do Claude Code | [Repositório oficial do Claude Code no GitHub](https://github.com/anthropics/claude-code) |
| Lista de servidores MCP | [Repositório oficial de servidores MCP](https://github.com/modelcontextprotocol/servers) |
| Documentação da Claude API | [Documentação oficial da Claude API](https://docs.claude.com) |

---

> **Aviso legal (*Disclaimer*):** este manual foi elaborado com base nas informações públicas do Claude Code vigentes em fevereiro de 2026. Por incluir recursos experimentais como Agent Teams, consulte sempre a versão mais recente da documentação oficial quanto ao comportamento efetivo. Além disso, o desenvolvimento automatizado por IA não substitui completamente a validação final por humanos; recomenda-se especialmente a revisão por especialistas humanos em segurança e sistemas críticos de missão. A aplicação de IaC (alterações de infraestrutura) deve sempre passar pela aprovação prévia do usuário.
