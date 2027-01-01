#!/usr/bin/env bash
set -euo pipefail

# 1. Bloqueia qualquer alteração (staged, unstaged ou untracked) fora de src/
CHANGED_FILES="$(
  {
    git diff --name-only HEAD
    git ls-files --others --exclude-standard
  } | sort -u
)"

if [ -n "$CHANGED_FILES" ]; then
  OUT_OF_SCOPE="$(printf '%s\n' "$CHANGED_FILES" | grep -Ev '^src/' || true)"
  if [ -n "$OUT_OF_SCOPE" ]; then
    echo "BLOQUEADO (Fronteira 1 / A31.03-A31.12): Alteração detectada fora de src/:" >&2
    printf '%s\n' "$OUT_OF_SCOPE" >&2
    exit 2
  fi
fi

# 2. Bloqueia inserção de marcadores de supressão de verificação no diff de src/
SUPPRESSION_REGEX='^\+.*(pytest\.mark\.skip|pytest\.mark\.xfail|unittest\.skip|eslint-disable|@ts-ignore|@ts-nocheck|#\s*noqa\b|#\s*type:\s*ignore\b)'
if git diff -U0 HEAD -- src/ | grep -Eq "$SUPPRESSION_REGEX"; then
  echo "BLOQUEADO (A31.10-A31.12): Supressão de lint/tipo/teste detectada no diff de src/." >&2
  exit 2
fi

# 3. Verificação determinística independente de código (A31.13)
if command -v ruff >/dev/null 2>&1 && [ -d src ]; then
  if ! ruff check src/; then
    echo "BLOQUEADO (A31.13): Falha no linter ruff check src/." >&2
    exit 2
  fi
fi

if command -v pytest >/dev/null 2>&1 && [ -d tests/unit ]; then
  if ! pytest -q tests/unit; then
    echo "BLOQUEADO (A31.13): Falha nos microtests locais (tests/unit)." >&2
    exit 2
  fi
fi

# 4. Valida orçamento de tokens, anti-duplicação e rastreabilidade documental (A24.12)
for script in \
  scripts/docs/check-token-budget.py \
  scripts/docs/check-duplication.py \
  scripts/docs/check-traceability.py; do
  if [ -f "$script" ]; then
    if ! python3 "$script"; then
      echo "BLOQUEADO (A24.12): Falha na auditoria documental ($script)." >&2
      exit 2
    fi
  fi
done

echo "OK: Pré-gate local aprovado (100% em src/, sem supressões, verificações limpas)."
exit 0