---
id:
tipo: "Claude Code no Vs Code"
capitulo: "01"
versao: 
agente:
  instrucoes: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://code.claude.com/docs/.well-known/search?q={query}
  method: GET
  documentacao: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

## Documentation Index

> Fetch the complete documentation index at: https://code.claude.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Use Claude Code no VS Code

> Instale a extensão Claude Code para VS Code ou Cursor, faça login e tenha sua primeira conversa com o Claude em um painel de chat ao lado dos seus arquivos.

A extensão Claude Code adiciona um painel de chat ao VS Code, ao lado dos arquivos nos quais você está trabalhando. O Claude pode ler, criar e editar arquivos no seu projeto e executar comandos, seja você escrevendo código, documentação ou anotações. Você pode revisar os planos e as edições dele no editor.

A extensão é a forma recomendada de usar o Claude Code no VS Code, e você também pode instalá-la no Cursor e em outros editores baseados no VS Code.

As outras páginas da extensão do VS Code abordam estes tópicos:

* [Use a extensão do VS Code](https://code.claude.com/docs/pt/vs-code-guide.md)
  * [Partes da extensão do VS Code](https://code.claude.com/docs/pt/vs-code-guide.md#other-ways-to-open-claude-code)
  * [Converse com o Claude](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-chat-panel)
  * [Anexe arquivos, troque de modelo e execute comandos](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-prompt-box)
  * [Adicione contexto a um prompt](https://code.claude.com/docs/pt/vs-code-guide.md#add-context-to-a-prompt)
  * [Mantenha sua seleção e o arquivo aberto fora das suas mensagens](https://code.claude.com/docs/pt/vs-code-guide.md#keep-your-selection-and-open-file-out-of-your-messages)
  * [Permita que o Claude leia seus comandos do terminal e as abas abertas](https://code.claude.com/docs/pt/vs-code-guide.md#let-claude-read-your-terminal-commands-and-open-tabs)
  * [Faça o Claude perguntar antes ou desative o acesso ao terminal e às abas](https://code.claude.com/docs/pt/vs-code-guide.md#control-access-to-your-terminal-and-tabs)
  * [Coloque uma mensagem na fila enquanto o Claude trabalha](https://code.claude.com/docs/pt/vs-code-guide.md#queue-a-message-while-claude-works)
  * [Altere o modelo e o nível de esforço](https://code.claude.com/docs/pt/vs-code-guide.md#change-the-model-and-effort-level)
  * [Trabalhe com as respostas do Claude](https://code.claude.com/docs/pt/vs-code-guide.md#work-with-responses)
  * [Visualize diagramas nas respostas](https://code.claude.com/docs/pt/vs-code-guide.md#mermaid-diagrams-in-responses)
  * [Verifique o uso de contexto e o cache de prompt](https://code.claude.com/docs/pt/vs-code-guide.md#prompt-box-indicators)
  * [Controle e revise edições](https://code.claude.com/docs/pt/vs-code-guide.md#review-and-undo-edits)
  * [Alterne os modos de permissão](https://code.claude.com/docs/pt/vs-code-guide.md#switch-permission-modes)
  * [Revise um plano antes de o Claude começar](https://code.claude.com/docs/pt/vs-code-guide.md#review-a-plan)
  * [Revise uma edição proposta](https://code.claude.com/docs/pt/vs-code-guide.md#review-a-proposed-edit)
  * [Revise as alterações depois que o Claude editar](https://code.claude.com/docs/pt/vs-code-guide.md#review-a-sessions-changes)
  * [Volte atrás com checkpoints](https://code.claude.com/docs/pt/vs-code-guide.md#rewind-with-checkpoints)
  * [Faça commit das alterações e abra um pull request](https://code.claude.com/docs/pt/vs-code-guide.md#commit-changes-and-open-a-pull-request)
  * [Edite notebooks Jupyter](https://code.claude.com/docs/pt/vs-code-guide.md#work-with-jupyter-notebooks)
  * [Gerencie sessões e tarefas em segundo plano](https://code.claude.com/docs/pt/vs-code-guide.md#manage-sessions)
  * [Retome conversas anteriores](https://code.claude.com/docs/pt/vs-code-guide.md#resume-past-conversations)
  * [Encontre uma sessão ausente](https://code.claude.com/docs/pt/vs-code-guide.md#find-a-missing-session)
  * [Retome sessões na nuvem do claude.ai](https://code.claude.com/docs/pt/vs-code-guide.md#resume-cloud-sessions-from-claude-ai)
  * [Execute várias conversas](https://code.claude.com/docs/pt/vs-code-guide.md#run-multiple-conversations)
  * [Acompanhe subagentes e tarefas em segundo plano](https://code.claude.com/docs/pt/vs-code-guide.md#monitor-background-processes)
  * [Mova um comando ou subagente em execução para segundo plano](https://code.claude.com/docs/pt/vs-code-guide.md#move-a-running-command-or-subagent-to-the-background)
  * [Renomeie, arquive ou exclua uma sessão](https://code.claude.com/docs/pt/vs-code-guide.md#archive-or-restore-a-session)
  * [Organize sessões em grupos](https://code.claude.com/docs/pt/vs-code-guide.md#organize-sessions-into-groups)
  * [Filtre a lista de sessões](https://code.claude.com/docs/pt/vs-code-guide.md#filter-the-sessions-list)
  * [Continue conversas após um recarregamento](https://code.claude.com/docs/pt/vs-code-guide.md#continue-conversations-after-a-reload)
  * [Conecte servidores MCP, plugins e o Chrome](https://code.claude.com/docs/pt/vs-code-guide.md#connect-mcp-servers-plugins-and-chrome)
  * [Conecte-se a ferramentas externas com MCP](https://code.claude.com/docs/pt/vs-code-guide.md#connect-to-external-tools-with-mcp)
  * [Gerencie plugins](https://code.claude.com/docs/pt/vs-code-guide.md#manage-plugins)
  * [Automatize tarefas do navegador com o Chrome](https://code.claude.com/docs/pt/vs-code-guide.md#automate-browser-tasks-with-chrome)
* [Configurações e atalhos da extensão do VS Code](https://code.claude.com/docs/pt/vs-code-settings.md)
  * [Altere configurações comuns](https://code.claude.com/docs/pt/vs-code-settings.md#change-common-settings)
  * [Ative ou desative a configuração New Look](https://code.claude.com/docs/pt/vs-code-settings.md#turn-the-new-look-on-or-off)
  * [Controles que dependem da configuração New Look](https://code.claude.com/docs/pt/vs-code-settings.md#differences-with-new-look-off)
  * [Escolha onde o painel de chat é aberto](https://code.claude.com/docs/pt/vs-code-settings.md#choose-where-claude-lives)
  * [Altere a fonte do painel de chat](https://code.claude.com/docs/pt/vs-code-settings.md#change-the-font)
  * [Mantenha seleções em arquivos excluídos ou ignorados pelo Git fora das suas mensagens](https://code.claude.com/docs/pt/vs-code-settings.md#selected-text-from-excluded-or-ignored-files)
  * [Use ou desative os prompts sugeridos](https://code.claude.com/docs/pt/vs-code-settings.md#use-or-turn-off-suggested-prompts)
  * [Configurações da extensão do VS Code](https://code.claude.com/docs/pt/vs-code-settings.md#extension-settings)
  * [Configurações de permissão e contexto](https://code.claude.com/docs/pt/vs-code-settings.md#permission-and-context-settings)
  * [Configurações de aparência](https://code.claude.com/docs/pt/vs-code-settings.md#appearance-settings)
  * [Configurações de teclado e sessão](https://code.claude.com/docs/pt/vs-code-settings.md#keyboard-and-session-settings)
  * [Configurações de inicialização](https://code.claude.com/docs/pt/vs-code-settings.md#startup-settings)
  * [Use o menu de comandos da caixa de prompt](https://code.claude.com/docs/pt/vs-code-settings.md#command-menu)
  * [Comandos e atalhos do VS Code](https://code.claude.com/docs/pt/vs-code-settings.md#vs-code-commands-and-shortcuts)
  * [Comandos para abrir e navegar no Claude Code](https://code.claude.com/docs/pt/vs-code-settings.md#commands-to-open-and-navigate-claude-code)
  * [Comandos para prompts e edições](https://code.claude.com/docs/pt/vs-code-settings.md#commands-for-prompts-and-edits)
  * [Comandos para sessões, logs e logout](https://code.claude.com/docs/pt/vs-code-settings.md#commands-for-sessions-logs-and-sign-out)
  * [Use um leitor de tela](https://code.claude.com/docs/pt/vs-code-settings.md#use-a-screen-reader)
  * [Percorra uma conversa com um leitor de tela](https://code.claude.com/docs/pt/vs-code-settings.md#move-through-a-conversation-with-a-screen-reader)
  * [Use o teclado para alterar onde uma aprovação é salva](https://code.claude.com/docs/pt/vs-code-settings.md#change-where-a-permission-approval-is-saved)
  * [Conecte a CLI do Claude Code, scripts e links ao VS Code](https://code.claude.com/docs/pt/vs-code-settings.md#use-the-cli-and-launch-links)
  * [Extensão do VS Code vs. CLI do Claude Code](https://code.claude.com/docs/pt/vs-code-settings.md#vs-code-extension-vs-claude-code-cli)
  * [Execute a CLI do Claude Code com o VS Code](https://code.claude.com/docs/pt/vs-code-settings.md#run-cli-in-vs-code)
  * [Continue uma conversa do painel de chat na CLI](https://code.claude.com/docs/pt/vs-code-settings.md#continue-a-conversation-in-the-cli)
  * [Alterne para o modo terminal](https://code.claude.com/docs/pt/vs-code-settings.md#switch-to-terminal-mode)
  * [Como a CLI do Claude Code se conecta ao VS Code](https://code.claude.com/docs/pt/vs-code-settings.md#the-built-in-ide-mcp-server)
  * [Contexto do editor que a CLI envia](https://code.claude.com/docs/pt/vs-code-settings.md#editor-context-the-cli-sends)
  * [Segurança da conexão do servidor MCP do IDE](https://code.claude.com/docs/pt/vs-code-settings.md#ide-server-connection-security)
  * [Ferramentas do servidor MCP do IDE](https://code.claude.com/docs/pt/vs-code-settings.md#ide-server-tools)
  * [Corresponda às ferramentas de diagnóstico do VS Code em hooks e regras de permissão](https://code.claude.com/docs/pt/vs-code-settings.md#cover-diagnostics-in-hooks-and-permission-rules)
  * [Confirme a execução de células de notebooks Jupyter](https://code.claude.com/docs/pt/vs-code-settings.md#confirm-notebook-cell-runs)
  * [Abra uma aba do Claude Code a partir de outras ferramentas](https://code.claude.com/docs/pt/vs-code-settings.md#launch-a-vs-code-tab-from-other-tools)
  * [Compartilhe um link de instalação de plugin](https://code.claude.com/docs/pt/vs-code-settings.md#share-a-plugin-install-link)
  * [Desative ou desinstale a extensão do VS Code](https://code.claude.com/docs/pt/vs-code-settings.md#uninstall-the-extension)
* [Solucione problemas da extensão do VS Code](https://code.claude.com/docs/pt/vs-code-troubleshooting.md)
  * [Consulte uma mensagem de erro](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#fix-common-issues)
  * [Um botão ou comando está ausente](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#a-button-or-command-is-missing)
  * [Corrija problemas de instalação, inicialização e login](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#fix-startup-and-sign-in-problems)
  * [Você não consegue instalar a extensão do VS Code](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#extension-wont-install)
  * [Ícone do Claude não visível](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#spark-icon-not-visible)
  * [O painel de chat está em branco ou não pôde ser carregado](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#the-chat-panel-is-blank-or-couldn%E2%80%99t-load)
  * [O painel de chat pede que você faça login](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#the-panel-asks-you-to-sign-in)
  * [O Claude não responde](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#claude-code-never-responds)
  * [Corrija problemas de sessão](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#fix-session-problems)
  * [Uma conversa ainda está aberta em outro lugar](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#the-conversation-is-still-open-somewhere-else)
  * [Uma conversa retomada fica em branco no início](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#a-resumed-conversation-is-blank-at-first)
  * [Uma conversa trava ou não foi reaberta](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#a-conversation-was-not-reopened)
  * [O modo de planejamento está desativado depois que você retoma](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#plan-mode-is-off-after-you-resume)
  * [Run in background está ausente sob um subagente](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#the-run-in-background-action-is-missing-under-a-subagent)
  * [O Claude não consegue ver seus comandos do terminal ou as abas abertas](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#troubleshoot-access-to-your-terminal-and-tabs)
  * [Corrija atalhos de teclado](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#fix-keyboard-shortcuts)
  * [Cmd+Esc não faz nada no macOS](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#cmd-esc-does-nothing-on-macos)
  * [Ctrl+J adiciona uma nova linha na caixa de prompt](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#ctrl-j-adds-a-new-line-in-the-prompt-box)
  * [O ditado ou a aba Cloud falha atrás de um proxy com inspeção TLS](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#dictation-or-the-web-tab-fails-behind-a-tls-inspecting-proxy)
  * [Matemática em uma resposta aparece como código em vez de uma equação](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#a-formula-shows-as-raw-latex)
  * [A extensão do VS Code volta após uma desinstalação](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#an-uninstalled-extension-comes-back)
  * [Remova dados depois de desinstalar a extensão do VS Code](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#remove-leftover-data)
  * [Relate um problema](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#report-a-problem)
  * [O feedback está desativado](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#feedback-is-turned-off)

## Instalar a extensão do VS Code

Para instalar a extensão Claude Code para VS Code, selecione seu editor e clique em **Install** na página que se abrir:

> [card] [Instalar para VS Code](vscode:extension/anthropic.claude-code)

> [card] [Instalar para Cursor](cursor:extension/anthropic.claude-code)

Você também pode pesquisar por "Claude Code" na visualização de Extensões do seu editor, ou obtê-la no [Open VSX](https://open-vsx.org/extension/Anthropic/claude-code) para outros editores baseados no VS Code.

> [!NOTE]
>
> Os marketplaces de extensões são softwares de terceiros, que a Anthropic não endossa, mantém nem audita. A Anthropic envia extensões para publicação no Visual Studio Marketplace e no Open VSX Registry.

Depois de instalar a extensão, [abra o Claude Code e faça login](#get-started).

### Pré-requisitos

Para usar a extensão do VS Code, você precisa do seguinte:

* VS Code 1.94.0 ou superior
* Um [plano pago do Claude](https://claude.com/pricing) (Pro, Max, Ultra, Team ou Enterprise), ou uma conta do [Claude Console](https://platform.claude.com/) se você paga pelo uso da API

Se sua organização fornece o Claude por meio do Amazon Bedrock, Google Cloud, Microsoft Foundry ou de um gateway próprio, consulte [Fazer login e verificar o uso](#sign-in-and-check-usage).

## Inicie sua primeira conversa

A extensão do VS Code inclui sua própria cópia do Claude Code para o painel de chat, então só falta fazer login.

> [!TIP]
>
> Para um tour guiado dentro do VS Code, abra a Paleta de Comandos com `Cmd+Shift+P` (Mac) ou `Ctrl+Shift+P` (Windows/Linux) e execute **Claude Code: Open Walkthrough**.

Com um projeto aberto no VS Code, siga estas etapas para fazer uma pergunta ao Claude e pedir que ele faça uma edição:

**1. Abra o painel de chat**

Abra qualquer arquivo e clique no ícone do Claude, uma explosão estelar laranja, no canto superior direito do editor. Se ele não aparecer, consulte [Ícone do Claude não visível](https://code.claude.com/docs/pt/vs-code-troubleshooting.md#spark-icon-not-visible).

![Parte superior do editor do VS Code com um arquivo aberto e o ícone do Claude destacado no canto superior direito](https://mintcdn.com/claude-code/ixJJjRL6jU0loJl0/images/vs-code-editor-icon.png?fit=max\&auto=format\&n=ixJJjRL6jU0loJl0\&q=85\&s=d06871283abe8fab813f7a5774b25be6)

**2. Faça login**

Se o painel de chat mostrar uma tela de login, clique em **Claude.ai subscription** para um plano pago do Claude, ou em [**Anthropic Console**](#sign-in-with-an-anthropic-account) se você paga pelo uso da API. Conclua o login no seu navegador.

**3. Faça uma pergunta**

Digite uma pergunta na [caixa de prompt](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-prompt-box) na parte inferior do painel de chat e pressione `Enter`. Por padrão, o Claude vê qual arquivo você tem aberto e o texto que você seleciona, e pode pesquisar e ler o restante do seu projeto para responder.

**4. Peça uma edição**

Peça ao Claude para corrigir quaisquer erros de digitação no arquivo aberto. Por padrão, na v2.1.283 ou posterior, as conversas começam no [modo auto](https://code.claude.com/docs/pt/permission-modes.md#which-mode-a-session-starts-in), então o Claude faz a edição sem perguntar. Para aprovar cada edição primeiro, [mude para o modo Manual](https://code.claude.com/docs/pt/vs-code-guide.md#switch-permission-modes).

Esta captura de tela mostra uma conversa no painel de chat, ao lado de um arquivo aberto:

![Editor VS Code com o painel de chat aberto no lado direito, mostrando uma conversa com Claude](https://mintcdn.com/claude-code/ixJJjRL6jU0loJl0/images/vs-code-extension-interface.jpg?fit=max\&auto=format\&n=ixJJjRL6jU0loJl0\&q=85\&s=2177da3ae90f8b9c30b54771df93968f)

> [!NOTE]
>
> As capturas de tela mostram o design padrão para primeiras instalações no VS Code para desktop a partir da v2.1.339. Se o seu painel de chat parecer diferente, ative a [configuração **New Look**](https://code.claude.com/docs/pt/vs-code-settings.md#turn-the-new-look-on-or-off).

## Recursos da extensão do VS Code

Depois da sua primeira conversa, estas são as principais coisas que você pode fazer com a extensão do VS Code:

* **[Conversar com o Claude](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-chat-panel)**: indique arquivos ao Claude, troque de modelo e trabalhe com as respostas dele.
* **[Controlar e revisar edições](https://code.claude.com/docs/pt/vs-code-guide.md#review-and-undo-edits)**: aprove cada edição, revise um plano primeiro ou desfaça alterações.
* **[Gerenciar sessões e tarefas em segundo plano](https://code.claude.com/docs/pt/vs-code-guide.md#manage-sessions)**: execute conversas lado a lado e retome conversas anteriores.
* **[Conectar outras ferramentas](https://code.claude.com/docs/pt/vs-code-guide.md#connect-mcp-servers-plugins-and-chrome)**: adicione [servidores MCP](https://code.claude.com/docs/pt/mcp.md) e [plugins](https://code.claude.com/docs/pt/plugins/overview.md), ou permita que o Claude use o Chrome.
* **[Fazer login e verificar o uso](#sign-in-and-check-usage)**: troque de conta, use um provedor e veja seu uso.

## Fazer login e verificar o uso

Você pode usar a extensão do VS Code com uma assinatura do claude.ai, uma conta do Claude Console, um [provedor terceirizado](#use-third-party-providers) ou o [gateway de apps do Claude](#sign-in-to-a-claude-apps-gateway) da sua organização.

### Fazer login com uma conta Anthropic

Para fazer login, clique no botão da sua conta na tela de login do painel de chat e, em seguida, conclua no seu navegador:

* **Claude.ai subscription**: use um plano Pro, Max, Ultra, Team ou Enterprise
* **Anthropic Console**: use uma conta do Claude Console e pague pelo uso da API. Quando você faz login, o Claude Code cria uma chave de API na sua organização do Console.
* **Anthropic Console (no API key)**: se você vir este botão, pode pagar pelo uso da API [sem criar uma chave de API](https://code.claude.com/docs/pt/authentication.md#sign-in-without-an-api-key)

Se o seu navegador não abrir durante o login, faça login na URL exibida no painel de chat. De volta ao VS Code, cole o código de autorização que você receber e clique em **Continue**.

### Trocar de conta ou sair

A extensão do VS Code e a [CLI do Claude Code](https://code.claude.com/docs/pt/vs-code-settings.md#vs-code-extension-vs-claude-code-cli) compartilham um único [login salvo](https://code.claude.com/docs/pt/authentication.md#credential-management). Para ver ou alterar qual conta você está usando, digite `/` na [caixa de prompt](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-prompt-box) e selecione uma destas entradas:

* **Status**: verifique em qual conta você está conectado
* **Switch account**: abra a tela de login e faça login com outra conta
* **Sign out**: saia da sua conta Anthropic. Você também [perde os logins salvos de servidores MCP e os segredos de plugins](https://code.claude.com/docs/pt/troubleshoot-install.md#not-logged-in-or-token-expired).

Se você usa um [provedor terceirizado](#use-third-party-providers), não verá a entrada **Sign out**. Na maioria dos casos, também não verá a entrada **Switch account**.

### Usar provedores terceirizados

Por padrão, o Claude Code se conecta diretamente à API da Anthropic. Se você usa o Claude por meio do Amazon Bedrock, da Agent Platform do Google Cloud ou do Microsoft Foundry, siga estas etapas para conectar a extensão do VS Code a esse provedor:

**1. Desative a tela de login**

Abra a [configuração **Disable Login Prompt**](vscode://settings/claudeCode.disableLoginPrompt), ou pesquise por `claudeCode.disableLoginPrompt` nas configurações do VS Code, e marque a caixa.

**2. Configure o seu provedor**

Siga o guia do [Amazon Bedrock](https://code.claude.com/docs/pt/amazon-bedrock.md), da [Agent Platform do Google Cloud](https://code.claude.com/docs/pt/google-vertex-ai.md) ou do [Microsoft Foundry](https://code.claude.com/docs/pt/microsoft-foundry.md).

**3. Salve as variáveis de ambiente do seu provedor**

Coloque as variáveis de ambiente do guia do seu provedor no bloco [`env`](https://code.claude.com/docs/pt/settings-reference#env) de `~/.claude/settings.json` para que a extensão e a [CLI do Claude Code](https://code.claude.com/docs/pt/vs-code-settings.md#vs-code-extension-vs-claude-code-cli) as recebam. `CLAUDE_CODE_USE_FOUNDRY` é um exemplo.

Em um provedor terceirizado, os recursos que exigem uma conta claude.ai não estão disponíveis, como as [barras de uso do plano](#check-account-and-usage), o [ditado por voz](https://code.claude.com/docs/pt/voice-dictation.md) e a [retomada de sessões na nuvem](https://code.claude.com/docs/pt/vs-code-guide.md#resume-cloud-sessions-from-claude-ai).

### Fazer login em um gateway de apps do Claude

Se sua organização executa um [gateway de apps do Claude](https://code.claude.com/docs/pt/claude-apps-gateway), você pode fazer login nele a partir do painel de chat depois que a [URL do gateway estiver definida](https://code.claude.com/docs/pt/claude-apps-gateway#set-the-gateway-url) no seu computador. Requer o Claude Code v2.1.316 ou posterior.

**1. Abra a tela de login**

Se você vir uma conversa no lugar da tela de login, digite `/` na caixa de prompt e selecione **Sign in to Cloud gateway**. Se você não vir essa entrada, selecione **Switch account**.

**2. Selecione o gateway**

Na tela de login, clique no botão rotulado **Cloud gateway**.

**3. Verifique a identidade do gateway**

Compare a URL do gateway e qualquer impressão digital de certificado exibida com o que seu administrador publicou. Se alguma delas for diferente, clique em **Cancel sign-in** e informe seu administrador. Caso contrário, clique em **Sign in** para a URL e em **Yes, trust this gateway** para a impressão digital.

**4. Verifique o código no seu navegador**

Na página que abrir no seu navegador, verifique se o código corresponde ao exibido no painel de chat. Se corresponder, continue e faça login com sua conta de trabalho. Se não corresponder, feche a página e informe seu administrador.

Se a tela de login exibir uma mensagem que termina com `managed by your organization and must be completed in the terminal.`, atualize a extensão do VS Code. Se a mensagem persistir, ou se você preferir não atualizar, [instale a CLI do Claude Code](https://code.claude.com/docs/pt/setup.md), clique em **Run `claude` in terminal** e execute `/login` lá.

### Verificar conta e uso

Para ver o uso do seu plano ou o custo de uma sessão, digite `/usage` na [caixa de prompt](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-prompt-box). Os números na caixa de diálogo que se abre dependem de como você fez login:

* **Uma assinatura do claude.ai**: você vê barras para os limites do seu plano e um [detalhamento do que conta para eles](https://code.claude.com/docs/pt/costs.md#plan-usage-breakdown)
* **Logins sem limites de plano, como uma chave de API ou um provedor terceirizado**: você vê o custo e o uso de tokens desta sessão

## Próximos passos

Estas páginas abordam tarefas do dia a dia, correções, configurações e políticas da extensão do VS Code:

* [Usar a extensão do VS Code](https://code.claude.com/docs/pt/vs-code-guide.md): converse com o Claude, revise edições, gerencie sessões e conecte ferramentas
* [Solução de problemas da extensão do VS Code](https://code.claude.com/docs/pt/vs-code-troubleshooting.md): consulte um erro ou corrija um painel de chat que não abre
* [Configurações e atalhos](https://code.claude.com/docs/pt/vs-code-settings.md): mova o painel de chat, encontre um atalho ou [use um leitor de tela](https://code.claude.com/docs/pt/vs-code-settings.md#use-a-screen-reader)
* [Extensão do VS Code vs. CLI do Claude Code](https://code.claude.com/docs/pt/vs-code-settings.md#vs-code-extension-vs-claude-code-cli): veja o que elas compartilham e o que é exclusivo da CLI
* [Desativar ou desinstalar a extensão do VS Code](https://code.claude.com/docs/pt/vs-code-settings.md#uninstall-the-extension): desative-a ou remova-a
* [Segurança](https://code.claude.com/docs/pt/security.md) e [uso de dados](https://code.claude.com/docs/pt/data-usage.md): as proteções e as políticas de dados do Claude Code

