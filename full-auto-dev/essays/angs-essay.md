# ANGS (*AI-Native Graph Spec*) — Gestão de Especificações e Coordenação de Agentes por Meio de Estrutura de Grafo

> **Status:** Rascunho (versão alfa em elaboração).

## Resumo (*Abstract*)

No desenvolvimento orientado por IA, as especificações compõem uma hierarquia em três níveis de acordo com o porte do projeto: `ANMS` (*AI-Native Minimal Spec*: arquivo único), `ANPS` (*AI-Native Plural Spec*: divisão em múltiplos arquivos) e `ANGS` (*AI-Native Graph Spec*: baseado em GraphDB), todos compartilhando o princípio de design `STFB` (topo rígido, base flexível). O `ANMS` atende a escalas que cabem em uma única janela de contexto, enquanto o `ANPS` atende a projetos de médio porte que não cabem em uma janela única, mas dispensam GraphDB [1]. Este artigo propõe o terceiro nível: o `ANGS`. A estrutura linear em Markdown do `ANMS` e do `ANPS` não consegue gerenciar as relações de dependência entre elementos de especificação em software de grande porte. O `ANGS` é um design para gerenciar especificações de grande porte preservando a estrutura hierárquica (`STFB`) do `ANMS`. Seu núcleo concentra-se em quatro princípios de design: (1) conceituar os três elementos — Markdown, GraphDB e Git — como uma relação triangular em teoria das categorias; (2) Markdown não é um ponto intermediário, mas uma visualização (*view*); (3) o GraphDB não precisa de recurso de versionamento, delegando a gestão de histórico ao Git; e (4) o GraphDB é apenas a camada `Framework` da Clean Architecture, tornando-se substituível via `DIP`. Com base nesses princípios, definimos um schema de grafo que unifica as camadas `STFB` e a direção de dependência da Clean Architecture, e demonstramos o mecanismo de minimização de contexto por meio do funtor esquecido (*forgetful functor*) da teoria das categorias e a extração de subgrafos pelo agente organizador (*organizer agent*).

## Palavras-Chave (*Keywords*)

ANGS, ANMS, STFB, GraphDB, Category Theory, Clean Architecture, Multi-Agent, Specification Management

---

## 1. Introdução — Os Limites do `ANMS`

### 1.1 Premissas de Design do `ANMS`

O `ANMS` (*AI-Native Minimal Spec*) é um template de especificação voltado ao desenvolvimento orientado por IA [1]. Sua estrutura de capítulos `STFB` (*Stable Top, Flexible Bottom* — topo rígido, base flexível) controla estruturalmente o raio de propagação das mudanças, enquanto a notação híbrida de `EARS`, `Gherkin` e `Mermaid` concilia rigor lógico e sincronização visual de design.

O `ANMS` é otimizado para software de pequeno a médio porte. Sua premissa de design é que "uma única especificação cabe na janela de contexto da IA". Para projetos de médio porte, o `ANPS` (*AI-Native Plural Spec*) estende essa premissa por meio da divisão em múltiplos arquivos, mas ainda depende da estrutura linear do Markdown.

### 1.2 Desafios em Software de Grande Porte

Em software de grande porte, essa premissa falha por dois motivos:

| # | Desafio | Descrição |
| --- | --- | --- |
| 1 | Limite do tamanho de contexto | A totalidade de uma especificação de grande porte não cabe na janela de contexto de um LLM |
| 2 | Gestão de grandes conjuntos de especificações | É impossível rastrear manualmente as dependências entre centenas ou milhares de requisitos, componentes e cenários |

### 1.3 Objetivo Deste Artigo

O objetivo deste artigo é apresentar um design para a gestão de especificações e a coordenação de agentes em projetos de grande porte, mantendo a estrutura hierárquica `STFB` do `ANMS`.

### 1.4 Relação com o Primeiro Artigo — O que Muda e o que Não Muda

O primeiro artigo [1] adotou como conceito básico de estruturação de especificações a consolidação de todas as informações em um único arquivo Markdown. Este artigo transfere o corpo da especificação de $\mathcal{M}$ (Markdown) para $\mathcal{G}$ (GraphDB) e redefine o Markdown como uma visualização (*view*). Trata-se de uma extensão que eleva em um nível o grau de abstração do meio de representação, herdando intacta a estrutura `STFB × direção de dependência da CA` do primeiro artigo.

**O que muda — Meio de representação:**

Em grande escala, a estrutura linear do Markdown não consegue expressar plenamente as dependências entre elementos da especificação. Como o GraphDB permite modelar dependências diretamente por meio de nós e arestas, é possível gerenciar especificações em um nível de abstração superior ao do Markdown. Essa elevação de abstração é o núcleo da escalabilidade em grande porte.

**O que não muda — Estrutura `STFB × direção de dependência da CA`:**

Por outro lado, a estrutura interna da especificação — isto é, a composição hierárquica `STFB` e a direção de dependência da Clean Architecture — permanece idêntica à do primeiro artigo. O princípio "camadas inferiores flexíveis dependem de camadas superiores estáveis", antes expresso pela ordem dos capítulos em Markdown, é reimplementado como restrições de `direction` (`forward` / `trace` / `meta`) no schema do grafo. O recipiente muda, mas a estrutura dentro do recipiente permanece a mesma.

| Aspecto | `ANMS` (1º Artigo) | `ANPS` | `ANGS` (Este Artigo) |
| --- | --- | --- | --- |
| Meio de representação | Arquivo Markdown único | Múltiplos arquivos Markdown + `Common Block` | GraphDB + Git (MD como visualização) |
| Estrutura interna da especificação | `STFB × direção de dependência CA` | `STFB × direção de dependência CA` (idêntica) | `STFB × direção de dependência CA` (idêntica) |
| Porte aplicável | Escala que cabe em 1 janela de contexto | Não cabe em 1 janela, mas dispensa GraphDB (médio porte) | Grande porte |
| Relação | — | Extensão do `ANMS` por divisão de arquivos | Alternativa com maior nível de abstração (não antagônica) |

Os três níveis são escolhidos conforme a escala do projeto. O `ANPS` é o estágio intermediário que preenche a lacuna entre `ANMS` e `ANGS`, atendendo a projetos de médio porte por meio de gestão de arquivos com `Common Block` e divisão por capítulos (`spec-foundation` / `spec-architecture`).

---

## 2. Princípios de Design

### 2.1 Conceituação da Gestão de Especificações com Teoria das Categorias

Definimos os três elementos envolvidos na gestão de especificações — Markdown, Git e GraphDB — como três categorias na teoria das categorias.

| Categoria | Objeto de Gestão | Objetos (*Objects*) | Morfismos (*Morphisms*) |
| --- | --- | --- | --- |
| $\mathcal{M}$ (Markdown) | Representação (*view*) | Seções de especificação com ID | Referências cruzadas entre seções |
| $\mathcal{G}$ (GraphDB) | Estrutura (eixo espacial) | Nós = elementos de especificação | Arestas = relações de dependência |
| $\mathcal{V}$ (Git) | Evolução (eixo temporal) | Commits = snapshots | Diffs = transições históricas |

O ponto essencial é que esses elementos não formam uma linha $\mathcal{V} \leftrightarrow \mathcal{M} \leftrightarrow \mathcal{G}$, mas sim uma relação triangular.

**Three_Categories:**

```mermaid
flowchart TB
    cat_M["Category M<br/>Markdown<br/>Objects = Especificacoes<br/>Morphisms = Referencias"]
    cat_G["Category G<br/>GraphDB<br/>Objects = Nos<br/>Morphisms = Arestas"]
    cat_V["Category V<br/>Git<br/>Objects = Commits<br/>Morphisms = Diffs"]

    cat_M -->|F parse| cat_G
    cat_G -->|G render| cat_M
    cat_V -->|H checkout| cat_M
    cat_M -->|H_inv commit| cat_V
    cat_V -->|J rebuild| cat_G
    cat_G -->|K snapshot| cat_V

    style cat_M fill:#2e86c1,stroke:#333,color:#fff
    style cat_G fill:#48c9b0,stroke:#333,color:#000
    style cat_V fill:#f9e79f,stroke:#333,color:#000
```

O diagrama acima demonstra que as três categorias formam um triângulo no qual existem funtores bidirecionais entre qualquer par de categorias. Os seis funtores são definidos abaixo:

| Funtor | Direção | Significado |
| --- | --- | --- |
| $F: \mathcal{M} \to \mathcal{G}$ | MD → GraphDB | *Parse*: extrai a estrutura do MD e a converte em grafo |
| $G: \mathcal{G} \to \mathcal{M}$ | GraphDB → MD | *Render*: expressa o grafo em formato MD |
| $H: \mathcal{V} \to \mathcal{M}$ | Git → MD | *Checkout*: expande uma versão como MD |
| $H^{-1}: \mathcal{M} \to \mathcal{V}$ | MD → Git | *Commit*: registra alterações do MD como uma versão |
| $J: \mathcal{V} \to \mathcal{G}$ | Git → GraphDB | *Rebuild*: constrói o grafo diretamente a partir de uma versão |
| $K: \mathcal{G} \to \mathcal{V}$ | GraphDB → Git | *Snapshot*: registra o estado do grafo como uma versão |

O núcleo da relação triangular é a existência de caminhos diretos $\mathcal{V} \leftrightarrow \mathcal{G}$ ($J$ e $K$). Em uma relação linear, $\mathcal{M}$ tornaria-se gargalo e ponto único de falha; na relação triangular, Git e GraphDB interagem diretamente sem passar pelo MD.

A condição de comutatividade $F \circ H \cong J$ significa que o caminho intermediado pelo MD (`checkout` → `parse`) e o caminho direto (`rebuild`) retornam o mesmo grafo. Isso atua como diretriz de verificação de que "não há inconsistência entre MD e GraphDB" e serve como critério de teste para validar se as implementações de *parse* e renderização estão corretas.

**Nota sobre o papel da teoria das categorias:** neste design, a teoria das categorias é utilizada como ferramenta de conceituação, e não para demonstrações formais. Ela funciona como uma linguagem para descrever uniformemente as relações entre os três elementos e detectar violações de comutatividade em nível de design. A demonstração rigorosa dos axiomas de categoria (associatividade e existência de identidades) está fora do escopo deste artigo.

### 2.2 Markdown Não é Ponto Intermediário, mas uma Visualização (*View*)

Consequência essencial derivada da relação triangular: o Markdown não é o corpo da especificação.

- O corpo da especificação é $\mathcal{G}$ (GraphDB = estrutura); $\mathcal{V}$ (Git) é apenas um meio para gerenciar a evolução estrutural
- $\mathcal{M}$ (Markdown) é apenas um resultado de renderização a partir de $\mathcal{G}$ — uma visualização (*view*)
- O MD não é obrigatório para a comunicação entre agentes
- Basta renderizar em MD apenas nos momentos de revisão humana

Isso justifica uma arquitetura na qual os agentes operam diretamente sobre o grafo e o MD é gerado somente quando humanos precisam realizar revisão.

### 2.3 A Gestão de Versões do GraphDB é Delegada ao Git

Incorporar recursos de gestão de histórico (como *Temporal Tables*) ao GraphDB torna o schema complexo. Mantém-se o GraphDB focado na consulta à "estrutura atual da especificação", delegando o controle de versões ao Git.

| Responsabilidade | Responsável | Operações |
| --- | --- | --- |
| Gestão de histórico | Git ( $\mathcal{V}$ ) | Registro de alterações e preservação de estados passados |
| Referência estrutural | GraphDB ( $\mathcal{G}$ ) | Travessia estrutural e consultas de dependências |

Quando for necessário consultar um grafo passado, basta restaurá-lo por meio do funtor $J: \mathcal{V} \to \mathcal{G}$ (reconstrução Git → GraphDB) definido na seção 2.1. O Git atua aqui apenas como meio de backup e controle de versões, sem papéis adicionais. Assim, o schema do GraphDB concentra-se exclusivamente na "estrutura atual", simplificando drasticamente o design.

### 2.4 Qualquer GraphDB Serve (Desde que Seja Substituível)

O objetivo deste design é "gestão de requisitos e gestão de configuração"; o GraphDB é apenas um meio para atingir esse objetivo. Seguindo o Princípio da Inversão de Dependência (`DIP`) da Clean Architecture de Robert C. Martin, o GraphDB é tratado como detalhe de implementação da camada `Framework` [2].

**DIP_Architecture:**

```mermaid
flowchart LR
    uc["Use Case<br/>Logica do Organizer"]
    iface["Interface<br/>GraphRepository"]
    impl["Framework<br/>Neo4j ou Memgraph ou outro"]

    uc -->|depende de| iface
    impl -->|implementa| iface

    style uc fill:#2e86c1,stroke:#333,color:#fff
    style iface fill:#48c9b0,stroke:#333,color:#000
    style impl fill:#f9e79f,stroke:#333,color:#000
```

O diagrama acima mostra as dependências baseadas no `DIP`. A camada `Use Case` depende apenas da `Interface` (`GraphRepository`), enquanto implementações concretas de banco de dados (Neo4j, Memgraph etc.) implementam essa interface. A troca de banco de dados não afeta o código do lado dos agentes. O essencial não é a escolha do banco de dados, mas sim a definição da estrutura de dados.

---

## 3. Schema do Grafo — Definição da Estrutura de Dados

A definição da estrutura de dados é o núcleo deste design. Os algoritmos (extração de subgrafos, análise de impacto etc.) derivam da estrutura de dados.

### 3.1 Schema Abstrato — `SpecNode` e `SpecEdge`

A essência de um grafo resume-se a dois elementos: nós e arestas.

**Abstract_Schema:**

```mermaid
classDiagram
    class SpecNode {
        id string
        stfb_layer int
        content_ref string
        content_text string
    }

    class SpecEdge {
        relation string
        direction enum
    }

    SpecEdge --> SpecNode : source
    SpecEdge --> SpecNode : target
```

O diagrama acima apresenta a estrutura abstrata de dados do grafo `ANGS`. Todo nó é um `SpecNode` e toda aresta é uma `SpecEdge`.

**`SpecNode` — Representação abstrata de elementos de especificação:**

| Parâmetro | Tipo | Descrição |
| --- | --- | --- |
| `id` | `string` | Identificador único do elemento de especificação; o prefixo indica o tipo de nó (ex.: `FR-001`, `CMP-003`) |
| `stfb_layer` | `int` (1–6) | Camada `STFB`: `1` é a mais estável (camada mais interna da CA), `5` é a mais flexível (mais externa da CA) e `6` é a camada meta |
| `content_ref` | `string` opcional | Localizador de origem para auditoria e importação. A renderização usa `content_text` e os relacionamentos do grafo. |
| `content_text` | `string` | Conteúdo textual canônico do nó, quando houver. |

**`SpecEdge` — Relações entre elementos de especificação:**

| Parâmetro | Tipo | Descrição |
| --- | --- | --- |
| `relation` | `string` | Tipo da aresta; indica a relação específica (ex.: `STRUCTURED_BY`, `CONSTRAINED_BY`) |
| `direction` | `enum` | Restrição de direção da aresta; 3 valores: `forward` / `trace` / `meta` |
| `source` | `SpecNode` | Origem da aresta; lado dependente (exterior da CA, camada flexível) |
| `target` | `SpecNode` | Destino da aresta; lado do qual se depende (interior da CA, camada estável) |

O sentido das setas segue a direção de dependência da Clean Architecture: **o exterior (flexível) depende do interior (estável).** O `source` conhece o `target`, mas o `target` não conhece o `source`.

### 3.2 Restrições de Direção de Arestas — Unificação entre CA e `STFB`

O campo `direction` de `SpecEdge` possui apenas três valores. Essa única restrição impõe o Princípio da Inversão de Dependência (`DIP`) da Clean Architecture em nível de grafo.

| `direction` | Regra | Significado |
| --- | --- | --- |
| `forward` | `source.stfb_layer >= target.stfb_layer` | Exterior → interior; direção de dependência da CA |
| `trace` | `source.stfb_layer < target.stfb_layer` | Interior → exterior; exceção da CA restrita a rastreabilidade |
| `meta` | `source` é `DesignPrinciple` de camada 6 ou `Diagram` | Avaliação transversal ou visualização, sem dependência estrutural |

O `STFB` (Princípio de Dependências Estáveis) do `ANMS` e a direção de dependência da Clean Architecture são essencialmente o mesmo conceito. O `STFB` determina que "camadas inferiores flexíveis dependem de camadas superiores estáveis", enquanto a CA determina que "camadas externas flexíveis dependem de camadas internas estáveis". Muda apenas a metáfora espacial, pois as setas de dependência apontam na mesma direção.

**STFB_CA_Unified:**

```mermaid
flowchart RL
    L1["Ch1 Foundation<br/>mais estavel<br/>CA mais interna"]
    L2["Ch2 Requirements"]
    L3["Ch3 Architecture"]
    L4["Ch4 Specification"]
    L5["Ch5 Test Strategy<br/>mais flexivel<br/>CA mais externa"]
    L6["Ch6 Design Principles<br/>meta"]

    L2 ==>|depends_on| L1
    L3 ==>|depends_on| L2
    L4 ==>|depends_on| L3
    L5 ==>|depends_on| L4
    L6 -.->|evaluates| L3

    style L1 fill:#1a5276,stroke:#333,color:#fff
    style L2 fill:#2e86c1,stroke:#333,color:#fff
    style L3 fill:#48c9b0,stroke:#333,color:#000
    style L4 fill:#f9e79f,stroke:#333,color:#000
    style L5 fill:#f9e79f,stroke:#333,color:#000
    style L6 fill:#d5dbdb,stroke:#333,color:#000
```

O diagrama acima ilustra a unificação da estrutura de 6 camadas do `STFB` com a direção de dependência da CA. As setas seguem a direção da CA, partindo das camadas flexíveis (externas) em direção às camadas estáveis (internas). O Ch6 (meta) realiza avaliações transversais.

### 3.3 Incorporação de Especificações Externas — Tratamento de ISO, RFC etc.

Especificações externas referenciadas pelo projeto (normas ISO, RFCs, padrões da indústria etc.) não são armazenadas literalmente no grafo. Agentes de IA interpretam a especificação externa, extraem e reestruturam os elementos relevantes ao projeto como `SpecNode`s e então os incorporam ao grafo. O texto original da especificação externa é mantido como link de referência da fonte, mas as entidades no grafo são estritamente nós interpretados específicos do projeto.

Isso evita que ambiguidades ou redundâncias de normas externas contaminem o grafo e permite aplicar de forma consistente as camadas `STFB` e as restrições de direção de dependência da CA em todo o projeto.

### 3.4 Tipos Concretos de Nós

`SpecNode` é concretizado para cada camada `STFB`. Cada nó concreto herda de `SpecNode` e adiciona propriedades específicas de sua camada.

**Concrete_Node_Types:**

```mermaid
classDiagram
    class SpecNode {
        id string
        stfb_layer int
        content_ref string
        content_text string
    }

    class Foundation {
        stfb_layer = 1
        section enum
    }

    class Glossary {
        stfb_layer = 1
        term string
        definition string
    }

    class Requirement {
        stfb_layer = 2
        kind enum
        ears_pattern enum
    }

    class Component {
        stfb_layer = 3
        ca_layer enum
    }

    class Decision {
        stfb_layer = 3
        decision_status enum
    }

    class Diagram {
        stfb_layer int
        diagram_type enum
    }

    class Scenario {
        stfb_layer = 4
        scenario_result enum
    }

    class TestStrategy {
        stfb_layer = 5
        test_level enum
    }

    class DesignPrinciple {
        stfb_layer = 6
        category enum
        compliance_status enum
    }

    SpecNode <|-- Foundation
    SpecNode <|-- Glossary
    SpecNode <|-- Requirement
    SpecNode <|-- Component
    SpecNode <|-- Decision
    SpecNode <|-- Diagram
    SpecNode <|-- Scenario
    SpecNode <|-- TestStrategy
    SpecNode <|-- DesignPrinciple
```

O diagrama acima mostra as relações de herança de `SpecNode` para cada tipo concreto de nó. Cada nó herda as propriedades comuns (`id`, `stfb_layer`, `content_text`, `content_ref`) e adiciona suas propriedades específicas.

| Camada `STFB` | Tipo de Nó | Capítulo `ANMS` | Propriedades Específicas |
| --- | --- | --- | --- |
| 1 (mais estável) | `Foundation` | Ch1 | `section` |
| 1 | `Glossary` | Ch1 | `term`, `definition` |
| 2 | `Requirement` | Ch2 | `kind`, `ears_pattern` |
| 3 | `Component` | Ch3 | `ca_layer` |
| 3 | `Decision` | Ch3 (ADR) | `decision_status` |
| `varies` | `Diagram` | Ch3 | `diagram_type` |
| 4 | `Scenario` | Ch4 | `scenario_result` |
| 5 (mais flexível) | `TestStrategy` | Ch5 | `test_level` |
| 6 (meta) | `DesignPrinciple` | Ch6 | `category`, `compliance_status` |

### 3.5 Tipos Concretos de Arestas — Aplicação Rigorosa da Direção de Dependência da CA

Todas as arestas seguem a direção de dependência da CA, apontando do exterior (camada flexível) para o interior (camada estável).

**Concrete_Edge_Types:**

```mermaid
flowchart BT
    fnd["Foundation<br/>Camada 1"]
    glo["Glossary<br/>Camada 1"]
    req["Requirement<br/>Camada 2"]
    cmp["Component<br/>Camada 3"]
    adr["Decision<br/>Camada 3"]
    scn["Scenario<br/>Camada 4"]
    tst["TestStrategy<br/>Camada 5"]
    dpr["DesignPrinciple<br/>Camada 6"]
    dgm["Diagram<br/>Camada varia"]

    req -->|CONSTRAINED_BY| fnd
    fnd -->|DEFINED_BY| glo
    req -->|DEFINED_BY| glo
    req -->|DEPENDS_ON| req
    cmp -->|STRUCTURED_BY| req
    adr -->|DECIDES| cmp
    cmp -->|DEPENDS_ON| cmp
    scn -->|ELABORATED_FROM| cmp
    scn -->|TRACES_TO| req
    req -.->|COVERED_BY| scn
    tst -->|VERIFIES| scn
    dpr -.->|EVALUATES| cmp
    dgm -.->|VISUALIZES| cmp
    dgm -.->|VISUALIZES| scn

    style fnd fill:#1a5276,stroke:#333,color:#fff
    style glo fill:#1a5276,stroke:#333,color:#fff
    style req fill:#2e86c1,stroke:#333,color:#fff
    style cmp fill:#48c9b0,stroke:#333,color:#000
    style adr fill:#48c9b0,stroke:#333,color:#000
    style dgm fill:#af7ac5,stroke:#333,color:#fff
    style scn fill:#f9e79f,stroke:#333,color:#000
    style tst fill:#f9e79f,stroke:#333,color:#000
    style dpr fill:#d5dbdb,stroke:#333,color:#000
```

O diagrama acima exibe os tipos concretos de arestas e suas direções entre todos os tipos de nós. Todas as setas seguem a direção de dependência da CA (exterior → interior). Linhas contínuas representam `forward` e linhas pontilhadas representam `meta`. As cores correspondem às camadas `STFB`.

| Aresta | `source` (lado dependente) | `target` (lado do qual se depende) | `direction` | Significado |
| --- | --- | --- | --- | --- |
| `CONSTRAINED_BY` | `Requirement` | `Foundation` | `forward` | Requisitos são restringidos pelos fundamentos |
| `STRUCTURED_BY` | `Component` | `Requirement` | `forward` | Componentes são estruturados pelos requisitos |
| `ELABORATED_FROM` | `Scenario` | `Component` | `forward` | Cenários são desdobrados a partir de componentes |
| `VERIFIES` | `TestStrategy` | `Scenario` | `forward` | Estratégia de testes verifica os cenários |
| `EVALUATES` | `DesignPrinciple` | `Component` | `meta` | Princípios de design avaliam os componentes |
| `TRACES_TO` | `Scenario` | `Requirement` | `forward` | Rastreabilidade de cenários para requisitos |
| `COVERED_BY` | `Requirement` | `Scenario` | `trace` | Relação inversa derivada de `TRACES_TO` para consultar cobertura de requisitos |
| `DEPENDS_ON` | `Node` | `Node` (mesmo tipo) | `forward` | Dependência entre nós do mesmo tipo |
| `DECIDES` | `Decision` | `Component` | `forward` | Decisão e componente na camada 3, permitidos pela igualdade em `forward` |
| `DEFINED_BY` | `Foundation` ou `Requirement` | `Glossary` | `forward` | Elementos de especificação dependem das definições de termos |
| `VISUALIZES` | `Diagram` | qualquer `Node` | `meta` | Diagramas visualizam elementos de especificação |

---

## 4. Operações Cognitivas — Primitivas do Design de Especificações

Definimos quatro pares de operações cognitivas fundamentais ao trabalho com especificações. Tanto o trabalho humano de design quanto o raciocínio de agentes de IA podem ser descritos como combinações desses quatro pares. Justificativa: operar um grafo exige criação de nós (divisão/nomeação), descoberta de relações entre nós (analogia/contraste), extração de leis a partir das relações (indução/dedução) e navegação entre camadas (concretização/abstração) — essas quatro operações são necessárias, suficientes e irredutíveis.

| # | Par | Direção Direta | Direção Inversa |
| --- | --- | --- | --- |
| 1 | **Divisão / Nomeação** | Particionar o objeto | Atribuir nomes às partições |
| 2 | **Analogia / Contraste** | Identificar pontos em comum | Identificar diferenças |
| 3 | **Indução / Dedução** | Extrair leis a partir de exemplos concretos | Prever casos concretos a partir de leis |
| 4 | **Concretização / Abstração** | Adicionar parâmetros | Remover parâmetros |

### 4.1 Divisão / Nomeação — Primeiro Princípio

> "Compreender é dividir. Somente ao nomear o que foi dividido é que se torna possível operar sobre ele."

Uma especificação sem divisão e nomeação não pode ser armazenada em um GraphDB. Sem IDs, não é possível traçar arestas; sem arestas, não é possível percorrer o grafo; sem travessia, não é possível extrair subgrafos para os agentes.

$$
\text{Divide}(spec) \to \{e_1, e_2, \ldots, e_n\}
$$

$$
\text{Name}(e_i) \to (id_i, e_i) \quad \forall i
$$

Especificação sem divisão/nomeação = impossibilidade de definir os objetos da categoria de grafo $\mathcal{G}$ = a categoria não existe. Portanto, divisão e nomeação são pré-condições de todas as outras três operações.

**Cognitive_Operations_Dependency:**

```mermaid
graph TD
    DN["1 Divisao e Nomeacao<br/>Objetos passam a existir"]
    AC["2 Analogia e Contraste<br/>Relacoes descobertas"]
    ID["3 Inducao e Deducao<br/>Leis extraidas"]
    CA["4 Concretizacao e Abstracao<br/>Navegacao entre camadas"]

    DN -->|viabiliza| AC
    AC -->|informa| ID
    ID -->|impulsiona| CA

    style DN fill:#1a5276,stroke:#333,color:#fff
    style AC fill:#2e86c1,stroke:#333,color:#fff
    style ID fill:#48c9b0,stroke:#333,color:#000
    style CA fill:#f9e79f,stroke:#333,color:#000
```

O diagrama acima mostra as relações de dependência entre as quatro operações cognitivas. Divisão/nomeação fundamenta todas as operações; analogia/contraste fornece informações à indução/dedução; e indução/dedução impulsiona a navegação entre camadas de concretização/abstração.

### 4.2 Correspondência com Operações em GraphDB

| Operação Cognitiva | Operação no GraphDB | Uso |
| --- | --- | --- |
| Divisão | Criação de nós | Definição de elementos de especificação |
| Nomeação | Definição da propriedade `id` do nó | Estabelecimento do sistema de IDs |
| Analogia | Detecção de grupos de nós com padrões comuns | Clusterização e detecção de comunidades |
| Contraste | Identificação de fronteiras entre clusters | Definição dos pontos de divisão de subgrafos |
| Indução | Extração de ancestrais comuns a múltiplos nós | Descoberta de padrões e análise de cobertura de requisitos |
| Dedução | Expansão de nós superiores para inferiores | Análise de impacto e derivação de cenários não definidos |
| Concretização | Adição de propriedades e arestas | Descida nas camadas `STFB` (funtor livre) |
| Abstração | Remoção de propriedades e arestas | Subida nas camadas `STFB` (funtor esquecido) |

---

## 5. Distribuição de Contexto pelo Organizador (*Organizer*)

Para resolver os dois desafios apresentados na seção 1.2 — (1) limite do tamanho de contexto e (2) gestão de grandes conjuntos de especificações — o agente organizador (*organizer agent*) extrai subgrafos por unidade de tarefa a partir do grafo e os distribui aos subagentes.

**Nota sobre a relação entre `organizer` e `lead`:** o agente denominado "organizador (`organizer`)" neste artigo representa atualmente o mesmo papel do agente `lead` definido nas regras de processo do framework `full-auto-dev`, apenas nomeado em contextos distintos. `lead` é usado no contexto de gestão de processos, enquanto `organizer` é usado no contexto de travessia de grafo e distribuição de contexto. Caso a responsabilidade de travessia de grafo torne-se independente no futuro, o `organizer` poderá ser separado do `lead` como um agente dedicado.

### 5.1 Fluxo Geral

**Solution_Overview:**

```mermaid
flowchart TD
    s1["Especificacao em Grande Escala<br/>centenas de requisitos<br/>milhares de nos"]
    s2["Etapa 1 Divisao e Nomeacao<br/>Todos os elementos recebem IDs<br/>Requirement Component Scenario<br/>Decision Diagram Glossary"]
    s3["Etapa 2 Grafo<br/>Armazenamento no GraphDB<br/>nos e arestas com camadas STFB"]
    s5["Etapa 3 Organizacao<br/>Organizer Agent consulta o grafo<br/>extrai subgrafos por tarefa"]
    s6["Etapa 4 Distribuicao<br/>Cada subagente recebe contexto minimo<br/>via Funtor Esquecido"]
    s7["Etapa 5 Renderizacao<br/>MD gerado como visualizacao<br/>apenas para revisao humana"]
    s4["Git<br/>Backup e<br/>Controle de Versoes"]

    s1 -->|entrada| s2
    s2 -->|estruturado| s3
    s3 -->|consultado| s5
    s5 -->|distribuido| s6
    s6 -->|revisado| s7
    s3 ---|versionado por| s4

    style s1 fill:#1a5276,stroke:#333,color:#fff
    style s2 fill:#2e86c1,stroke:#333,color:#fff
    style s3 fill:#48c9b0,stroke:#333,color:#000
    style s5 fill:#af7ac5,stroke:#333,color:#fff
    style s6 fill:#e74c3c,stroke:#333,color:#fff
    style s7 fill:#d5dbdb,stroke:#333,color:#000
    style s4 fill:#f9e79f,stroke:#333,color:#000
```

O diagrama acima apresenta o fluxo geral de operação do `ANGS` em grande escala. Após a atribuição de IDs e a construção do grafo, o organizador extrai subgrafos e distribui contexto mínimo para cada agente. O MD é gerado apenas no estágio final como visualização para revisão humana. O Git assume o backup e o controle de versões.

### 5.2 Comportamento do Organizador — Cadeia de Operações Cognitivas

O processo pelo qual o organizador distribui tarefas aos subagentes pode ser descrito como uma cadeia das quatro operações cognitivas:

| Etapa | Par de Operações Cognitivas | Ação do Organizador |
| --- | --- | --- |
| 1 | Divisão / Nomeação | Divide o grafo por camadas `STFB` e fronteiras de domínio, atribuindo IDs (`TASK-001` a `TASK-n`) a cada tarefa |
| 2 | Analogia / Contraste | Agrupa nós relacionados em clusters e separa preocupações independentes |
| 3 | Indução / Dedução | Extrai contexto comum transversal às tarefas e deriva instruções específicas por subagente |
| 4 | Concretização / Abstração | Remove detalhes desnecessários via funtor esquecido, gerando contexto mínimo para cada subagente |

A minimização por meio do funtor esquecido (*Forgetful Functor*) é a chave deste fluxo. Subagentes não precisam receber o grafo completo; ao receber apenas o subgrafo relevante à sua tarefa, contornam a limitação da janela de contexto dos LLMs.

### 5.3 Minimização de Contexto pelo Funtor Esquecido

Para a tarefa de revisar a cobertura de `FR-042`, o organizador parte do nó `Requirement` e consulta as relações derivadas `COVERED_BY`. Se alcançar `SC-008` e `SC-009`, envia ao agente os IDs, o texto do requisito e os critérios de aceite dos dois cenários. O restante do grafo fica fora do contexto da tarefa. O agente consegue verificar a cobertura porque a projeção mantém os IDs e os vínculos entre requisito e cenários.

### 5.4 Principais Algoritmos

Com a estrutura de dados (schema do grafo) definida, derivam-se os seguintes algoritmos:

| Algoritmo | Operação Cognitiva | Entrada → Saída |
| --- | --- | --- |
| Análise de impacto | Dedução | Nó alterado → conjunto de nós impactados |
| Travessia de rastreabilidade | Analogia | ID de requisito → cenários, testes e componentes relacionados |
| Extração de subgrafo | Divisão + Contraste | Nó raiz + número de saltos (*hops*) → subgrafo parcial |
| Análise de cobertura de requisitos | Indução | Conjunto de cenários → requisitos não cobertos |
| Redução de contexto | Abstração (esquecimento) | Grafo completo → grafo mínimo para o agente |
| Diferença de versões | Contraste | Commit A, Commit B → conjunto de nós e arestas alterados |

---

## 6. Discussão — Posicionamento na História da Programação

### 6.1 História das Linguagens de Programação e da Abstração

A história da programação é a história da elevação do nível de abstração.

| Geração | Linguagem Representativa | Paradigma | Alvo da Abstração | O que o Humano Escreve |
| --- | --- | --- | --- | --- |
| 0 | Cabeamento / Painel de conexões | *Hardwired* | Nenhum | Conexões físicas diretas |
| 1 | Código de máquina | Sequência de instruções | Cabeamento | Sequências de bits |
| 2 | C | Procedural | Hardware | Operações de memória e estruturas de controle |
| 3 | C++ | Orientação a objetos | União de dados e procedimentos | Classes, herança e polimorfismo |
| 4 | Java / Python | VM / Interpretador | Gestão de memória e plataforma | Lógica de negócios |
| 5 | Frameworks / DSLs | Descrição declarativa | Código repetitivo e infraestrutura | Configurações e diferenças |
| 6 | AI Coding | Geração orientada por especificação | A própria geração de código | Especificações e restrições |

A cada geração, o nível concreto manipulado diretamente pelos humanos sobe um degrau, automatizando a camada anteriormente manual. As informações essenciais concentram-se e as descrições não essenciais desaparecem.

### 6.2 A Inseparabilidade entre Abstração e Restrições

Contudo, a abstração tem um preço: **quando a precisão da abstração é baixa, surgem falhas no nível concreto.**

| Geração | Linguagem Representativa | Preço da Abstração | Restrições Introduzidas |
| --- | --- | --- | --- |
| 1 | Código de máquina | Gestão manual de instruções → erro humano | Mnemônicos via assembler |
| 2 | C | Erro de manipulação de ponteiros → corrupção de memória | Sistema de tipos |
| 3 | C++ | Abuso de herança → explosão de complexidade | Design patterns e princípios SOLID |
| 4 | Java / Python | Dependência de framework → *lock-in* | `DIP` e Clean Architecture |
| 5 | Frameworks / DSLs | Explosão combinatória de configurações → comportamento implícito | *Convention over Configuration* |
| 6 | AI Coding | Perda de contexto → alucinação | **`ANMS` / `ANGS` (esta proposta)** |

Quanto maior o nível de abstração, maior o volume de artefatos concretos gerados, tornando impossível aos humanos verificar tudo manualmente. Por isso, **é indispensável introduzir restrições em cada estágio de abstração para garantir estruturalmente a qualidade do nível concreto.**

### 6.3 Posicionamento Desta Proposta

Na geração de AI Coding, humanos escrevem "especificações e restrições" e a IA gera "código". Quando as restrições são insuficientes, a IA perde contexto e produz implementações contraditórias com a especificação.

O `ANMS` (escala de MD único) e o `ANGS` (escala de grafo) são propostas de restrições para esta geração.

| Restrição de `ANMS` / `ANGS` | O que Protege | Mecanismo |
| --- | --- | --- |
| `STFB` (topo rígido, base flexível) | Direção de propagação de mudanças | Estrutura de capítulos baseada no Princípio de Dependências Estáveis |
| `EARS` + `Gherkin` | Univocidade e verificabilidade dos requisitos | Notação estruturada |
| Schema de grafo | Dependências entre elementos de especificação | Definição de tipos de nós e arestas baseada em teoria das categorias |
| Direção de dependência da CA | Prevenção de inversão indevida de dependências | Restrições de `direction` (`forward` / `trace` / `meta`) |
| Separação de responsabilidades | Separação entre estrutura e gestão de histórico | GraphDB = referência estrutural; Git = controle de versões |

Assim como o sistema de tipos impôs restrições às operações de memória em C, o schema de grafo do `ANGS` impõe restrições à interpretação de especificações no AI Coding. Assim como os princípios SOLID conferiram estrutura à complexidade orientada a objetos, o `STFB` e a direção de dependência da CA conferem estrutura à coordenação entre agentes de IA.

Esta não é uma proposta exótica: trata-se do próximo passo no padrão consistente ao longo da história da programação de "elevar a abstração e garantir qualidade por meio de restrições".

---

## 7. Conclusão

Este artigo apresentou o `ANGS` (*AI-Native Graph Spec*) como um método para aplicar o `ANMS` ao desenvolvimento de software em grande escala.

**4 princípios de design:**

1. **Relação triangular entre três categorias** — conceituar `M`, `G` e `V` com teoria das categorias, conectando-as por seis funtores
2. **MD é uma visualização** — o corpo da especificação é $\mathcal{G}$ (GraphDB) e o MD é um resultado de renderização; $\mathcal{V}$ (Git) é o meio de gestão de histórico
3. **Gestão de versões delegada ao Git** — o GraphDB concentra-se na estrutura atual, deixando o histórico sob responsabilidade do Git
4. **GraphDB é camada `Framework`** — substituível via `DIP`; o fundamental é a estrutura de dados

**Schema de grafo:**

- Estrutura em dois níveis: nível abstrato (`SpecNode` + `SpecEdge`) e nível concreto (9 tipos de nós + 10 tipos de arestas)
- A direção das arestas segue a direção de dependência da Clean Architecture, com o exterior (flexível) dependendo do interior (estável)
- As direções de dependência de `STFB` e CA são idênticas; apenas os três valores de `direction` (`forward` / `trace` / `meta`) impõem o `DIP` em nível de grafo

**Coordenação de agentes:**

- O organizador percorre o grafo e distribui contexto aos subagentes por meio da cadeia das quatro operações cognitivas (divisão/nomeação → analogia/contraste → indução/dedução → concretização/abstração)
- A minimização via funtor esquecido é a chave para contornar as limitações da janela de contexto

---

## Referências

1. Autor. [Proposta de um Template de Especificação para a Era do Desenvolvimento de Software Orientado por IA](anms-essay.md). Títulos das versões de origem: *AIドリブン SW開発時代における仕様書テンプレートの提案* e *A Proposal for Specification Templates in the Era of AI-Driven SW Development*.
2. Martin, R.C. *"The Clean Architecture"* — Stable Dependencies Principle (SDP), Dependency Inversion Principle (DIP)
4. Mavin, A., et al. *"EARS: Easy Approach to Requirements Syntax"* — IEEE, 2009
5. Cucumber. *"Gherkin Reference"*
