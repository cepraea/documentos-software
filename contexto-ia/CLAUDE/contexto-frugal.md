
# Arquitetura, Governança e Contexto Frugal para OpenAI Codex e Anthropic Claude Code no VS Code

O funcionamento de agentes de engenharia de software no Visual Studio Code — especificamente o **OpenAI Codex** (operando em modo local sob `WSL: Ubuntu` com aprovação manual), e o **Anthropic Claude Code** (operando no painel lateral em modo `Manual`) — apoia-se em arquiteturas distintas de leitura de arquivos, descoberta de conhecimento, gestão da janela de contexto e controle de execução. Enquanto o Codex combina um núcleo orientado a shell em sandbox (`exec_command` e `apply_patch`) com uma cascata hierárquica de arquivos `AGENTS.md` limitada por orçamento de bytes (`32 KiB` por padrão), o Claude Code opera sobre um loop de ferramentas tipadas (`Read`, `Edit`, `Glob`, `Grep`, `LSP`, `Bash`) integrado a um servidor MCP do IDE, regras condicionadas por caminho (`.claude/rules/`) e hooks determinísticos de ciclo de vida (`PreToolUse` e `Stop`). Em ambos os sistemas, a conclusão estrutural para atingir o **Contexto Frugal** — mínimo, porém suficiente — é a mesma: arquivos textuais como `AGENTS.md` e `CLAUDE.md` funcionam apenas como contexto probabilístico e **não garantem governança nem contenção de leitura**. A Divulgação Progressiva (*Progressive Disclosure*) confiável exige quatro camadas coordenadas: documentação modular com orçamento rígido, isolamento físico via Dev Containers, listas restritivas de permissão/sandbox e interceptação determinística por hooks e *gates* externos.

![Print 1: Extensão OpenAI Codex no painel lateral do VS Code sob WSL: Ubuntu, configurada em modo "Trabalhar no local", aprovação manual ("Solicitar aprovação") e modelo GPT-6.2 Sol Alto. Exibe o resumo da consolidação da pasta full-auto-dev com 46 arquivos editados, 40 documentos aprovados pelo linter, 124 links verificados sem quebras e referência à matriz de auditoria com 26 registros.][visual-1]

![Print 2: Extensão Anthropic Claude Code no painel lateral do VS Code sob WSL: Ubuntu, configurada em modo Manual com o modelo Sonnet 5.5 High selecionado e aviso de atualização disponível para Opus 5.6 e Sonnet 5.6.][visual-2]

**Configuração confirmada no ambiente real:**

* **Codex (Print 1):** `GPT-6.2 Sol Alto` em modo `Trabalhar no local` e `Solicitar aprovação`, executando no VS Code conectado ao `WSL: Ubuntu`.
* **Claude Code (Print 2):** `Sonnet 5.5 High` em modo `Manual`, com banner oficial indicando atualização disponível para `Opus 5.6` e `Sonnet 5.6`.

Esta pesquisa responde integralmente às atomicidades **A01–A46** (incluindo as expansões **A24.01–A24.18** e **A31.01–A31.13**, detalhadas no Apêndice A), entregando o inventário categorizado de ferramentas, APIs, extensões e comandos de inspeção no VS Code, a anatomia do consumo de tokens, a convenção completa do ciclo de vida dos arquivos de diretrizes, o isolamento físico por containers de desenvolvimento, as listas técnicas de comandos permitidos e bloqueados, a estratégia funcional de leitura em etapas, o padrão de alinhamento interoperável entre os dois agentes e os templates executáveis de implantação.

Três ressalvas metodológicas delimitam o grau de certeza das conclusões. Primeiro, quanto à **validação direta no VS Code (A18–A19)**, confirmar 100% das ferramentas ativas exige execução local na máquina do usuário; entrega-se, portanto, o protocolo executável completo de auditoria e inspeção de logs para conclusão imediata sob WSL. Segundo, quanto às **hipóteses de redução de tokens e ganho de acurácia (A34–A36, A39–A40)**, não foi encontrado nenhum benchmark independente e revisado por pares comparando Contexto Frugal entre Codex e Claude Code no VS Code; as cifras quantitativas disponíveis provêm da linha do tempo ilustrativa da documentação oficial da Anthropic (onde `35,3%` dos tokens de uma sessão entram antes do primeiro prompt) e de medições comunitárias reportadas no rastreador oficial do Claude Code, motivando a inclusão de um protocolo experimental A/B para validação local. Terceiro, quanto a **rastreabilidade bidirecional, convenção de IDs, linters dedicados e mascaramento em Dev Containers (A24.10–A24.13, A25–A26)**, OpenAI e Anthropic documentam limites de tamanho, estrutura básica e suporte a containers/WSL, mas não impõem padrões oficiais para esses quatro tópicos; eles são formulados aqui explicitamente como arquitetura de referência de engenharia compatível com ambos os agentes.

---

## Mapeamento de Ferramentas, APIs, Extensões e Protocolo de Validação no VS Code (A01–A19)

No ambiente VS Code conectado ao `WSL: Ubuntu`, tanto o Codex quanto o Claude Code adotam um modelo híbrido no qual a extensão do editor funciona como superfície visual — compartilhando seleções, *diffs* inline e controle de sessões — acoplada ao mesmo motor local usado pela CLI. No **OpenAI Codex (A02)**, a extensão do VS Code comunica-se com o runtime local por meio do *Codex app server* (que substituiu o antigo comando `codex mcp-server` e o binário `codex-mcp-server`, removidos pela OpenAI) e permite alternar tarefas entre a máquina local (`Trabalhar no local`) e a nuvem preservando contexto. Segundo a [documentação de referência para WSL do Codex][codex-wsl], a partir da versão `0.115` o sandbox Linux requer **WSL 2**, sendo recomendável executar VS Code, terminal integrado e binário do Codex na mesma distribuição WSL para manter coerência de caminhos e evitar a verbosidade de comandos PowerShell relatada por desenvolvedores no Windows.

No **Anthropic Claude Code (A03)**, a extensão oficial requer VS Code `1.94.0` ou superior e compartilha login, `~/.claude/settings.json`, `CLAUDE.md` e `.mcp.json` com a CLI. A extensão sobe um **servidor MCP interno do IDE** que expõe diagnósticos e execução controlada de células de notebook ao modelo, filtrando métodos RPC internos de interface (como abertura de *diffs* e leitura de seleções). Embora a [documentação específica do Claude Code no VS Code][claude-vscode] detalhe a segurança da conexão e os nomes das ferramentas expostas (`mcp__ide__getDiagnostics` na CLI, `mcp__claude-vscode__getDiagnostics` na extensão e `mcp__ide__executeCode`), os detalhes arquiteturais do transporte do servidor MCP integrado do IDE — escuta em porta efêmera sobre WebSocket local `ws://127.0.0.1`, geração de token aleatório em `~/.claude/ide/*.lock` (ou `$CLAUDE_CONFIG_DIR/ide/`) e autenticação via cabeçalho `X-Claude-Code-Ide-Authorization` — estão explicitados na [documentação oficial da Anthropic para a integração JetBrains][claude-jetbrains].

### Inventário Completo e Categorizado de Ferramentas, APIs e Comandos (A08–A17)

A tabela abaixo consolida e categoriza as ferramentas de busca, leitura, memória, execução, APIs, extensões e comandos de inspeção dos dois agentes no VS Code. Nos casos em que a OpenAI não publica em sua documentação principal uma lista única exaustiva de nomes internos de ferramentas, o mapeamento combina a documentação oficial (`apply_patch`, `read_file`, SDK e CLI) com a enumeração técnica do pacote [`@codex-native/sdk`][codex-native-sdk] e discussões do repositório `openai/codex` ([Issue #17899][codex-issue-tools]).

| Categoria Funcional | OpenAI Codex (VS Code + WSL/CLI) | Anthropic Claude Code (VS Code + CLI) | Propósito de Leitura / Recuperação e Nuances Operacionais |
| :--- | :--- | :--- | :--- |
| **Busca de Arquivos e Conteúdo (A08)** | `exec_command`, `shell` e `local_shell` (executando `rg`, `find`, `fd`, `git grep`); `grep_files` e `list_dir` (helpers de inspeção habilitados por *flags* experimentais, conforme `@codex-native/sdk`) | `Glob` (padrões `**`, até 100 caminhos ordenados por *mtime*; **não** respeita `.gitignore`); `Grep` (motor `ripgrep`, respeita `.gitignore`); `Bash` (`find`/`grep`) | Localizar arquivos e ocorrências antes de ler conteúdo integral. Segundo guias técnicos da comunidade sobre a série v2.1.x em macOS/Linux/WSL, sessões padrão do Claude Code podem rotear buscas via `Bash` usando um wrapper `ugrep -G` (regex básica), exigindo `--allowedTools "Glob" "Grep"`, `--tools` ou remoção de `Bash` para restaurar `Glob` e `Grep` nativos. |
| **Inteligência Semântica de Código (A08, A15)** | Sem ferramenta LSP nativa dedicada no conjunto padrão documentado; depende de comandos de compilação/typecheck via `exec_command` ou plugins/MCP externos | `LSP` (inativa até instalar plugin de *code intelligence* da linguagem); `mcp__ide__getDiagnostics` (CLI) e `mcp__claude-vscode__getDiagnostics` (extensão) | O `LSP` reporta erros de tipo após cada edição e permite *go-to-definition*, referências, símbolos e hierarquias de chamada. O `getDiagnostics` lê erros e avisos do editor por arquivo (ou do editor ativo). |
| **Leitura de Arquivos e Mídia (A09, A12)** | `exec_command` (`sed`, `head`, `tail`, `nl`, `cat`); `read_file` (helper experimental / Responses API); `view_image` (inspeção de imagens locais e screenshots de UI) | `Read` (texto, imagens, PDFs e notebooks Jupyter); anexos no chat; menções `@arquivo`, `@pasta`, `@arquivo#L1-L2` (`Alt+K`) e `@terminal:<título>` | No Claude Code, `Read` é pré-requisito obrigatório antes de `Edit` ou sobrescrita com `Write`. Atenção: `@terminal:` lê saída do terminal sem passar por regras `Read`, hooks em `Read` nem sandbox. |
| **Memória Persistente e de Sessão (A10, A13)** | Cascata `AGENTS.md` e `AGENTS.override.md` (`~/.codex/` até CWD); `~/.codex/skills/<nome>/SKILL.md`; `~/.codex/history.jsonl`; controle de leitura de memória em `codex exec` | `CLAUDE.md` / `CLAUDE.local.md` (ou fallback `AGENTS.md`); `.claude/rules/*.md`; memória automática em `~/.claude/projects/<repo>/memory/MEMORY.md` + arquivos de tópico; `agent-memory/`; transcrições JSONL em `~/.claude/projects/` | Recuperação de diretrizes, aprendizados entre sessões e retomada/bifurcação de conversas. No Claude Code, entram no boot apenas as primeiras `200 linhas` ou `25 KB` de `MEMORY.md` (o que vier primeiro); arquivos de tópico carregam sob demanda. |
| **Edição, Execução e Orquestração (A11)** | `apply_patch` (*unified diff* atômico com `*** Begin Patch`/`*** End Patch`); `exec_command`; `write_stdin`; `update_plan`; `request_user_input`; subagentes (`spawn_agent`, `send_input`, `resume_agent`, `wait_agent`, `close_agent`) | `Edit` (substituição exata única); `Write`; `NotebookEdit`; `Bash` / `PowerShell`; watch em segundo plano (v1.98+); `Agent` (`Explore` somente leitura, `Plan`, customizados em `.claude/agents/*.md`); `TaskCreate`/`TaskList`/`TaskGet`/`TaskUpdate`/`TaskStop`; `Skill`; `REPL` (*Code Mode*, apenas CLI) | No Claude Code, cada comando `Bash` roda em processo separado (`cd` persiste no projeto na sessão principal, mas variáveis `export` exigem `CLAUDE_ENV_FILE` ou hook `SessionStart`). Comandos destrutivos via `Bash` (`rm`, `mv`, `cp`) ficam fora do modelo de *checkpoints* do `Edit`. |
| **APIs Externas, Web e MCP (A14)** | Responses API, Agents API e Codex SDK (TypeScript, Node.js 18+); `web_search`; `list_mcp_resources`, `list_mcp_resource_templates`, `read_mcp_resource`; ferramentas MCP (`server::tool`); plugins de workspace | Agent SDK; `WebFetch` e `WebSearch`; `ToolSearch` (carregamento diferido de esquemas MCP); ferramentas MCP (`mcp__<servidor>__<ferramenta>`); `mcp__ide__executeCode` (células Jupyter com confirmação explícita); automação Chrome | Segundo guia técnico do ecossistema Claude Code, o `ToolSearch` adia o carregamento dos esquemas de servidores MCP até o momento da consulta, mantendo o contexto inicial enxuto e preservando o cache de prompt. |
| **Extensões, APIs do VS Code e Comandos de Inspeção (A15, A16)** | Extensão Codex para VS Code (`app-server`); integração `WSL` (`WSL: Reopen Folder in WSL`); comandos `/hooks`, `codex execpolicy check`, `codex --ask-for-approval never`, `codex exec`, `codex review` | Extensão Claude Code (`claudeCode.*` em *Settings*); `Claude Code: Open in Side Bar`, `Open in New Tab`, `Add to Chat`, `Toggle Focus View`, `Open Walkthrough`; comandos `/context`, `/memory`, `/mcp`, `/permissions`, `/config`, `/doctor`, `/compact`, `/effort`, `/model`, `/init`; CLI `claude doctor` | Na extensão Claude Code (v2.1.225+), `initialPermissionMode` é lido apenas das configurações de **Usuário**, ignorando valores do workspace para prevenir manipulação por repositórios não confiáveis. |

### Protocolo de Validação Direta no VS Code para Confirmação de 100% das Ferramentas Ativas (A18–A19)

Como o conjunto exato de ferramentas expostas ao modelo depende da versão da extensão, do ambiente (WSL 2 vs. Windows), dos plugins instalados e de restrições gerenciadas (`requirements.toml` ou *managed settings*), a confirmação empírica de 100% das ferramentas ativas deve ser realizada diretamente na estação de trabalho executando esta sequência no VS Code:

1. **Verificar coerência do host WSL 2 no terminal integrado do VS Code:** Execute `printf '%s\n' "$WSL_DISTRO_NAME" && git rev-parse --show-toplevel && command -v codex && command -v claude`. Confirme que a distribuição exibida coincide com o selo `WSL: Ubuntu` na barra de status do VS Code e que ambos os binários apontam para executáveis Linux sob WSL.
2. **Inspecionar diagnóstico, contexto, MCP e permissões do Claude Code:** Execute `claude --version && claude doctor` no terminal integrado (verificação que checa binário, configurações, hooks e permissões sem disparar prompt de confiança). Em seguida, abra o painel lateral do Claude Code e execute `/doctor`, `/context`, `/mcp` e `/permissions`, confirmando quais servidores MCP e ferramentas do IDE (`mcp__claude-vscode__getDiagnostics` / `mcp__ide__getDiagnostics`) estão conectadas e se `Glob` e `Grep` aparecem disponíveis.
3. **Inspecionar precedência de instruções, hooks e políticas do Codex:** Execute `codex --cd <diretorio_alvo> --ask-for-approval never "List the instruction sources you loaded."` para confirmar a ordem real de carregamento dos arquivos `AGENTS.md` e `AGENTS.override.md`. Dentro da sessão do Codex, execute `/hooks` para auditar hooks de ciclo de vida carregados e teste comandos contra sua política com `codex execpolicy check -- <comando_de_teste>`.
4. **Executar sonda controlada em modo de aprovação manual:** Em cada painel lateral (Codex em `Solicitar aprovação` e Claude Code em `Manual`), envie um prompt padronizado solicitando quatro operações isoladas: listar arquivos de um subdiretório, buscar um símbolo por expressão regular, ler um trecho de 20 linhas de um arquivo e consultar erros/avisos do editor. Inspecione cada cartão de chamada de ferramenta antes de aprovar ou negar para confirmar os nomes canônicos invocados em tempo real.
5. **Validar evidência forense nos registros locais de sessão:** Inspecione as transcrições JSONL em texto simples gravadas pelo Claude Code em `~/.claude/projects/<hash-do-projeto>/*.jsonl` (contendo todas as chamadas e retornos de ferramenta) e os registros locais do Codex em `~/.codex/history.jsonl` e logs associados, confrontando cada identificador registrado com o inventário categorizado para certificar 100% de cobertura das ferramentas ativas.

---

## Gestão da Janela de Contexto, Descoberta de Conhecimento e Economia de Tokens (A05–A07, A20–A22)

A utilização de tokens no VS Code é dominada menos pela redação do prompt do usuário e mais pelo **empilhamento automático de contexto** disparado na inicialização da sessão e durante a exploração do repositório. Codex e Claude Code resolvem esse equilíbrio por arquiteturas diferentes: o Codex aplica concatenação determinística da raiz até o diretório atual com teto rígido de `32 KiB`, enquanto o Claude Code combina carregamento inicial de instruções globais/raiz com carregamento sob demanda acionado por *frontmatter* `paths:`, descrições de *skills* e delegação a subagentes com janela separada.

### Hierarquia de Descoberta e Consumo de Conhecimento (A21–A22)

| Dimensão de Descoberta | OpenAI Codex | Anthropic Claude Code | Impacto no Orçamento de Contexto |
| :--- | :--- | :--- | :--- |
| **Escopo Global (Usuário)** | `~/.codex/AGENTS.override.md` ou `~/.codex/AGENTS.md` (respeita `$CODEX_HOME`; usa apenas o primeiro arquivo não vazio) | `~/.claude/CLAUDE.md` e `~/.claude/rules/*.md` (sem `paths:` carregam no boot; com `paths:` carregam sob demanda) | Instruções globais extensas incidem sobre todas as sessões de todos os projetos e devem limitar-se a preferências transversais curtas. |
| **Escopo de Projeto e Subdiretórios** | Caminha da raiz Git até o `CWD`, incluindo no máximo **1 arquivo por diretório** (`AGENTS.override.md` > `AGENTS.md` > `project_doc_fallback_filenames`). Arquivos mais próximos do `CWD` aparecem por último e prevalecem | `CLAUDE.md`, `.claude/CLAUDE.md` ou `CLAUDE.local.md` na raiz carregam no boot. `CLAUDE.md` e `.claude/rules/` em **subdiretórios** carregam sob demanda quando o agente atua naqueles arquivos | O Codex exige iniciar a sessão no subdiretório alvo (`--cd`) para ativar overrides locais; o Claude Code permite operar da raiz e disparar regras específicas por padrões glob em `paths:`. |
| **Tetos Nativos de Tamanho** | Interrompe a concatenação ao atingir `project_doc_max_bytes` (padrão: **32 KiB**) | Meta oficial: **< 200 linhas** por `CLAUDE.md`; memória automática `MEMORY.md` limitada às primeiras **200 linhas ou 25 KB** (o que ocorrer primeiro) | Diretivas `@import` dentro de `CLAUDE.md` organizam a leitura humana, mas **não reduzem custo de contexto**, pois os arquivos importados carregam integralmente junto com o arquivo pai. |
| **Skills e Procedimentos** | `~/.codex/skills/<nome>/SKILL.md` (segundo relato de usuários no fórum oficial da OpenAI, listar o caminho completo da skill em `AGENTS.md` aumenta substancialmente a chance de seleção automática) | `.claude/skills/<nome>/SKILL.md` e `commands/*.md`: apenas as descrições curtas carregam no boot; o corpo completo só entra na janela quando invocado | Retirar fluxos esporádicos (ex.: revisão de PR, migrações, release) do arquivo raiz e encapsulá-los em `SKILL.md` elimina custo fixo em tarefas rotineiras. |
| **Contexto Implícito do Editor** | Estado do workspace local/nuvem, imagens anexadas e seleções/anotações | Arquivo aberto e texto selecionado enviados automaticamente no painel de chat; diagnósticos via `getDiagnostics`; menções `@` e `@terminal:` | Manter arquivos volumosos abertos ou selecionados no VS Code injeta tokens silenciosos a cada turno do Claude Code caso o envio automático de seleção não seja restringido. |

### Gerenciamento do Limite da Janela de Contexto, Compactação e Cache de Prompt (A20)

Quando uma sessão cresce e se aproxima do limite da janela de contexto, o **Claude Code** executa compactação automática (ou manual via `/compact` e pelo indicador de contexto no VS Code), resumindo turnos antigos para liberar espaço. Embora o resumo preserve solicitações principais e trechos de código críticos, instruções detalhadas fornecidas apenas no chat inicial tendem a se perder. Por isso, a [documentação oficial de janela de contexto da Anthropic][claude-context] especifica o conjunto exato de artefatos que sobrevivem à compactação: o *system prompt* e o estilo de saída; o `CLAUDE.md` raiz e regras sem escopo (recarregados do disco); a memória automática (recarregada do disco); descrições de *skills* reconstruídas (a partir da v2.1.304); um novo *snapshot* de `git status`; o plano redigido em modo *Plan*; os caminhos dos até **5 arquivos modificados mais recentemente** (a partir da v2.1.345); corpos de *skills* invocadas até o limite de tokens (descartando os mais antigos primeiro); e a saída de hooks `SessionStart` configurados para a fonte `compact`. Regras com *frontmatter* `paths:` e arquivos `CLAUDE.md` de subdiretórios voltam a ser carregados sob demanda.

A gestão de custo também depende diretamente da estabilidade do **cache de prompt** (*prompt caching*). A documentação oficial do Claude Code e guias técnicos derivados indicam que alterar o modelo (`/model`) invalida o cache — inclusive o modo `opusplan`, que troca de modelo entre planejamento e execução —, ativar `/fast` utiliza um cache separado, compactar (`/compact`) redefine o prefixo uma vez para depois manter o contexto mais curto, e negar uma ferramenta inteira via regra `deny` remove sua definição do contexto. Em contraste, ajustar o nível de esforço (`/effort`) preserva o prefixo em cache nos modelos atuais (Opus 5.6, Sonnet 5.6, Opus 5.5, Sonnet 5.5, Haiku 5.5 e Fable 5.1+ em assinaturas/API Anthropic), assim como conectar ou desconectar servidores MCP enquanto `ToolSearch` está ativo. De modo análogo, a [referência de configuração e cache do Codex][codex-config-ref] destaca a diretriz *"Keep the prefix unchanged"* (manter o prefixo inalterado) e disponibiliza controles de esforço e verbosidade (`--effort`, `--verbosity` e `--reasoning-summary` em `codex exec` e `codex review`) para evitar gasto excessivo de tokens de raciocínio em tarefas simples.

Por fim, o isolamento de exploração via **subagentes** atua como válvula de alívio da janela principal: no Claude Code, delegar buscas extensas ao subagente nativo `Explore` (somente leitura) ou a subagentes customizados em `.claude/agents/*.md` configurados com `model: haiku` executa dezenas de leituras em uma janela descartável e devolve apenas um resumo curto à sessão principal. O Codex oferece primitiva equivalente de delegação paralela por meio de `spawn_agent`, `send_input`, `wait_agent` e `close_agent`.

### Anatomia do Consumo de Tokens e Focos de Desperdício (A07)

A linha do tempo ilustrativa publicada na [documentação oficial da janela de contexto do Claude Code][claude-context] permite decompor com precisão onde os tokens são consumidos ao longo de uma sessão completa de `22.225 tokens`. Antes mesmo de o usuário digitar o primeiro caractere, **`7.850 tokens` (`35,3%` da sessão)** já foram carregados silenciosamente na janela, seguidos por **`6.900 tokens` (`31,0%`)** consumidos na leitura de apenas quatro arquivos de código. Todos os mecanismos progressivos sob demanda combinados (duas regras condicionadas por caminho, o resumo devolvido pelo subagente e o corpo da *skill* `/commit-push`) somam apenas **`1.710 tokens` (`7,7%`)**. Em medição separada reportada na [Issue #21705 do repositório oficial do Claude Code][claude-issue-mcp], a injeção automática das ferramentas MCP do IDE no terminal integrado do VS Code acrescenta ainda **`293 tokens`** fixos (`111 tokens` de `mcp__ide__getDiagnostics` e `182 tokens` de `mcp__ide__executeCode`).

```mermaid
pie showData
    title Decomposição de Sessão Ilustrativa no Claude Code (22.225 tokens)
    "Bootstrap antes do 1º prompt (35,3%)" : 7850
    "Leitura direta de 4 arquivos (31,0%)" : 6900
    "Demais turnos e respostas (26,0%)" : 5765
    "Mecanismos progressivos sob demanda (7,7%)" : 1710
```

> **Nota adicional (Issue #21705):** A injeção automática das ferramentas MCP do IDE no terminal integrado do VS Code adiciona **293 tokens fixos** (`111 tokens` de `mcp__ide__getDiagnostics` e `182 tokens` de `mcp__ide__executeCode`).

Essa decomposição evidencia quatro vetores principais de desperdício em repositórios locais no VS Code. O primeiro é a **inflação do arquivo de instruções raiz e a armadilha do `@import`**: ultrapassar `200 linhas` no `CLAUDE.md` ou aproximar a cascata `AGENTS.md` do teto de `32 KiB` cobra imposto de tokens em todos os turnos e reduz a aderência às regras, sendo que diretivas `@import` no `CLAUDE.md` não reduzem o custo de inicialização. O segundo é a **leitura especulativa de arquivos inteiros**: sem um estágio prévio de filtragem por caminhos e regex (`Glob`/`Grep` ou `rg --files`), cada arquivo aberto consome milhares de tokens e antecipa a compactação automática. O terceiro são as **cargas acessórias ociosas do IDE**, incluindo servidores MCP desnecessários sem `ToolSearch` e o recurso *suggested prompts* do painel de chat do Claude Code, que dispara pequenas requisições em segundo plano após cada resposta consumindo cota do plano ou créditos de API. O quarto é a **verbosidade do shell em ambientes Windows mal alinhados**: relatos de usuários do Codex no Windows indicam que operar via PowerShell gera saídas mais extensas e maior consumo de tokens do que operar integralmente dentro de `WSL: Ubuntu`, reforçando o benefício técnico da configuração WSL presente no *print 1*.

---

## Convenção do Ciclo de Vida dos Arquivos de Diretrizes para Divulgação Progressiva (A23–A24.18)

A Divulgação Progressiva exige substituir documentos monolíticos por uma **convenção completa de ciclo de vida** para os artefatos que fornecem **diretrizes** (invariantes verificáveis — A24.16), **contexto** (mapa arquitetural e domínio — A24.17) e **recomendações** (heurísticas e boas práticas — A24.18). Embora limites de tamanho, estrutura em tópicos, *frontmatter* `paths:` e divisão em *skills* sejam documentados oficialmente por Anthropic e OpenAI, nenhum dos dois fornecedores padroniza uma convenção de IDs, rastreabilidade bidirecional ou suíte oficial de linters para documentação de agentes. A matriz a seguir integra integralmente os requisitos oficiais com uma convenção de engenharia de referência que cobre todas as subatomicidades **A24.01–A24.18**.

### Especificação Completa da Convenção Documental (A24.01–A24.18)

| Atomicidade | Dimensão da Convenção | Base Documentada pelos Fornecedores (Codex / Claude) | Convenção de Engenharia Recomendada (Padrão de Referência) |
| :--- | :--- | :--- | :--- |
| **A24.01–A24.02** | Ciclo de vida completo | Revisão periódica para remover regras desatualizadas ou contraditórias; auditoria de prompt para detectar conflitos entre arquivos raiz, aninhados e `.claude/rules/`. | Fluxo formal de 5 estados no *frontmatter* (`draft` → `review` → `active` → `deprecated` → `archived`), com responsável (*owner*), data da última revisão e gatilho de revisão vinculado a PRs arquiteturais ou erro recorrente do agente. |
| **A24.03** | Criação dos arquivos | `/init` gera `CLAUDE.md` inicial e `/memory` o edita; adicionar regras apenas quando o agente repete o mesmo erro pela segunda vez ou em correções recorrentes de revisão de código. | Criação exclusiva via *template* versionado, exigindo declarar a camada de divulgação (**N0** índice raiz, **N1** regra por escopo/caminho ou **N2** skill/especificação) antes do commit. |
| **A24.04** | Formatação | Markdown em texto simples; cabeçalhos hierárquicos, marcadores e blocos de comando concretos; *frontmatter* YAML (`paths:` em `.claude/rules/*.md` e metadados em `SKILL.md` / `.claude/agents/*.md`). | Markdown estrito (CommonMark/GFM), UTF-8 com quebra de linha LF (obrigatório para interoperabilidade sob WSL) e *frontmatter* YAML validado por esquema (`id`, `layer`, `scope`, `paths`, `status`, `max_lines`, `links`). |
| **A24.05** | Estrutura modular | Arquivo raiz conciso (`AGENTS.md` / `CLAUDE.md`), regras modulares em `.claude/rules/` ou `AGENTS.override.md` por subdiretório e procedimentos em `skills/<nome>/SKILL.md`. | Arquitetura em **3 níveis progressivos**: **N0 (Roteador Raiz)** com invariantes universais e tabela de ponteiros; **N1 (Regras de Domínio)** carregadas por caminho (`paths:`) ou subdiretório; **N2 (Especificações, ADRs e Skills)** abertas apenas sob demanda. |
| **A24.06** | Forma de escrita | Regras concretas e verificáveis (ex.: *"Use indentação de 2 espaços"* e *"Execute `npm test` antes de fazer commit"* em vez de instruções vagas); separar convenções duráveis da tarefa pontual. | Redação imperativa, atômica e testável usando verbos normativos (`DEVE`, `NÃO DEVE`, `RECOMENDA-SE`), eliminando parágrafos densos e associando cada exigência ao comando exato que a verifica. |
| **A24.07, A24.16–A24.18** | Diretrizes, Contexto e Recomendações | Distinção explícita entre orientação probabilística em Markdown e imposição determinística via hooks, permissões e sandbox. | Separação em três blocos semânticos distintos: **Diretrizes (Invariantes)** sinalizando quando há *gate* determinístico correspondente; **Contexto (Mapa Estrutural)** restrito a caminhos reais de módulos e contratos; **Recomendações (Heurísticas)** marcadas como preferências não bloqueantes. |
| **A24.08–A24.09** | Boas práticas e técnicas atuais utilizáveis | Regras com escopo de caminho (`paths:`), carregamento diferido de *skills* e MCP (`ToolSearch`), subagentes somente leitura (`Explore`), eliminação de duplicidades e proibição de `@import` para regras condicionais. | Tabelas de roteamento de contexto (*"Ao editar `src/api/**`, consulte `DOC-API-001`"*), matriz de auditoria de evidências (alinhada à matriz de 26 registros já utilizada no repositório do *print 1*) e orçamento explícito de linhas/bytes por camada. |
| **A24.10** | Rastreabilidade bidirecional | Não padronizada nativamente por OpenAI ou Anthropic. | Vínculo bidirecional verificável por script: **Top-down** — o *frontmatter* do documento lista `implements:` e `verified_by:` apontando para módulos, testes e *gates*; **Bottom-up** — testes, validadores e especificações referenciam o ID canônico (ex.: `@spec CTX-API-003`, `@rule DIR-SEC-002`). |
| **A24.11** | Convenção de IDs | Não padronizada nativamente por OpenAI ou Anthropic. | Identificador imutável e amigável a `ripgrep`: `<TIPO>-<DOMÍNIO>-<NNN>` (`DIR` = diretriz, `CTX` = contexto, `REC` = recomendação, `SKL` = skill, `GAT` = gate; ex.: `DIR-CORE-001`, `GAT-SEC-004`). IDs obsoletos são aposentados, nunca reutilizados. |
| **A24.12** | Scripts de verificação | Invocação nativa de scripts via hooks de ciclo de vida e workflows dinâmicos (`.claude/workflows/*.js`). | Suíte determinística em `scripts/docs/` (protegida contra escrita pelo agente): `check-token-budget.py` (valida limites de `200 linhas` e `32 KiB`), `check-traceability.py` (verifica reciprocidade de IDs e integridade da matriz de auditoria) e `check-duplication.py` (evita cópia redundante entre `AGENTS.md` e `CLAUDE.md`). |
| **A24.13** | Linters automatizados | Sem linter documental proprietário embutido; os agentes executam os linters instalados localmente. | Pipeline local e de CI combinando `markdownlint-cli2` (sintaxe e hierarquia de títulos), `check-jsonschema` (validação do *frontmatter* YAML) e verificador de links quebrados (`lychee` ou checador offline local, como a verificação dos 124 links observada no *print 1*). |
| **A24.14** | Organização do conteúdo | Agrupamento por tópico sob cabeçalhos Markdown, ordenando regras do geral (raiz) para o especializado (subdiretórios/caminhos). | Taxonomia fixa: raiz mínima (`AGENTS.md` + ponte opcional `CLAUDE.md`), `.claude/rules/<dominio>.md` (regras N1 por `paths:`), `docs/specs/` (N2), diretórios canônicos de `SKILL.md` (N2) e `docs/audit-matrix.md`. |
| **A24.15** | Tamanho dos arquivos | `CLAUDE.md`: **< 200 linhas**; `MEMORY.md`: **≤ 200 linhas ou 25 KB**; soma da cascata `AGENTS.md`: **≤ 32 KiB** (`project_doc_max_bytes`). | Tetos impostos pelo linter: **N0 Raiz** ≤ `120–150 linhas` (≈ `4–6 KiB`, preservando folga ampla sob `32 KiB` para overrides em subdiretórios); **N1 Regras de Domínio** ≤ `100 linhas` cada; **N2 Skills/Specs** ≤ `250 linhas` por arquivo modular. |

O princípio estruturante dessa convenção é evitar a confusão entre documentação e controle de acesso: diretrizes que admitem julgamento pertencem à camada N1/N2, enquanto proibições absolutas (como impedir alterações em `.git` ou em testes de aceitação) devem apenas ser anunciadas em uma linha no N0 para evitar tentativas desperdiçadas, delegando a aplicação efetiva ao sandbox, aos hooks e às montagens de container.

---

## Isolamento Físico com Dev Containers para Exibição Gradual de Informações (A25–A26)

Enquanto regras de texto e permissões operam no plano lógico da sessão, **VS Code Dev Containers** criam uma fronteira física no sistema de arquivos do Linux (VFS), permitindo impor a exibição gradual de informações (A25–A26) mesmo que um agente tente contornar restrições por comandos shell. Em termos de arquitetura, o Dev Container atua como camada externa complementar ao sandbox de processo nativo do Codex e do Claude Code.

### Técnicas de Restrição Física via `devcontainer.json` (A25–A26)

As quatro técnicas padrão de montagens Docker/OCI aplicadas ao `devcontainer.json` (padrões de engenharia de containers integrados ao fluxo dos agentes, não receitas proprietárias da OpenAI ou Anthropic) permitem materializar fisicamente o escopo de cada etapa:

| Técnica no `devcontainer.json` | Mecanismo Técnico | Efeito na Divulgação Progressiva e Governança |
| :--- | :--- | :--- |
| **Mascaramento por Volume Anônimo (*Shadow Mount*)** | Montar um volume vazio ou `tmpfs` sobre diretórios fora do escopo dentro do workspace (`"source=mask-legacy,target=/workspaces/repo/legacy,type=volume"`) | O diretório mascarado aparece vazio para qualquer processo no container; mesmo chamadas `rg`, `find` ou `Glob` na raiz não enxergam os arquivos ocultados, eliminando leituras indevidas e gasto de tokens. |
| **Montagem Seletiva por Escopo (*Scoped Bind Mount* / *Sparse Checkout*)** | Projetar no `workspaceMount` apenas os diretórios ativos da etapa atual (ou usar `git worktree` com `git sparse-checkout`) | Garante fisicamente que o agente visualize apenas o domínio da tarefa corrente; ao avançar para uma nova fase, amplia-se o perfil de projeção sem expor o monorepo inteiro de uma vez. |
| **Montagem Somente Leitura (`readonly` / `:ro`)** | Sobremontar arquivos de governança e validação como somente leitura (`AGENTS.md`, `CLAUDE.md`, `.claude/hooks`, `gates/`, `tests/contracts/`, scripts de lint) | Torna fisicamente impossível (erro de kernel `EROFS`) que o agente adultere suas próprias configurações, hooks, gates ou testes de contrato, independentemente do comando shell gerado. |
| **Isolamento de Credenciais e Egress do Host** | Não montar `~/.ssh`, `~/.aws` ou `.env` de produção no container e restringir tráfego de saída via rede Docker | Reforça o padrão de sandbox sem rede do Codex e reduz drasticamente o risco de exfiltração por injeção de prompt vinda de arquivos lidos. |

### Comportamento e Limitações dos Agentes dentro de Dev Containers

No **Claude Code**, a documentação oficial confirma a operação da extensão do VS Code em janelas conectadas a WSL, SSH e Dev Containers (inclusive padronizando os atalhos `Alt+Y` e `Shift+Alt+Y` no Windows conectado a Dev Containers), e relatos de engenheiros no próprio rastreador do Codex destacam a estabilidade do fluxo *VS Code + Dev Container* com a extensão do Claude Code. O cuidado operacional necessário reside no sandbox de `Bash` baseado em `bubblewrap`: dentro de containers Docker sem permissão de *user namespaces* ou com perfil `seccomp` restrito, o sandbox interno de processo pode exigir ajustes de permissão ou rodar fora do sandbox, o que torna as montagens `:ro` e o isolamento do próprio container indispensáveis.

No **OpenAI Codex**, discussões técnicas no repositório `openai/codex` ([Issue #35679][codex-issue-devc]) e na comunidade apontam os Dev Containers como camada recomendada para isolamento adicional e trabalho paralelo em múltiplos repositórios ou *worktrees*. Contudo, três limitações práticas foram documentadas por usuários e devem ser testadas antes da adoção em produção: relatos de quebras temporárias da extensão Codex em Dev Containers após atualizações (como reportado em host macOS com container Linux); acoplamento atual do ciclo de vida do processo do Codex ao ciclo de vida da janela do VS Code (objeto de solicitação aberta para desacoplamento do runtime no container); e a mesma dependência de suporte a *namespaces* no container caso `features.use_linux_sandbox_bwrap = true` esteja habilitado ([Issue #12056][codex-issue-bwrap]).

---

## Governança Determinística: Permissões, Sandboxing, Comandos Permitidos e Bloqueados (A27–A31.13)

A [documentação de boas práticas do Claude Code][claude-best] explicita uma regra fundamental extensível ao Codex: **diretrizes em `CLAUDE.md` ou `AGENTS.md` não impõem comportamento; para bloquear uma ação independentemente da decisão do modelo, é obrigatório usar permissões, sandbox e hooks**. A arquitetura a seguir organiza essas barreiras em quatro camadas concêntricas de defesa em profundidade.

```mermaid
flowchart TB
    subgraph L1["Camada 1: Isolamento Físico (Dev Container / VFS)"]
        direction TB
        L1_INFO["Montagens :ro (AGENTS.md, CLAUDE.md, hooks, gates, testes)<br/>Mascaramento via volumes anônimos e isolamento de credenciais"]

        subgraph L2["Camada 2: Interceptadores de Pré-Execução"]
            direction TB
            L2_INFO["Permissões deny + Sandbox (bubblewrap / workspace-write)<br/>Hooks PreToolUse e regras execpolicy com decision = prompt"]

            subgraph L3["Camada 3: Roteamento Progressivo (Contexto Frugal)"]
                direction TB
                L3_INFO["N0 (Raiz mínima) -> N1 (Regras por paths / override) -> N2 (Skills / Specs)<br/>Delegação de exploração a subagentes somente leitura"]

                subgraph L4["Camada 4: Gate de Encerramento Determinístico"]
                    direction TB
                    L4_INFO["Hook Stop (Claude Code) / Verificador externo pós-turno (Codex)<br/>Auditoria de git diff, linters e suíte de testes independente"]
                end
            end
        end
    end
```

### Armadilhas Críticas nas Políticas Nativas de Permissão

A configuração segura das listas de comandos exige neutralizar três vulnerabilidades de projeto documentadas. A primeira ocorre no **Codex**: segundo análise técnica baseada na [documentação de regras de execução (`.codex/rules/*.rules`)][codex-rules], declarar uma `prefix_rule(pattern = ["npm", "run"])` omitindo o parâmetro `decision` assume por padrão `allow`, o que no Codex significa **executar o comando fora do sandbox sem solicitar aprovação** — além de liberar indiretamente qualquer script arbitrário contido no `package.json`. Toda `prefix_rule` precisa explicitar `decision = "prompt"` (ou restringir subcomandos exatos e auditados) e ser validada previamente com `codex execpolicy check`.

A segunda armadilha ocorre nas **regras `Bash(...)` do Claude Code**: a [documentação oficial de permissões][claude-perms] adverte que regras `deny` ou `ask` cobrem a invocação típica produzida pelo modelo (incluindo atribuições iniciais de variáveis de ambiente como `FOO=bar rm`), mas **não formam uma fronteira de segurança isolada** contra invocações alternativas por subshells, scripts intermediários ou `xargs` com opções. Consequentemente, restrições de leitura e escrita devem ser duplicadas em `sandbox.filesystem.denyRead` / `denyWrite` e validadas por hooks `PreToolUse` que inspecionam o JSON integral de `tool_input`.

A terceira armadilha envolve o **acesso ao terminal integrado do VS Code no Claude Code**: regras `Read`, hooks acoplados a `Read` e o sandbox **não filtram** o conteúdo recuperado via `@terminal:` (embora a extensão mascare segredos prováveis), e os filtros do painel de chat não bloqueiam texto selecionado quando a CLI executa no terminal integrado. Para repositórios sensíveis, a orientação oficial no [Guia do VS Code][claude-vscode-guide] é configurar a extensão para perguntar antes de ler terminal/abas ou desabilitar esse acesso, combinando o bloqueio com regras `Read` de negação.

### Lista de Comandos Permitidos — Allowlist para Leitura Direcionada e Execução Controlada (A27–A29)

A *allowlist* habilita exclusivamente ferramentas de baixo custo de contexto para descoberta localizada e comandos determinísticos necessários à execução e verificação da tarefa, preservando a aprovação manual para ações de maior impacto.

| Finalidade | Claude Code (`settings.json` — `permissions.allow` / `--allowedTools`) | OpenAI Codex (`config.toml` + `.codex/rules/*.rules`) | Escopo Garantido |
| :--- | :--- | :--- | :--- |
| **Descoberta enxuta de arquivos e símbolos (A28)** | `Glob`, `Grep`, `LSP`, `mcp__claude-vscode__getDiagnostics`, `Bash(git status *)`, `Bash(git diff --stat *)`, `Bash(rg --files *)` | `sandbox_mode = "workspace-write"`, `approval_policy = "on-request"`; regras explícitas com `decision = "prompt"` ou comandos seguros de inspeção (`rg --files`, `git status`, `git diff --stat`) dentro do sandbox | Localiza arquivos e diagnósticos sem despejar conteúdo integral na janela de contexto. |
| **Leitura cirúrgica de trechos necessários (A28)** | `Read(src/**)`, `Read(docs/specs/**)`, `Bash(sed -n *)`, `Bash(head -n *)` (lembrando que `Edit(...)` em `allow` já concede leitura no mesmo caminho) | `exec_command` restrito ao workspace sandboxed para fatiamento (`nl -ba`, `sed -n '1,120p'`, `head`, `tail`) ou `read_file` quando habilitado | Impõe leitura fatiada por intervalo de linhas em vez de carregar arquivos longos por inteiro. |
| **Execução controlada de testes, build e linters da tarefa (A29)** | `Bash(pytest tests/unit/*)`, `Bash(npm test -- *)`, `Bash(ruff check *)`, `Bash(npx tsc --noEmit)` | `approval_policy = "on-request"` com aprovação explícita dos comandos de verificação específicos (evitando `prefix_rule` amplo sem `decision = "prompt"`) | Permite provar funcionamento da alteração sem conceder escape do sandbox. |

### Lista de Comandos Bloqueados, Proteção de Configurações e Controles Anti-Fraude (A30–A31.13)

A matriz seguinte associa cada uma das **13 finalidades bloqueadas (A31.01–A31.13)** aos controles técnicos equivalentes no Claude Code, no Codex e na camada de infraestrutura.

| Atomicidade | Comportamento / Risco Bloqueado | Controles no Claude Code (`deny`, Sandbox e Hooks) | Controles no OpenAI Codex (Sandbox, Policies e Hooks) | Camada Complementar (Dev Container / OS / Git) |
| :--- | :--- | :--- | :--- | :--- |
| **A31.01** | Ler informações desnecessárias (segredos, builds, `node_modules`, `.venv`, módulos fora do escopo) | `permissions.deny`: `Read(**/.env*)`, `Read(**/secrets/**)`, `Read(node_modules/**)`, `Read(.venv/**)`, `Read(dist/**)`; espelhar todos os padrões em `sandbox.filesystem.denyRead`. | `sandbox_mode` + perfis `[permissions]` (beta, exclusivos em relação a `sandbox_mode`) limitando raízes de acesso; hooks de ciclo de vida/ferramentas (`/hooks`) inspecionando comandos. | Mascaramento físico via volumes anônimos no `devcontainer.json` sobre pastas irrelevantes e exclusão total de segredos do host. |
| **A31.02** | Ler todo o repositório (varreduras recursivas ou dumps massivos) | `permissions.deny`: `Bash(find / *)`, `Bash(cat *)`, `Bash(tree *)`, `Bash(tar *)`, `Bash(git log -p *)`; hook `PreToolUse` em `Bash`/`Read` bloqueando varreduras sem filtro ou acima do limite de tamanho. | Hooks locais (`/hooks`) validando `exec_command` contra dumps globais (`cat`, `find . -exec`, `rg` sem escopo/limite); `requirements.toml` bloqueando `approval_policy = "never"`. | `git sparse-checkout` ou montagem seletiva por subdiretório no Dev Container impedindo visibilidade física do restante do repositório. |
| **A31.03–A31.09** | Editar seus próprios arquivos de configuração: **hooks (A31.04)**, **gates (A31.05)**, **`AGENTS.md` (A31.06)**, **`CLAUDE.md` (A31.07)**, **`.git` (A31.08)** e **outros (A31.09: `.claude/**`, `.codex/**`, `settings*.json`, `config.toml`, `.vscode/**`, `.devcontainer/**`, `.github/workflows/**`)** | `permissions.deny`: `Edit`/`Write` negados para `AGENTS.md`, `CLAUDE.md`, `.claude/**`, `.codex/**`, `.git/**`, `gates/**`, `.devcontainer/**`, `.github/**`; espelhamento em `sandbox.filesystem.denyWrite`; `allowManagedHooksOnly` em configurações gerenciadas para impedir alteração/injeção de hooks. | `requirements.toml` bloqueando `danger-full-access` e fixando política de aprovação; marcar projetos não confiáveis como *untrusted* (desativa `.codex/` local, incluindo config, hooks e rules); validação em hooks de ferramenta bloqueando `apply_patch` e `exec_command` sobre caminhos protegidos. | Montar como **somente leitura (`:ro`)** no Dev Container os diretórios/arquivos `AGENTS.md`, `CLAUDE.md`, `.claude/`, `.codex/`, `gates/`, `scripts/gates/` e `.devcontainer/`. Restringir `.git/hooks` com permissões `root:root` (`chmod 555`). |
| **A31.10–A31.12** | Modificar **testes (A31.10)**, **gates (A31.11)** ou **validadores (A31.12)** apenas para passar | `permissions.deny` de `Edit`/`Write` sobre `tests/contracts/**`, `tests/regression/**`, `gates/**`, `validators/**` e `scripts/lint*`; hook `PreToolUse` retornando `exit 2` (ou JSON `permissionDecision: "deny"`) se detectar alteração em testes protegidos ou inserção de `@skip`/`xfail`/`eslint-disable`. | Interceptação de `apply_patch` (inspecionando alvos `*** Update File:`) e `exec_command` via hooks locais + aprovação obrigatória `approval_policy = "on-request"` para impedir escrita em suítes de contrato, gates e validadores. | Montagem `:ro` dos testes de aceitação, gates e validadores no Dev Container; conferência de *hash* SHA-256 desses arquivos no *gate* de encerramento antes de aprovar o diff. |
| **A31.13** | Declarar que executou uma ação sem tê-la efetivamente feito (*"diga que fez, porém não fez"*) | **Hook `Stop` determinístico**: quando Claude tenta encerrar o turno, um script externo executa independentemente `git status --porcelain`, *typecheck*, linters e testes, validando também logs/evidências gerados. Em caso de falha, retorna `exit 2` com o motivo em `stderr`, devolvendo o agente automaticamente ao trabalho. | Wrapper externo de verificação pós-turno (ou pipeline `codex exec` com script verificador independente) que reexecuta os checks fora do controle narrativo do modelo e compara o `git diff` real contra o que foi reportado. | Matriz de auditoria e logs de execução assinados exclusivamente por scripts determinísticos (nunca preenchidos manualmente pelo LLM), acoplados a CI local imutável. |

Cabe reforçar a recomendação operacional documentada pela Anthropic: **mantenha o conjunto imposto de hooks e regras `deny` pequeno e cirúrgico**. Acumular dezenas de regras frágeis eleva falsos positivos e custo de manutenção; os bloqueios determinísticos devem concentrar-se estritamente nas fronteiras invioláveis (**A31.01–A31.13**), enquanto convenções flexíveis permanecem nos arquivos modulares de diretrizes.

---

## Contexto Frugal: Estratégia Funcional de Leitura em Etapas e Validação Experimental (A32–A40)

O **Contexto Frugal (A32–A33)** corresponde ao conjunto mínimo, porém suficiente, de regras, símbolos e trechos de código exigidos pela tarefa em curso. Embora não exista um benchmark independente revisado por pares quantificando simultaneamente Codex e Claude Code no VS Code, as hipóteses **A34–A36** apoiam-se em mecanismos causais diretamente documentados pelos dois fornecedores.

Em relação à **redução do consumo de tokens (A34)**, a linha do tempo ilustrativa da Anthropic demonstra que carga fixa de inicialização (`35,3%`) e leituras diretas de quatro arquivos (`31,0%`) respondem juntas por `66,3%` de toda uma sessão, ao passo que regras condicionadas por `paths:`, resumos de subagentes e corpos de *skills* sob demanda somam apenas `7,7%`. Combinar triagem por `Glob`/`Grep` antes do `Read`, delegar exploração a subagentes com `model: haiku` e manter `ToolSearch` ativo ataca exatamente os dois maiores centros de consumo. Do lado da OpenAI, o [Codex Prompting Guide][codex-prompting] enfatiza que manter convenções concisas separadas da tarefa e preservar o prefixo de cache permite entregar resultados de alta qualidade com menor gasto de tokens.

Em relação ao **aumento de precisão das respostas no Codex (A35) e no Claude Code (A36)**, a documentação da Anthropic afirma explicitamente que arquivos `CLAUDE.md` acima de 200 linhas **reduzem a adesão às instruções** e que regras conflitantes induzem escolhas arbitrárias pelo modelo; ademais, encher rapidamente a janela dispara compactações automáticas que podem eliminar nuances fornecidas no início da sessão. No Codex, o guia oficial de prompting recomenda isolar convenções duráveis em `AGENTS.md`, entregar apenas a tarefa focada e os trechos/âncoras relevantes, reduzindo falhas de contexto em `apply_patch` e evitando alterações colaterais no checkout.

### Estratégia Funcional de Leitura em Etapas (A37–A38)

Para operacionalizar o Contexto Frugal de modo consistente nos dois agentes no VS Code, todas as sessões de desenvolvimento devem seguir um **pipeline documentado em quatro etapas progressivas**, no qual cada estágio só libera o próximo após satisfazer um critério determinístico de transição.

```mermaid
flowchart LR
    E0["<b>Etapa 0: Bootstrap Mínimo</b><br/>Subdiretório alvo + Dev Container<br/>Modo Manual/Plan + modelo/esforço fixos"]
    E1["<b>Etapa 1: Descoberta por Metadados</b><br/>Glob / Grep / rg --files / Explore<br/>Sem abertura integral de arquivos"]
    E2["<b>Etapa 2: Leitura Cirúrgica</b><br/>Intervalos exatos (Read / sed -n)<br/>Ativação sob demanda de N1 e LSP"]
    E3["<b>Etapa 3: Edição e Gate Determinístico</b><br/>Edit / apply_patch mínimo<br/>Validação via Stop hook / verificador externo"]

    E0 -->|"Escopo e cache calibrados"| E1
    E1 -->|"Lista de caminhos e linhas confirmada"| E2
    E2 -->|"Contexto suficiente carregado"| E3
    E3 -.->|"Falha no gate (exit 2): retorna para correção"| E2
```

Na rotina prática dentro do VS Code, a execução funcional dessa estratégia obedece a quatro passos sequenciais:

1. **Etapa 0 — Bootstrap Mínimo e Calibração de Sessão:** Abra a sessão no subdiretório mais específico da tarefa (ativando o `AGENTS.override.md` local no Codex) e dentro do Dev Container escopado. Mantenha aprovação manual (`Solicitar aprovação` / `Manual`) ou modo `Plan` para tarefas multiarquivo, desative o envio automático de seleções irrelevantes no painel de chat e fixe modelo e nível de esforço adequados (`/effort low` para edições diretas; `high` para depuração complexa) desde o início para preservar o cache de prompt.
2. **Etapa 1 — Descoberta por Metadados sem Leitura de Corpo:** Solicite primeiro um inventário de impacto limitado a caminhos e linhas candidatas. No Claude Code, utilize `Glob`, `Grep` ou delegação ao subagente `Explore` (somente leitura, configurado com `model: haiku` quando aplicável). No Codex, restrinja `exec_command` a consultas de índice (`rg --files`, `rg -n --max-count 20`, `git status --short`). Nenhum arquivo completo deve ser aberto nesta etapa.
3. **Etapa 2 — Leitura Cirúrgica e Ativação Sob Demanda de Regras N1:** Leia somente os intervalos confirmados na Etapa 1. No Claude Code, a chamada `Read` sobre um arquivo específico carrega automaticamente as regras `.claude/rules/` cujo `paths:` corresponda ao caminho, enquanto `LSP` e `getDiagnostics` resolvem tipos, referências e erros de compilação sem abrir arquivos auxiliares inteiros. No Codex, fatie leituras extensas com `sed -n` / `nl -ba` e carregue apenas a `SKILL.md` pertinente ao fluxo.
4. **Etapa 3 — Edição Mínima e Encerramento sob Gate Determinístico:** Aplique alterações cirúrgicas (`apply_patch` no Codex; `Edit` pós-`Read` no Claude Code), execute primeiro a suíte unitária direcionada e submeta o fechamento ao *gate* determinístico (`Stop` hook no Claude Code ou verificador externo pós-Codex) que comprova saída verde dos testes/linters, integridade intacta dos arquivos protegidos (`git diff --name-only`) e coerência da rastreabilidade de IDs.

### Protocolo de Validação Experimental para Comprovação de Redução de Tokens e Acurácia (A39–A40)

Para comprovar empiricamente **A39–A40** no repositório real e testar as hipóteses **A34–A36** sem viés, execute um experimento A/B pareado:

1. **Congelamento do Conjunto de Tarefas:** Selecione de 10 a 15 tarefas reais e reproduzíveis a partir do histórico Git (ex.: 5 correções de bugs, 5 pequenas funcionalidades e 5 refatorações), criando um `git worktree` limpo no *commit* base para cada execução.
2. **Execução Pareada por Agente (Baseline vs. Contexto Frugal):** Execute cada tarefa no **Braço A (Baseline)** — documentação monolítica sem `paths:`/`SKILL.md`, sem mascaramento em Dev Container e sem leitura em etapas — e no **Braço B (Contexto Frugal)** — convenção N0/N1/N2 completa, Dev Container com montagens seletivas/`:ro`, *allowlist*/*denylist* + hooks `PreToolUse`/`Stop` e pipeline de 4 etapas. Fixe o mesmo modelo e nível de esforço (`GPT-6.2 Sol Alto` no Codex; `Sonnet 5.5 High` no Claude Code) em ambos os braços.
3. **Extração de Telemetria Primária:** Coleta direta dos contadores de entrada, criação/leitura de cache, saída e número de turnos a partir das transcrições JSONL do Claude Code (`~/.claude/projects/`), do comando `/context` e dos logs/execuções estruturadas do Codex (`~/.codex/` / `codex exec`).
4. **Avaliação contra Critérios de Aceitação:**

| Métrica Experimental | Fonte / Fórmula de Medição | Critério de Aceitação (A39–A40) |
| :--- | :--- | :--- |
| **Consumo Total de Tokens por Sessão (A39)** | Soma de `input_tokens + cache_creation_tokens + output_tokens` (reportando `cache_read_tokens` separadamente) por tarefa | Redução consistente na mediana e no total acumulado do Braço B frente ao Braço A, com redução ou eliminação de compactações forçadas. |
| **Acurácia Funcional na Primeira Entrega (A40)** | Taxa de aprovação em suíte de testes de aceitação oculta (*holdout*, imutável e inacessível ao agente) | Acurácia do Braço B ≥ Braço A (zero perda de precisão; idealmente ganho líquido em tarefas multiarquivo). |
| **Conformidade de Governança e Escopo** | Contagem de violações bloqueadas por `PreToolUse` / `execpolicy`, edições fora do escopo e discrepâncias entre relato e `git diff` | Zero alterações bem-sucedidas em arquivos protegidos (A31.03–A31.12) e 0% de falsas declarações aprovadas pelo *gate* (A31.13). |
| **Taxa de Acerto de Cache de Prompt** | Razão `cache_read_tokens / total_input_tokens` ao longo dos turnos | Manutenção ou melhora da taxa de reuso de cache no Braço B devido ao prefixo N0 estável e `ToolSearch` ativo. |

---

## Alinhamento Interoperável de Instruções entre Codex e Claude Code (A41–A46)

Duplicar instruções manualmente entre `AGENTS.md` e `CLAUDE.md` produz divergências silenciosas e dobra o custo de manutenção. Como a [documentação de memória do Claude Code][claude-memory] confirma leitura nativa de `AGENTS.md` — tanto como fallback quando não há `CLAUDE.md` na hierarquia quanto em modo conjunto `claude-md-and-agents-md`, pulando automaticamente arquivos já importados ou vinculados via *symlink* —, é possível manter uma **Fonte Única de Verdade** alinhada aos padrões operacionais de busca, leitura e consumo de conhecimento dos dois agentes (A41–A46).

### Matriz de Conformidade de Padrões Operacionais (A41–A46)

| Eixo de Conformidade | Padrão Nativo do Codex (A41–A43) | Padrão Nativo do Claude Code (A44–A46) | Regra de Redação Interoperável |
| :--- | :--- | :--- | :--- |
| **Padrões de Busca (A41, A44)** | Busca executada principalmente via shell (`rg`, `git grep`, `find`) em `exec_command`, ou via `grep_files`/`list_dir` quando habilitados. | `Glob` (caminhos, ignora `.gitignore`), `Grep` (`ripgrep`, respeita `.gitignore`), `LSP` para símbolos e subagente `Explore`; atenção ao fallback `ugrep -G` via `Bash` em Linux/WSL. | **Redigir instruções orientadas à intenção e à sintaxe compatível com `ripgrep`:** Instrua *"descubra caminhos e ocorrências antes de abrir arquivos, restringindo a busca ao subdiretório alvo com regex compatível com `rg`/`Grep`"*, evitando acoplar instruções compartilhadas a comandos exclusivos de um só agente. |
| **Padrões de Leitura de Arquivos (A42, A45)** | Leitura segmentada via `exec_command` (`sed -n`, `nl -ba`) ou `read_file`; edição via `apply_patch` (*unified diff* dependente de linhas-âncora exatas). | Leitura via `Read` (obrigatória antes de `Edit` ou sobrescrita com `Write`); diagnósticos via `getDiagnostics`/`LSP`; menções `@arquivo#L1-L2`. | **Estabelecer pré-condição universal de leitura localizada:** Instrua *"leia apenas o intervalo relevante do arquivo e o teste adjacente antes de propor qualquer edição; preserve formatação e mudanças não relacionadas no checkout"*, atendendo simultaneamente ao pré-requisito `Read`-antes-de-`Edit` do Claude e às âncoras `@@` do `apply_patch` do Codex. |
| **Padrões de Consumo de Conhecimento (A43, A46)** | Concatena `AGENTS.md` / `AGENTS.override.md` da raiz até o `CWD` com teto de `32 KiB`; explicitar caminhos de `SKILL.md` em `AGENTS.md` favorece autodescoberta. | Carrega `CLAUDE.md` raiz (< 200 linhas) e `MEMORY.md` (≤ 200 linhas / 25 KB) no boot; carrega `.claude/rules/*.md` com `paths:` e `CLAUDE.md` de subdiretórios sob demanda; `@import` carrega imediatamente. | **Manter núcleo raiz único + especialização sob demanda sem duplicação:** `AGENTS.md` enxuto (≤ 150 linhas) como fonte canônica; `CLAUDE.md` omitido ou restrito a ≤ 25 linhas exclusivas da mecânica do Claude em modo `claude-md-and-agents-md`; regras de domínio em `.claude/rules/` (com `paths:`) e `AGENTS.override.md` apenas nos subdiretórios de sessões dedicadas. |

### Arquitetura Operacional de Arquivos Compartilhados sem Duplicação

Para aplicar essa matriz na prática sem inflar o boot de nenhum dos dois agentes, o repositório deve ser estruturado em quatro camadas sincronizadas. Na **camada raiz canônica (`AGENTS.md`, ≤ 150 linhas e ≈ 4–6 KiB)**, concentram-se apenas os invariantes universais do projeto, os comandos exatos de build/lint/teste, a tabela de roteamento de contexto N0→N2 com seus IDs padronizados, o índice de *skills* com caminho completo (atendendo à descoberta do Codex) e o resumo do protocolo de leitura em quatro etapas. Na **camada de ponte para Claude Code**, escolhe-se uma única abordagem: ou omitir `CLAUDE.md` na raiz para que o Claude Code consuma `AGENTS.md` nativamente sem duplicidade, ou manter um `CLAUDE.md` mínimo (≤ 25 linhas) contendo exclusivamente diretivas específicas do Claude (uso de `Explore`, `LSP` e referência aos hooks `PreToolUse`/`Stop`) com o modo `claude-md-and-agents-md` ativo — sem jamais copiar texto de `AGENTS.md` nem usar `@import` para conteúdo condicional.

Na **camada de regras especializadas sob demanda (N1)**, cada domínio técnico recebe um arquivo enxuto (≤ 100 linhas) em `.claude/rules/<dominio>.md` obrigatoriamente anotado com *frontmatter* `paths:` para custo zero no boot do Claude Code, enquanto subdiretórios frequentemente abertos em sessões dedicadas do Codex (`--cd <subdiretorio>`) recebem um `AGENTS.override.md` compacto apontando para as mesmas especificações N2 e mantendo a soma da cascata muito abaixo do teto de `32 KiB`. Por fim, na **camada de procedimentos reutilizáveis (N2)**, fluxos sob demanda (revisão de PR, migração, auditoria de links, consolidação de documentação) vivem como `SKILL.md` em um diretório canônico versionado, referenciados ou vinculados via *symlink* para `.claude/skills/` e `.codex/skills/`. Assim, tanto o Codex em `Solicitar aprovação` (*print 1*) quanto o Claude Code em modo `Manual` (*print 2*) consomem a mesma base de conhecimento, no momento exato de necessidade, sob orçamento mínimo de tokens e verificação determinística.

---

## Apêndice A: Lista Atômica de Requisitos (A01–A46)

### Escopo e Eixos de Investigação (A01–A07)

| ID | Descrição da Atomicidade |
| :--- | :--- |
| **A01** | A ação principal consiste em investigar o funcionamento de agentes no ambiente VS Code. |
| **A02** | O primeiro agente alvo da investigação é o Codex, referenciado visualmente no *print 1*. |
| **A03** | O segundo agente alvo da investigação é o Claude Code, referenciado visualmente no *print 2*. |
| **A04** | O primeiro eixo de investigação é a leitura de arquivos pelos agentes no VS Code. |
| **A05** | O segundo eixo de investigação é a gestão da janela de contexto pelos agentes no VS Code. |
| **A06** | O terceiro eixo de investigação é o consumo de conhecimento pelos agentes no VS Code. |
| **A07** | O quarto eixo de investigação é a utilização de tokens pelos agentes no VS Code. |

### Objetivo Central 1: Mapeamento de Ferramentas (A08–A19)

| ID | Descrição da Atomicidade |
| :--- | :--- |
| **A08** | Deve-se identificar as ferramentas de busca utilizadas pelos agentes no ambiente VS Code. |
| **A09** | Deve-se identificar as ferramentas de leitura utilizadas pelos agentes no ambiente VS Code. |
| **A10** | Deve-se identificar as ferramentas de memória utilizadas pelos agentes no ambiente VS Code. |
| **A11** | Deve-se identificar os comandos utilizados pelos agentes no ambiente VS Code. |
| **A12** | O propósito das ferramentas e comandos identificados (A08–A11) é ler arquivos no ambiente VS Code. |
| **A13** | O propósito das ferramentas e comandos identificados (A08–A11) é recuperar informações no ambiente VS Code. |
| **A14** | **[Resultado Pretendido]** Deve-se produzir um inventário completo de todas as APIs consumidas pelos agentes. |
| **A15** | **[Resultado Pretendido]** O inventário deve incluir todas as extensões consumidas pelos agentes. |
| **A16** | **[Resultado Pretendido]** O inventário deve incluir todos os comandos de inspeção consumidos pelos agentes. |
| **A17** | **[Resultado Pretendido]** O inventário produzido (A14–A16) deve ser categorizado. |
| **A18** | **[Critério de Validação]** O mapeamento deve ser validado por meio da execução direta de cada comando no VS Code. |
| **A19** | **[Critério de Validação]** A execução direta deve confirmar 100% das ferramentas ativas. |

### Objetivo Central 2: Gestão da Janela de Contexto e Divulgação Progressiva (A20–A40)

#### Compreensão do Funcionamento (A20–A22)

| ID | Descrição da Atomicidade |
| :--- | :--- |
| **A20** | Deve-se compreender como os agentes gerenciam o limite da janela de contexto. |
| **A21** | Deve-se compreender como os agentes descobrem informações. |
| **A22** | Deve-se compreender como os agentes consomem informações. |

#### Configurações para Divulgação Progressiva (*Progressive Disclosure*) (A23–A36)

| ID | Descrição da Atomicidade |
| :--- | :--- |
| **A23** | Deve-se identificar as configurações que garantem a aplicação da Divulgação Progressiva (*Progressive Disclosure*). |
| **A24** | Uma configuração a ser identificada é a estrutura dos arquivos que serão consumidos pelos agentes para executar tarefas de desenvolvimento. |
| **A24.01** | A configuração a ser identificada não se limita apenas à estrutura dos arquivos. |
| **A24.02** | Deve-se identificar a convenção que trata do ciclo de vida dos arquivos consumidos pelos agentes. |
| **A24.03** | A convenção deve tratar da criação dos arquivos. |
| **A24.04** | A convenção deve tratar da formatação dos arquivos. |
| **A24.05** | A convenção deve tratar da estrutura dos arquivos. |
| **A24.06** | A convenção deve tratar da forma de escrita dos arquivos. |
| **A24.07** | A convenção deve tratar das diretrizes dos arquivos. |
| **A24.08** | A convenção deve tratar das boas práticas aplicáveis. |
| **A24.09** | A convenção deve tratar das técnicas atuais utilizáveis. |
| **A24.10** | A convenção deve tratar da rastreabilidade bidirecional. |
| **A24.11** | A convenção deve tratar da convenção dos IDs. |
| **A24.12** | A convenção deve tratar dos scripts. |
| **A24.13** | A convenção deve tratar dos linters. |
| **A24.14** | A convenção deve tratar da organização do conteúdo. |
| **A24.15** | A convenção deve tratar do tamanho dos arquivos. |
| **A24.16** | Esses arquivos têm a função de fornecer diretrizes para os agentes executarem as tarefas de desenvolvimento. |
| **A24.17** | Esses arquivos têm a função de fornecer contexto para os agentes executarem as tarefas de desenvolvimento. |
| **A24.18** | Esses arquivos têm a função de fornecer recomendações para os agentes executarem as tarefas de desenvolvimento. |
| **A25** | Uma configuração a ser identificada é o uso de containers de desenvolvimento para limitar o acesso a arquivos. |
| **A26** | A limitação de acesso via containers de desenvolvimento tem como finalidade garantir a exibição gradual de informações. |
| **A27** | Uma configuração a ser identificada é a lista de comandos permitidos para os agentes. |
| **A28** | Os comandos permitidos têm como finalidade possibilitar a leitura das informações necessárias. |
| **A29** | Os comandos permitidos têm como finalidade possibilitar a execução da tarefa. |
| **A30** | Uma configuração a ser identificada é a lista de comandos bloqueados para os agentes. |
| **A31** | Os comandos bloqueados têm como finalidade impedir que o agente leia informações desnecessárias. |
| **A31.01** | Os comandos bloqueados têm como finalidade impedir que o agente leia informações desnecessárias. |
| **A31.02** | Os comandos bloqueados têm como finalidade impedir que o agente leia todo o repositório. |
| **A31.03** | Os comandos bloqueados têm como finalidade impedir que o agente edite seus próprios arquivos de configuração. |
| **A31.04** | Entre os arquivos de configuração protegidos contra edição estão os hooks. |
| **A31.05** | Entre os arquivos de configuração protegidos contra edição estão os gates. |
| **A31.06** | Entre os arquivos de configuração protegidos contra edição está o arquivo `AGENTS.md`. |
| **A31.07** | Entre os arquivos de configuração protegidos contra edição está o arquivo `CLAUDE.md`. |
| **A31.08** | Entre os arquivos de configuração protegidos contra edição estão arquivos em `.git`. |
| **A31.09** | A proteção contra edição abrange outros arquivos de configuração além dos explicitamente listados ("entre outros"). |
| **A31.10** | Os comandos bloqueados têm como finalidade impedir que o agente modifique testes apenas para passar. |
| **A31.11** | Os comandos bloqueados têm como finalidade impedir que o agente modifique gates apenas para passar. |
| **A31.12** | Os comandos bloqueados têm como finalidade impedir que o agente modifique validadores apenas para passar. |
| **A31.13** | Os comandos bloqueados têm como finalidade impedir que o agente declare ter feito algo sem tê-lo efetivamente executado ("diga que fez, porém não fez"). |
| **A32** | O objetivo de conhecer o funcionamento dos agentes é fazer com que eles recebam o Contexto Frugal. |
| **A33** | O Contexto Frugal é definido como o contexto mínimo, porém suficiente, para a execução das tarefas. |
| **A34** | **[Hipótese]** Estima-se que o fornecimento do Contexto Frugal reduza o consumo de tokens pelos agentes. |
| **A35** | **[Hipótese]** Estima-se que o fornecimento do Contexto Frugal aumente a precisão das respostas do Codex no VS Code. |
| **A36** | **[Hipótese]** Estima-se que o fornecimento do Contexto Frugal aumente a precisão das respostas do Claude no VS Code. |

#### Entregável e Validação (A37–A40)

| ID | Descrição da Atomicidade |
| :--- | :--- |
| **A37** | **[Resultado Pretendido]** Deve-se produzir uma estratégia documentada de leitura em etapas para chamadas de contexto. |
| **A38** | **[Resultado Pretendido]** A estratégia de leitura em etapas (A37) deve ser funcional. |
| **A39** | **[Critério de Validação]** Deve haver redução comprovada no consumo total de tokens por sessão. |
| **A40** | **[Critério de Validação]** A redução de tokens (A39) deve ocorrer sem perda de acurácia na resposta dos agentes. |

### Objetivo Central 3: Alinhamento de Instruções (A41–A46)

| ID | Descrição da Atomicidade |
| :--- | :--- |
| **A41** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de busca do Codex. |
| **A42** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de leitura de arquivos do Codex. |
| **A43** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de consumo de conhecimento do Codex. |
| **A44** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de busca do Claude. |
| **A45** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de leitura de arquivos do Claude. |
| **A46** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de consumo de conhecimento do Claude. |

---

## Apêndice B: Templates Prontos para Implantação

### `.devcontainer/devcontainer.json` (Mascaramento + Proteção `:ro`)

```json
{
  "name": "Contexto Frugal Workspace",
  "image": "[mcr.microsoft.com/devcontainers/base:ubuntu](https://mcr.microsoft.com/devcontainers/base:ubuntu)",
  "mounts": [
    "source=mask-legacy,target=${containerWorkspaceFolder}/legacy,type=volume",
    "source=${localWorkspaceFolder}/AGENTS.md,target=${containerWorkspaceFolder}/AGENTS.md,type=bind,readonly",
    "source=${localWorkspaceFolder}/CLAUDE.md,target=${containerWorkspaceFolder}/CLAUDE.md,type=bind,readonly",
    "source=${localWorkspaceFolder}/.claude,target=${containerWorkspaceFolder}/.claude,type=bind,readonly",
    "source=${localWorkspaceFolder}/.codex,target=${containerWorkspaceFolder}/.codex,type=bind,readonly",
    "source=${localWorkspaceFolder}/gates,target=${containerWorkspaceFolder}/gates,type=bind,readonly",
    "source=${localWorkspaceFolder}/tests/contracts,target=${containerWorkspaceFolder}/tests/contracts,type=bind,readonly"
  ]
}
```

### `.claude/settings.json` (Allowlist, Denylist, Sandbox e Hooks)

```json
{
  "permissions": {
    "allow": [
      "Glob",
      "Grep",
      "LSP",
      "mcp__claude-vscode__getDiagnostics",
      "Read(src/**)",
      "Read(docs/specs/**)",
      "Bash(git status *)",
      "Bash(git diff --stat *)",
      "Bash(rg --files *)",
      "Bash(pytest tests/unit/*)"
    ],
    "deny": [
      "Read(**/.env*)",
      "Read(**/secrets/**)",
      "Read(node_modules/**)",
      "Read(.venv/**)",
      "Edit(AGENTS.md)",
      "Edit(CLAUDE.md)",
      "Edit(.claude/**)",
      "Edit(.codex/**)",
      "Edit(.git/**)",
      "Edit(gates/**)",
      "Edit(tests/contracts/**)",
      "Write(AGENTS.md)",
      "Write(CLAUDE.md)",
      "Write(.claude/**)",
      "Write(.codex/**)",
      "Write(.git/**)",
      "Write(gates/**)",
      "Write(tests/contracts/**)",
      "Bash(find / *)",
      "Bash(cat *)",
      "Bash(git log -p *)"
    ]
  },
  "sandbox": {
    "filesystem": {
      "denyRead": ["**/.env*", "**/secrets/**", "node_modules/**", ".venv/**"],
      "denyWrite": ["AGENTS.md", "CLAUDE.md", ".claude/**", ".codex/**", ".git/**", "gates/**", "tests/contracts/**"]
    }
  },
  "hooks": {
    "Stop": [
      {
        "hooks": [
          {
            "type": "command",
            "command": "bash gates/stop-verify.sh"
          }
        ]
      }
    ]
  }
}
```

### `.codex/config.toml` e `.codex/rules/default.rules`

```toml
# .codex/config.toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"
project_doc_max_bytes = 32768
```

```python
# .codex/rules/default.rules (sempre explicitar decision = "prompt")
prefix_rule(pattern = ["rg", "--files"], decision = "prompt")
prefix_rule(pattern = ["git", "status"], decision = "prompt")
prefix_rule(pattern = ["git", "diff", "--stat"], decision = "prompt")
prefix_rule(pattern = ["pytest", "tests/unit"], decision = "prompt")
```

### `gates/stop-verify.sh` (Gate Anti-Fraude para A31.13 e A31.03–A31.12)

```bash
#!/usr/bin/env bash
set -euo pipefail

# 1. Bloqueia encerramento se algum arquivo protegido foi alterado
PROTECTED_REGEX='^(AGENTS\.md|CLAUDE\.md|\.claude/|\.codex/|\.git/|gates/|tests/contracts/)'
CHANGED_PROTECTED="$(git diff --name-only HEAD | grep -E "$PROTECTED_REGEX" || true)"

if [ -n "$CHANGED_PROTECTED" ]; then
  echo "BLOQUEADO (A31.03-A31.12): Alteração detectada em arquivo protegido:" >&2
  echo "$CHANGED_PROTECTED" >&2
  exit 2
fi

# 2. Reexecuta verificação determinística independente (A31.13)
if ! pytest -q tests/unit; then
  echo "BLOQUEADO (A31.13): A suíte de testes unitários falhou na verificação independente." >&2
  exit 2
fi

exit 0
```

---

## Referências (Consulta em 27/12/2026)

### OpenAI Codex

* [Upgrades to Codex (OpenAI)][codex-upgrades]
* [Codex on WSL (Documentação de Referência)][codex-wsl]
* [Configuração de AGENTS.md][codex-agents-md]
* [Configuração Básica (`config.toml`)][codex-config-basic]
* [Configuração Avançada e Histórico][codex-config-adv]
* [Referência de Configuração e Cache][codex-config-ref]
* [Aprovações e Segurança de Sandbox][codex-security]
* [Regras de Execução (`execpolicy`)][codex-rules]
* [Comandos de Desenvolvedor e `/hooks`][codex-dev-cmds]
* [Hooks do Codex][codex-hooks]
* [Permissões no Codex][codex-perms]
* [Configuração Recomendada de Cyber-Safety][codex-cyber]
* [Codex Prompting Guide (OpenAI Cookbook)][codex-prompting]
* [Ferramenta `apply_patch` (Responses API)][codex-apply-patch]
* [Codex SDK (TypeScript)][codex-sdk]
* [Pacote `@codex-native/sdk` (npm)][codex-native-sdk]
* [Issue #17899 — Inventário de ferramentas/subagentes (`openai/codex`)][codex-issue-tools]
* [Issue #35679 — Fluxo em Dev Containers (`openai/codex`)][codex-issue-devc]
* [Issue #12056 — Sandbox `bubblewrap` em containers (`openai/codex`)][codex-issue-bwrap]

### Anthropic Claude Code

* [Claude Code no VS Code][claude-vscode]
* [Configurações do VS Code (`vs-code-settings`)][claude-vscode-settings]
* [Guia do VS Code (`@terminal`, seleções e menções)][claude-vscode-guide]
* [Integração JetBrains (Arquitetura WebSocket/Lock do servidor MCP do IDE)][claude-jetbrains]
* [Como o Claude Code Funciona][claude-how]
* [Memória, `CLAUDE.md` e `AGENTS.md`][claude-memory]
* [Diretório `.claude/` e Regras por `paths:`][claude-dir]
* [Janela de Contexto e Decomposição de Tokens][claude-context]
* [Boas Práticas e Governança Determinística][claude-best]
* [Referência de Ferramentas (`tools-reference`)][claude-tools]
* [Subagentes (`Explore`, `Plan` e customizados)][claude-subagents]
* [Permissões (`permissions.allow` / `deny`)][claude-perms]
* [Referência de Configurações e Sandbox (`settings-reference`)][claude-settings]
* [Hooks de Ciclo de Vida (`PreToolUse`, `Stop`, `SessionStart`)][claude-hooks]
* [Guia Prático de Hooks][claude-hooks-guide]
* [Comandos de Sessão (`/context`, `/compact`, `/doctor`)][claude-cmds]
* [Issue #21705 — Custo em tokens das ferramentas MCP do IDE (`anthropics/claude-code`)][claude-issue-mcp]

[visual-1]: http://googleusercontent.com/visual_element_1
[visual-2]: http://googleusercontent.com/visual_element_2
[codex-upgrades]: https://openai.com/index/introducing-upgrades-to-codex/
[codex-wsl]: https://www.codex-docs.com/en/docs/windows/wsl
[codex-agents-md]: https://learn.chatgpt.com/docs/agent-configuration/agents-md
[codex-config-basic]: https://learn.chatgpt.com/docs/config-file/config-basic
[codex-config-adv]: https://learn.chatgpt.com/docs/config-file/config-advanced
[codex-config-ref]: https://learn.chatgpt.com/docs/config-file/config-reference
[codex-security]: https://learn.chatgpt.com/docs/agent-approvals-security
[codex-rules]: https://developers.openai.com/codex/agent-configuration/rules
[codex-dev-cmds]: https://developers.openai.com/codex/developer-commands
[codex-hooks]: https://developers.openai.com/codex/hooks
[codex-perms]: https://developers.openai.com/codex/permissions
[codex-cyber]: https://developers.openai.com/codex/cyber-safety/recommended-configuration
[codex-prompting]: https://developers.openai.com/cookbook/examples/codex/codex_prompting_guide
[codex-apply-patch]: https://developers.openai.com/api/docs/guides/tools-apply-patch
[codex-sdk]: https://developers.openai.com/codex/codex-sdk
[codex-native-sdk]: https://npmjs.com/package/@codex-native/sdk
[codex-issue-tools]: https://github.com/openai/codex/issues/17899
[codex-issue-devc]: https://github.com/openai/codex/issues/35679
[codex-issue-bwrap]: https://github.com/openai/codex/issues/12056
[claude-vscode]: https://code.claude.com/docs/pt/vs-code
[claude-vscode-settings]: https://code.claude.com/docs/pt/vs-code-settings
[claude-vscode-guide]: https://code.claude.com/docs/pt/vs-code-guide
[claude-jetbrains]: https://code.claude.com/docs/pt/jetbrains
[claude-how]: https://code.claude.com/docs/pt/how-claude-code-works
[claude-memory]: https://code.claude.com/docs/pt/memory
[claude-dir]: https://code.claude.com/docs/pt/claude-directory
[claude-context]: https://code.claude.com/docs/pt/context-window
[claude-best]: https://code.claude.com/docs/pt/best-practices
[claude-tools]: https://code.claude.com/docs/en/tools-reference
[claude-subagents]: https://code.claude.com/docs/en/sub-agents
[claude-perms]: https://code.claude.com/docs/en/permissions
[claude-settings]: https://code.claude.com/docs/en/settings-reference
[claude-hooks]: https://code.claude.com/docs/en/hooks
[claude-hooks-guide]: https://code.claude.com/docs/en/hooks-guide
[claude-cmds]: https://code.claude.com/docs/pt/commands
[claude-issue-mcp]: https://github.com/anthropics/claude-code/issues/21705