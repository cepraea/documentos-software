# Arquitetura do ambiente de Desenvolvimento

Este documento registra as decisões e trata da criação da arquitetura de ambiente de desenvolvimento em que Codex e Claude Code consomem o contexto mínimo e suficiente.

> O Contexto Frugal é definido como o contexto mínimo, porém suficiente, para a execução das tarefas.

Entregar para a inteligência artificial apenas as informações estritamente necessárias para realizar uma tarefa com precisão, eliminando ruídos e excessos.
Esse conceito equilibra duas forças opostas:

- Mínimo (Frugalidade): Corta textos irrelevantes, históricos longos, arquivos inteiros quando apenas uma função importa ou regras que não se aplicam à tarefa atual. Isso reduz o consumo de tokens, diminui o tempo de resposta e evita que a IA se distraia ou sofra com a perda de foco no meio de textos muito longos.
- Suficiente (Completude): Garante que nenhum dado crítico fique de fora. A IA ainda recebe todas as restrições, formatos de saída, dependências e critérios de aceite necessários para acertar de primeira, sem precisar adivinhar ou alucinar o que falto

Essa definição exige demonstrar quatro propriedades independentes:

**Necessidade**: Cada informação fornecida possui uma finalidade demonstrável?
**Suficiência**: O conjunto de informações permite alcançar integralmente o resultado pretendido?
**Minimalidade**: Existe um conjunto menor capaz de produzir o mesmo resultado?
**Eficácia**: A estratégia proporciona benefícios mensuráveis nas condições reais de utilização?

[A pesquisa](/contexto-ia/contexto-frugal.md) foi realizada com objetivo de identificar como os agentes buscam e recuperam informações.
[Identificação das ferramentas utilizadas e dos comandos executados pelos agentes.](/contexto-ia/contexto-frugal.md#inventário-completo-e-categorizado-de-ferramentas-apis-e-comandos-a08a17)
[A pesquisa responde quais ferramentas e comandos são utilizados para buscar informações.](/contexto-ia/contexto-frugal.md#mapeamento-de-ferramentas-apis-extensões-e-protocolo-de-validação-no-vs-code-a01a19)

A pesquisa apresenta o seguinte mapeamento.

| Finalidade | Codex | Claude Code |
| --- | --- | --- |
| Buscar arquivos | `exec_command`, `rg --files`, `find`, `fd` | `Glob`, `Bash`, `find` |
| Buscar conteúdo | `rg`, `git grep` | `Grep`, `Bash`, `grep` |
| Ler arquivos | `cat`, `head`, `tail`, `sed` | `Read` |
| Ler trechos específicos | `sed -n`, `nl -ba`, `head`, `tail` | `Read` com delimitação de trechos |
| Recuperar instruções | `AGENTS.md`, `AGENTS.override.md` | `CLAUDE.md`, `.claude/rules/` |
| Recuperar conhecimento especializado | `SKILL.md` | `SKILL.md`, `Explore` |

Essas informações estão presentes no [inventário e na estratégia de leitura](/contexto-ia/contexto-frugal.md#estratégia-funcional-de-leitura-em-etapas-a37a38) apresentados pela pesquisa.  

## 3. Padrão de Metadados YAML e Templates Técnicos

### Esquema YAML Base e Vocabulário Controlado

```yaml
---
id: DOC-001
title: Título Técnico do Documento
type: adr # opcoes: adr | arquitetura | api | runbook | requisito | guia
status: rascunho # opcoes: rascunho | em-revisao | aprovado | obsoleto
version: 1.0.0
system: nome-do-sistema
owner: "@seu-usuario"
created_at: 2026-12-26
updated_at: 2026-12-26
updated_by:
scope:
objective:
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

## Registros das Decisões Arquiteturiais

````markdown
---
id: "ADR-00X"
title: "Adoção de Contexto Frugal na Operação de Agentes de Código via Chat (VS Code)"
status: "Accepted"
date: 2026-12-28
tags:
  - architecture
  - ai-governance
  - frugal-context
  - claude-code
  - codex
---

# ADR-00X: Adoção de Contexto Frugal na Operação de Agentes de Código via Chat (VS Code)

## 1. Contexto e Problema
O desenvolvimento assistido por IA neste repositório é realizado exclusivamente por meio das extensões gráficas oficiais (**Claude Code** e **OpenAI Codex**) no painel lateral de Chat do VS Code.

Nesse modo de operação interativo, o envio indiscriminado de arquivos inteiros, histórico de chat acumulado ou árvores de diretórios amplas gera três problemas arquiteturais:
1. **Degradação de atenção (Lost in the Middle):** O excesso de código ou documentação não relacionada dilui o foco dos modelos e aumenta o risco de alterações colaterais indevidas.
2. **Estouro e poluição de janela de contexto:** Sessões contínuas no painel lateral acumulam estados obsoletos que reduzem a precisão das respostas subsequentes.
3. **Aumento de latência e consumo de cota:** Payloads extensos tornam o ciclo de interação mais lento e consomem limites de uso sem ganho proporcional de qualidade.

## 2. Decisão

Estabelecer o **Contexto Frugal** — definido como o contexto *mínimo, porém suficiente*, para a execução de cada tarefa — como padrão obrigatório para a composição de prompts e anexos nas extensões **Claude Code** e **OpenAI Codex** no VS Code.

Toda interação de engenharia (especificação, implementação, refatoração ou correção) deve satisfazer as quatro propriedades independentes de validação: **Necessidade**, **Suficiência**, **Minimalidade** e **Eficácia**.

Vínculo Direto (`Origem → Destino`) Vínculo Inverso (`Destino ← Origem`) Uso Principal na Cadeia Lógica 

`origina`
`originado_por` `NEC → REQ`, `NEC → ACA`, `PRB → REQ` 
`expoe`
`exposto_por` `EVI → PRB`, `ACA → PRB`, `VER → PRB` 
`motiva`
`motivado_por` `MOT / PRB / NEC → DEC / ACA` 
`fundamenta` `fundamentado_por` `EVI / JUS / ARQ → DEC / CON / INT` 
`especifica` `especificado_por` `REQ / ARQ → CAC / IMP` 
`determina` `determinado_por` `DEC / ARQ → IMP / ACA / REQ`
`implementa` `implementado_por` `IMP → REQ / ARQ / DEC`
`verifica` `verificado_por` `VER → IMP / REQ / CAC`
`valida` `validado_por` `VAL → NEC / CAC / DEC`
`produz` `produzido_por` `ACA → IMP / EVI / CON / ARQ`
`substitui` `substituido_por` `DEC / IMP / ARQ`
`depende_de` `condiciona` Dependências técnicas/lógicas não lineares 
`contradiz` `contradito_por` Conflitos entre fontes (ex.: `NB-AUTODEV` vs. `NB-ARQ`) 
`registra_lacuna` `lacuna_em` Qualquer registro → `LAC-NNN` 


## Critérios de Conformidade (As Quatro Propriedades)

| Propriedade | Regra Operacional no VS Code (Chat) | Critério de Verificação |
| :--- | :--- | :--- |
| **Necessidade** | Cada arquivo (`@file`), trecho selecionado ou documento anexado ao painel deve ter vínculo causal direto com a tarefa atual. | A remoção isolada de qualquer anexo impede o agente de cumprir o objetivo ou degrada a solução. |
| **Suficiência** | O prompt e os anexos devem conter todas as interfaces, tipos, regras de negócio e critérios de aceite necessários, sem depender de suposições sobre arquivos não anexados. | O agente entrega o código ou artefato completo na primeira resposta (*pass@1*) sem alucinar assinaturas ou dependências. |
| **Minimalidade** | Deve-se priorizar seleções específicas de linhas, contratos/interfaces e metadados estruturados (YAML/JSON) em vez de arquivos integrais ou prosa extensa. | Não existe subconjunto menor de arquivos/trechos capaz de produzir o mesmo resultado válido. |
| **Eficácia** | A curadoria manual do contexto deve superar o uso de busca ampla automática (`@workspace` / varredura total) em tempo e precisão. | Menor tempo de resposta no chat, zero edições fora de escopo e maior taxa de aceite direto das sugestões. |

## 4. Diretrizes Práticas de Execução
Para garantir a conformidade com esta ADR no uso diário das extensões gráficas:

* **Isolamento de Sessão:** Iniciar uma **nova conversa** no painel do Claude Code ou Codex sempre que houver mudança de escopo ou tarefa, evitando carregar histórico residual.
* **Anexação Cirúrgica:** Utilizar referências explícitas apenas aos arquivos-alvo e suas dependências imediatas, evitando comandos genéricos de varredura global quando o escopo for conhecido.
* **Seleção por Trecho:** Para arquivos extensos, selecionar apenas o bloco de código relevante no editor antes de acionar o painel de chat, em vez de anexar o arquivo inteiro.
* **Contexto Estruturado:** Fornecer especificações e restrições em formato conciso (listas objetivas, frontmatter YAML ou assinaturas de tipo) para maximizar a densidade semântica.

## 5. Consequências

### Positivas
* **Previsibilidade:** Redução drástica de modificações não solicitadas em arquivos adjacentes.
* **Velocidade:** Respostas mais rápidas nas interfaces de chat do VS Code e menor consumo da cota da assinatura.
* **Rastreabilidade:** Clareza exata sobre quais artefatos governam cada decisão gerada pelo agente.

### Negativas / Trade-offs
* **Custo cognitivo inicial:** Exige que o desenvolvedor identifique e selecione manualmente os artefatos mínimos antes de enviar o prompt.
* **Risco de sub-contexto:** Uma filtragem excessivamente agressiva pode violar a propriedade de *Suficiência*, exigindo uma segunda iteração para complementar interfaces faltantes.
````

- Jira para ser o coordenador central.
- O agente DEVE receber simultaneamente:
   - O conhecimento mínimo necessário.
   - As informações suficientes para executar corretamente a tarefa.
   - As permissões estritamente necessárias.
   - Os critérios de conclusão previamente definidos.
- O resultado produzido precisa ser submetido a verificação independente, rastreabilidade e decisão humana.


