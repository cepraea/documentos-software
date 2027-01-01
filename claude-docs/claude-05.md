---
id:
tipo: "Claude Code no Vs Code"
capitulo: "05"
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

# Visão geral de plugins

> Entenda o que é um plugin Claude Code, quando você precisa de um em vez de uma skill ou servidor MCP independente, e qual página ler para instalar ou criar um.

Um plugin Claude Code é um diretório de skills, agentes, hooks, servidores MCP ou outros componentes que Claude Code instala e carrega como uma unidade. A maioria dos plugins vem de um marketplace, que é um catálogo que lista plugins e onde buscar cada um. Você também pode carregar um plugin de uma pasta que alguém lhe dá, ou [criar o seu próprio](https://code.claude.com/docs/pt/plugins/create.md).

> [!NOTE]
>
> Estes casos são abordados em outras páginas:
>
> * **Você usa claude.ai chat ou Cowork e não Claude Code**: veja [Plugins no claude.ai e no Cowork](https://claude.com/docs/plugins/overview)
> * **Você criou um servidor MCP e quer que esteja no diretório da Anthropic**: veja [Publicar no diretório](https://claude.com/docs/directory/publish)
> * **Você quer Claude Code dentro do VS Code ou de um IDE JetBrains**: isso é a extensão do VS Code ou o plugin JetBrains, não um plugin Claude Code. Veja [Usar Claude Code no VS Code](https://code.claude.com/docs/pt/vs-code.md) ou [IDEs JetBrains](https://code.claude.com/docs/pt/jetbrains.md)

Para experimentar um plugin agora, execute `/plugin` em uma sessão de terminal Claude Code e instale um na aba **Discover**, que lista os plugins dos seus marketplaces. De lá:

* [Instalar e gerenciar plugins](https://code.claude.com/docs/pt/plugins/install.md): as etapas completas de instalação, escopos e outras superfícies
* [Criar um plugin](https://code.claude.com/docs/pt/plugins/create.md): crie o seu próprio
* [Decida se você precisa de um plugin](#decide-whether-you-need-a-plugin): se um plugin é a ferramenta certa para o que você quer

## Entenda o que é um plugin

Um plugin é um diretório de componentes, geralmente com um manifesto. O manifesto, um arquivo JSON em `.claude-plugin/plugin.json`, dá ao plugin seu nome e pode adicionar uma versão, uma descrição e outros [metadados](https://code.claude.com/docs/pt/plugins/manifest-reference.md). Os componentes são o que o plugin adiciona ao Claude Code, como:

* [**Skills**](https://code.claude.com/docs/pt/plugins/components.md#skills): instruções `SKILL.md` que Claude carrega quando relevante, e que você também pode executar como um comando
* [**Agentes**](https://code.claude.com/docs/pt/plugins/components.md#agents): definições de subagentes aos quais Claude pode delegar tarefas
* [**Hooks**](https://code.claude.com/docs/pt/plugins/components.md#hooks): comandos que Claude Code executa em pontos do seu ciclo de vida, como após cada edição
* [**Um módulo de hooks**](https://code.claude.com/docs/pt/plugins/mods/overview.md): hooks escritos como funções JavaScript, que também podem desenhar painéis e adicionar comandos. Um plugin que tem um é chamado de mod. Alguns mods são [integrados ao Claude Code](https://code.claude.com/docs/pt/plugins/mods/overview.md#mods-built-into-claude-code).
* [**Servidores MCP**](https://code.claude.com/docs/pt/plugins/components.md#mcp-servers): servidores de ferramentas aos quais Claude Code se conecta enquanto o plugin está ativado

Este diagrama mostra um plugin chamado `my-plugin` que contém uma skill, um agente, hooks e um servidor MCP, e o que você obtém de cada arquivo depois que o plugin é carregado.

![Diagrama em duas colunas unidas por cinco setas retas. À esquerda, o diretório de um plugin chamado my-plugin, contendo um manifesto em .claude-plugin/plugin.json, skills/review/SKILL.md, agents/reviewer.md, hooks/hooks.json, .mcp.json e outros componentes. À direita, o que cada arquivo oferece em sua sessão: o manifesto define o nome do plugin, my-plugin; a skill é executada como /my-plugin:review; o arquivo do agente é um subagente que Claude pode delegar; o arquivo de hooks contém hooks que são executados em eventos do ciclo de vida; e .mcp.json adiciona um servidor MCP que oferece ferramentas a Claude.](https://mintcdn.com/claude-code/YB7cfQ3GGHWloF2k/images/plugin-directory.svg?fit=max\&auto=format\&n=YB7cfQ3GGHWloF2k\&q=85\&s=bc814b36681b2e30bd04f688add9b56a)

Para os tipos de componentes que um plugin pode conter, com um exemplo de cada, consulte [Componentes de plugin](https://code.claude.com/docs/pt/plugins/components.md). Para ver onde cada peça está localizada no diretório de um plugin, use o [explorador de plugins](https://code.claude.com/docs/pt/plugins/components.md#explore-the-plugin-directory) nessa página.

### Decida se você precisa de um plugin

Skills, subagentes, hooks e servidores MCP funcionam por conta própria, sem um plugin. Uma skill que você salva em `~/.claude/skills/`, por exemplo, está disponível em cada projeto em sua máquina. Para configurar uma por conta própria, veja [Skills](https://code.claude.com/docs/pt/skills.md), [Subagentes](https://code.claude.com/docs/pt/sub-agents.md), [Hooks](https://code.claude.com/docs/pt/hooks-guide.md) ou [MCP](https://code.claude.com/docs/pt/mcp.md).

Use um plugin quando você quer várias skills, subagentes, hooks ou servidores MCP empacotados como uma unidade. Instale um para obter uma configuração que outra pessoa construiu, com um comando e atualizações de seu marketplace. Crie um para compartilhar sua própria configuração, instalá-lo em muitos projetos ou publicar versões lançadas.

### O que um plugin ativado adiciona às suas sessões

Um plugin ativado faz parte de cada sessão, não apenas das sessões onde você o usa. Isso tem algumas consequências que vale a pena saber antes de instalar um:

* **Contexto e uso**: para cada skill, agente e comando que [Claude pode invocar por conta própria](https://code.claude.com/docs/pt/skills.md#control-who-invokes-a-skill), o nome e a descrição estão no contexto de Claude a cada turno para que Claude saiba que existe. Esses tokens contam para seu uso e deixam menos espaço na [janela de contexto](https://code.claude.com/docs/pt/context-window.md) mesmo em sessões onde nada do plugin é executado. O texto completo de uma skill ou agente é carregado apenas quando é usado. O que os servidores MCP do plugin adicionam por turno segue [MCP tool search](https://code.claude.com/docs/pt/mcp.md#scale-with-mcp-tool-search).
* **Processos**: servidores MCP que o plugin define são executados junto com cada sessão onde está ativado, e seus hooks disparam em seus eventos.
* **Permissões**: o que o plugin executa, ele executa como você. Veja [Segurança e confiança de plugins](https://code.claude.com/docs/pt/plugins/security.md) para o que revisar primeiro.

Você pode verificar a pegada de um plugin em cada estágio:

* **Antes de instalar**: abra o plugin na aba **Marketplaces** em `/plugin`. Plugins no marketplace oficial da Anthropic mostram uma estimativa de **Context cost** lá.
* **Depois de instalar**: [Medir o que um plugin custa](https://code.claude.com/docs/pt/plugins/measure.md#measure-what-a-plugin-costs) mostra como ler a pegada de um plugin, e o grupo **Not used recently** da aba **Installed** lista plugins que você poderia desativar.
* **Para parar sem desinstalar**: desative o plugin com `/plugin` ou, em seu shell, `claude plugin disable`. Veja [Gerenciar plugins instalados](https://code.claude.com/docs/pt/plugins/install.md#manage-installed-plugins).

## Obtenha plugins de um marketplace

Um marketplace é um repositório ou diretório com um arquivo `.claude-plugin/marketplace.json` que lista plugins e onde buscar cada um. É um catálogo, não uma loja hospedada. Você adiciona um marketplace uma vez, depois instala plugins dele por nome, como `commit-commands@claude-plugins-official`.

> [!NOTE]
>
> Um marketplace de plugin não é [Claude Marketplace](https://claude.com/marketplace). Claude Marketplace é o site em claude.com/marketplace onde você navega por plugins, conectores, produtos de parceiros e parceiros de serviço. Não é um marketplace que você adiciona com `/plugin marketplace add`.

Claude Code adiciona o marketplace oficial da Anthropic na primeira vez que você inicia uma sessão de terminal interativa, a menos que uma [política gerenciada](https://code.claude.com/docs/pt/plugins/org.md#allow-the-official-marketplace-and-your-own) o bloqueie. Para marketplaces temáticos e descontinuados, consulte [Marketplaces da Anthropic](https://code.claude.com/docs/pt/plugins/anthropic-marketplaces.md). Para ver o que o oficial lista, abra a aba **Discover** de `/plugin` em uma sessão ou navegue por [Claude Marketplace](https://claude.com/marketplace/plugins).

Este diagrama mostra o caminho de um marketplace para sua sessão. Um marketplace lista um plugin, você instala esse plugin, e Claude Code carrega seus componentes.

![Diagrama do caminho do marketplace em três caixas, da esquerda para a direita. Um marketplace, um catálogo de plugins, lista um plugin. O plugin é um diretório instalado como uma unidade, contendo skills, agentes, hooks, servidores MCP e outros componentes. Você instala o plugin no Claude Code, que carrega seus componentes.](https://mintcdn.com/claude-code/YB7cfQ3GGHWloF2k/images/plugins-model.svg?fit=max\&auto=format\&n=YB7cfQ3GGHWloF2k\&q=85\&s=252cfa8905b2de3328e46c8b99163e7d)

[Instalar e gerenciar plugins](https://code.claude.com/docs/pt/plugins/install.md#install-a-plugin) tem as etapas de instalação para cada lugar onde você executa Claude Code. Enquanto você está desenvolvendo um plugin, carregue-o diretamente de sua pasta com `--plugin-dir`, como [Desenvolver sem um marketplace](https://code.claude.com/docs/pt/plugins/create.md#develop-without-a-marketplace) mostra.

### Disponibilize um plugin instalado em sua sessão

Antes de um plugin que você instalou oferecer uma skill que você pode executar, ele tem que estar presente em cada uma dessas camadas:

* **Settings**: suas configurações listam os marketplaces que você adicionou e os plugins que estão ativados.
* **Disk**: `~/.claude/plugins/` contém o que Claude Code buscou e instalou.
* **Session**: plugins são carregados na inicialização, ou quando você [recarrega plugins](https://code.claude.com/docs/pt/plugins/loading.md#check-which-stage-a-plugin-reached).

Leia [Referência de carregamento de plugins](https://code.claude.com/docs/pt/plugins/loading.md) para as regras em cada camada, incluindo qual arquivo de configurações tem precedência e onde os arquivos estão no disco.

## Diferencie os marketplaces da Anthropic dos de terceiros

O nome de um marketplace o coloca em um de três níveis. Claude Code aceita os nomes oficiais e comunitários para marketplaces originários de repositórios `github.com/anthropics/`:

* **Official**: marketplaces com um dos [nomes de marketplace oficiais](https://code.claude.com/docs/pt/plugins/security.md#official-marketplace-names) da Anthropic, incluindo `claude-plugins-official` e `claude-code-plugins`.
* **Community**: marketplaces com um dos nomes comunitários da Anthropic, como `claude-community`. [Identificar os marketplaces da Anthropic pelo nome](https://code.claude.com/docs/pt/plugins/security.md#marketplace-tiers) os lista.
* **Third-party**: todos os outros marketplaces. Um marketplace que seu colega de trabalho ou sua organização publica é de terceiros.

Qualquer que seja o nível, um plugin que você instala pode executar código com seus privilégios de usuário. Leia [Segurança e confiança de plugins](https://code.claude.com/docs/pt/plugins/security.md) para como revisar um plugin antes de instalá-lo.

Através de [configurações gerenciadas](https://code.claude.com/docs/pt/settings.md#settings-files), uma organização pode colocar na lista de permissões ou bloquear marketplaces, forçar a instalação de plugins e desativar o carregamento apenas de sessão. Leia [Gerenciar plugins para sua organização](https://code.claude.com/docs/pt/plugins/org.md) para esses controles.

## Entenda os escopos de instalação

Você pode ativar um plugin para si mesmo, para todos em um repositório ou para si mesmo em um repositório:

* **User scope**: ativado para você em cada projeto neste computador
* **Project scope**: ativado para todos que trabalham neste repositório, através do `.claude/settings.json` com commit. Cada colaborador ainda [instala em sua própria máquina](https://code.claude.com/docs/pt/plugins/loading.md#enabled-in-project-settings-but-not-installed)
* **Local scope**: ativado para você apenas neste repositório

Um plugin que você instala no escopo do usuário no terminal, nas sessões locais do aplicativo desktop ou na extensão VS Code está disponível nos outros dois naquele computador, porque todos os três leem os mesmos arquivos de configurações. Veja [Escolha um escopo de instalação](https://code.claude.com/docs/pt/plugins/install.md#choose-an-install-scope) para como escolher um.

Uma sessão em nuvem, incluindo uma no navegador em claude.ai/code, não carrega os plugins das suas configurações locais. Para etapas de instalação no terminal, VS Code e aplicativo desktop, e para o que uma sessão em nuvem carrega, veja [Instalar um plugin](https://code.claude.com/docs/pt/plugins/install.md#install-a-plugin).

> [!NOTE]
>
> O mesmo formato de plugin também instala no claude.ai e no Cowork, onde um conjunto diferente de componentes é carregado. Para essas superfícies, veja [Plugins on claude.ai and in Cowork](https://claude.com/docs/plugins/overview) em claude.com e sua [tabela de suporte de componentes](https://claude.com/docs/plugins/platform-support#compare-component-support-by-app).

## Próximas etapas

Comece [instalando um plugin](https://code.claude.com/docs/pt/plugins/install.md) do marketplace oficial da Anthropic, que Claude Code adiciona na primeira vez que você inicia uma sessão de terminal interativa. Para ver o que está disponível, execute `/plugin` em uma sessão de terminal ou navegue por [Claude Marketplace](https://claude.com/marketplace/plugins) na web.

Para construir o seu próprio, [Criar um plugin](https://code.claude.com/docs/pt/plugins/create.md) começa com um diretório vazio e termina com um plugin funcionando.

Uma vez que você tenha instalado ou construído um plugin, essas páginas cobrem o que vem a seguir:

* **Compartilhe o que você construiu**: [Publicar e distribuir um plugin](https://code.claude.com/docs/pt/plugins/publish.md), através do seu próprio marketplace ou [do diretório da Anthropic](https://code.claude.com/docs/pt/plugins/publish.md#submit-to-anthropics-directory)
* **Verifique se funciona e é usado**: [Testar plugins com evals](https://code.claude.com/docs/pt/plugin-evals.md) e [Medir custo e uso do plugin](https://code.claude.com/docs/pt/plugins/measure.md)
* **Execute um marketplace**: [Criar um marketplace](https://code.claude.com/docs/pt/plugins/create-marketplace.md), depois [Hospedar e manter um marketplace](https://code.claude.com/docs/pt/plugins/host-marketplace.md)
* **Defina a política de plugin para uma organização**: [Gerenciar plugins para sua organização](https://code.claude.com/docs/pt/plugins/org.md)
* **Corrija um problema**: [Solucionar problemas de plugins](https://code.claude.com/docs/pt/plugins/troubleshooting.md)
