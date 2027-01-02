# Análise Comparativa de Bancos de Dados de Grafos (2024–2026)

**Data da pesquisa:** 2026-03-08

> **Posicionamento deste documento (SSOT Factual):** este relatório atua como fonte única da verdade (*Single Source of Truth*) para dados factuais de mercado sobre bancos de dados de grafos, padrões de `GraphRAG`, geração de consultas por LLMs e adoção da norma `ISO GQL`. Decisões arquiteturais e recomendações específicas para o escalonamento do `ANMS`/`ANGS` são mantidas separadamente no [Relatório de Seleção de Banco de Dados de Grafos para o ANMS](graph-db-comparison-report.md).
>
> **Critérios de seleção e nota metodológica:** foram selecionados 10 representantes cobrindo os principais arquétipos do mercado — propriedade nativa líder (`Neo4j`), serviço gerenciado em nuvem (`Amazon Neptune`), multimodelo (`ArangoDB`, `SurrealDB`), extensão sobre relacional (`Apache AGE`), *in-memory* (`Memgraph`), distribuído de altíssima escala (`NebulaGraph`), embarcado (`Kuzu`), módulo baseado em Redis (`FalkorDB`) e analítico `MPP` (`TigerGraph`). Esta análise baseia-se em pesquisa na web referente ao início de março de 2026; pontos não verificados de forma independente ou incertos estão declarados explicitamente.

---

## 1. Neo4j

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | Neo4j 2026.01.4 (formato `CalVer` desde 2025.01.0; anteriormente utilizava versionamento semântico) |
| **Licenciamento** | Licença dupla: Community Edition sob `AGPLv3`; Enterprise Edition sob licença comercial. A edição Enterprise adiciona clustering, backups online e failover. |
| **Linguagem de consulta** | `Cypher` (`Cypher 25` é a mais recente; `Cypher 5` foi congelada em 2025.06 e permanece como padrão para novos bancos). O suporte a `GQL` está em andamento, dado o papel da Neo4j no desenvolvimento da norma ISO `GQL`. |
| **Multimodelo** | Principalmente um banco de dados de grafos de propriedades (*property graph*). Suporta propriedades vetoriais (tipo `VECTOR` introduzido em 2025). Não é um banco multimodelo genérico. |
| **Escalabilidade** | Clustering e *causal clustering* (Enterprise). Sharding via `Fabric` (consultas federadas entre bancos de dados). Escalabilidade vertical e horizontal na edição Enterprise. |
| **Integração com IA/LLM** | Novo namespace `ai.*` no `Cypher` (2025.11+) com `ai.text.embed` e `ai.text.embedBatch`. Integrações com `LangChain` e `LlamaIndex`. O `Neo4j GenAI Plugin` oferece suporte a OpenAI, Azure OpenAI, Vertex AI e Amazon Bedrock. Workflows de `GraphRAG` suportados nativamente. |
| **Vetores/Embeddings** | Índices vetoriais nativos e busca por similaridade vetorial. O tipo vetorial é um tipo de primeira classe no `Cypher`. No início de 2026: novo suporte na linguagem `Cypher` para busca vetorial combinada com filtragem. |
| **Limitações conhecidas** | A Community Edition não possui clustering, backup online nem controle de acesso baseado em papéis (`RBAC`). Implicações de copyleft da `AGPLv3` para obras derivadas. O custo da licença Enterprise pode ser elevado. |

**Fontes:**

- [Versões suportadas do Neo4j (Base de Conhecimento oficial)](https://neo4j.com/developer/kb/neo4j-supported-versions/)
- [Registro de alterações do Neo4j em 2025 no GitHub](https://github.com/neo4j/neo4j/wiki/Neo4j-2025-changelog)
- [Análise aprofundada do licenciamento AGPL, Enterprise e open source do Neo4j](https://db-news.com/navigating-the-neo4j-licensing-maze-a-deep-dive-into-agpl-enterprise-and-open-source-implications)
- [Manual de integrações GenAI no Cypher da Neo4j](https://neo4j.com/docs/cypher-manual/current/genai-integrations/)
- [Documentação de busca vetorial no ecossistema GenAI da Neo4j](https://neo4j.com/developer/genai-ecosystem/vector-search/)
- [Artigo sobre os novos procedimentos de IA no Cypher (dezembro de 2025)](https://medium.com/neo4j/new-cypher-ai-procedures-6b8c3177d56d)

---

## 2. Amazon Neptune / Neptune Analytics

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | Serviço gerenciado (sem números de versão expostos ao usuário). O `Neptune Analytics` é um serviço separado do `Neptune Database`. Recurso *Sample GenAI Agents* lançado em fevereiro de 2026. |
| **Licenciamento** | Serviço proprietário gerenciado pela AWS. Modelo de cobrança conforme o uso (*pay-per-use*). |
| **Linguagem de consulta** | `Neptune Database`: `openCypher`, `Gremlin`, `SPARQL`. `Neptune Analytics`: apenas `openCypher`. |
| **Multimodelo** | Suporta grafos de propriedades (`openCypher`/`Gremlin`) e grafos `RDF` (`SPARQL`) no `Neptune Database`. O `Neptune Analytics` suporta apenas grafos de propriedades. |
| **Escalabilidade** | Totalmente gerenciado e com escalonamento automático na AWS. O `Neptune Database` oferece réplicas de leitura e modo serverless. O `Neptune Analytics` é otimizado para cargas analíticas com processamento em memória. |
| **Integração com IA/LLM** | O recurso *Sample GenAI Agents* (fevereiro de 2026) orienta a criação de protótipos a partir de descrições de casos de uso. Integração com Amazon Bedrock para embeddings. Suporte ao `Flexible GraphRAG` adicionado em outubro de 2025. |
| **Vetores/Embeddings** | O `Neptune Analytics` oferece busca nativa por similaridade vetorial com dimensões de 1 a 65.535. Um índice vetorial por grafo. Consultas *Top-K* com filtros invocáveis a partir de `openCypher`. Os embeddings podem vir do Bedrock, de GNNs do `GraphStorm` ou de fontes externas. |
| **Limitações conhecidas** | *Vendor lock-in* na AWS. `Neptune Analytics` limitado a um índice vetorial por grafo. Sem suporte a SQL ou modelo relacional. `Neptune Database` e `Neptune Analytics` são serviços distintos com APIs diferentes. `SPARQL` e `Gremlin` não estão disponíveis no Analytics. |

**Fontes:**

- [Guia do usuário sobre similaridade vetorial no Amazon Neptune Analytics](https://docs.aws.amazon.com/neptune-analytics/latest/userguide/vector-similarity.html)
- [Documentação oficial de visão geral do Amazon Neptune Analytics](https://docs.aws.amazon.com/neptune-analytics/latest/userguide/what-is-neptune-analytics.html)
- [Artigo sobre suporte a Flexible GraphRAG no Amazon Neptune e Graph Explorer](https://integratedsemantics.org/2025/10/28/flexible-graphrag-amazon-neptune-neptune-analytics-and-graph-explorer-support-added/)
- [Página oficial de recursos do Amazon Neptune](https://aws.amazon.com/neptune/features/)
- [Blog da AWS sobre a chegada da norma ISO GQL para grafos](https://aws.amazon.com/blogs/database/gql-the-iso-standard-for-graphs-has-arrived/)

---

## 3. ArangoDB

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | 3.12+ (a revisão pontual exata mais recente não foi confirmada na pesquisa) |
| **Licenciamento** | Alterada de `Apache 2.0` para `BSL 1.1` a partir da versão 3.12. Converte-se em `Apache 2.0` após 4 anos por release. A Community Edition possui **limite de 100 GB por conjunto de dados** e proíbe uso comercial em DBaaS/SaaS/OEM. A Enterprise Edition requer contrato comercial. |
| **Linguagem de consulta** | `AQL` (*ArangoDB Query Language*) — linguagem única e unificada para documentos, grafos e busca. Sintaxe semelhante a SQL com recursos de travessia de grafos. |
| **Multimodelo** | Multimodelo nativo: documento, grafo, chave-valor, busca de texto completo (*full-text*), geoespacial, busca vetorial e séries temporais. Todos acessíveis via `AQL`. |
| **Escalabilidade** | Escalabilidade horizontal via sharding (`SmartGraphs` na edição Enterprise para travessias distribuídas otimizadas). Suporta clustering com múltiplos coordenadores e servidores de banco de dados. |
| **Integração com IA/LLM** | A `Arango AI Suite` inclui `GraphRAG`, integrações de co-pilot, suporte a chatbots e ferramentas de IA agêntica. O `HybridGraphRAG` combina busca vetorial + travessia de grafos + busca de texto completo. Integração com `LangChain` disponível. |
| **Vetores/Embeddings** | Busca vetorial integrada baseada na biblioteca `FAISS` da Meta/Facebook. Acessível via `AQL`. Suporta recuperação híbrida (vetor + grafo + texto completo). |
| **Limitações conhecidas** | A mudança de licença de `Apache 2.0` para `BSL 1.1` gerou controvérsia. Limite de 100 GB na Community Edition para uso comercial. A abordagem multimodelo pode sacrificar desempenho máximo em grafos frente a bancos dedicados. A mudança de marca para "Arango" (`arango.ai`) pode gerar confusão com documentação anterior. |

**Fontes:**

- [Comunicado oficial sobre a evolução do modelo de licenciamento do ArangoDB](https://arango.ai/blog/update-evolving-arangodbs-licensing-model-for-a-sustainable-future/)
- [Página oficial do ArangoDB Enterprise](https://arango.ai/products/arangodb/)
- [Artigo técnico sobre busca vetorial no ArangoDB com exemplos práticos](https://arango.ai/blog/vector-search-in-arangodb-practical-insights-and-hands-on-examples/)
- [Repositório oficial do ArangoDB no GitHub](https://github.com/arangodb/arangodb)
- [Texto completo da licença Community do ArangoDB (PDF)](https://arango.ai/wp-content/uploads/2025/11/ADB-Community-License_31OCT2023.pdf)

---

## 4. Apache AGE (Extensão para PostgreSQL)

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | Projeto de Nível Superior (*Top Level Project*) da Apache desde maio de 2022. Suporta PostgreSQL 11 a 17 (a versão exata mais recente do AGE não foi confirmada na pesquisa). |
| **Licenciamento** | `Apache License 2.0`. Totalmente open source. |
| **Linguagem de consulta** | `openCypher` para consultas em grafos, combinável com SQL padrão na mesma consulta. |
| **Multimodelo** | Camada de grafos sobre o modelo relacional do PostgreSQL. Permite combinar consultas SQL e Cypher e fazer junções (*joins*) de resultados de grafos com dados tabulares. |
| **Escalabilidade** | Herda a escalabilidade do PostgreSQL. Pode utilizar a extensão `Citus` para sharding horizontal; fora isso, escala predominantemente na vertical. Suporta replicação e *connection pooling* do PostgreSQL. |
| **Integração com IA/LLM** | Disponível no Azure Database for PostgreSQL com integração ao Azure AI. Não há recursos dedicados de IA/LLM embutidos no próprio AGE; depende do ecossistema PostgreSQL (por exemplo, `pgai`). |
| **Vetores/Embeddings** | Sem suporte vetorial nativo no AGE. Existe uma proposta de integração com `pgvector` (issue #1121 no GitHub), ainda não implementada. Usuários podem utilizar `pgvector` em paralelo ao AGE na mesma instância PostgreSQL. |
| **Limitações conhecidas** | O desempenho de consultas em grafos é limitado pelo armazenamento orientado a linhas do PostgreSQL (não otimizado para travessias de grafos). Consultas recursivas podem tornar-se gargalo. Ainda sem integração vetorial nativa. Complexidade de schema para grafos grandes. Ecossistema de ferramentas mais limitado em comparação a bancos de grafos dedicados. A implementação de Cypher pode ficar atrás do conjunto completo de recursos do Neo4j. |

**Fontes:**

- [Site oficial do Apache AGE](https://age.apache.org/)
- [Repositório oficial do Apache AGE no GitHub](https://github.com/apache/age)
- [Documentação da Microsoft sobre IA generativa com Apache AGE no Azure PostgreSQL](https://learn.microsoft.com/en-us/azure/postgresql/azure-ai/generative-ai-age-overview)
- [Proposta de integração do pgvector ao Apache AGE (Issue #1121 no GitHub)](https://github.com/apache/age/issues/1121)
- [Guia sobre escalonamento do Apache AGE para grandes conjuntos de dados](https://dev.to/humzakt/scaling-apache-age-for-large-datasets-a-guide-on-how-to-scale-apache-age-for-processing-large-datasets-3nfi)

---

## 5. Memgraph

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | Memgraph 3.3 (no fim de 2025 / início de 2026) |
| **Licenciamento** | Licença dupla: *Business Source License 1.1* (`BSL`) e *Memgraph Enterprise License* (`MEL`). O código-fonte está disponível, mas a `BSL` restringe uso comercial concorrente. |
| **Linguagem de consulta** | `openCypher` com extensões específicas do Memgraph. Protocolo `Bolt` para comunicação com clientes. |
| **Multimodelo** | Principalmente um banco de dados de grafos de propriedades. Não é multimodelo no sentido de documentos/chave-valor. |
| **Escalabilidade** | Arquitetura em memória (*in-memory*). Escala verticalmente (adição de RAM). Suporta alta disponibilidade via replicação. **Sem sharding nativo** — escalabilidade horizontal de escrita limitada. Replicação de dados para escalonamento de leitura. |
| **Integração com IA/LLM** | `AI Graph Toolkit` com `Unstructured2Graph` e `SQL2Graph` (anunciado em novembro de 2025). Integração com servidor `MCP`. Integração com `LangChain`. Foco em `GraphRAG` para IA corporativa. Pesquisas comparando geração de Cypher vs. invocação de ferramentas (*tool invocation*) para agentes de IA. |
| **Vetores/Embeddings** | Suporta armazenamento de propriedades vetoriais e índices vetoriais nativos. Otimizado na versão 3.3 (eliminação de duplicação de dados e recuperação paralela de índices). Propriedades indexadas vetorialmente são armazenadas apenas no índice para reduzir consumo de memória. |
| **Limitações conhecidas** | Exclusivamente em memória — o tamanho do conjunto de dados fica limitado à RAM disponível. Sem sharding horizontal para escalonamento de escrita. O consumo de memória pode ser alto para volumes muito grandes. Ecossistema e comunidade menores em comparação ao Neo4j. A licença `BSL` não é considerada open source pela OSI. |

**Fontes:**

- [Notas de lançamento oficiais do Memgraph](https://memgraph.com/docs/release-notes)
- [Anúncio do Memgraph 3.0 para GenAI corporativa e IA agêntica](https://www.businesswire.com/news/home/20250210849379/en/Memgraph-3.0-Delivers-Streamlined-Way-to-Build-Enterprise-Specific-GenAI-and-Agentic-AI)
- [Anúncio do AI Graph Toolkit do Memgraph para GraphRAG](https://www.businesswire.com/news/home/20251111832729/en/Memgraph-to-Offer-a-Unique-Toolkit-for-Non-Graph-Users-to-Jumpstart-Their-Journey-to-Full-GraphRAG-AI-Capability)
- [Arquivo de licença do Memgraph no GitHub](https://github.com/memgraph/memgraph/blob/master/LICENSE)
- [Comparativo Memgraph vs. Neo4j em 2025](https://medium.com/decoded-by-datacast/memgraph-vs-neo4j-in-2025-real-time-speed-or-battle-tested-ecosystem-66b4c34b117d)

---

## 6. NebulaGraph

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | NebulaGraph Enterprise v5.2 (novembro de 2025). Versão open source também disponível. |
| **Licenciamento** | Edição open source: `Apache License 2.0`. Edição Enterprise: licença comercial com recursos adicionais. |
| **Linguagem de consulta** | `nGQL` (*NebulaGraph Query Language*). A edição Enterprise v5.0+ suporta **`GQL` nativo (norma ISO)** — primeiro banco de dados de grafos distribuído a fazê-lo. |
| **Multimodelo** | Principalmente um banco de dados de grafos. Não é um banco multimodelo genérico. |
| **Escalabilidade** | Arquitetura distribuída *shared-nothing* com separação entre motores de computação e armazenamento. Projetado para grafos com **trilhões de arestas**. Escalabilidade horizontal sem limites de tamanho. Latência na casa dos milissegundos sob alta concorrência. |
| **Integração com IA/LLM** | Lançou servidor `MCP` para integração com agentes de IA. Integração com `LangChain`. Posiciona-se como plataforma de inteligência em grafos para aplicações de IA. |
| **Vetores/Embeddings** | A edição Enterprise v5.1+ inclui busca vetorial nativa. A v5.2 adiciona índices de texto completo ao lado da busca vetorial. Consultas híbridas combinando travessia de grafos + busca vetorial + busca de texto completo em uma única consulta. |
| **Limitações conhecidas** | `GQL` e busca vetorial são recursos exclusivos da edição Enterprise. A edição open source usa `nGQL`, que não é compatível com `Cypher`. Menor presença no mercado ocidental em comparação ao Neo4j. A v5.2 Enterprise declara ganho de 100× em certos algoritmos, mas há poucos benchmarks independentes. |

**Fontes:**

- [Site oficial do NebulaGraph](https://nebula-graph.io/)
- [Repositório oficial do NebulaGraph no GitHub](https://github.com/vesoft-inc/nebula)
- [Retrospectiva oficial de 2025 do NebulaGraph](https://www.nebula-graph.io/posts/NebulaGraph_2025_Year_in_Review)
- [Anúncio do NebulaGraph Enterprise v5.2](https://medium.com/@nebulagraph/unlocking-the-era-of-graph-intelligence-nebulagraph-enterprise-v5-2-55df190179dd)
- [Artigo sobre busca vetorial embarcada no NebulaGraph Enterprise v5.1](https://nebula-graph.io/posts/nebulagraph-enterprise-v5-1-embeds-vector-search-for-ai-grade-data-fusion)

---

## 7. SurrealDB

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | SurrealDB 3.0 (`GA`). Captou US$ 23 milhões em rodada de investimento (fevereiro de 2026). |
| **Licenciamento** | `BSL 1.1` com *Additional Use Grant* — permite qualquer uso exceto DBaaS comercial por 4 anos por release, convertendo-se então para `Apache 2.0`. SDKs e bibliotecas sob `Apache 2.0` ou `MIT`. |
| **Linguagem de consulta** | `SurrealQL` — linguagem proprietária semelhante a SQL que combina sintaxe SQL, NoSQL e de grafos em uma única linguagem. |
| **Multimodelo** | Multimodelo nativo: documento, grafo, relacional (com e sem schema), séries temporais, geoespacial, vetorial, busca de texto completo e chave-valor. Todos unificados em `SurrealQL`. |
| **Escalabilidade** | Arquitetura distribuída, também com suporte a operação embarcada/local. O SurrealDB 3.0 introduziu representação reprojetada de documentos em disco, armazenamento de metadados baseado em ID e escritas sincronizadas. Escrito em Rust. |
| **Integração com IA/LLM** | Posicionado como "o banco de dados multimodelo para agentes de IA". O SurrealDB 3.0 oferece suporte à memória de agentes por meio de grafos de contexto (*context graphs*) embutidos na camada do banco. Projetado para casos de uso de IA agêntica com controle de proliferação de agentes (*agent sprawl*). |
| **Vetores/Embeddings** | Indexação e busca vetorial expandidas na versão 3.0. Suporte a armazenamento de dados multimodais. |
| **Limitações conhecidas** | Projeto relativamente jovem — a 3.0 é o primeiro release com maturidade `GA`. `SurrealQL` é proprietária (sem adoção dos padrões `Cypher`/`GQL`). Risco de ser generalista demais (*jack-of-all-trades*): um multimodelo pode não igualar bancos especializados em cada modelo isolado. Comunidade em crescimento, mas ecossistema menor que o de concorrentes estabelecidos. |

**Fontes:**

- [Site oficial do SurrealDB](https://surrealdb.com)
- [Repositório oficial do SurrealDB no GitHub](https://github.com/surrealdb/surrealdb)
- [Cobertura sobre o lançamento GA do SurrealDB 3.0](https://technicalbeep.com/multi-model-database-surrealdb-3-0/)
- [Notícia sobre a captação de US$ 23 milhões pelo SurrealDB](https://siliconangle.com/2026/02/17/surrealdb-raises-23m-expand-ai-native-multi-model-database/)
- [Perguntas frequentes sobre licenciamento do SurrealDB](https://surrealdb.com/license)
- [Artigo no The New Stack sobre SurrealDB 3 para agentes de IA](https://thenewstack.io/surrealdb-3-ai-agents/)

---

## 8. Kuzu (Banco de Grafos Embarcado)

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | Incerta — o projeto KuzuDB no GitHub foi arquivado em 10 de outubro de 2025, embora releases anteriores permaneçam utilizáveis. |
| **Licenciamento** | Licença `MIT`. Totalmente open source e permissiva. |
| **Linguagem de consulta** | `Cypher` (implementação de `openCypher`). |
| **Multimodelo** | Banco de dados de grafos de propriedades com busca vetorial e busca de texto completo integradas. Não é um banco multimodelo genérico. |
| **Escalabilidade** | Banco embarcado (*in-process*). Armazenamento colunar. Escala para centenas de milhões de nós e bilhões de arestas em uma **única máquina**. Validado no benchmark `LDBC-SF100` (280 milhões de nós, 1,7 bilhão de arestas). Sem modo distribuído ou de cluster. |
| **Integração com IA/LLM** | Nenhum recurso dedicado de integração com IA/LLM encontrado na pesquisa. Pode ser usado como componente em pipelines de IA por meio de seus bindings para Python, Node.js, Rust, Go e Java. |
| **Vetores/Embeddings** | Índices vetoriais integrados. Tipo de dados de lista fixa otimizado para armazenar vetores de embeddings. Busca de texto completo também integrada. |
| **Limitações conhecidas** | Apenas máquina única (sem modo distribuído). **O projeto está arquivado no GitHub — manutenção de longo prazo incerta.** O modelo exclusivamente embarcado limita cenários baseados em servidor. Comunidade menor. Sem integrações nativas com IA/LLM. Existe um fork chamado `RyuGraph`, sugerindo possível fragmentação da comunidade. |

**Fontes:**

- [Repositório oficial do Kuzu no GitHub](https://github.com/kuzudb/kuzu)
- [Documentação oficial do Kuzu](https://docs.kuzudb.com/)
- [Visão geral técnica sobre o Kuzu (BrightCoding)](https://www.blog.brightcoding.dev/2025/09/24/kuzu-the-embedded-graph-database-for-fast-scalable-analytics-and-seamless-integration/)
- [Repositório do fork RyuGraph no GitHub](https://github.com/predictable-labs/ryugraph)
- [Documentação comunitária do Kuzu no DeepWiki](https://deepwiki.com/kuzudb/kuzu)

---

## 9. FalkorDB (Grafo Baseado em Redis)

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | Sucessor do `RedisGraph` (`EOL` em janeiro de 2025). O número exato da versão mais recente não foi confirmado na pesquisa. |
| **Licenciamento** | Núcleo: *Server Side Public License v1* (`SSPLv1`). `GraphRAG-SDK`: licença `MIT`. Serviço gerenciado em nuvem disponível com planos em faixas (US$ 73/mês Startup, US$ 350/mês Pro). |
| **Linguagem de consulta** | `Cypher` (`openCypher`). Cobertura completa de Cypher documentada. |
| **Multimodelo** | Principalmente um banco de dados de grafos de propriedades. Executa como módulo do Redis, herdando assim os recursos de chave-valor do Redis. |
| **Escalabilidade** | Suporta escalabilidade horizontal. Travessias de grafos baseadas em álgebra linear utilizando `GraphBLAS` (multiplicação de matrizes esparsas). Escrito em C, executa como módulo Redis (sem sobrecarga de JVM). Suporte a múltiplos grafos. |
| **Integração com IA/LLM** | Explicitamente posicionado como *"Knowledge Graph for LLM (GraphRAG)"*. `GraphRAG-SDK` com geração automatizada de ontologias a partir de dados não estruturados. Integração com `LangChain`. Integração com a API Diffbot para construção de grafos de conhecimento. |
| **Vetores/Embeddings** | Suporta embeddings vetoriais e índices vetoriais. Consultas híbridas combinando travessia de grafos com busca vetorial. |
| **Limitações conhecidas** | A licença `SSPL` é controversa e não é considerada open source pela OSI. Acoplado à infraestrutura Redis. Comunidade menor que a do Neo4j. A migração a partir do RedisGraph pode apresentar arestas. Documentação mais limitada em comparação a bancos consolidados. |

**Fontes:**

- [Site oficial do FalkorDB](https://www.falkordb.com/)
- [Repositório oficial do FalkorDB no GitHub](https://github.com/FalkorDB/FalkorDB)
- [Documentação de cobertura de Cypher no FalkorDB](https://docs.falkordb.com/cypher/cypher-support.html)
- [Repositório do GraphRAG-SDK do FalkorDB no GitHub](https://github.com/FalkorDB/GraphRAG-SDK)
- [Guia de migração após EOL do RedisGraph](https://www.falkordb.com/blog/redisgraph-eol-migration-guide/)
- [Documentação de design do FalkorDB](https://docs.falkordb.com/design/)

---

## 10. TigerGraph

| Atributo | Detalhes |
| --- | --- |
| **Versão mais recente** | TigerGraph 4.2.x. `TigerGraph Savanna` (plataforma cloud-native). |
| **Licenciamento** | Proprietário/comercial. **Não é open source.** Community Edition: gratuita, até 200 GB de dados de grafo + 100 GB de vetores (300 GB combinados na v4.2.1). Benchmarks não são permitidos sob a licença Community. Enterprise exige contrato comercial. |
| **Linguagem de consulta** | `GSQL` (linguagem procedural de consulta em grafos, Turing-completa). Também suporta `openCypher` e `ISO GQL` — o mais amplo suporte a linguagens de consulta entre bancos de grafos. |
| **Multimodelo** | Principalmente um banco de dados de grafos com suporte vetorial nativo (`TigerVector`). |
| **Escalabilidade** | Arquitetura `MPP` (*Massively Parallel Processing*). Separação entre armazenamento e computação (`Savanna`). Escala independentemente sem limites de tamanho. Múltiplos núcleos/máquinas de computação processam consultas em paralelo. |
| **Integração com IA/LLM** | Posicionado para IA agêntica (*Agentic AI*). A completude de Turing do `GSQL` viabiliza gestão de dependências de tarefas, armazenamento estruturado de conhecimento e raciocínio dinâmico. Busca híbrida grafo + vetor para IA em escala. |
| **Vetores/Embeddings** | `TigerVector`: busca vetorial nativa integrada ao `GSQL`. Suporta expressões de tipo vetorial e composições entre resultados de busca vetorial e blocos de consulta em grafo. Até 100 GB de armazenamento vetorial na Community Edition. |
| **Limitações conhecidas** | Não é open source — base de código proprietária. A Community Edition tem restrições rígidas (300 GB no total, proibição de benchmarks, apenas uso interno). `GSQL` possui curva de aprendizado íngreme em comparação ao `Cypher`. Risco de *vendor lock-in*. Comunidade menor que a do Neo4j. Custo Enterprise pode ser alto. |

**Fontes:**

- [Anúncio da busca híbrida de nova geração e Community Edition do TigerGraph](https://www.globenewswire.com/news-release/2025/3/4/3036461/0/en/TigerGraph-Unveils-Next-Generation-Hybrid-Search-to-its-Graph-Database-to-Power-AI-at-Scale-Also-Introduces-a-Game-Changing-Community-Edition.html)
- [Blog oficial sobre o TigerGraph DB Community Edition](https://www.tigergraph.com/blog/tigergraph-db-community-edition-the-most-powerful-free-graph-vector-database-for-turbocharging-ai/)
- [Artigo técnico sobre o TigerVector no arXiv](https://arxiv.org/html/2501.11216v1)
- [Contrato de licença do TigerGraph](https://www.tigergraph.com/license-agreement/)
- [Página oficial de integração de banco vetorial do TigerGraph](https://www.tigergraph.com/vector-database-integration/)
- [Notas de lançamento do TigerGraph Server 4.2](https://docs.tigergraph.com/tigergraph-server/4.2/release-notes/)

---

## Tópicos Transversais

### Padrões de `GraphRAG` (Microsoft GraphRAG e Além)

O **Microsoft GraphRAG** é a implementação de referência para geração aumentada por recuperação baseada em grafos:

- **Processo:** o LLM extrai entidades e relacionamentos dos documentos de origem para um grafo de conhecimento. Algoritmos de detecção de comunidades agrupam entidades relacionadas. Resumos são pré-gerados para cada comunidade. Em tempo de consulta, os resumos das comunidades produzem respostas parciais que são agregadas em uma resposta final.
- **Modos de consulta:** *Global Search* (perguntas holísticas sobre todo o corpus via resumos de comunidades), *Local Search* (expansão a partir de entidades específicas), *DRIFT Search* (expansão de entidades + contexto comunitário) e *Basic Search* (RAG de linha de base).
- **Desempenho:** declara ganho de 3,4× na precisão de perguntas e respostas frente ao RAG vetorial padrão em questões complexas de múltiplos saltos (*multi-hop*).
- **Otimização de custos:** o `LazyGraphRAG` (Microsoft Research, junho de 2025) reduz o custo de indexação para 0,1% do GraphRAG completo.
- **Adoção:** múltiplos bancos já oferecem integrações de GraphRAG — ArangoDB (`HybridGraphRAG`), FalkorDB (`GraphRAG-SDK`), Neo4j (procedimentos nativos de IA em Cypher), Neptune (`Flexible GraphRAG`), Memgraph (`AI Graph Toolkit`) e NebulaGraph (servidor `MCP`).

**Principais variantes de padrões emergentes:**

- **`HybridGraphRAG`** (ArangoDB): combina vetor + travessia de grafo + texto completo em uma única consulta
- **Busca híbrida Grafo + Vetor** (TigerGraph, NebulaGraph): o vetor restringe o conjunto candidato e a travessia do grafo fornece o contexto
- **Grafos de contexto (*Context graphs*)** (SurrealDB 3.0): memória de agentes armazenada como estruturas de grafo dentro do banco de dados

**Fontes:**

- [Repositório oficial do Microsoft GraphRAG no GitHub](https://github.com/microsoft/graphrag)
- [Blog da Microsoft Research sobre o GraphRAG](https://www.microsoft.com/en-us/research/blog/graphrag-unlocking-llm-discovery-on-narrative-private-data/)
- [Artigo científico do Microsoft GraphRAG no arXiv](https://arxiv.org/abs/2404.16130)
- [Survey sobre GraphRAG publicado na ACM TOIS](https://dl.acm.org/doi/10.1145/3777378)
- [Guia completo sobre GraphRAG em 2026](https://www.articsledge.com/post/graphrag-retrieval-augmented-generation)

---

### Capacidade de LLMs em Gerar Consultas de Grafo (*Text-to-Cypher* / `GQL` / `GSQL`)

**Estado atual (2025–2026):**

- **`Text-to-Cypher`** é a área mais madura. Artigos publicados na NAACL 2025 e em outros fóruns demonstram precisão crescente, mas ainda imperfeita.
- **`Text2GQL-Bench`** (2026) avalia múltiplos LLMs (`GPT-5.2`, `Claude Opus 4.5`, `Qwen3-Max` e modelos com *fine-tuning*) na geração tanto de `Cypher` quanto de `ISO GQL`, examinando diferenças sintáticas e níveis de abstração.
- **Principais desafios:** LLMs frequentemente têm dificuldade com alinhamento a schemas específicos de domínio, consultas complexas de múltiplos saltos (*multi-hop*) e casos de borda na sintaxe `Cypher`. A precisão degrada-se em consultas complexas.
- **Abordagens de melhoria:**
  - *Fine-tuning* em pares de linguagem natural para Cypher (ex.: `text2cypher-gemma-2-9b`)
  - *Few-shot prompting* com contexto de schema
  - Geração com autorreparo (*self-healing*, reenviando consultas com erro ao LLM para correção)
  - Geração de dados sintéticos baseada em templates + *fine-tuning* supervisionado + aprendizado de preferências
- **Prontidão para produção:** consultas simples funcionam razoavelmente bem. Consultas analíticas complexas continuam pouco confiáveis sem *fine-tuning* ou *guardrails*. A Memgraph publicou pesquisa comparando geração direta de Cypher versus invocação de ferramentas (*tool invocation*) para agentes de IA.

**Fontes:**

- [Artigo Text2Cypher: Conectando Linguagem Natural e Grafos (ACL 2025)](https://aclanthology.org/2025.genaik-1.11.pdf)
- [Artigo Text2GQL-Bench no arXiv (2026)](https://arxiv.org/html/2602.11745v1)
- [Artigo sobre aprimoramento de LLMs na geração de Cypher (NAACL 2025)](https://aclanthology.org/2025.naacl-short.53.pdf)
- [Artigo sobre pipeline Text-to-Cypher na ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0306457325002213)
- [Blog da Memgraph: Geração de Cypher vs. Invocação de Ferramentas](https://memgraph.com/blog/tools-vs-cypher-generation-in-graph-database)

---

### `GQL` (Norma ISO de Linguagem de Consulta em Grafos)

- **Norma:** `ISO/IEC 39075:2024`, publicada em 12 de abril de 2024. Primeira nova linguagem ISO de consulta a bancos de dados em mais de 35 anos.
- **Relação com Cypher:** `GQL` baseia-se em conceitos de `Cypher`, `PGQL` e `G-CORE`. A Neo4j foi uma das principais contribuidoras da norma.
- **Adoção atual:**
  - **NebulaGraph Enterprise v5.0+:** primeiro banco de dados de grafos distribuído com suporte nativo a `GQL`
  - **TigerGraph:** suporta `GQL` junto com `GSQL` e `openCypher`
  - **Microsoft Fabric:** suporte à linguagem `GQL` documentado
  - **Neo4j:** fortemente envolvida na norma; adoção de `GQL` em andamento
  - **Amazon Neptune:** o blog da AWS reconhece a norma; cronograma de adoção indefinido
- **Significado:** análogo ao papel que o SQL desempenhou nos bancos relacionais. Espera-se que impulsione padronização e interoperabilidade entre bancos de grafos nos próximos anos.
- **Cautela:** a adoção ainda está em estágio inicial. A maioria dos bancos ainda utiliza primordialmente suas linguagens existentes (`Cypher`, `GSQL`, `nGQL`, `AQL` etc.). A conformidade plena com `GQL` no setor levará tempo.

**Fontes:**

- [Organização oficial dos padrões GQL](https://www.gqlstandards.org/)
- [Artigo da Wikipédia sobre Graph Query Language (GQL)](https://en.wikipedia.org/wiki/Graph_Query_Language)
- [Ficha oficial da norma ISO/IEC 39075:2024](https://www.iso.org/standard/76120.html)
- [Reportagem do The Register sobre o reconhecimento ISO do GQL](https://www.theregister.com/2024/04/24/gql_iso_recognition/)
- [Artigo da Neo4j sobre a norma de linguagem de banco de dados GQL](https://neo4j.com/blog/cypher-and-gql/gql-database-language-standard/)
- [Visão geral abrangente sobre GQL no blog da NebulaGraph](https://www.nebula-graph.io/posts/An_Comprehensive_Overview_of_the_Standard_Graph_Query_Language)
- [Guia de linguagem GQL no Microsoft Fabric](https://learn.microsoft.com/en-us/fabric/graph/gql-language-guide)

---

## Tabela Comparativa Resumida (SSOT Factual)

| Banco de Dados | Licença | Linguagem de Consulta | Multimodelo | Suporte Vetorial | Distribuído / Embarcado | IA / GraphRAG |
| --- | --- | --- | --- | --- | --- | --- |
| Neo4j | `AGPLv3` / Comercial | `Cypher 25` (`GQL` em andamento) | Não (grafo + vetor) | Nativo (`VECTOR` 1ª classe) | Distribuído (Enterprise) | Forte (`ai.*`, GenAI Plugin, GraphRAG) |
| Amazon Neptune | Proprietária (AWS) | `openCypher` / `Gremlin` / `SPARQL` | Propriedades + `RDF` | Nativo (Analytics, 1 índice/grafo) | Gerenciado (AWS) | Em crescimento (Bedrock, Flexible GraphRAG) |
| ArangoDB | `BSL 1.1` (v3.12+; 100 GB Community) | `AQL` | Sim (doc/grafo/KV/vetor/FTS) | Nativo (`FAISS`) | Distribuído (`SmartGraphs`) | Forte (`HybridGraphRAG`, Arango AI Suite) |
| Apache AGE | `Apache 2.0` | `openCypher` + SQL | Grafo + Relacional | Via `pgvector` (separado) | Vertical / `Citus` | Mínimo (via ecossistema PostgreSQL) |
| Memgraph | `BSL 1.1` / `MEL` | `openCypher` | Não (apenas grafo) | Nativo (otimizado na v3.3) | *In-memory* / HA (sem sharding) | Em crescimento (`AI Graph Toolkit`, `MCP`) |
| NebulaGraph | `Apache 2.0` / Comercial | `nGQL` / `GQL` (Enterprise) | Não (apenas grafo) | Nativo (Enterprise v5.1+) | Distribuído (*shared-nothing*) | Em crescimento (`MCP Server`, `LangChain`) |
| SurrealDB | `BSL 1.1` (+ Additional Use Grant → `Apache 2.0`) | `SurrealQL` | Sim (doc/grafo/KV/vetor/TS) | Nativo (v3.0) | Distribuído e modo embarcado | Forte (`Context Graphs` para agentes) |
| Kuzu | `MIT` | `Cypher` (`openCypher`) | Não (grafo + vetor + FTS) | Embutido | Apenas embarcado (projeto arquivado; fork `RyuGraph`) | Mínimo (via bindings) |
| FalkorDB | `SSPLv1` (SDK em `MIT`) | `Cypher` (`openCypher` completo) | Não (grafo via módulo Redis) | Nativo | Distribuído (via Redis + `GraphBLAS`) | Forte (`GraphRAG-SDK`, `LangChain`) |
| TigerGraph | Proprietária (300 GB Community, sem benchmarks) | `GSQL` / `openCypher` / `GQL` | Não (grafo + vetor) | Nativo (`TigerVector`) | Distribuído (`MPP`, `Savanna`) | Forte (`Agentic AI`, busca híbrida) |
