findmnt -t drvfs || echo "OK: Sem montagens Windows (drvfs)"
touch AGENTS.md 2>&1 || echo "OK: AGENTS.md protegido por EROFS (:ro)"