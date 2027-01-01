---
id: ARQ-CMS-010
title: "Contrato técnico do seletor"
type: arquitetura
status: rascunho
version: "0.1.0"
system: ambiente-desenvolvimento
owner: "a-definir"
created: 2026-12-28
updated: 2026-12-28
tags:
  - docs/arquitetura
  - contexto-minimo
aliases: []
---

# Contrato técnico do seletor

O seletor trabalha fora da conversa. Ele pode consultar o índice completo do projeto permitido sem enviar esse índice ao modelo. A pesquisa textual serve para descobrir candidatos. A decisão de inclusão segue vínculos verificáveis.

## Componentes propostos

| Componente | Entrada e resultado |
| --- | --- |
| Cadastro local | Recebe sistema, raízes reais, regras universais, testes e limites de acesso. Recusa nomes ambíguos, sobreposição de raízes e caminhos fora da área cadastrada. |
| Indexador | Lê Markdown do projeto e gera índice SQLite local e reconstruível. Registra IDs, versões, seções, vínculos diretos e inversos, caminhos e resumos. Não segue links simbólicos. |
| Seletor | Cruza a ficha com o índice, verifica aprovação e consulta novamente as fontes selecionadas. Gera o manifesto privado e uma lista reduzida para a tarefa. |
| Preparador | Materializa os trechos e as cópias a partir das versões fixadas. Prepara primeiro em pasta temporária. Publica apenas quando o conjunto inteiro for válido. |
| Verificador | Compara as alterações e os testes com os critérios fixados. Grava um registro por execução e por tentativa. O agente não escreve nesses registros. |

## Regras de interpretação

- **Índice.** Processar mudanças por conteúdo. Reconciliar inclusões, renomeações e exclusões antes de cada tarefa. Diante de divergência, reconstruir a parte afetada. Nunca tratar uma busca incompleta como ausência de regras.
- **Metadados.** Usar leitor YAML seguro, sem tipos executáveis, e rejeitar chaves duplicadas. Validar o esquema, datas, estado e identidade. Notas sem `paths` só entram por ID, vínculo explícito ou lista universal do sistema.
- **Caminhos.** Relativos à raiz do código. Usar `/` e distinguir maiúsculas de minúsculas. Na convenção do seletor, `*` cobre um segmento e `**` cobre zero ou mais diretórios. Rejeitar caminhos absolutos, `..` e padrões não suportados. O acesso final usa caminhos concretos.
- **Seções.** Reconhecer títulos Markdown reais fora de blocos de exemplo. Uma seção termina no próximo título do mesmo nível ou superior. Para `ID#SECAO`, exigir um cabeçalho com esse código exato no início. Incluir definições e exceções obrigatórias via vínculos. Se a unidade não for separável, oferecer a nota pertinente inteira e registrar a razão.
- **Orçamento.** Medir bytes por trecho e limitar as saídas de pesquisa por tarefa. Se o limite impedir a inclusão de uma obrigação, dividir a tarefa por critérios verificáveis ou pedir ampliação. Nunca cortar uma regra silenciosamente.

> **Limite semântico.** Um índice detecta chaves, versões e vínculos. Incompatibilidades de significado exigem teste, revisão do responsável ou ambos. Uma nota não classificada que possa mudar o aceite precisa de triagem antes da edição.

## Para revisão

Quais dados derivados podem ser descartados e reconstruídos sem perder a fonte?

- [Decisões relacionadas](14-decisoes.md) · D02 e D08
- [Verificação](11-testes.md) · T02 a T06

## Navegação

- [Visão geral](01-visao-geral.md)
- [03 · Como uma nota se torna elegível](03-notas-e-aprovacao.md)
- [05 · Como selecionar e quando parar](05-selecao-de-contexto.md)
