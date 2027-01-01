---
id:
tipo: "Claude Code no Vs Code"
capitulo: "03"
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

# Configurações e atalhos da extensão do VS Code

> Referência das configurações, comandos e atalhos da extensão do Claude Code para VS Code, além de como usar a CLI com o VS Code e como desinstalar.

Esta página aborda as configurações, os comandos e os atalhos de teclado da [extensão do VS Code](https://code.claude.com/docs/pt/vs-code.md), e como usá-la com a CLI do Claude Code. Para abrir as configurações da extensão, pressione `Cmd+,` (Mac) ou `Ctrl+,` (Windows/Linux) no VS Code e pesquise por "Claude Code".

Regras de permissão, hooks e variáveis de ambiente são [configurações do Claude Code](https://code.claude.com/docs/pt/settings.md) que a extensão compartilha com a CLI. Defina-as em `~/.claude/settings.json`, [compartilhe-as com sua equipe](https://code.claude.com/docs/pt/settings.md#share-settings-with-your-team) ou defina-as para uma organização com [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md).

## Alterar configurações comuns

Você pode alterar o design, a localização e a fonte da extensão do VS Code, e o que ela envia ou sugere.

### Ativar ou desativar a configuração New Look

A configuração **New Look** altera o design do [painel de chat](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-chat-panel) e da [lista de sessões](https://code.claude.com/docs/pt/vs-code-guide.md#resume-past-conversations). Ela vem ativada por padrão se você instalou a extensão do VS Code pela primeira vez na versão 2.1.339 ou posterior em um aplicativo de desktop do VS Code atualizado.

Para verificar qual design uma janela exibe, digite `/` na [caixa de prompt](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-prompt-box). Se você vir uma entrada **Turn off new look**, essa janela está com o New Look ativado.

Para ativar ou desativar a configuração, siga estas etapas com a versão 2.1.333 ou posterior da extensão do VS Code:

**1. Abra a configuração New Look**

Abra a [configuração **New Look**](vscode://settings/claudeCode.newLook) ou pesquise `claudeCode.newLook` nas configurações do VS Code. Em seguida, selecione a aba **User**.

**2. Ative ou desative a configuração**

Marque ou desmarque a caixa. Antes da v2.1.335, selecione **On** (`true`) ou **Off** (`false`) no menu suspenso da configuração.

**3. Recarregue a janela**

Execute **Developer: Reload Window** na Command Palette em cada janela aberta. O painel de chat e a lista de sessões passam então a exibir o design escolhido. Se você marcou a caixa e o design não mudou, atualize o VS Code e a extensão e recarregue novamente.

#### Controles que dependem da configuração New Look

A tabela a seguir mostra tarefas comuns cujos controles diferem com a configuração **New Look** ativada e desativada:

| Tarefa | Configuração ativada | Configuração desativada |
| :- | :- | :- |
| Abrir conversas anteriores a partir da aba do editor de uma conversa | Botão **Session history** | Botão **Session history**, ou a [lista de sessões](https://code.claude.com/docs/pt/vs-code-guide.md#resume-past-conversations) se o botão estiver ausente |
| Compactar a conversa a partir do [indicador de contexto](https://code.claude.com/docs/pt/vs-code-guide.md#prompt-box-indicators) | Clique no indicador e depois em **Compact** | Clique no indicador |
| Adicionar uma sessão a um [grupo](https://code.claude.com/docs/pt/vs-code-guide.md#organize-sessions-into-groups) pelo menu de clique com o botão direito da sessão | **Move to Group...** | **Add to group** ou **New group from session** |
| Configurar um plugin a partir de sua linha em [`/plugins`](https://code.claude.com/docs/pt/plugins/install#manage-plugins-in-vs-code) | **More actions > Configure options** | Ícone de engrenagem |
| Desinstalar um plugin a partir de sua linha em `/plugins` | **More actions > Uninstall** | Ícone de lixeira |

### Escolher onde o painel de chat abre

Para escolher onde o painel de chat abre, execute um destes comandos na Command Palette:

* **Claude Code: Open in Side Bar**: mantém o painel visível enquanto você trabalha
* **Claude Code: Open in New Tab**: abre uma nova conversa como uma aba ao lado dos seus arquivos

O Claude Code passa então a abrir nesse local por padrão.

Quando a aba de uma conversa abre em um novo grupo de editores, a extensão do VS Code bloqueia esse grupo, de modo que os arquivos que você abrir vão para outro grupo. Para impedir que a extensão bloqueie novos grupos, desative a [configuração `lockEditorGroups`](#appearance-settings). Os grupos que já estão bloqueados permanecem bloqueados até que você os desbloqueie.

### Alterar a fonte do painel de chat

Para alterar a fonte do painel de chat, pesquise `chat font` nas configurações do VS Code. As configurações de fonte do chat também estilizam o chat integrado do VS Code.

A tabela a seguir mostra o que cada configuração de fonte altera:

| Configuração | Aplica-se a |
| - | - |
| [`chat.fontSize`](vscode://settings/chat.fontSize) | Tamanho do texto da conversa e da caixa de prompt, em pixels. Blocos de código e saída de ferramentas são dimensionados junto. Requer VS Code 1.104 ou posterior |
| [`chat.fontFamily`](vscode://settings/chat.fontFamily) | Fonte do texto da conversa e da caixa de prompt. Requer VS Code 1.104 ou posterior |
| [`chat.editor.fontSize`](vscode://settings/chat.editor.fontSize) | Tamanho dos diffs, em pixels. Com a [configuração **New Look**](#turn-the-new-look-on-or-off) ativada, um tamanho definido aqui também se aplica a blocos de código e à saída de ferramentas. Requer Claude Code v2.1.300 ou posterior |
| [`chat.editor.fontFamily`](vscode://settings/chat.editor.fontFamily) | Fonte dos blocos de código e da saída de ferramentas |

### Manter seleções em arquivos excluídos ou ignorados pelo git fora das suas mensagens

Por padrão, a extensão do VS Code adiciona o texto que você seleciona à sua mensagem no painel de chat. Para estes arquivos, ela adiciona no máximo o caminho do arquivo, e não o texto selecionado:

* Arquivos dentro do seu workspace que correspondem às suas configurações `files.exclude` ou `search.exclude`
* Arquivos que o git ignora, desde que a configuração `search.useIgnoreFiles` do VS Code e a [configuração `respectGitIgnore`](#extension-settings) da extensão estejam ambas ativadas, o que é o padrão

Esse filtro abrange apenas o painel de chat. Quando você executa a [CLI do Claude Code](#run-cli-in-vs-code) no terminal integrado do VS Code, o Claude pode receber o texto que você seleciona nesses arquivos. Para manter o conteúdo de um arquivo longe do Claude nesse caso, adicione uma [regra de negação `Read`](https://code.claude.com/docs/pt/permissions#read-and-edit).

### Usar ou desativar prompts sugeridos

Depois que o Claude responde, o painel de chat pode exibir um próximo prompt sugerido como texto cinza em itálico na caixa de prompt vazia. Cada sugestão usa uma [breve requisição em segundo plano](https://code.claude.com/docs/pt/interactive-mode.md#prompt-suggestions) que conta para os limites de uso do seu plano ou para os custos de API.

Para usar uma sugestão, pressione `Tab` e depois envie-a. Para desativar as sugestões em sessões novas e reabertas, desmarque a [configuração `promptSuggestions`](#appearance-settings). A configuração requer Claude Code v2.1.326 ou posterior.

## Configurações da extensão do VS Code

Para alterar uma configuração da extensão do Claude Code, pesquise pelo nome completo dela nas configurações do VS Code. Cada nome completo começa com `claudeCode.`, como em `claudeCode.useTerminal`. As colunas **Versão mínima** desta página referem-se à versão da extensão.

### Configurações de permissão e contexto

Estas configurações controlam quando o Claude pede aprovação e como ele trabalha com os arquivos do seu editor:

| Configuração | Padrão | Descrição | Versão mínima |
| :- | :- | :- | :- |
| `initialPermissionMode` | - | O [modo de permissão em que novas conversas começam](https://code.claude.com/docs/pt/permission-modes.md#switch-permission-modes): `default`, `plan`, `acceptEdits` ou `bypassPermissions`, que requer `allowDangerouslySkipPermissions` ativado. O valor `default` e seu alias `manual` selecionam o modo **Manual** | - |
| `allowDangerouslySkipPermissions` | `false` | Adiciona Bypass permissions ao seletor de modo. Use-o somente em sandboxes sem acesso à internet. | - |
| `attachOpenFile` | `true` | Adiciona às suas mensagens o caminho do arquivo aberto no editor. Quando desativado, o caminho é adicionado apenas junto com o texto que você seleciona | v2.1.271 |
| `attachSelection` | `true` | Adiciona às suas mensagens o texto que você seleciona no editor e o exibe na caixa de prompt. Quando desativado, você ainda pode [adicionar uma seleção como @-menção](https://code.claude.com/docs/pt/vs-code-guide.md#add-context-to-a-prompt) | v2.1.300 |
| `respectGitIgnore` | `true` | Exclui arquivos que correspondem a padrões do `.gitignore` das sugestões de @-menção para caminhos relativos ao workspace e do [contexto de seleção no painel de chat](#selected-text-from-excluded-or-ignored-files) | - |
| `autosave` | `true` | Salva automaticamente os arquivos antes da execução das ferramentas Read, Edit e Write | - |
| `showFixActions` | `true` | Exibe **Fix with Claude Code** em erros e avisos do editor e em testes com falha. Selecioná-lo coloca uma solicitação de correção na caixa de prompt | v2.1.331 |

Na v2.1.225 ou posterior, o VS Code lê `initialPermissionMode` das suas configurações de usuário e ignora os valores do workspace. Em uma janela de WSL, SSH ou dev container, defina-o nas configurações remotas do VS Code.

### Configurações de aparência

Estas configurações controlam onde o Claude abre e o que o painel de chat exibe:

| Configuração | Padrão | Descrição | Versão mínima |
| :- | :- | :- | :- |
| `newLook` | [Varia conforme a instalação](#turn-the-new-look-on-or-off) | Alterna o design do painel de chat e da lista de sessões. Requer recarregar a janela | v2.1.333 |
| `useTerminal` | `false` | Inicia o Claude no modo terminal em vez do painel de chat | - |
| `preferredLocation` | `panel` | Onde o Claude abre: `sidebar` ou `panel` (aba do editor) | - |
| `lockEditorGroups` | `true` | [Bloqueia os grupos de editores que o Claude inicia para suas abas](#choose-where-claude-lives), de modo que os arquivos que você abre enquanto uma aba do Claude está em foco vão para outro grupo | v2.1.274 |
| `openSessionsInActiveGroup` | `false` | Quando nenhum grupo de editores tem abas do Claude, usa o grupo ativo para as abas que você abre a partir da lista de sessões | v2.1.335 |
| `focusView` | `false` | Oculta chamadas de ferramenta, resultados de ferramentas e pensamento atrás de linhas expansíveis. Na v2.1.225 ou posterior, a lista de tarefas mais recente do Claude permanece visível | v2.1.221 |
| `scrollToBottomOnSend` | `true` | Rola a conversa até o final quando você envia uma mensagem. Quando desativado, a conversa permanece onde você a deixou | v2.1.275 |
| `pinPrompt` | `true` | Mantém sua mensagem fixada no topo enquanto você rola pela resposta do Claude | v2.1.330 |
| `showMessageTimestamps` | `true` | Mostra quando cada mensagem foi enviada. Com a [configuração **New Look**](#turn-the-new-look-on-or-off) ativada, a maioria dos carimbos de data/hora aparece ao passar o mouse | v2.1.284 |
| `promptSuggestions` | `true` | Exibe um [próximo prompt sugerido](#use-or-turn-off-suggested-prompts) na caixa de prompt depois que o Claude responde | v2.1.326 |
| `contextUsageThreshold` | `50` | Exibe o indicador de contexto quando o uso do contexto ultrapassa esta porcentagem | v2.1.330 |
| `spinnerVerbs` | `{"mode": "append", "verbs": []}` | Define os verbos pelos quais o spinner da conversa alterna enquanto um turno é executado, com os mesmos campos `mode` e `verbs` do [`spinnerVerbs`](https://code.claude.com/docs/pt/settings-reference#spinnerverbs) da CLI. | - |
| `hideOnboarding` | `false` | Oculta a lista de verificação de integração (ícone de capelo de formatura) | - |

### Configurações de teclado e sessão

Estas configurações controlam os atalhos de teclado, as notificações e o que acontece com sessões ociosas ou interrompidas:

| Configuração | Padrão | Descrição | Versão mínima |
| :- | :- | :- | :- |
| `useCtrlEnterToSend` | `false` | Usa Ctrl/Cmd+Enter em vez de Enter para enviar prompts | - |
| `escapeStopsClaude` | `true` | Interrompe o Claude no meio de um turno com `Esc`. Quando desativado, clique em **Stop**. `Esc` ainda fecha menus e recusa solicitações de permissão e perguntas | v2.1.330 |
| `enableNewConversationShortcut` | `false` | Ativa Cmd/Ctrl+N para iniciar uma nova conversa | - |
| `enableReopenClosedSessionShortcut` | `true` | Usa Cmd/Ctrl+Shift+T para [reabrir a aba de sessão do Claude fechada mais recentemente](#vs-code-commands-and-shortcuts). | - |
| `archiveInactiveSessions` | `14` | [Arquiva uma sessão automaticamente](https://code.claude.com/docs/pt/vs-code-guide.md#archive-or-restore-a-session) após este número de dias sem atividade: `1`, `2`, `7` ou `14`. Defina `0` para desativar | v2.1.265 |
| `continueAfterReload` | `true` | Após recarregar a janela, o Claude [continua a etapa que foi interrompida](https://code.claude.com/docs/pt/vs-code-guide.md#continue-conversations-after-a-reload) na sessão restaurada | v2.1.274 |
| `systemNotifications` | `false` | Recebe uma notificação do seu sistema operacional quando o Claude termina ou precisa da sua resposta enquanto você está em outra janela. Requer que a [configuração **New Look**](#turn-the-new-look-on-or-off) esteja ativada | v2.1.354 |

### Configurações de inicialização

Estas configurações controlam como a extensão do VS Code inicia o Claude Code:

| Configuração | Padrão | Descrição |
| :- | :- | :- |
| `environmentVariables` | `[]` | Define variáveis de ambiente para sessões do painel de chat, como uma lista de objetos com os campos `name` e `value` |
| `usePythonEnvironment` | `true` | Ativa o ambiente Python do workspace ao executar o Claude. Requer a extensão Python. |
| `disableLoginPrompt` | `false` | Ignora os prompts de autenticação (para configurações com provedores terceiros) |
| `claudeProcessWrapper` | - | Executável usado para iniciar o processo do Claude. O caminho do binário incluído é passado como primeiro argumento quando presente. Defina isto como um binário `claude` instalado separadamente se o build da extensão não incluir um para sua plataforma. |

Se você definir a variável [`CLAUDE_CONFIG_DIR`](https://code.claude.com/docs/pt/env-vars) na configuração `environmentVariables`, use um caminho absoluto. A extensão não expande `~` e ignora um valor relativo.

#### Execute seu próprio binário do Claude Code

Para executar seu próprio binário `claude` no painel de chat quando a extensão do VS Code inclui um, defina `claudeProcessWrapper` como um binário do Claude Code v2.1.339 ou posterior. Defini-lo também altera outros comportamentos. Por exemplo, as conversas podem começar em um [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md#switch-permission-modes) diferente, e o [acesso ao terminal e às abas](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#troubleshoot-access-to-your-terminal-and-tabs) fica indisponível.

Um binário anterior lê o caminho do binário incluído como um prompt e pode falhar com erros `unknown option`. Para usar um binário anterior no macOS ou Linux, defina `claudeProcessWrapper` como um script de shell executável que descarta seu primeiro argumento e passa o restante para esse binário.

## Usar o menu de comandos da caixa de prompt

Para executar um comando ou alterar como o Claude Code está configurado, digite `/` na [caixa de prompt](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-prompt-box) e selecione uma entrada no menu de comandos. Entradas com um ícone de terminal abrem no terminal integrado do VS Code.

Esta tabela lista algumas das entradas que permitem personalizar o Claude Code, com a versão da extensão do VS Code que cada uma requer:

| Entrada | O que você pode fazer | Versão mínima |
| :- | :- | :- |
| **Slash commands** | Navegar, filtrar e executar comandos como `/usage` ou [`/remote-control`](https://code.claude.com/docs/pt/remote-control) | v2.1.257 |
| `/skills` | Alterar a [visibilidade de uma skill](https://code.claude.com/docs/pt/skills.md#override-skill-visibility-from-settings) | v2.1.280 |
| **Instructions** | Abrir ou criar os [arquivos CLAUDE.md](https://code.claude.com/docs/pt/memory.md#claude-md-files) que o Claude lê | v2.1.274 |
| **Memory** | Ativar ou desativar a [memória automática](https://code.claude.com/docs/pt/memory.md#auto-memory). Enquanto ela estiver ativada, ler, editar ou excluir memórias salvas | v2.1.274, ou v2.1.275 para ler, editar ou excluir |
| **Output styles** | Escolher um [estilo de saída](https://code.claude.com/docs/pt/output-styles.md) ou criar um personalizado | v2.1.257, ou v2.1.261 para criar |
| **Permissions** | Visualizar as [regras de permissão](https://code.claude.com/docs/pt/permissions.md) Allow, Ask e Deny da sessão. Adicionar ou remover regras nas suas configurações de usuário, de projeto ou locais. Você não pode editar regras de outras origens, como configurações gerenciadas ou aprovações feitas somente para esta sessão | v2.1.269 |
| **Hooks** | Visualizar os [hooks](https://code.claude.com/docs/pt/hooks.md) da sessão por evento. Adicionar, editar ou remover hooks salvos nos seus arquivos de configurações de usuário, de projeto e locais. Você não pode editar hooks de outras origens, como configurações gerenciadas ou plugins | v2.1.269 |
| **Sandbox** | Ver se os comandos Bash do Claude são executados [em sandbox](https://code.claude.com/docs/pt/sandboxing.md), alternar o modo do sandbox e adicionar [comandos excluídos](https://code.claude.com/docs/pt/settings-reference.md#sandbox-excludedcommands) | v2.1.280 |
| **Enable Remote Control for all sessions** | [Conectar sessões ao Remote Control automaticamente](https://code.claude.com/docs/pt/remote-control.md#enable-remote-control-for-all-sessions). A alteração também se aplica a sessões já abertas no VS Code, e desativá-la as desconecta | v2.1.203, ou v2.1.261 para sessões nas suas outras janelas do VS Code |

## Comandos e atalhos do VS Code

Estas tabelas listam comandos comuns, seus atalhos de teclado e a versão da extensão do VS Code que cada um requer. Para executar a maioria dos comandos pelo nome, abra a Command Palette com `Cmd+Shift+P` (Mac) ou `Ctrl+Shift+P` (Windows/Linux) e digite "Claude Code". Se um atalho exigir que o Claude esteja em foco, execute o comando **Focus Input** a partir do editor para mover o foco para a [caixa de prompt](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-prompt-box) antes de pressionar o atalho.

### Comandos para abrir e navegar no Claude Code

Estes comandos abrem o Claude Code, movem seu foco ou alteram a visualização:

| Comando | Atalho | Descrição | Versão mínima |
| :- | :- | :- | :- |
| Focus Input | `Cmd+Esc` (Mac) / `Alt+Y` (Windows) / `Ctrl+Esc` (Linux) | Alterna o foco entre o editor e o Claude | - |
| Open in New Tab | `Cmd+Shift+Esc` (Mac) / `Shift+Alt+Y` (Windows) / `Ctrl+Shift+Esc` (Linux) | Abre uma nova conversa como uma aba do editor | - |
| Open in New Window | - | Abre uma nova conversa em uma janela separada | - |
| Open in Side Bar | - | Abre o Claude na barra lateral. Para preencher previamente uma nova conversa no Claude Code v2.1.330 ou posterior, associe uma tecla a `claude-vscode.sidebar.open` com `"args": { "prompt": "Review this file" }` | - |
| Open in Terminal | - | Abre o Claude no [modo terminal](#switch-to-terminal-mode) | - |
| Focus Last Message | - | Move o foco do teclado para a mensagem mais recente do painel de chat ou para um prompt de permissão pendente | v2.1.268 |
| Go to Previous Prompt, Go to Next Prompt | `Cmd+Option+Up`, `Cmd+Option+Down` (Mac) / `Ctrl+Alt+Up`, `Ctrl+Alt+Down` (Windows/Linux) | Rola a conversa até o seu prompt anterior ou seguinte. Os atalhos exigem que o Claude esteja em foco. Requer Claude Code v2.1.339 ou posterior com a [configuração **New Look**](#turn-the-new-look-on-or-off) ativada | v2.1.339 |
| Toggle Focus View | `Ctrl+Option+F` (Mac) / `Ctrl+Alt+F` (Windows/Linux) | Oculta ou exibe a atividade das ferramentas na conversa. O atalho requer um painel de chat visível | v2.1.221 |

No Windows, `Alt+Y` e `Shift+Alt+Y` requerem a versão 2.1.335 ou posterior da extensão. Se sua janela do VS Code no Windows estiver conectada ao WSL, a um host SSH ou a um dev container, use `Alt+Y` e `Shift+Alt+Y` também nesse caso.

### Comandos para prompts e edições

Estes comandos acrescentam conteúdo ao seu prompt ou atuam sobre as edições do Claude:

| Comando | Atalho | Descrição | Versão mínima |
| :- | :- | :- | :- |
| Insert @-Mention Reference | `Option+K` (Mac) / `Alt+K` (Windows/Linux) | Insere uma referência ao arquivo e à seleção atuais (requer que o editor esteja em foco) | - |
| Add Cell to Chat | - | Adiciona à caixa de prompt uma célula de notebook, sua saída de texto ou erro e uma @-menção ao notebook | v2.1.331 |
| Resolve Merge Conflicts | - | Coloca uma solicitação de resolução de conflitos na caixa de prompt. Clique no botão deste comando na **Editor Toolbar** de um arquivo com conflito ou na seção **Merge Changes** no Source Control | v2.1.331 |
| `claude-vscode.toggleDictation` | `Cmd+D` (Mac) / `Ctrl+D` (Windows/Linux) | Inicia ou interrompe o [ditado por voz](https://code.claude.com/docs/pt/voice-dictation.md). O atalho exige que o Claude esteja em foco. Este comando não está na Command Palette | - |
| Accept Change at Cursor | - | Aceita a alteração no cursor ao [revisar uma edição proposta](https://code.claude.com/docs/pt/vs-code-guide.md#review-a-proposed-edit) uma alteração por vez | v2.1.275 |
| Reject Change at Cursor | - | Reverte a alteração no cursor ao revisar uma edição proposta uma alteração por vez | v2.1.275 |
| Review Session Changes | - | Abre uma aba de diff somente leitura dos arquivos que o Claude editou nesta sessão. A aba omite alguns arquivos, como aqueles alterados apenas por comandos de shell. Não disponível no [modo terminal](#switch-to-terminal-mode). Requer Claude Code v2.1.334 ou posterior | v2.1.334 |

### Comandos para sessões, logs e logout

Estes comandos gerenciam suas sessões e a extensão do VS Code:

| Comando | Atalho | Descrição | Versão mínima |
| :- | :- | :- | :- |
| New Session | `Cmd+N` (Mac) / `Ctrl+N` (Windows/Linux) | Inicia uma nova conversa. Requer que o Claude esteja em foco e que `enableNewConversationShortcut` esteja definido como `true` | - |
| Reopen Closed Session | `Cmd+Shift+T` (Mac) / `Ctrl+Shift+T` (Windows/Linux) | Reabre a última aba de sessão do Claude que você fechou. Se a última aba que você fechou era um arquivo, o atalho reabre esse arquivo | - |
| Next Session, Previous Session | - | Alterna para a sessão abaixo ou acima da sessão atual no [Session history](https://code.claude.com/docs/pt/vs-code-guide.md#resume-past-conversations). Requer Claude Code v2.1.339 ou posterior com a [configuração **New Look**](#turn-the-new-look-on-or-off) ativada | v2.1.339 |
| Rename Session Tab | - | Renomeia a sessão na aba ativa do Claude | v2.1.257 |
| Add Session Tab to Group | - | Adiciona a sessão na aba ativa do Claude a um [grupo de sessões](https://code.claude.com/docs/pt/vs-code-guide.md#organize-sessions-into-groups) que você escolhe ou cria | v2.1.257 |
| Mark Session as Unread | - | Marca a sessão na aba ativa do Claude como não lida na lista de sessões | v2.1.257 |
| Show Logs | - | Exibe os logs de depuração da extensão | - |
| Logout | - | Faz logout da sua conta Anthropic | - |

## Usar um leitor de tela

O painel de chat funciona com leitores de tela sem nenhuma configuração, na versão 2.1.236 ou posterior da extensão do VS Code. Para a interface de terminal, ative o [modo de leitor de tela](https://code.claude.com/docs/pt/accessibility.md) próprio da CLI do Claude Code.

Seu leitor de tela anuncia estes eventos no painel de chat:

* **Respostas**: cada resposta quando estiver completa, com os blocos de código resumidos como uma contagem de linhas
* **Solicitações**: prompts de permissão, perguntas do Claude e planos prontos para sua revisão
* **Mudanças de status**: por exemplo, quando o Claude começa a trabalhar, está pronto para receber entrada ou coloca sua mensagem na fila
* **Erros e prompts de consentimento**: erros na conversa, o [prompt de consentimento de créditos de uso](https://code.claude.com/docs/pt/model-config.md#fable-and-usage-credits) e o [prompt de requisição sinalizada](https://code.claude.com/docs/pt/model-config.md#ask-before-switching)

### Navegar por uma conversa com um leitor de tela

Você pode navegar pela conversa destas maneiras:

* **Pular entre turnos**: use a navegação por títulos. Cada prompt e sua resposta têm um título oculto rotulado com o prompt que os iniciou.
* **Ler no seu próprio ritmo**: pressione `Tab` até que o foco chegue à conversa.
* **Ir para a mensagem mais recente ou para um prompt de permissão pendente**: execute **Claude Code: Focus Last Message** na Command Palette.

### Usar o teclado para alterar onde uma aprovação é salva

Algumas opções de prompt de permissão salvam sua aprovação, e o rótulo da opção indica onde, como "all projects" ou "this session". Para alterar isso pelo teclado, coloque o foco na opção e pressione a tecla de seta `Left` ou `Right`. Requer Claude Code v2.1.268 ou posterior.

## Conectar a CLI do Claude Code, scripts e links ao VS Code

Você pode conectar a CLI do Claude Code ao VS Code ou abrir uma conversa a partir de um script ou link.

### Extensão do VS Code vs. CLI do Claude Code

O Claude Code também está disponível como uma interface de linha de comando (CLI) que você executa em um terminal. A extensão do VS Code e a CLI compartilham seu histórico de conversas e as [configurações do Claude Code](https://code.claude.com/docs/pt/settings.md), para que você possa iniciar uma tarefa em uma e continuá-la na outra.

Alguns [comandos](https://code.claude.com/docs/pt/commands.md) e o [atalho de shell `!`](https://code.claude.com/docs/pt/interactive-mode#shell-mode-with-prefix) estão disponíveis apenas na CLI. Para usá-los, [execute a CLI no terminal do VS Code](#run-cli-in-vs-code).

### Executar a CLI do Claude Code com o VS Code

A cópia do Claude Code incluída na extensão do VS Code serve ao painel de chat e não adiciona o comando `claude` ao seu terminal. Para executar `claude` em qualquer terminal, incluindo o do VS Code, instale a [CLI independente](https://code.claude.com/docs/pt/setup.md). Se o seu shell ainda não encontrar o comando, [verifique seu PATH](https://code.claude.com/docs/pt/troubleshoot-install.md#verify-your-path).

Quando a CLI está conectada à extensão, os diffs abrem no editor e o Claude pode ler os erros e avisos do VS Code. A forma de conectar depende do terminal:

* **Terminal integrado do VS Code**: com a extensão instalada, abra o terminal com `` Ctrl+` `` e execute `claude`. A CLI se conecta automaticamente.
* **Um terminal externo**: execute `claude` na pasta que está aberta no VS Code, digite `/ide` e selecione VS Code.

Se você digitar `/ide` e vir `No available IDEs detected`, verifique se a extensão está instalada e se a pasta onde você executou `claude` está aberta no VS Code.

#### Continuar uma conversa do painel de chat na CLI

Para continuar uma conversa do [painel de chat](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-chat-panel) na CLI, execute `claude --resume` na pasta onde você iniciou a conversa e depois selecione a conversa.

#### Alternar para o modo terminal

Você pode fazer com que o [ícone do Claude](https://code.claude.com/docs/pt/vs-code.md#get-started) no editor abra a CLI em vez do painel de chat. Para configurar isso, abra a [configuração **Use Terminal**](vscode://settings/claudeCode.useTerminal), ou pesquise `claudeCode.useTerminal` nas configurações do VS Code, e marque a caixa. Requer a [CLI independente](https://code.claude.com/docs/pt/setup.md).

### Como a CLI do Claude Code se conecta ao VS Code

A CLI se conecta ao VS Code por meio de um servidor [MCP](https://code.claude.com/docs/pt/mcp.md) local chamado `ide`, que a extensão do VS Code executa. Você não o configura, por isso ele fica oculto em `/mcp`. Para analisá-lo, veja [o que a CLI envia](#editor-context-the-cli-sends) e [como a conexão é protegida](#ide-server-connection-security). Se sua organização adiciona ferramentas MCP à allowlist com um [hook `PreToolUse`](https://code.claude.com/docs/pt/hooks#pretooluse), leve em conta [as ferramentas deste servidor](#ide-server-tools) no hook.

#### Contexto do editor que a CLI envia

Enquanto a CLI está conectada, ela envia a seleção do seu editor e o caminho do arquivo ativo a cada prompt. A transcrição da CLI exibe `⧉ Selected N lines from <file>` quando uma seleção é incluída. Você pode limitar o que ela envia:

* **Todos os arquivos**: desative as [configurações **Attach Selection** e **Attach Open File**](https://code.claude.com/docs/pt/vs-code-guide.md#keep-your-selection-and-open-file-out-of-your-messages).
* **Arquivos sensíveis**: para excluir um arquivo sensível como `.env`, adicione uma [regra de negação `Read`](https://code.claude.com/docs/pt/permissions#read-and-edit) para o caminho dele. Uma regra de negação correspondente impede que tanto o texto selecionado quanto o aviso de arquivo aberto desse arquivo cheguem ao Claude.

#### Segurança da conexão do servidor MCP do IDE

**Transporte e autenticação.** O servidor se vincula a `127.0.0.1` em uma porta aleatória no intervalo 10000–65535, e a porta não é configurável. O transporte e o token de autenticação funcionam da seguinte forma:

* **Transporte**: `ws://` sem criptografia. Como o socket é somente loopback, qualquer processo que pudesse capturar o tráfego também poderia ler o token do arquivo de bloqueio, portanto o TLS não acrescentaria proteção.
* **Token de autenticação**: cada ativação da extensão gera um novo token de autenticação aleatório e o grava em um arquivo de bloqueio em `~/.claude/ide/<port>.lock`. A CLI precisa apresentar o token como o cabeçalho `X-Claude-Code-Ide-Authorization` para se conectar.
* **Permissões do arquivo de bloqueio**: no macOS e no Linux, o arquivo de bloqueio tem permissões `0600`, de modo que apenas o usuário que executa o VS Code pode lê-lo. Se você iniciar o VS Code com `CLAUDE_CONFIG_DIR` em seu ambiente, o arquivo de bloqueio é gravado em `$CLAUDE_CONFIG_DIR/ide/`.

#### Ferramentas do servidor MCP do IDE

**Ferramentas expostas ao modelo.** Apenas duas das ferramentas do servidor são visíveis para o modelo. A CLI filtra as demais antes que a lista de ferramentas chegue ao Claude.

| Nome da ferramenta (como visto pelos hooks) | O que faz | Somente leitura |
| - | - | - |
| `mcp__ide__getDiagnostics` | Retorna diagnósticos do servidor de linguagem: os erros e avisos do painel Problems do VS Code. Opcionalmente restrito a um arquivo. | Sim |
| `mcp__ide__executeCode` | Executa código Python no kernel do notebook Jupyter ativo. Você [confirma cada execução](#confirm-notebook-cell-runs). | Não |

A ferramenta `mcp__ide__executeCode` requer um notebook ativo, um kernel Python e a extensão Jupyter, `ms-toolsai.jupyter`.

#### Corresponder às ferramentas de diagnóstico do VS Code em hooks e regras de permissão

O Claude lê os erros e avisos do VS Code com uma ferramenta diferente na CLI e no painel de chat. Para abranger ambas em um hook ou regra de permissão, nomeie `mcp__ide__getDiagnostics` para a CLI e `mcp__claude-vscode__getDiagnostics` para o painel de chat. A ferramenta do painel de chat requer Claude Code v2.1.285 ou posterior.

Este exemplo de `~/.claude/settings.json` bloqueia ambas as ferramentas de diagnóstico com [regras de negação](https://code.claude.com/docs/pt/permissions.md#mcp):

```json theme={null}
{
  "permissions": {
    "deny": [
      "mcp__ide__getDiagnostics",
      "mcp__claude-vscode__getDiagnostics"
    ]
  }
}
```

#### Confirmar execuções de células de notebook Jupyter

**A execução no Jupyter sempre pede confirmação antes.** `mcp__ide__executeCode` não pode executar nada silenciosamente. Cada chamada passa por estas etapas:

1. O código aparece como uma nova célula no final do notebook ativo.
2. Um menu Quick Pick pede que você selecione **Execute** ou **Cancel**. Se você cancelar ou pressionar `Esc`, nada é executado.

A confirmação do Quick Pick é separada dos hooks `PreToolUse`. Uma entrada de allowlist para `mcp__ide__executeCode` permite que o Claude *proponha* executar uma célula; é o Quick Pick dentro do VS Code que permite que ela seja *de fato* executada.

### Abrir uma aba do Claude Code a partir de outras ferramentas

Para abrir uma aba do Claude Code a partir de um alias de shell ou script, abra a URL `vscode://anthropic.claude-code/open`. A aba abre na janela do VS Code em foco, e o VS Code é iniciado primeiro se não estiver em execução.

Estes comandos abrem a URL a partir do seu shell:

> [tab] macOS
>
> ```bash theme={null}
> open "vscode://anthropic.claude-code/open"
> ```

> [tab] Linux
>
> ```bash theme={null}
> xdg-open "vscode://anthropic.claude-code/open"
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> Start-Process "vscode://anthropic.claude-code/open"
> ```

> [tab] Windows CMD
>
> ```cmd theme={null}
> start "" "vscode://anthropic.claude-code/open"
> ```

A URL aceita dois parâmetros de consulta opcionais:

| Parâmetro | Descrição |
| - | - |
| `prompt` | Texto para preencher previamente na caixa de prompt. Deve ser codificado para URL. O prompt é preenchido previamente, mas não é enviado automaticamente. |
| `session` | [ID de uma sessão](https://code.claude.com/docs/pt/headless.md#continue-conversations) a ser retomada, da pasta aberta no VS Code. Se a sessão não for encontrada, uma nova conversa é iniciada. |

Por exemplo, esta URL abre uma aba com "review my changes" na caixa de prompt:

```text theme={null}
vscode://anthropic.claude-code/open?prompt=review%20my%20changes
```

### Compartilhar um link de instalação de plugin

Para levar alguém diretamente à instalação de um [plugin](https://code.claude.com/docs/pt/plugins/overview.md) específico, envie a essa pessoa a URL `install-plugin` da extensão do VS Code. Abri-la inicia ou coloca em foco o VS Code, abre o painel de chat e abre a caixa de diálogo de plugins na escolha de escopo desse plugin. Nada é instalado até que a pessoa escolha um escopo. Se o marketplace do plugin ainda não estiver configurado no Claude Code dela, a caixa de diálogo primeiro pede que ela o adicione.

Este exemplo aponta para o plugin `code-review` no marketplace oficial da Anthropic. Substitua os valores de `plugin` e `marketplace` pelos do seu plugin:

```text theme={null}
vscode://anthropic.claude-code/install-plugin?plugin=code-review&marketplace=anthropics/claude-plugins-official
```

A URL `install-plugin` aceita estes parâmetros de consulta:

| Parâmetro | Descrição |
| - | - |
| `plugin` | O nome do plugin conforme listado pelo seu marketplace. Obrigatório. |
| `marketplace` | A [origem](https://code.claude.com/docs/pt/plugins/install.md#add-a-marketplace) do marketplace: um `owner/repo` do GitHub, uma URL `https://` ou um endereço SSH do git como `git@github.com:owner/repo.git`. O padrão é `anthropics/claude-plugins-official` quando omitido. |

Se um link falhar com `Invalid plugin installation URL`, verifique se você definiu o parâmetro `marketplace` como a origem do marketplace, pois o nome do marketplace não é aceito. Para fixar um marketplace fora da organização `anthropics` do GitHub em um branch ou tag, adicione `%23` e o nome do branch ou tag ao final do valor de `marketplace`.

No GitHub, coloque a URL em um bloco de código, porque [o link é renderizado como texto simples](https://code.claude.com/docs/pt/deep-links.md#the-link-renders-as-plain-text-instead-of-being-clickable) ali.

## Desativar ou desinstalar a extensão do VS Code

Para desativar ou remover a extensão do Claude Code, abra a visualização Extensions do VS Code, selecione **Claude Code** e escolha uma ação:

* **Disable**: desativa a extensão e a mantém instalada. Para desativá-la no workspace atual, selecione **Disable (Workspace)** no menu suspenso do botão **Disable**.
* **Uninstall**: remove a extensão. Depois disso, você pode [remover os dados que ela deixa](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#remove-leftover-data) e [impedir que a CLI do Claude Code a reinstale](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#an-uninstalled-extension-comes-back).

## Recursos relacionados

* [Referência da CLI](https://code.claude.com/docs/pt/cli-reference.md): comandos e flags do `claude`
* [Iniciar sessões a partir de links](https://code.claude.com/docs/pt/deep-links.md): abra uma sessão de terminal a partir de um link `claude-cli://`
