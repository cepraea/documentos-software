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

# Adicionar componentes a um plugin

> Adicione skills, hooks, servidores MCP e outros tipos de componentes a um plugin Claude Code, com um exemplo que valida cada um.

Um plugin Claude Code é construído a partir de componentes, como skills, agentes, hooks e servidores MCP. Cada componente tem uma pasta padrão no plugin, uma chave de manifesto opcional em `.claude-plugin/plugin.json` que substitui ou adiciona àquela pasta, e um nome que o usuário vê. Para cada tabela de campos completa da chave, consulte a [referência de manifesto](https://code.claude.com/docs/pt/plugins/manifest-reference.md#fields).

Use esta página para adicionar um componente a um plugin que já carrega.

Depois de adicionar um componente, execute `/reload-plugins` em uma sessão em execução ou inicie uma nova para que Claude Code o carregue. Para verificar o arquivo do componente antes de carregá-lo, execute [`claude plugin validate .`](https://code.claude.com/docs/pt/plugins/cli-reference#plugin-validate) no seu shell a partir do diretório do plugin.

> [!NOTE]
>
> Estes casos são cobertos em outras páginas:
>
> * **Construindo seu primeiro plugin**: comece com [Criar um plugin](https://code.claude.com/docs/pt/plugins/create.md)
> * **Instalando o plugin de outra pessoa**: consulte [Instalar plugins](https://code.claude.com/docs/pt/plugins/install.md)
> * **Os usuários do seu plugin estão em claude.ai ou em Cowork**: um conjunto diferente de componentes carrega lá. Consulte [Estrutura de plugin e testes](https://claude.com/docs/plugins/build) e a [tabela de suporte de componentes](https://claude.com/docs/plugins/platform-support#compare-component-support-by-app)

## Explorar o diretório do plugin

O explorador mostra um plugin de exemplo, `my-plugin`, que tem estes componentes em suas localizações padrão:

* Uma skill de revisão e um comando `about`
* Um subagente de revisão de segurança
* Um hook que formata arquivos após Claude editá-los, e a pasta `scripts/` que ele chama
* Um monitor de log
* Um estilo de saída e um tema de cor
* Um workflow de auditoria de rotas
* Um executável `hello-plugin`
* Um servidor MCP local e um servidor de linguagem Go

Cada arquivo é o menor exemplo válido de seu formato, lá para mostrar a forma em vez de ser útil: uma skill ou agente real carrega instruções completas e frequentemente arquivos de suporte, e um hook ou monitor real faz trabalho real. As seções após o explorador usam os mesmos arquivos que seus exemplos e vinculam a versões mais completas. Selecione um arquivo ou pasta para ler para que serve, veja o que entra nele e encontre a seção que o cobre.

my-plugin/

O [manifesto](https://code.claude.com/docs/pt/plugins/manifest-reference.md) é o arquivo `plugin.json` no diretório `.claude-plugin/` de um plugin. Ele contém os metadados do plugin e os valores `userConfig` que Claude Code solicita ao usuário. Claude Code carrega um plugin sem um. Dentro do arquivo, apenas `name` é obrigatório. Neste, `description` é o texto que os usuários veem para o plugin em `/plugin`, e `version` mantém os usuários nessa versão até você alterá-la:

```json theme={null}
{
  "name": "my-plugin",
  "version": "1.0.0",
  "description": "Review, formatting, and database tools for this team"
}
```

Uma [skill](https://code.claude.com/docs/pt/skills.md) é um arquivo `SKILL.md`. Salve cada skill em seu próprio diretório em `skills/`. Claude lê a `description` de cada skill, e quando o que o usuário pede corresponde a ela, como pedir a Claude para revisar um pull request aqui, Claude carrega as instruções da skill e as segue. O usuário também pode executá-la diretamente como `/my-plugin:review`:

```markdown theme={null}
---
description: Reviews a pull request for style and test coverage. Use when asked to review code.
---

Review the changed files. Report style problems first, then missing tests.
```

Um comando é um único arquivo Markdown que o usuário executa por nome. Comandos são o formato mais antigo: uma skill é executada por nome da mesma forma e também pode carregar arquivos de suporte em seu próprio diretório, então escreva novos como skills e mantenha `commands/` para arquivos que você já tem. Este arquivo se torna `/my-plugin:about` e usa o mesmo frontmatter que uma skill:

```markdown theme={null}
---
description: Summarize the repository
---

Summarize what this repository does in three sentences.
```

Um [subagente](https://code.claude.com/docs/pt/sub-agents.md) é um assistente separado, com suas próprias instruções e sua própria janela de contexto, ao qual Claude pode delegar uma tarefa e do qual obtém um resultado. Cada arquivo Markdown em `agents/` define um: o frontmatter o nomeia e diz quando usá-lo, e o corpo é seu prompt do sistema. Este é nomeado `my-plugin:security-reviewer`, e o usuário pode invocá-lo com `@agent-my-plugin:security-reviewer`:

```markdown theme={null}
---
name: security-reviewer
description: Reviews code changes for security issues. Use after edits to authentication or input handling.
model: sonnet
---

You are a security reviewer. Read the changed files and report injection, authentication, and secrets-handling risks.
```

Um [hook](https://code.claude.com/docs/pt/hooks-guide.md) executa algo automaticamente em um ponto do ciclo de vida do Claude Code, como após cada edição de arquivo: um comando shell, uma solicitação HTTP, uma chamada de ferramenta MCP, um prompt para um modelo ou um subagente. Salve os hooks do plugin em `hooks/hooks.json` na raiz do plugin. Este executa o `scripts/format.sh` do plugin após Claude escrever ou editar um arquivo:

```json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "\"${CLAUDE_PLUGIN_ROOT}/scripts/format.sh\""
          }
        ]
      }
    ]
  }
}
```

Um monitor é um comando shell que Claude Code inicia em segundo plano quando a sessão inicia e mantém em execução até que ela termine. O que ele imprime chega a Claude como notificações. Um campo `when` pode, em vez disso, iniciá-lo na primeira vez que uma skill nomeada é executada. Este monitora um log de erros:

```json theme={null}
[
  {
    "name": "error-log",
    "command": "tail -F ./logs/error.log",
    "description": "Application error log"
  }
]
```

Um plugin pode incluir [estilos de saída](https://code.claude.com/docs/pt/output-styles.md), que alteram como Claude formata e expressa suas respostas. Salve cada estilo de saída como `output-styles/<name>.md`. Este aparece em `/output-style` como `my-plugin:terse`:

```markdown theme={null}
---
name: terse
description: Answer in as few words as possible
keep-coding-instructions: true
---

Keep every reply short. Skip preambles and summaries.
```

Um plugin pode incluir [temas de cor](https://code.claude.com/docs/pt/terminal-config.md#create-a-custom-theme) para a interface Claude Code. Salve cada tema como `themes/<slug>.json`. Este aparece em `/theme` como `Dracula`, marcado como de `my-plugin`:

```json theme={null}
{
  "name": "Dracula",
  "base": "dark",
  "overrides": {
    "claude": "#bd93f9",
    "error": "#ff5555"
  }
}
```

A pasta `workflows/` contém arquivos `.js` de [workflow](https://code.claude.com/docs/pt/workflows.md): um bloco `meta`, depois um corpo de script que orquestra vários subagentes. Este é executado como `/my-plugin:audit-routes`:

```javascript theme={null}
export const meta = {
  name: 'audit-routes',
  description: 'Audit every route handler for missing auth checks',
}

const found = await agent('List every .ts file under src/routes/.', {
  schema: { type: 'object', required: ['files'], properties: { files: { type: 'array', items: { type: 'string' } } } },
})

const audits = await pipeline(found.files, file =>
  agent(`Audit ${file} for missing authentication checks.`, { label: file }),
)

return audits.filter(Boolean)
```

`bin/` é como um plugin envia uma ferramenta de linha de comando. Enquanto o plugin está habilitado, Claude Code coloca esta pasta no `PATH` do shell em que executa comandos, para que Claude, ou as instruções de uma skill, possam executar a ferramenta por nome sem o usuário instalar nada. Com este [executável](#executables) em vigor, `hello-plugin` é um comando que Claude pode executar:

```bash theme={null}
#!/bin/bash
echo "hello from my-plugin"
```

O hook em `hooks/hooks.json` executa um script, e esta pasta é onde o exemplo o mantém. O nome `scripts/` é uma convenção, não algo que Claude Code procure: o hook aponta para o arquivo por seu caminho, `${CLAUDE_PLUGIN_ROOT}/scripts/format.sh`. Um script de formatação pode parecer assim:

```bash theme={null}
#!/bin/bash
npx prettier --write .
```

Um [servidor MCP](https://code.claude.com/docs/pt/mcp.md) fornece a Claude ferramentas de um sistema externo. Declare-o em `.mcp.json` na raiz do plugin. Este inicia um servidor local a partir de um script dentro do plugin e aparece em `/mcp` como `plugin:my-plugin:db`:

```json theme={null}
{
  "mcpServers": {
    "db": {
      "command": "node",
      "args": ["${CLAUDE_PLUGIN_ROOT}/server.js"]
    }
  }
}
```

Um servidor LSP fornece a Claude [diagnósticos e navegação de código](https://code.claude.com/docs/pt/plugins/code-intelligence.md) para uma linguagem. Declare o servidor em `.lsp.json` na raiz do plugin. Este conecta o servidor de linguagem Go para arquivos `.go`:

```json theme={null}
{
  "gopls": {
    "command": "gopls",
    "args": ["serve"],
    "extensionToLanguage": {
      ".go": "go"
    }
  }
}
```

## Adicionar cada tipo de componente

Cada seção abaixo cobre um tipo de componente: onde seus arquivos vão no plugin, um exemplo que valida, o que o usuário vê depois que o plugin carrega, e a chave de manifesto que altera a localização padrão. Adicione os que seu plugin precisa; nenhum é obrigatório.

### Skills

Uma [skill](https://code.claude.com/docs/pt/skills.md) é um arquivo `SKILL.md` que Claude pode carregar quando sua descrição corresponde à tarefa. O usuário também pode executá-la como um comando. Salve cada skill em seu próprio diretório em `skills/`:

```text theme={null}
my-plugin/
├── .claude-plugin/
│   └── plugin.json
└── skills/
    └── review/
        └── SKILL.md
```

Dê ao `SKILL.md` uma `description` para que Claude saiba quando usá-la:

```markdown skills/review/SKILL.md theme={null}
---
description: Reviews a pull request for style and test coverage. Use when asked to review code.
---

Review the changed files. Report style problems first, then missing tests.
```

Depois de carregar o plugin, `/my-plugin:review` executa a skill. O nome do comando e quem pode invocá-lo seguem estas regras:

* **Nome do comando**: `/<plugin>:<directory>`, então `skills/review/SKILL.md` em `my-plugin` é `/my-plugin:review`. Se você definir `name` no frontmatter, ele substitui o último segmento e o prefixo do plugin permanece. Consulte [como uma skill obtém seu nome de comando](https://code.claude.com/docs/pt/skills.md#how-a-skill-gets-its-command-name)
* **Quem a invoca**: Claude, o usuário ou ambos, controlado pelo frontmatter. Consulte [Controlar quem invoca uma skill](https://code.claude.com/docs/pt/skills.md#control-who-invokes-a-skill)

Você também pode colocar skills fora do diretório padrão `skills/`:

* **Diretórios adicionais**: liste-os na chave de manifesto `skills`. Eles adicionam à varredura padrão `skills/` em vez de substituí-la, diferentemente de `commands` e `agents`
* **Uma única skill na raiz do plugin**: sem diretório `skills/` e sem chave de manifesto `skills`, um `SKILL.md` na raiz do plugin carrega como uma skill. Defina `name` em seu frontmatter, porque caso contrário uma instalação de marketplace nomeia a skill com base em seu [diretório de cache](https://code.claude.com/docs/pt/plugins/loading.md#find-plugins-on-disk) em vez de seu plugin

Para incluir instruções em um plugin, escreva-as como uma skill. Claude Code não carrega um `CLAUDE.md` na raiz do plugin, e `claude plugin validate` avisa `CLAUDE.md at the plugin root is not loaded as project context`.

Se uma regra deve ser mantida sempre, como [bloquear edições em arquivos protegidos](https://code.claude.com/docs/pt/hooks-guide.md#block-edits-to-protected-files), adicione-a ao plugin como um [hook](#hooks). Para escolher entre um hook e uma skill, consulte a aba Hook vs Skill em [Comparar recursos similares](https://code.claude.com/docs/pt/features-overview.md#compare-similar-features). Se você também publica um servidor MCP, consulte [Escolher entre skills de plugin e skills de MCP](https://code.claude.com/docs/pt/mcp.md#choose-between-plugin-skills-and-mcp-skills) para decidir onde cada skill deve ficar.

Para campos de frontmatter e arquivos de suporte, consulte [Skills](https://code.claude.com/docs/pt/skills.md).

### Comandos

Um comando é um único arquivo Markdown que o usuário executa por nome, como `/my-plugin:about`.

> [!NOTE]
>
> Comandos são o formato mais antigo, e [skills](#skills) os superam para novo trabalho. Uma skill é executada por nome da mesma forma, e também pode carregar arquivos de suporte em seu diretório. Mantenha `commands/` para arquivos que você está movendo de `.claude/commands/`.

Salve um comando em `commands/<file>.md` e ele se torna `/<plugin>:<file>`. Um subdiretório adiciona um segmento, então `commands/db/migrate.md` é `/my-plugin:db:migrate`.

Arquivos de comando usam o mesmo frontmatter que skills.

#### Definir comandos no manifesto

Você só precisa disso se quiser manter arquivos de comando em algum lugar diferente de `commands/`, ou para definir um comando curto dentro de `plugin.json` sem um arquivo Markdown separado. Defina a chave de manifesto `commands`, e Claude Code a lê em vez de varrer `commands/`. A chave usa um caminho, uma matriz de caminhos ou um objeto que mapeia cada nome de comando para um arquivo `source` ou `content` inline.

Este manifesto define `/my-plugin:about` inline, sem arquivo Markdown:

```json .claude-plugin/plugin.json theme={null}
{
  "name": "my-plugin",
  "commands": {
    "about": {
      "content": "Summarize what this repository does in three sentences.",
      "description": "Summarize the repository"
    }
  }
}
```

Carregue o plugin e execute `/my-plugin:about` na sessão para confirmar que carregou.

Para a sintaxe completa da chave, consulte [`commands`](https://code.claude.com/docs/pt/plugins/manifest-reference#commands).

### Agentes

Um [subagente](https://code.claude.com/docs/pt/sub-agents.md) é um assistente separado, com suas próprias instruções e janela de contexto, ao qual Claude pode delegar uma tarefa. Cada arquivo Markdown em `agents/` define um:

```markdown agents/security-reviewer.md theme={null}
---
name: security-reviewer
description: Reviews code changes for security issues. Use after edits to authentication or input handling.
model: sonnet
---

You are a security reviewer. Read the changed files and report injection, authentication, and secrets-handling risks.
```

Este agente é nomeado `my-plugin:security-reviewer`, e o usuário pode [invocá-lo explicitamente](https://code.claude.com/docs/pt/sub-agents.md#invoke-subagents-explicitly) com `@agent-my-plugin:security-reviewer`. A forma do nome é `<plugin>:<name>`, onde `<name>` vem do campo `name` do frontmatter, ou do nome do arquivo quando esse campo está ausente.

A chave `agents` substitui a varredura `agents/`.

#### Organizar agentes em subpastas

Você pode colocar arquivos de agente do plugin em subpastas de `agents/`. Claude Code [os carrega recursivamente](https://code.claude.com/docs/pt/sub-agents.md#choose-the-subagent-scope) e une o nome do plugin, cada nome de subpasta e o nome do arquivo com dois-pontos para formar o nome com escopo do agente. Por exemplo, `agents/review/security.md` em um plugin nomeado `my-plugin` carrega como `my-plugin:review:security`. Duas configurações alteram esse nome:

* Frontmatter `name`: ele substitui apenas o nome do arquivo, então `name: audit` em `agents/review/security.md` carrega como `my-plugin:review:audit`
* Campo de manifesto [`agents`](https://code.claude.com/docs/pt/plugins/manifest-reference#fields): um arquivo que você lista lá carrega sem nomes de subpasta, então `"agents": "./custom/review/security.md"` carrega como `my-plugin:security`

#### Campos de frontmatter em agentes de plugin

O frontmatter de um agente de plugin segue estas regras:

* **Campos suportados**: `name`, `description`, `model`, `effort`, `maxTurns`, `autoCompactWindow`, `tools`, `disallowedTools`, `skills`, `memory`, `background`, `omitClaudeMd`, `isolation`, `color` e a chave `cacheTtl` de `experimental`. O único valor `isolation` válido é `"worktree"`. Consulte [campos de frontmatter suportados](https://code.claude.com/docs/pt/sub-agents.md#supported-frontmatter-fields) para saber o que cada um faz
* **Campos ignorados**: `permissionMode`, `hooks`, `mcpServers` e `initialPrompt`. Um arquivo de agente não pode adicionar hooks ou servidores MCP por conta própria, então adicione-os como plugin [hooks](#hooks) e [servidores MCP](#mcp-servers) em vez disso
* **Um `name` com mais de 256 caracteres**: Claude Code o ignora e nomeia o agente com base em seu arquivo, como faz quando o campo está ausente
* **Frontmatter que não pode ser analisado**: o agente ainda pode carregar, com todos os campos ignorados. Nesse caso, é nomeado com base no arquivo, e sua descrição diz `Agent from my-plugin plugin`. Execute [`claude plugin validate`](https://code.claude.com/docs/pt/plugins/cli-reference#plugin-validate) no seu shell para encontrar esses arquivos

Para saber o que cada campo faz e as regras de precedência, consulte [Subagentes](https://code.claude.com/docs/pt/sub-agents.md#supported-frontmatter-fields).

### Hooks

Um [hook](https://code.claude.com/docs/pt/hooks-guide.md) executa algo automaticamente em um ponto do ciclo de vida do Claude Code, como após cada edição de arquivo: um comando shell, uma solicitação HTTP, uma chamada de ferramenta MCP, um prompt para um modelo ou um subagente. Salve os hooks do plugin em `hooks/hooks.json` na raiz do plugin, sob uma chave `"hooks"` de nível superior, na mesma forma que o objeto `hooks` em `settings.json`. Isso permite copiar um hook de configurações existente sem alterações.

Este hook executa um script agrupado após cada `Write` ou `Edit`:

```json hooks/hooks.json theme={null}
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Write|Edit",
        "hooks": [
          {
            "type": "command",
            "command": "\"${CLAUDE_PLUGIN_ROOT}/scripts/format.sh\""
          }
        ]
      }
    ]
  }
}
```

Salve o script em `scripts/format.sh` e torne-o executável.

Carregue o plugin e peça a Claude para editar um arquivo. Um hook `PostToolUse` que sai com 0 não mostra nada na transcrição, então confirme que foi executado com [log de depuração](https://code.claude.com/docs/pt/hooks.md#debug-hooks) ou pelo que o script em si altera.

Hooks em `hooks/hooks.json` e na chave de manifesto `hooks` ambos carregam. Para cada evento e sua carga útil, consulte [Eventos de hook](https://code.claude.com/docs/pt/hooks.md#hook-events).

Quando outro plugin habilitado tem o mesmo nome, um dos dois registra seus hooks de `hooks/hooks.json` e os do outro ficam de fora. Consulte [Hooks quando dois plugins habilitados compartilham um nome](https://code.claude.com/docs/pt/plugins/loading.md#hooks-when-two-enabled-plugins-share-a-name) para saber qual deles, e para a nota em `/plugin` que informa isso a você.

Para escrever hooks como funções JavaScript que são executadas dentro do Claude Code e podem desenhar em sua interface, liste um arquivo de módulo sob uma chave `modules` no mesmo `hooks/hooks.json`. Um plugin com um é um mod. Consulte [Criar um mod](https://code.claude.com/docs/pt/plugins/mods/create.md).

#### Quando os hooks do plugin disparam

Os hooks de um plugin não esperam que uma das skills ou comandos do plugin seja usada. Claude Code os registra quando uma sessão carrega o plugin, e eles disparam em seus eventos a partir de então. Para limitar quando um hook é executado, restrinja seu `matcher`.

Se um hook nunca dispara, consulte [hooks que não disparam](https://code.claude.com/docs/pt/plugins/troubleshooting.md#failed-to-load-hooks-from-and-hooks-that-dont-fire).

#### Ambiente, aspas e correspondência de ferramentas MCP

O ambiente do hook, as aspas em `${CLAUDE_PLUGIN_ROOT}` e os matchers para as próprias ferramentas MCP do plugin funcionam da seguinte forma:

* **Ambiente**: cada processo de hook recebe `CLAUDE_PLUGIN_ROOT` e `CLAUDE_PLUGIN_DATA` em seu ambiente, mais `CLAUDE_PLUGIN_OPTION_<KEY>` para cada valor de [configuração do usuário](#user-configuration), para que seu script possa lê-los de lá
* **Aspas**: quando `command` não tem `args`, ele é executado através de um shell, então envolva o caminho `${CLAUDE_PLUGIN_ROOT}` em aspas duplas, como o exemplo `hooks/hooks.json` em [Hooks](#hooks) faz, para manter o caminho expandido como uma palavra de shell. Quando você passa `args` em vez disso, cada elemento é passado como um argumento sem shell e não precisa de aspas. Consulte [forma exec e forma shell](https://code.claude.com/docs/pt/hooks.md#exec-form-and-shell-form)
* **Correspondência das próprias ferramentas MCP do plugin**: uma ferramenta de um [servidor MCP que este plugin declara](#mcp-servers) é nomeada `mcp__plugin_<plugin>_<server>__<tool>`, então escreva esse nome completo no matcher. Um matcher apenas no nome do servidor nunca dispara. Consulte [Corresponder ferramentas MCP](https://code.claude.com/docs/pt/hooks.md#match-mcp-tools)

### Servidores MCP

Um servidor MCP fornece a Claude ferramentas de um sistema externo. Declare-o em `.mcp.json` na raiz do plugin, na mesma forma que um [`.mcp.json` de projeto](https://code.claude.com/docs/pt/mcp#project-scope). Este `.mcp.json` declara um servidor nomeado `db`:

```json .mcp.json theme={null}
{
  "mcpServers": {
    "db": {
      "command": "node",
      "args": ["${CLAUDE_PLUGIN_ROOT}/server.js"]
    }
  }
}
```

Você também pode omitir o wrapper `mcpServers` e colocar `db` no nível superior do arquivo.

Carregue o plugin e execute `/mcp` para confirmar que o servidor aparece como `plugin:my-plugin:db`.

`claude plugin validate` verifica `.mcp.json` e relata uma entrada de servidor que Claude Code descartaria no tempo de carregamento como um erro. Requer Claude Code v2.1.281 ou posterior.

Para onde uma entrada ruim aparece no tempo de carregamento, consulte [Servidores MCP que não iniciam](https://code.claude.com/docs/pt/plugins/troubleshooting.md#invalid-mcp-server-config-for-and-mcp-servers-that-dont-start).

A chave de manifesto `mcpServers` usa um mapa de servidor inline, um caminho para um arquivo JSON ou uma matriz daqueles. Quando um servidor de manifesto tem o mesmo nome que um em `.mcp.json`, o servidor de manifesto o substitui.

#### Alcançar usuários em claude.ai e Cowork

Um servidor stdio local, como o servidor `db` em [Servidores MCP](#mcp-servers), é executado em Claude Code e em uma sessão Cowork que é executada em sua máquina no aplicativo Claude Desktop, mas não em claude.ai. Para alcançar usuários lá também, referencie um servidor remoto por sua URL `https://`, que claude.ai e Cowork oferecem ao usuário como um conector, como [Agrupar um conector MCP com sua skill](https://claude.com/docs/plugins/build#bundle-an-mcp-connector-with-its-skill) mostra.

#### Nomes de servidor, nomes de ferramentas e recarregamentos

Os nomes do servidor, substituição de variáveis e comportamento de recarga seguem estas regras:

* **Nome do servidor**: `plugin:<plugin>:<server>`, então o servidor `db` em `my-plugin` é `plugin:my-plugin:db` em `/mcp`. Use a mesma forma para nomear o servidor em um [hook `mcp_tool`](https://code.claude.com/docs/pt/hooks#mcp-tool-hook-fields)
* **Nomes de ferramentas**: `mcp__plugin_<plugin>_<server>__<tool>`, então uma ferramenta `query` naquele servidor `db` é `mcp__plugin_my-plugin_db__query`. Esse é o nome a usar em [regras de permissão](https://code.claude.com/docs/pt/permissions.md) e [matchers de hook](#hooks)
* **Substituição**: `${CLAUDE_PLUGIN_ROOT}` e as outras [variáveis de caminho](#path-variables-and-persistent-data) são substituídas em `command`, `args` e `env`. Não são necessárias aspas em `args`, porque cada elemento é passado como um argumento
* **Recarga**: quando o usuário executa `/reload-plugins` e [o recarga se aplica](https://code.claude.com/docs/pt/plugins/cli-reference.md#reloads-that-change-mcp-tools), um servidor cuja configuração não foi alterada mantém sua conexão. Um servidor cuja configuração mudou se reconecta, e um que você removeu se desconecta

#### Incluir um servidor MCPB empacotado

A chave `mcpServers` também aceita um servidor empacotado como um [arquivo MCPB](https://github.com/modelcontextprotocol/mcpb), cuja extensão é `.mcpb` ou a mais antiga `.dxt`. Aponte a chave para o arquivo, como um caminho dentro do plugin ou uma URL `https://`:

```json .claude-plugin/plugin.json theme={null}
{
  "name": "my-plugin",
  "mcpServers": "./servers/db.mcpb"
}
```

O servidor usa seu nome do `name` no manifesto do pacote.

Um manifesto próprio do pacote pode declarar configurações que o servidor precisa do usuário em um bloco `user_config`. Um servidor agrupado com uma configuração obrigatória que não tem valor salvo não inicia. A aba **Errors** de `/plugin` mostra `Bundled MCP server "<name>" was not started: it needs configuration`.

Os usuários fornecem os valores de uma de duas maneiras:

* **Em `/plugin`**: para um plugin de um marketplace, selecione-o na aba **Installed** e escolha **Configure**
* **Na instalação, a partir do shell**: passe [`--config <server>.<key>=<value>`](https://code.claude.com/docs/pt/plugins/cli-reference#plugin-install) para `claude plugin install`. Requer Claude Code v2.1.285 ou posterior, e funciona apenas para um pacote empacotado dentro do plugin.

Para transportes e autenticação, consulte [MCP](https://code.claude.com/docs/pt/mcp.md#plugin-provided-mcp-servers).

### Servidores LSP

Um servidor LSP fornece a Claude diagnósticos e navegação de código para uma linguagem. Se um [plugin oficial de inteligência de código](https://code.claude.com/docs/pt/plugins/code-intelligence.md) já cobre sua linguagem, instale esse em vez de escrever um. Caso contrário, declare o servidor em `.lsp.json` na raiz do plugin:

```json .lsp.json theme={null}
{
  "gopls": {
    "command": "gopls",
    "args": ["serve"],
    "extensionToLanguage": {
      ".go": "go"
    }
  }
}
```

O arquivo mapeia cada nome de servidor diretamente para sua configuração, sem objeto wrapper ao redor do mapa. `command` é o nome do binário, com seus argumentos em `args`. `extensionToLanguage` precisa de pelo menos uma extensão, cada uma começando com `.`.

Um arquivo `.lsp.json` inválido ainda passa no comando `claude plugin validate`. Para verificar o arquivo, carregue o plugin e abra a aba **Errors** de `/plugin`. Se alguma entrada for inválida, você verá `Invalid LSP server config for ".lsp.json"` e Claude Code ignorará o arquivo.

Seu plugin configura a conexão mas não instala o binário do servidor, e cada extensão de arquivo obtém um servidor:

* **Binário ausente**: Claude Code inicia `command` por nome do `PATH` do usuário. Quando o binário não está lá, o servidor falha ao iniciar e `claude --debug` registra `LSP server <name> failed to start`
* **Conflitos de extensão**: quando dois servidores habilitados reivindicam a mesma extensão, o primeiro registrado manipula esses arquivos e o outro não é usado para eles, se os servidores vêm de um plugin ou dois. A aba **Errors** de `/plugin` mostra o aviso `LSP server "<name>" is not used for <ext> files`

A chave de manifesto `lspServers` usa o mesmo mapa inline, um caminho para um arquivo JSON ou uma matriz daqueles, e seus servidores adicionam aos em `.lsp.json`. Quando um servidor de manifesto tem o mesmo nome que um em `.lsp.json`, o servidor de manifesto o substitui.

Para `transport`, timeouts, reinicializações e os outros campos, consulte [`lspServers`](https://code.claude.com/docs/pt/plugins/manifest-reference#lspservers).

Envie a saída de log para stderr, não stdout. Claude Code lê stdout de um servidor apenas como mensagens de protocolo e aceita cabeçalhos de mensagem até 64 KiB e um corpo de mensagem até 32 MiB.

Claude Code desconecta um servidor que excede qualquer limite ou escreve saída não-protocolo para stdout, e conta a desconexão como uma falha para `restartOnCrash` e `maxRestarts`. Quando você executa com `--debug`, Claude Code escreve um erro nomeando a causa para o log de depuração.

#### Configurar um servidor de linguagem lento

Se o seu servidor de linguagem inicia lentamente, omita `startupTimeout` da [entrada `.lsp.json` ou `lspServers`](https://code.claude.com/docs/pt/plugins/manifest-reference#lspservers) do servidor e defina `requestTimeout` com um valor maior que o tempo que ele leva para responder à requisição de inicialização. Se você não definir `requestTimeout`, as requisições atingem o timeout após `60000` milissegundos. O resultado de uma inicialização lenta depende de você ter definido ou não `startupTimeout`:

* **Não definido**: as requisições aguardam o servidor. Se ele levar mais do que `requestTimeout` para iniciar, as chamadas da [ferramenta LSP](https://code.claude.com/docs/pt/tools-reference.md#lsp-tool-behavior) de Claude retornam imediatamente um erro `is still starting` até que ele esteja pronto.
* **Definido**: se o servidor não iniciar dentro de `startupTimeout`, a requisição em espera falha e Claude Code para o servidor. Claude Code o reinicia na próxima requisição, até `maxRestarts` vezes, que é três por padrão. Se a última reinicialização também atingir o timeout, ou se você definir `restartOnCrash` como `false`, o servidor permanece parado até você executar `/reload-plugins`.

### Executáveis

Arquivos em `bin/` na raiz do plugin estão no `PATH` do shell da ferramenta Bash enquanto o plugin está habilitado, para que Claude possa executá-los como comandos simples. Um comando que Claude executa com a [ferramenta PowerShell](https://code.claude.com/docs/pt/tools-reference.md#powershell-tool) fora do [sandbox](https://code.claude.com/docs/pt/sandboxing.md) também os encontra em seu `PATH`, e um comando PowerShell em sandbox não os encontra. Adicione um script executável:

```bash bin/hello-plugin theme={null}
#!/bin/bash
echo "hello from my-plugin"
```

Torne-o executável com `chmod +x bin/hello-plugin` e carregue o plugin. Quando você pede a Claude para executar `hello-plugin`, o resultado da ferramenta Bash mostra a saída do script.

Diretórios `bin/` de plugin vêm após as entradas `PATH` do próprio usuário, então um plugin não pode sombrear `git`, `ls` ou outro comando do sistema.

claude.ai e Cowork não instalam um plugin que tem um diretório `bin/` de nível superior, incluindo um que você [distribui através das configurações da organização claude.ai](https://claude.com/docs/plugins/org-sync#keep-executables-out-of-the-top-level-bin-directory).

### Temas e estilos de saída

Um plugin pode incluir temas de cor e estilos de saída. Ambos aparecem nos mesmos seletores que os do usuário. Para qualquer um, definir a chave de manifesto substitui a varredura de pasta.

| Componente | Salvar como | Formato | Aparece em | Chave de manifesto |
| :- | :- | :- | :- | :- |
| Tema | `themes/<slug>.json` | O formato de [arquivo de tema personalizado](https://code.claude.com/docs/pt/terminal-config.md#create-a-custom-theme) que os usuários escrevem em `~/.claude/themes/` | `/theme`, sob o `name` do arquivo | `experimental.themes` |
| Estilo de saída | `output-styles/<name>.md` | O formato de [estilo de saída personalizado](https://code.claude.com/docs/pt/output-styles.md#create-a-custom-output-style), com frontmatter `name` e `description` | `/output-style`, como `<plugin>:<name>` | `outputStyles` |

Temas de plugin são somente leitura, então quando um usuário edita um em `/theme`, a edição é salva como uma cópia no diretório de temas próprio.

Este tema recolore a cor de destaque do prompt e o texto de erro na predefinição escura:

```json themes/dracula.json theme={null}
{
  "name": "Dracula",
  "base": "dark",
  "overrides": {
    "claude": "#bd93f9",
    "error": "#ff5555"
  }
}
```

### Canais

Um [canal](https://code.claude.com/docs/pt/channels.md) permite que um sistema externo, como um aplicativo de chat, envie mensagens para uma sessão. Em um plugin, um canal é um dos servidores MCP mais uma entrada `channels` que se vincula a ele e pode solicitar sua própria configuração. Este manifesto vincula um canal a um servidor `telegram` e solicita um token de bot:

```json .claude-plugin/plugin.json theme={null}
{
  "name": "my-plugin",
  "mcpServers": {
    "telegram": {
      "command": "node",
      "args": ["${CLAUDE_PLUGIN_ROOT}/server.js"],
      "env": { "BOT_TOKEN": "${user_config.bot_token}" }
    }
  },
  "channels": [
    {
      "server": "telegram",
      "userConfig": {
        "bot_token": {
          "type": "string",
          "title": "Bot token",
          "description": "Telegram bot token",
          "sensitive": true
        }
      }
    }
  ]
}
```

`server` deve corresponder a uma chave em `mcpServers`. O `userConfig` por canal usa a mesma forma que a chave [`userConfig` de nível superior](#user-configuration).

Para o que o servidor deve implementar e como os usuários habilitam um plugin de canal, consulte [Empacotar como um plugin](https://code.claude.com/docs/pt/channels-reference.md#package-as-a-plugin) na referência de canais. Para a tabela de campos, consulte [`channels`](https://code.claude.com/docs/pt/plugins/manifest-reference#channels).

### Monitores

Um monitor é um comando shell que é executado em segundo plano para toda a sessão. O que ele imprime chega a Claude como notificações, para que Claude possa reagir a um log ou mudança de status sem ser solicitado a observá-lo. Salve as entradas em `monitors/monitors.json`:

```json monitors/monitors.json theme={null}
[
  {
    "name": "error-log",
    "command": "tail -F ./logs/error.log",
    "description": "Application error log"
  }
]
```

O comando é executado em um shell, no diretório de trabalho atual da sessão. Ele é executado com todas as suas permissões de usuário e fora do [sandbox](https://code.claude.com/docs/pt/sandboxing.md).

O comando de um monitor é limitado em onde inicia e o que pode referenciar:

* **Sessões interativas**: monitores de plugin não iniciam em modo não interativo com a flag `-p`
* **Versão mínima**: no Amazon Bedrock, Claude Platform on AWS, Agent Platform do Google Cloud ou Microsoft Foundry, ou com `DISABLE_TELEMETRY` ou `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` definida, os monitores requerem Claude Code v2.1.310 ou posterior. O requisito se aplica quando a [busca de feature flags](https://code.claude.com/docs/pt/env-vars.md#features-that-need-feature-flag-fetching) está desativada
* **Sem configuração do usuário**: `command` obtém as [variáveis de caminho](#path-variables-and-persistent-data) e `${ENV_VAR}` do ambiente, mas nunca `${user_config.*}`. Um monitor que referencia um não inicia, e processos de monitor não recebem `CLAUDE_PLUGIN_OPTION_<KEY>` também
* **Desabilitação no meio da sessão**: se você desabilitar um plugin no meio da sessão, Claude Code não para monitores que já estão em execução. Eles param quando a sessão termina

A chave de manifesto `experimental.monitors` usa a mesma matriz inline ou um caminho para um arquivo JSON, e é lida em vez de `monitors/monitors.json`.

Para o gatilho `when` e os outros campos, consulte [`monitors`](https://code.claude.com/docs/pt/plugins/manifest-reference#monitors).

## Solicitar ao usuário valores de configuração

Declare os valores que seu plugin precisa do usuário na chave de manifesto `userConfig`, para que os usuários não editem `settings.json` eles mesmos. Cada opção aparece em um diálogo com seu `title` como o rótulo e sua `description` abaixo.

Defina `"sensitive": true` para um token ou senha. O diálogo então mascara a entrada, e o valor é armazenado no [armazenamento de credenciais do Claude Code](https://code.claude.com/docs/pt/settings-reference.md#pluginconfigs) em vez de `settings.json`.

Este manifesto solicita um endpoint e um token:

```json .claude-plugin/plugin.json theme={null}
{
  "name": "my-plugin",
  "userConfig": {
    "api_url": {
      "type": "string",
      "title": "API URL",
      "required": true,
      "description": "Base URL of your team's API"
    },
    "api_token": {
      "type": "string",
      "title": "API token",
      "required": true,
      "description": "Token for your team's API",
      "sensitive": true
    }
  }
}
```

### Quando o diálogo de configuração aparece

O diálogo de configuração abre quando o usuário faz qualquer um dos seguintes em uma sessão:

* Instala o plugin com `/plugin` ou `/plugin install`, e uma opção marcada como `required` não tem valor `default` e ainda não está definida
* Habilita o plugin da aba **Installed** em `/plugin`, e alguma opção ainda não está definida

Para abrir o mesmo diálogo a qualquer momento, o usuário executa `/plugin configure <plugin>@<marketplace>`.

Depois que o usuário instala o plugin pelo [diálogo de plugins](https://code.claude.com/docs/pt/plugins/install.md#configure-a-plugin-in-vs-code) da extensão VS Code, um formulário solicita as opções não definidas que estão marcadas como `required` e não têm valor `default`.

O comando shell `claude plugin install` nunca solicita valores `userConfig`. Para definir valores do shell, passe cada um como `--config KEY=VALUE` quando você instalar, ou redirecione um objeto JSON para [`claude plugin configure --values-stdin`](https://code.claude.com/docs/pt/plugins/cli-reference#plugin-configure) depois.

Quando opções permanecem indefinidas, `claude plugin install` imprime uma linha `userConfig options not yet set`. Para o texto exato da linha, consulte [O diálogo `userConfig` nunca aparece](https://code.claude.com/docs/pt/plugins/troubleshooting#the-userconfig-dialog-never-appears).

Para os campos de opção, onde cada valor é armazenado, como um componente referencia um valor salvo e quais campos rejeitam `${user_config.*}`, consulte [Configuração do usuário](https://code.claude.com/docs/pt/plugins/manifest-reference.md#user-configuration).

## Referenciar caminhos de plugin e armazenar dados

Você não sabe onde seu plugin será instalado, então refira-se a seus arquivos e dados através destas variáveis em vez de caminhos fixos. Elas são substituídas em conteúdo de skill, comando e agente, em comandos de hook e monitor, e em configurações de servidor MCP e LSP. Elas também são exportadas para processos de hook, MCP e LSP:

* **`${CLAUDE_PLUGIN_ROOT}`**: o diretório de instalação do plugin. Cada versão tem seu próprio [diretório de cache](https://code.claude.com/docs/pt/plugins/loading.md#find-plugins-on-disk), então o caminho muda quando o plugin é atualizado. Não escreva estado lá
* **`${CLAUDE_PLUGIN_DATA}`**: um diretório que sobrevive a atualizações, para `node_modules`, ambientes virtuais e caches. Ele se resolve para `~/.claude/plugins/data/<id>/` e é criado quando primeiro referenciado
* **`${CLAUDE_PROJECT_DIR}`**: geralmente o diretório em que a sessão foi iniciada

No caminho do diretório de dados, `<id>` é o identificador do plugin com cada caractere diferente de letras, dígitos, `_` e `-` substituído por `-`, então `my-plugin@my-marketplace` se torna `my-plugin-my-marketplace`.

No Windows, a maioria dos caminhos substituídos usa barras para frente, como em `C:/Users/you/...`. Eles mantêm suas barras invertidas nativas em um [hook no formato exec](https://code.claude.com/docs/pt/hooks.md#exec-form-and-shell-form) e em um hook que é executado pelo PowerShell, que é o shell padrão no Windows quando o Git Bash não está instalado.

### Instalar dependências no diretório de dados

Para um plugin instalado a partir de um marketplace, Claude Code instala [dependências de pacote Node.js](https://code.claude.com/docs/pt/plugins/loading.md#node-js-package-dependencies) elegíveis automaticamente quando armazena em cache o plugin, então você pode não precisar instalá-las você mesmo. Quando você precisar, este hook `SessionStart` instala `node_modules` em `${CLAUDE_PLUGIN_DATA}` na primeira execução e novamente após uma atualização alterar `package.json`:

```json hooks/hooks.json theme={null}
{
  "hooks": {
    "SessionStart": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "diff -q \"${CLAUDE_PLUGIN_ROOT}/package.json\" \"${CLAUDE_PLUGIN_DATA}/package.json\" >/dev/null 2>&1 || (cd \"${CLAUDE_PLUGIN_DATA}\" && cp \"${CLAUDE_PLUGIN_ROOT}/package.json\" . && npm install) || rm -f \"${CLAUDE_PLUGIN_DATA}/package.json\""
          }
        ]
      }
    ]
  }
}
```

Após a primeira sessão, `~/.claude/plugins/data/<id>/node_modules` existe. Um servidor MCP pode então definir `NODE_PATH` para `${CLAUDE_PLUGIN_DATA}/node_modules` em seu `env`. Para quais campos substituem qual variável, consulte [Variáveis de ambiente](https://code.claude.com/docs/pt/plugins/manifest-reference.md#environment-variables).

## Próximos passos

* [Referência de manifesto de plugin](https://code.claude.com/docs/pt/plugins/manifest-reference.md): campos `plugin.json`, regras de caminho e o layout padrão
* [Testar plugins com evals](https://code.claude.com/docs/pt/plugin-evals.md): verifique se os componentes que você adicionou alteram o comportamento de Claude da forma que você pretende
* [Publicar e distribuir um plugin](https://code.claude.com/docs/pt/plugins/publish.md): versione o plugin e coloque-o em um marketplace
* [Solucionar problemas de plugins](https://code.claude.com/docs/pt/plugins/troubleshooting.md): o que fazer quando um componente não carrega ou um hook não dispara
