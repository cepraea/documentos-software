# Especificação Markdown

| UID | Prefixo |
| :---: | :---: |
| `SDOC_MARKDOWN_SPEC` | `MD-` |

Esta especificação define um formato baseado em Markdown para escrever documentação rastreável, incluindo requisitos. Abrange dois formatos de arquivo: o formato de documento Markdown (`.md`) para conteúdo e o formato de gramática Markdown (`.gra.md`) para esquemas. Ambos são arquivos CommonMark válidos.

---

## 1. Formato de documento Markdown

### 1.1. Nomeação de arquivos

- **MID:** `1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d`
- **UID:** `MD-1`
- **Declaração:** Os documentos Markdown usam a extensão de arquivo `.md`.

### 1.2. Padrão CommonMark

- **MID:** `c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8`
- **UID:** `MD-23`
- **Declaração:** Tanto o formato de documento Markdown quanto o formato de gramática Markdown são arquivos CommonMark válidos, em conformidade com a sintaxe principal do CommonMark v0.31.2.

Recursos Markdown estendidos que não fazem parte do núcleo do CommonMark são transmitidos literalmente e não são interpretados como nós do documento.

### 1.3. Estrutura do documento

- **MID:** `2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e`
- **UID:** `MD-2`
- **Declaração:** Um documento deve começar com um título H1 (`# Title`). Nenhum conteúdo não vazio pode precedê-lo, exceto um bloco opcional de *front matter* YAML (consulte `MD-36`).

O texto do cabeçalho H1 torna-se o título do documento. É permitido apenas um cabeçalho H1 por arquivo.

O texto do corpo após o título H1 e seu bloco de metadados opcional é acumulado como um nó `TEXT` até o próximo título.

### 1.4. Níveis de cabeçalho

- **MID:** `3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f`
- **UID:** `MD-3`
- **Declaração:** Os níveis de cabeçalho não devem ser pulados: após um cabeçalho de nível $H_N$, o próximo cabeçalho não pode estar no nível $M$, onde $M > N + 1$.

São permitidas reduções de nível e cabeçalhos no mesmo nível.

### 1.5. Linhas em branco

- **MID:** `4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a`
- **UID:** `MD-4`
- **Declaração:** É permitida no máximo uma linha em branco consecutiva. Duas ou mais linhas em branco consecutivas são inválidas, exceto dentro de blocos de código delimitados, citações em bloco e no *front matter* YAML.

Linhas compostas apenas por espaços em branco são tratadas como linhas em branco.

### 1.6. Metadados do documento

- **MID:** `5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b`
- **UID:** `MD-5`
- **Declaração:** Imediatamente após o título H1, um bloco de metadados opcional pode aparecer, separado do título por uma linha em branco e terminando na próxima linha em branco. Cada linha tem o formato `**Key**: value`.

As chaves reservadas em nível de documento são `Grammar`, `UID`, `Version`, `Date`, `Classification` e `Prefix`. As chaves reservadas diferenciam maiúsculas de minúsculas. Qualquer outra chave é armazenada como metadado personalizado.

Não são permitidos nomes de chave duplicados. Os valores podem, opcionalmente, ser delimitados por crases (`` ` ``).

Um documento pode ter tanto um bloco de metadados H1 quanto um *front matter* YAML (consulte `MD-36`).

### 1.7. Front matter do documento

- **MID:** `29ce74aef12043a3b5d73ace78938903`
- **UID:** `MD-36`
- **Declaração:** Um documento pode começar com um bloco de *front matter* YAML que contém os metadados do documento. O bloco começa na primeira linha do arquivo com uma linha contendo apenas `---` e termina com a próxima linha contendo apenas `---`.

```markdown
---
UID: DOC-1
Version: 1.10
Owner: Equipe de documentação
---

# Especificação de requisitos
```

O YAML deve ser um mapeamento de chaves únicas para valores únicos. Listas e mapeamentos aninhados não são permitidos. Todos os valores são lidos como strings: `1.10` permanece `1.10` e `true` permanece `true`.

As chaves do *front matter* têm o mesmo significado que as chaves do bloco de metadados H1 (consulte `MD-5`). O título do documento é sempre o texto do cabeçalho H1.

Um documento pode ter tanto o *front matter* YAML quanto um bloco de metadados H1. Uma chave não deve estar presente em ambos os locais.

### 1.8. Posicionamento dos metadados do documento

- **MID:** `a62854b204854112b5ed063264ab9226`
- **UID:** `MD-37`
- **Declaração:** O gravador (*writer*) insere cada campo de metadados do documento no *front matter* YAML (consulte `MD-36`) ou no bloco de metadados H1 (consulte `MD-5`). A localização depende do documento de origem:

- Se o documento de origem não tiver *front matter* YAML, o gravador escreverá todos os campos, reservados e personalizados, no bloco de metadados H1.
- Se o documento de origem tiver *front matter* YAML e nenhum bloco de metadados H1, o gravador escreverá todos os campos, reservados e personalizados, no *front matter* YAML.
- Se o documento de origem tiver tanto um *front matter* YAML quanto um bloco de metadados H1, o gravador escreverá todos os campos reservados no bloco de metadados H1. Essa regra também se aplica a campos reservados oriundos do *front matter* YAML.

No último caso, o gravador grava cada campo personalizado de volta no local de onde foi lido. O gravador grava um novo campo personalizado — por exemplo, um campo adicionado na interface web — no *front matter* YAML.

Um documento que o StrictDoc não leu a partir de Markdown, por exemplo um documento SDoc convertido, não possui *front matter* YAML.

### 1.9. Ordem e capitalização dos metadados do documento

- **MID:** `9b0f4ac35c9849cbbd25fb547bee4f62`
- **UID:** `MD-38`
- **Declaração:** No *front matter* YAML e no bloco de metadados H1, o gravador escreve primeiro os campos reservados, seguidos pelos campos personalizados. Os campos reservados seguem a ordem `Grammar`, `UID`, `Version`, `Date`, `Classification`, `Prefix`. Os campos personalizados mantêm sua ordem original.

O gravador escreve as chaves reservadas com a capitalização definida em `MD-5`, por exemplo `Version`. O gravador escreve uma chave personalizada com a capitalização do documento de origem. Uma chave como `version` ou `VERSION` é tratada como chave personalizada.

### 1.10. Campo de prefixo do documento

- **MID:** `f1a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6`
- **UID:** `MD-31`
- **Declaração:** A chave de metadados `Prefix` controla o prefixo usado na geração automática de UIDs para nós no documento ou na seção. Ela pode ser definida no nível do documento ou no nível da seção.

#### 1. Prefixo de nível de documento

Uma chave `Prefix` no bloco de metadados H1 define o prefixo UID padrão para todo o documento.

```markdown
# Especificação de requisitos

**Prefix**: MYDOC-

## Seção

### Requisito

**UID**: MYDOC-001

O sistema A deve fazer B.
```

#### 2. Prefixo de nível de seção

Uma seção pode declarar seu próprio prefixo usando o metacampo `**Prefix**` em conjunto com `**Type**: SECTION`. O prefixo de nível de seção substitui o prefixo de nível de documento para todos os nós dentro dessa seção.

```markdown
# Especificação de requisitos

## Capítulo 2

**Type**: SECTION \
**Prefix**: LEVEL2-REQ-

### Requisito

**UID**: LEVEL2-REQ-001

O sistema A deve fazer B.
```

O `Prefix` em nível de seção é extraído do bloco de metadados e não é encaminhado como um campo de nó comum.

### 1.11. Anexo gramatical

- **MID:** `6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c`
- **UID:** `MD-6`
- **Declaração:** A chave de metadados `Grammar` associa uma gramática externa ao documento. Seu valor é um caminho relativo para um arquivo `.gra.md` ou um alias nomeado com o prefixo `@`.

Os aliases nomeados são resolvidos a partir da configuração do projeto. Sem uma declaração `Grammar`, aplica-se a gramática padrão integrada.

### 1.12. Estrutura do nó

- **MID:** `a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6`
- **UID:** `MD-21`
- **Declaração:** Um cabeçalho de H2 a H6 forma um nó. O texto do cabeçalho é o `TITLE` do nó. Não há limite para a profundidade do cabeçalho: os nós podem estar em H2, H3, H4, etc.

O corpo do nó consiste em três regiões consecutivas:

1. **Bloco de metacampos:** uma sequência contínua de linhas `**Key**: value` que começa após a primeira linha em branco e termina na linha em branco seguinte.
2. **Lista de relações opcional:** imediatamente após o bloco de metacampos, sem uma linha em branco entre eles.
3. **Campos de conteúdo:** nomeados ou implícitos, seguindo a primeira linha em branco após o bloco de metacampos/relações.

Um nó termina no próximo cabeçalho ou no final do arquivo.

### 1.13. Nó sem título

- **MID:** `b0294b7fcb4343f19fbab31c399849fb`
- **UID:** `MD-29`
- **Declaração:** Um nó sem título é um caso especial do nó definido em **1.12. Estrutura do nó**.

Em comparação com um nó com título, um nó sem título começa diretamente com o corpo do nó.

O nó resultante não terá `TITLE` (ao contrário de um nó em que o título é uma string vazia).

> **Justificativa:** Nós sem título são um caso de uso válido em cenários nos quais um título é derivado e mesclado automaticamente a partir do código-fonte relacionado. Eles dependem de cabeçalhos vazios, o que é uma sintaxe incomum, mas válida em CommonMark.

### 1.14. Requisitos irmãos planos (Flat sibling requirements)

- **MID:** `4f5ce4ceb3724387921b01dc446bb2ac`
- **UID:** `MD-35`
- **Declaração:** Um cabeçalho cujo corpo contenha um delimitador de registro `**Type**:` deve declarar `**Type**: SECTION` em seu próprio bloco de metadados. Um delimitador de registro é um campo `**Type**:` na coluna 0, seja na primeira linha do corpo ou precedido por uma linha em branco.

Isso se aplica mesmo a um único delimitador: o texto do cabeçalho se tornaria o `TITLE` do registro (conforme **1.12. Estrutura do nó** e **1.17. Gramática padrão**), entrando em conflito com um registro que declara seu próprio `**Title**:`. Sem o marcador, o analisador gera um `StrictDocSemanticError` recomendando `**Type**: SECTION`.

Com o marcador declarado, o cabeçalho torna-se uma `SECTION` (seu texto torna-se o `TITLE` da `SECTION`) e cada registro no corpo torna-se um nó filho com seus próprios campos, incluindo seu próprio `**Title**:` quando presente, ou sem título caso contrário (conforme **1.13. Nó sem título**). Um delimitador `**Type**: TEXT` é excluído desta regra; portanto, a convenção `SECTION`/filho `TEXT` de **1.23. SEÇÃO MID com filho TEXT — sem metadados TEXT** e **1.24. SEÇÃO MID com filho TEXT — Tipo TEXT e MID presentes** ainda se aplica quando nenhum outro registro `**Type**:` estiver presente.

> **Justificativa:** Alguns geradores externos, como um importador de Excel para Markdown, emitem blocos de requisitos repetidos sob um mesmo título, em vez de atribuir um título individual a cada um.

Sem `**Type**: SECTION` no cabeçalho, o exemplo abaixo é rejeitado:

```markdown
## Requisitos

**Type**: REQUIREMENT \
**UID**: REQ-1

Declaração 1.

**Type**: REQUIREMENT \
**UID**: REQ-2

Declaração 2.
```

Com a adição de `**Type**: SECTION`, o exemplo abaixo é aceito:

```markdown
## Requisitos

**Type**: SECTION

**Type**: REQUIREMENT \
**UID**: REQ-1

Declaração 1.

**Type**: REQUIREMENT \
**UID**: REQ-2

Declaração 2.
```

Isso é interpretado como uma `SECTION` intitulada "Requisitos" contendo dois `REQUIREMENT` filhos sem título, `REQ-1` e `REQ-2`.

### 1.15. Nó de SECTION

- **MID:** `7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d`
- **UID:** `MD-7`
- **Declaração:** Um título H2–H6 que não se qualifica como um nó de requisito (consulte **1.17. Gramática padrão** e **1.18. Gramática personalizada**) torna-se uma seção (`SECTION`).

O texto em Markdown de formato livre no corpo de uma seção é armazenado como um nó `TEXT`.

### 1.16. Nó de TEXT

- **MID:** `1a8b12341e2f3a4b5c6d7e8f9a0b1c2d`
- **UID:** `MD-30`
- **Declaração:** Os nós `TEXT` são sempre nós sem título. Analisar um elemento `TEXT` com um `TITLE` resultará em um erro de validação.

### 1.17. Gramática padrão

- **MID:** `8b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e`
- **UID:** `MD-8`
- **Declaração:** Sem uma gramática personalizada, um cabeçalho H2–H6 torna-se um nó `REQUIREMENT` quando todas as seguintes condições forem verdadeiras:

- O bloco de metacampos contém um campo `UID` ou `MID`.
- O campo `STATEMENT` está presente (nomeado ou implícito).
- Todos os nomes de campos pertencem a `{MID, UID, Level, Status, Tags, Title, Statement, Rationale, Comment, Relations}`.
- Nenhum nome de campo está duplicado.
- Nenhum campo está vazio.

O texto do cabeçalho é atribuído ao campo `TITLE`.

### 1.18. Gramática personalizada

- **MID:** `9c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f`
- **UID:** `MD-9`
- **Declaração:** Com uma gramática personalizada, um cabeçalho H2–H6 torna-se um nó quando o bloco de metadados contém pelo menos um campo e o texto do cabeçalho não está vazio.

A validação dos campos em relação ao esquema gramatical é adiada para uma etapa posterior do processo de compilação. O texto do cabeçalho é atribuído ao campo `TITLE`.

### 1.19. Geração automática de MID

- **MID:** `00fc24ee2f5c44f08c1d7f543a3677b0`
- **UID:** `MD-24`
- **Declaração:** Quando uma gramática personalizada declara um campo `MID` para um tipo de elemento, o gravador insere automaticamente o identificador de máquina gerado automaticamente para o nó na saída de qualquer nó desse tipo que ainda não possua um campo `MID`.

Esta é a versão em Markdown da opção de nível de documento `ENABLE_MID` do SDoc. A presença do campo `MID` na gramática personalizada é o sinal de ativação — nenhuma opção explícita em nível de documento é necessária.

Na primeira gravação de dados, cada nó sem `MID` recebe um UUID recém-gerado. Nas leituras subsequentes, o valor persistido é carregado e o identificador de máquina do nó é tratado como permanente.

Esse comportamento se aplica somente a gramáticas personalizadas (definidas pelo usuário). A gramática padrão integrada também declara `MID` para o elemento `REQUIREMENT`, mas não aciona a geração automática.

Para nós `SECTION`, a geração automática de `MID` é acionada somente quando o elemento `SECTION` da gramática declara um campo `MID`. Quando o `MID` é gravado em um nó `SECTION`, o gravador também emite `**Type**: SECTION` como o primeiro metacampo para evitar que o leitor identifique erroneamente a seção como um nó de requisito na próxima leitura.

### 1.20. Campo Tipo de Nó — comportamento do leitor

- **MID:** `a3b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8`
- **UID:** `MD-25`
- **Declaração:** O metacampo `**Type**: <name>` especifica explicitamente o tipo de elemento de um nó e tem precedência sobre as regras de determinação automática do tipo de nó de **1.15. Nó de SECTION**, **1.17. Gramática padrão** e **1.18. Gramática personalizada**.

- `**Type**: SECTION` força o título a se tornar uma `SECTION`, independentemente de outros campos. Qualquer conteúdo após o bloco de metacampos (após a linha `Type`) forma um elemento filho `TEXT`, como de costume; a própria linha `Type` não é incluída no corpo `TEXT`.
- Qualquer outro valor `**Type**: <name>` força o cabeçalho a se tornar um nó do tipo `<name>`, ignorando os requisitos de `UID`/`MID` e `STATEMENT` de **1.17. Gramática padrão**. A validação dos campos da gramática é adiada para o estágio de construção, conforme **1.18. Gramática personalizada**.

O campo `Type` é extraído do bloco de metadados e não é encaminhado como um campo de nó comum.

### 1.21. Campo Tipo de Nó — comportamento do gravador

- **MID:** `b4c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9`
- **UID:** `MD-26`
- **Declaração:** Quando a gramática de um documento define tipos de elementos fora do conjunto predefinido `{SECTION, TEXT, REQUIREMENT}`, o gravador emite `**Type**: <name>` como o primeiro campo no bloco de metacampos de cada nó que não seja `TEXT` (incluindo `SECTION`). Isso garante que o tipo de elemento seja preservado em operações de `format`, `manage auto-uid` e em operações de edição na interface do usuário.

O tipo `SECTION` está incluído porque o leitor trata qualquer cabeçalho com um bloco de metacampos válido como um nó tipado quando uma gramática personalizada está ativa; sem `**Type**: SECTION`, o leitor classificaria erroneamente um nó `SECTION` como um `REQUIREMENT` na próxima leitura.

Quando a gramática contém apenas tipos de elementos predefinidos, o campo `Type` não é emitido. A determinação é realizada por `Grammar.has_custom_elements()`.

### 1.22. Nós compostos

- **MID:** `9d844387bd384ea19aa66e16f84c0c44`
- **UID:** `MD-34`
- **Declaração:** Se um elemento gramatical declarar `**Composite**: True`, suas instâncias podem conter visualmente outros nós: qualquer nó que o siga com um nível de cabeçalho superior é agrupado sob ele como um filho, em vez de ser tratado como um irmão.

`**Composite**` não pode ser resolvido enquanto um documento está sendo analisado, já que a gramática de um documento pode ser anexada a partir de um arquivo externo e não é totalmente resolvida até o estágio de construção (**1.18. Gramática personalizada**). Portanto, `is_composite` é definido nas instâncias do nó assim que a gramática se torna disponível, após a conclusão da análise.

`SECTION` deve sempre ser declarado com `**Composite**: True` na gramática; caso contrário, será rejeitado.

### 1.23. SEÇÃO MID com filho TEXT — sem metadados TEXT

- **MID:** `c5d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0`
- **UID:** `MD-27`
- **Declaração:** Quando um cabeçalho de `SECTION` contém `**Type**: SECTION` e um campo `**MID**` em seu bloco de metadados, o `MID` é preservado como o identificador de máquina da seção em todos os ciclos de leitura e gravação.

Qualquer conteúdo após o bloco de metacampos da seção (após a próxima linha em branco) forma um nó filho `TEXT`, cuja declaração é o texto do corpo na íntegra. A linha `**Type**:` do bloco de metacampos não é incluída no corpo `TEXT`.

O comportamento do elemento filho `TEXT` em uma passagem de formatação subsequente depende de a gramática do documento declarar ou não um campo `MID` para o elemento `TEXT`.

#### Subcaso A: A gramática NÃO declara `MID` para `TEXT`

O gravador emite a declaração `TEXT` como conteúdo literal — nenhum prefixo `**Type**:` ou `**MID**:` é adicionado. O `MID` da `SECTION` ainda é preservado.

Exemplo (a entrada e a saída são idênticas após uma passagem de formatação):

```markdown
## Introdução

**Type**: SECTION \
**MID**: 11111111111111111111111111111111

**Statement**: Esta é uma declaração de nó TEXT, não uma declaração de nó SECTION.
```

#### Subcaso B: A gramática declara `MID` para `TEXT`

O gravador emite automaticamente um prefixo `**Type**: TEXT \` / `**MID**: <mid>` antes do corpo da instrução `TEXT`, gerando automaticamente o `MID` caso ele ainda não esteja presente. Isso garante que cada nó `TEXT` tenha um identificador de máquina rastreado.

Exemplo de entrada (texto filho sem `MID` explícito):

```markdown
## Introdução

**Type**: SECTION \
**MID**: 11111111111111111111111111111111

**Statement**: Esta é uma declaração de nó TEXT, não uma declaração de nó SECTION.
```

Após uma passagem de formatação com uma gramática que declara `MID` para `TEXT`, a saída torna-se:

```markdown
## Introdução

**Type**: SECTION \
**MID**: 11111111111111111111111111111111

**Type**: TEXT \
**MID**: <auto-generated-mid>

**Statement**: Esta é uma declaração de nó TEXT, não uma declaração de nó SECTION.
```

### 1.24. SEÇÃO MID com filho TEXT — Tipo TEXT e MID presentes

- **MID:** `d6e7f8a9b0c1d2e3f4a5b6c7d8e9f0a1`
- **UID:** `MD-28`
- **Declaração:** Quando o corpo da seção começa com um bloco de prefixo `**Type**: TEXT \` / `**MID**: <value>` (separado por uma linha em branco do conteúdo seguinte), o leitor extrai o valor `MID` como o identificador de máquina do nó filho `TEXT`. O restante do texto do corpo torna-se a instrução `TEXT`.

O gravador reemite esse prefixo sempre que o elemento `TEXT` da gramática declara um campo `MID`, preservando o `MID` do `TEXT` em todas as passagens de formatação.

Exemplo:

```markdown
## Introdução

**Type**: SECTION \
**MID**: 11111111111111111111111111111111

**Type**: TEXT \
**MID**: 22222222222222222222222222222222

**Statement**: Esta é uma declaração em texto.
```

Após uma passagem de formatação, o `MID` da `SECTION` (`11111111111111111111111111111111`) é preservado no bloco de metacampos da seção e o `MID` do `TEXT` (`22222222222222222222222222222222`) é preservado no bloco de prefixo `TEXT`.

### 1.25. Estilos de metacampos

- **MID:** `0d1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a`
- **UID:** `MD-10`
- **Declaração:** O bloco de metacampos é um grupo contíguo de linhas `**Key**: value` que se inicia na primeira linha em branco após o cabeçalho e termina na próxima linha em branco. Os nomes dos campos correspondem à expressão regular `[A-Za-z0-9][A-Za-z0-9 _-]*` e são armazenados usando exatamente as letras maiúsculas e minúsculas escritas. Os valores podem, opcionalmente, ser delimitados por crases (`` ` ``).

Com uma gramática personalizada, o nome de um campo deve corresponder exatamente ao formato de maiúsculas e minúsculas declarado na gramática (por exemplo, `ALL_CAPS`, `Camel-Case` ou `Camel Case`); não há alternativa que ignore maiúsculas e minúsculas. Com a gramática padrão integrada, `**Level**:`, `**Status**:`, `**Tags**:`, `**Title**:`, `**Statement**:`, `**Rationale**:`, `**Comment**:` e `**Prefix**:` (em *Title Case*) são as formas canônicas para esses campos, enquanto `**MID**:` e `**UID**:` são mantidos como abreviações em maiúsculas.

O bloco de metacampos usa o estilo de barra invertida: cada campo, exceto o último, termina com uma barra invertida (`\`).

### 1.26. Campos de conteúdo

- **MID:** `1e2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b`
- **UID:** `MD-11`
- **Declaração:** Após o bloco de metacampos, os campos de conteúdo são escritos como linhas `**FieldName**: value`.

- Se o valor contiver apenas um parágrafo (sem linha em branco interna), o valor segue o nome do campo na mesma linha: `**FieldName**: value`.
- Se o valor contiver dois ou mais parágrafos (separados por uma linha em branco), ou se o valor começar com um elemento estrutural Markdown (lista, bloco de código, citação, tabela, etc.), o valor é separado do nome do campo por uma linha em branco: `**FieldName**:\n\nvalue`.

Textos que não começam com um cabeçalho `**Key**:` são acumulados como um campo `STATEMENT` implícito.

### 1.27. Tag LINK

- **MID:** `e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3`
- **UID:** `MD-32`
- **Declaração:** Um token `[LINK: <uid>]` pode aparecer em qualquer lugar no valor de um campo de conteúdo (por exemplo, `STATEMENT`, `RATIONALE`, `COMMENT`). Ele cria uma referência embutida rastreável ao nó ou âncora identificado por `<uid>`. O UID deve corresponder ao padrão `REGEX_UID`: `[\w]+[\w()\-\/.: ]*`.

Um token `[LINK: ...]` que aparece dentro de um trecho de código embutido (`` `[LINK: uid]` ``) ou dentro de um bloco de código delimitado é tratado como texto simples e não é resolvido como uma referência rastreável. Isso permite que a documentação descreva a própria sintaxe `LINK` sem gerar erros de resolução de UID.

Exemplo de `STATEMENT` que faz referência a outro requisito:

```markdown
## Requisito A

**UID**: REQ-1

O sistema deve fazer X. Veja também [LINK: REQ-2].
```

### 1.28. Tag de âncora (ANCHOR)

- **MID:** `f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4`
- **UID:** `MD-33`
- **Declaração:** O token `[ANCHOR: <uid>]` ou `[ANCHOR: <uid>, <title>]` insere uma âncora nomeada no valor de um campo de conteúdo. A âncora deve aparecer no início de uma linha e ocupar a linha inteira (sem nenhum outro texto na mesma linha). O UID segue o padrão `REGEX_UID`. O título opcional é um rótulo legível para humanos.

Um token `[ANCHOR: ...]` que aparece dentro de um trecho de código embutido ou de um bloco de código delimitado é tratado como texto simples e não é registrado como uma âncora nomeada.

Exemplo:

```markdown
## Seção

[ANCHOR: SEC-INTRO]
Esta seção descreve a introdução.

[ANCHOR: SEC-INTRO-ALT, Âncora alternativa da introdução]
Conteúdo adicional.
```

### 1.29. Formato de dicionário

- **MID:** `b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7`
- **UID:** `MD-22`
- **Declaração:** Os dicionários de atributos usam a notação chave-valor em negrito: cada par chave-valor é escrito como `**Key**: value`. Os valores podem, opcionalmente, ser delimitados por crases; se presentes, as crases são removidas durante a análise.

Quando um dicionário abrange vários pares chave-valor, todos os pares, exceto o último, terminam com um espaço seguido de uma barra invertida (` \`).

Quando um dicionário aparece como um item em uma lista com marcadores (como em `Relations`), as linhas de atributos de continuação devem ser recuadas em pelo menos um espaço em relação ao marcador `-` que as contém.

### 1.30. Campo de relações

- **MID:** `2f3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c`
- **UID:** `MD-12`
- **Declaração:** O campo `Relations` é um metacampo com valor de lista. Ele deve seguir imediatamente o restante do bloco de metadados, sem uma linha em branco entre eles.

Seu valor é uma lista com marcadores, na qual cada item representa uma relação. Dentro de um item, os atributos são escritos em pares `**<Key>**: <Value>`; as linhas de continuação são recuadas por dois espaços e terminam com uma barra invertida (`\`), exceto o último par.

Uma lista `Relations` deve conter pelo menos um item.

### 1.31. Relações entre pais e filhos

- **MID:** `3a4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d`
- **UID:** `MD-13`
- **Declaração:** Uma relação `Parent` ou `Child` requer `**Type**` (`Parent` ou `Child`) e uma chave obrigatória `**ID**` contendo o UID do nó relacionado.

Uma chave opcional `**Role**` especifica a função do relacionamento. Nenhuma outra chave é permitida.

### 1.32. Relações de arquivos

- **MID:** `4b5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e`
- **UID:** `MD-14`
- **Declaração:** Uma relação de arquivo requer `**Type**: File` e uma chave obrigatória `**Path**`.

As chaves opcionais são `**Lines**` (intervalo de linhas), `**Element**` (tipo de elemento da linguagem), `**ID**` (identificador do elemento) e `**Hash**` (hash do conteúdo).

`Element` e `ID` são mutuamente exclusivas com `Lines`. Nenhuma outra chave é permitida.

---

## 2. Formatação gramatical do Markdown

### 2.1. Nomeação de arquivos gramaticais

- **MID:** `5c6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f`
- **UID:** `MD-15`
- **Declaração:** Os arquivos de gramática Markdown usam a extensão de arquivo `.gra.md`.

### 2.2. Estrutura gramatical do documento

- **MID:** `6d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a`
- **UID:** `MD-16`
- **Declaração:** Um arquivo de gramática deve começar com um título H1 sem conteúdo antes dele.

O corpo do texto utiliza uma hierarquia de títulos fixa: H2 para declarações de elementos, H3 para declarações de campos e para a seção `Relations`, e H4 para declarações de relações. Outros níveis de título não são permitidos.

### 2.3. Declaração de elemento

- **MID:** `7e8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b`
- **UID:** `MD-17`
- **Declaração:** Cada elemento gramatical é declarado como `## Element: <NAME>`. Os nomes dos elementos devem ser únicos dentro do arquivo. Pelo menos um elemento é obrigatório.

Propriedades opcionais do elemento:

- `**Composite**: True|False` — indica se o elemento pode conter elementos filhos.
- `**Prefix**: <string>` — prefixo UID padrão.
- `**View style**: <string>` — dica de estilo de exibição.

### 2.4. Declaração de campo

- **MID:** `8f9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c`
- **UID:** `MD-18`
- **Declaração:** Cada campo é declarado como `### Field: <NAME>`. Os nomes dos campos devem ser únicos dentro do elemento.

- **Propriedades obrigatórias:** `**Type**: <type>` e `**Required**: True|False`.
- **Propriedade opcional:** `**Human title**: <string>`.

As propriedades dos campos são escritas como linhas simples `**Key**: value`, sem marcador de continuação.

### 2.5. Tipos de campo

- **MID:** `9a0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d`
- **UID:** `MD-19`
- **Declaração:** Tipos de campo suportados:

- `String` — texto livre.
- `Tag` — lista de tags separadas por espaço.
- `SingleChoice(<option>, ...)` — exatamente um valor de um conjunto fixo.
- `MultipleChoice(<option>, ...)` — um ou mais valores de um conjunto fixo.

`SingleChoice` e `MultipleChoice` devem declarar pelo menos uma opção.

### 2.6. Declarações de relação

- **MID:** `0b1c2d3e4f5a6b7c8d9e0f1a2b3c4d5e`
- **UID:** `MD-20`
- **Declaração:** Dentro de um elemento, `### Relations` abre a seção de relações. Cada tipo de relação permitido é declarado como `#### Relation: <TYPE>`, onde `<TYPE>` é `Parent`, `Child` ou `File`.

Uma propriedade opcional `**Role**: <role>` define o papel da relação.

Para relações `Parent` e `Child`, um parâmetro opcional `**Reverse role**: <role>` define o nome da função usada quando a relação é exibida na direção oposta (por exemplo, um pai exibindo seu filho derivado). O parâmetro `**Reverse role**` exige que `**Role**` também esteja definido. Se `**Reverse role**` for omitido, o valor de `**Role**` será exibido em ambas as direções.