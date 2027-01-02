# Relatório de Pesquisa Prévia e Avaliação de Valor do Artigo `ANGS` (*AI-Native Graph Spec*)

> Avaliação histórica da versão que propunha Git como Event Store. O [ensaio atual](../angs-essay.md) usa o Git como histórico de versões.

**Objeto da pesquisa:** `angs-essay.md` — *"ANGS (AI-Native Graph Spec) — Gestão de Especificações e Coordenação de Agentes por Meio de Estrutura de Grafo"*
**Premissa:** posicionado como sequência e extensão do `ANMS v0.33` (1º artigo)
**Data da pesquisa:** 2026-03-08

---

## 1. Premissas e Restrições da Pesquisa

Este relatório foi elaborado mediante leitura integral e direta de `angs-essay.md`, conduzindo uma pesquisa de estado da arte sob as seguintes perspectivas:

- Estudos prévios sobre `GraphDB × gestão de especificações`
- Comparação com tecnologias consolidadas de `CQRS` / `Event Sourcing`
- Casos prévios de aplicação da teoria das categorias (*Category Theory*) a especificações de software e design de sistemas
- Estudos prévios sobre multiagentes + gestão de contexto em LLMs (herdando os resultados já levantados no relatório do 1º artigo)

**Informações não verificadas:** autor, afiliação, veículo de publicação e existência de revisão por pares (*peer review*) do artigo. Não são feitas menções a esses itens.

---

## 2. Visão Geral do Artigo

### 2.1 Formulação do Problema

O `ANMS` tem como premissa de design que uma única especificação cabe na janela de contexto da IA, mas em software de grande porte essa premissa rompe-se por duas razões: o limite do tamanho de contexto e a gestão de grandes conjuntos de especificações. O artigo adota a postura de reconhecer frontalmente essa ruptura antes de apresentar sua solução.

### 2.2 Núcleo da Proposta (4 Princípios de Design)

| # | Princípio | Conteúdo |
| --- | --- | --- |
| 1 | `GraphDB` = camada `Framework` | Tornar a implementação de banco de dados substituível via `DIP`; o importante é a estrutura de dados |
| 2 | Relação triangular de três categorias | Conceituar Markdown ( $\mathcal{M}$ ) / GraphDB ( $\mathcal{G}$ ) / Git ( $\mathcal{V}$ ) com teoria das categorias, conectando-os por 6 funtores |
| 3 | MD é uma visualização (*view*) | O corpo da especificação é $\mathcal{G} \times \mathcal{V}$; o MD é apenas um resultado de renderização |
| 4 | `CQRS` | Git = *Event Store*, GraphDB = *Read Model*; versionamento delegado ao Git |

### 2.3 Fluxo Geral

**Large_Scale_ANMS_Architecture:**

```mermaid
flowchart TD
    Input["Especificacao em Grande Escala<br/>centenas a milhares de requisitos"]:::stable
    Step1["Etapa 1 Divisao e Nomeacao<br/>ID atribuido a todos os elementos<br/>FR/CMP/SC/ADR/DGM/GLO"]:::stable2
    Step2["Etapa 2 Construcao do Grafo<br/>Armazenamento no GraphDB<br/>SpecNode + SpecEdge"]:::mid
    Organizer["Etapa 3 Organizacao<br/>Organizer Agent<br/>Extracao de subgrafos"]:::agent
    Distribute["Etapa 4 Distribuicao<br/>Minimizacao via Funtor Esquecido<br/>Envio a cada subagente"]:::flex
    Render["Etapa 5 Renderizacao<br/>Geracao de MD<br/>Apenas para revisao humana"]:::meta
    Git["Git<br/>Event Store<br/>Lado de escrita CQRS"]:::git

    Input -->|entrada| Step1
    Step1 -->|estruturado| Step2
    Step2 -->|consultado| Organizer
    Organizer -->|distribuido| Distribute
    Distribute -->|revisado| Render
    Step2 ---|versionado_por| Git

    classDef stable fill:#1a5276,stroke:#333,color:#fff
    classDef stable2 fill:#2e86c1,stroke:#333,color:#fff
    classDef mid fill:#48c9b0,stroke:#333,color:#000
    classDef agent fill:#af7ac5,stroke:#333,color:#fff
    classDef flex fill:#e74c3c,stroke:#333,color:#fff
    classDef meta fill:#d5dbdb,stroke:#333,color:#000
    classDef git fill:#f9e79f,stroke:#333,color:#000
```

---

## 3. Resultados da Pesquisa Prévia

### 3.1 `CQRS` / `Event Sourcing` (Tecnologia Prévia Consolidada)

O `CQRS` (*Command Query Responsibility Segregation*) é um padrão arquitetural consolidado, proposto por Greg Young [1](https://learn.microsoft.com/en-us/dotnet/architecture/microservices/microservice-ddd-cqrs-patterns/eshoponcontainers-cqrs-ddd-microservice#additional-resources) e difundido por Martin Fowler [2](https://martinfowler.com/bliki/CQRS.html).

Em implementações de `CQRS` combinadas com o padrão `Event Sourcing` [3](https://learn.microsoft.com/en-us/azure/architecture/patterns/cqrs), o *Event Store* atua como modelo de escrita e fonte única da verdade, enquanto o *Read Model* gera visualizações materializadas a partir desses eventos, otimizando a estrutura conforme os requisitos de consulta e exibição.

A correspondência proposta pelo artigo — "Git = *Event Store*, GraphDB = *Read Model*" — aplica diretamente esse padrão consolidado de `CQRS` + `Event Sourcing`, não havendo ineditismo no padrão em si. Contudo, atribuí-lo ao Git como sistema de versionamento já existente (a ideia de "reutilizar o Git como *Event Store*") constitui uma aplicação específica de contexto, distinta das implementações habituais de `CQRS` (que utilizam *message brokers* como Kafka como *Event Store*).

O `CQRS` é adequado a domínios complexos, porém manter modelos separados levanta a questão de como preservar sua consistência e amplia o risco de consistência eventual (*eventual consistency*); para a maioria dos sistemas, o `CQRS` introduz complexidade e riscos excessivos. Essa advertência de Fowler é uma crítica diretamente aplicável à proposta e será retomada mais adiante neste relatório.

### 3.2 `GraphDB × Gestão de Especificações` e Grafos de Conhecimento

Já foi demonstrado que grafos de conhecimento em sistemas corporativos de perguntas e respostas baseados em LLMs oferecem um arcabouço formal para avaliar a validade das consultas geradas pelos modelos e atuam como fonte de confiança. A ideia de utilizar um GraphDB como "memória estrutural" de especificações alinha-se a essa linha de pesquisa de grafos de conhecimento + LLM [8](https://www.sciencedirect.com/science/article/pii/S1570826824000441).

Entretanto, o artigo propõe o "GraphDB como sistema de gestão de especificações", finalidade distinta do uso convencional de "GraphDB para consultas semânticas sobre dados existentes" (grafos de conhecimento tradicionais). Dentro do escopo desta pesquisa, não foram identificadas propostas prévias com essa finalidade exata.

O artigo *"Codified Context Infrastructure"* [6](https://arxiv.org/abs/2602.20478) demonstrou, em um projeto C# de 108.000 linhas, a construção de uma base de conhecimento em memória fria composta por 34 especificações sob demanda. Contudo, esse estudo adota uma arquitetura de consulta sob demanda ("modelo de gavetas"), sem chegar à proposta deste artigo de modelar dependências entre elementos de especificação em um GraphDB.

### 3.3 Aplicações Prévias da Teoria das Categorias (*Category Theory*) a Especificações de Software

Existem pesquisas acadêmicas prévias aplicando teoria das categorias a especificações de software.

Na teoria das especificações algébricas — uma das abordagens matemáticas mais relevantes para tipos abstratos de dados e especificações de sistemas de software — discute-se o papel central da teoria das categorias na construção de arcabouços lógicos unificados de especificação, semântica composicional e especificação/modelagem de sistemas concorrentes (Ehrig et al., 1998, ref. 4).

Na aplicação da teoria das categorias à engenharia de sistemas [5](https://doi.org/10.1109/OJSE.2024.3432570), funtores são definidos como transformações de conhecimento de uma categoria para outra, atuando sobre categorias como operadores preservadores de estrutura, de modo análogo a funções operando sobre conjuntos. Esse arcabouço é matematicamente isomorfo à estrutura de três categorias do artigo.

A originalidade do artigo reside em aplicar a teoria das categorias a um **conjunto de ferramentas existentes já implementadas** (`Markdown` / `GraphDB` / `Git`) e em formalizar a "violação da condição de comutatividade = bug" como uma verificação prática de consistência. Nos métodos formais puros (como Ehrig et al.), não há esse mapeamento direto para ferramentas de engenharia concretas.

### 3.4 Aplicação do Funtor Esquecido (*Forgetful Functor*) à Gestão de Contexto

O funtor esquecido é um conceito padrão da teoria das categorias (um funtor que "esquece" parte da estrutura), com definição matemática consolidada.

O artigo o emprega como modelo matemático da operação de "remover detalhes desnecessários do grafo completo para entregar contexto mínimo a cada subagente". No escopo desta pesquisa, não foram identificadas propostas prévias explícitas com esse uso (funtor esquecido = operação de redução de contexto para LLMs). Reconhece-se, portanto, originalidade nessa correspondência aplicada ao problema de engenharia de minimização de contexto para agentes de IA.

### 3.5 Teoria dos Estágios de Abstração na História da Programação

A tabela geracional de abstração apresentada na Seção 6 ("Posicionamento na História da Programação": código de máquina → C → C++ → Java/Python → FW/DSL → AI Code) é um enquadramento histórico já presente em textos célebres (como os de Martin Fowler), havendo diversas formulações anteriores. Contudo, a estrutura argumentativa que posiciona o `ANMS` na sequência das "restrições introduzidas em cada estágio de abstração" é uma construção própria deste artigo.

### 3.6 Coordenação Multiagente e Gestão de Especificações

Estudos de manifestos [7](https://arxiv.org/abs/2509.14744) e de infraestrutura de contexto [6](https://arxiv.org/abs/2602.20478) documentam práticas de organização de instruções para agentes. O artigo responde adequadamente a esse diagnóstico com a arquitetura concreta de `GraphDB + Organizer Agent`, apresentando boa correspondência entre o problema identificado e a solução proposta.

---

## 4. Mapeamento de Originalidade por Componente frente ao Estado da Arte

**Component_Novelty_Map:**

```mermaid
graph TD
    subgraph Established["Tecnologias Previas Consolidadas (sem ineditismo)"]
        E1["CQRS + Event Sourcing<br/>Greg Young / Fowler"]:::existing
        E2["Clean Architecture DIP<br/>Robert C. Martin"]:::existing
        E3["Teoria das Categorias (incl. Funtor Esquecido)<br/>Eilenberg, MacLane 1945+"]:::existing
        E4["GraphDB<br/>Neo4j etc. anos 2000+"]:::existing
    end

    subgraph Prior_Application["Aplicacoes Semelhantes Previas (sobreposicao parcial)"]
        P1["Teoria das Categorias x Especificacao Algebrica<br/>Ehrig et al. 1998"]:::prior
        P2["Teoria das Categorias x Engenharia de Sistemas<br/>Dickerson et al. 2024"]:::prior
        P3["GraphRAG + LLM<br/>Microsoft 2024"]:::prior
        P4["Codified Context Infrastructure<br/>arXiv:2602.20478, 2026"]:::prior
    end

    subgraph Novel["Combinacoes Originais Deste Artigo"]
        N1["Reutilizacao do Git como Event Store<br/>(Especializacao de CQRS em Git)"]:::novel
        N2["Relacao triangular M/G/V<br/>(Mapeamento categorico para ferramentas reais)"]:::novel
        N3["Funtor Esquecido = Minimizacao de Contexto<br/>(Correspondencia categorica para LLMs)"]:::novel
        N4["Unificacao Camadas STFB x Direcao CA<br/>(Integracao em nivel de schema)"]:::novel
        N5["Argumentacao posicionando ANMS na historia<br/>dos estagios de abstracao"]:::novel
    end

    E1 -->|aplicado_a| N1
    E3 -->|aplicado_a| N2
    E3 -->|aplicado_a| N3
    E2 -->|unificado_com| N4
    P1 -->|sobreposicao_parcial| N2

    classDef existing fill:#95a5a6,stroke:#333,color:#000
    classDef prior fill:#2e86c1,stroke:#333,color:#fff
    classDef novel fill:#FF8C00,stroke:#333,color:#000
```

---

## 5. Avaliação da Originalidade de Design

### 5.1 Elementos de Alta Originalidade

#### 5.1.1 Relação Triangular de Três Categorias (`M`–`G`–`V`) e `CQRS` Especializado em Git

Formalizar Markdown, GraphDB e Git como três categorias dispostas não linearmente, mas em relação triangular (com funtores bidirecionais em todas as arestas entre $\mathcal{M}$, $\mathcal{G}$ e $\mathcal{V}$), é original. Em especial, definir os caminhos diretos $J: \mathcal{V} \to \mathcal{G}$ (`rebuild` direto Git → GraphDB) e $K: \mathcal{G} \to \mathcal{V}$ (`snapshot` direto GraphDB → Git) para remover o MD do papel de gargalo traz uma perspectiva ausente em arquiteturas convencionais de gestão documental.

A formulação da condição de comutatividade $F \circ H \cong J$ ("o caminho mediado por MD e o caminho direto produzirem o mesmo resultado garante consistência") destaca-se por explicitar matematicamente um critério prático e rigoroso de verificação em nível de implementação.

#### 5.1.2 Virada Epistemológica: "MD é Apenas uma Visualização"

A tese de que "Markdown não é o corpo da especificação, mas um resultado de renderização a partir de $\mathcal{G} \times \mathcal{V}$ (categoria produto)" propõe uma mudança epistemológica essencial no desenvolvimento com IA. Todo o ecossistema atual de arquivos de configuração agêntica (incluindo `CLAUDE.md` e `AGENTS.md`) coloca o próprio arquivo Markdown no centro da arquitetura. O artigo inverte essa premissa. Caso sua validade seja comprovada em implementação, pode representar uma mudança de paradigma na filosofia de configuração de agentes.

#### 5.1.3 Unificação das Direções de Dependência de `STFB` e `CA` e Embutimento no Schema do Grafo

A percepção de que o `STFB` do 1º artigo (princípio de ordenação de capítulos) e a direção de dependência da Clean Architecture apontam "essencialmente na mesma direção", materializada no schema do grafo por meio dos 3 valores da restrição `direction` (`forward` / `trace` / `meta`), é original. Com isso, a filosofia de design (`STFB` + `CA`) passa a ser imposta no nível da estrutura de dados. A analogia de que o schema restringe princípios de design assim como um sistema de tipos restringe operações de memória é logicamente consistente.

#### 5.1.4 Arcabouço de Derivação de Algoritmos a Partir de 4 Pares de Operações Cognitivas

Os "4 pares de operações cognitivas fundamentais para operar especificações" (divisão/nomeação → analogia/contraste → indução/dedução → concretização/abstração) são organizados em uma tabela de correspondência com operações em grafos (criação de nós, clusterização, análise de impacto e funtor esquecido). No escopo desta pesquisa, não se encontrou proposta semelhante de derivação de algoritmos a partir desse modelo cognitivo.

### 5.2 Elementos Resultantes de Aplicação ou Combinação de Tecnologias Existentes (com Estado da Arte Prévio, sem Caráter Pejorativo)

- Padrão `CQRS` + `Event Sourcing` em si (Greg Young, a partir da década de 2010)
- `Clean Architecture DIP` em si (Martin, 2012)
- Definição matemática do funtor esquecido (*Forgetful Functor*)
- `GraphDB` em si (Neo4j etc.)
- Aplicação de teoria das categorias a especificações algébricas (Ehrig et al., 1998)

---

## 6. Avaliação Multifacetada de Valor

### 6.1 Pontos Fortes e Eficácia

**Honestidade na formulação do problema:** a estrutura que começa reconhecendo de forma autocrítica as limitações do 1º artigo (limites de escala de arquivo único) antes de desenvolver a proposta confere alta integridade científica ao texto.

**Coerência matemática:** a definição da condição de comutatividade $F \circ H \cong J$ na estrutura de três categorias pode funcionar como critério concreto de verificação em implementação ("quando surgir um bug, verificar se essa comutatividade foi violada"). É raro que uma proposição formal conecte-se tão diretamente a um mecanismo prático de diagnóstico.

**Solução estrutural de escalabilidade:** diante do problema comprovado de que manifestos em arquivo único não escalam em projetos grandes e multiagente, o artigo responde com uma arquitetura concreta (schema de grafo + extração de subgrafos pelo organizador) cuja granularidade é proporcional à granularidade do problema.

**Poder persuasivo do argumento da "inseparabilidade entre abstração e restrições":** a sistematização da Seção 6 ("preço da abstração e restrições introduzidas em cada geração da programação") funciona como fundamentação sólida de que o `ANMS` é uma proposta historicamente coerente, possuindo valor independente.

### 6.2 Desafios, Restrições e Riscos

**Complexidade de implementação:** a advertência de Martin Fowler — de que embora o `CQRS` sirva a domínios complexos, na maioria dos sistemas acrescenta complexidade e risco excessivos — aplica-se diretamente a esta proposta. Uma arquitetura de quatro componentes (`GraphDB` + `Git` + `Organizer Agent` + `Markdown Renderer`) implica custos de adoção ordens de grandeza superiores aos de um único arquivo Markdown.

**Ausência de dados empíricos:** trata-se de um artigo conceitual de design, desacompanhado de implementação ou validação prática. Afirmações como "violação de comutatividade = bug" e "minimização pelo funtor esquecido contorna a janela de contexto" permanecem propostas teóricas sem verificação empírica.

**Desalinhamento semântico ao tratar o Git como *Event Store*:** no `CQRS`, um *Event Store* é um log *append-only* de eventos de domínio otimizado para reprodução (*replay*) de estados passados. Já um commit do Git registra "alterações em arquivos de especificação", cuja granularidade difere de eventos de domínio. O artigo não discute explicitamente os problemas que esse desalinhamento semântico pode gerar na implementação.

**Rigor no uso da teoria das categorias:** o artigo não inclui prova formal de que $\mathcal{M}$, $\mathcal{G}$ e $\mathcal{V}$ satisfazem os axiomas de categoria (objetos, morfismos, associatividade da composição e existência de identidades). Em particular, não é trivial que a composição de morfismos (`diff`) em $\mathcal{V}$ (Git) obedeça aos axiomas categóricos. A ambiguidade entre usar a teoria das categorias como "ferramenta de conceituação" ou "ferramenta de garantia formal" pode fragilizar o posicionamento do artigo.

**Implicações práticas de "MD é apenas uma visualização":** embora arquiteturalmente válida, essa premissa choca-se com o fato de que os agentes de IA atuais (incluindo o Claude Code) são projetados tendo o Markdown como entrada principal. Sem agentes capazes de consumir consultas de GraphDB diretamente, a eficácia prática do design depende de premissas tecnológicas futuras.

---

## 7. Continuidade e Descontinuidade em Relação ao 1º Artigo

**Continuity_Discontinuity:**

```mermaid
graph LR
    subgraph Paper1["1o Artigo (ANMS v0.33)"]
        P1_STFB["STFB<br/>Principio de capitulos derivado do SDP"]:::p1
        P1_Hybrid["EARS + Gherkin + Mermaid<br/>Notacao hibrida"]:::p1
        P1_Scope["Escopo: projeto unico<br/>1 janela de contexto"]:::p1
        P1_MD["Posiciona Markdown no centro"]:::p1
    end

    subgraph Paper2["2o Artigo (Escala em Grande Porte)"]
        P2_STFB["Embute STFB no schema de grafo<br/>(heranca e extensao)"]:::p2
        P2_Graph["GraphDB + Git + Organizer<br/>(nova adicao)"]:::p2
        P2_Scope["Escopo: grande porte multiagente<br/>(expansao de escopo)"]:::p2
        P2_MD["Markdown e apenas uma View<br/>(mudanca de paradigma)"]:::p2_break
    end

    P1_STFB -->|estende| P2_STFB
    P1_Hybrid -->|inalterado| P2_STFB
    P1_Scope -->|contradiz_e_resolve| P2_Scope
    P1_MD -->|rompe_com| P2_MD

    classDef p1 fill:#2e86c1,stroke:#333,color:#fff
    classDef p2 fill:#27ae60,stroke:#333,color:#fff
    classDef p2_break fill:#e74c3c,stroke:#333,color:#fff
```

O maior ponto de descontinuidade é a virada de "colocar o Markdown no centro" para "Markdown é apenas uma *View*". O 1º artigo teve como eixo central consolidar todas as informações em um único arquivo Markdown; o 2º artigo desloca esse centro para $\mathcal{G} \times \mathcal{V}$ (`GraphDB × Git`). Trata-se não de uma extensão linear, mas de uma inversão de premissas, contendo aspectos incompatíveis com a arquitetura do 1º artigo.

---

## 8. Posicionamento

**Positioning_Map:**

```mermaid
graph TD
    subgraph Formal_Methods["Metodos Formais (alto rigor, alto custo)"]
        FM["Notacao Z / Alloy / TLA+<br/>Premissa de prova matematica"]:::formal
        CT_Spec["Teoria das Categorias x Especificacao Algebrica<br/>Ehrig et al. 1998"]:::formal
    end

    subgraph Engineering_Patterns["Padroes de Engenharia (pratico, custo medio)"]
        CQRS_ES["CQRS + Event Sourcing<br/>Greg Young"]:::pattern
        CA["Clean Architecture<br/>R.C. Martin"]:::pattern
        GraphRAG["GraphRAG<br/>Microsoft 2024"]:::pattern
    end

    subgraph Agentic_Context["Gestao de Contexto Agentico (pratico, baixo custo)"]
        AGENTS["AGENTS.md<br/>60.000+ repos"]:::agent
        CLAUDE_md["CLAUDE.md tipico<br/>Hierarquia rasa"]:::agent
        Codified["Codified Context<br/>arXiv:2602"]:::agent
    end

    subgraph This_Paper["Posicao Deste Artigo"]
        ANGS_pos["ANGS<br/>Teoria de design integrando Teoria das Categorias,<br/>Padroes de Engenharia e Coordenacao Agentica"]:::anms
    end

    CT_Spec -->|herda conceitos categoricos| ANGS_pos
    CQRS_ES -->|aplica CQRS| ANGS_pos
    CA -->|aplica DIP| ANGS_pos
    GraphRAG -->|alinhamento GraphDB + LLM| ANGS_pos
    Codified -->|alinhamento de problema| ANGS_pos

    classDef formal fill:#8e44ad,stroke:#333,color:#fff
    classDef pattern fill:#2e86c1,stroke:#333,color:#fff
    classDef agent fill:#27ae60,stroke:#333,color:#fff
    classDef anms fill:#FF8C00,stroke:#333,color:#000
```

O artigo propõe atravessar simultaneamente três domínios: "rigor dos métodos formais", "praticidade dos padrões de engenharia" e "realismo da coordenação de agentes". Essa travessia, por si só, constrói um posicionamento único — mas também expõe a proposta a críticas simultâneas dos especialistas de cada área ("rigor insuficiente", "complexidade excessiva" e "distanciamento das ferramentas atuais").

---

## 9. Resumo Comparativo com Pesquisas Prévias

**Legenda:** ◎ = forte, ○ = presente, △ = limitado, ✗ = ausente, segundo a avaliação qualitativa deste relatório.

| Eixo de Comparação | IEEE 29148 | `arc42` | `Codified Context` | `GraphRAG` | **Este Artigo** |
| --- | :---: | :---: | :---: | :---: | :---: |
| Suporte a grande escala | ○ | ○ | ◎ | ◎ | **◎ (como teoria de design)** |
| Coordenação de agentes de IA | ✗ | ✗ | ○ | △ | **◎ (como teoria de design)** |
| Gestão de dependências entre elementos de especificação | ○ | △ | △ | ✗ | **◎ (schema em GraphDB)** |
| Integração com controle de versões | ✗ | ✗ | △ | ✗ | **◎ (Git = Event Store)** |
| Explicitação de fundamentos matemáticos | ○ | ✗ | ✗ | ✗ | **○ (teoria das categorias, porém informal)** |
| Baixo custo de implementação | △ | ○ | △ | △ | **✗ (alto custo)** |
| Comprovação empírica | ◎ | ◎ | ◎ | ◎ | **✗ (apenas teoria de design)** |

---

## 10. Conclusão

### 10.1 Resumo da Pesquisa Prévia

| Perspectiva da Pesquisa | Resultado Verificado |
| --- | --- |
| Propostas prévias com o mesmo conceito | Não identificadas (combinação de estrutura triangular de 3 categorias + integração `STFB` + `CQRS` especializado em Git) |
| Tecnologias prévias individuais de cada componente | Todas existem (`CQRS` / `DIP` / teoria das categorias / funtor esquecido / GraphDB) |
| Precedentes de teoria das categorias × especificação de software | Existem aplicações a especificações algébricas (anos 1990+), mas sem mapeamento direto a ferramentas de implementação |
| Precedentes de funtor esquecido × gestão de contexto de LLM | Nenhuma proposta equivalente identificada |
| Estudos prévios alinhados ao mesmo diagnóstico de problema | `arXiv:2509.14744`, `arXiv:2602.20478` etc. |

### 10.2 Síntese da Avaliação de Valor

O artigo apresenta **alta originalidade e consistência como filosofia de design, atacando um problema real (escalabilidade de especificações em grande porte e coordenação de agentes)**.

Três aspectos merecem destaque especial: primeiro, a integridade da narrativa ao reconhecer de forma autocrítica os limites do 1º artigo antes de apresentar a arquitetura; segundo, a formalização matemática da consistência pela condição de comutatividade ($F \circ H \cong J$), capaz de operar como critério de verificação em nível de implementação; e terceiro, o enquadramento do `ANMS` na história dos estágios de abstração da programação, demonstrando logicamente a coerência histórica da proposta.

Por outro lado, permanecem como desafios centrais o custo de implementação e a complexidade inerente ao `CQRS`, o distanciamento entre a tese "MD é apenas uma *View*" e as ferramentas atuais, a ambiguidade no grau de rigor da teoria das categorias e a ausência de dados empíricos. O artigo tem valor como teoria de design, mas ainda não explicita o próximo passo para validar esse valor em implementação.

Em relação ao 1º artigo (`ANMS v0.33`), esta proposta não é uma mera extensão, mas uma inversão da premissa fundamental de "posicionar o MD no centro". Nesse aspecto, embora pareçam contínuos, os dois artigos são epistemologicamente descontínuos.

---

## Referências (Fontes Externas Consultadas Neste Relatório)

1. Young, G. *"CQRS Documents"* — *Command Query Responsibility Segregation* (proponente do conceito)
2. Fowler, M. [Artigo bliki: CQRS por Martin Fowler](https://martinfowler.com/bliki/CQRS.html)
3. Microsoft Azure Architecture Center. *"CQRS Pattern"*
4. Ehrig, H. et al. *"Applications of Category Theory to the Area of Algebraic Specification in Computer Science."* Applied Categorical Structures, 1998.
5. Dickerson, C.E. et al. *"Architecture, Analysis, and Design of Systems Using Extensions of Category Theory."* IEEE Open Journal of Systems Engineering, 2024.
6. `arXiv:2602.20478` *"Codified Context: Infrastructure for AI Agents in a Complex Codebase"*, 2026.
7. `arXiv:2509.14744` *"On the Use of Agentic Coding Manifests: An Empirical Study of Claude Code"*, 2025.
8. Sequeda, J. et al. *"Knowledge Graphs as a source of trust for LLM-powered enterprise question answering."* Web Semantics, 2025.
