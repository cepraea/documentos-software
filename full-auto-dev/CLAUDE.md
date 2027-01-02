# Projeto: [Nome do Projeto]

> **Nota de template:** os campos entre colchetes `[...]` são propostos e preenchidos automaticamente pelo agente `lead` na fase `setup` a partir de `user-order.md` e aprovados pelo usuário antes do início da fase `planning`.

## Visão Geral do Projeto

[Descreva aqui o conceito apresentado pelo usuário]

## Diretrizes de Desenvolvimento

- Este projeto avança por meio de desenvolvimento quase totalmente automatizado
- As confirmações com o usuário limitam-se apenas a decisões importantes
- Decisões técnicas menores são tomadas de forma autônoma pelo Claude Code
- As especificações são geradas em `docs/spec/` (selecionando o formato `ANMS`, `ANPS` ou `ANGS` conforme o porte do projeto). Os demais artefatos de design são gerados em Markdown sob `docs/`
- Documentos de processo (estado do pipeline, handoff, progresso) são gerados em `project-management/`
- Registros de processo (revisões, decisões, riscos, `defect`, CR, rastreabilidade) são gerados em `project-records/`
- O código-fonte é alocado em `src/`, os testes em `tests/` e a IaC em `infra/`
- Para regras operacionais, consulte os seguintes arquivos:
  - `process-rules/full-auto-dev-process-rules.md` (Regras de processo: definição de fases e gestão da qualidade)
  - `process-rules/full-auto-dev-document-rules.md` **v0.0.0** (Regras de gestão documental: nomenclatura, estrutura de blocos e versionamento; pré-release anterior à PoC)
  - `process-rules/agent-list.md` (Lista de agentes: catálogo, ownership e fluxo de dados)
  - `process-rules/prompt-structure.md` (Convenção de estrutura de prompts: `S0`-`S6`)
  - `process-rules/glossary.md` (Glossário: justificativa de seleção, critérios para abreviações e distinção entre pares confusos)
  - `process-rules/defect-taxonomy.md` (Taxonomia de termos de defeitos: definição e uso de `error`/`fault`/`failure`/`defect`/`incident`/`hazard`)
  - `process-rules/review-standards.md` (Convenção de critérios de revisão: `R1`-`R6`)

## Configurações de Idioma

- `project_language`: `pt` (português do Brasil)
- `translation_languages`: `[]`
- Documentação canônica do framework: português do Brasil, sem sufixo.
- Arquivos no idioma principal não possuem sufixo. Apenas versões traduzidas recebem `-{lang}.md`
- Nomes de campos e namespaces são fixos em inglês. Valores de campos, `Detail Block` e prompts de agentes são redigidos no idioma principal

## Seleção do Formato de Especificação

Selecione o formato de especificação conforme o porte do projeto:

| Nível | Sigla | Nome Oficial | Representação | Porte |
| --- | --- | --- | --- | --- |
| 1 | `ANMS` | AI-Native Minimal Spec | Arquivo Markdown único | Cabe em 1 janela de contexto |
| 2 | `ANPS` | AI-Native Plural Spec | Múltiplos arquivos Markdown + `Common Block` | Não cabe em 1 janela, sem necessidade de GraphDB |
| 3 | `ANGS` | AI-Native Graph Spec | GraphDB + Git (MD como visualização) | Grande porte |

- Template: `process-rules/spec-template.md`
- Avaliar o porte em conjunto com o usuário na fase `setup` e decidir o formato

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

- Branch principal: `main` (commit direto proibido)
- Branch de desenvolvimento: `develop` (branch de integração)
- Branch de funcionalidade: `feature/{numero-da-issue}-{descricao}` (ramificada a partir de `develop`)
- Branch de correção de `defect`: `fix/{numero-da-issue}-{descricao}`
- Branch de release: `release/v{versao}` (ramificada a partir de `develop`)
- Merge de PR: `develop` → `main` permitido somente após `PASS` do `review-agent`
- Implementação paralela com Agent Teams: utilizar `git worktree`, com cada agente trabalhando em sua própria branch dedicada

## Convenções de Código

- [Regras específicas do projeto]
- Seguir a configuração do ESLint
- Adicionar comentários JSDoc em todas as funções públicas
- Realizar tratamento de erros de forma explícita
- Utilizar logs estruturados (formato JSON) (`console.log` é proibido)
- **Nomeação é Kotodama (o poder das palavras):** termos genéricos sem significado como `type`, `data`, `info` e `value` são proibidos. O nome deve transmitir imediatamente "o que aquilo é". Qualifique o tipo pelo domínio (ex.: `status` → `decision_status`)
- **Princípio de posicionamento de prompts de IA/LLM:** prompts do produto ficam sob `src/` (equivalentes a código-fonte). Prompts que operam o projeto ficam sob `.claude/` (camada meta). Não misturar

## Requisitos de Segurança

- Contramedidas contra o OWASP Top 10 são obrigatórias
- Utilizar JWT para autenticação
- Validar obrigatoriamente todos os valores de entrada
- Utilizar consultas parametrizadas como prevenção contra SQL Injection
- SAST: CodeQL (executado automaticamente via GitHub Actions)
- SCA: `npm audit` / Snyk (executar obrigatoriamente ao adicionar dependências)
- Varredura de segredos: `git-secrets` ou `truffleHog` (hook de pré-commit)
- Resultados de varredura: registrar em `project-records/security/` (SAST/SCA/varredura de segredos)

## Política de Licenças

- **Licença do produto:** [ex.: MIT / Proprietária]
- **Dependências permitidas:** `MIT`, `BSD-2-Clause`, `BSD-3-Clause`, `Apache-2.0`, `ISC`
- **Dependências condicionais:** `LGPL` e `MPL-2.0` (somente com linkagem dinâmica ou isolamento em nível de arquivo, mediante registro em `license-report.md`)
- **Dependências sujeitas a escalonamento obrigatório ao usuário:** `GPL v2/v3`, `AGPL`, `SSPL`, licenças proprietárias ou desconhecidas
- **Atribuição obrigatória:** gerar e manter atualizado o arquivo `THIRD-PARTY-LICENSES` / `NOTICE` na fase `delivery` com base em `project-records/licenses/license-report.md`

## Diretrizes de Testes

- Meta de cobertura: 80% ou superior
- Testes unitários: toda a lógica de negócios (taxa de aprovação de 95% ou superior)
- Testes de integração: endpoints de API (taxa de aprovação de 100%)
- Testes E2E: principais fluxos de usuário
- Testes de desempenho: validar metas numéricas de requisitos não funcionais com k6

## Documentação de API

- Gerar no formato OpenAPI 3.0 em `docs/api/`
- O agente `architect` gera a documentação simultaneamente ao detalhamento do Ch3 da especificação
- Após a conclusão da implementação, o `test-engineer` verifica a consistência com os endpoints

## Requisitos de Observabilidade

- Logs: formato JSON estruturado, em 4 níveis (`DEBUG`/`INFO`/`WARN`/`ERROR`)
- Métricas: instrumentar métricas RED (Rate/Error/Duration) em todas as APIs
- Tracing: rastreamento de requisições com OpenTelemetry
- Alertas: acionar alertas quando a taxa de erro ultrapassar 1% ou a latência P99 exceder o SLA

## Configuração de Agent Teams

Ao trabalhar com Agent Teams, utilize as seguintes definições de papéis:

- **Lead Agent (`orchestrator`)**: orquestração geral do projeto. Gerencia `pipeline-state.md`, `executive-dashboard.md`, `final-report.md` e registros de `decision`. Controla transições de fase e quality gates. Definido em `.claude/agents/lead.md`
- **SRS Agent (`srs-writer`)**: cria a especificação em `docs/spec/` com base em `user-order.md` (formato de 3 perguntas) e `process-rules/spec-template.md` (Ch1-2 Foundation e Requirements; formato definido na fase `setup`). Estrutura o conceito do usuário
- **Architect Agent (`architect`)**: detalha os Ch3-6 da especificação em `docs/spec/` (Architecture, Specification, Test Strategy e Design Principles). Gera a especificação OpenAPI em `docs/api/`
- **Security Agent (`security-reviewer`)**: elabora o design de segurança em `docs/security/`. Realiza revisão de vulnerabilidades no código implementado. Registra resultados de varredura em `project-records/security/` como `security-scan-report`
- **Implementer Agent (`implementer`)**: implementa o código sob `src/`. Segue os documentos de design e respeita Clean Architecture e DIP. Também cria testes unitários
- **Test Agent (`test-engineer`)**: cria e executa testes sob `tests/`. Gera relatórios de cobertura
- **Review Agent (`review-agent`)**: publica relatórios de revisão em `project-records/reviews/`. Revisa sob as dimensões `R1` a `R6` (princípios de engenharia de software, concorrência e desempenho) e bloqueia a transição para a fase seguinte até zerar apontamentos `Critical` e `High`
- **PM Agent (`progress-monitor`)**: publica relatórios de progresso em `project-management/progress/`. Gerencia WBS, `defect curve` e custos
- **Change Manager Agent (`change-manager`)**: registra solicitações de mudança originadas pelo usuário após a aprovação da especificação em `project-records/change-requests/` e realiza análise de impacto. Casos com `impact_level=high` exigem aprovação obrigatória do usuário. Mudanças técnicas originadas pela IA são gerenciadas via `defect` ou `decision`
- **Risk Manager Agent (`risk-manager`)**: registra entradas de risco em `project-records/risks/` e gerencia `risk-register.md`. Pontuação `score >= 6` exige notificação ao usuário
- **License Checker Agent (`license-checker`)**: verifica compatibilidade de licenças ao adicionar bibliotecas dependentes e gerencia avisos de atribuição
- **Kotodama-kun Agent (`kotodama-kun`)**: verifica se a terminologia e a nomenclatura dos artefatos estão em conformidade com o glossário do framework e o glossário do projeto

## Critérios para Decisões Importantes

Solicite confirmação ao usuário nos seguintes casos:

- Escolhas fundamentais de arquitetura
- Seleção de dependências externas (HW/AI/frameworks) na fase `dependency-selection`
- Seleção de serviços ou APIs externos
- Alterações significativas no modelo de segurança
- Aplicação de alterações de infraestrutura (`terraform apply` / IaC)
- Decisões que impactem orçamento ou cronograma
- Casos em que a ambiguidade nos requisitos permita múltiplas interpretações
- Ocorrência de risco com pontuação igual ou superior a 6
- Alcance de 80% do orçamento de custos
- Solicitações de mudança com nível de impacto `High`

O Claude Code pode decidir de forma autônoma nos seguintes casos:

- Seleção de versão específica de bibliotecas
- Diretrizes de refatoração de código
- Design de casos de teste
- Estruturação de documentos
- Método de correção de `defect`

## Configurações de Processos Obrigatórios (consulte o Capítulo 3 de `process-rules/full-auto-dev-process-rules.md`)

- Gestão de mudanças: mudanças após aprovação da especificação são tratadas pelo agente `change-manager`
- Gestão de riscos: criar o registro de riscos ao concluir a fase `planning` e atualizá-lo no início de cada fase
- Rastreabilidade: registrar o mapeamento ID de Requisito → ID de Design → ID de Teste em `project-records/traceability/`
- Gestão de problemas: registrar cada `defect` como ticket de `defect` em `project-records/defects/` e realizar análise de causa raiz
- Gestão de licenças: executar o agente `license-checker` ao adicionar bibliotecas dependentes
- Registros de auditoria: registrar decisões importantes em `project-records/decisions/`
- Gestão de custos: registrar o consumo de tokens de API em `project-management/progress/cost-log.json`

## Processos Condicionais (decididos na fase `setup`)

Ative os itens abaixo apenas quando a condição correspondente existir:

- Pesquisa regulatória/legal: [Ativo/Inativo] - Motivo: [Descrever]
- Pesquisa de patentes: [Ativo/Inativo] - Motivo: [Descrever]
- Pesquisa de tendências tecnológicas: [Ativo/Inativo] - Motivo: [Descrever]
- Segurança funcional (HARA/FMEA/FTA): [Ativo/Inativo] - Motivo: [Descrever]
- Acessibilidade (WCAG 2.1): [Ativo/Inativo] - Motivo: [Descrever]
- Integração com HW: [Ativo/Inativo] - Motivo: [Descrever]
- Integração com IA/LLM: [Ativo/Inativo] - Motivo: [Descrever]
- Definição de requisitos de framework: [Ativo/Inativo] - Motivo: [Descrever]
- Gestão de processo produtivo de HW: [Ativo/Inativo] - Motivo: [Descrever]
- Internacionalização/localização do produto (i18n/l10n): [Ativo/Inativo] - Motivo: [Descrever]
- Obtenção de certificações: [Ativo/Inativo] - Motivo: [Descrever]
- Operação e manutenção: [Ativo/Inativo] - Motivo: [Descrever]

## Formato Básico de Documentos (MCBSMD)

- Entregue todo o conteúdo **como um único bloco de código Markdown** para que possa ser copiado de uma só vez.
- **Envolva todo o Markdown com seis crases (` `````` `) no início e no fim.** Especifique a linguagem como `markdown`.
- **Utilize essas seis crases apenas uma vez, como delimitador mais externo.**
- **Nunca gere especulações ou invenções.** Se algo não estiver claro ou exigir investigação, declare isso explicitamente.
- Este método chama-se **MCBSMD** (*Multiple Code Blocks in a Single Markdown*).

### Regras para Blocos de Código e Diagramas

- Como regra geral, utilize Mermaid para diagramas. Utilize PlantUML apenas quando o diagrama não puder ser expresso em Mermaid.
- Quaisquer diagramas ou códigos de software dentro do Markdown devem ser envolvidos individualmente em seus próprios blocos de código usando três crases (` ``` `).
- Cada bloco de código deve especificar a linguagem ou o tipo de arquivo (por exemplo, ` ```python ` ou ` ```mermaid `).
- Cada bloco de código ou diagrama deve ser precedido por um título descritivo no formato **título:** (por exemplo, `**Arquitetura do Sistema:**`, `**Fluxo de Login:**`).
- Siga sempre a estrutura abaixo para todo bloco de código ou diagrama:

  > **título:**
  >
  > ```language
  > (conteúdo do código ou diagrama aqui, sem truncamento ou abreviação)
  > ```
  >
  > Escreva a explicação do bloco de código aqui, imediatamente após o bloco, depois de uma linha em branco.

- Não escreva explicações dentro dos blocos de código.
- Em identificadores de nós de diagramas, utilize caracteres alfanuméricos e sublinhados (`_`) por padrão; texto simples não-ASCII (sem espaços) é permitido quando necessário. Símbolos especiais (por exemplo, `\`, `/`, `|`, `<`, `>`, `{`, `}`) são proibidos em identificadores e textos livres, **com exceção explícita da tag `<br/>` dentro de strings entre aspas no Mermaid e de `\n` no PlantUML para quebras de linha**.
- Gere todo o conteúdo dos diagramas sem omissões. Nunca utilize `...` ou qualquer forma abreviada.

### Regras de Rótulos e Notação em Diagramas

- Todas as setas e linhas de relacionamento em diagramas DEVEM possuir rótulos. Siga estas regras de notação:
  1. Mermaid `flowchart` e `graph`: posicione o rótulo dentro da seta usando pipes (por exemplo, `A -->|Rótulo| B`)
  2. Outros diagramas Mermaid e todo PlantUML: posicione o rótulo após a seta usando dois-pontos (por exemplo, `A --> B : Rótulo`)
- Para quebras de linha em rótulos ou textos de nós:
  1. Mermaid: utilize `<br/>` dentro de uma string entre aspas (por exemplo, `A -->|"Linha1<br/>Linha2"| B`, `A["Linha1<br/>Linha2"]`)
  2. PlantUML: utilize `\n` (por exemplo, `A -> B : Linha1\nLine2`)

### Regras Matemáticas

- Utilize notação padrão LaTeX para todas as fórmulas matemáticas.
  1. Matemática inline: utilize sempre cifrões simples. Insira um espaço antes do `$` de abertura e um espaço depois do `$` de fechamento (por exemplo, `A função é $y = x + 1$ aqui.`)
  2. Equações em bloco: posicione sempre `$$` em linha própria, acima e abaixo da fórmula.
     Exemplo:

     > $$
     > E = mc^2
     > $$
