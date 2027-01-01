---
id:
tipo: "Claude Code no Vs Code"
capitulo: "06"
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

# Arquivos de configurações e precedência

> Altere as configurações do Claude Code, escolha o escopo ao qual uma chave pertence, verifique a alteração e aprenda qual valor o Claude Code usa quando uma chave é definida em vários locais.

As configurações são as chaves JSON que alteram como o Claude Code se comporta: qual modelo ele inicia, o que pode executar sem perguntar, quais arquivos não pode ler, como aparece no seu terminal e o que sua organização impõe.

> [!TIP]
>
> Para procurar uma chave específica, vá para [Todas as configurações](https://code.claude.com/docs/pt/settings-reference.md), que lista cada chave com o arquivo em que você a define, seu padrão e um exemplo.

O Claude Code lê configurações de arquivos de configurações JSON como `~/.claude/settings.json`. Ele procura por eles em alguns locais, e [o arquivo do qual ele lê uma configuração decide a quem a configuração se aplica](#settings-files-and-who-they-affect). Esta página cobre esses arquivos: em qual colocar uma configuração, como alterar uma configuração e confirmar que foi aplicada, e qual valor o Claude Code usa quando a mesma chave é definida em mais de um arquivo. [Configurar permissões](https://code.claude.com/docs/pt/permissions.md) cobre o que o Claude Code pode executar sem perguntar e como escrever regras `allow`, `ask` e `deny`.

> [!NOTE]
>
> Esta página cobre o Claude Code em execução na sua máquina: o terminal, as extensões [VS Code](https://code.claude.com/docs/pt/vs-code.md) e [JetBrains](https://code.claude.com/docs/pt/jetbrains.md), e o [aplicativo desktop](https://code.claude.com/docs/pt/desktop.md), que todos leem os mesmos arquivos de configurações. Uma [sessão na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md) é executada em uma máquina diferente e lê apenas alguns deles; veja [Configurações em sessões na nuvem](#settings-in-cloud-sessions).

## Arquivos de configurações e quem eles afetam

O Claude Code lê configurações de quatro arquivos, e uma organização também pode entregar configurações gerenciadas do console claude.ai. Cada fonte tem um escopo: o conjunto de pessoas e projetos aos quais uma configuração salva nela se aplica, seja apenas você, todos em um projeto ou todos em sua organização.

| Escopo | Arquivo | Quem afeta | Use para |
| :- | :- | :- | :- |
| Usuário | `~/.claude/settings.json` | Você, em cada projeto nesta máquina | Preferências pessoais: tema, modo de editor, modelo padrão, suas próprias regras de permissão |
| Projeto compartilhado | `.claude/settings.json` | Todos trabalhando na pasta que o contém. Em um repositório git, faça commit dele para que os colegas de equipe o obtenham | Permissões de equipe, hooks, plugins e as variáveis de ambiente que o projeto precisa |
| Projeto local | `.claude/settings.local.json` | Você, apenas neste projeto. O Claude Code o mantém fora do git quando cria o arquivo; se você o criar manualmente, adicione-o ao `.gitignore` você mesmo | Substituições pessoais para um projeto e testes antes de compartilhar |
| Gerenciado | `managed-settings.json` e outras [fontes gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#delivery-mechanisms) | Todos para os quais sua organização o implanta; [Precedência de configurações](#settings-precedence) diz o que pode sobrescrevê-lo | Política de segurança e requisitos de conformidade |

Na coluna Arquivo, `~/.claude` é a pasta `.claude` no seu diretório home, e um `.claude` simples é a pasta `.claude` dentro do seu projeto.

### Compare o escopo de cada arquivo de configurações

Suponha que você tenha três projetos em sua máquina, `website/`, `api/` e `acme-app/`, um colega de equipe tenha seu próprio clone de `acme-app/` e você inicie uma [sessão na nuvem](#settings-in-cloud-sessions) em `acme-app/`.

O gráfico abaixo mostra em quais dessas pastas uma configuração se aplica quando você inicia o Claude Code a partir delas. Clique em um arquivo de configurações para ver as pastas que ele alcança.

Settings file

Your machine

A teammate’s machine

A cloud session

* **`~/.claude/settings.json`**: cada projeto em sua máquina, e nada no de seu colega de equipe ou na sessão na nuvem
* **`acme-app/.claude/settings.json`**: seu `acme-app/`. Alcança o clone do seu colega de equipe e a sessão na nuvem apenas se você fizer commit do arquivo no controle de versão; até então, é um arquivo no seu disco como qualquer outro e ninguém mais o tem
* **`acme-app/.claude/settings.local.json`**: seu `acme-app/` apenas. O Claude Code o adiciona às suas exclusões git globais na primeira vez que escreve o arquivo, para que fique fora de seus commits; se você criar o arquivo manualmente, [adicione-o ao `.gitignore` você mesmo](#keep-personal-settings-out-of-a-repository)
* **Configurações gerenciadas**, seja um arquivo `managed-settings.json`, uma política MDM ou [configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md) do console claude.ai: cada projeto em cada máquina para a qual sua organização as implanta, ou que você entra com sua conta organizacional. Apenas configurações gerenciadas pelo servidor alcançam a sessão na nuvem

### Encontre ou crie seus arquivos de configurações

Instalar o Claude Code não cria nenhum arquivo de configurações. Se sua máquina ou projeto já tiver um, ele veio de uma dessas fontes:

* **Gerenciado**: sua organização o implanta. Você não o cria ou edita.
* **Projeto compartilhado**: um projeto que já usa Claude Code pode ter um incluído em um commit. Se não, crie-o em `.claude/settings.json` na pasta do projeto.
* **Usuário** e **Projeto local**: crie-os você mesmo, ou deixe o Claude Code criá-los. Ele escreve `~/.claude/settings.json` quando você salva uma configuração de usuário, como o tema. Ele escreve `.claude/settings.local.json` quando você dá uma aprovação permanente em um prompt de permissão, como "Yes, and don't ask again" para um comando Bash.

> [!NOTE]
>
> No Windows, `~/.claude` significa `%USERPROFILE%\.claude`. Para manter os arquivos do diretório home em outro lugar, defina [`CLAUDE_CONFIG_DIR`](https://code.claude.com/docs/pt/env-vars); o Claude Code então armazena suas configurações, histórico de sessão e plugins lá em vez disso.

O Claude Code também mantém um quinto arquivo, [`~/.claude.json`](https://code.claude.com/docs/pt/claude-directory#ce-claude-json), que ele escreve para si mesmo; você não precisa editá-lo. Ele contém os detalhes da sua conta, configurações de [servidor MCP](https://code.claude.com/docs/pt/mcp.md), estado por projeto como decisões de confiança, e as [chaves de config globais](https://code.claude.com/docs/pt/settings-reference.md#global-config-settings) que `/config` escreve para você.

### Compartilhe configurações com sua equipe

Faça commit de `.claude/settings.json` para que todos que clonem o repositório obtenham as mesmas permissões, hooks e configurações de plugins. Cada colega de equipe ainda pode sobrescrevê-lo para si mesmo em seu próprio `.claude/settings.local.json`, para que exceções pessoais não precisem de um commit. Para um arquivo de equipe completo, veja [configurações compartilhadas de uma equipe](https://code.claude.com/docs/pt/settings-example.md#a-teams-shared-settings).

Parte do que você inclui no commit espera até que cada colega de equipe [confie na pasta](https://code.claude.com/docs/pt/permissions.md#project-allow-rules-and-workspace-trust), e algumas chaves nunca entram em vigor de um arquivo de repositório; [Solucione problemas de uma configuração que não se aplica](#common-cases) cobre ambos.

### Mantenha configurações pessoais fora de um repositório

Para alterar uma configuração apenas para você em um projeto, salve-a em `.claude/settings.local.json` dentro do projeto. O Claude Code aplica esse arquivo sobre o `.claude/settings.json` incluído no commit, então se o arquivo incluído no commit define `"model": "claude-sonnet-5"` e você quer Opus, coloque `"model": "claude-opus-5-5"` no seu arquivo local e apenas suas sessões mudam.

O Claude Code também escreve neste arquivo, o mantém fora de seus commits e aplica suas regras allow sem a etapa de confiança:

* **O Claude Code também grava nele.** Quando o Claude pede permissão para executar um comando Bash e você escolhe "Yes, and don't ask again", o Claude Code salva essa [aprovação de permissão](https://code.claude.com/docs/pt/permissions.md#permission-system) aqui como uma regra `allow`.
* **Você não precisa adicioná-lo ao gitignore você mesmo, a menos que o tenha criado manualmente.** Na primeira vez que o Claude Code escreve o arquivo em um repositório git que ainda não o ignora, ele adiciona `**/.claude/settings.local.json` ao seu arquivo de exclusões git globais, para que o arquivo fique fora de seus commits em cada repositório. Esse arquivo é `core.excludesFile` quando sua config git global o define para um caminho absoluto ou com prefixo `~`; caso contrário é `$XDG_CONFIG_HOME/git/ignore`, ou `~/.config/git/ignore` quando `XDG_CONFIG_HOME` não está definido. Se você criou o arquivo manualmente e o Claude Code ainda não escreveu nele, adicione-o ao `.gitignore` você mesmo.
* **Suas regras allow não esperam por confiança enquanto o arquivo permanece não rastreado.** Como o arquivo é seu e não do repositório, o Claude Code aplica suas regras `allow` sem a etapa de [confiança do workspace](https://code.claude.com/docs/pt/permissions.md#project-allow-rules-and-workspace-trust) que exige para o arquivo incluído no commit. Se o arquivo for rastreado pelo git, a etapa de confiança também se aplica a ele; veja [Quando seu arquivo de configurações local precisa de confiança](https://code.claude.com/docs/pt/permissions.md#when-your-local-settings-file-needs-trust).

#### Onde o Claude Code mantém o arquivo local em um repositório git

Quando o Claude pede permissão para executar um comando Bash e você escolhe "Yes, and don't ask again", o Claude Code salva essa aprovação como uma regra `allow` em `.claude/settings.local.json`. Se você iniciar o Claude Code em um subdiretório de um repositório git, ele lê e grava esse arquivo na raiz do repositório e aplica a aprovação a todo o repositório. Em um [worktree](https://code.claude.com/docs/pt/worktrees.md), ele usa o arquivo na raiz do checkout principal.

Duas regras qualificam a localização da raiz:

* **Quando o arquivo fica com `.claude/settings.json` em vez disso**: fora de um repositório git, quando a raiz do repositório é seu diretório home, no Windows ou quando a raiz do repositório ou sua entrada `.git` ou `.claude` não é de propriedade do seu usuário.
* **Caminhos no arquivo não ancoram na raiz do repositório**: uma regra de permissão que começa com `/` ou um caminho de sandbox relativo [ancora no diretório de trabalho primário da sessão](https://code.claude.com/docs/pt/permissions.md#read-and-edit) em vez disso.

Antes da v2.1.211, o Claude Code mantinha o arquivo no diretório inicial. Ele ainda lê um arquivo que uma versão anterior deixou lá ao lado do arquivo raiz. Se ambos os arquivos definirem a mesma chave de valor único, como `model`, o valor do arquivo raiz se aplica. As regras de permissão de ambos os arquivos se combinam, a menos que [configurações gerenciadas](https://code.claude.com/docs/pt/permissions.md#managed-settings) as restrinjam. O helper [`resolveSettings()`](https://code.claude.com/docs/pt/agent-sdk/typescript#resolvesettings) do Agent SDK lê o arquivo do diretório inicial.

O Claude Code lê o `.claude/settings.json` compartilhado do [diretório de trabalho primário](https://code.claude.com/docs/pt/permissions.md#working-directories) da sessão, então para usar um arquivo incluído no commit na raiz do repositório, inicie o Claude Code lá. Depois que você [mover a sessão com `/cd`](https://code.claude.com/docs/pt/permissions#move-the-session-to-another-directory), o Claude Code lê ambos os arquivos do projeto do novo diretório em vez disso, colocando o arquivo local pelas mesmas regras. Lê-los do diretório para o qual você se moveu requer Claude Code v2.1.246 ou posterior. Para uma sessão de worktree que você inicia a partir do aplicativo desktop, veja [O que os worktrees compartilham com o checkout principal](https://code.claude.com/docs/pt/worktrees.md#what-worktrees-share-with-the-main-checkout).

### Verifique o que sua organização impõe

Se sua organização gerencia o Claude Code, algumas configurações são decididas para você e nada que você coloque em seus próprios arquivos as altera. Para ver quais, execute `/status`: a linha `Setting sources` nomeia a fonte gerenciada que se aplica a você. [O que um desenvolvedor pode alterar](https://code.claude.com/docs/pt/managed-settings.md#what-a-developer-can-change) cobre direitos de administrador local e ferramentas diferentes do Claude Code.

As configurações gerenciadas chegam até você através dos [mecanismos de entrega](https://code.claude.com/docs/pt/managed-settings.md#delivery-mechanisms) na página de configurações gerenciadas, mais comumente:

* [Configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md), que o Claude Code busca do console de administração claude.ai ou de um [gateway de aplicativos Claude](https://code.claude.com/docs/pt/claude-apps-gateway) auto-hospedado
* Políticas de nível MDM ou SO, e arquivos `managed-settings.json` em um diretório do sistema
* Um host de incorporação como Claude Desktop, através da opção SDK `managedSettings`; veja [Controlar política de um host de incorporação](https://code.claude.com/docs/pt/managed-settings.md#parent-settings-from-embedding-hosts)

Em uma sessão [Cowork](https://claude.com/docs/cowork/overview) que é executada em sua máquina no aplicativo Claude Desktop, o Claude Code não busca configurações gerenciadas pelo servidor do console de administração claude.ai, e lê a política implantada em seu dispositivo a menos que a configuração Claude Desktop da sua organização defina `requireCoworkFullVmSandbox`. [Onde e quando uma política se aplica](https://code.claude.com/docs/pt/managed-settings.md#where-and-when-a-policy-applies) cobre Cowork e sessões na nuvem.

Se você é o administrador, [Configure o Claude Code para sua organização](https://code.claude.com/docs/pt/admin-setup.md) o guia através da escolha do que impor, e [Implante configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md) cobre entrega e como confirmar que uma política está em vigor. Para o aviso que o editor de configurações gerenciadas no console de administração claude.ai pode mostrar, veja [Configurar configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md#configure-server-managed-settings).

## Altere uma configuração

Você pode alterar uma configuração no menu `/config`, editando um arquivo de configurações ou para uma sessão a partir da linha de comando.

O prompt do sistema do Claude Code não é publicado. Para dar ao Claude instruções permanentes, use arquivos [`CLAUDE.md`](https://code.claude.com/docs/pt/memory) ou a flag `--append-system-prompt`.

### Use o menu /config

Execute `/config` dentro do Claude Code e abra a aba **Config**. Ela lista um pequeno conjunto de opções pessoais como tema, modo de editor e saída verbose, não cada chave de configurações. Selecione uma opção para alterá-la; o Claude Code a salva para você:

* **Maioria das opções**: `~/.claude/settings.json`
* **Estilo de saída**: `.claude/settings.local.json`
* **As [opções de config globais](https://code.claude.com/docs/pt/settings-reference.md#global-config-settings)**: `~/.claude.json`

Para definir uma opção sem o menu, passe `key=value`, como `/config verbose=true`.

> [!NOTE]
>
> `/config` faz parte da interface do terminal. O [painel de chat VS Code](https://code.claude.com/docs/pt/vs-code.md) e o [aplicativo desktop](https://code.claude.com/docs/pt/desktop.md) não o abrem; altere as configurações lá editando um arquivo de configurações ou através das configurações desses aplicativos.

### Edite um arquivo de configurações

Abra o arquivo de configurações para o escopo que você quer no seu editor e adicione ou altere uma chave. Os arquivos de configurações são JSON rigoroso: um comentário `//` ou uma vírgula final é um erro de sintaxe, e o Claude Code relata o arquivo como um [Settings Error](#fix-a-broken-settings-file) na próxima inicialização. Por exemplo, para deixar o Claude Code executar seus comandos lint e test sem perguntar e impedi-lo de ler arquivos `.env`, adicione isto a `~/.claude/settings.json`:

```json ~/.claude/settings.json theme={null}
{
  "$schema": "https://json.schemastore.org/claude-code-settings.json",
  "permissions": {
    "allow": [
      "Bash(npm run lint)",
      "Bash(npm run test *)"
    ],
    "deny": [
      "Read(./.env)",
      "Read(./.env.*)"
    ]
  }
}
```

Cada entrada sob `permissions` é uma regra que nomeia uma ferramenta e o que ela pode fazer; [Configurar permissões](https://code.claude.com/docs/pt/permissions.md) explica a sintaxe. A linha `$schema` aponta para o [esquema JSON publicado](https://json.schemastore.org/claude-code-settings.json) para configurações do Claude Code, que oferece a você preenchimento automático e validação inline no VS Code, Cursor e qualquer outro editor que suporte esquema JSON. O esquema pode ficar atrás dos lançamentos CLI mais recentes, então um aviso de validação em uma chave documentada recentemente não significa que sua configuração é inválida.

Depois que você salvar, execute `/status` dentro do Claude Code para confirmar que o arquivo foi carregado; [Confirme o que foi carregado](#check-what-loaded) diz o que a linha `Setting sources` mostra e como um arquivo quebrado é relatado.

Para um arquivo pessoal completo, arquivo de equipe e arquivo de organização, cada um mostrado com um comentário em cada chave que define, veja os [arquivos de configurações de exemplo](https://code.claude.com/docs/pt/settings-example.md).

### Altere uma configuração para uma sessão

Para tentar um valor sem salvá-lo, defina-o quando você inicia o Claude Code. Você tem três maneiras de fazer isto:

* **`--settings`**: passe uma chave como JSON, inline ou como um caminho para um arquivo. O Claude Code a aplica acima de seus arquivos de usuário, projeto e local e abaixo de configurações gerenciadas. Com `--settings`, você não pode definir chaves [`Managed` ou `Global config`](https://code.claude.com/docs/pt/settings-reference#scopes) nem algumas chaves de configurações de usuário, como [`prependPlugins`](https://code.claude.com/docs/pt/settings-reference#prependplugins).
* **Uma flag para essa chave**: algumas chaves têm sua própria flag, como `--model` para `model` e `--effort` para `effortLevel` e `modelSettings`.
* **Uma variável de ambiente**: exporte a variável emparelhada da chave antes de executar `claude`, como `ANTHROPIC_MODEL` para `model`.

Cada entrada da chave na [referência de configurações](https://code.claude.com/docs/pt/settings-reference.md) lista suas substituições por sessão e qual tem precedência, então verifique a entrada para a chave que você quer alterar.

Os comandos que você executa dentro de uma sessão principalmente salvam sua escolha: quando você altera uma configuração em `/config`, o Claude Code a escreve em seus arquivos de configurações, e `/model` salva o valor como seu padrão para novas sessões.

Se você pressionar `s` no seletor `/model`, o Claude Code muda o modelo sem salvá-lo como seu padrão de usuário. [Ajuste o nível de esforço](https://code.claude.com/docs/pt/model-config.md#adjust-effort-level) diz quais picks `/effort` o Claude Code salva como seu padrão para o modelo que você está usando e quais se aplicam apenas à sessão atual.

Por exemplo, para iniciar uma sessão em Opus sem alterar seu padrão:

```bash theme={null}
claude --settings '{"model": "claude-opus-5-5"}'
```

### Quando as edições entram em vigor

O Claude Code observa seus arquivos de configurações e os recarrega quando mudam, para que aplique a maioria das edições à sessão em execução sem uma reinicialização, incluindo edições em `permissions`, `hooks` e auxiliares de credenciais como `apiKeyHelper`. O Claude Code também carrega um arquivo de configurações que você cria no meio da sessão se sua pasta existia quando a sessão começou. Para a pasta `.claude/` do projeto, ele carrega o arquivo mesmo quando você cria a pasta na mesma sessão.

O recarregamento cobre configurações de usuário, projeto, local e gerenciadas. O Claude Code executa o [hook `ConfigChange`](https://code.claude.com/docs/pt/hooks#configchange) para edições diretas em arquivos de configurações, não para configurações gerenciadas que chegam de MDM ou do console claude.ai. As configurações gerenciadas que chegam através de MDM ou do console claude.ai alcançam uma sessão em execução em um cronograma em vez de ao salvar; a [tabela de entrega](https://code.claude.com/docs/pt/managed-settings.md#choose-a-delivery-mechanism) fornece por fonte.

O Claude Code lê algumas chaves apenas uma vez, na inicialização da sessão, então uma edição em uma delas não alcança a sessão em execução. As chaves do lado do administrador que também esperam por uma reinicialização, como `requiredMinimumVersion`, são listadas em [onde e quando uma política se aplica](https://code.claude.com/docs/pt/managed-settings.md#where-and-when-a-policy-applies). As que você provavelmente editará no meio da sessão:

* [`model`](https://code.claude.com/docs/pt/settings-reference#model): use [`/model`](https://code.claude.com/docs/pt/model-config#setting-your-model) para mudar no meio da sessão. Cada modelo tem seu próprio cache de prompt, então a primeira solicitação após uma mudança relê toda a conversa sem cache; veja [Mudando modelos](https://code.claude.com/docs/pt/prompt-caching.md#switching-models)
* [`effortLevel`](https://code.claude.com/docs/pt/settings-reference#effortlevel) e [`modelSettings`](https://code.claude.com/docs/pt/settings-reference#modelsettings): use [`/effort`](https://code.claude.com/docs/pt/model-config#adjust-effort-level) para alterar esforço no meio da sessão

Se você remover [`permissions.blockReadsOutsideWorkingDirectories`](https://code.claude.com/docs/pt/settings-reference#permissions-blockreadsoutsideworkingdirectories) no meio da sessão, as ferramentas de arquivo mantêm o bloqueio na sessão em execução. Para suspendê-lo, remova a chave de todos os arquivos de configurações que a definem e, em seguida, reinicie cada sessão em execução.

### Confirme o que foi carregado

Execute `/status` dentro do Claude Code para ver quais fontes de configurações estão ativas. A aba **Status** inclui uma linha `Setting sources` que lista as fontes em uso, como `User settings` ou `Project local settings`, e omite arquivos vazios. As configurações que você passa com a flag `--settings` aparecem como `Command line arguments`.

Quando [configurações gerenciadas](https://code.claude.com/docs/pt/admin-setup.md#decide-how-settings-reach-devices) estão em vigor, a entrada de configurações gerenciadas mostra entre parênteses como chegaram à sua máquina.

Para listar as entradas de configurações que o Claude Code rejeitou, execute [`claude doctor`](https://code.claude.com/docs/pt/debug-your-config).

### Corrija um arquivo de configurações quebrado

O Claude Code relata JSON quebrado e alguns valores inválidos no início de uma sessão interativa:

* **Settings Error**: um arquivo de usuário, projeto ou local tem JSON inválido ou um valor que o esquema rejeita. No início de uma sessão interativa, o Claude Code mostra um diálogo que permite você corrigir o arquivo com a ajuda do Claude, sair ou continuar sem as configurações quebradas.
* **Settings Warning**: apenas entradas individuais falham, como uma regra de permissão malformada ou um nome de evento de hook desconhecido. O Claude Code pula esses valores e mantém o resto do arquivo em vigor.
* **Configurações gerenciadas**: o Claude Code continua impondo o resto do arquivo. [Entradas inválidas em configurações gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#invalid-entries-in-managed-settings) diz o que ele descarta e quais chaves voltam para um valor mais rigoroso até você corrigi-las. Para um documento de configurações gerenciadas que não é JSON válido, veja [Managed settings document could not be parsed](https://code.claude.com/docs/pt/errors.md#managed-settings-document-could-not-be-parsed).
* **Erro de configuração**: [`~/.claude.json`](https://code.claude.com/docs/pt/claude-directory#ce-claude-json) não pode ser analisado. Uma execução `claude -p` é encerrada. Veja [Configuration error in \~/.claude.json](https://code.claude.com/docs/pt/errors.md#configuration-error-in-claude-json) para restaurar uma cópia anterior. O Claude Code copia o arquivo quebrado para `~/.claude/backups/.claude.json.corrupted.<timestamp>` e, em uma sessão interativa, pergunta se você quer sair e corrigi-lo ou redefinir para a configuração padrão. Quando o arquivo está em branco e não há backup para restaurar, o Claude Code inicia com as configurações padrão.

Depois que você continuar, execute `/status` para ver os arquivos afetados e `claude doctor` para os detalhes de cada erro.

#### Configurações quebradas em uma execução `-p`

Uma execução `-p` não mostra diálogo. A menos que [um documento de configurações gerenciadas não possa ser analisado](https://code.claude.com/docs/pt/errors.md#managed-settings-document-could-not-be-parsed), o Claude Code pula um arquivo de usuário, projeto ou local quebrado ou seus valores quebrados e continua com o resto.

Com o [formato de saída](https://code.claude.com/docs/pt/headless.md#get-structured-output) `text` padrão, o stderr lista o que não foi carregado ou foi ignorado:

```text theme={null}
These settings did not load, so nothing in them is in effect, including hooks, permission rules and sandbox settings, though environment variables they already set can stay:
  /home/you/.claude/settings.json (cleanupPeriodDays): Expected number, but received string
These settings entries were skipped; the rest of each source is in effect:
  /home/you/app/.claude/settings.json (permissions.allow): Invalid permission rule "Bash(ls) x" was skipped: Malformed Tool(content) rule. Rules take the form Tool or Tool(content) and must end at the closing ")"; parentheses inside the content are literal
Fix each problem listed, then start Claude Code again. For settings sent with applyFlagSettings, shown as SDK inline settings, send them again instead.
```

Após uma execução `-p` que ignora uma configuração, execute `claude doctor` no seu terminal para ver o que ele descartou.

## Precedência das configurações

Quando a mesma chave aparece em mais de um lugar, o Claude Code usa o valor do nível mais alto que a define. A pilha abaixo mostra os níveis, com o mais alto no topo; uma chave em um nível mais alto sobrescreve a mesma chave em qualquer lugar abaixo dele.

Settings precedence, highest first: managed settings, command line, project local, shared project, user. A key set at a higher level overrides the same key set lower down.

Em ordem, da maior precedência para a menor:

1. **Configurações gerenciadas**: o que sua organização implanta por meio de um arquivo `managed-settings.json`, uma política de MDM ou [configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md). Nada em seus próprios arquivos de configuração ou em `--settings` sobrescreve uma chave gerenciada. Para as chaves gerenciadas que uma flag como `--model` pode alterar para uma sessão, consulte [O que um desenvolvedor pode alterar](https://code.claude.com/docs/pt/managed-settings.md#what-a-developer-can-change).
2. **Linha de comando**: JSON que você passa com `--settings <file-or-json>`, apenas para uma sessão. Consulte [Alterar uma configuração para uma sessão](#change-a-setting-for-one-session).
3. **Configurações locais do projeto** (`.claude/settings.local.json`): suas configurações pessoais para este projeto.
4. **Configurações compartilhadas do projeto** (`.claude/settings.json`): configurações registradas no controle de versão.
5. **Configurações do usuário** (`~/.claude/settings.json`): suas configurações pessoais para todos os projetos.

Variáveis de ambiente não são um nível nesta pilha. Quando um comportamento tem tanto uma variável de shell quanto uma chave de configuração, qual delas se aplica é decidido por par, não por nível: `ANTHROPIC_MODEL` exportada no seu shell se aplica sobre a chave `model` de qualquer arquivo, enquanto `ANTHROPIC_DEFAULT_MODEL` se aplica apenas quando nenhum arquivo define `model`. A [referência de variáveis de ambiente](https://code.claude.com/docs/pt/env-vars.md#precedence) indica quais chaves têm um par e qual delas o Claude Code lê primeiro. Um bloco `env` dentro de um arquivo de configuração é uma chave comum e segue os níveis acima.

Para algumas chaves sensíveis à segurança, o Claude Code respeita um valor mais restritivo de um nível inferior em vez de um valor gerenciado; [Exceções à precedência das configurações gerenciadas](#exceptions-to-managed-settings-precedence) as lista.

### Listas são mescladas em vez de sobrescritas

Quando você define a mesma chave de lista, como `permissions.allow`, em mais de um arquivo, o Claude Code combina as listas em vez de escolher uma, para que cada arquivo possa adicionar entradas sem remover as de outro arquivo. Quatro chaves que contêm listas de modelos ou entradas por modelo seguem regras próprias:

* [`fallbackModel`](https://code.claude.com/docs/pt/settings-reference#fallbackmodel) é uma cadeia ordenada em que a posição tem significado, então o Claude Code usa o valor inteiro do arquivo de maior precedência que o define.
* [`modelPicker`](https://code.claude.com/docs/pt/settings-reference#modelpicker) contém uma única lista ordenada de linhas mais uma flag de substituição, então o Claude Code nunca mescla linhas de duas fontes. Ele usa o valor inteiro da fonte mais alta, entre configurações gerenciadas, `--settings` e configurações do usuário, que o define, e ignora a chave nas configurações de projeto e locais. Requer Claude Code v2.1.242 ou posterior.
* [`availableModels`](https://code.claude.com/docs/pt/settings-reference#availablemodels): quando as configurações gerenciadas que o Claude Code aplica a definem, o Claude Code aplica essa lista como está e ignora entradas que você adiciona nas configurações de usuário, de projeto ou locais, a menos que um aplicativo que incorpora o Claude Code forneça sua própria lista de modelos; consulte [Exceções à precedência das configurações gerenciadas](#exceptions-to-managed-settings-precedence). Entre fontes gerenciadas, a lista também nunca é mesclada; [como o Claude Code combina fontes gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) indica a lista de qual fonte se aplica. Entre escopos não gerenciados, o Claude Code mescla os arrays normalmente.
* [`modelSettings`](https://code.claude.com/docs/pt/settings-reference#modelsettings): o Claude Code a resolve um modelo por vez, junto com [`effortLevel`](https://code.claude.com/docs/pt/settings-reference#effortlevel). A entrada de `modelSettings` indica o valor de qual arquivo se aplica a um modelo.

### Exemplos de precedência

Enquanto o Claude trabalha, o Claude Code mostra uma dica de uma linha abaixo do indicador de carregamento, como "Use /config to change your default permission mode (including Plan Mode)". Suponha que você queira desativar essas dicas e, por isso, defina [`spinnerTipsEnabled`](https://code.claude.com/docs/pt/settings-reference#spinnertipsenabled) como `false` em `~/.claude/settings.json`. Cada cenário abaixo é algo que pode reativá-las, e o que você pode fazer a respeito.

#### As configurações da equipe sobrescrevem as configurações pessoais

O `.claude/settings.json` da sua equipe a define como `true`. O Claude Code usa o valor do projeto porque o nível compartilhado do projeto fica acima do nível de usuário, então você vê dicas nesse projeto e em nenhum outro lugar.

Você pode recuperar seu valor: adicione `"spinnerTipsEnabled": false` a `.claude/settings.local.json` nesse projeto. O nível local do projeto fica acima do compartilhado do projeto, então suas sessões ali deixam de mostrar dicas e as sessões dos seus colegas de equipe não mudam.

#### As configurações da organização sobrescrevem tudo

Se as configurações gerenciadas da sua organização definirem a chave `spinnerTipsEnabled` como `true`, esse valor sobrescreve as configurações de usuário, de projeto e locais e a flag `--settings`.

Para desativar as dicas, peça ao seu administrador que altere o valor gerenciado. Execute `/status` para ver qual fonte gerenciada se aplica.

#### A linha de comando sobrescreve seus arquivos por uma sessão

Você iniciou a sessão com `claude --settings '{"spinnerTipsEnabled": true}'`. A linha de comando fica acima de todos os arquivos, exceto o gerenciado, então essa sessão mostra dicas mesmo que seus arquivos digam `false`.

Você recupera seu valor na próxima sessão; `--settings` dura uma sessão e não grava em nenhum arquivo.

#### Uma flag ou variável de ambiente define a mesma coisa

Algumas chaves têm uma flag de linha de comando ou uma variável de ambiente que sobrescreve o valor da configuração independentemente de qual arquivo a definiu: `ANTHROPIC_MODEL` sobrescreve a configuração [`model`](https://code.claude.com/docs/pt/settings-reference#model), e `--model` sobrescreve ambas para uma sessão.

Se você pode recuperar seu valor depende da chave: remova a variável ou deixe de usar a flag, e verifique a entrada da chave na [referência de configurações](https://code.claude.com/docs/pt/settings-reference.md) e a linha da variável na [referência de variáveis de ambiente](https://code.claude.com/docs/pt/env-vars.md) para saber qual delas o Claude Code usa.

### Solucionar problemas de uma configuração que não se aplica

Quando você define uma chave e o Claude Code não se comporta como se você tivesse feito isso, comece com `/status` para ver quais arquivos ele carregou e, em seguida, encontre seu sintoma abaixo. [Depurar sua configuração](https://code.claude.com/docs/pt/debug-your-config.md) aborda verificações mais amplas, incluindo um teste com configuração limpa.

#### Um valor que você definiu é ignorado

Outra coisa está definindo a mesma chave, o arquivo não pode definir esse valor ou o arquivo não foi carregado:

* **Um nível mais alto a define.** Outro arquivo de configuração, uma flag `--settings` ou uma fonte gerenciada define a chave acima da sua; a [pilha](#settings-precedence) indica qual. Uma flag ou variável de ambiente também pode sobrescrever a chave por conta própria, decidido chave por chave; a entrada da chave na [referência de configurações](https://code.claude.com/docs/pt/settings-reference.md) indica qual delas o Claude Code usa, e a [entrada `env`](https://code.claude.com/docs/pt/settings-reference#env) aborda um valor `env` gerenciado versus uma exportação no shell.
* **Uma chave de segurança mantém seu valor restritivo.** Para algumas chaves, o Claude Code respeita o valor restritivo de qualquer arquivo, então um `true` de projeto para [`disableClaudeAiConnectors`](https://code.claude.com/docs/pt/settings-reference#disableclaudeaiconnectors) permanece ativo; consulte [Exceções à precedência das configurações gerenciadas](#exceptions-to-managed-settings-precedence).
* **O arquivo não pode definir esse valor.** Os valores `auto` e `bypassPermissions` de [`permissions.defaultMode`](https://code.claude.com/docs/pt/settings-reference#permissions-defaultmode) não têm efeito a partir de configurações de projeto ou locais; defina-os nas configurações de usuário ou gerenciadas, ou passe `--permission-mode` para uma sessão. Antes da v2.1.257, `bypassPermissions` tinha efeito a partir de qualquer arquivo.

  Uma variável de exportação de telemetria em um bloco [`env`](https://code.claude.com/docs/pt/settings-reference#env) também não tem efeito a partir de configurações de projeto ou locais, exceto alguns valores de desativação. [Variáveis que o Claude Code ignora em `env`](https://code.claude.com/docs/pt/settings-reference#variables-claude-code-ignores-in-env) lista as variáveis e esses valores.
* **O arquivo está corrompido.** JSON inválido ou um valor rejeitado faz o Claude Code ignorar o arquivo ou a entrada; consulte [Corrigir um arquivo de configuração corrompido](#fix-a-broken-settings-file).

#### Uma alteração que você fez no Claude Code se perde em novas sessões

Quando você salva uma escolha para novas sessões de dentro do Claude Code, como um modelo padrão com `/model`, o Claude Code a grava no seu arquivo de configurações de usuário, `~/.claude/settings.json`. Se você não puder gravar nesse arquivo, por exemplo porque outra ferramenta o gera ou o vincula a uma cópia somente leitura, a alteração se aplica à sessão atual e desaparece na próxima. Defina a chave na ferramenta que gera o arquivo ou substitua o arquivo por um em que você possa gravar.

Se você puder gravar no arquivo e a alteração ainda assim não persistir, verifique se a alteração foi [apenas para uma sessão](#change-a-setting-for-one-session) ou se [um nível mais alto define a mesma chave](#a-value-you-set-is-ignored). Para a chave `model`, [Uma nova sessão começa em um modelo diferente do que você escolheu](https://code.claude.com/docs/pt/model-config.md#a-new-session-starts-on-a-different-model-than-you-picked) lista mais causas.

#### Uma alteração gerenciada não chegou até você

As fontes gerenciadas chegam a uma sessão em execução conforme o cronograma na [tabela de entrega](https://code.claude.com/docs/pt/managed-settings.md#choose-a-delivery-mechanism), então reinicie a sessão primeiro. Se `/status` então indicar uma fonte diferente daquela que seu administrador alterou, uma fonte de prioridade mais alta se aplica; [Como o Claude Code combina fontes gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) mostra a ordem.

#### Uma chave registrada no repositório não chega aos colegas de equipe

Duas coisas impedem que uma chave em `.claude/settings.json` se aplique a todos que clonam o repositório:

* **O Claude Code ignora a chave em um arquivo do repositório.** Procure `User, local, or managed`, `User or managed`, `User`, `Managed` ou `Global config` na coluna Scope do [índice de configurações](https://code.claude.com/docs/pt/settings-reference.md#settings-index). Essas chaves nunca se aplicam a partir do arquivo compartilhado, exceto algumas que um arquivo do repositório ainda pode desativar. Cada uma dessas entradas indica isso na sua linha Escopo. Chaves `Global config` se aplicam apenas a partir de `~/.claude.json`.

  Dentro da chave `env`, as variáveis de exportação de telemetria também nunca se aplicam a partir do arquivo compartilhado, exceto alguns valores de desativação; consulte [Variáveis que o Claude Code ignora em `env`](https://code.claude.com/docs/pt/settings-reference#variables-claude-code-ignores-in-env).
* **A chave aguarda confiança.** Regras `permissions.allow`, `permissions.additionalDirectories`, `extraKnownMarketplaces` e a maioria dos valores de [`env`](https://code.claude.com/docs/pt/settings-reference#env) se aplicam apenas depois que cada colega de equipe [confia na pasta](https://code.claude.com/docs/pt/permissions.md#project-allow-rules-and-workspace-trust). Até lá, eles ainda veem prompts e não recebem plugins de um marketplace que o arquivo declara. Regras `deny` e `ask` se aplicam imediatamente.

#### As regras de permissão se combinam de forma diferente do esperado

* **Você escolheu "Yes, and don't ask again" em um prompt de permissão, mas ainda recebe prompts para a mesma ferramenta.** Essa escolha salvou uma regra `allow` no seu arquivo local, e uma regra `allow` ali não tem precedência sobre uma regra `ask` de um arquivo de projeto ou gerenciado; [como as regras de permissão se combinam](https://code.claude.com/docs/pt/permissions.md#settings-precedence) explica a ordem. Na extensão do VS Code, o cartão de aprovação permite escolher o arquivo de destino, incluindo o arquivo compartilhado do projeto, o que altera a regra para todos; na CLI, o Claude Code grava apenas no seu arquivo local.
* **As regras allow da sua organização ainda se aplicam junto com as suas.** Isso é esperado: o Claude Code mescla [`permissions.allow`](https://code.claude.com/docs/pt/settings-reference#permissions-allow) entre escopos. Se sua organização definir [`allowManagedPermissionRulesOnly`](https://code.claude.com/docs/pt/settings-reference#allowmanagedpermissionrulesonly), a chave limita quais das suas próprias regras se aplicam.

### Exceções à precedência das configurações gerenciadas

Para algumas chaves cujos valores restringem uma sessão, o Claude Code respeita um valor restritivo de um escopo que, de outra forma, não poderia sobrescrever as configurações gerenciadas.

A tabela a seguir lista essas chaves, o valor que o Claude Code respeita e de onde:

| Chave | Valor que o Claude Code respeita | Observações |
| :- | :- | :- |
| [`disableClaudeAiConnectors`](https://code.claude.com/docs/pt/settings-reference#disableclaudeaiconnectors) | `true` de qualquer escopo | Respeitado mesmo quando uma fonte gerenciada define `false` |
| [`disableRemoteControl`](https://code.claude.com/docs/pt/settings-reference#disableremotecontrol) | `true` de qualquer escopo | Respeitado mesmo quando uma fonte gerenciada define `false`. Requer Claude Code v2.1.339 ou posterior |
| [`enableArtifact`](https://code.claude.com/docs/pt/settings-reference#enableartifact) | `false` de qualquer escopo, e `disableArtifact: true` de qualquer escopo | Respeitado mesmo quando uma fonte gerenciada define `true`; nada reativa a [ferramenta Artifact](https://code.claude.com/docs/pt/artifacts.md#disable-artifacts). Requer Claude Code v2.1.242 ou posterior |
| [`isolatePeerMachines`](https://code.claude.com/docs/pt/settings-reference#isolatepeermachines) | `true` de qualquer escopo | Respeitado mesmo quando uma fonte gerenciada define `false` |
| [`permissions.blockReadsOutsideWorkingDirectories`](https://code.claude.com/docs/pt/settings-reference#permissions-blockreadsoutsideworkingdirectories) | `true` de qualquer escopo | Respeitado mesmo quando uma fonte gerenciada define `false`. Requer Claude Code v2.1.257 ou posterior |
| [`permissions.blockWritesOutsideWorkingDirectories`](https://code.claude.com/docs/pt/settings-reference#permissions-blockwritesoutsideworkingdirectories) | `true` de qualquer escopo | Respeitado mesmo quando uma fonte gerenciada define `false`. Requer Claude Code v2.1.314 ou posterior |
| [`permissions.denyInsteadOfPrompting`](https://code.claude.com/docs/pt/settings-reference#permissions-denyinsteadofprompting) | `true` de `~/.claude/settings.json` ou `--settings` | Respeitado mesmo quando uma fonte gerenciada define `false`. Requer Claude Code v2.1.319 ou posterior |
| [`autoMode.classifyAllShell`](https://code.claude.com/docs/pt/settings-reference#automode-classifyallshell) | `true` de `~/.claude/settings.json` ou `--settings` | Respeitado mesmo quando uma fonte gerenciada define `false` |
| [`remoteControlAtStartup`](https://code.claude.com/docs/pt/settings-reference#remotecontrolatstartup) | `false` de `.claude/settings.json` ou `.claude/settings.local.json` | Respeitado mesmo quando uma fonte gerenciada define `true`; um `true` de projeto ou local é ignorado. Para um `true` gerenciado pelo servidor, consulte [Ativar o Remote Control para todas as sessões](https://code.claude.com/docs/pt/remote-control.md#enable-remote-control-for-all-sessions) |
| [`crossSessionInbound`](https://code.claude.com/docs/pt/settings-reference#crosssessioninbound) | Um valor mais restritivo de `.claude/settings.json` ou `.claude/settings.local.json`, na escala `accept` \< `hold` \< `refuse` | Respeitado sobre valores gerenciados, de `--settings` e de usuário; um valor de projeto ou local que não seja mais restritivo é ignorado |
| [`useAutoModeDuringPlan`](https://code.claude.com/docs/pt/settings-reference#useautomodeduringplan) | `false` de qualquer fonte gerenciada, `--settings`, `~/.claude/settings.json` ou `.claude/settings.local.json` | Respeitado mesmo quando a fonte gerenciada vencedora define `true`; um `false` em `.claude/settings.json` é ignorado. Consulte [a entrada da chave](https://code.claude.com/docs/pt/settings-reference.md#useautomodeduringplan) para saber quando um `false` de usuário ou local não se aplica |
| [`syncClaudeAiSkills`](https://code.claude.com/docs/pt/settings-reference#syncclaudeaiskills) | `false` de qualquer fonte gerenciada, `--settings`, `~/.claude/settings.json` ou `.claude/settings.local.json` | Respeitado mesmo quando a fonte gerenciada vencedora define `true`; um `false` em `.claude/settings.json` é ignorado |
| [`syncClaudeAiPlugins`](https://code.claude.com/docs/pt/settings-reference#syncclaudeaiplugins) | `false` de qualquer fonte gerenciada, `--settings`, `~/.claude/settings.json` ou `.claude/settings.local.json` | Respeitado mesmo quando a fonte gerenciada vencedora define `true`; um `false` em `.claude/settings.json` é ignorado |
| [`maxEffortLevel`](https://code.claude.com/docs/pt/settings-reference#maxeffortlevel) | Um limite mais baixo de qualquer escopo, incluindo `--settings` | Respeitado mesmo quando as configurações gerenciadas que o Claude Code aplica definem um limite mais alto; o limite mais baixo se aplica. Requer Claude Code v2.1.267 ou posterior |

Um aplicativo que executa o Claude Code dentro de si mesmo e define [`CLAUDE_CODE_PROVIDER_MANAGED_BY_HOST`](https://code.claude.com/docs/pt/env-vars) também é uma exceção. O Claude Code usa a configuração de modelo desse aplicativo em vez das chaves `model`, `fallbackModel`, `modelPicker` e `modelOverrides` de todas as fontes gerenciadas, e em vez das variáveis de seleção de modelo em um bloco `env` gerenciado, como `ANTHROPIC_MODEL` e a família `ANTHROPIC_DEFAULT_*_MODEL`. O Claude Code mantém em vigor uma allowlist [`availableModels`](https://code.claude.com/docs/pt/settings-reference#availablemodels) gerenciada, a menos que o aplicativo forneça a sua própria.

## Configurações em sessões na nuvem

Uma [sessão na nuvem](https://code.claude.com/docs/pt/claude-code-on-the-web.md) é executada em um [ambiente em nuvem](https://code.claude.com/docs/pt/cloud-environments.md) em um clone fresco do seu repositório. Isso muda quais configurações a alcançam:

* **Threads na nuvem em um projeto**: em uma thread na nuvem em um [projeto](https://code.claude.com/docs/pt/claude-projects.md#what-threads-pick-up-from-your-repositories), nenhuma das regras de permissão, hooks ou `env` do `.claude/settings.json` de um repositório se aplica, independentemente de quantos repositórios o projeto tenha. [O que as threads obtêm dos seus repositórios](https://code.claude.com/docs/pt/claude-projects.md#what-threads-pick-up-from-your-repositories) lista o que usar em vez disso.
* **Configurações compartilhadas de projeto** (`.claude/settings.json`): lidas se a sessão começou com um único repositório e nenhum foi adicionado desde então. Faça commit de uma configuração lá para aplicá-la nessas sessões. Algumas sessões, como as threads de um projeto, [carregam menos do arquivo](https://code.claude.com/docs/pt/cloud-environments.md#what-carries-over-from-your-setup).
* **Configurações compartilhadas de projeto com vários repositórios**: em um ambiente hospedado pela Anthropic, uma sessão com vários repositórios começa acima dos clones e lê apenas as chaves `enabledPlugins` e `extraKnownMarketplaces` do `.claude/settings.json` de cada repositório, não regras de permissão, hooks, `env` ou outras chaves. Os marketplaces que um repositório declara ainda [não são adicionados em uma sessão na nuvem](https://code.claude.com/docs/pt/cloud-environments.md#what-carries-over-from-your-setup). Para um ambiente auto-hospedado, consulte [quais configurações de repositório se aplicam](https://code.claude.com/docs/pt/self-hosted-environments-configuration.md#repository-settings-in-sessions-with-several-repositories).
* **Configurações de usuário e projeto local** (`~/.claude/settings.json` e `.claude/settings.local.json`): suas cópias não são lidas no ambiente em nuvem. Ambas permanecem em sua máquina, e o arquivo local não está no clone.
* **Configurações gerenciadas**: um arquivo `managed-settings.json` ou perfil MDM em seu dispositivo não alcança uma sessão em nuvem. As [configurações gerenciadas pelo servidor](https://code.claude.com/docs/pt/server-managed-settings.md) da sua organização alcançam; [cobertura de superfície](https://code.claude.com/docs/pt/model-config.md#surface-coverage) lista quais sessões em nuvem as recebem. Um [ambiente auto-hospedado](https://code.claude.com/docs/pt/self-hosted-environments) também lê o arquivo de configurações gerenciadas em sua imagem de runner. [Como o Claude Code combina fontes gerenciadas](https://code.claude.com/docs/pt/managed-settings.md#how-claude-code-combines-managed-sources) diz quando esse arquivo se aplica.
* **`/config`**: no seu navegador em claude.ai/code, abre **Settings > Code**. Para alterar uma configuração para uma sessão na nuvem, defina uma [variável de ambiente](https://code.claude.com/docs/pt/cloud-environments.md#set-environment-variables) no ambiente. Em uma sessão que lê o `.claude/settings.json` do seu repositório, você pode, em vez disso, fazer commit da chave nesse arquivo.

[O que é transferido de sua configuração](https://code.claude.com/docs/pt/cloud-environments.md#what-carries-over-from-your-setup) lista o resto: `CLAUDE.md`, skills, servidores MCP, plugins e credenciais.

## Próximos passos

* [Todas as configurações](https://code.claude.com/docs/pt/settings-reference.md): cada chave, com onde você a define e um exemplo
* [Arquivos de configurações de exemplo](https://code.claude.com/docs/pt/settings-example.md): um arquivo pessoal, um arquivo de equipe e um arquivo gerenciado de uma organização
* [Configurar permissões](https://code.claude.com/docs/pt/permissions.md): regras allow, ask e deny, e o que o Claude Code executa sem perguntar
* [Variáveis de ambiente](https://code.claude.com/docs/pt/env-vars.md): as variáveis que o Claude Code lê e o bloco `env`
* [Depure sua configuração](https://code.claude.com/docs/pt/debug-your-config.md): quando uma configuração não se aplica
* [Referência do diretório Claude](https://code.claude.com/docs/pt/claude-directory.md): cada arquivo que o Claude Code lê, incluindo subagents, servidores MCP, plugins e `CLAUDE.md`
