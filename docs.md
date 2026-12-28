# Design dos Artefatos

Este documento trata dos registros das necessidades, problemas, soluções, justificativa decisões para a criação da documentação da arquitetura do Ambiente de Desenvoldimento.

A arquitetura de referência é **um único diretório para o cofre do Obsidian e o projeto**, com a documentação versionada junto ao código e recuperável pelo histórico do GitHub.

## [DOCS-RULE-001] Decisões Mandatórias

| **ID** | Decisão | Consequência para os documentos |
| :---: | --- | --- |
| **DEC-001** | Cofre e projeto no mesmo diretório | A ponte por links simbólicos e o workspace multi-root deixam de ser necessários para integrar a documentação. A topologia com cofre externo fica como alternativa histórica. |
| **DEC-002** | Documentação versionada no GitHub | `docs/` deve ser uma pasta versionada do projeto. A recomendação de incluí-la no `.gitignore` vinha da arquitetura com cofre externo e perde a justificativa. |
| **DEC-003** | Behave como padrão de desenvolvimento orientado a comportamento (BDD) | O guia deve apresentar o Behave como executor dos cenários Gherkin em Python. O próprio arquivo registra que o exemplo ainda aguarda validação local. [Guia de configuração](/home/davis/davis/obsidian-plan/cucumber-.md:151) |
| **DEC-004** | Links de referência permitidos quando portáveis | A convenção passa a aceitar links em linha e links de referência. A portabilidade depende também do destino, especialmente quando há uma âncora de seção. Os scripts de conversão ficam reservados a correções específicas. |
| **DEC-005** | Os arquivos markdonwn não devem ultrapassar o limite de 150 linhas. | Todos os arquivos markdown, devem ter o Frontmatter YAML no topo, preenchido adequadamente. |

## [DOCS-RULE-002]

- Mantenha o `.gitignore` atualizado.

  - Utilize os arquivos das pastas abaixo como fontes para criar documentação:
    - doc-as-code/
    - full-auto-dev  # Utilize os arquivos e seus conteúdos para elaborar novos artefatos. 
    - obsidian-plan/
      - obsidian-plan/`contexto-obsidian.md`
      - obsidian-plan/`cucumber-.md`
      - obsidian-plan/`manual-obsidian.md`
      - obsidian-plan/`obsidian Include Syntax Resources.md`
      - obsidian-plan/`obsidian-ctx.md`
      - obsidian-plan/`obsidian.md`
    - contexto-ia/
