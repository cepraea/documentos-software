# Guia Técnico: Obsidian, Metadados YAML e Integração com VS Code, Claude Code e Codex

Este documento reúne e organiza orientações práticas sobre metadados (`Properties`), Busca Global, padronização de links, scripts de migração em Python, notas atômicas e integração de cofres do Obsidian com o VS Code, o Claude Code e o OpenAI Codex em ambiente WSL (Ubuntu).

---

## Convenção de Links, Títulos e TOC (GitHub + VS Code + Obsidian)

### 1. Sintaxe de Links

- Usar sempre Markdown padrão `[texto](destino)`. **Não usar** `[[Wikilinks]]`.
- Usar **caminhos relativos** (`./` ou `../`) com a extensão `.md` explícita.
- Nomear arquivos em minúsculas, sem espaços, sem acentos e separados por hífens (`guia-instalacao.md`).

| Tipo | Sintaxe | Exemplo |
| :--- | :--- | :--- |
| Outro arquivo | `[Texto](./caminho/arquivo.md)` | `[Ver Guia](../docs/guia-instalacao.md)` |
| Seção de outro arquivo | `[Texto](./caminho/arquivo.md#secao)` | `[Requisitos](../docs/guia.md#requisitos)` |
| Seção interna | `[Texto](#secao)` | `[Ir para Resumo](#resumo)` |

### 2. Títulos e Âncoras (`#secao`)

- **Títulos referenciados por links:** escrever como *slug puro* (tudo minúsculo, hífens no lugar de espaços, sem acentos e sem pontuação).
  - *Motivo:* GitHub e VS Code convertem espaços em hífens (`#como-configurar`), enquanto o Obsidian preserva espaços (`#Como%20Configurar`). O slug puro garante funcionamento nativo nos três ambientes sem plugins.
  - *Exemplo:* `## configuracao-inicial` → `[Configuração](#configuracao-inicial)`
- **Títulos sem links diretos:** escrever normalmente em português para priorizar a legibilidade.

### 3. Table of Contents (TOC)

- **Padrão:** não criar TOC manual; utilizar o índice nativo de cada ferramenta (menu de índice no GitHub e painel *Outline* no VS Code e Obsidian).
- **Exceção:** quando a TOC manual for obrigatória, listar apenas títulos `##` (H2) com palavras únicas ou slugs curtos, mantendo `###` e `####` escritos normalmente e fora da TOC.

### 4. Configuração de Ambiente

- **Obsidian:** `Usar [[Wikilinks]]` = Desativado | `Formato de novo link` = Caminho relativo do arquivo | `Atualizar automaticamente links internos` = Ativado.
- **VS Code:** `markdown.updateLinksOnFileMove.enabled` = `"always"`.

## 1. Fundamentos do Obsidian: `include::`, Metadados e Busca Global

### 1.1. O recurso `include::` (Dataview) versus Incorporação Nativa

No Obsidian, a sintaxe `include::` não é um recurso nativo do programa, mas sim um campo em linha (*inline field*) usado principalmente pelo plugin da comunidade **Dataview** (ou por templates personalizados de usuários).

#### Como funciona o padrão `chave:: valor` (Dataview)

No plugin Dataview, usar `::` no meio do texto transforma aquela palavra em um metadado consultável, funcionando da mesma forma que as propriedades YAML no topo da nota:

- **A chave (`include`):** é apenas o nome que o autor da nota ou do template escolheu dar para aquela propriedade.
- **O valor:** é o conteúdo que vem depois dos dois-pontos duplos (por exemplo, `include:: [[Nome da Nota]]` ou `include:: true`).

#### Para que o `include::` costuma ser usado

Como não é um comando oficial, o comportamento dele depende de quem criou o cofre (*vault*) ou o template onde foi encontrado:

- **Em consultas do Dataview:** pode-se usar `include:: true` para marcar quais notas devem aparecer em uma tabela ou lista automática (`WHERE include = true`), ou `include:: [[Nota X]]` para agrupar referências.
- **Em plugins de exportação ou compilação:** alguns plugins ou scripts externos (como geradores de livros, documentação ou sites estáticos) usam campos personalizados como `include::` para identificar quais arquivos ou seções devem ser mesclados na exportação de um documento final.

#### Como incluir o conteúdo de uma nota em outra (recurso nativo)

Para puxar e exibir o texto de uma nota dentro de outra no Obsidian, o recurso nativo se chama **Incorporar (*Embed*)** e utiliza ponto de exclamação antes do link:

- `![[Nome da Nota]]` — exibe a nota inteira dentro da nota atual.
- `![[Nome da Nota#Subtítulo]]` — exibe apenas uma seção específica.

---

### 1.2. Como funcionam os Metadados (`Properties` / Propriedades)

No Obsidian, os metadados (chamados nativamente de *Properties* ou Propriedades) funcionam como dados estruturados armazenados em um bloco *YAML frontmatter* delimitado por três traços (`---`) nas primeiras linhas do arquivo, exibidos visualmente como um formulário editável:

- **Como criar:** digite `---` na primeira linha da nota ou pressione `Ctrl + ;` (`Cmd + ;` no macOS).
- **Tipos de dados:** o Obsidian reconhece formatos específicos — Texto, Lista (*array*), Número, Caixa de seleção (booleano), Data, Data e hora e Tags.
- **Propriedades padrão:** o sistema oferece suporte nativo para `tags` (etiquetas), `aliases` (nomes alternativos para links) e `cssclasses` (estilos visuais personalizados).
- **Gerenciamento global:** o painel lateral *All properties* (Todas as propriedades) lista todos os metadados do cofre, permite visualizar a frequência de uso e renomear uma chave em todas as notas de uma só vez.

---

### 1.3. Como funciona a Busca Global

Acessada pelo ícone de lupa na barra lateral ou pelo atalho `Ctrl + Shift + F`, a Busca do Obsidian indexa arquivos inteiros em tempo real usando operadores lógicos e de escopo:

- **Operadores lógicos:** use espaços para `E` (ambos os termos), `OR` (em maiúsculas) para `OU`, o sinal `-` antes de um termo para excluir resultados e parênteses `( )` para agrupar condições.
- **Busca exata e Regex:** coloque termos entre aspas duplas (`"termo exato"`) para evitar correspondências parciais ou envolva padrões entre barras (`/regex/`) para expressões regulares.
- **Filtros de contexto:** é possível restringir onde o texto é procurado usando prefixos como `file:` (nome do arquivo), `path:` (pasta), `tag:` (etiquetas), `line:` (na mesma linha), `section:` (sob o mesmo subtítulo) e `task-todo:` (tarefas pendentes).

---

### 1.4. Como cruzar Busca Global e Metadados

Para filtrar notas com base nas suas Propriedades na barra de busca, envolva o nome e o valor da propriedade entre colchetes (`[ ]`):

| Sintaxe na Busca | O que encontra |
| --- | --- |
| `[status]` | Notas que possuem a propriedade `status` (com qualquer valor). |
| `[status:rascunho]` | Notas em que `status` contém a palavra `rascunho`. |
| `[status:"em andamento"]` | Notas em que `status` tem exatamente o texto `"em andamento"`. |
| `[status:null]` | Notas em que a propriedade `status` existe, mas está vazia. |
| `-[status:concluido]` | Exclui notas que tenham `status` definido como `concluido`. |
| `[status:rascunho OR revisao]` | Notas em que `status` é `rascunho` ou `revisao`. |

> **Dica prática:** qualquer busca complexa com metadados pode ser salva nos Favoritos (*Bookmarks*) do Obsidian para acesso rápido, ou transformada em tabelas dinâmicas nativas usando o recurso **Bases**.

---

## 2. Padrão de Metadados para Documentação Técnica

Para documentação técnica no Obsidian, recomenda-se um esquema híbrido enxuto que equilibra rigor de engenharia (controle de versão e rastreabilidade) com facilidade de busca no dia a dia. Documentos técnicos costumam falhar quando exigem campos demais ou quando não indicam se a informação ainda é válida.

### 2.1. Template YAML Base

Salve o bloco abaixo na pasta de templates para aplicar em especificações, ADRs (*Architecture Decision Records*), *runbooks* ou guias de API:

```yaml
---
id: DOC-001
titulo: Título Técnico do Documento
tipo: adr # opcoes: adr | arquitetura | api | runbook | requisito | guia | historico
estado: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
versao: 1.0.0
sistema: nome-do-sistema
proprietário: "Davi Seremenho"
criado: "2026-12-26"
atualizado: "2026-12-26"
tags: 
- documentos/técnica
nomes_alternativos: []
relacoes: [] # opcoes: exemplifica | depende_de | sustenta | 
---
```

### 2.2. O que cada campo resolve na prática

| Propriedade | Tipo no Obsidian | Por que usar na documentação técnica |
| --- | --- | --- |
| `id` | Texto | Cria um identificador imutável (ex.: `ADR-014`, `REQ-022`), permitindo referenciar o documento mesmo que o título ou o nome do arquivo mude. |
| `type` | Texto | Separa a natureza do documento (decisão arquitetural vs. manual operacional) sem depender de pastas rígidas. |
| `status` | Texto | Evita que alguém implemente algo baseado em uma ideia não validada (`rascunho`) ou em um sistema desativado (`obsoleto`). |
| `version` | Texto | Permite rastrear revisões importantes (*Semantic Versioning*) diretamente no arquivo Markdown, alinhado às práticas de *Docs as Code*. |
| `system` | Texto | Agrupa todos os artefatos pertencentes ao mesmo serviço, módulo ou produto. |
| `owner` | Texto | Define quem responde tecnicamente por aquele documento quando surgir uma dúvida ou necessidade de atualização. |
| `created` / `updated` | Data | Ajuda a auditar documentos antigos que precisam de revisão periódica. |
| `tags` | Lista | Útil para tópicos transversais (ex.: `seguranca`, `banco-de-dados`, `deploy`) que cruzam vários sistemas diferentes. |

### 2.3. Exemplos de Busca Global com o padrão

Com o *frontmatter* padronizado, é possível fazer auditorias instantâneas na barra de busca do Obsidian (`Ctrl + Shift + F`):

- **Encontrar todos os documentos válidos de um sistema:** `[system:pagamentos] [status:aprovado]`
- **Listar o que está pendente de revisão sob sua responsabilidade:** `[owner:"@seu-usuario"] [status:rascunho OR em-revisao]`
- **Buscar todas as decisões de arquitetura (ADRs) do cofre, ignorando as antigas:** `[type:adr] -[status:obsoleto]`

### 2.4. Boas práticas para manter o padrão vivo

- **Padronize os valores (vocabulário controlado):** use sempre letras minúsculas e hifens nos valores de `type`, `status` e `system` (ex.: `em-revisao` em vez de alternar entre `Revisão`, `em revisao` e `review`), evitando que notas desapareçam das buscas.
- **Evite duplicar informação:** se o sistema já está no campo `system: auth-service`, não crie uma tag `#auth-service`. Reserve `tags` apenas para conceitos transversais.

### 2.5. Templates Completos (ADR, API e Requisitos)

> **Dica:** ao usar o plugin nativo **Templates** ou o **Templater**, a sintaxe `{{date}}` preenche a data atual automaticamente ao inserir o modelo.

#### Template de ADR (`template-adr.md`)

Ideal para registrar decisões de arquitetura e impedir que a IA sugira bibliotecas ou padrões já descartados:

```markdown
---
id: ADR-001
title: Título da Decisão Arquitetural
type: adr
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-sistema
owner: "@seu-usuario"
paths:
  - "src/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/adr
  - arquitetura
aliases: []
---

# {{title}}

## Contexto e Problema

Descreva o cenário técnico atual, restrições e o problema que precisa ser resolvido.

## Opções Consideradas

1. **Opção A (Escolhida):** breve descrição.
2. **Opção B:** breve descrição.

## Decisão

O que foi decidido e por que essa abordagem resolve o problema melhor que as alternativas.

## Diretrizes de Implementação (Para Desenvolvedores e IA)

- **O que fazer:** regras obrigatórias ao escrever código nos `paths` listados.
- **O que evitar:** antipadrões ou bibliotecas proibidas por esta decisão.

## Consequências

- **Positivas:** ganhos de desempenho, manutenção ou segurança.
- **Negativas / Trade-offs:** complexidade adicional ou limitações aceitas.
```

#### Template de Especificação de API (`template-api.md`)

Projetado para que os agentes gerem rotas, validações (Zod/Pydantic) e testes exatamente dentro do contrato esperado:

~~~markdown
---
id: API-001
title: Nome do Recurso ou Endpoint
type: api
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-servico
owner: "@seu-usuario"
paths:
  - "src/api/**/*.ts"
  - "src/routes/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/api
  - contrato
aliases: []
---

# {{title}}

## Visão Geral

Objetivo deste endpoint e regras de negócio principais.

## Contrato do Endpoint

- **Método e Rota:** `POST /api/v1/recurso`
- **Autenticação:** Bearer Token (JWT) / Escopo necessário: `recurso:write`
- **Rate Limit:** 60 requisições/minuto

### Parâmetros e Payload (Request)

```json
{
  "campo_obrigatorio": "string",
  "quantidade": 10
}
```

- `campo_obrigatorio` (string, obrigatório): regra de validação (ex.: mínimo 3 caracteres).
- `quantidade` (integer, opcional, padrão `1`): deve ser maior que zero.

### Respostas (Response)

- **`201 Created` (Sucesso):**

```json
{
  "id": "uuid-v4",
  "status": "criado"
}
```

- **`400 Bad Request`:** payload inválido ou falha de validação.
- **`401 Unauthorized`:** token ausente ou expirado.

## Critérios de Aceite / Testes

- [ ] Deve retornar `400` se `quantidade` for negativa.
- [ ] Deve persistir o registro e disparar evento de auditoria.
~~~

#### Template de Requisitos (`template-requisito.md`)

Focado em regras de negócio e critérios verificáveis para orientar a implementação de novas funcionalidades:

```markdown
---
id: REQ-001
title: Nome Funcional do Requisito
type: requisito
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-modulo
owner: "@seu-usuario"
paths:
  - "src/modules/modulo/**/*.ts"
created: {{date}}
updated: {{date}}
tags:
  - docs/requisito
aliases: []
---

# {{title}}

## Descrição Funcional

Como [perfil de usuário], quero [ação desejada] para que [benefício/valor de negócio].

## Regras de Negócio

1. **RN01:** detalhe a condição ou cálculo exato.
2. **RN02:** especifique exceções ou bloqueios.

## Requisitos Não Funcionais

- **Desempenho:** tempo máximo de resposta esperado (ex.: `< 200ms`).
- **Segurança / Privacidade:** restrições de acesso ou mascaramento de dados (LGPD).

## Critérios de Aceite (Dado / Quando / Então)

- **Cenário 1: Fluxo Principal**
  - **Dado** que o usuário possui permissão válida,
  - **Quando** executar a ação X com dados válidos,
  - **Então** o sistema deve registrar Y e retornar confirmação.
- **Cenário 2: Tratamento de Erro**
  - **Dado** um dado inválido ou fora do prazo,
  - **Quando** tentar submeter,
  - **Então** o sistema deve bloquear e exibir a mensagem Z.

## Rastreabilidade

- **ADRs relacionados:** [ADR-001](../adr/ADR-001-exemplo.md)
- **APIs impactadas:** [API-001](../api/API-001-exemplo.md)
```

#### Como usar os templates no fluxo Obsidian + VS Code

1. Salve os três arquivos na pasta de templates do Obsidian (ex.: `_templates/`).
2. Ao criar uma nova nota na pasta do projeto dentro do Obsidian, insira o template (`Ctrl + P` -> `Templates: Insert template`).
3. Ajuste o `id`, os `paths` reais do código e altere `status: rascunho` para `status: aprovado` quando estiver pronto para o Claude Code ou o Codex implementar.

---

## 3. Integração do Obsidian com VS Code, Claude Code e Codex

### 3.1. Arquitetura em Repositório Único (Fonte Única da Verdade)

Para que a mesma documentação técnica em Markdown alimente tanto a Busca Global do Obsidian quanto o contexto do Claude Code e do Codex no VS Code sem duplicação de texto e sem estourar o limite de tokens, pode-se estruturar o projeto com `docs/` dentro do repositório e um *frontmatter* híbrido com a chave `paths`.

Abra a pasta raiz do projeto como um *Vault* no Obsidian (que ignora arquivos de código e foca nos `.md`) e crie os arquivos de instrução na raiz:

```text
meu-projeto/
├── .obsidian/                 # Configurações do Obsidian (adicione ao .gitignore)
├── .claude/
│   └── rules/                 # Symlink ou cópia das regras/docs com escopo de caminho
├── AGENTS.md                  # Instruções globais lidas pelo Codex
├── CLAUDE.md                  # Ponteiro único (@AGENTS.md) para o Claude Code
├── docs/                      # Suas notas técnicas editadas no Obsidian
│   ├── adr/
│   ├── arquitetura/
│   └── api/
└── src/
```

#### Por que usar `AGENTS.md` + `@AGENTS.md` no `CLAUDE.md`

- O **Codex** lê nativamente o `AGENTS.md` da raiz e das subpastas.
- O **Claude Code** lê o `CLAUDE.md`. Ao colocar apenas a linha `@AGENTS.md` dentro do `CLAUDE.md`, ambos os agentes passam a obedecer exatamente às mesmas regras base sem necessidade de manter dois arquivos sincronizados.

#### Padrão de Metadados Híbrido (Obsidian + Agentes de IA)

O Claude Code suporta a chave YAML `paths` em arquivos de regras para carregar documentação apenas quando arquivos correspondentes ao padrão são editados. O Obsidian lê `paths` como uma propriedade comum do tipo Lista e ignora o que não utiliza:

```yaml
---
id: API-001
title: Padrão de Autenticação e Endpoints
type: api
status: aprovado
system: auth-service
paths:
  - "src/api/**/*.ts"
  - "src/middleware/auth*.ts"
tags:
  - seguranca
  - backend
updated: 2026-12-26
---
```

- **No Obsidian:** filtre e audite via Busca Global com `[type:api] [status:aprovado]` ou procure quais documentos governam uma pasta específica usando `[paths:src/api]`.
- **No Claude Code:** vinculando ou espelhando essa pasta em `.claude/rules/`, o agente injeta essa especificação automaticamente no contexto somente ao ler ou editar arquivos em `src/api/**/*.ts`. Coloque sempre aspas nos padrões *glob* com `*` ou `{}` para não quebrar o YAML.
- **No Codex:** o agente prioriza os arquivos `AGENTS.md` mais próximos do diretório de trabalho.

#### Fluxo prático no dia a dia

1. **Escrita e Revisão (Obsidian):** escreva o requisito ou ADR no Obsidian, preencha `status: aprovado` e defina os `paths` do código afetado.
2. **Indexação Rápida (`AGENTS.md`):** mantenha uma tabela curta no `AGENTS.md` (abaixo de 200 linhas para economizar tokens) listando os principais documentos aprovados e seus caminhos, ou permita que os agentes usem ferramentas de busca (`grep`/`ripgrep`) filtrando por `status: aprovado` dentro de `docs/`.
3. **Execução (VS Code):** ao pedir no terminal do VS Code para o Claude Code ou o Codex implementar uma rota em `src/api/login.ts`, o agente lê o arquivo em `docs/`, valida se o `status` é `aprovado` e gera o código seguindo o contrato documentado.

---

### 3.2. Arquitetura com Cofre do Obsidian em Pasta Separada

Quando a base do Obsidian fica em uma pasta separada do projeto no computador, a integração sem duplicar arquivos nem misturar o histórico do Git é feita conectando apenas a subpasta de documentação técnica do cofre ao projeto por meio de um **Link Simbólico (Symlink)** combinado com um **Workspace Multi-root** no VS Code.

#### Passo 1: Criar o Link Simbólico (Symlink)

Aponte uma pasta virtual `docs/` dentro do projeto diretamente para a subpasta específica do cofre (evitando expor notas pessoais aos agentes):

- **Linux / WSL / macOS (Terminal):**

```bash
cd /caminho/do/seu-projeto
ln -s /caminho/do/cofre-obsidian/projetos/meu-projeto docs
```

- **Windows (PowerShell como Administrador ou com Modo de Desenvolvedor ativo):**

```powershell
cd C:\caminho\do\seu-projeto
New-Item -ItemType SymbolicLink -Path "docs" -Target "C:\caminho\do\cofre-obsidian\projetos\meu-projeto"
```

- **Opcional para Claude Code (regras por `paths:`):**

```bash
mkdir -p .claude/rules
ln -s /caminho/do/cofre-obsidian/projetos/meu-projeto .claude/rules/obsidian-docs
```

#### Passo 2: Proteger o Git (`.gitignore`)

Adicione os links simbólicos locais ao `.gitignore` na raiz do projeto de código para evitar versionar atalhos quebrados em outros ambientes:

```gitignore
# Links locais para documentação externa do Obsidian
docs
.claude/rules/obsidian-docs
```

#### Passo 3: Configurar um Multi-root Workspace no VS Code

Para que a busca do VS Code, o Codex e o Claude Code tenham permissão total de leitura e escrita na pasta externa sem pedir confirmação a cada arquivo, crie o arquivo `meu-projeto.code-workspace` na raiz do código:

```json
{
  "folders": [
    {
      "name": "Código",
      "path": "."
    },
    {
      "name": "Docs (Obsidian)",
      "path": "/caminho/absoluto/do/cofre-obsidian/projetos/meu-projeto"
    }
  ],
  "settings": {
    "search.followSymlinks": true
  }
}
```

Abra o projeto no VS Code dando um duplo clique no arquivo `.code-workspace`. Como o symlink espelha as alterações em tempo real, basta pedir aos agentes para implementar uma funcionalidade citando o `id` da nota (ex.: `"Implemente os endpoints descritos em docs/ com id: API-001"`).

---

### 3.3. Automação da Ponte no Ambiente WSL (Ubuntu)

No ambiente WSL (Ubuntu), a conexão entre o projeto Linux e o cofre do Obsidian (geralmente montado em `/mnt/c/...`) funciona com symlinks nativos do Linux, sem exigir permissões de administrador do Windows.

#### Script de Configuração (`setup-obsidian-bridge.sh`)

Execute na pasta raiz do projeto no WSL, ajustando a variável `OBSIDIAN_DOCS_PATH`:

```bash
# 1. Defina o caminho da subpasta do projeto dentro do seu cofre do Obsidian
# Dica: No WSL, o disco C:\ do Windows fica em /mnt/c/Users/SeuUsuario/...
OBSIDIAN_DOCS_PATH="/mnt/c/Users/SEU_USUARIO/Documents/Obsidian/projetos/meu-projeto"

# Valida se a pasta do Obsidian existe antes de continuar
if [ ! -d "$OBSIDIAN_DOCS_PATH" ]; then
  echo "Erro: Pasta não encontrada em $OBSIDIAN_DOCS_PATH"
  exit 1
fi

# 2. Cria os links simbólicos (para o Codex e Claude Code)
ln -sfn "$OBSIDIAN_DOCS_PATH" docs
mkdir -p .claude/rules
ln -sfn "$OBSIDIAN_DOCS_PATH" .claude/rules/obsidian-docs

# 3. Protege o Git adicionando os links ao .gitignore (sem duplicar entradas)
touch .gitignore
grep -qxF "docs" .gitignore || echo "docs" >> .gitignore
grep -qxF ".claude/rules/obsidian-docs" .gitignore || echo ".claude/rules/obsidian-docs" >> .gitignore
grep -qxF "*.code-workspace" .gitignore || echo "*.code-workspace" >> .gitignore

# 4. Cria o AGENTS.md (Codex) e CLAUDE.md (Claude Code) se não existirem
if [ ! -f "AGENTS.md" ]; then
cat << 'EOF' > AGENTS.md
# Contexto e Documentação Técnica
A documentação técnica deste projeto está vinculada na pasta `docs/`.

## Regras de Leitura de Metadados (Frontmatter YAML)
Antes de planejar ou alterar código, consulte os documentos relevantes em `docs/` e valide o cabeçalho YAML:
- `status: aprovado`: Siga rigorosamente as especificações do documento.
- `status: rascunho` ou `em-revisao`: Avise o desenvolvedor antes de implementar código baseado nele.
- `status: obsoleto`: Ignore completamente o arquivo.
- `paths`: Verifique se os arquivos que você vai editar correspondem aos globs listados nesta propriedade.
EOF
fi

if [ ! -f "CLAUDE.md" ]; then
  echo "@AGENTS.md" > CLAUDE.md
fi

# 5. Gera o Multi-root Workspace para o VS Code no WSL
PROJECT_NAME=$(basename "$PWD")
cat << EOF > "${PROJECT_NAME}.code-workspace"
{
  "folders": [
    {
      "name": "Código (WSL)",
      "path": "."
    },
    {
      "name": "Docs (Obsidian)",
      "path": "$OBSIDIAN_DOCS_PATH"
    }
  ],
  "settings": {
    "search.followSymlinks": true
  }
}
EOF

echo "✅ Integração concluída! Abra no VS Code com: code ${PROJECT_NAME}.code-workspace"
```

#### Cuidados importantes no WSL (Windows <-> Ubuntu)

- **Como descobrir o caminho exato do cofre:** no Windows Explorer, segure `Shift`, clique com o botão direito na pasta do projeto dentro do cofre Obsidian e selecione *"Copiar como caminho"*. Se o caminho for `"C:\Users\Nome\Cofre\Docs"`, no WSL ele será `"/mnt/c/Users/Nome/Cofre/Docs"`.
- **Desempenho de I/O (*Cross-OS*):** mantenha o código-fonte dentro do sistema de arquivos nativo do Ubuntu (ex.: `~/projetos/meu-projeto`) e deixe apenas os arquivos Markdown leves do Obsidian atravessando a ponte `/mnt/c/`. O Claude Code e o Codex leem arquivos `.md` via symlink instantaneamente, sem impactar a velocidade de compilação ou do Git.
- **Como abrir no VS Code:** após executar o script, rode `code *.code-workspace` no terminal do WSL.

---

## 4. Automação de Governança com Slash Commands

Para automatizar a leitura, validação e atualização dos metadados, combine **Comandos Personalizados (*Slash Commands*)** no Claude Code (arquivos Markdown em `.claude/commands/`) com diretrizes no `AGENTS.md`.

### 4.1. Comando `/implementar-doc` (Claude Code)

Crie o arquivo `.claude/commands/implementar-doc.md` na raiz do projeto no WSL:

```markdown
---
description: Lê uma especificação técnica do Obsidian pelo ID, valida o status e implementa o código correspondente.
---

Você recebeu a tarefa de implementar a especificação identificada por: **$ARGUMENTS**

Siga rigorosamente este fluxo antes e depois de escrever código:

1. **Localização e Validação:**
   - Procure na pasta `docs/` pelo arquivo Markdown que contenha `id: $ARGUMENTS` no frontmatter YAML.
   - Se o arquivo não existir, pare e informe o usuário.
   - Verifique o campo `status`:
     - Se for `rascunho` ou `em-revisao`: **Pare imediatamente**, avise o usuário que o documento ainda não foi aprovado e pergunte se ele deseja prosseguir mesmo assim.
     - Se for `obsoleto`: **Recuse a implementação** e sugira buscar a versão atualizada.

2. **Execução:**
   - Restrinja ou priorize suas alterações nos arquivos que correspondem aos globs definidos na chave `paths` do YAML.
   - Implemente o código atendendo a todas as regras de negócio, contratos e diretrizes descritas no documento.

3. **Verificação e Encerramento:**
   - Revise cada item da seção `Critérios de Aceite` da nota e escreva/execute testes para validá-los.
   - Atualize a propriedade `updated` no frontmatter YAML da nota do Obsidian com a data de hoje (`YYYY-MM-DD`).
   - Se houver checkboxes (`- [ ]`) nos critérios de aceite que foram validados pelos testes, marque-os como concluídos (`- [x]`).
```

**Como usar no VS Code:** no painel do Claude Code, digite `/implementar-doc API-001` ou `/implementar-doc REQ-001`.

### 4.2. Regra de Sincronização Bidirecional no `AGENTS.md`

Para evitar que alterações feitas diretamente no código deixem a documentação do Obsidian desatualizada, adicione este bloco ao `AGENTS.md`:

```markdown
## Automação de Governança Documental (`docs/`)

Sempre que você modificar arquivos dentro de `src/`:

1. **Checagem Reversa de `paths`:**
   - Verifique se algum arquivo modificado bate com os padrões listados na propriedade `paths` dos documentos em `docs/` com `status: aprovado`.
2. **Alerta de Quebra de Contrato:**
   - Se a sua alteração de código contradizer uma regra de negócio, contrato de API ou ADR aprovado, **avise o usuário antes de finalizar** e pergunte se deve atualizar a nota em `docs/` e incrementar a chave `version` (SemVer) e `updated`.
3. **Formatação YAML Segura:**
   - Ao editar o frontmatter de qualquer arquivo em `docs/`, preserve todas as chaves existentes (`id`, `type`, `status`, `system`, `owner`, `tags`) para não quebrar a Busca Global do Obsidian.
```

### 4.3. Auditoria Rápida de Critérios Pendentes no WSL

Execute no terminal para listar documentos que ainda possuem critérios de aceite pendentes (`- [ ]`):

```bash
grep -rn "\- \[ \]" docs/ --include="*.md"
```

> **Dica:** adicione `.claude/commands/` ao `.gitignore` caso não queira versionar comandos pessoais no repositório da equipe.

### 4.4. Comando `/documentar-codigo` (Engenharia Reversa de Código)

Para gerar notas técnicas estruturadas direto na pasta do Obsidian a partir de código já existente, crie `.claude/commands/documentar-codigo.md` na raiz do projeto no WSL:

~~~markdown
---
description: Analisa um arquivo ou diretório de código existente e gera uma nota técnica padronizada no Obsidian (docs/).
---

Analise o código-fonte em: **$ARGUMENTS**

Siga exatamente estas etapas para gerar a documentação técnica na pasta `docs/`:

1. **Classificação e Sequenciamento de ID:**
   - Identifique a natureza do código analisado:
     - Se forem rotas/endpoints -> `type: api` (prefixo `API-`)
     - Se for regra de negócio/domínio -> `type: requisito` (prefixo `REQ-`)
     - Se for configuração estrutural/infra/padrão -> `type: adr` (prefixo `ADR-`)
   - Faça uma busca rápida em `docs/` para descobrir qual é o maior número de `id` existente para aquele prefixo e gere o próximo sequencial (ex: se existe `API-003`, use `API-004`).

2. **Preenchimento Rigoroso do Frontmatter YAML:**
   - Crie o arquivo em `docs/<tipo>/<ID>-<slug-do-titulo>.md` com o seguinte cabeçalho:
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
     created: 2026-12-26
     updated: 2026-12-26
     tags:
       - docs/<tipo>
       - engenharia-reversa
     aliases: []
     ---
     ```
   - **Importante:** Defina sempre `status: em-revisao` para indicar que a documentação foi extraída do código e aguarda sua validação humana no Obsidian.

3. **Extração do Conteúdo Técnico:**
   - **Se `type: api`:** Extraia métodos HTTP, rotas, headers de autenticação, esquemas de Request/Response (baseados nos tipos/validações do código) e códigos de erro retornados.
   - **Se `type: requisito`:** Extraia as regras de negócio implementadas (condicionais, cálculos, validações) e gere cenários de Critérios de Aceite (Dado/Quando/Então) refletindo o comportamento atual.
   - **Se `type: adr`:** Descreva o padrão arquitetural adotado no código, bibliotecas utilizadas e diretrizes de implementação observadas.

4. **Finalização:**
   - Salve o arquivo via symlink `docs/` (que gravará direto no seu Obsidian).
   - Retorne no chat o caminho do arquivo criado e um resumo do que precisa ser revisado por você.
~~~

#### Uso no dia a dia (Claude Code, Codex e Obsidian)

- **No Claude Code:** digite `/documentar-codigo src/routes/checkout.ts`. O arquivo aparece instantaneamente no Obsidian com a tag `#engenharia-reversa` e `status: em-revisao`.
- **No Codex:** como o Codex não utiliza `.claude/commands/`, adicione um atalho no `AGENTS.md`:

```markdown
## Geração de Documentação Reversa
Se o usuário pedir para "documentar código" ou "gerar doc de <arquivo>", siga o mesmo padrão YAML de `docs/` (`id`, `type`, `status: em-revisao`, `system`, `paths`, `created`, `updated`, `tags: [engenharia-reversa]`), calculando o próximo `id` sequencial existente em `docs/` e preenchendo `paths` com o caminho do código analisado.
```

- **Fluxo de revisão no Obsidian:** crie uma busca salva (*Bookmark*) com `[status:em-revisao] tag:#engenharia-reversa`. Após revisar o conteúdo gerado, altere `owner` para o seu usuário e mude `status: em-revisao` para `status: aprovado`.

---

## 5. Links no Obsidian, Portabilidade e Padronização

### 5.1. Links entre crases não são reconhecidos

No Obsidian, links colocados entre crases (código em linha, como `` `[[Nota]]` ``) **não** são reconhecidos como links clicáveis nem indexados no grafo. As crases instruem o interpretador Markdown a tratar o conteúdo interno como texto literal/código-fonte, desativando a renderização de links (`[[...]]` ou `[...](...)`), tags (`#tag`) e formatações:

- **Links internos (`[[ADR-001]]`):** se escritos entre crases, são exibidos literalmente, não criam conexão no *Graph View* e não são atualizados automaticamente ao renomear o arquivo original.
- **Tags (`#engenharia-reversa`):** entre crases, não aparecem no painel de Tags nem nos filtros por etiqueta.
- **Busca Global:** a busca de texto simples encontra a palavra dentro das crases, mas o painel de *Backlinks* ignora a referência.

#### Como resolver conforme o objetivo

- **Para link funcional e rastreável:** remova as crases e escreva apenas `[Texto](caminho/arquivo.md)` (ou `[[ADR-001]]`).
- **Para citar caminhos de código sem criar link:** mantenha as crases normalmente (ex.: `` `src/api/login.ts` ``).
- **Por que as crases no `AGENTS.md` são seguras e necessárias:** o `AGENTS.md` é um arquivo de instrução para a IA, não uma nota de documentação do projeto. Nele, `` `[Texto](destino)` `` e `` `[Texto][1]` `` são exemplos literais de sintaxe; as crases impedem que o editor tente transformar a palavra fictícia `destino` em um link quebrado, enquanto os agentes criam as notas reais em `docs/` sem crases.

---

### 5.2. Tipos de Links Possíveis no Obsidian

#### Formatos de sintaxe

| Tipo | Sintaxe | Comportamento e Portabilidade |
| --- | --- | --- |
| Wikilink (Padrão nativo) | `[[Nome da Nota]]` | Formato curto exclusivo de apps estilo Wiki; não precisa codificar espaços. |
| Wikilink com Alias | `[[Nome da Nota\|Texto exibido]]` | Permite mudar o texto clicável mantendo o destino original. |
| Markdown Inline | `[Texto exibido](Nome%20da%20Nota.md)` | Padrão universal; exige codificar espaços com `%20` (ideal para VS Code, GitHub e agentes de IA). |
| Markdown com `< >` | `[Texto exibido](<Nome da Nota.md>)` | Alternativa oficial do Markdown para evitar o uso de `%20` quando há espaços no nome. |
| Link de Referência | `[Texto][1]` + `[1]: destino.md` | Separa o texto da URL no rodapé (menos prático para edição rápida e leitura por IA). |
| Autolink | `<https://obsidian.md>` | Converte URLs ou e-mails diretamente em links clicáveis sem precisar de rótulo. |

#### Granularidade do destino

- **Nota inteira:** `[[Arquitetura]]` ou `[Arquitetura](Arquitetura.md)`. Apontar para um arquivo inexistente cria um link fantasma (*pendente*), e o Obsidian cria a nota ao clicar nele.
- **Subtítulo / Seção (`#`):** `[[Arquitetura#Banco de Dados]]` ou `[Banco de Dados](Arquitetura.md#Banco%20de%20Dados)`. Na mesma nota, omita o nome do arquivo: `[[#Banco de Dados]]` ou `[Banco de Dados](#Banco%20de%20Dados)`.
- **Bloco específico (`#^`):** `[[Arquitetura#^decisao-01]]` ou `[Decisão 01](Arquitetura.md#^decisao-01)`. Permite apontar para um parágrafo, item ou citação adicionando `^identificador` ao final da linha (recurso exclusivo do Obsidian; não funciona no VS Code nem no GitHub).
- **Outros arquivos do cofre:** suporta links diretos para `.canvas`, `.base` (Bases), `.pdf`, imagens, áudios e vídeos.

#### Links de Incorporação / Embeds (`!`)

- **Nota inteira:** `![[Nome da Nota]]` ou `![Texto](Nome%20da%20Nota.md)`
- **Seção ou bloco:** `![[Nome da Nota#Resumo]]` ou `![[Nome da Nota#^bloco-id]]`
- **Imagem com redimensionamento:** `![[diagrama.png|600]]` (largura de 600px) ou `![600](diagrama.png)`
- **Página específica de PDF:** `![[manual.pdf#page=12]]`

#### Links Externos e URIs do Sistema

- **Links Web:** `[Documentação](https://obsidian.md)`
- **Obsidian URI (`obsidian://`):** abre cofre, nota ou busca a partir de fora do Obsidian (como comentários de código no VS Code): `[Abrir no Obsidian](obsidian://open?vault=MeuCofre&file=Projetos%2FArquitetura)`
- **Arquivos locais (`file://`):** `[Pasta Local](file:///C:/Users/SeuUsuario/Projetos)`

---

### 5.3. Como padronizar todos os links para Markdown puro

#### Configuração nativa no Obsidian

1. Abra as **Configurações** (`Ctrl + ,`).
2. No menu lateral, acesse **Arquivos e links (*Files and links*)**.
3. Desative a chave **Usar `[[Wikilinks]]` (*Use `[[Wikilinks]]`*)**.
4. Em **Formato do novo link (*New link format*)**, escolha **Caminho relativo ao arquivo (*Relative path to file*)**.

Na prática, digitar `[[` continuará autocompletando notas, mas inserindo automaticamente `[Nome da Nota](../pasta/arquivo.md)`, e o Obsidian atualizará os caminhos relativos ao renomear ou mover arquivos.

#### Conversão em massa com o plugin Obsidian Link Converter

1. **Instalar:** em Configurações -> Plugins da comunidade -> Procurar, pesquise por **Link Converter** (autor: `ozntel`), instale e ative.
2. **Configurar:** nas opções do plugin **Link Converter**, defina *Final Link Format* (Formato final do link) como **Relative** (Relativo).
3. **Converter** (faça backup do cofre antes):
   - **Cofre inteiro:** abra a Paleta de Comandos (`Ctrl + P` / `Cmd + P`) e execute `Link Converter: Convert all links in Vault to Markdown`.
   - **Apenas uma pasta:** clique com o botão direito sobre a subpasta do projeto (ex.: `projetos/meu-projeto`) na barra lateral e escolha converter todos os links da pasta para Markdown.
4. **Cuidados após a conversão:** o plugin ignora links dentro de blocos de código ou crases (`` `[[Nota]]` ``) e codifica espaços automaticamente como `%20` (ex.: `[Minha Nota](Minha%20Nota.md)`).

---

### 5.4. Compatibilidade Simultânea (Obsidian + VS Code + GitHub)

Para que um link interno funcione simultaneamente no Obsidian, no VS Code e no GitHub, ele deve seguir a especificação CommonMark / GitHub Flavored Markdown (GFM) usando caminhos relativos com extensão `.md` e sem espaços não codificados. Links exclusivos do Obsidian (`[[Wikilinks]]`, `#^id`, embeds `![[...]]`) quebram fora dele.

| Tipo | Sintaxe | Comportamento | Portabilidade |
| --- | --- | --- | --- |
| Nota Inteira (Caminho Relativo) | `[Texto](pasta/arquivo.md)` | Abre o arquivo de destino diretamente no editor ou navegador. | 100% Universal (requer extensão `.md` explícita e caminho relativo a partir do arquivo atual). |
| Nome com Espaços (`%20`) | `[Texto](minha%20nota.md)` | Resolve nomes de arquivos com espaços sem quebrar o parser. | 100% Universal (evite `<minha nota.md>`, pois algumas versões antigas do Obsidian falham ao atualizar o caminho ao renomear). |
| Subtítulo na Mesma Nota | `[Ir para Seção](#título-da-seção)` | Rola a tela até o cabeçalho correspondente no mesmo arquivo. | Condicional (exige regra de slug): funciona nos três se o título não tiver espaços/pontuação ou se usar títulos simples (ex.: `## Visao-Geral` -> `#visao-geral`). |
| Subtítulo em Outra Nota | `[Ir para Seção](arquivo.md#título-da-seção)` | Abre o arquivo de destino e posiciona a leitura no subtítulo. | Condicional (mesma regra acima): a extensão `.md` deve vir imediatamente antes do `#`. |
| Imagem Local (Embed) | `![Descrição](assets/diagrama.png)` | Renderiza a imagem diretamente no corpo do documento. | 100% Universal (desde que o caminho seja relativo e sem a sintaxe de largura exclusiva do Obsidian). |
| Arquivo Não Markdown | `[Código Fonte](../src/app.ts)` | Abre o arquivo de código ou PDF no visualizador padrão da plataforma. | 100% Universal (funciona para `.ts`, `.py`, `.json`, `.pdf`, etc.). |

#### O ponto crítico das âncoras (`#`) e por que eliminar `%20`

Há uma diferença nativa na geração de âncoras de cabeçalhos (ex.: `## Capítulo 1`):

- **GitHub e VS Code:** convertem espaços em hifens (`#capítulo-1`).
- **Obsidian:** converte espaços em `%20` e remove dois-pontos (`:`), preservando barras (`/`) e maiúsculas (`#Capítulo%201`).

Eliminar a necessidade de `%20` adotando nomes de arquivos em `kebab-case` (ex.: `regras-de-processo.md`) resolve quatro problemas práticos:

1. **Conflito de âncoras entre ferramentas:** títulos sem espaços não geram divergência entre `%20` e `-`.
2. **Alucinação de caminhos e economia de tokens na IA:** modelos frequentemente esquecem de codificar espaços (gerando links quebrados), e cada `%20` consome de 2 a 3 tokens extras em vez de 1 token para o hífen (`-`).
3. **Quebras em scripts de terminal (WSL / Bash) e CI/CD:** caminhos sem espaços dispensam aspas e escapes em `grep`, `find`, `xargs` e *hooks* de *pre-commit*.
4. **Legibilidade humana e *diffs* no Git:** `[Manual](docs/guia-de-instalacao-rapida.md)` é mais legível que `[Manual](docs/guia%20de%20instala%C3%A7%C3%A3o%20r%C3%A1pida.md)`.

#### Economia de tokens sem âncoras `#` e preservação de títulos humanos

Apontar para o arquivo inteiro **não** obriga a IA a ler a nota inteira, e os títulos internos **não** devem ser hifenizados:

- **Como o agente economiza tokens:** o link `[Regras de Processo](regras-de-processo.md)` funciona como mapa; ao indicar a seção logo após o link — ex.: `[Regras de Processo](regras-de-processo.md) (Seção "Gestão de Tokens" / §7.1)` — o agente executa `grep` pela seção e lê apenas o intervalo de linhas pertinente.
- **Títulos naturais no texto:** o `kebab-case` aplica-se apenas ao nome do arquivo no disco (`otimizacao-prospectiva-consumo-tokens-codex.md`). Dentro da nota, mantenha títulos naturais em português (ex.: `## Otimização Prospectiva de Consumo de Tokens no OpenAI Codex para VS Code`).

---

## 6. Scripts Python de Migração e Padronização de Links e Arquivos

Todos os scripts abaixo operam em **todo o repositório** (atravessando o symlink `docs/` via `os.walk(..., followlinks=True)`), ignoram diretórios de sistema (`.git`, `.obsidian`, `.venv`, `venv`, `node_modules`, `__pycache__`) e rodam em **modo de simulação (*dry-run*)** por padrão, gravando alterações apenas quando executados com `--apply`.

### 6.1. Conversão de Links de Referência (`[texto][1]`) para Inline (`convert_links.py`)

Links de referência Markdown (`[texto][1]` + `[1]: destino`) são válidos no Obsidian e no VS Code, mas o plugin **Obsidian Link Converter** não os converte, o Obsidian tem dificuldade para atualizá-los ao renomear seções e agentes de IA precisam ler até o rodapé para resolver cada destino.

O script `convert_links.py` opera linha a linha sem expressões regulares frágeis (evitando corrupção de escapes), protege blocos de código (`` ``` `` e `~~~`) e executa três etapas:

1. **Mapeamento do rodapé (`parse_ref_def`):** coleta definições `[id]: destino` fora de blocos de código.
2. **Conversão no texto (`replace_links_in_line`):** trata os três formatos encontrados no repositório preservando citações de seção (como `§2–4, §7, §9`):
   - [Regras de Processo](/full-auto-dev/process-rules/full-auto-dev-process-rules.md)[1] §2–4 -> [Regras de Processo](/full-auto-dev/process-rules/full-auto-dev-process-rules.md) §2–4 (remove o [1] redundante mantendo a URL existente).
   - [Regras de Gestão Documental (/full-auto-dev-document-rules.md)][2] §7 -> [Regras de Gestão Documental (full-auto-dev-document-rules.md)](destino_do_2) §7 (respeita parênteses internos).
   -  [Convenção de Estrutura de Prompts (prompt-structure.md)][3]  ->  [Convenção de Estrutura de Prompts (prompt-structure.md)](destino_do_3)  (preserva crases simples dentro do rótulo).
3. **Limpeza segura do rodapé:** remove apenas definições `[id]: destino` efetivamente utilizadas no corpo do texto, preservando rodapés órfãos e exemplos dentro de blocos de código (motivo pelo qual a detecção caiu de 24 para 23 arquivos após a adição da proteção de blocos de código).

```bash
cat << 'EOF' > convert_links.py
import os
import sys
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

def parse_ref_def(line: str):
    stripped = line.lstrip(" \t")
    if not stripped.startswith("["):
        return None
    close_idx = stripped.find("]:")
    if close_idx <= 1:
        return None
    ref_id = stripped[1:close_idx].strip().lower()
    target = stripped[close_idx + 2:].strip()
    if not ref_id or not target:
        return None
    return ref_id, target

def replace_links_in_line(line: str, refs: dict, used_ids: set, changes: list) -> str:
    i = 0
    n = len(line)
    out = []

    while i < n:
        if line[i] != "[":
            out.append(line[i])
            i += 1
            continue

        # Lê o texto do primeiro colchete respeitando colchetes internos
        depth = 0
        j = i
        while j < n:
            if line[j] == "[":
                depth += 1
            elif line[j] == "]":
                depth -= 1
                if depth == 0:
                    break
            j += 1

        if j >= n or line[j] != "]":
            out.append(line[i])
            i += 1
            continue

        label = line[i + 1 : j]
        k = j + 1
        existing_url = None

        # Verifica se há (url) opcional logo após o primeiro colchete
        if k < n and line[k] == "(":
            p_depth = 0
            p = k
            while p < n:
                if line[p] == "(":
                    p_depth += 1
                elif line[p] == ")":
                    p_depth -= 1
                    if p_depth == 0:
                        break
                p += 1
            if p < n and line[p] == ")":
                existing_url = line[k + 1 : p]
                k = p + 1

        # Verifica se há [id] de referência em seguida
        if k < n and line[k] == "[":
            r_end = line.find("]", k + 1)
            if r_end != -1:
                raw_id = line[k + 1 : r_end]
                ref_id = raw_id.strip().lower()
                if ref_id in refs:
                    used_ids.add(ref_id)
                    target_url = existing_url if existing_url else refs[ref_id]
                    old_str = line[i : r_end + 1]
                    new_str = f"[{label}]({target_url})"
                    changes.append((old_str, new_str))
                    out.append(new_str)
                    i = r_end + 1
                    continue

        out.append(line[i])
        i += 1

    return "".join(out)

def process_file(path: pathlib.Path, apply_changes: bool) -> bool:
    try:
        raw_text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    lines = raw_text.splitlines(keepends=True)

    # Passo 1: Mapeia definições [id]: destino ignorando blocos de código
    refs = {}
    in_code = False
    fence_char = ""

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            continue

        if not in_code:
            parsed = parse_ref_def(line)
            if parsed:
                refs[parsed[0]] = parsed[1]

    if not refs:
        return False

    # Passo 2: Substitui os links fora de blocos de código
    used_ids = set()
    changes_preview = []
    in_code = False
    fence_char = ""
    step2_lines = []

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            step2_lines.append(line)
            continue

        if not in_code and parse_ref_def(line) is None:
            step2_lines.append(replace_links_in_line(line, refs, used_ids, changes_preview))
        else:
            step2_lines.append(line)

    # Passo 3: Remove apenas as linhas de rodapé [id]: destino que foram usadas
    in_code = False
    fence_char = ""
    final_lines = []

    for line in step2_lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            final_lines.append(line)
            continue

        if not in_code:
            parsed = parse_ref_def(line)
            if parsed and parsed[0] in used_ids:
                continue

        final_lines.append(line)

    new_text = "".join(final_lines)

    if new_text != raw_text:
        print(f"\n📄 Arquivo: {path}")
        for old, new in changes_preview:
            print(f"   - Antes:  {old}")
            print(f"   + Depois: {new}")
        if apply_changes:
            path.write_text(new_text, encoding="utf-8")
        return True

    return False

def main():
    apply_changes = "--apply" in sys.argv
    root = pathlib.Path(".")
    modified_count = 0

    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                file_path = pathlib.Path(dirpath) / filename
                if process_file(file_path, apply_changes):
                    modified_count += 1

    print("\n" + "=" * 50)
    if apply_changes:
        print(f"✅ Concluído! {modified_count} arquivo(s) atualizado(s) com sucesso.")
    else:
        print(f"🔍 Modo Simulação (Dry-Run): {modified_count} arquivo(s) seriam alterados.")
        print("👉 Para aplicar as alterações de fato, rode: python3 convert_links.py --apply")

if __name__ == "__main__":
    main()
EOF
python3 convert_links.py
```

#### Comandos úteis de verificação e aplicação

- **Listar todas as definições `[id]: destino` (inclusive em blocos de código):**

```bash
grep -rnE "^[[:space:]]*\[[^]]+\]:[[:space:]]*" . --include="*.md" --exclude-dir={.git,.obsidian,.venv,venv,node_modules}
```

- **Conferir integridade dos índices `parsed` no script local:**

```bash
grep -n "parsed" convert_links.py
```

- **Filtrar casos específicos na prévia do *dry-run*:**

```bash
python3 convert_links.py | grep -E "process-rules|document-rules|prompt-structure" -A 2
```

- **Aplicar definitivamente e remover o script:**

```bash
python3 convert_links.py --apply && rm -f convert_links.py
```

---

### 6.2. Limpeza de Rótulos Redundantes e Seções Internas (`clean_labels.py`)

Remove o nome do arquivo repetido dentro dos colchetes quando ele coincide com o arquivo de destino entre parênteses, além de extrair citações de seção (como `§9.4`) para fora do link, protegendo blocos de código:

- **Caso simples:** [Convenção de Estrutura de Prompts (prompt-structure.md)](/full-auto-dev/process-rules/prompt-structure.md) -> [Convenção de Estrutura de Prompts](/full-auto-dev/process-rules/prompt-structure.md)
- **Caso com seção interna:** [Regras de Gestão Documental (full-auto-dev-document-rules.md §9.4)](/full-auto-dev/process-rules/full-auto-dev-document-rules.md) -> [Regras de Gestão Documental](/full-auto-dev/process-rules/full-auto-dev-document-rules.md) §9.4

```bash
cat << 'EOF' > clean_labels.py
import os
import re
import sys
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

# Isola blocos de código delimitados por ``` ou ~~~
CODE_BLOCK_RE = re.compile(r"(^[ \t]*```[\s\S]*?^[ \t]*```|^[ \t]*~~~[\s\S]*?^[ \t]*~~~)", flags=re.M)

# Captura:
# Grupo 1: Título antes dos parênteses internos
# Grupo 2: Nome do arquivo (com ou sem crases) dentro dos parênteses internos
# Grupo 3: Texto opcional de seção após o arquivo dentro dos parênteses (ex: " §9.4")
# Grupo 4: Destino real do link entre parênteses externos
INLINE_LINK_RE = re.compile(
    r"\[([^\[\]]+?)\s*\(\s*`?([^)`\s]+)`?(?:\s+([^)]+?))?\s*\)\]\(([^)]+)\)"
)

def process_chunk(chunk: str, changes: list) -> str:
    def repl(match):
        clean_title = match.group(1).strip()
        label_file = match.group(2).strip()
        extra_section = match.group(3).strip() if match.group(3) else ""
        target_url = match.group(4).strip()

        target_basename = pathlib.PurePosixPath(target_url.split("#")[0]).name
        label_basename = pathlib.PurePosixPath(label_file).name

        # Só limpa se o arquivo citado no rótulo for igual ao arquivo de destino
        if label_basename == target_basename and clean_title:
            suffix = f" {extra_section}" if extra_section else ""
            new_link = f"[{clean_title}]({target_url}){suffix}"
            changes.append((match.group(0), new_link))
            return new_link
        return match.group(0)

    return INLINE_LINK_RE.sub(repl, chunk)

def process_file(path: pathlib.Path, apply_changes: bool) -> bool:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    parts = CODE_BLOCK_RE.split(text)
    changes = []

    for i in range(0, len(parts), 2):
        parts[i] = process_chunk(parts[i], changes)

    new_text = "".join(parts)

    if new_text != text:
        print(f"\n📄 Arquivo: {path}")
        for old, new in changes:
            print(f"   - Antes:  {old}")
            print(f"   + Depois: {new}")
        if apply_changes:
            path.write_text(new_text, encoding="utf-8")
        return True

    return False

def main():
    apply_changes = "--apply" in sys.argv
    modified_count = 0

    for dirpath, dirnames, filenames in os.walk(".", followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                if process_file(pathlib.Path(dirpath) / filename, apply_changes):
                    modified_count += 1

    print("\n" + "=" * 50)
    if apply_changes:
        print(f"✅ Concluído! {modified_count} arquivo(s) atualizado(s).")
    else:
        print(f"🔍 Modo Simulação (Dry-Run): {modified_count} arquivo(s) seriam limpos.")
        print("👉 Para aplicar, rode: python3 clean_labels.py --apply")

if __name__ == "__main__":
    main()
EOF
python3 clean_labels.py
```

Para aplicar e limpar os scripts temporários:

```bash
python3 clean_labels.py --apply && rm -f clean_labels.py convert_links.py
```

---

### 6.3. Correção Unificada de Âncoras do Obsidian e Referências Soltas (`fix_all_links.py`)

Uma primeira abordagem baseada em regex que forçava `.lower()` e removia `/` quebrava âncoras válidas no Obsidian (transformando `#Capítulo%2010%20Modo%20Headless%20e%20Integração%20CI/CD` em `#capítulo%2010%20modo%20headless%20e%20integração%20cicd`), além de não tratar referências numéricas soltas com rodapé (como `` `EV-20` [8] `` e `` `EV-21` [30] ``).

O script unificado `fix_all_links.py` resolve os três cenários sem depender de regex complexa:

1. **Sincronização com cabeçalhos reais:** lê os títulos (`#`, `##`, `###`) do arquivo atual ou do arquivo de destino, gera a âncora exata do Obsidian (preservando maiúsculas e `/`, removendo `:` e codificando espaços como `%20`) e atualiza apenas o que estiver divergente (mantendo intactos os links já corretos).
2. **Correção de âncoras hifenizadas em listas ou parágrafos:** converte links como `- [Otimização Prospectiva...](#otimização-prospectiva-...)` para o formato exato do cabeçalho real.
3. **Conversão de referências numéricas soltas (`[8]`, `[30]`):** transforma `[8]` em `[[8]](url)` quando `[8]: url` existe no rodapé e remove o rodapé utilizado.

```bash
cat << 'EOF' > fix_all_links.py
import os
import sys
import urllib.parse
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

def heading_to_obsidian_anchor(heading_text: str) -> str:
    clean = heading_text.replace("`", "").replace("**", "").strip()
    # Obsidian remove dois-pontos (:) mas mantém barras (/) e letras maiúsculas
    clean = clean.replace(":", "")
    return urllib.parse.quote(clean, safe="/áàâãéèêíïóôõöúçñÁÀÂÃÉÈÊÍÏÓÔÕÖÚÇÑ-_")

def normalize_key(text: str) -> str:
    unquoted = urllib.parse.unquote(text)
    cleaned = list()
    for ch in unquoted.lower():
        if ch.isalnum() or ch == "/":
            cleaned.append(ch)
        else:
            cleaned.append(" ")
    return " ".join("".join(cleaned).split())

def extract_headings(lines: list) -> dict:
    headings = dict()
    in_code = False
    fence = ""
    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            continue
        if not in_code and s.startswith("#"):
            stripped = s.lstrip("#")
            if stripped.startswith(" "):
                title = stripped.strip()
                headings[normalize_key(title)] = heading_to_obsidian_anchor(title)
    return headings

def parse_ref_def(line: str):
    stripped = line.lstrip(" \t")
    if not stripped.startswith("["):
        return None
    close_idx = stripped.find("]:")
    if close_idx <= 1:
        return None
    ref_id = stripped[1:close_idx].strip().lower()
    target = stripped[close_idx + 2:].strip()
    if not ref_id or not target:
        return None
    return ref_id, target

def resolve_anchor(file_part: str, anchor_part: str, label: str, current_headings: dict, file_cache: dict, current_dir: pathlib.Path) -> str:
    target_headings = current_headings
    if file_part:
        target_path = (current_dir / urllib.parse.unquote(file_part)).resolve()
        if target_path not in file_cache:
            if target_path.is_file():
                try:
                    t_lines = target_path.read_text(encoding="utf-8").splitlines()
                    file_cache[target_path] = extract_headings(t_lines)
                except Exception:
                    file_cache[target_path] = dict()
            else:
                file_cache[target_path] = dict()
        target_headings = file_cache[target_path]

    exact = target_headings.get(normalize_key(anchor_part)) or target_headings.get(normalize_key(label))
    return exact if exact else anchor_part

def process_line(line: str, refs: dict, used_ids: set, current_headings: dict, file_cache: dict, current_dir: pathlib.Path, changes: list) -> str:
    i = 0
    n = len(line)
    out = list()

    while i < n:
        if line[i] != "[":
            out.append(line[i])
            i += 1
            continue

        # Acha fechamento do primeiro colchete ]
        depth = 0
        j = i
        while j < n:
            if line[j] == "[":
                depth += 1
            elif line[j] == "]":
                depth -= 1
                if depth == 0:
                    break
            j += 1

        if j >= n or line[j] != "]":
            out.append(line[i])
            i += 1
            continue

        label = line[i + 1 : j]
        k = j + 1

        # Caso A: Link inline já existente [label](url)
        if k < n and line[k] == "(":
            p = k
            p_depth = 0
            while p < n:
                if line[p] == "(":
                    p_depth += 1
                elif line[p] == ")":
                    p_depth -= 1
                    if p_depth == 0:
                        break
                p += 1

            if p < n and line[p] == ")":
                url = line[k + 1 : p]
                new_url = url
                if "#" in url and not url.startswith(("http://", "https://")):
                    f_part, a_part = url.split("#", 1)
                    fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                    new_url = f"{f_part}#{fixed_a}"

                old_str = line[i : p + 1]
                new_str = f"[{label}]({new_url})"
                if new_str != old_str:
                    changes.append((old_str, new_str))
                out.append(new_str)
                i = p + 1
                continue

        # Caso B: Link de referência com rótulo [label][id]
        if k < n and line[k] == "[":
            r_end = line.find("]", k + 1)
            if r_end != -1:
                ref_id = line[k + 1 : r_end].strip().lower()
                if ref_id in refs:
                    used_ids.add(ref_id)
                    url = refs[ref_id]
                    if "#" in url and not url.startswith(("http://", "https://")):
                        f_part, a_part = url.split("#", 1)
                        fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                        url = f"{f_part}#{fixed_a}"
                    old_str = line[i : r_end + 1]
                    new_str = f"[{label}]({url})"
                    changes.append((old_str, new_str))
                    out.append(new_str)
                    i = r_end + 1
                    continue

        # Caso C: Referência numérica/curta solta [8] ou [30] que existe no rodapé
        ref_id = label.strip().lower()
        if ref_id in refs and (k >= n or line[k] not in ("(", "[", ":")):
            used_ids.add(ref_id)
            url = refs[ref_id]
            if "#" in url and not url.startswith(("http://", "https://")):
                f_part, a_part = url.split("#", 1)
                fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                url = f"{f_part}#{fixed_a}"
            old_str = line[i : j + 1]
            new_str = f"[[{label}]]({url})"
            changes.append((old_str, new_str))
            out.append(new_str)
            i = j + 1
            continue

        out.append(line[i])
        i += 1

    return "".join(out)

def process_file(path: pathlib.Path, file_cache: dict, apply_changes: bool) -> bool:
    try:
        raw_text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    lines = raw_text.splitlines(keepends=True)
    resolved = path.resolve()
    if resolved not in file_cache:
        file_cache[resolved] = extract_headings([l.rstrip("\r\n") for l in lines])
    current_headings = file_cache[resolved]

    # 1. Coleta definições [id]: url fora de blocos de código
    refs = dict()
    in_code = False
    fence = ""
    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            continue
        if not in_code:
            parsed = parse_ref_def(line)
            if parsed:
                refs[parsed[0]] = parsed[1]

    # 2. Processa linhas fora de blocos de código
    used_ids = set()
    changes = list()
    in_code = False
    fence = ""
    step2_lines = list()

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            step2_lines.append(line)
            continue

        if not in_code and parse_ref_def(line) is None:
            step2_lines.append(process_line(line, refs, used_ids, current_headings, file_cache, path.parent, changes))
        else:
            step2_lines.append(line)

    # 3. Remove do rodapé apenas os [id]: url efetivamente utilizados
    in_code = False
    fence = ""
    final_lines = list()

    for line in step2_lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            final_lines.append(line)
            continue

        if not in_code:
            parsed = parse_ref_def(line)
            if parsed and parsed[0] in used_ids:
                continue

        final_lines.append(line)

    new_text = "".join(final_lines)
    if new_text != raw_text:
        print(f"\n📄 Arquivo: {path}")
        for old, new in changes:
            print(f"   - Antes:  {old}")
            print(f"   + Depois: {new}")
        if apply_changes:
            path.write_text(new_text, encoding="utf-8")
        return True
    return False

def main():
    apply_changes = "--apply" in sys.argv
    file_cache = dict()
    modified_count = 0

    for dirpath, dirnames, filenames in os.walk(".", followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                if process_file(pathlib.Path(dirpath) / filename, file_cache, apply_changes):
                    modified_count += 1

    print("\n" + "=" * 50)
    if apply_changes:
        print(f"✅ Concluído! {modified_count} arquivo(s) atualizado(s).")
    else:
        print(f"🔍 Modo Simulação (Dry-Run): {modified_count} arquivo(s) seriam ajustados.")
        print("👉 Para aplicar, rode: python3 fix_all_links.py --apply")

if __name__ == "__main__":
    main()
EOF
python3 fix_all_links.py
```

Para aplicar e remover o script:

```bash
python3 fix_all_links.py --apply && rm -f fix_all_links.py
```

---

### 6.4. Renomeação de Arquivos para `kebab-case` com Atualização de Links (`rename_kebab.py`)

Executa duas etapas: primeiro mapeia e atualiza todas as referências internas (tratando caminhos normais, relativos e com `%20`); em seguida, renomeia os arquivos físicos no disco, preservando arquivos especiais na raiz (`README.md`, `AGENTS.md`, `CLAUDE.md`, `CHANGELOG.md`, `LICENSE.md`).

> **Dica:** feche o Obsidian antes de executar `python3 rename_kebab.py --apply` para evitar que o indexador do Obsidian tente renomear links simultaneamente ao script.

```bash
cat << 'EOF' > rename_kebab.py
import os
import re
import sys
import unicodedata
import urllib.parse
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

# Arquivos especiais na raiz que devem manter o nome original em maiúsculo
PRESERVE_NAMES = {"README.md", "AGENTS.md", "CLAUDE.md", "CHANGELOG.md", "LICENSE.md"}

def to_kebab_case(filename: str) -> str:
    if filename in PRESERVE_NAMES:
        return filename
    stem, ext = os.path.splitext(filename)
    # Remove acentos (ex: "Revisão" -> "Revisao")
    nfkd = unicodedata.normalize("NFKD", stem)
    ascii_str = "".join(c for c in nfkd if not unicodedata.combining(c))
    # Converte letras maiúsculas e espaços/underscores em hifens
    kebab = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_str).strip("-").lower()
    return f"{kebab}{ext.lower()}" if kebab else filename

def collect_renames(root: pathlib.Path) -> dict:
    # Mapeia: caminho_resolvido_antigo -> caminho_resolvido_novo
    rename_map = dict()
    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fname in filenames:
            if fname.endswith(".md"):
                new_fname = to_kebab_case(fname)
                if new_fname != fname:
                    old_path = (pathlib.Path(dirpath) / fname).resolve()
                    new_path = (pathlib.Path(dirpath) / new_fname).resolve()
                    if not new_path.exists() or new_path == old_path:
                        rename_map[old_path] = new_path
                    else:
                        print(f"⚠️ Conflito ignorado (destino já existe): {fname} -> {new_fname}")
    return rename_map

def update_links_in_text(text: str, current_file: pathlib.Path, rename_map: dict, changes: list) -> str:
    # Captura links inline [texto](url)
    link_re = re.compile(r"\[([^\[\]]+)\]\(([^)]+)\)")

    def repl(match):
        label = match.group(1)
        url = match.group(2)

        if url.startswith(("http://", "https://", "mailto:", "obsidian://", "#")):
            return match.group(0)

        file_part, sep, anchor_part = url.partition("#")
        if not file_part:
            return match.group(0)

        decoded_file = urllib.parse.unquote(file_part)
        target_resolved = (current_file.parent / decoded_file).resolve()

        if target_resolved in rename_map:
            new_target_resolved = rename_map[target_resolved]
            # Calcula o novo caminho relativo mantendo a estrutura de pastas
            try:
                rel_path = os.path.relpath(new_target_resolved, current_file.parent)
                rel_posix = pathlib.Path(rel_path).as_posix()
            except ValueError:
                # Fallback se cruzar unidades diferentes no WSL: troca apenas o nome do arquivo
                rel_posix = pathlib.PurePosixPath(decoded_file).with_name(new_target_resolved.name).as_posix()

            new_url = f"{rel_posix}{sep}{anchor_part}"
            new_link = f"[{label}]({new_url})"
            if new_link != match.group(0):
                changes.append((match.group(0), new_link))
            return new_link

        return match.group(0)

    return link_re.sub(repl, text)

def main():
    apply_changes = "--apply" in sys.argv
    root = pathlib.Path(".")
    rename_map = collect_renames(root)

    if not rename_map:
        print("✅ Todos os arquivos Markdown já estão em kebab-case!")
        return

    print("📁 Arquivos que serão renomeados:")
    for old_p, new_p in rename_map.items():
        print(f"   - {old_p.name}  -->  {new_p.name}")

    # Passo 1: Atualiza links em todos os arquivos .md
    files_updated = 0
    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fname in filenames:
            if fname.endswith(".md"):
                fpath = pathlib.Path(dirpath) / fname
                try:
                    raw = fpath.read_text(encoding="utf-8")
                except Exception:
                    continue
                changes = list()
                new_text = update_links_in_text(raw, fpath.resolve(), rename_map, changes)
                if new_text != raw:
                    files_updated += 1
                    print(f"\n🔗 Links atualizados em: {fpath}")
                    for old_l, new_l in changes:
                        print(f"   - Antes:  {old_l}")
                        print(f"   + Depois: {new_l}")
                    if apply_changes:
                        fpath.write_text(new_text, encoding="utf-8")

    # Passo 2: Renomeia os arquivos físicos
    if apply_changes:
        for old_p, new_p in rename_map.items():
            old_p.rename(new_p)
        print("\n" + "=" * 50)
        print(f"✅ Concluído! {len(rename_map)} arquivo(s) renomeado(s) e {files_updated} arquivo(s) com links atualizados.")
    else:
        print("\n" + "=" * 50)
        print(f"🔍 Modo Simulação (Dry-Run): {len(rename_map)} arquivo(s) para renomear, {files_updated} arquivo(s) teriam links ajustados.")
        print("👉 Para aplicar de fato, rode: python3 rename_kebab.py --apply")

if __name__ == "__main__":
    main()
EOF
python3 rename_kebab.py
```

---

## 7. Notas Atômicas (50 a 150 Linhas) e Divisão de Documentos

Manter notas técnicas curtas e focadas (entre 50 e 150 linhas, conhecidas como **notas atômicas**) maximiza a precisão das respostas do Claude Code e do Codex, reduz o desperdício de tokens e evita a degradação de atenção (*Lost in the Middle*).

### 7.1. Por que notas atômicas são superiores para IA e Obsidian

- **Evita o efeito *Lost in the Middle*:** modelos de linguagem dão mais atenção ao início e ao fim de documentos longos e tendem a ignorar regras críticas no meio de arquivos de 800 linhas. Em uma nota de 100 linhas, todas as regras recebem atenção máxima.
- **Economia direta de tokens e contexto:** quando a IA lê um arquivo ou o Claude Code injeta uma regra via `paths:`, um arquivo pequeno ocupa uma fração mínima da janela de contexto, preservando espaço para código-fonte e testes.
- **Roteamento cirúrgico com `paths:`:** dividir uma nota extensa de "Backend" em três notas atômicas garante que o agente carregue apenas `api-autenticacao.md` ao editar o login, sem poluir o contexto com regras de envio de e-mail.
- **Busca Global e Grafo limpos no Obsidian:** propriedades como `status: aprovado` ou `status: obsoleto` valem para o arquivo inteiro; misturar regras ativas e antigas na mesma nota compromete a confiabilidade do status.

### 7.2. Como manter cada nota focada em um único assunto

Aplique o princípio da **Responsabilidade Única** ao redigir documentação:

1. **Um documento = um contrato, uma decisão ou um fluxo:**
   - **ADR:** uma decisão arquitetural por arquivo (ex.: `adr-004-escolha-banco-vetorial.md`).
   - **API:** um recurso ou domínio de endpoints por arquivo (ex.: `api-pagamentos-pix.md`, separado de `api-estornos.md`).
   - **Requisito:** uma funcionalidade ou regra de negócio coesa (ex.: `req-calculo-frete.md`).
2. **Corte listas exaustivas e exemplos gigantes:** inclua apenas 1 exemplo completo de *Request/Response* e 1 caso de erro. Variações extensas de payload devem ir para um arquivo de referência separado.
3. **Gatilho de divisão:** se a nota exigir mais de 3 ou 4 subtítulos de nível 2 (`##`) ou se `paths:` listar pastas de módulos diferentes, é hora de dividir.

### 7.3. Passo a passo para dividir uma nota gigante (Padrão MOC + Notas Filhas)

Quando um documento ultrapassar ~150 linhas, aplique o padrão **Nota Índice (*MOC — Map of Content*) + Notas Filhas em `kebab-case`**.

#### Exemplo: dividindo `api-usuarios.md` (350 linhas)

1. **Crie as notas atômicas filhas em `kebab-case`:**
   - `api-usuarios-cadastro.md` (~90 linhas) — `paths: ["src/api/users/register*.ts"]`
   - `api-usuarios-autenticacao.md` (~110 linhas) — `paths: ["src/api/auth/*.ts", "src/middleware/jwt.ts"]`
   - `api-usuarios-recuperacao-senha.md` (~80 linhas) — `paths: ["src/api/users/password*.ts"]`
2. **Transforme o arquivo original (`api-usuarios.md`) em um índice enxuto (~40 linhas)** para não quebrar links antigos:

```markdown
---
id: API-010
title: Visão Geral do Domínio de Usuários
type: arquitetura
status: aprovado
system: user-service
paths:
  - "src/api/users/**/*.ts"
updated: 2026-12-26
---

# Domínio de Usuários

Este módulo é dividido nas seguintes especificações atômicas:

- [Cadastro e Perfil de Usuários](api-usuarios-cadastro.md) — Criação de conta e validação de dados.
- [Autenticação e Sessão JWT](api-usuarios-autenticacao.md) — Login, refresh token e middlewares.
- [Recuperação de Senha](api-usuarios-recuperacao-senha.md) — Fluxo de token temporário por e-mail.
```

3. **Delegue a divisão ao próprio agente no VS Code:**

> "Divida `docs/api/api-usuarios.md` em notas atômicas menores em `kebab-case` (máximo 150 linhas cada), ajuste os `paths` específicos de cada nova nota no YAML e transforme `api-usuarios.md` em um índice com links inline para elas."

---

## 8. Arquivo `AGENTS.md` Consolidado e Checklist Final

### 8.1. `AGENTS.md` Consolidado

Salve este conteúdo em `AGENTS.md` na raiz do repositório no WSL (mantendo apenas `@AGENTS.md` dentro de `CLAUDE.md`):

```markdown
# Diretrizes de Documentação Técnica e Desenvolvimento Assistido por IA

A documentação técnica deste projeto reside na pasta `docs/` (vinculada via symlink ao cofre do Obsidian). Todas as especificações, ADRs, contratos de API e requisitos devem ser consultados antes de planejar ou alterar qualquer código.

---

## 1. Governança de Metadados (Frontmatter YAML)

Antes de implementar qualquer funcionalidade ou alterar arquivos em `src/`, localize os documentos relevantes em `docs/` e valide obrigatoriamente o cabeçalho YAML:

- **`status: aprovado`**: Fonte da verdade. Siga rigorosamente todas as regras, contratos e restrições descritas no documento.
- **`status: rascunho` ou `em-revisao`**: **Pare antes de codar.** Avise o desenvolvedor que a especificação ainda não foi aprovada e aguarde confirmação explícita para prosseguir.
- **`status: obsoleto`**: Ignore completamente este documento.
- **`paths`**: Verifique se os arquivos que serão criados ou editados correspondem aos padrões glob listados nesta propriedade.

---

## 2. Economia de Tokens e Leitura Seletiva

- **Não carregue arquivos inteiros desnecessariamente:** Quando um link ou referência indicar uma seção específica (ex: `§7.1` ou `Seção "Gestão de Tokens"`), utilize busca textual (`grep`/`ripgrep`) para localizar o cabeçalho exato e leia apenas o intervalo de linhas pertinente.
- **Notas atômicas:** Ao criar novas notas técnicas, mantenha cada documento focado em um único escopo claro e objetivo.

---

## 3. Padrão de Nomenclatura e Links (Obsidian + VS Code + GitHub)

Para garantir compatibilidade simultânea entre o Obsidian, o VS Code e o GitHub sem necessidade de codificação `%20`:

1. **Nomenclatura de Arquivos (`kebab-case`):**
   - Todo arquivo Markdown em `docs/` deve usar exclusivamente **letras minúsculas, sem acentos e separado por hifens** (ex: `api-autenticacao.md`, `adr-001-banco-de-dados.md`).
   - **Nunca** use espaços, letras maiúsculas ou acentos em nomes de arquivos ou pastas de documentação.
2. **Títulos Internos:**
   - Escreva os cabeçalhos (`#`, `##`, `###`) dentro das notas em **linguagem natural** (com espaços e acentos normais, nunca hifenizados).
3. **Formato de Links Internos:**
   - Use **apenas** links Markdown em linha (inline) com caminhos relativos e extensão `.md` explícita: `[Título Legível](caminho/relativo/arquivo.md)`.
   - **Nunca** use Wikilinks (`[[...]]`), links de referência com rodapé (`[Texto][1]`), embeds de notas (`![[...]]`), referências de bloco (`#^id`) ou crases envolvendo links internos.
   - **Não repita o nome do arquivo dentro dos colchetes:** Escreva `[Regras de Processo](regras-de-processo.md)` em vez de `[Regras de Processo (regras-de-processo.md)](regras-de-processo.md)`.
   - **Citações de seção:** Indique a seção ou parágrafo logo após o link (ex: `[Regras de Processo](regras-de-processo.md) §2–4` ou `[Guia de Tokens](guia-tokens.md) — Seção "Otimização Prospectiva"`).

---

## 4. Sincronização Contínua (Código ↔ Documentação)

1. **Alerta de Quebra de Contrato:** Se uma alteração solicitada no código contradizer uma regra de negócio, contrato de API ou ADR com `status: aprovado`, **alerte o desenvolvedor antes de finalizar** e pergunte se deve atualizar a nota correspondente em `docs/`.
2. **Atualização de Metadados:** Ao editar qualquer documento em `docs/`, atualize o campo `updated` no frontmatter YAML para a data atual (`YYYY-MM-DD`) e preserve todas as chaves existentes (`id`, `type`, `status`, `system`, `owner`, `paths`, `tags`).
3. **Engenharia Reversa de Código:** Quando solicitado a documentar um código existente, crie a nota no diretório adequado em `docs/` com `status: em-revisao`, preenchendo `paths` com os arquivos analisados e calculando o próximo `id` sequencial disponível.
```

### 8.2. Verificação Final do Ambiente no WSL

Confirme estes quatro itens na raiz do projeto:

- `docs` -> symlink apontando para a pasta do projeto no cofre do Obsidian.
- `AGENTS.md` -> contém o texto consolidado acima.
- `CLAUDE.md` -> contém apenas `@AGENTS.md`.
- `.gitignore` -> contém `docs`, `.claude/rules/obsidian-docs` e `*.code-workspace`.

---

## 9. Fontes Citadas na Conversa Original

- **Obsidian Help:** Glossário, *Search*, *Internal links*, *Basic formatting syntax*, *Embed files*, Importador de formato Markdown.
- **Obsidian Forum & Community:** *Dataview retrieving data from inline field v. YAML*, *Dataview - Obsidian Plugin*, *Link Converter - Obsidian Plugin* (`ozntel`), *Obsidian Stats*.
- **Comunidades e Guias:** Reddit (`r/ObsidianMD` e `r/ClaudeAI`), *Note Companion — Obsidian Frontmatter: YAML Properties Guide*, *code.claude.com — How Claude remembers your project*, *daglo — How to Use Codex CLI | AGENTS.md & config.toml Setup*.
