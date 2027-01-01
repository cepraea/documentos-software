---
id:
tipo: "Claude Code no Vs Code"
capitulo: "04"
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

# Solucionar problemas da extensão do VS Code

> Corrija a extensão do Claude Code para VS Code quando você não consegue instalá-la, iniciá-la ou fazer login, ou quando um botão, atalho ou conversa está ausente.

Se a [extensão do VS Code](https://code.claude.com/docs/pt/vs-code.md) não estiver funcionando, primeiro atualize-a na visualização Extensions do VS Code. Em seguida, abra a Command Palette com `Cmd+Shift+P` (Mac) ou `Ctrl+Shift+P` (Windows/Linux) e execute **Developer: Reload Window**.

## Consultar uma mensagem de erro

A tabela a seguir relaciona mensagens e sintomas às suas correções:

| O que você vê | Para onde ir |
| - | - |
| `API Error: 403 Request not allowed` depois de fazer login | [403 Forbidden após o login](https://code.claude.com/docs/pt/troubleshoot-install.md#403-forbidden-after-login) |
| `Not logged in · Please run /login` | [O painel de chat pede que você faça login](#the-panel-asks-you-to-sign-in) |
| Você é solicitado a fazer login novamente depois de já ter feito login | [Não conectado ou token expirado](https://code.claude.com/docs/pt/troubleshoot-install.md#not-logged-in-or-token-expired) |
| Uma mensagem que termina com `managed by your organization and must be completed in the terminal.` | [Fazer login em um gateway de apps do Claude](https://code.claude.com/docs/pt/vs-code.md#sign-in-to-a-claude-apps-gateway) |
| As credenciais do provedor de nuvem funcionam no seu terminal, mas não na extensão do VS Code | [Credenciais do Bedrock, Agent Platform ou Foundry não carregam](https://code.claude.com/docs/pt/troubleshoot-install.md#bedrock-agent-platform-or-foundry-credentials-not-loading) |
| `SSL certificate verification failed` ou `Self-signed certificate detected` | [Erros de certificado SSL](https://code.claude.com/docs/pt/errors.md#ssl-certificate-errors) |
| `Claude Code process exited with code 1`, ou outro código | [Claude Code process exited with code N](https://code.claude.com/docs/pt/errors.md#claude-code-process-exited-with-code-n) |
| `Claude Code didn’t finish starting in time` / `Claude Code did not finish starting` / `Subprocess initialization did not complete within 60000ms` | [Subprocess initialization did not complete within 60000ms](https://code.claude.com/docs/pt/errors.md#subprocess-initialization-did-not-complete-within-60000ms) |
| `Could not locate the Claude CLI on PATH` | [Could not locate the Claude CLI on PATH](https://code.claude.com/docs/pt/errors.md#could-not-locate-the-claude-cli-on-path) |
| `The connection to Claude Code ended. Your message may not have been processed` / `The connection to Claude Code ended before this message completed` | [The connection to Claude Code ended](https://code.claude.com/docs/pt/errors.md#the-connection-to-claude-code-ended-before-this-message-completed) |
| `The Claude Code program for this computer, the <build> build, could not be found` / `Claude Code couldn’t start. The program for this computer, the <build> build, couldn’t be found` | [The Claude Code program for this computer could not be found](https://code.claude.com/docs/pt/errors.md#the-claude-code-program-for-this-computer-could-not-be-found) |
| `Couldn’t set the model: Settings file is not valid JSON` / `Failed to set model: Settings file is not valid JSON` | [Corrigir um arquivo de configurações corrompido](https://code.claude.com/docs/pt/settings.md#fix-a-broken-settings-file) |
| Um aviso sobre caracteres invisíveis removidos quando você envia uma mensagem | Nada foi enviado. O texto limpo está de volta na caixa de prompt. Consulte [Caracteres invisíveis em prompts](https://code.claude.com/docs/pt/interactive-mode.md#invisible-characters-in-prompts) |
| `Removed 3 invisible characters from the pasted text`, ou outra contagem | O texto foi inserido sem esses caracteres. Consulte [Caracteres invisíveis em prompts](https://code.claude.com/docs/pt/interactive-mode.md#invisible-characters-in-prompts) |
| `The usage fix wasn’t fully sent. Open usage and try again.` depois que o Remote Control se conectou | [Desconecte o Remote Control](https://code.claude.com/docs/pt/remote-control.md#check-connection-status) e tente novamente |
| `Claude Code couldn’t load` | [O painel de chat está em branco ou não pôde ser carregado](#the-chat-panel-is-blank-or-couldn’t-load) |
| `This session is still open somewhere else` | [Uma conversa ainda está aberta em outro lugar](#the-conversation-is-still-open-somewhere-else) |
| `was not reopened` / `Something went wrong` | [Uma conversa trava ou não foi reaberta](#a-conversation-was-not-reopened) |
| `Dictation error:` / `Couldn’t load cloud sessions` / `Cloud sessions could not be loaded` atrás de um proxy | [O ditado ou a aba Cloud falha atrás de um proxy com inspeção de TLS](#dictation-or-the-web-tab-fails-behind-a-tls-inspecting-proxy) |
| `Feedback is turned off by your organization's policy or this environment's settings.` | [O feedback está desativado](#feedback-is-turned-off) |
| `claude` não é encontrado no terminal integrado do VS Code | [Executar a CLI do Claude Code com o VS Code](https://code.claude.com/docs/pt/vs-code-settings.md#run-cli-in-vs-code) |

## Um botão ou comando está ausente

Se você não encontrar um botão ou comando, verifique se ele precisa da [configuração **New Look**](https://code.claude.com/docs/pt/vs-code-settings.md#turn-the-new-look-on-or-off) ou se [muda com essa configuração](https://code.claude.com/docs/pt/vs-code-settings.md#differences-with-new-look-off). Atualize também a extensão do VS Code na visualização Extensions, pois recursos e [comandos](https://code.claude.com/docs/pt/vs-code-settings.md#vs-code-commands-and-shortcuts) têm versões mínimas. O número de versão da extensão corresponde à versão do Claude Code que ela inclui.

## Corrigir problemas de instalação, inicialização e login

Esses problemas podem impedir que você instale a extensão do VS Code, abra o [painel de chat](https://code.claude.com/docs/pt/vs-code-guide.md#use-the-chat-panel) ou inicie uma conversa.

### Você não consegue instalar a extensão do VS Code

Se um [link de instalação](https://code.claude.com/docs/pt/vs-code.md#install-the-extension) não abrir seu editor, permita que o navegador o abra quando solicitado. Você também pode pressionar `Cmd+Shift+X` (Mac) ou `Ctrl+Shift+X` (Windows/Linux) no editor e pesquisar por "Claude Code".

Se a extensão Claude Code não estiver listada, baixe o arquivo `.vsix` para sua plataforma no [Open VSX](https://open-vsx.org/extension/Anthropic/claude-code). Em seguida, execute **Extensions: Install from VSIX** na Command Palette.

### Ícone do Claude não visível

Se você não vê o [ícone do Claude](https://code.claude.com/docs/pt/vs-code.md#get-started) no canto superior direito do editor ou na Activity Bar à esquerda, tente estas verificações:

* **Abra um arquivo**: o ícone do editor aparece enquanto um arquivo está aberto
* **Verifique a confiança do workspace**: a extensão do VS Code não funciona no [Restricted Mode](https://code.visualstudio.com/docs/editor/workspace-trust). Se você confia na pasta, execute **Workspaces: Manage Workspace Trust** na Command Palette.
* **Verifique sua versão do VS Code**: abra a caixa de diálogo **About** do VS Code e confirme que é a 1.94.0 ou posterior
* **Verifique conflitos**: desative temporariamente outras extensões de IA

Você também pode [abrir o painel de chat pela Status Bar ou pela Command Palette](https://code.claude.com/docs/pt/vs-code-guide.md#other-ways-to-open-claude-code).

### O painel de chat está em branco ou não pôde ser carregado

Se o painel de chat abrir vazio, atualize a extensão do VS Code para a v2.1.309 ou posterior e execute **Developer: Reload Window** na Command Palette. Se depois você vir um aviso `Claude Code couldn’t load`, siga as etapas indicadas no aviso.

Se o painel de chat ainda não carregar, execute **Claude Code: Show Logs** na Command Palette e copie o log. Remova dele qualquer informação privada e, em seguida, [relate o problema](https://github.com/anthropics/claude-code/issues) no rastreador público.

### O painel de chat pede que você faça login

Uma solicitação inesperada de login tem uma correção diferente em cada um destes casos:

* **Você vê `Not logged in · Please run /login`**: faça login na tela que se abre automaticamente. Se nenhuma tela abrir, execute **Developer: Reload Window** na Command Palette.
* **Você definiu `ANTHROPIC_API_KEY` no seu shell**: faça login com sua conta do Claude. Para usar a chave em vez disso, siga estas etapas:
  1. Instale a [CLI independente](https://code.claude.com/docs/pt/setup.md).
  2. Execute `claude` nesse shell e [aprove a chave](https://code.claude.com/docs/pt/authentication.md#authentication-precedence).
  3. Encerre o VS Code e inicie-o a partir desse shell com `code .` para que ele herde a variável.

### O Claude não responde

Se o Claude não responder a um prompt, instale a [CLI independente](https://code.claude.com/docs/pt/setup.md) e execute `claude` no seu terminal para procurar um erro mais detalhado. Em seguida, [relate o problema](#report-a-problem).

## Corrigir problemas de sessão

Esses problemas aparecem quando você retoma uma conversa, recarrega a janela ou executa [subagentes](https://code.claude.com/docs/pt/sub-agents.md). Para uma conversa que você não consegue encontrar, consulte [Encontrar uma sessão ausente](https://code.claude.com/docs/pt/vs-code-guide.md#find-a-missing-session).

### Uma conversa ainda está aberta em outro lugar

Se você vir `This session is still open somewhere else` no lugar da caixa de prompt, outro processo do Claude Code está com a conversa aberta. Usar uma conversa em dois lugares pode misturar suas mensagens, então certifique-se de que o outro processo foi encerrado antes de clicar em **Open here anyway**:

* **Você a tem aberta em outro lugar**: saia do `claude` no terminal em que ele está em execução ou feche a conversa na outra janela do VS Code.
* **Você não tem mais nada aberto**: aguarde cerca de 10 minutos. Um processo de antes da reinicialização da extensão do VS Code geralmente termina dentro desse tempo.

### Uma conversa retomada fica em branco no início

Quando você [retoma uma conversa anterior](https://code.claude.com/docs/pt/vs-code-guide.md#resume-past-conversations) ou uma conversa [volta após um recarregamento](https://code.claude.com/docs/pt/vs-code-guide.md#continue-conversations-after-a-reload), suas mensagens podem ficar em branco enquanto o processo do Claude Code da conversa é iniciado. Após cerca de um segundo, `Waiting for your plugins…` ou `Starting Claude Code…` aparece no espaço vazio.

Aguarde as mensagens. Elas aparecem assim que o processo estiver pronto, ou após 20 segundos se a inicialização demorar mais.

### Uma conversa trava ou não foi reaberta

Se você vir `was not reopened` em um aviso após um recarregamento, a conversa não conseguiu terminar de abrir duas vezes seguidas, então um novo chat foi aberto. A conversa não foi alterada. Para tentar novamente, clique em **Open it anyway**.

Se o painel de chat travar ou mostrar `Something went wrong` enquanto uma conversa carrega, execute **Developer: Reload Window** na Command Palette. Na versão 2.1.301 ou posterior da extensão do VS Code, um novo chat é aberto depois que a conversa falha ao carregar duas vezes.

### O modo de planejamento está desativado depois que você retoma

Se o [modo de planejamento](https://code.claude.com/docs/pt/vs-code-guide.md#review-a-plan) estiver desativado depois que você retomar uma conversa e quiser continuar planejando, [altere o modo de permissão](https://code.claude.com/docs/pt/vs-code-guide.md#switch-permission-modes) para **Plan** antes de enviar sua próxima mensagem.

Quando a conversa que você retoma terminou no modo de planejamento, o Claude Code restaura o modo de planejamento. Requer o Claude Code v2.1.246 ou posterior. Nos casos a seguir, o Claude Code restaura o modo de planejamento somente se você tiver alternado para o modo de planejamento na versão 2.1.335 ou posterior da extensão do VS Code:

* A extensão [escolhe o modo de permissão inicial](https://code.claude.com/docs/pt/permission-modes.md#switch-permission-modes) a partir da configuração `claudeCode.initialPermissionMode` ou do modo de permissão que você selecionou em uma conversa anterior
* Você configurou a configuração `claudeCode.claudeProcessWrapper`
* Uma [regra de negação](https://code.claude.com/docs/pt/permissions.md#manage-permissions) remove a ferramenta [`ExitPlanMode`](https://code.claude.com/docs/pt/tools-reference)
* A configuração [`permissions.denyInsteadOfPrompting`](https://code.claude.com/docs/pt/settings-reference#permissions-denyinsteadofprompting) está ativada

### Run in background está ausente em um subagente

Você vê a ação **Run in background** assim que o Claude começa a aguardar um [subagente](https://code.claude.com/docs/pt/sub-agents.md#run-subagents-in-foreground-or-background) que ele criou a partir da conversa principal. Em um comando, a ação aparece após cerca de dois segundos.

Por padrão, no VS Code, a maioria dos subagentes não mostra essa ação. Para ver o motivo para um subagente, verifique de qual agente ele se ramifica no [mapa de agentes](https://code.claude.com/docs/pt/vs-code-guide.md#monitor-background-processes):

* **O agente principal**: o subagente foi iniciado em segundo plano, então o Claude não está aguardando por ele e você pode continuar trabalhando normalmente. Para que o Claude aguarde os subagentes, consulte [Deixar o Claude aguardar um subagente](https://code.claude.com/docs/pt/sub-agents.md#let-claude-wait-for-a-subagent).
* **Outro subagente**: a ação aparece apenas para subagentes criados pelo agente principal. Para encerrar antecipadamente um [subagente aninhado](https://code.claude.com/docs/pt/sub-agents.md#let-subagents-spawn-their-own-subagents), clique na linha dele no mapa e, em seguida, clique em **Stop agent** no cartão dele. Um subagente que esteja aguardando por ele então continua.

## O Claude não consegue ver seus comandos de terminal ou abas abertas

Se o Claude não consegue [ver seus comandos de terminal ou abas abertas](https://code.claude.com/docs/pt/vs-code-guide.md#let-claude-read-your-terminal-commands-and-open-tabs) a partir do painel de chat, verifique estas causas comuns:

* **Sem integração com o shell**: o Claude consulta comandos por meio da [integração com o shell](https://code.visualstudio.com/docs/terminal/shell-integration) do VS Code, que não está disponível no Command Prompt nem no Windows PowerShell com sua política de execução padrão. Para terminais sem ela, [inclua a saída com `@terminal`](https://code.claude.com/docs/pt/vs-code-guide#add-context-to-a-prompt).
* **Attach Open File está desativado**: o Claude não consegue listar suas abas enquanto a [configuração Attach Open File](https://code.claude.com/docs/pt/vs-code-guide.md#keep-your-selection-and-open-file-out-of-your-messages) estiver desativada
* **Você usa um provedor de terceiros ou desativou a telemetria**: o acesso ao terminal e às abas não está disponível no Amazon Bedrock nem em [outras sessões que ignoram feature flags](https://code.claude.com/docs/pt/env-vars.md#features-that-need-feature-flag-fetching)
* **Um wrapper de processo está definido**: o acesso ao terminal e às abas não está disponível quando você define a [configuração de extensão `claudeProcessWrapper`](https://code.claude.com/docs/pt/vs-code-settings#startup-settings)

## Corrigir atalhos de teclado

Um atalho pode falhar quando seu sistema operacional ou o Claude Code já usa as teclas dele.

### Cmd+Esc não faz nada no macOS

No macOS Tahoe e posteriores, o Game Overlay do sistema usa `Cmd+Esc` por padrão, então o VS Code não o recebe. Para liberar o atalho, acesse **System Settings > Keyboard > Keyboard Shortcuts > Game Controllers** e desmarque **Game Overlay**.

Como alternativa, vincule a extensão do VS Code a uma tecla diferente: abra o [editor de Keyboard Shortcuts](https://code.visualstudio.com/docs/configure/keybindings) do VS Code (`Cmd+K Cmd+S`), pesquise por `Claude Code: Focus Input` e atribua um novo atalho. Se o comando aparecer mais de uma vez nos resultados, atribua o mesmo atalho de teclado a cada linha.

### Ctrl+J adiciona uma nova linha na caixa de prompt

Para impedir que `Ctrl+J` adicione uma linha, [desvincule a tecla](https://code.claude.com/docs/pt/keybindings.md#unbind-default-shortcuts) em `~/.claude/keybindings.json` e, em seguida, execute **Developer: Reload Window** na Command Palette. Requer a versão 2.1.309 ou posterior da extensão do VS Code. Se você definiu a variável [`CLAUDE_CONFIG_DIR`](https://code.claude.com/docs/pt/env-vars), o `keybindings.json` está nesse diretório.

Se você já tem o arquivo, adicione a linha `"ctrl+j": null` ao objeto `bindings` da entrada cujo campo `context` é `Chat`. Se o arquivo não tiver uma entrada `Chat`, adicione uma.

Este exemplo é um arquivo `keybindings.json` completo que desvincula `Ctrl+J`:

```json theme={null}
{
  "bindings": [
    {
      "context": "Chat",
      "bindings": {
        "ctrl+j": null
      }
    }
  ]
}
```

Se `Ctrl+J` ainda adicionar uma linha, execute **Claude Code: Show Logs**. Se o log incluir `Ctrl+J in the chat input still inserts a newline`, corrija o problema indicado por essa mensagem.

## O ditado ou a aba Cloud falha atrás de um proxy com inspeção de TLS

Se o proxy da sua rede inspeciona o tráfego TLS, o [ditado por voz](https://code.claude.com/docs/pt/voice-dictation.md) e a [aba **Cloud**](https://code.claude.com/docs/pt/vs-code-guide.md#resume-cloud-sessions-from-claude-ai) podem falhar até que o Claude Code confie no certificado do proxy. Você vê mensagens como estas:

* **Ditado**: `Dictation error: Couldn’t connect to the speech service`, ou `Dictation error: WebSocket error:` em versões anteriores. Para confirmar a causa, execute **Claude Code: Show Logs** na Command Palette. Verifique na linha `WebSocket error` mais recente se há um erro de certificado, como `unable to get local issuer certificate`.
* **Aba Cloud**: `Couldn’t load cloud sessions`, `Cloud sessions could not be loaded` ou `Cloud sessions could not be read right now`. Você também pode ver `Your organization's policy could not be checked`. Versões anteriores mostram `Remote server is not connected`.
* **Log da extensão**, que **Claude Code: Show Logs** abre: `an authority that Claude Code does not trust`

Para confiar no certificado, siga estas etapas com a versão 2.1.307 ou posterior da extensão do VS Code:

**1. Obtenha o certificado**

Peça à sua equipe de TI o certificado CA raiz do proxy como um arquivo PEM.

**2. Aponte o Claude Code para o certificado**

No bloco `env` de `~/.claude/settings.json`, defina a variável [`NODE_EXTRA_CA_CERTS`](https://code.claude.com/docs/pt/network-config#custom-ca-certificates) com o caminho completo do arquivo, sem `~`. No Windows, duplique cada barra invertida, como em `C:\\certs\\example-ca.pem`.

Se sua janela estiver conectada ao WSL, a um host SSH ou a um dev container, coloque o arquivo de certificado e a configuração nesse sistema.

```json ~/.claude/settings.json theme={null}
{
  "env": {
    "NODE_EXTRA_CA_CERTS": "/etc/ssl/certs/example-ca.pem"
  }
}
```

**3. Tente novamente**

Execute **Developer: Reload Window** e, em seguida, inicie uma gravação ou abra a [aba **Cloud**](https://code.claude.com/docs/pt/vs-code-guide.md#resume-cloud-sessions-from-claude-ai). Clique em **Reconnect** se aparecer.

Se o erro voltar, execute **Claude Code: Show Logs** e pesquise por `NODE_EXTRA_CA_CERTS`. Se o Claude Code não puder usar o arquivo de certificado, a linha correspondente informa o motivo.

## Matemática em uma resposta aparece como código em vez de uma equação

Se uma resposta mostrar código LaTeX como `\frac{a}{b}` em vez de uma equação, verifique se a extensão do VS Code está na versão 2.1.301 ou posterior. Em seguida, peça ao Claude para enviar a fórmula novamente, sozinha, como um bloco `$$`.

## A extensão do VS Code volta após uma desinstalação

A [CLI do Claude Code](https://code.claude.com/docs/pt/vs-code-settings.md#run-cli-in-vs-code) reinstala a extensão do VS Code quando você executa `/ide` em um terminal externo enquanto o VS Code está em execução. Antes da v2.1.318, iniciar `claude` no terminal integrado também a reinstalava.

Para impedir que a CLI reinstale a extensão, defina a chave [`autoInstallIdeExtension`](https://code.claude.com/docs/pt/settings-reference#autoinstallideextension) como `false` em `~/.claude.json` e, em seguida, [desinstale a extensão](https://code.claude.com/docs/pt/vs-code-settings.md#uninstall-the-extension) novamente.

## Remover dados depois de desinstalar a extensão do VS Code

Desinstalar a extensão deixa os dados do Claude Code no seu computador, incluindo:

* Sessões em `~/.claude/projects`, que a CLI também lê. Para excluir as sessões de um projeto e os dados locais relacionados, execute [`claude purge`](https://code.claude.com/docs/pt/claude-directory#clear-local-data), que requer a [CLI independente](https://code.claude.com/docs/pt/setup.md).
* Configurações em `~/.claude/settings.json`, que a CLI também lê. Para remover uma configuração, exclua a chave dela desse arquivo.
* Configurações `claudeCode.*` nas configurações de usuário do VS Code. Para removê-las, execute **Preferences: Open User Settings (JSON)** na Command Palette e exclua as linhas `claudeCode.*`.
* Seu [login](https://code.claude.com/docs/pt/authentication.md#credential-management) salvo, que a CLI também usa. Para removê-lo, digite `/logout` na caixa de prompt antes de desinstalar, ou execute `claude auth logout` na CLI independente a qualquer momento. Ao fazer logout, você também perde os logins salvos de servidores MCP e os segredos de plugins.

Para remover seus [favoritos](https://code.claude.com/docs/pt/vs-code-guide.md#work-with-responses) e o modo de permissão salvo de cada sessão, exclua o diretório de armazenamento da extensão para sua plataforma.

Estes comandos excluem o diretório para uma janela local do VS Code:

> [tab] macOS
>
> ```bash theme={null}
> rm -rf ~/Library/"Application Support"/Code/User/globalStorage/anthropic.claude-code
> ```

> [tab] Linux
>
> ```bash theme={null}
> rm -rf ~/.config/Code/User/globalStorage/anthropic.claude-code
> ```

> [tab] Windows PowerShell
>
> ```powershell theme={null}
> Remove-Item -Recurse -Force "$env:APPDATA\Code\User\globalStorage\anthropic.claude-code"
> ```

## Relatar um problema

Para relatar um bug, clique em `/` na caixa de prompt e clique em **Report a problem** no [menu de comandos](https://code.claude.com/docs/pt/vs-code-settings.md#command-menu). Você também pode digitar `/bug` ou `/feedback` com uma descrição opcional que preenche previamente o relatório. Quando você envia o relatório e está conectado à Anthropic em uma conexão primária, o Claude Code o envia à Anthropic. Requer o Claude Code v2.1.229 ou posterior.

Em um provedor de terceiros, ou sem credenciais da Anthropic, nada é enviado. A caixa de diálogo do relatório informa isso antes que você escreva. O envio salva o relatório como um [arquivo compactado local em `~/.claude/feedback-bundles/`](https://code.claude.com/docs/pt/data-usage#telemetry-services), com padrões conhecidos de chaves de API e tokens ocultados. Salvar o relatório no seu computador requer o Claude Code v2.1.284 ou posterior. Envie o arquivo compactado ao representante da sua conta Anthropic ou anexe-o a uma solicitação de suporte.

### O feedback está desativado

Se a política da sua organização desativa o feedback sobre o produto, **Report a problem** não aparece no [menu de comandos](https://code.claude.com/docs/pt/vs-code-settings.md#command-menu). Os comandos `/bug` e `/feedback` mostram um aviso `Feedback is turned off by your organization's policy or this environment's settings.` em vez de abrir o relatório. Com o Claude Code v2.1.284 ou posterior, se você definir a variável de ambiente `DISABLE_FEEDBACK_COMMAND` ou `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`, o feedback também é desativado e abrir o relatório mostra esse aviso.

## Recursos relacionados

* [Solucionar problemas de instalação e login](https://code.claude.com/docs/pt/troubleshoot-install.md): erros de instalação e login
* [Referência de erros](https://code.claude.com/docs/pt/errors.md): outras mensagens de erro
* [Issues do GitHub](https://github.com/anthropics/claude-code/issues): pesquise ou registre um bug
