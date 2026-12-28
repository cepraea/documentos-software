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