# Relatório de Seleção de Banco de Dados de Grafos — Escalonamento em Grande Escala do `ANMS` (`ANGS`)

> **Fonte factual primária (SSOT):** os atributos detalhados de versões, licenças, recursos vetoriais, integrações de IA e fontes web dos 10 bancos avaliados residem na [Análise Comparativa de Bancos de Dados de Grafos 2024–2026](graph-database-comparative-analysis-2024-2026.md). Este relatório concentra-se na avaliação de aderência ao `ANMS`/`ANGS`, no alinhamento do schema de grafo, na camada de abstração `MCP` e nas recomendações de curto e médio prazo.
>
> **Referência arquitetural:** o modelo conceitual de grafo e as regras de direção seguem o [Ensaio `ANGS`](../angs-essay.md) e as [Regras de Gestão Documental](../../process-rules/full-auto-dev-document-rules.md).

---

## 1. Objetivo da Decisão

Ao escalar o `ANMS` (*AI-Native Minimal Spec*) para projetos de grande porte sob o modelo `ANGS` (*AI-Native Graph Spec*), seleciona-se o banco de dados de grafos mais adequado para armazenar a estrutura da especificação e permitir que o agente organizador (*organizer agent*) extraia apenas o subgrafo mínimo necessário para cada subagente.

### Eixos de Avaliação

| # | Eixo de Avaliação | Peso | Justificativa |
| --- | --- | --- | --- |
| 1 | Integração com IA/LLM | Máxima importância | Base para que agentes consultem e operem sobre a estrutura da especificação |
| 2 | Suporte a busca vetorial | Importante | Uso combinado com busca por similaridade semântica (`RAG`) |
| 3 | Precisão de geração de consultas por LLMs | Importante | Viabilidade prática de `Text-to-Query` quando não encapsulado por `MCP` |
| 4 | Operação embarcada / leve | Importante | Facilidade de adoção por equipe de desenvolvimento sem infraestrutura pesada |
| 5 | Suporte multimodelo | Médio | Gestão integrada de documentos, chave-valor (`KV`) e grafos |
| 6 | Licença e continuidade do projeto | Médio | Restrições comerciais (`AGPL`/`BSL`/`SSPL`) e saúde de manutenção |
| 7 | Escalabilidade | Baixo a médio | A gestão de especificações opera na casa de milhares a dezenas de milhares de nós |

---

## 2. Avaliação dos 10 Bancos de Dados sob a Ótica do `ANMS`/`ANGS`

### 2.1 Matriz de Aderência (Reconciliada com o SSOT Factual)

Consulte a [Análise Comparativa de Bancos de Dados de Grafos](graph-database-comparative-analysis-2024-2026.md) para detalhes completos de versão e fontes.

| DB | Licença | Linguagem de Consulta | Busca Vetorial | Multimodelo | Embarcável | IA / `GraphRAG` | Aderência ao `ANMS`/`ANGS` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Neo4j** | Community: `AGPLv3`<br/>Enterprise: Comercial | `Cypher 25` (`GQL` em andamento) | Nativa (`VECTOR` 1ª classe) | Grafo + vetor | Não | `ai.*`, GenAI Plugin, GraphRAG | Referência em `Text-to-Cypher`, mas superdimensionado para projetos pequenos/médios |
| **Amazon Neptune** | Proprietária (AWS) | `openCypher` / `Gremlin` / `SPARQL` | Nativa (Neptune Analytics) | Propriedades + `RDF` | Não | Bedrock, Flexible GraphRAG | Adequado apenas a organizações já padronizadas em AWS; alto *vendor lock-in* |
| **ArangoDB** | `BSL 1.1` (v3.12+; limite 100 GB Community) | `AQL` | Nativa (`FAISS`) | Documento + Grafo + KV + Vetor + FTS | Não | `HybridGraphRAG`, Arango AI Suite | Forte consolidação multimodelo para médio prazo; menor maturidade de `Text-to-AQL` |
| **Apache AGE** | `Apache 2.0` | `openCypher` + SQL | Via `pgvector` (separado) | Grafo + Relacional (PostgreSQL) | Não | Via ecossistema PostgreSQL (`pgai`) | Excelente custo-benefício quando já existe infraestrutura PostgreSQL |
| **Memgraph** | `BSL 1.1` / `MEL` | `openCypher` | Nativa (otimizada na v3.3) | Especializado em grafos | Não | `AI Graph Toolkit`, `MCP Server`, `LangChain` | Rápido em memória com `MCP` nativo; limitado à RAM e sem sharding de escrita |
| **NebulaGraph** | `Apache 2.0` (OSS) / Comercial (Enterprise) | `nGQL` / `GQL` (Enterprise) | Nativa (Enterprise v5.1+) | Especializado em grafos | Não | `MCP Server`, `LangChain` | Arquitetura distribuída excessiva para volume de especificações; `GQL`/vetores restritos ao Enterprise |
| **SurrealDB** | `BSL 1.1` (+ Additional Use Grant → `Apache 2.0`) | `SurrealQL` | Nativa (v3.0) | Documento + Grafo + KV + Vetor + TS | Modo embarcado disponível | `Context Graphs` para memória de agentes | Principal candidato unificado (embarcado + multimodelo + Rust); risco de maturidade em `SurrealQL` |
| **Kuzu** | `MIT` | `Cypher` (`openCypher`) | Embutida | Grafo + vetor + FTS | Exclusivamente embarcado | Via bindings (Python/Node/Rust/Go/Java) | Melhor encaixe técnico para PoC local, porém **risco crítico de arquivamento no GitHub** (monitorar fork `RyuGraph`) |
| **FalkorDB** | `SSPLv1` (SDK em `MIT`) | `Cypher` (`openCypher` completo) | Nativa | Grafo (módulo Redis) | Não | `GraphRAG-SDK`, `LangChain` | Baixa latência com cobertura completa de `Cypher` e SDK `GraphRAG`; restrição de `SSPLv1` |
| **TigerGraph** | Proprietária (300 GB Community, sem benchmarks) | `GSQL` / `openCypher` / `GQL` | Nativa (`TigerVector`) | Grafo + vetor | Não | `Agentic AI`, busca híbrida | Altíssimo poder analítico e amplo suporte a linguagens, mas proprietário e excessivo para PoC |

### 2.2 Avaliação Detalhada dos 10 Bancos de Dados

#### 1. Neo4j — Padrão da Indústria e Maior Ecossistema

- **Pontos fortes:** ecossistema `Cypher` mais maduro; maior base de treinamento para `Text-to-Cypher`; suporte nativo a vetores (`VECTOR` de primeira classe), namespace `ai.*` e `Neo4j GenAI Plugin`.
- **Pontos fracos:** edição Community sob `AGPLv3` (sem clustering nem backup online); exige servidor dedicado; custo elevado na edição Enterprise.
- **Adequação ao `ANMS`/`ANGS`:** melhor escolha para ambientes corporativos já padronizados em Neo4j, porém pesado demais para equipes pequenas.

#### 2. Amazon Neptune / Neptune Analytics — Gerenciado em Nuvem AWS

- **Pontos fortes:** operação totalmente gerenciada com `openCypher`, integração nativa com Amazon Bedrock, suporte a `Flexible GraphRAG` e busca vetorial nativa no `Neptune Analytics`.
- **Pontos fracos:** *vendor lock-in* total na AWS; separação de APIs entre `Neptune Database` e `Neptune Analytics`; limite de um índice vetorial por grafo no Analytics; impossibilidade de uso local/offline no repositório Git.
- **Adequação ao `ANMS`/`ANGS`:** viável apenas em pipelines corporativos 100% AWS; inadequado para PoCs locais ou desenvolvimento offline.

#### 3. ArangoDB — Poder de Integração Multimodelo

- **Pontos fortes:** unifica documentos (fragmentos de especificação), grafos (dependências `STFB`), chave-valor e vetores (`FAISS`) em um único motor; `HybridGraphRAG` combina vetor, grafo e texto completo em uma única consulta `AQL`.
- **Pontos fracos:** `AQL` tem menos dados de treinamento para LLMs do que `Cypher`; mudança para `BSL 1.1` com limite de 100 GB na Community Edition.
- **Adequação ao `ANMS`/`ANGS`:** forte opção de médio prazo para equipes médias que desejam consolidar busca semântica, documentos e grafo sem manter múltiplos bancos.

#### 4. Apache AGE — Convivência com PostgreSQL

- **Pontos fortes:** licença permissiva `Apache 2.0`; adiciona `openCypher` sobre infraestrutura PostgreSQL existente; combina SQL e Cypher na mesma consulta e convive com `pgvector` na mesma instância.
- **Pontos fracos:** desempenho de travessia inferior a bancos nativos de grafos devido ao armazenamento orientado a linhas; sem integração nativa com `pgvector` (proposta em aberto na issue #1121); exige construção própria da camada `GraphRAG`.
- **Adequação ao `ANMS`/`ANGS`:** custo adicional de infraestrutura próximo de zero para projetos cujo stack já usa PostgreSQL (padrão do template `CLAUDE.md`).

#### 5. Memgraph — Velocidade *In-Memory* e `MCP` Nativo

- **Pontos fortes:** execução em memória com baixa latência; `openCypher` com protocolo `Bolt`; índices vetoriais nativos otimizados na v3.3; `AI Graph Toolkit` e servidor `MCP` oficial alinhado à arquitetura de agentes.
- **Pontos fracos:** limitado à memória RAM disponível; sem sharding horizontal de escrita; licença `BSL 1.1` / `MEL`.
- **Adequação ao `ANMS`/`ANGS`:** o volume de especificações (milhares de nós) cabe facilmente em RAM e o suporte nativo a `MCP` reduz o esforço de integração, sendo boa alternativa intermediária de servidor leve.

#### 6. NebulaGraph — Escala Distribuída e Adoção Pioneira de `GQL`

- **Pontos fortes:** arquitetura *shared-nothing* para trilhões de arestas; edição OSS sob `Apache 2.0`; servidor `MCP` disponível; Enterprise v5.0+ oferece suporte pioneiro a `ISO GQL` e busca híbrida grafo + vetor + texto completo.
- **Pontos fracos:** `GQL` e busca vetorial são exclusivos da edição Enterprise; edição OSS usa `nGQL` (incompatível com `Cypher`); infraestrutura distribuída superdimensionada para gestão de especificações.
- **Adequação ao `ANMS`/`ANGS`:** baixa aderência para PoC e médio porte; só se justifica em cenários corporativos de portfólio massivo com exigência formal de `ISO GQL`.

#### 7. SurrealDB — Multimodelo Embarcado e Distribuído de Nova Geração

- **Pontos fortes:** escrito em Rust; opera tanto em modo embarcado (local) quanto distribuído; unifica documento, grafo, KV e vetores em `SurrealQL`; v3.0 (`GA`) traz `Context Graphs` voltados à memória de agentes; licença `BSL 1.1` com *Additional Use Grant* (converte para `Apache 2.0` após 4 anos).
- **Pontos fracos:** ecossistema ainda jovem (v3.0 é o primeiro release `GA`); `SurrealQL` é proprietária com menos benchmarks de geração por LLMs do que `Cypher`.
- **Adequação ao `ANMS`/`ANGS`:** melhor equilíbrio entre facilidade de adoção local (modo embarcado), consolidação multimodelo e manutenção ativa, especialmente quando encapsulado por uma camada `MCP` que elimina a dependência de geração direta de `SurrealQL` pelo LLM.

#### 8. Kuzu — Banco Embarcado Compatível com `Cypher` (Com Alerta de Manutenção)

- **Pontos fortes:** licença `MIT`; processo embarcado sem servidor (coexiste no repositório Git); armazenamento colunar validado até `LDBC-SF100`; compatível com `openCypher` e dotado de índices vetoriais e busca *full-text* embutidos.
- **Pontos fracos:** sem modo distribuído; **o repositório oficial no GitHub foi arquivado em 10 de outubro de 2025**, tornando incerta a manutenção de longo prazo (surgiu o fork comunitário `RyuGraph`).
- **Adequação ao `ANMS`/`ANGS`:** tecnicamente excelente em formato e sintaxe (`openCypher` + embarcado), mas **não deve ser adotado sem verificação prévia da continuidade do projeto ou validação do fork `RyuGraph`**.

#### 9. FalkorDB — Baixa Latência e `GraphRAG` em Redis

- **Pontos fortes:** sucessor do RedisGraph; travessias ultrarrápidas via `GraphBLAS` em C (sem JVM); cobertura completa de `openCypher` documentada; `GraphRAG-SDK` sob licença `MIT` e suporte a consultas híbridas grafo + vetor.
- **Pontos fracos:** núcleo sob `SSPLv1` (não reconhecida como open source pela OSI); dependência da infraestrutura Redis; comunidade menor que Neo4j.
- **Adequação ao `ANMS`/`ANGS`:** opção atraente para equipes já usuárias de Redis que priorizam `GraphRAG` pronto para uso, observando restrições jurídicas da `SSPLv1`.

#### 10. TigerGraph — Análise `MPP` e Amplo Suporte a Linguagens

- **Pontos fortes:** arquitetura `MPP` de altíssima escala (`Savanna`); suporta `GSQL`, `openCypher` e `ISO GQL`; busca vetorial nativa (`TigerVector`) integrada ao `GSQL` e foco em *Agentic AI*.
- **Pontos fracos:** código-fonte proprietário; Community Edition limitada a 300 GB e com proibição contratual de benchmarks; curva de aprendizado íngreme de `GSQL`; custo Enterprise elevado.
- **Adequação ao `ANMS`/`ANGS`:** superdimensionado para PoC e equipes pequenas; restrito a grandes corporações que já possuem licenciamento TigerGraph.

---

## 3. Tendências da Norma `GQL` (`ISO/IEC 39075:2024`)

Publicada em abril de 2024 como `ISO/IEC 39075:2024`, a `GQL` visa unificar consultas em bancos de grafos de forma análoga ao SQL nos bancos relacionais (detalhes na [Análise Comparativa](graph-database-comparative-analysis-2024-2026.md)).

| Aspecto | Situação (Início de 2026) | Impacto na Decisão `ANMS`/`ANGS` |
| --- | --- | --- |
| Adoção em bancos | Suporte nativo em NebulaGraph Enterprise v5+ e TigerGraph; em andamento no Neo4j | Ainda incipiente na maioria dos bancos leves/embarcados |
| Precisão por LLMs | `Text2GQL-Bench` (2026) confirma menor maturidade frente a `Text-to-Cypher` | Não adotar `GQL` como requisito bloqueante no curto prazo |
| Estratégia recomendada | Abstrair consultas na camada `MCP` / `GraphRepository` (`DIP`) | Permite migrar para `GQL` no futuro sem alterar prompts dos agentes |

---

## 4. Geração de Consultas por LLMs e Estratégia de Abstração

### 4.1 Estado Atual de `Text-to-Cypher` (Referência Empírica)

Com base nos estudos catalogados na [Análise Comparativa](graph-database-comparative-analysis-2024-2026.md) (`NAACL 2025`, `ACL 2025`, `Text2GQL-Bench 2026` e pesquisa da Memgraph sobre geração de Cypher vs. invocação de ferramentas):

| Condição de Consulta | Confiabilidade Observada | Evidência / Observação |
| --- | --- | --- |
| Schema fornecido + consulta simples (1–2 saltos e filtros) | Alta | Pronta para uso prático com validação básica |
| Schema fornecido + consulta complexa (*multi-hop*, agregações) | Média / variável | Degradação consistente em casos de borda sem *fine-tuning* ou *guardrails* |
| Sem injeção de schema | Baixa | Alucinação frequente de rótulos e propriedades |
| Invocação de ferramentas (`MCP`) vs. Cypher livre | Mais previsível | Estudo da Memgraph destaca menor taxa de falha quando o agente invoca operações tipadas |

### 4.2 Estratégias Obrigatórias para Produção

1. **Abstração por API via `MCP` (obrigatória no `ANGS`):** em vez de o agente escrever `Cypher`/`SurrealQL`/`AQL` livremente, expor operações de domínio tipadas (ex.: `getSubgraph(root_id, hops)`, `impactAnalysis(node_id)`, `checkCoverage()`) em um servidor `MCP`.
2. **Injeção explícita de schema e *few-shot* (para consultas ad hoc):** quando consultas exploratórias forem necessárias, injetar o schema da Seção 6 com 5–10 exemplos do domínio `ANMS`.
3. **Validação pré-execução (*self-healing*):** validar sintaxe e restrições de direção (`forward`/`trace`/`meta`) antes de executar ou persistir alterações.

---

## 5. Desafios para a Gestão de Especificações em Grafo

### 5.1 Desafios Comuns

| # | Desafio | Descrição | Mitigação no `ANGS` |
| --- | --- | --- | --- |
| 1 | Alinhamento Markdown ↔ Grafo | Em modelos híbridos (`ANPS → ANGS`), manter consistência entre arquivos Markdown e o grafo; no `ANGS` puro, o grafo é o corpo e o MD é visualização (*view*) | Verificar comutatividade $F \circ H \cong J$ via camada `MCP` e renderizador único |
| 2 | Evolução de schema | Atualizações do template `ANMS` exigem migração de nós e propriedades | Versionar o schema e manter scripts determinísticos de reconstrução (`rebuild`) a partir do Git |
| 3 | Versionamento | Comparar o grafo entre versões `v1.2` e `v1.3` não é padronizado em GraphDBs | Delegar histórico ao Git (função $J: \mathcal{V} \to \mathcal{G}$) em vez de usar *Temporal Tables* |
| 4 | Subescala de dados | Especificações somam milhares a dezenas de milhares de nós; clusters distribuídos geram custo excessivo | Priorizar bancos embarcados ou leves (`SurrealDB`, `RyuGraph`/`Kuzu`, `Apache AGE` em Postgres existente) |
| 5 | Extração inteligente de subgrafos | Decidir qual subgrafo entregar a cada agente exige algoritmos de travessia e redução de contexto | Implementar no `Organizer Agent` + servidor `MCP` (funtor esquecido) |

### 5.2 Desafios Específicos por Banco de Dados (Todos os 10 Bancos)

| DB | Desafios Específicos para o `ANMS`/`ANGS` |
| --- | --- |
| **Neo4j** | Requer servidor dedicado; sobrecarga operacional para projetos pequenos; restrições da `AGPLv3` na edição Community |
| **Amazon Neptune** | *Vendor lock-in* na AWS; impossível rodar localmente junto ao repositório; separação entre Neptune DB e Neptune Analytics |
| **ArangoDB** | Menor precisão conhecida de `Text-to-AQL`; limite de 100 GB e restrições comerciais da `BSL 1.1` na edição Community |
| **Apache AGE** | Desempenho inferior em travessias profundas; ausência de integração nativa com `pgvector`; construção própria de `GraphRAG` |
| **Memgraph** | Dependência exclusiva de RAM; sem sharding de escrita; licença `BSL 1.1` |
| **NebulaGraph** | Arquitetura distribuída excessivamente complexa para o volume de especificações; `GQL` e vetores restritos à edição paga |
| **SurrealDB** | Ecossistema recente (v3.0 primeiro `GA`); poucos dados de treinamento para `SurrealQL` (mitigado via camada `MCP`) |
| **Kuzu** | **Repositório aparenta arquivado no GitHub** (risco de abandono e fragmentação com o fork `RyuGraph`); sem modo distribuído |
| **FalkorDB** | Núcleo sob `SSPLv1` (restrições comerciais/OSI); acoplamento à infraestrutura Redis |
| **TigerGraph** | Código proprietário; Community Edition proíbe benchmarks; curva de aprendizado íngreme de `GSQL` |

---

## 6. Schema de Grafo `ANMS`/`ANGS` (Alinhado ao Ensaio `ANGS` e às Regras Documentais)

Esta seção espelha integralmente o schema canônico definido no [Ensaio `ANGS`](../angs-essay.md), respeitando a **direção de dependência da Clean Architecture (`outer/flexível → inner/estável`)**, as regras de nomenclatura sem termos genéricos do `CLAUDE.md` e o enum de decisões das [Regras de Gestão Documental](../../process-rules/full-auto-dev-document-rules.md) §9.4.

### 6.1 Diagrama de Tipos de Nós

**ANMS_Graph_Schema:**

```mermaid
graph LR
    subgraph Nodes["Tipos de Nos (SpecNode)"]
        direction TB
        FND["Foundation<br/>id: FND-xxx<br/>stfb_layer: 1<br/>section: enum<br/>content_ref: path#lines"]:::stable
        GLO["Glossary<br/>id: GLO-xxx<br/>stfb_layer: 1<br/>term: string<br/>definition: string"]:::stable
        REQ["Requirement<br/>id: FR-xxx / NFR-xxx<br/>stfb_layer: 2<br/>kind: enum<br/>ears_pattern: enum<br/>content_ref: path#lines"]:::stable2
        CMP["Component<br/>id: CMP-xxx<br/>stfb_layer: 3<br/>ca_layer: enum<br/>content_ref: path#lines"]:::mid
        ADR["Decision<br/>id: DEC-xxx<br/>stfb_layer: 3<br/>decision_status: enum<br/>content_ref: path#lines"]:::mid
        DGM["Diagram<br/>id: DGM-xxx<br/>stfb_layer: varies<br/>diagram_type: enum<br/>content_ref: path#lines"]:::diagram
        SCN["Scenario<br/>id: SC-xxx<br/>stfb_layer: 4<br/>scenario_result: enum<br/>content_ref: path#lines"]:::flex
        TST["TestStrategy<br/>id: TST-xxx<br/>stfb_layer: 5<br/>test_level: enum<br/>content_ref: path#lines"]:::flex
        DPR["DesignPrinciple<br/>id: DP-xxx<br/>stfb_layer: 6<br/>category: enum<br/>compliance_status: enum"]:::meta
    end

    classDef stable fill:#1a5276,stroke:#333,color:#fff
    classDef stable2 fill:#2e86c1,stroke:#333,color:#fff
    classDef mid fill:#48c9b0,stroke:#333,color:#000
    classDef flex fill:#f9e79f,stroke:#333,color:#000
    classDef meta fill:#d5dbdb,stroke:#333,color:#000
    classDef diagram fill:#af7ac5,stroke:#333,color:#fff
```

O diagrama acima apresenta os 9 tipos concretos de nós especializados a partir de `SpecNode`, organizados em ordem crescente de camada `STFB` (`1` = mais estável a `5` = mais flexível, mais `6` = camada meta e `Diagram` transversal).

### 6.2 Diagrama de Relações de Arestas (Direção `CA` / `STFB`: Flexível → Estável)

**ANMS_Edge_Relations:**

```mermaid
flowchart BT
    FND["Foundation<br/>Camada 1"]:::stable
    GLO["Glossary<br/>Camada 1"]:::stable
    REQ["Requirement<br/>Camada 2"]:::stable2
    CMP["Component<br/>Camada 3"]:::mid
    ADR["Decision<br/>Camada 3"]:::mid
    DGM["Diagram<br/>Camada varia"]:::diagram
    SCN["Scenario<br/>Camada 4"]:::flex
    TST["TestStrategy<br/>Camada 5"]:::flex
    DPR["DesignPrinciple<br/>Camada 6"]:::meta

    REQ -->|"CONSTRAINED_BY"| FND
    FND -->|"DEFINED_BY"| GLO
    REQ -->|"DEFINED_BY"| GLO
    REQ -->|"DEPENDS_ON"| REQ
    CMP -->|"STRUCTURED_BY"| REQ
    ADR -->|"DECIDES"| CMP
    CMP -->|"DEPENDS_ON"| CMP
    SCN -->|"ELABORATED_FROM"| CMP
    SCN -->|"TRACES_TO"| REQ
    REQ -.->|COVERED_BY| SCN
    TST -->|"VERIFIES"| SCN
    DPR -.->|"EVALUATES"| CMP
    DGM -.->|"VISUALIZES"| CMP
    DGM -.->|"VISUALIZES"| SCN

    classDef stable fill:#1a5276,stroke:#333,color:#fff
    classDef stable2 fill:#2e86c1,stroke:#333,color:#fff
    classDef mid fill:#48c9b0,stroke:#333,color:#000
    classDef flex fill:#f9e79f,stroke:#333,color:#000
    classDef meta fill:#d5dbdb,stroke:#333,color:#000
    classDef diagram fill:#af7ac5,stroke:#333,color:#fff
```

Todas as arestas estruturais (`forward`, linhas contínuas) apontam do lado mais flexível (`source.stfb_layer >= target.stfb_layer`) para o lado mais estável, impondo a direção de dependência da Clean Architecture. Arestas transversais (`meta`, linhas pontilhadas) cobrem avaliação de princípios (`EVALUATES`) e representação visual (`VISUALIZES`). Linhas pontilhadas `COVERED_BY` representam a consulta de cobertura `trace` derivada de `TRACES_TO`.

### 6.3 Tabela de Definição de Arestas

| Tipo de Aresta | `source` (Dependente) | `target` (Dependido) | `direction` | Significado | `weight` Padrão |
| --- | --- | --- | --- | --- | --- |
| `CONSTRAINED_BY` | `Requirement` | `Foundation` | `forward` | Requisitos são restringidos pelos fundamentos | `high` |
| `STRUCTURED_BY` | `Component` | `Requirement` | `forward` | Componentes são estruturados pelos requisitos | `high` |
| `ELABORATED_FROM` | `Scenario` | `Component` | `forward` | Cenários são desdobrados a partir de componentes | `mid` |
| `VERIFIES` | `TestStrategy` | `Scenario` | `forward` | Estratégia de testes verifica os cenários | `mid` |
| `TRACES_TO` | `Scenario` | `Requirement` | `forward` | Rastreabilidade direta de cenários para requisitos | `high` |
| `COVERED_BY` | `Requirement` | `Scenario` | `trace` | Relação inversa derivada de `TRACES_TO` para consultar cobertura de requisitos | `high` |
| `DEPENDS_ON` | `Node` | `Node` (mesmo tipo) | `forward` | Dependência entre nós do mesmo tipo | `mid` |
| `DECIDES` | `Decision` | `Component` | `forward` | Decisão e componente na camada 3 | `high` |
| `DEFINED_BY` | `Foundation` ou `Requirement` | `Glossary` | `forward` | Elementos de especificação dependem das definições terminológicas | `low` |
| `EVALUATES` | `DesignPrinciple` | `Component` | `meta` | Princípios de design avaliam os componentes | `low` |
| `VISUALIZES` | `Diagram` | qualquer `Node` | `meta` | Diagramas visualizam elementos de qualquer camada | `mid` |

### 6.4 Definição de `Enum`s das Propriedades (Sem Termos Genéricos)

| Propriedade | Tipo | Valores Permitidos |
| --- | --- | --- |
| `stfb_layer` | `int` | `1` (`Foundation`/`Glossary`) a `6` (`DesignPrinciple`) |
| `direction` | `enum` | `forward`, `trace`, `meta` |
| `section` | `enum` | `background`, `issues`, `goals`, `approach`, `scope`, `constraints`, `limitations`, `notation` (`glossary` modelado como nó dedicado) |
| `kind` | `enum` | `FR`, `NFR` |
| `ears_pattern` | `enum` | `ubiquitous`, `event_driven`, `state_driven`, `unwanted_behavior`, `optional_feature`, `complex` |
| `ca_layer` | `enum` | `entity`, `usecase`, `adapter`, `framework` |
| `decision_status` | `enum` | `proposed`, `approved`, `rejected`, `superseded` (alinhado a `document-rules` §9.4) |
| `diagram_type` | `enum` | `component`, `class`, `sequence`, `state`, `activity`, `er` |
| `scenario_result` | `enum` | `PASS`, `CONDITIONAL`, `FAIL`, `SKIP` |
| `test_level` | `enum` | `unit`, `integration`, `e2e`, `performance` |
| `category` | `enum` | `naming`, `dependency`, `simplicity`, `responsibility`, `solid`, `coupling`, `readability`, `testing`, `purity`, `state`, `concurrency`, `error`, `resource`, `immutability`, `efficiency` |
| `compliance_status` | `enum` | `compliant`, `non_compliant`, `not_evaluated` |
| `content_ref` | `string` opcional | Localizador de origem para auditoria, como `docs/spec/my-app-spec.md#L45-L62` |
| `content_text` | `string` | Texto canônico do nó, quando houver |

---

## 7. Recomendações de Seleção

### 7.1 Matriz de Recomendação por Caso de Uso

| Caso de Uso | 1ª Recomendação | 2ª Recomendação | Justificativa |
| --- | --- | --- | --- |
| PoC local / equipe pequena (sem servidor) | **SurrealDB (modo embarcado)** | **Kuzu / fork `RyuGraph`** *(somente após confirmar manutenção ativa)* | SurrealDB embarcado une manutenção ativa, multimodelo e vetores sem risco de arquivamento; Kuzu/`RyuGraph` oferece `openCypher` sob `MIT` |
| Equipe média com especificação + `RAG` | **SurrealDB** | **ArangoDB** | Multimodelo integrando documentos, grafo e vetores em um único motor |
| Ambiente já padronizado em PostgreSQL | **Apache AGE + `pgvector`** | — | Zero infraestrutura nova e licença `Apache 2.0` |
| Baixa latência + `GraphRAG` / `MCP` nativo | **Memgraph** ou **FalkorDB** | **Neo4j** | Memgraph traz `MCP` nativo e vetores em memória; FalkorDB oferece `GraphRAG-SDK` e `openCypher` completo (avaliar restrições `BSL`/`SSPL`) |
| Desenvolvimento corporativo em grande escala | **Neo4j Enterprise** | **TigerGraph** ou **Amazon Neptune** (se 100% AWS) | Ecossistema maduro, suporte corporativo e governança enterprise |

### 7.2 Recomendação Final para o Escalonamento do `ANMS` (`ANGS`)

**Curto prazo (PoC e validação inicial): SurrealDB (modo embarcado) — alternativa condicional: `RyuGraph` / `Kuzu`**

- **Justificativa:** o SurrealDB 3.0 (`GA`) roda em modo embarcado sem servidor, possui manutenção ativa e financiamento recente, e já reúne grafo + documento + vetores + `Context Graphs`. Como o acesso será encapsulado via servidor `MCP` (abaixo), a menor base de treinamento de `SurrealQL` em LLMs deixa de ser bloqueador.
- **Alternativa condicional (`Kuzu` / `RyuGraph`):** caso a equipe exija `openCypher` sob licença `MIT` em banco embarcado, validar previamente o status de manutenção do fork `RyuGraph` antes de comprometer a PoC, visto que o repositório original do Kuzu está arquivado ([releases oficiais](https://github.com/kuzudb/kuzu)).
- **Alternativa em stack PostgreSQL:** utilizar `Apache AGE + pgvector` para eliminar qualquer novo serviço de infraestrutura.

**Médio prazo (operação plena em equipe): SurrealDB (modo distribuído) ou ArangoDB**

- **Justificativa:** permite gerenciar corpo textual, grafo de dependências e índices vetoriais em um único banco, reduzindo a complexidade de sincronização e suportando recuperação híbrida (`HybridGraphRAG` / `Context Graphs`).
- **Critério de migração:** validar em benchmark interno a latência de extração de subgrafos e a compatibilidade com a licença (`BSL 1.1` + limite de 100 GB no ArangoDB Community).

**Camada de abstração `MCP` obrigatória (`DIP`):**

Independentemente do banco escolhido, os agentes **não devem gerar consultas nativas diretamente**, comunicando-se exclusivamente com um servidor `MCP` que encapsula o driver do GraphDB:

**MCP_Abstraction_Layer:**

```mermaid
sequenceDiagram
    participant O as Organizer_Agent
    participant M as MCP_Graph_Server
    participant G as Graph_DB
    participant F as Markdown_Files

    O->>M : getSubgraph(root: FR-001, hops: 2)
    M->>G : consulta Cypher/SurrealQL/AQL
    G-->>M : nos + arestas
    M->>F : resolve content_ref (se modo hibrido)
    F-->>M : fragmentos Markdown
    M-->>O : pacote de contexto estruturado
    O->>O : distribui contexto minimo aos subagentes
```

**Descrição textual do fluxo (acessibilidade):**

1. O `Organizer_Agent` solicita ao `MCP_Graph_Server` uma operação de alto nível (`getSubgraph(root: FR-001, hops: 2)`).
2. O `MCP_Graph_Server` traduz a chamada para a linguagem nativa do `Graph_DB` (`Cypher`, `SurrealQL` ou `AQL`) e recupera nós e arestas.
3. Em modo híbrido (`ANPS → ANGS`), o `MCP_Graph_Server` resolve os caminhos `content_ref` nos `Markdown_Files` para anexar os fragmentos textuais correspondentes.
4. O `MCP_Graph_Server` retorna um pacote de contexto estruturado ao `Organizer_Agent`, que o distribui aos subagentes sem expor detalhes do banco de dados.

Essa arquitetura materializa o `DIP`: trocar `SurrealDB` por `Neo4j`, `RyuGraph` ou `Apache AGE` exige alterar apenas o adaptador interno do servidor `MCP`.

---

## 8. Conclusão

1. **A modelagem em grafo é estruturalmente aderente ao `ANMS`/`ANGS`:** o `STFB` unificado à direção da Clean Architecture forma um grafo direcionado que impõe regras de dependência em nível de schema.
2. **A camada `MCP` é mais crítica do que a escolha do banco:** sincronização com Markdown, reconstrução a partir do Git e extração de subgrafos mínimos dependem da camada `MCP` + `Organizer Agent`, garantindo portabilidade entre bancos.
3. **Mitigação proativa do risco de abandono:** devido ao arquivamento do `Kuzu` no GitHub, recomenda-se iniciar a PoC em **SurrealDB (modo embarcado)** (ou `Apache AGE` em stacks PostgreSQL), mantendo `RyuGraph`/`Kuzu` apenas como opção condicional sob verificação prévia.
4. **`Cypher` lidera em geração direta por LLMs, mas o `MCP` neutraliza a diferença:** com operações tipadas no servidor `MCP`, bancos multimodelo como `SurrealDB` e `ArangoDB` tornam-se viáveis sem depender de geração livre de `SurrealQL`/`AQL` pelo modelo.

---

## Referências

1. [Análise Comparativa de Bancos de Dados de Grafos 2024–2026](graph-database-comparative-analysis-2024-2026.md) — SSOT factual de mercado (71 fontes primárias)
2. [Ensaio `ANGS`](../angs-essay.md) — Modelo conceitual e schema canônico de grafo
3. [Regras de Gestão Documental](../../process-rules/full-auto-dev-document-rules.md) — Convenções de metadados e enum de `decision_status` (§9.4)
4. `ISO/IEC 39075:2024` — [Ficha oficial da norma ISO/IEC 39075:2024 (GQL)](https://www.iso.org/standard/76120.html)
5. Neo4j. [Manual de integrações GenAI no Cypher da Neo4j](https://neo4j.com/docs/cypher-manual/current/genai-integrations/)
6. ArangoDB. [Página oficial do ArangoDB Enterprise e HybridGraphRAG](https://arango.ai/products/arangodb/)
7. Kuzu / RyuGraph. [Repositório do Kuzu no GitHub](https://github.com/kuzudb/kuzu) e [Repositório do fork RyuGraph no GitHub](https://github.com/predictable-labs/ryugraph)
8. SurrealDB. [Site oficial do SurrealDB](https://surrealdb.com) e [Documentação oficial do SurrealDB](https://surrealdb.com/docs)
9. FalkorDB. [Repositório oficial do GraphRAG-SDK no GitHub](https://github.com/FalkorDB/GraphRAG-SDK)
10. Microsoft Research. [Artigo científico do Microsoft GraphRAG no arXiv](https://arxiv.org/abs/2404.16130)
11. Apache AGE. [Site oficial do Apache AGE](https://age.apache.org/)
12. `Text2GQL-Bench` (2026). [Artigo Text2GQL-Bench no arXiv](https://arxiv.org/html/2602.11745v1)
13. Memgraph. [Análise comparativa: geração de Cypher vs. invocação de ferramentas](https://memgraph.com/blog/tools-vs-cypher-generation-in-graph-database)
