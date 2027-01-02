#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.."

FAIL=0
pass() { echo "[PASS] $1"; }
fail() { echo "[FAIL] $1"; FAIL=1; }

# Exige arquivos nos caminhos canônicos.
resolve_required() {
  local label="$1"
  shift
  for candidate in "$@"; do
    if [ -f "$candidate" ]; then
      echo "$candidate"
      return 0
    fi
  done
  printf '[FAIL] Arquivo obrigatório ausente (%s): %s\n' "$label" "$*" >&2
  return 1
}

echo "=== 1. Configuracao raiz e legados (INC-01, INC-02) ==="
if [ -f .mcp.json ] && [ ! -f .mcp.md ] && jq -e '.mcpServers.github and .mcpServers.slack' .mcp.json > /dev/null 2>&1; then
  if grep -q '&#x20;' .mcp.json; then
    fail ".mcp.json ainda contem entidade HTML &#x20;"
  else
    pass ".mcp.json valido (github/slack) e .mcp.md ausente"
  fi
else
  fail ".mcp.json ausente/invalido ou .mcp.md ainda presente"
fi

if [ ! -f README.old.md ]; then
  pass "README.old.md removido da raiz"
else
  fail "README.old.md ainda existe na raiz"
fi

echo "=== 2. Resolucao obrigatoria de arquivos-chave (sem pulo silencioso) ==="
README_FILE=$(resolve_required "README" "README.md") || FAIL=1
CLAUDE_FILE=$(resolve_required "CLAUDE" "CLAUDE.md") || FAIL=1
PROC_FILE=$(resolve_required "process-rules" "process-rules/full-auto-dev-process-rules.md") || FAIL=1
DOC_FILE=$(resolve_required "document-rules" "process-rules/full-auto-dev-document-rules.md") || FAIL=1
CMD_MAIN=$(resolve_required "comando full-auto-dev" ".claude/commands/full-auto-dev.md") || FAIL=1
KOTO_FILE=$(resolve_required "kotodama-kun" ".claude/agents/kotodama-kun.md") || FAIL=1
TRANS_FILE=$(resolve_required "framework-translation-verifier" ".claude/agents/framework-translation-verifier.md") || FAIL=1
PM_FILE=$(resolve_required "progress-monitor" ".claude/agents/progress-monitor.md") || FAIL=1

echo "=== 3. Comando canonico /full-auto-dev (INC-02) ==="
for target in "${README_FILE:-}" "${PROC_FILE:-}"; do
  [ -n "$target" ] && [ -f "$target" ] || continue
  if grep -nE "/project:full-auto-dev" "$target"; then
    fail "$target ainda contem /project:full-auto-dev"
  else
    pass "$target padronizado sem /project:full-auto-dev"
  fi
done

echo "=== 4. Checagens escopadas sem falsos positivos em avisos/historico ==="
# 4a. npm install depreciado: checar APENAS em workflows YAML executaveis (nao em prosa de aviso)
if [ -d .github/workflows ]; then
  if grep -rnE "npm install -g @anthropic-ai/claude-code" .github/workflows/; then
    fail "Workflow CI ainda executa npm install -g @anthropic-ai/claude-code"
  else
    pass "Workflows CI sem npm install depreciado"
  fi
else
  fail "Diretorio .github/workflows ausente"
fi

# 4b. Chaves proibidas bug_curve / bug_metrics / defect カーブ apenas em arquivos operacionais (exclui historico e tabela §9 de defect-taxonomy)
OP_FILES=()
for f in "${CLAUDE_FILE:-}" "${PROC_FILE:-}" "${DOC_FILE:-}" "${PM_FILE:-}" "${CMD_MAIN:-}"; do
  [ -n "$f" ] && [ -f "$f" ] && OP_FILES+=("$f")
done
if [ "${#OP_FILES[@]}" -gt 0 ]; then
  if grep -nE '"bug_curve"|"bug_metrics"|defect カーブ' "${OP_FILES[@]}"; then
    fail "Termos/chaves proibidas encontrados em arquivos operacionais"
  else
    pass "Zero chaves bug_curve/bug_metrics/defect カーブ nos arquivos operacionais"
  fi
fi

# 4c. Exemplos §4.2 divergentes em document-rules
if [ -n "${DOC_FILE:-}" ]; then
  if grep -nE "unmitigated_high_count|wbs:critical_path|blocker_count|p99_max_ms" "$DOC_FILE"; then
    fail "$DOC_FILE ainda contem campos divergentes na secao 4.2"
  else
    pass "$DOC_FILE sem campos divergentes conhecidos"
  fi
fi

echo "=== 5. Agentes somente leitura (INC-11) ==="
for f in "${KOTO_FILE:-}" "${TRANS_FILE:-}"; do
  [ -n "$f" ] || continue
  if grep -q "TODO" "$f"; then
    fail "$f ainda contem TODO"
  else
    pass "$f sem TODO"
  fi
  if awk '/^---$/{c++; next} c==1' "$f" | grep -qE '^\s*-\s*Write$'; then
    fail "$f declara Write no frontmatter"
  else
    pass "$f preserva menor privilegio (sem Write)"
  fi
done

echo "=== 6. Gates criticos em full-auto-dev.md (INC-18) ==="
if [ -n "${CMD_MAIN:-}" ]; then
  R1_LINE=$(rg -n '^- \*\*1g\.\*\*.*revisão.*R1' "$CMD_MAIN" | cut -d: -f1 || true)
  APR_LINE=$(rg -n '^- \*\*1h\.\*\*.*aprovação.*R1 PASS' "$CMD_MAIN" | cut -d: -f1 || true)
  if [ -n "$R1_LINE" ] && [ -n "$APR_LINE" ] && [ "$R1_LINE" -lt "$APR_LINE" ]; then
    pass "Ordem de gate valida em $CMD_MAIN: R1 PASS (L$R1_LINE) antes da aprovacao (L$APR_LINE)"
  else
    fail "Ordem de gate R1 PASS -> aprovacao nao confirmada em $CMD_MAIN (R1=${R1_LINE:-ausente}, APR=${APR_LINE:-ausente})"
  fi
  if rg -qi "aprovação explícita antes de .*terraform apply" "$CMD_MAIN"; then
    pass "Confirmacao de infraestrutura presente em $CMD_MAIN"
  else
    fail "Confirmacao de infraestrutura ausente em $CMD_MAIN"
  fi
fi

echo "=== 7. Consistência de COVERED_BY na documentação de grafo (INC-22) ==="
for gname in essays/angs-essay.md essays/research/anms-graph-schema.md essays/research/graph-db-comparison-report.md; do
  GFILE=$(resolve_required "grafo $gname" "$gname") || { FAIL=1; continue; }
  if grep -q "COVERED_BY" "$GFILE"; then
    pass "$GFILE contem relacao canonica COVERED_BY"
  else
    fail "$GFILE nao contem COVERED_BY"
  fi
done

echo "=== 8. Linter Markdown e Links Locais (INC-26) ==="
if [ -f .markdownlint-cli2.jsonc ]; then
  markdownlint_command=(npx --yes markdownlint-cli2)
  if command -v markdownlint-cli2 > /dev/null 2>&1; then
    markdownlint_command=(markdownlint-cli2)
  fi
  if "${markdownlint_command[@]}"; then
    pass "markdownlint-cli2 (escopado) aprovado"
  else
    fail "markdownlint-cli2 reportou violacoes"
  fi
else
  fail ".markdownlint-cli2.jsonc ausente"
fi

if command -v lychee > /dev/null 2>&1; then
  if lychee --offline --no-progress \
    --exclude-path '^historico-correcao\.md$' \
    --exclude-path '^old/' \
    --exclude-path '^project-records/snapshots/' \
    "**/*.md" ".claude/agents/*.md" ".claude/commands/*.md"; then
    pass "lychee confirmou 0 links locais quebrados"
  else
    fail "lychee encontrou links locais quebrados"
  fi
else
  fail "lychee nao instalado localmente (instale lychee ou valide no workflow .github/workflows/markdown.yml)"
fi

echo "=== Resultado Final ==="
if [ "$FAIL" -eq 0 ]; then
  echo "SUCESSO: Todos os portoes automatizados passaram."
  exit 0
else
  echo "FALHA: Corrija os itens [FAIL] antes de aprovar."
  exit 1
fi
