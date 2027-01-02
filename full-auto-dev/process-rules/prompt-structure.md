# Convenção de Estrutura de Prompts de Agentes

> **Posicionamento deste documento:** definição estrutural única (*Single Source of Truth*) para os prompts de agentes alocados em `.claude/agents/*.md`. Deve ser consultado na criação de novos agentes e na manutenção de agentes existentes.
>
> **Documentos relacionados:** [Seção §7 de Definição de Agentes nas Regras de Processo](full-auto-dev-process-rules.md), [Regras de Gestão Documental](full-auto-dev-document-rules.md)

---

## 1. Princípios de Design

1. **A IA lê de cima para baixo.** As informações lidas primeiro formam o contexto de interpretação das informações seguintes. Posicione no topo aquilo que deve ser conhecido antes.
2. **Conheça o objetivo antes de iniciar o procedimento.** Não se deve dirigir sem conhecer o destino.
3. **Separe o fluxo normal do fluxo de exceção.** `Procedure` cobre o fluxo normal; `Exception` cobre o fluxo anormal.
4. **Padronize os nomes das seções por conceitos abstratos.** Não utilize nomes de métodos concretos de tratamento como títulos de seção.
5. **Agente = função.** `In` (argumentos) → `Procedure` → `Out` (valor de retorno). `Work` corresponde a variáveis locais e deve ser excluído assim que `Out` for produzido.

---

## 2. Estrutura de Seções

```text
---                          ← S0: YAML Frontmatter (especificação externa do Claude Code)
name / description / tools / model
---

{Declaração de papel, 1-3 linhas}  ← S1: Identity (quem é o agente)

## Activation                ← S2: Por que / quando inicia / quando termina
### Purpose                      Por que este agente existe
### Start Conditions             Pré-condições para iniciar o trabalho
### End Conditions               Critérios de conclusão (= corresponde à lista de Out)

## Ownership                 ← S3: Definição de In / Out / Work
### In                           Entradas existentes no início; somente leitura, não alterar
### Out                          Entregáveis finais ao término; corresponde às End Conditions
### Work                         Arquivos temporários usados apenas durante o trabalho; excluir após concluir Out

## Procedure                 ← S4: O que fazer (fluxo normal)

## Rules                     ← S5: Como decidir (opcional, subseções livres)

## Exception                 ← S6: O que fazer em situações anormais
```

---

## 3. Definição de Cada Seção

### 3.0 S0: YAML Frontmatter

Formato externo especificado pelo Claude Code. Não deve ser modificado por este framework.

```yaml
---
name: agent-name
description: Descrição em 1 linha das condições de ativação
tools:
  - Read
  - Write
  - Edit
  - Glob
  - Grep
  - Bash
model: opus | sonnet | haiku | inherit
---
```

| Campo | Descrição |
| --- | --- |
| `name` | Nome identificador do agente (`kebab-case`) |
| `description` | Descrição em 1 linha consultada pelo Claude Code ao selecionar o agente |
| `tools` | Ferramentas que este agente está autorizado a utilizar |
| `model` | Modelo utilizado: `opus` (alta qualidade) / `sonnet` (equilíbrio) / `haiku` (alta velocidade) / `inherit` (igual ao pai) |

Para Model Context Protocol (MCP), declare apenas as ferramentas necessárias em `tools`, com o identificador `mcp__<servidor>__<ferramenta>`. Configure o servidor no projeto ou, quando dedicado ao agente, em `mcpServers`. Consulte a [referência do frontmatter](https://code.claude.com/docs/en/sub-agents).

### 3.1 S1: Identity

**Objetivo:** declarar quem é este agente.

**Formato:** imediatamente após o YAML Frontmatter, posicionar de 1 a 3 linhas de texto simples, sem título Markdown.

```markdown
Você é {nome do papel}.
{Resumo em 1 linha das responsabilidades}.
```

**Regras:**

- A primeira frase declara o papel no idioma principal configurado em `CLAUDE.md`, como `Você é {nome do papel}.` em português.
- Da segunda frase em diante, resumir o escopo de responsabilidades
- Não exceder 3 linhas; os detalhes devem ser descritos em `Procedure` ou `Rules`

### 3.2 S2: Activation

**Objetivo:** definir o contrato de trabalho. `Purpose` = responsabilidade da função, `Start Conditions` = pré-condições e `End Conditions` = pós-condições.

#### Purpose

Razão pela qual este agente existe, em 1 a 2 linhas. Descreva **"por que faz"**, e não "o que faz".

```markdown
### Purpose

{Motivo pelo qual este agente é acionado e problema que resolve, em 1-2 linhas.}
```

#### Start Conditions

Pré-condições para iniciar o trabalho, em formato de checklist. O trabalho não pode ser iniciado se todas as condições não forem atendidas. Caso não sejam atendidas, siga a seção `Exception`.

```markdown
### Start Conditions

- [ ] {Pré-condição 1: o que deve estar concluído ou existir}
- [ ] {Pré-condição 2: o que deve estar concluído ou existir}
```

#### End Conditions

Critérios de verificação de conclusão do trabalho, em formato de checklist. O trabalho é considerado concluído quando todas as condições forem satisfeitas. Deve corresponder a `Out` em `Ownership`.

```markdown
### End Conditions

- [ ] {Condição de conclusão 1: o que deve ter sido gerado}
- [ ] {Condição de conclusão 2: o que deve ter obtido PASS}
```

**Regras:**

- Cada item de `End Conditions` DEVE (*MUST*) corresponder a um item de `Out` em `Ownership`
- O agente `lead` verifica as `End Conditions` nas transições de fase

### 3.3 S3: Ownership

**Objetivo:** definir as entradas e saídas de arquivos. Tratando o agente como uma função, explicita `In` (argumentos), `Out` (valor de retorno) e `Work` (variáveis locais).

#### In (Entrada)

Arquivos que já existem no início do trabalho. Este agente apenas os lê e não os modifica (imutáveis).

```markdown
### In

| file_type | Origem | Finalidade |
| --- | --- | --- |
| {file_type} | {Criador: user / nome do agente / framework} | {Para que é lido} |
```

#### Out (Saída)

Entregáveis finais ao término do trabalho. Correspondem aos artefatos listados em `End Conditions` e tornam-se o `In` do próximo agente.

```markdown
### Out

| file_type | Destino de saída | Próximo consumidor |
| --- | --- | --- |
| {file_type} | {Caminho / padrão de nomenclatura} | {Agente que receberá este artefato como In} |
```

#### Work (Trabalho Temporário)

Arquivos temporários utilizados apenas durante a execução do trabalho. Inclua apenas quando existirem.

```markdown
### Work

| Arquivo | Finalidade |
| --- | --- |
| {Nome do arquivo / padrão} | {Para que é utilizado} |
```

**Princípios de Work:**

- Ao concluir `Out`, **excluir** os arquivos `Work`; não deixar resíduos
- Outros agentes não devem referenciar `Work`; se houver necessidade de referência, **promova para `Out`**
- Não reutilizar; crie novos arquivos `Work` na execução seguinte
- Quando não houver arquivos `Work`, registrar `"Nenhum"`

**Critérios de classificação entre In / Out / Work:**

| Pergunta | Resposta | Classificação |
| --- | --- | :---: |
| Já existe antes do início do trabalho e não é modificado por este agente? | Sim | **In** |
| É um entregável incluído nas `End Conditions`? | Sim | **Out** |
| É usado apenas durante o trabalho e torna-se desnecessário após a conclusão? | Sim | **Work** |

### 3.4 S4: Procedure

**Objetivo:** definir o procedimento de trabalho no fluxo normal.

```markdown
## Procedure

1. {Passo 1: verbo + objeto}
2. {Passo 2: verbo + objeto}
   - {Subpasso ou complemento}
3. ...
```

**Regras:**

- Escrever em passos numerados
- Iniciar cada passo com um verbo
- `Procedure` contém apenas o fluxo normal; ramificações de erro devem ser descritas em `Exception`

### 3.5 S5: Rules

**Objetivo:** definir regras específicas do domínio, critérios de decisão, limiares e convenções.

```markdown
## Rules

### {Nome da categoria de regra}

{Definir as regras em tabela, lista com marcadores ou parágrafos}
```

**Regras:**

- A estrutura de subseções é livre para cada agente
- Quando necessário, pode-se incluir `### Constraints` (o que não deve ser feito) como subseção
- Sistemas extensos de regras devem ser separados em documentos externos com links de referência (por exemplo, `review-agent` → `review-standards.md`)

### 3.6 S6: Exception

**Objetivo:** definir condições anormais e o tratamento correspondente.

```markdown
## Exception

| Anomalia | Tratamento |
| --- | --- |
| {Descrição da condição anormal} | {Ação segura. Princípio geral: não avançar por suposição; reportar ao lead} |
```

**Princípio comum:** em caso de dúvida, não avance por suposição; reporte ao `lead`.

**Regras:**

- Cobrir as 3 categorias: `Start Conditions` não atendidas, imprevistos durante `Procedure` e impossibilidade de atingir `End Conditions`
- O destinatário padrão do reporte é o `lead`; cabe ao `lead` decidir se consultará o usuário
- O tratamento deve descrever uma "ação voltada ao lado seguro" (interromper, delegar a decisão, apresentar alternativas etc.)

---

## 4. Seções Obrigatórias e Opcionais

| Seção | Obrigatória | Motivo |
| --- | :---: | --- |
| `S0: YAML Frontmatter` | Sim | Especificação externa do Claude Code |
| `S1: Identity` | Sim | Sem declaração de papel, o prompt não funciona |
| `S2: Activation` | Sim | Contrato de trabalho; sem ele, o agente não se sustenta como função |
| `S3: Ownership` | Sim | Definição de `In`/`Out`/`Work`; fonte única da verdade sobre ownership de `file_type` |
| `S4: Procedure` | Sim | Corpo principal das instruções operacionais |
| `S5: Rules` | Opcional | Específica do domínio; alguns agentes podem não precisar |
| `S6: Exception` | Sim | A ausência de definição do fluxo de exceção leva a comportamentos descontrolados |

---

## 5. Justificativa de Design para a Ordem das Seções

| Ordem | Seção | Motivo: por que está nesta posição |
| :---: | --- | --- |
| `S0` | `YAML Frontmatter` | O runtime lê a configuração antes de interpretar o prompt |
| `S1` | `Identity` | Primeiro, saber quem se é |
| `S2` | `Activation` | Em seguida, compreender por que foi acionado (`Purpose`), se pode iniciar (`Start`) e qual é o objetivo (`End`) |
| `S3` | `Ownership` | Conhecendo o objetivo, verificar `In`/`Out`/`Work`; ler listas de arquivos sem conhecer o objetivo não faz sentido |
| `S4` | `Procedure` | Entrar no procedimento somente após dominar o objetivo e os arquivos |
| `S5` | `Rules` | Consultar quando houver dúvida de decisão durante a execução do procedimento |
| `S6` | `Exception` | Consultar em situações anormais; posicioná-la após o fluxo normal (`Procedure`) torna clara a separação entre normal e exceção |
