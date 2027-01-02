# Markdown.yaml


```yaml
name: Qualidade da documentação

on:
  push:
    branches: [main, develop]
  pull_request:

permissions:
  contents: read

jobs:
  docs-quality:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4

      - name: Verificar Markdown
        uses: DavidAnson/markdownlint-cli2-action@v19

      - name: Verificar links locais
        uses: lycheeverse/lychee-action@v2
        with:
          args: >-
            --offline
            --no-progress
            --exclude-path "^historico-correcao\.md$"
            --exclude-path "^old/"
            --exclude-path "^project-records/snapshots/"
            "**/*.md"
            ".claude/agents/*.md"
            ".claude/commands/*.md"
          fail: true
```