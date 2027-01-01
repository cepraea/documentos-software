---
id: DOC-004
title: Diretrizes para Registro Granular de Assuntos
type: guia
status: rascunho
version: 0.1.0
system: validacao-textual
owner: "[DEFINIR: responsável pela manutenção]"
paths:
  - "arquitetura-chatgpt/analise-validacao-textual.md"
  - "arquitetura-chatgpt/files/registro-historico-mensagens.yml"
created: 2026-12-31
updated: 2026-12-31
tags:
  - docs/governanca
  - historico-conversacional
aliases: []
---

# Diretrizes para Registro Granular de Assuntos

## Escopo

Estas diretrizes definem como identificar e registrar cada unidade temática distinta de um documento de histórico. As diretrizes abrangem a marcação do documento Markdown de origem e o registro correspondente no índice YAML. As diretrizes não determinam, por si só, a execução da catalogação de documentos existentes.

## Objetivo

O responsável deve permitir que uma pessoa ou agente identifique o assunto de cada unidade temática e navegue entre a marcação no documento de origem e o registro YAML correspondente, sem ler o documento inteiro.

## Resumo Executivo

Cada unidade temática distinta deve ter um ID estável, uma identificação legível junto ao conteúdo e exatamente um registro de assunto no índice YAML. O registro deve apontar para a mensagem de origem, para a marcação no Markdown e para uma localização estrutural verificável. Exemplos, tabelas e listas permanecem associados ao assunto que desenvolvem, exceto quando apresentarem outro assunto independente.

## 1. Definições

| Termo | Definição |
| --- | --- |
| Unidade temática | Trecho contínuo que desenvolve um assunto identificável, distinto de outros assuntos no mesmo documento. |
| Marcação de assunto | Âncora estável e rótulo legível inseridos no Markdown para identificar e localizar uma unidade temática. |
| Registro de assunto | Entrada YAML que classifica uma unidade temática e aponta para sua origem. |
| Fonte | Documento Markdown que contém o texto original da unidade temática. |

## 2. Regras normativas

1. **ASS-001 — Cobertura:** QUANDO o responsável catalogar um documento **O responsável** DEVE criar um registro para cada unidade temática distinta do documento.
2. **ASS-002 — Granularidade:** QUANDO um título, subtítulo ou bloco independente tratar de um assunto distinto **O responsável** DEVE registrá-lo como unidade temática própria.
3. **ASS-003 — Agrupamento:** QUANDO uma tabela, lista, exemplo ou bloco de código desenvolver o assunto do trecho que o contém **O responsável** DEVE mantê-lo no registro desse assunto, salvo se o conteúdo introduzir um assunto independente.
4. **ASS-004 — Identidade:** QUANDO o responsável criar um registro de assunto **O responsável** DEVE atribuir um ID único no padrão `ASS-NNNN` e nunca reutilizar esse ID.
5. **ASS-005 — Marcação no Markdown:** QUANDO o responsável identificar uma unidade temática **O responsável** DEVE inserir junto ao início do trecho a âncora `<a id="assunto-ass-nnnn"></a>` e um título ou rótulo legível que nomeie o assunto.
6. **ASS-006 — Preservação:** QUANDO o responsável inserir marcações **O responsável** DEVE preservar o conteúdo original e não deve transformar uma interpretação em declaração da fonte.
7. **ASS-007 — Registro YAML:** QUANDO o responsável marcar uma unidade temática **O responsável** DEVE criar uma entrada correspondente em `topics` no índice YAML.
8. **ASS-008 — Proveniência:** QUANDO o responsável criar uma entrada em `topics` **O responsável** DEVE registrar a mensagem de origem, o caminho da fonte, a âncora e a localização estrutural do trecho.
9. **ASS-009 — Resumo:** QUANDO o responsável descrever um assunto **O responsável** DEVE resumir apenas o conteúdo sustentado pelo trecho citado e distinguir propostas, avaliações, decisões e fatos documentados.
10. **ASS-010 — Relações:** QUANDO duas unidades temáticas tiverem relação explícita **O responsável** DEVE registrar os IDs relacionados; o responsável NÃO DEVE inferir relações sem evidência.
11. **ASS-011 — Estabilidade:** QUANDO o responsável mover ou renomear uma unidade temática **O responsável** DEVE preservar seu ID e atualizar os localizadores afetados.
12. **ASS-012 — Estado incompleto:** QUANDO a fonte não permitir identificar ou classificar um assunto com segurança **O responsável** DEVE registrar `[DEFINIR: motivo]` e não deve inventar informação.

## 3. Estruturas obrigatórias

### 3.1. Marcação no Markdown

O responsável DEVE colocar a âncora imediatamente antes do título existente ou do primeiro parágrafo da unidade temática. O responsável DEVE preservar o título original quando o título já nomear o assunto.

```markdown
<a id="assunto-ass-0001"></a>
### Título original que identifica o assunto
```

QUANDO um bloco independente não possuir título que identifique o assunto O responsável DEVE adicionar um rótulo visível sem substituir o conteúdo original.

```markdown
<a id="assunto-ass-0002"></a>
**Assunto: Limitações da reciprocidade isolada**
Texto original do bloco.
```

### 3.2. Registro no índice YAML

Cada entrada em `topics` DEVE conter os campos abaixo:

```yaml
topics:
  - topic_id: ASS-0001
    title: Título que identifica o assunto
    summary: Síntese sustentada pelo trecho de origem.
    message_id: MSG-IA-0004
    source_ref:
      path: ../analise-validacao-textual.md
      anchor: assunto-ass-0001
      locator: "Seção 3.1 — Correção conceitual"
    relations: []
```

O campo `source_ref.locator` DEVE apontar para título, subtítulo ou outro marcador estrutural estável. Números de linha PODEM ser registrados como apoio, mas NÃO DEVEM ser o único localizador.

## 4. Procedimento de catalogação

1. O responsável DEVE identificar os limites de cada mensagem ou documento antes de classificar seus assuntos.
2. O responsável DEVE percorrer títulos, subtítulos e blocos sem título e separar unidades que apresentem assuntos independentes.
3. O responsável DEVE manter exemplos e evidências ligados ao assunto que explicam.
4. O responsável DEVE atribuir IDs novos sem alterar IDs já publicados.
5. O responsável DEVE inserir a marcação no Markdown e criar a entrada YAML com o mesmo ID.
6. O responsável DEVE validar a correspondência entre marcações, registros, mensagens e destinos.

## 5. Critérios de aceitação

O documento catalogado atende a estas diretrizes somente quando:

1. Cada unidade temática distinta possui uma marcação e uma entrada YAML correspondente.
2. Cada ID `ASS-NNNN` aparece exatamente uma vez em `topics` e sua âncora existe uma vez na fonte.
3. Nenhuma âncora de assunto da fonte fica sem registro YAML, e nenhum registro YAML aponta para âncora inexistente.
4. Cada registro aponta para uma mensagem existente e informa um localizador estrutural válido.
5. Cada resumo corresponde ao conteúdo indicado e distingue texto original de análise posterior.
6. Um revisor consegue localizar a unidade temática e identificar seu assunto sem ler o documento inteiro.

## 6. Limites de interpretação

As diretrizes exigem cobertura completa das unidades temáticas, não um registro separado para cada frase. O responsável DEVE criar unidades separadas quando um trecho contínuo contiver assuntos independentes. QUANDO a separação puder alterar o sentido original O responsável DEVE preservar o trecho e registrar a ambiguidade para decisão humana.
