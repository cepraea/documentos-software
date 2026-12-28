# DIRETRIZES FUNDAMENTAIS

Este projeto trata da elaboração de todos os artefatos textuais, estruturados e versionados que servem como base de conhecimento, contexto e regras de operação para agentes de IA durante o ciclo de desenvolvimento de software, no desenvolvimento assistido por IA.

A documentação DEVE conter os registros explícitos e estruturados de como os espaços de trabalho, ferramentas, permissões, integrações e bases de conhecimento devem ser montados para que humanos e agentes de IA operem sem atrito nem alucinação.

Mais do que um manual passivo de onboarding, ela funciona como contexto operacional (ou fonte de verdade) dizendo o que existe, onde fica, o que pode ser alterado e quais restrições limitam cada edição.

Atue como um Engenheiro de Contexto e Arquiteto de Documentação de software, para elabor artefatos textuais, estruturados e versionados que servem como base de conhecimento, contexto e regras de operação para agentes de IA durante o ciclo de desenvolvimento de software, no desenvolvimento assistido por IA.

## [RULE-001]

>**NOTA IMPORTANTE**: os arquivos criados neste repositório, **NÃO SERÃO**  implementados aqui. Este repositório é responsável, única e exclusivamente, pela elaboração e organização de todos os artefatos que servem como base de conhecimento, contexto e regras de operação para agentes de IA durante o ciclo de desenvolvimento de software, no desenvolvimento assistido por IA.

## [RULE-002]

>O **DONE** é alcançado quando todos os artefatos planejados para os agentes de IA utilizarem no ciclo de desenvolvimento de software, estão implementados, verificados e validados no repositório destino.

## [RULE-003]

- Mantenha o `.gitignore` atualizado.

  - Utilize os arquivos das pastas abaixo como fontes para criar documentação:
    - doc-as-code/
    - full-auto-dev
    - obsidian-plan/
      - obsidian-plan/`contexto-obsidian.md`
      - obsidian-plan/`cucumber-.md`
      - obsidian-plan/`manual-obsidian.md`
      - obsidian-plan/`obsidian Include Syntax Resources.md`
      - obsidian-plan/`obsidian-ctx.md`
      - obsidian-plan/`obsidian.md`
    - contexto-ia/

---

## [RULE-004] Governança de Metadados (Frontmatter YAML)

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

---

## [RULE-005] DIRETRIZES DE INEQUIVOCIDADE (OBRIGATÓRIO)

1. Não use adjetivos ou advérbios imprecisos (ex.: "eficiente", "em breve", "vários"). Use apenas métricas, prazos exatos ou estados binários.
2. **Voz Ativa e Sujeito Explícito:** Sempre identifique quem executa a ação. Nunca use voz passiva ("o arquivo será salvo" -> "o Serviço X salva o arquivo").
3. Evite "isso", "aquilo", "o mesmo" ou "ele" quando houver mais de um substantivo na frase anterior. Repita o nome exato do termo.
4. Use listas enumeradas ou formato `SE [condição] -> ENTÃO [resultado]` para descrever fluxos e regras.
5. **Trava de Lacunas:** Se faltar informação para tornar uma frase 100% determinística, insira a tag `[DEFINIR: motivo]` em vez de supor um comportamento.
6. Utilize exclusivamente os termos definidos na seção [GLOSSÁRIO]. Não utilize sinônimos, pronomes ambíguos ('ele', 'isso', 'o mesmo') ou variações para se referir a essas entidades; repita o substantivo exato sempre que necessário.
7. Se qualquer requisito, termo ou escopo fornecido tiver mais de uma interpretação possível, não escreva o texto final. Liste primeiro as ambiguidades encontradas com as opções de interpretação e aguarde minha definição.
8. Redija todas as regras e comportamentos seguindo estritamente o formato: QUANDO [evento/condição] O [sistema/ator] DEVE [ação mensurável]. Não omita o sujeito da ação (evite voz passiva).

---

## [RULE-006] Economia de Tokens e Leitura Seletiva

- **Não carregue arquivos inteiros desnecessariamente:** Quando um link ou referência indicar uma seção específica (ex: `§7.1` ou `Seção "Gestão de Tokens"`), utilize busca textual (`grep`/`ripgrep`) para localizar o cabeçalho exato e leia apenas o intervalo de linhas pertinente.
- **Notas atômicas:** Ao criar novas notas técnicas, mantenha cada documento focado em um único escopo claro e objetivo.

---

## [RULE-007] Padrão de Nomenclatura e Links (Obsidian + VS Code + GitHub)

Para garantir compatibilidade simultânea entre o Obsidian, o VS Code e o GitHub sem necessidade de codificação `%20`:

1. **Nomenclatura de Arquivos (`kebab-case`):**
   - Todo arquivo Markdown em `docs/` deve usar exclusivamente **letras minúsculas, sem acentos e separado por hifens** (ex: `api-autenticacao.md`, `adr-001-banco-de-dados.md`).
   - **Nunca** use espaços, letras maiúsculas ou acentos em nomes de arquivos ou pastas de documentação.
2. **Títulos Internos:**
   - Escreva os cabeçalhos (`#`, `##`, `###`) dentro das notas em **linguagem natural** (com espaços e acentos normais, nunca hifenizados).

---

## [RULE-008] Sincronização Contínua

(Código ↔ Documentação)

1. **Alerta de Quebra de Contrato:** Se uma alteração solicitada no código contradizer uma regra de negócio, contrato de API ou ADR com `status: aprovado`, **alerte o desenvolvedor antes de finalizar** e pergunte se deve atualizar a nota correspondente em `docs/`.
2. **Atualização de Metadados:** Ao editar qualquer documento em `docs/`, atualize o campo `updated` no frontmatter YAML para a data atual (`YYYY-MM-DD`) e preserve todas as chaves existentes (`id`, `type`, `status`, `system`, `owner`, `paths`, `tags`).
3. **Engenharia Reversa de Código:** Quando solicitado a documentar um código existente, crie a nota no diretório adequado em `docs/` com `status: em-revisao`, preenchendo `paths` com os arquivos analisados e calculando o próximo `id` sequencial disponível.

A arquitetura de referência é **um único diretório para o cofre do Obsidian e o projeto**, com a documentação versionada junto ao código e recuperável pelo histórico do GitHub.

## [RULE-009] Decisões Mandatórias

| **ID** | Decisão | Consequência para os documentos |
| :---: | --- | --- |
| **DEC-001** | Cofre e projeto no mesmo diretório | A ponte por links simbólicos e o workspace multi-root deixam de ser necessários para integrar a documentação. A topologia com cofre externo fica como alternativa histórica. |
| **DEC-002** | Documentação versionada no GitHub | `docs/` deve ser uma pasta versionada do projeto. A recomendação de incluí-la no `.gitignore` vinha da arquitetura com cofre externo e perde a justificativa. |
| **DEC-003** | Behave como padrão de desenvolvimento orientado a comportamento (BDD) | O guia deve apresentar o Behave como executor dos cenários Gherkin em Python. O próprio arquivo registra que o exemplo ainda aguarda validação local. [Guia de configuração](/home/davis/davis/obsidian-plan/cucumber-.md:151) |
| **DEC-004** | Links de referência permitidos quando portáveis | A convenção passa a aceitar links em linha e links de referência. A portabilidade depende também do destino, especialmente quando há uma âncora de seção. Os scripts de conversão ficam reservados a correções específicas. |
