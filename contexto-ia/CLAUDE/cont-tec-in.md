# Contexto Técnico Inequívoco: Ambiente Obsidian no WSL (Ubuntu)

Este documento consolida, em ordem lógica e cronológica de execução (data de referência: **27/12/2026**), o estado verificado da instalação, atualização, configuração da CLI, persistência de ambiente e automação do **Obsidian** no WSL do usuário `davis@Serrmenho`[cite: 3]. Todas as conclusões estão ancoradas nas evidências de terminal registradas abaixo[cite: 3].

---

## Estado Final Consolidado (Fonte Única de Verdade)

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
| **Plugins Comunitários Ativos** | `copilot@4.1.2`, `dataview@0.5.68`, `obsidian-link-converter@0.1.6`, `templater-obsidian@2.27.0` |
| **Script de Relatório Local** | `/home/davis/bin/obs-check.sh` (saída em `/home/davis/obsidian-reports/`) |
| **Agendamento (`cron`)** | Serviço `cron` `active` e `enabled` via `systemd`; job diário às `19:00` com guarda `pgrep` e log limpo em `~/obsidian-cron.log` |

[cite: 3]

---

## Etapa 1: Diagnóstico Inicial do Método de Instalação e Versão

### [Instruções]

Identificar como o Obsidian está instalado no Ubuntu/WSL e qual versão de pacote está registrada no sistema, considerando que o binário gráfico Electron não responde de forma padrão à flag `--version` no terminal[cite: 3].

### [Comandos rodados no WSL]

```bash
dpkg -l | grep -i obsidian
flatpak list | grep -i obsidian
ls -la $(which obsidian)
```

### [Resultados]

```text
ii  obsidian  1.15.0  amd64

Command 'flatpak' not found, but can be installed with:
sudo apt install flatpak

lrwxrwxrwx 1 root root 26 Mar 23 2026 /usr/bin/obsidian -> /etc/alternatives/obsidian
```

### [Conclusões]

- O Obsidian estava inicialmente instalado via pacote Debian (`.deb`) na versão `1.15.0` (`amd64`).
- O gerenciador `flatpak` não está instalado no ambiente.
- O comando `obsidian` no terminal aponta para um link simbólico gerenciado pelo sistema `alternatives` (`/etc/alternatives/obsidian`)[cite: 3].

### [Justificativas]

O status `ii` retornado por `dpkg -l` indica pacote instalado e configurado corretamente no banco de dados do `dpkg`, descartando instalações via Flatpak (ausente) ou AppImage isolado[cite: 3].

---

## Etapa 2: Inspeção Profunda de Metadados, Arquivos, Vaults e Processos

### [Instruções]

Auditar metadados completos do pacote, lista de arquivos instalados, histórico de instalações/upgrades, versão interna do `.asar`, lista de vaults, uso de disco em `~/.config/obsidian/`, processos ativos e alvo real do executável[cite: 3].

### [Comandos rodados no WSL]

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

### [Resultados]

- **Metadados (`dpkg -s`):** `Package: obsidian`, `Status: install ok installed`, `Installed-Size: 347550`, `Maintainer: Dynalist Inc.`, `Architecture: amd64`, `Version: 1.15.0`, `Homepage: https://obsidian.md`.
- **Arquivos instalados (`dpkg -L`):** Aplicação instalada em `/opt/Obsidian/`, contendo `/opt/Obsidian/obsidian`, `/opt/Obsidian/obsidian-cli`, `/opt/Obsidian/resources/app.asar` e `/opt/Obsidian/resources/obsidian.asar`.
- **Histórico (`dpkg.log`):** Instalado na versão `1.12.7` em `2026-07-21 19:36:37` e atualizado para `1.15.0` em `2026-11-09 15:02:00`.
- **String em `app.asar`:** `"version": "2.1.2",`.
- **Configuração global (`obsidian.json`):** `14` vaults registrados (com `/home/davis/davis` marcado como `"open": true`), `"language": "pt-BR"`, `"frame": "custom"`, `"cli": true`.
- **Uso de disco (`du -sh`):** Presença do arquivo `/home/davis/.config/obsidian/obsidian-1.16.2.asar` (`25M`); caches somando ~`380 MB` (`Cache` `182M`, `IndexedDB` `57M`, `Code Cache` `53M`, `plugin-scripts` `42M`, `Service Worker` `40M`).
- **Processos (`ps aux`):** Obsidian em execução desde `07:30` com `/usr/bin/obsidian --ozone-platform=x11`; processos auxiliares do plugin Obsidian Copilot / OpenCode `v2.2.7` (`/home/davis/.obsidian-copilot/opencode/2.2.7/bin/opencode`); e abertura da URL `https://obsidian.md/pt-BR/download?os=linux&arch=x64` no Google Chrome às `11:19`.
- **Alvo do binário (`readlink -f`):** `/opt/Obsidian/obsidian`[cite: 3].

### [Conclusões]

- Havia divergência entre a versão do instalador base (`.deb` `1.15.0`) e a versão real da interface em execução (`1.16.2`).
- O binário oficial `/opt/Obsidian/obsidian-cli` já estava presente no disco e habilitado (`"cli": true`), mas fora do `PATH`.
- O aplicativo estava solicitando atualização manual do instalador base no navegador[cite: 3].

### [Justificativas]

O Obsidian atualiza sua camada de interface baixando arquivos `.asar` em `~/.config/obsidian/` (evidenciado por `obsidian-1.16.2.asar`), sem atualizar o pacote `.deb` do sistema[cite: 3]. O valor `2.1.2` dentro de `/opt/Obsidian/resources/app.asar` refere-se apenas à versão interna do empacotador Electron, e não à versão do Obsidian[cite: 3].

---

## Etapa 3: Diagnóstico da Falha de Atualização e Download do `.deb` Oficial

### [Instruções]

Localizar instaladores baixados anteriormente, corrigir falha de download causada por URL incorreta (`https://github.com` sem endpoint da API) e baixar o pacote `.deb` oficial mais recente via API do GitHub com validação de integridade antes da instalação[cite: 3].

### [Comandos rodados no WSL]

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

### [Resultados]

- **Na tentativa inicial:** `ls` retornou `No such file or directory`; `wget` retornou `No URLs found in -`; `apt` falhou com `E: Could not read meta data from /tmp/obsidian_latest.deb` e `could not locate member control.tar`.
- **Na inspeção de Downloads (Ubuntu e Windows):** Encontrados apenas arquivos `.md`, três arquivos `Obsidian-1.15.0*.AppImage` (`132M` cada) em `~/Downloads` e um `Obsidian-1.15.0.exe` (`324M`) em `/mnt/c/Users/davis/Downloads` — nenhum `.deb`.
- **No download corrigido:**
  - `URL: https://github.com/obsidianmd/obsidian-releases/releases/download/v1.16.2/obsidian_1.16.2_amd64.deb`
  - `file`: `/tmp/obsidian_latest.deb: Debian binary package (format 2.0), with control.tar.xz/, data compression xz`
  - `ls -lh`: `103M Dec 27 12:04 /tmp/obsidian_latest.deb`[cite: 3].

### [Conclusões]

- A atualização pelo navegador não funcionava por dois motivos: navegadores no Linux/WSL não instalam pacotes `.deb` automaticamente, e os arquivos baixados anteriormente eram `.AppImage` e `.exe` da versão `1.15.0`, não `.deb`.
- O pacote oficial `obsidian_1.16.2_amd64.deb` (`103M`) foi baixado e validado como pacote Debian íntegro[cite: 3].

### [Justificativas]

O primeiro comando `curl` consultava a página inicial do GitHub em vez da API de releases (`api.github.com/repos/obsidianmd/obsidian-releases/releases/latest`), gerando um arquivo `/tmp/obsidian_latest.deb` vazio/corrompido sem `control.tar`[cite: 3]. A saída de `file` confirmando `Debian binary package (format 2.0), with control.tar.xz/` comprova a integridade do pacote antes de invocá-lo no `apt`[cite: 3].

---

## Etapa 4: Upgrade do Pacote `.deb` e Limpeza de Arquivos Obsoletos

### [Instruções]

Encerrar o processo ativo do Obsidian, instalar o pacote `1.16.2` sobre a versão `1.15.0` via `apt`, confirmar a atualização, remover o arquivo temporário e excluir os instaladores obsoletos da versão `1.15.0` preservando todos os arquivos `.md`[cite: 3].

### [Comandos rodados no WSL]

```bash
pkill -f /opt/Obsidian/obsidian
sudo apt install /tmp/obsidian_latest.deb
dpkg -l | grep -i obsidian
rm -f /tmp/obsidian_latest.deb

ls -lh ~/Downloads/Obsidian-1.15.0*.AppImage /mnt/c/Users/davis/Downloads/Obsidian-1.15.0.exe 2>/dev/null
rm -f ~/Downloads/Obsidian-1.15.0*.AppImage /mnt/c/Users/davis/Downloads/Obsidian-1.15.0.exe
ls -lh ~/Downloads /mnt/c/Users/davis/Downloads 2>/dev/null | grep -i obsidian
```

### [Resultados]

- **Upgrade (`apt`):** `Unpacking obsidian (1.16.2) over (1.15.0)`, `Setting up obsidian (1.16.2)`, `update-alternatives: using /opt/Obsidian/obsidian to provide /usr/bin/obsidian (obsidian) in auto mode`, `After this operation, 43.1 MB disk space will be freed.`
- **Verificação (`dpkg -l`):** `ii  obsidian  1.16.2  amd64`.
- **Limpeza de Downloads:** Removidos três arquivos `Obsidian-1.15.0*.AppImage` (`132M` cada) e `Obsidian-1.15.0.exe` (`324M`); listagem final manteve intactos os `7` arquivos `.md` relacionados ao Obsidian[cite: 3].

### [Conclusões]

- O pacote `.deb` do Obsidian foi atualizado com sucesso de `1.15.0` para `1.16.2` (`amd64`).
- Foram liberados aproximadamente `720 MB` com a remoção dos instaladores antigos, somados a `43,1 MB` liberados pelo próprio upgrade[cite: 3].

### [Justificativas]

O comando `sudo apt install /tmp/obsidian_latest.deb` resolve dependências automaticamente e atualiza o registro do `dpkg` e do `update-alternatives`[cite: 3]. A listagem final pós-`rm` comprova que nenhum arquivo `.md` foi afetado[cite: 3].

---

## Etapa 5: Configuração do `obsidian-cli` no `PATH` do WSL

### [Instruções]

Iniciar o Obsidian atualizado em segundo plano, adicionar `/opt/Obsidian` ao final da variável `PATH` no `~/.bashrc`, recarregar o shell e validar o acesso global ao binário `obsidian-cli`[cite: 3].

### [Comandos rodados no WSL]

```bash
obsidian &
echo 'export PATH="$PATH:/opt/Obsidian"' >> ~/.bashrc
source ~/.bashrc
which obsidian-cli
obsidian-cli --help
```

### [Resultados]

- `obsidian &`: iniciou em segundo plano via `setsid -f /usr/bin/obsidian --ozone-platform=x11 < /dev/null >> "$HOME/obsidian-startup.log" 2>&1`.
- `which obsidian-cli`: retornou `/opt/Obsidian/obsidian-cli`.
- `obsidian-cli --help`: exibiu a lista completa de comandos nativos da CLI (incluindo `version`, `vaults`, `search`, `files`, `orphans`, `unresolved`, `tasks`, `daily:append`, `plugins:enabled`, `base:query`, comandos `dev:*` e o comando de plugin `templater:create-from-template`)[cite: 3].

### [Conclusões]

- O `obsidian-cli` está acessível globalmente em qualquer diretório do WSL.
- A instância gráfica do Obsidian sob WSLg responde normalmente à CLI, incluindo integração com o plugin comunitário Templater[cite: 3].

### [Justificativas]

Posicionar `/opt/Obsidian` no **final** do `PATH` (`$PATH:/opt/Obsidian`) preserva a prioridade de `/usr/bin/obsidian` (gerenciado pelo `update-alternatives`) para abertura gráfica, evitando conflito de nomes e expondo apenas `obsidian-cli` a partir de `/opt/Obsidian`[cite: 3].

---

## Etapa 6: Validação Prática da CLI, `jq`, Script de Relatório e `cron`

### [Instruções]

Testar comandos de consulta e escrita na CLI, corrigir a sintaxe do filtro `jq` para `search format=json`, criar o script executável `~/bin/obs-check.sh`, registrar o agendamento diário no `crontab` e limpar resíduos de log anteriores[cite: 3].

### [Comandos rodados no WSL]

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

### [Resultados]

- `obsidian-cli version`: `1.16.2 (installer 1.16.2)`.
- `obsidian-cli vaults verbose`: listou os `14` vaults e respectivos caminhos sob `/home/davis/...`.
- `obsidian-cli daily:append`: `Added to: 2026-12-27.md`.
- `jq -r '.[].path'` falhou com `jq: error (at <stdin>:1): Cannot index string with string "path"`; a versão corrigida `jq -r '.[]' | sort -u` retornou a lista ordenada dos `37` arquivos contendo `TODO`.
- Resumo JSON do vault `davis`: `{"version": "1.16.2 (installer 1.16.2)", "files": 7340, "orphans": 7291, "tasks_todo": 38}`.
- Plugins ativos (`jq`): `copilot@4.1.2`, `dataview@0.5.68`, `obsidian-link-converter@0.1.6`, `templater-obsidian@2.27.0`.
- `~/bin/obs-check.sh davis`: gerou `/home/davis/obsidian-reports/davis_2026-12-27_1224.md`.
- `crontab -e` (via `/bin/nano`): `crontab: installing new crontab`; `crontab -l` confirmou:
  `0 19 * * * pgrep -f /opt/Obsidian/obsidian >/dev/null && DISPLAY=:0 /opt/Obsidian/obsidian-cli vault=davis daily:append content="- [ ] Revisar pendências do dia" >> /home/davis/obsidian-cron.log 2>&1`
- `rm -f ~/obsidian-cron.log`: removeu o log residual (`0: command not found`) gerado por colagem anterior da linha do crontab diretamente no Bash[cite: 3].

### [Conclusões]

- `obsidian-cli search ... format=json` retorna um **array JSON de strings** (caminhos de arquivo), não um array de objetos com chave `.path`.
- O script `/home/davis/bin/obs-check.sh` está criado, executável e funcional.
- O job agendado no `crontab` está instalado com guarda de processo ativo e log limpo[cite: 3].

### [Justificativas]

O erro de indexação do `jq` (`Cannot index string with string "path"`) confirma que cada elemento do array retornado por `search format=json` é uma string simples[cite: 3]. A guarda `pgrep -f /opt/Obsidian/obsidian >/dev/null && DISPLAY=:0 ...` no `crontab` evita falhas de comunicação IPC quando o Obsidian estiver fechado e supre o ambiente mínimo do `cron` no WSL[cite: 3].

---

## Etapa 7: Persistência de Aliases e Ativação de `systemd` no WSL

### [Instruções]

Persistir os aliases da CLI no `~/.bashrc`, habilitar `systemd=true` em `/etc/wsl.conf` para inicialização automática do daemon `cron`, reiniciar o WSL via PowerShell e validar todos os componentes após o reinício.

### [Comandos rodados no WSL]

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

### [Resultados]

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

### [Conclusões]

- O `systemd` está ativo como processo inicial (`PID 1`) no WSL.
- O serviço `cron` está `active` e `enabled`, iniciando automaticamente após qualquer reinício do WSL ou do Windows.
- Todos os `5` aliases (`obs-ver`, `obs-vaults`, `obs-todo`, `obs-plugins`, `obs-davis`) e o caminho `/opt/Obsidian/obsidian-cli` no `PATH` estão persistidos e operacionais em novas sessões do shell.

### [Justificativas]

A verificação executada após `wsl --shutdown` e reabertura limpa do `wsl` elimina falsos positivos de estado em memória, comprovando que tanto o `systemd`/`cron` quanto as configurações de `~/.bashrc` persistem entre ciclos de reinicialização do ambiente.

---

## Referências

- [Página Oficial do Obsidian][1]
- [Página de Download do Obsidian para Linux x64][2]
- [API de Releases Oficiais do Obsidian no GitHub][3]

[1]: https://obsidian.md
[2]: https://obsidian.md/pt-BR/download?os=linux&arch=x64
[3]: https://api.github.com/repos/obsidianmd/obsidian-releases/releases/latest