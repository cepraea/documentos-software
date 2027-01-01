---
id:
tipo: "Claude Code no Vs Code"
capitulo: "02"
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

# Usar a extensão do VS Code

> Converse com Claude no VS Code: adicione arquivos, troque de modelo, revise e desfaça edições, gerencie sessões e conecte servidores MCP, plugins e o Chrome.

Depois de [instalar a extensão do VS Code](https://code.claude.com/docs/pt/vs-code.md#install-the-extension) e fazer login, você pode conversar com Claude, revisar as edições dele, gerenciar sessões e conectar outras ferramentas.

## Partes da extensão do VS Code

A extensão do VS Code adiciona um painel de chat onde você conversa com Claude, uma lista das suas sessões e ícones que os abrem.

**Passe o mouse sobre uma parte numerada para ver o que ela faz.**

![Janela do VS Code com sete partes numeradas: ícone do Claude na Activity Bar, lista de sessões, ícone do Claude no editor, painel de chat, botão Session history, caixa de prompt e entrada na Status Bar](https://mintcdn.com/claude-code/ixJJjRL6jU0loJl0/images/vs-code-window-parts.png?fit=max\&auto=format\&n=ixJJjRL6jU0loJl0\&q=85\&s=9beb86c5392ce34b9ecf911a98bbcc81)

A tabela a seguir descreve cada parte numerada:

| Número | Parte | Use para |
| :- | :- | :- |
| 1 | Ícone do Claude na Activity Bar | Abrir a lista de sessões (2) |
| 2 | [Lista de sessões](#resume-past-conversations) | Ver conversas anteriores e em andamento da pasta que você tem aberta |
| 3 | Ícone do Claude no editor | Abrir o painel de chat (4) enquanto você tem um arquivo aberto |
| 4 | [Painel de chat](#use-the-chat-panel) | Ler sua conversa com Claude, em uma [aba do editor ou uma barra lateral](https://code.claude.com/docs/pt/vs-code-settings.md#choose-where-claude-lives) |
| 5 | [Botão **Session history**](#resume-past-conversations) | Encontrar uma conversa anterior |
| 6 | [Caixa de prompt](#use-the-prompt-box) | Digitar prompts, anexar arquivos e escolher um modelo |
| 7 | **Claude Code** na Status Bar | Abrir o painel de chat (4), com ou sem um arquivo aberto |

Você também pode abrir o painel de chat pela Command Palette: pressione `Cmd+Shift+P` (Mac) ou `Ctrl+Shift+P` (Windows/Linux) e execute **Claude Code: Open in New Tab**.

> [!NOTE]
>
> As capturas de tela mostram o design padrão para primeiras instalações no VS Code desktop a partir da v2.1.339. Se o seu painel de chat parecer diferente, ative a [configuração **New Look**](https://code.claude.com/docs/pt/vs-code-settings.md#turn-the-new-look-on-or-off).

## Converse com Claude

Você conversa com Claude no [painel de chat](#other-ways-to-open-claude-code), que mostra sua conversa acima da caixa de prompt. Para abri-lo, abra um arquivo e clique no ícone do Claude no canto superior direito do editor.

### Anexe arquivos, troque de modelo e execute comandos

A caixa de prompt é onde você escreve para Claude e controla a conversa. Ela fica na parte inferior do painel de chat. Pressione `Enter` para enviar um prompt e `Shift+Enter` para adicionar uma nova linha.

Esta visão ampliada numera os controles da caixa de prompt:

![Caixa de prompt com seis controles numerados: 1 mais, 2 barra, 3 nome do modelo, 4 X ao lado da contagem de linhas selecionadas, 5 nome do modo e 6 seta de envio](https://mintcdn.com/claude-code/ixJJjRL6jU0loJl0/images/vs-code-prompt-box.png?fit=max\&auto=format\&n=ixJJjRL6jU0loJl0\&q=85\&s=5c3a168e3fc650b56d32482304b65a00)

A tabela a seguir descreve cada controle numerado:

| Número | Controle | Clique nele para |
| :- | :- | :- |
| 1 | **+** | [Anexar um arquivo](#add-context-to-a-prompt) |
| 2 | **/** | Abrir o [menu de comandos](https://code.claude.com/docs/pt/vs-code-settings.md#command-menu) para executar comandos, alterar configurações ou [trocar de conta](https://code.claude.com/docs/pt/vs-code.md#switch-accounts-or-sign-out) |
| 3 | Nome do modelo | [Alterar o modelo e o quanto ele pensa](#change-the-model-and-effort-level) |
| 4 | **X** ao lado da contagem de linhas selecionadas | [Excluir as linhas selecionadas](#keep-your-selection-and-open-file-out-of-your-messages) da sua mensagem |
| 5 | Nome do modo, como **Auto** | [Escolher quando Claude pede permissão](#switch-permission-modes) |
| 6 | Seta | Enviar seu prompt |

Enquanto Claude trabalha e a caixa de prompt está vazia, a seta se torna um botão **Stop** que interrompe a resposta. O trabalho que Claude iniciou [em segundo plano](#monitor-background-processes) pode continuar em execução depois que você clica em **Stop**.

### Adicione contexto a um prompt

Por padrão, Claude vê qual arquivo você tem aberto e o texto que você seleciona. Você pode adicionar arquivos, linhas, saída do terminal ou anexos das seguintes formas:

* **Um arquivo ou pasta**: digite `@` e parte do nome na caixa de prompt e selecione uma correspondência. Por exemplo, `@auth` corresponde a `auth.js` e `AuthService.ts`. Você também pode clicar com o botão direito em um arquivo ou pasta no Explorer do VS Code e selecionar **Claude Code: Add to Chat**.
* **Linhas específicas**: selecione-as no editor e pressione `Option+K` (Mac) ou `Alt+K` (Windows/Linux) para inserir uma referência como `@app.ts#5-10`
* **Saída do terminal**: digite `@terminal:` e o título do terminal na caixa de prompt, com sublinhados no lugar dos espaços
* **Um anexo**: cole uma imagem na caixa de prompt ou clique no botão **+** dela e selecione **Attach file**

Quando você seleciona texto no editor, Claude [consegue vê-lo](#keep-your-selection-and-open-file-out-of-your-messages), e a caixa de prompt mostra quantas linhas você selecionou.

Por exemplo, esta captura de tela mostra duas linhas selecionadas em um arquivo Python:

![Editor do VS Code com as linhas 2-3 selecionadas em um arquivo Python e o painel de chat mostrando uma pergunta sobre essas linhas com uma referência de menção com @](https://mintcdn.com/claude-code/ixJJjRL6jU0loJl0/images/vs-code-send-prompt.png?fit=max\&auto=format\&n=ixJJjRL6jU0loJl0\&q=85\&s=e5d82a9dea9aa87eacbad25420356940)

#### Mantenha sua seleção e o arquivo aberto fora das suas mensagens

Para parar de enviar automaticamente sua seleção ou o caminho do arquivo aberto, desative a configuração correspondente do VS Code:

* **Texto selecionado**: desative a [configuração Attach Selection](vscode://settings/claudeCode.attachSelection). Requer o Claude Code v2.1.300 ou posterior. Para descartar uma seleção, clique no **X** ao lado da contagem de linhas na caixa de prompt. A contagem volta quando você seleciona um texto diferente.
* **Arquivo aberto**: desative a [configuração Attach Open File](vscode://settings/claudeCode.attachOpenFile). Requer o Claude Code v2.1.271 ou posterior. O arquivo fica de fora, a menos que sua mensagem inclua texto que você selecionou nele.

Ambas as configurações também se aplicam quando você executa a [CLI do Claude Code](https://code.claude.com/docs/pt/vs-code-settings.md#run-cli-in-vs-code) no terminal integrado do VS Code. Somente o painel de chat [deixa de enviar o texto que você seleciona em alguns arquivos excluídos ou ignorados](https://code.claude.com/docs/pt/vs-code-settings.md#selected-text-from-excluded-or-ignored-files).

### Permita que Claude leia seus comandos do terminal e as abas abertas

No painel de chat, Claude pode consultar o que você executou no terminal integrado do VS Code e quais arquivos você tem abertos. Por exemplo, você pode perguntar "por que meu build falhou?" sem colar a saída. Requer a versão 2.1.339 ou posterior da extensão. Se isso não funcionar, consulte [Claude não consegue ver seus comandos do terminal ou as abas abertas](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#troubleshoot-access-to-your-terminal-and-tabs).

A menos que você [adicione uma regra](#control-access-to-your-terminal-and-tabs), seu [modo de permissão](#switch-permission-modes) controla se Claude pergunta a você primeiro:

* **Manual ou Accept edits**: Claude pergunta por padrão. O prompt **Allow reading this terminal text?** mostra o texto que Claude receberia.
* **Auto, Plan ou Bypass permissions**: Claude pode não perguntar. Se você tiver uma [regra de negação `Read`](https://code.claude.com/docs/pt/permissions#read-and-edit), ele pergunta antes de ler seu terminal.

> [!WARNING]
>
> A saída do terminal pode incluir segredos ou o conteúdo de arquivos que você mantém longe de Claude. A extensão do VS Code mascara prováveis segredos na saída que Claude consulta, mas pode deixar passar alguns. Regras `Read`, [hooks](https://code.claude.com/docs/pt/hooks.md) na ferramenta `Read` e o [sandbox](https://code.claude.com/docs/pt/sandboxing.md) não filtram o texto do terminal. Se você depende deles para ocultar arquivos, [faça com que Claude pergunte primeiro](#control-access-to-your-terminal-and-tabs).

#### Faça com que Claude pergunte primeiro ou desative o acesso ao terminal e às abas

A extensão do VS Code obtém [regras de permissão](https://code.claude.com/docs/pt/permissions.md#mcp) dos mesmos lugares que a CLI do Claude Code: seus [arquivos de configuração](https://code.claude.com/docs/pt/settings.md#settings-files-and-who-they-affect) de usuário, de projeto e locais, e as [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md) da sua organização. Para que Claude pergunte antes de ler seu terminal ou listar suas abas, adicione uma regra `ask` para a ferramenta que ele usa. Para desativar uma ferramenta, adicione uma regra `deny`.

Use estes nomes de ferramenta nas suas regras:

| Ferramenta | O que Claude recebe |
| - | - |
| `mcp__claude-vscode__getTerminalCommands` | Comandos recentes iniciados em uma pasta do workspace, em terminais que ainda estão abertos, com seus códigos de saída e o final da saída |
| `mcp__claude-vscode__getOpenEditors` | Os caminhos dos arquivos do workspace nas abas do seu editor, os números de linha visíveis e quais arquivos têm alterações não salvas |

Para adicionar uma regra, digite `/` na [caixa de prompt](#use-the-prompt-box) e selecione **Permissions**, ou edite `~/.claude/settings.json`.

Com as regras a seguir nesse arquivo, Claude pergunta antes de ler seu terminal e não pode listar suas abas:

```json theme={null}
{
  "permissions": {
    "ask": ["mcp__claude-vscode__getTerminalCommands"],
    "deny": ["mcp__claude-vscode__getOpenEditors"]
  }
}
```

Seu arquivo ativo e sua seleção chegam a Claude separadamente dessas ferramentas. Para impedir isso, [mantenha sua seleção e o arquivo aberto fora das suas mensagens](#keep-your-selection-and-open-file-out-of-your-messages).

### Coloque uma mensagem na fila enquanto Claude trabalha

Para colocar seu próximo prompt na fila, envie-o enquanto Claude está trabalhando. A [mensagem na fila](https://code.claude.com/docs/pt/interactive-mode.md#queue-messages-while-claude-works) mantém a seleção que você tinha quando a enviou.

### Altere o modelo e o nível de esforço

Para trocar de modelo, clique no nome do modelo atual na parte inferior da [caixa de prompt](#use-the-prompt-box) ou digite `/model` nela. O seletor de modelo que se abre também tem estes controles quando o modelo os suporta:

* **Effort**: selecione um [nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level). O nível `max` dura por esta sessão, e qualquer outro nível se torna seu padrão para esse modelo.
* **Ultracode**: ative esta opção para que Claude planeje um [fluxo de trabalho](https://code.claude.com/docs/pt/workflows.md#let-claude-decide-with-ultracode) multiagente para cada tarefa substancial nesta sessão. Requer [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md).

O [pensamento estendido](https://code.claude.com/docs/pt/model-config.md#extended-thinking) permite que Claude passe mais tempo raciocinando sobre problemas complexos. Para desativar o pensamento estendido em modelos que o permitem, digite `/` na caixa de prompt e desative a opção **Thinking**.

### Trabalhe com as respostas de Claude

Esta tabela mostra como salvar, pesquisar, ler e fazer perguntas sobre uma conversa. Digite os comandos que começam com `/` na caixa de prompt.

| Para | Faça isto |
| :- | :- |
| Copiar uma resposta | Passe o mouse sobre ela e clique em **Copy response**, ou digite `/copy` para a mais recente |
| Salvar uma resposta para voltar a ela depois | Passe o mouse sobre ela e clique em **Bookmark response**. Para reler os favoritos desta sessão ao lado da conversa, digite `/bookmarks` e selecione um |
| Copiar a conversa inteira como texto simples ou salvá-la em um arquivo | Digite `/export` |
| Pesquisar na conversa | Clique no painel de chat e pressione `Cmd+F` (Mac) ou `Ctrl+F` (Windows/Linux). Na barra lateral, a pesquisa requer a [configuração **New Look**](https://code.claude.com/docs/pt/vs-code-settings.md#turn-the-new-look-on-or-off) e a versão 2.1.339 ou posterior da extensão |
| [Fazer uma pergunta paralela](https://code.claude.com/docs/pt/interactive-mode.md#side-questions-with-%2Fbtw) sem adicioná-la à conversa | Digite `/btw` e sua pergunta |
| Recolher chamadas de ferramenta, resultados e pensamento em linhas expansíveis | Digite `/` e selecione **Focus view** |

### Veja diagramas nas respostas

Claude pode escrever fluxogramas e outros diagramas em [Mermaid](https://mermaid.js.org/), um formato de texto para diagramas. Para vê-los como desenhos em vez de código, ative a [configuração **New Look**](https://code.claude.com/docs/pt/vs-code-settings.md#turn-the-new-look-on-or-off). Os diagramas requerem a versão 2.1.334 ou posterior da extensão do VS Code.

### Verifique o uso de contexto e o cache de prompt

Dois indicadores na caixa de prompt informam o quanto a conversa está cheia e quando uma resposta pode custar mais:

* **Indicador de contexto**: mostra quanto da [janela de contexto](https://code.claude.com/docs/pt/context-window.md) você já usou e aparece por padrão quando isso passa da metade. A conversa é [compactada](https://code.claude.com/docs/pt/context-window.md#what-survives-compaction) automaticamente quando precisa de espaço. Para compactar antes, digite `/compact` na caixa de prompt.
* **Ícone de relógio**: acompanha [quando o cache de prompt expira](https://code.claude.com/docs/pt/prompt-caching.md#check-the-prompt-cache-in-vs-code). Depois disso, a próxima resposta pode ser mais lenta e mais cara.

## Controle e revise as edições

Você pode verificar o trabalho de Claude em três momentos: [aprovar um plano](#review-a-plan) antes de Claude começar, [revisar cada edição](#review-a-proposed-edit) conforme Claude a propõe ou [ler as alterações](#review-a-sessions-changes) depois. Para desfazer edições, [retroceda seus arquivos para uma mensagem anterior](#rewind-with-checkpoints).

### Alterne os modos de permissão

O [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md) controla quando Claude pede aprovação. Para alternar, clique no nome do modo atual na parte inferior da [caixa de prompt](#use-the-prompt-box) e selecione um modo de permissão:

* **Auto**: um segundo modelo revisa a maioria das ações em vez de perguntar a você. Consulte o [modo auto](https://code.claude.com/docs/pt/permission-modes.md#eliminate-prompts-with-auto-mode) para saber o que ele revisa e bloqueia.
* **Manual**: Claude pede permissão antes de edições de arquivos e da maioria dos comandos de shell.
* **Plan**: Claude descreve o que pretende fazer e aguarda sua aprovação antes de fazer alterações.
* **Accept edits**: Claude edita [a maioria dos arquivos](https://code.claude.com/docs/pt/permission-modes.md#protected-paths) no seu workspace sem perguntar.

Para alterar o modo de permissão em que novas conversas começam, consulte [como a extensão do VS Code escolhe o modo de permissão inicial](https://code.claude.com/docs/pt/permission-modes.md#switch-permission-modes).

### Revise um plano antes de Claude começar

Para combinar uma abordagem antes de Claude fazer alterações, [alterne o modo de permissão](#switch-permission-modes) para **Plan** e envie sua tarefa. Para alternar para **Plan** e enviar sua tarefa em uma única etapa, digite `/plan` e a tarefa na caixa de prompt.

Este exemplo planeja a correção de um bug. Substitua o texto após `/plan` pela sua tarefa:

```text wrap theme={null}
/plan corrija o bug de autenticação
```

O plano finalizado é aberto no editor como um documento Markdown. Para dar feedback antes de Claude começar, adicione comentários inline ao plano. Em seguida, aceite o plano ou envie seu feedback pelo prompt de aprovação no painel de chat. Para reabrir o plano enquanto estiver no modo de planejamento, digite `/plan` na caixa de prompt.

### Revise uma edição proposta

Quando Claude pede permissão para editar um arquivo de texto, como faz no [modo Manual](#switch-permission-modes), um diff é aberto no editor. Deixe o diff aberto e não salvo até clicar em **Yes** ou **No** no painel de chat. Se você salvar o diff, poderá aceitar a edição por acidente. Se fechá-lo, você pode perder seus ajustes ou rejeitar a edição.

Por exemplo, esta captura de tela mostra uma edição proposta para um arquivo Python e o prompt de permissão:

![VS Code mostrando um diff das alterações propostas por Claude com um prompt de permissão perguntando se deve fazer a edição](https://mintcdn.com/claude-code/ixJJjRL6jU0loJl0/images/vs-code-edits.png?fit=max\&auto=format\&n=ixJJjRL6jU0loJl0\&q=85\&s=62a7d2e74725ba3803b5dcd022d55524)

Você pode ajustar a edição das seguintes formas:

* **Manter parte das alterações**: use os botões **Accept this change** e **Reject this change** abaixo de uma alteração, em diffs com até 100 alterações. Com a [configuração **New Look**](https://code.claude.com/docs/pt/vs-code-settings.md#turn-the-new-look-on-or-off) ativada, você vê os botões em uma alteração por vez, e eles passam para a próxima conforme você decide.
* **Reescrever uma alteração**: digite no diff.

Para concluir, clique em **Yes** no painel de chat para aplicar a edição com seus ajustes, ou em **No** para rejeitá-la.

### Revise as alterações depois que Claude edita

Para ver os arquivos que Claude editou nesta sessão, execute **Claude Code: Review Session Changes** pela Command Palette. Uma aba de diff somente leitura é aberta. A aba pode omitir alguns arquivos, como os alterados apenas por comandos de shell.

### Retroceda com checkpoints

Para desfazer as edições de arquivos de Claude, vá ao painel de chat, passe o mouse sobre a mensagem que você enviou antes delas, clique no botão de seta curva dela e selecione **Rewind code to here**. Consulte as [outras opções de retrocesso](https://code.claude.com/docs/pt/checkpointing.md#rewind-in-vs-code) e [o que o retrocesso não pode desfazer ou pode sobrescrever](https://code.claude.com/docs/pt/checkpointing.md#limitations).

### Faça commit das alterações e abra um pull request

Quando terminar a revisão, peça a Claude para fazer commit das edições ou [abrir um pull request](https://code.claude.com/docs/pt/common-workflows.md#create-pull-requests).

### Edite notebooks Jupyter

Para que Claude trabalhe a partir das suas células mais recentes, salve o notebook antes de pedir uma edição.

Depois que Claude substituir uma célula de código, [execute-a novamente para restaurar a saída](https://code.claude.com/docs/pt/tools-reference.md#replacing-a-cell-clears-its-saved-outputs-in-the-file).

## Gerencie sessões e tarefas em segundo plano

Cada conversa com Claude é salva como uma sessão, para que você possa voltar a uma tarefa ou trabalhar em várias lado a lado.

### Retome conversas anteriores

Clique no botão **Session history** na parte superior do painel de chat para acessar suas conversas anteriores e clique em uma para retomá-la. Se você não vir o botão, clique no ícone do Claude na [Activity Bar](#other-ways-to-open-claude-code) para abrir a lista de sessões.

Por exemplo, esta captura de tela mostra o botão **Session history** e quatro sessões anteriores:

![Painel de chat com o botão Session history destacado no canto superior direito e a lista de sessões anteriores destacada abaixo dele](https://mintcdn.com/claude-code/ixJJjRL6jU0loJl0/images/vs-code-session-history.png?fit=max\&auto=format\&n=ixJJjRL6jU0loJl0\&q=85\&s=71d8d63a74656b2cceccfddc03e82e66)

### Encontre uma sessão ausente

Se uma conversa não estiver em [Session history ou na lista de sessões](#resume-past-conversations), verifique estes lugares:

* **Sessões arquivadas**: desative quaisquer [filtros](#filter-the-sessions-list) e expanda **Archived sessions** na parte inferior de qualquer uma das listas. Por padrão, as sessões [vão para lá](#archive-or-restore-a-session) após 14 dias sem atividade.
* **Outra pasta**: as listas mostram sessões da pasta que você tem aberta. Abra a pasta onde você iniciou a conversa.
* **A aba Cloud**: procure lá por [sessões que você iniciou no claude.ai](#resume-cloud-sessions-from-claude-ai).

Uma conversa mais antiga pode ter sido removida, porque o Claude Code [exclui sessões após 30 dias por padrão](https://code.claude.com/docs/pt/claude-directory.md#cleaned-up-automatically), incluindo as arquivadas.

Se você usa a [configuração `claudeProcessWrapper`](https://code.claude.com/docs/pt/vs-code-settings#extension-settings), atualize a extensão do VS Code para a 2.1.304 ou posterior para ver as conversas ausentes.

### Retome sessões na nuvem do claude.ai

Se você fez login com uma assinatura do claude.ai, pode continuar uma [sessão na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md) no seu computador. Quando você retoma uma sessão na nuvem, a extensão do VS Code baixa uma cópia do histórico da conversa; as alterações não são sincronizadas de volta com o claude.ai.

Para retomar uma sessão na nuvem, abra [Session history ou a lista de sessões](#resume-past-conversations), clique na aba **Cloud** e selecione a sessão. Antes da v2.1.333, clique na aba **Web**. Quando a pasta que você tem aberta é um repositório do GitHub, a aba mostra apenas as sessões desse repositório.

### Execute várias conversas

Para trabalhar em outra tarefa em paralelo, execute **Claude Code: Open in New Tab** ou **Claude Code: Open in New Window** pela Command Palette. Para tentar uma segunda abordagem com o mesmo histórico, digite `/fork` na caixa de prompt depois que Claude terminar de responder.

Para saber quando voltar à aba de uma conversa, verifique a cor do ponto no ícone dela:

* **Azul**: Claude está aguardando sua permissão
* **Laranja**: Claude terminou enquanto a aba estava oculta

### Acompanhe subagentes e tarefas em segundo plano

Para ver os [subagentes](https://code.claude.com/docs/pt/sub-agents.md) e as [tarefas em segundo plano](https://code.claude.com/docs/pt/tools-reference.md#background-commands) de uma sessão, como um servidor de desenvolvimento, digite `/tasks` na caixa de prompt para abrir o mapa de agentes, que os lista. Para ler a atividade de um subagente ou de uma tarefa ou interrompê-lo, clique na linha correspondente para abrir o cartão dele.

Com o Claude Code v2.1.286 ou posterior, os subagentes em segundo plano continuam em execução quando você interrompe o turno de Claude.

### Mova um comando ou subagente em execução para o segundo plano

Se um comando ou subagente deixa Claude esperando, clique em **Run in background** abaixo da entrada dele no painel de chat. Claude continua seu turno e é notificado quando o trabalho termina. Se você não vir a ação **Run in background**, verifique [quando ela aparece](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#the-run-in-background-action-is-missing-under-a-subagent).

### Renomeie, arquive ou exclua uma sessão

Você pode renomear, arquivar ou excluir uma sessão pela [lista de sessões](#resume-past-conversations):

* **Renomear**: passe o mouse sobre a sessão e clique no ícone de renomear.
* **Arquivar**: passe o mouse sobre a sessão e clique no ícone de arquivar. Para restaurá-la, desative quaisquer [filtros](#filter-the-sessions-list), expanda **Archived sessions**, passe o mouse sobre a sessão e clique em **Unarchive session**.
* **Excluir**: requer a [configuração **New Look**](https://code.claude.com/docs/pt/vs-code-settings.md#turn-the-new-look-on-or-off) e o Claude Code v2.1.339 ou posterior. Não é possível desfazer uma exclusão, e os arquivos que Claude alterou permanecem como estão. Clique com o botão direito em uma sessão que não esteja aberta em um chat e selecione **Delete...**.

As sessões são arquivadas automaticamente após 14 dias sem atividade, a menos que estejam abertas, não lidas ou em um [grupo](#organize-sessions-into-groups). Para alterar o número de dias ou desativar o arquivamento automático, use a [configuração `archiveInactiveSessions`](https://code.claude.com/docs/pt/vs-code-settings#extension-settings). A [limpeza automática](https://code.claude.com/docs/pt/claude-directory.md#cleaned-up-automatically) ainda exclui as sessões arquivadas.

### Organize sessões em grupos

Para adicionar uma sessão a um grupo novo ou existente, ou removê-la de um, clique com o botão direito nela na [lista de sessões](#resume-past-conversations) e selecione uma opção no menu. Os [rótulos do menu](https://code.claude.com/docs/pt/vs-code-settings.md#differences-with-new-look-off) dependem da configuração **New Look**. Para mover várias sessões, clique em cada uma com `Cmd` (Mac) ou `Ctrl` (Windows/Linux) pressionado e depois clique com o botão direito na seleção.

Para renomear ou excluir um grupo, clique com o botão direito no cabeçalho dele na lista de sessões. Quando você exclui um grupo, as sessões dele voltam para a lista sem grupo.

### Filtre a lista de sessões

Para restringir uma lista longa de sessões na Activity Bar, use os filtros na parte superior da lista. Requer o Claude Code v2.1.271 ou posterior. As sessões arquivadas não aparecem enquanto um filtro está ativo.

* **Filtrar por status**: clique no ícone de funil e marque os estados que você quer ver, como **Needs input**, **Working** ou **Completed**.
* **Active**: ative esta opção para mostrar apenas as sessões que precisam da sua entrada, estão em andamento ou não foram lidas, além da sessão na aba do Claude que você focou por último. Se você não vir a opção, marque **Active** no menu **Filter by status**.

Quando o filtro **Active** está ativado e você marca outras entradas no menu **Filter by status**, você também vê todas as sessões que correspondem às suas marcações.

### Continue conversas após recarregar

Depois de recarregar a janela ou reiniciar o VS Code, se uma conversa é reaberta depende de onde você a tinha:

* **Em uma aba do editor**: a conversa volta com sua aba
* **Na barra lateral**: a conversa volta se você enviou uma mensagem ou Claude terminou de responder nos últimos 10 minutos. Para reabri-la você mesmo, [retome-a](#resume-past-conversations)

Se o recarregamento interrompeu Claude na última hora, Claude continua a etapa interrompida por padrão. Claude espera por você em alguns casos, como quando outro processo do Claude Code tem a sessão aberta. Para que Claude espere por você após um recarregamento, desmarque a [configuração `continueAfterReload`](https://code.claude.com/docs/pt/vs-code-settings#extension-settings).

Se você vir um aviso de que o [modo de planejamento](#review-a-plan) agora está desativado, Claude não continuou. Para continuar planejando, [alterne o modo de permissão](#switch-permission-modes) para **Plan** antes de enviar sua próxima mensagem.

> [!NOTE]
>
> [Variáveis](https://code.claude.com/docs/pt/env-vars.md#variables) que começam com `CLAUDE_CODE_RESUME_` não têm efeito no painel de chat quando você as define no ambiente do VS Code ou na [configuração `environmentVariables`](https://code.claude.com/docs/pt/vs-code-settings#startup-settings).

## Conecte servidores MCP, plugins e o Chrome

Você pode conectar Claude a outros serviços com servidores [Model Context Protocol (MCP)](https://code.claude.com/docs/pt/mcp.md), adicionar recursos com [plugins](https://code.claude.com/docs/pt/plugins/overview.md) e permitir que Claude use seu navegador Chrome.

### Conecte-se a ferramentas externas com MCP

Para dar a Claude acesso a ferramentas externas, bancos de dados e APIs, adicione um [servidor MCP](https://code.claude.com/docs/pt/mcp.md) com estas etapas:

**1. Abra o diálogo de MCP**

Digite `/mcp` na [caixa de prompt](#use-the-prompt-box).

**2. Adicione o servidor**

No diálogo, clique em **Add server**, insira um nome e selecione o transporte: stdio para um comando local ou HTTP para uma URL. Insira o comando ou a URL, selecione um [escopo](https://code.claude.com/docs/pt/mcp.md#mcp-installation-scopes) e clique em **Add server** na parte inferior do formulário.

**3. Verifique a conexão**

Inicie uma nova conversa, digite `/mcp` novamente e verifique se o servidor mostra **Connected**. Um servidor que não consegue se conectar mostra **Failed**.

No diálogo `/mcp`, você pode fazer login em um servidor, reconectá-lo ou desativá-lo. Você também pode remover um servidor salvo no escopo local, de usuário ou de projeto.

Para usar com Claude servidores de `.vscode/mcp.json` ou do arquivo `mcp.json` do seu perfil do VS Code, adicione-os também no diálogo `/mcp`.

### Gerencie plugins

Os [plugins](https://code.claude.com/docs/pt/plugins/overview.md) adicionam [skills](https://code.claude.com/docs/pt/skills.md), [hooks](https://code.claude.com/docs/pt/hooks-guide.md) e servidores MCP ao Claude Code. Para instalar um plugin, digite `/plugins` na [caixa de prompt](#use-the-prompt-box) para abrir o diálogo de plugins. Clique em **Install** na linha do plugin e selecione um [escopo](https://code.claude.com/docs/pt/plugins/install.md#choose-an-install-scope). No diálogo de plugins, você também pode [configurar ou desinstalar plugins e gerenciar marketplaces](https://code.claude.com/docs/pt/plugins/install.md#manage-plugins-in-vs-code).

### Automatize tarefas no navegador com o Chrome

Para que Claude teste um aplicativo web ou leia logs do console, verifique os [pré-requisitos do Claude in Chrome](https://code.claude.com/docs/pt/chrome.md#prerequisites) e, em seguida, digite `@browser` e a tarefa na caixa de prompt. Claude abre novas abas para tarefas no navegador e compartilha o estado de login do seu navegador, para que possa acessar qualquer site em que você já esteja conectado.

Este exemplo faz Claude verificar se há erros no console de um servidor de desenvolvimento local. Substitua o endereço pelo do seu aplicativo:

```text wrap theme={null}
@browser acesse localhost:3000 e verifique se há erros no console
```

Para verificar ou gerenciar a conexão com o Chrome, digite `/chrome` na caixa de prompt. Consulte [quando Claude pergunta antes de uma ação no navegador](https://code.claude.com/docs/pt/chrome.md#permission-prompts-in-vs-code-sessions).

## Recursos relacionados

* [Configurações e atalhos](https://code.claude.com/docs/pt/vs-code-settings.md): mova o painel de chat ou encontre um atalho
* [Solucione problemas da extensão do VS Code](https://code.claude.com/docs/pt/vs-code-troubleshooting.md): consulte um erro ou sintoma
