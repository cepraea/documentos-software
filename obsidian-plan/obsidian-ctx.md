# Fonte Única de Verdade (SSOT): Obsidian Nativo no Ubuntu/WSL, Metadados YAML e Integração com VS Code, Claude Code e Codex

Este documento consolida, sem perda de conteúdo semântico, o estado operacional verificado do **Obsidian** nativo no Ubuntu/WSL (`davis@Serrmenho`, data de referência: **27/12/2026**), os fundamentos de metadados (`Properties`) e Busca Global, a convenção universal de links e títulos (Obsidian + VS Code + GitHub), a arquitetura de integração em sistema de arquivos `ext4` com **Claude Code** e **OpenAI Codex**, os templates técnicos, os *Slash Commands* e os scripts Python de migração.

---

## 1. Ambiente Local Verificado no WSL (Ubuntu)

### 1.1. Estado Final Consolidado

| Atributo | Valor Verificado |
| --- | --- |
| **Host / Ambiente** | `davis@Serrmenho` (Ubuntu sob WSL / WSLg com `systemd` ativo como PID 1 e interface `--ozone-platform=x11`) |
| **Configuração do WSL (`/etc/wsl.conf`)** | `[interop] appendWindowsPath=false`, `[network] generateResolvConf = false`, `[boot] systemd=true` |
| **Método de Instalação** | Pacote Debian (`.deb`) oficial da `Dynalist Inc.` (`amd64`) |
| **Versão Atual (App e Instalador)** | `1.16.2 (installer 1.16.2)` |
| **Binário Gráfico** | `/opt/Obsidian/obsidian` (linkado via `/usr/bin/obsidian` -> `/etc/alternatives/obsidian`) |
| **Binário da CLI Oficial** | `/opt/Obsidian/obsidian-cli` (no `PATH` via `~/.bashrc`; `"cli": true` em `obsidian.json`) |
| **Aliases Persistidos (`~/.bashrc`)** | `obs-ver`, `obs-vaults`, `obs-todo`, `obs-plugins`, `obs-davis` |
| **Vault Aberto (Padrão)** | `davis` (`/home/davis/davis`) — `7.340` arquivos, `7.291` órfãos, `38` tarefas pendentes |
| **Total de Vaults Registrados** | `14` vaults sob `/home/davis/...` (sistema de arquivos nativo `ext4`) |
| **Plugins Comunitários Ativos** | `copilot@4.1.2`, `dataview@0.5.68`, `obsidian-link-converter@0.1.6`, `templater-obsidian@2.27.0` |
| **Script de Relatório Local** | `/home/davis/bin/obs-check.sh` (saída em `/home/davis/obsidian-reports/`) |
| **Agendamento (`cron`)** | Serviço `cron` `active` e `enabled` via `systemd`; job diário às `19:00` com guarda `pgrep` e log limpo em `~/obsidian-cron.log` |

---

### 1.2. Trilha Auditada de Execução e Evidências (Etapas 1 a 7)

#### Etapa 1: Diagnóstico Inicial do Método de Instalação e Versão

**[Instruções]**

Identificar como o Obsidian está instalado no Ubuntu/WSL e qual versão de pacote está registrada no sistema, considerando que o binário gráfico Electron não responde de forma padrão à flag `--version` no terminal.

**[Comandos rodados no WSL]**

```bash
dpkg -l | grep -i obsidian
flatpak list | grep -i obsidian
ls -la $(which obsidian)
```

**[Resultados]**

```text
ii  obsidian  1.15.0  amd64

Command 'flatpak' not found, but can be installed with:
sudo apt install flatpak

lrwxrwxrwx 1 root root 26 Mar 23 2026 /usr/bin/obsidian -> /etc/alternatives/obsidian
```

**[Conclusões]**

- O Obsidian estava inicialmente instalado via pacote Debian (`.deb`) na versão `1.15.0` (`amd64`).
- O gerenciador `flatpak` não está instalado no ambiente.
- O comando `obsidian` no terminal aponta para um link simbólico gerenciado pelo sistema `alternatives` (`/etc/alternatives/obsidian`).

**[Justificativas]**

O status `ii` retornado por `dpkg -l` indica pacote instalado e configurado corretamente no banco de dados do `dpkg`, descartando instalações via Flatpak (ausente) ou AppImage isolado.

---

#### Etapa 2: Inspeção Profunda de Metadados, Arquivos, Vaults e Processos

**[Instruções]**

Auditar metadados completos do pacote, lista de arquivos instalados, histórico de instalações/upgrades, versão interna do `.asar`, lista de vaults, uso de disco em `~/.config/obsidian/`, processos ativos e alvo real do executável.

**[Comandos rodados no WSL]**

```bash
dpkg -s obsidian
dpkg -L obsidian
grep -i "obsidian" /var/log/dpkg.log*
strings /opt/Obsidian/resources/app.asar | grep -m 1 '"version":'
cat ~/.config/obsidian/obsidian.json
du -sh ~/.config/obsidian/*
ps aux | grep -i obsidian
readlink -f $(which obsidian)
```

**[Resultados]**

- **Metadados (`dpkg -s`):** `Package: obsidian`, `Status: install ok installed`, `Installed-Size: 347550`, `Maintainer: Dynalist Inc.`, `Architecture: amd64`, `Version: 1.15.0`, `Homepage: https://obsidian.md`.
- **Arquivos instalados (`dpkg -L`):** aplicação instalada em `/opt/Obsidian/`, contendo `/opt/Obsidian/obsidian`, `/opt/Obsidian/obsidian-cli`, `/opt/Obsidian/resources/app.asar` e `/opt/Obsidian/resources/obsidian.asar`.
- **Histórico (`dpkg.log`):** instalado na versão `1.12.7` em `2026-07-21 19:36:37` e atualizado para `1.15.0` em `2026-11-09 15:02:00`.
- **String em `app.asar`:** `"version": "2.1.2",`.
- **Configuração global (`obsidian.json`):** `14` vaults registrados sob `/home/davis/...` (com `/home/davis/davis` marcado como `"open": true`), `"language": "pt-BR"`, `"frame": "custom"`, `"cli": true`.
- **Uso de disco (`du -sh`):** presença do arquivo `/home/davis/.config/obsidian/obsidian-1.16.2.asar` (`25M`); caches somando ~`380 MB` (`Cache` `182M`, `IndexedDB` `57M`, `Code Cache` `53M`, `plugin-scripts` `42M`, `Service Worker` `40M`).
- **Processos (`ps aux`):** Obsidian em execução desde `07:30` com `/usr/bin/obsidian --ozone-platform=x11`; processos auxiliares do plugin Obsidian Copilot / OpenCode `v2.2.7` (`/home/davis/.obsidian-copilot/opencode/2.2.7/bin/opencode`); e abertura da página oficial de download do Linux no Google Chrome às `11:19`.
- **Alvo do binário (`readlink -f`):** `/opt/Obsidian/obsidian`.

**[Conclusões]**

- Havia divergência entre a versão do instalador base (`.deb` `1.15.0`) e a versão real da interface em execução (`1.16.2`).
- O binário oficial `/opt/Obsidian/obsidian-cli` já estava presente no disco e habilitado (`"cli": true`), mas fora do `PATH`.
- O aplicativo estava solicitando atualização manual do instalador base no navegador.

**[Justificativas]**

O Obsidian atualiza sua camada de interface baixando arquivos `.asar` em `~/.config/obsidian/` (evidenciado por `obsidian-1.16.2.asar`), sem atualizar o pacote `.deb` do sistema. O valor `2.1.2` dentro de `/opt/Obsidian/resources/app.asar` refere-se apenas à versão interna do empacotador Electron, e não à versão do Obsidian.

---

#### Etapa 3: Diagnóstico da Falha de Atualização e Download do `.deb` Oficial

**[Instruções]**

Localizar instaladores baixados anteriormente, identificar por que o download pelo navegador não atualizava a instalação existente, corrigir a falha de download causada por URL incorreta (`https://github.com` sem endpoint da API) e baixar o pacote `.deb` oficial mais recente via API do GitHub com validação de integridade antes da instalação.

**[Comandos rodados no WSL]**

```bash
# Tentativa inicial (com erro de URL)
ls -lt ~/Downloads/obsidian*.deb
curl -s [https://github.com](https://github.com) \
  | grep "browser_download_url.*amd64\.deb" \
  | cut -d '"' -f 4 \
  | wget -i - -O /tmp/obsidian_latest.deb
pkill -f /opt/Obsidian/obsidian
sudo apt install /tmp/obsidian_latest.deb

# Limpeza, inspeção das pastas de Downloads e download corrigido
rm -f /tmp/obsidian_latest.deb
ls -lt ~/Downloads /mnt/c/Users/davis/Downloads 2>/dev/null | grep -i obsidian

DEB_URL=$(curl -fsSL [https://api.github.com/repos/obsidianmd/obsidian-releases/releases/latest](https://api.github.com/repos/obsidianmd/obsidian-releases/releases/latest) \
  | grep -oE 'https://[^"]+amd64\.deb' | head -n 1)
echo "URL: $DEB_URL"
curl -fL "$DEB_URL" -o /tmp/obsidian_latest.deb
file /tmp/obsidian_latest.deb
ls -lh /tmp/obsidian_latest.deb
```

**[Resultados]**

- **Na tentativa inicial:** `ls` retornou `No such file or directory`; `wget` retornou `No URLs found in -`; `apt` falhou com `E: Could not read meta data from /tmp/obsidian_latest.deb` e `could not locate member control.tar`.
- **Na inspeção de Downloads (Ubuntu e Windows):** encontrados apenas arquivos `.md`, três arquivos `Obsidian-1.15.0*.AppImage` (`132M` cada) em `~/Downloads` e um `Obsidian-1.15.0.exe` (`324M`) em `/mnt/c/Users/davis/Downloads` — nenhum `.deb`.
- **No download corrigido:**
  - `URL: https://github.com/obsidianmd/obsidian-releases/releases/download/v1.16.2/obsidian_1.16.2_amd64.deb`
  - `file`: `/tmp/obsidian_latest.deb: Debian binary package (format 2.0), with control.tar.xz/, data compression xz`
  - `ls -lh`: `103M Dec 27 12:04 /tmp/obsidian_latest.deb`

**[Conclusões]**

- A atualização pelo navegador falhava por três fatores combinados: o botão principal da página oficial de download para Linux baixa por padrão o formato **AppImage** (`Download for Linux (AppImage)`), que não substitui a instalação `.deb` em `/opt/Obsidian`; navegadores no Linux/WSL não instalam pacotes `.deb` automaticamente; e nas pastas de Downloads havia apenas arquivos `.AppImage` e `.exe` da versão `1.15.0`, sem nenhum pacote `.deb`.
- O pacote oficial `obsidian_1.16.2_amd64.deb` (`103M`) foi baixado via API de releases do GitHub e validado como pacote Debian íntegro.

**[Justificativas]**

A presença exclusiva de arquivos `.AppImage` em `~/Downloads` confirma o comportamento padrão do botão principal do site oficial (o link **Deb** fica separado abaixo, na seção Linux). Já o erro da tentativa inicial ocorreu porque o `curl` consultava a página inicial do GitHub em vez da API de releases (`api.github.com/repos/obsidianmd/obsidian-releases/releases/latest`), gerando um `/tmp/obsidian_latest.deb` vazio/corrompido sem `control.tar`. A saída de `file` confirmando `Debian binary package (format 2.0), with control.tar.xz/` comprova a integridade do pacote antes de invocá-lo no `apt`.

---

#### Etapa 4: Upgrade do Pacote `.deb` e Limpeza de Arquivos Obsoletos

**[Instruções]**

Encerrar o processo ativo do Obsidian, instalar o pacote `1.16.2` sobre a versão `1.15.0` via `apt`, confirmar a atualização, remover o arquivo temporário e excluir os instaladores obsoletos da versão `1.15.0` preservando todos os arquivos `.md`.

**[Comandos rodados no WSL]**

```bash
pkill -f /opt/Obsidian/obsidian
sudo apt install /tmp/obsidian_latest.deb
dpkg -l | grep -i obsidian
rm -f /tmp/obsidian_latest.deb

ls -lh ~/Downloads/Obsidian-1.15.0*.AppImage /mnt/c/Users/davis/Downloads/Obsidian-1.15.0.exe 2>/dev/null
rm -f ~/Downloads/Obsidian-1.15.0*.AppImage /mnt/c/Users/davis/Downloads/Obsidian-1.15.0.exe
ls -lh ~/Downloads /mnt/c/Users/davis/Downloads 2>/dev/null | grep -i obsidian
```

**[Resultados]**

- **Upgrade (`apt`):** `Unpacking obsidian (1.16.2) over (1.15.0)`, `Setting up obsidian (1.16.2)`, `update-alternatives: using /opt/Obsidian/obsidian to provide /usr/bin/obsidian (obsidian) in auto mode`, `After this operation, 43.1 MB disk space will be freed.`
- **Verificação (`dpkg -l`):** `ii  obsidian  1.16.2  amd64`.
- **Limpeza de Downloads:** removidos três arquivos `Obsidian-1.15.0*.AppImage` (`132M` cada) e `Obsidian-1.15.0.exe` (`324M`); listagem final manteve intactos os `7` arquivos `.md` relacionados ao Obsidian.

**[Conclusões]**

- O pacote `.deb` do Obsidian foi atualizado com sucesso de `1.15.0` para `1.16.2` (`amd64`).
- Foram liberados aproximadamente `720 MB` com a remoção dos instaladores antigos, somados a `43,1 MB` liberados pelo próprio upgrade.

**[Justificativas]**

O comando `sudo apt install /tmp/obsidian_latest.deb` resolve dependências automaticamente e atualiza o registro do `dpkg` e do `update-alternatives`. A listagem final pós-`rm` comprova que nenhum arquivo `.md` foi afetado.

---

#### Etapa 5: Configuração do `obsidian-cli` no `PATH` do WSL

**[Instruções]**

Iniciar o Obsidian atualizado em segundo plano, adicionar `/opt/Obsidian` ao final da variável `PATH` no `~/.bashrc`, recarregar o shell e validar o acesso global ao binário `obsidian-cli`.

**[Comandos rodados no WSL]**

```bash
obsidian &
echo 'export PATH="$PATH:/opt/Obsidian"' >> ~/.bashrc
source ~/.bashrc
which obsidian-cli
obsidian-cli --help
```

**[Resultados]**

- `obsidian &`: iniciou em segundo plano via `setsid -f /usr/bin/obsidian --ozone-platform=x11 < /dev/null >> "$HOME/obsidian-startup.log" 2>&1`.
- `which obsidian-cli`: retornou `/opt/Obsidian/obsidian-cli`.
- `obsidian-cli --help`: exibiu a lista completa de comandos nativos da CLI (incluindo `version`, `vaults`, `search`, `files`, `orphans`, `unresolved`, `tasks`, `daily:append`, `plugins:enabled`, `base:query`, comandos `dev:*` e o comando de plugin `templater:create-from-template`).

**[Conclusões]**

- O `obsidian-cli` está acessível globalmente em qualquer diretório do WSL.
- A instância gráfica do Obsidian sob WSLg responde normalmente à CLI, incluindo integração com o plugin comunitário Templater.

**[Justificativas]**

Posicionar `/opt/Obsidian` no **final** do `PATH` (`$PATH:/opt/Obsidian`) preserva a prioridade de `/usr/bin/obsidian` (gerenciado pelo `update-alternatives`) para abertura gráfica, evitando conflito de nomes e expondo apenas `obsidian-cli` a partir de `/opt/Obsidian`.

---

#### Etapa 6: Validação Prática da CLI, `jq`, Script de Relatório e `cron`

**[Instruções]**

Testar comandos de consulta e escrita na CLI, corrigir a sintaxe do filtro `jq` para `search format=json`, criar o script executável `~/bin/obs-check.sh`, registrar o agendamento diário no `crontab` e limpar resíduos de log anteriores.

**[Comandos rodados no WSL]**

```bash
# Consultas e escrita na CLI
obsidian-cli version
obsidian-cli vaults verbose
obsidian-cli search query="termo" format=json
obsidian-cli plugins:enabled filter=community versions
obsidian-cli daily:append content="- Tarefa rápida"

# Teste jq (erro inicial e correção)
obsidian-cli search query="TODO" format=json | jq -r '.[].path' | sort -u
obsidian-cli search query="TODO" format=json | jq -r '.[]' | sort -u

# Resumo estruturado e plugins com jq
jq -n \
  --arg version "$(obsidian-cli version)" \
  --argjson files "$(obsidian-cli vault=davis files total)" \
  --argjson orphans "$(obsidian-cli vault=davis orphans total)" \
  --argjson tasks_todo "$(obsidian-cli vault=davis tasks todo total)" \
  '{version: $version, files: $files, orphans: $orphans, tasks_todo: $tasks_todo}'

obsidian-cli plugins:enabled filter=community versions format=json \
  | jq -r '.[] | "\(.id)@\(.version)"'

# Criação e execução do script de relatório
mkdir -p ~/bin
cat <<'EOF' > ~/bin/obs-check.sh
#!/usr/bin/env bash
set -euo pipefail

VAULT="${1:-davis}"
OUT_DIR="${HOME}/obsidian-reports"
mkdir -p "$OUT_DIR"

STAMP="$(date +%F_%H%M)"
REPORT="${OUT_DIR}/${VAULT}_${STAMP}.md"

{
  echo "# Resumo do vault: ${VAULT} ($(date '+%F %T'))"
  echo "- Versão: $(obsidian-cli version)"
  echo "- Arquivos: $(obsidian-cli vault="$VAULT" files total)"
  echo "- Links órfãos: $(obsidian-cli vault="$VAULT" orphans total)"
  echo "- Links sem destino: $(obsidian-cli vault="$VAULT" unresolved total)"
  echo ""
  echo "## Tarefas pendentes (top 20)"
  obsidian-cli vault="$VAULT" tasks todo format=text | head -n 20
} > "$REPORT"

echo "Relatório salvo em: $REPORT"
EOF
chmod +x ~/bin/obs-check.sh
~/bin/obs-check.sh davis

# Configuração do cron e limpeza de log residual
crontab -e
crontab -l
rm -f ~/obsidian-cron.log
```

**[Resultados]**

- `obsidian-cli version`: `1.16.2 (installer 1.16.2)`.
- `obsidian-cli vaults verbose`: listou os `14` vaults e respectivos caminhos sob `/home/davis/...`.
- `obsidian-cli daily:append`: `Added to: 2026-12-27.md`.
- `jq -r '.[].path'` falhou com `jq: error (at <stdin>:1): Cannot index string with string "path"`; a versão corrigida `jq -r '.[]' | sort -u` retornou a lista ordenada dos `37` arquivos contendo `TODO`.
- Resumo JSON do vault `davis`: `{"version": "1.16.2 (installer 1.16.2)", "files": 7340, "orphans": 7291, "tasks_todo": 38}`.
- Plugins ativos (`jq`): `copilot@4.1.2`, `dataview@0.5.68`, `obsidian-link-converter@0.1.6`, `templater-obsidian@2.27.0`.
- `~/bin/obs-check.sh davis`: gerou `/home/davis/obsidian-reports/davis_2026-12-27_1224.md`.
- `crontab -e` (via `/bin/nano`): `crontab: installing new crontab`; `crontab -l` confirmou:
  `0 19 * * * pgrep -f /opt/Obsidian/obsidian >/dev/null && DISPLAY=:0 /opt/Obsidian/obsidian-cli vault=davis daily:append content="- [ ] Revisar pendências do dia" >> /home/davis/obsidian-cron.log 2>&1`
- `rm -f ~/obsidian-cron.log`: removeu o log residual (`0: command not found`) gerado por colagem anterior da linha do crontab diretamente no Bash.

**[Conclusões]**

- `obsidian-cli search ... format=json` retorna um **array JSON de strings** (caminhos de arquivo), não um array de objetos com chave `.path`.
- O script `/home/davis/bin/obs-check.sh` está criado, executável e funcional.
- O job agendado no `crontab` está instalado com guarda de processo ativo e log limpo.

**[Justificativas]**

O erro de indexação do `jq` (`Cannot index string with string "path"`) confirma que cada elemento do array retornado por `search format=json` é uma string simples. A guarda `pgrep -f /opt/Obsidian/obsidian >/dev/null && DISPLAY=:0 ...` no `crontab` evita falhas de comunicação IPC quando o Obsidian estiver fechado e supre o ambiente mínimo do `cron` no WSL.

---

#### Etapa 7: Persistência de Aliases e Ativação de `systemd` no WSL

**[Instruções]**

Persistir os aliases da CLI no `~/.bashrc`, habilitar `systemd=true` em `/etc/wsl.conf` para inicialização automática do daemon `cron`, reiniciar o WSL via PowerShell e validar todos os componentes após o reinício.

**[Comandos rodados no WSL]**

```bash
# Persistência dos aliases
cat <<'EOF' >> ~/.bashrc

# Aliases Obsidian CLI
alias obs-ver='obsidian-cli version'
alias obs-vaults='obsidian-cli vaults verbose'
alias obs-todo='obsidian-cli daily:append content="- [ ] "'
alias obs-plugins='obsidian-cli plugins:enabled filter=community versions format=tsv'
alias obs-davis='obsidian-cli vault=davis'
EOF
source ~/.bashrc

# Habilitação do systemd no WSL
printf '\n[boot]\nsystemd=true\n' | sudo tee -a /etc/wsl.conf
```

```powershell
# Reinício do WSL no PowerShell (Windows)
wsl --shutdown
wsl
```

```bash
# Validação pós-reinício no WSL
ps -p 1 -o comm=
systemctl is-active cron && systemctl is-enabled cron
alias obs-ver obs-vaults obs-todo obs-plugins obs-davis
which obsidian-cli
```

**[Resultados]**

```text
systemd
active
enabled
alias obs-ver='obsidian-cli version'
alias obs-vaults='obsidian-cli vaults verbose'
alias obs-todo='obsidian-cli daily:append content="- [ ] "'
alias obs-plugins='obsidian-cli plugins:enabled filter=community versions format=tsv'
alias obs-davis='obsidian-cli vault=davis'
/opt/Obsidian/obsidian-cli
```

**[Conclusões]**

- O `systemd` está ativo como processo inicial (`PID 1`) no WSL.
- O serviço `cron` está `active` e `enabled`, iniciando automaticamente após qualquer reinício do WSL ou do Windows.
- Todos os `5` aliases (`obs-ver`, `obs-vaults`, `obs-todo`, `obs-plugins`, `obs-davis`) e o caminho `/opt/Obsidian/obsidian-cli` no `PATH` estão persistidos e operacionais em novas sessões do shell.

**[Justificativas]**

A verificação executada após `wsl --shutdown` e reabertura limpa do `wsl` elimina falsos positivos de estado em memória, comprovando que tanto o `systemd`/`cron` quanto as configurações de `~/.bashrc` persistem entre ciclos de reinicialização do ambiente.

---

## 2. Fundamentos do Obsidian: `include::`, Metadados e Busca Global

### 2.1. O recurso `include::` (Dataview) versus Incorporação Nativa

No Obsidian, a sintaxe `include::` **não é um recurso nativo**, mas sim um campo em linha (*inline field*) utilizado principalmente pelo plugin comunitário [Dataview][4] ou por templates e scripts personalizados.

- **Funcionamento de `chave:: valor`:** no Dataview, dois-pontos duplos (`::`) no corpo do texto transformam o par em metadado consultável, equivalente às propriedades YAML. A chave (`include`) é escolhida pelo autor e o valor vem após `::` (ex.: `include:: [[Nome da Nota]]` ou `include:: true`).
- **Usos comuns:** filtragem em tabelas/listas do Dataview (`WHERE include = true`) ou marcação para scripts externos de exportação e compilação de documentos.
- **Incorporação nativa (*Embed*):** para exibir o conteúdo de uma nota dentro de outra sem plugins, usa-se exclamação antes do link: `![[Nome da Nota]]` (nota inteira) ou `![[Nome da Nota#Subtítulo]]` (seção específica).

### 2.2. Metadados (`Properties` / Propriedades)

Os metadados ficam em um bloco *YAML frontmatter* delimitado por `---` no início do arquivo e são exibidos como formulário editável:

- **Criação:** digitar `---` na primeira linha ou pressionar `Ctrl + ;`.
- **Tipos nativos:** Texto, Lista (*array*), Número, Caixa de seleção (booleano), Data, Data e hora e Tags.
- **Propriedades padrão:** `tags`, `aliases` e `cssclasses`.
- **Gerenciamento global:** o painel *All properties* lista todos os metadados do cofre, mostra frequência de uso e permite renomear chaves em massa.

### 2.3. Busca Global e Cruzamento com Metadados

Acessada via `Ctrl + Shift + F`, a [Busca do Obsidian][5] indexa arquivos em tempo real:

- **Operadores lógicos:** espaço (`E`), `OR` em maiúsculas (`OU`), `-` (exclusão) e `( )` (agrupamento).
- **Busca exata e Regex:** `"termo exato"` e `/regex/`.
- **Filtros de contexto:** `file:`, `path:`, `tag:`, `line:`, `section:` e `task-todo:`.

Para cruzar Busca Global com Propriedades, envolva chave e valor entre colchetes (`[ ]`):

| Sintaxe na Busca | O que encontra |
| --- | --- |
| `[status]` | Notas que possuem a propriedade `status` (com qualquer valor). |
| `[status:rascunho]` | Notas em que `status` contém a palavra `rascunho`. |
| `[status:"em andamento"]` | Notas em que `status` tem exatamente o texto `"em andamento"`. |
| `[status:null]` | Notas em que a propriedade `status` existe, mas está vazia. |
| `-[status:concluido]` | Exclui notas que tenham `status` definido como `concluido`. |
| `[status:rascunho OR revisao]` | Notas em que `status` é `rascunho` ou `revisao`. |

> Buscas complexas podem ser salvas nos *Bookmarks* do Obsidian ou transformadas em tabelas dinâmicas nativas com o recurso **Bases**.

---

## 3. Padrão de Metadados YAML e Templates Técnicos

### 3.1. Esquema YAML Base e Vocabulário Controlado

```yaml
---
id: DOC-001
title: Título Técnico do Documento
type: adr # opcoes: adr | arquitetura | api | runbook | requisito | guia
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-sistema
owner: "@seu-usuario"
created: 2026-12-26
updated: 2026-12-26
tags:
  - docs/tecnica
aliases: []
---
```

Para traduzir os nomes sem sugerir que as chaves YAML mudaram, mantenha a chave original entre parênteses:

| Campo em português (chave YAML) | Tipo no Obsidian | Função na documentação técnica |
| --- | --- | --- |
| Identificador (`id`) | Texto | Identifica o documento de forma imutável, mesmo que ele seja renomeado. |
| Tipo (`type`) | Texto | Classifica o artefato sem depender de pastas rígidas. |
| Situação (`status`) | Texto | Indica a validade do documento (`rascunho`, `em-revisao`, `aprovado`, `obsoleto`). |
| Versão (`version`) | Texto | Registra o versionamento semântico (SemVer), alinhado à documentação como código. |
| Sistema (`system`) | Texto | Agrupa documentos do mesmo serviço, módulo ou produto. |
| Responsável (`owner`) | Texto | Indica quem responde pela manutenção técnica do documento. |
| Criação / Atualização (`created` / `updated`) | Data | Registra quando o documento foi criado e atualizado. |
| Etiquetas (`tags`) | Lista | Agrupa tópicos transversais (ex.: `seguranca`, `deploy`). Não duplique em `tags` o valor de `system`. |

**Consultas de auditoria na Busca Global:**

- Documentos válidos de um sistema: `[system:pagamentos] [status:aprovado]`
- Pendentes de revisão do usuário: `[owner:"@seu-usuario"] [status:rascunho OR em-revisao]`
- ADRs ativos: `[type:adr] -[status:obsoleto]`


>**Vocabulário controlado:** use sempre letras minúsculas e hifens nos valores de `type`, `status` e `system` (ex.: `em-revisao`).

---

### 3.2. Templates Completos (ADR, API e Requisitos)

Salve os modelos na pasta de templates do cofre (ex.: `_templates/`). Com os plugins **Templates** ou **Templater**, `{{date}}` e `{{title}}` são preenchidos automaticamente.

#### Template de ADR (`template-adr.md`)

```markdown
---
id: ADR-001
title: Título da Decisão Arquitetural
type: adr
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-sistema
owner: "@seu-usuario"
paths:
  - "src/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/adr
  - arquitetura
aliases: []
---

# {{title}}

## Contexto e Problema

Descreva o cenário técnico atual, restrições e o problema que precisa ser resolvido.

## Opções Consideradas

1. **Opção A (Escolhida):** breve descrição.
2. **Opção B:** breve descrição.

## Decisão

O que foi decidido e por que essa abordagem resolve o problema melhor que as alternativas.

## Diretrizes de Implementação (Para Desenvolvedores e IA)

- **O que fazer:** regras obrigatórias ao escrever código nos `paths` listados.
- **O que evitar:** antipadrões ou bibliotecas proibidas por esta decisão.

## Consequências

- **Positivas:** ganhos de desempenho, manutenção ou segurança.
- **Negativas / Trade-offs:** complexidade adicional ou limitações aceitas.
```

#### Template de Especificação de API (`template-api.md`)

~~~markdown
---
id: API-001
title: Nome do Recurso ou Endpoint
type: api
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-servico
owner: "@seu-usuario"
paths:
  - "src/api/**/*.ts"
  - "src/routes/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/api
  - contrato
aliases: []
---

# {{title}}

## Visão Geral

Objetivo deste endpoint e regras de negócio principais.

## Contrato do Endpoint

- **Método e Rota:** `POST /api/v1/recurso`
- **Autenticação:** Bearer Token (JWT) / Escopo necessário: `recurso:write`
- **Rate Limit:** 60 requisições/minuto

### Parâmetros e Payload (Request)

```json
{
  "campo_obrigatorio": "string",
  "quantidade": 10
}
```

- `campo_obrigatorio` (string, obrigatório): regra de validação (ex.: mínimo 3 caracteres).
- `quantidade` (integer, opcional, padrão `1`): deve ser maior que zero.

### Respostas (Response)

- **`201 Created` (Sucesso):**

```json
{
  "id": "uuid-v4",
  "status": "criado"
}
```

- **`400 Bad Request`:** payload inválido ou falha de validação.
- **`401 Unauthorized`:** token ausente ou expirado.

## Critérios de Aceite / Testes

- [ ] Deve retornar `400` se `quantidade` for negativa.
- [ ] Deve persistir o registro e disparar evento de auditoria.
~~~

#### Template de Requisitos (`template-requisito.md`)

```markdown
---
id: REQ-001
title: Nome Funcional do Requisito
type: requisito
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-modulo
owner: "@seu-usuario"
paths:
  - "src/modules/modulo/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/requisito
aliases: []
---

# {{title}}

## Descrição Funcional

Como [perfil de usuário], quero [ação desejada] para que [benefício/valor de negócio].

## Regras de Negócio

1. **RN01:** detalhe a condição ou cálculo exato.
2. **RN02:** especifique exceções ou bloqueios.

## Requisitos Não Funcionais

- **Desempenho:** tempo máximo de resposta esperado (ex.: `< 200ms`).
- **Segurança / Privacidade:** restrições de acesso ou mascaramento de dados (LGPD).

## Critérios de Aceite (Dado / Quando / Então)

- **Cenário 1: Fluxo Principal**
  - **Dado** que o usuário possui permissão válida,
  - **Quando** executar a ação X com dados válidos,
  - **Então** o sistema deve registrar Y e retornar confirmação.
- **Cenário 2: Tratamento de Erro**
  - **Dado** um dado inválido ou fora do prazo,
  - **Quando** tentar submeter,
  - **Então** o sistema deve bloquear e exibir a mensagem Z.

## Rastreabilidade

- **ADRs relacionados:** [ADR-001](../adr/adr-001-exemplo.md)
- **APIs impactadas:** [API-001](../api/api-001-exemplo.md)
```

---

## 4. Convenção Universal de Links, Títulos, TOC e Notas Atômicas

### 4.1. Compatibilidade Simultânea (Obsidian + VS Code + GitHub)

Para funcionar nos três ambientes simultaneamente, os links internos devem seguir CommonMark / GFM com caminhos relativos, extensão `.md` explícita e nomes de arquivo em `kebab-case` (minúsculas, sem acentos, sem espaços):

| Tipo | Sintaxe | Comportamento | Portabilidade |
| --- | --- | --- | --- |
| **Nota Inteira (Caminho Relativo)** | `[Texto](./pasta/arquivo.md)` | Abre o arquivo de destino diretamente. | 100% Universal. |
| **Nome com Espaços (`%20`)** | `[Texto](minha%20nota.md)` | Resolve nomes legados com espaços (evitar `<minha nota.md>`). | 100% Universal (mas eliminar `%20` adotando `kebab-case`). |
| **Subtítulo na Mesma Nota** | `[Ir para Seção](#secao)` | Rola até o cabeçalho no mesmo arquivo. | Condicional (ver Regra de Precedência abaixo). |
| **Subtítulo em Outra Nota** | `[Ir para Seção](./arquivo.md#secao)` | Abre o arquivo na seção indicada. | Condicional (extensão `.md` obrigatória antes de `#`). |
| **Imagem Local (Embed)** | `![Descrição](assets/diagrama.png)` | Renderiza a imagem no corpo do texto. | 100% Universal (sem largura proprietária do Obsidian). |
| **Arquivo Não Markdown** | `[Código Fonte](../src/app.ts)` | Abre código, JSON ou PDF no visualizador padrão. | 100% Universal. |

**Recursos exclusivos do Obsidian (proibidos em documentação portável):** `[[Wikilinks]]`, referências de bloco (`#^id`), embeds de notas (`![[...]]`) e links de referência com rodapé (`[Texto][1]`).

### 4.2. Regra de Precedência para Títulos, Âncoras (`#`) e TOC

GitHub e VS Code convertem espaços de cabeçalhos em hifens (`#como-configurar`), enquanto o Obsidian preserva espaços como `%20`, mantém maiúsculas e `/`, e remove `:` (`#Como%20Configurar`). Para eliminar esse conflito sem sacrificar a legibilidade nem o consumo de tokens:

1. **Regra Preferencial (Leitura Natural + Economia de Tokens):** mantenha os títulos (`#`, `##`, `###`) escritos em **português natural**, aponte o link para o arquivo inteiro (`[Regras de Processo](regras-de-processo.md)`) e indique a seção logo após o link (`§7.1` ou `— Seção "Gestão de Tokens"`). Agentes de IA usam `grep`/`ripgrep` para ler apenas o intervalo de linhas da seção, sem carregar o arquivo inteiro.
2. **Exceção para Âncora Cross-Plataforma (`#secao` obrigatória):** quando um link clicável direto para subtítulo precisar funcionar simultaneamente no Obsidian, VS Code e GitHub, escreva o cabeçalho referenciado como *slug puro* (tudo minúsculo, sem acentos, sem pontuação e com hifens, ex.: `## configuracao-inicial` -> `[Configuração](#configuracao-inicial)`).
3. **Table of Contents (TOC):** não criar TOC manual por padrão; usar o índice nativo do GitHub e o painel *Outline* do VS Code e do Obsidian. Quando obrigatória, listar apenas `##` (H2) curtos ou em *slug puro*.

### 4.3. Por que eliminar `%20` e como tratar Crases em Links

- **Eliminação de `%20` (`kebab-case` nos nomes de arquivo):** evita divergência de âncoras, reduz alucinações de caminho e consumo de tokens na IA (`%20` gasta 2–3 tokens contra 1 do hífen), evita quebras em scripts Bash/WSL e melhora a legibilidade de *diffs* no Git.
- **Links entre crases:** no Obsidian, `` `[[Nota]]` `` ou `` `[Texto](arquivo.md)` `` são tratados como código literal e ignorados pelo grafo e *backlinks*. Use crases apenas para caminhos de código ou exemplos sintáticos em arquivos de instrução (como `AGENTS.md`); em notas reais, nunca envolva links internos em crases.

### 4.4. Configuração Nativa de Ambiente e Link Converter

- **Obsidian (*Arquivos e links*):** `Usar [[Wikilinks]]` = Desativado | `Formato do novo link` = Caminho relativo ao arquivo | `Atualizar automaticamente links internos` = Ativado.
- **VS Code:** `"markdown.updateLinksOnFileMove.enabled": "always"`.
- **Conversão em massa de Wikilinks antigos:** usar o plugin [Obsidian Link Converter][6] (`ozntel`), já ativo no ambiente (`0.1.6`), com *Final Link Format* = `Relative`, executando `Link Converter: Convert all links in Vault to Markdown` pela Paleta de Comandos (`Ctrl + P`).

### 4.5. Notas Atômicas (50–150 Linhas) e Padrão MOC

Manter cada nota focada em um único assunto (50 a 150 linhas) evita o fenômeno *Lost in the Middle* em LLMs, reduz o consumo de tokens, permite roteamento cirúrgico por `paths:` e preserva a confiabilidade do campo `status` no Obsidian.

- **Responsabilidade Única:** 1 ADR = 1 decisão; 1 API = 1 recurso/domínio; 1 Requisito = 1 funcionalidade coesa; máximo 1 exemplo completo de Request/Response e 1 caso de erro.
- **Gatilho de divisão:** mais de 3–4 subtítulos `##`, ultrapassar ~150 linhas ou `paths:` cobrindo módulos distintos.
- **Padrão MOC (*Map of Content*) + Notas Filhas:** ao dividir uma nota extensa (ex.: `api-usuarios.md`), crie notas filhas em `kebab-case` (`api-usuarios-cadastro.md`, `api-usuarios-autenticacao.md`, `api-usuarios-recuperacao-senha.md`) com `paths:` específicos e transforme o arquivo original em um índice enxuto (~40 linhas) com links inline para as filhas.

---

## 5. Arquitetura de Integração Nativa em `ext4` (Obsidian + VS Code + Claude Code + Codex)

Como o Obsidian e todos os `14` vaults residem nativamente no Ubuntu/WSL (`ext4`, sob `/home/davis/...`), toda a ponte opera sem cruzamento Windows (`/mnt/c/`), com I/O nativo e permissões POSIX completas.

### 5.1. Decomposição Semântica Atômica da Conexão em `ext4`

1. **Átomo 1 — Segregação Lógica em `ext4`:** o cofre do Obsidian (ex.: `~/obsidian-vault/projetos/davis`) e o repositório de código (`~/davis`) permanecem em diretórios distintos dentro de `/home/davis/`, eliminando overhead de ponte NTFS/ext4 e mantendo `.obsidian/` fora do código.
2. **Átomo 2 — Espelhamento Direto via Symlinks POSIX:** na raiz `~/davis`, criam-se dois links simbólicos apontando para a subpasta do projeto no cofre: `docs` (acesso geral de Codex, Claude Code e terminal) e `.claude/rules/obsidian-docs` (carregamento condicional por `paths:` no Claude Code), com sincronização *zero-latency* sobre o mesmo inode.
3. **Átomo 3 — Autorização de Escopo via Multi-root Workspace:** o arquivo `davis.code-workspace` declara ambas as pastas em `"folders"` e ativa `"search.followSymlinks": true`, autorizando leitura/escrita na sandbox dos agentes e unificando a busca global do VS Code.
4. **Átomo 4 — Blindagem via `.gitignore`:** `docs`, `.claude/rules/obsidian-docs` e `*.code-workspace` são listados no `.gitignore`, impedindo que caminhos absolutos locais (`/home/davis/...`) quebrem em outros ambientes ou pipelines de CI.

### 5.2. Script de Configuração Nativa no Ubuntu/WSL (`setup-obsidian-bridge.sh`)

```bash
# 1. Defina o caminho nativo (ext4) da subpasta do projeto no seu cofre Obsidian
OBSIDIAN_DOCS_PATH="/home/davis/obsidian-vault/projetos/meu-projeto"

if [ ! -d "$OBSIDIAN_DOCS_PATH" ]; then
  echo "Erro: Pasta não encontrada em $OBSIDIAN_DOCS_PATH"
  exit 1
fi

# 2. Cria os links simbólicos POSIX (Codex e Claude Code)
ln -sfn "$OBSIDIAN_DOCS_PATH" docs
mkdir -p .claude/rules
ln -sfn "$OBSIDIAN_DOCS_PATH" .claude/rules/obsidian-docs

# 3. Protege o Git via .gitignore (sem duplicar entradas)
touch .gitignore
grep -qxF "docs" .gitignore || echo "docs" >> .gitignore
grep -qxF ".claude/rules/obsidian-docs" .gitignore || echo ".claude/rules/obsidian-docs" >> .gitignore
grep -qxF "*.code-workspace" .gitignore || echo "*.code-workspace" >> .gitignore

# 4. Cria AGENTS.md e ponte CLAUDE.md se não existirem
if [ ! -f "CLAUDE.md" ]; then
  echo "@AGENTS.md" > CLAUDE.md
fi

# 5. Gera o Multi-root Workspace para o VS Code no WSL
PROJECT_NAME=$(basename "$PWD")
cat << EOF > "${PROJECT_NAME}.code-workspace"
{
  "folders": [
    {
      "name": "Código (Ubuntu/WSL)",
      "path": "."
    },
    {
      "name": "Docs (Obsidian)",
      "path": "$OBSIDIAN_DOCS_PATH"
    }
  ],
  "settings": {
    "search.followSymlinks": true
  }
}
EOF

echo "Integração concluída! Abra no VS Code com: code ${PROJECT_NAME}.code-workspace"
```

### 5.3. Slash Commands do Claude Code (`.claude/commands/`)

#### `.claude/commands/implementar-doc.md`

```markdown
---
description: Lê uma especificação técnica do Obsidian pelo ID, valida o status e implementa o código correspondente.
---

Você recebeu a tarefa de implementar a especificação identificada por: **$ARGUMENTS**

Siga rigorosamente este fluxo antes e depois de escrever código:

1. **Localização e Validação:**
   - Procure na pasta `docs/` pelo arquivo Markdown que contenha `id: $ARGUMENTS` no frontmatter YAML.
   - Se o arquivo não existir, pare e informe o usuário.
   - Verifique o campo `status`:
     - Se for `rascunho` ou `em-revisao`: **Pare imediatamente**, avise o usuário que o documento ainda não foi aprovado e pergunte se ele deseja prosseguir mesmo assim.
     - Se for `obsoleto`: **Recuse a implementação** e sugira buscar a versão atualizada.

2. **Execução:**
   - Restrinja ou priorize suas alterações nos arquivos que correspondem aos globs definidos na chave `paths` do YAML.
   - Implemente o código atendendo a todas as regras de negócio, contratos e diretrizes descritas no documento.

3. **Verificação e Encerramento:**
   - Revise cada item da seção `Critérios de Aceite` da nota e escreva/execute testes para validá-los.
   - Atualize a propriedade `updated` no frontmatter YAML da nota do Obsidian com a data de hoje (`YYYY-MM-DD`).
   - Se houver checkboxes (`- [ ]`) nos critérios de aceite que foram validados pelos testes, marque-os como concluídos (`- [x]`).
```

#### `.claude/commands/documentar-codigo.md`

~~~markdown
---
description: Analisa um arquivo ou diretório de código existente e gera uma nota técnica padronizada no Obsidian (docs/).
---

Analise o código-fonte em: **$ARGUMENTS**

Siga exatamente estas etapas para gerar a documentação técnica na pasta `docs/`:

1. **Classificação e Sequenciamento de ID:**
   - Identifique a natureza do código analisado:
     - Rotas/endpoints -> `type: api` (prefixo `API-`)
     - Regra de negócio/domínio -> `type: requisito` (prefixo `REQ-`)
     - Configuração estrutural/infra/padrão -> `type: adr` (prefixo `ADR-`)
   - Busque em `docs/` o maior número de `id` existente para aquele prefixo e gere o próximo sequencial.

2. **Preenchimento Rigoroso do Frontmatter YAML:**
   - Crie o arquivo em `docs/<tipo>/<id>-<slug-do-titulo>.md` em `kebab-case` com:
     ```yaml
     ---
     id: <PREFIXO-NNN>
     title: <Título Claro Técnico e>
     type: <api | requisito | adr>
     status: em-revisao
     version: 1.0.0
     system: <nome-do-modulo-ou-sistema>
     owner: "@ia-gerado"
     paths:
       - "<caminho-exato-do-arquivo-analisado>"
     created: 2026-12-27
     updated: 2026-12-27
     tags:
       - docs/<tipo>
       - engenharia-reversa
     aliases: []
     ---
     ```
   - Defina sempre `status: em-revisao` para aguardar validação humana no Obsidian (busca salva: `[status:em-revisao] tag:#engenharia-reversa`).

3. **Extração do Conteúdo Técnico:**
   - **Se `type: api`:** métodos HTTP, rotas, autenticação, Request/Response e códigos de erro.
   - **Se `type: requisito`:** regras de negócio e Critérios de Aceite (Dado/Quando/Então).
   - **Se `type: adr`:** padrão arquitetural, bibliotecas e diretrizes observadas.

4. **Finalização:**
   - Salve via symlink `docs/` e retorne o caminho criado e um resumo do que precisa ser revisado.
~~~

**Auditoria rápida de critérios pendentes no WSL:**

```bash
grep -rn "\- \[ \]" docs/ --include="*.md"
```

### 5.4. `AGENTS.md` Consolidado (Codex + Claude Code)

```markdown
# Diretrizes de Documentação Técnica e Desenvolvimento Assistido por IA

A documentação técnica deste projeto reside na pasta `docs/` (vinculada via symlink POSIX ao cofre do Obsidian em `ext4`). Todas as especificações, ADRs, contratos de API e requisitos devem ser consultados antes de planejar ou alterar qualquer código.

---

## 1. Governança de Metadados (Frontmatter YAML)

Antes de implementar qualquer funcionalidade ou alterar arquivos em `src/`, localize os documentos relevantes em `docs/` e valide obrigatoriamente o cabeçalho YAML:

- **`status: aprovado`**: Fonte da verdade. Siga rigorosamente todas as regras, contratos e restrições descritas no documento.
- **`status: rascunho` ou `em-revisao`**: **Pare antes de codar.** Avise o desenvolvedor que a especificação ainda não foi aprovada e aguarde confirmação explícita para prosseguir.
- **`status: obsoleto`**: Ignore completamente este documento.
- **`paths`**: Verifique se os arquivos que serão criados ou editados correspondem aos padrões glob listados nesta propriedade.

---

## 2. Economia de Tokens e Leitura Seletiva

- **Não carregue arquivos inteiros desnecessariamente:** Quando um link ou referência indicar uma seção específica (ex.: `§7.1` ou `Seção "Gestão de Tokens"`), utilize busca textual (`grep`/`ripgrep`) para localizar o cabeçalho exato e leia apenas o intervalo de linhas pertinente.
- **Notas atômicas:** Mantenha cada nota focada em um único escopo (50–150 linhas).

---

## 3. Padrão de Nomenclatura e Links (Obsidian + VS Code + GitHub)

1. **Nomenclatura de Arquivos (`kebab-case`):** todo arquivo Markdown em `docs/` deve usar apenas letras minúsculas, sem acentos e separado por hifens (`api-autenticacao.md`).
2. **Títulos Internos:** escreva cabeçalhos em linguagem natural; use *slug puro* apenas quando uma âncora `#secao` cross-plataforma for estritamente necessária.
3. **Formato de Links Internos:** use apenas links Markdown inline com caminhos relativos e extensão `.md` (`[Título Legível](caminho/relativo/arquivo.md)`). Nunca use Wikilinks (`[[...]]`), links de referência (`[Texto][1]`), embeds de notas (`![[...]]`), blocos (`#^id`) ou crases envolvendo links reais. Não repita o nome do arquivo dentro dos colchetes; posicione citações de seção logo após o link (ex.: `[Regras de Processo](regras-de-processo.md) §2–4`).

---

## 4. Sincronização Contínua (Código <-> Documentação)

1. **Alerta de Quebra de Contrato:** se uma alteração em `src/` contradizer um documento `status: aprovado` cujos `paths` correspondam ao arquivo modificado, avise o desenvolvedor antes de finalizar e pergunte se deve atualizar a nota, `version` (SemVer) e `updated`.
2. **Atualização de Metadados:** ao editar notas em `docs/`, atualize `updated` (`YYYY-MM-DD`) preservando todas as chaves YAML existentes.
3. **Engenharia Reversa de Código:** ao documentar código existente, crie a nota em `docs/` com `status: em-revisao`, próximo `id` sequencial, `paths` preenchido e `tags: [engenharia-reversa]`.
```

---

## 6. Scripts Python de Migração e Padronização

Todos os scripts percorrem o repositório inteiro (atravessando symlinks via `os.walk(..., followlinks=True)`), ignoram `.git`, `.obsidian`, `.venv`, `venv`, `node_modules` e `__pycache__`, e executam em modo **simulação (*dry-run*)** por padrão (use `--apply` para gravar).

### 6.1. Conversão de Links de Referência para Inline (`convert_links.py`)

Parser linha a linha sem regex que protege blocos de código (`` ``` `` / `~~~`), converte `[Texto](arquivo.md)[1]`, `[Texto (arquivo.md)][2]` e `` [Texto (`arquivo.md`)][3] `` preservando citações `§`, e remove apenas rodapés efetivamente utilizados.

```bash
cat << 'EOF' > convert_links.py
import os
import sys
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

def parse_ref_def(line: str):
    stripped = line.lstrip(" \t")
    if not stripped.startswith("["):
        return None
    close_idx = stripped.find("]:")
    if close_idx <= 1:
        return None
    ref_id = stripped[1:close_idx].strip().lower()
    target = stripped[close_idx + 2:].strip()
    if not ref_id or not target:
        return None
    return ref_id, target

def replace_links_in_line(line: str, refs: dict, used_ids: set, changes: list) -> str:
    i = 0
    n = len(line)
    out = []

    while i < n:
        if line[i] != "[":
            out.append(line[i])
            i += 1
            continue

        depth = 0
        j = i
        while j < n:
            if line[j] == "[":
                depth += 1
            elif line[j] == "]":
                depth -= 1
                if depth == 0:
                    break
            j += 1

        if j >= n or line[j] != "]":
            out.append(line[i])
            i += 1
            continue

        label = line[i + 1 : j]
        k = j + 1
        existing_url = None

        if k < n and line[k] == "(":
            p_depth = 0
            p = k
            while p < n:
                if line[p] == "(":
                    p_depth += 1
                elif line[p] == ")":
                    p_depth -= 1
                    if p_depth == 0:
                        break
                p += 1
            if p < n and line[p] == ")":
                existing_url = line[k + 1 : p]
                k = p + 1

        if k < n and line[k] == "[":
            r_end = line.find("]", k + 1)
            if r_end != -1:
                raw_id = line[k + 1 : r_end]
                ref_id = raw_id.strip().lower()
                if ref_id in refs:
                    used_ids.add(ref_id)
                    target_url = existing_url if existing_url else refs[ref_id]
                    old_str = line[i : r_end + 1]
                    new_str = f"[{label}]({target_url})"
                    changes.append((old_str, new_str))
                    out.append(new_str)
                    i = r_end + 1
                    continue

        out.append(line[i])
        i += 1

    return "".join(out)

def process_file(path: pathlib.Path, apply_changes: bool) -> bool:
    try:
        raw_text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    lines = raw_text.splitlines(keepends=True)
    refs = {}
    in_code = False
    fence_char = ""

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            continue
        if not in_code:
            parsed = parse_ref_def(line)
            if parsed:
                refs[parsed[0]] = parsed[1]

    if not refs:
        return False

    used_ids = set()
    changes_preview = []
    in_code = False
    fence_char = ""
    step2_lines = []

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            step2_lines.append(line)
            continue

        if not in_code and parse_ref_def(line) is None:
            step2_lines.append(replace_links_in_line(line, refs, used_ids, changes_preview))
        else:
            step2_lines.append(line)

    in_code = False
    fence_char = ""
    final_lines = []

    for line in step2_lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            final_lines.append(line)
            continue

        if not in_code:
            parsed = parse_ref_def(line)
            if parsed and parsed[0] in used_ids:
                continue

        final_lines.append(line)

    new_text = "".join(final_lines)
    if new_text != raw_text:
        print(f"\nArquivo: {path}")
        for old, new in changes_preview:
            print(f"   - Antes:  {old}")
            print(f"   + Depois: {new}")
        if apply_changes:
            path.write_text(new_text, encoding="utf-8")
        return True
    return False

def main():
    apply_changes = "--apply" in sys.argv
    modified_count = 0
    for dirpath, dirnames, filenames in os.walk(".", followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                if process_file(pathlib.Path(dirpath) / filename, apply_changes):
                    modified_count += 1
    print(f"\nTotal ({'aplicado' if apply_changes else 'dry-run'}): {modified_count} arquivo(s).")

if __name__ == "__main__":
    main()
EOF
python3 convert_links.py
```

### 6.2. Limpeza de Rótulos Redundantes e Seções Internas (`clean_labels.py`)

Remove o nome do arquivo repetido dentro dos colchetes quando idêntico ao destino e move citações de seção (ex.: `§9.4`) para fora do link, ignorando blocos de código.

```bash
cat << 'EOF' > clean_labels.py
import os
import re
import sys
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}
CODE_BLOCK_RE = re.compile(r"(^[ \t]*```[\s\S]*?^[ \t]*```|^[ \t]*~~~[\s\S]*?^[ \t]*~~~)", flags=re.M)
INLINE_LINK_RE = re.compile(
    r"\[([^\[\]]+?)\s*\(\s*`?([^)`\s]+)`?(?:\s+([^)]+?))?\s*\)\]\(([^)]+)\)"
)

def process_chunk(chunk: str, changes: list) -> str:
    def repl(match):
        clean_title = match.group(1).strip()
        label_file = match.group(2).strip()
        extra_section = match.group(3).strip() if match.group(3) else ""
        target_url = match.group(4).strip()

        target_basename = pathlib.PurePosixPath(target_url.split("#")[0]).name
        label_basename = pathlib.PurePosixPath(label_file).name

        if label_basename == target_basename and clean_title:
            suffix = f" {extra_section}" if extra_section else ""
            new_link = f"[{clean_title}]({target_url}){suffix}"
            changes.append((match.group(0), new_link))
            return new_link
        return match.group(0)

    return INLINE_LINK_RE.sub(repl, chunk)

def process_file(path: pathlib.Path, apply_changes: bool) -> bool:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    parts = CODE_BLOCK_RE.split(text)
    changes = []
    for i in range(0, len(parts), 2):
        parts[i] = process_chunk(parts[i], changes)

    new_text = "".join(parts)
    if new_text != text:
        print(f"\nArquivo: {path}")
        for old, new in changes:
            print(f"   - Antes:  {old}")
            print(f"   + Depois: {new}")
        if apply_changes:
            path.write_text(new_text, encoding="utf-8")
        return True
    return False

def main():
    apply_changes = "--apply" in sys.argv
    modified_count = 0
    for dirpath, dirnames, filenames in os.walk(".", followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                if process_file(pathlib.Path(dirpath) / filename, apply_changes):
                    modified_count += 1
    print(f"\nTotal ({'aplicado' if apply_changes else 'dry-run'}): {modified_count} arquivo(s).")

if __name__ == "__main__":
    main()
EOF
python3 clean_labels.py
```

### 6.3. Correção Unificada de Âncoras e Referências Soltas (`fix_all_links.py`)

Sincroniza âncoras com os cabeçalhos reais de cada arquivo (preservando maiúsculas e `/`, removendo `:` e codificando espaços como `%20`), corrige âncoras hifenizadas e converte referências numéricas soltas (`[8]`, `[30]`) em `[[8]](url)`.

```bash
cat << 'EOF' > fix_all_links.py
import os
import sys
import urllib.parse
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

def heading_to_obsidian_anchor(heading_text: str) -> str:
    clean = heading_text.replace("`", "").replace("**", "").strip().replace(":", "")
    return urllib.parse.quote(clean, safe="/áàâãéèêíïóôõöúçñÁÀÂÃÉÈÊÍÏÓÔÕÖÚÇÑ-_")

def normalize_key(text: str) -> str:
    unquoted = urllib.parse.unquote(text)
    cleaned = [ch if (ch.isalnum() or ch == "/") else " " for ch in unquoted.lower()]
    return " ".join("".join(cleaned).split())

def extract_headings(lines: list) -> dict:
    headings = {}
    in_code = False
    fence = ""
    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            continue
        if not in_code and s.startswith("#"):
            stripped = s.lstrip("#")
            if stripped.startswith(" "):
                title = stripped.strip()
                headings[normalize_key(title)] = heading_to_obsidian_anchor(title)
    return headings

def parse_ref_def(line: str):
    stripped = line.lstrip(" \t")
    if not stripped.startswith("["):
        return None
    close_idx = stripped.find("]:")
    if close_idx <= 1:
        return None
    ref_id = stripped[1:close_idx].strip().lower()
    target = stripped[close_idx + 2:].strip()
    if not ref_id or not target:
        return None
    return ref_id, target

def resolve_anchor(file_part: str, anchor_part: str, label: str, current_headings: dict, file_cache: dict, current_dir: pathlib.Path) -> str:
    target_headings = current_headings
    if file_part:
        target_path = (current_dir / urllib.parse.unquote(file_part)).resolve()
        if target_path not in file_cache:
            if target_path.is_file():
                try:
                    t_lines = target_path.read_text(encoding="utf-8").splitlines()
                    file_cache[target_path] = extract_headings(t_lines)
                except Exception:
                    file_cache[target_path] = {}
            else:
                file_cache[target_path] = {}
        target_headings = file_cache[target_path]

    exact = target_headings.get(normalize_key(anchor_part)) or target_headings.get(normalize_key(label))
    return exact if exact else anchor_part

def process_line(line: str, refs: dict, used_ids: set, current_headings: dict, file_cache: dict, current_dir: pathlib.Path, changes: list) -> str:
    i = 0
    n = len(line)
    out = []

    while i < n:
        if line[i] != "[":
            out.append(line[i])
            i += 1
            continue

        depth = 0
        j = i
        while j < n:
            if line[j] == "[":
                depth += 1
            elif line[j] == "]":
                depth -= 1
                if depth == 0:
                    break
            j += 1

        if j >= n or line[j] != "]":
            out.append(line[i])
            i += 1
            continue

        label = line[i + 1 : j]
        k = j + 1

        if k < n and line[k] == "(":
            p = k
            p_depth = 0
            while p < n:
                if line[p] == "(":
                    p_depth += 1
                elif line[p] == ")":
                    p_depth -= 1
                    if p_depth == 0:
                        break
                p += 1
            if p < n and line[p] == ")":
                url = line[k + 1 : p]
                new_url = url
                if "#" in url and not url.startswith(("http://", "https://")):
                    f_part, a_part = url.split("#", 1)
                    fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                    new_url = f"{f_part}#{fixed_a}"
                old_str = line[i : p + 1]
                new_str = f"[{label}]({new_url})"
                if new_str != old_str:
                    changes.append((old_str, new_str))
                out.append(new_str)
                i = p + 1
                continue

        if k < n and line[k] == "[":
            r_end = line.find("]", k + 1)
            if r_end != -1:
                ref_id = line[k + 1 : r_end].strip().lower()
                if ref_id in refs:
                    used_ids.add(ref_id)
                    url = refs[ref_id]
                    if "#" in url and not url.startswith(("http://", "https://")):
                        f_part, a_part = url.split("#", 1)
                        fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                        url = f"{f_part}#{fixed_a}"
                    old_str = line[i : r_end + 1]
                    new_str = f"[{label}]({url})"
                    changes.append((old_str, new_str))
                    out.append(new_str)
                    i = r_end + 1
                    continue

        ref_id = label.strip().lower()
        if ref_id in refs and (k >= n or line[k] not in ("(", "[", ":")):
            used_ids.add(ref_id)
            url = refs[ref_id]
            if "#" in url and not url.startswith(("http://", "https://")):
                f_part, a_part = url.split("#", 1)
                fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                url = f"{f_part}#{fixed_a}"
            old_str = line[i : j + 1]
            new_str = f"[[{label}]]({url})"
            changes.append((old_str, new_str))
            out.append(new_str)
            i = j + 1
            continue

        out.append(line[i])
        i += 1

    return "".join(out)

def process_file(path: pathlib.Path, file_cache: dict, apply_changes: bool) -> bool:
    try:
        raw_text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    lines = raw_text.splitlines(keepends=True)
    resolved = path.resolve()
    if resolved not in file_cache:
        file_cache[resolved] = extract_headings([l.rstrip("\r\n") for l in lines])
    current_headings = file_cache[resolved]

    refs = {}
    in_code = False
    fence = ""
    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            continue
        if not in_code:
            parsed = parse_ref_def(line)
            if parsed:
                refs[parsed[0]] = parsed[1]

    used_ids = set()
    changes = []
    in_code = False
    fence = ""
    step2_lines = []

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            step2_lines.append(line)
            continue

        if not in_code and parse_ref_def(line) is None:
            step2_lines.append(process_line(line, refs, used_ids, current_headings, file_cache, path.parent, changes))
        else:
            step2_lines.append(line)

    in_code = False
    fence = ""
    final_lines = []
    for line in step2_lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            final_lines.append(line)
            continue
        if not in_code:
            parsed = parse_ref_def(line)
            if parsed and parsed[0] in used_ids:
                continue
        final_lines.append(line)

    new_text = "".join(final_lines)
    if new_text != raw_text:
        print(f"\nArquivo: {path}")
        for old, new in changes:
            print(f"   - Antes:  {old}")
            print(f"   + Depois: {new}")
        if apply_changes:
            path.write_text(new_text, encoding="utf-8")
        return True
    return False

def main():
    apply_changes = "--apply" in sys.argv
    file_cache = {}
    modified_count = 0
    for dirpath, dirnames, filenames in os.walk(".", followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                if process_file(pathlib.Path(dirpath) / filename, file_cache, apply_changes):
                    modified_count += 1
    print(f"\nTotal ({'aplicado' if apply_changes else 'dry-run'}): {modified_count} arquivo(s).")

if __name__ == "__main__":
    main()
EOF
python3 fix_all_links.py
```

### 6.4. Renomeação para `kebab-case` com Atualização de Links (`rename_kebab.py`)

Feche o Obsidian antes de rodar com `--apply` para evitar conflito com o indexador automático do aplicativo. Preserva `README.md`, `AGENTS.md`, `CLAUDE.md`, `CHANGELOG.md` e `LICENSE.md`.

```bash
cat << 'EOF' > rename_kebab.py
import os
import re
import sys
import unicodedata
import urllib.parse
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}
PRESERVE_NAMES = {"README.md", "AGENTS.md", "CLAUDE.md", "CHANGELOG.md", "LICENSE.md"}

def to_kebab_case(filename: str) -> str:
    if filename in PRESERVE_NAMES:
        return filename
    stem, ext = os.path.splitext(filename)
    nfkd = unicodedata.normalize("NFKD", stem)
    ascii_str = "".join(c for c in nfkd if not unicodedata.combining(c))
    kebab = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_str).strip("-").lower()
    return f"{kebab}{ext.lower()}" if kebab else filename

def collect_renames(root: pathlib.Path) -> dict:
    rename_map = {}
    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fname in filenames:
            if fname.endswith(".md"):
                new_fname = to_kebab_case(fname)
                if new_fname != fname:
                    old_path = (pathlib.Path(dirpath) / fname).resolve()
                    new_path = (pathlib.Path(dirpath) / new_fname).resolve()
                    if not new_path.exists() or new_path == old_path:
                        rename_map[old_path] = new_path
                    else:
                        print(f"Conflito ignorado (destino já existe): {fname} -> {new_fname}")
    return rename_map

def update_links_in_text(text: str, current_file: pathlib.Path, rename_map: dict, changes: list) -> str:
    link_re = re.compile(r"\[([^\[\]]+)\]\(([^)]+)\)")

    def repl(match):
        label = match.group(1)
        url = match.group(2)
        if url.startswith(("http://", "https://", "mailto:", "obsidian://", "#")):
            return match.group(0)
        file_part, sep, anchor_part = url.partition("#")
        if not file_part:
            return match.group(0)

        decoded_file = urllib.parse.unquote(file_part)
        target_resolved = (current_file.parent / decoded_file).resolve()

        if target_resolved in rename_map:
            new_target_resolved = rename_map[target_resolved]
            rel_path = os.path.relpath(new_target_resolved, current_file.parent)
            rel_posix = pathlib.Path(rel_path).as_posix()
            new_url = f"{rel_posix}{sep}{anchor_part}"
            new_link = f"[{label}]({new_url})"
            if new_link != match.group(0):
                changes.append((match.group(0), new_link))
            return new_link
        return match.group(0)

    return link_re.sub(repl, text)

def main():
    apply_changes = "--apply" in sys.argv
    root = pathlib.Path(".")
    rename_map = collect_renames(root)
    if not rename_map:
        print("Todos os arquivos Markdown já estão em kebab-case.")
        return

    files_updated = 0
    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fname in filenames:
            if fname.endswith(".md"):
                fpath = pathlib.Path(dirpath) / fname
                try:
                    raw = fpath.read_text(encoding="utf-8")
                except Exception:
                    continue
                changes = []
                new_text = update_links_in_text(raw, fpath.resolve(), rename_map, changes)
                if new_text != raw:
                    files_updated += 1
                    print(f"\nLinks atualizados em: {fpath}")
                    for old_l, new_l in changes:
                        print(f"   - Antes:  {old_l}")
                        print(f"   + Depois: {new_l}")
                    if apply_changes:
                        fpath.write_text(new_text, encoding="utf-8")

    if apply_changes:
        for old_p, new_p in rename_map.items():
            old_p.rename(new_p)
        print(f"\nConcluído: {len(rename_map)} renomeado(s), {files_updated} com links atualizados.")
    else:
        print(f"\nDry-Run: {len(rename_map)} para renomear, {files_updated} com links a ajustar.")

if __name__ == "__main__":
    main()
EOF
python3 rename_kebab.py
```

---

## 7. Referências

- [Página Oficial do Obsidian][1]
- [Página de Download do Obsidian para Linux x64][2]
- [API de Releases Oficiais do Obsidian no GitHub][3]
- [Plugin Dataview no Diretório da Comunidade Obsidian][4]
- [Documentação Oficial de Busca do Obsidian][5]
- [Plugin Obsidian Link Converter (ozntel)][6]
- [Documentação Oficial de Memória e `paths` no Claude Code][7]

[1]: https://obsidian.md
[2]: https://obsidian.md/pt-BR/download?os=linux&arch=x64
[3]: https://api.github.com/repos/obsidianmd/obsidian-releases/releases/latest
[4]: https://community.obsidian.md/plugins/dataview
[5]: https://obsidian.md/help/plugins/search
[6]: https://github.com/ozntel/obsidian-link-converter
[7]: https://code.claude.com/docs/en/memory