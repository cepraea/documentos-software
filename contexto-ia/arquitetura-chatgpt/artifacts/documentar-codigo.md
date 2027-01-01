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