---
id:
tipo: "Claude Code no Vs Code"
capitulo: "07"
versao: 
agente:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://code.claude.com/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://code.claude.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Executar agentes em paralelo

> Compare as formas como Claude Code pode assumir múltiplas tarefas simultaneamente: subagentes, visualização de agentes, equipes de agentes, workflows dinâmicos e projetos.

Claude Code tem cinco formas de trabalhar em várias tarefas ao mesmo tempo: [subagentes](https://code.claude.com/docs/pt/sub-agents.md), [visualização de agentes](https://code.claude.com/docs/pt/agent-view.md), [equipes de agentes](https://code.claude.com/docs/pt/agent-teams.md), [workflows dinâmicos](https://code.claude.com/docs/pt/workflows.md) e [projetos](https://code.claude.com/docs/pt/claude-projects.md). Eles diferem em quanto você permanece envolvido, desde orientar cada conversa você mesmo até deixar Claude coordenar um grupo de trabalhadores, e se o trabalho é executado em sua máquina ou na nuvem.

| Abordagem | O que oferece | Use quando |
| :- | :- | :- |
| [Subagentes](https://code.claude.com/docs/pt/sub-agents.md) | Trabalhadores delegados dentro de uma sessão que fazem uma tarefa secundária em seu próprio contexto e retornam um resumo | Uma tarefa secundária inundaria sua conversa principal com resultados de pesquisa, logs ou conteúdos de arquivo que você não consultará novamente |
| [Visualização de agentes](https://code.claude.com/docs/pt/agent-view.md) | Uma tela para despachar e monitorar sessões em execução em segundo plano, aberta com `claude agents`. Prévia de pesquisa | Você tem várias tarefas independentes e quer delegá-las, verificar o status rapidamente e intervir apenas quando uma precisar de você |
| [Equipes de agentes](https://code.claude.com/docs/pt/agent-teams.md) | Múltiplas sessões coordenadas com uma lista de tarefas compartilhada e mensagens entre agentes, gerenciadas por um líder. Experimental e desabilitado por padrão | Você quer que Claude divida um projeto em partes, as atribua e mantenha os trabalhadores sincronizados |
| [Projetos](https://code.claude.com/docs/pt/claude-projects.md) | Uma conversa contínua em claude.ai/code ou no aplicativo desktop. Claude inicia sessões paralelas chamadas threads, fornece a cada uma as instruções do projeto e mostra quais precisam de você. As threads são executadas na nuvem ou, quando você solicita, em seu computador através do Remote Control. Beta público em Pro, Max, Ultra, Team e Enterprise | O trabalho abrange muitas tarefas ao longo de dias ou semanas, deve continuar em execução quando sua máquina está desligada, e você prefere descrevê-lo uma vez em vez de despachar e rastrear cada sessão |
| [Workflows dinâmicos](https://code.claude.com/docs/pt/workflows.md) | Um script que executa muitos subagentes e faz a verificação cruzada de seus resultados, para um trabalho grande demais para coordenar turno a turno ou que precisa de mais de uma passagem | Uma tarefa cresce além de um punhado de subagentes, ou você quer que as descobertas sejam verificadas uma contra a outra: uma auditoria em toda a base de código, uma migração de 500 arquivos, pesquisa com verificação cruzada ou um plano elaborado de vários ângulos |

Em cada abordagem, os trabalhadores são sessões Claude. Para envolver uma ferramenta diferente, exponha-a ao Claude como um [servidor MCP](https://code.claude.com/docs/pt/mcp.md).

Três ferramentas adicionais suportam este trabalho sem serem uma forma de executar agentes em si:

* [Worktrees](https://code.claude.com/docs/pt/worktrees.md) dão a cada sessão um checkout git separado, para que cada sessão paralela edite sua própria cópia dos arquivos. Use-as para sessões que você executa você mesmo. Uma sessão que você despacha da visualização de agentes [move para seu próprio worktree antes de editar arquivos](https://code.claude.com/docs/pt/agent-view.md#how-file-edits-are-isolated), e subagentes que você gera podem cada um receber um também.
* [Mensagens entre sessões](https://code.claude.com/docs/pt/cross-session-messaging.md) permite que Claude liste e envie mensagens para suas outras sessões Claude Code nesta máquina, em outra máquina ou [na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md), para que sessões que você executa você mesmo possam passar descobertas e status entre si.
* [`/batch`](https://code.claude.com/docs/pt/commands) é uma [skill](https://code.claude.com/docs/pt/skills.md) que tem Claude dividir uma grande mudança em 5 a 30 subagentes isolados em worktree. É um uso empacotado de subagentes e worktrees, não um estilo de coordenação separado.

Alguns outros recursos executam Claude sem você dirigir cada passo, mas resolvem um problema diferente do que dividir trabalho entre agentes:

* Um [comando bash em segundo plano](https://code.claude.com/docs/pt/interactive-mode.md#background-bash-commands) executa um comando shell sem bloquear a conversa. Ele não gera um agente.
* Um [subagente bifurcado](https://code.claude.com/docs/pt/sub-agents.md#fork-the-current-conversation) é um subagente que herda seu contexto de conversa completo em vez de começar do zero. É uma forma de gerar um subagente, não uma superfície separada. Inicie um com `/subtask`. Claude também gera um ele mesmo onde [modo de bifurcação](https://code.claude.com/docs/pt/sub-agents.md#turn-fork-mode-on-or-off) está ativado. Para copiar a sessão inteira em uma nova [sessão em segundo plano](https://code.claude.com/docs/pt/agent-view.md#from-inside-a-session) que executa ao lado dela, use `/fork`. Com [visualização de agentes desativada](https://code.claude.com/docs/pt/agent-view.md#turn-off-agent-view), o comando de subagente bifurcado é `/fork` em vez disso e `/subtask` não está disponível.
* Uma [tarefa agendada na nuvem](https://code.claude.com/docs/pt/routines.md) executa uma sessão em um cronograma na nuvem, não em paralelo em sua máquina.

> [!NOTE]
>
> Executar várias sessões ou subagentes simultaneamente multiplica o uso de tokens. Veja [Custos](https://code.claude.com/docs/pt/costs.md) para detalhes de uso e rate limit.

## Escolha uma abordagem

A abordagem correta depende de quem coordena o trabalho, se os trabalhadores precisam se comunicar e se editam os mesmos arquivos:

* **Quem coordena o trabalho?**
  * Claude delega e coleta resultados dentro de uma conversa: [subagentes](https://code.claude.com/docs/pt/sub-agents.md)
  * Você entrega tarefas independentes e verifica depois: [visualização de agentes](https://code.claude.com/docs/pt/agent-view.md)
  * Claude planeja, atribui e supervisiona um grupo de trabalhadores: [equipes de agentes](https://code.claude.com/docs/pt/agent-teams.md), experimental e desabilitado por padrão
  * Um script mantém o plano em vez do julgamento turno a turno de Claude: [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md). Veja [como fluxos de trabalho se comparam a subagentes e skills](https://code.claude.com/docs/pt/workflows.md#when-to-use-a-workflow)
* **Os trabalhadores precisam conversar um com o outro?** Claude pode passar descobertas com [mensagens entre sessões](https://code.claude.com/docs/pt/cross-session-messaging.md) entre sessões que você executa você mesmo, incluindo as sessões que você envia da visualização de agentes. Subagentes relatam resultados de volta para a conversa que os gerou, e sessões de visualização de agentes relatam resultados apenas para você. Companheiros de equipe em uma equipe de agentes se mensageiam diretamente e, quando [têm as ferramentas Task](https://code.claude.com/docs/pt/tools-reference.md#task-tool-availability), compartilham uma lista de tarefas.
* **As tarefas tocam os mesmos arquivos?** Isole o trabalho com [worktrees](https://code.claude.com/docs/pt/worktrees.md). Subagentes e sessões que você executa você mesmo podem cada um usar um worktree separado. Equipes de agentes não isolam companheiros de equipe em worktrees, então [particione o trabalho](https://code.claude.com/docs/pt/agent-teams.md#avoid-file-conflicts) para que cada companheiro de equipe possua um conjunto diferente de arquivos.

## Verifique o trabalho em execução

O comando para verificar o trabalho em execução depende de qual abordagem você usou:

* Para sessões em segundo plano, `claude agents` abre [visualização de agentes](https://code.claude.com/docs/pt/agent-view.md): uma tela mostrando cada sessão, seu estado e quais precisam de sua entrada.
* Para um subagente em segundo plano [nomeado](https://code.claude.com/docs/pt/sub-agents.md#subagent-names) na sessão atual, digite `@` e a primeira letra do nome dele para ver seu status. Para [criar e editar subagentes personalizados](https://code.claude.com/docs/pt/sub-agents.md#configure-subagents), peça ao Claude ou edite os arquivos em `.claude/agents/` ou `~/.claude/agents/`.
* Para qualquer coisa em execução em segundo plano da sessão atual, `/tasks` lista cada item e permite que você verifique, se anexe ou interrompa. A lista também inclui subagentes que terminaram.
* Para fluxos de trabalho dinâmicos, `/workflows` lista execuções em andamento e concluídas, a fase em que cada uma está e quantos agentes terminaram.

Para uma visualização de desktop de todas as suas sessões, veja [sessões paralelas no aplicativo desktop](https://code.claude.com/docs/pt/desktop.md#work-in-parallel-with-sessions).

## Saiba mais

Cada guia abaixo cobre configuração e configuração para uma abordagem:

* [Criar subagentes personalizados](https://code.claude.com/docs/pt/sub-agents.md): defina especialistas reutilizáveis e controle quais ferramentas eles podem usar.
* [Gerenciar agentes com visualização de agentes](https://code.claude.com/docs/pt/agent-view.md): despache sessões, observe seu estado e se anexe quando uma precisar de você.
* [Orquestrar equipes de agentes](https://code.claude.com/docs/pt/agent-teams.md): configure um líder e companheiros de equipe, atribua tarefas e revise seu trabalho.
* [Orquestrar fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md): execute um fluxo de trabalho agrupado ou deixe Claude escrever um que execute muitos subagentes e verifique suas descobertas um contra o outro.
* [Executar sessões paralelas com worktrees](https://code.claude.com/docs/pt/worktrees.md): inicie Claude em um checkout isolado, controle o que é copiado e limpe depois.
