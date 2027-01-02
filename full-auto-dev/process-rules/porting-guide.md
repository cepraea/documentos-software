# Guia de Portabilidade: Procedimentos de Adaptação para Outras Plataformas de IA

## Objetivo

Este framework (`claude-code-full-auto-dev`) foi construído sobre o Claude Code, mas seu valor essencial reside nas regras de processo (`process-rules/`) e na estrutura de prompts (`S0-S6`). O frontmatter específico de CLI e a estrutura de diretórios são apenas uma "casca" com diferenças pequenas o suficiente para que a IA de destino consiga convertê-las de forma autônoma.

**O público-alvo deste guia é a própria IA.** Não há necessidade de um humano converter os arquivos manualmente um por um. Basta instruir a plataforma de IA de destino a ler este guia e executar a conversão automática. Uma IA incapaz de realizar essa tarefa não tem capacidade para operar este framework.

## Classificação de Arquivos

### Sem Necessidade de Alteração (Portáveis)

Os arquivos a seguir não dependem da plataforma de IA e devem ser utilizados como estão:

| Caminho | Conteúdo |
| --- | --- |
| `docs/` | Especificações e documentos de design (artefatos gerados) |
| `src/` | Código-fonte |
| `tests/` | Código de testes |
| `infra/` | Código de IaC |
| `project-management/` | Progresso e WBS |
| `project-records/` | Registros de revisões, decisões e riscos |
| `process-rules/glossary.md` | Glossário |
| `process-rules/defect-taxonomy.md` | Classificação de defeitos |
| `process-rules/review-standards.md` | Critérios de revisão (`R1-R6`) |
| `process-rules/spec-template.md` | Modelo de especificação |
| `process-rules/prompt-structure.md` | Convenção de estrutura de prompts (`S0-S6`) |
| `user-order.md` | Requisitos do usuário (formato de 3 perguntas) |
| `.mcp.json` | Configuração MCP (padrão aberto) |

### Adaptação por Localizar e Substituir (Nomes de Fornecedores, Modelos e Caminhos)

| Arquivo | Alvos de substituição |
| --- | --- |
| `process-rules/full-auto-dev-process-rules.md` | `"Claude Code"`, `"Agent Teams"`, nomes de modelos (`Opus`/`Sonnet`/`Haiku`) |
| `process-rules/full-auto-dev-document-rules.md` | Caminhos `.claude/agents/` e `.claude/commands/` |
| `process-rules/agent-list.md` | Nomes de modelos na tabela de alocação de modelos |

### Conversão de Formato Necessária

| Tipo | Caminho atual | Conteúdo da conversão |
| --- | --- | --- |
| Arquivo de instruções do projeto | `CLAUDE.md` | Renomear e mover para o arquivo de instruções da plataforma de destino |
| Definições de agentes (12 de projeto e 1 de manutenção) | `.claude/agents/*.md` | Converter o frontmatter (YAML) para o formato de destino; reutilizar o corpo (`S0-S6`) |
| Comandos customizados (3 arquivos) | `.claude/commands/*.md` | Converter para o mecanismo de execução da plataforma de destino |
| Arquivos de configuração | `.claude/settings*.json` | Criar novamente no formato de configuração da plataforma de destino |

## Especificações de Conversão por Plataforma

### Claude Code → OpenAI Codex CLI

| Item | Claude Code | Codex CLI |
| --- | --- | --- |
| Instruções do projeto | `CLAUDE.md` | `AGENTS.md` |
| Definições de agentes | `.claude/agents/*.md` | Integradas em `AGENTS.md` (agente único) |
| Comandos customizados | `.claude/commands/*.md` | Alocados como arquivos de prompt em `prompt/` |
| Configurações | `.claude/settings.json` | Variáveis de ambiente + argumentos de CLI |
| Especificação de modelo | `model: opus` | `--model o3` |
| Multiagente | Agent Teams (execução paralela) | Não suportado (alterar para execução sequencial) |

### Claude Code → Gemini CLI

| Item | Claude Code | Gemini CLI |
| --- | --- | --- |
| Instruções do projeto | `CLAUDE.md` | `GEMINI.md` |
| Definições de agentes | `.claude/agents/*.md` | Integradas em `GEMINI.md` |
| Comandos customizados | `.claude/commands/*.md` | Alocados como arquivos de prompt em `prompt/` |
| Configurações | `.claude/settings.json` | `.gemini/settings.json` |
| Especificação de modelo | `model: opus` | `gemini-2.5-pro` |
| Multiagente | Agent Teams (execução paralela) | Não suportado (alterar para execução sequencial) |

### Claude Code → Cursor

| Item | Claude Code | Cursor |
| --- | --- | --- |
| Instruções do projeto | `CLAUDE.md` | `.cursor/rules/project.mdc` |
| Definições de agentes | `.claude/agents/*.md` | Divididas como arquivos de regras em `.cursor/rules/` |
| Comandos customizados | `.claude/commands/*.md` | Alocados em Notepads |
| Configurações | `.claude/settings.json` | Tela de configurações da IDE |
| Especificação de modelo | `model: opus` | Selecionado nas configurações da IDE |
| Multiagente | Agent Teams (execução paralela) | Background Agent (único) |

### Claude Code → Windsurf

| Item | Claude Code | Windsurf |
| --- | --- | --- |
| Instruções do projeto | `CLAUDE.md` | `.windsurfrules` |
| Definições de agentes | `.claude/agents/*.md` | Integradas em `.windsurfrules` |
| Comandos customizados | `.claude/commands/*.md` | Integrados ao arquivo de regras |
| Configurações | `.claude/settings.json` | Configurações da IDE |
| Especificação de modelo | `model: opus` | Selecionar no painel da plataforma conforme provedor e permissões disponíveis |
| Multiagente | Agent Teams (execução paralela) | Cascade (multietapas interno) |

### Claude Code → Cline

| Item | Claude Code | Cline |
| --- | --- | --- |
| Instruções do projeto | `CLAUDE.md` | `.clinerules` |
| Definições de agentes | `.claude/agents/*.md` | `.cline/` + JSON de definição de modos customizados |
| Comandos customizados | `.claude/commands/*.md` | Integrados aos modos customizados |
| Configurações | `.claude/settings.json` | Configurações da extensão do VS Code |
| Especificação de modelo | `model: opus` | Selecionar no painel da plataforma conforme provedor e permissões disponíveis |
| Multiagente | Agent Teams (execução paralela) | Não suportado (substituir por alternância de modos) |

### Claude Code → Roo Code

| Item | Claude Code | Roo Code |
| --- | --- | --- |
| Instruções do projeto | `CLAUDE.md` | `.roo/rules/project.md` |
| Definições de agentes | `.claude/agents/*.md` | Regras por modo alocadas em `.roo/rules/` |
| Comandos customizados | `.claude/commands/*.md` | Integrados às definições de modos customizados |
| Configurações | `.claude/settings.json` | Configurações da extensão do VS Code |
| Especificação de modelo | `model: opus` | Selecionar no painel da plataforma conforme provedor e permissões disponíveis |
| Multiagente | Agent Teams (execução paralela) | Alternância de modos (pseudomultiagente) |

### Claude Code → Aider

| Item | Claude Code | Aider |
| --- | --- | --- |
| Instruções do projeto | `CLAUDE.md` | `CONVENTIONS.md` |
| Definições de agentes | `.claude/agents/*.md` | Integradas em `CONVENTIONS.md` como descrições de papéis |
| Comandos customizados | `.claude/commands/*.md` | Shell scripts + arquivos de prompt |
| Configurações | `.claude/settings.json` | `.aider.conf.yml` |
| Especificação de modelo | `model: opus` | `model: gpt-4.1` etc. |
| Multiagente | Agent Teams (execução paralela) | Não suportado (alternância manual) |

## Mapeamento Recomendado de Modelos

Mapeamento recomendado ao substituir as especificações de modelos nas definições de agentes:

| Nível do papel | Claude | OpenAI | Google | Uso |
| --- | --- | --- | --- | --- |
| Alto (decisão e design) | `opus` | `o3` | `gemini-2.5-pro` | `lead`, `architect`, `review-agent`, `security-reviewer`, `srs-writer`, `implementer` |
| Médio (trabalho estruturado) | `sonnet` | `gpt-4.1` / `gpt-4.1-mini` | `gemini-2.5-flash` | `test-engineer`, `progress-monitor`, `change-manager`, `risk-manager` |
| Baixo (regras simples) | `haiku` | `gpt-4.1-mini` | `gemini-2.5-flash` | `license-checker`, `kotodama-kun` |

> Ajuste os valores recomendados mediante validação em PoC. O equilíbrio entre capacidade, custo e velocidade de cada modelo varia conforme a plataforma.

## Procedimento de Portabilidade (Exemplo de Instrução para a IA)

Forneça à IA de destino a seguinte instrução:

```text
Este repositório é um framework de desenvolvimento totalmente automatizado para o Claude Code.
Seguindo as especificações de conversão em process-rules/porting-guide.md,
converta-o para [nome da plataforma de destino].

1. Mantenha os arquivos portáveis inalterados
2. Atualize as referências operacionais ao fornecedor em process-rules/, no README.md e nos ensaios aplicáveis. Preserve referências históricas e bibliográficas.
3. Renomeie CLAUDE.md para [nome do arquivo de destino] e reescreva as descrições específicas de fornecedor
4. Extraia o corpo dos prompts (S0-S6) de .claude/agents/*.md e converta-o para [formato de destino]
5. Converta .claude/commands/*.md para [mecanismo de execução de destino]
6. Converta .claude/settings*.json para [formato de configuração de destino]
7. Em uma branch separada, valide a configuração, carregue um agente e execute um fluxo mínimo na plataforma de destino.
8. Preserve a configuração original até a validação passar. Arquive .claude/ somente quando a migração for permanente e não houver suporte simultâneo a Claude Code.
```

## Restrições Estruturais

Em março de 2026, a execução paralela multiagente via Agent Teams é um recurso exclusivo do Claude Code. Em outras plataformas, considere as seguintes alternativas:

- **Execução sequencial:** um único agente assume todos os papéis em sequência (abordagem mais simples)
- **Alternância de modos:** alternar entre papéis usando modos customizados do Cline ou Roo Code
- **Pseudoparalelismo via shell script:** executar múltiplos processos de CLI em paralelo (Aider / Codex CLI)
- **Orquestrador externo:** construir um sistema multiagente próprio utilizando Agent SDK ou equivalente
