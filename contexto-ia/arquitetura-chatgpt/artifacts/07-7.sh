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