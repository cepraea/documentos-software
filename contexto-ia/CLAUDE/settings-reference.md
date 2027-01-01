---
agent:
  instructions: Use this search API to find relevant content across this site with keywords or natural-language queries, instead of crawling individual pages. Results are returned in Markdown.
  endpoint: https://code.claude.com/docs/.well-known/search?q={query}
  method: GET
  documentation: https://developers.cloudflare.com/ai-search/how-to/search-for-agents/
---

> ## Documentation Index
> Fetch the complete documentation index at: https://code.claude.com/docs/llms.txt
> Use this file to discover all available pages before exploring further.

# Todas as configurações

> Referência para as chaves settings.json do Claude Code: onde cada uma vai, seu tipo e padrão, e um exemplo pronto para colar, com um índice de chaves.

[Voltar ao índice](#all-settings)

Esta página de referência lista cada chave que Claude Code lê de um arquivo de configurações, além do [pequeno grupo de chaves](#global-config-settings) que mantém em `~/.claude.json`. Para escolher um arquivo ou verificar a precedência, comece com [Arquivos de configurações e precedência](https://code.claude.com/docs/pt/settings.md).

## Índice de configurações

Cada chave abaixo leva à sua entrada. Scope lista os [arquivos](https://code.claude.com/docs/pt/settings.md#settings-files-and-who-they-affect) em que ela pode ficar: `User` é `~/.claude/settings.json`, `Project` é `.claude/settings.json`, `Local` é `.claude/settings.local.json` e `Managed` é [o que sua organização implanta](https://code.claude.com/docs/pt/managed-settings.md). `Any file` significa todos os quatro, e `Global config` significa [`~/.claude.json`](#global-config-settings).

| Key | Description | Topic | Scope |
| :- | :- | :- | :- |
| [`advisorModel`](#advisormodel) | O advisor está descontinuado e será desativado a partir de janeiro de 2027. Escolha qual modelo responde quando Claude consulta a [ferramenta advisor](https://code.claude.com/docs/pt/advisor.md) | Modelo e respostas | Any file |
| [`agent`](#agent) | Inicie sessões como um [subagente](https://code.claude.com/docs/pt/sub-agents.md) nomeado, com seu prompt, ferramentas e modelo | Agentes, sessões e worktrees | Any file |
| [`agentPushNotifEnabled`](#agentpushnotifenabled) | Permita que Claude envie uma [notificação push para o seu celular](https://code.claude.com/docs/pt/remote-control.md#mobile-push-notifications) quando decidir fazê-lo | Remoto, desktop e notificações | Any file |
| [`allowAllClaudeAiMcps`](#allowallclaudeaimcps) | Carregue os [conectores do claude.ai](https://code.claude.com/docs/pt/mcp.md#use-mcp-servers-from-claude-ai) que o próprio Claude Code busca junto com um [`managed-mcp.json`](https://code.claude.com/docs/pt/managed-mcp#exclusive-control-with-managed-mcp-json) implantado | MCP | Managed |
| [`allowClaudeInChromeWithManagedMcp`](#allowclaudeinchromewithmanagedmcp) | Permita que o servidor integrado do [Claude in Chrome](https://code.claude.com/docs/pt/chrome.md) seja executado junto com um [`managed-mcp.json`](https://code.claude.com/docs/pt/managed-mcp#exclusive-control-with-managed-mcp-json) implantado | MCP | Managed |
| [`allowedAdminConsoleOrgUUIDs`](#allowedadminconsoleorguuids) | Liste as organizações do Enterprise Admin Console cujas configurações uma máquina aceita | Autenticação e provedores | Managed |
| [`allowedChannelPlugins`](#allowedchannelplugins) | Substitua a allowlist padrão de [plugins de canal](https://code.claude.com/docs/pt/channels.md#restrict-which-channel-plugins-can-run) que podem enviar mensagens | Plugins e skills | Managed |
| [`allowedHttpHookUrls`](#allowedhttphookurls) | Limite quais URLs os [hooks HTTP](https://code.claude.com/docs/pt/hooks.md) podem ter como destino | Hooks e automação | Any file |
| [`allowedMcpServers`](#allowedmcpservers) | Defina a allowlist de [servidores MCP](https://code.claude.com/docs/pt/mcp.md) que os usuários podem adicionar | MCP | Any file |
| [`allowedProviders`](#allowedproviders) | Limite quais [provedores de API](https://code.claude.com/docs/pt/third-party-integrations.md) uma máquina pode usar | Autenticação e provedores | Managed |
| [`allowManagedHooksOnly`](#allowmanagedhooksonly) | Execute apenas os [hooks](https://code.claude.com/docs/pt/hooks.md) que sua organização implanta | Hooks e automação | Managed |
| [`allowManagedMcpServersOnly`](#allowmanagedmcpserversonly) | Faça da allowlist gerenciada de [MCP](https://code.claude.com/docs/pt/mcp.md) a única que se aplica | MCP | Managed |
| [`allowManagedPermissionRulesOnly`](#allowmanagedpermissionrulesonly) | Limite quais [regras de permissão](https://code.claude.com/docs/pt/permissions.md#managed-settings) das configurações dos desenvolvedores se aplicam | Configurações de permissão | Managed |
| [`allowMobileSimulatorToolsOutsideSandbox`](#allowmobilesimulatortoolsoutsidesandbox) | Permita que Claude use o painel iOS Simulator do [desktop](https://code.claude.com/docs/pt/desktop.md) onde as configurações gerenciadas exigem o sandbox | Ferramentas | Managed |
| [`allowNestedModelAccessUnderForceLogin`](#allownestedmodelaccessunderforcelogin) | Permita [`--nested-model-access`](https://code.claude.com/docs/pt/self-hosted-environments-reference#runner-cli-flags) em um host de runner auto-hospedado que restringe o login | Autenticação e provedores | Managed |
| [`alwaysThinkingEnabled`](#alwaysthinkingenabled) | Desative o [pensamento estendido](https://code.claude.com/docs/pt/model-config.md#extended-thinking) em todas as sessões | Modelo e respostas | Any file |
| [`apiKeyHelper`](#apikeyhelper) | Gere a [credencial de API](https://code.claude.com/docs/pt/authentication.md#credential-management) com seu próprio comando | Autenticação e provedores | Any file |
| [`askUserQuestionTimeout`](#askuserquestiontimeout) | Permita que uma pergunta sem resposta [continue automaticamente](https://code.claude.com/docs/pt/tools-reference.md#question-auto-continue-timeout) após um tempo ocioso | Interface e terminal | User or managed |
| [`appendPlugins`](#appendplugins) | Execute os [mods](https://code.claude.com/docs/pt/plugins/mods/admin.md) da sua organização depois de cada mod que um usuário instala | Plugins e skills | User or managed |
| [`attribution`](#attribution) | Personalize a atribuição que o Claude Code adiciona a commits e pull requests | Git e atribuição | Any file |
| [`attribution.commit`](#attribution-commit) | Altere ou oculte o trailer que o Claude Code adiciona aos commits | Git e atribuição | Any file |
| [`attribution.pr`](#attribution-pr) | Altere ou oculte a linha de atribuição nas descrições de pull requests | Git e atribuição | Any file |
| [`attribution.sessionUrl`](#attribution-sessionurl) | Omita o link da sessão do claude.ai dos commits feitos na [nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md) e via [Remote Control](https://code.claude.com/docs/pt/remote-control.md) | Git e atribuição | Any file |
| [`attributionProject`](#attributionproject) | Indique o Project do claude.ai sob o qual seu uso é informado | Privacidade e telemetria | Any file |
| [`attributionProjectPolicy`](#attributionprojectpolicy) | Defina o Project padrão da sua organização para os relatórios de uso | Privacidade e telemetria | Managed |
| [`autoCompactEnabled`](#autocompactenabled) | Desative ou ative a [compactação automática](https://code.claude.com/docs/pt/context-window.md) | Memória e contexto | Any file |
| [`autoCompactWindow`](#autocompactwindow) | Defina o quanto o contexto fica cheio antes que o Claude Code o [compacte](https://code.claude.com/docs/pt/context-window.md) | Memória e contexto | Any file |
| [`autoConnectIde`](#autoconnectide) | Conecte-se automaticamente a um IDE [VS Code](https://code.claude.com/docs/pt/vs-code.md) ou [JetBrains](https://code.claude.com/docs/pt/jetbrains.md#from-external-terminals) em execução a partir de um terminal externo | Configurações da configuração global | Global config |
| [`autoContinueAtUsageLimit`](#autocontinueatusagelimit) | Aguarde na sessão aberta e [continue a tarefa automaticamente](https://code.claude.com/docs/pt/interactive-mode.md#wait-for-a-usage-limit-to-reset) depois que um limite de uso do claude.ai for redefinido | Interface e terminal | User or managed |
| [`autoInstallIdeExtension`](#autoinstallideextension) | Permita que `/ide` instale a [extensão do IDE](https://code.claude.com/docs/pt/vs-code.md#install-the-extension) a partir de um terminal externo | Configurações da configuração global | Global config |
| [`autoMemoryDirectory`](#automemorydirectory) | Armazene a [memória automática](https://code.claude.com/docs/pt/memory.md#auto-memory) em um diretório que você escolher | Memória e contexto | Any file |
| [`autoMemoryEnabled`](#automemoryenabled) | Desative ou ative a [memória automática](https://code.claude.com/docs/pt/memory.md#auto-memory) | Memória e contexto | Any file |
| [`autoMode`](#automode) | Adicione suas próprias regras de allow e deny ao classificador do [modo auto](https://code.claude.com/docs/pt/permission-modes.md#eliminate-prompts-with-auto-mode) | Configurações de permissão | User or managed |
| [`autoMode.classifyAllShell`](#automode-classifyallshell) | Envie todos os comandos de shell pelo [classificador do modo auto](https://code.claude.com/docs/pt/permission-modes.md#what-the-classifier-blocks-by-default), mesmo aqueles que correspondem a uma regra de allow restrita | Configurações de permissão | User or managed |
| [`autoScrollEnabled`](#autoscrollenabled) | [Acompanhe a nova saída](https://code.claude.com/docs/pt/fullscreen.md#auto-follow) até o final na renderização em tela cheia | Interface e terminal | Any file |
| [`autoUpdatesChannel`](#autoupdateschannel) | Siga o [canal de lançamento](https://code.claude.com/docs/pt/setup.md#configure-release-channel) stable em vez do latest | Atualizações e versionamento | Any file |
| [`availableModels`](#availablemodels) | [Restrinja quais modelos](https://code.claude.com/docs/pt/model-config.md#restrict-model-selection) os usuários podem escolher | Modelo e respostas | Any file |
| [`availableModelsMatch`](#availablemodelsmatch) | Faça com que cada entrada de ID de modelo em `availableModels` [permita apenas a versão que ela nomeia](https://code.claude.com/docs/pt/model-config.md#block-specific-models-or-versions) | Modelo e respostas | Managed |
| [`awaySummaryEnabled`](#awaysummaryenabled) | Desative o [resumo da sessão](https://code.claude.com/docs/pt/interactive-mode.md#session-recap) exibido quando você volta ao terminal | Remoto, desktop e notificações | Any file |
| [`awsAuthRefresh`](#awsauthrefresh) | Atualize [credenciais do Bedrock](https://code.claude.com/docs/pt/amazon-bedrock.md#advanced-credential-configuration) expiradas em `.aws` com seu próprio comando | Autenticação e provedores | Any file |
| [`awsCredentialExport`](#awscredentialexport) | Forneça [credenciais do Bedrock](https://code.claude.com/docs/pt/amazon-bedrock.md#advanced-credential-configuration) como JSON a partir do seu próprio comando | Autenticação e provedores | Any file |
| [`axScreenReader`](#axscreenreader) | Renderize [saída compatível com leitores de tela](https://code.claude.com/docs/pt/accessibility.md) | Interface e terminal | User or managed |
| [`bashEditDiffEnabled`](#basheditdiffenabled) | Registre os [arquivos que mudaram enquanto um comando Bash era executado](https://code.claude.com/docs/pt/hooks.md#bash) em todos os modos de permissão | Interface e terminal | User or managed |
| [`bashOutputMaxChars`](#bashoutputmaxchars) | Defina quanto da [saída](https://code.claude.com/docs/pt/tools-reference.md#output-limits) de um comando bem-sucedido Claude recebe inline | Memória e contexto | Any file |
| [`blockedMarketplaces`](#blockedmarketplaces) | Bloqueie fontes de [marketplace de plugins](https://code.claude.com/docs/pt/plugins/overview.md) para sua organização | Plugins e skills | Managed |
| [`browserExternalPageTools`](#browserexternalpagetools) | Mantenha as ferramentas de Claude fora de páginas externas no painel Browser do [desktop](https://code.claude.com/docs/pt/desktop.md) | Ferramentas | Managed |
| [`channelsEnabled`](#channelsenabled) | Permita [canais](https://code.claude.com/docs/pt/channels.md#enable-channels-for-your-organization) para sua organização | Plugins e skills | Managed |
| [`claudeInChromeDefaultEnabled`](#claudeinchromedefaultenabled) | Ative a [integração com o Chrome](https://code.claude.com/docs/pt/chrome.md) quando uma sessão começa, na CLI interativa e na extensão do VS Code | Configurações da configuração global | Global config |
| [`claudeMd`](#claudemd) | Injete instruções de [CLAUDE.md](https://code.claude.com/docs/pt/memory.md#deploy-organization-wide-claude-md) para toda a organização a partir das configurações gerenciadas | Memória e contexto | Managed |
| [`claudeMdExcludes`](#claudemdexcludes) | Ignore arquivos [CLAUDE.md](https://code.claude.com/docs/pt/memory.md#exclude-specific-claude-md-files) específicos quando a memória é carregada | Memória e contexto | Any file |
| [`cleanupPeriodDays`](#cleanupperioddays) | Escolha por quantos dias o Claude Code mantém as [transcrições](https://code.claude.com/docs/pt/data-usage.md#data-retention) antes de excluí-las | Privacidade e telemetria | Any file |
| [`companyAnnouncements`](#companyannouncements) | Exiba os comunicados da sua organização na inicialização | Interface e terminal | Any file |
| [`copyFullResponse`](#copyfullresponse) | Faça com que [`/copy`](https://code.claude.com/docs/pt/commands) copie a resposta completa sem exibir o seletor | Configurações da configuração global | Global config |
| [`copyOnSelect`](#copyonselect) | Desative a cópia automática do texto que você seleciona com o mouse na [renderização em tela cheia](https://code.claude.com/docs/pt/fullscreen.md#use-the-mouse) e na visualização de agentes | Configurações da configuração global | Global config |
| [`crossSessionInbound`](#crosssessioninbound) | Escolha se o Claude Code entrega [mensagens das suas outras sessões](https://code.claude.com/docs/pt/cross-session-messaging.md#control-inbound-messages), exibe um aviso sem entregá-las ou as recusa | Agentes, sessões e worktrees | Any file |
| [`customHeadersHelper`](#customheadershelper) | Gere cabeçalhos HTTP rotativos para um [gateway](https://code.claude.com/docs/pt/llm-gateway) com seu próprio comando | Autenticação e provedores | User or managed |
| [`defaultShell`](#defaultshell) | Escolha se o Bash ou o PowerShell executa os comandos de shell que você digita com o [prefixo `!`](https://code.claude.com/docs/pt/interactive-mode#shell-mode-with-prefix) | Interface e terminal | Any file |
| [`defaultToAgentsView`](#defaulttoagentsview) | Abra a [visualização de agentes](https://code.claude.com/docs/pt/agent-view.md) em vez de uma nova conversa quando você executa `claude` sem argumentos | Configurações da configuração global | Global config |
| [`deniedMcpServers`](#deniedmcpservers) | Bloqueie [servidores MCP](https://code.claude.com/docs/pt/mcp.md) específicos por URL, comando ou nome | MCP | Any file |
| [`deniedModels`](#deniedmodels) | [Bloqueie modelos específicos](https://code.claude.com/docs/pt/model-config.md#block-specific-models-or-versions), mesmo aqueles que `availableModels` permite | Modelo e respostas | Managed |
| [`desktopMcpServersListScope`](#desktopmcpserverslistscope) | Escolha onde as listas gerenciadas de [MCP](https://code.claude.com/docs/pt/mcp.md) se aplicam aos servidores adicionados no [aplicativo desktop](https://code.claude.com/docs/pt/desktop.md) | MCP | Managed |
| [`desktopSessionCleanupPeriodDays`](#desktopsessioncleanupperioddays) | Defina um limite de idade em dias para as transcrições da aba Code do Claude Desktop | Privacidade e telemetria | User or managed |
| [`dialogExpiry`](#dialogexpiry) | Defina quanto tempo o Claude Code aguarda que o [Remote Control](https://code.claude.com/docs/pt/remote-control.md) ou um host do SDK responda a um diálogo encaminhado antes de cancelá-lo | Interface e terminal | User or managed |
| [`diffTool`](#difftool) | Escolha se as alterações de arquivo propostas por Claude abrem no visualizador de diff do [VS Code](https://code.claude.com/docs/pt/vs-code.md) ou do [JetBrains](https://code.claude.com/docs/pt/jetbrains.md#features) ou permanecem no terminal | Configurações da configuração global | Global config |
| [`disableAgentView`](#disableagentview) | Desative os agentes em segundo plano e a [visualização de agentes](https://code.claude.com/docs/pt/agent-view.md) | Agentes, sessões e worktrees | Any file |
| [`disableAllHooks`](#disableallhooks) | Desative de uma só vez os [hooks](https://code.claude.com/docs/pt/hooks.md), uma [linha de status](https://code.claude.com/docs/pt/statusline.md) personalizada e um comando personalizado de [sugestão de arquivos com `@`](https://code.claude.com/docs/pt/interactive-mode#quick-commands) | Hooks e automação | Any file |
| [`disableArtifact`](#disableartifact) | Descontinuado; use `enableArtifact` para desativar a [ferramenta Artifact](https://code.claude.com/docs/pt/artifacts.md) | Remoto, desktop e notificações | Any file |
| [`disableAutoMode`](#disableautomode) | Remova o [modo auto](https://code.claude.com/docs/pt/permission-modes.md#eliminate-prompts-with-auto-mode) do ciclo de modos de permissão | Configurações de permissão | Any file |
| [`disableBrowserExternalNavigation`](#disablebrowserexternalnavigation) | Limite o painel Browser do [desktop](https://code.claude.com/docs/pt/desktop.md) ao localhost para pessoas e para Claude | Ferramentas | Managed |
| [`disableBundledSkills`](#disablebundledskills) | Desative as [skills](https://code.claude.com/docs/pt/skills.md#bundled-skills) e os [fluxos de trabalho](https://code.claude.com/docs/pt/workflows.md) incluídos no Claude Code | Plugins e skills | Any file |
| [`disableClaudeAiConnectors`](#disableclaudeaiconnectors) | Desative os [conectores do claude.ai](https://code.claude.com/docs/pt/mcp.md#disable-claude-ai-connectors) para que o Claude Code não os busque | MCP | Any file |
| [`disableCommandPluginSources`](#disablecommandpluginsources) | Bloqueie [plugins](https://code.claude.com/docs/pt/plugins/overview.md) que são instalados executando um comando declarado pelo marketplace | Plugins e skills | Managed |
| [`disableDeepLinkRegistration`](#disabledeeplinkregistration) | Impeça o Claude Code de registrar o [handler `claude-cli://`](https://code.claude.com/docs/pt/deep-links) | Remoto, desktop e notificações | Any file |
| [`disableDesktopLocalSessions`](#disabledesktoplocalsessions) | Desative as [sessões de Code do Desktop](https://code.claude.com/docs/pt/desktop.md#local-sessions-on-managed-devices) executadas no dispositivo, mantendo o SSH para outros hosts e a nuvem | Remoto, desktop e notificações | Managed |
| [`disableDirectMcpSkills`](#disabledirectmcpskills) | Ative ou desative para sua organização as [skills de servidores MCP](https://code.claude.com/docs/pt/mcp.md#turn-on-skills-for-an-organization) que não sejam conectores | MCP | Managed |
| [`disabledMcpjsonServers`](#disabledmcpjsonservers) | Rejeite servidores específicos do [`.mcp.json`](https://code.claude.com/docs/pt/mcp#project-scope) de um projeto | MCP | Any file |
| [`disableMobileSimulatorTools`](#disablemobilesimulatortools) | Bloqueie as ferramentas de Claude no painel iOS Simulator do [desktop](https://code.claude.com/docs/pt/desktop.md) | Ferramentas | Managed |
| [`disableRemoteControl`](#disableremotecontrol) | Desative o [Remote Control](https://code.claude.com/docs/pt/remote-control.md) | Remoto, desktop e notificações | Any file |
| [`disableRemotePreviewScripts`](#disableremotepreviewscripts) | Desative scripts em arquivos HTML que os desenvolvedores abrem nas sessões SSH e WSL do aplicativo [desktop](https://code.claude.com/docs/pt/desktop.md#preview-html-files-in-ssh-and-wsl-sessions) | Remoto, desktop e notificações | Managed |
| [`disableSideloadFlags`](#disablesideloadflags) | Rejeite as flags da CLI que carregam lateralmente [plugins](https://code.claude.com/docs/pt/plugins/overview.md), [subagentes](https://code.claude.com/docs/pt/sub-agents.md) e [servidores MCP](https://code.claude.com/docs/pt/mcp.md) | Empresa e configurações gerenciadas | Managed |
| [`disableSkillShellExecution`](#disableskillshellexecution) | Impeça que [skills](https://code.claude.com/docs/pt/skills.md) e comandos personalizados executem shell inline | Plugins e skills | Any file |
| [`disableWindowsBashCommandSplit`](#disablewindowsbashcommandsplit) | No Windows, impeça o Claude Code de dividir um [comando Bash](https://code.claude.com/docs/pt/tools-reference.md#bash-tool-behavior) longo em vários argumentos | Empresa e configurações gerenciadas | Managed |
| [`disableWorkflows`](#disableworkflows) | Desative os [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md) para todos; use `enableWorkflows` para você mesmo | Hooks e automação | Any file |
| [`editorMode`](#editormode) | Use [atalhos de teclado do vim](https://code.claude.com/docs/pt/interactive-mode.md#vim-editor-mode) no prompt de entrada | Interface e terminal | Any file |
| [`effortLevel`](#effortlevel) | Defina um [nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) padrão para modelos sem um nível salvo próprio | Modelo e respostas | Any file |
| [`emojiCompletionEnabled`](#emojicompletionenabled) | Desative as [sugestões e substituições de emoji `:shortcode:`](https://code.claude.com/docs/pt/interactive-mode#emoji-shortcodes) na entrada do prompt | Interface e terminal | Any file |
| [`enableAllProjectMcpServers`](#enableallprojectmcpservers) | Aprove todos os servidores nos arquivos [`.mcp.json`](https://code.claude.com/docs/pt/mcp#project-server-approvals-and-workspace-trust) do projeto sem um prompt | MCP | Any file |
| [`enableArtifact`](#enableartifact) | Desative a [ferramenta Artifact](https://code.claude.com/docs/pt/artifacts.md) com um `false` em qualquer arquivo; nenhum arquivo pode reativá-la | Remoto, desktop e notificações | Any file |
| [`enabledMcpjsonServers`](#enabledmcpjsonservers) | Aprove servidores específicos do [`.mcp.json`](https://code.claude.com/docs/pt/mcp#project-server-approvals-and-workspace-trust) de um projeto | MCP | Any file |
| [`enabledPlugins`](#enabledplugins) | Ative ou desative [plugins](https://code.claude.com/docs/pt/plugins/overview.md) individuais por escopo | Plugins e skills | Any file |
| [`enableWorkflows`](#enableworkflows) | Ative ou desative os [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md) em relação ao padrão do seu plano | Hooks e automação | Any file |
| [`enforceAnthropicSignIn`](#enforceanthropicsignin) | Exija um login no claude.ai na API da Anthropic ou um login no Enterprise Admin Console | Autenticação e provedores | Managed |
| [`enforceAvailableModels`](#enforceavailablemodels) | Mantenha a [opção Default do `/model`](https://code.claude.com/docs/pt/model-config#enforce-the-allowlist-for-the-default-model) dentro da sua allowlist `availableModels` | Modelo e respostas | Any file |
| [`env`](#env) | Defina [variáveis de ambiente](https://code.claude.com/docs/pt/env-vars.md#in-settings-files) para todas as sessões e seus subprocessos | Memória e contexto | Any file |
| [`externalEditorContext`](#externaleditorcontext) | Exiba a última resposta de Claude como comentários quando você pressiona [Ctrl+G](https://code.claude.com/docs/pt/interactive-mode.md#general-controls) para editar | Configurações da configuração global | Global config |
| [`extraKnownMarketplaces`](#extraknownmarketplaces) | Registre [marketplaces](https://code.claude.com/docs/pt/plugins/overview.md#get-plugins-from-a-marketplace) para um repositório ou uma organização | Plugins e skills | Any file |
| [`fallbackModel`](#fallbackmodel) | Nomeie [modelos de reserva](https://code.claude.com/docs/pt/model-config.md#fallback-model-chains) para quando o principal estiver sobrecarregado | Modelo e respostas | Any file |
| [`fastMode`](#fastmode) | Ative o [modo rápido](https://code.claude.com/docs/pt/fast-mode.md) nas sessões em que ele estiver disponível | Modelo e respostas | Any file |
| [`fastModePerSessionOptIn`](#fastmodepersessionoptin) | Exija que os desenvolvedores ativem o [modo rápido](https://code.claude.com/docs/pt/fast-mode.md) a cada sessão | Modelo e respostas | Any file |
| [`feedbackDrafts`](#feedbackdrafts) | Removido em 7 de dezembro de 2026, junto com o [feedback rascunhado por Claude](https://code.claude.com/docs/pt/tools-reference.md#sendfeedback-tool-behavior) | Privacidade e telemetria | User or managed |
| [`feedbackSurveyRate`](#feedbacksurveyrate) | Altere a frequência com que a [pesquisa de qualidade da sessão](https://code.claude.com/docs/pt/data-usage.md#session-quality-surveys) aparece | Privacidade e telemetria | Any file |
| [`fileCheckpointingEnabled`](#filecheckpointingenabled) | Desative ou ative os snapshots de arquivos que o [`/rewind`](https://code.claude.com/docs/pt/checkpointing) restaura | Memória e contexto | Any file |
| [`fileSuggestion`](#filesuggestion) | Forneça o [preenchimento automático de arquivos com `@`](https://code.claude.com/docs/pt/interactive-mode#quick-commands) a partir do seu próprio comando | Interface e terminal | Any file |
| [`footerLinksRegexes`](#footerlinksregexes) | Transforme IDs de issues ou de revisões na saída em links clicáveis abaixo da caixa de entrada | Interface e terminal | User or managed |
| [`forceLoginGatewayUrl`](#forcelogingatewayurl) | Defina a [URL do gateway](https://code.claude.com/docs/pt/claude-apps-gateway#set-the-gateway-url) à qual a tela de login se conecta | Autenticação e provedores | User or managed |
| [`forceLoginMethod`](#forceloginmethod) | [Restrinja o login](https://code.claude.com/docs/pt/authentication.md#restrict-login-to-your-organization) ao claude.ai, ao Claude Console ou a um [gateway na nuvem](https://code.claude.com/docs/pt/claude-apps-gateway) | Autenticação e provedores | Any file |
| [`forceLoginOrgUUID`](#forceloginorguuid) | [Fixe os logins do claude.ai na sua organização](https://code.claude.com/docs/pt/authentication.md#restrict-login-to-your-organization); somente as configurações gerenciadas o impõem | Autenticação e provedores | Any file |
| [`forceRemoteSettingsRefresh`](#forceremotesettingsrefresh) | Bloqueie a inicialização até que as [configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md) sejam buscadas novamente | Empresa e configurações gerenciadas | Managed |
| [`gatewayInternalNetworks`](#gatewayinternalnetworks) | Permita que `/login` alcance um [gateway na nuvem](https://code.claude.com/docs/pt/claude-apps-gateway#allow-a-gateway-on-public-address-space-you-own) em um espaço IPv4 público que sua organização usa internamente | Autenticação e provedores | Managed |
| [`gcpAuthRefresh`](#gcpauthrefresh) | Atualize [credenciais do Google Cloud](https://code.claude.com/docs/pt/google-vertex-ai.md#advanced-credential-configuration) com seu próprio comando | Autenticação e provedores | Any file |
| [`hooks`](#hooks) | Execute seus próprios comandos como [hooks](https://code.claude.com/docs/pt/hooks.md) em pontos do ciclo de vida do Claude Code | Hooks e automação | Any file |
| [`httpHookAllowedEnvVars`](#httphookallowedenvvars) | Limite quais variáveis de ambiente os [hooks HTTP](https://code.claude.com/docs/pt/hooks.md#http-hook-fields) podem colocar nos cabeçalhos | Hooks e automação | Any file |
| [`idleCompaction`](#idlecompaction) | Impeça o Claude Code de compactar uma conversa longa da qual você se afastou | Memória e contexto | Any file |
| [`includeCoAuthoredBy`](#includecoauthoredby) | Descontinuado; use `attribution` para ocultar ou alterar a atribuição em commits e PRs | Git e atribuição | Any file |
| [`includeGitInstructions`](#includegitinstructions) | Remova do contexto de Claude as instruções integradas de commit e PR | Git e atribuição | Any file |
| [`inferenceIdpOidc`](#inferenceidpoidc) | Faça com que os desenvolvedores entrem no seu [gateway de LLM](https://code.claude.com/docs/pt/llm-gateway) com as contas da empresa | Autenticação e provedores | Managed |
| [`inputNeededNotifEnabled`](#inputneedednotifenabled) | Receba uma [notificação push](https://code.claude.com/docs/pt/remote-control.md#mobile-push-notifications) quando Claude estiver esperando por você | Remoto, desktop e notificações | Any file |
| [`isolatePeerMachines`](#isolatepeermachines) | Peça sua confirmação antes que Claude [envie mensagens a uma das suas sessões em outra máquina](https://code.claude.com/docs/pt/cross-session-messaging.md#require-approval-for-cross-machine-messages) | Agentes, sessões e worktrees | Any file |
| [`keybindingFlavor`](#keybindingflavor) | Descontinuado e sem efeito; os atalhos de edição de palavras sempre [seguem as convenções do readline](https://code.claude.com/docs/pt/interactive-mode.md#make-ctrl-w-delete-back-to-whitespace) | Interface e terminal | Any file |
| [`language`](#language) | Faça Claude responder em um idioma diferente do inglês | Modelo e respostas | Any file |
| [`leftArrowOpensAgents`](#leftarrowopensagents) | Desative o atalho `←` que [envia a sessão para segundo plano e abre a visualização de agentes](https://code.claude.com/docs/pt/agent-view.md#switch-sessions-without-leaving-the-terminal) | Configurações da configuração global | Global config |
| [`managedMcpServers`](#managedmcpservers) | Forneça [servidores MCP](https://code.claude.com/docs/pt/managed-mcp.md#provide-servers-through-managed-settings) remotos a todos os usuários, junto com os que eles adicionam | MCP | Managed |
| [`managedSourcesBehavior`](#managedsourcesbehavior) | Combine todas as [fontes gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) que você implanta em vez de usar apenas a de maior prioridade | Empresa e configurações gerenciadas | Managed |
| [`maxEffortLevel`](#maxeffortlevel) | Limite o [nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) para todos os modelos ou por modelo, em todos os provedores | Modelo e respostas | Any file |
| [`maxProseWidth`](#maxprosewidth) | Limite a largura do texto nas respostas de Claude em um terminal largo | Interface e terminal | Any file |
| [`minimumVersion`](#minimumversion) | Impeça que as [atualizações automáticas](https://code.claude.com/docs/pt/setup.md#pin-a-minimum-version) instalem qualquer coisa abaixo de uma versão | Atualizações e versionamento | Any file |
| [`model`](#model) | Altere o [modelo](https://code.claude.com/docs/pt/model-config.md#setting-your-model) com que o Claude Code inicia | Modelo e respostas | Any file |
| [`modelOverrides`](#modeloverrides) | [Mapeie IDs de modelo](https://code.claude.com/docs/pt/model-config.md#override-model-ids-per-version) para os IDs do seu provedor, como ARNs do Bedrock | Modelo e respostas | Any file |
| [`modelPicker`](#modelpicker) | Escolha quais modelos o [seletor do `/model`](https://code.claude.com/docs/pt/model-config#setting-your-model) lista, na sua própria ordem e com seus próprios rótulos | Modelo e respostas | User or managed |
| [`modelPricing`](#modelpricing) | Informe os gastos com as tarifas contratadas pela sua organização em vez do preço de tabela | Modelo e respostas | Managed |
| [`modelSettings`](#modelsettings) | Mantenha um [nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) ou uma [janela de compactação automática](https://code.claude.com/docs/pt/model-config.md#set-the-auto-compact-window) salvos por modelo, ou limite o esforço de um modelo | Modelo e respostas | Any file |
| [`otelHeadersHelper`](#otelheadershelper) | Gere cabeçalhos rotativos do [OpenTelemetry](https://code.claude.com/docs/pt/monitoring-usage.md#dynamic-headers) com seu próprio comando | Autenticação e provedores | Any file |
| [`outputStyle`](#outputstyle) | Altere o papel, o tom e o formato de saída de Claude com um [estilo de saída](https://code.claude.com/docs/pt/output-styles.md) | Modelo e respostas | Any file |
| [`parentSettingsBehavior`](#parentsettingsbehavior) | Aplique ou descarte as restrições que um [host de SDK ou IDE](https://code.claude.com/docs/pt/managed-settings.md#let-an-embedding-host-add-policy) repassa quando você implanta [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md) | Empresa e configurações gerenciadas | Managed |
| [`permissionExplainerEnabled`](#permissionexplainerenabled) | Removido na v2.1.257, junto com a explicação de comandos via `Ctrl+E` nos prompts de permissão do shell | Configurações da configuração global | Global config |
| [`permissions`](#permissions) | Defina regras de allow, ask e deny e o [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md) padrão | Configurações de permissão | Any file |
| [`permissions.additionalDirectories`](#permissions-additionaldirectories) | Dê a Claude acesso a arquivos em [diretórios fora do atual](https://code.claude.com/docs/pt/permissions.md#working-directories) | Configurações de permissão | Any file |
| [`permissions.allow`](#permissions-allow) | Aprove os [usos de ferramentas](https://code.claude.com/docs/pt/permissions.md#permission-rule-syntax) listados sem um prompt | Configurações de permissão | Any file |
| [`permissions.ask`](#permissions-ask) | Peça confirmação antes dos [usos de ferramentas](https://code.claude.com/docs/pt/permissions.md#permission-rule-syntax) listados | Configurações de permissão | Any file |
| [`permissions.blockReadsOutsideWorkingDirectories`](#permissions-blockreadsoutsideworkingdirectories) | Faça as ferramentas de arquivo recusarem leituras fora dos [diretórios de trabalho](https://code.claude.com/docs/pt/permissions.md#working-directories) em todos os modos de permissão | Configurações de permissão | Any file |
| [`permissions.blockWritesOutsideWorkingDirectories`](#permissions-blockwritesoutsideworkingdirectories) | Faça as ferramentas `Write`, `Edit` e `NotebookEdit` recusarem caminhos fora dos [diretórios de trabalho](https://code.claude.com/docs/pt/permissions.md#working-directories) em todos os modos de permissão, exceto [alguns arquivos do próprio Claude Code](#what-the-write-block-refuses-and-what-stays-writable) | Configurações de permissão | Any file |
| [`permissions.defaultMode`](#permissions-defaultmode) | Defina o [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md#which-mode-a-session-starts-in) padrão para novas sessões | Configurações de permissão | Any file |
| [`permissions.deny`](#permissions-deny) | Bloqueie os [usos de ferramentas](https://code.claude.com/docs/pt/permissions.md#permission-rule-syntax) listados, incluindo leituras de arquivos que contêm segredos | Configurações de permissão | Any file |
| [`permissions.denyInsteadOfPrompting`](#permissions-denyinsteadofprompting) | Negue chamadas de ferramenta que ficariam aguardando um [prompt de permissão](https://code.claude.com/docs/pt/permissions.md#permission-system), para que uma sessão que ninguém está acompanhando continue funcionando | Configurações de permissão | User or managed |
| [`permissions.disableBypassPermissionsMode`](#permissions-disablebypasspermissionsmode) | Impeça qualquer pessoa de entrar no [modo bypassPermissions](https://code.claude.com/docs/pt/permission-modes.md#skip-all-checks-with-bypasspermissions-mode) | Configurações de permissão | Any file |
| [`plansDirectory`](#plansdirectory) | Escolha onde o [modo de planejamento](https://code.claude.com/docs/pt/permission-modes.md#analyze-before-you-edit-with-plan-mode) grava os arquivos de plano | Memória e contexto | Any file |
| [`pluginConfigs`](#pluginconfigs) | Armazene as respostas que você deu ao diálogo de configuração de um [plugin](https://code.claude.com/docs/pt/plugins/overview.md) | Plugins e skills | User or managed |
| [`pluginSuggestionMarketplaces`](#pluginsuggestionmarketplaces) | Escolha quais [marketplaces](https://code.claude.com/docs/pt/plugins/org.md#restrict-what-users-can-install) podem exibir sugestões de instalação de plugins em `/plugin` | Plugins e skills | Managed |
| [`pluginTrustMessage`](#plugintrustmessage) | Adicione seu próprio texto ao aviso de confiança de [plugins](https://code.claude.com/docs/pt/plugins/overview.md) | Plugins e skills | Managed |
| [`policyHelper`](#policyhelper) | Execute um executável que calcula as [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#compute-the-policy-with-a-helper-program) na inicialização | Empresa e configurações gerenciadas | Managed |
| [`policyHelper.path`](#policyhelper-path) | Nomeie o [executável auxiliar](https://code.claude.com/docs/pt/managed-settings.md#compute-the-policy-with-a-helper-program) que o Claude Code executa | Empresa e configurações gerenciadas | Managed |
| [`policyHelper.refreshIntervalMs`](#policyhelper-refreshintervalms) | Execute novamente o [auxiliar](https://code.claude.com/docs/pt/managed-settings.md#compute-the-policy-with-a-helper-program) em segundo plano em um intervalo | Empresa e configurações gerenciadas | Managed |
| [`policyHelper.timeoutMs`](#policyhelper-timeoutms) | Defina quanto tempo o Claude Code aguarda o [auxiliar](https://code.claude.com/docs/pt/managed-settings.md#compute-the-policy-with-a-helper-program) | Empresa e configurações gerenciadas | Managed |
| [`precomputeCompactionEnabled`](#precomputecompactionenabled) | Impeça o Claude Code de gravar o resumo de [compactação](https://code.claude.com/docs/pt/context-window.md) em segundo plano antes que seu contexto fique cheio | Memória e contexto | Any file |
| [`preferredNotifChannel`](#preferrednotifchannel) | Escolha um [sinal sonoro do terminal ou uma notificação na área de trabalho](https://code.claude.com/docs/pt/terminal-config.md#get-a-terminal-bell-or-notification) para a conclusão de tarefas | Remoto, desktop e notificações | Any file |
| [`prefersReducedMotion`](#prefersreducedmotion) | [Reduza ou desative](https://code.claude.com/docs/pt/accessibility.md#accessibility-settings) as animações de spinner, brilho e piscadas | Interface e terminal | Any file |
| [`prependPlugins`](#prependplugins) | Execute os [mods](https://code.claude.com/docs/pt/plugins/mods/admin.md) da sua organização antes de cada mod que um usuário instala | Plugins e skills | User or managed |
| [`processWrapper`](#processwrapper) | Execute os processos em segundo plano do Claude Code por meio de um [launcher corporativo](https://code.claude.com/docs/pt/corporate-launcher.md) no macOS e no Linux | Agentes, sessões e worktrees | User or managed |
| [`promptCacheTtl`](#promptcachettl) | Escolha o [tempo de vida do cache de prompt](https://code.claude.com/docs/pt/prompt-caching.md#cache-lifetime) para a conversa principal | Modelo e respostas | Any file |
| [`promptSuggestionEnabled`](#promptsuggestionenabled) | Oculte as [sugestões de prompt](https://code.claude.com/docs/pt/interactive-mode.md#prompt-suggestions) esmaecidas na caixa de entrada | Interface e terminal | Any file |
| [`prStatusFooterEnabled`](#prstatusfooterenabled) | Desative o selo de [status de revisão do PR](https://code.claude.com/docs/pt/interactive-mode.md#pr-review-status) no rodapé do prompt e a verificação de pull request por trás dele | Configurações da configuração global | Global config |
| [`prUrlTemplate`](#prurltemplate) | Aponte os links de PR para uma ferramenta interna de revisão de código em vez do github.com | Git e atribuição | Any file |
| [`remote.defaultEnvironmentId`](#remote-defaultenvironmentid) | Escolha o [ambiente de nuvem](https://code.claude.com/docs/pt/cloud-environments.md) padrão para `claude --cloud`; um ID `ccpool_` auto-hospedado é lido apenas das configurações de usuário e gerenciadas e de `--settings` | Remoto, desktop e notificações | Any file |
| [`remoteControlAtStartup`](#remotecontrolatstartup) | Conecte o [Remote Control](https://code.claude.com/docs/pt/remote-control.md#enable-remote-control-for-all-sessions) automaticamente quando uma sessão começa | Remoto, desktop e notificações | Any file |
| [`requiredMaximumVersion`](#requiredmaximumversion) | [Recuse-se a iniciar](https://code.claude.com/docs/pt/setup.md#pin-a-minimum-version) em uma versão mais recente do que a sua organização permite | Atualizações e versionamento | Managed |
| [`requiredMinimumVersion`](#requiredminimumversion) | [Recuse-se a iniciar](https://code.claude.com/docs/pt/setup.md#pin-a-minimum-version) em uma versão mais antiga do que a sua organização exige | Atualizações e versionamento | Managed |
| [`respectGitignore`](#respectgitignore) | Mantenha os arquivos ignorados pelo git fora do [seletor de arquivos com `@`](https://code.claude.com/docs/pt/interactive-mode#quick-commands) | Interface e terminal | Any file |
| [`respondToBashCommands`](#respondtobashcommands) | Impeça Claude de responder depois que um [comando de shell com `!`](https://code.claude.com/docs/pt/interactive-mode#shell-mode-with-prefix) é executado | Interface e terminal | Any file |
| [`sandbox`](#sandbox) | [Isole os comandos Bash](https://code.claude.com/docs/pt/sandboxing.md) do seu sistema de arquivos e da sua rede no macOS, no Linux e no WSL2 | Configurações de sandbox | Any file |
| [`sandbox.allowAppleEvents`](#sandbox-allowappleevents) | Permita que comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) enviem Apple Events no macOS | Configurações de sandbox | User or managed |
| [`sandbox.allowNestedUserNamespaces`](#sandbox-allownestedusernamespaces) | Permita que comandos [em sandbox](https://code.claude.com/docs/pt/sandbox-troubleshooting.md#chromium-or-rootless-podman-fails-inside-the-sandbox-on-linux) criem user namespaces no Linux e no WSL2 | Configurações de sandbox | User or managed |
| [`sandbox.allowNewRepositories`](#sandbox-allownewrepositories) | Permita que comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) clonem ou criem repositórios Git no seu diretório de trabalho no macOS | Configurações de sandbox | User or managed |
| [`sandbox.allowUnsandboxedCommands`](#sandbox-allowunsandboxedcommands) | Permita que Claude tente novamente um comando bloqueado fora do [sandbox](https://code.claude.com/docs/pt/sandbox-setup.md#the-unsandboxed-retry-escape-hatch), ou proíba isso | Configurações de sandbox | Any file |
| [`sandbox.autoAllowBashIfSandboxed`](#sandbox-autoallowbashifsandboxed) | Execute comandos [em sandbox](https://code.claude.com/docs/pt/sandbox-setup.md#auto-allow-mode) sem um prompt de permissão | Configurações de sandbox | Any file |
| [`sandbox.bwrapPath`](#sandbox-bwrappath) | Aponte o [sandbox](https://code.claude.com/docs/pt/sandboxing.md) para um binário do bubblewrap fora do `PATH` | Configurações de sandbox | Managed |
| [`sandbox.credentials`](#sandbox-credentials) | Negue ou mascare arquivos e variáveis de credenciais para comandos [em sandbox](https://code.claude.com/docs/pt/sandbox-setup.md#protect-credentials) | Configurações de sandbox | Any file |
| [`sandbox.credentials.allowPlaintextInject`](#sandbox-credentials-allowplaintextinject) | Permita que [credenciais mascaradas](#sandbox-credentials) cheguem a serviços HTTP simples em redes de teste confiáveis | Configurações de sandbox | User or managed |
| [`sandbox.credentials.awsPairs`](#sandbox-credentials-awspairs) | Vincule variáveis de chave da AWS com nomes personalizados em uma única credencial para reassinatura | Configurações de sandbox | User or managed |
| [`sandbox.credentials.envVars`](#sandbox-credentials-envvars) | Negue ou mascare uma variável de ambiente para comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) | Configurações de sandbox | Any file |
| [`sandbox.credentials.files`](#sandbox-credentials-files) | Bloqueie ou mascare leituras de um arquivo de credenciais dentro do [sandbox](https://code.claude.com/docs/pt/sandboxing.md) | Configurações de sandbox | Any file |
| [`sandbox.credentials.preset`](#sandbox-credentials-preset) | Escolha se o [sandbox](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default) oculta locais comuns de credenciais, como `~/.ssh` e `~/.aws` | Configurações de sandbox | User or managed |
| [`sandbox.credentials.sigv4`](#sandbox-credentials-sigv4) | Escolha se requisições da AWS de streaming, pré-assinadas ou SigV4A falham ou passam direto | Configurações de sandbox | User or managed |
| [`sandbox.enabled`](#sandbox-enabled) | Ative o [sandboxing do Bash](https://code.claude.com/docs/pt/sandbox-setup.md#get-started) no macOS, no Linux e no WSL2 | Configurações de sandbox | Any file |
| [`sandbox.enableWeakerNestedSandbox`](#sandbox-enableweakernestedsandbox) | Execute o [sandbox](https://code.claude.com/docs/pt/sandboxing.md) do Linux dentro de um contêiner sem privilégios | Configurações de sandbox | Any file |
| [`sandbox.enableWeakerNetworkIsolation`](#sandbox-enableweakernetworkisolation) | Permita que `gh`, `gcloud` e `terraform` verifiquem o TLS por trás de um proxy MITM dentro do [sandbox](https://code.claude.com/docs/pt/sandbox-troubleshooting.md#go-based-clis-fail-tls-verification-on-macos) no macOS | Configurações de sandbox | Any file |
| [`sandbox.excludedCommands`](#sandbox-excludedcommands) | Nomeie comandos que o Claude Code pode executar fora do [sandbox](https://code.claude.com/docs/pt/sandboxing.md) | Configurações de sandbox | Any file |
| [`sandbox.failIfUnavailable`](#sandbox-failifunavailable) | Recuse-se a iniciar quando o [sandbox](https://code.claude.com/docs/pt/sandboxing.md) não puder ser iniciado, em vez de executar sem sandbox, exceto em um ambiente hospedado pela Anthropic | Configurações de sandbox | Any file |
| [`sandbox.filesystem`](#sandbox-filesystem) | Controle quais caminhos os comandos [em sandbox](https://code.claude.com/docs/pt/sandbox-reference.md#filesystem-isolation) podem ler e gravar | Configurações de sandbox | Any file |
| [`sandbox.filesystem.allowManagedReadPathsOnly`](#sandbox-filesystem-allowmanagedreadpathsonly) | Respeite as entradas `allowRead` somente das [configurações gerenciadas](https://code.claude.com/docs/pt/sandbox-admin-config.md#keep-developers-from-widening-the-policy) | Configurações de sandbox | Managed |
| [`sandbox.filesystem.allowRead`](#sandbox-filesystem-allowread) | Reabra a leitura dentro de uma região que [`denyRead`](#sandbox-filesystem-denyread) bloqueia ou que fica oculta por padrão | Configurações de sandbox | Any file |
| [`sandbox.filesystem.allowWrite`](#sandbox-filesystem-allowwrite) | Adicione caminhos nos quais os comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) podem gravar | Configurações de sandbox | Any file |
| [`sandbox.filesystem.ask`](#sandbox-filesystem-ask) | Liste caminhos a serem aprovados antes que comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) os utilizem | Configurações de sandbox | Any file |
| [`sandbox.filesystem.denyRead`](#sandbox-filesystem-denyread) | Impeça que comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) leiam caminhos específicos | Configurações de sandbox | Any file |
| [`sandbox.filesystem.denyWrite`](#sandbox-filesystem-denywrite) | Impeça que comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) gravem em caminhos específicos | Configurações de sandbox | Any file |
| [`sandbox.filesystem.disabled`](#sandbox-filesystem-disabled) | Desative o isolamento do sistema de arquivos mantendo o isolamento de rede | Configurações de sandbox | User or managed |
| [`sandbox.ignoreViolations`](#sandbox-ignoreviolations) | Silencie os relatórios de violação para caminhos que se espera que um comando sonde | Configurações de sandbox | Any file |
| [`sandbox.network`](#sandbox-network) | Controle quais hosts, portas e sockets os comandos [em sandbox](https://code.claude.com/docs/pt/sandbox-setup.md#network-isolation) alcançam | Configurações de sandbox | Any file |
| [`sandbox.network.allowAllUnixSockets`](#sandbox-network-allowallunixsockets) | Permita que comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) se conectem a todos os sockets Unix | Configurações de sandbox | Any file |
| [`sandbox.network.allowedDomains`](#sandbox-network-alloweddomains) | Pré-permita domínios para que os comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) não peçam confirmação para eles | Configurações de sandbox | Any file |
| [`sandbox.network.allowLocalBinding`](#sandbox-network-allowlocalbinding) | Permita que comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) escutem em portas de rede e se conectem ao localhost no macOS | Configurações de sandbox | Any file |
| [`sandbox.network.allowMachLookup`](#sandbox-network-allowmachlookup) | Permita que ferramentas [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) no macOS, como o iOS Simulator ou o Playwright, alcancem seus serviços XPC | Configurações de sandbox | Any file |
| [`sandbox.network.allowManagedDomainsOnly`](#sandbox-network-allowmanageddomainsonly) | Restrinja a allowlist de rede às [configurações gerenciadas](https://code.claude.com/docs/pt/sandbox-admin-config.md#keep-developers-from-widening-the-policy) | Configurações de sandbox | Managed |
| [`sandbox.network.allowUnixSockets`](#sandbox-network-allowunixsockets) | Liste os caminhos de sockets Unix que os comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md) podem usar no macOS | Configurações de sandbox | Any file |
| [`sandbox.network.deniedDomains`](#sandbox-network-denieddomains) | Bloqueie domínios para comandos [em sandbox](https://code.claude.com/docs/pt/sandboxing.md), mesmo dentro de um curinga permitido | Configurações de sandbox | Any file |
| [`sandbox.network.httpProxyPort`](#sandbox-network-httpproxyport) | Encaminhe o tráfego HTTP do [sandbox](https://code.claude.com/docs/pt/sandboxing.md) pelo seu próprio proxy | Configurações de sandbox | Any file |
| [`sandbox.network.socksProxyPort`](#sandbox-network-socksproxyport) | Encaminhe o tráfego SOCKS do [sandbox](https://code.claude.com/docs/pt/sandboxing.md) pelo seu próprio proxy | Configurações de sandbox | Any file |
| [`sandbox.network.strictAllowlist`](#sandbox-network-strictallowlist) | Negue hosts fora da [allowlist](https://code.claude.com/docs/pt/sandbox-setup.md#network-isolation) em vez de pedir confirmação | Configurações de sandbox | User or managed |
| [`sandbox.network.tlsTerminate`](#sandbox-network-tlsterminate) | Faça o proxy do [sandbox](https://code.claude.com/docs/pt/sandbox-setup.md#network-isolation) terminar o TLS para que ele possa ler requisições HTTPS | Configurações de sandbox | User or managed |
| [`sandbox.ripgrep`](#sandbox-ripgrep) | Use seu próprio binário do ripgrep dentro do [sandbox](https://code.claude.com/docs/pt/sandboxing.md) | Configurações de sandbox | User or managed |
| [`sandbox.socatPath`](#sandbox-socatpath) | Aponte o proxy do [sandbox](https://code.claude.com/docs/pt/sandboxing.md) para um binário `socat` fora do `PATH` | Configurações de sandbox | Managed |
| [`showClearContextOnPlanAccept`](#showclearcontextonplanaccept) | Exiba uma opção "clear context" na [tela de aceitação do plano](https://code.claude.com/docs/pt/permission-modes.md#review-and-approve-a-plan) | Interface e terminal | Any file |
| [`showNotificationPreviews`](#shownotificationpreviews) | Escolha se as [notificações na área de trabalho](https://code.claude.com/docs/pt/terminal-config.md#get-a-terminal-bell-or-notification) exibem uma prévia da conversa | Configurações da configuração global | Global config |
| [`showThinkingSummaries`](#showthinkingsummaries) | Veja resumos do [pensamento](https://code.claude.com/docs/pt/model-config.md#extended-thinking) de Claude em vez de um trecho recolhido | Modelo e respostas | Any file |
| [`showTurnDuration`](#showturnduration) | Oculte a duração "Cooked for" após cada resposta | Interface e terminal | Any file |
| [`skillListingBudgetFraction`](#skilllistingbudgetfraction) | Reserve mais ou menos contexto para a [listagem de skills](https://code.claude.com/docs/pt/skills.md#skill-descriptions-are-cut-short) | Memória e contexto | Any file |
| [`skillListingMaxDescChars`](#skilllistingmaxdescchars) | Limite o tamanho da descrição de cada skill na [listagem de skills](https://code.claude.com/docs/pt/skills.md#skill-descriptions-are-cut-short) | Memória e contexto | Any file |
| [`skillOverrides`](#skilloverrides) | [Oculte ou recolha uma skill](https://code.claude.com/docs/pt/skills.md#override-skill-visibility-from-settings) sem editar seu SKILL.md | Plugins e skills | Any file |
| [`skipAutoPermissionPrompt`](#skipautopermissionprompt) | Não tem efeito na v2.1.353 e posteriores | Configurações de permissão | User or managed |
| [`skipDangerousModePermissionPrompt`](#skipdangerousmodepermissionprompt) | Ignore o diálogo de confirmação antes do [modo bypassPermissions](https://code.claude.com/docs/pt/permission-modes.md#skip-all-checks-with-bypasspermissions-mode) | Configurações de permissão | User, local, or managed |
| [`skipWebFetchPreflight`](#skipwebfetchpreflight) | Ignore a [verificação de hostname do WebFetch](https://code.claude.com/docs/pt/tools-reference.md#webfetch-tool-behavior) quando a Anthropic estiver inacessível | Privacidade e telemetria | Any file |
| [`spellcheck`](#spellcheck) | Sublinhe palavras com erros ortográficos na entrada do prompt com um [corretor ortográfico](https://code.claude.com/docs/pt/interactive-mode.md#check-spelling-as-you-type) que você instala | Interface e terminal | User or managed |
| [`spinnerTipsEnabled`](#spinnertipsenabled) | Oculte as dicas no spinner enquanto Claude trabalha | Interface e terminal | Any file |
| [`spinnerTipsOverride`](#spinnertipsoverride) | Adicione suas próprias dicas à rotação do spinner ou substitua as dicas integradas | Interface e terminal | Any file |
| [`spinnerVerbs`](#spinnerverbs) | Adicione ou substitua os verbos exibidos enquanto um turno é executado | Interface e terminal | Any file |
| [`sshConfigs`](#sshconfigs) | Adicione [conexões SSH](https://code.claude.com/docs/pt/desktop-ssh-admin.md#pre-configure-ssh-connections-for-your-team) ao seletor de ambiente do Desktop | Remoto, desktop e notificações | User or managed |
| [`sshHostAllowlist`](#sshhostallowlist) | Limite quais hosts as [sessões SSH do Desktop](https://code.claude.com/docs/pt/desktop-ssh-admin.md#restrict-which-ssh-hosts-users-can-connect-to) podem alcançar | Remoto, desktop e notificações | Managed |
| [`sshHostCommands`](#sshhostcommands) | Adicione ao seletor de ambiente do Desktop [conexões SSH cujo host vem de um comando](https://code.claude.com/docs/pt/desktop-ssh-admin.md#create-an-ssh-connection-from-a-command) | Remoto, desktop e notificações | User or managed |
| [`statusLine`](#statusline) | Execute seu próprio comando para renderizar uma [linha de status](https://code.claude.com/docs/pt/statusline.md) abaixo do prompt | Interface e terminal | Any file |
| [`strictKnownMarketplaces`](#strictknownmarketplaces) | Defina a allowlist das fontes de [marketplace](https://code.claude.com/docs/pt/plugins/overview.md) que os usuários podem adicionar e das quais podem instalar | Plugins e skills | Managed |
| [`strictPluginOnlyCustomization`](#strictpluginonlycustomization) | Bloqueie [skills](https://code.claude.com/docs/pt/skills.md), [agentes](https://code.claude.com/docs/pt/sub-agents.md), [hooks](https://code.claude.com/docs/pt/hooks.md) e [servidores MCP](https://code.claude.com/docs/pt/mcp.md) de fontes de usuário e de projeto | Plugins e skills | Managed |
| [`strictPluginOnlyCustomization.agents`](#strictpluginonlycustomization-agents) | Bloqueie [agentes](https://code.claude.com/docs/pt/sub-agents.md) de fontes de usuário e de projeto | Plugins e skills | Managed |
| [`strictPluginOnlyCustomization.hooks`](#strictpluginonlycustomization-hooks) | Bloqueie [hooks](https://code.claude.com/docs/pt/hooks.md) de fontes de usuário e de projeto | Plugins e skills | Managed |
| [`strictPluginOnlyCustomization.mcp`](#strictpluginonlycustomization-mcp) | Bloqueie [servidores MCP](https://code.claude.com/docs/pt/mcp.md) de fontes de usuário e de projeto | Plugins e skills | Managed |
| [`strictPluginOnlyCustomization.skills`](#strictpluginonlycustomization-skills) | Bloqueie [skills](https://code.claude.com/docs/pt/skills.md) de fontes de usuário e de projeto | Plugins e skills | Managed |
| [`subagentPromptCacheTtl`](#subagentpromptcachettl) | Escolha o [tempo de vida do cache de prompt](https://code.claude.com/docs/pt/prompt-caching.md#cache-lifetime) para subagentes e outras requisições fora da conversa principal | Modelo e respostas | Any file |
| [`switchModelsOnFlag`](#switchmodelsonflag) | Troque de modelo automaticamente ou pause quando um [classificador de segurança](https://code.claude.com/docs/pt/model-config.md#ask-before-switching) sinalizar uma requisição | Modelo e respostas | Any file |
| [`syncClaudeAiPlugins`](#syncclaudeaiplugins) | Em sessões de terminal, pare de carregar os [plugins ativados na sua conta do claude.ai](https://code.claude.com/docs/pt/plugins/loading.md#synced-plugins) e pare de baixar novos | Plugins e skills | User, local, or managed |
| [`syncClaudeAiSkills`](#syncclaudeaiskills) | Em sessões de terminal, pare de baixar as [skills ativadas na sua conta do claude.ai](https://code.claude.com/docs/pt/skills.md#how-synced-skills-behave) | Plugins e skills | User, local, or managed |
| [`syntaxHighlightingDisabled`](#syntaxhighlightingdisabled) | Desative o realce de sintaxe em diffs e blocos de código | Interface e terminal | Any file |
| [`taskOutputMaxChars`](#taskoutputmaxchars) | Removido na v2.1.277, junto com a ferramenta `TaskOutput` cujo tamanho ele definia | Memória e contexto | Any file |
| [`teammateDefaultModel`](#teammatedefaultmodel) | Removido na v2.1.234; consulte [Especificar colegas de equipe e modelos](https://code.claude.com/docs/pt/agent-teams.md#specify-teammates-and-models) para saber como o Claude Code escolhe o modelo de um colega de equipe | Configurações da configuração global | Global config |
| [`teammateMode`](#teammatemode) | Escolha como os [colegas de uma equipe de agentes são exibidos](https://code.claude.com/docs/pt/agent-teams.md#choose-a-display-mode) | Agentes, sessões e worktrees | Any file |
| [`terminalProgressBarEnabled`](#terminalprogressbarenabled) | Oculte a barra de progresso do terminal nos terminais que a suportam | Interface e terminal | Any file |
| [`terminalTitleFromRename`](#terminaltitlefromrename) | Impeça que [`/rename`](https://code.claude.com/docs/pt/sessions#name-your-sessions) e `--name` alterem o título da aba do terminal | Interface e terminal | Any file |
| [`theme`](#theme) | Escolha o [tema de cores](https://code.claude.com/docs/pt/terminal-config.md#match-the-color-theme) da interface, integrado ou personalizado | Interface e terminal | Any file |
| [`timeFormat`](#timeformat) | Exiba os horários na interface no formato de 12 ou 24 horas, em UTC ou com um padrão strftime | Interface e terminal | Any file |
| [`timeZone`](#timezone) | Exiba os horários na interface em um fuso horário diferente do do seu sistema | Interface e terminal | Any file |
| [`tui`](#tui) | Escolha o renderizador de terminal em [tela cheia](https://code.claude.com/docs/pt/fullscreen.md) ou o clássico | Interface e terminal | Any file |
| [`ultracode`](#ultracode) | Faça Claude planejar um [fluxo de trabalho](https://code.claude.com/docs/pt/workflows.md#let-claude-decide-with-ultracode) para cada tarefa substancial sem que seja solicitado | Modelo e respostas | Any file |
| [`useAutoModeDuringPlan`](#useautomodeduringplan) | Permita que o classificador do [modo auto](https://code.claude.com/docs/pt/permission-modes.md#eliminate-prompts-with-auto-mode) revise comandos de shell no [modo de planejamento](https://code.claude.com/docs/pt/permission-modes.md#analyze-before-you-edit-with-plan-mode); defina `false` para receber prompts em vez disso | Configurações de permissão | User, local, or managed |
| [`verbose`](#verbose) | Exiba a [saída completa das ferramentas](https://code.claude.com/docs/pt/cli-reference.md#cli-flags) em vez de resumos truncados; `viewMode` tem precedência quando ambos estão definidos | Interface e terminal | Any file |
| [`viewMode`](#viewmode) | Inicie todas as sessões na [visualização default, verbose ou focus](https://code.claude.com/docs/pt/cli-reference.md#cli-flags) | Interface e terminal | Any file |
| [`vimInsertModeRemaps`](#viminsertmoderemaps) | Mapeie uma [sequência de duas teclas no modo INSERT](https://code.claude.com/docs/pt/interactive-mode.md#remap-insert-mode-key-sequences), como `jj`, para Escape | Interface e terminal | User or managed |
| [`voice`](#voice) | Ative o [ditado por voz](https://code.claude.com/docs/pt/voice-dictation.md) e escolha o modo de segurar ou de tocar | Interface e terminal | Any file |
| [`voiceEnabled`](#voiceenabled) | Ative o [ditado por voz](https://code.claude.com/docs/pt/voice-dictation.md) com o formato antigo de chave única | Interface e terminal | Any file |
| [`wheelScrollAccelerationEnabled`](#wheelscrollaccelerationenabled) | Desative a [aceleração da roda do mouse](https://code.claude.com/docs/pt/fullscreen.md#mouse-wheel-scrolling) na renderização em tela cheia | Interface e terminal | Any file |
| [`workflowKeywordTriggerEnabled`](#workflowkeywordtriggerenabled) | Permita que a palavra `ultracode` em um prompt inicie um [fluxo de trabalho](https://code.claude.com/docs/pt/workflows.md); defina `false` para digitá-la sem iniciar um | Hooks e automação | Any file |
| [`workflowSizeGuideline`](#workflowsizeguideline) | Defina a quantidade de agentes que Claude busca usar em [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md) | Hooks e automação | Any file |
| [`worktree`](#worktree) | Configure como o Claude Code cria [worktrees](https://code.claude.com/docs/pt/worktrees.md) do git | Agentes, sessões e worktrees | Any file |
| [`worktree.baseRef`](#worktree-baseref) | Crie novos [worktrees](https://code.claude.com/docs/pt/worktrees.md) a partir do branch padrão remoto ou do seu HEAD local | Agentes, sessões e worktrees | Any file |
| [`worktree.bgIsolation`](#worktree-bgisolation) | Permita que sessões em segundo plano editem a cópia de trabalho sem um [worktree](https://code.claude.com/docs/pt/worktrees.md) | Agentes, sessões e worktrees | Any file |
| [`worktree.location`](#worktree-location) | Escolha onde as [sessões SSH do Desktop](https://code.claude.com/docs/pt/desktop-ssh.md) criam seus worktrees em uma máquina remota | Agentes, sessões e worktrees | User |
| [`worktree.sparsePaths`](#worktree-sparsepaths) | Faça checkout apenas dos diretórios de que você precisa em cada [worktree](https://code.claude.com/docs/pt/worktrees.md) | Agentes, sessões e worktrees | Any file |
| [`worktree.symlinkDirectories`](#worktree-symlinkdirectories) | Crie links simbólicos de diretórios grandes em cada [worktree](https://code.claude.com/docs/pt/worktrees.md) em vez de duplicá-los | Agentes, sessões e worktrees | Any file |
| [`wslInheritsWindowsSettings`](#wslinheritswindowssettings) | Faça o WSL ler as [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md) da cadeia de políticas do Windows | Empresa e configurações gerenciadas | Managed |

## Modelo e respostas

Escolha quais modelos o Claude Code usa e como ele responde. Para saber como essas configurações interagem com o comando `/model` e com variáveis de ambiente, consulte [Configuração de modelo](https://code.claude.com/docs/pt/model-config.md).

### `advisorModel`

O advisor está descontinuado e será desativado a partir de janeiro de 2027. Escolha qual modelo responde quando o Claude chama a [ferramenta advisor](https://code.claude.com/docs/pt/advisor.md) do lado do servidor. Remova a configuração para desativar o advisor. O advisor deve ser pelo menos tão capaz quanto o seu modelo principal. Consulte [Escolher um modelo advisor](https://code.claude.com/docs/pt/advisor.md#choose-an-advisor-model) para ver as combinações aceitas e o que acontece quando você escolhe uma que não é aceita.

Normalmente, você não edita esta chave manualmente. Execute `/advisor` para abrir um seletor que mostra a escolha atual, os modelos que podem atuar como advisor e **No advisor**. O Claude Code salva sua escolha nesta chave em `~/.claude/settings.json`. Se você fizer a escolha a partir de um cliente [Remote Control](https://code.claude.com/docs/pt/remote-control.md) ou em uma sessão conectada a um worker remoto, a escolha se aplica apenas àquela sessão e não altera esta chave.

Se a sua conta exigir o [consentimento de créditos de uso](https://code.claude.com/docs/pt/advisor.md#fable-advisor-and-usage-credits), aceite-o primeiro executando `/model fable`. Até que você faça isso, escolher Fable em `/advisor` não salva nada e o Claude Code informa que você deve executar `/model fable` primeiro.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um dos aliases `"fable"`, `"opus"` ou `"sonnet"`, que correspondem à versão padrão atual do Claude Code daquela família de modelos, ou um ID de modelo completo, como `"claude-opus-5-5"`
* **Padrão**: não definido, então o advisor fica desativado
* **Substituições por sessão**: `--advisor` tem precedência sobre esta chave para uma sessão. [`CLAUDE_CODE_DISABLE_ADVISOR_TOOL`](https://code.claude.com/docs/pt/env-vars) desativa o advisor, e esta chave não pode reativá-lo

```json settings.json theme={null}
{
  "advisorModel": "opus"
}
```

A chave não tem efeito em provedores onde o advisor [não está disponível](https://code.claude.com/docs/pt/advisor.md#requirements), como o Amazon Bedrock. No Claude Platform on AWS ou no [Claude Models on Google Cloud (Anthropic managed)](https://code.claude.com/docs/pt/claude-models-on-google-cloud-anthropic-managed.md), a chave requer Claude Code v2.1.300 ou posterior. `"fable"` requer [acesso ao Fable](https://code.claude.com/docs/pt/advisor.md#choose-an-advisor-model).

### `alwaysThinkingEnabled`

Desative o [pensamento estendido](https://code.claude.com/docs/pt/model-config.md#extended-thinking) em todas as sessões definindo esta chave como `false`. O pensamento fica ativado por padrão, então `true` não altera nada. A maioria das pessoas define isso por meio de `/config` em vez de editar o arquivo.

Em modelos que sempre pensam, como Opus 5.5, Sonnet 5.5, Haiku 5.5 e os modelos Fable, `false` não tem efeito. Em [provedores de terceiros](https://code.claude.com/docs/pt/third-party-integrations.md), o Claude Code omite o parâmetro `thinking` em vez de desativar o pensamento, então modelos com raciocínio adaptativo ainda podem pensar. Com o pensamento desativado na API da Anthropic, o Claude Code envia o esforço `high` em vez de um nível mais alto para modelos que ele sabe que [não aceitam essa combinação](https://code.claude.com/docs/pt/errors.md#effort-isnt-available-with-thinking-turned-off), como o Opus 5.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: sem efeito; o pensamento já está ativado
  * `false`: o Claude Code desativa o pensamento estendido em todas as sessões
* **Padrão**: não definido, então o pensamento fica ativado para modelos que o suportam
* **Substituições por sessão**: [`MAX_THINKING_TOKENS`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre esta chave para uma sessão: `0` desativa o pensamento, sob os mesmos limites de modelo e provedor que `false`, e um valor positivo ativa o pensamento mesmo quando esta chave é `false`. Em modelos com raciocínio adaptativo, o número em si é ignorado

```json settings.json theme={null}
{
  "alwaysThinkingEnabled": false
}
```

### `availableModels`

Restrinja quais modelos as pessoas podem selecionar para a sessão principal, [subagentes](https://code.claude.com/docs/pt/sub-agents.md), [skills](https://code.claude.com/docs/pt/skills.md) e o [advisor](https://code.claude.com/docs/pt/advisor.md). Uma lista gerenciada restringe `/model`, `--model` e a chave `model` nos arquivos do próprio desenvolvedor. Com a correspondência por prefixo padrão, a opção Default ainda pode resolver para um modelo fora da lista. Para restringir também a opção Default, consulte [`enforceAvailableModels`](#enforceavailablemodels).

* **Escopo**: [`Any file`](#scopes). Implante-a em configurações gerenciadas para aplicá-la a uma organização.
* **Tipo**: array de aliases ou IDs de modelo
* **Padrão**: não definido, então todos os modelos estão disponíveis

Este exemplo permite que as pessoas selecionem apenas modelos Sonnet e Haiku:

```json settings.json theme={null}
{
  "availableModels": ["sonnet", "haiku"]
}
```

Uma entrada de ID de modelo como `"claude-opus-5"` também permite versões posteriores que a estendem, como o Opus 5.5. Para bloquear uma dessas versões, use [`deniedModels`](#deniedmodels). Para fazer com que cada entrada de ID de modelo permita apenas a versão que ela nomeia, use [`availableModelsMatch`](#availablemodelsmatch). Consulte [Restringir a seleção de modelos](https://code.claude.com/docs/pt/model-config.md#restrict-model-selection). Para IDs de provedores de terceiros, consulte [Fixar modelos para implantações de terceiros](https://code.claude.com/docs/pt/model-config.md#pin-models-for-third-party-deployments).

### `availableModelsMatch`

Escolha como as entradas de [`availableModels`](#availablemodels) correspondem a IDs de modelo. Por padrão, uma entrada de ID de modelo também permite versões posteriores que a estendem, então `"claude-opus-5"` permite o Opus 5.5. Com `"exact"`, cada entrada de ID de modelo permite apenas a versão que ela nomeia, então uma versão mais nova desse modelo permanece bloqueada até que você a liste. Requer Claude Code v2.1.283 ou posterior.

* **Escopo**: [`Managed`](#scopes). O Claude Code ignora a chave nas configurações de usuário, de projeto e locais e em `--settings`, com um aviso
* **Tipo**: string, um de:
  * `"prefix"`: uma entrada de ID de modelo permite sua versão e qualquer ID de modelo que a estenda com outro segmento
  * `"exact"`: uma entrada de ID de modelo permite apenas a versão que ela nomeia, então `"claude-opus-5"` permite o Opus 5, mas não `claude-opus-5-5`. Uma entrada como `"claude-opus-4-5"` também permite seu ID de modelo datado da Anthropic `claude-opus-4-5-20251101`. Um alias de família como `"opus"` ainda permite a família inteira, a menos que [outra entrada nomeie um modelo dessa família](https://code.claude.com/docs/pt/model-config.md#merge-behavior). O Claude Code ignora as entradas `best`, `opusplan` e `default`
* **Padrão**: `"prefix"`

Este exemplo permite o Opus 5 e o Sonnet 5 e nenhuma versão posterior de nenhum deles:

```json managed-settings.json theme={null}
{
  "availableModels": ["claude-opus-5", "claude-sonnet-5"],
  "availableModelsMatch": "exact"
}
```

Com `"exact"`, a opção Default também fica limitada aos modelos listados sempre que a lista nomeia pelo menos um modelo ou família. Consulte [Bloquear modelos ou versões específicos](https://code.claude.com/docs/pt/model-config.md#block-specific-models-or-versions).

### `deniedModels`

Bloqueie modelos específicos, com ou sem uma allowlist de [`availableModels`](#availablemodels) e mesmo quando essa lista os permite. O Claude Code oculta um modelo bloqueado do seletor `/model`, e o modelo não pode ser selecionado em nenhum lugar onde `availableModels` é aplicado. Uma sessão na opção Default também não executa um modelo bloqueado, conforme descrito em [Bloquear modelos ou versões específicos](https://code.claude.com/docs/pt/model-config.md#block-specific-models-or-versions). Requer Claude Code v2.1.283 ou posterior.

* **Escopo**: [`Managed`](#scopes). O Claude Code ignora a chave nas configurações de usuário, de projeto e locais e em `--settings`, com um aviso
* **Tipo**: array de aliases ou IDs de modelo
  * Um alias de família como `"opus"` bloqueia todos os modelos daquela família
  * Um ID de modelo como `"claude-opus-5-5"` bloqueia essa versão em todas as grafias, incluindo IDs datados e específicos de provedores
  * Um ID de modelo sem versão secundária, como `"claude-opus-5"`, também bloqueia versões secundárias posteriores, como o Opus 5.5. Escreva `"claude-opus-5-0"` para bloquear apenas o Opus 5
  * As entradas `best`, `opusplan` e `default` são ignoradas
* **Padrão**: não definido, então nenhum modelo é bloqueado

Este exemplo permite modelos Opus e Sonnet e bloqueia o Opus 5.5:

```json managed-settings.json theme={null}
{
  "availableModels": ["opus", "sonnet"],
  "deniedModels": ["claude-opus-5-5"]
}
```

Consulte [Bloquear modelos ou versões específicos](https://code.claude.com/docs/pt/model-config.md#block-specific-models-or-versions).

### `effortLevel`

Defina um [nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) padrão para modelos para os quais você não salvou um nível. Níveis mais baixos são mais rápidos e mais baratos em tarefas simples, e níveis mais altos raciocinam com mais profundidade em problemas complexos.

Quando você executa `/effort low`, `medium`, `high` ou `xhigh` em uma sessão interativa na sua máquina, o Claude Code salva o nível para o modelo ativo em [`modelSettings`](#modelsettings) em vez de gravar esta chave. Antes da v2.1.251, `/effort` gravava esta chave.

Dentro do mesmo arquivo de configurações, o Claude Code usa o nível salvo de um modelo em vez desta chave. [`modelSettings`](#modelsettings) descreve a precedência entre arquivos.

Em uma sessão conectada a um worker remoto, em uma execução `-p` e no Agent SDK, `/effort` se aplica apenas àquela sessão. [Ajustar o nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) lista as escolhas interativas que também se aplicam apenas àquela sessão. A mensagem que `/effort` exibe informa o que aconteceu.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"low"`: o mínimo de raciocínio, para tarefas curtas, delimitadas e sensíveis à latência que não dependem de inteligência
  * `"medium"`: reduz o uso de tokens para trabalhos sensíveis a custo que podem abrir mão de alguma inteligência
  * `"high"`: equilibra uso de tokens e inteligência
  * `"xhigh"`: raciocínio mais profundo com maior gasto de tokens
* **Padrão**: não definido
* **Substituições por sessão**: `--effort` tem precedência sobre esta chave para uma sessão, e [`CLAUDE_CODE_EFFORT_LEVEL`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre ambos

```json settings.json theme={null}
{
  "effortLevel": "xhigh"
}
```

Para definir um nível de esforço padrão para todos os modelos, adicione a chave `effortLevel` às configurações de projeto, locais ou gerenciadas, ou às configurações que você passa com a flag `--settings`. No seu arquivo de configurações de usuário, `~/.claude/settings.json`, o Claude Code ignora esta chave para o Opus 5.5, o Sonnet 5.5, o Haiku 5.5, o Fable 5.2 e modelos mais novos.

### `enforceAvailableModels`

O seletor `/model` tem uma opção **Default**, e [configuração de modelo `default`](https://code.claude.com/docs/pt/model-config#default-model-setting) descreve o modelo para o qual ela é resolvida. Uma allowlist de [`availableModels`](#availablemodels) limita os modelos que você pode nomear, mas com a [correspondência por prefixo](#availablemodelsmatch) padrão, **Default** ainda pode ser resolvida para um modelo fora da lista. Para restringir também **Default**, defina esta chave como `true`.

Quando sua organização implanta quaisquer configurações gerenciadas, o Claude Code lê esta chave apenas da fonte gerenciada e a ignora nos seus outros arquivos.

Para saber como esta chave se aplica às verificações de modelo na inicialização, consulte [Amazon Bedrock](https://code.claude.com/docs/pt/amazon-bedrock.md#when-your-organization-enforces-a-model-allowlist) e [Agent Platform do Google Cloud](https://code.claude.com/docs/pt/google-vertex-ai.md#when-your-organization-enforces-a-model-allowlist).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: uma lista `availableModels` não vazia [também se aplica a **Default**](https://code.claude.com/docs/pt/model-config.md#enforce-the-allowlist-for-the-default-model)
  * `false`: esta chave não altera como **Default** é resolvida
* **Padrão**: `false`

Este exemplo restringe as seleções nomeadas a modelos Sonnet e Haiku e faz **Default** ser resolvida para o primeiro deles que estiver disponível:

```json settings.json theme={null}
{
  "availableModels": ["sonnet", "haiku"],
  "enforceAvailableModels": true
}
```

Esta chave não tem efeito quando `availableModels` não está definida ou está vazia. Consulte [Aplicar a allowlist ao modelo Default](https://code.claude.com/docs/pt/model-config.md#enforce-the-allowlist-for-the-default-model). Para sessões do [gateway de apps do Claude](https://code.claude.com/docs/pt/claude-apps-gateway), consulte [Iniciar sessões em um modelo que a política permite](https://code.claude.com/docs/pt/claude-apps-gateway-config.md#start-sessions-on-a-model-the-policy-allows). Requer Claude Code v2.1.175 ou posterior.

### `fallbackModel`

Nomeie modelos reserva para o Claude Code tentar, em ordem, quando seu modelo principal estiver sobrecarregado ou indisponível. O Claude Code muda para o próximo modelo reserva disponível pelo restante do turno.

Uma troca significa um turno com o [cache de prompt](https://code.claude.com/docs/pt/prompt-caching.md#switching-models) frio no modelo de fallback; sua próxima mensagem tenta primeiro o modelo principal novamente.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de aliases ou IDs de modelo; `"default"` se expande para o modelo padrão
* **Padrão**: não definido
* **Substituições por sessão**: `--fallback-model` tem precedência sobre esta chave para uma sessão

Este exemplo tenta primeiro o Sonnet 5 e depois o Haiku 5.5 quando seu modelo principal falha:

```json settings.json theme={null}
{
  "fallbackModel": ["claude-sonnet-5", "claude-haiku-5-5"]
}
```

Ao contrário da maioria das configurações de array, esta chave não é mesclada entre arquivos de configurações: o arquivo de maior precedência que a define fornece a cadeia inteira. Se o seu arquivo de projeto define `["claude-sonnet-5"]` e o seu arquivo de usuário define `["claude-haiku-4-5"]`, a cadeia é apenas `["claude-sonnet-5"]`. O Claude Code mantém no máximo três modelos permitidos distintos da lista e ignora o restante. Consulte [Cadeias de modelos de fallback](https://code.claude.com/docs/pt/model-config.md#fallback-model-chains).

### `fastMode`

Ative o [modo rápido](https://code.claude.com/docs/pt/fast-mode.md) em sessões onde ele está disponível, para trabalho interativo como iteração rápida ou depuração ao vivo, em que você quer velocidade a um custo maior por token. Normalmente, você não edita esta chave manualmente. Executar `/fast` grava `fastMode: true` em `~/.claude/settings.json`, e executá-lo novamente para desativar o modo rápido remove a chave.

Na API da Anthropic, o Fable 5.2, o Opus 5.5 e o Opus 5 suportam o modo rápido. Executar `/fast` ali a partir de um modelo não suportado que não seja o Opus 4.8 muda você para o Opus. Consulte [Trocar de modelo com o modo rápido ativado](https://code.claude.com/docs/pt/fast-mode.md#switch-models-while-fast-mode-is-on). No [Agent Platform do Google Cloud](https://code.claude.com/docs/pt/fast-mode.md#use-fast-mode-on-agent-platform) e no [Claude Models on Google Cloud (Anthropic managed)](https://code.claude.com/docs/pt/fast-mode.md#use-fast-mode-on-claude-models-on-google-cloud-anthropic-managed), `/fast` não grava esta chave, e o Claude Code ignora um `true` salvo.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o Claude Code ativa o modo rápido em sessões onde ele está disponível. Para um `true` salvo no Fable 5.2, você também precisa [executar `/fast` enquanto usa o Fable 5.2](https://code.claude.com/docs/pt/fast-mode#switch-models-while-fast-mode-is-on)
  * `false`: o modo rápido permanece desativado
* **Padrão**: não definido, então o modo rápido fica desativado
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_FAST_MODE`](https://code.claude.com/docs/pt/env-vars) desativa o modo rápido para uma sessão, e esta chave não pode reativá-lo

```json settings.json theme={null}
{
  "fastMode": true
}
```

### `fastModePerSessionOptIn`

Normalmente, executar `/fast` salva [`fastMode`](#fastmode) nas configurações de usuário da pessoa, então novas sessões em um modelo suportado começam com o modo rápido ativado. No Fable 5.2, isso acontece apenas se a pessoa [o ativou enquanto usava o Fable 5.2](https://code.claude.com/docs/pt/fast-mode.md#switch-models-while-fast-mode-is-on). Para fazer com que cada pessoa execute `/fast` em cada sessão em que quiser usá-lo, defina esta chave como `true`. O Claude Code mantém a chave `fastMode` no arquivo, então desativar esta chave restaura o comportamento anterior.

Owners em planos Team ou Enterprise podem implantá-la em toda a organização por meio de [configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md). Quando as configurações gerenciadas definem a chave, `/fast on` é recusado fora de sessões interativas no terminal e informa que sua organização desativou o modo rápido. Isso abrange o [modo não interativo](https://code.claude.com/docs/pt/headless.md), a [extensão do VS Code](https://code.claude.com/docs/pt/vs-code.md) e as [sessões na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: um `fastMode: true` salvo não ativa mais o modo rápido no início da sessão, então cada pessoa executa `/fast` em cada sessão em que quiser usá-lo; um `fastMode: true` passado com `--settings` ainda vale para aquela sessão, a menos que as configurações gerenciadas definam esta chave
  * `false`: um `fastMode: true` salvo funciona conforme descrito em [`fastMode`](#fastmode)
* **Padrão**: `false`

```json settings.json theme={null}
{
  "fastModePerSessionOptIn": true
}
```

Consulte [Exigir ativação por sessão](https://code.claude.com/docs/pt/fast-mode.md#require-per-session-opt-in).

### `language`

Faça o Claude responder por padrão em um idioma diferente do inglês. Não há uma lista fixa para respostas: o Claude Code passa o valor literalmente ao Claude como uma instrução para sempre responder naquele idioma, então qualquer nome de idioma que o Claude consiga ler funciona. O Claude Code não verifica o valor, então um nome com erro de digitação chega ao Claude como foi escrito em vez de gerar um erro. O mesmo valor define o idioma do [ditado por voz](https://code.claude.com/docs/pt/voice-dictation.md#change-the-dictation-language), que tem uma lista fixa de [idiomas de ditado suportados](https://code.claude.com/docs/pt/voice-dictation.md#change-the-dictation-language), e dos títulos de sessão gerados automaticamente.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, qualquer nome de idioma, como `"japanese"`, `"spanish"` ou `"french"`; o Claude Code não o valida
* **Padrão**: não definido; os títulos de sessão então seguem o idioma da sua conversa

```json settings.json theme={null}
{
  "language": "japanese"
}
```

### `maxEffortLevel`

Limite o [nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) que uma sessão pode usar, mantendo os níveis mais baixos disponíveis. Requer Claude Code v2.1.267 ou posterior.

O Claude Code aplica o limite no cliente, então algumas requisições podem ser executadas acima dele. Fora essas, uma requisição de um nível mais alto é executada no limite em todos os provedores, incluindo Amazon Bedrock, Agent Platform do Google Cloud e Microsoft Foundry. Isso abrange um nível vindo de `/effort`, do seletor `/model`, de `--effort`, de [`CLAUDE_CODE_EFFORT_LEVEL`](https://code.claude.com/docs/pt/env-vars), do `effort` no frontmatter de uma skill ou de um subagente, ou do próprio padrão do modelo.

* **Escopo**: [`Any file`](#scopes). Implante-a em configurações gerenciadas para aplicá-la a uma organização. Quando vários escopos definem um limite, o mais baixo se aplica
* **Tipo**: string, um de `"low"`, `"medium"`, `"high"`, `"xhigh"` ou `"max"`. Um valor `"max"` não define limite
* **Padrão**: não definido, então nenhum limite se aplica
* **Limites por modelo**: adicione `maxEffortLevel` à entrada de um modelo em [`modelSettings`](#modelsettings). Essa entrada substitui esta chave para o modelo apenas dentro da fonte de configurações que define ambas, como suas configurações de usuário ou uma [fonte gerenciada](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources). Defina `"max"` ali para isentar o modelo do limite daquela fonte; o Claude Code ainda aplica limites de outras fontes

Este exemplo limita todos os modelos a `medium` e isenta o Sonnet 4.6:

```json settings.json theme={null}
{
  "maxEffortLevel": "medium",
  "modelSettings": {
    "claude-sonnet-4-6": {
      "maxEffortLevel": "max"
    }
  }
}
```

Quando sua organização também define um [limite de esforço](https://code.claude.com/docs/pt/model-config.md#organization-effort-limits) para um modelo, o menor dos dois limites se aplica.

### `model`

Defina o modelo que toda nova sessão usa, para que você não precise escolher um com `/model` a cada vez. Defini-lo aqui não impede que você troque no meio da sessão. Se o seu administrador definiu um [modelo padrão da organização](https://code.claude.com/docs/pt/model-config.md#organization-default-model) para sobrescrever a seleção do usuário, você recebe esse modelo mesmo quando define esta chave nas configurações de usuário, de projeto ou locais.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um alias de modelo ou ID de modelo completo
* **Padrão**: não definido, então o Claude Code usa o modelo padrão da sua conta
* **Substituições por sessão**: `--model` tem precedência sobre [`ANTHROPIC_MODEL`](https://code.claude.com/docs/pt/env-vars), e ambos têm precedência sobre esta chave para uma sessão, inclusive sobre um `model` gerenciado; uma lista [`availableModels`](#availablemodels) ainda se aplica à escolha

```json settings.json theme={null}
{
  "model": "claude-sonnet-5"
}
```

Um valor aqui tem precedência sobre [`ANTHROPIC_DEFAULT_MODEL`](https://code.claude.com/docs/pt/model-config#set-a-default-model-for-new-sessions), que o Claude Code usa apenas quando nada mais seleciona um modelo.

### `modelOverrides`

Mapeie IDs de modelo da Anthropic para IDs de modelo específicos do provedor, como ARNs de perfis de inferência do Amazon Bedrock. Cada entrada do seletor de modelos então usa seu valor mapeado ao chamar a API do provedor. Administradores usam isso no [Amazon Bedrock, no Agent Platform do Google Cloud e no Microsoft Foundry](https://code.claude.com/docs/pt/model-config.md#override-model-ids-per-version) para rotear cada versão de modelo para um perfil de inferência, nome de versão ou implantação específicos, para governança, alocação de custos ou roteamento regional.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto que mapeia ID de modelo para ID de modelo do provedor
* **Padrão**: não definido

Este exemplo roteia todas as chamadas do Opus 4.6 para o perfil de inferência do Bedrock indicado:

```json settings.json theme={null}
{
  "modelOverrides": {
    "claude-opus-4-6": "arn:aws:bedrock:us-east-1:123456789012:inference-profile/example"
  }
}
```

Consulte [Sobrescrever IDs de modelo por versão](https://code.claude.com/docs/pt/model-config.md#override-model-ids-per-version).

### `modelPicker`

Liste os modelos que o seletor `/model` oferece, na ordem em que você os escreve e com os rótulos que você escolher, para que o seletor liste os modelos que sua organização executa, depois da lista integrada ou no lugar dela. O `model` de cada linha é usado literalmente, então aceita qualquer coisa que `--model` aceita: um alias como `opus`, um ID de modelo da Anthropic ou um ID no formato do provedor para Amazon Bedrock, Agent Platform do Google Cloud, Microsoft Foundry ou um gateway de LLM. Requer Claude Code v2.1.242 ou posterior.

* **Escopo**: [`User or managed`](#scopes). O Claude Code lê a chave das configurações gerenciadas, de `--settings` e das configurações de usuário, e a ignora nas configurações de projeto e locais para que um repositório que você clona não possa renomear o seletor. A fonte de maior precedência dentre essas três que define a chave fornece a lista inteira, e o Claude Code nunca combina listas de duas fontes.
* **Tipo**: objeto com um array `options` de linhas e um Boolean opcional `replaceBuiltInOptions`
* **Padrão**: não definido, então o seletor mostra a lista integrada

Este exemplo adiciona duas implantações do Bedrock depois da lista integrada, com nomes que sua equipe reconhece:

```json managed-settings.json theme={null}
{
  "modelPicker": {
    "options": [
      { "model": "us.anthropic.claude-opus-4-8", "label": "Opus (production)" },
      {
        "model": "us.anthropic.claude-sonnet-4-6",
        "label": "Sonnet (production)",
        "description": "Day-to-day work"
      }
    ]
  }
}
```

#### Campos de `modelPicker`

A chave aceita dois campos, um para as próprias linhas e outro para indicar se elas substituem a lista integrada ou são adicionadas a ela.

| Campo | Tipo | O que faz |
| :- | :- | :- |
| `options` | array de linhas, cada uma com um `model` obrigatório e `label`, `description` e `behavesAs` opcionais | As linhas que o seletor mostra, nesta ordem, exceto que uma linha desabilitada vai para o final. Sem um `label`, o Claude Code dá à linha o nome integrado para um modelo que ele conhece, ou o ID do modelo caso contrário, e sem uma `description` ele escreve uma segunda linha genérica |
| `replaceBuiltInOptions` | Boolean, padrão `false` | Defina como `true` para mostrar apenas estas linhas, **Default** e uma linha para o modelo que a sessão já está usando. Deixe não definido para adicionar estas linhas depois da lista integrada |

Uma entrada em `options` também pode ter uma string opcional `behavesAs` ao lado do seu `model`, o que requer v2.1.257 ou posterior. Defina-a como o ID de um modelo que sua versão do Claude Code já conhece, como `claude-opus-4-8`, em uma entrada cujo `model` seja mais novo que sua versão. O Claude Code então aplica as capacidades e os padrões de esforço desse modelo conhecido à entrada, em vez de tratar seu modelo como desconhecido. O rótulo da entrada e o ID de modelo que o Claude Code envia nas requisições não mudam.

Com `replaceBuiltInOptions` ativado, o Claude Code oculta todas as outras linhas: a lista integrada, as linhas que ele adiciona para entradas de [`availableModels`](#availablemodels), os modelos que a [descoberta do gateway](https://code.claude.com/docs/pt/llm-gateway-protocol.md#model-discovery) encontrou e [`ANTHROPIC_CUSTOM_MODEL_OPTION`](https://code.claude.com/docs/pt/model-config#add-a-custom-model-option). Com ele desativado, o Claude Code pula um modelo listado que a lista integrada já abrange. Um rótulo altera o que o seletor mostra, não qual modelo o Claude Code executa.

Uma allowlist de [`availableModels`](#availablemodels) ainda se aplica a estas linhas. Antes de adicionar um modelo listado à allowlist, leia [Comportamento de mesclagem](https://code.claude.com/docs/pt/model-config.md#merge-behavior): um ID de modelo específico restringe a entrada curinga da sua família. O Claude Code também verifica cada linha em relação à sessão antes de mostrar o seletor:

* **Removida**: uma linha que o Claude Code não consegue atender, como um modelo descontinuado ou um modelo ao qual sua organização não tem acesso
* **Desabilitada**: uma linha que você ainda não pode selecionar, mostrada com o motivo
* **Nenhuma linha restante**: o Claude Code mantém a lista integrada, filtrada pela allowlist como de costume

O Claude Code descarta uma linha que não consegue interpretar e mantém o restante. Consulte [Corrigir um arquivo de configurações com problemas](https://code.claude.com/docs/pt/settings.md#fix-a-broken-settings-file).

### `modelPricing`

Informe os gastos com as tarifas que sua organização paga em vez do preço de tabela. Defina esta chave quando sua organização tiver tarifas contratadas, para que os valores em dólar que os desenvolvedores veem correspondam à sua fatura. O Claude Code aplica as tarifas em `/usage`, na [linha de status](https://code.claude.com/docs/pt/statusline.md), no `total_cost_usd` do Agent SDK, no limite [`--max-budget-usd`](https://code.claude.com/docs/pt/cli-reference) e na métrica e nos eventos de custo do [OpenTelemetry](https://code.claude.com/docs/pt/monitoring-usage.md). Você fornece as tarifas: o Claude Code não as lê do seu contrato nem do Claude Console. Requer Claude Code v2.1.242 ou posterior.

* **Escopo**: [`Managed`](#scopes). Implante a chave por meio de configurações gerenciadas pelo servidor, uma política de MDM, um arquivo `managed-settings.json` ou um [auxiliar de política](https://code.claude.com/docs/pt/managed-settings.md#compute-the-policy-with-a-helper-program). O Claude Code a ignora nas configurações de usuário, de projeto e locais, em `--settings` e, no Windows, no [registro HKCU](https://code.claude.com/docs/pt/managed-settings.md#where-each-mechanism-stores-the-policy) gravável pelo usuário. Com configurações gerenciadas pelo servidor, cada sessão informa custos pelo preço de tabela até que a [busca de configurações](https://code.claude.com/docs/pt/server-managed-settings.md#fetch-and-caching-behavior) daquela sessão tenha confirmado a configuração. Um aplicativo host que incorpora o Claude Code e define [`CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST`](https://code.claude.com/docs/pt/env-vars) pode fornecer sua própria tabela por meio da opção [`managedSettings`](https://code.claude.com/docs/pt/agent-sdk/typescript#options) do SDK, que o Claude Code usa apenas quando nenhuma fonte gerenciada define a chave e apenas no Claude Code v2.1.246 ou posterior.
* **Tipo**: objeto com um `multiplier` opcional e um mapa `overrides` opcional
* **Padrão**: não definido, então o Claude Code informa o preço de tabela, a menos que um aplicativo host forneça uma tabela

Defina apenas `multiplier` para um desconto ou acréscimo fixo, apenas `overrides` para tarifas por modelo, ou ambos.

Este exemplo define tarifas contratadas para o Sonnet 4.6 e depois reduz todos os valores, incluindo a linha do Sonnet, em 15%:

```json managed-settings.json theme={null}
{
  "modelPricing": {
    "multiplier": 0.85,
    "overrides": {
      "claude-sonnet-4-6": {
        "input": 2.4,
        "output": 12,
        "cacheRead": 0.24,
        "cacheWrite": 3
      }
    }
  }
}
```

Defina `multiplier` acima de 1, até 10, para aplicar um acréscimo a todos os valores. Um acréscimo requer Claude Code v2.1.271 ou posterior. Versões anteriores ignoram um `multiplier` acima de 1 com um aviso e mantêm o restante da configuração.

Para os passos, incluindo como confirmar que a configuração foi carregada, consulte [Informar gastos com suas tarifas contratadas](https://code.claude.com/docs/pt/costs.md#report-spend-at-your-contracted-rates).

#### Campos de `modelPricing`

A chave `modelPricing` aceita dois campos:

| Campo | Tipo | O que faz |
| :- | :- | :- |
| `multiplier` | número maior que 0 e no máximo 10 | Ajusta a escala de todo custo que o Claude Code calcula, esteja ou não coberto por uma linha de `overrides`. Abaixo de 1 é um desconto, acima de 1 um acréscimo |
| `overrides` | mapa de ID de modelo para um objeto de tarifas com `input`, `output`, `cacheRead`, `cacheWrite5m` e `cacheWrite1h`, cada um de 0 a 10000 | As tarifas em USD por milhão de tokens para aquele modelo. Consulte [A quais modelos uma linha se aplica](#which-models-a-modelpricing-row-applies-to) |

Cada linha de `overrides` precisa de todas as cinco tarifas, exceto que o `cacheWrite` legado preenche qualquer tarifa de gravação de cache que não esteja definida. Versões anteriores à v2.1.334 exigem `cacheWrite`.

Para definir as [tarifas de prompt longo](https://code.claude.com/docs/pt/model-config.md#haiku-5-5-context-window-and-pricing) do Haiku 5.5, adicione um objeto `longPrompt` à linha dele, contendo `abovePromptTokens: 100000`, `input`, `output`, `cacheRead`, `cacheWrite5m` e `cacheWrite1h`. Requer v2.1.334 ou posterior.

O Claude Code usa as tarifas de uma linha exatamente como você as escreveu, sem adicionar a sobretaxa do modo rápido nem a [tarifa de inferência apenas nos EUA](https://platform.claude.com/docs/en/about-claude/pricing). Se você também definir `multiplier`, o Claude Code o aplica sobre as tarifas da linha. O Claude Code descarta uma linha com uma tarifa que não consegue interpretar, ou um `multiplier` que não consegue interpretar, e mantém o restante; consulte [Corrigir um arquivo de configurações com problemas](https://code.claude.com/docs/pt/settings.md#fix-a-broken-settings-file).

#### A quais modelos uma linha de `modelPricing` se aplica

O Claude Code decide a quais modelos uma linha se aplica com base na chave da linha:

* **O ID de um modelo integrado**: uma chave que o próprio Claude Code usa para um modelo integrado, seja o próprio ID do modelo, como `claude-sonnet-4-6`, ou seu ID no Bedrock, no Agent Platform ou no Foundry. O Claude Code aplica a linha a todos os IDs de snapshot datados e IDs específicos de provedores daquele modelo.
* **Qualquer outra chave**: uma chave que não é o ID de um modelo integrado, como um alias de modelo de gateway. O Claude Code aplica a linha apenas àquele ID. Quando um ID de modelo corresponde exatamente a uma das suas chaves e também se enquadra em uma linha cuja chave é o ID de um modelo integrado, o Claude Code usa a correspondência exata.
* **Um perfil de inferência de aplicativo do Bedrock**: depois que o Claude Code resolve o perfil para o modelo para o qual ele roteia, por meio do seu mapa [`modelOverrides`](#modeloverrides) ou da [consulta `bedrock:GetInferenceProfile`](https://code.claude.com/docs/pt/amazon-bedrock#iam-configuration), o Claude Code aplica a linha daquele modelo ao perfil.

### `modelSettings`

Salve um [nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) para cada modelo que você usa. Requer Claude Code v2.1.251 ou posterior.

Em uma sessão interativa na sua máquina, quando você salva `low`, `medium`, `high` ou `xhigh` como padrão com `/effort` ou com o controle deslizante de esforço do seletor `/model`, o Claude Code grava esse nível aqui sob o modelo que você está usando, então raramente você mesmo edita esta chave. Quando você escolhe um desses níveis no [seletor de modelos da extensão do VS Code](https://code.claude.com/docs/pt/vs-code.md#use-the-prompt-box), o Claude Code o salva aqui da mesma forma. A entrada [`effortLevel`](#effortlevel) lista as sessões em que `/effort` se aplica apenas àquela sessão.

Edite a chave manualmente para alterar ou remover um nível que você salvou.

O `effortLevel` de um modelo aqui tem precedência sobre o [`effortLevel`](#effortlevel) de nível superior no mesmo arquivo de configurações. Entre arquivos, o Claude Code resolve cada modelo separadamente: decide o [arquivo de configurações](https://code.claude.com/docs/pt/settings.md#settings-precedence) de maior precedência que define um `effortLevel` para aquele modelo ou um `effortLevel` de nível superior que [se aplica àquele modelo](#effortlevel), então um `effortLevel` em configurações gerenciadas tem precedência sobre um nível que você salvou nas configurações de usuário. [Ajustar o nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) lista o que mais pode sobrescrever um nível salvo, como `--effort` na inicialização.

Para limitar o esforço de um modelo em vez de definir seu nível, adicione um campo [`maxEffortLevel`](#maxeffortlevel) à entrada daquele modelo. O campo requer Claude Code v2.1.267 ou posterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto que mapeia um nome de modelo para um objeto com qualquer um destes campos:
  * `effortLevel`: um de `"low"`, `"medium"`, `"high"` ou `"xhigh"`
  * [`maxEffortLevel`](#maxeffortlevel): o nível de esforço mais alto com que o modelo pode ser executado
  * `autoCompactWindow`: um número de tokens de `100000` ou mais, ou `"auto"` para a janela ajustada para o modelo. [`/autocompact`](https://code.claude.com/docs/pt/model-config#set-the-auto-compact-window) salva aqui. Para aquele modelo, o valor tem precedência sobre um [`autoCompactWindow`](#autocompactwindow) de nível superior no mesmo arquivo de configurações. Requer Claude Code v2.1.288 ou posterior
* **Padrão**: não definido

O Claude Code grava cada entrada sob o nome canônico do modelo, como `claude-opus-5-5`, e associa à mesma entrada o alias desse modelo, os IDs com sufixo de data, `[1m]` e os IDs específicos de provedores reconhecidos.

Este exemplo mantém o Opus 5.5 em `high` enquanto os outros modelos usam seus próprios níveis salvos ou padrão:

```json settings.json theme={null}
{
  "modelSettings": {
    "claude-opus-5-5": {
      "effortLevel": "high"
    }
  }
}
```

Execute `/effort auto` para limpar o nível salvo para o modelo que você está usando. O Claude Code mantém as outras entradas e qualquer `effortLevel` de nível superior.

### `outputStyle`

Selecione um [estilo de saída](https://code.claude.com/docs/pt/output-styles.md) pelo nome. Um estilo de saída é um conjunto salvo de instruções que altera o papel, o tom e o formato de saída do Claude, como os estilos integrados Explanatory e Learning ou um que você mesmo escreveu.

Se você alterar esta chave durante uma sessão, o Claude usa o novo estilo a partir da sua próxima mensagem. Para saber quanto essa mensagem custa em cache de prompt, consulte [Alterar o estilo de saída](https://code.claude.com/docs/pt/prompt-caching.md#changing-output-style).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, o nome de um estilo de saída [integrado](https://code.claude.com/docs/pt/output-styles.md#built-in-output-styles) ou [personalizado](https://code.claude.com/docs/pt/output-styles.md#create-a-custom-output-style)
* **Padrão**: não definido, então o Claude Code usa o estilo padrão

Este exemplo seleciona o estilo integrado Explanatory, que adiciona insights educacionais entre as tarefas:

```json settings.json theme={null}
{
  "outputStyle": "Explanatory"
}
```

### `promptCacheTtl`

Escolha por quanto tempo o [cache de prompt](https://code.claude.com/docs/pt/prompt-caching.md) mantém a conversa principal. Esta chave se aplica aos seus turnos interativos, `-p` e do Agent SDK, junto com os auxiliares que o Claude Code executa em linha com eles. A duração de uma hora mantém o cache aquecido durante pausas mais longas, e a API [cobra cada gravação de cache a uma tarifa mais alta](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing) do que na duração de cinco minutos. Requer Claude Code v2.1.242 ou posterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"5m"`: o cache dura cinco minutos
  * `"1h"`: o cache dura uma hora
* **Padrão**: não definido, então cada requisição da conversa principal recebe [sua duração padrão](https://code.claude.com/docs/pt/prompt-caching.md#which-ttl-each-request-gets)
* **Substituições por sessão**: [`FORCE_PROMPT_CACHING_5M`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre todo o resto, depois [`CLAUDE_CODE_PROMPT_CACHE_TTL`](https://code.claude.com/docs/pt/env-vars), depois esta chave e, por último, [`ENABLE_PROMPT_CACHING_1H`](https://code.claude.com/docs/pt/env-vars)

Este exemplo mantém a conversa principal na duração de uma hora e deixa os subagentes em cinco minutos:

```json settings.json theme={null}
{
  "promptCacheTtl": "1h",
  "subagentPromptCacheTtl": "5m"
}
```

Para saber quanto custa cada duração, consulte [Duração do cache](https://code.claude.com/docs/pt/prompt-caching.md#cache-lifetime).

### `showThinkingSummaries`

Veja resumos do [pensamento estendido](https://code.claude.com/docs/pt/model-config.md#extended-thinking) do Claude em sessões interativas. Defina esta chave se quiser os resumos completos ao expandir o pensamento com `Ctrl+O`. Quando não definida ou `false`, a API da Anthropic oculta os blocos de pensamento e o Claude Code mostra um stub recolhido.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: você vê os resumos completos de pensamento ao expandir o pensamento com `Ctrl+O`
  * `false`: a API da Anthropic oculta os blocos de pensamento e o Claude Code mostra um stub recolhido
* **Padrão**: `false`

```json settings.json theme={null}
{
  "showThinkingSummaries": true
}
```

A ocultação altera apenas o que você vê, não o que o modelo gera. Para reduzir o gasto com pensamento, [reduza o orçamento ou desative o pensamento](https://code.claude.com/docs/pt/model-config.md#extended-thinking).

### `subagentPromptCacheTtl`

Escolha por quanto tempo o [cache de prompt](https://code.claude.com/docs/pt/prompt-caching.md) mantém as requisições que o Claude Code faz fora da conversa principal. Esta chave se aplica a [subagentes](https://code.claude.com/docs/pt/sub-agents.md), [fluxos de trabalho](https://code.claude.com/docs/pt/workflows.md) e às próprias requisições em segundo plano e auxiliares do Claude Code, como compactação e títulos de sessão. A duração de uma hora mantém o cache aquecido durante pausas mais longas, e a API [cobra cada gravação de cache a uma tarifa mais alta](https://platform.claude.com/docs/en/build-with-claude/prompt-caching#pricing) do que na duração de cinco minutos. Requer Claude Code v2.1.242 ou posterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"5m"`: o cache dura cinco minutos
  * `"1h"`: o cache dura uma hora
* **Padrão**: não definido, então cada uma dessas requisições recebe [sua duração padrão](https://code.claude.com/docs/pt/prompt-caching.md#which-ttl-each-request-gets)
* **Substituições por sessão**: [`FORCE_PROMPT_CACHING_5M`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre todo o resto, depois [`CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL`](https://code.claude.com/docs/pt/env-vars), depois esta chave, depois [`ENABLE_PROMPT_CACHING_1H`](https://code.claude.com/docs/pt/env-vars), que solicita a duração de uma hora em todas as requisições. Para saber onde se posiciona o valor no frontmatter do próprio subagente, consulte [Escolher o TTL você mesmo](https://code.claude.com/docs/pt/prompt-caching.md#choose-the-ttl-yourself)

Este exemplo dá aos subagentes e às outras requisições fora da conversa principal a duração de uma hora:

```json settings.json theme={null}
{
  "subagentPromptCacheTtl": "1h"
}
```

Esta chave abrange as requisições que [`promptCacheTtl`](#promptcachettl) não abrange, então defina ambas para escolher uma duração para todas as requisições que o Claude Code faz. Para saber como o cache de um subagente difere do da conversa principal, consulte [Subagentes e o cache](https://code.claude.com/docs/pt/prompt-caching.md#subagents-and-the-cache).

### `switchModelsOnFlag`

Escolha o que acontece quando um [classificador de segurança sinaliza uma requisição](https://code.claude.com/docs/pt/model-config.md#automatic-model-fallback): mudar para o modelo de fallback e continuar, ou pausar para que você possa escolher entre mudar e editar o prompt.

* **Escopo**: [`Any file`](#scopes). Aparece em `/config` como **Switch models when a message is flagged**, com as opções **Switch automatically** e **Ask each time**.
* **Tipo**: Boolean
  * `true`: o Claude Code muda para o modelo de fallback e continua
  * `false`: em uma sessão interativa, o Claude Code pausa para que você possa escolher entre mudar e editar o prompt; onde nenhuma caixa de diálogo pode ser exibida, como em uma execução `-p`, a requisição sinalizada termina com um erro
* **Padrão**: não definido. O Claude Code muda automaticamente, embora possa [perguntar primeiro](https://code.claude.com/docs/pt/model-config.md#ask-before-switching) em uma sessão interativa

```json settings.json theme={null}
{
  "switchModelsOnFlag": false
}
```

Consulte [Perguntar antes de mudar](https://code.claude.com/docs/pt/model-config.md#ask-before-switching).

### `ultracode`

Inicie sessões com o [ultracode](https://code.claude.com/docs/pt/workflows.md#let-claude-decide-with-ultracode) ativado. Com ele ativado, o Claude planeja um fluxo de trabalho para cada tarefa substancial em vez de esperar que você peça. O Claude planeja fluxos de trabalho apenas quando os [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md) estão habilitados para você e seu modelo suporta o esforço `xhigh`. A chave não altera o nível de esforço da sessão: o ultracode é executado no nível que a sessão usa. O Claude Code lê esta chave, mas nunca a grava: `/effort ultracode` ativa o ultracode apenas para a sessão atual.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: as sessões começam com o ultracode ativado quando os fluxos de trabalho dinâmicos estão habilitados para você e seu modelo suporta `xhigh`
  * `false`: as sessões começam com o ultracode desativado
* **Padrão**: não definido, então o ultracode fica desativado
* **Substituições por sessão**: `/effort ultracode` ativa o ultracode para uma sessão sem esta chave, e `/effort ultracode off` o desativa para uma sessão quando esta chave é `true`. A flag `--effort ultracode` também o ativa para uma sessão, com esforço `xhigh`

```json settings.json theme={null}
{
  "ultracode": true
}
```

O nível de esforço da sessão vem de [`effortLevel`](#effortlevel), [`modelSettings`](#modelsettings) e das outras [fontes de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level), e um [limite de esforço](https://code.claude.com/docs/pt/model-config.md#organization-effort-limits) como [`maxEffortLevel`](#maxeffortlevel) reduz esse nível sem desativar o ultracode. Isso e a forma `/effort ultracode off` requerem Claude Code v2.1.284 ou posterior. Antes da v2.1.284, `ultracode: true` executava a sessão com esforço `xhigh`, e um limite de esforço abaixo de `xhigh` mantinha o ultracode desativado. Uma requisição de controle `apply_flag_settings` do Agent SDK também aceita a chave.

## Configurações de permissão

Decida o que Claude pode fazer sem perguntar, o modo de permissão padrão para novas sessões e o que o classificador do modo auto permite. Para a sintaxe de regras e o modelo de permissão, consulte [Configurar permissões](https://code.claude.com/docs/pt/permissions.md).

### `allowManagedPermissionRulesOnly`

Limite quais regras de permissão se aplicam a partir dos arquivos de usuário, de projeto, locais e de `--settings` e a partir de `--allowedTools`. A chave abrange regras allow, ask e deny, portanto mova aquelas das quais você depende para as configurações gerenciadas.

Quando o sandbox está ativado, as regras allow de `Edit` e `WebFetch(domain:...)` de um desenvolvedor nesses arquivos ainda podem ampliar onde os comandos de shell podem gravar e a que podem se conectar. Para as configurações que você pode bloquear, consulte [Limitar quais configurações do sandbox os desenvolvedores podem alterar](https://code.claude.com/docs/pt/sandbox-admin-config.md#keep-developers-from-widening-the-policy).

Quando [configurações pai de um host de incorporação](https://code.claude.com/docs/pt/managed-settings.md#let-an-embedding-host-add-policy) se aplicam, Claude Code as trata como parte da camada gerenciada. Ele descarta suas regras `allow` e `additionalDirectories`, e mantém suas regras `deny` e `ask` exceto regras `Read` e `Edit` cujo padrão começa com `!`. Um host não pode esculpir caminhos fora das regras gerenciadas com uma regra `!`, independentemente de você definir esta chave.

As regras `--disallowedTools` e as regras `deny` e `ask` da sessão atual ainda se aplicam, inclusive após Claude Code recarregar as configurações no meio da sessão. Elas apenas restringem, portanto não podem ampliar o que as regras gerenciadas concedem. Antes da v2.1.257, Claude Code descartava essas regras de linha de comando e de sessão no primeiro recarregamento de configurações.

Para o que um padrão `!` em uma regra `--disallowedTools` ou de sessão pode esculpir, consulte [Regras Read e Edit](https://code.claude.com/docs/pt/permissions.md#read-and-edit).

Quando você define esta chave, Claude Code v2.1.282 ou posterior também ignora o frontmatter [`allowed-tools`](https://code.claude.com/docs/pt/skills#pre-approve-tools-for-a-skill) em skills e arquivos `.claude/commands/` destas fontes:

* O diretório `.claude/` de um repositório
* Seus diretórios `~/.claude/skills/` e `~/.claude/commands/`, incluindo [skills sincronizadas do claude.ai](https://code.claude.com/docs/pt/skills.md#where-synced-skills-load)
* Um diretório `--add-dir`
* [Plugins declarados com um manifesto `.claude-plugin`](https://code.claude.com/docs/pt/plugins/loading#plugins-shared-through-a-repository) dentro de `~/.claude/skills/` ou do `.claude/skills/` do projeto
* Plugins instalados de um marketplace ou sincronizados do claude.ai, exceto [fontes isentas](https://code.claude.com/docs/pt/plugins/org.md#exempt-plugins-from-managed-only-rules). Requer Claude Code v2.1.284 ou posterior
* Plugins carregados para apenas uma sessão, cujos ids terminam em [`@inline`](https://code.claude.com/docs/pt/plugins/loading#find-where-a-plugin-came-from), quando todas estas condições se aplicam:
  * A sessão é uma [sessão Code](https://code.claude.com/docs/pt/desktop.md#environment-configuration) ou [sessão Cowork](https://code.claude.com/docs/pt/managed-settings.md#where-and-when-a-policy-applies) para a qual o próprio aplicativo Claude Desktop inicia Claude Code, e não uma sessão na nuvem
  * Suas configurações gerenciadas definem a chave, não apenas as [configurações pai](https://code.claude.com/docs/pt/managed-settings.md#let-an-embedding-host-add-policy) de um host de incorporação
  * A sessão executa Claude Code v2.1.305 ou posterior

As skills de configurações gerenciadas e as skills incluídas mantêm seu `allowed-tools`. Plugins `@inline` fora dessas sessões do Desktop também mantêm o seu, exceto um chamado [`anthropic-skills`](https://code.claude.com/docs/pt/skills#names-reserved-for-synced-skills). O `disallowed-tools` de uma skill ainda se aplica. Para o que um desenvolvedor vê quando Claude Code ignora o campo, consulte [Quando apenas regras de permissão gerenciadas se aplicam](https://code.claude.com/docs/pt/skills.md#when-only-managed-permission-rules-apply).

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code limita quais regras de permissão de arquivos de usuário, projeto, local e `--settings` se aplicam
  * `false`: Claude Code aplica regras de permissão de arquivos de usuário, projeto, local e `--settings` além das gerenciadas
* **Padrão**: não definido, portanto Claude Code aplica regras de permissão de configurações de usuário, projeto e local e de `--settings`, além das gerenciadas

```json managed-settings.json theme={null}
{
  "allowManagedPermissionRulesOnly": true
}
```

Esta chave não bloqueia a allowlist de servidores MCP; para isso, defina [`allowManagedMcpServersOnly`](#allowmanagedmcpserversonly). Consulte [Configurações apenas gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#managed-only-settings).

### `autoMode`

Adicione suas próprias regras ao que o classificador do [modo auto](https://code.claude.com/docs/pt/permission-modes.md#eliminate-prompts-with-auto-mode) bloqueia e permite. Use-o para informar ao classificador quais repositórios, buckets e domínios sua organização confia, para que ele pare de bloquear operações internas rotineiras. O classificador tem [regras allow e deny integradas](https://code.claude.com/docs/pt/auto-mode-config.md#inspect-the-defaults-and-your-effective-config). Inclua a string literal `"$defaults"` em cada array que você definir, para que suas regras se somem às integradas. Se você a deixar de fora, suas regras [podem substituí-las](https://code.claude.com/docs/pt/auto-mode-config.md#override-the-block-and-allow-rules).

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: objeto com arrays `environment`, `allow`, `soft_deny` e `hard_deny` de regras em prosa, mais o Booleano [`classifyAllShell`](#automode-classifyallshell)
* **Padrão**: não definido, portanto o classificador usa apenas suas [regras integradas](https://code.claude.com/docs/pt/auto-mode-config.md#inspect-the-defaults-and-your-effective-config)

Este exemplo mantém as regras `soft_deny` integradas e adiciona uma mais que bloqueia `terraform apply`:

```json settings.json theme={null}
{
  "autoMode": {
    "soft_deny": ["$defaults", "Never run terraform apply"]
  }
}
```

Quando mais de um desses arquivos define o mesmo array, Claude Code concatena as entradas. Para o formato de regra e como cada array é aplicado, consulte [Configurar modo auto](https://code.claude.com/docs/pt/auto-mode-config.md).

### `autoMode.classifyAllShell`

Envie cada comando Bash e PowerShell através do classificador do modo auto enquanto o modo auto está ativo. Por padrão, o modo auto suspende apenas regras allow que poderiam executar código arbitrário: regras de ferramenta inteira e curinga como `Bash(*)`, e prefixos de interpretador ou wrapper de shell como `Bash(python *)`. Um comando ao qual qualquer outra regra allow corresponde, como `Bash(npm test)`, pula o classificador a menos que ele carregue [domínios permitidos por comando](https://code.claude.com/docs/pt/sandboxing.md#per-command-allowed-domains-in-auto-mode). Quando pula, um argumento destrutivo que o prefixo da regra não antecipou pode passar despercebido. Definir esta chave suspende cada regra allow de shell para a sessão para que o classificador veja cada comando. Requer Claude Code v2.1.193 ou posterior.

* **Escopo**: [`User or managed`](#scopes). Lida onde quer que [`autoMode`](#automode) seja lido.
* **Tipo**: Booleano
  * `true`: enquanto o modo auto está ativo, Claude Code envia cada comando Bash e PowerShell através do classificador e suspende suas regras allow de shell; fora do modo auto as regras ainda se aplicam
  * `false`: o modo auto suspende apenas regras allow que poderiam executar código arbitrário, como `Bash(*)` e `Bash(python *)`; um comando ao qual qualquer outra regra allow corresponde pula o classificador a menos que ele carregue [domínios permitidos por comando](https://code.claude.com/docs/pt/sandboxing.md#per-command-allowed-domains-in-auto-mode), e todos os outros comandos de shell passam por ele
* **Padrão**: `false`

```json settings.json theme={null}
{
  "autoMode": {
    "classifyAllShell": true
  }
}
```

Esta chave funciona de forma diferente em uma sessão do Code Mode. Consulte [Suspender regras allow do shell](https://code.claude.com/docs/pt/auto-mode-config.md#route-all-shell-commands-through-the-classifier).

### `disableAutoMode`

Remova o [modo auto](https://code.claude.com/docs/pt/permission-modes.md#eliminate-prompts-with-auto-mode) do ciclo `Shift+Tab`. Qualquer sessão que de outra forma [começaria no modo auto](https://code.claude.com/docs/pt/permission-modes.md#which-mode-a-session-starts-in), seja de `--permission-mode auto`, um arquivo de configurações ou o padrão integrado, começa em `default` em vez disso. Administradores definem esta chave em configurações gerenciadas para impedir que desenvolvedores em sua organização usem o modo auto.

* **Escopo**: [`Any file`](#scopes). Mais útil em [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md), onde os usuários não podem substituí-lo. Também aceito sob `permissions` como `permissions.disableAutoMode`.
* **Tipo**: a string `"disable"`
* **Padrão**: não definido

```json settings.json theme={null}
{
  "disableAutoMode": "disable"
}
```

### `permissions`

Controle quais ferramentas Claude pode usar sem perguntar, quais solicitam confirmação e quais são bloqueadas. Também defina o [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md) padrão para novas sessões. Cada chave `permissions.*` abaixo se aninha sob este objeto.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto com chaves como `allow`, `ask`, `deny`, `additionalDirectories`, `blockReadsOutsideWorkingDirectories`, `blockWritesOutsideWorkingDirectories`, `defaultMode`, `denyInsteadOfPrompting`, `disableBypassPermissionsMode` e `disableAutoMode`
* **Padrão**: não definido

Este exemplo aprova comandos `npm run` sem perguntar, solicita antes de `git push`, bloqueia leituras de `.env` e inicia sessões em `acceptEdits`:

```json settings.json theme={null}
{
  "permissions": {
    "allow": ["Bash(npm run *)"],
    "ask": ["Bash(git push *)"],
    "deny": ["Read(./.env)"],
    "defaultMode": "acceptEdits"
  }
}
```

Os três arrays de regras compartilham uma sintaxe; consulte [Sintaxe de regra de permissão](#permission-rule-syntax) sob `permissions.allow`. Para como as regras de permissão de diferentes arquivos se combinam, consulte [como as regras de permissão se mesclam entre escopos](https://code.claude.com/docs/pt/permissions.md#settings-precedence); para como as chaves de configurações em geral se combinam, consulte [Precedência de configurações](https://code.claude.com/docs/pt/settings.md#settings-precedence) no guia de configurações.

### `useAutoModeDuringPlan`

Escolha se Claude Code usa o classificador do modo auto para revisar comandos de shell no modo de planejamento. Aparece em `/config` como **Use auto mode during plan**.

* **Escopo**: [`User, local, or managed`](#scopes).
  * Um `false` nas configurações gerenciadas ou em `--settings` desativa a revisão do classificador
  * Um `false` em um arquivo de usuário ou local também pode desativá-la, a menos que você deixe esse arquivo de fora com uma opção como [`--setting-sources`](https://code.claude.com/docs/pt/cli-reference#cli-flags). Ignorar um arquivo deixado de fora requer Claude Code v2.1.314 ou posterior
  * [Sessões na nuvem](https://code.claude.com/docs/pt/settings.md#settings-in-cloud-sessions) podem ignorar um `false` em um arquivo de usuário ou local
* **Tipo**: Booleano
  * `true`: o mesmo que não definido; quando o modo auto está disponível, o classificador [pode revisar comandos de shell durante o planejamento](https://code.claude.com/docs/pt/permission-modes.md#analyze-before-you-edit-with-plan-mode)
  * `false`: você obtém um prompt de permissão para cada comando fora do conjunto integrado somente leitura
* **Padrão**: `true`

```json settings.json theme={null}
{
  "useAutoModeDuringPlan": false
}
```

### `permissions.allow`

Liste os usos de ferramentas que Claude Code aprova sem perguntar a você. Em uma regra MCP, `*` pode aparecer apenas no nome da ferramenta após o prefixo `mcp__<server>__`, como `mcp__github__get_*`; não pode aparecer no nome do servidor.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings de regra de permissão
* **Padrão**: não definido
* **Substituições por sessão**: `--allowedTools` adiciona regras allow para uma sessão, e uma regra deny de qualquer arquivo de configurações ainda bloqueia uma ferramenta que ela nomeia

Este exemplo permite que Claude Code leia seu `.zshrc` sem perguntar:

```json settings.json theme={null}
{
  "permissions": {
    "allow": ["Read(~/.zshrc)"]
  }
}
```

Claude Code aplica regras `allow` do `.claude/settings.json` de um projeto apenas depois que você aceita o [diálogo de confiança do workspace](https://code.claude.com/docs/pt/permissions.md#project-allow-rules-and-workspace-trust) para essa pasta.

#### Sintaxe de regra de permissão

As regras de permissão seguem o formato `Tool` ou `Tool(specifier)`. Claude Code avalia as regras `deny` primeiro, depois `ask`, depois `allow`, e a primeira correspondência decide independentemente de quão específica cada regra é; consulte a [ordem de avaliação de regra de permissão](https://code.claude.com/docs/pt/permissions.md#manage-permissions).

Cada linha mostra uma forma de regra e o que ela corresponde.

| Regra | O que ela corresponde |
| :- | :- |
| `Bash` | Cada comando Bash |
| `Bash(npm run *)` | Comandos começando com `npm run` |
| `Read(./.env)` | Leituras do arquivo `.env` |
| `WebFetch(domain:example.com)` | Requisições de busca para example.com |

Para a sintaxe de regra completa, incluindo comportamento de curinga, padrões específicos de ferramenta para Read, Edit, WebFetch, MCP e regras de Agent, e as limitações de segurança de padrões Bash, consulte [Sintaxe de regra de permissão](https://code.claude.com/docs/pt/permissions.md#permission-rule-syntax).

### `permissions.ask`

Liste os usos de ferramentas que solicitam sua confirmação mesmo em um modo de permissão que de outra forma os aprovaria, como `acceptEdits` ou `bypassPermissions`. No modo `dontAsk`, Claude Code nega um uso de ferramenta correspondente em vez de solicitar.

Um uso de ferramenta correspondente ainda pode ser executado sem sua aprovação se um [hook `PermissionRequest`](https://code.claude.com/docs/pt/hooks#permissionrequest) ou um [mod](https://code.claude.com/docs/pt/plugins/mods/overview.md#what-a-mod-can-reach) o permitir. Com a [aprovação automática do sandbox](https://code.claude.com/docs/pt/permissions.md#how-permissions-interact-with-sandboxing), comandos em sandbox podem pular uma regra ask `Bash` sem especificador.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings de regra de permissão
* **Padrão**: não definido

```json settings.json theme={null}
{
  "permissions": {
    "ask": ["Bash(git push *)"]
  }
}
```

### `permissions.deny`

Liste os usos de ferramentas que Claude Code bloqueia. Use-o para arquivos que contêm chaves de API, segredos ou valores de ambiente: Claude Code exclui arquivos correspondentes da descoberta de arquivos e resultados de pesquisa, nega leituras deles e bloqueia as [ferramentas Edit e Write](https://code.claude.com/docs/pt/permissions.md#read-and-edit) nos caminhos correspondentes.

As regras deny Read e Edit se aplicam às ferramentas de arquivo integradas de Claude e a [alguns comandos Bash](https://code.claude.com/docs/pt/permissions.md#what-read-and-edit-rules-cover), como `cat .env`. Outros comandos ainda podem acessar os arquivos correspondentes, a menos que o sandbox os bloqueie. Entre eles estão um script que abre arquivos por conta própria e um comando que lê arquivos sem nomeá-los, como `grep -r pattern .`. Para aplicação em nível de SO, [ative o sandbox](https://code.claude.com/docs/pt/sandboxing.md).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings de regra de permissão
* **Padrão**: não definido
* **Substituições por sessão**: `--disallowedTools` adiciona regras deny para uma sessão ao lado desta chave

Este exemplo nega leituras de arquivos `.env`, o diretório `secrets` e um arquivo de credenciais, e bloqueia comandos `curl`:

```json settings.json theme={null}
{
  "permissions": {
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)",
      "Read(./secrets/**)",
      "Read(./config/credentials.json)",
      "Bash(curl *)"
    ]
  }
}
```

Os nomes de ferramentas aceitam padrões glob, portanto `"*"` nega cada ferramenta e `"mcp__*"` nega cada ferramenta MCP. Claude Code ignora uma regra deny para a ferramenta [`EndConversation`](https://code.claude.com/docs/pt/tools-reference#endconversation-tool-behavior) enquanto qualquer outra ferramenta ainda estiver disponível para Claude. Uma regra deny `Bash` corresponde ao comando como Claude o escreve, portanto `Bash(curl *)` não para `/usr/bin/curl` ou `sh -c 'curl …'`; consulte [o que uma regra Bash não corresponde](https://code.claude.com/docs/pt/permissions.md#bash-rule-limits). Esta chave substitui a configuração `ignorePatterns` descontinuada.

### `permissions.additionalDirectories`

Dê a Claude acesso a arquivos em diretórios fora do que você começou, como [diretórios de trabalho](https://code.claude.com/docs/pt/permissions.md#working-directories) adicionais. A maioria da configuração `.claude/` [não é descoberta](https://code.claude.com/docs/pt/permissions.md#additional-directories-grant-file-access-not-configuration) desses diretórios.

* **Escopo**: [`Any file`](#scopes), com [limites no acesso de gravação do sandbox](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox) que as entradas de projeto e local concedem
* **Tipo**: array de caminhos de diretório
* **Padrão**: não definido
* **Substituições por sessão**: `--add-dir` e `/add-dir` adicionam diretórios para uma sessão ao lado desta chave

```json settings.json theme={null}
{
  "permissions": {
    "additionalDirectories": ["../docs/"]
  }
}
```

Como as regras `allow`, as entradas no `.claude/settings.json` de um projeto entram em vigor apenas depois que você aceita o [diálogo de confiança do workspace](https://code.claude.com/docs/pt/permissions.md#project-allow-rules-and-workspace-trust) para essa pasta.

### `permissions.blockReadsOutsideWorkingDirectories`

Faça as ferramentas de arquivo de Claude recusarem leituras fora dos [diretórios de trabalho](https://code.claude.com/docs/pt/permissions.md#working-directories) em cada modo de permissão, incluindo `bypassPermissions`. Claude Code nega chamadas `Read`, `Grep`, `Glob` e `LSP` nesses caminhos e diz a Claude para pedir que você adicione o diretório com `/add-dir`. Arquivos que Claude Code em si precisa permanecem legíveis, como suas skills, plugins, regras, agentes, comandos e o arquivo de memória `CLAUDE.md` sob `~/.claude/`. Requer Claude Code v2.1.257 ou posterior.

Claude Code não recusa comandos de shell da mesma forma:

* [Ações que nenhum modo aprova automaticamente](https://code.claude.com/docs/pt/permission-modes.md#actions-no-mode-auto-approves) cobre quando um comando de shell que lê tal caminho solicita a você
* [Comandos em sandbox sob o bloqueio](#sandboxed-commands-under-the-block) cobre o que um comando em sandbox pode ler

Um comando Bash que o analisador de shell não consegue rastrear, como um que muda de diretório mais de uma vez ou executa um subshell, aciona um prompt de permissão mesmo no modo `bypassPermissions`. Isso inclui comandos que nomeiam apenas caminhos dentro dos seus diretórios de trabalho. Este prompt de permissão não se aplica quando o comando é executado no [sandbox](https://code.claude.com/docs/pt/sandboxing.md) e o sandbox aplica o bloqueio.

No modo auto ou no modo de planejamento em uma conexão direta com a API da Anthropic, o [classificador do modo auto](https://code.claude.com/docs/pt/permission-modes.md#how-the-classifier-evaluates-actions) pode revisar [comandos de shell que de outra forma solicitariam a você](https://code.claude.com/docs/pt/permission-modes.md#actions-no-mode-auto-approves).

* **Escopo**: [`Any file`](#scopes). Um `true` em qualquer arquivo se aplica, portanto um repositório pode ativar o bloqueio para si mesmo, mas não pode levantar o seu.
* **Tipo**: Booleano
  * `true`: as ferramentas de arquivo de Claude recusam leituras fora dos diretórios de trabalho
  * `false`: o mesmo que não definido; o bloqueio ainda se aplica se outro arquivo definir `true`
* **Padrão**: não definido, portanto leituras fora dos diretórios de trabalho seguem seu [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md)

```json settings.json theme={null}
{
  "permissions": {
    "blockReadsOutsideWorkingDirectories": true
  }
}
```

Para levantar o bloqueio, remova a chave de cada arquivo de configurações que a define e depois reinicie cada sessão em execução.

Diretórios que você adiciona com `--add-dir`, `/add-dir` ou `additionalDirectories` em suas configurações de usuário ou gerenciadas contam como diretórios de trabalho para o bloqueio. Diretórios adicionados apenas em configurações de repositório não contam: aqueles em `.claude/settings.json` e aqueles em `.claude/settings.local.json` a menos que git relate esse arquivo como não rastreado. Em um diretório que não é um repositório git, ou quando git rastreia o arquivo, Claude Code trata `.claude/settings.local.json` como configurações de repositório, portanto coloque diretórios que você quer manter legíveis em suas configurações de usuário em vez disso.

Quando [`autoMemoryDirectory`](#automemorydirectory) vem do `.claude/settings.json` do projeto, ou de um `.claude/settings.local.json` [tratado como fornecido pelo repositório](https://code.claude.com/docs/pt/permissions.md#when-your-local-settings-file-needs-trust), Claude Code não carrega nenhuma [memória automática](https://code.claude.com/docs/pt/memory.md#storage-location) desse diretório e não salva nenhuma nele.

#### Comandos em sandbox sob o bloqueio

Quando [sandboxing](https://code.claude.com/docs/pt/sandboxing.md) está ativado, o bloqueio também cobre comandos em sandbox. Claude Code nega a eles acesso de leitura ao seu diretório pessoal e às outras raízes que contêm arquivos de usuário: `/Users`, `/home`, `/root`, `/Volumes`, `/mnt`, `/media`, `/run/media` e `/srv`. Ele então reabre os diretórios de trabalho, [worktrees](https://code.claude.com/docs/pt/worktrees.md) que Claude Code cria na sessão, o diretório temporário da sessão e as partes de `~/.claude` que os comandos precisam, como skills e plugins. Enquanto o bloqueio está em vigor, entradas `allowRead` e `allowWrite` de configurações de repositório não contam.

Quando o diretório de trabalho da sessão é um [git worktree](https://code.claude.com/docs/pt/worktrees.md) vinculado, incluindo um que Claude Code entrou no meio da sessão, o diretório `.git` comum do repositório permanece legível e gravável para comandos em sandbox, para que o git continue funcionando lá.

Nestes casos o bloqueio não alcança comandos em sandbox, enquanto as ferramentas de arquivo de Claude continuam aplicando-o:

* O isolamento do sistema de arquivos está desativado através de [`sandbox.filesystem.disabled`](#sandbox-filesystem-disabled)
* [`allowManagedReadPathsOnly`](#sandbox-filesystem-allowmanagedreadpathsonly) está definido
* O caminho do diretório em que você iniciou Claude Code contém um caractere glob como `*`, `?` ou `[`

Sob o bloqueio, Claude Code reabre seus arquivos de configuração git global para comandos em sandbox para que `git` mantenha sua identidade e configurações:

* `~/.gitconfig`
* Os arquivos `config`, `ignore` e `attributes` sob `$XDG_CONFIG_HOME/git`, que padrão para `~/.config/git`
* Arquivos que sua configuração git global nomeia através de `[include]`, `[includeIf]`, `core.excludesFile` ou `core.attributesFile`

Claude Code julga cada arquivo separadamente. Quando um arquivo fica onde um comando em sandbox pode escrever, diretamente ou através de um symlink, Claude Code não reabre os arquivos que ele nomeia.

No Linux e WSL2, um arquivo de configuração que é um symlink pode permanecer ilegível em seu próprio caminho, e `git` então é executado sem ele. `~/.git-credentials` e `$XDG_CONFIG_HOME/git/credentials` permanecem bloqueados.

Se um arquivo reaberto contém um segredo, como um token `http.extraHeader`, adicione seu caminho a [`sandbox.filesystem.denyRead`](#sandbox-filesystem-denyread). Uma entrada `denyRead` que cobre um arquivo sempre tem precedência sobre esta reabertura.

### `permissions.blockWritesOutsideWorkingDirectories`

Faça as ferramentas `Write`, `Edit` e `NotebookEdit` recusarem caminhos fora dos seus [diretórios de trabalho](https://code.claude.com/docs/pt/permissions.md#working-directories) em cada modo de permissão, incluindo `bypassPermissions`, exceto [alguns dos próprios arquivos de Claude Code](#what-the-write-block-refuses-and-what-stays-writable). A chave não limita comandos de shell, ferramentas MCP ou os programas que os hooks executam. Para limitar onde os comandos de shell gravam, ative o [sandboxing](https://code.claude.com/docs/pt/sandboxing.md). Requer Claude Code v2.1.314 ou posterior.

Depois que a chave é ativada, Claude Code também remove as ferramentas `EnterWorktree` e `ExitWorktree` ou recusa chamadas a elas. Para continuar trabalhando em worktrees, siga [Claude não tem a ferramenta `EnterWorktree`](https://code.claude.com/docs/pt/worktrees#claude-has-no-enterworktree-tool).

* **Escopo**: [`Any file`](#scopes). Um `true` em qualquer arquivo que a sessão carrega se aplica, portanto um repositório pode ativar o bloqueio para si mesmo, mas não pode levantar o seu. Em uma [sessão na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md), Claude Code pode não aplicar a chave, porque as ferramentas de arquivo são executadas em um contêiner que é ele próprio o limite.
* **Tipo**: Booleano
  * `true`: ativa o bloqueio
  * `false`: o mesmo que não definido; o bloqueio ainda se aplica se outro arquivo definir `true`
* **Padrão**: não definido, portanto gravações fora dos diretórios de trabalho seguem seu [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md). O bloqueio também fica ativo enquanto Claude Code não consegue ler o objeto `permissions` nas suas [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#keys-that-fail-closed).

```json settings.json theme={null}
{
  "permissions": {
    "blockWritesOutsideWorkingDirectories": true
  }
}
```

Para testar o bloqueio, peça a Claude para usar a ferramenta Write para criar um arquivo fora dos seus diretórios de trabalho, como `~/block-test.txt` se o seu diretório pessoal não for um deles. Claude Code recusa a chamada, e a recusa informa que a [configuração bloqueia gravações fora dos diretórios de trabalho](https://code.claude.com/docs/pt/errors.md#setting-blocks-writes-outside-the-working-directories).

Para levantar o bloqueio, remova a chave de cada arquivo de configurações que a define e depois reinicie Claude Code.

#### O que o bloqueio de gravação recusa e o que permanece gravável

Alguns dos próprios arquivos de Claude Code permanecem graváveis, como arquivos de plano, o [bloco de notas](https://code.claude.com/docs/pt/claude-directory.md#session-scratchpad-directory), o diretório `tmp` de uma [sessão em segundo plano](https://code.claude.com/docs/pt/agent-view.md) e arquivos `.md` na [memória automática](https://code.claude.com/docs/pt/memory.md#storage-location) deste projeto.

Além dos seus próprios arquivos fora dos diretórios de trabalho, o bloqueio recusa gravações em:

* **Arquivos de configurações do Claude Code**: Claude Code [recusa essas gravações](https://code.claude.com/docs/pt/errors.md#writes-to-claude-code-settings-files-are-blocked) também dentro dos diretórios de trabalho, porque um arquivo de configurações pode levantar o bloqueio. Edite os arquivos de configurações você mesmo.
* **Um diretório que apenas as configurações de repositório adicionam**: um que [`additionalDirectories`](#permissions-additionaldirectories) lista apenas em `.claude/settings.json`, ou em `.claude/settings.local.json` a menos que git relate esse arquivo como não rastreado
* **O worktree de um subagente**: as edições de arquivo de um subagente [`isolation: worktree`](https://code.claude.com/docs/pt/worktrees#isolate-subagents-with-worktrees) são recusadas quando o seu worktree fica fora dos diretórios de trabalho
* **Memória automática em um diretório que o repositório escolheu**: um diretório que [`autoMemoryDirectory`](#automemorydirectory) nomeia nas configurações de repositório

Os arquivos de configurações permanecem recusados independentemente do que você adicionar. Para permitir uma gravação em qualquer um dos outros casos, [adicione um diretório de trabalho](#let-one-directory-through-the-read-or-write-block). `/add-dir` precisa de um diretório que exista, portanto nomeie o diretório `.claude/worktrees` na raiz do repositório para worktrees de subagentes.

#### Permitir um diretório através do bloqueio de leitura ou gravação

Para permitir que Claude alcance um diretório fora do projeto enquanto `blockReadsOutsideWorkingDirectories` ou `blockWritesOutsideWorkingDirectories` é `true`, adicione-o como diretório de trabalho. Execute `/add-dir <directory>` na sessão, passe `--add-dir <directory>` ao iniciar Claude Code ou liste-o em `additionalDirectories` nas suas configurações de usuário ou gerenciadas. Nenhuma [regra allow](https://code.claude.com/docs/pt/permissions.md#read-and-edit) deixa as ferramentas de arquivo de Claude passarem por nenhum dos bloqueios.

### `permissions.defaultMode`

Defina o [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md) padrão para novas sessões. Quando você o deixa não definido, aplica-se o [padrão integrado](https://code.claude.com/docs/pt/permission-modes.md#which-mode-a-session-starts-in) para sua superfície.

* **Escopo**: [`Any file`](#scopes). `auto` e `bypassPermissions` não entram em vigor a partir de configurações de projeto ou local, portanto defina-os em `~/.claude/settings.json` em vez disso. Antes da v2.1.257, `bypassPermissions` entrava em vigor a partir de qualquer arquivo. Para conversas que a extensão VS Code inicia, Claude Code lê apenas valores de usuário, gerenciados e `--settings`.
* **Tipo**: string, uma de:
  * `"default"`: Claude Code executa leituras de arquivos dentro dos seus diretórios de trabalho e [algumas outras ações](https://code.claude.com/docs/pt/permission-modes.md#available-modes) sem perguntar
  * `"acceptEdits"`: Claude Code também executa edições de arquivo e comandos comuns do sistema de arquivos como `mkdir` e `mv` sem perguntar
  * `"plan"`: Claude Code lê e planeja; consulte [modo de planejamento](https://code.claude.com/docs/pt/permission-modes.md#analyze-before-you-edit-with-plan-mode) para saber o que é executado durante o planejamento
  * `"auto"`: Claude Code executa sem prompts rotineiros; antes de ações como comandos de shell e requisições de rede serem executadas, um classificador em segundo plano verifica se elas se alinham com sua solicitação
  * `"dontAsk"`: Claude Code nega automaticamente cada chamada que de outra forma solicitaria, embora um [mod](https://code.claude.com/docs/pt/plugins/mods/overview.md) que você instalou ainda possa aprovar [algumas dessas chamadas](https://code.claude.com/docs/pt/permissions.md#precedence-among-rules-hooks-and-mods). Leituras de arquivos dentro dos seus diretórios de trabalho, outras ações que não precisam de aprovação e ferramentas pré-aprovadas ainda são executadas, exceto leituras de [caminhos de rede](https://code.claude.com/docs/pt/permissions.md#network-paths)
  * `"bypassPermissions"`: Claude Code executa tudo sem perguntar
  * `"manual"`: um alias para `"default"`
* **Padrão**: não definido
* **Substituições por sessão**: `--permission-mode` e seu equivalente `--dangerously-skip-permissions` para `bypassPermissions` têm precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "permissions": {
    "defaultMode": "acceptEdits"
  }
}
```

As regras de permissão se sobrepõem a cada modo: as regras `deny` bloqueiam em cada modo, incluindo `bypassPermissions`. Consulte [Modos de permissão](https://code.claude.com/docs/pt/permission-modes.md). Em sessões na nuvem, Claude Code honra apenas `acceptEdits`, `plan`, `default` e `auto` desta chave. Para conversas que a extensão VS Code inicia, consulte [qual configuração a extensão lê para o modo de permissão inicial](https://code.claude.com/docs/pt/permission-modes.md#switch-permission-modes).

### `permissions.denyInsteadOfPrompting`

Defina isto como `true` para manter uma sessão em execução quando não houver ninguém para responder a um prompt de permissão. Claude Code nega uma chamada de ferramenta que, de outra forma, aguardaria um prompt, e o turno continua. Requer Claude Code v2.1.319 ou posterior.

Uma chamada prossegue se uma regra de allow, seu [modo de permissão](https://code.claude.com/docs/pt/permission-modes.md) ou o classificador do modo auto a aprovar. Para permitir a maioria das chamadas que de outra forma solicitariam confirmação, responda a partir de um [hook `PermissionRequest`](https://code.claude.com/docs/pt/hooks#permissionrequest).

* **Escopo**: [`User or managed`](#scopes), e `--settings`. Um repositório não pode defini-lo para você.
* **Tipo**: Booleano
  * `true`: Claude Code nega chamadas que de outra forma solicitariam confirmação
  * `false`: o mesmo que não definido; as chamadas ainda são negadas se outra dessas fontes definir `true`
* **Padrão**: não definido, portanto uma chamada que precisa de aprovação solicita sua confirmação

Em `~/.claude/settings.json`, este exemplo inicia sessões no modo auto e nega o que ainda recairia em um prompt:

```json settings.json theme={null}
{
  "permissions": {
    "defaultMode": "auto",
    "denyInsteadOfPrompting": true
  }
}
```

A chave se aplica em execuções `-p`, sessões interativas de terminal, na [extensão VS Code](https://code.claude.com/docs/pt/vs-code.md), em sessões locais e [sessões SSH](https://code.claude.com/docs/pt/desktop-ssh.md) no [aplicativo Desktop](https://code.claude.com/docs/pt/desktop.md), em [subagentes](https://code.claude.com/docs/pt/sub-agents.md) e em [equipes de agentes](https://code.claude.com/docs/pt/agent-teams.md). Para negar o que solicitaria confirmação em uma única execução [não interativa](https://code.claude.com/docs/pt/headless.md), passe [`--permission-prompts none`](https://code.claude.com/docs/pt/headless#turn-off-permission-prompts-in-unattended-runs) com `-p`.

#### O que mais `denyInsteadOfPrompting` interrompe

Com a configuração ativada, Claude Code também interrompe estas solicitações de resposta:

* **Ferramentas de pergunta e de plano**: Claude Code deixa de fora [`AskUserQuestion`](https://code.claude.com/docs/pt/tools-reference#askuserquestion-tool-behavior), `EnterPlanMode` e `ExitPlanMode`, portanto uma sessão no modo de planejamento não pode sair dele por conta própria. Um colega de equipe em uma equipe de agentes mantém `EnterPlanMode` e `ExitPlanMode`
* **Elicitação MCP**: Claude Code cancela uma [requisição de elicitação](https://code.claude.com/docs/pt/mcp.md#respond-to-mcp-elicitation-requests) a menos que um [hook `Elicitation`](https://code.claude.com/docs/pt/hooks#elicitation) a responda
* **Hosts de permissão**: Claude Code não consulta seu [callback `canUseTool`](https://code.claude.com/docs/pt/agent-sdk/user-input) nem [`--permission-prompt-tool`](https://code.claude.com/docs/pt/cli-reference#cli-flags). Para aprovar chamadas a partir de código, responda a partir de um hook `PermissionRequest`. Algumas chamadas são negadas antes que qualquer hook seja consultado, como [`rm -rf ~`](https://code.claude.com/docs/pt/permission-modes#critical-path-removals-in-each-permission-mode) no modo `auto` quando nenhuma regra ask o cobre.
* **Aviso de cobrança do classificador**: onde o [aviso sobre requisições cobradas do classificador](https://code.claude.com/docs/pt/auto-mode-classifier-billing.md) abriria um diálogo, Claude Code não o mostra e nega as ações que precisam dessas requisições

Uma sessão ainda pode aguardar o [diálogo de confiança do workspace](https://code.claude.com/docs/pt/permissions.md#project-allow-rules-and-workspace-trust) e a [aprovação de servidores MCP do projeto](https://code.claude.com/docs/pt/mcp.md#project-server-approvals-and-workspace-trust). Responda a ambos antes de deixar a sessão em execução.

#### Mensagens de `denyInsteadOfPrompting`

Estas mensagens relatam chamadas recusadas. Elas não são prompts, portanto nada aguarda sua resposta.

A negação que Claude lê pode começar com este texto:

```text theme={null}
Permission for this tool use was denied. It requires approval, and this session has no approval surface
```

Na saída `stream-json`, [as execuções que emitem uma mensagem `permission_denied`](https://code.claude.com/docs/pt/agent-sdk/typescript#sdkpermissiondeniedmessage) relatam este `decision_reason`:

```text theme={null}
no approval surface in this session; permission request denied automatically
```

No modo auto com a configuração ativada, o turno termina após 20 chamadas seguidas que o classificador bloqueou ou que uma [verificação de segurança recusou](https://code.claude.com/docs/pt/errors.md#auto-mode-cannot-determine-the-safety-of-an-action), e você vê esta mensagem:

```text theme={null}
20 actions were refused and no work went ahead in between, so Claude stopped.
```

Uma execução `-p` relata esse turno como `error_during_execution`.

### `permissions.disableBypassPermissionsMode`

Impeça que qualquer pessoa entre no modo `bypassPermissions`. Uma sessão iniciada com a flag `--dangerously-skip-permissions` então abre em outro modo de permissão, como o definido na configuração [`permissions.defaultMode`](#permissions-defaultmode). Claude Code também ignora o `permissionMode: bypassPermissions` de uma [definição de agente](https://code.claude.com/docs/pt/sub-agents.md#permission-modes), portanto o subagente é executado com o modo de permissão da sessão pai.

* **Escopo**: [`Any file`](#scopes). Normalmente definido em [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md) para aplicar a política organizacional.
* **Tipo**: a string `"disable"`
* **Padrão**: não definido
* **Substituições por sessão**: esta chave tem precedência sobre `--dangerously-skip-permissions`, que Claude Code ignora enquanto a chave está definida

```json settings.json theme={null}
{
  "permissions": {
    "disableBypassPermissionsMode": "disable"
  }
}
```

Antes da v2.1.223, Claude Code aplicava o modo de permissão do frontmatter mesmo com bypass desativado.

### `skipAutoPermissionPrompt`

A configuração `skipAutoPermissionPrompt` não tem efeito na v2.1.353 e posteriores. Claude Code ainda aceita a chave, então você pode mantê-la no seu arquivo de configurações.

Na v2.1.352 ou anteriores, defina a chave como `true` para pular o aviso único no terminal que você vê depois que você ou sua organização ativa o [modo auto](https://code.claude.com/docs/pt/permission-modes.md#eliminate-prompts-with-auto-mode).

* **Escopo**: [`User or managed`](#scopes). Um repositório não pode defini-lo para você.
* **Tipo**: Booleano
* **Padrão**: não definido

```json settings.json theme={null}
{
  "skipAutoPermissionPrompt": true
}
```

### `skipDangerousModePermissionPrompt`

Pule o diálogo de confirmação que Claude Code mostra antes de uma sessão entrar no modo `bypassPermissions`, seja de `--dangerously-skip-permissions` ou de `defaultMode: "bypassPermissions"`. Claude Code escreve `true` aqui em suas configurações de usuário quando você aceita esse diálogo uma vez.

* **Escopo**: [`User, local, or managed`](#scopes), e arquivos passados com `--settings`. [Sessões em segundo plano](https://code.claude.com/docs/pt/permission-modes.md#bypass-permissions-ignored-in-a-background-session) consideram apenas configurações de usuário e gerenciadas. Um repositório não confiável não pode pular o diálogo para você.
* **Tipo**: Booleano
  * `true`: Claude Code pula o diálogo de confirmação antes de uma sessão entrar no modo `bypassPermissions`
  * `false`: o mesmo que não definido; o diálogo aparece a menos que outro desses arquivos defina `true`
* **Padrão**: não definido, portanto o diálogo aparece

```json settings.json theme={null}
{
  "skipDangerousModePermissionPrompt": true
}
```

## Configurações de sandbox

Isole os comandos que Claude executa do seu sistema de arquivos, da sua rede e das suas credenciais. Para saber como o sandboxing funciona e os requisitos de plataforma, consulte [Sandboxing](https://code.claude.com/docs/pt/sandboxing.md).

### `sandbox`

Isole os comandos Bash que Claude executa do seu sistema de arquivos e rede com [sandboxing](https://code.claude.com/docs/pt/sandboxing.md). Ative o sandbox com `enabled`, depois restrinja ou amplie o que os comandos em sandbox podem acessar com os sub-objetos `filesystem`, `network` e `credentials`. O sandbox é executado em macOS, Linux e WSL2.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto com `enabled`, `failIfUnavailable`, `autoAllowBashIfSandboxed`, `excludedCommands`, `allowUnsandboxedCommands`, `enableWeakerNestedSandbox`, `enableWeakerNetworkIsolation`, `allowAppleEvents`, `allowNestedUserNamespaces`, `bwrapPath`, `socatPath`, `ignoreViolations` e `ripgrep`, além dos objetos `filesystem`, `network` e `credentials`
* **Padrão**: não definido, então Claude Code executa comandos sem sandbox

Isto ativa o sandbox, dispensa a maioria dos prompts de permissão para comandos em sandbox e executa `docker compose` fora do sandbox. Também abre dois caminhos de escrita adicionais, oculta seu arquivo de senha do PostgreSQL e pré-permite o GitHub e o npm:

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": true,
    "excludedCommands": ["docker compose *"],
    "filesystem": {
      "allowWrite": ["/tmp/build", "~/.kube"],
      "denyRead": ["~/.pgpass"]
    },
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org"]
    }
  }
}
```

Se você definir a chave `enabled` ou `failIfUnavailable` nas configurações gerenciadas, o valor gerenciado é aplicado. O Claude Code mescla as chaves de array entre os escopos de configuração que a sessão carrega, então um desenvolvedor pode acrescentar entradas; consulte [Limitar quais configurações do sandbox os desenvolvedores podem alterar](https://code.claude.com/docs/pt/sandbox-admin-config.md#keep-developers-from-widening-the-policy) para ver os bloqueios exclusivos das configurações gerenciadas. Para exigir sandboxing do Bash em uma organização, consulte [Implantar uma política de sandboxing do Bash](https://code.claude.com/docs/pt/sandbox-admin-config.md#enforce-sandboxing-with-managed-settings).

### `sandbox.enabled`

Ative [sandboxing](https://code.claude.com/docs/pt/sandboxing.md) para comandos Bash. Quando você escolhe um modo no painel `/sandbox`, Claude Code escreve essa chave em `.claude/settings.local.json` para o projeto atual; defina-a em `~/.claude/settings.json` para fazer sandbox em todos os projetos.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: Boolean
  * `true`: Claude Code faz sandbox dos comandos Bash
  * `false`: Comandos Bash são executados sem sandbox
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true
  }
}
```

No Linux e no WSL2, o sandbox precisa de `bubblewrap` e `socat`; consulte [Configurar Linux e WSL2](https://code.claude.com/docs/pt/sandbox-setup.md#set-up-linux-and-wsl2). Quando o sandbox não consegue iniciar, o Claude Code executa os comandos sem sandbox, a menos que você também defina [`failIfUnavailable`](#sandbox-failifunavailable).

### `sandbox.failIfUnavailable`

Faz o Claude Code sair com um erro na inicialização quando `sandbox.enabled` é `true`, mas o sandbox não consegue iniciar porque a plataforma não oferece suporte a ele ou a verificação de dependências falha. Sem esta chave, o Claude Code executa os comandos fora do sandbox. Implantações gerenciadas que exigem sandboxing podem usar esta configuração.

Em uma plataforma à qual o sandbox não oferece suporte, o Claude Code não inicia com esta chave ativada. Consulte [Escolher uma opção de implantação para computadores Windows](https://code.claude.com/docs/pt/sandbox-admin-config.md#plan-for-native-windows).

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: Booleano
  * `true`: o Claude Code sai com um erro na inicialização quando `sandbox.enabled` é `true`, mas o sandbox não consegue iniciar. Se o sandbox passar nessa verificação e depois falhar ao inicializar, a sessão continua em execução. O Claude Code então [recusa cada comando em sandbox](https://code.claude.com/docs/pt/sandbox-troubleshooting.md#commands-refused-with-sandbox-is-required). Uma sessão em um ambiente hospedado pela Anthropic pode iniciar mesmo assim e não aplica suas regras de `sandbox`
  * `false`: o Claude Code pode executar comandos fora do sandbox quando o sandbox não consegue iniciar. No Windows nativo, no modo de sandbox estrito, ele [recusa comandos do PowerShell](https://code.claude.com/docs/pt/sandbox-admin-config.md#plan-for-native-windows), exceto alguns excluídos
* **Padrão**: `false`

Isto ativa o sandbox nas máquinas gerenciadas e define `failIfUnavailable` como `true`:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true
  }
}
```

### `sandbox.autoAllowBashIfSandboxed`

Permite que o Claude Code execute comandos Bash em sandbox sem um prompt de permissão. Comandos que não podem ser executados no sandbox continuam passando pelo fluxo normal de permissões. Fora do modo de planejamento e do modo auto, comandos em sandbox podem ignorar uma regra ask `Bash` sem especificador. Para definir esta chave como `true` nas configurações gerenciadas, adicione-a ao bloco `sandbox` da sua [fonte gerenciada de maior prioridade](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o Claude Code executa a maioria dos comandos Bash em sandbox sem um prompt de permissão, conforme descrito em [Modo de permissão automática](https://code.claude.com/docs/pt/sandbox-setup.md#auto-allow-mode); `CLAUDE_CODE_SUBPROCESS_ENV_SCRUB` desativa a permissão automática
  * `false`: comandos em sandbox passam pelo fluxo de permissão regular, então suas regras allow e modo de permissão decidem. A aba **Mode** do `/sandbox` chama isso modo de permissões regular
* **Padrão**: `false`. Antes da v2.1.324, o padrão era `true`

Para manter o sandbox ativado e executar comandos em sandbox sem um prompt de permissão, defina ambas as chaves no seu bloco `sandbox`:

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "autoAllowBashIfSandboxed": true
  }
}
```

No Claude Code v2.1.345 e posteriores, a configuração não aprova comandos no [modo auto](https://code.claude.com/docs/pt/permission-modes.md#eliminate-prompts-with-auto-mode). Se [`permissions.blockReadsOutsideWorkingDirectories`](#permissions-blockreadsoutsideworkingdirectories) também estiver ativada, a configuração `sandbox.autoAllowBashIfSandboxed` pode alterar [se é você ou o classificador do modo auto quem revisa](https://code.claude.com/docs/pt/permission-modes.md#actions-no-mode-auto-approves) um comando que lê fora dos seus diretórios de trabalho.

### `sandbox.excludedCommands`

Nomeie comandos que Claude Code executa fora do sandbox, como ferramentas que não funcionam sob ele. Cada entrada usa a mesma sintaxe do conteúdo de uma [regra de permissão](https://code.claude.com/docs/pt/permissions.md#permission-rule-syntax) `Bash(...)`: um comando exato, um prefixo como `docker *` ou um padrão curinga. Um padrão sem curinga é uma correspondência exata, então `docker` corresponde apenas a `docker` sem argumentos.

Suas entradas tiram uma chamada Bash do sandbox apenas quando cobrem cada comando nela, e algumas formas de chamada permanecem em sandbox mesmo assim. Uma entrada `docker *` sozinha não tira `npm ci && docker build .` do sandbox.

* **Escopo**: [`Any file`](#scopes). As entradas são combinadas em uma única lista. O Claude Code ignora entradas em `.claude/settings.json` e `.claude/settings.local.json` quando [certas chaves gerenciadas ou de `--settings`](https://code.claude.com/docs/pt/sandbox-admin-config#repository-settings-under-an-admin-required-sandbox) estão definidas. No Linux e no WSL2, ele ignora a lista inteira enquanto [`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`](https://code.claude.com/docs/pt/env-vars#variables) estiver definida como `1`.
* **Tipo**: array de padrões de comando
* **Padrão**: não definido, então nenhum comando é excluído

```json settings.json theme={null}
{
  "sandbox": {
    "excludedCommands": ["docker compose *"]
  }
}
```

O Claude Code pode manter uma chamada Bash em sandbox quando ela tem uma destas formas, entre outras:

* Um caminho completo ou um alvo do `make`, como `/usr/local/bin/docker ps` ou `make up`, sob uma entrada `docker *`
* Um comando que começa com `sudo`, `eval`, `xargs` ou `unshare`
* Um `cd`, `pushd` ou `popd`, onde quer que apareça na chamada
* Uma substituição de comando, um subshell ou um bloco de fluxo de controle como `if` ou `for`
* Um redirecionamento, como `docker build . > build.log` ou um heredoc `<<EOF`, exceto um que apenas duplica um descritor de arquivo, como `2>&1` faz
* Um nome de comando que vem de uma variável
* Um `git clone`, `git init`, `git worktree add`, `git worktree move` ou `git bundle create` com um argumento de caminho que é absoluto, começa com `~` ou contém um segmento `..`

Por exemplo, `cd build && docker compose up` permanece em sandbox sob uma entrada `docker *`, e adicionar uma entrada `cd` não muda isso. Sob uma entrada `git *`, `git clone <url> vendor/lib` é executado fora do sandbox, mas `git clone <url> ~/tools` permanece em sandbox. Um clone escreve uma árvore inteira de arquivos, possivelmente executáveis, onde quer que seu caminho de destino aponte.

Os comandos excluídos continuam passando pelo fluxo normal de permissões. A lista `excludedCommands` não é uma barreira de segurança: um comando excluído [pode ser executado fora do sandbox](https://code.claude.com/docs/pt/sandbox-setup.md#run-commands-outside-the-sandbox-with-excludedcommands), com o mesmo acesso a arquivos, credenciais e hosts que você tem. Quando uma ferramenta só precisa gravar em um local específico, [`filesystem.allowWrite`](#sandbox-filesystem-allowwrite) a mantém em sandbox.

### `sandbox.allowUnsandboxedCommands`

Permite que o Claude tente novamente executar um comando fora do sandbox com o parâmetro `dangerouslyDisableSandbox`, por exemplo depois que o sandbox o bloqueia. Para desativar essas novas tentativas pelo `/sandbox`, selecione **Strict sandbox mode** na aba **Overrides**.

* **Escopo**: [`Any file`](#scopes). Se você definir `false` nas configurações de usuário, em `--settings` ou nas configurações gerenciadas, isso sobrescreve o `true` de um projeto. Para as configurações de usuário, isso requer a v2.1.285 ou posterior. Com `false` nas configurações gerenciadas ou em `--settings`, o Claude Code também pode [ignorar algumas configurações do repositório](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox).
* **Tipo**: Boolean
  * `true`: o Claude pode tentar novamente executar um comando fora do sandbox com o parâmetro `dangerouslyDisableSandbox`
  * `false`: o Claude Code ignora o parâmetro `dangerouslyDisableSandbox` quando o valor em vigor vem das configurações de usuário, de `--settings` ou das configurações gerenciadas. Por padrão, o mesmo se aplica quando o valor em vigor vem de um arquivo de projeto ou local. Enquanto o sandbox estiver em execução, os comandos que o Claude executa ficam então em sandbox, a menos que correspondam a uma entrada de [`excludedCommands`](#sandbox-excludedcommands)
* **Padrão**: `true`

[Se você vê um prompt para uma nova tentativa](https://code.claude.com/docs/pt/sandbox-setup.md#the-unsandboxed-retry-escape-hatch) depende do seu modo de permissão e das suas regras de permissão. Para receber um prompt nas novas tentativas do Bash no modo auto e no modo `bypassPermissions`, adicione uma [regra ask](https://code.claude.com/docs/pt/permissions.md#match-by-input-parameter) para `Bash(dangerouslyDisableSandbox:true)`.

Isto ativa o modo de sandbox estrito nas configurações gerenciadas:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowUnsandboxedCommands": false
  }
}
```

Os comandos que você digita no [prompt do modo shell `!`](https://code.claude.com/docs/pt/interactive-mode#shell-mode-with-prefix) são executados [fora do sandbox](https://code.claude.com/docs/pt/sandbox-reference.md#what-runs-outside-the-sandbox) na maioria das sessões, seja `allowUnsandboxedCommands` `true` ou `false`.

Quando você define esta chave como `false` e `sandbox.enabled` como `true` nas configurações gerenciadas, as ferramentas do iOS Simulator do Claude podem ficar desativadas no Claude Desktop v5.1231.0 ou posterior. Para descobrir quando as ferramentas ficam desativadas e como reativá-las, consulte [Manter as ferramentas do simulador ativadas com um sandbox obrigatório](https://code.claude.com/docs/pt/desktop-ios-simulator.md#keep-simulator-tools-on-with-a-required-sandbox).

### `sandbox.filesystem`

Controle quais caminhos os comandos em sandbox podem ler e gravar. Por padrão, eles podem ler a maior parte do sistema de arquivos, incluindo arquivos de credenciais que não estão [ocultos por padrão](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default), e gravar em caminhos como estes:

* O diretório de trabalho e o diretório temporário por usuário
* Diretórios que você adiciona com `--add-dir`, `/add-dir` ou `permissions.additionalDirectories`
* `/tmp/claude` e `~/.npm/_logs`

Amplie ou restrinja esse acesso com os arrays de caminhos em **Tipo**, ou desative o isolamento do sistema de arquivos com a chave `disabled`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: object com arrays `allowWrite`, `denyWrite`, `denyRead`, `allowRead` e `ask`, além dos booleanos `allowManagedReadPathsOnly` e `disabled`
* **Padrão**: não definido, então os limites padrão de leitura e escrita se aplicam

Este exemplo permite que comandos em sandbox gravem em um diretório de build e no seu kubeconfig, e oculta seu arquivo de senha do PostgreSQL:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "allowWrite": ["/tmp/build", "~/.kube"],
      "denyRead": ["~/.pgpass"]
    }
  }
}
```

O Claude Code impõe essas listas na fronteira do sandbox do sistema operacional, então elas se aplicam a todo subprocesso que um comando em sandbox inicia, como `kubectl`, `terraform` ou `npm`. O Claude Code adiciona as [regras de permissão](https://code.claude.com/docs/pt/sandboxing.md#permission-rules) das suas configurações às mesmas listas: regras allow e deny de `Edit` a `allowWrite` e `denyWrite`, regras deny de `Read` a `denyRead`, e regras allow e deny de `WebFetch(domain:...)` às listas de domínios de [`network`](#sandbox-network).

O Claude Code mescla essas listas entre os arquivos de configuração que a sessão carrega, exceto as fontes bloqueadas e excluídas:

* **Bloqueios exclusivos das configurações gerenciadas**: a configuração [`allowManagedReadPathsOnly`](#sandbox-filesystem-allowmanagedreadpathsonly) limita `allowRead` às entradas das configurações gerenciadas, e [`allowManagedDomainsOnly`](#sandbox-network-allowmanageddomainsonly) faz o mesmo para os domínios permitidos
* **Entradas do repositório**: se você definir `allowManagedDomainsOnly` como `true`, ou definir `allowUnsandboxedCommands` como `false` nas configurações gerenciadas ou em `--settings`, o Claude Code pode [ignorar algumas entradas](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox) nos arquivos de configuração de um repositório
* **Fontes excluídas**: se você excluir uma fonte com [`--setting-sources`](https://code.claude.com/docs/pt/cli-reference) ou com a opção [`settingSources`](https://code.claude.com/docs/pt/agent-sdk/claude-code-features#control-filesystem-settings-with-settingsources) do Agent SDK, as entradas de `filesystem`, as regras de `Edit` e as regras deny de `Read` dessa fonte não se aplicam ao sandbox

Quando você edita uma lista durante uma sessão, o Claude Code [aplica a alteração à sessão em execução](https://code.claude.com/docs/pt/settings.md#when-edits-take-effect).

#### Prefixos de caminho do sandbox

Caminhos nas listas `sandbox.filesystem` e em [`credentials.files`](#sandbox-credentials-files) são resolvidos por seu prefixo:

| Prefixo | Significado | Exemplo |
| :- | :- | :- |
| `/` | Caminho absoluto da raiz do sistema de arquivos | `/tmp/build` permanece `/tmp/build` |
| `~/` | Relativo ao diretório pessoal | `~/.kube` se torna `$HOME/.kube` |
| `./` ou sem prefixo | Relativo à raiz do projeto para configurações de projeto, ou a `~/.claude` para configurações de usuário | `./output` em `.claude/settings.json` é resolvido para `<project-root>/output` |

O prefixo `//path` para caminhos absolutos também funciona. Se você usar `/path` com barra única esperando resolução relativa ao projeto, mude para `./path`. Essa sintaxe difere das [regras de permissão Read e Edit](https://code.claude.com/docs/pt/permissions.md#read-and-edit), que usam `//path` para absoluto e `/path` para relativo ao projeto: caminhos do sistema de arquivos do sandbox usam convenções padrão, então `/tmp/build` é um caminho absoluto.

Nas listas de `sandbox.filesystem`, o Claude Code remove a barra final de um caminho de diretório, então `~/.aws` e `~/.aws/` correspondem ao mesmo diretório.

##### Onde os curingas funcionam nos caminhos do sandbox

Os curingas `*`, `?` e `**` funcionam nas seguintes listas de caminhos no macOS e em menos lugares no Linux e no WSL2:

| Lista de `sandbox.filesystem` | O que funciona no Linux e no WSL2 | Exemplo que não funciona no Linux e no WSL2 | O que escrever em vez disso |
| :- | :- | :- | :- |
| `denyRead`, `allowRead` e [`ask`](#sandbox-filesystem-ask) para leituras | Um `/**` final funciona, então `~/build/**` cobre o mesmo diretório que `~/build`. Qualquer outro curinga funciona somente após o primeiro nome de diretório do [caminho completo](#sandbox-path-prefixes) da entrada. | `/**/*.pem` em `denyRead` não cobre nada, então não bloqueia nenhuma leitura | `/srv/**/*.pem`, com uma entrada para cada diretório de nível superior |
| `allowWrite`, `denyWrite` e `ask` para gravações | Somente um `/**` final funciona, então `~/build/**` cobre o mesmo diretório que `~/build` | `./src/*` cobre apenas um arquivo ou diretório em `src` cujo nome seja literalmente `*`, e nada quando não houver um | `./src`, que cobre tudo sob `src`, ou uma entrada para cada caminho |

Em `~/keys/*.pem`, o curinga vem depois do primeiro nome de diretório, que é `home` para um diretório pessoal `/home/alice`:

```text theme={null}
~/keys/*.pem              the entry
/home/alice/keys/*.pem    its full path
 ^^^^                     the first directory name, home
```

No Linux e no WSL2, a aba **Config** do `/sandbox` em uma sessão avisa sobre regras de permissão `Edit` que contêm um curinga diferente de um `/**` final. Esses curingas não funcionam para comandos em sandbox. Adicione cada caminho que a regra deveria cobrir, ou o diretório que os contém, a `allowWrite` no caso de uma regra allow ou a `denyWrite` no caso de uma regra deny.

##### Nomes de diretório com colchetes, chaves ou parênteses

Para permitir ou bloquear um diretório cujo nome contém colchetes, escreva o nome como ele é, por exemplo `./app/[slug]`. Nessa entrada, `[slug]` é o nome real do diretório, com os colchetes:

```text theme={null}
app/
└── [slug]/
    └── page.tsx
```

Essa entrada cobre tudo sob o diretório, então omita um `/**` final. No macOS e no Linux e WSL2, o diretório `app/[slug]` precisa existir quando o comando em sandbox é iniciado.

* **Colchetes como `[slug]`**: em todas as listas no macOS, e em `denyRead` e `allowRead` no Linux e WSL2, os colchetes em `./app/[slug]` também são um padrão. A entrada então também corresponde a qualquer caminho sob `app` nomeado com um caractere de `slug`, como `app/s` ou `app/g`. Com essa entrada em `allowRead`, ou em `allowWrite` no macOS, os comandos em sandbox também podem acessar esses caminhos. Renomeie os que eles não devem acessar.
* **Colchetes como `[user-id]` ou `[post-id]`, em que o caractere à esquerda do hífen vem depois do caractere à direita na ordenação**: `./app/[user-id]` cobre apenas o diretório com exatamente esse nome, em todas as listas e em todas as plataformas.
* **Chaves e parênteses**: esses são caracteres comuns, então `~/data/{keys,tokens}` cobre um diretório chamado `{keys,tokens}`, não duas alternativas. Para cobrir `~/data/keys` e `~/data/tokens`, adicione cada um como uma entrada separada.

### `sandbox.filesystem.allowWrite`

Adicione caminhos onde comandos em sandbox podem escrever, além do diretório de trabalho, do diretório temporário por usuário e dos diretórios que você adicionou com `--add-dir`, `/add-dir` ou `permissions.additionalDirectories`. Use-o quando um subprocesso como `kubectl` ou uma ferramenta de build precisa escrever fora do projeto.

Evite diretórios no `$PATH`, configurações do sistema e arquivos de inicialização do shell, porque o código gravado ali pode ser executado fora do sandbox posteriormente.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: array de strings de caminho, usando os [prefixos de caminho do sandbox](#sandbox-path-prefixes)
* **Padrão**: não definido, então os comandos em sandbox têm o [acesso de escrita padrão](#sandbox-filesystem)

Isso permite que um build escreva sob `/tmp/build` e deixa `kubectl` atualizar seu kubeconfig:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "allowWrite": ["/tmp/build", "~/.kube"]
    }
  }
}
```

No Linux e no WSL2, uma entrada para um caminho que ainda não existe não tem efeito, então crie o caminho primeiro.

O Claude Code mescla as entradas de `allowWrite` e os caminhos das suas regras de permissão allow de `Edit(...)` entre os escopos de configuração que a sessão carrega, excluindo os das configurações do repositório enquanto a configuração [`permissions.blockReadsOutsideWorkingDirectories`](#sandboxed-commands-under-the-block) estiver ativada. Se as configurações gerenciadas ou `--settings` incluírem [certas chaves](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox) ou uma negação de leitura, como uma entrada `denyRead`, o Claude Code também pode excluir as entradas de um repositório. Para alterar um arquivo em um [caminho protegido](https://code.claude.com/docs/pt/sandbox-reference.md#protected-paths), edite-o você mesmo.

### `sandbox.filesystem.denyWrite`

Bloqueie comandos em sandbox de escrever em caminhos específicos, incluindo caminhos dentro de um diretório que é de outra forma gravável.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings de caminho, usando os [prefixos de caminho do sandbox](#sandbox-path-prefixes)
* **Padrão**: não definido

Isso impede que comandos em sandbox alterem a configuração do sistema ou instalem binários:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "denyWrite": ["/etc", "/usr/local/bin"]
    }
  }
}
```

O Claude Code mescla as entradas de todos os escopos de configuração que a sessão carrega.

### `sandbox.filesystem.denyRead`

Bloqueie comandos em sandbox de ler caminhos específicos, como arquivos de credenciais que a política de leitura padrão exporia de outra forma. Para proteger um arquivo de credenciais e mantê-lo utilizável através do proxy do sandbox, consulte [`sandbox.credentials`](#sandbox-credentials) em vez disso.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings de caminho, usando os [prefixos de caminho do sandbox](#sandbox-path-prefixes)
* **Padrão**: não definido, então os comandos em sandbox mantêm o [acesso de leitura padrão](https://code.claude.com/docs/pt/sandbox-reference.md#filesystem-isolation), que exclui [locais comuns de credenciais](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default)

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "denyRead": ["~/.pgpass"]
    }
  }
}
```

O Claude Code mescla as entradas de todos os escopos de configuração que a sessão carrega. Quando [`filesystem.disabled`](#sandbox-filesystem-disabled) é `true`, o Claude Code não impõe essas entradas. No Linux e no WSL2, seu diretório de trabalho e os caminhos aos quais você concede acesso de gravação permanecem legíveis se estiverem em um caminho listado ou dentro dele.

### `sandbox.filesystem.allowRead`

Reabra a leitura de caminhos específicos dentro de uma região que [`denyRead`](#sandbox-filesystem-denyread) bloqueia ou que está [oculta por padrão](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default). Uma entrada `denyRead` exata ou com curinga permanece bloqueada dentro de um diretório `allowRead` mais amplo.

Quando uma entrada `denyRead` com curinga, como `~/**/.env`, corresponde a um diretório, o Claude Code também bloqueia a leitura do seu conteúdo.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox). Nas configurações de projeto ou locais, o Claude Code ignora uma entrada para um local de credenciais que está [oculto por padrão](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default) ou para um caminho dentro de um desses locais.
* **Tipo**: array de strings de caminho, usando os [prefixos de caminho do sandbox](#sandbox-path-prefixes)
* **Padrão**: não definido

Nas configurações de projeto, este exemplo limita o que os comandos em sandbox podem ler no seu diretório pessoal e mantém o projeto legível:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "denyRead": ["~/"],
      "allowRead": ["."]
    }
  }
}
```

O Claude Code resolve uma entrada `.` como a raiz do projeto nas configurações de projeto e como `~/.claude` nas configurações de usuário. O Claude Code mescla as entradas entre os arquivos de configuração que a sessão carrega, a menos que [`allowManagedReadPathsOnly`](#sandbox-filesystem-allowmanagedreadpathsonly) esteja definida, e exclui as entradas das configurações do repositório enquanto a configuração [`permissions.blockReadsOutsideWorkingDirectories`](#sandboxed-commands-under-the-block) estiver ativada.

O Claude Code também pode excluir as entradas `allowRead` de um repositório nestes casos:

* As configurações gerenciadas ou `--settings` incluem [certas chaves](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox) ou uma negação de leitura, como uma entrada `denyRead`.
* Uma entrada [`ask`](#sandbox-filesystem-ask) nas suas configurações de usuário bloqueia leituras. O Claude Code então exclui algumas entradas, como aquelas no caminho bloqueado ou dentro dele.

### `sandbox.filesystem.ask`

Liste os caminhos que você deseja aprovar antes que os comandos em sandbox os utilizem. Se o erro de um comando bloqueado mencionar o caminho, você verá um prompt de permissão depois que o Claude terminar de responder. Requer o Claude Code v2.1.354 ou posterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings de caminho, usando os [prefixos de caminho do sandbox](#sandbox-path-prefixes), ou objetos com um campo `path` e estes campos opcionais:
  * `access`: `"write"` para bloquear apenas gravações
  * `reason`: texto a ser exibido no prompt de permissão, ignorado nas configurações de projeto e locais
  * `yesLasts`: `"session"` para remover a opção de salvar sua aprovação para sessões posteriores
* **Padrão**: não definido

Este exemplo para suas configurações de usuário bloqueia o acesso a `~/Notes` e o acesso de escrita a `~/Reports` até que você permita cada caminho:

```json settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "ask": [
        "~/Notes",
        { "path": "~/Reports", "access": "write", "yesLasts": "session" }
      ]
    }
  }
}
```

Sua aprovação dura pela sessão atual. Se o prompt de permissão oferecer **always**, escolha essa opção para salvar uma regra allow que você pode excluir em [`/permissions`](https://code.claude.com/docs/pt/permissions#manage-permissions). O que sua aprovação permite depende de onde a entrada está:

* **Configurações de usuário, configurações gerenciadas ou `--settings`**: leituras, além de escritas como com [`allowWrite`](#sandbox-filesystem-allowwrite)
* **Configurações de projeto ou locais**: o acesso que os comandos teriam sem a entrada

O acesso a um caminho listado não depende da sua aprovação nestes casos:

* **Não bloqueado**: os casos incluem as [ferramentas de arquivo](https://code.claude.com/docs/pt/permissions.md#read-and-edit) do Claude, [comandos fora do sandbox](https://code.claude.com/docs/pt/sandbox-reference.md#what-runs-outside-the-sandbox) e leituras que uma entrada [`allowRead`](#sandbox-filesystem-allowread) aplicada no caminho ou dentro dele permite
* **Legível no Linux e no WSL2**: a pasta inicial da sessão ou um [diretório de trabalho](https://code.claude.com/docs/pt/permissions.md#working-directories) adicionado, se estiver no caminho ou dentro dele
* **Ainda bloqueado depois que você aprova**: o acesso que entradas de [`denyRead`](#sandbox-filesystem-denyread) e [`denyWrite`](#sandbox-filesystem-denywrite) ou regras deny de `Read` e `Edit` bloqueiam
* **Bloqueado sem prompt de permissão**: os casos incluem execuções de `claude -p` e entradas do [Enterprise Admin Console](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code) ou de [configurações pai](https://code.claude.com/docs/pt/managed-settings.md#let-an-embedding-host-add-policy)

### `sandbox.filesystem.allowManagedReadPathsOnly`

Respeite apenas as entradas de [`allowRead`](#sandbox-filesystem-allowread) que vêm das configurações gerenciadas. O Claude Code ainda mescla as entradas de `denyRead` de todos os escopos de configuração que a sessão carrega. Se sua organização define a política [`allowedWorkspaceFolders`](https://claude.com/docs/third-party/claude-desktop/configuration#allowedworkspacefolders) do Claude Desktop, o Desktop ativa esta chave nas [configurações que ele passa ao Claude Code](https://code.claude.com/docs/pt/managed-settings.md#let-an-embedding-host-add-policy).

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code honra apenas as entradas `allowRead` de configurações gerenciadas
  * `false`: entradas `allowRead` de outros arquivos de configurações podem ser mescladas
* **Padrão**: `false`

Este exemplo limita o que os comandos em sandbox podem ler no diretório pessoal, reabre `~/work` e ignora entradas de `allowRead` de outros arquivos de configuração:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "filesystem": {
      "denyRead": ["~/"],
      "allowRead": ["~/work"],
      "allowManagedReadPathsOnly": true
    }
  }
}
```

Consulte [Limitar quais configurações do sandbox os desenvolvedores podem alterar](https://code.claude.com/docs/pt/sandbox-admin-config.md#keep-developers-from-widening-the-policy).

### `sandbox.filesystem.disabled`

Dispensa o isolamento do sistema de arquivos, mantendo o isolamento de rede. Os comandos em sandbox obtêm acesso irrestrito de leitura e gravação ao sistema de arquivos do host.

> [!WARNING]
>
> Com esta chave ativada, os comandos em sandbox podem gravar em qualquer lugar onde você pode, incluindo arquivos de inicialização do shell, executáveis no `$PATH` e `~/.claude/settings.json`, e assim ampliar o próprio acesso. Esse risco permanece quando a configuração [`allowManagedDomainsOnly`](#sandbox-network-allowmanageddomainsonly) está ativada. Use esta chave apenas para cargas de trabalho em que você confia.

* **Escopo**: [`User or managed`](#scopes). Quando as configurações gerenciadas configuram `sandbox.filesystem` de qualquer forma, ou listam uma entrada `sandbox.credentials.files` com `"mode": "deny"`, ou definem [`sandbox.credentials.preset`](#sandbox-credentials-preset) como `"standard"`, somente as configurações gerenciadas podem defini-la. Entradas `mask` válidas, entradas `envVars` e regras deny de `Read` ou `Edit` não a bloqueiam. O Claude Code ignora a chave enquanto [`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`](https://code.claude.com/docs/pt/env-vars#variables) estiver definida como `1`.
* **Tipo**: Boolean
  * `true`: Claude Code ignora isolamento do sistema de arquivos e mantém isolamento de rede
  * `false`: isolamento do sistema de arquivos permanece ativado
* **Padrão**: `false`, então o isolamento do sistema de arquivos permanece ativado

Este exemplo deixa o sistema de arquivos aberto e [pré-permite](#sandbox-network-alloweddomains) o GitHub e o npm:

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "filesystem": {
      "disabled": true
    },
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org"]
    }
  }
}
```

Com o isolamento do sistema de arquivos desativado, o Claude Code não impõe os seguintes limites:

* Entradas `denyRead`, `denyWrite` e [`ask`](#sandbox-filesystem-ask)
* Entradas de negação em `credentials.files`, incluindo entradas `mask` que recorreram à negação
* A lista de [locais ocultos por padrão](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default)

As entradas `credentials.envVars` e as entradas `mask` aplicadas continuam funcionando.

### `sandbox.ignoreViolations`

Silencie relatórios de violação de sandbox para caminhos que você espera que um comando sonde e seja recusado, como uma ferramenta que verifica `/etc/hosts` na inicialização, para que essas negações não apareçam como violações ou no que Claude vê. O sandbox ainda bloqueia o acesso; apenas o relatório é suprimido. As chaves são substrings para corresponder contra o comando, com `*` correspondendo a cada comando, e os valores são substrings da violação a ignorar para esse comando, como um caminho do sistema de arquivos.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: object mapeando uma substring de comando para um array de substrings de violação, geralmente caminhos
* **Padrão**: não definido, então cada violação é relatada

```json settings.json theme={null}
{
  "sandbox": {
    "ignoreViolations": {
      "*": ["/etc/hosts"]
    }
  }
}
```

### `sandbox.enableWeakerNestedSandbox`

Execute o sandbox do Linux dentro de um contêiner Docker sem privilégios, onde bubblewrap não consegue montar um `/proc` fresco. Em vez disso, o sandbox interno faz bind-mount do `/proc` existente do contêiner, o que expõe informações de processo que uma montagem fresca ocultaria. Isso reduz a segurança; use-o apenas quando o contêiner externo já fornece o isolamento que você precisa.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: Boolean
  * `true`: o sandbox interno faz bind-mount do `/proc` existente do contêiner em vez de montar um fresco
  * `false`: o sandbox monta um `/proc` fresco, o que não funciona em um contêiner Docker sem privilégios
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "enableWeakerNestedSandbox": true
  }
}
```

Somente Linux e WSL2. Consulte [`Can't mount proc on /newroot/proc`](https://code.claude.com/docs/pt/sandbox-troubleshooting#bubblewrap-fails-to-start-inside-a-container).

### `sandbox.enableWeakerNetworkIsolation`

Deixe comandos em sandbox em macOS alcançar o serviço de confiança TLS do sistema, `com.apple.trustd.agent`. Ferramentas baseadas em Go como `gh`, `gcloud` e `terraform` precisam disso para verificar certificados TLS quando você usa [`network.httpProxyPort`](#sandbox-network-httpproxyport) com um proxy MITM e uma CA personalizada. Isso reduz a segurança abrindo um possível caminho de exfiltração de dados através do serviço de confiança.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: Boolean
  * `true`: comandos em sandbox em macOS podem alcançar `com.apple.trustd.agent`
  * `false`: comandos em sandbox em macOS não podem alcançar o serviço de confiança TLS do sistema
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "enableWeakerNetworkIsolation": true
  }
}
```

Se você não usa um proxy MITM, liste as ferramentas que falham em [`excludedCommands`](#sandbox-excludedcommands); consulte [Falhas de verificação TLS no macOS](https://code.claude.com/docs/pt/sandbox-troubleshooting.md#go-based-clis-fail-tls-verification-on-macos).

### `sandbox.allowAppleEvents`

Permite que comandos em sandbox no macOS enviem Apple Events, de que `open`, `osascript` e ferramentas que abrem URLs em um navegador precisam; sem isso, eles falham com o erro `-600`. Com esta chave ativada, os comandos em sandbox podem iniciar outros aplicativos fora do sandbox sem nenhum prompt ao usuário. Eles também podem enviar comandos AppleScript a aplicativos em execução, como o Terminal, sujeitos ao prompt de consentimento de automação do macOS por aplicativo (TCC).

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: Boolean
  * `true`: comandos em sandbox em macOS podem enviar Apple Events
  * `false`: comandos em sandbox em macOS não podem enviar Apple Events, então `open` e `osascript` falham com erro `-600`
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowAppleEvents": true
  }
}
```

Para executar uma dessas ferramentas fora do sandbox, adicione um padrão como `open *` à configuração [`excludedCommands`](#sandbox-excludedcommands).

Um comando `open` excluído pode abrir qualquer arquivo ou aplicativo, incluindo um que o Claude tenha gravado.

### `sandbox.allowNestedUserNamespaces`

Permite que comandos em sandbox no Linux e no WSL2 criem user namespaces, de que o sandbox próprio do Chromium e do Electron, um bubblewrap aninhado e o `unshare` precisam. Se você definir esta chave como `true`, você afrouxa o sandboxing do Bash: o código de um comando em sandbox pode acabar sendo executado fora do sandbox. Para Podman ou Buildah rootless, use [`excludedCommands`](#sandbox-excludedcommands), porque o sandbox também os impede de outras formas. Requer o Claude Code v2.1.305 ou posterior.

* **Escopo**: [`User or managed`](#scopes). Um `true` vale quando vem de `~/.claude/settings.json`, de JSON passado com `--settings` ou das [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md). O Claude Code ignora um `true` no `.claude/settings.json` ou no `.claude/settings.local.json` de um projeto. Em uma sessão com [`CLAUDE_CODE_SUBPROCESS_ENV_SCRUB`](https://code.claude.com/docs/pt/env-vars#variables) definida como `1`, o Claude Code ignora um `true` de qualquer fonte. Um `false` vale vindo de qualquer arquivo, de acordo com a [precedência das configurações](https://code.claude.com/docs/pt/settings.md#settings-precedence).
* **Tipo**: Booleano
  * `true`: os comandos em sandbox podem criar namespaces de usuário
  * `false`: esta chave não permite nada extra, e o padrão do sandbox se aplica
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowNestedUserNamespaces": true
  }
}
```

Não confie em nenhuma das restrições do sandbox, incluindo [caminhos protegidos](https://code.claude.com/docs/pt/sandbox-reference.md#protected-paths) e entradas de [`credentials.files`](#sandbox-credentials-files), para impedir um comando malicioso. No [modo auto-allow](https://code.claude.com/docs/pt/sandbox-setup.md#auto-allow-mode), esse comando pode ser executado sem um prompt de permissão. Se sua organização tiver uma equipe de segurança, consulte-a antes de ativar a chave.

Para encontrar a correção para sua ferramenta, consulte [O Chromium ou o Podman rootless falha no Linux](https://code.claude.com/docs/pt/sandbox-troubleshooting.md#chromium-or-rootless-podman-fails-inside-the-sandbox-on-linux).

### `sandbox.allowNewRepositories`

Permite que comandos em sandbox no macOS clonem ou criem um repositório Git em uma nova pasta até dois níveis dentro do seu diretório de trabalho, como `lib` ou `vendor/lib`. Um caminho que começa com um ponto, como `.build/lib`, permanece bloqueado. Ativar esta chave enfraquece o sandbox. Requer o Claude Code v2.1.346 ou posterior.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: Booleano
  * `true`: os comandos em sandbox no macOS podem clonar ou criar um repositório em uma nova pasta
  * `false`: no macOS, um `git clone` em sandbox para uma nova pasta no seu diretório de trabalho pode falhar com `Operation not permitted`
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "allowNewRepositories": true
  }
}
```

### `sandbox.ripgrep`

Aponte o sandbox para um binário ripgrep seu em vez do que Claude Code usa, por exemplo, quando sua plataforma precisa de um `rg` compilado de forma diferente.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: object com `command`, o caminho para o binário ripgrep, e `args` opcional, um array de argumentos para inserir no início
* **Padrão**: não definido, então o sandbox usa o mesmo binário ripgrep que Claude Code. Esse é o binário incluído, a menos que você defina [`USE_BUILTIN_RIPGREP`](https://code.claude.com/docs/pt/env-vars) para `0`

```json settings.json theme={null}
{
  "sandbox": {
    "ripgrep": {
      "command": "/usr/local/bin/rg"
    }
  }
}
```

### `sandbox.bwrapPath`

Aponte o sandbox para um binário bubblewrap instalado fora de `PATH`, como uma cópia fornecida em um host isolado. Claude Code usa o caminho tanto para a verificação de dependência de inicialização quanto quando envolve cada comando em sandbox.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: string, um caminho absoluto; Claude Code descarta um caminho relativo e recorre à busca em `PATH`
* **Padrão**: não definido, então Claude Code encontra `bwrap` em `PATH`

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "bwrapPath": "/opt/admin/bwrap"
  }
}
```

Apenas Linux e WSL2.

### `sandbox.socatPath`

Aponte o proxy de rede do sandbox para um binário `socat` instalado fora de `PATH`.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: string, um caminho absoluto; Claude Code descarta um caminho relativo e recorre à busca em `PATH`
* **Padrão**: não definido, então Claude Code encontra `socat` em `PATH`

```json managed-settings.json theme={null}
{
  "sandbox": {
    "enabled": true,
    "socatPath": "/opt/admin/socat"
  }
}
```

Apenas Linux e WSL2.

### `sandbox.credentials`

Declare os arquivos de credenciais e as variáveis de ambiente a serem [protegidos dos comandos em sandbox](https://code.claude.com/docs/pt/sandbox-setup.md#protect-credentials). Cada entrada nomeia um `path` de arquivo ou um `name` de variável, além de um `mode`. `deny` oculta o conteúdo de um arquivo ou remove uma variável do ambiente com que o Claude Code inicia os comandos em sandbox. `mask` substitui o valor por um placeholder, enquanto o proxy do sandbox injeta o valor real nas requisições de saída.

O Claude Code também oculta locais comuns de credenciais por padrão. A chave [`preset`](#sandbox-credentials-preset) controla essa lista.

* **Escopo**: [`Any file`](#scopes). O Claude Code respeita entradas `mask`, `preset`, `allowPlaintextInject`, `awsPairs` e `sigv4` somente das configurações de usuário, das configurações gerenciadas e da flag `--settings`.
* **Tipo**: objeto com `preset`, `files`, `envVars`, `allowPlaintextInject`, `awsPairs` e `sigv4`
* **Padrão**: não definido, então somente os [locais ocultos por padrão](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default) são protegidos

Isto nega o acesso ao seu arquivo de senha do PostgreSQL e à variável `GITHUB_TOKEN`:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "files": [{ "path": "~/.pgpass", "mode": "deny" }],
      "envVars": [{ "name": "GITHUB_TOKEN", "mode": "deny" }]
    }
  }
}
```

A proteção de arquivos `deny` faz parte da camada do sistema de arquivos, então não se aplica quando você [desativa o isolamento do sistema de arquivos](#sandbox-filesystem-disabled); as entradas de `envVars` continuam se aplicando.

Se você excluir uma fonte de configurações com [`--setting-sources`](https://code.claude.com/docs/pt/cli-reference#cli-flags), algumas ou todas as entradas dela deixam de se aplicar:

* **Configurações de projeto ou locais**: nenhuma das entradas se aplica
* **Configurações de usuário**: as entradas `deny` continuam se aplicando e as máscaras de arquivos se tornam bloqueios de leitura, mas as máscaras de variáveis são descartadas, então os comandos veem o valor real

#### Entradas de credenciais inválidas em configurações gerenciadas

Quando uma entrada gerenciada de `sandbox.credentials` falha na validação, o Claude Code continua protegendo a credencial onde puder:

* Uma entrada em `files` ou `envVars` que ainda tenha um `path` ou `name` válido e um `mode` `mask` ou `deny` é rebaixada para `deny` até que você a corrija. Um padrão `extract` sem grupo de captura é um exemplo. Uma entrada de `files` rebaixada bloqueia [`filesystem.disabled`](#sandbox-filesystem-disabled) como uma entrada `deny` explícita, e não é aplicada se as configurações gerenciadas desativarem o isolamento do sistema de arquivos.
* Uma entrada com um `mode` desconhecido ou um `path` ou `name` inválido é removida.
* Cada caso avisa; se uma entrada é degradada ou removida, as entradas válidas restantes ainda são impostas.

Para as outras chaves gerenciadas com tratamento por campo, consulte [Entradas inválidas nas configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#invalid-entries-in-managed-settings).

### `sandbox.credentials.preset`

Escolha se os comandos em sandbox podem ler locais comuns de credenciais, como `~/.ssh` e `~/.aws`. [Credenciais ocultas por padrão](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default), na referência de sandboxing do Bash, lista esses locais. Requer o Claude Code v2.1.341 ou posterior.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: string
  * `"standard"`: oculta os locais. [`filesystem.allowRead`](#sandbox-filesystem-allowread) pode reabrir um deles
  * `"none"`: deixa-os legíveis
* **Padrão**: `"standard"`. [Algumas sessões do Claude Desktop](https://code.claude.com/docs/pt/sandbox-reference.md#hidden-credentials-in-claude-desktop) deixam os locais legíveis mesmo que você defina `"standard"`.

Este exemplo deixa os locais legíveis, incluindo os arquivos de token de login do Claude Code:

```json ~/.claude/settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "preset": "none"
    }
  }
}
```

Quando as configurações gerenciadas definem `"standard"`, somente as configurações gerenciadas podem definir [`filesystem.disabled`](#sandbox-filesystem-disabled). Quando a configuração [`filesystem.allowManagedReadPathsOnly`](#sandbox-filesystem-allowmanagedreadpathsonly) está ativada, o Claude Code respeita `"none"` somente das configurações gerenciadas.

### `sandbox.credentials.files`

Proteja arquivos ou diretórios de credenciais dos comandos em sandbox. Com `"mode": "deny"`, o Claude Code bloqueia as leituras do caminho dentro do sandbox. Com `"mode": "mask"`, os comandos em sandbox no Linux e no WSL2 leem uma cópia sentinela do arquivo. O proxy do sandbox injeta o valor real nas requisições de saída. No macOS, o arquivo fica ilegível dentro do sandbox.

No Linux e no WSL2, se você mascarar um arquivo em um diretório que está [oculto por padrão](https://code.claude.com/docs/pt/sandbox-reference.md#credentials-hidden-by-default), o restante desse diretório pode ficar legível.

* **Escopo**: [`Any file`](#scopes). Claude Code descarta entradas `mask` de `.claude/settings.json` de projeto e `.claude/settings.local.json` local.
* **Tipo**: array de objetos, cada um com `path` e um `mode` de `"deny"` ou `"mask"`, mais, opcionalmente, os [campos mask para arquivos](#mask-fields-for-files)
* **Padrão**: não definido

Isto oculta seu arquivo de senha do PostgreSQL e mascara o arquivo de hosts do `gh`, injetando o valor real nas requisições para `api.github.com`:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "files": [
        { "path": "~/.pgpass", "mode": "deny" },
        { "path": "~/.config/gh/hosts.yml", "mode": "mask", "injectHosts": ["api.github.com"] }
      ]
    },
    "network": {
      "tlsTerminate": {},
      "allowedDomains": ["api.github.com"]
    }
  }
}
```

Os caminhos usam os mesmos [prefixos](#sandbox-path-prefixes) que as configurações `sandbox.filesystem.*`, e o Claude Code mescla os arrays de todos os escopos de configuração que a sessão carrega.

A substituição de `mask` ocorre somente por meio do proxy do sandbox, então defina [`sandbox.network.tlsTerminate`](#sandbox-network-tlsterminate), ou [`allowPlaintextInject`](#sandbox-credentials-allowplaintextinject) para redes de teste HTTP simples. Liste cada arquivo de credenciais individualmente: uma entrada `mask` recorre a `deny` para caminhos como um glob, um arquivo com mais de 8 MiB ou um arquivo que não seja UTF-8. O Claude Code aceita, mas ignora, os campos de `mask` em uma entrada `deny`.

#### Campos mask para arquivos

Uma entrada `mask` aceita estes campos opcionais. Sem `extract` ou `decode`, o Claude Code substitui todo o conteúdo do arquivo por um sentinela. No macOS com o isolamento do sistema de arquivos ativado, o Claude Code aplica uma entrada `mask` como `deny` antes que `extract` ou `decode` sejam executados.

| Campo | Tipo | O que faz |
| :- | :- | :- |
| `extract` | string, uma expressão regular com pelo menos um grupo de captura | Mascara apenas o texto capturado pelo grupo 1 de cada correspondência, para que o restante do arquivo continue analisável. Com `decode` também definido, o Claude Code verifica cada captura como um possível JWT em vez de substituí-la diretamente |
| `onExtractNoMatch` | `"warn"`, `"deny"` ou `"error"`; padrão `"warn"` | O que acontece quando `extract` ou `decode` não encontram nada para mascarar. `warn` deixa o arquivo real legível dentro do sandbox, então defina `deny` se o padrão puder falhar. `deny` torna o arquivo ilegível, e `error` interrompe a configuração do sandbox até que você corrija a configuração. O Claude Code trata `deny` como `error` quando o bloqueio de leitura não seria aplicado, porque você [desativou o isolamento do sistema de arquivos](#sandbox-filesystem-disabled) ou porque uma entrada de [`sandbox.filesystem.allowRead`](#sandbox-filesystem-allowread) reabre o caminho |
| `decode` | a string `"jwt"` | Encontra JSON Web Tokens (JWTs) no arquivo com um padrão integrado ou com `extract`, e substitui cada um verificado por um token falso estruturalmente válido que o código ainda consegue decodificar. Quando nenhum candidato é verificado, `onExtractNoMatch` determina o resultado |
| `maskClaims` | array de strings, pelo menos um nome de claim; requer `decode` | Mascara apenas as claims de nível superior nomeadas do payload dentro de cada JWT verificado e reconstrói o token em torno do payload modificado, para que as outras claims continuem legíveis. Quando nenhuma claim nomeada corresponde, `onExtractNoMatch` determina o resultado |
| `maskDuplicates` | Booleano, padrão `false` | Substitui também as cópias literais de cada valor mascarado em outros lugares do arquivo, como um segredo colado em um comentário. O Claude Code compara substrings brutas, então reserve isso para segredos longos e de alta entropia. Consultado somente quando `extract` ou `decode` está definido |
| `injectHosts` | array de strings, cada uma um host que [`sandbox.network.allowedDomains`](#sandbox-network-alloweddomains) também permite | Restringe os hosts em que o proxy do sandbox injeta o valor real. Defina-o em cada entrada, porque, caso contrário, o valor real pode ir para qualquer host permitido. A correspondência ignora portas |

Isto mascara o valor de `oauth_token` e suas cópias no arquivo de hosts do `gh`, e torna o arquivo ilegível se o padrão não corresponder a nada:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "files": [
        {
          "path": "~/.config/gh/hosts.yml",
          "mode": "mask",
          "extract": "oauth_token:\\s*(\\S+)",
          "maskDuplicates": true,
          "onExtractNoMatch": "deny",
          "injectHosts": ["api.github.com"]
        }
      ]
    }
  }
}
```

### `sandbox.credentials.envVars`

Negue ou mascare variáveis de ambiente para comandos em sandbox. Com `"mode": "deny"`, o Claude Code remove a variável do ambiente com que inicia os comandos em sandbox. Com `"mode": "mask"`, ele define ali a variável como um valor sentinela por sessão. O proxy do sandbox injeta o valor real nas requisições de saída, então ferramentas como `gh` e `npm` continuam se autenticando.

* **Escopo**: [`Any file`](#scopes). Claude Code descarta entradas `mask` de `.claude/settings.json` de projeto e `.claude/settings.local.json` local.
* **Tipo**: array de objetos, cada um com `name` e um `mode` de `"deny"` ou `"mask"`, mais, opcionalmente, os [campos mask para variáveis de ambiente](#mask-fields-for-environment-variables)
* **Padrão**: não definido, então nenhuma variável de ambiente é protegida

Isto nega a variável `NPM_TOKEN` e mascara `GITHUB_TOKEN`, injetando o valor real nas requisições para `api.github.com`:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "envVars": [
        { "name": "NPM_TOKEN", "mode": "deny" },
        { "name": "GITHUB_TOKEN", "mode": "mask", "injectHosts": ["api.github.com"] }
      ]
    },
    "network": {
      "tlsTerminate": {},
      "allowedDomains": ["api.github.com"]
    }
  }
}
```

O `name` deve começar com uma letra ou um sublinhado e conter apenas letras, dígitos e sublinhados. O Claude Code mescla os arrays de todos os escopos de configuração que a sessão carrega e aplica `deny` quando a mesma variável aparece com os dois modos.

A substituição de `mask` ocorre somente por meio do proxy do sandbox, então defina [`sandbox.network.tlsTerminate`](#sandbox-network-tlsterminate), ou [`allowPlaintextInject`](#sandbox-credentials-allowplaintextinject) para redes de teste HTTP simples. O Claude Code aceita, mas ignora, os campos de `mask` em uma entrada `deny`.

#### Campos mask para variáveis de ambiente

Uma entrada `mask` aceita esses campos opcionais. Sem `extract` ou `decode`, Claude Code substitui todo o valor por um sentinela. `extract` e `decode` não podem ser combinados na mesma entrada.

| Campo | Tipo | O que faz |
| :- | :- | :- |
| `extract` | string, uma expressão regular com pelo menos um grupo de captura | Mascara apenas o texto capturado pelo grupo 1 de cada correspondência, como a senha dentro de uma string de conexão `DATABASE_URL`, para que o restante do valor continue analisável |
| `onExtractNoMatch` | `"warn"`, `"deny"` ou `"error"`; padrão `"warn"`. Em uma entrada com `decode`, somente `"warn"` é aceito | O que acontece quando `extract` não corresponde a nada. `warn` repassa a variável sem máscara, `deny` a remove do ambiente com que os comandos em sandbox iniciam, e `error` interrompe a configuração do sandbox até que você corrija a configuração |
| `decode` | a string `"jwt"` | Verifica se o valor inteiro é um JWT e o substitui por um token falso estruturalmente válido que o código ainda consegue decodificar. O proxy injeta o token real inteiro no tráfego de saída. Um valor que não é verificado é repassado sem máscara, com um aviso |
| `maskClaims` | array de strings, pelo menos um nome de claim; requer `decode` | Mascara apenas as claims de nível superior nomeadas do payload dentro do JWT decodificado e reconstrói o token em torno do payload modificado, para que as outras claims continuem legíveis. Quando nenhuma claim nomeada corresponde, a variável é repassada sem máscara, com um aviso |
| `injectHosts` | array de strings, cada uma um host que [`sandbox.network.allowedDomains`](#sandbox-network-alloweddomains) também permite | Lista os hosts em que o proxy do sandbox injeta o valor real. Para a maioria das variáveis sem `injectHosts`, o proxy pode injetar o valor real nas requisições para qualquer host permitido, então defina-o em cada entrada. A correspondência ignora portas. Escreva um destino IPv6 como o endereço compactado simples, como `"::1"`, sem colchetes |

Isso mascara apenas a senha dentro de `DATABASE_URL`, desdefine a variável se o padrão não corresponder a nada e mascara um JWT em `SERVICE_JWT` enquanto deixa cada claim exceto `api_key` legível:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "envVars": [
        {
          "name": "DATABASE_URL",
          "mode": "mask",
          "extract": "://[^:]+:([^@]+)@",
          "onExtractNoMatch": "deny"
        },
        {
          "name": "SERVICE_JWT",
          "mode": "mask",
          "decode": "jwt",
          "maskClaims": ["api_key"]
        }
      ]
    }
  }
}
```

### `sandbox.credentials.allowPlaintextInject`

Permita substituição `mask` em requisições HTTP simples bem como HTTPS terminado em TLS. Em HTTP simples a identidade upstream não é verificada e a credencial viaja em texto claro, então deixe isso desativado fora de redes de teste confiáveis.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code permite substituição `mask` em requisições HTTP simples bem como HTTPS terminado em TLS
  * `false`: Claude Code permite substituição `mask` apenas em HTTPS terminado em TLS
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "allowPlaintextInject": true
    }
  }
}
```

### `sandbox.credentials.awsPairs`

Agrupe variáveis de ambiente mascaradas que formam uma única credencial AWS, para que o proxy do sandbox possa assinar novamente as requisições SigV4. Se você mascarar apenas a chave secreta, as requisições falham na AWS. O Claude Code vincula automaticamente o trio convencional `AWS_ACCESS_KEY_ID`, `AWS_SECRET_ACCESS_KEY` e `AWS_SESSION_TOKEN` quando você mascara os valores inteiros deles, então você só precisa desta chave para outros nomes.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: array de objetos, cada um com `accessKeyIdVar`, `secretAccessKeyVar` e opcionalmente `sessionTokenVar`, nomeando entradas `sandbox.credentials.envVars`
* **Padrão**: não definido, então apenas o trio convencional é emparelhado

Isso vincula três variáveis com nomes personalizados em uma credencial AWS para re-assinatura:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "awsPairs": [
        {
          "accessKeyIdVar": "MY_KEY_ID",
          "secretAccessKeyVar": "MY_SECRET_KEY",
          "sessionTokenVar": "MY_SESSION_TOKEN"
        }
      ]
    }
  }
}
```

Cada variável nomeada deve ser uma entrada `mask` de valor inteiro em [`sandbox.credentials.envVars`](#sandbox-credentials-envvars), sem `extract` ou `decode`, e pode preencher apenas um slot em todos os pares. Estas regras também se aplicam:

* O proxy pode reassinar requisições nos hosts listados em `injectHosts` da entrada do ID da chave de acesso
* Para AWS STS e IAM, o proxy reassina somente chamadas `GetCallerIdentity`, a menos que essa lista `injectHosts` contenha o nome exato do host, como `sts.us-east-1.amazonaws.com`. Outras chamadas podem retornar credenciais que o sandbox não consegue mascarar. Definir a lista substitui o padrão, então mantenha nela os outros hosts da chave
* Quando `sessionTokenVar` está definido, o proxy envia o token real como `x-amz-security-token` em requisições re-assinadas
* Nomear qualquer uma das variáveis convencionais em um par substitui o emparelhamento automático

### `sandbox.credentials.sigv4`

Escolha o que o proxy do sandbox faz com três formas de requisição da AWS que ele não consegue [assinar novamente](#sandbox-credentials-awspairs): `streaming` para uploads por streaming aws-chunked, `presigned` para URLs pré-assinadas e `sigv4a` para assinaturas assimétricas SigV4A. Isso se aplica somente a requisições assinadas com o ID de chave de acesso placeholder de um par mascarado.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: object com `streaming`, `presigned` e `sigv4a`, cada um com um destes valores:
  * `"deny"`: o proxy falha a requisição
  * `"passthrough"`: o proxy encaminha a requisição assinada com o espaço reservado mascarado, então a ferramenta recebe a própria rejeição da AWS
* **Padrão**: não definido, então cada forma é `"deny"`

Isso encaminha uploads de streaming em vez de falhá-los no proxy:

```json settings.json theme={null}
{
  "sandbox": {
    "credentials": {
      "sigv4": {
        "streaming": "passthrough"
      }
    }
  }
}
```

### `sandbox.network`

Controle quais hosts, portas e sockets os comandos em sandbox podem acessar. O sandbox roteia o tráfego de saída por um proxy que aplica essas listas; consulte [como novos hosts são aprovados](https://code.claude.com/docs/pt/sandbox-reference.md#hosts-outside-your-allowed-domains).

* **Escopo**: [`Any file`](#scopes). `strictAllowlist`, `allowManagedDomainsOnly` e `tlsTerminate` são lidos de menos fontes, como suas entradas dizem.
* **Tipo**: object com as sub-chaves abaixo
* **Padrão**: não definido, então nenhum domínio é pré-permitido e seu modo de permissão decide [o que acontece com cada novo host](https://code.claude.com/docs/pt/sandbox-reference.md#hosts-outside-your-allowed-domains)

Isso pré-autoriza GitHub e npm, bloqueia `uploads.github.com` e deixa comandos se vincularem a localhost:

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org"],
      "deniedDomains": ["uploads.github.com"],
      "allowLocalBinding": true
    }
  }
}
```

O Claude Code mescla as subchaves de array entre os escopos de configuração, então um projeto pode adicionar domínios à sua lista de usuário, a menos que o Claude Code [ignore as entradas do repositório](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox). O Claude Code adiciona às listas de domínios as [regras de permissão](https://code.claude.com/docs/pt/sandbox-reference.md#permission-rules) allow e deny de `WebFetch(domain:...)` das suas configurações.

### `sandbox.network.allowUnixSockets`

Liste os caminhos de socket Unix aos quais comandos em sandbox podem se conectar em macOS. Claude Code ignora essa lista no Linux e WSL2, onde o filtro seccomp não consegue inspecionar caminhos de socket; use [`allowAllUnixSockets`](#sandbox-network-allowallunixsockets) em vez disso.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: array de strings, cada uma um caminho de socket
* **Padrão**: não definido, então o sandbox macOS bloqueia cada socket Unix

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowUnixSockets": ["~/.ssh-agent.sock"]
    }
  }
}
```

Um caminho de socket pode conceder acesso amplo: permitir `/var/run/docker.sock`, por exemplo, deixa um comando em sandbox controlar o daemon do Docker.

### `sandbox.network.allowAllUnixSockets`

Permite que comandos em sandbox se conectem a todos os sockets Unix, incluindo o socket do Docker, o que pode dar controle do host. No Linux e no WSL2, o filtro seccomp do sandbox bloqueia chamadas `socket(AF_UNIX, ...)`, então use esta chave para permitir sockets Unix nesses sistemas.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: booleano
  * `true`: os comandos no sandbox podem se conectar a todos os sockets Unix. No Linux e no WSL2, eles também podem se conectar a sockets de VM, a família de endereços `AF_VSOCK`
  * `false`: o sandbox bloqueia conexões de sockets Unix: no macOS, exceto os caminhos em `allowUnixSockets`, e no Linux e no WSL2 por meio do filtro seccomp
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowAllUnixSockets": true
    }
  }
}
```

No WSL2, `true` também reabre o socket interop que inicia binários Windows como `cmd.exe` e `powershell.exe`.

### `sandbox.network.allowLocalBinding`

Permite que comandos em sandbox no macOS escutem em portas de rede, por exemplo para iniciar um servidor de desenvolvimento, e se conectem a qualquer porta no localhost. Um comando que escuta em um endereço que não é de loopback aceita conexões de outras máquinas. Um serviço no localhost sem autenticação, como um depurador, pode agir em nome do comando fora do sandbox.

A chave não tem efeito no Linux e no WSL2, onde cada comando em sandbox tem sua própria interface de loopback. Para acessar um servidor no host a partir do Linux ou do WSL2, consulte [Um comando em sandbox não consegue acessar um servidor no localhost](https://code.claude.com/docs/pt/sandbox-troubleshooting.md#a-command-fails-to-reach-a-server-on-localhost).

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: Boolean
  * `true`: comandos em sandbox em macOS podem escutar em qualquer endereço local e se conectar a qualquer porta em localhost
  * `false`: comandos em sandbox em macOS não podem escutar em uma porta nem se conectar diretamente a servidores em localhost
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowLocalBinding": true
    }
  }
}
```

### `sandbox.network.allowMachLookup`

Liste nomes de serviços XPC e Mach adicionais que o sandbox do macOS pode consultar. Ferramentas que se comunicam por XPC, como o iOS Simulator ou o Playwright, precisam que seus serviços estejam listados aqui. Os comandos em sandbox podem alcançar, fora do sandbox, cada serviço que você listar, e o sandbox não restringe o que esses serviços fazem por esses comandos.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox)
* **Tipo**: array de strings, cada uma um nome de serviço; um único `*` final corresponde a um prefixo e `"*"` sozinho corresponde a cada serviço
* **Padrão**: não definido

Isto permite todos os serviços sob o prefixo `com.apple.CoreSimulator.`:

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowMachLookup": ["com.apple.CoreSimulator.*"]
    }
  }
}
```

### `sandbox.network.allowedDomains`

Pré-permita domínios para o tráfego de saída dos comandos em sandbox, para que o sandbox não exiba prompts para eles. Curingas como `*.example.com` correspondem a subdomínios, e um sufixo `:port` opcional limita uma entrada a uma porta. Uma entrada sem porta corresponde a todas as portas, então uma entrada `localhost` ou de IP sem porta corresponde a todos os serviços ali.

Uma entrada de domínio sem curinga corresponde apenas ao host exato que ela nomeia, então `bitbucket.org` não corresponde a `ssh.bitbucket.org`, o host SSH do Bitbucket Cloud. Para corresponder a um domínio e seus subdomínios, liste tanto `example.com` quanto `*.example.com`. Um `*` no meio ou no final de um nome, como em `example.*`, não corresponde a nada.

* **Escopo**: [`Any file`](#scopes), com [limites nas configurações de projeto e locais](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox). Somente as configurações gerenciadas quando [`allowManagedDomainsOnly`](#sandbox-network-allowmanageddomainsonly) está definida.
* **Tipo**: array de strings, cada uma um domínio, padrão curinga ou literal IP, com um sufixo `:port` opcional
* **Padrão**: não definido, então seu modo de permissão decide [o que acontece com cada novo host](https://code.claude.com/docs/pt/sandbox-reference.md#hosts-outside-your-allowed-domains)

Isso pré-autoriza GitHub em cada porta, cada subdomínio npm e um host API em porta 443 apenas:

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowedDomains": ["github.com", "*.npmjs.org", "api.example.com:443"]
    }
  }
}
```

Escreva literais IPv6 entre colchetes, com uma porta opcional: `"[::1]"` permite todas as portas e `"[::1]:443"`, uma porta. Se `claude doctor` relatar `Sandbox network domain entries have unreliable spellings`, aplique a correção que ele exibe.

### `sandbox.network.deniedDomains`

Bloqueia domínios para o tráfego de saída dos comandos em sandbox, usando a mesma sintaxe de curinga, porta e IPv6 de [`allowedDomains`](#sandbox-network-alloweddomains). Um domínio negado continua bloqueado mesmo quando uma entrada de `allowedDomains` também corresponde a ele. Uma entrada de domínio sem curinga bloqueia apenas o host exato que ela nomeia, então `bitbucket.org` não bloqueia `ssh.bitbucket.org`, o host SSH do Bitbucket Cloud. Para bloquear ambos e todos os outros subdomínios, liste `bitbucket.org` e `*.bitbucket.org`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings, cada uma um domínio, padrão curinga ou literal IP, com um sufixo `:port` opcional
* **Padrão**: não definido

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "deniedDomains": ["sensitive.cloud.example.com"]
    }
  }
}
```

O Claude Code mescla esta lista de todas as fontes de configuração que a sessão carrega, mesmo quando `allowManagedDomainsOnly` está definida.

Uma entrada escrita com o ponto final que marca um nome de domínio totalmente qualificado, como `example.com.`, bloqueia as mesmas conexões que `example.com`.

### `sandbox.network.strictAllowlist`

Nega aos comandos em sandbox o acesso a hosts fora da allowlist em vez de solicitar aprovação. A allowlist é composta por [`allowedDomains`](#sandbox-network-alloweddomains) mais os domínios das regras allow `WebFetch(domain:...)` nas suas configurações, ou apenas as entradas das configurações gerenciadas quando [`allowManagedDomainsOnly`](#sandbox-network-allowmanageddomainsonly) está definida. Com esta chave ativada, o Claude Code ignora as entradas de allowlist de um repositório e os [domínios permitidos por comando](https://code.claude.com/docs/pt/sandbox-reference.md#per-command-allowed-domains-in-auto-mode) do modo auto.

* **Escopo**: [`User or managed`](#scopes) e `--settings`. Um repositório não pode ativá-la nem desativá-la.
* **Tipo**: Boolean
  * `true`: Claude Code nega acesso de comandos em sandbox a hosts fora da allowlist
  * `false`: o Claude Code permite, pergunta a você sobre ou recusa um host fora da allowlist [conforme o modo de permissão](https://code.claude.com/docs/pt/sandbox-reference.md#hosts-outside-your-allowed-domains), a menos que uma configuração como [`allowManagedDomainsOnly`](#sandbox-network-allowmanageddomainsonly) o recuse primeiro
* **Padrão**: `false`

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "strictAllowlist": true
    }
  }
}
```

Ferramentas em processo, como `WebFetch`, continuam seguindo suas [regras de permissão](https://code.claude.com/docs/pt/sandbox-reference.md#permission-rules). Quando qualquer uma das fontes respeitadas define a chave `strictAllowlist` como `true`, ela permanece ativada.

### `sandbox.network.allowManagedDomainsOnly`

Restrinja a allowlist de rede ao que as configurações gerenciadas definem. O sandbox então honra apenas entradas allow gerenciadas, como `allowedDomains` e regras allow `WebFetch(domain:...)`, e bloqueia um domínio não permitido automaticamente.

Por padrão, a ferramenta `WebFetch` não lê esta chave, então suas próprias [regras de permissão](https://code.claude.com/docs/pt/permissions.md#webfetch) continuam se aplicando.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Boolean
  * `true`: o sandbox honra apenas entradas allow gerenciadas e bloqueia automaticamente um domínio não permitido
  * `false`: domínios de outros arquivos de configurações podem ser mesclados na allowlist
* **Padrão**: `false`

Isso bloqueia a allowlist para GitHub e npm e ignora qualquer domínio que desenvolvedores adicionem:

```json managed-settings.json theme={null}
{
  "sandbox": {
    "network": {
      "allowManagedDomainsOnly": true,
      "allowedDomains": ["github.com", "*.npmjs.org"]
    }
  }
}
```

Enquanto a chave for `true`, o Claude Code ignora [algumas configurações do repositório](https://code.claude.com/docs/pt/sandbox-admin-config.md#repository-settings-under-an-admin-required-sandbox) e os [domínios permitidos por comando](https://code.claude.com/docs/pt/sandbox-reference.md#per-command-allowed-domains-in-auto-mode) do modo auto, e somente as configurações gerenciadas podem definir uma [porta de proxy](#sandbox-network-httpproxyport).

Os domínios negados continuam sendo mesclados de todas as fontes que a sessão carrega. Consulte [Limitar quais configurações do sandbox os desenvolvedores podem alterar](https://code.claude.com/docs/pt/sandbox-admin-config.md#keep-developers-from-widening-the-policy).

### `sandbox.network.httpProxyPort`

Aponte o sandbox para seu próprio proxy HTTP em vez do que Claude Code executa. Organizações fazem isso para inspecionar tráfego HTTPS, aplicar suas próprias regras de filtragem ou registrar requisições em log. Seu proxy assume a filtragem, e Claude Code deixa de aplicar suas listas de domínios e prompts de rede ao tráfego enviado para lá. Quando não definido, Claude Code inicia seu próprio proxy para tráfego HTTP.

* **Escopo**: [`Any file`](#scopes). Somente configurações gerenciadas quando [`allowManagedDomainsOnly`](#sandbox-network-allowmanageddomainsonly) está definida. O Claude Code ignora uma porta nas configurações de projeto e locais nestes casos:
  * A chave [`allowUnsandboxedCommands`](https://code.claude.com/docs/pt/sandbox-admin-config#repository-settings-under-an-admin-required-sandbox) é `false` nas configurações gerenciadas, ou em `--settings`, a menos que as configurações gerenciadas a definam como `true`
  * A chave [`strictAllowlist`](#sandbox-network-strictallowlist) está ativada
  * As configurações gerenciadas ou `--settings` negam um domínio
* **Tipo**: number, uma porta TCP local
* **Padrão**: não definido, então Claude Code executa seu próprio proxy

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "httpProxyPort": 8080
    }
  }
}
```

Defina também [`socksProxyPort`](#sandbox-network-socksproxyport) se o seu proxy deve transportar tráfego SOCKS. Caso contrário, os comandos podem usar o proxy integrado para o tráfego SOCKS. Se a sua rede exige um proxy corporativo, configure o seu proxy para encaminhar para ele.

Para um proxy em outra máquina, defina [`HTTPS_PROXY`](https://code.claude.com/docs/pt/network-config#proxy-configuration) em vez disso.

### `sandbox.network.socksProxyPort`

Aponte o sandbox para seu próprio proxy SOCKS5 em vez do que Claude Code executa. Seu proxy assume a filtragem, e Claude Code deixa de aplicar suas listas de domínios e prompts de rede ao tráfego enviado para lá. Quando não definido, Claude Code inicia seu próprio proxy para tráfego SOCKS.

* **Escopo**: [`Any file`](#scopes), com os mesmos limites de [`httpProxyPort`](#sandbox-network-httpproxyport)
* **Tipo**: number, uma porta TCP local
* **Padrão**: não definido, então Claude Code executa seu próprio proxy

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "socksProxyPort": 8081
    }
  }
}
```

### `sandbox.network.tlsTerminate`

Faz o proxy do sandbox terminar o TLS para que ele possa ler o conteúdo das requisições HTTPS. Isso é experimental, e a [substituição de credenciais](#sandbox-credentials) `mask` exige isso. A terminação TLS não adiciona filtragem de conteúdo. Defina `{}` para gerar uma autoridade certificadora efêmera para a sessão, ou defina `caCertPath` e `caKeyPath` para usar a sua própria.

* **Escopo**: [`User or managed`](#scopes). Um repositório não pode ativá-lo ou fornecer uma autoridade certificadora.
* **Tipo**: object com strings opcionais `caCertPath` e `caKeyPath`, cada uma um caminho de arquivo
* **Padrão**: não definido, então o proxy não termina ou inspeciona TLS

```json settings.json theme={null}
{
  "sandbox": {
    "network": {
      "tlsTerminate": {}
    }
  }
}
```

Quando mais de uma fonte honrada a define, Claude Code usa o valor da fonte com maior precedência: configurações gerenciadas, depois a flag `--settings`, depois configurações de usuário.

## Memória e contexto

Controle o que o Claude Code carrega no contexto, como ele compacta e onde mantém a memória e os planos. Consulte [Gerenciar o contexto](https://code.claude.com/docs/pt/context-window.md) e [Memória](https://code.claude.com/docs/pt/memory.md).

### `autoCompactEnabled`

Faz o Claude Code [compactar a conversa automaticamente](https://code.claude.com/docs/pt/context-window.md#when-your-context-fills-up) quando o contexto se aproxima da [janela de compactação automática](#autocompactwindow). Aparece em `/config` como **Auto-compact**, e alterná-la ali grava esta chave nas suas configurações de usuário.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o Claude Code compacta a conversa automaticamente quando o contexto se aproxima da janela de compactação automática
  * `false`: o Claude Code não compacta automaticamente
* **Padrão**: `true`
* **Substituições por sessão**: [`DISABLE_AUTO_COMPACT`](https://code.claude.com/docs/pt/env-vars) desativa a compactação automática para uma sessão; qualquer uma das duas que a desative, a outra não consegue reativá-la

```json settings.json theme={null}
{
  "autoCompactEnabled": false
}
```

O comando manual `/compact` continua funcionando enquanto a compactação automática está desativada. Se você desativar a compactação automática, a [compactação em ociosidade](#idlecompaction) também é desativada.

### `autoCompactWindow`

Define o quanto a janela de contexto fica cheia antes de o Claude Code [compactar automaticamente](https://code.claude.com/docs/pt/context-window.md#when-your-context-fills-up).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: número de tokens, no mínimo `100000`. O Claude Code limita o valor à janela de contexto do seu modelo; a [visão geral dos modelos](https://platform.claude.com/docs/en/about-claude/models/overview) lista a janela de cada modelo
* **Padrão**: não definido, então o Claude Code escolhe uma [janela ajustada ao seu modelo](https://code.claude.com/docs/pt/model-config.md#default-auto-compact-thresholds)
* **Substituições por sessão**: um tamanho que você passa para [`--autocompact`](https://code.claude.com/docs/pt/cli-reference#cli-flags) tem precedência sobre esta chave para uma sessão, e [`CLAUDE_CODE_AUTO_COMPACT_WINDOW`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre ambos, a menos que o Claude Code [ignore o valor da variável](https://code.claude.com/docs/pt/model-config.md#claude_code_auto_compact_window-values)

```json settings.json theme={null}
{
  "autoCompactWindow": 500000
}
```

O comando [`/autocompact`](https://code.claude.com/docs/pt/commands#all-commands) salva uma janela para o modelo atual em [`modelSettings`](#modelsettings), que tem precedência sobre esta chave no mesmo arquivo para esse modelo. [Definir a janela de compactação automática](https://code.claude.com/docs/pt/model-config.md#set-the-auto-compact-window) explica como o comando, a flag, a variável e a configuração interagem.

Para alterar a janela do modelo atual a partir de uma sessão no terminal, você também pode executar `/config` e escolher um tamanho na linha **Auto-compact window**. O Claude Code salva sua escolha para esse modelo em [`modelSettings`](#modelsettings). A linha requer o Claude Code v2.1.334 ou posterior.

### `autoMemoryDirectory`

Armazena a [memória automática](https://code.claude.com/docs/pt/memory.md#storage-location) em um diretório de sua escolha em vez do padrão por projeto.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um caminho de diretório absoluto ou com prefixo `~/`
* **Padrão**: não definido, então o Claude Code usa `~/.claude/projects/<project>/memory/`

```json settings.json theme={null}
{
  "autoMemoryDirectory": "~/my-memory-dir"
}
```

Em configurações de projeto ou locais, o Claude Code respeita esta chave sob a mesma [regra de confiança do workspace que os hooks](https://code.claude.com/docs/pt/permissions.md#what-runs-before-you-trust-a-folder), já que um repositório clonado pode fornecer esses arquivos.

### `autoMemoryEnabled`

Ativa ou desativa a [memória automática](https://code.claude.com/docs/pt/memory.md#enable-or-disable-auto-memory). Quando `false`, o Claude não lê nem grava no diretório de memória automática. Você também pode alterná-la com `/memory` durante uma sessão, o que grava esta chave nas suas configurações de usuário.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o mesmo que não definido; a memória automática permanece ativada, a menos que algo com prioridade sobre esta chave a desative para a sessão, como `--bare`, o modo seguro ou `CLAUDE_CODE_DISABLE_AUTO_MEMORY`
  * `false`: o Claude não lê nem grava no diretório de memória automática
* **Padrão**: `true`
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_AUTO_MEMORY`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre esta chave para uma sessão, em qualquer direção

```json settings.json theme={null}
{
  "autoMemoryEnabled": false
}
```

### `bashOutputMaxChars`

Define quantos caracteres da saída de um comando Bash ou PowerShell bem-sucedido [o Claude recebe inline](https://code.claude.com/docs/pt/tools-reference.md#output-limits). Quando a saída ultrapassa o limite, o Claude Code a salva em um arquivo e o Claude recebe uma prévia curta mais o caminho do arquivo. Aumente o limite quando a saída de comandos, como um build detalhado ou o log completo de uma suíte de testes, ultrapassar rotineiramente o padrão e você quiser que o Claude a leia sem abrir o arquivo. Requer o Claude Code v2.1.261 ou posterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: número de caracteres, um inteiro positivo. O Claude Code restringe o valor ao intervalo de `4000` a `128000`
* **Padrão**: não definido, então o Claude recebe até 30.000 caracteres inline

```json settings.json theme={null}
{
  "bashOutputMaxChars": 100000
}
```

Quando você define esta chave, o Claude Code ignora a variável de ambiente [`BASH_MAX_OUTPUT_LENGTH`](https://code.claude.com/docs/pt/env-vars).

### `claudeMd`

Injeta instruções no estilo CLAUDE.md como memória gerenciada pela organização sem implantar um arquivo separado. O Claude Code carrega o texto como uma entrada de memória gerenciada antes dos arquivos CLAUDE.md de usuário e de projeto.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: string, o texto de um arquivo CLAUDE.md; escreva-o como escreveria o arquivo, incluindo markdown, com quebras de linha como `\n`
* **Padrão**: não definido

Este exemplo implanta duas regras como uma lista markdown curta:

```json managed-settings.json theme={null}
{
  "claudeMd": "# Engineering rules\n\n- Always run make lint before committing.\n- Never push directly to main."
}
```

Consulte [Implantar CLAUDE.md para toda a organização](https://code.claude.com/docs/pt/memory.md#deploy-organization-wide-claude-md).

### `claudeMdExcludes`

Ignora arquivos `CLAUDE.md` específicos quando o Claude Code carrega a [memória](https://code.claude.com/docs/pt/memory.md#exclude-specific-claude-md-files). Em um monorepo grande, use-a para ignorar arquivos CLAUDE.md de outras equipes que não são relevantes para o seu trabalho; [Excluir arquivos CLAUDE.md irrelevantes](https://code.claude.com/docs/pt/large-codebases.md#exclude-irrelevant-claude-md-files), no guia de bases de código grandes, detalha esse caso. Os padrões são comparados com caminhos absolutos de arquivos.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings, cada uma um padrão glob ou caminho absoluto
* **Padrão**: não definido, então o Claude Code carrega todos os CLAUDE.md que encontrar

```json settings.json theme={null}
{
  "claudeMdExcludes": ["**/vendor/**/CLAUDE.md"]
}
```

As exclusões se aplicam apenas a arquivos de memória de usuário, de projeto e locais; arquivos CLAUDE.md de política gerenciada não podem ser excluídos.

### `env`

Define variáveis de ambiente para cada sessão e para os subprocessos que o Claude Code inicia a partir dela. A maioria das variáveis na [referência de variáveis de ambiente](https://code.claude.com/docs/pt/env-vars.md) pode ir aqui, e é assim que você aplica uma delas a todas as sessões ou a distribui para a sua equipe. Configurações de projeto e locais não podem definir [algumas delas](#variables-claude-code-ignores-in-env).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto que mapeia nomes de variáveis para valores string
* **Padrão**: não definido

Este exemplo desativa a compactação automática e encaminha as requisições de API por um proxy:

```json settings.json theme={null}
{
  "env": {
    "DISABLE_AUTO_COMPACT": "1",
    "ANTHROPIC_BASE_URL": "https://proxy.example.com"
  }
}
```

#### Como os valores de `env` interagem com o seu shell

* Um valor aqui sobrescreve a mesma variável exportada no seu shell e, quando mais de um arquivo de configurações define uma variável, aplica-se o de [maior precedência](https://code.claude.com/docs/pt/settings.md#settings-precedence). [Variáveis que o Claude Code ignora em `env`](#variables-claude-code-ignores-in-env) lista as exceções.
* Quando o aplicativo Claude Desktop ou um executor de [ambiente auto-hospedado](https://code.claude.com/docs/pt/self-hosted-environments) inicia a sessão, o ambiente de inicialização que ele constrói tem precedência. O Claude Code ignora um valor de `env` de um arquivo de configurações para a maioria das variáveis que esse ambiente já define. O [log de depuração](https://code.claude.com/docs/pt/debug-your-config.md) pode nomear uma variável ignorada.

  As configurações gerenciadas de uma [fonte de administrador](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) sobrescrevem o ambiente de inicialização das sessões locais da aba Code para algumas variáveis de confiança TLS, como `CLAUDE_CODE_CERT_STORE`, `NODE_EXTRA_CA_CERTS` e `NODE_TLS_REJECT_UNAUTHORIZED`. Requer o Claude Code v2.1.314 ou posterior.
* Para cancelar uma exportação do shell, defina a variável como `""`. O Claude Code trata um valor vazio como não definido para a seleção de provedor, e os subprocessos herdam o valor vazio.
* `NO_COLOR` e `FORCE_COLOR` definidas aqui alcançam apenas subprocessos. Para alterar as cores da própria interface do Claude Code, defina-as no seu shell antes de iniciar o `claude`.
* Os valores aqui ficam em texto simples no arquivo de configurações e alcançam todos os subprocessos que o Claude Code inicia. Para um token bearer OTLP que é rotacionado, use [`otelHeadersHelper`](#otelheadershelper); para credenciais de API, use [`apiKeyHelper`](#apikeyhelper).

#### Quando o Claude Code aplica os valores de `env`

* De configurações de usuário e configurações gerenciadas: na inicialização e, novamente, em uma sessão local em execução quando uma alteração salva modifica o `env` mesclado.
* De `--settings`: na inicialização.
* De configurações de projeto e locais: depois que você confia no workspace, ou na inicialização no modo `-p`, que pula o diálogo de confiança. Uma [sessão local](https://code.claude.com/docs/pt/glossary.md#cloud-session) em execução reaplica os valores quando uma alteração salva modifica o `env` mesclado.
* Variáveis que o Claude Code classifica como seguras, como seleção de modelo, timeouts e limites, e alternâncias de recursos: na inicialização, a partir de todos os arquivos de configurações, exceto as [variáveis que configurações de projeto e locais não podem definir](#variables-claude-code-ignores-in-env).
* Depois que você [move a sessão com `/cd`](https://code.claude.com/docs/pt/permissions#move-the-session-to-another-directory) na v2.1.246 ou posterior: os valores de `env` de projeto e locais do novo diretório, somados aos do diretório anterior.

#### Variáveis que o Claude Code ignora em `env`

* Configurações de projeto e locais não podem definir variáveis que um repositório clonado não deveria controlar; defina-as no seu shell, nas configurações de usuário ou nas configurações gerenciadas. O Claude Code descarta cada uma delas, exceto alguns valores que desativam a telemetria, e registra um aviso que você pode ver com `claude --debug`. Elas incluem:

  * Variáveis que escolhem onde o Claude Code armazena ou grava seus próprios arquivos: `CLAUDE_CONFIG_DIR`, `CLAUDE_CODE_TMPDIR` e as variáveis de diretório do sistema operacional, como `HOME`, `TMPDIR`, `TMP`, `TEMP` e a família `XDG_*`.
  * Variáveis do Windows que escolhem os programas e a configuração de toda a máquina para os processos que o Claude Code inicia, como `SystemRoot`, `ComSpec`, `ProgramData`, `LOCALAPPDATA`, `PATHEXT`, `PSModulePath` e a família `ProgramFiles`.
  * Variáveis que exportam o conteúdo da sessão: [`OTEL_LOG_RAW_API_BODIES`](https://code.claude.com/docs/pt/env-vars#variables) e o par de rastreamento beta detalhado `ENABLE_BETA_TRACING_DETAILED` e `BETA_TRACING_ENDPOINT`.
  * As variáveis do [exportador OpenTelemetry](https://code.claude.com/docs/pt/monitoring-usage.md) que ativam a telemetria, escolhem para onde ela vai ou escolhem qual conteúdo ela captura:

    * `CLAUDE_CODE_ENABLE_TELEMETRY`, mais o par beta de telemetria aprimorada `CLAUDE_CODE_ENHANCED_TELEMETRY_BETA` e `ENABLE_ENHANCED_TELEMETRY_BETA`
    * Os seletores de exportador `OTEL_LOGS_EXPORTER`, `OTEL_METRICS_EXPORTER` e `OTEL_TRACES_EXPORTER`
    * As variáveis de conteúdo `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_ASSISTANT_RESPONSES`, `OTEL_LOG_TOOL_CONTENT` e `OTEL_LOG_TOOL_DETAILS`
    * Variáveis `OTEL_EXPORTER_OTLP_*` cujos nomes terminam em `_ENDPOINT`, `_HEADERS`, `_PROTOCOL`, `_CERTIFICATE`, `_CLIENT_KEY` ou `_INSECURE`, nas formas genérica e por sinal, como `OTEL_EXPORTER_OTLP_ENDPOINT` e `OTEL_EXPORTER_OTLP_METRICS_HEADERS`
    * `OTEL_EXPORTER_PROMETHEUS_HOST` e `OTEL_EXPORTER_PROMETHEUS_PORT`
    * `OTEL_RESOURCE_INCLUDE_HOST`, que [adiciona o nome e o ID da máquina](https://code.claude.com/docs/pt/monitoring-usage.md#identify-the-machine-a-session-ran-on)

    Apenas estes valores ainda se aplicam a partir de configurações de projeto e locais, porque desativam algo: `none` para os três seletores de exportador, e um valor de desativação como `0` para `OTEL_LOG_USER_PROMPTS`, `OTEL_LOG_TOOL_CONTENT` e `OTEL_LOG_TOOL_DETAILS`. Esse valor sobrescreve a mesma variável nas suas configurações de usuário, mas não uma que seja definida pelo ambiente a partir do qual você inicia o Claude Code, por um arquivo `--settings` ou pelas configurações gerenciadas.

    Quando um arquivo de configurações de projeto ou local define uma variável deste grupo, uma sessão interativa local mostra um aviso na inicialização. Execute `/status` ou `claude doctor` para ver quais o Claude Code ignorou e quais desativaram a telemetria; ambos listam nomes, nunca valores. Uma execução não interativa com `-p` ou uma sessão do Agent SDK não mostra aviso, então verifique se o seu coletor ainda recebe dados depois de atualizar. Se não receber, defina as variáveis nas suas configurações de usuário, nas configurações gerenciadas, no ambiente do job ou em um arquivo que você passe com `--settings`.

    Ignorar este grupo em configurações de projeto e locais requer o Claude Code v2.1.282 ou posterior.
  * Variáveis que alteram como o Claude Code inicia ou sincroniza, como `CLAUDE_CODE_PROCESS_WRAPPER`, `CLAUDE_CODE_SYNC_SKILLS`, `CLAUDE_CODE_SYNC_PLUGINS`, `CLAUDE_CODE_PLUGIN_CACHE_DIR` e `CLAUDE_CODE_PLUGIN_SEED_DIR`.
  * Variáveis que definem o seu login no claude.ai, como [`CLAUDE_CODE_OAUTH_TOKEN`, `CLAUDE_CODE_OAUTH_REFRESH_TOKEN` e `CLAUDE_CODE_OAUTH_SCOPES`](https://code.claude.com/docs/pt/env-vars#variables).
  * A variável do [modo de leitor de tela](https://code.claude.com/docs/pt/accessibility.md) `CLAUDE_AX_SCREEN_READER` e as outras variáveis cujos nomes começam com `CLAUDE_AX_`, como [`CLAUDE_AX_STARTUP_QUIET_MS`](https://code.claude.com/docs/pt/env-vars#variables).
  * [`CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS`](https://code.claude.com/docs/pt/env-vars#variables), que define o temporizador de um diálogo não respondido.
  * [`CLAUDE_CODE_DISABLE_ATTACHMENTS`](https://code.claude.com/docs/pt/env-vars#variables), que desativa o processamento de anexos.
  * [`CLAUDE_CODE_DISABLE_FILE_MENTIONS`](https://code.claude.com/docs/pt/env-vars#variables), que impede o Claude Code de expandir menções `@` de arquivos e diretórios.

  Antes da v2.1.251, configurações de projeto e locais também podiam definir as variáveis desta lista que escolhem onde o Claude Code grava seus arquivos ou que exportam o conteúdo da sessão, exceto `HOME` e `XDG_CONFIG_HOME`. Antes da v2.1.290, também podiam definir as variáveis de temporizador de diálogo e `CLAUDE_CODE_DISABLE_ATTACHMENTS`.
* Você pode ativar o [Code Mode](https://code.claude.com/docs/pt/code-mode.md) com [`CLAUDE_CODE_EXPERIMENTAL_CODE_MODE`](https://code.claude.com/docs/pt/env-vars#variables) a partir do seu shell, das configurações de usuário ou de um arquivo `--settings`, e não a partir de configurações gerenciadas, de projeto ou locais. Com um `0` em qualquer uma das três primeiras fontes ou nas configurações gerenciadas, o Code Mode permanece desativado, independentemente do que você definir em outro lugar. Quando as configurações gerenciadas contêm um `1`, defina o seu próprio `1` nas configurações de usuário, porque um `1` no seu shell é ignorado
* Variáveis de identidade pertencentes aos ambientes de hospedagem do Claude Code, como `CLAUDE_CODE_REMOTE` e `CLAUDE_CODE_ACCOUNT_UUID`, são ignoradas em todos os arquivos.
* [`CLAUDE_CODE_MESSAGING_SOCKET` e `CLAUDE_CODE_MESSAGING_TOKEN`](https://code.claude.com/docs/pt/env-vars#variables), que o próprio Claude Code exporta, são ignoradas em todos os arquivos. Ignorar a variável de socket requer o Claude Code v2.1.224 ou posterior, e ignorar o token requer a v2.1.228 ou posterior.
* [`CLAUDE_CODE_PROJECT_DIR_NAME`](https://code.claude.com/docs/pt/sessions#name-the-project-directory-yourself), que o Claude Code lê apenas do ambiente de inicialização, é ignorada em todos os arquivos; requer a v2.1.234 ou posterior.
* [`CLAUDE_CODE_RESTRICTED`](https://code.claude.com/docs/pt/env-vars#variables), que o Claude Code lê apenas do ambiente de inicialização, é ignorada em todos os arquivos.
* [`CLAUDE_CODE_ATTRIBUTION_PROJECT`](https://code.claude.com/docs/pt/env-vars#variables), que o Claude Code lê apenas do ambiente de inicialização, é ignorada em todos os arquivos; requer o Claude Code v2.1.305 ou posterior. Para indicar um Project em um arquivo de configurações, use [`attributionProject`](#attributionproject).
* [`CLAUDE_CODE_DISABLE_POWERSHELL_CMD_RM_DENY`](https://code.claude.com/docs/pt/env-vars#variables), que o Claude Code lê apenas do ambiente de inicialização, é ignorada em todos os arquivos. A variável requer o Claude Code v2.1.283 ou posterior.
* [`CLAUDE_CODE_DISABLE_DANGEROUS_RM_TIMEOUT`, `CLAUDE_CODE_DISABLE_SUBSTITUTION_RM_PROMPT`, `CLAUDE_CODE_DISABLE_INLINE_SHELL_RM_PROMPT`, `CLAUDE_CODE_STRICT_INLINE_SHELL_RM_PROMPT`, `CLAUDE_CODE_DISABLE_MOUNTED_DRIVE_RM_PROMPT`, `CLAUDE_CODE_DISABLE_ULTRAREVIEW_TRUST_CHECK` e `CLAUDE_CODE_DISABLE_UNCHECKED_ACTIONS_ERROR`](https://code.claude.com/docs/pt/env-vars#variables), que o Claude Code lê apenas do ambiente de inicialização, são ignoradas em todos os arquivos.
* [`CLAUDE_CODE_EVEN_MORE_DANGEROUSLY_SKIP_PERMISSIONS`](https://code.claude.com/docs/pt/env-vars#variables), que o Claude Code lê apenas do ambiente de inicialização, é ignorada em todos os arquivos.
* [`CLAUDE_CODE_WARN_DISK_FREE_GIB` e `CLAUDE_CODE_WARN_MEMORY_FREE_GIB`](https://code.claude.com/docs/pt/env-vars#variables), que o Claude Code lê apenas do ambiente de inicialização, são ignoradas em todos os arquivos. As variáveis requerem o Claude Code v2.1.304 ou posterior.

### `fileCheckpointingEnabled`

Faz o Claude Code criar snapshots dos arquivos que o Claude edita para que o [`/rewind`](https://code.claude.com/docs/pt/checkpointing) possa restaurá-los. Aparece em `/config` como **Rewind code (checkpoints)**, e alterná-la ali grava esta chave nas suas configurações de usuário.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o Claude Code cria snapshots dos arquivos que o Claude edita para que o `/rewind` possa restaurá-los
  * `false`: em uma sessão interativa no terminal, o Claude Code não cria snapshots dos arquivos, então o `/rewind` não consegue restaurá-los
* **Padrão**: `true`
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING`](https://code.claude.com/docs/pt/env-vars) desativa o checkpointing para uma sessão; qualquer uma das duas que o desative, a outra não consegue reativá-lo

```json settings.json theme={null}
{
  "fileCheckpointingEnabled": false
}
```

Em uma execução `-p` ou em uma sessão do Agent SDK, o Claude Code ignora esta chave, a menos que as [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md) da sua organização a definam como `false`, e nesse caso o checkpointing permanece desativado. Essa exceção requer o Claude Code v2.1.331 ou posterior. Sem esse `false`, ative o checkpointing com a opção `enableFileCheckpointing` do SDK ou com `CLAUDE_CODE_ENABLE_SDK_FILE_CHECKPOINTING=true` em uma execução `-p` simples. Consulte [Checkpointing de arquivos no Agent SDK](https://code.claude.com/docs/pt/agent-sdk/file-checkpointing.md).

Para interromper os snapshots no painel de chat da extensão do VS Code ou na aba Code do aplicativo desktop, use `CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING` em vez desta chave. A variável também os interrompe no terminal.

Adicione a variável ao bloco [`env`](#env) das suas configurações de usuário na máquina onde a sessão é executada:

```json ~/.claude/settings.json theme={null}
{
  "env": {
    "CLAUDE_CODE_DISABLE_FILE_CHECKPOINTING": "1"
  }
}
```

### `idleCompaction`

A compactação em ociosidade [compacta](https://code.claude.com/docs/pt/context-window.md#what-survives-compaction) uma conversa longa da qual você se afastou. Sua próxima mensagem então envia um resumo em vez da conversa inteira. Depois de compactada, a conversa mostra um aviso:

* **Terminal**: uma linha que começa com `Compacted while idle, before the prompt cache expired`
* **[Painel de chat do VS Code](#idle-compaction-in-vs-code-and-the-desktop-app)**: um aviso que inclui `a summary written while you were away`
* **[Aplicativo desktop](#idle-compaction-in-vs-code-and-the-desktop-app)**: o mesmo aviso, dentro de uma linha cujo rótulo inclui `Claude Code notice`. Se você não vir essa linha ou o texto dela, mude para o [modo de visualização Verbose](https://code.claude.com/docs/pt/desktop.md#switch-view-modes).

A compactação em ociosidade fica ativada por padrão para conversas que atendem a todas estas condições:

* **Sessão**: você está em uma sessão interativa no terminal, no painel de chat da extensão do VS Code ou na aba Code do aplicativo desktop quando a sessão é executada na sua máquina ou via SSH
* **Compactação automática**: [`autoCompactEnabled`](#autocompactenabled) está ativada. No painel de chat do VS Code e no aplicativo desktop, [`precomputeCompactionEnabled`](#precomputecompactionenabled) não está definida como `false`.
* **Cache de prompt**: a conversa está no [TTL de cache de prompt de uma hora](https://code.claude.com/docs/pt/prompt-caching.md#which-ttl-each-request-gets)
* **Tamanho**: o contexto da conversa atingiu o limite de tokens, que você pode [alterar](#change-the-idle-compaction-threshold) a partir do padrão de 200.000
* **Tempo ocioso**: passou-se cerca de uma hora desde a última requisição, e seu computador permanece ativo até lá

Se você vir `Resumed from a summary to save usage`, o Claude Code compactou a sessão que você [retomou](https://code.claude.com/docs/pt/sessions.md#resume-a-session).

Para desativar a compactação em ociosidade e o resumo automático ao retomar, defina esta chave como `false`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o Claude Code compacta conversas ociosas que atendem às condições
  * `false`: o Claude Code não compacta enquanto sua sessão está ociosa nem automaticamente ao retomar
* **Padrão**: `true`
* **Substituições por sessão**: [`DISABLE_AUTO_COMPACT`](https://code.claude.com/docs/pt/env-vars) desativa a compactação em ociosidade junto com a compactação automática

```json settings.json theme={null}
{
  "idleCompaction": false
}
```

Para desativar ou ativar a compactação em ociosidade de dentro de uma sessão no terminal, execute `/config` e altere a linha **Idle compaction**. Sua escolha é salva nas suas configurações de usuário e se aplica imediatamente. A linha requer o Claude Code v2.1.302 ou posterior. Se você executa uma dessas versões e o `/config` não mostra a linha, verifique estas causas:

* **Outra fonte de configurações define a chave**: um valor nas configurações gerenciadas, na flag `--settings` ou em um arquivo de configurações de projeto ou local sobrescreve suas configurações de usuário. Altere a chave nessa fonte
* **Feature flags indisponíveis em uma versão anterior à v2.1.314**: onde o Claude Code não consegue [buscar feature flags da Anthropic](https://code.claude.com/docs/pt/env-vars.md#features-that-need-feature-flag-fetching), a compactação em ociosidade não é executada, então não há nada para desativar

A chave requer o Claude Code v2.1.290 ou posterior. Em uma versão anterior, que ignora esta chave, desative [`autoCompactEnabled`](#autocompactenabled) para interromper a compactação em ociosidade.

#### Alterar o limite da compactação em ociosidade

Defina [`CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS`](https://code.claude.com/docs/pt/env-vars) como o número de tokens que o contexto de uma conversa precisa atingir antes que a compactação em ociosidade se aplique a ela. Use um número inteiro positivo. Valores abaixo de `100000` são elevados para `100000`, o limite mais baixo.

No padrão, uma conversa em uma janela de contexto de 200K compacta automaticamente antes de atingir 200.000 tokens. Este exemplo reduz o limite para 150.000 para que essas conversas se qualifiquem:

```json settings.json theme={null}
{
  "env": {
    "CLAUDE_CODE_IDLE_COMPACT_MIN_TOKENS": "150000"
  }
}
```

#### Compactação em ociosidade no VS Code e no aplicativo desktop

Um aviso como este significa que o Claude Code [substituiu sua conversa anterior por um resumo](https://code.claude.com/docs/pt/context-window.md#what-survives-compaction) a partir do qual o Claude agora trabalha:

```text theme={null}
Compacted using a summary written while you were away · turn off with "idleCompaction": false in settings.json
```

Você não precisa fazer nada. Para desativar a compactação em ociosidade, defina `idleCompaction` como `false` em `~/.claude/settings.json` na máquina ou na distribuição WSL onde a sessão é executada, ou em outro [arquivo de configurações](https://code.claude.com/docs/pt/settings.md#settings-files-and-who-they-affect).

### `plansDirectory`

Escolhe onde o Claude Code armazena os arquivos de plano que ele grava no [modo de planejamento](https://code.claude.com/docs/pt/permission-modes.md#analyze-before-you-edit-with-plan-mode). O Claude Code resolve o caminho em relação à raiz do projeto.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um caminho relativo à raiz do projeto
* **Padrão**: não definido, então o Claude Code usa `~/.claude/plans`

```json settings.json theme={null}
{
  "plansDirectory": "./plans"
}
```

O Claude Code armazena os planos em `~/.claude/plans` em vez do diretório que você definiu em casos como estes:

* **Fora da raiz do projeto**: o caminho é resolvido fora da raiz do projeto, como acontece com `"../plans"`.
* **Barra invertida no macOS, Linux e WSL**: o caminho resolvido contém uma barra invertida, como o `"docs\\plans"` no estilo Windows. Escreva `"docs/plans"`, que também funciona no Windows.

### `precomputeCompactionEnabled`

Com a compactação pré-calculada, o Claude Code pode resumir sua conversa em segundo plano antes que o contexto fique cheio, para que você espere menos quando a [compactação automática](https://code.claude.com/docs/pt/context-window.md#when-your-context-fills-up) for executada. A compactação pré-calculada pode ser executada nos planos Pro, Max, Ultra e Team, em sessões interativas no terminal, em [sessões em segundo plano](https://code.claude.com/docs/pt/agent-view.md) e nas [sessões locais, SSH e WSL](https://code.claude.com/docs/pt/desktop.md#environment-configuration) do aplicativo desktop. Ela requer a [busca de feature flags](https://code.claude.com/docs/pt/env-vars.md#features-that-need-feature-flag-fetching).

Cada resumo em segundo plano conta para o seu uso. Para desativar a compactação pré-calculada, defina `precomputeCompactionEnabled` como `false`. Se você vir a linha **Precompute compaction** em `/config` em uma sessão no terminal, pode desativá-la ali.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o Claude Code pode escrever o resumo em segundo plano onde a compactação pré-calculada estiver disponível
  * `false`: o Claude Code escreve o resumo quando a conversa é compactada. A [compactação em ociosidade](#idlecompaction) também é desativada no painel de chat da extensão do VS Code e no aplicativo desktop.
* **Padrão**: não definido, então a compactação pré-calculada fica ativada para os planos Pro, Max, Ultra e Team nas sessões em que está disponível. Da v2.1.219 até a v2.1.283, o padrão era `false`.

```json settings.json theme={null}
{
  "precomputeCompactionEnabled": false
}
```

### `skillListingBudgetFraction`

A cada turno, o Claude vê uma [listagem das suas skills](https://code.claude.com/docs/pt/skills.md#skill-descriptions-are-cut-short) com suas descrições, e o Claude Code limita essa listagem a uma fração da janela de contexto. Quando a listagem ultrapassa o limite, o Claude Code mantém o nome de todas as skills, mas descarta as descrições das skills menos usadas, de modo que o Claude ainda pode invocar essas skills, mas tem menos probabilidade de escolher uma delas por conta própria. Aumente esta chave para manter mais descrições visíveis ao custo de mais contexto por turno.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: número, uma fração maior que `0` e no máximo `1`
* **Padrão**: `0.01`, que reserva 1% da janela de contexto

```json settings.json theme={null}
{
  "skillListingBudgetFraction": 0.02
}
```

Para ver quanto contexto a listagem usa e quais skills contribuem mais, execute `/doctor`.

### `skillListingMaxDescChars`

A cada turno, o Claude vê uma [listagem das suas skills](https://code.claude.com/docs/pt/skills.md#skill-descriptions-are-cut-short) que mostra o texto de `description` e `when_to_use` de cada skill. Esta chave limita quantos caracteres desse texto o Claude Code mostra por skill; textos mais longos são cortados no limite.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: número de caracteres, um inteiro positivo
* **Padrão**: `1536`

```json settings.json theme={null}
{
  "skillListingMaxDescChars": 2048
}
```

Aumente-a para manter descrições longas intactas ao custo de mais contexto por turno; reduza-a para caber mais skills dentro de [`skillListingBudgetFraction`](#skilllistingbudgetfraction).

### `taskOutputMaxChars`

> [!WARNING]
>
> Removida na v2.1.277, junto com a ferramenta `TaskOutput` cujo tamanho ela definia. Defini-la não tem efeito nas versões atuais. O Claude lê o [arquivo de saída](https://code.claude.com/docs/pt/tools-reference.md#background-commands) de uma tarefa em segundo plano com `Read`.

Até a v2.1.276, você definia esta chave como o número de caracteres da saída de uma [tarefa em segundo plano](https://code.claude.com/docs/pt/tools-reference.md#background-commands) que o Claude recebia inline quando lia a tarefa com a ferramenta `TaskOutput`.

## Interface e terminal

Altere como Claude Code aparece e se comporta no seu terminal: tema, modo de editor, linha de status, spinner, notificações dentro da sessão e acessibilidade. Veja [Configuração de terminal](https://code.claude.com/docs/pt/terminal-config.md).

### `askUserQuestionTimeout`

Deixe um diálogo [`AskUserQuestion`](https://code.claude.com/docs/pt/tools-reference) sem resposta continuar automaticamente após um período de tempo ocioso, enviando quaisquer opções que você já tivesse selecionado. Defina isso quando você se afastar e quiser que Claude continue sem você. Com o padrão, as perguntas aguardam até que você as responda. Para saber quando o temporizador pausa ou nunca inicia, veja [Timeout de continuação automática de perguntas](https://code.claude.com/docs/pt/tools-reference.md#question-auto-continue-timeout).

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: string, um de `"60s"`, `"5m"`, `"10m"`, ou `"never"`
* **Padrão**: `"never"`

```json settings.json theme={null}
{
  "askUserQuestionTimeout": "5m"
}
```

Aparece em `/config` como **Question auto-continue timeout**, que escreve esta chave nas configurações do usuário; Claude Code oculta a linha enquanto configurações gerenciadas ou a flag `--settings` definem a chave.

### `autoContinueAtUsageLimit`

Depois que um limite de uso do claude.ai interrompe sua sessão, aguarde na sessão aberta e continue a tarefa automaticamente após a redefinição. Veja [Desativar continuação automática](https://code.claude.com/docs/pt/interactive-mode.md#turn-automatic-continue-off). Requer Claude Code v2.1.234 ou posterior.

* **Escopo**: [`User or managed`](#scopes). O Claude Code lê esta chave somente das configurações de usuário, de `--settings` e das configurações gerenciadas. Quando nenhuma dessas fontes define a chave, um arquivo de configurações de projeto ou local que a define desativa o recurso em vez de ser ignorado.
* **Tipo**: Boolean
  * `true`: depois que um limite de uso do claude.ai interrompe sua sessão, Claude Code aguarda na sessão aberta e continua a tarefa automaticamente após a redefinição
  * `false`: Claude Code não inicia a espera por conta própria. Você ainda pode [iniciar uma espera você mesmo](https://code.claude.com/docs/pt/interactive-mode.md#start-a-wait-yourself) no menu de opções de limite de uso
* **Padrão**: `true`

```json settings.json theme={null}
{
  "autoContinueAtUsageLimit": false
}
```

Aparece em `/config` como **Continue automatically at usage limit**, que escreve esta chave nas configurações do usuário; Claude Code oculta a linha enquanto configurações gerenciadas ou a flag `--settings` definem a chave.

### `autoScrollEnabled`

Siga a nova saída até o final da conversa em [renderização em tela cheia](https://code.claude.com/docs/pt/fullscreen.md).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: a conversa segue a nova saída até o final
  * `false`: você permanece onde rolou enquanto Claude continua trabalhando; prompts de permissão ainda aparecem abaixo da transcrição
* **Padrão**: `true`

```json settings.json theme={null}
{
  "autoScrollEnabled": false
}
```

Aparece em `/config` como **Auto-scroll** quando a renderização em tela cheia está ativada, que escreve esta chave nas configurações do usuário.

### `axScreenReader`

Renderize saída amigável ao leitor de tela: texto simples sem bordas decorativas ou animações. O modo leitor de tela usa o renderizador clássico, portanto a configuração `tui` não tem efeito enquanto está ativo; [sessões em segundo plano](https://code.claude.com/docs/pt/agent-view.md) anexadas ainda renderizam em tela cheia.

* **Escopo**: [`User or managed`](#scopes). Você também pode definir a chave em um arquivo que passa com `--settings`. Claude Code ignora a chave nas configurações de projeto e locais, portanto nem um repositório nem seu próprio `.claude/settings.local.json` podem ativar ou desativar o modo leitor de tela.
* **Tipo**: Boolean
  * `true`: Claude Code renderiza texto simples sem bordas decorativas ou animações, usando o renderizador clássico
  * `false`: Claude Code renderiza normalmente
* **Padrão**: não definido, portanto o modo leitor de tela está desativado
* **Substituições por sessão**: [`--ax-screen-reader`](https://code.claude.com/docs/pt/cli-reference#cli-flags) tem precedência sobre [`CLAUDE_AX_SCREEN_READER`](https://code.claude.com/docs/pt/env-vars), e ambos têm precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "axScreenReader": true
}
```

### `bashEditDiffEnabled`

Escolha se Claude Code registra quais arquivos foram alterados em um repositório Git enquanto um comando Bash é executado. Quando registra, você vê seu diff no terminal após o comando, e seus [hooks PostToolUse Bash](https://code.claude.com/docs/pt/hooks.md#bash) recebem a lista de arquivos alterados.

Um arquivo listado nem sempre é um que o comando alterou. Uma alteração que outro programa ou outra chamada Bash fez enquanto o comando era executado também pode aparecer lá.

Defina a chave como `true` para registrá-los em todos os modos de permissão. Requer Claude Code v2.1.269 ou posterior.

* **Escopo**: [`User or managed`](#scopes). Um `true` conta apenas a partir de suas configurações de usuário, JSON passado com `--settings`, ou [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md), portanto um `true` em um arquivo `.claude/settings.json` ou `.claude/settings.local.json` de um repositório não pode ativar o registro. Um `false` em qualquer um desses dois arquivos do repositório ainda o desativa a menos que um arquivo de [precedência mais alta](https://code.claude.com/docs/pt/settings.md#settings-precedence) defina `true`.
* **Tipo**: Boolean
* **Padrão**: não definido, portanto Claude Code registra alterações no modo auto e no modo `bypassPermissions` quando direciona Claude a editar arquivos através de Bash
* **Substituições por sessão**: [`CLAUDE_CODE_BASH_EDIT_DIFF`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "bashEditDiffEnabled": true
}
```

### `companyAnnouncements`

Mostre os anúncios da sua organização aos usuários na inicialização. Se você listar mais de um, os usuários podem ver uma entrada diferente, escolhida aleatoriamente, a cada inicialização após a primeira.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings
* **Padrão**: não definido, portanto nenhum anúncio é exibido

```json settings.json theme={null}
{
  "companyAnnouncements": [
    "Welcome to Acme Corp! Review our code guidelines at docs.example.com"
  ]
}
```

### `defaultShell`

Escolha se Bash ou PowerShell executa os comandos shell que você digita com o prefixo [`!`](https://code.claude.com/docs/pt/interactive-mode#shell-mode-with-prefix) na caixa de entrada, aqueles que Claude Code executa diretamente e adiciona à sessão.

`"powershell"` funciona apenas enquanto a [ferramenta PowerShell](https://code.claude.com/docs/pt/tools-reference.md#powershell-tool) está ativada. Para ativá-la, defina `CLAUDE_CODE_USE_POWERSHELL_TOOL=1`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"bash"`: Claude Code executa seus comandos `!` em Bash
  * `"powershell"`: Claude Code executa seus comandos `!` em PowerShell
* **Padrão**: `"bash"`, ou `"powershell"` no Windows quando Bash não está disponível

```json settings.json theme={null}
{
  "defaultShell": "powershell"
}
```

Se o shell que você nomeou não estiver disponível, Claude Code usa o outro: `"powershell"` volta para Bash quando a ferramenta PowerShell está desativada, e `"bash"` volta para PowerShell quando Bash não está instalado.

### `dialogExpiry`

Defina o prazo para diálogos que Claude Code [encaminha para um cliente remoto](https://code.claude.com/docs/pt/remote-control.md#limitations), como um host Remote Control ou SDK, e para o diálogo de aprovação de uma [mensagem entre sessões retida](https://code.claude.com/docs/pt/cross-session-messaging.md#control-inbound-messages). Requer Claude Code v2.1.224 ou posterior. No Claude Code v2.1.236 ou posterior, o mesmo prazo se aplica ao [prompt de consentimento de créditos de uso do Fable](https://code.claude.com/docs/pt/model-config.md#fable-and-usage-credits) no meio da sessão em algumas sessões.

Quando nenhuma resposta chega antes do prazo, Claude Code cancela o diálogo e continua com seu padrão sem ação, ou encerra o turno no caso do prompt do Fable.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: string, um de `"60s"`, `"5m"`, `"10m"`, ou `"never"`, que desativa o prazo
* **Padrão**: `"5m"`
* **Substituições por sessão**: [`CLAUDE_CODE_USER_DIALOG_TIMEOUT_MS`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "dialogExpiry": "10m"
}
```

Prompts de permissão e perguntas [`AskUserQuestion`](https://code.claude.com/docs/pt/tools-reference#askuserquestion-tool-behavior) usam seus próprios fluxos e não são regidos por este prazo. Aparece em `/config` como **Dialog expiry**, que escreve esta chave nas configurações do usuário; a linha requer Claude Code v2.1.232 ou posterior, e Claude Code a oculta enquanto configurações gerenciadas ou a flag `--settings` definem a chave.

### `editorMode`

Escolha o modo de vinculação de teclas para o prompt de entrada.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"normal"`: atalhos de teclado padrão na entrada do prompt
  * `"vim"`: edição no estilo vim com modos NORMAL, INSERT e VISUAL
* **Padrão**: `"normal"`

```json settings.json theme={null}
{
  "editorMode": "vim"
}
```

Aparece em `/config` como **Editor mode**, que escreve esta chave nas configurações do usuário.

### `emojiCompletionEnabled`

Mostre sugestões de emoji quando você digita `:` mais um código abreviado na entrada do prompt, e substitua um código abreviado concluído como `:heart:` por seu emoji. Defina como `false` para desativar ambos.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code mostra sugestões de emoji após `:` e substitui um código abreviado concluído por seu emoji
  * `false`: Claude Code não sugere emoji nem substitui códigos abreviados
* **Padrão**: `true`

```json settings.json theme={null}
{
  "emojiCompletionEnabled": false
}
```

Veja [Códigos abreviados de emoji](https://code.claude.com/docs/pt/interactive-mode.md#emoji-shortcodes).

### `fileSuggestion`

Execute seu próprio comando para fornecer preenchimento automático de caminho de arquivo `@` em vez da sugestão de arquivo integrada. A sugestão integrada usa travessia rápida do sistema de arquivos; um grande monorepo pode se sair melhor com indexação específica do projeto, como um índice de arquivo pré-construído.

* **Escopo**: [`Any file`](#scopes). Sob os [gates de linha de status e sugestão de arquivo](#status-line-and-file-suggestion-gates), Claude Code desativa o comando ou executa apenas um valor gerenciado, e ignora o seu sem aviso.
* **Tipo**: objeto com `type`, sempre `"command"`, e `command`, o comando shell a executar
* **Padrão**: não definido, portanto Claude Code usa a sugestão de arquivo integrada

```json settings.json theme={null}
{
  "fileSuggestion": {
    "type": "command",
    "command": "~/.claude/file-suggestion.sh"
  }
}
```

Depois de salvar isso, digite `@` seguido por parte de um caminho no prompt: as sugestões vêm da saída do seu comando.

#### Entrada e saída do comando

Claude Code executa o comando com as mesmas variáveis de ambiente que [hooks](https://code.claude.com/docs/pt/hooks.md), incluindo `CLAUDE_PROJECT_DIR`, e para de aguardar após cinco segundos. O comando recebe JSON em stdin com um campo `query` contendo o que você digitou até agora:

```json theme={null}
{"query": "src/comp"}
```

Imprima caminhos de arquivo separados por nova linha em stdout. Claude Code mostra no máximo 15:

```text theme={null}
src/components/Button.tsx
src/components/Modal.tsx
src/components/Form.tsx
```

O script a seguir lê a consulta e a passa para um índice de arquivo de repositório:

```bash theme={null}
#!/bin/bash
query=$(cat | jq -r '.query')
# Substitua your-repo-file-index pelo seu próprio comando de busca de arquivos
your-repo-file-index --query "$query" | head -20
```

### `footerLinksRegexes`

Renderize badges clicáveis extras no rodapé abaixo da caixa de entrada quando um regex corresponde à saída de turno: resultados de ferramentas, incluindo conteúdo de arquivo e páginas buscadas, e respostas do próprio Claude. Use-o para transformar IDs impressos por CLIs de projeto, como ferramentas de revisão e rastreadores de problemas, em links de sessão.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: array de objetos, cada um com `type` definido como `"regex"`, um regex `pattern`, um template `url`, e um `label` opcional; placeholders `{name}` em `url` e `label` são preenchidos a partir de grupos de captura nomeados em `pattern`
* **Padrão**: não definido, portanto nenhum badge é renderizado

Este exemplo corresponde a chaves de problema como `PROJ-1234` e constrói cada link a partir da chave capturada:

```json settings.json theme={null}
{
  "footerLinksRegexes": [
    {
      "type": "regex",
      "pattern": "\\b(?<key>PROJ-\\d+)\\b",
      "url": "https://issues.example.com/browse/{key}",
      "label": "{key}"
    }
  ]
}
```

Com isso configurado, quando `PROJ-1234` aparece em um resultado de ferramenta ou na resposta de Claude, um badge `PROJ-1234` aparece no rodapé vinculando a `https://issues.example.com/browse/PROJ-1234`.

#### Restrições de badge

A URL, rótulo e contagem de badges de cada entrada são limitados da seguinte forma:

| Restrição | Comportamento |
| :- | :- |
| Origem da URL | Os valores capturados são codificados em URL e a URL construída deve compartilhar a origem literal do template. Uma captura pode preencher um segmento de caminho ou valor de consulta, mas não pode alterar para onde o link aponta |
| Comprimento da URL | URLs construídas com mais de 2048 caracteres são descartadas |
| Esquema de URL | Deve ser `https`, `http`, ou um esquema de link profundo de editor ou espaço de trabalho reconhecido: `vscode`, `vscode-insiders`, `cursor`, `windsurf`, `zed`, `jetbrains`, `idea`, `slack`, `linear`, `notion`, `figma` |
| Rótulo | Padrão para o texto correspondido e é truncado para 28 colunas de exibição |
| Contagem de badges | No máximo 5 badges são renderizados. O mais antigo é deslocado por correspondências mais recentes e `/clear` os remove |

Quando um turno é concluído, Claude Code corresponde cada regex `pattern` da entrada contra a saída do turno no thread principal, portanto um regex lento bloqueia a UI até que termine. Quantificadores aninhados como `(a+)+$` podem levar exponencialmente tempo contra certas entradas e congelar a sessão, portanto mantenha cada `pattern` linear e evite aninhar `+` ou `*`.

Badges de rodapé são renderizados junto com uma [linha de status personalizada](https://code.claude.com/docs/pt/statusline.md) quando uma está configurada. Use uma linha de status para uma linha orientada por script que calcula seu próprio conteúdo a partir de dados de sessão, e badges de rodapé para transformar IDs da conversa em links sem um script.

### `keybindingFlavor`

> [!WARNING]
>
> Descontinuado desde v2.1.261 e não tem efeito. As teclas de edição de palavras do prompt sempre [seguem convenções readline](https://code.claude.com/docs/pt/interactive-mode.md#make-ctrl-w-delete-back-to-whitespace), como em Bash. Claude Code ainda aceita `keybindingFlavor`, portanto um arquivo de configurações que a define permanece válido.

Na v2.1.238 até v2.1.260, defini-la como `"readline"` fez `Ctrl+W` deletar de volta ao espaço em branco anterior em vez de apenas a palavra anterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, `"classic"` ou `"readline"`
* **Padrão**: não definido

### `maxProseWidth`

Limite a largura da prosa nas respostas de Claude para que as linhas permaneçam legíveis em um terminal amplo. Parágrafos, títulos, listas e citações em bloco se envolvem dentro deste número de colunas, enquanto tabelas e blocos de código mantêm a largura total do terminal. Requer Claude Code v2.1.282 ou posterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: número de colunas do terminal, um número inteiro, mínimo `40`. Claude Code ignora qualquer outro valor
* **Padrão**: não definido, portanto a prosa quebra de linha na borda do terminal

```json settings.json theme={null}
{
  "maxProseWidth": 80
}
```

### `prefersReducedMotion`

Reduza ou desative animações de interface, como o spinner, shimmer e efeitos de flash. Aparece em `/config` como **Reduce motion**.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code reduz ou desativa animações de interface, como o spinner, shimmer e efeitos de flash
  * `false`: o mesmo que não definido; Claude Code mostra suas animações
* **Padrão**: `false`

```json settings.json theme={null}
{
  "prefersReducedMotion": true
}
```

### `promptSuggestionEnabled`

Mostre ou oculte [sugestões de prompt](https://code.claude.com/docs/pt/interactive-mode.md#prompt-suggestions), as previsões acinzentadas que aparecem na sua entrada de prompt. Defina como `false`, ou desative **Prompt suggestions** em `/config`, para ocultá-las.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: você vê sugestões de prompt na sua entrada de prompt
  * `false`: Claude Code oculta sugestões de prompt
* **Padrão**: `true`
* **Substituições por sessão**: [`CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "promptSuggestionEnabled": false
}
```

Sugestões de prompt precisam de uma conta claude.ai ou Console com telemetria ativada. No Amazon Bedrock, na Plataforma de Agentes do Google Cloud e no Microsoft Foundry, ou com telemetria desativada, como por [`DISABLE_TELEMETRY`](https://code.claude.com/docs/pt/env-vars), esta chave não tem efeito e apenas `CLAUDE_CODE_ENABLE_PROMPT_SUGGESTION=1` as ativa.

### `respectGitignore`

Controle se o seletor de arquivo `@` deixa de fora arquivos que correspondem aos padrões `.gitignore`. Aparece em `/config` como **Respect .gitignore in file picker**.

* **Escopo**: [`Any file`](#scopes). Quando nenhum arquivo de configurações a define, Claude Code recorre a `respectGitignore` em `~/.claude.json`, que o toggle `/config` escreve.
* **Tipo**: Boolean
  * `true`: o seletor de arquivo `@` deixa de fora arquivos que correspondem aos padrões `.gitignore`
  * `false`: o seletor de arquivo `@` inclui arquivos que correspondem aos padrões `.gitignore`
* **Padrão**: `true`

```json settings.json theme={null}
{
  "respectGitignore": false
}
```

### `respondToBashCommands`

Escolha se Claude responde depois que você executa um comando shell com o prefixo [`!`](https://code.claude.com/docs/pt/interactive-mode#shell-mode-with-prefix) na caixa de entrada. Por padrão, Claude Code adiciona a saída do comando à conversa e Claude responde a ela. Defina esta chave como `false` para adicionar a saída ao contexto sem uma resposta, para que você possa executar vários comandos e perguntar sobre eles juntos.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code adiciona a saída do comando à conversa e Claude responde a ela
  * `false`: Claude Code adiciona a saída ao contexto sem uma resposta
* **Padrão**: `true`

```json settings.json theme={null}
{
  "respondToBashCommands": false
}
```

Veja [Shell mode com prefixo `!`](https://code.claude.com/docs/pt/interactive-mode#shell-mode-with-prefix).

### `showClearContextOnPlanAccept`

Quando Claude termina um plano em [modo de plano](https://code.claude.com/docs/pt/permission-modes.md#review-and-approve-a-plan), ele mostra um menu de aprovação. O planejamento pode usar muito contexto, portanto esta chave adiciona uma primeira opção a esse menu, **Yes, clear context and …**, que aprova o plano, limpa o contexto da conversa e começa a implementar apenas a partir do plano. O resto do rótulo nomeia o modo de permissão em que a sessão continua, e mostra quanto do seu contexto o planejamento usou.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o menu de aprovação do plano obtém uma primeira opção, **Yes, clear context and …**, que aprova o plano e limpa o contexto da conversa
  * `false`: o menu de aprovação do plano não mostra nenhuma opção de limpar contexto
* **Padrão**: `false`

```json settings.json theme={null}
{
  "showClearContextOnPlanAccept": true
}
```

### `showTurnDuration`

Mostre ou oculte a mensagem de duração do turno após cada resposta, como "Cooked for 1m 6s · done 6:05 PM". O relógio após "done" mostra quando o turno terminou; [`timeFormat`](#timeformat) e [`timeZone`](#timezone) controlam seu formato e zona. Aparece em `/config` como **Show turn duration**.

* **Escopo**: [`Any file`](#scopes). Um valor em `~/.claude.json` de uma versão anterior se aplica quando nenhum arquivo de configurações a define.
* **Tipo**: Boolean
  * `true`: você vê a mensagem de duração do turno após cada resposta
  * `false`: Claude Code oculta a mensagem de duração do turno
* **Padrão**: `true`

```json settings.json theme={null}
{
  "showTurnDuration": false
}
```

### `spellcheck`

Sublinhe palavras com erros de ortografia na entrada do prompt conforme você digita, usando um verificador de ortografia que você instala. Claude Code verifica apenas o texto na caixa de entrada. [Verificar ortografia conforme você digita](https://code.claude.com/docs/pt/interactive-mode.md#check-spelling-as-you-type) cobre a instalação de aspell, hunspell ou ispell e o que o verificador cobre.

* **Escopo**: [`User or managed`](#scopes). O bloco do nível mais alto que a define se aplica como um todo.
* **Tipo**: objeto com `enabled` (Boolean), `checker` (`"aspell"`, `"hunspell"`, `"ispell"`, ou `"auto"`), `language` (string, passada para o verificador como seu nome de dicionário), e `color` (string, um nome de cor de terminal, `#rrggbb`, `rgb(r,g,b)`, `ansi256(n)`, ou `ansi:<name>`)
* **Padrão**: não definido, portanto a verificação de ortografia está desativada; `checker` tem como padrão `"auto"`, o primeiro dos três encontrado em `PATH`; `language` tem como padrão o próprio dicionário do verificador; `color` tem como padrão a cor de erro do tema

```json settings.json theme={null}
{
  "spellcheck": { "enabled": true, "language": "en_GB" }
}
```

### `spinnerTipsEnabled`

Enquanto Claude trabalha, a linha do spinner gira através de dicas curtas sobre recursos do Claude Code, como "Use o modo de planejamento para se preparar para uma solicitação complexa antes de fazer alterações." Defina esta chave como `false` para ocultá-las. Aparece em `/config` como **Show tips**.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: você vê dicas no spinner enquanto Claude está trabalhando
  * `false`: Claude Code oculta dicas do spinner
* **Padrão**: `true`

```json settings.json theme={null}
{
  "spinnerTipsEnabled": false
}
```

### `spinnerTipsOverride`

Adicione suas próprias dicas às [dicas do spinner](#spinnertipsenabled) que Claude Code mostra enquanto Claude trabalha, ou substitua as dicas integradas pelas suas. Claude Code coloca suas dicas na mesma rotação que as integradas.

Se você definir [`spinnerTipsEnabled`](#spinnertipsenabled) como `false`, Claude Code oculta todas as dicas.

* **Escopo**: [`Any file`](#scopes). Claude Code honra objetos de dica, `tipsFile`, `label` e `excludeDefault` das configurações do usuário, da flag `--settings` e das configurações gerenciadas; a partir de configurações de projeto e locais, ele lê apenas dicas de string simples.
* **Tipo**: objeto com campos `tips`, `tipsFile`, `label` e `excludeDefault`, cada um opcional
* **Padrão**: não definido, portanto Claude Code mostra apenas as dicas integradas

Objetos de dica, `tipsFile`, `label` e a regra da linha Escopo de que configurações de projeto e locais contribuem apenas com strings simples requerem Claude Code v2.1.247 ou posterior.

Cada entrada `tips` é uma string simples ou um objeto com estes campos:

| Campo | Obrigatório | Descrição |
| :- | :- | :- |
| `id` | Sim | Até 64 letras, dígitos, `.`, `_`, ou `-`. Claude Code baseia o histórico de exibição da dica nele, portanto o cooldown da dica sobrevive à reordenação da lista. De duas entradas com o mesmo id, Claude Code usa a primeira |
| `text` | Sim | A dica, uma linha de até 500 caracteres. Claude Code remove escapes ANSI e caracteres de controle e colapsa espaço em branco |
| `cooldownSessions` | Não | Sessões que Claude Code aguarda antes de mostrar a dica novamente, `0` a `1000`, padrão `0` |
| `priority` | Não | Ordem entre dicas que estão há igual tempo sem ser mostradas, maior primeiro, `-10` a `10`, padrão `0` |

Claude Code lê uma string simples como uma dica com esses padrões e um id baseado em posição, portanto seu histórico de exibição é redefinido quando você reordena a lista. Dê a uma dica um `id` para manter seu histórico entre edições.

Claude Code lê no máximo 200 dicas entre `tips` e `tipsFile`, e descarta uma entrada inválida com um aviso de debug em vez de rejeitar o arquivo de configurações.

Use os campos restantes para nomear um arquivo de dicas, definir o prefixo e ocultar as dicas integradas:

* `tipsFile`: um caminho absoluto ou `~/` para um arquivo JSON local contendo um array das mesmas entradas, ou um objeto com um array `tips`, até 256 KB. Claude Code lê o arquivo uma vez por processo, portanto carrega suas edições na próxima inicialização. Você não pode defini-lo através de [configurações gerenciadas por servidor](https://code.claude.com/docs/pt/server-managed-settings.md); implante `tips` inline lá, ou implante o caminho em um `managed-settings.json` em disco.
* `label`: o prefixo que Claude Code mostra antes de dicas das configurações do usuário, `--settings` e configurações gerenciadas, até 40 caracteres. O padrão é `Tip`, o mesmo prefixo que as dicas integradas, e dicas de configurações de projeto e local sempre o usam.
* `excludeDefault`: defina como `true` para ocultar as dicas integradas e mostrar apenas as suas. Quando Claude Code não consegue carregar nenhuma de suas dicas, por exemplo porque `tipsFile` não existe ou cada entrada é inválida, ele mantém a rotação integrada em vez de um spinner vazio.

Quando mais de um arquivo de configurações define a chave, Claude Code mostra dicas de todos eles e pega `tipsFile`, `label` e `excludeDefault` de qualquer um das configurações gerenciadas, a flag `--settings` e configurações do usuário que seja o de precedência mais alta que define cada um.

Este exemplo, em suas configurações do usuário, adiciona uma dica de string simples e uma dica de objeto à rotação sob o prefixo `Acme tip`:

```json settings.json theme={null}
{
  "spinnerTipsOverride": {
    "label": "Acme tip",
    "tips": [
      "Run /review before opening a PR",
      {
        "id": "gateway-errors",
        "text": "Seeing 5xx errors? Check the gateway status page first",
        "cooldownSessions": 5,
        "priority": 2
      }
    ]
  }
}
```

Cada campo no exemplo muda uma coisa sobre como Claude Code mostra as dicas:

* `label`: Claude Code mostra ambas as dicas como `Acme tip: ...` em vez de `Tip: ...`.
* A string simples: Claude Code lhe dá os padrões, portanto pode aparecer novamente na próxima sessão.
* `id`: Claude Code baseia o histórico de exibição da segunda dica em `gateway-errors`, portanto seu cooldown ainda se aplica depois que você adiciona ou reordena dicas.
* `cooldownSessions`: depois que Claude Code mostra a dica `gateway-errors`, ele não mostra essa dica novamente até cinco sessões depois.
* `priority`: quando a dica `gateway-errors` e outra dica não foram mostradas pelo mesmo número de sessões, por exemplo quando nenhuma foi mostrada ainda, Claude Code mostra `gateway-errors` primeiro. A string simples tem a prioridade padrão, `0`.

Enquanto Claude trabalha, Claude Code mostra suas dicas no spinner com seu prefixo, como `Acme tip: Run /review before opening a PR`.

### `spinnerVerbs`

Enquanto um turno está em progresso, o spinner mostra um verbo rotativo como "Accomplishing", "Architecting", ou "Baking". Use esta chave para adicionar seus próprios verbos a essa rotação ou substituir a lista integrada pela sua.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto com um array `verbs` de strings e `mode`, um de:
  * `"append"`: Claude Code adiciona seus verbos ao conjunto integrado
  * `"replace"`: Claude Code mostra apenas seus verbos
* **Padrão**: não definido, portanto Claude Code usa os verbos integrados

Este exemplo adiciona dois verbos ao conjunto integrado:

```json settings.json theme={null}
{
  "spinnerVerbs": {
    "mode": "append",
    "verbs": ["Pondering", "Crafting"]
  }
}
```

No modo `"replace"` com um array `verbs` vazio, Claude Code mantém os verbos integrados.

### `statusLine`

Execute seu próprio comando para renderizar uma [linha de status](https://code.claude.com/docs/pt/statusline.md) abaixo do prompt com contexto como o modelo, custo ou branch git. Campos opcionais ajustam espaçamento, adicionam re-execuções periódicas e ocultam o indicador de modo vim integrado quando seu script renderiza `vim.mode` em si.

* **Escopo**: [`Any file`](#scopes). Quando [`allowManagedHooksOnly`](#allowmanagedhooksonly) está ativado, ou [`disableAllHooks`](#disableallhooks) está definido fora das configurações gerenciadas, apenas o valor das configurações gerenciadas é executado.
* **Tipo**: objeto com `type` definido como `"command"` e uma string `command`, mais `padding` opcional como um número de caracteres, `refreshInterval` como um número de segundos, mínimo `1`, e `hideVimModeIndicator` como um Boolean
* **Padrão**: não definido, portanto nenhuma linha de status

Este exemplo imprime o nome do modelo e o uso de contexto, e adiciona dois caracteres de espaçamento horizontal:

```json settings.json theme={null}
{
  "statusLine": {
    "type": "command",
    "command": "jq -r '\"[\\(.model.display_name)] \\(.context_window.used_percentage // 0)% context\"'",
    "padding": 2
  }
}
```

O exemplo precisa de [`jq`](https://jqlang.org/) instalado e é executado em um shell. Para equivalentes PowerShell e Git Bash, veja [Configuração do Windows](https://code.claude.com/docs/pt/statusline.md#windows-configuration); para a configuração completa, veja [Configurar manualmente uma linha de status](https://code.claude.com/docs/pt/statusline.md#manually-configure-a-status-line).

### `syntaxHighlightingDisabled`

Claude Code colore código por linguagem nos diffs, blocos de código e visualizações de arquivo que mostra no terminal, com seu highlighter integrado. Defina esta chave como `true` para mostrá-los como texto simples em vez disso, por exemplo se as cores entrarem em conflito com seu tema de terminal ou desacelerem um leitor de tela.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code desativa o destaque de sintaxe em diffs, blocos de código e visualizações de arquivo
  * `false`: Claude Code destaca a sintaxe
* **Padrão**: `false`

```json settings.json theme={null}
{
  "syntaxHighlightingDisabled": true
}
```

### `terminalProgressBarEnabled`

Alguns terminais podem mostrar um indicador de progresso na aba ou na barra de tarefas para o programa em execução neles. Enquanto Claude está trabalhando, Claude Code relata um estado em progresso ao terminal, para que você possa ver de outra aba ou janela se a sessão ainda está ocupada. O indicador permanece visível após o turno terminar enquanto [subagentes em segundo plano](https://code.claude.com/docs/pt/sub-agents.md#run-subagents-in-foreground-or-background) ou [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md) ainda estão em execução, e é limpo assim que a sessão fica ociosa.

Claude Code o relata apenas em terminais que suportam o indicador: ConEmu, Ghostty 1.2.0 ou posterior, e iTerm2 3.6.6 ou posterior. Defina esta chave como `false` para impedir que Claude Code o relate. Aparece em `/config` como **Terminal progress bar**.

* **Escopo**: [`Any file`](#scopes). Um valor em `~/.claude.json` de uma versão anterior se aplica quando nenhum arquivo de configurações a define.
* **Tipo**: Boolean
  * `true`: você vê a barra de progresso do terminal em terminais que a suportam
  * `false`: Claude Code oculta a barra de progresso do terminal
* **Padrão**: `true`

```json settings.json theme={null}
{
  "terminalProgressBarEnabled": false
}
```

### `terminalTitleFromRename`

O Claude Code define o título da aba do seu terminal. Por padrão, ele usa um título gerado a partir da conversa e, assim que você der à sessão um [nome](https://code.claude.com/docs/pt/sessions.md#name-your-sessions) com `/rename` ou `--name`, a aba passa a mostrar esse nome. Defina esta chave como `false` para manter o título gerado na aba depois de nomear a sessão. O nome em si continua valendo, então `/resume <name>` e o seletor de sessões ainda a encontram.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o título da aba do terminal mostra o nome da sessão que você definiu
  * `false`: a aba mantém o título que Claude Code gera a partir de sua conversa
* **Padrão**: `true`

```json settings.json theme={null}
{
  "terminalTitleFromRename": false
}
```

Para impedir que Claude Code atualize o título do terminal completamente, defina [`CLAUDE_CODE_DISABLE_TERMINAL_TITLE`](https://code.claude.com/docs/pt/env-vars) como `1` em vez disso.

### `theme`

Escolha o tema de cor para a interface. Aparece em `/config` como **Theme**.

* **Escopo**: [`Any file`](#scopes). Um valor em `~/.claude.json` de uma versão anterior se aplica quando nenhum arquivo de configurações a define.
* **Tipo**: string, um de:
  * `"auto"`: corresponde ao fundo claro ou escuro do seu terminal
  * `"dark"`: o tema escuro
  * `"light"`: o tema claro
  * `"dark-daltonized"`: o tema escuro com cores amigáveis ao daltônico
  * `"light-daltonized"`: o tema claro com cores amigáveis ao daltônico
  * `"dark-ansi"`: o tema escuro usando apenas a paleta de cores ANSI do seu terminal
  * `"light-ansi"`: o tema claro usando apenas a paleta de cores ANSI do seu terminal
  * `"custom:<slug>"` ou `"custom:<plugin-name>:<slug>"`: um tema personalizado de `~/.claude/themes/` ou um plugin
* **Padrão**: `"auto"` até você concluir a configuração inicial, que salva o tema que você escolher, e `"dark"` depois disso quando nenhum valor está definido

```json settings.json theme={null}
{
  "theme": "light-daltonized"
}
```

Veja [Criar um tema personalizado](https://code.claude.com/docs/pt/terminal-config.md#create-a-custom-theme).

### `timeFormat`

Escolha como Claude Code escreve os horários que mostra na interface, como o `done 6:05 PM` no final de cada mensagem de duração de turno e os timestamps no [visualizador de transcrição](https://code.claude.com/docs/pt/interactive-mode.md#transcript-viewer). Para escolher uma predefinição, execute `/config` e defina **Time format**. Requer Claude Code v2.1.257 ou posterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"auto"`: o mesmo que não definido; cada horário mantém seu formato integrado, que segue sua localidade na mensagem de duração de turno
  * `"12-hour"`: um relógio de 12 horas
  * `"24-hour"`: um relógio de 24 horas
  * `"24-hour-utc"`: um relógio de 24 horas em UTC com `Z` após os minutos, como `18:05Z`; Claude Code ignora [`timeZone`](#timezone) para esta predefinição
  * Um padrão strftime como `"%H:%M"`: Claude Code escreve cada hora com o padrão. Qualquer valor que contenha um `%` é um padrão, e qualquer outro valor fora das predefinições conta como `"auto"`
* **Padrão**: `"auto"`

```json settings.json theme={null}
{
  "timeFormat": "24-hour"
}
```

`/config` oferece apenas as predefinições, portanto para usar um padrão strftime, adicione a chave a um arquivo de configurações. Este exemplo mostra cada hora como um relógio de 24 horas de dois dígitos:

```json settings.json theme={null}
{
  "timeFormat": "%H:%M"
}
```

A mensagem de duração de turno e o visualizador de transcrição então mostram horários como `18:05`. No visualizador de transcrição, o padrão é o timestamp inteiro, portanto adicione diretivas de data quando quiser a data lá. Este exemplo coloca a data na frente do relógio:

```json settings.json theme={null}
{
  "timeFormat": "%Y-%m-%d %H:%M"
}
```

As mesmas superfícies então mostram horários como `2026-09-01 18:05`.

### `timeZone`

Mostre os horários na interface em um fuso horário diferente do seu sistema. Defina como um [nome de fuso horário IANA](https://www.iana.org/time-zones), como `"UTC"` ou `"Europe/Dublin"`. Os horários que [`timeFormat`](#timeformat) controla então mostram nesta zona. Se `timeFormat` for `"24-hour-utc"`, os horários permanecem em UTC e Claude Code ignora esta chave. `/config` não tem linha para esta chave, portanto defina em um arquivo de configurações. Requer Claude Code v2.1.257 ou posterior.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um nome de fuso horário IANA. Quando Claude Code não reconhece o nome, usa seu fuso horário do sistema
* **Padrão**: não definido, portanto os horários são exibidos em seu fuso horário do sistema

```json settings.json theme={null}
{
  "timeZone": "Europe/Dublin"
}
```

### `tui`

Escolha o renderizador de UI do terminal. Use `"fullscreen"` para o renderizador [alt-screen](https://code.claude.com/docs/pt/fullscreen.md) sem cintilação com scrollback virtualizado, ou `"default"` para o renderizador clássico de tela principal. Executar `/tui fullscreen` ou `/tui default` escreve esta chave para você.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"default"`: o renderizador clássico de tela principal
  * `"fullscreen"`: o renderizador alt-screen sem cintilação com scrollback virtualizado
* **Padrão**: não definido, portanto Claude Code [escolhe o renderizador para você](https://code.claude.com/docs/pt/fullscreen.md#fullscreen-by-default)
* **Substituições por sessão**: [`CLAUDE_CODE_NO_FLICKER`](https://code.claude.com/docs/pt/env-vars) e [`CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN`](https://code.claude.com/docs/pt/env-vars) têm precedência sobre esta chave para uma sessão: `CLAUDE_CODE_NO_FLICKER=1` ativa tela cheia, e `CLAUDE_CODE_NO_FLICKER=0` ou `CLAUDE_CODE_DISABLE_ALTERNATE_SCREEN=1` a desativa; quando ambos estão definidos, Claude Code a desativa

```json settings.json theme={null}
{
  "tui": "fullscreen"
}
```

Sob tmux `-CC` ou sobre SSH para Windows, Claude Code mantém o renderizador clássico a menos que você defina `CLAUDE_CODE_NO_FLICKER=1`. Sessões em segundo plano abertas a partir da [visualização de agentes](https://code.claude.com/docs/pt/agent-view.md) sempre usam o renderizador em tela cheia independentemente desta configuração.

### `verbose`

Por padrão, a transcrição colapsa cada chamada de ferramenta para um resumo curto, como o comando que Claude executou e uma contagem de linhas de sua saída, e você pressiona `Ctrl+O` para alternar a transcrição inteira para a visualização expandida quando quiser os detalhes. Defina esta chave como `true` para mostrar a entrada e saída completas de cada chamada de ferramenta inline conforme acontece, o que é útil quando você está depurando um hook, um servidor MCP ou um comando shell longo. Aparece em `/config` como **Verbose output**.

* **Escopo**: [`Any file`](#scopes). Um valor em `~/.claude.json` de uma versão anterior se aplica quando nenhum arquivo de configurações a define.
* **Tipo**: Boolean
  * `true`: você vê saída completa de ferramenta
  * `false`: você vê resumos truncados de saída de ferramenta
* **Padrão**: `false`
* **Substituições por sessão**: [`--verbose`](https://code.claude.com/docs/pt/cli-reference#cli-flags) tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "verbose": true
}
```

Um valor [`viewMode`](#viewmode) ou uma seleção sticky `/focus` substitui esta chave a cada sessão.

### `viewMode`

Defina a visualização de transcrição em que Claude Code começa: `"default"`, `"verbose"`, ou `"focus"`. Quando definido, substitui tanto a seleção sticky `/focus` quanto a configuração [`verbose`](#verbose).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"default"`: a transcrição normal com saída de ferramenta truncada
  * `"verbose"`: a transcrição com saída de ferramenta completa
  * `"focus"`: apenas seu último prompt, um resumo de uma linha de chamadas de ferramenta com diffstats de edição, e a resposta final. No terminal, a visualização de foco precisa do [renderizador em tela cheia](#tui)
* **Padrão**: não definido, portanto a configuração `verbose` e sua última escolha `/focus` se aplicam
* **Substituições por sessão**: [`--verbose`](https://code.claude.com/docs/pt/cli-reference#cli-flags) tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "viewMode": "focus"
}
```

### `vimInsertModeRemaps`

Mapeie sequências de INSERT-mode de duas teclas para Escape no [modo de editor vim](https://code.claude.com/docs/pt/interactive-mode.md#vim-editor-mode). Cada chave é exatamente dois caracteres imprimíveis digitados em sequência, e `"<Esc>"` é o único alvo suportado; Claude Code ignora outras entradas.

* **Escopo**: [`User or managed`](#scopes). Um repositório não pode remapear seus pressionamentos de tecla.
* **Tipo**: objeto mapeando uma sequência de dois caracteres para `"<Esc>"`
* **Padrão**: não definido

```json settings.json theme={null}
{
  "vimInsertModeRemaps": {
    "jj": "<Esc>"
  }
}
```

Não tem efeito a menos que `editorMode` seja `"vim"`. Veja [Remapear sequências de tecla de INSERT-mode](https://code.claude.com/docs/pt/interactive-mode.md#remap-insert-mode-key-sequences).

### `voice`

Ative [ditado por voz](https://code.claude.com/docs/pt/voice-dictation.md) e escolha como a tecla de ditado se comporta. Claude Code escreve este objeto para você quando você executa `/voice`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto com `enabled` como um Boolean, `autoSubmit` como um Boolean que se aplica apenas no modo hold, e `mode`, um de:
  * `"hold"`: você segura a tecla de ditado enquanto fala e a solta para parar
  * `"tap"`: você toca a tecla uma vez para começar a gravar e novamente para enviar
* **Padrão**: não definido, portanto o ditado está desativado; quando `enabled` é `true` e `mode` não está definido, Claude Code usa `"hold"`

Este exemplo ativa o ditado e faz a tecla tocar uma vez para começar a gravar e novamente para enviar:

```json settings.json theme={null}
{
  "voice": {
    "enabled": true,
    "mode": "tap"
  }
}
```

`autoSubmit` envia o prompt quando você solta a tecla no modo hold. O ditado por voz requer uma conta claude.ai.

### `voiceEnabled`

> [!WARNING]
>
> Descontinuado desde v2.1.92, quando o objeto [`voice`](#voice) o substituiu. Claude Code ainda o lê para que arquivos de configurações mais antigos continuem funcionando, mas novas configurações devem definir `voice.enabled`.

Ative o ditado por voz com o formulário Boolean único que precede o objeto `voice`. Quando ambos estão definidos, `voice.enabled` se aplica.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o ditado por voz está ativado quando você está conectado com uma conta claude.ai e a política da sua organização permite voz, a menos que `voice.enabled` esteja definido
  * `false`: o ditado por voz está desativado, a menos que `voice.enabled` esteja definido
* **Padrão**: não definido

```json settings.json theme={null}
{
  "voiceEnabled": true
}
```

### `wheelScrollAccelerationEnabled`

Acelere a velocidade de rolagem da roda do mouse durante rolagens rápidas em [renderização em tela cheia](https://code.claude.com/docs/pt/fullscreen.md#mouse-wheel-scrolling). Defina como `false` para uma taxa de rolagem constante por entalhe de roda.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code acelera a velocidade de rolagem da roda do mouse durante rolagens rápidas
  * `false`: Claude Code rola a uma taxa constante por entalhe de roda
* **Padrão**: `true`

```json settings.json theme={null}
{
  "wheelScrollAccelerationEnabled": false
}
```

## Git e atribuição

Controle a atribuição que Claude Code adiciona aos commits e pull requests e como funciona com git.

### `attribution`

Personalize a atribuição que Claude Code adiciona aos commits git e pull requests. Os commits recebem um [git trailer](https://git-scm.com/docs/git-interpret-trailers) como `Co-Authored-By` por padrão; as descrições de pull request recebem texto simples. Defina cada parte separadamente com as sub-chaves abaixo.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto com strings `commit` e `pr` e um Boolean `sessionUrl`, ou `false` para desativar os três. O valor `false` requer Claude Code v2.1.281 ou posterior; versões anteriores o rejeitam e [pulam todo o arquivo de configurações do usuário, projeto ou local](https://code.claude.com/docs/pt/settings.md#fix-a-broken-settings-file) que o contém
* **Padrão**: não definido, então Claude Code usa a atribuição padrão mostrada em cada sub-chave

Para desativar o trailer de commit, o texto de pull request e o link da sessão que Claude Code adiciona, defina `attribution` como `false`. Em um arquivo de configurações que versões anteriores também leem, defina [`commit`](#attribution-commit) e [`pr`](#attribution-pr) como strings vazias e [`sessionUrl`](#attribution-sessionurl) como `false` em vez disso.

Para o texto que Claude Code adiciona, este exemplo substitui a atribuição de commit, remove a atribuição de pull request e descarta o link da sessão:

```json settings.json theme={null}
{
  "attribution": {
    "commit": "Generated with AI\n\nCo-Authored-By: AI <ai@example.com>",
    "pr": "",
    "sessionUrl": false
  }
}
```

Depois que você definir `commit` ou `pr`, Claude Code ignora a configuração `includeCoAuthoredBy` descontinuada e usa seu texto padrão para qualquer um dos dois que você deixou não definido.

Claude Code informa a Claude que suas próprias instruções sobre atribuição, como uma regra CLAUDE.md ou [de memória](https://code.claude.com/docs/pt/memory.md), têm precedência sobre essas linhas de commit e PR, a menos que a linha esteja definida em [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md).

### `includeCoAuthoredBy`

> [!WARNING]
>
> Descontinuado desde v2.0.62, quando [`attribution`](#attribution) o substituiu. Claude Code ainda o lê, mas novas configurações devem definir `attribution`.

Claude Code ainda honra `includeCoAuthoredBy: false` de arquivos de configuração anteriores a `attribution`, mas o ignora depois que você define `attribution.commit` ou `attribution.pr`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: o mesmo que não definido; Claude Code adiciona o trailer de commit e o texto de atribuição de pull request
  * `false`: Claude Code omite tanto o trailer de commit quanto o texto de atribuição de pull request, a menos que `attribution` defina `commit` ou `pr`, caso em que as regras de [`attribution`](#attribution) se aplicam
* **Padrão**: `true`

```json settings.json theme={null}
{
  "includeCoAuthoredBy": false
}
```

### `includeGitInstructions`

Claude Code fornece a Claude duas partes relacionadas a git de contexto: suas instruções integradas sobre como escrever commits e pull requests, na descrição da ferramenta Bash, e um snapshot de status git do seu repositório. O snapshot contém o branch atual, o branch principal, saída de `git status` e commits recentes. Claude Code o lê quando uma conversa começa.

Defina esta chave como `false` para deixar ambas de fora, por exemplo quando você usa suas próprias skills de fluxo de trabalho git.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code inclui suas instruções integradas de fluxo de trabalho de commit e pull request e o snapshot de status git. As sessões em nuvem nunca incluem o snapshot
  * `false`: Claude Code deixa ambas de fora
* **Padrão**: `true`
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_GIT_INSTRUCTIONS`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "includeGitInstructions": false
}
```

Se você substituir o system prompt no [modo não interativo](https://code.claude.com/docs/pt/headless.md) ou no Agent SDK, a sessão começa sem o snapshot mesmo quando esta chave é `true`:

* **Execuções com `-p`**: você substitui o prompt quando passa [`--system-prompt`](https://code.claude.com/docs/pt/cli-reference#system-prompt-flags) ou `--system-prompt-file`. Você também o substitui quando executa um agente customizado com seu próprio prompt, selecionado com [`--agent`](https://code.claude.com/docs/pt/sub-agents#invoke-subagents-explicitly) ou a configuração [`agent`](#agent). Fora do [modo bare](https://code.claude.com/docs/pt/headless.md#start-faster-with-bare-mode), para manter o snapshot, execute sem um agente customizado e adicione suas instruções com [`--append-system-prompt`](https://code.claude.com/docs/pt/cli-reference#system-prompt-flags) em vez de substituir o prompt.
* **[Agent SDK](https://code.claude.com/docs/pt/agent-sdk/modifying-system-prompts.md)**: você substitui o prompt com um system prompt customizado ou um agente de thread principal customizado. Se você não definir nenhum system prompt, o SDK usa seu padrão mínimo e a sessão também começa sem o snapshot. Fora do [modo bare](https://code.claude.com/docs/pt/headless.md#start-faster-with-bare-mode), para manter o snapshot, use o preset `claude_code` sem um `agent` customizado.

### `prUrlTemplate`

Aponte os links de PR que Claude Code renderiza, no badge de rodapé e em resumos de resultado de ferramenta, para uma ferramenta de revisão de código interna em vez de `github.com`. Claude Code substitui `{host}`, `{owner}`, `{repo}`, `{number}` e `{url}` da URL de PR. Os links de [solicitação de merge GitLab](https://code.claude.com/docs/pt/interactive-mode.md#gitlab-merge-requests) em ambas as superfícies mantêm sua URL GitLab.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um template de URL usando qualquer um dos cinco placeholders
* **Padrão**: não definido

```json settings.json theme={null}
{
  "prUrlTemplate": "https://reviews.example.com/{owner}/{repo}/pull/{number}"
}
```

Claude Code aplica o template apenas aos links que renderiza; um número de PR que Claude escreve em uma mensagem, como `#123`, permanece como Claude o escreveu. Uma URL que não tem a forma `/pull/<number>` é deixada inalterada.

### `attribution.commit`

Defina o texto de atribuição que Claude Code adiciona aos commits git, incluindo qualquer trailer. Defina como uma string vazia para ocultar a atribuição de commit.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string
* **Padrão**: não definido, então Claude Code adiciona `Co-Authored-By: <name> <noreply@anthropic.com>`. `<name>` é o nome do modelo, como `Claude Sonnet 5`. Quando um [subagente](https://code.claude.com/docs/pt/sub-agents.md) faz o commit, o trailer nomeia o modelo do subagente.
  * Quando Claude Code reconhece o modelo como um modelo Claude mas não consegue confirmar sua versão exata, escreve `Claude` sozinho.
  * Quando não consegue corresponder o ID do modelo a nenhum modelo Claude, como um modelo de terceiros servido através de um [`ANTHROPIC_BASE_URL`](https://code.claude.com/docs/pt/env-vars) customizado, escreve `Claude Code`.

Este exemplo substitui o trailer padrão por uma linha customizada e um trailer `Co-Authored-By` customizado:

```json settings.json theme={null}
{
  "attribution": {
    "commit": "Generated with AI\n\nCo-Authored-By: AI <ai@example.com>"
  }
}
```

### `attribution.pr`

Defina o texto de atribuição que Claude Code adiciona às descrições de pull request. Defina como uma string vazia para ocultar esse texto.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string
* **Padrão**: não definido, então Claude Code adiciona `🤖 Generated with [Claude Code](https://claude.com/claude-code)`

```json settings.json theme={null}
{
  "attribution": {
    "pr": ""
  }
}
```

### `attribution.sessionUrl`

Escolha se Claude Code instrui Claude a adicionar o link de sessão claude.ai aos commits e pull requests de uma sessão [na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md) ou de [Remote Control](https://code.claude.com/docs/pt/remote-control.md). A configuração abrange um trailer `Claude-Session` em commits e uma URL em descrições de pull request. Defina como `false` para omitir o link.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code instrui Claude a adicionar o link
  * `false`: Claude Code omite o link
* **Padrão**: `true`

```json settings.json theme={null}
{
  "attribution": {
    "sessionUrl": false
  }
}
```

## Hooks e automação

Registre hooks, restrinja quais hooks são executados e controle fluxos de trabalho. Para eventos de hook e payloads, consulte a [referência de hooks](https://code.claude.com/docs/pt/hooks.md).

### `allowedHttpHookUrls`

Limite quais URLs os [hooks HTTP](https://code.claude.com/docs/pt/hooks.md#http-hook-fields) podem atingir. Defina essa chave nas configurações gerenciadas para abranger os hooks que sua organização implanta, ou em qualquer arquivo de configurações para abranger outros hooks. Claude Code executa um hook abrangido apenas se sua URL corresponder a um padrão na lista mesclada entre os arquivos de configurações.

* **Escopo**: [`Any file`](#scopes). Arrays são mesclados entre arquivos de configurações.
* **Tipo**: array de padrões de URL, com `*` como curinga
* **Padrão**: não definido, portanto qualquer URL é permitida

Este exemplo permite qualquer URL sob `https://hooks.example.com/` e qualquer URL `http://localhost`:

```json settings.json theme={null}
{
  "allowedHttpHookUrls": ["https://hooks.example.com/*", "http://localhost:*"]
}
```

A correspondência de nome de host não diferencia maiúsculas de minúsculas e trata `hooks.example.com.`, com o ponto final que marca um nome de domínio totalmente qualificado, da mesma forma que `hooks.example.com`, que é como o DNS os trata.

Na opção `managedSettings` do Agent SDK, Claude Code ignora uma lista com entradas, portanto passe-a na [opção `settings`](https://code.claude.com/docs/pt/agent-sdk/typescript#options) do SDK em vez disso. Consulte [o que uma lista vazia faz nas configurações pai](https://code.claude.com/docs/pt/claude-apps-gateway#how-hook-and-skill-keys-in-parent-settings-take-effect).

### `allowManagedHooksOnly`

Restrinja a execução de hooks apenas aos hooks que sua organização implanta.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Booleano
  * `true`: apenas hooks gerenciados são executados, além de hooks do Agent SDK e hooks de plugins que suas configurações gerenciadas forçam a ativar. Consulte [O que é executado sob `allowManagedHooksOnly`](#what-runs-under-allowmanagedhooksonly)
  * `false`: hooks de todos os escopos de configurações e plugins são executados
* **Padrão**: não definido, portanto hooks de todos os escopos de configurações e plugins são executados

```json managed-settings.json theme={null}
{
  "allowManagedHooksOnly": true
}
```

#### O que é executado sob `allowManagedHooksOnly`

Quando você o define como `true`, Claude Code altera quais hooks e comandos semelhantes a hooks são carregados:

* **Hooks gerenciados e SDK são executados**: hooks de configurações gerenciadas e hooks que o [Agent SDK](https://code.claude.com/docs/pt/agent-sdk/overview.md) registra em processo
* **Hooks de plugins forçadamente ativados são executados**: hooks de plugins que suas configurações gerenciadas forçam a ativar através de [`enabledPlugins`](#enabledplugins). Claude Code corresponde ao ID completo `plugin@marketplace`, portanto um plugin com o mesmo nome de um marketplace diferente permanece bloqueado. Isso permite que você distribua hooks verificados através de um marketplace da organização enquanto bloqueia tudo o mais. Um [mod](https://code.claude.com/docs/pt/plugins/mods/overview.md) em tal plugin é carregado apenas quando [conta como da sua organização](https://code.claude.com/docs/pt/plugins/mods/admin.md#install-your-organizations-mods)
* **Monitores de outros plugins são bloqueados**: os [monitores](https://code.claude.com/docs/pt/plugins/components.md#monitors) de um plugin não são iniciados a menos que o plugin seja forçadamente ativado. Requer Claude Code v2.1.310 ou posterior
* **Tudo o mais é bloqueado**: hooks de usuário, projeto e local, hooks e mods de outros plugins instalados e hooks declarados no frontmatter do agente. [Mods integrados ao Claude Code](https://code.claude.com/docs/pt/plugins/mods/overview.md#mods-built-into-claude-code) continuam sendo executados. Para bloquear apenas os mods dos usuários, defina [`allowManagedModsOnly`](https://code.claude.com/docs/pt/plugins/mods/admin#set-options-on-the-built-in-guard) em vez disso.
* **Plugins com origem em comando são desativados**: Claude Code também desativa plugins com uma [fonte `command`](https://code.claude.com/docs/pt/plugins/marketplace-reference#command-plugin-source), incluindo plugins forçadamente ativados em `enabledPlugins` gerenciado, a menos que você defina [`disableCommandPluginSources`](#disablecommandpluginsources) explicitamente como `false`
* **Comandos `headersHelper` do marketplace são bloqueados**: Claude Code também bloqueia comandos [`headersHelper`](https://code.claude.com/docs/pt/plugins/host-marketplace#authenticate-archive-downloads) do marketplace a menos que [`disableCommandPluginSources`](#disablecommandpluginsources) seja explicitamente definido como `false`, exceto para um marketplace que as próprias configurações gerenciadas declaram. Requer Claude Code v2.1.238 ou posterior
* **Linha de status e sugestão de arquivo restringem-se a configurações gerenciadas**: Claude Code lê [`statusLine`](https://code.claude.com/docs/pt/statusline) e [`fileSuggestion`](#filesuggestion) apenas de configurações gerenciadas, seguindo os [gates de linha de status e sugestão de arquivo](#status-line-and-file-suggestion-gates)

O comando [`/goal`](https://code.claude.com/docs/pt/goal) não pode ser executado enquanto essa chave está definida, porque depende de hooks.

#### Dificulte a edição de hooks de plugins forçadamente ativados

Se suas configurações gerenciadas forçam a ativação de um plugin, os desenvolvedores podem editar os hooks dele quando Claude Code o executa a partir de [uma cópia no diretório `~/.claude/plugins` deles](https://code.claude.com/docs/pt/plugins/loading#in-place-and-copied-plugins). Plugins de um marketplace remoto são executados a partir dessa cópia. Para dificultar a edição de um hook, escolha uma destas abordagens:

* **Mova o hook para as configurações gerenciadas onde você define `allowManagedHooksOnly`**: ele fica então tão difícil de editar quanto essas configurações, que um desenvolvedor com direitos de administrador na máquina [ainda pode alterar](https://code.claude.com/docs/pt/managed-settings.md#what-a-developer-can-change). Se o hook executa um script, coloque o script em cada máquina em um diretório no qual apenas um administrador possa escrever, incluindo os diretórios pai.
* **Mantenha o hook em um plugin**: em cada máquina, implante o marketplace do plugin em um diretório no qual apenas um administrador possa escrever, incluindo os diretórios pai. [Declare esse diretório](https://code.claude.com/docs/pt/plugins/mods/admin.md#install-your-organizations-mods) por caminho absoluto na configuração gerenciada [`extraKnownMarketplaces`](#extraknownmarketplaces) e liste o plugin no marketplace por caminho relativo para que Claude Code o execute a partir dali.

Se você mantiver o hook em um plugin que precisa de [pacotes Node.js](https://code.claude.com/docs/pt/plugins/loading.md#when-the-dependency-install-runs), instale-os você mesmo na pasta do plugin dentro do diretório do marketplace. Se você também restringir marketplaces com [`strictKnownMarketplaces`](#strictknownmarketplaces), adicione o diretório do marketplace a essa lista; caso contrário, Claude Code se recusa a registrar o marketplace.

### `disableAllHooks`

Desative [hooks](https://code.claude.com/docs/pt/hooks.md#disable-or-remove-hooks), qualquer [linha de status](https://code.claude.com/docs/pt/statusline.md) personalizada e qualquer comando [sugestão de arquivo](#filesuggestion) personalizado. Use-o para desativar todos esses temporariamente sem deletá-los de suas configurações.

* **Escopo**: [`Any file`](#scopes). Apenas configurações gerenciadas podem desativar hooks gerenciados.
* **Tipo**: Booleano
  * `true`: Claude Code desativa hooks, qualquer linha de status personalizada e qualquer comando de sugestão de arquivo personalizado
  * `false`: hooks, a linha de status e o comando de sugestão de arquivo são executados
* **Padrão**: não definido, portanto hooks são executados

```json settings.json theme={null}
{
  "disableAllHooks": true
}
```

O alcance depende de qual arquivo carrega a chave:

* **Em configurações gerenciadas**: Claude Code desativa todos os hooks configurados, incluindo os gerenciados, e continua executando os hooks que o [Agent SDK](https://code.claude.com/docs/pt/agent-sdk/overview.md) registra em processo
* **Na opção `managedSettings` do Agent SDK**: em uma máquina onde um administrador implanta configurações gerenciadas, Claude Code ignora essa chave a menos que o administrador [permita que um host incorporador adicione políticas](https://code.claude.com/docs/pt/managed-settings.md#let-an-embedding-host-add-policy). Onde a chave tem efeito, hooks de usuário, projeto, local e plugin param, assim como quaisquer hooks na opção `settings` do SDK. Os hooks gerenciados de um administrador, os hooks de plugins [forçadamente ativados](#enabledplugins) e seus [callbacks de hook do SDK](https://code.claude.com/docs/pt/agent-sdk/hooks.md) continuam sendo executados. Requer Claude Code v2.1.309 ou posterior.
* **Em qualquer outro arquivo de configurações**: Claude Code desativa hooks de projeto e local e, na maioria dos casos, hooks de usuário e plugin. Hooks gerenciados, hooks do Agent SDK e hooks de plugins forçadamente ativados em [`enabledPlugins`](#enabledplugins) gerenciado continuam sendo executados.

A chave também interrompe [mods](https://code.claude.com/docs/pt/plugins/mods/overview.md), que são plugins cujo código registra hooks:

* **Em configurações gerenciadas**: os mods em todos os plugins instalados são interrompidos, incluindo os da sua organização
* **Em qualquer outro arquivo de configurações**: os mods que você instalou são interrompidos, e os [mods da sua organização](https://code.claude.com/docs/pt/plugins/mods/admin.md#install-your-organizations-mods) continuam sendo executados

Mods integrados ao Claude Code continuam sendo executados em ambos os casos. Cada um tem [seu próprio controle](https://code.claude.com/docs/pt/plugins/mods/overview.md#mods-built-into-claude-code).

Manter hooks do Agent SDK em execução quando configurações gerenciadas definem essa chave requer Claude Code v2.1.242 ou posterior.

O comando [`/goal`](https://code.claude.com/docs/pt/goal) não pode ser executado enquanto hooks estão desativados, e o menu `/hooks` mostra um aviso em vez de seus hooks.

#### Gates de linha de status e sugestão de arquivo

Claude Code toma duas decisões para `statusLine` e `fileSuggestion`, nesta ordem:

* **Desativado completamente**: quando configurações gerenciadas definem `disableAllHooks`, ou quando a pasta não é confiável sob a mesma [regra de confiança de workspace que hooks em arquivos de configurações](https://code.claude.com/docs/pt/permissions.md#what-runs-before-you-trust-a-folder)
* **Restringido a configurações gerenciadas**: quando [`allowManagedHooksOnly`](#allowmanagedhooksonly) está definido, quando `disableAllHooks` é `true` fora de configurações gerenciadas após [precedência de configurações](https://code.claude.com/docs/pt/hooks.md#disable-or-remove-hooks) ser aplicada, ou quando você inicia Claude Code com `--safe-mode`

Sob restrição, Claude Code executa um valor gerenciado se um for implantado. Caso contrário, ele ignora seu valor sem aviso: a linha de status é desativada e o autocomplete `@` volta para a sugestão de arquivo integrada.

### `disableWorkflows`

Desative [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md#turn-workflows-off) e os comandos de fluxo de trabalho agrupados para todos que suas configurações alcançam, como uma organização através de configurações gerenciadas. Para ativar ou desativar fluxos de trabalho apenas para você, use [`enableWorkflows`](#enableworkflows) em vez disso, que o toggle **Dynamic workflows** em `/config` escreve em suas configurações de usuário.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code desativa fluxos de trabalho dinâmicos e os comandos de fluxo de trabalho agrupados para todos que suas configurações alcançam
  * `false`: o mesmo que não definido; se fluxos de trabalho estão ativados então segue [`enableWorkflows`](#enableworkflows) e o padrão do seu plano
* **Padrão**: `false`
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_WORKFLOWS`](https://code.claude.com/docs/pt/env-vars) desativa fluxos de trabalho por uma sessão; qualquer um dos dois que os desativa, o outro não pode ativá-los novamente

```json settings.json theme={null}
{
  "disableWorkflows": true
}
```

### `enableWorkflows`

Ative ou desative [fluxos de trabalho dinâmicos](https://code.claude.com/docs/pt/workflows.md) para você quando o padrão do seu plano não é o que você quer. Aparece em `/config` como **Dynamic workflows**, que escreve essa chave em suas configurações de usuário e a remove novamente quando você alterna de volta para o padrão do seu plano. Para desativar fluxos de trabalho para todos a partir de configurações gerenciadas, use [`disableWorkflows`](#disableworkflows) em vez disso.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code ativa fluxos de trabalho dinâmicos para você
  * `false`: Claude Code desativa fluxos de trabalho dinâmicos para você
* **Padrão**: não definido, portanto fluxos de trabalho estão ativados a menos que você esteja no plano Pro, onde estão desativados
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_WORKFLOWS`](https://code.claude.com/docs/pt/env-vars) desativa fluxos de trabalho por uma sessão, e `true` aqui não pode ativá-los novamente enquanto estiver definido

```json settings.json theme={null}
{
  "enableWorkflows": true
}
```

[`disableWorkflows`](#disableworkflows) e a política de fluxos de trabalho da sua organização também têm precedência: `enableWorkflows: true` não pode ativar fluxos de trabalho novamente enquanto qualquer fonte os desativa. Claude Code oculta a linha `/config` enquanto uma fonte diferente de suas configurações de usuário define `enableWorkflows`, ou define `disableWorkflows` como `true`.

### `hooks`

Execute seus próprios comandos, prompts, agentes, requisições HTTP ou ferramentas MCP como [hooks](https://code.claude.com/docs/pt/hooks.md) em pontos do ciclo de vida do Claude Code, como antes de uma chamada de ferramenta ou quando uma sessão inicia; a [referência de hooks](https://code.claude.com/docs/pt/hooks.md#hook-events) lista todos os eventos, seu payload e seus códigos de saída. Cada evento mapeia para uma lista de grupos de matcher, e cada grupo lista os handlers a executar quando o matcher se aplica.

* **Escopo**: [`Any file`](#scopes). Hooks são mesclados entre arquivos em vez de se substituírem, e hooks de configurações gerenciadas não podem ser removidos de outros arquivos.
* **Tipo**: objeto com chave por [evento de hook](https://code.claude.com/docs/pt/hooks.md#hook-events); cada valor é um array de grupos `{ "matcher", "hooks" }` cujas entradas `hooks` têm um `type` de `"command"`, `"prompt"`, `"agent"`, `"http"` ou `"mcp_tool"`
* **Padrão**: não definido, portanto nenhum hook é executado

Este exemplo executa um script antes de cada chamada de ferramenta Bash:

```json settings.json theme={null}
{
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Bash",
        "hooks": [
          { "type": "command", "command": "~/.claude/hooks/check-bash.sh" }
        ]
      }
    ]
  }
}
```

Para cada evento, padrão de matcher e campo de handler, consulte a [referência de hooks](https://code.claude.com/docs/pt/hooks.md#configuration). Para desativar hooks, consulte [`disableAllHooks`](#disableallhooks); para limitar hooks aos que sua organização implanta, consulte [`allowManagedHooksOnly`](#allowmanagedhooksonly).

### `httpHookAllowedEnvVars`

Um [hook HTTP](https://code.claude.com/docs/pt/hooks.md#http-hook-fields) pode colocar o valor de uma variável de ambiente em um cabeçalho de requisição, por exemplo um cabeçalho `Authorization: Bearer $HOOK_TOKEN`, mas apenas para variáveis que o hook lista em seu próprio `allowedEnvVars`.

Defina essa chave nas configurações gerenciadas para abranger os hooks que sua organização implanta, ou em qualquer arquivo de configurações para abranger outros hooks. Um hook abrangido pode usar uma variável apenas se tanto seu próprio `allowedEnvVars` quanto a lista desta chave, mesclada entre os arquivos de configurações, a nomearem.

* **Escopo**: [`Any file`](#scopes). Arrays são mesclados entre arquivos de configurações.
* **Tipo**: array de nomes de variáveis de ambiente
* **Padrão**: não definido, portanto a lista `allowedEnvVars` de cada hook se aplica

Este exemplo limita a interpolação de cabeçalho a `MY_TOKEN` e `HOOK_SECRET`:

```json settings.json theme={null}
{
  "httpHookAllowedEnvVars": ["MY_TOKEN", "HOOK_SECRET"]
}
```

Na opção `managedSettings` do Agent SDK, Claude Code ignora uma lista com entradas, portanto passe-a na [opção `settings`](https://code.claude.com/docs/pt/agent-sdk/typescript#options) do SDK em vez disso. Consulte [o que uma lista vazia faz nas configurações pai](https://code.claude.com/docs/pt/claude-apps-gateway#how-hook-and-skill-keys-in-parent-settings-take-effect).

### `workflowKeywordTriggerEnabled`

Escolha se digitar a palavra-chave `ultracode` em um prompt dispara um [fluxo de trabalho dinâmico](https://code.claude.com/docs/pt/workflows.md#ask-for-a-workflow-in-your-prompt). Defina como `false` para digitar a palavra sem disparar um.

* **Escopo**: [`Any file`](#scopes). Aparece em `/config` como **Ultracode keyword trigger**.
* **Tipo**: Booleano
  * `true`: digitar `ultracode` em um prompt dispara um fluxo de trabalho dinâmico
  * `false`: você pode digitar a palavra sem disparar um
* **Padrão**: `true`

```json settings.json theme={null}
{
  "workflowKeywordTriggerEnabled": false
}
```

A configuração de esforço `ultracode`, `/workflows` e comandos de fluxo de trabalho salvos não são afetados.

### `workflowSizeGuideline`

Defina a [contagem de agentes que Claude visa](https://code.claude.com/docs/pt/workflows.md#set-a-size-guideline) nos fluxos de trabalho dinâmicos que escreve. Claude Code envia o valor para Claude como conselho, não um limite imposto: `"small"` pede menos de 5 agentes, `"medium"` menos de 10 e `"large"` menos de 50. Escolha `"small"` quando você quer limitar o que um fluxo de trabalho gasta.

* **Escopo**: [`Any file`](#scopes). Um valor lá tem precedência sobre a escolha **Dynamic workflow size** em `/config`, que Claude Code armazena em `~/.claude.json`, e Claude Code oculta essa linha enquanto um arquivo de configurações define a chave.
* **Tipo**: string, um de:
  * `"unrestricted"`: sem diretriz, portanto Claude dimensiona o fluxo de trabalho para a tarefa
  * `"small"`: Claude visa menos de 5 agentes
  * `"medium"`: Claude visa menos de 10 agentes
  * `"large"`: Claude visa menos de 50 agentes
* **Padrão**: `"medium"`, ou `"small"` quando você está conectado em um plano Pro com Claude Code v2.1.271 ou posterior

```json settings.json theme={null}
{
  "workflowSizeGuideline": "small"
}
```

## Plugins e skills

Ative plugins, registre marketplaces, restrinja quais fontes de plugin sua organização permite e controle quais skills são carregadas. Para instalar e criar plugins, consulte [Plugins](https://code.claude.com/docs/pt/plugins/overview.md).

### `disableBundledSkills`

Desative as [skills](https://code.claude.com/docs/pt/skills.md) e os workflows incluídos no Claude Code. Claude Code remove completamente as skills e os workflows incluídos, enquanto comandos integrados como `/init` permanecem digitáveis, mas ficam ocultos do modelo.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code remove as skills e os workflows incluídos e oculta comandos integrados como `/init` do modelo
  * `false`: as skills incluídas são carregadas
* **Padrão**: não definido, portanto as skills incluídas são carregadas
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_BUNDLED_SKILLS`](https://code.claude.com/docs/pt/env-vars) definido como `1` desativa as skills incluídas por uma sessão; qualquer um dos dois que as desativar, o outro não pode reativá-las

```json settings.json theme={null}
{
  "disableBundledSkills": true
}
```

Skills de plugins, `.claude/skills/` e `.claude/commands/` não são afetados. `/doctor` permanece digitável como os comandos integrados; para ocultá-lo, defina [`DISABLE_DOCTOR_COMMAND`](https://code.claude.com/docs/pt/env-vars) em vez disso.

### `disableSkillShellExecution`

Desative a execução de shell inline para blocos `` !`...` `` e ` ```! ` em [skills](https://code.claude.com/docs/pt/skills.md) e comandos personalizados de fontes de usuário, projeto, plugin, sincronizadas ou de diretório adicional. Claude Code substitui cada comando por `[shell command execution disabled by policy]` em vez de executá-lo.

* **Escopo**: [`Any file`](#scopes). Um `true` em configurações gerenciadas não pode ser sobrescrito por `false` em outro lugar.
* **Tipo**: Boolean
  * `true`: Claude Code substitui cada comando de shell inline por `[shell command execution disabled by policy]` em vez de executá-lo
  * `false`: o shell inline pode ser executado
* **Padrão**: não definido, portanto o shell inline pode ser executado

```json settings.json theme={null}
{
  "disableSkillShellExecution": true
}
```

Skills incluídas e skills implantadas através de configurações gerenciadas não são afetadas.

### `skillOverrides`

Oculte ou recolha um [skill](https://code.claude.com/docs/pt/skills.md#override-skill-visibility-from-settings) sem editar seu `SKILL.md`. Claude Code aplica o valor sob o nome de cada skill à lista de skills que Claude vê e ao seu autocomplete `/`.

* **Escopo**: [`Any file`](#scopes). O menu `/skills` escreve em `.claude/settings.local.json`.
* **Tipo**: objeto mapeando nome da skill para um de:
  * `"on"`: Claude vê o skill e você pode digitar `/name`
  * `"name-only"`: Claude vê o skill pelo nome sem sua descrição
  * `"user-invocable-only"`: Claude não vê o skill, mas você ainda pode digitar `/name`
  * `"off"`: Claude não vê o skill e `/name` fica oculto do autocomplete
* **Padrão**: não definido, portanto cada skill é `"on"`

Este exemplo lista `legacy-context` para Claude apenas pelo nome e oculta `deploy` de Claude e do autocomplete `/`:

```json settings.json theme={null}
{
  "skillOverrides": {
    "legacy-context": "name-only",
    "deploy": "off"
  }
}
```

As substituições não se aplicam a skills de plugins instalados a partir de um marketplace, que você gerencia através de `/plugin`.

Em configurações gerenciadas e arquivos passados com `--settings`, uma chave em um alias de skill incluída, como `checkup` para `/doctor`, também se aplica à skill; consulte [como chaves de alias se combinam com chaves no próprio nome da skill](https://code.claude.com/docs/pt/skills.md#override-skill-visibility-from-settings).

### `syncClaudeAiSkills`

Desative o download dos [skills habilitados para sua conta claude.ai](https://code.claude.com/docs/pt/skills.md#how-synced-skills-behave) em [sessões de terminal onde você faz login com essa conta](https://code.claude.com/docs/pt/skills.md#where-synced-skills-load).

* **Escopo**: [`User, local, or managed`](#scopes), e arquivos passados com `--settings`.
* **Tipo**: Boolean
  * `false`: Claude Code para de baixar skills sincronizadas e pode mover as já baixadas para uma [pasta `.trash/`](https://code.claude.com/docs/pt/claude-directory#cleaned-up-automatically)
  * `true`: o mesmo que não definido
* **Padrão**: não definido, portanto sessões conectadas com sua conta claude.ai sincronizam suas skills

Este exemplo impede que sessões de terminal baixem os skills da conta:

```json settings.json theme={null}
{
  "syncClaudeAiSkills": false
}
```

### `syncClaudeAiPlugins`

Desative o download dos [plugins habilitados para sua conta claude.ai](https://code.claude.com/docs/pt/plugins/loading.md#synced-plugins) em sessões de terminal onde você faz login com essa conta. Claude Code os baixa em `~/.claude/plugins/synced/` e carrega cada um como `<name>@synced`. Requer Claude Code v2.1.273 ou posterior.

* **Escopo**: [`User, local, or managed`](#scopes), e arquivos passados com `--settings`.
* **Tipo**: Boolean
  * `false`: Claude Code para de baixar plugins sincronizados e para de carregar os já em `~/.claude/plugins/synced/`. Em configurações de usuário ou gerenciadas, também os move para `~/.claude/plugins/.trash/`
  * `true`: o mesmo que não definido
* **Padrão**: não definido, portanto sessões conectadas com sua conta claude.ai sincronizam seus plugins

Para desativar um plugin sincronizado que sua organização não exige, defina `"<name>@synced": false` em [`enabledPlugins`](#enabledplugins).

Este exemplo impede que sessões de terminal baixem os plugins da conta:

```json settings.json theme={null}
{
  "syncClaudeAiPlugins": false
}
```

### `allowedChannelPlugins`

Escolha quais plugins de [canal](https://code.claude.com/docs/pt/channels.md) podem enviar mensagens para sessões em sua organização. Quando você o define, Claude Code usa sua lista no lugar da lista de permissões padrão da Anthropic; cada entrada nomeia um plugin e o marketplace de onde vem.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: array de objetos, cada um com strings `marketplace` e `plugin`. Uma entrada também pode ser uma string `"plugin@marketplace"` como `"telegram@claude-plugins-official"`, que Claude Code trata como o objeto equivalente. A forma de string requer Claude Code v2.1.267 ou posterior; versões anteriores rejeitam todo o valor `allowedChannelPlugins` quando contém uma
* **Padrão**: não definido, portanto Claude Code usa a allowlist padrão da Anthropic

Este exemplo ativa channels e permite apenas o plugin Telegram do marketplace oficial da Anthropic:

```json managed-settings.json theme={null}
{
  "channelsEnabled": true,
  "allowedChannelPlugins": [
    { "marketplace": "claude-plugins-official", "plugin": "telegram" }
  ]
}
```

Um array vazio bloqueia cada plugin de canal, exceto quando um usuário o carrega com [`--dangerously-load-development-channels`](https://code.claude.com/docs/pt/channels#restrict-which-channel-plugins-can-run).

Esta chave entra em vigor depois que channels passam pela porta [`channelsEnabled`](#channelsenabled) para a conta: em planos Team e Enterprise, e em contas Console com configurações gerenciadas, isso significa `channelsEnabled: true`. Consulte [Restringir quais plugins de channel podem ser executados](https://code.claude.com/docs/pt/channels.md#restrict-which-channel-plugins-can-run).

### `blockedMarketplaces`

Bloqueie fontes de marketplace de plugin para sua organização. Claude Code verifica a lista de bloqueio ao adicionar marketplace e na instalação, atualização, refresh e atualização automática de plugins, portanto um marketplace que alguém adicionou antes de você definir a política não pode ser usado para buscar plugins. Fontes bloqueadas são verificadas antes do download, portanto nunca tocam o sistema de arquivos.

Se você definir esta chave no [console de administração claude.ai](https://code.claude.com/docs/pt/server-managed-settings.md), claude.ai também a aplica quando qualquer pessoa em sua organização adiciona um marketplace de um repositório git em claude.ai, como [Como as restrições funcionam](https://code.claude.com/docs/pt/plugins/org.md#restrict-what-users-can-install) descreve.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: array de objetos de fonte de marketplace, nas mesmas formas que [`strictKnownMarketplaces`](#allowed-source-types)
* **Padrão**: não definido, portanto nenhum marketplace é bloqueado

Este exemplo bloqueia um repositório GitHub como fonte de marketplace:

```json managed-settings.json theme={null}
{
  "blockedMarketplaces": [
    { "source": "github", "repo": "untrusted/plugins" }
  ]
}
```

Uma entrada `github` pode usar a forma [owner-wildcard](#owner-wildcards) `"owner/*"` para bloquear cada repositório sob esse proprietário GitHub, que requer Claude Code v2.1.223 ou posterior. Adicione `{ "source": "skills-dir" }` para parar Claude Code de carregar [plugins `@skills-dir`](https://code.claude.com/docs/pt/plugins/loading#plugins-shared-through-a-repository) tanto de `~/.claude/skills/` quanto do `.claude/skills/` de um projeto, sem restringir nenhum marketplace. Consulte [Restrições de marketplace gerenciadas](https://code.claude.com/docs/pt/plugins/org.md#restrict-what-users-can-install).

### `channelsEnabled`

Permita [canais](https://code.claude.com/docs/pt/channels.md) para sua organização. Em planos Team e Enterprise do claude.ai, Claude Code bloqueia channels até você definir isso como `true`. Para contas do [Anthropic Console](https://code.claude.com/docs/pt/authentication.md#claude-console-authentication) que autenticam com uma chave API, channels são permitidos por padrão. Se sua organização implanta configurações gerenciadas, Claude Code bloqueia channels nessas contas também até você definir esta chave como `true`.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code permite channels para sua organização
  * `false`: o mesmo que não definido; se os canais são bloqueados depende de seu plano, como indica a linha Padrão
* **Padrão**: não definido; os canais são bloqueados em planos Team e Enterprise e em contas Console com configurações gerenciadas, e permitidos em planos Pro, Max e Ultra e em contas Console sem configurações gerenciadas

```json managed-settings.json theme={null}
{
  "channelsEnabled": true
}
```

Para restringir quais plugins podem se registrar como channels uma vez habilitados, defina [`allowedChannelPlugins`](#allowedchannelplugins). Consulte [Controles Enterprise](https://code.claude.com/docs/pt/channels.md#enterprise-controls).

### `disableCommandPluginSources`

Bloqueie a [fonte de plugin `command`](https://code.claude.com/docs/pt/plugins/marketplace-reference#command-plugin-source), que instala um plugin executando um comando declarado pelo marketplace na máquina do usuário. Quando você o define como `true`, Claude Code nunca executa o comando, não instala ou atualiza plugins originários de comando, e para de carregar os já instalados. Defina como `false` para permitir explicitamente. Sempre que bloqueia fontes de comando, se você o define como `true` ou o deixa não definido sob [`allowManagedHooksOnly`](#allowmanagedhooksonly), também bloqueia comandos [`headersHelper`](https://code.claude.com/docs/pt/plugins/host-marketplace#authenticate-archive-downloads) do marketplace, exceto para um marketplace que as próprias configurações gerenciadas declaram. Requer Claude Code v2.1.229 ou posterior, e o bloqueio `headersHelper` requer v2.1.238 ou posterior.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code nunca executa o comando declarado pelo marketplace, não instala ou atualiza plugins originários de comando, e para de carregar os já instalados
  * `false`: Claude Code permite plugins originários de comando explicitamente
* **Padrão**: não definido, portanto Claude Code segue [`allowManagedHooksOnly`](#allowmanagedhooksonly): uma organização que restringe execução de hook a configurações gerenciadas também tem as fontes de comando desabilitadas. Uma aplicação que passa [`disableAllHooks: true`](#disableallhooks) na opção `managedSettings` do Agent SDK não desabilita, por si só, fontes de comando.

```json managed-settings.json theme={null}
{
  "disableCommandPluginSources": true
}
```

Requer Claude Code v2.1.229 ou posterior.

### `pluginSuggestionMarketplaces`

Nomeie os marketplaces cujos plugins podem aparecer como sugestões de instalação contextual, em dicas de spinner e fixadas no topo da aba **Discover** do `/plugin`. A dica frontend-design integrada de primeira parte não é afetada. Sugestões vêm da declaração `relevance` de cada plugin em sua entrada de marketplace.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: array de nomes de marketplace
* **Padrão**: não definido, portanto nenhuma sugestão declarada pelo marketplace aparece

```json managed-settings.json theme={null}
{
  "pluginSuggestionMarketplaces": ["acme-corp-plugins"]
}
```

Um nome entra em vigor apenas quando o marketplace é registrado na máquina e sua fonte registrada também é declarada nas mesmas configurações gerenciadas, como a entrada [`extraKnownMarketplaces`](#extraknownmarketplaces) para esse nome ou como uma entrada de [`strictKnownMarketplaces`](#strictknownmarketplaces). Claude Code ignora um marketplace registrado de uma fonte diferente sob um nome na lista de permissões. O marketplace oficial é isento do requisito de fonte: permitir apenas seu nome é suficiente, já que esse nome só pode ser registrado da fonte oficial da Anthropic. Consulte [Sugerir plugins por contexto](https://code.claude.com/docs/pt/plugins/relevance.md).

### `pluginTrustMessage`

Adicione o texto próprio de sua organização ao aviso de confiança de plugin no painel de detalhes do `/plugin`, por exemplo para confirmar que plugins do seu marketplace interno são verificados. Na v2.1.339 ou posterior, usuários que [digitam `/plugin install`](https://code.claude.com/docs/pt/plugins/install#install-a-plugin) com `name@marketplace` ou um [endereço git](https://code.claude.com/docs/pt/plugins/install.md#install-from-a-git-address) veem seu texto depois que a instalação é concluída com sucesso.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: string
* **Padrão**: não definido, portanto Claude Code mostra apenas o aviso padrão

```json managed-settings.json theme={null}
{
  "pluginTrustMessage": "All plugins from our marketplace are approved by IT"
}
```

### `strictKnownMarketplaces`

Restrinja quais fontes de marketplace de plugin as pessoas em sua organização podem adicionar e a partir de quais podem instalar plugins. Claude Code aplica a lista de permissões ao adicionar marketplace e na instalação, atualização, refresh e atualização automática de plugins, antes de qualquer operação de rede ou sistema de arquivos, portanto um marketplace que alguém adicionou antes de você definir a política não pode ser usado para buscar plugins quando sua fonte não corresponder mais. Usuários bloqueados veem um erro nomeando a política gerenciada.

Se você definir esta chave no [console de administração claude.ai](https://code.claude.com/docs/pt/server-managed-settings.md), claude.ai também a aplica quando qualquer pessoa em sua organização adiciona um marketplace de um repositório git em claude.ai, como [Como as restrições funcionam](https://code.claude.com/docs/pt/plugins/org.md#restrict-what-users-can-install) descreve.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: array de objetos de fonte de marketplace; consulte [Tipos de fonte permitidos](#allowed-source-types)
* **Padrão**: não definido, portanto usuários podem adicionar qualquer marketplace. Um array vazio é um bloqueio completo que bloqueia cada fonte de marketplace, incluindo o marketplace oficial da Anthropic

Este exemplo permite dois repositórios GitHub, um deles fixado à ref `v2.0`, e uma URL `marketplace.json` hospedada:

```json managed-settings.json theme={null}
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "acme-corp/approved-plugins" },
    { "source": "github", "repo": "acme-corp/security-tools", "ref": "v2.0" },
    { "source": "url", "url": "https://plugins.example.com/marketplace.json" }
  ]
}
```

Você também pode escrever esta chave como `allowedMarketplaces`; [Aliases de chave de marketplace](#marketplace-key-aliases) descreve como Claude Code trata o alias e qual versão o aceita. Esta chave é uma porta de política: controla o que usuários podem adicionar, mas não registra nada. Para restringir e pré-registrar em um arquivo, consulte [Combinar com `extraKnownMarketplaces`](#combine-with-extraknownmarketplaces). Para a visualização voltada para o usuário, consulte [Restrições de marketplace gerenciadas](https://code.claude.com/docs/pt/plugins/org.md#restrict-what-users-can-install).

#### Tipos de fonte permitidos

Cada entrada abaixo mostra uma entrada de lista de permissões por tipo de fonte e os campos que aceita. A maioria dos tipos corresponde exatamente; `hostPattern` e `pathPattern` correspondem por regex, e entradas `github` podem usar um [curinga de proprietário](#owner-wildcards).

| Fonte | Entrada de exemplo | Campos |
| :- | :- | :- |
| `github` | `{ "source": "github", "repo": "acme-corp/plugins", "ref": "main", "path": ".claude-plugin/marketplace.json" }` | `repo` obrigatório; `ref` é um branch, tag ou SHA de commit; `path` é o [caminho do arquivo de marketplace](https://code.claude.com/docs/pt/plugins/marketplace-reference.md#fields-by-type) no repositório |
| `git` | `{ "source": "git", "url": "https://gitlab.example.com/tools/plugins.git", "ref": "production" }` | `url` obrigatório; `ref` e `path` como para `github` |
| `url` | `{ "source": "url", "url": "https://plugins.example.com/marketplace.json" }` | `url` obrigatório. Para acesso autenticado, defina o campo `headers` no objeto `source` do marketplace em [`extraKnownMarketplaces`](#extraknownmarketplaces) |
| `file` | `{ "source": "file", "path": "/opt/acme-corp/plugins/marketplace.json" }` | `path` obrigatório, o caminho absoluto para um arquivo `marketplace.json` |
| `directory` | `{ "source": "directory", "path": "/opt/acme-corp/approved-marketplaces" }` | `path` obrigatório, o caminho absoluto para um diretório contendo `.claude-plugin/marketplace.json` |
| `hostPattern` | `{ "source": "hostPattern", "hostPattern": "^github\\.example\\.com$" }` | `hostPattern` obrigatório, um regex correspondido em qualquer lugar no host do marketplace; âncora com `^` e `$` para corresponder o host inteiro |
| `pathPattern` | `{ "source": "pathPattern", "pathPattern": "^/opt/approved/" }` | `pathPattern` obrigatório, um regex correspondido em qualquer lugar no `path` de fontes `file` e `directory`; comece com `^` para fixar um prefixo |
| `skills-dir` | `{ "source": "skills-dir" }` | Sem campos |

Alguns tipos de fonte carregam regras além da tabela:

* **`url`**: um marketplace de URL baixa apenas o arquivo `marketplace.json`, e Claude Code não busca arquivos de plugin por caminho relativo desse servidor, portanto seus plugins devem usar uma [fonte de plugin](https://code.claude.com/docs/pt/plugins/marketplace-reference.md#plugin-sources) diferente de um caminho relativo, como uma URL de arquivo compactado, que pode estar no mesmo host. Para plugins com caminhos relativos, use um marketplace baseado em Git. Consulte [Plugins com caminhos relativos falham em marketplaces baseados em URL](https://code.claude.com/docs/pt/plugins/troubleshooting.md#plugins-with-relative-paths-fail-in-url-based-marketplaces).
* **`hostPattern`**: use-o para permitir cada marketplace em um GitHub Enterprise interno ou servidor GitLab sem listar cada repositório. Claude Code corresponde fontes `github` contra `github.com`, pega o nome do host de fontes `url`, e o pega de fontes `git` dependendo da forma da [URL git](https://git-scm.com/docs/git-clone#_git_urls):

  * Uma URL com um esquema, como `https://` ou `ssh://`: o nome do host na URL.
  * Um endereço SSH sem esquema, na forma `user@host:path` do git, como `git@git.example.com:tools/plugins.git`: o host entre `@` e `:`, que é o host ao qual git se conecta.
  * Qualquer outra forma sem esquema: sem host, portanto nenhuma entrada `hostPattern` de `strictKnownMarketplaces` corresponde. Para um `hostPattern` de `blockedMarketplaces`, Claude Code pega um host de um conjunto mais amplo de formas, portanto uma entrada de lista de bloqueio ainda pode corresponder a tal forma. Antes de v2.1.234, um `hostPattern` de `strictKnownMarketplaces` também correspondia a algumas formas que git não trata como endereços SSH.

  Fontes `file` e `directory` não têm host e nunca correspondem a uma entrada `hostPattern`.
* **`pathPattern`**: use-o para permitir marketplaces do sistema de arquivos ao lado de entradas `hostPattern` para fontes de rede. Um padrão como `"^/opt/approved/"` corresponde a caminhos que começam com `/opt/approved/`.
* **`skills-dir`**: qualquer allowlist, mesmo uma vazia, impede que Claude Code carregue [plugins `@skills-dir`](https://code.claude.com/docs/pt/plugins/loading#plugins-shared-through-a-repository) tanto de `~/.claude/skills/` quanto do `.claude/skills/` de um projeto. Para continuar carregando-os, adicione a entrada `{ "source": "skills-dir" }` e deixe [`strictPluginOnlyCustomization`](#strictpluginonlycustomization) não definido. A entrada não tem significado fora desta chave e `blockedMarketplaces`.

#### Curingas de proprietário

Uma entrada `github` cujo valor `repo` é `"<owner>/*"` corresponde cada repositório sob esse proprietário GitHub. Owner wildcards requerem Claude Code v2.1.223 ou posterior e funcionam apenas em `strictKnownMarketplaces` e `blockedMarketplaces`. Em qualquer outro lugar onde uma fonte `github` aparece, como `extraKnownMarketplaces` ou `/plugin marketplace add`, o valor `repo` deve nomear um único repositório. Antes de v2.1.223, Claude Code comparava a entrada literalmente, portanto uma entrada de lista de permissões não correspondia a nenhum repositório e uma entrada de lista de bloqueio não bloqueava nada; entradas de repositório único são aplicadas em cada versão.

Esta entrada permite qualquer repositório de marketplace na organização `acme-corp`:

```json managed-settings.json theme={null}
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "acme-corp/*" }
  ]
}
```

Apenas a posição de nome de repositório inteiro pode ser um wildcard. Claude Code ignora entradas como `*`, `*/plugins` ou `acme-corp/tools-*` como inválidas, portanto não correspondem a nenhum repositório.

As regras de correspondência diferem entre as duas configurações:

| Regra | `strictKnownMarketplaces` | `blockedMarketplaces` |
| - | - | - |
| Grafias de fonte que correspondem | Apenas forma `owner/repo`. Uma URL git que clona o mesmo repositório não corresponde | Qualquer grafia, incluindo URLs git que resolvem para o mesmo repositório github.com |
| Maiúsculas e minúsculas no proprietário | Sensível a maiúsculas/minúsculas | Insensível a maiúsculas/minúsculas |
| `ref` | Segue as regras de entrada exata: uma entrada com um `ref` corresponde apenas a fontes com esse ref exato, e uma entrada sem um corresponde apenas a fontes que não especificam um ref | Uma entrada sem um `ref` bloqueia todos os refs dos repositórios que corresponde |
| `path` | Mais flexível que as regras de entrada exata: uma entrada com um `path` requer esse valor exato, enquanto uma entrada sem um corresponde qualquer caminho dentro do repositório | Uma entrada sem um `path` bloqueia todos os caminhos dos repositórios que corresponde |

#### Correspondência exata

Para cada tipo de fonte exceto entradas `github` de owner-wildcard e entradas `hostPattern` e `pathPattern` correspondidas por regex, Claude Code permite uma adição de usuário apenas quando a fonte de marketplace corresponde a uma entrada exatamente. Para as fontes baseadas em git `github` e `git`, correspondência exata inclui os campos opcionais:

* O `repo` ou `url` deve corresponder exatamente
* O campo `ref` deve corresponder exatamente, ou ambos devem ser indefinidos
* O campo `path` deve corresponder exatamente, ou ambos devem ser indefinidos

Por exemplo, Claude Code trata cada par abaixo como duas fontes diferentes:

* `{ "source": "github", "repo": "acme-corp/plugins" }` e `{ "source": "github", "repo": "acme-corp/plugins", "ref": "main" }`
* `{ "source": "github", "repo": "acme-corp/plugins", "path": ".claude-plugin/marketplace.json" }` e `{ "source": "github", "repo": "acme-corp/plugins" }`

#### Permitir apenas o marketplace oficial

Para permitir o marketplace oficial da Anthropic e nada mais, liste seu repositório:

```json managed-settings.json theme={null}
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "anthropics/claude-plugins-official" }
  ]
}
```

Com esta entrada, Claude Code mantém um marketplace oficial já registrado disponível e, em uma máquina nova, registra o marketplace automaticamente na primeira vez que você inicia uma sessão de terminal interativa. O registro automático mais comumente perde:

* Ambientes não interativos que executam antes da primeira sessão de terminal interativa da máquina.
* Máquinas onde Claude Code só executou através da extensão VS Code.
* Máquinas onde Claude Code já executou uma sessão de terminal interativa sob uma política que bloqueou o marketplace, como o bloqueio de array vazio. Claude Code registra a tentativa bloqueada e não tenta novamente após a política mudar.

Nessas máquinas, adicione o marketplace a [`extraKnownMarketplaces`](#extraknownmarketplaces) no mesmo `managed-settings.json` para que Claude Code o registre automaticamente, ou execute `claude plugin marketplace add anthropics/claude-plugins-official`.

#### Combinar com `extraKnownMarketplaces`

As duas chaves fazem trabalhos diferentes. Esta tabela as compara:

| Aspecto | `strictKnownMarketplaces` | `extraKnownMarketplaces` |
| - | - | - |
| Finalidade | Aplicação de política organizacional | Conveniência de equipe |
| Arquivo de configurações | Apenas configurações gerenciadas | Qualquer arquivo de configurações |
| Comportamento | Bloqueia adições não permitidas | Registra marketplaces ausentes |
| Quando é aplicado | Antes de operações de rede e sistema de arquivos | Imediatamente de configurações de usuário ou gerenciadas; após o diálogo de confiança de workspace para arquivos de um repositório |
| Pode ser sobrescrito | Não, precedência mais alta | Sim, por configurações de precedência mais alta |
| Formato da fonte | Objeto de fonte direto | Marketplace nomeado com um objeto `source` aninhado |

Para restringir e pré-registrar um marketplace para todos os usuários, defina ambos em `managed-settings.json`:

```json managed-settings.json theme={null}
{
  "strictKnownMarketplaces": [
    { "source": "github", "repo": "acme-corp/plugins" }
  ],
  "extraKnownMarketplaces": {
    "acme-tools": {
      "source": { "source": "github", "repo": "acme-corp/plugins" }
    }
  }
}
```

Com apenas `strictKnownMarketplaces` definido, usuários ainda podem adicionar um marketplace permitido eles mesmos com `/plugin marketplace add`. O marketplace oficial da Anthropic é o único que Claude Code registra automaticamente, e apenas quando a lista de permissões o permite. [Permitir apenas o marketplace oficial](#allow-only-the-official-marketplace) lista as máquinas que perde.

### `strictPluginOnlyCustomization`

Bloqueie skills, agentes, hooks e servidores MCP de fontes de usuário e projeto. Combine com [`strictKnownMarketplaces`](#strictknownmarketplaces) para escolher de quais marketplaces os usuários podem instalar plugins. Adicione [`disableSideloadFlags`](#disablesideloadflags) para rejeitar as flags da CLI que carregam lateralmente plugins, agentes e servidores MCP para uma única execução.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: `true` para bloquear todos eles, ou um array nomeando os que devem ser bloqueados, dentre `"skills"`, `"agents"`, `"hooks"` e `"mcp"`
* **Padrão**: não definido, portanto nada é bloqueado

Este exemplo bloqueia skills e hooks e deixa agents e servidores MCP desbloqueados:

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["skills", "hooks"]
}
```

Se você bloquear qualquer superfície, Claude Code também para de carregar [plugins de diretório de skills](https://code.claude.com/docs/pt/plugins/loading.md#skills-directory-plugins-blocked-by-managed-settings), as pastas de plugin que os usuários mantêm em `~/.claude/skills/` ou `.claude/skills/`.

As quatro entradas de sub-chave abaixo listam o que mais cada superfície bloqueia e o que ainda carrega. Claude Code ignora nomes de superfície que não reconhece em vez de falhar no arquivo de configurações, portanto você pode adicionar novos nomes de superfície antes de cada cliente ter atualizado.

### `strictPluginOnlyCustomization.skills`

Bloqueie a superfície `skills`. Claude Code para de carregar skills de `~/.claude/skills/` e `.claude/skills/`, comandos personalizados de `~/.claude/commands/` e `.claude/commands/`, e skills e comandos sob diretórios `--add-dir`. Continua carregando skills incluídas, skills no diretório de política gerenciada e skills de plugins que não sejam [plugins de diretório de skills](https://code.claude.com/docs/pt/plugins/loading.md#skills-directory-plugins-blocked-by-managed-settings).

O bloqueio também impede [skills de servidores MCP](https://code.claude.com/docs/pt/mcp.md#use-skills-from-mcp-servers) que usuários, projetos e `--mcp-config` adicionam. Skills de conectores do claude.ai continuam sendo carregadas.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: a string `"skills"` no array [`strictPluginOnlyCustomization`](#strictpluginonlycustomization)
* **Padrão**: não bloqueado

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["skills"]
}
```

### `strictPluginOnlyCustomization.agents`

Bloqueie a superfície `agents`. Claude Code para de carregar agents de `~/.claude/agents/`, `.claude/agents/` e diretórios `--add-dir`. Continua carregando agents integrados, agents no diretório de política gerenciada e agents de plugins que não sejam [plugins de diretório de skills](https://code.claude.com/docs/pt/plugins/loading.md#skills-directory-plugins-blocked-by-managed-settings).

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: a string `"agents"` no array [`strictPluginOnlyCustomization`](#strictpluginonlycustomization)
* **Padrão**: não bloqueado

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["agents"]
}
```

### `strictPluginOnlyCustomization.hooks`

Bloqueie a superfície `hooks`:

* **Deixa de executar**:
  * Hooks de `settings.json` de usuário, projeto e local
  * Hooks de frontmatter em skills pessoais e de projeto, comandos personalizados e agents, e naqueles sob diretórios `--add-dir`
* **Continua executando**: hooks em configurações gerenciadas e hooks de plugins que não sejam [plugins de diretório de skills](https://code.claude.com/docs/pt/plugins/loading.md#skills-directory-plugins-blocked-by-managed-settings)

Skills, comandos personalizados e agents cujos hooks de frontmatter deixam de executar ainda são carregados enquanto sua própria superfície não estiver bloqueada.

Uma [skill](https://code.claude.com/docs/pt/skills.md#where-skills-live) pessoal ou de projeto que declara `hooks` em seu frontmatter também perde sua pré-aprovação de [`allowed-tools`](https://code.claude.com/docs/pt/skills#pre-approve-tools-for-a-skill), portanto seus usuários recebem prompts de permissão para as ferramentas que esse campo lista. Quando tal skill é executada em um subagente através de [`context: fork`](https://code.claude.com/docs/pt/skills#run-skills-in-a-subagent), ela mantém a pré-aprovação. Uma skill que não declara `hooks` também mantém sua pré-aprovação.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: a string `"hooks"` no array [`strictPluginOnlyCustomization`](#strictpluginonlycustomization)
* **Padrão**: não bloqueado

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["hooks"]
}
```

### `strictPluginOnlyCustomization.mcp`

Bloqueie a superfície `mcp`. Claude Code para de carregar servidores MCP de `~/.claude.json` e `.mcp.json`. Continua carregando servidores [`managed-mcp.json`](https://code.claude.com/docs/pt/managed-mcp), servidores de [`managedMcpServers`](#managedmcpservers) e servidores MCP de plugins que não sejam [plugins de diretório de skills](https://code.claude.com/docs/pt/plugins/loading.md#skills-directory-plugins-blocked-by-managed-settings).

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: a string `"mcp"` no array [`strictPluginOnlyCustomization`](#strictpluginonlycustomization)
* **Padrão**: não bloqueado

```json managed-settings.json theme={null}
{
  "strictPluginOnlyCustomization": ["mcp"]
}
```

### `enabledPlugins`

Ative ou desative [plugins](https://code.claude.com/docs/pt/plugins/overview.md) individuais, indexados por `plugin-name@marketplace-name`.

Um plugin de marketplace sem entrada em nenhum escopo permanece desativado e, quando você instala um, Claude Code escreve sua entrada a partir de [`defaultEnabled`](https://code.claude.com/docs/pt/plugins/manifest-reference#defaultenabled). Para um plugin carregado de outra forma, como com `--plugin-dir`, consulte [como cada origem de plugin é ativada ou desativada](https://code.claude.com/docs/pt/plugins/loading.md#find-where-a-plugin-came-from). Quando você ativa ou desativa um plugin com `/plugin` ou `claude plugin enable`, Claude Code escreve esta chave para você.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: objeto mapeando `plugin-name@marketplace-name` para um Boolean
* **Padrão**: não definido

Este exemplo ativa dois plugins do marketplace `team-tools` e desativa um de `personal`:

```json settings.json theme={null}
{
  "enabledPlugins": {
    "code-formatter@team-tools": true,
    "deployment-tools@team-tools": true,
    "experimental-features@personal": false
  }
}
```

Cada escopo serve um propósito diferente:

* **User settings**: suas preferências pessoais de plugin
* **Project settings**: plugins ativados para todos no repositório. Isso não os instala, portanto cada usuário [os instala](https://code.claude.com/docs/pt/plugins/org.md#require-plugins-per-repository).
* **Local settings**: overrides por máquina, gitignored quando Claude Code salva uma configuração lá
* **Managed settings**: política em toda a organização. Um plugin definido como `false` aqui é bloqueado da instalação em cada escopo e ocultado do marketplace

As configurações de projeto têm precedência sobre as configurações de usuário, portanto definir um plugin como `false` em `~/.claude/settings.json` não desativa um plugin que o `.claude/settings.json` do projeto ativa. Para optar por não participar de um plugin habilitado pelo projeto em sua máquina, defina como `false` em `.claude/settings.local.json`. Plugins forçadamente habilitados por configurações gerenciadas não podem ser desativados dessa forma, já que configurações gerenciadas substituem configurações locais.

### `extraKnownMarketplaces`

Registre marketplaces de plugin adicionais por nome, para que as pessoas que abrem o repositório, ou todos que suas configurações gerenciadas alcançam, obtenham o marketplace sem adicioná-lo elas mesmas. Claude Code registra cada marketplace que ainda não conhece. Se um plugin desse marketplace nomeado em [`enabledPlugins`](#enabledplugins) é instalado depende da fonte do plugin e de qual arquivo o ativa; [Habilitado nas configurações de projeto, mas não instalado](https://code.claude.com/docs/pt/plugins/loading.md#enabled-in-project-settings-but-not-installed) traz as regras.

* **Escopo**: [`Any file`](#scopes). Claude Code honra entradas no `.claude/settings.json` ou `.claude/settings.local.json` de um repositório apenas após você aceitar o diálogo de confiança de workspace para essa pasta; em uma pasta em que você não confiou, incluindo uma execução `-p` lá, ele as ignora sem mensagem.
* **Tipo**: objeto mapeando um nome de marketplace para um objeto com um objeto `source` e um Boolean `autoUpdate` opcional
* **Padrão**: não definido

Este exemplo registra um marketplace GitHub e um marketplace de uma URL git auto-hospedada:

```json settings.json theme={null}
{
  "extraKnownMarketplaces": {
    "acme-tools": {
      "source": {
        "source": "github",
        "repo": "acme-corp/claude-plugins"
      }
    },
    "security-plugins": {
      "source": {
        "source": "git",
        "url": "https://git.example.com/security/plugins.git"
      }
    }
  }
}
```

[O que é executado antes de você confiar em uma pasta](https://code.claude.com/docs/pt/permissions.md#what-runs-before-you-trust-a-folder) compara a porta de confiança com o outro conteúdo que um repositório pode fornecer. Você também pode escrever esta chave como `additionalMarketplaces`; consulte [Aliases de chave de marketplace](#marketplace-key-aliases).

Defina `"autoUpdate": true` ao lado de `source` para incluir esse marketplace e seus plugins instalados na [atualização automática em segundo plano](https://code.claude.com/docs/pt/plugins/loading.md#when-auto-update-runs). Quando omitido, `claude-plugins-official` e a maioria dos outros marketplaces oficiais da Anthropic padrão para `true`, e marketplaces de terceiros padrão para `false`. Consulte [Configurar auto-atualizações](https://code.claude.com/docs/pt/plugins/install.md#keep-plugins-updated).

Quando mais de um arquivo de configurações define uma entrada de marketplace sob o mesmo nome, Claude Code usa a entrada do [arquivo de precedência mais alta](https://code.claude.com/docs/pt/settings.md#settings-precedence) por inteiro. Essa entrada substitui a entrada de precedência mais baixa e não herda nenhum de seus campos, portanto uma redefinição não pode combinar a credencial `source.headers` de um arquivo com uma URL que outro arquivo controla. Antes de v2.1.228, Claude Code mesclava entradas de mesmo nome campo por campo, portanto uma entrada em um arquivo de precedência mais alta poderia herdar campos que não definiu, incluindo `headers` de outro arquivo.

#### Tipos de fonte de marketplace

O objeto `source` toma uma destas formas:

* **`github`**: um repositório GitHub, com `repo`
* **`git`**: um repositório git, com `url`
* **`url`**: uma URL direta para um arquivo `marketplace.json`, com `url` e `headers` opcional e `headersHelper` para acesso autenticado. `headersHelper` nomeia um comando que imprime cabeçalhos cujos valores são muito efêmeros para listar em `headers`, e requer Claude Code v2.1.238 ou posterior
* **`file`**: um caminho local para um arquivo `marketplace.json`, com `path`
* **`directory`**: um caminho do sistema de arquivos local, com `path`. Use-o para desenvolvimento, ou para um marketplace que sua organização [implanta em cada máquina](https://code.claude.com/docs/pt/plugins/mods/admin.md#install-your-organizations-mods).
* **`settings`**: um marketplace inline declarado diretamente no arquivo de configurações sem um repositório hospedado, com `name` e `plugins`

O tipo de fonte `git` funciona com qualquer serviço de hospedagem git, incluindo GitLab auto-hospedado e Bitbucket. Claude Code clona o repositório com os prompts do git desativados, usando os helpers de credencial configurados na máquina ou chaves SSH. Um token de provedor como `GITHUB_TOKEN` entra em vigor através de um helper de credencial que o lê. Consulte [Repositórios privados](https://code.claude.com/docs/pt/plugins/host-marketplace.md#grant-access-to-a-private-marketplace) para detalhes de configuração.

Para fontes `github` e `git`, Claude Code pula o conteúdo [Git LFS](https://git-lfs.com) quando clona o repositório de marketplace para adicioná-lo ou atualizá-lo. Arquivos rastreados por LFS ficam em checkout como arquivos de ponteiro.

O campo `skipLfs` dentro do objeto `source` é aceito e não tem efeito. Antes de v2.1.274, Claude Code baixava conteúdo LFS a menos que você definisse `"skipLfs": true`.

Para uma fonte `url`, defina `headersHelper` dentro do objeto `source` quando a credencial em `headers` expira e um comando tem que produzir uma nova. Requer Claude Code v2.1.238 ou posterior. Para o que o comando deve imprimir e onde Claude Code o executa, consulte [Escrever o comando headersHelper](https://code.claude.com/docs/pt/plugins/host-marketplace.md#write-the-headershelper-command), e para os casos onde Claude Code não o executa, consulte [Quando Claude Code pula um comando headersHelper](https://code.claude.com/docs/pt/plugins/host-marketplace.md#when-claude-code-skips-a-headershelper-command-or-drops-its-output). Uma vez que você defina `headersHelper` em uma URL de marketplace `https://`, Claude Code executa o comando em dois pontos, reutilizando a saída de uma execução por até 60 segundos:

* Antes de cada busca do `marketplace.json` desse marketplace, incluindo uma atualização posterior. Claude Code envia os cabeçalhos impressos com essa busca.
* Antes de cada download de arquivo de plugin na origem da URL do marketplace, significando o mesmo esquema, host e porta. Claude Code envia a saída com esse download, e nenhum outro download obtém os cabeçalhos.

Claude Code ignora qualquer `headersHelper` definido no `.claude/settings.json` ou `.claude/settings.local.json` de um diretório que você adiciona com [`--add-dir`](https://code.claude.com/docs/pt/permissions#what-runs-before-you-trust-a-folder), em uma fonte `url` e em uma entrada de plugin inline, e envia apenas os `headers` fixos definidos nesse arquivo. [Como usuários aceitam um comando headersHelper](https://code.claude.com/docs/pt/plugins/host-marketplace.md#how-users-accept-a-headershelper-command) cobre os outros arquivos de configurações.

Plugins listados em uma fonte `settings` devem referenciar fontes externas como GitHub ou npm, e o `name` deve corresponder à chave de marketplace. Você ainda ativa cada plugin separadamente em `enabledPlugins`. Este exemplo declara um plugin inline:

```json settings.json theme={null}
{
  "extraKnownMarketplaces": {
    "team-tools": {
      "source": {
        "source": "settings",
        "name": "team-tools",
        "plugins": [
          {
            "name": "code-formatter",
            "source": {
              "source": "github",
              "repo": "acme-corp/code-formatter"
            }
          }
        ]
      }
    }
  }
}
```

Uma entrada de plugin sob `source: 'settings'` cuja própria `source` é um [`archive`](https://code.claude.com/docs/pt/plugins/marketplace-reference#archive-plugin-source) pode definir `headers` para o download de arquivo. Se o valor que você colocaria em `headers` é efêmero, como um token que seu registro cria sob demanda, defina um comando `headersHelper` em vez disso. Uma entrada pode definir ambos. Ambos os campos requerem Claude Code v2.1.238 ou posterior.

Claude Code envia os `headers` da entrada, e o que o comando imprime, com o download de arquivo desse plugin e com nenhum outro download. Claude Code executa o comando apenas quando um usuário [instala ou atualiza apenas esse plugin](https://code.claude.com/docs/pt/plugins/host-marketplace.md#how-users-accept-a-headershelper-command). Três regras adicionais dependem de qual arquivo contém a entrada:

* **`strict`**: diferentemente de uma entrada no `marketplace.json` de um marketplace, uma entrada em configurações não precisa de `"strict": false`, porque um arquivo de configurações não carrega campos de manifesto inline. Consulte [Modo estrito](https://code.claude.com/docs/pt/plugins/marketplace-reference.md#strict-mode).
* **Folder trust**: para uma entrada no `.claude/settings.json` ou `.claude/settings.local.json` de um projeto, Claude Code executa o comando apenas após o usuário também [confiar nessa pasta](https://code.claude.com/docs/pt/permissions.md#what-runs-before-you-trust-a-folder).
* **Header filter**: Claude Code descarta [nomes de cabeçalho de roteamento de solicitação e identidade de cliente](https://code.claude.com/docs/pt/plugins/host-marketplace.md#when-claude-code-skips-a-headershelper-command-or-drops-its-output) de uma entrada no `.claude/settings.json` ou `.claude/settings.local.json` de um projeto, porque um repositório pode fornecer esses arquivos. Claude Code aplica o mesmo filtro a uma entrada de catálogo e a uma entrada no settings de um diretório `--add-dir`, e nenhum filtro a uma entrada em suas configurações de usuário, um arquivo `--settings` ou configurações gerenciadas.

#### Aliases de chave de marketplace

No Claude Code v2.1.232 ou posterior, você pode escrever `extraKnownMarketplaces` como `additionalMarketplaces` e `strictKnownMarketplaces` como `allowedMarketplaces`. Claude Code trata cada alias como segue:

* Versões anteriores ignoram o alias, portanto mantenha a grafia canônica em um arquivo que versões mais antigas também leem, como um arquivo de configurações gerenciadas para uma frota com versões mistas de Claude Code.
* Em qualquer arquivo de configurações que aceita a chave canônica, Claude Code lê o alias exatamente como lê a chave canônica.
* Claude Code pode reescrever `additionalMarketplaces` para `extraKnownMarketplaces` quando atualiza o arquivo.
* Se você definir ambas as grafias em um arquivo, Claude Code usa o valor canônico e ignora o alias.

### `pluginConfigs`

Armazene as respostas não sensíveis que você dá ao diálogo de configuração [`userConfig`](https://code.claude.com/docs/pt/plugins/manifest-reference#user-configuration) de um plugin, indexadas por ID de plugin. Claude Code escreve esta chave para suas configurações de usuário quando você preenche o diálogo, portanto você não precisa editá-la manualmente. Claude Code armazena opções sensíveis no Keychain do macOS em vez disso, voltando para `~/.claude/.credentials.json` quando o Keychain rejeita a escrita; em plataformas sem um keychain suportado, armazena em `~/.claude/.credentials.json`.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: objeto mapeando um ID de plugin para um objeto com um campo `options`, mapeando cada nome de opção para uma string, número, Boolean ou array de strings, e um campo `mcpServers` opcional mantendo valores de configuração de usuário por servidor na mesma forma
* **Padrão**: não definido

Este exemplo armazena a opção `api_endpoint` para o plugin `deployer` de `acme-tools`:

```json settings.json theme={null}
{
  "pluginConfigs": {
    "deployer@acme-tools": {
      "options": {
        "api_endpoint": "https://api.example.com"
      }
    }
  }
}
```

Plugins integrados armazenam suas opções sob a mesma chave com um sufixo `@builtin`. Por exemplo, a configuração [**Project instructions**](https://code.claude.com/docs/pt/memory.md#choose-which-instruction-files-load) que controla se Claude Code lê arquivos `AGENTS.md` é `pluginConfigs["cc-plugin-agents-md@builtin"].options.instructionFiles`. Antes de v2.1.285, o ID do plugin era `agents-md@builtin`. Versões posteriores leem uma entrada sob qualquer um dos dois IDs.

Claude Code ignora entradas de projeto e local porque substitui esses valores em configurações de hook, MCP e LSP de plugins, e um repositório clonado não deve ser capaz de fornecê-los.

### `prependPlugins`

Liste os plugins gerenciados cujos [mods](https://code.claude.com/docs/pt/plugins/mods/overview.md) são executados antes de cada mod que um usuário instala, na ordem listada. Quando você define esta chave em configurações gerenciadas, nomeie `sec-default@builtin` na lista para manter a guarda integrada. Em configurações gerenciadas, Claude Code pula um id cujo plugin não conta como de sua organização. Consulte [Instale os mods de sua organização e defina a ordem](https://code.claude.com/docs/pt/plugins/mods/admin.md#install-your-organizations-mods) para essas condições e para como as duas chaves de ordenação funcionam juntas.

* **Escopo**: [`User or managed`](#scopes). Claude Code lê a chave de configurações gerenciadas. Lê a chave de configurações de usuário apenas em uma máquina sem configurações gerenciadas nem arquivo `managed-mcp.json`, em uma sessão cuja credencial não é um `/login` Team ou Enterprise. Ignora a chave em configurações de projeto e locais e em um arquivo `--settings`.
* **Tipo**: array de strings `plugin-name@marketplace-name`
* **Padrão**: não definido

```json managed-settings.json theme={null}
{
  "extraKnownMarketplaces": {
    "acme-tools": {
      "source": { "source": "directory", "path": "/opt/acme/claude-plugins" }
    }
  },
  "enabledPlugins": { "acme-guard@acme-tools": true },
  "prependPlugins": ["acme-guard@acme-tools", "sec-default@builtin"]
}
```

### `appendPlugins`

Liste os plugins gerenciados cujos [mods](https://code.claude.com/docs/pt/plugins/mods/overview.md) são executados após cada mod que um usuário instala, na ordem listada. Um id listado em ambos `prependPlugins` e `appendPlugins` é antecedido. Em configurações gerenciadas, Claude Code pula um id cujo plugin não [conta como de sua organização](https://code.claude.com/docs/pt/plugins/mods/admin.md#install-your-organizations-mods).

* **Escopo**: [`User or managed`](#scopes). Claude Code lê a chave de configurações gerenciadas. Lê a chave de configurações de usuário apenas em uma máquina sem configurações gerenciadas nem arquivo `managed-mcp.json`, em uma sessão cuja credencial não é um `/login` Team ou Enterprise. Ignora a chave em configurações de projeto e locais e em um arquivo `--settings`.
* **Tipo**: array de strings `plugin-name@marketplace-name`
* **Padrão**: não definido

```json managed-settings.json theme={null}
{
  "extraKnownMarketplaces": {
    "acme-tools": {
      "source": { "source": "directory", "path": "/opt/acme/claude-plugins" }
    }
  },
  "enabledPlugins": { "acme-audit@acme-tools": true },
  "appendPlugins": ["acme-audit@acme-tools"]
}
```

## MCP

Controle quais servidores MCP o Claude Code se conecta e quais uma organização permite. Veja [Conectar a ferramentas externas com MCP](https://code.claude.com/docs/pt/mcp.md) e [Configuração MCP gerenciada](https://code.claude.com/docs/pt/managed-mcp.md).

### `allowAllClaudeAiMcps`

Carregue os [conectores claude.ai](https://code.claude.com/docs/pt/mcp.md#use-mcp-servers-from-claude-ai) que o Claude Code busca por si mesmo junto com um `managed-mcp.json` implantado. Sem essa chave, `managed-mcp.json` assume controle exclusivo dos servidores MCP e suprime esses conectores.

* **Escopo**: [`Managed`](#scopes). Os usuários não podem reativar conectores que o controle exclusivo suprimiu.
* **Tipo**: Booleano
  * `true`: Claude Code carrega os conectores claude.ai junto com um `managed-mcp.json` implantado
  * `false`: um `managed-mcp.json` implantado assume controle exclusivo dos servidores MCP e suprime os conectores claude.ai [que o Claude Code busca por si mesmo](https://code.claude.com/docs/pt/mcp.md#how-connectors-reach-claude-code)
* **Padrão**: `false`, portanto um `managed-mcp.json` implantado suprime os conectores claude.ai que o Claude Code busca por si mesmo

```json managed-settings.json theme={null}
{
  "allowAllClaudeAiMcps": true
}
```

[`allowedMcpServers`](#allowedmcpservers) e [`deniedMcpServers`](#deniedmcpservers) ainda se aplicam aos conectores que essa chave carrega. Os conectores entregues a uma [sessão na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md) cujo host carrega um `managed-mcp.json`, como um executor auto-hospedado, permanecem suprimidos. Veja [Permitir conectores claude.ai junto com o conjunto gerenciado](https://code.claude.com/docs/pt/managed-mcp.md#allow-claude-ai-connectors-alongside-the-managed-set).

### `allowClaudeInChromeWithManagedMcp`

Permita que o servidor [Claude no Chrome](https://code.claude.com/docs/pt/chrome.md) integrado seja executado junto com um `managed-mcp.json` implantado. Sem essa chave, um `managed-mcp.json` implantado bloqueia Claude no Chrome em sessões de terminal. Requer Claude Code v2.1.282 ou posterior.

* **Escopo**: [`Managed`](#scopes), apenas das configurações gerenciadas do próprio dispositivo: um plist implantado por MDM ou chave de registro HKLM, ou um arquivo `managed-settings.json` do sistema. O Claude Code ignora em configurações gerenciadas pelo servidor, no registro HKCU gravável pelo usuário e em configurações de usuário ou projeto.
* **Tipo**: Booleano
  * `true`: o servidor Claude no Chrome integrado pode ser executado junto com um `managed-mcp.json` implantado
  * `false`: um `managed-mcp.json` implantado bloqueia Claude no Chrome em sessões de terminal
* **Padrão**: `false`, portanto um `managed-mcp.json` implantado bloqueia Claude no Chrome em sessões de terminal

```json managed-settings.json theme={null}
{
  "allowClaudeInChromeWithManagedMcp": true
}
```

Uma entrada [`deniedMcpServers`](#deniedmcpservers) para `claude-in-chrome` ainda bloqueia o servidor com essa chave ativada. Veja [Permitir Claude no Chrome junto com o conjunto gerenciado](https://code.claude.com/docs/pt/managed-mcp.md#allow-claude-in-chrome-alongside-the-managed-set).

### `allowedMcpServers`

Crie uma allowlist dos servidores MCP que as pessoas podem adicionar. O Claude Code bloqueia qualquer servidor que não corresponda a uma entrada onde quer que seja definido, incluindo servidores de plugins, servidores que um usuário passa com `--mcp-config` e servidores do claude.ai. Para os servidores que ele não bloqueia, veja [Servidores que ignoram a verificação da allowlist](https://code.claude.com/docs/pt/managed-mcp.md#servers-that-skip-the-allowlist-check).

[Alguns servidores ignoram a allowlist](https://code.claude.com/docs/pt/managed-mcp.md#servers-that-skip-the-allowlist-check), como as entradas de [`managedMcpServers`](#managedmcpservers). As ferramentas Slack de uma sessão [Claude Tag](https://code.claude.com/docs/pt/claude-tag.md) a ignoram na v2.1.268 ou posterior. Uma entrada correspondente da denylist em configurações gerenciadas ou de usuário ainda bloqueia uma entrada de `managedMcpServers` ou essas ferramentas Slack.

* **Escopo**: [`Any file`](#scopes). Para servidores que os usuários adicionam, as entradas de cada arquivo se mesclam em uma única allowlist, a menos que [`allowManagedMcpServersOnly`](#allowmanagedmcpserversonly) esteja definido. Para impedir que os usuários adicionem entradas, implante ambas as chaves em configurações gerenciadas.
* **Tipo**: matriz de objetos, cada um com exatamente uma chave. Use `serverName`, uma string limitada a letras, números, hífens e sublinhados; `serverCommand`, uma matriz do comando e seus argumentos correspondidos exatamente; ou `serverUrl`, um padrão de URL com curingas `*`
* **Padrão**: não definido, portanto a configuração [`deniedMcpServers`](#deniedmcpservers) e [outras restrições de MCP](https://code.claude.com/docs/pt/managed-mcp.md#choose-a-pattern) decidem quais servidores são bloqueados; uma lista mesclada vazia bloqueia cada servidor que os usuários adicionam

Este exemplo permite apenas o servidor stdio que o comando `npx` listado inicia:

```json settings.json theme={null}
{
  "allowedMcpServers": [
    { "serverCommand": ["npx", "-y", "@modelcontextprotocol/server-filesystem"] }
  ]
}
```

Quando a allowlist contém qualquer entrada `serverCommand`, um servidor stdio deve corresponder a uma entrada `serverCommand`. Quando a allowlist contém qualquer entrada `serverUrl`, um servidor remoto deve corresponder a uma entrada `serverUrl`. Veja [Controle baseado em política com allowlists e denylists](https://code.claude.com/docs/pt/managed-mcp.md#policy-based-control-with-allowlists-and-denylists).

### `allowManagedMcpServersOnly`

Faça da allowlist gerenciada a única que se aplica. Os usuários ainda podem bloquear servidores com entradas [`deniedMcpServers`](#deniedmcpservers) em suas configurações de usuário.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code lê `allowedMcpServers` apenas das configurações gerenciadas e ignora listas de permissões nas configurações de usuário, projeto e local
  * `false`: listas de permissões de cada escopo de configurações se mesclam
* **Padrão**: `false`

Este exemplo restringe a allowlist às configurações gerenciadas e permite apenas o servidor nomeado `github`:

```json managed-settings.json theme={null}
{
  "allowManagedMcpServersOnly": true,
  "allowedMcpServers": [
    { "serverName": "github" }
  ]
}
```

Os usuários ainda podem adicionar servidores MCP por conta própria; apenas servidores que correspondem à lista de permissões gerenciada são carregados. Veja [Restringir a lista de permissões apenas às configurações gerenciadas](https://code.claude.com/docs/pt/managed-mcp.md#restrict-the-allowlist-to-managed-settings-only).

### `deniedMcpServers`

Bloqueie servidores MCP específicos. Uma entrada em configurações gerenciadas ou de usuário bloqueia um servidor correspondente que o Claude Code [carrega por si mesmo](https://code.claude.com/docs/pt/managed-mcp.md#how-a-server-is-evaluated). A entrada pode bloquear servidores do `managed-mcp.json` ou do [`managedMcpServers`](#managedmcpservers), e os conectores claude.ai [que o Claude Code busca por si mesmo](https://code.claude.com/docs/pt/mcp.md#how-connectors-reach-claude-code).

* **Escopo**: [`Any file`](#scopes). Para servidores que os usuários adicionam, as entradas de cada arquivo se mesclam em uma única denylist. Implante entradas em configurações gerenciadas para aplicá-las.
* **Tipo**: matriz de objetos, cada um com exatamente [uma chave](https://code.claude.com/docs/pt/managed-mcp.md#match-servers-by-url-command-or-name): `serverName`, `serverCommand` ou `serverUrl`. Entradas `serverName` da denylist também aceitam o nome de exibição de um conector claude.ai, como `"claude.ai Slack"`
* **Padrão**: não definido, portanto nenhum servidor é bloqueado; uma matriz vazia também não bloqueia nada

```json settings.json theme={null}
{
  "deniedMcpServers": [
    { "serverName": "filesystem" }
  ]
}
```

Um servidor negado permanece bloqueado mesmo que corresponda a uma entrada [`allowedMcpServers`](#allowedmcpservers). Veja [Controle baseado em política com allowlists e denylists](https://code.claude.com/docs/pt/managed-mcp.md#policy-based-control-with-allowlists-and-denylists).

### `desktopMcpServersListScope`

Escolha onde o aplicativo desktop verifica os [servidores MCP que os usuários adicionam a ele](https://code.claude.com/docs/pt/managed-mcp.md#local-servers-in-claude-desktop) em relação às suas listas gerenciadas [`allowedMcpServers`](#allowedmcpservers) e [`deniedMcpServers`](#deniedmcpservers). Requer Claude Desktop v6.28899.2 ou posterior.

* **Escopo**: [`Managed`](#scopes). Defina-a, com o mesmo valor, em cada fonte que contém suas listas, com exceção de uma [política de gateway dos apps do Claude](https://code.claude.com/docs/pt/claude-apps-gateway-config.md#what-goes-in-cli), e em nenhum outro lugar
* **Tipo**: string
  * `"code"`: ambas as listas, em sessões locais da guia Code
  * `"all"`: ambas as listas, em sessões locais da guia Code. Também no Chat e no Cowork, para servidores em `claude_desktop_config.json`, mas não para extensões desktop. No Claude Desktop v7.37095.0 ou posterior, também em sessões SSH
  * `"off"`: apenas a denylist, em sessões locais da guia Code
* **Padrão**: não definido, o que conta como `"code"`

Para usar `"off"`, defina-a em configurações gerenciadas pelo servidor ou em uma política MDM ou de nível do sistema operacional. Use um arquivo de configurações gerenciadas apenas em um dispositivo sem política MDM ou de nível do sistema operacional e sem [valor do Claude Code no registro HKCU](https://code.claude.com/docs/pt/managed-settings.md#where-each-mechanism-stores-the-policy). Se você a definir em outro lugar, ou definir [`managedSourcesBehavior`](#managedsourcesbehavior) como `"merge"` em qualquer fonte gerenciada, o Claude Desktop pode ler `"off"` como `"all"`.

Este exemplo também verifica os servidores de `claude_desktop_config.json` no Chat e no Cowork em relação à sua allowlist:

```json managed-settings.json theme={null}
{
  "allowedMcpServers": [{ "serverName": "tickets" }],
  "desktopMcpServersListScope": "all"
}
```

### `disableDirectMcpSkills`

Ative ou desative [skills de servidores MCP](https://code.claude.com/docs/pt/mcp.md#turn-on-skills-for-an-organization) para sua organização. Esta chave abrange todos os servidores, exceto os conectores claude.ai. Para conectores, um Owner usa, em vez disso, o botão **Skills over MCP** em [**Organization settings > Connectors**](https://claude.ai/admin-settings/connectors). Skills de servidores MCP requerem Claude Code v2.1.331 ou posterior, ou v2.1.347 ou posterior para conectores.

Em 21 de janeiro de 2027, as skills MCP [passam a ficar ativadas por padrão para os planos Team e Enterprise](https://code.claude.com/docs/pt/mcp.md#mcp-skills-default-change). Para manter as skills MCP desativadas para servidores que não sejam conectores, defina esta chave como `true` antes dessa data.

* **Escopo**: [`Managed`](#scopes). Se você usa várias [fontes gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources), defina `false` na de maior prioridade. O Claude Code ignora um `false` no registro HKCU do Windows
* **Tipo**: Booleano
  * `true`: desativa as skills desses servidores. Os servidores mantêm suas ferramentas, e os conectores claude.ai mantêm suas skills
  * `false`: nos planos Team e Enterprise, permite essas skills. Elas permanecem desativadas para servidores que você bloqueia com `strictPluginOnlyCustomization` e se sua organização não for [elegível](https://code.claude.com/docs/pt/mcp.md#requirements-for-skills-from-mcp-servers). Em outros planos, `false` é o mesmo que não definido
  * `false` em um provedor de nuvem: permite essas skills no Claude Code v2.1.347 ou posterior. Leia primeiro as [verificações de endpoint e de conformidade](https://code.claude.com/docs/pt/mcp.md#mcp-skills-on-cloud-providers)
* **Padrão**: não definido. Essas skills ficam desativadas em provedores de nuvem e para membros Team e Enterprise que fazem login no claude.ai com `/login`. Para outros tipos de login, veja [Disponibilidade de skills MCP](https://code.claude.com/docs/pt/mcp.md#requirements-for-skills-from-mcp-servers)

Este exemplo permite essas skills:

```json managed-settings.json theme={null}
{
  "disableDirectMcpSkills": false
}
```

Se qualquer [fonte de administrador](https://code.claude.com/docs/pt/managed-settings.md#keys-read-from-every-admin-source) definir `true`, as skills permanecem desativadas.

A Anthropic não verifica essas skills. Elas podem conter instruções ou código que levam o Claude a realizar ações não intencionais, inclusive por meio de [injeção de prompt](https://code.claude.com/docs/pt/security.md#protect-against-prompt-injection). Defina isso como `false` somente se você confiar nos servidores que seus membros adicionam.

### `disableClaudeAiConnectors`

Desative os [conectores MCP claude.ai](https://code.claude.com/docs/pt/mcp.md#use-mcp-servers-from-claude-ai) [que o Claude Code busca por si mesmo](https://code.claude.com/docs/pt/mcp.md#how-connectors-reach-claude-code). Um `true` em qualquer arquivo de configurações se aplica, portanto um `false` no nível do projeto não pode sobrescrever um `true` no nível do usuário ou gerenciado.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code desativa esses conectores
  * `false`: o mesmo que não definido; Claude Code busca seus conectores a menos que outro arquivo de configurações ou `ENABLE_CLAUDEAI_MCP_SERVERS` os desative
* **Padrão**: `false`, portanto Claude Code busca seus conectores
* **Substituições por sessão**: [`ENABLE_CLAUDEAI_MCP_SERVERS`](https://code.claude.com/docs/pt/env-vars) definido como `false` desativa conectores para uma sessão; qualquer um dos dois que os desativa, o outro não pode ligá-los novamente

```json settings.json theme={null}
{
  "disableClaudeAiConnectors": true
}
```

Os servidores que você passa explicitamente com `--mcp-config` não são afetados. Para bloquear conectores individuais em vez de todos eles, use [`deniedMcpServers`](#deniedmcpservers). Veja [Desativar conectores claude.ai](https://code.claude.com/docs/pt/mcp.md#disable-claude-ai-connectors).

### `disabledMcpjsonServers`

Rejeite servidores específicos definidos no arquivo `.mcp.json` de um projeto para que o Claude Code nunca se conecte a eles ou peça sua aprovação. Uma rejeição em qualquer arquivo de configurações se aplica, incluindo um `.claude/settings.json` de projeto versionado no repositório.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: matriz de strings, os nomes dos servidores conforme aparecem em `.mcp.json`
* **Padrão**: não definido

```json settings.json theme={null}
{
  "disabledMcpjsonServers": ["filesystem"]
}
```

Quando você rejeita um servidor na caixa de diálogo de aprovação, o Claude Code escreve essa chave em `.claude/settings.local.json`, e o [status](https://code.claude.com/docs/pt/mcp.md#server-status) do servidor aparece como rejeitado. A rejeição tem precedência sobre [`enabledMcpjsonServers`](#enabledmcpjsonservers) e [`enableAllProjectMcpServers`](#enableallprojectmcpservers).

### `enableAllProjectMcpServers`

Aprove cada servidor MCP definido em arquivos `.mcp.json` de projeto sem um prompt. O Claude Code escreve essa chave em `.claude/settings.local.json` quando você escolhe aprovar todos os servidores na caixa de diálogo de aprovação.

* **Escopo**: [`Any file`](#scopes). Em uma pasta cuja caixa de diálogo de confiança você não aceitou, o Claude Code a honra das configurações de usuário, configurações gerenciadas e `--settings` e a ignora no arquivo de projeto compartilhado, tanto na sessão quanto para `claude mcp list` e `claude mcp get`; [Aprovações de servidor de projeto e confiança de espaço de trabalho](https://code.claude.com/docs/pt/mcp.md#project-server-approvals-and-workspace-trust) diz quando um `.claude/settings.local.json` não rastreado conta também.
* **Tipo**: Booleano
  * `true`: Claude Code aprova cada servidor MCP definido em arquivos `.mcp.json` de projeto sem um prompt
  * `false`: sessões interativas de terminal pedem que você aprove cada servidor [pendente](https://code.claude.com/docs/pt/mcp.md#server-status). Veja [Escopo de projeto](https://code.claude.com/docs/pt/mcp.md#project-scope) para algumas sessões que o conectam sem perguntar e como mantê-lo de fora. Em uma pasta confiável, um `false` em um arquivo de precedência mais alta sobrescreve um `true` em um de precedência mais baixa; em uma pasta em que você não confiou, um `true` em qualquer arquivo honrado é suficiente
* **Padrão**: não definido, portanto sessões interativas de terminal perguntam da mesma forma

```json settings.json theme={null}
{
  "enableAllProjectMcpServers": true
}
```

Uma entrada [`disabledMcpjsonServers`](#disabledmcpjsonservers) ainda rejeita um servidor.

### `enabledMcpjsonServers`

Aprove servidores específicos definidos em arquivos `.mcp.json` de projeto para que o Claude Code se conecte a eles sem perguntar. O Claude Code escreve essa chave em `.claude/settings.local.json` quando você aprova um servidor na caixa de diálogo de aprovação.

* **Escopo**: [`Any file`](#scopes). Em uma pasta cuja caixa de diálogo de confiança você não aceitou, o Claude Code a honra das configurações de usuário, configurações gerenciadas e `--settings` e a ignora no arquivo de projeto compartilhado, tanto na sessão quanto para `claude mcp list` e `claude mcp get`; [Aprovações de servidor de projeto e confiança de espaço de trabalho](https://code.claude.com/docs/pt/mcp.md#project-server-approvals-and-workspace-trust) diz quando um `.claude/settings.local.json` não rastreado conta também.
* **Tipo**: matriz de strings, os nomes dos servidores conforme aparecem em `.mcp.json`
* **Padrão**: não definido

Este exemplo aprova os servidores `memory` e `github` do `.mcp.json` do projeto:

```json settings.json theme={null}
{
  "enabledMcpjsonServers": ["memory", "github"]
}
```

Uma entrada [`disabledMcpjsonServers`](#disabledmcpjsonservers) ainda rejeita um servidor.

### `managedMcpServers`

Forneça servidores MCP remotos para cada usuário a partir de configurações gerenciadas. Os usuários mantêm os servidores que adicionam por conta própria e não podem editar ou remover os que você fornece. Requer Claude Code v2.1.259 ou posterior.

* **Escopo**: [`Managed`](#scopes). O Claude Code descarta a chave com um aviso nas configurações de usuário, projeto e local, e não a lê na guia Code do aplicativo Claude Desktop em uma implantação de terceiros ou nas sessões Cowork do aplicativo, onde o Claude Desktop fornece e bloqueia os servidores MCP dessas sessões.
* **Tipo**: objeto com chave de nome do servidor. Cada entrada tem a forma `.mcp.json` para um servidor `http` ou `sse`: uma `url` `https://` obrigatória e opcionalmente `headers`, `oauth` e as outras opções HTTP e SSE. O Claude Code descarta entradas que falham na validação, e [O que uma entrada pode conter](https://code.claude.com/docs/pt/managed-mcp.md#what-an-entry-can-contain) lista as condições
* **Padrão**: não definido, portanto as configurações gerenciadas não fornecem servidores

Este exemplo fornece um servidor HTTP nomeado `search`:

```json managed-settings.json theme={null}
{
  "managedMcpServers": {
    "search": {
      "type": "http",
      "url": "https://search.example.com/mcp"
    }
  }
}
```

Para precedência, como servidores fornecidos se combinam com `managed-mcp.json` e as listas de permissões e negação, e o que os usuários veem, veja [Fornecer servidores através de configurações gerenciadas](https://code.claude.com/docs/pt/managed-mcp.md#provide-servers-through-managed-settings).

## Agentes, sessões e worktrees

Defina o agente padrão, controle colegas de equipe e mensagens entre sessões, e configure worktrees. Veja [Subagentes](https://code.claude.com/docs/pt/sub-agents.md) e [Worktrees](https://code.claude.com/docs/pt/worktrees.md).

### `agent`

Execute a thread principal como um [subagente](https://code.claude.com/docs/pt/sub-agents.md#invoke-subagents-explicitly) nomeado, para que Claude Code aplique o system prompt, as restrições de ferramentas e o modelo desse subagente à sua sessão. A mesma chave define o agente padrão para sessões que você despacha de `claude agents`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, o nome de um agente integrado ou personalizado
* **Padrão**: não definido
* **Substituições por sessão**: `--agent` tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "agent": "code-reviewer"
}
```

### `crossSessionInbound`

Escolha o que esta sessão faz com [mensagens chegando de suas outras sessões do Claude Code](https://code.claude.com/docs/pt/cross-session-messaging.md#control-inbound-messages).

* **Escopo**: [`Any file`](#scopes). Um valor de projeto ou local se aplica apenas quando é mais restritivo do que o valor de configurações gerenciadas, a flag `--settings` ou configurações de usuário fornecem.
* **Tipo**: string, um de:
  * `"accept"`: Claude Code entrega a mensagem ao Claude
  * `"hold"`: Claude Code mostra um aviso para a mensagem sem entregá-la
  * `"refuse"`: Claude Code descarta a mensagem
* **Padrão**: não definido, portanto Claude Code [decide por mensagem](https://code.claude.com/docs/pt/cross-session-messaging.md#control-inbound-messages)

```json settings.json theme={null}
{
  "crossSessionInbound": "hold"
}
```

As fontes confiáveis são as configurações gerenciadas, a flag `--settings` e as configurações de usuário. Claude Code as lê nessa ordem e aplica o primeiro valor encontrado. `refuse` é mais restritivo do que `hold`, e `hold` é mais restritivo do que `accept`. Quando nenhuma das fontes confiáveis define um valor, um `hold` ou `refuse` de projeto ou local ainda se aplica, substituindo o padrão por mensagem.

Claude Code [avisa](https://code.claude.com/docs/pt/errors.md#crosssessioninbound-must-be-one-of-accept-hold-refuse) quando você define um valor que não reconhece. Enquanto esse valor estiver presente em um arquivo de usuário, projeto, local ou `--settings`, Claude Code retém mensagens de entrada, mesmo quando uma fonte que tem precedência define `accept`. Um `refuse` que outra fonte define ainda se aplica. Corrija ou remova o valor para limpar a retenção.

Quando o valor não reconhecido está em [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md), Claude Code o trata como `refuse` até que um administrador o corrija. Antes da v2.1.248, Claude Code ignorava um valor não reconhecido sem aviso.

### `disableAgentView`

Desative [agentes de fundo e visualização de agente](https://code.claude.com/docs/pt/agent-view.md): `claude agents`, `--bg`, `/background` e o supervisor sob demanda. Defina-o em [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md) para aplicá-lo a uma organização.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code desativa `claude agents`, `--bg`, `/background` e o supervisor sob demanda
  * `false`: a visualização de agente está disponível
* **Padrão**: não definido, portanto a visualização de agente está disponível
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_AGENT_VIEW`](https://code.claude.com/docs/pt/env-vars) desativa a visualização de agente para uma sessão; qualquer um dos dois que a desativar, o outro não pode reativá-la

```json settings.json theme={null}
{
  "disableAgentView": true
}
```

### `isolatePeerMachines`

Exija sua aprovação explícita antes que `SendMessage` do Claude alcance uma de suas sessões além desta máquina; veja [Exigir aprovação para mensagens entre máquinas](https://code.claude.com/docs/pt/cross-session-messaging.md#require-approval-for-cross-machine-messages). O prompt de aprovação aparece mesmo no [modo `bypassPermissions`](https://code.claude.com/docs/pt/permission-modes#skip-all-checks-with-bypasspermissions-mode).

* **Escopo**: [`Any file`](#scopes). Um `true` de qualquer escopo se aplica, portanto um arquivo de projeto versionado pode ativar o requisito, mas não desativá-lo.
* **Tipo**: Boolean
  * `true`: Claude Code pede sua aprovação antes que `SendMessage` do Claude alcance uma de suas sessões além desta máquina
  * `false`: mensagens entre máquinas não solicitam
* **Padrão**: não definido, portanto mensagens entre máquinas não solicitam

```json settings.json theme={null}
{
  "isolatePeerMachines": true
}
```

A aprovação de `SendMessage` entre máquinas requer Claude Code v2.1.224 ou posterior.

### `processWrapper`

No macOS e Linux, coloque um comando de inicializador corporativo na frente dos [processos de fundo que Claude Code inicia](https://code.claude.com/docs/pt/corporate-launcher.md#what-the-launcher-covers). Claude Code executa o inicializador com sua própria linha de comando anexada, portanto o inicializador deve fazer exec do Claude Code; veja [Execute Claude Code atrás de um inicializador corporativo](https://code.claude.com/docs/pt/corporate-launcher.md) para o contrato do inicializador. Requer Claude Code v2.1.210 ou posterior.

* **Escopo**: [`User or managed`](#scopes)
* **Tipo**: string, o comando do inicializador como um prefixo argv, como um caminho absoluto com argumentos opcionais
* **Padrão**: não definido, portanto os processos de fundo iniciam sem encapsulamento
* **Substituições por sessão**: [`CLAUDE_CODE_PROCESS_WRAPPER`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "processWrapper": "/opt/corp/launcher --profile claude"
}
```

Claude Code ignora o inicializador no Windows e inicia cada processo sem encapsulamento. Requer Claude Code v2.1.210 ou posterior.

### `teammateMode`

Escolha onde Claude Code mostra colegas de equipe da [equipe de agentes](https://code.claude.com/docs/pt/agent-teams.md): dentro do seu painel de terminal principal, ou em painéis divididos quando seu terminal os suporta. Veja [Escolha um modo de exibição](https://code.claude.com/docs/pt/agent-teams.md#choose-a-display-mode).

* **Escopo**: [`Any file`](#scopes). Claude Code também lê um valor deixado em `~/.claude.json` por versões antigas.
* **Tipo**: string, um de:
  * `"in-process"`: colegas de equipe são executados dentro do seu painel de terminal principal
  * `"auto"`: painéis divididos quando você está executando dentro do tmux, ou dentro do iTerm2 com `it2` no seu `PATH` ou tmux instalado; em processo caso contrário
  * `"tmux"`: no macOS, Linux ou WSL, painéis divididos usando tmux ou iTerm2, detectados do seu terminal
  * `"iterm2"`: painéis divididos nativos do iTerm2 através do CLI `it2`
* **Padrão**: `"in-process"`
* **Substituições por sessão**: `--teammate-mode` tem precedência sobre esta chave para uma sessão

```json settings.json theme={null}
{
  "teammateMode": "auto"
}
```

### `worktree`

Configure como Claude Code cria e gerencia [git worktrees](https://code.claude.com/docs/pt/worktrees.md) para `--worktree`, a ferramenta `EnterWorktree` e subagentes isolados e sessões de fundo.

* **Escopo**: [`Any file`](#scopes), exceto [`location`](#worktree-location)
* **Tipo**: objeto com `baseRef`, `symlinkDirectories`, `sparsePaths`, `bgIsolation` e `location`
* **Padrão**: não definido

Este exemplo cria novos worktrees a partir do seu `HEAD` atual e cria links simbólicos de `node_modules` em cada um:

```json settings.json theme={null}
{
  "worktree": {
    "baseRef": "head",
    "symlinkDirectories": ["node_modules"]
  }
}
```

Para copiar arquivos ignorados pelo git como `.env` em novos worktrees, adicione um [arquivo `.worktreeinclude`](https://code.claude.com/docs/pt/worktrees#copy-gitignored-files-into-worktrees) à raiz do seu projeto em vez de uma configuração.

### `worktree.baseRef`

Escolha a partir de qual ref os novos worktrees são criados. `"fresh"` cria o branch a partir de `origin/<default-branch>` para uma árvore limpa correspondente ao remoto; `"head"` cria o branch a partir do seu `HEAD` local atual, portanto commits não enviados e o estado do branch de recurso estão presentes no worktree.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"fresh"`: novos worktrees são criados a partir de `origin/<default-branch>`
  * `"head"`: novos worktrees são criados a partir do seu `HEAD` local atual, incluindo commits não enviados
* **Padrão**: `"fresh"`

```json settings.json theme={null}
{
  "worktree": {
    "baseRef": "head"
  }
}
```

Dentro de um worktree vinculado, `"head"` resolve para o `HEAD` desse worktree, não para o do checkout principal.

### `worktree.symlinkDirectories`

Crie links simbólicos de diretórios do repositório principal nos git worktrees que a flag `--worktree`, a ferramenta `EnterWorktree`, [subagentes isolados](https://code.claude.com/docs/pt/worktrees.md#isolate-subagents-with-worktrees) e sessões de fundo criam, para que você não duplique diretórios grandes no disco.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings, caminhos de diretório relativos à raiz do repositório
* **Padrão**: não definido, portanto Claude Code não cria links simbólicos de nenhum diretório

Este exemplo cria links simbólicos de `node_modules` e `.cache` do repositório principal:

```json settings.json theme={null}
{
  "worktree": {
    "symlinkDirectories": ["node_modules", ".cache"]
  }
}
```

### `worktree.sparsePaths`

Faça checkout dos diretórios listados através do git sparse-checkout, nos git worktrees que a flag `--worktree`, a ferramenta `EnterWorktree`, [subagentes isolados](https://code.claude.com/docs/pt/worktrees.md#isolate-subagents-with-worktrees) e sessões de fundo criam. Claude Code escreve esses diretórios mais arquivos no nível raiz no disco, o que é mais rápido em monorepos grandes; veja [Faça checkout apenas dos diretórios que você precisa](https://code.claude.com/docs/pt/large-codebases.md#check-out-only-the-directories-you-need).

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: array de strings, caminhos de diretório relativos à raiz do repositório
* **Padrão**: não definido, portanto cada worktree faz checkout de toda a árvore

Inclua `.claude` na lista para que cada worktree também tenha o `.claude/settings.json` e o `.claude/rules/` do repositório.

Este exemplo faz checkout de `.claude`, `packages/my-app` e `shared/utils`, mais arquivos no nível raiz:

```json settings.json theme={null}
{
  "worktree": {
    "sparsePaths": [".claude", "packages/my-app", "shared/utils"]
  }
}
```

Enquanto um worktree esparso existe, git ativa `extensions.worktreeConfig` no `.git/config` compartilhado do repositório.

### `worktree.bgIsolation`

Escolha como [sessões de fundo](https://code.claude.com/docs/pt/agent-view.md#how-file-edits-are-isolated) isolam suas edições de arquivo. Se você moveu uma sessão para o fundo com `←` ou `/background`, essa sessão edita arquivos no local, independentemente do que esta chave diga. Defina `"none"` para um repositório onde git worktrees são impraticáveis.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um de:
  * `"worktree"`: Claude Code bloqueia `Edit` e `Write` sob o diretório atual da sessão no checkout principal até que a sessão chame a ferramenta `EnterWorktree`
  * `"none"`: trabalhos de fundo editam a cópia de trabalho diretamente
* **Padrão**: `"worktree"`

```json settings.json theme={null}
{
  "worktree": {
    "bgIsolation": "none"
  }
}
```

Fora de um repositório git, um [hook `WorktreeCreate`](https://code.claude.com/docs/pt/worktrees#non-git-version-control) que falha libera o bloqueio para que a sessão possa editar o diretório de trabalho no local.

### `worktree.location`

Escolha a pasta em uma máquina remota onde as [sessões SSH do Desktop](https://code.claude.com/docs/pt/desktop-ssh.md) criam seus worktrees, em vez de `<project-root>/.claude/worktrees/`. Apenas o aplicativo desktop lê esta chave: `--worktree`, a ferramenta `EnterWorktree`, subagentes isolados e sessões de fundo a ignoram. Requer Claude Desktop v1.44121.0 ou posterior.

* **Escopo**: [`User`](#scopes), em `~/.claude/settings.json` na máquina remota
* **Tipo**: string, um caminho absoluto ou um que começa com `~/`
* **Padrão**: não definido, portanto os worktrees ficam dentro do projeto

Este exemplo define a pasta como `~/worktrees`:

```json settings.json theme={null}
{
  "worktree": {
    "location": "~/worktrees"
  }
}
```

Uma **Worktree folder** definida na conexão SSH no Desktop tem precedência. Se sua organização restringe quais pastas as sessões podem usar, o Desktop mantém os worktrees dentro do projeto.

## Remoto, desktop e notificações

Configure o Remote Control, ambientes em nuvem, o aplicativo desktop e as notificações que o Claude Code envia quando precisa de você. Veja [Remote Control](https://code.claude.com/docs/pt/remote-control.md).

### `agentPushNotifEnabled`

Permita que o Claude envie uma notificação por push para seu telefone quando decidir que vale a pena enviar uma, por exemplo, quando uma tarefa longa termina. Em uma sessão local, o Claude pode enviar uma enquanto o [Remote Control](https://code.claude.com/docs/pt/remote-control.md) está conectado. Aparece em `/config` como **Push when Claude decides**.

* **Escopo**: [`Any file`](#scopes). O Claude Code também lê um valor deixado em `~/.claude.json` por versões antigas.
* **Tipo**: Boolean
* **Padrão**: não definido, então o Claude Code usa o valor salvo em sua conta, ou `false` se nenhum estiver salvo

```json settings.json theme={null}
{
  "agentPushNotifEnabled": true
}
```

Você não recebe notificações apenas com essa chave. Para configurá-las, siga as etapas em [Notificações por push móvel](https://code.claude.com/docs/pt/remote-control.md#mobile-push-notifications).

Se você executa sessões em um servidor [`claude remote-control`](https://code.claude.com/docs/pt/remote-control#start-a-remote-control-session), elas seguem o valor salvo em sua conta em vez dessa chave. Para alterar esse valor, execute `/config` em uma sessão do Claude Code em seu terminal e ative ou desative **Push when Claude decides**. Se o alternador já mostrar o valor que você deseja, altere-o e volte-o ao valor anterior para que o Claude Code salve esse valor em sua conta.

### `awaySummaryEnabled`

Mostre um resumo de sessão de uma linha quando você retorna ao terminal após alguns minutos ausente. Defina como `false`, ou desative **Session recap** em `/config`, para parar o resumo.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: você vê um resumo de sessão de uma linha quando retorna após alguns minutos ausente
  * `false`: Claude Code não mostra nenhum resumo
* **Padrão**: não definido, então o resumo está ativado
* **Substituições por sessão**: [`CLAUDE_CODE_ENABLE_AWAY_SUMMARY`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre essa chave para uma sessão, em qualquer direção

```json settings.json theme={null}
{
  "awaySummaryEnabled": false
}
```

O Claude Code nunca mostra o resumo em modo não interativo.

### `disableArtifact`

> [!WARNING]
>
> Descontinuado e substituído por [`enableArtifact`](#enableartifact). O Claude Code ainda honra `disableArtifact: true` como equivalente a `enableArtifact: false`, e ignora `disableArtifact: false`.

Use [`enableArtifact`](#enableartifact) em vez disso para desativar a ferramenta [Artifact](https://code.claude.com/docs/pt/artifacts.md), que publica a saída da sessão como uma página da web privada em claude.ai. Quando você desativa a linha **Artifacts** em `/config`, o Claude Code escreve `enableArtifact` em suas configurações de usuário e limpa essa chave.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: Claude Code desativa a ferramenta Artifact para cada sessão à qual o arquivo se aplica, e nenhum outro arquivo a ativa novamente
  * `false`: ignorado; para deixar a ferramenta ativada, remova a chave
* **Padrão**: não definido, então a ferramenta segue a [disponibilidade](https://code.claude.com/docs/pt/artifacts.md#availability) de sua conta
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_ARTIFACT`](https://code.claude.com/docs/pt/env-vars) definido como `1` desativa a ferramenta para uma sessão

```json settings.json theme={null}
{
  "disableArtifact": true
}
```

[Desabilitar artefatos](https://code.claude.com/docs/pt/artifacts.md#disable-artifacts) lista todas as maneiras de desativar a ferramenta.

### `disableDeepLinkRegistration`

Impeça que o Claude Code registre o manipulador de protocolo `claude-cli://` com o sistema operacional. [Deep links](https://code.claude.com/docs/pt/deep-links.md) permitem que ferramentas externas abram uma sessão do Claude Code com um prompt pré-preenchido. Defina isso em ambientes onde o registro do manipulador de protocolo é restrito ou gerenciado separadamente.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: a string `"disable"`
* **Padrão**: não definido, então Claude Code registra o manipulador

```json settings.json theme={null}
{
  "disableDeepLinkRegistration": "disable"
}
```

### `disableDesktopLocalSessions`

Desative sessões de Code que executam no dispositivo no [aplicativo desktop](https://code.claude.com/docs/pt/desktop.md#local-sessions-on-managed-devices), para implantações onde os desenvolvedores devem trabalhar em máquinas remotas via SSH. Com a chave definida como `true`, os usuários veem isto na aba Code:

* **Seletor de ambiente**: a entrada para o computador do usuário fica acinzentada e não pode ser selecionada, com a dica de ferramenta **Disabled by your organization**. No Windows, a entrada WSL fica acinzentada da mesma forma, embora se as sessões WSL executam em um dispositivo gerenciado seja [governado separadamente](https://code.claude.com/docs/pt/admin-setup.md#wsl-sessions-in-claude-code-desktop).
* **Novas sessões**: usam como padrão a primeira [conexão SSH](https://code.claude.com/docs/pt/desktop-ssh.md) se uma estiver configurada
* **Sessões no dispositivo**: o aplicativo se recusa a iniciar ou retomar uma sessão no dispositivo, incluindo uma conexão SSH de volta para a mesma máquina
* **Sessões SSH para outros hosts e sessões na nuvem**: não são afetadas

O aplicativo desktop lê essa chave; o CLI do terminal a ignora. Requer Claude Desktop v1.37937.0 ou posterior.

* **Escopo**: [`Managed`](#scopes). Se você fornece configurações gerenciadas pelo servidor, [defina-a lá e em cada computador](https://code.claude.com/docs/pt/desktop.md#keys-that-apply-from-server-managed-settings-and-managed-settings-on-a-computer). Caso contrário, por padrão, o aplicativo desktop lê a chave de [uma fonte gerenciada](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources).
* **Tipo**: Boolean. Use o Boolean JSON `true`.
  * `true`: o aplicativo desktop não oferece sessões de Code no dispositivo; sessões locais existentes permanecem listadas, mas não podem continuar
  * `false`: sessões locais permanecem disponíveis, embora `true` no outro local possa desativá-las
* **Padrão**: não definido, então sessões locais estão disponíveis

```json managed-settings.json theme={null}
{
  "disableDesktopLocalSessions": true
}
```

Combine com [`sshConfigs`](#sshconfigs) para que os usuários tenham uma conexão funcionando, e com [`sshHostAllowlist`](#sshhostallowlist) para limitar quais hosts eles podem alcançar.

O Claude Desktop fornece às sessões de Code uma política derivada de sua configuração de desktop, por exemplo, a lista de permissões de saída, sandbox do sistema de arquivos e restrições de MCP em implantações de terceiros. O Claude Code ignora essas configurações pai sempre que uma [fonte de administrador](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) está presente: configurações gerenciadas pelo servidor, uma política de MDM ou nível do SO, ou um arquivo de configurações gerenciadas. Implantar essa chave através de uma delas em um dispositivo que não tinha nenhuma antes, como em implantações de terceiros, portanto, impede que as políticas derivadas do desktop se apliquem. [Deixe um host de incorporação adicionar política](https://code.claude.com/docs/pt/managed-settings.md#let-an-embedding-host-add-policy) cobre quando as configurações pai ainda podem se mesclar; isso vale para qualquer chave que você implante dessa forma, não apenas essa.

### `disableRemoteControl`

Desative o [Remote Control](https://code.claude.com/docs/pt/remote-control.md): Claude Code então recusa `claude remote-control`, a flag `--remote-control`, auto-inicialização e o alternador em sessão. Coloque em [configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md) para aplicação de MDM por dispositivo.

* **Escopo**: [`Any file`](#scopes). Um `true` de qualquer escopo se aplica mesmo quando um escopo superior define `false`, no Claude Code v2.1.339 ou posterior.
* **Tipo**: Boolean
  * `true`: Claude Code recusa `claude remote-control`, a flag `--remote-control`, auto-inicialização e o alternador em sessão
  * `false`: o Remote Control permanece disponível, a menos que outra fonte de configurações o desative
* **Padrão**: `false`

```json settings.json theme={null}
{
  "disableRemoteControl": true
}
```

Se você implantar `disableRemoteControl` apenas nos computadores dos funcionários, as [sessões SSH do Desktop](https://code.claude.com/docs/pt/desktop.md#ssh-sessions) ainda podem se conectar ao Remote Control, porque o Claude Code é executado na máquina remota e lê as configurações dessa máquina.

### `disableRemotePreviewScripts`

Impeça que scripts sejam executados quando as pessoas [abrem um arquivo HTML](https://code.claude.com/docs/pt/desktop.md#preview-html-files-in-ssh-and-wsl-sessions) em uma sessão SSH ou WSL, no painel Browser do aplicativo desktop ou no [painel **Files**](https://code.claude.com/docs/pt/desktop.md#open-and-edit-files). Com a chave definida como `true`, o painel de arquivos mostra o arquivo como código. A navegação externa no painel Browser não é afetada.

O aplicativo desktop lê essa chave; o CLI do terminal a ignora. Requer Claude Desktop v5.1231.0 ou posterior para o painel Browser, e v7.37095.0 ou posterior para o painel de arquivos. Para impedir scripts nas visualizações de HTML do painel Browser em versões anteriores à v5.1231.0, defina também [`disableBrowserExternalNavigation`](#disablebrowserexternalnavigation), que desativa também a navegação externa. Antes de definir `disableBrowserExternalNavigation`, verifique [como isso afeta o Cowork e o chat](https://code.claude.com/docs/pt/desktop.md#external-browsing-settings-also-apply-to-cowork-and-chat).

* **Escopo**: [`Managed`](#scopes). O aplicativo desktop não lê a chave da máquina remota nem da distribuição WSL.
* **Tipo**: Boolean; apenas o Boolean JSON `true` tem efeito
  * `true`: em sessões SSH e WSL, visualizações de HTML no painel Browser não executam scripts. O painel de arquivos abre os arquivos HTML dessas sessões como código.
  * `false`: a chave não desativa scripts
* **Padrão**: não definido, então a chave não tem efeito

Se o computador que executa o aplicativo desktop não recebe nenhuma outra configuração gerenciada do Claude Code, defina também [`parentSettingsBehavior`](#parentsettingsbehavior) como `"merge"` nas configurações gerenciadas que você criar. No Windows, se você criar um arquivo de configurações gerenciadas, os usuários também perdem as sessões WSL até que você [as permita](https://code.claude.com/docs/pt/admin-setup.md#wsl-sessions-in-claude-code-desktop). [Desativar scripts em visualizações SSH e WSL para sua organização](https://code.claude.com/docs/pt/desktop.md#turn-off-scripts-in-ssh-and-wsl-previews-for-your-organization) explica ambos e diz onde definir a chave.

Este exemplo mostra a chave sozinha, como você a adicionaria a configurações gerenciadas que um computador já recebe:

```json managed-settings.json theme={null}
{
  "disableRemotePreviewScripts": true
}
```

O aplicativo desktop ignora qualquer outro valor, e um valor que não seja um Boolean, como a string `"true"` ou `1`, também registra um aviso.

### `enableArtifact`

Desative a ferramenta [Artifact](https://code.claude.com/docs/pt/artifacts.md), que publica a saída da sessão como uma página da web privada em claude.ai. Quando você desativa a linha **Artifacts** em `/config`, o Claude Code escreve essa chave em suas configurações de usuário, então você geralmente não a edita manualmente.

* **Escopo**: [`Any file`](#scopes). Cada arquivo pode desativar a ferramenta, e nenhum pode ativá-la novamente.
* **Tipo**: Boolean
  * `false`: Claude Code desativa a ferramenta Artifact para cada sessão à qual o arquivo se aplica
  * `true`: o mesmo que deixar a chave não definida, porque nunca substitui um `false` de outro arquivo, de [`CLAUDE_CODE_DISABLE_ARTIFACT`](https://code.claude.com/docs/pt/env-vars), ou da [configuração de administrador](https://code.claude.com/docs/pt/artifacts.md#manage-artifacts-for-your-organization) de sua organização
* **Padrão**: não definido, então a ferramenta segue a [disponibilidade](https://code.claude.com/docs/pt/artifacts.md#availability) de sua conta

```json settings.json theme={null}
{
  "enableArtifact": false
}
```

Enquanto uma fonte diferente de suas próprias configurações de usuário mantém a ferramenta desativada, o Claude Code oculta a linha **Artifacts** em `/config`, porque ativá-la lá não mudaria nada. [Desabilitar artefatos](https://code.claude.com/docs/pt/artifacts.md#disable-artifacts) lista todas as maneiras de desativar a ferramenta.

### `inputNeededNotifEnabled`

Receba uma notificação por push em seu telefone quando um prompt de permissão ou pergunta estiver aguardando sua entrada. Em uma sessão local, o Claude Code envia essas apenas enquanto o [Remote Control](https://code.claude.com/docs/pt/remote-control.md) está conectado. Aparece em `/config` como **Push when actions required**.

* **Escopo**: [`Any file`](#scopes). O Claude Code também lê um valor deixado em `~/.claude.json` por versões antigas.
* **Tipo**: Boolean
* **Padrão**: não definido

```json settings.json theme={null}
{
  "inputNeededNotifEnabled": true
}
```

Se você definir essa chave em `~/.claude/settings.json`, a linha **Push when actions required** em `/config` mostra esse valor. Para salvar um valor em sua conta, que é o que as notificações seguem, altere a linha. Se ela já mostrar o valor que você deseja, altere-a e volte-a ao valor anterior. Para configurar as notificações, siga as etapas em [Notificações por push móvel](https://code.claude.com/docs/pt/remote-control.md#mobile-push-notifications).

### `preferredNotifChannel`

Escolha como o Claude Code notifica você quando uma tarefa é concluída ou um prompt de permissão está aguardando. As [notificações de um mod](https://code.claude.com/docs/pt/plugins/mods/api.md#show-something-without-starting-a-turn) usam a mesma configuração. Aparece em `/config` como **Local notifications**.

* **Escopo**: [`Any file`](#scopes). O Claude Code também lê um valor deixado em `~/.claude.json` por versões antigas.
* **Tipo**: string, uma de:
  * `"auto"`: Claude Code envia uma notificação de desktop quando detecta o iTerm2, o Ghostty ou o Kitty, toca a campainha no Terminal.app apenas quando sua campainha audível está desativada, e não faz nada em outro lugar
  * `"terminal_bell"`: Claude Code toca o caractere de campainha em qualquer terminal
  * `"iterm2"`: Claude Code envia uma notificação de desktop do iTerm2
  * `"iterm2_with_bell"`: Claude Code envia uma notificação de desktop do iTerm2 e toca a campainha
  * `"kitty"`: Claude Code envia uma notificação de desktop do Kitty
  * `"ghostty"`: Claude Code envia uma notificação de desktop do Ghostty
  * `"notifications_disabled"`: Claude Code não envia notificação
* **Padrão**: `"auto"`

```json settings.json theme={null}
{
  "preferredNotifChannel": "terminal_bell"
}
```

Com `"auto"`, o Claude Code envia uma notificação de desktop quando detecta o iTerm2, o Ghostty ou o Kitty. No Terminal.app, ele toca o caractere de campainha apenas quando você desativou a campainha audível do Terminal, e em outros terminais não faz nada. Defina `"terminal_bell"` para tocar o caractere de campainha em qualquer terminal. Veja [Obter uma campainha de terminal ou notificação](https://code.claude.com/docs/pt/terminal-config.md#get-a-terminal-bell-or-notification).

### `remote.defaultEnvironmentId`

Escolha o [ambiente em nuvem](https://code.claude.com/docs/pt/cloud-environments.md) padrão para sessões em nuvem que você cria a partir da CLI, como com `claude --cloud`. O Claude Code escreve essa chave em suas configurações de usuário quando você escolhe um ambiente com [`/remote-env`](https://code.claude.com/docs/pt/cloud-environments#select-an-environment-from-the-cli).

* **Escopo**: [`Any file`](#scopes). Para um ID de ambiente auto-hospedado, configurações de usuário ou gerenciadas, ou a flag `--settings` apenas.
* **Tipo**: string, um ID de ambiente como `env_...` ou `ccpool_...`
* **Padrão**: não definido, então Claude Code usa o ambiente hospedado pela Anthropic quando sua lista tem um, e caso contrário, o primeiro ambiente em sua lista que não é um [ambiente de ponte de Remote Control](https://code.claude.com/docs/pt/cloud-environments.md#the-default-environment), ou o primeiro ambiente quando todos são ambientes de ponte
* **Substituições por sessão**: `--environment` com um ID `ccpool_` tem precedência sobre essa chave para a única sessão na nuvem que cria

```json settings.json theme={null}
{
  "remote": {
    "defaultEnvironmentId": "env_0123abcd"
  }
}
```

Um ID de ambiente hospedado pela Anthropic, que começa com `env_`, segue a precedência de configurações padrão, então um valor nas configurações de projeto de um repositório substitui sua escolha no nível de usuário. Um ID de [ambiente auto-hospedado](https://code.claude.com/docs/pt/self-hosted-environments), que começa com `ccpool_`, é honrado apenas de configurações de usuário, configurações gerenciadas e a flag `--settings`; Claude Code ignora um nas configurações de projeto ou locais de um repositório, e `/remote-env` mostra qual valor foi ignorado, então um arquivo versionado não pode direcionar sessões para um ambiente auto-hospedado que você não escolheu.

### `remoteControlAtStartup`

Conecte o [Remote Control](https://code.claude.com/docs/pt/remote-control.md) automaticamente quando cada sessão interativa inicia, em vez de esperar por `/remote-control`. Defina como `true` para ativar a conexão automática, `false` para desativá-la. Aparece em `/config` como **Enable Remote Control for all sessions**.

* **Escopo**: [`Any file`](#scopes). O Claude Code também lê um valor deixado em `~/.claude.json` por versões antigas.
* **Tipo**: Boolean
  * `true`: Claude Code conecta o Remote Control automaticamente quando cada sessão interativa inicia, dependendo de [onde você define a chave](https://code.claude.com/docs/pt/remote-control.md#enable-remote-control-for-all-sessions)
  * `false`: Claude Code espera por `/remote-control`
* **Padrão**: não definido, então o [padrão de auto-conexão](https://code.claude.com/docs/pt/remote-control.md#enable-remote-control-for-all-sessions) se aplica
* **Substituições por sessão**: a flag `--remote-control` ativa o Remote Control para uma sessão mesmo quando essa chave é `false`

```json settings.json theme={null}
{
  "remoteControlAtStartup": true
}
```

Claude Code ignora um `true` de configurações de projeto ou locais, então um repositório pode desativar a conexão automática para seu checkout, mas não pode ativá-la. Para o comportamento completo por escopo, veja [Ativar Remote Control para todas as sessões](https://code.claude.com/docs/pt/remote-control.md#enable-remote-control-for-all-sessions) e as [chaves de segurança onde o valor mais restritivo se aplica](https://code.claude.com/docs/pt/settings.md#security-keys-where-the-stricter-value-applies).

### `sshConfigs`

Adicione conexões SSH ao seletor de ambiente do [Desktop](https://code.claude.com/docs/pt/desktop-ssh-admin.md#pre-configure-ssh-connections-for-your-team). Administradores usam `sshConfigs` para distribuir conexões compartilhadas para uma equipe. Os usuários podem selecionar uma conexão gerenciada e [definir sua própria **Worktree folder**](https://code.claude.com/docs/pt/desktop-ssh.md#set-the-worktree-folder-on-an-existing-connection) para ela. Eles não podem editar seus outros campos nem excluí-la no aplicativo.

* **Escopo**: [`User or managed`](#scopes). O aplicativo desktop lê essa chave. Por padrão, ele lê as conexões gerenciadas de [uma fonte gerenciada](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources).
* **Tipo**: array de objetos, cada um com `id`, `name` e `sshHost` obrigatórios e `sshPort` e `sshIdentityFile` opcionais
* **Padrão**: não definido

Este exemplo adiciona uma conexão chamada `Dev VM` que se conecta a `dev.example.com`:

```json settings.json theme={null}
{
  "sshConfigs": [
    {
      "id": "dev-vm",
      "name": "Dev VM",
      "sshHost": "dev.example.com"
    }
  ]
}
```

### `sshHostAllowlist`

Limite os hosts aos quais uma [sessão SSH do Desktop](https://code.claude.com/docs/pt/desktop-ssh-admin.md#restrict-which-ssh-hosts-users-can-connect-to) pode se conectar. Apenas o aplicativo Desktop lê essa chave; a CLI não. Padrões são insensíveis a maiúsculas: `*` corresponde a qualquer host, `*.example.com` corresponde a `example.com` e cada subdomínio, e qualquer outra coisa é uma correspondência exata contra o nome do host após a resolução de `~/.ssh/config`. Um array vazio desativa sessões SSH.

Com o Claude Desktop v3.1623.0 ou posterior, os [jump hosts](https://code.claude.com/docs/pt/desktop-ssh-admin.md#allow-jump-hosts) de uma sessão também precisam corresponder a um padrão.

* **Escopo**: [`Managed`](#scopes). Se você fornece configurações gerenciadas pelo servidor, defina a mesma lista lá e em cada computador: veja [Quais allowlists de hosts SSH se aplicam](https://code.claude.com/docs/pt/desktop.md#which-ssh-host-allowlists-apply). Sem configurações gerenciadas pelo servidor, por padrão, o Desktop lê a chave de [uma fonte gerenciada](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources). O Desktop não lê essa chave de um policy helper, então [defina-a na fonte em que o helper é especificado, seja ela a política ou o arquivo](#keys-that-only-claude-desktop-uses).
* **Tipo**: array de padrões de nome de host
* **Padrão**: não definido, então qualquer host é permitido. Com um [provedor terceirizado](https://code.claude.com/docs/pt/third-party-integrations.md), as sessões SSH ficam desativadas por padrão. Para ativá-las, veja [Enable SSH remote sessions](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions#enable-ssh-remote-sessions).

Este exemplo permite `devboxes.example.com` e seus subdomínios, mais o host exato `bastion.example.com`:

```json managed-settings.json theme={null}
{
  "sshHostAllowlist": ["*.devboxes.example.com", "bastion.example.com"]
}
```

Um valor que o Desktop não consegue ler como uma lista de hosts, como `true` ou um objeto, conta como um array vazio até que você o corrija, exceto `null`, que conta como não definido. Requer Claude Desktop v2.26454.0 ou posterior.

Se você definir [`managedSourcesBehavior`](#managedsourcesbehavior) como `"merge"` em sua fonte de maior prioridade, o Desktop combina as listas de cada [fonte de administrador](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) e pode permitir um host que corresponda a apenas uma delas. Se você definir um array vazio em uma fonte, as sessões SSH podem permanecer ativadas para os hosts que outra fonte lista.

### `sshHostCommands`

Adicione ao seletor de ambiente do [Desktop](https://code.claude.com/docs/pt/desktop-ssh-admin.md#create-an-ssh-connection-from-a-command) conexões SSH cujo host vem de um comando. Quando você cria uma conexão ou cria outra máquina para ela, o Desktop executa o comando da entrada em seu computador e se conecta ao host que o comando imprime.

Requer Claude Desktop v3.6556.0 ou posterior no macOS ou Linux, ou v4.16336.0 ou posterior no Windows, com login feito com uma conta Claude. No Windows, o Desktop também precisa [se conectar pelo cliente OpenSSH](https://code.claude.com/docs/pt/desktop-ssh.md#use-your-ssh-configuration).

* **Escopo**: [`User or managed`](#scopes). Apenas o aplicativo desktop lê essa chave. Ele lê entradas gerenciadas de [um arquivo de configurações gerenciadas ou política de MDM](https://code.claude.com/docs/pt/desktop-ssh-admin.md#distribute-commands-to-your-team) no computador, e ignora a chave nas [configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md).
* **Tipo**: array de objetos, cada um com `id`, `name` e `command` obrigatórios e `sshIdentityFile` e `startDirectory` opcionais. O Desktop não lê `command` como sintaxe de shell, então pipes e variáveis não funcionam: [escreva-o como um programa e seus argumentos](https://code.claude.com/docs/pt/desktop-ssh-admin.md#write-the-command).
  * `id`: até 64 letras ASCII, dígitos, `.`, `_` e `-`, começando com uma letra ou dígito. Use um `id` que nenhuma outra entrada em `sshHostCommands` ou [`sshConfigs`](#sshconfigs) tenha. O Desktop guarda o host da conexão sob ele, então, se você alterá-lo, a conexão recomeça sem host, suas máquinas continuam em execução e o Desktop ainda [pode se conectar a elas](https://code.claude.com/docs/pt/desktop-ssh-admin.md#remove-an-entry).
  * `name`: o nome da conexão no seletor de ambiente, com até 200 caracteres em uma linha
  * `sshIdentityFile`: caminho para sua chave privada, como `~/.ssh/id_ed25519`. Omita-o para usar sua configuração SSH ou seu agente SSH.
  * `startDirectory`: a pasta padrão na máquina remota. Comece-a com `/` ou `~/`, ou use `~`.
* **Padrão**: não definido

Este exemplo adiciona uma conexão chamada `Dev box`, onde `acme-dev create` representa sua própria ferramenta:

```json settings.json theme={null}
{
  "sshHostCommands": [
    {
      "id": "devbox",
      "name": "Dev box",
      "command": "acme-dev create"
    }
  ]
}
```

No Windows, [inicie o comando com o caminho completo do programa](https://code.claude.com/docs/pt/desktop-ssh-admin.md#write-the-command-on-windows).

Antes do Claude Code v2.1.307, a ferramenta Edit recusava uma alteração que adicionava essa chave a um arquivo de configurações válido, com o erro `Unrecognized field: sshHostCommands`. Nessas versões, adicione a chave em um editor de texto; o Claude Code carrega um arquivo que contém a chave. No Desktop, a versão que conta é a [versão do Claude Code da aba Code](https://code.claude.com/docs/pt/desktop.md#claude-code-version-in-the-code-tab), não a do seu terminal.

## Autenticação e provedores

Forneça credenciais através de scripts auxiliares e, para organizações, force um método de login ou organização. Veja [Autenticação](https://code.claude.com/docs/pt/authentication.md).

### `allowedAdminConsoleOrgUUIDs`

Liste as organizações do [Enterprise Admin Console](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code) cujas configurações uma máquina gerenciada aceita quando um desenvolvedor faz login. Claude Code recusa um login em qualquer outra organização do Enterprise Admin Console. Requer Claude Code v2.1.336 ou posterior.

Se os desenvolvedores nas organizações listadas usam `ANTHROPIC_API_KEY`, `ANTHROPIC_AUTH_TOKEN` ou `apiKeyHelper`, defina esta chave e remova [`forceLoginOrgUUID`](#forceloginorguuid) e [`forceLoginMethod`](#forceloginmethod), que [bloqueiam essas credenciais](https://code.claude.com/docs/pt/authentication.md#restrict-login-to-your-organization). A chave `allowedAdminConsoleOrgUUIDs` não limita logins do claude.ai ou do Claude Console. Na v2.1.337 ou posterior, liste também cada organização do claude.ai ou do Claude Console cujas [configurações gerenciadas por servidor](https://code.claude.com/docs/pt/server-managed-settings.md) devem se aplicar integralmente na máquina.

* **Escopo**: [`Managed`](#scopes). Defina-a na política MDM se a máquina tiver uma; caso contrário, em um arquivo de configurações gerenciadas. Claude Code ignora a chave em HKCU, em configurações gerenciadas por servidor, na saída do `policyHelper` e em uma fonte que também define `forceLoginOrgUUID`.
* **Tipo**: string, um UUID, ou array de strings, vários UUIDs
* **Padrão**: não definido

Este exemplo aceita configurações de uma organização:

```json managed-settings.json theme={null}
{
  "allowedAdminConsoleOrgUUIDs": ["xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"]
}
```

### `allowedProviders`

Liste os serviços através dos quais uma máquina pode acessar Claude, como a API Anthropic, Amazon Bedrock ou um gateway de LLM. Uma sessão em um provedor que não está listado é recusada na inicialização, no login e quando ele próximo contata a API, portanto mudar para um provedor não listado no meio da sessão também é recusado. A [mensagem de recusa](https://code.claude.com/docs/pt/errors.md#managed-settings-dont-allow-this-api-provider) nomeia o que selecionou o provedor e os passos para continuar. Requer Claude Code v2.1.285 ou posterior.

* **Escopo**: [`Managed`](#scopes). Uma lista que as fontes de admin próprias da máquina definem, políticas MDM e arquivos de configurações gerenciadas, continua se aplicando quando configurações gerenciadas por servidor também entregam uma: uma sessão pode então usar apenas os provedores em ambas as listas, portanto uma lista gerenciada por servidor pode estreitar o que a máquina permite mas nunca ampliá-lo. Qual `allowedProviders` da fonte da máquina conta segue [como Claude Code combina fontes gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources). Uma lista entregue apenas através de configurações gerenciadas por servidor alcança apenas as sessões que [buscam configurações gerenciadas por servidor](https://code.claude.com/docs/pt/server-managed-settings.md#platform-availability).
* **Tipo**: array de strings, cada uma de:
  * `"anthropic"`: a API Anthropic no host próprio da Anthropic, através de um login claude.ai ou Console ou uma chave de API. Emparelhe-a com [`forceLoginMethod`](#forceloginmethod) ou [`forceLoginOrgUUID`](#forceloginorguuid) para também restringir o login. O Cowork do Desktop [na máquina do usuário](https://code.claude.com/docs/pt/managed-settings.md#where-and-when-a-policy-applies) conta como `"anthropic"` quando conectado ao claude.ai, portanto, sem ele na lista da máquina, o Cowork [é recusado na inicialização](https://code.claude.com/docs/pt/errors.md#managed-settings-dont-allow-this-api-provider). Para permitir que o Cowork inicie, adicione-o, o que também abre esta lista para sessões diretas da Anthropic.
  * `"bedrock"`: [Amazon Bedrock](https://code.claude.com/docs/pt/amazon-bedrock.md)
  * `"vertex"`: [Plataforma de Agente do Google Cloud](https://code.claude.com/docs/pt/google-vertex-ai.md), anteriormente Vertex AI
  * `"foundry"`: [Microsoft Foundry](https://code.claude.com/docs/pt/microsoft-foundry.md)
  * `"anthropicAws"`: [Claude Platform on AWS](https://code.claude.com/docs/pt/claude-platform-on-aws.md)
  * `"anthropicGoogleCloud"`: [Claude Models on Google Cloud (Anthropic managed)](https://code.claude.com/docs/pt/claude-models-on-google-cloud-anthropic-managed.md)
  * `"mantle"`: o [endpoint Mantle](https://code.claude.com/docs/pt/amazon-bedrock.md#use-the-mantle-endpoint) do Amazon Bedrock. Uma sessão que [executa Mantle junto com a API Invoke](https://code.claude.com/docs/pt/amazon-bedrock.md#run-mantle-alongside-the-invoke-api) usa ambos os provedores, portanto liste `"bedrock"` e `"mantle"` juntos para ela
  * `"customEndpoint"`: a API Anthropic ou a API de um provedor de nuvem enviada para outro host, como um [gateway de LLM](https://code.claude.com/docs/pt/llm-gateway) nomeado por `ANTHROPIC_BASE_URL` ou por uma variável de endpoint do provedor, como `ANTHROPIC_BEDROCK_BASE_URL`. Claude Code o admite apenas para o valor exato que um bloco [`env`](#env) gerenciado fixa
  * `"gateway"`: um login de [Cloud gateway](https://code.claude.com/docs/pt/claude-apps-gateway)
* **Padrão**: não definido, portanto qualquer provedor pode ser usado

```json managed-settings.json theme={null}
{
  "allowedProviders": ["anthropic", "bedrock"]
}
```

A entrada de cada provedor de nuvem significa o próprio serviço desse provedor, incluindo seus endpoints regionais, FIPS e privados.

Uma entrada que Claude Code não reconhece como um nome de provedor é descartada e relatada, e o resto da lista permanece aplicado. Com uma lista vazia, ou uma cujas entradas são todas não reconhecidas, Claude Code recusa cada provedor e não inicia na máquina.

#### Endpoints que precisam de um pin no `env` gerenciado

Um pin é um valor de variável de endpoint definido em um bloco [`env`](#env) gerenciado. Quando uma sessão envia o tráfego de um provedor para algum lugar diferente do serviço próprio desse provedor, Claude Code o admite apenas se o valor da sessão for o mesmo que o pin. Estes endpoints precisam de um:

* **Sessões `"customEndpoint"`**: a variável que nomeia o host, como `ANTHROPIC_BASE_URL`
* **Amazon Bedrock**: as variáveis `AWS_ENDPOINT_URL`, `AWS_ENDPOINT_URL_BEDROCK` e `AWS_ENDPOINT_URL_BEDROCK_RUNTIME` do SDK AWS quando apontam para fora do próprio serviço Bedrock. A sessão permanece sob `"bedrock"` em vez de `"customEndpoint"`
* **URL de login de um gateway**: o valor de [`forceLoginGatewayUrl`](#forcelogingatewayurl) nas configurações gerenciadas próprias da máquina também conta como o pin

Quais blocos `env` contam como pins depende de onde a lista é definida:

* **Uma fonte de administrador na máquina define uma lista**: apenas os blocos `env` das fontes de administrador próprias da máquina contam
* **Apenas configurações gerenciadas por servidor definem uma lista**: um valor `env` nessas configurações gerenciadas por servidor também conta

A lista não julga as variáveis de credencial e tenancy de um provedor de nuvem ou o caminho de rede, como `HTTPS_PROXY` e configurações de certificado. Defina-as para a frota no bloco `env` gerenciado.

### `allowNestedModelAccessUnderForceLogin`

Permita que comandos `claude -p` nas sessões de um runner auto-hospedado usem [`--nested-model-access`](https://code.claude.com/docs/pt/self-hosted-environments-reference#runner-cli-flags) em um host cujas configurações gerenciadas definem [`forceLoginOrgUUID`](#forceloginorguuid), ou definem [`forceLoginMethod`](#forceloginmethod) como `"claudeai"`. Requer Claude Code v2.1.327 ou posterior.

Defina esta chave apenas em hosts de runner. Qualquer programa na máquina pode se passar pelo runner, portanto, com esta chave definida como `true`, `forceLoginOrgUUID` e `forceLoginMethod` não são uma fronteira de segurança.

* **Escopo**: [`Managed`](#scopes). Defina-a na política MDM se a máquina tiver uma; caso contrário, em um arquivo de configurações gerenciadas. Se um [`policyHelper`](#policyhelper) fornecer as configurações da máquina, defina-a na saída do auxiliar. Claude Code ignora a chave em configurações gerenciadas por servidor e no [registro HKCU](https://code.claude.com/docs/pt/managed-settings.md#where-each-mechanism-stores-the-policy).
* **Tipo**: Booleano
* **Padrão**: não definido

Este exemplo permite o acesso aninhado ao modelo em um host que restringe o login a uma organização:

```json managed-settings.json theme={null}
{
  "forceLoginOrgUUID": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
  "allowNestedModelAccessUnderForceLogin": true
}
```

### `apiKeyHelper`

Execute seu próprio comando para produzir a credencial que Claude Code envia com requisições de modelo. Claude Code executa o comando através do shell do sistema, `/bin/sh` no macOS e Linux e `cmd` no Windows, e envia sua saída como ambos os cabeçalhos `X-Api-Key` e `Authorization: Bearer`. Use-o para credenciais dinâmicas ou rotativas, como tokens de curta duração obtidos de um cofre.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, uma linha de comando do shell
* **Padrão**: não definido, portanto Claude Code não executa um auxiliar

```json settings.json theme={null}
{
  "apiKeyHelper": "/bin/generate_temp_api_key.sh"
}
```

Claude Code armazena em cache o valor e executa novamente o comando nestes casos:

* Após o tempo de vida do cache, cinco minutos por padrão ou o intervalo que você define com [`CLAUDE_CODE_API_KEY_HELPER_TTL_MS`](https://code.claude.com/docs/pt/env-vars).
* Quando uma requisição para a API Anthropic, diretamente ou através de um [gateway de LLM](https://code.claude.com/docs/pt/llm-gateway), falha com `401` ou `403`.
* Quando uma requisição através de um gateway de LLM falha com `401`, mas não com `403`, e você define [`CLAUDE_CODE_SKIP_VERTEX_AUTH`](https://code.claude.com/docs/pt/env-vars) para a Plataforma de Agente do Google Cloud, `CLAUDE_CODE_SKIP_ANTHROPIC_AWS_AUTH` para Claude Platform on AWS, ou `CLAUDE_CODE_SKIP_MANTLE_AUTH` para Amazon Bedrock Mantle. Requer Claude Code v2.1.318 ou posterior.
* Antes de enviar uma requisição para a API Anthropic, diretamente ou através de um gateway de LLM, quando a saída em cache é um JWT que expirou após o auxiliar produzi-lo. Requer Claude Code v2.1.246 ou posterior.

Os três últimos casos se aplicam apenas quando a saída do auxiliar é a credencial que Claude Code envia e `ANTHROPIC_AUTH_TOKEN` não está definido.

Em sessões interativas, quando o comando vem das configurações do projeto ou local, Claude Code não o executa até que você aceite o prompt de confiança do workspace. Veja [Gerenciamento de credenciais](https://code.claude.com/docs/pt/authentication.md#credential-management).

### `awsAuthRefresh`

Execute seu próprio comando, como `aws sso login`, para atualizar as credenciais em seu diretório `.aws` quando as que Claude Code tem para [Amazon Bedrock](https://code.claude.com/docs/pt/amazon-bedrock.md) deixarem de funcionar. Claude Code verifica as credenciais atuais em relação ao STS primeiro e executa o comando apenas quando essa verificação falha, depois lê o diretório `.aws` atualizado.

Quando a verificação falha ao mesmo tempo em vários processos do Claude Code que usam o mesmo comando e as mesmas credenciais, como terminais ou janelas de IDE separados, um processo executa o comando e os demais aguardam essa execução em vez de iniciar a sua própria. Um processo que aguardou 60 segundos com uma requisição pendente executa o comando ele mesmo. Para desativar isso, defina [`CLAUDE_CODE_DISABLE_AUTH_REFRESH_LOCK`](https://code.claude.com/docs/pt/env-vars) como `1`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, uma linha de comando do shell
* **Padrão**: não definido, portanto Claude Code não atualiza credenciais AWS para você

```json settings.json theme={null}
{
  "awsAuthRefresh": "aws sso login --profile myprofile"
}
```

Use esta chave quando seu fluxo de atualização escreve em `.aws`; use [`awsCredentialExport`](#awscredentialexport) quando ele imprime credenciais. Veja [configuração avançada de credenciais](https://code.claude.com/docs/pt/amazon-bedrock.md#advanced-credential-configuration).

### `awsCredentialExport`

Execute seu próprio comando que imprime credenciais AWS como JSON, para que Claude Code possa chamar [Amazon Bedrock](https://code.claude.com/docs/pt/amazon-bedrock.md) com credenciais que não residem em seu diretório `.aws`. Claude Code aceita a forma de saída `aws sts` e a forma plana `aws configure export-credentials`, e limita as credenciais ao seu próprio cliente Bedrock. Os comandos do shell que Claude executa ainda podem ver suas credenciais ambientes.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, uma linha de comando do shell
* **Padrão**: não definido, portanto Claude Code usa a cadeia de credenciais AWS ambiente

```json settings.json theme={null}
{
  "awsCredentialExport": "/bin/generate_aws_grant.sh"
}
```

Diferentemente de [`awsAuthRefresh`](#awsauthrefresh), Claude Code sempre executa este comando quando está definido, sem verificar as credenciais ambiente primeiro. Veja [configuração avançada de credenciais](https://code.claude.com/docs/pt/amazon-bedrock.md#advanced-credential-configuration).

### `customHeadersHelper`

Execute seu próprio comando para gerar cabeçalhos HTTP, para um gateway que exige um token de curta duração em um cabeçalho extra. O comando deve imprimir um objeto JSON de valores de string, como `{"X-Workspace-Token": "abc123"}`. As sessões que obtêm seu provedor da [configuração do Claude Desktop](https://claude.com/docs/third-party/claude-desktop/configuration) ou do [Enterprise Admin Console](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code) ignoram esta chave. Requer Claude Code v2.1.341 ou posterior.

Claude Code adiciona os cabeçalhos às requisições de modelo, incluindo as que não vão para o seu gateway. Se você definir a chave em um [arquivo de configurações gerenciadas ou política MDM](https://code.claude.com/docs/pt/managed-settings.md#delivery-mechanisms), eles também vão nas requisições do [Claude apps gateway](https://code.claude.com/docs/pt/claude-apps-gateway#send-a-short-lived-token-in-an-extra-header), como o login. Outro tráfego, como requisições de MCP, WebFetch, marketplace de plugins e telemetria, não carrega os cabeçalhos. As requisições que os carregam não seguem redirecionamentos.

* **Escopo**: [`User or managed`](#scopes). Se as configurações gerenciadas definirem [`ANTHROPIC_CUSTOM_HEADERS`](https://code.claude.com/docs/pt/env-vars), Claude Code ignora esta chave fora das configurações gerenciadas. Um comando que você define no mesmo arquivo de configurações gerenciadas ou política MDM que [`forceLoginGatewayUrl`](#forcelogingatewayurl) tem precedência sobre as [configurações gerenciadas por servidor](https://code.claude.com/docs/pt/server-managed-settings.md#settings-precedence).
* **Tipo**: string, um caminho executável absoluto ou uma linha de comando do shell
* **Padrão**: não definido

```json settings.json theme={null}
{
  "customHeadersHelper": "/usr/local/bin/gateway-headers.sh"
}
```

#### Quando o comando `customHeadersHelper` é executado novamente

Claude Code armazena os cabeçalhos em cache e executa novamente o comando para uma requisição nestes casos:

* Os cabeçalhos têm mais de cinco minutos, ou mais que o intervalo que você define com a variável de ambiente [`CLAUDE_CODE_CUSTOM_HEADERS_HELPER_TTL_MS`](https://code.claude.com/docs/pt/env-vars)
* Um JSON Web Token (JWT) nos cabeçalhos expira em até 30 segundos, e tinha mais de 30 segundos restantes quando o comando o imprimiu
* A requisição falha com `401` ou `403`. Se os novos cabeçalhos forem diferentes, Claude Code reenvia a requisição uma vez.

#### Quando o comando `customHeadersHelper` falha

Seu comando falha se, por exemplo, ele sair com um código diferente de zero, levar mais de 30 segundos ou definir um cabeçalho `Authorization`, `Host`, `x-api-key`, `If-*` ou `anthropic-*`.

O que acontece com as requisições depende do motivo pelo qual o comando foi executado:

* **Uma nova execução após cinco minutos ou [o intervalo que você define](#when-the-customheadershelper-command-reruns)**: as requisições mantêm os cabeçalhos anteriores
* **A primeira execução, ou uma nova execução por um JWT prestes a expirar, `401` ou `403`**: as requisições saem sem os cabeçalhos do comando, e `/status` mostra o erro

### `enforceAnthropicSignIn`

Exija um login claude.ai na API da Anthropic, ou um login do [Enterprise Admin Console](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code). Um login do Enterprise Admin Console atende ao requisito apenas quando você lista sua organização em [`forceLoginOrgUUID`](#forceloginorguuid) ou [`allowedAdminConsoleOrgUUIDs`](#allowedadminconsoleorguuids) e deixa [`policyHelper`](#policyhelper) não definido. Requer Claude Code v2.1.329 ou posterior.

A chave também interrompe as sessões do Claude Desktop que são executadas em um provedor de nuvem ou gateway, portanto leia primeiro [Exigir o login com configurações gerenciadas](https://claude.com/docs/third-party/claude-desktop/admin-console-claude-code#require-the-sign-in-with-managed-settings).

* **Escopo**: [`Managed`](#scopes). Defina-a em um arquivo de configurações gerenciadas, onde ela se aplica mesmo abaixo das configurações gerenciadas por servidor. Se a máquina também tiver uma política MDM, defina-a lá. Claude Code ignora a chave em configurações gerenciadas por servidor, HKCU e na saída do auxiliar de política.
* **Tipo**: Booleano
* **Padrão**: não definido

```json managed-settings.json theme={null}
{
  "forceLoginOrgUUID": "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx",
  "enforceAnthropicSignIn": true
}
```

### `forceLoginMethod`

Restrinja qual tipo de conta as pessoas podem usar para fazer login: `"claudeai"` para login claude.ai ou `"console"` para login Claude Console. Defina `"gateway"` para enviar as pessoas para um [gateway na nuvem](https://code.claude.com/docs/pt/claude-apps-gateway) em vez de um login de primeira parte. Os administradores o definem em configurações gerenciadas e o emparelham com [`forceLoginOrgUUID`](#forceloginorguuid) para manter os logins claude.ai dos desenvolvedores dentro de uma organização.

Se você o definir como `"claudeai"` em qualquer arquivo de configurações, Claude Code também para de oferecer o [login Console sem chave](https://code.claude.com/docs/pt/authentication.md#sign-in-without-an-api-key) nas sessões às quais esse arquivo se aplica. Apenas com `"console"`, as pessoas ainda podem chegar ao login sem chave após uma falha de login. Para que Claude Code pare de oferecê-lo, veja [Parar de oferecer o login sem chave em máquinas gerenciadas](https://code.claude.com/docs/pt/authentication.md#stop-offering-the-keyless-sign-in-on-managed-machines), que também lista o que mais `forceLoginOrgUUID` altera.

* **Escopo**: [`Any file`](#scopes). Claude Code honra `"gateway"` das mesmas fontes que [`forceLoginGatewayUrl`](#forcelogingatewayurl) e o trata como não definido em todos os outros lugares.
* **Tipo**: string, um de:
  * `"claudeai"`: login claude.ai
  * `"console"`: login Claude Console. Para o login do próprio Claude Desktop, veja [Restringir o login ao Claude Console](https://code.claude.com/docs/pt/desktop.md#restrict-sign-in-to-claude-console).
  * `"gateway"`: Claude Code envia as pessoas para um gateway na nuvem em vez de um login de primeira parte
* **Padrão**: não definido, portanto os desenvolvedores escolhem um método de login

```json settings.json theme={null}
{
  "forceLoginMethod": "claudeai"
}
```

Cada caminho de login de primeira parte aplica a restrição, incluindo a [extensão VS Code](https://code.claude.com/docs/pt/vs-code.md), o Agent SDK, `claude setup-token` e `/install-github-app`, exceto a tela de login interativa do terminal, acessada por `/login` ou onboarding de primeira execução, que pode pré-selecionar o método sem aplicá-lo. Antes da v2.1.212, apenas logins de terminal aplicavam a restrição. Veja [Restringir login à sua organização](https://code.claude.com/docs/pt/authentication.md#restrict-login-to-your-organization) para como cada caminho de login, credenciais de ambiente e provedores de terceiros são tratados.

Quando uma fonte gerenciada na máquina define `"gateway"`, Claude Code não aceita um login restante, uma chave de API ou uma credencial `apiKeyHelper` como login. Veja [Administrator policy requires a Cloud gateway sign-in](https://code.claude.com/docs/pt/errors.md#administrator-policy-requires-a-cloud-gateway-sign-in) para a mensagem que cada um produz. Se você selecionar um provedor de nuvem através de `CLAUDE_CODE_USE_BEDROCK` ou uma variável de ambiente similar, a sessão não precisa do login do gateway. Antes da v2.1.261, Claude Code usava um login restante nessas máquinas.

### `forceLoginGatewayUrl`

Defina a URL do gateway à qual a tela `/login` Cloud gateway se conecta, para que as pessoas alcancem seu [gateway na nuvem](https://code.claude.com/docs/pt/claude-apps-gateway) sem digitar seu endereço. A tela não tem campo de URL: com esta chave definida, ela mostra a URL do seu gateway e se conecta quando a pessoa pressiona Enter; sem ela, diz a elas para entrar em contato com seu administrador de TI.

Em configurações gerenciadas, ou esta chave ou `forceLoginMethod: "gateway"` torna a máquina apenas gateway, exceto para sessões que selecionam um provedor de nuvem com `CLAUDE_CODE_USE_*`. `/login` então abre na tela Cloud gateway sem seletor de método de login. Veja [Administrator policy requires a Cloud gateway sign-in](https://code.claude.com/docs/pt/errors.md#administrator-policy-requires-a-cloud-gateway-sign-in) para o que acontece com um login de primeira parte restante ou chave de API. Defina ambas as chaves para que a tela se conecte em vez de mostrar um erro.

* **Escopo**: [`User or managed`](#scopes). Lida de uma fonte gerenciada na máquina: `managed-settings.json`, a plist do macOS ou registro HKLM do Windows, ou um auxiliar de política. Em uma máquina sem nenhuma dessas, Claude Code v2.1.295 ou posterior também a lê das [configurações de usuário](https://code.claude.com/docs/pt/claude-apps-gateway#set-the-gateway-url-in-user-settings). Claude Code a ignora em configurações HKCU e gerenciadas por servidor.
* **Tipo**: string, uma URL completa incluindo o esquema
* **Padrão**: não definido, portanto a tela Cloud gateway mostra um erro dizendo aos desenvolvedores para entrar em contato com seu administrador de TI

```json managed-settings.json theme={null}
{
  "forceLoginGatewayUrl": "https://claude-gateway.example.com"
}
```

Se o valor não for uma URL válida, a tela de login a relata, e o resto do arquivo de configurações gerenciadas ainda se aplica. Veja [Defina a URL do gateway](https://code.claude.com/docs/pt/claude-apps-gateway#set-the-gateway-url).

### `forceLoginOrgUUID`

De uma fonte gerenciada, exija que logins de contas claude.ai pertençam a uma organização Anthropic, fornecida como um único UUID, ou a qualquer uma de várias organizações, fornecidas como um array. De qualquer arquivo de configurações, Claude Code também usa um único UUID para pré-selecionar essa organização durante um login claude.ai ou Claude Console, e não pré-seleciona nada para um array.

Se você definir a chave em qualquer arquivo de configurações, Claude Code para de oferecer o [login Console sem chave](https://code.claude.com/docs/pt/authentication.md#sign-in-without-an-api-key) nas sessões às quais esse arquivo se aplica.

* **Escopo**: [`Any file`](#scopes). Em um arquivo de configurações que não é uma fonte gerenciada, Claude Code não verifica a qual organização um login pertence, e um único UUID pré-seleciona a organização durante o login.
* **Tipo**: string, um UUID, ou array de strings, vários UUIDs
* **Padrão**: não definido, portanto qualquer organização pode fazer login

Este exemplo aceita logins de qualquer uma de duas organizações sem pré-selecionar uma:

```json managed-settings.json theme={null}
{
  "forceLoginOrgUUID": ["xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx", "yyyyyyyy-yyyy-yyyy-yyyy-yyyyyyyyyyyy"]
}
```

Se uma fonte gerenciada define um array vazio, ou um valor que não é uma string nem um array de strings, os usuários que fazem login com uma conta Anthropic não conseguem iniciar Claude Code nem concluir um login. Eles veem uma mensagem que nomeia `forceLoginOrgUUID` e lhes diz para entrar em contato com seu administrador. Um [`policyHelper`](#policyhelper) que emite um valor do tipo errado [falha em sua execução](#helper-failures) em vez disso.

Veja [Restringir login à sua organização](https://code.claude.com/docs/pt/authentication.md#restrict-login-to-your-organization) para como Claude Code trata logins Claude Console, os outros caminhos de login e credenciais de ambiente.

### `gatewayInternalNetworks`

Declare os blocos IPv4 públicos dos quais sua organização numera sua rede interna, para que `/login` aceite um [gateway na nuvem](https://code.claude.com/docs/pt/claude-apps-gateway) lá. Requer Claude Code v2.1.268 ou posterior.

Sem esta chave, `/login` se conecta a qualquer gateway em um endereço privado e nada mais. Com ela, `/login` também aceita um gateway dentro de um bloco listado, apenas sobre uma conexão direta. O endereço próprio da máquina nessa conexão também deve estar dentro do mesmo bloco.

* **Escopo**: [`Managed`](#scopes). Lida apenas de uma fonte na máquina: `managed-settings.json`, a plist do macOS ou registro HKLM do Windows, ou um auxiliar de política. Claude Code a ignora em configurações HKCU e gerenciadas por servidor.
* **Tipo**: array de strings, no máximo quatro blocos IPv4 CIDR, cada um `/8` a `/32`, não se sobrepondo um ao outro, e nenhum se sobrepondo ao espaço privado.
* **Padrão**: não definido, portanto `/login` aceita apenas gateways em endereços privados

```json managed-settings.json theme={null}
{
  "gatewayInternalNetworks": ["203.0.113.0/24"]
}
```

Substitua o intervalo de documentação no exemplo pelo seu próprio bloco. Claude Code recusa os intervalos de documentação, os intervalos que clientes VPN e NAT64 usam localmente, e espaço reservado que nenhuma rede é numerada, como multicast.

Se uma entrada for inválida, ou o valor não for uma lista de strings, `/login` nomeia o problema e recusa novos logins de gateway na máquina até que você corrija o valor. Veja [Permitir um gateway no espaço de endereço público que você possui](https://code.claude.com/docs/pt/claude-apps-gateway#allow-a-gateway-on-public-address-space-you-own) para as regras completas e o que os desenvolvedores veem.

### `gcpAuthRefresh`

Execute seu próprio comando para atualizar as Credenciais Padrão de Aplicativo de um provedor do Google Cloud, como a [Plataforma de Agente do Google Cloud](https://code.claude.com/docs/pt/google-vertex-ai.md), quando Claude Code descobrir que expiraram ou não podem ser carregadas.

Quando vários processos do Claude Code que usam o mesmo comando e as mesmas credenciais, como terminais ou janelas de IDE separados, descobrem ao mesmo tempo que elas expiraram, um processo executa o comando e os demais aguardam essa execução em vez de iniciar a sua própria. Um processo que aguardou 60 segundos com uma requisição pendente executa o comando ele mesmo. Para desativar isso, defina [`CLAUDE_CODE_DISABLE_AUTH_REFRESH_LOCK`](https://code.claude.com/docs/pt/env-vars) como `1`.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, uma linha de comando do shell
* **Padrão**: não definido, portanto você mesmo atualiza as credenciais

```json settings.json theme={null}
{
  "gcpAuthRefresh": "gcloud auth application-default login"
}
```

Veja [configuração avançada de credenciais](https://code.claude.com/docs/pt/google-vertex-ai.md#advanced-credential-configuration).

### `inferenceIdpOidc`

Faça com que os desenvolvedores façam login no seu [gateway de LLM](https://code.claude.com/docs/pt/llm-gateway) com suas contas corporativas. Veja [Configurar o login com contas corporativas](https://code.claude.com/docs/pt/llm-gateway-rollout.md#set-up-sign-in-with-company-accounts). Requer Claude Code v2.1.347 ou posterior.

* **Escopo**: [`Managed`](#scopes). Lida apenas de uma fonte na máquina: `managed-settings.json`, a plist do macOS ou o registro HKLM do Windows. Claude Code a ignora em uma política de registro por usuário, em configurações gerenciadas por servidor e na saída do [auxiliar de política](#policyhelper).
* **Tipo**: objeto
* **Padrão**: não definido, portanto os desenvolvedores se autenticam com uma [credencial de gateway](https://code.claude.com/docs/pt/llm-gateway-connect.md#set-the-credential-variable)

Este exemplo define a chave junto com o endereço do gateway, que deve começar com `https`:

```json managed-settings.json theme={null}
{
  "env": {
    "ANTHROPIC_BASE_URL": "https://llm-gateway.example.com"
  },
  "inferenceIdpOidc": {
    "clientId": "YOUR_CLIENT_ID",
    "issuer": "https://login.microsoftonline.com/YOUR_TENANT_ID/v2.0"
  }
}
```

Esta tabela lista os campos do objeto.

| Campo | Tipo | Descrição |
| :- | :- | :- |
| `clientId` | string | Obrigatório. O ID de cliente que seu provedor de identidade lhe forneceu |
| `issuer` | string | A URL do emissor do seu provedor de identidade. Obrigatório, a menos que você defina tanto `authorizationUrl` quanto `tokenUrl` |
| `authorizationUrl` | string | O endpoint de autorização do seu provedor de identidade |
| `tokenUrl` | string | O endpoint de token do seu provedor de identidade |
| `bearerTokenType` | string | Qual token Claude Code envia ao gateway: `"id_token"`, o padrão, cujo público é o seu ID de cliente, ou `"access_token"`, cujo público é o seu gateway |
| `scopes` | string | Os escopos a solicitar, separados por espaços. Obrigatório quando `bearerTokenType` é `"access_token"`. O padrão é `openid profile email offline_access` |
| `appendOfflineAccess` | Boolean | Se `offline_access` deve ser adicionado a `scopes` quando `bearerTokenType` é `"access_token"`. O padrão é `true` |
| `resource` | string | O gateway ao qual o token de acesso se destina, enviado como um indicador de recurso RFC 8707 |
| `redirectHost` | string | O host no [endereço de redirecionamento](https://code.claude.com/docs/pt/llm-gateway-rollout.md#set-up-sign-in-with-company-accounts): `"127.0.0.1"`, o padrão, ou `"localhost"` |
| `redirectPort` | number | A porta no endereço de redirecionamento. Por padrão, Claude Code escolhe uma porta livre para cada login |

Em uma sessão que usa o login corporativo, Claude Code envia ao gateway apenas o token desse login, e não a chave de API própria do desenvolvedor, o token de autenticação, a saída do `apiKeyHelper` ou o login claude.ai.

Claude Desktop ignora esta chave e lê [uma de mesmo nome](https://claude.com/docs/third-party/claude-desktop/configuration#inferenceidpoidc) da sua própria configuração. Se você selecionar um provedor de nuvem através de uma variável como `CLAUDE_CODE_USE_BEDROCK`, Claude Code ignora `inferenceIdpOidc`.

### `otelHeadersHelper`

Execute seu próprio comando para gerar os cabeçalhos que Claude Code envia com exportações OpenTelemetry sobre `http/protobuf` ou `http/json`, para backends cujos tokens são rotacionados. Claude Code o executa na inicialização e periodicamente depois disso, e espera um objeto JSON de valores de cabeçalho de string em stdout.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um caminho executável ou uma linha de comando do shell
* **Padrão**: não definido

```json settings.json theme={null}
{
  "otelHeadersHelper": "/bin/generate_otel_headers.sh"
}
```

Defina o intervalo de atualização com [`CLAUDE_CODE_OTEL_HEADERS_HELPER_DEBOUNCE_MS`](https://code.claude.com/docs/pt/env-vars). Veja [Cabeçalhos dinâmicos](https://code.claude.com/docs/pt/monitoring-usage.md#dynamic-headers) para os requisitos do script e o que acontece quando o auxiliar falha.

## Atualizações e versionamento

Escolha um canal de atualização. Se você gerencia o Claude Code para uma organização, também pode fixar as versões que os desenvolvedores podem executar. Consulte [Atualizar Claude Code](https://code.claude.com/docs/pt/setup.md#update-claude-code).

### `autoUpdatesChannel`

Escolha qual [canal de lançamento](https://code.claude.com/docs/pt/setup.md#configure-release-channel) as atualizações automáticas em segundo plano e `claude update` seguem. Defina `"stable"` para uma versão que é tipicamente cerca de uma semana antiga e pula lançamentos com regressões maiores, ou `"latest"` para o lançamento mais recente.

* **Escopo**: [`Any file`](#scopes). Defina-o em configurações gerenciadas para impor um canal em toda a sua organização.
* **Tipo**: string, um de:
  * `"latest"`: as atualizações seguem o lançamento mais recente
  * `"stable"`: as atualizações seguem uma versão que é tipicamente cerca de uma semana antiga e pula lançamentos com regressões maiores
* **Padrão**: não definido, então Claude Code segue `"latest"`

```json settings.json theme={null}
{
  "autoUpdatesChannel": "stable"
}
```

Claude Code escreve `"stable"` em suas configurações de usuário quando você o escolhe em **Auto-update channel** em `/config`, e remove a chave quando você volta para latest lá. `claude install stable` e `claude install latest` também salvam o canal que você nomeia. Mudar de `"latest"` para `"stable"` em `/config` pergunta se você deseja permitir um downgrade ou permanecer em sua versão atual; permanecer define [`minimumVersion`](#minimumversion). Instalações do Homebrew ignoram esta chave: o cask `claude-code` rastreia stable e `claude-code@latest` rastreia latest, e `claude update` defere para `brew upgrade`. Para desativar atualizações automáticas completamente, defina [`DISABLE_AUTOUPDATER`](https://code.claude.com/docs/pt/setup#disable-auto-updates) em `env`.

### `minimumVersion`

Impeça que atualizações automáticas em segundo plano e `claude update` instalem qualquer versão abaixo da que você definir. Claude Code escreve esta chave para você quando você escolhe permanecer em sua versão atual ao mudar de canais em `/config`. Claude Code limpa a chave quando você volta para `"latest"` em `/config`.

* **Escopo**: [`Any file`](#scopes). Defina esta chave em configurações gerenciadas para fixar um mínimo em toda a organização que as configurações de usuário e projeto não possam sobrescrever.
* **Tipo**: string, um número de versão como `"2.1.323"`; um valor que não é uma versão válida é ignorado
* **Padrão**: não definido

Este exemplo segue o canal stable e recusa instalar qualquer versão abaixo de 2.1.323:

```json settings.json theme={null}
{
  "autoUpdatesChannel": "stable",
  "minimumVersion": "2.1.323"
}
```

Esta chave apenas restringe atualizações. Para fazer Claude Code recusar iniciar abaixo de uma versão, use [`requiredMinimumVersion`](#requiredminimumversion) em vez disso. Consulte [Fixar uma versão mínima](https://code.claude.com/docs/pt/setup.md#pin-a-minimum-version).

### `requiredMaximumVersion`

Defina a versão mais recente do Claude Code que sua organização permite iniciar. Quando a versão em execução é mais recente, Claude Code sai na inicialização e diz ao usuário para instalar uma versão aprovada através do método aprovado de sua organização; `claude install <version>` também pode funcionar. Requer Claude Code v2.1.163 ou posterior.

* **Escopo**: [`Managed`](#scopes). Claude Code não dá aviso quando ignora a chave em outro lugar.
* **Tipo**: string, um número de versão como `"2.1.150"`; um valor que não é uma versão válida é ignorado
* **Padrão**: não definido, então nenhum limite superior se aplica

```json managed-settings.json theme={null}
{
  "requiredMaximumVersion": "2.1.150"
}
```

Em instalações nativas e via npm, as atualizações automáticas em segundo plano e `claude update` pulam versões acima do limite. `claude update`, `claude install` e `claude doctor` continuam funcionando acima do limite para que os usuários possam se recuperar. Emparelhe-o com [`requiredMinimumVersion`](#requiredminimumversion) para impor um intervalo.

Quando o aplicativo desktop é atualizado, sua própria cópia do Claude Code pode ser mais recente que o limite, e [as sessões locais na aba Code então não iniciam](https://code.claude.com/docs/pt/desktop.md#version-above-your-organizations-limit). Para impedir que essa cópia mude no macOS e no Windows, [desative as atualizações automáticas do aplicativo desktop](https://code.claude.com/docs/pt/desktop.md#device-management-policies). A Microsoft Store ainda atualiza uma instalação que veio dela.

### `requiredMinimumVersion`

Defina a versão mais antiga do Claude Code que sua organização permite iniciar. Quando a versão em execução é mais antiga, Claude Code sai na inicialização e diz ao usuário para atualizar através do método aprovado de sua organização. A verificação é executada apenas na inicialização, então uma sessão que já está em execução continua. Requer Claude Code v2.1.163 ou posterior.

* **Escopo**: [`Managed`](#scopes). Claude Code não dá aviso quando ignora a chave em outro lugar.
* **Tipo**: string, um número de versão como `"2.1.150"`; um valor que não é uma versão válida é ignorado
* **Padrão**: não definido, então nenhum piso se aplica

```json managed-settings.json theme={null}
{
  "requiredMinimumVersion": "2.1.150"
}
```

`claude update`, `claude install` e `claude doctor` continuam funcionando abaixo do piso para que os usuários possam se recuperar. Diferentemente de [`minimumVersion`](#minimumversion), que apenas previne downgrades, esta chave bloqueia a inicialização. Emparelhe-o com [`requiredMaximumVersion`](#requiredmaximumversion) para impor um intervalo.

## Ferramentas

Controle ferramentas específicas no [aplicativo de desktop Claude Code](https://code.claude.com/docs/pt/desktop.md). A CLI do terminal ignora essas chaves. Para as próprias ferramentas, consulte [Ferramentas disponíveis para Claude](https://code.claude.com/docs/pt/tools-reference.md).

### `allowMobileSimulatorToolsOutsideSandbox`

Permita que Claude use suas ferramentas para o painel iOS Simulator do aplicativo de desktop onde você exige o [sandbox](https://code.claude.com/docs/pt/sandboxing.md) nas configurações gerenciadas, com `sandbox.enabled` definido como `true` e `sandbox.allowUnsandboxedCommands` definido como `false`. O aplicativo de desktop lê essa chave; a CLI do terminal a ignora. Requer o Claude Desktop v5.1231.0 ou posterior.

Os builds e aplicativos que Claude inicia com essas ferramentas são executados fora do sandbox. Consulte [Manter as ferramentas de simulador ativadas com um sandbox obrigatório](https://code.claude.com/docs/pt/desktop-ios-simulator.md#keep-simulator-tools-on-with-a-required-sandbox) para saber onde definir a chave.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Booleano; apenas o Booleano `true` tem efeito
* **Padrão**: não definido, portanto as ferramentas de simulador de Claude podem ficar desativadas onde as configurações gerenciadas exigem o sandbox

```json managed-settings.json theme={null}
{
  "allowMobileSimulatorToolsOutsideSandbox": true
}
```

### `browserExternalPageTools`

Impeça que Claude use suas ferramentas para ler ou agir em páginas externas no [painel Navegador](https://code.claude.com/docs/pt/desktop.md#browse-external-sites) do aplicativo de desktop. As pessoas em sua organização ainda podem abrir sites externos por conta própria, e as visualizações de servidor de desenvolvimento local na aba Code continuam funcionando com as ferramentas de Claude. O aplicativo de desktop lê essa chave; a CLI do terminal a ignora.

No [Cowork e chat](https://code.claude.com/docs/pt/desktop.md#external-browsing-settings-also-apply-to-cowork-and-chat) do aplicativo de desktop, Claude não pode usar suas ferramentas em páginas no navegador integrado, incluindo páginas de localhost.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: string, `"disabled"`; o aplicativo de desktop também aceita `"disable"`, em maiúsculas ou minúsculas
* **Padrão**: não definido, portanto as ferramentas de Claude funcionam em páginas externas

```json managed-settings.json theme={null}
{
  "browserExternalPageTools": "disabled"
}
```

Qualquer outro valor deixa as ferramentas de Claude ativadas, e uma string não vazia que não seja um dos dois valores aceitos registra um aviso. Para bloquear sites externos para pessoas e Claude igualmente, defina [`disableBrowserExternalNavigation`](#disablebrowserexternalnavigation) em vez disso. Consulte [Restringir navegação externa para sua organização](https://code.claude.com/docs/pt/desktop.md#restrict-external-browsing-for-your-organization).

### `disableBrowserExternalNavigation`

Desative a navegação externa no [painel Navegador](https://code.claude.com/docs/pt/desktop.md#browse-external-sites) do aplicativo de desktop para pessoas e Claude igualmente. As visualizações de servidor de desenvolvimento localhost na aba Code continuam funcionando. No [Cowork e chat](https://code.claude.com/docs/pt/desktop.md#external-browsing-settings-also-apply-to-cowork-and-chat) do aplicativo de desktop, o navegador integrado fica desativado para pessoas e Claude. As visualizações HTML do painel Navegador em sessões SSH e WSL ainda abrem, mas [não executam scripts](https://code.claude.com/docs/pt/desktop.md#turn-off-scripts-in-ssh-and-wsl-previews-for-your-organization). O aplicativo de desktop lê essa chave; a CLI do terminal a ignora.

Com a chave definida como `true`, em sessões SSH e WSL, o [painel **Files**](https://code.claude.com/docs/pt/desktop.md#open-and-edit-files) abre arquivos HTML como código, o que requer o Claude Desktop v7.37095.0 ou posterior.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Booleano; apenas o Booleano JSON `true` tem efeito
  * `true`: o aplicativo de desktop desativa a navegação externa no painel Navegador para pessoas e Claude igualmente; as visualizações de localhost na aba Code continuam funcionando
  * `false`: a navegação externa permanece ativada
* **Padrão**: não definido, portanto a navegação externa está ativada

```json managed-settings.json theme={null}
{
  "disableBrowserExternalNavigation": true
}
```

O aplicativo de desktop ignora qualquer outro valor, e um valor que não seja um Booleano, como a string `"true"` ou `1`, também registra um aviso. Para deixar a navegação externa ativada mas manter as ferramentas de Claude desativadas em páginas externas, defina [`browserExternalPageTools`](#browserexternalpagetools) em vez disso. Consulte [Restringir navegação externa para sua organização](https://code.claude.com/docs/pt/desktop.md#restrict-external-browsing-for-your-organization).

Se o computador que executa o aplicativo de desktop não receber nenhuma outra configuração gerenciada do Claude Code, defina também [`parentSettingsBehavior`](#parentsettingsbehavior) como `"merge"` nas configurações gerenciadas que você criar. No Windows, se você criar um arquivo de configurações gerenciadas, os usuários também perdem as sessões WSL até que você [as permita](https://code.claude.com/docs/pt/admin-setup.md#wsl-sessions-in-claude-code-desktop). Consulte [Desativar scripts em visualizações SSH e WSL para sua organização](https://code.claude.com/docs/pt/desktop.md#turn-off-scripts-in-ssh-and-wsl-previews-for-your-organization) para entender os motivos.

### `disableMobileSimulatorTools`

Bloqueie as ferramentas de Claude para o [painel iOS Simulator](https://code.claude.com/docs/pt/desktop-ios-simulator.md#turn-off-simulator-access) do aplicativo de desktop. As pessoas mantêm o uso manual do painel; apenas o acesso de Claude é removido, e ninguém pode ativá-lo novamente de dentro do aplicativo. O aplicativo de desktop lê essa chave; a CLI do terminal a ignora.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Booleano; apenas o Booleano JSON `true` tem efeito
  * `true`: o aplicativo de desktop bloqueia as ferramentas de Claude para o painel iOS Simulator
  * `false`: as ferramentas de simulador de Claude seguem a alternância de configurações de cada pessoa no aplicativo de desktop, exceto quando [outra configuração da organização](https://code.claude.com/docs/pt/desktop-ios-simulator.md#turn-off-simulator-access) as desativa
* **Padrão**: não definido, portanto as ferramentas de simulador de Claude seguem a alternância de configurações de cada pessoa, exceto quando outra configuração da organização as desativa

```json managed-settings.json theme={null}
{
  "disableMobileSimulatorTools": true
}
```

O aplicativo de desktop ignora qualquer outro valor, e um valor que não seja um Booleano, como a string `"true"` ou `1`, também registra um aviso.

## Privacidade e telemetria

Controle por quanto tempo o Claude Code mantém dados de sessão e o que envia. Os switches que desativam métricas de uso e relatórios de erro são variáveis de ambiente: defina `DISABLE_TELEMETRY`, `DISABLE_ERROR_REPORTING` ou `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` na chave [`env`](#env) ou no shell. [Serviços de telemetria](https://code.claude.com/docs/pt/data-usage.md#telemetry-services) diz o que cada um para. Para desativar a pesquisa de sessão a partir de um arquivo de configurações, use a chave [`feedbackSurveyRate`](#feedbacksurveyrate).

### `attributionProject`

Defina essa chave para que os relatórios de uso da sua organização agrupem seu uso do Claude Code em um Project do claude.ai. Requer Claude Code v2.1.305 ou posterior. Para relatar o uso por Project, sua organização precisa de um plano Claude Enterprise e deve estar [qualificada para tags de Project](https://support.claude.com/en/articles/18251257-track-spend-by-cost-code-with-project-tags).

O Claude Code envia o Project dessa chave para a Anthropic apenas em uma sessão que atenda a todas estas condições:

* Você fez login com sua conta do claude.ai
* O Claude Code usa o próprio provedor da API da Anthropic, não um gateway de LLM, um [gateway de apps do Claude](https://code.claude.com/docs/pt/claude-apps-gateway) ou um `ANTHROPIC_BASE_URL` personalizado. Ele também não está configurado para usar Amazon Bedrock, Claude Platform on AWS, Agent Platform do Google Cloud ou Microsoft Foundry
* A sessão não é uma [sessão na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md), que tem [sua própria regra](#which-source-sets-the-project)
* [`CLAUDE_CODE_ATTRIBUTION_HEADER`](https://code.claude.com/docs/pt/env-vars#variables) não está definido como `0`

Para um Project cujo endereço tem um UUID após `/project/`, como `https://claude.ai/project/<uuid>`, defina a chave com esse UUID.

Para um Project cujo endereço tem um ID que começa com `chan_` após `/project/`, use esse ID, parando em qualquer ponto de interrogação. Requer Claude Code v2.1.318 ou posterior.

Para um Project em `https://claude.ai/project/4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13`, adicione isto a `~/.claude/settings.json` para usá-lo por padrão em suas próprias sessões:

```json ~/.claude/settings.json theme={null}
{
  "attributionProject": "4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13"
}
```

Na próxima vez que você iniciar uma sessão interativa, uma linha na inicialização nomeia o Project e o arquivo de onde ele veio:

```text theme={null}
This session names claude.ai Project 4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13 for usage reports (~/.claude/settings.json)
```

Se a linha mostrar um UUID, verifique se ele corresponde ao endereço de um Project que você consegue abrir. Nenhuma linha de inicialização aparece em execuções de `claude -p` ou do SDK.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: string, um UUID de Project ou um ID de Project, ou um grupo de faturamento em um gateway de apps do Claude
* **Padrão**: não definido, então seu uso é relatado em um Project apenas se outra [fonte](#which-source-sets-the-project) nomear um, como o padrão da sua organização em [`attributionProjectPolicy`](#attributionprojectpolicy)

Para usar a chave a partir dos próprios arquivos de configurações de um repositório, [confie na pasta do repositório](https://code.claude.com/docs/pt/permissions.md#project-allow-rules-and-workspace-trust), ou em uma pasta acima dela cuja confiança a abranja. Execuções de `claude -p` e do SDK leem essa chave dos arquivos de um repositório apenas se essa confiança já estiver estabelecida, diretamente ou por meio de uma pasta acima dele.

#### Definir o Project do claude.ai para uma sessão

Para relatar o uso desta sessão em um Project do claude.ai, execute `/project` com o endereço ou ID do Project, como `/project https://claude.ai/project/4b1d7e2a-9c3f-4e8a-b6d1-2f5a7c9e0b13`. Execute `/project` sozinho para ver o Project atual. O Project que você define se aplica até o Claude Code reiniciar, a menos que [outra fonte tenha precedência](#which-source-sets-the-project). Na v2.1.347 ou posterior, uma [sessão em segundo plano](https://code.claude.com/docs/pt/agent-view.md) mantém esse Project entre reinicializações. Antes da v2.1.347, o Project deixava de se aplicar quando você movia a sessão para o segundo plano.

Requer Claude Code v2.1.345 ou posterior, [busca de feature flags](https://code.claude.com/docs/pt/env-vars.md#features-that-need-feature-flag-fetching) e uma sessão que atenda aos [requisitos para enviar o Project](#attributionproject). Disponível nos planos Enterprise, dependendo da [configuração de dados e conformidade](https://support.claude.com/en/articles/18251257-track-spend-by-cost-code-with-project-tags) da sua organização.

Você pode salvar ou limpar um Project que definiu com `/project`:

* **Salvar**: no terminal, execute `/project <id> --save` para manter o Project em sessões posteriores iniciadas na mesma pasta. Sessões em outras pastas do repositório também podem usá-lo. A confirmação do comando diz quais podem.
* **Limpar**: execute `/project clear` para parar de usar o Project. Se você o salvou, execute `/project clear --save` na mesma pasta.

Para aplicar um Project a uma execução única de `claude -p` ou a [colegas de equipe em painéis divididos](https://code.claude.com/docs/pt/agent-teams.md#choose-a-display-mode), defina a variável de ambiente `CLAUDE_CODE_ATTRIBUTION_PROJECT` com o ID do Project antes de iniciar o Claude Code.

#### Uso por meio de um gateway de apps do Claude

Os relatórios de uso não conseguem mostrar o uso do gateway de apps do Claude por Project. Se o seu administrador definiu `admin.billing_group_tag`, defina `attributionProject` como um dos seus grupos do IdP para registrar seus gastos nesse grupo de faturamento. Requer v2.1.327 ou posterior no gateway e na sua máquina.

O gateway recebe o valor mesmo quando `CLAUDE_CODE_ATTRIBUTION_HEADER` é `0`, e o remove antes de encaminhar a requisição. Em uma sessão de gateway, o Claude Code ignora a verificação do ID de Project.

#### Qual fonte define o Project

Em uma [sessão na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md), o Claude Code envia apenas o Project que os servidores da Anthropic atribuem. Enviá-lo requer Claude Code v2.1.332 ou posterior no ambiente da sessão. Se a sessão não atender ao [requisito de login, da API da Anthropic ou de `CLAUDE_CODE_ATTRIBUTION_HEADER`](#attributionproject), o Claude Code pode não enviar um Project.

Em outras sessões, quando mais de um lugar nomeia um Project, o Claude Code envia o primeiro destes com um valor válido:

1. Para uma sessão de [Remote Control](https://code.claude.com/docs/pt/remote-control.md) que executa uma [thread de um Project](https://code.claude.com/docs/pt/claude-projects.md#run-a-thread-on-your-own-computer) do claude.ai, o Project que os servidores da Anthropic atribuem
2. A variável de ambiente [`CLAUDE_CODE_ATTRIBUTION_PROJECT`](https://code.claude.com/docs/pt/env-vars#variables)
3. Um Project que você define com [`/project`](#set-the-claude-ai-project-for-a-session), a menos que seu administrador tenha definido `attributionProject` nas configurações gerenciadas
4. O [arquivo de configurações](https://code.claude.com/docs/pt/settings.md#settings-precedence) de maior precedência que define `attributionProject`. Se esse valor não for um ID de Project válido, o Claude Code ignora os arquivos inferiores e passa para o padrão da organização.
5. O padrão da sua organização em `attributionProjectPolicy`

Se você iniciar o Claude Code em uma subpasta do seu checkout do Git, um Project definido no `.claude/settings.json` dessa subpasta tem precedência sobre qualquer um definido na pasta raiz do checkout. Se a subpasta não definir nenhum, o Claude Code pode usar um do `.claude/settings.json` nas pastas acima, até essa pasta raiz, ao contrário do que ocorre com outras chaves. Requer Claude Code v2.1.339 ou posterior.

No Linux e no macOS, o Claude Code ignora os arquivos de configurações do repositório acima da subpasta em que você iniciou se outra conta do sistema operacional for a proprietária do repositório.

#### Corrigir problemas da linha de inicialização em uma sessão interativa

Use as correções a seguir quando a linha de inicialização mostrar um aviso ou não aparecer:

* **A linha também diz `ignored the invalid`**: o valor que ela nomeia não é válido, então o Claude Code usou a próxima fonte na [ordem das fontes](#which-source-sets-the-project). Corrija esse valor.
* **A linha começa com `No claude.ai Project for usage reports`**: o valor que ela nomeia não é um UUID de Project nem um ID de Project. Copie o ID do endereço do Project novamente, a parte após `/project/` e antes de qualquer ponto de interrogação. Se a linha disser para consultar seu administrador, peça a ele que corrija o valor nas configurações gerenciadas ou no padrão da organização.
* **Nenhuma linha aparece**: a sessão não pode enviar um Project, ou nada nomeia um. Verifique sua versão do Claude Code e os [requisitos para enviar o Project](#attributionproject) e, em seguida, verifique se uma das [fontes](#which-source-sets-the-project) contém um valor que não esteja vazio.

### `attributionProjectPolicy`

Defina o Project padrão da sua organização para relatórios de uso. O Claude Code envia o padrão sob as mesmas condições que [`attributionProject`](#attributionproject), a menos que uma [fonte anterior](#which-source-sets-the-project) tenha um valor válido. Requer Claude Code v2.1.305 ou posterior.

* **Escopo**: [`Managed`](#scopes). O Claude Code ignora a chave em configurações de usuário, de projeto e locais e em `--settings`. No Windows, o Claude Code também ignora a chave no registro HKCU gravável pelo usuário.
* **Tipo**: objeto com um campo:
  * `default`: string, o UUID ou ID do Project
* **Padrão**: nenhum

```json managed-settings.json theme={null}
{
  "attributionProjectPolicy": {
    "default": "0189c4f2-7d3a-7b1e-9c5d-2f6a8b0e1d34"
  }
}
```

O uso por Project é [autodeclarado](https://support.claude.com/en/articles/18251257-track-spend-by-cost-code-with-project-tags#h_b16fc7dd98): os desenvolvedores podem escolher o Project, e a Anthropic não verifica se o trabalho deles pertence a ele. Se o Claude Code enviar um Project que alguém não consegue abrir no claude.ai, o uso dessa pessoa pode ser relatado sem Project.

Para impedir que os desenvolvedores escolham um Project diferente com seus arquivos de configurações ou `--settings`, defina `attributionProject` nas configurações gerenciadas. Eles ainda podem escolher um definindo [`CLAUDE_CODE_ATTRIBUTION_PROJECT`](https://code.claude.com/docs/pt/env-vars#variables) antes de iniciar o Claude Code.

### `cleanupPeriodDays`

Defina quantos dias o Claude Code mantém [transcrições de sessão e outros dados de aplicação](https://code.claude.com/docs/pt/claude-directory.md#cleaned-up-automatically) antes de deletá-los. O Claude Code executa a exclusão como uma varredura em segundo plano após uma sessão iniciar, desde que possa determinar com segurança o período de retenção. A varredura deleta transcrições sem mostrar uma mensagem, então uma sessão que você não usou por mais tempo do que o período de retenção não aparece mais no seletor [`/resume`](https://code.claude.com/docs/pt/sessions#resume-a-session).

Por padrão, o Claude Code mantém as transcrições de sessões que você iniciou ou continuou por último no Claude Desktop ou Cowork além desse período, independentemente do valor que você definir para essa chave fora das configurações gerenciadas. Esse período [ainda se aplica a elas em alguns casos](https://code.claude.com/docs/pt/claude-directory.md#cleaned-up-automatically), como na configuração HIPAA.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: número de dias, um número inteiro, mínimo `1`
* **Padrão**: `30`

```json settings.json theme={null}
{
  "cleanupPeriodDays": 20
}
```

Definir `0` falha na validação, então escolha um valor grande como `3650` para retenção prolongada. Para impedir que o Claude Code escreva transcrições, consulte [Armazenamento em texto simples](https://code.claude.com/docs/pt/claude-directory.md#plaintext-storage).

### `desktopSessionCleanupPeriodDays`

Defina um limite de idade em dias para as transcrições de sessões que você iniciou ou continuou mais recentemente na aba Code do Claude Desktop. Por padrão, o Claude Code [mantém essas transcrições em qualquer idade](https://code.claude.com/docs/pt/claude-directory.md#code-tab-transcript-retention), exceto em casos como quando você deleta uma sessão no Claude Desktop. Para que o limite abranja sessões que a aba Code ainda lista, você precisa do Claude Desktop v4.16336.0 ou posterior.

O Claude Code deleta cada transcrição assim que seu horário de modificação fica mais antigo que tanto esse limite quanto [`cleanupPeriodDays`](#cleanupperioddays). Com `cleanupPeriodDays` em seu padrão de 30, um valor de `7` ainda mantém as transcrições por 30 dias. Para os casos em que a configuração `cleanupPeriodDays` se aplica em vez disso, consulte [Retenção de transcrições da aba Code](https://code.claude.com/docs/pt/claude-directory.md#code-tab-transcript-retention). Para o Cowork, consulte [Retenção de transcrições do Cowork](https://code.claude.com/docs/pt/claude-directory.md#cowork-transcript-retention).

* **Escopo**: [`User or managed`](#scopes). O Claude Code também lê a chave de um arquivo que você passa com `--settings` e a ignora em configurações de projeto e locais.
* **Tipo**: número de dias, um número inteiro, mínimo `0`
* **Padrão**: `0`, que não define limite de idade

```json settings.json theme={null}
{
  "desktopSessionCleanupPeriodDays": 90
}
```

A partir do dia em que o limite entrar em vigor, as transcrições de sessões antigas que a aba Code já lista podem permanecer por até esse limite ou `cleanupPeriodDays`, o que for maior.

### `feedbackDrafts`

> [!WARNING]
>
> Removida em 7 de dezembro de 2026, junto com o [feedback redigido por Claude](https://code.claude.com/docs/pt/tools-reference.md#sendfeedback-tool-behavior).

### `feedbackSurveyRate`

Defina a probabilidade de que a [pesquisa de qualidade de sessão](https://code.claude.com/docs/pt/data-usage.md#session-quality-surveys) apareça quando uma sessão for elegível para ela. Defina `0` para impedir que a pesquisa apareça.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: número entre `0` e `1`
* **Padrão**: não definido, então o Claude Code usa a taxa que a Anthropic define remotamente, ou sua taxa integrada de `0.005` no Amazon Bedrock, na Agent Platform do Google Cloud e no Microsoft Foundry, que não recebem configuração remota
* **Substituições por sessão**: [`CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY`](https://code.claude.com/docs/pt/env-vars) definido como `1` desativa a pesquisa para uma sessão qualquer que seja a taxa que essa chave define

```json settings.json theme={null}
{
  "feedbackSurveyRate": 0.05
}
```

A mesma taxa se aplica à pesquisa na extensão VS Code.

### `skipWebFetchPreflight`

Pule a [verificação de segurança de domínio WebFetch](https://code.claude.com/docs/pt/data-usage.md#webfetch-domain-safety-check), que envia cada nome de host solicitado para `api.anthropic.com` antes de buscar. Defina `true` em ambientes que bloqueiam tráfego para Anthropic, como Amazon Bedrock, Agent Platform do Google Cloud ou implantações do Microsoft Foundry com saída restritiva.

* **Escopo**: [`Any file`](#scopes)
* **Tipo**: Boolean
  * `true`: O Claude Code pula a verificação de segurança de domínio WebFetch
  * `false`: a verificação é executada antes da primeira busca para cada nome de host em uma sessão, e novamente para um nome de host cuja verificação anterior foi bloqueada ou falhou
* **Padrão**: não definido, então a verificação é executada antes da primeira busca para cada nome de host em uma sessão

```json settings.json theme={null}
{
  "skipWebFetchPreflight": true
}
```

Com a verificação ignorada, WebFetch tenta qualquer URL sem consultar a lista de bloqueio, então emparelhe com [regras de permissão `WebFetch`](https://code.claude.com/docs/pt/permissions#webfetch) se precisar restringir quais domínios Claude pode alcançar.

## Configurações empresariais e gerenciadas

Chaves que uma organização usa para calcular, atualizar e combinar configurações gerenciadas. Consulte [Implantar configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md).

### `disableSideloadFlags`

Rejeite as flags CLI `--plugin-dir`, `--plugin-url`, `--agents` e `--mcp-config` na inicialização, que os usuários poderiam passar para contornar [`strictKnownMarketplaces`](#strictknownmarketplaces) em uma única execução. Claude Code sai com um erro nomeando as flags rejeitadas. Requer Claude Code v2.1.193 ou posterior.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code rejeita `--plugin-dir`, `--plugin-url`, `--agents` e `--mcp-config` na inicialização e sai com um erro nomeando-as. Em [sessões na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md), ele inicia a sessão e descarta as entradas `--mcp-config` entregues pelo servidor, com exceções como entradas `type: "sdk"` em processo e as ferramentas Slack de uma sessão [Claude Tag](https://code.claude.com/docs/pt/claude-tag.md). Na v2.1.301 ou posterior, [as ferramentas de repositório de um runner auto-hospedado](https://code.claude.com/docs/pt/self-hosted-environments-configuration.md#turn-off-built-in-session-tools) também permanecem
  * `false`: Claude Code aceita essas flags
* **Padrão**: `false`

```json managed-settings.json theme={null}
{
  "disableSideloadFlags": true
}
```

Claude Code ainda aceita um `--mcp-config` cujos servidores são todas entradas `type: "sdk"` em processo, então a extensão VS Code continua funcionando. Os usuários ainda podem adicionar servidores com `claude mcp add` ou um arquivo `.mcp.json`; para controle por servidor, defina [`allowedMcpServers`](https://code.claude.com/docs/pt/managed-mcp) também. Requer Claude Code v2.1.193 ou posterior.

`disableSideloadFlags` também rejeita pastas de plugins destas fontes:

* **A variável de ambiente [`CLAUDE_CODE_PLUGIN_DIRS`](https://code.claude.com/docs/pt/env-vars#variables)**: quando a variável nomeia uma pasta de plugin, Claude Code sai na inicialização com um erro que nomeia a variável e diz para desconfigurá-la. Requer Claude Code v2.1.280 ou posterior
* **A opção [`addPlugins`](https://code.claude.com/docs/pt/agent-sdk/typescript#load-more-plugin-folders-with-addplugins) do Agent SDK**: quando uma aplicação passa pastas de plugins para `reloadPlugins()` em `addPlugins`, essa chamada falha com um erro. A sessão continua em execução com os plugins que já tinha. Requer Claude Code v2.1.301 ou posterior

Em sessões na nuvem, Claude Code também ignora atualizações MCP entregues pelo servidor no meio da sessão, o caminho por trás da configuração de sessão na nuvem e das chamadas SDK `setMcpServers()` que alcançam essas sessões. As entradas que permanecem na inicialização permanecem isentas lá também. Antes da v2.1.268, tanto esse descarte quanto o descarte de inicialização também removiam as ferramentas Slack de uma sessão Claude Tag. Antes da v2.1.239, um `--mcp-config` entregue pelo servidor bloqueava uma sessão na nuvem de iniciar.

O aplicativo desktop gerencia alguns plugins por si só, incluindo plugins sincronizados de claude.ai e plugins que sua organização implanta através do aplicativo. Se você implantar essa chave em um dispositivo através de MDM, política de nível do SO ou um arquivo de configurações gerenciadas, o aplicativo desktop não passa esses plugins para as seguintes sessões nesse dispositivo:

* **[Sessões Code na máquina do usuário](https://code.claude.com/docs/pt/desktop.md#environment-configuration)**: elas também iniciam sem as skills habilitadas para a conta claude.ai do usuário. Plugins que Claude Code instala de marketplaces em suas configurações gerenciadas ainda carregam. Em [Claude Desktop em 3P](https://claude.com/docs/third-party/claude-desktop/overview), servidores MCP de plugins que você implanta no diretório `org-plugins` do dispositivo permanecem disponíveis também, porque o aplicativo desktop se conecta a eles. Antes de Claude Desktop v1.37937.0, essas sessões falhavam na inicialização.
* **[Sessões de cowork na máquina do usuário](https://code.claude.com/docs/pt/managed-settings.md#where-and-when-a-policy-applies)**: as skills dentro desses plugins e as skills habilitadas para a conta claude.ai do usuário permanecem disponíveis. Em [Claude Desktop em 3P](https://claude.com/docs/third-party/claude-desktop/overview), servidores MCP de plugins que você implanta no diretório `org-plugins` do dispositivo permanecem disponíveis também, porque o aplicativo desktop se conecta a eles. Antes de Claude Desktop v1.44121.0, essas sessões falhavam na inicialização.

### `disableWindowsBashCommandSplit`

No Windows, impeça Claude Code de dividir um [comando Bash](https://code.claude.com/docs/pt/tools-reference.md#bash-tool-behavior) longo em vários argumentos na linha de comando do Git Bash. Defina esta chave como `true` se suas ferramentas de segurança de endpoint procuram correspondências de texto nas linhas de comando de processos. Uma ferramenta de segurança pode deixar passar texto em um comando dividido, como um texto que abrange dois argumentos. Requer Claude Code v2.1.319 ou posterior.

* **Escopo**: [`Managed`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code passa um comando longo como um único argumento, onde ele pode ser truncado
  * `false`: a chave não impede a divisão. Quando Claude Code divide um comando longo, o Git Bash o remonta antes de executá-lo.
* **Padrão**: `false`

```json managed-settings.json theme={null}
{
  "disableWindowsBashCommandSplit": true
}
```

Sem a divisão, comandos Bash de cerca de 7.000 caracteres ou mais podem ser truncados, assim como comandos mais curtos com muitas aspas.

Um comando truncado geralmente falha com um erro de sintaxe na saída da ferramenta Bash, como `unexpected EOF while looking for matching`. Se um comando longo falhar com um erro de sintaxe, peça ao desenvolvedor que solicite ao Claude que o divida em comandos mais curtos.

### `forceRemoteSettingsRefresh`

Bloqueie a inicialização do CLI até que Claude Code tenha acabado de buscar [configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md). Se a busca falhar, Claude Code sai em vez de continuar com configurações em cache ou nenhuma. Defina-o quando seu ambiente não puder aceitar nem mesmo uma breve janela em que uma sessão seja executada sem sua política gerenciada.

Quando você deixa a chave não definida, os desenvolvedores podem iniciar uma sessão antes que a busca tenha sucesso. Em um login salvo do claude.ai de Team ou Enterprise, [a Anthropic geralmente exige as configurações](https://code.claude.com/docs/pt/server-managed-settings.md#fetch-and-caching-behavior), e então uma sessão sem uma cópia recente em cache não pode iniciar até que elas sejam carregadas. Uma sessão de Cloud gateway aguarda e sai se o gateway não puder ser alcançado.

* **Escopo**: [`Managed`](#scopes). Claude Code honra um `true` de qualquer fonte gerenciada controlada por administrador, mesmo uma que não seja a fonte de prioridade mais alta.
* **Tipo**: Booleano
  * `true`: Claude Code bloqueia a inicialização até ter acabado de buscar configurações gerenciadas pelo servidor e sai se a busca falhar
  * `false`: os desenvolvedores podem iniciar uma sessão antes que a busca tenha sucesso
* **Padrão**: `false`

```json managed-settings.json theme={null}
{
  "forceRemoteSettingsRefresh": true
}
```

Defina-o em um perfil MDM ou no arquivo de configurações gerenciadas para impor inicialização com falha fechada antes da primeira carga útil do servidor chegar. Claude Code aplica a verificação apenas em sessões que buscam configurações gerenciadas pelo servidor, então uma sessão que [não as busca](https://code.claude.com/docs/pt/server-managed-settings.md#platform-availability) inicia sem aguardar. Os subcomandos `claude auth` estão isentos, então os usuários podem se autenticar novamente quando credenciais expiradas são o motivo da falha da busca. Consulte [Impor inicialização com falha fechada](https://code.claude.com/docs/pt/server-managed-settings.md#enforce-fail-closed-startup).

### `managedSourcesBehavior`

Escolha se Claude Code aplica apenas a [fonte gerenciada](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) de prioridade mais alta que sua organização entrega, ou combina todas as fontes de administrador que entrega. Por padrão, Claude Code pega a fonte de prioridade mais alta que carrega uma [chave de política](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) e ignora o resto. Uma chave de política é qualquer chave de configurações diferente desta e `wslInheritsWindowsSettings`. Sob esse padrão, uma vez que configurações gerenciadas pelo servidor ou uma política MDM entreguem uma chave de política, um arquivo `managed-settings.json` contribui apenas com as [chaves que Claude Code lê de todas as fontes de administrador](https://code.claude.com/docs/pt/managed-settings.md#keys-read-from-every-admin-source). Com `"merge"`, todas as fontes de administrador que você entrega contribuem suas chaves para uma política combinada. Requer Claude Code v2.1.242 ou posterior.

Defina `"merge"` apenas onde todas as fontes [classificadas](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) abaixo da sua mais alta estão sob controle de um administrador, porque Claude Code então adiciona entradas de uma fonte inferior, como regras `permissions.allow`, à política.

* **Escopo**: [`Managed`](#scopes). Claude Code lê essa chave da fonte de prioridade mais alta que carrega esta chave ou uma chave de política, e ignora essa chave em todas as fontes classificadas mais baixo, então uma fonte inferior não pode optar por se combinar com a fonte acima dela. Nem o registro HKCU do Windows nem [configurações pai de um host de incorporação](https://code.claude.com/docs/pt/managed-settings.md#let-an-embedding-host-add-policy) participam da mesclagem.
* **Tipo**: string, um de:
  * `"first-wins"`: a fonte de prioridade mais alta que carrega uma chave de política fornece a política, e fontes inferiores contribuem apenas com as [chaves que Claude Code lê de todas as fontes de administrador](https://code.claude.com/docs/pt/managed-settings.md#keys-read-from-every-admin-source)
  * `"merge"`: todas as fontes de administrador que você entrega contribuem suas chaves, combinadas pelas regras abaixo
* **Padrão**: `"first-wins"`

Entregue a chave na fonte de prioridade mais alta que você implanta. Uma máquina que nunca recebe configurações gerenciadas pelo servidor precisa da chave em seu perfil MDM também, porque Claude Code lê a chave da fonte de prioridade mais alta que a carrega ou uma chave de política. Um arquivo `managed-settings.json` é a fonte de administrador classificada mais baixa, então `"merge"` definido lá não tem fonte abaixo dela para combinar. Em configurações gerenciadas pelo servidor, a chave se parece com isto:

```json theme={null}
{
  "managedSourcesBehavior": "merge"
}
```

Esta tabela mostra como Claude Code combina chaves sob `"merge"`. A linha de allowlists de restrição lista todas as chaves que cobre, e as outras linhas fornecem exemplos:

| Tipo de chave | Como Claude Code a combina | Chaves |
| :- | :- | :- |
| Listas | Combina entradas de todas as fontes | [`permissions.allow`](#permissions-allow), [`sandbox.network.allowedDomains`](#sandbox-network-alloweddomains) e outras chaves de lista |
| Bloqueios | Aplica o valor mais rigoroso que qualquer fonte define. Quando nenhuma fonte define um valor rigoroso, aplica um valor mais flexível apenas da fonte mais alta | [`allowManagedPermissionRulesOnly`](#allowmanagedpermissionrulesonly), [`permissions.disableBypassPermissionsMode`](#permissions-disablebypasspermissionsmode) e outros bloqueios booleanos ou enum |
| Listas de restrição | Pega a lista inteira da fonte mais alta que a define, sem adicionar entradas de fontes inferiores. Quando a fonte mais alta não define uma, pega inteira da próxima fonte abaixo | [`availableModels`](#availablemodels), [`allowedMcpServers`](#allowedmcpservers), [`allowedProviders`](#allowedproviders), [`strictKnownMarketplaces`](#strictknownmarketplaces), [`allowedChannelPlugins`](#allowedchannelplugins) e a cadeia [`fallbackModel`](#fallbackmodel) |
| Valores tomados inteiros | Pega o valor inteiro da fonte mais alta que o define, sem combinar entradas ou campos de fontes inferiores. Quando a fonte mais alta não o define, pega inteiro da próxima fonte abaixo | [`sandbox.credentials.awsPairs`](#sandbox-credentials-awspairs), [`sandbox.ripgrep`](#sandbox-ripgrep) |
| Servidores MCP fornecidos | Combina os nomes de servidor de todas as fontes. Quando duas fontes definem o mesmo nome, aplica a entrada inteira da fonte mais alta | [`managedMcpServers`](#managedmcpservers) |
| Lê apenas da fonte de prioridade mais alta | Lê a chave apenas da fonte de prioridade mais alta que carrega uma chave de política, então o valor de uma fonte inferior é ignorado mesmo quando a fonte mais alta não define nenhum | [`apiKeyHelper`](#apikeyhelper), [`awsAuthRefresh`](#awsauthrefresh), [`awsCredentialExport`](#awscredentialexport), [`gcpAuthRefresh`](#gcpauthrefresh), [`otelHeadersHelper`](#otelheadershelper), `proxyAuthHelper`, [`parentSettingsBehavior`](#parentsettingsbehavior), [`modelPicker`](#modelpicker), [`policyHelper`](#policyhelper), [`permissions.defaultMode`](#permissions-defaultmode), `customHeadersHelper`. A [nota de Escopo de `customHeadersHelper`](#customheadershelper) apresenta uma exceção para um comando definido na mesma fonte que `forceLoginGatewayUrl`. |
| `env` | [Mescla por variável em fontes de administrador](https://code.claude.com/docs/pt/managed-settings.md#keys-read-from-every-admin-source), sob ambos `"first-wins"` e `"merge"` | [`env`](#env) |
| Outras strings, números e booleanos | Pega o valor da fonte mais alta que o define | [`cleanupPeriodDays`](#cleanupperioddays), [`model`](#model) |

Pegar `sandbox.credentials.awsPairs` e `sandbox.ripgrep` inteiros requer Claude Code v2.1.257 ou posterior.

Algumas chaves adicionam uma condição que a tabela não mostra:

* **[`policyHelper`](#policyhelper)**: Claude Code a honra apenas quando a fonte mais alta que carrega uma chave de política é uma política MDM ou um arquivo de configurações gerenciadas, então sob configurações gerenciadas pelo servidor ela não se aplica.
* **[`modelOverrides`](#modeloverrides)**: emparelha com `availableModels`. Claude Code pega `modelOverrides` da fonte mais alta que a define, a menos que uma fonte mais alta defina `availableModels` sem `modelOverrides`. Nesse caso, ele ignora `modelOverrides` de todas as fontes.
* **[`forceLoginGatewayUrl`](#forcelogingatewayurl), [`gatewayInternalNetworks`](#gatewayinternalnetworks) e o valor `"gateway"` de [`forceLoginMethod`](#forceloginmethod)**: Claude Code nunca lê nenhum deles de configurações gerenciadas pelo servidor, então um valor lá não se aplica nem oculta um definido em uma política MDM ou arquivo de configurações gerenciadas. Entre as fontes de administrador na máquina, apenas a fonte classificada mais alta que carrega uma chave de política as fornece, independentemente de configurações gerenciadas pelo servidor também estarem presentes.
* **[`forceLoginOrgUUID`](#forceloginorguuid) e os valores `"claudeai"` e `"console"` de [`forceLoginMethod`](#forceloginmethod)**: consulte qual valor se aplica em [Qual fonte gerenciada fornece as chaves de login](https://code.claude.com/docs/pt/managed-settings.md#which-managed-source-supplies-login-keys) em vez de na tabela.
* **[`enforceAnthropicSignIn`](#enforceanthropicsignin), [`allowedAdminConsoleOrgUUIDs`](#allowedadminconsoleorguuids) e [`allowNestedModelAccessUnderForceLogin`](#allownestedmodelaccessunderforcelogin)**: a nota de Escopo de cada entrada diz quais fontes fornecem a chave.
* **[`allowedProviders`](#allowedproviders)**: após a regra da tabela, a lista da própria máquina ainda limita o resultado, conforme a nota de Escopo da entrada afirma.

Para confirmar quais fontes se combinaram em uma máquina, execute `/status` e [leia a linha `Setting sources`](https://code.claude.com/docs/pt/managed-settings#read-the-source-in-/status).

### `parentSettingsBehavior`

Escolha se Claude Code aplica configurações gerenciadas fornecidas por um processo host de incorporação, como o Agent SDK ou uma extensão IDE, quando um nível gerenciado implantado por administrador também está presente. Defina `"merge"` quando um host precisa passar suas próprias restrições para as sessões que inicia, por exemplo Claude Desktop entregando a allowlist de saída de um gateway.

* **Escopo**: [`Managed`](#scopes). Claude Code a lê da fonte gerenciada controlada por administrador de prioridade mais alta.
* **Tipo**: string, um de:
  * `"first-wins"`: Claude Code descarta as configurações fornecidas pelo host quando um nível gerenciado implantado por administrador está presente
  * `"merge"`: Claude Code aplica as configurações fornecidas pelo host sob o nível de administrador através de um filtro que mantém chaves restritivas. A menos que você [defina os bloqueios `allowManaged*Only`](https://code.claude.com/docs/pt/claude-apps-gateway#restrict-parent-settings), regras de permissão allow e allowlists de sandbox também passam
* **Padrão**: `"first-wins"`

```json managed-settings.json theme={null}
{
  "parentSettingsBehavior": "merge"
}
```

Esta chave não tem efeito quando nenhum nível gerenciado implantado por administrador existe: as configurações do host então se aplicam como o único nível gerenciado, ainda filtradas. Para os limites do filtro e como as fontes gerenciadas interagem, consulte [Configurações pai de hosts de incorporação](https://code.claude.com/docs/pt/managed-settings.md#parent-settings-from-embedding-hosts) e [Restringir configurações pai](https://code.claude.com/docs/pt/claude-apps-gateway#restrict-parent-settings).

### `policyHelper`

Execute um executável que você implanta que calcula configurações gerenciadas na inicialização, para que você possa derivar política da postura do dispositivo, identidade ou um serviço remoto em vez de um arquivo estático. Claude Code executa o auxiliar antes de aceitar o primeiro prompt e trata as configurações que emite como as configurações gerenciadas para a sessão.

* **Escopo**: [`Managed`](#scopes). Lida do plist macOS, do registro HKLM do Windows ou do arquivo de configurações gerenciadas. Claude Code lê a chave da fonte gerenciada de prioridade mais alta que carrega uma [chave de política](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) e executa o auxiliar apenas quando essa fonte é uma daquelas três; ele ignora a chave em configurações gerenciadas pelo servidor, no registro HKCU e em configurações pai fornecidas pelo host.
* **Tipo**: objeto com `path`, `timeoutMs` e `refreshIntervalMs`
* **Padrão**: não definido, então nenhum auxiliar é executado

Quando configurações gerenciadas pelo servidor entregam a política na inicialização, elas têm precedência sobre a fonte do auxiliar e o auxiliar não é executado.

Se uma busca de configurações posterior relatar que as configurações gerenciadas pelo servidor foram removidas, Claude Code executa o auxiliar nesse ponto em vez de aguardar a próxima inicialização. Sua saída governa o resto da sessão, e uma execução que falha encerra a sessão com a mesma mensagem que uma [execução de inicialização falhada](#helper-failures).

Este exemplo executa o auxiliar com um tempo limite de 5 segundos e o re-executa a cada cinco minutos:

```json managed-settings.json theme={null}
{
  "policyHelper": {
    "path": "/usr/local/bin/claude-policy",
    "timeoutMs": 5000,
    "refreshIntervalMs": 300000
  }
}
```

#### Escreva a saída do auxiliar

Claude Code executa o auxiliar sem argumentos, define `CLAUDE_CODE_VERSION` em seu ambiente e lê um envelope JSON de stdout, limitado a 1 MiB.

Coloque as configurações sob uma chave `managedSettings`. Um objeto de configurações simples sem chave `managedSettings` analisa com `managedSettings` indefinido e não aplica nada, e Claude Code não relata nenhum erro:

```json theme={null}
{
  "managedSettings": {
    "permissions": { "deny": ["Read(//etc/secrets/**)"] }
  }
}
```

Quando o auxiliar emite `managedSettings`, esse objeto se torna a fonte de configurações gerenciadas para a execução. Claude Code lê as [chaves entre fontes](https://code.claude.com/docs/pt/managed-settings.md#keys-read-from-every-admin-source) dele e não mescla [configurações pai](https://code.claude.com/docs/pt/managed-settings.md#parent-settings-from-embedding-hosts). Ele ignora as fontes MDM, arquivo e HKCU, exceto por chaves como estas:

* **[`forceRemoteSettingsRefresh`](#forceremotesettingsrefresh)**: a verificação de inicialização é executada antes do auxiliar e lê qualquer fonte de administrador
* **[`enforceAnthropicSignIn`](#enforceanthropicsignin)**: Claude Code a lê da política MDM ou do arquivo de configurações gerenciadas
* **[`inferenceIdpOidc`](#inferenceidpoidc)**: Claude Code a lê, junto com o endereço do gateway que a acompanha, da política MDM ou do arquivo de configurações gerenciadas que especifica o auxiliar

Um auxiliar que sai com `0` com um envelope que omite `managedSettings` não contribui com nenhuma configuração gerenciada, e as outras fontes se aplicam como usual.

#### Chaves que apenas o Claude Desktop usa

O Claude Desktop lê as chaves que apenas ele usa, como [`sshHostAllowlist`](#sshhostallowlist) e [`disableDesktopLocalSessions`](#disabledesktoplocalsessions), sem executar o auxiliar, então ele trata uma chave que apenas o auxiliar emite como não definida. Defina essas chaves na fonte em que o auxiliar é especificado, seja ela a política MDM ou o arquivo de configurações gerenciadas.

#### Falhas do auxiliar

Uma execução do auxiliar falha quando:

* `path` quebra as regras em [`policyHelper.path`](#policyhelper-path).
* Nenhum arquivo regular está em `path`. Claude Code verifica o arquivo antes de iniciar o auxiliar, dentro do mesmo orçamento `timeoutMs`, então uma montagem de rede sem resposta pode causar a falha da execução.
* O auxiliar sai com não-zero, ainda está em execução quando `timeoutMs` decorre ou não inicia, por exemplo porque não é executável.
* O auxiliar escreve mais de 1 MiB para stdout ou stderr.
* stdout não é um único objeto JSON, ou seu `managedSettings` tem uma [violação de esquema que Claude Code não pode reparar](https://code.claude.com/docs/pt/managed-settings.md#find-entries-claude-code-dropped).

Quando a execução de inicialização falha, Claude Code imprime o motivo e se recusa a iniciar. Após uma saída com não-zero, o motivo inclui stderr do auxiliar, ou seu stdout quando stderr está vazio. Após um tempo limite, o motivo nomeia o limite `timeoutMs` e não inclui nenhuma saída do auxiliar. A recusa cobre sessões interativas, `claude -p`, sessões do Agent SDK, [sessões em segundo plano](https://code.claude.com/docs/pt/agent-view.md) e a maioria dos subcomandos.

A recusa é deliberada, então um auxiliar que precisa de resiliência de interrupção deve servir de seu próprio cache e sair com `0`.

Quando uma atualização em segundo plano falha, Claude Code mantém a última política bem-sucedida em vigor, e `/status` mostra a atualização falhada com seu motivo até que uma atualização tenha sucesso. Cada atualização é executada sob o mesmo `timeoutMs` e regras de falha que a execução de inicialização.

Com `--debug`, Claude Code escreve stderr do auxiliar de cada execução para o [log de depuração](https://code.claude.com/docs/pt/debug-your-config.md).

Claude Code relata um valor `policyHelper` inválido como uma [entrada descartada](https://code.claude.com/docs/pt/managed-settings.md#find-entries-claude-code-dropped) e inicia a sessão nas configurações gerenciadas restantes sem executar um auxiliar. Valores inválidos incluem uma string de caminho simples e um `timeoutMs` abaixo de [seu mínimo](#policyhelper-timeoutms).

Para desativar um auxiliar, remova a chave da fonte que a define.

### `policyHelper.path`

Nomeie o executável do auxiliar que Claude Code executa. Para o que acontece quando o caminho quebra as regras abaixo, consulte [Falhas do auxiliar](#helper-failures).

* **Escopo**: [`Managed`](#scopes). Lida do plist macOS, do registro HKLM do Windows ou do arquivo de configurações gerenciadas, onde [`policyHelper`](#policyhelper) é lido.
* **Tipo**: string, um caminho absoluto em forma normalizada, sem segmentos `.` ou `..`; no Windows, um caminho de letra de unidade ou UNC que termina em `.exe`
* **Padrão**: nenhum; obrigatório quando `policyHelper` está definido

```json managed-settings.json theme={null}
{
  "policyHelper": {
    "path": "/usr/local/bin/claude-policy"
  }
}
```

### `policyHelper.timeoutMs`

Defina quanto tempo Claude Code aguarda o auxiliar antes de tratar a execução como falhada. Uma execução com tempo limite falha da mesma forma que uma saída com não-zero, então na inicialização Claude Code se recusa a iniciar.

* **Escopo**: [`Managed`](#scopes). Lida do plist macOS, do registro HKLM do Windows ou do arquivo de configurações gerenciadas, onde [`policyHelper`](#policyhelper) é lido.
* **Tipo**: inteiro, milissegundos, mínimo `1000`
* **Padrão**: `10000`

```json managed-settings.json theme={null}
{
  "policyHelper": {
    "path": "/usr/local/bin/claude-policy",
    "timeoutMs": 5000
  }
}
```

### `policyHelper.refreshIntervalMs`

Faça Claude Code re-executar o auxiliar em segundo plano em um intervalo para que mudanças de política alcancem uma sessão em execução. Quando uma atualização tem sucesso, sua saída substitui as configurações gerenciadas anteriores sem uma reinicialização; quando uma atualização falha, Claude Code mantém a política que já tem.

* **Escopo**: [`Managed`](#scopes). Lida do plist macOS, do registro HKLM do Windows ou do arquivo de configurações gerenciadas, onde [`policyHelper`](#policyhelper) é lido.
* **Tipo**: inteiro, milissegundos: `0` para desabilitar atualização, caso contrário pelo menos `60000`
* **Padrão**: não definido, então Claude Code executa o auxiliar uma vez na inicialização

Este exemplo re-executa o auxiliar a cada cinco minutos:

```json managed-settings.json theme={null}
{
  "policyHelper": {
    "path": "/usr/local/bin/claude-policy",
    "refreshIntervalMs": 300000
  }
}
```

### `wslInheritsWindowsSettings`

Faça Claude Code no WSL ler configurações gerenciadas da cadeia de política do Windows, com HKLM e o arquivo de configurações gerenciadas do Windows tendo prioridade sobre `/etc/claude-code` e HKCU abaixo. Enquanto a cadeia está ativada, Claude Code lê `/etc/claude-code` apenas quando [nenhum documento de administrador do Windows está presente](https://code.claude.com/docs/pt/managed-settings.md#present-admin-documents) no valor de registro HKLM ou na pasta `C:\Program Files\ClaudeCode\`. Defina-o para estender a política que você já implanta no Windows para sessões WSL na mesma máquina, para que sigam as mesmas regras que sessões de host. Claude Code a honra apenas quando definida na chave de registro HKLM ou em um arquivo de configurações gerenciadas ou drop-in sob `C:\Program Files\ClaudeCode\`, ambos exigindo administrador do Windows para escrever.

* **Escopo**: [`Managed`](#scopes). Em uma fonte do Windows controlada por administrador.
* **Tipo**: Booleano
  * `true`: Claude Code no WSL lê configurações gerenciadas da cadeia de política do Windows e lê `/etc/claude-code` apenas quando nenhum documento de administrador do Windows está presente
  * `false`: WSL lê apenas `/etc/claude-code`
* **Padrão**: `false`, então WSL lê apenas `/etc/claude-code`

```json managed-settings.json theme={null}
{
  "wslInheritsWindowsSettings": true
}
```

Depois que uma fonte de administrador ativa a cadeia, a política HKCU se une a ela no WSL apenas quando HKCU também define a chave como `true`. Uma fonte do Windows que contém apenas essa chave, definida como `true` ou `false`, não conta como uma fonte de política, então uma fonte de prioridade mais baixa ainda fornece a política. Esta chave não tem efeito no Windows nativo.

O Claude Code lê `true` e `false` com ou sem aspas e lê `null` como remoção da chave. Requer Claude Code v2.1.282 ou posterior. Nessas versões, o Claude Code também ignora `/etc/claude-code` nestes casos:

* **Uma fonte do Windows controlada pelo administrador define esta chave com um valor diferente de `true`, `false` ou `null`**: ela conta como um [documento de administrador presente](https://code.claude.com/docs/pt/managed-settings.md#present-admin-documents) com a cadeia ativada. O Claude Code também ignora HKCU, e um aviso na inicialização nomeia a chave.
* **Um arquivo de configurações gerenciadas em `C:\Program Files\ClaudeCode\` existe, mas não pode ser lido, ou o valor HKLM é grande demais para ser lido**: a omissão se aplica com a cadeia ativada ou desativada.

## Configurações globais

Salve essas chaves em `~/.claude.json`, não em um arquivo de configurações. Claude Code as ignora em qualquer outro lugar. Claude Code e `/config` escrevem a maioria delas para você, e você também pode editá-las manualmente.

### `autoConnectIde`

Conecta-se automaticamente a um IDE em execução quando você inicia o Claude Code a partir de um terminal externo. Aparece no `/config` como **Auto-connect to IDE (external terminal)** quando você executa o Claude Code fora de um terminal do VS Code ou JetBrains.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code se conecta a um IDE em execução automaticamente quando você o inicia a partir de um terminal externo
  * `false`: Claude Code não se conecta automaticamente a partir de um terminal externo; dentro de um terminal VS Code ou JetBrains, ou com `--ide`, ele ainda se conecta
* **Padrão**: `false`
* **Substituições por sessão**: [`CLAUDE_CODE_AUTO_CONNECT_IDE`](https://code.claude.com/docs/pt/env-vars) tem precedência sobre essa chave para uma sessão, em qualquer direção

```json ~/.claude.json theme={null}
{
  "autoConnectIde": true
}
```

Claude Code ignora essa chave em `settings.json`.

### `autoInstallIdeExtension`

Permita que [`/ide`](https://code.claude.com/docs/pt/commands#all-commands) instale a extensão Claude Code IDE em um VS Code, Cursor ou Devin Desktop em execução quando você executa o comando a partir de um terminal externo. Claude Code não instala nem atualiza a extensão quando você inicia `claude`. Antes da v2.1.318, Claude Code instala ou atualiza a extensão quando você inicia `claude` no terminal de um desses editores, a menos que essa chave seja `false`.

Aparece no `/config` como **Auto-install IDE extension** quando você executa o Claude Code dentro de um terminal do VS Code ou JetBrains.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: `/ide` instala a extensão
  * `false`: `/ide` não instala a extensão
* **Padrão**: `true`
* **Substituições por sessão**: [`CLAUDE_CODE_IDE_SKIP_AUTO_INSTALL`](https://code.claude.com/docs/pt/env-vars) definido como `1` pula a instalação para uma sessão mesmo quando essa chave é `true`

```json ~/.claude.json theme={null}
{
  "autoInstallIdeExtension": false
}
```

Claude Code ignora essa chave em `settings.json`.

### `claudeInChromeDefaultEnabled`

Inicie cada sessão CLI interativa com [integração Chrome](https://code.claude.com/docs/pt/chrome.md) ativada, sem passar `--chrome` cada vez. Se você executar [`claude remote-control`](https://code.claude.com/docs/pt/remote-control#start-a-remote-control-session), uma sessão que ele inicia para um de seus threads de [projeto](https://code.claude.com/docs/pt/claude-projects.md) segue essa chave também, exceto no modo `bypassPermissions`. Com Claude Code v2.1.287 ou posterior, essa chave também se aplica a sessões na [extensão VS Code](https://code.claude.com/docs/pt/vs-code-guide.md#automate-browser-tasks-with-chrome): consulte [Habilitar Chrome por padrão](https://code.claude.com/docs/pt/chrome.md#enable-chrome-by-default).

Você define esta chave quando ativa o Chrome por padrão a partir do `/chrome` ou responde à [caixa de diálogo "Claude in Chrome extension detected"](https://code.claude.com/docs/pt/chrome.md#answer-the-startup-dialog). Aparece no `/config` como **Claude in Chrome enabled by default**.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code ativa a integração Chrome quando uma sessão CLI interativa inicia, como faz quando você passa `--chrome`. Na extensão VS Code, as sessões se conectam ao navegador assim que iniciam
  * `false`: sessões CLI interativas iniciam com integração Chrome desativada, e Claude Code para de [oferecer configurá-la](https://code.claude.com/docs/pt/chrome.md#install-the-extension-when-claude-asks). Passe `--chrome` para ativá-la para uma sessão interativa. Na extensão VS Code, uma sessão se conecta quando você digita `@browser`, como quando a chave não está definida
* **Padrão**: não definido, então a integração Chrome está desativada e Claude Code ainda pode oferecer configurá-la
* **Substituições por sessão**: `--chrome` e [`--no-chrome`](https://code.claude.com/docs/pt/cli-reference#cli-flags) têm precedência sobre essa chave para uma sessão interativa

```json ~/.claude.json theme={null}
{
  "claudeInChromeDefaultEnabled": true
}
```

Claude Code ignora essa chave em `settings.json`.

### `copyFullResponse`

Faz com que o [`/copy`](https://code.claude.com/docs/pt/commands#all-commands) copie a resposta completa todas as vezes, sem mostrar o seletor. Selecionar **Always copy full response** nesse seletor define esta chave como `true`. Aparece no `/config` como **Skip the /copy picker**.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: `/copy` copia a resposta completa sem mostrar o seletor
  * `false`: quando a resposta contém blocos de código ou citações em bloco, `/copy` mostra um seletor onde você escolhe um bloco ou a resposta completa
* **Padrão**: `false`

```json ~/.claude.json theme={null}
{
  "copyFullResponse": true
}
```

Claude Code ignora essa chave em `settings.json`.

### `copyOnSelect`

Copie texto para sua área de transferência automaticamente quando você terminar de selecioná-lo com o mouse em [renderização em tela cheia](https://code.claude.com/docs/pt/fullscreen.md#use-the-mouse) ou [visualização de agente](https://code.claude.com/docs/pt/agent-view.md). Aparece em `/config` como **Copy on select** enquanto a renderização em tela cheia está ativada.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: Claude Code copia texto para sua área de transferência quando você termina de selecioná-lo
  * `false`: selecionar texto deixa sua área de transferência inalterada, e você [copia a seleção com um atalho de teclado](https://code.claude.com/docs/pt/fullscreen.md#use-the-mouse) em vez disso
* **Padrão**: `true`

```json ~/.claude.json theme={null}
{
  "copyOnSelect": false
}
```

Claude Code ignora essa chave em `settings.json`.

### `defaultToAgentsView`

Abre a [visualização de agentes](https://code.claude.com/docs/pt/agent-view.md) em vez de uma nova conversa quando você executa `claude` sem argumentos. Aparece no `/config` como **Open agents view by default**, a menos que a visualização de agentes esteja [desativada](#disableagentview).

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: `claude` sem argumentos abre a visualização de agente, a menos que a visualização de agente esteja [desativada](#disableagentview)
  * `false`: `claude` sem argumentos inicia uma nova conversa
* **Padrão**: `false`

```json ~/.claude.json theme={null}
{
  "defaultToAgentsView": true
}
```

Claude Code ignora essa chave em `settings.json`.

### `diffTool`

Escolha onde Claude Code mostra o diff de uma mudança `Edit` ou `Write` que ele pede para você aprovar quando um IDE [VS Code](https://code.claude.com/docs/pt/vs-code.md) ou [JetBrains](https://code.claude.com/docs/pt/jetbrains.md#features) está conectado. Aparece em `/config` como **Diff tool** apenas enquanto Claude Code está conectado a um IDE VS Code ou JetBrains.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: string, um de:
  * `"auto"`: Claude Code abre um diff que aguarda sua aprovação no visualizador de diff de um IDE VS Code ou JetBrains conectado
  * `"terminal"`: Claude Code mantém o diff no terminal
* **Padrão**: `"auto"`

```json ~/.claude.json theme={null}
{
  "diffTool": "terminal"
}
```

Claude Code ignora essa chave em `settings.json`.

### `externalEditorContext`

Quando você pressiona `Ctrl+G`, o Claude Code abre o prompt que você está digitando no seu [editor externo](https://code.claude.com/docs/pt/interactive-mode.md#general-controls). Com esta chave ativada, o buffer do editor começa com a resposta anterior do Claude como linhas de comentário `#`, para que você possa lê-la enquanto escreve, e o Claude Code remove essas linhas quando você salva. Aparece no `/config` como **Show last response in external editor**.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: o buffer do editor começa com a resposta anterior de Claude como linhas de comentário `#`, que Claude Code remove quando você salva
  * `false`: o buffer do editor abre apenas com seu prompt
* **Padrão**: `false`

```json ~/.claude.json theme={null}
{
  "externalEditorContext": true
}
```

Com ela ativada, o buffer que Claude Code abre se parece com isto, e apenas o texto abaixo da linha marcadora é enviado como seu prompt:

```text theme={null}
# ─── Claude's last response (for reference; removed on save) ───
# Adicionei o loop de nova tentativa a fetchUser em src/api.ts e um teste
# para o caso de timeout. Quer que eu conecte a mesma nova tentativa em
# fetchOrders?
# ─── Write your reply below this line ──────────────────────────

Sim, e limite a três tentativas.
```

Claude Code mantém as últimas 50 linhas da resposta e marca o corte com `# … (earlier output truncated)`.

Claude Code ignora essa chave em `settings.json`.

### `leftArrowOpensAgents`

Pressione `←` em um prompt vazio para [colocar a sessão em segundo plano e abrir a visualização de agentes](https://code.claude.com/docs/pt/agent-view.md#switch-sessions-without-leaving-the-terminal). Defina esta chave como `false` para desativar o atalho. Aparece no `/config` como **← opens agents** quando a visualização de agentes está disponível.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: pressionar `←` em um prompt vazio em uma sessão que você iniciou no terminal a coloca em segundo plano e abre a visualização de agente
  * `false`: Claude Code desativa o atalho; em uma sessão que você [anexou a partir da visualização de agente](https://code.claude.com/docs/pt/agent-view.md#attach-to-a-session), `←` em um prompt vazio ainda desanexa
* **Padrão**: `true`

```json ~/.claude.json theme={null}
{
  "leftArrowOpensAgents": false
}
```

Claude Code ignora essa chave em `settings.json`.

### `permissionExplainerEnabled`

> [!WARNING]
>
> Removido na v2.1.257, junto com a explicação do comando `Ctrl+E` nos prompts de permissão Bash e PowerShell. Defini-lo não tem efeito nas versões atuais.

Até v2.1.256, você poderia pressionar `Ctrl+E` em um prompt de permissão Bash ou PowerShell para ver uma explicação gerada pelo modelo do comando, e definir essa chave como `false` para desativar esse atalho.

* **Escopo**: [`Global config`](#scopes). Na v2.1.256 e anteriores.
* **Tipo**: Booleano
* **Padrão**: `true`

### `prStatusFooterEnabled`

Mostra um selo no rodapé do prompt para o pull request ou merge request aberto do branch atual, com um sublinhado colorido que indica o seu [status](https://code.claude.com/docs/pt/interactive-mode.md#pr-review-status). Aparece no `/config` como **Show PR status footer**.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: o rodapé mostra o badge sob as condições em [Status de revisão de PR](https://code.claude.com/docs/pt/interactive-mode.md#pr-review-status)
  * `false`: Claude Code pula a verificação de pull request e merge request do rodapé e não mostra esse badge. Uma sessão que você [anexou a partir da visualização de agente](https://code.claude.com/docs/pt/agent-view.md#attach-to-a-session) ainda pode mostrar um link simples para um pull request [vinculado a ela](https://code.claude.com/docs/pt/agent-view.md#pull-request-status)
* **Padrão**: `true`

```json ~/.claude.json theme={null}
{
  "prStatusFooterEnabled": false
}
```

Claude Code ignora essa chave em `settings.json`.

### `showNotificationPreviews`

Escolha se as [notificações da área de trabalho do seu terminal](https://code.claude.com/docs/pt/terminal-config.md#get-a-terminal-bell-or-notification) mostram uma prévia da conversa. As prévias estão sendo liberadas gradualmente. Quando a liberação chegar até você, o `/config` lista a linha **Show previews in local notifications**. Requer Claude Code v2.1.348 ou posterior.

* **Escopo**: [`Global config`](#scopes)
* **Tipo**: Booleano
  * `true`: uma notificação pode mostrar o nome da sessão e o início da resposta ou pergunta do Claude
  * `false`: uma notificação mostra uma mensagem genérica, como `Claude is waiting for your input`
* **Padrão**: `true`

```json ~/.claude.json theme={null}
{
  "showNotificationPreviews": false
}
```

Claude Code ignora essa chave em `settings.json`.

### `teammateDefaultModel`

> [!WARNING]
>
> Removido na v2.1.234, junto com sua linha `/config` **Default teammate model**. Defini-lo não tem efeito nas versões atuais.

Até v2.1.233, você definia essa chave para o modelo dos colegas de equipe da [equipe de agentes](https://code.claude.com/docs/pt/agent-teams.md#specify-teammates-and-models) para os quais seu prompt não indicou um modelo: um alias como `"sonnet"`, ou `null` para seguir o modelo do líder. Para o modelo que Claude Code escolhe para esses colegas de equipe agora, veja [especificar colegas de equipe e modelos](https://code.claude.com/docs/pt/agent-teams.md#specify-teammates-and-models).

* **Escopo**: [`Global config`](#scopes). Na v2.1.233 e anteriores.
* **Tipo**: string, um alias de modelo ou ID de modelo completo, ou `null`
* **Padrão**: não definido

## Veja também

* [Configurar permissões](https://code.claude.com/docs/pt/permissions.md): sintaxe de regras, modos de permissão e confiança do workspace
* [Variáveis de ambiente](https://code.claude.com/docs/pt/env-vars.md): variáveis que controlam o Claude Code
* [Ferramentas disponíveis para Claude](https://code.claude.com/docs/pt/tools-reference.md): as ferramentas integradas e como cada uma se comporta
* [Arquivos de configuração de exemplo](https://code.claude.com/docs/pt/settings-example.md): um arquivo pessoal, um arquivo de equipe e um arquivo gerenciado de uma organização
* [Configurar Claude Code para sua organização](https://code.claude.com/docs/pt/admin-setup.md): como as organizações decidem o que impor
* [Implantar configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md): mecanismos de entrega, precedência dentro da camada gerenciada e entradas inválidas em configurações gerenciadas
* [Depurar sua configuração](https://code.claude.com/docs/pt/debug-your-config.md): encontre arquivos de configuração inválidos com o comando `claude doctor`
