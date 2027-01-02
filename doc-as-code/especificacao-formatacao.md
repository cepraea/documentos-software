# Especificação de formatação

Esta especificação define o comportamento do formatador de texto do StrictDoc para conteúdo Markdown e reStructuredText (RST). O formatador ajusta linhas longas a uma largura máxima configurável, preservando a estrutura e a semântica do documento.

O formatador é implementado em dois módulos separados: `strictdoc/formats/rst/formatter.py`, para conteúdo RST em nós SDoc `TEXT`, e `strictdoc/formats/markdown/formatter.py`, para conteúdo Markdown em nós SDoc `TEXT` e em arquivos `.md` independentes.

---

## 1. Comportamento geral

### 1.1. Largura da linha

- **MID:** `f1e2d3c4b5a6f7e8d9c0b1a2f3e4d5c6`
- **UID:** `FMT-1`
- **Declaração:** O formatador ajusta as linhas de texto a uma largura máxima configurável. A largura mínima aceitável é de 80 caracteres.

### 1.2. Quebra de linha em prosa

- **MID:** `a2b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7`
- **UID:** `FMT-2`
- **Declaração:** O formatador quebra parágrafos de prosa simples de forma que nenhuma linha de saída exceda a largura de linha configurada. Os limites dos parágrafos (duas ou mais linhas em branco consecutivas) são preservados. O formatador não divide palavras individuais.

### 1.3. Linhas em branco

- **MID:** `b3c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8`
- **UID:** `FMT-3`
- **Declaração:** O formatador preserva as linhas em branco que separam parágrafos ou itens de lista. Nenhuma linha em branco é adicionada ou removida durante a formatação.

### 1.4. Idempotência

- **MID:** `c4d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9`
- **UID:** `FMT-4`
- **Declaração:** Formatar um documento já formatado produz resultados idênticos. Executar o formatador duas vezes na mesma entrada produz o mesmo resultado que executá-lo uma vez.

### 1.5. Nenhuma alteração semântica

- **MID:** `d5e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0`
- **UID:** `FMT-5`
- **Declaração:** O formatador não altera o conteúdo semântico do documento. Ele apenas modifica as posições das quebras de linha dentro do texto que pode ser quebrado em várias linhas.

### 1.6. Blocos que não devem ser reformatados

- **MID:** `e6f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1`
- **UID:** `FMT-6`
- **Declaração:** O formatador preserva os seguintes tipos de bloco inalterados, independentemente do comprimento da linha:

- Blocos de código delimitados (Markdown `` ``` `` ou `~~~`, e formatos RST análogos).
- Blocos recuados (qualquer espaço em branco inicial sinaliza código, continuação ou citação em bloco e permanece intacto).
- Diretivas reStructuredText (`.. name::`).
- Blocos literais reStructuredText introduzidos por `::`.
- Listas de campos reStructuredText (`:field: value`).
- Tabelas (tabelas Markdown com barras verticais e tabelas RST simples ou em grade).
- Citações em bloco (`>`).

### 1.7. Links embutidos como tokens atômicos

- **MID:** `f7a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2`
- **UID:** `FMT-7`
- **Declaração:** O formatador trata links embutidos como tokens atômicos que nunca são quebrados entre linhas:

- Links embutidos em Markdown: `[text](url)`
- Hiperlinks reStructuredText: `` `text <url>`_ `` e `` `text <url>`__ ``

Se um token atômico fizer com que a linha atual exceda a largura configurada, o token inteiro será movido para a próxima linha como uma única unidade.

O formatador pode permitir que um único token atômico exceda a largura configurada quando não houver nenhuma posição de quebra de linha válida dentro do token.

---

## 2. Formatação Markdown

### 2.1. Marcadores de lista Markdown

- **MID:** `08b9c0d1e2f3a4b5c6d7e8f9a0b1c2d3`
- **UID:** `FMT-MD-1`
- **Declaração:** O formatador reconhece e preserva os seguintes marcadores de lista Markdown não ordenados: `-`, `*`, `+`. Os seguintes marcadores de lista ordenados também são reconhecidos: estilos baseados em dígitos, como `1.`, `2.`, `1)`.

Os marcadores de lista de tarefas (`- [ ]`, `- [x]`, `- [X]`) também são reconhecidos e preservados.

### 2.2. Recuo de continuação de lista Markdown

- **MID:** `19c0d1e2f3a4b5c6d7e8f9a0b1c2d3e4`
- **UID:** `FMT-MD-2`
- **Declaração:** Quando um item de lista Markdown é quebrado em várias linhas, as linhas de continuação são recuadas para se alinharem com o conteúdo do item da lista, e não com o marcador da lista.

Exemplo:

```markdown
- Este é um item de lista longo que
  passa para a linha seguinte.
```

O recuo de continuação é igual à largura total do espaço em branco inicial mais o marcador (incluindo o espaço à direita). Para um marcador `-`, o recuo é de 2 espaços; para um marcador `1.`, é de 3 espaços; para um marcador de tarefa `- [ ]`, é de 6 espaços.

### 2.3. Blocos preservados do Markdown

- **MID:** `2ad1e2f3a4b5c6d7e8f9a0b1c2d3e4f5`
- **UID:** `FMT-MD-3`
- **Declaração:** O formatador não reformata as seguintes construções Markdown:

- Cabeçalhos ATX (linhas que começam com um a seis caracteres `#`).
- Blocos de código delimitados (conteúdo entre linhas delimitadoras `` ``` `` ou `~~~`).
- Blocos de código recuados (4 ou mais espaços iniciais).
- Citações em bloco (linhas que começam com `>`).
- Linhas de tabela com pipes (`|`) e linhas separadoras de coluna.
- Quebras temáticas (`---`, `===`, `***`).

---

## 3. Formatação reStructuredText

### 3.1. Marcadores de lista RST

- **MID:** `3be2f3a4b5c6d7e8f9a0b1c2d3e4f5a6`
- **UID:** `FMT-RST-1`
- **Declaração:** O formatador reconhece e preserva os seguintes marcadores de lista RST:

- **Não ordenados:** `-`, `*`, `+`.
- **Enumerados:** numerais arábicos (`1.`, `2.`), letras maiúsculas e minúsculas (`A.`, `a.`), numerais romanos maiúsculos e minúsculos (`I.`, `i.`) e autonumeração (`#.`). Os sufixos ponto (`.`) e parêntese direito (`)`) são reconhecidos.

### 3.2. Recuo de continuação da lista RST

- **MID:** `4cf3a4b5c6d7e8f9a0b1c2d3e4f5a6b7`
- **UID:** `FMT-RST-2`
- **Declaração:** Quando um item de lista RST é quebrado em várias linhas, as linhas de continuação são recuadas para se alinharem com o conteúdo do item da lista, e não com o marcador da lista.

Exemplo:

```rst
- Este é um item de lista longo que
  passa para a linha seguinte.

1. Um item numerado que passa para
   a linha seguinte.
```

O recuo de continuação é igual à largura total do espaço em branco inicial mais o marcador (incluindo o espaço à direita).

### 3.3. Blocos preservados do RST

- **MID:** `5da4b5c6d7e8f9a0b1c2d3e4f5a6b7c8`
- **UID:** `FMT-RST-3`
- **Declaração:** O formatador não reformata as seguintes construções RST:

- Qualquer linha com espaço em branco inicial (código indentado, linhas de continuação ou conteúdo aninhado).
- Diretivas RST (linhas que começam com `.. `).
- Marcadores de bloco literal RST (`::` isolados ou no final da linha).
- Listas de campos RST (linhas que começam com `:letter`).
- Células de tabela RST (`|`) e bordas de tabela (`+---`, `+===`).
- Citações em bloco (`>`).

---

## 4. Regras específicas do StrictDoc

### 4.1. Palavra-chave LINK como token atômico

- **MID:** `6eb5c6d7e8f9a0b1c2d3e4f5a6b7c8d9`
- **UID:** `FMT-SD-1`
- **Declaração:** O formatador trata `[LINK: uid]` como um token atômico. O espaço entre os dois pontos e o UID não é uma posição válida para quebra de linha. Se a palavra-chave fizer com que a linha atual exceda a largura configurada, toda a expressão `[LINK: uid]` será movida para a próxima linha como uma única unidade.

### 4.2. Palavra-chave ANCHOR como token atômico

- **MID:** `7fc6d7e8f9a0b1c2d3e4f5a6b7c8d9e0`
- **UID:** `FMT-SD-2`
- **Declaração:** O formatador trata `[ANCHOR: uid]` como um token atômico, aplicando as mesmas regras de quebra de linha definidas em `FMT-SD-1`.

### 4.3. Link como primeiro conteúdo de um item de lista

- **MID:** `80d7e8f9a0b1c2d3e4f5a6b7c8d9e0f1`
- **UID:** `FMT-SD-3`
- **Declaração:** Se um link embutido ou uma palavra-chave de referência cruzada do StrictDoc (`[LINK: uid]` ou `[ANCHOR: uid]`) for o primeiro conteúdo de um item de lista — imediatamente após o marcador da lista, sem nenhum texto precedente — o formatador mantém o token na mesma linha do marcador da lista, mesmo que a linha resultante exceda a largura configurada.

Esta regra aplica-se tanto a itens de lista em Markdown quanto em RST e tem precedência sobre `FMT-7`.

Exemplo (RST):

```rst
- `Texto do link muito longo [https://example.com/a/very/long/path/to/a/resource](https://example.com/a/very/long/path/to/a/resource)`_
  seguido de mais prosa na linha de continuação.
```