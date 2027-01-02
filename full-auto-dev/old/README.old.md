# `README.old.md`

````markdown
# Template de Desenvolvimento de Software Quase Totalmente Automatizado

[Versão em japonês deste README (`README-ja.md`)][1]

Um template de projeto que **automatiza quase totalmente** o processo de desenvolvimento de software utilizando recursos multiagente de agentes de codificação com IA. O usuário realiza apenas três atividades: descrever o conceito, tomar decisões-chave e aceitar os entregáveis.

## Suporte a Plataformas de IA

A configuração padrão tem como alvo o **Claude Code** (Anthropic), mas o framework é portável para outros agentes de codificação com IA.

| Status | Plataforma |
| --- | --- |
| Pronto para uso | Claude Code |
| Guia de portabilidade disponível | OpenAI Codex CLI, Gemini CLI, Cursor, Windsurf, Cline, Roo Code, Aider |

- ~70% dos arquivos são portáveis (entregáveis, código, regras de processo) — nenhuma alteração necessária
- ~15% exigem localizar e substituir (nomes de fornecedores, nomes de modelos, caminhos de diretório)
- ~15% exigem conversão de formato (YAML frontmatter das definições de agentes) — o corpo do prompt é reutilizável

**Peça à sua IA para ler o [Guia de Portabilidade em japonês (`process-rules/porting-guide-ja.md`)][2] e realizar a conversão automática.** Se ela não conseguir lidar com isso, não conseguirá operar este framework.

## Suporte a Idiomas

O idioma padrão é o inglês (`-en.md`). Para alternar:

1. Exclua todos os arquivos com o sufixo de idioma indesejado (por exemplo, `-ja.md`)
2. Peça à sua IA para traduzir os arquivos `-en.md` restantes para o idioma de destino (por exemplo, `-vi.md`)

Arquivos sem sufixo de idioma (`CLAUDE.md`, `.claude/agents/*.md`, etc.) não precisam de tradução.

> Tanto o inglês quanto o japonês são mantidos neste repositório. A consistência entre os idiomas é verificada por agentes de IA antes de cada release.

## Início Rápido

### Passo 1. Instalação

```bash
git clone [https://github.com/your-username/claude-code-full-auto-dev.git](https://github.com/your-username/claude-code-full-auto-dev.git) my-project
cd my-project
```

### Passo 2. Alterar a plataforma de IA (pule se estiver usando o Claude Code)

Peça à sua IA para ler o [Guia de Portabilidade em japonês (`process-rules/porting-guide-ja.md`)][2] e realizar a conversão automática.

### Passo 3. Alterar o idioma (pule se estiver usando inglês)

Exclua os arquivos de idioma indesejados e peça à sua IA para traduzir o restante.

### Passo 4. Começar a construir

Escreva seu conceito no arquivo `user-order.md` e, em seguida, inicie:

```text
/full-auto-dev
```

A IA propõe uma configuração de projeto, conduz uma entrevista estruturada, gera uma especificação e prossegue pelas etapas de design, implementação, testes e entrega — tudo automaticamente.

## Documentação

- [Regras de Processo (`process-rules/full-auto-dev-process-rules-ja.md`)][3] — Definições de fases, agentes e quality gates
- [Regras de Documentação (`process-rules/full-auto-dev-document-rules-ja.md`)][4] v0.0.0 — Nomenclatura, estrutura de blocos e versionamento
- [Guia de Portabilidade (`process-rules/porting-guide-ja.md`)][2] — Como converter para outras plataformas de IA
- [Formato de Especificação e Justificativa de Design (`essays/`)][5] — Sistema de especificação em três níveis ANMS / ANPS / ANGS

## Licença

Consulte o [arquivo de licença (`LICENSE`)][6].

[1]: README-ja.md
[2]: process-rules/porting-guide-ja.md
[3]: process-rules/full-auto-dev-process-rules-ja.md
[4]: process-rules/full-auto-dev-document-rules-ja.md
[5]: essays/
[6]: LICENSE
````

---
