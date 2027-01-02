# Template de Desenvolvimento de Software Quase Totalmente Automatizado

Um template de projeto que **automatiza quase totalmente** o processo de desenvolvimento de software utilizando recursos multiagente de agentes de codificação com IA. O usuário realiza apenas três atividades: descrever o conceito, tomar decisões-chave e aceitar os entregáveis.

## Suporte a Plataformas de IA

A configuração padrão tem como alvo o **Claude Code** (Anthropic), mas o framework é portável para outros agentes de codificação com IA.

| Status | Plataforma |
| --- | --- |
| Pronto para uso | Claude Code |
| Guia de portabilidade disponível | OpenAI Codex CLI, Gemini CLI, Cursor, Windsurf, Cline, Roo Code, Aider |

**Peça à sua IA para ler o [Guia de Portabilidade](process-rules/porting-guide.md) e realizar a conversão automática.** Se ela não conseguir lidar com isso, não conseguirá operar este framework.

## Idioma dos documentos

A documentação mantida tem uma única versão em português do Brasil (PT-BR), com nomes de arquivo sem sufixo de idioma. Identificadores de interfaces, tipos documentais e comandos mantêm a grafia definida pelos respectivos contratos.

## Início Rápido

### 1. Preparar o ambiente

Abra o Claude Code na pasta que contém este README. As regras ficam em `process-rules/`, os agentes em `.claude/agents/` e os comandos em `.claude/commands/`.

Para habilitar o GitHub, configure `GITHUB_MCP_TOKEN` no ambiente. Para o Slack, conclua a autenticação em `/mcp` com a integração aprovada para o workspace. Consulte a [configuração oficial do Slack](https://docs.slack.dev/ai/slack-mcp-server/connect-to-claude/).

### 2. Alterar a plataforma de IA (pule se estiver usando o Claude Code)

Peça à sua IA para ler o [Guia de Portabilidade](process-rules/porting-guide.md) e realizar a conversão automática. Consulte a seção [Alterando a Plataforma de IA](#alterando%20a%20plataforma%20de%20ia) para mais detalhes.

### 3. Descrever o que você deseja construir

Escreva seu conceito no arquivo `user-order.md`:

```markdown
# O que eu quero construir

## O quê?
Um aplicativo web para gerenciar tarefas de equipe — criar tarefas, atribuir membros, definir prazos e visualizar o progresso em um dashboard.

## Por quê?
O trabalho fica isolado entre os indivíduos e ninguém sabe quem está fazendo o quê. O acompanhamento baseado em Excel atingiu seus limites.

## Outras preferências
Baseado em web. Seria bom ter boa compatibilidade com dispositivos móveis.
```

### 4. Iniciar

```text
/full-auto-dev
```

A IA propõe uma configuração de projeto, conduz uma entrevista estruturada, gera uma especificação e prossegue pelas etapas de design, implementação, testes e entrega — tudo automaticamente.

## Alterando a Plataforma de IA

Se você não estiver usando o Claude Code, peça à sua IA para ler o [Guia de Portabilidade](process-rules/porting-guide.md) e realizar a conversão automática. Aproximadamente:

- ~70% dos arquivos são portáveis — nenhuma alteração necessária
- ~15% exigem localizar e substituir (nomes de fornecedores, nomes de modelos, caminhos)
- ~15% exigem conversão de formato (apenas o YAML frontmatter — o corpo do prompt é reutilizável)

## Documentação

- [Regras de Processo](process-rules/full-auto-dev-process-rules.md)
- [Regras de Gestão Documental](process-rules/full-auto-dev-document-rules.md)
- [Guia de Portabilidade](process-rules/porting-guide.md)
- [Formato de Especificação Minimalista](essays/anms-essay.md) e [especificação em grafo](essays/angs-essay.md)
- [Modelo de especificação](process-rules/spec-template.md)
- [Matriz de auditoria](project-records/reviews/audit-inconsistencies.md)
