# Definição do Schema de Grafo `ANMS`

## 1. Schema Abstrato — `SpecNode` e `SpecEdge`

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

O diagrama acima apresenta a estrutura abstrata de dados do grafo `ANMS`. Todos os nós são instâncias de `SpecNode` e todas as arestas são instâncias de `SpecEdge`.

**`SpecNode` — Representação abstrata de elementos de especificação:**

| Parâmetro | Tipo | Descrição |
| --- | --- | --- |
| `id` | `string` | Identificador único do elemento de especificação; o prefixo indica o tipo de nó (ex.: `FR-001`, `CMP-003`) |
| `stfb_layer` | `int` (1–6) | Camada `STFB`: `1` é a mais estável (camada mais interna da `CA`), `5` é a mais flexível (camada mais externa da `CA`) e `6` é a camada meta |
| `content_ref` | `string` opcional | Localizador de origem para auditoria e importação. A renderização usa `content_text` e os relacionamentos do grafo. |
| `content_text` | `string` | Conteúdo textual canônico do nó, quando houver. |

**`SpecEdge` — Relações entre elementos de especificação:**

| Parâmetro | Tipo | Descrição |
| --- | --- | --- |
| `relation` | `string` | Tipo da aresta; indica o relacionamento específico (ex.: `STRUCTURED_BY`, `CONSTRAINED_BY`, `TRACES_TO`) |
| `direction` | `enum` | Restrição de direção da aresta; 3 tipos: `forward` / `trace` / `meta` (detalhes na seção 1.1) |
| `source` | `SpecNode` | Origem da aresta; lado dependente (exterior da `CA`, camada flexível). Ex.: em `Component --STRUCTURED_BY--> Requirement`, é `Component` |
| `target` | `SpecNode` | Destino da aresta; lado do qual se depende (interior da `CA`, camada estável). Ex.: no mesmo caso, é `Requirement` |

O sentido das setas segue a direção de dependência da `CA` (*Clean Architecture*): **o exterior (flexível) depende do interior (estável).** O `source` conhece o `target`, mas o `target` não conhece o `source`.

### 1.1 Restrições de Direção de Arestas

O campo `direction` de `SpecEdge` possui apenas três valores:

| `direction` | Regra | Significado |
| --- | --- | --- |
| `forward` | `source.stfb_layer >= target.stfb_layer` | Exterior → interior; direção de dependência da `CA` |
| `trace` | `source.stfb_layer < target.stfb_layer` | Interior → exterior; exceção da `CA` restrita à finalidade de rastreabilidade |
| `meta` | `source` é `DesignPrinciple` de camada 6 ou `Diagram` | Avaliação transversal ou visualização, sem dependência estrutural |

**Somente isso já impõe o Princípio da Inversão de Dependência (`DIP`) da `CA` em nível de grafo.**

---

## 2. Estrutura de Camadas `STFB` — Hierarquia Abstrata

Mesmo sem conhecer os tipos concretos de nós, apenas as camadas e a direção já definem o esqueleto do grafo.

**STFB_Layers:**

```mermaid
flowchart LR
    L5["Layer 5<br/>mais flexivel"]
    L4["Layer 4"]
    L3["Layer 3"]
    L2["Layer 2"]
    L1["Layer 1<br/>mais estavel"]
    L6["Layer 6<br/>meta"]

    L5 ==>|forward| L4
    L4 ==>|forward| L3
    L3 ==>|forward| L2
    L2 ==>|forward| L1
    L6 -.->|meta| L3

    style L1 fill:#1a5276,stroke:#333,color:#fff
    style L2 fill:#2e86c1,stroke:#333,color:#fff
    style L3 fill:#48c9b0,stroke:#333,color:#000
    style L4 fill:#f9e79f,stroke:#333,color:#000
    style L5 fill:#f9e79f,stroke:#333,color:#000
    style L6 fill:#d5dbdb,stroke:#333,color:#000
```

O diagrama acima mostra a estrutura de 6 camadas do `STFB` e a direção de dependência da `CA`. Linhas grossas indicam `forward` (exterior → interior) e linhas pontilhadas indicam `meta`. As setas seguem a direção de dependência da `CA`, partindo das camadas flexíveis (externas) rumo às camadas estáveis (internas). O que entra concretamente em cada camada é definido na seção seguinte.

---

## 3. Schema Concreto — Especialização dos Tipos de Nós

`SpecNode` é especializado para cada camada `STFB`.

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

O diagrama acima ilustra as relações de herança a partir de `SpecNode` para cada tipo concreto de nó. Cada nó herda as propriedades comuns (`id`, `stfb_layer`, `content_text`, `content_ref`) e acrescenta suas propriedades específicas.

---

## 4. Schema Concreto — Especialização dos Tipos de Arestas

`SpecEdge` é especializado em tipos concretos de arestas. Todas as arestas seguem a direção de dependência da `CA`, apontando do exterior (camada flexível) para o interior (camada estável).

**Concrete_Edge_Types:**

```mermaid
flowchart TD
    tst["TestStrategy<br/>Layer 5"]
    scn["Scenario<br/>Layer 4"]
    cmp["Component<br/>Layer 3"]
    adr["Decision<br/>Layer 3"]
    req["Requirement<br/>Layer 2"]
    fnd["Foundation<br/>Layer 1"]
    glo["Glossary<br/>Layer 1"]
    dgm["Diagram<br/>Layer varies"]
    dpr["DesignPrinciple<br/>Layer 6"]

    tst -->|VERIFIES| scn
    scn -->|ELABORATED_FROM| cmp
    cmp -->|STRUCTURED_BY| req
    req -->|CONSTRAINED_BY| fnd
    dpr -.->|EVALUATES| cmp

    scn -->|TRACES_TO| req
    req -.->|COVERED_BY| scn
    cmp -->|DEPENDS_ON| cmp
    req -->|DEPENDS_ON| req
    adr -->|DECIDES| cmp
    req -->|DEFINED_BY| glo
    fnd -->|DEFINED_BY| glo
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

O diagrama acima apresenta os tipos concretos de arestas e suas direções entre todos os tipos de nós. Todas as setas seguem a direção de dependência da `CA` (exterior → interior). Linhas contínuas indicam `forward` e linhas pontilhadas indicam `meta`. As cores correspondem às camadas `STFB`.

### 4.1 Tabela de Definição de Arestas

| Aresta | `source` (lado dependente) | `target` (lado do qual se depende) | `direction` | Significado |
| --- | --- | --- | --- | --- |
| `CONSTRAINED_BY` | `Requirement` | `Foundation` | `forward` | Requisitos são restringidos pelos fundamentos |
| `STRUCTURED_BY` | `Component` | `Requirement` | `forward` | Componentes são estruturados pelos requisitos |
| `ELABORATED_FROM` | `Scenario` | `Component` | `forward` | Cenários são desdobrados a partir de componentes |
| `VERIFIES` | `TestStrategy` | `Scenario` | `forward` | Estratégia de testes verifica cenários |
| `EVALUATES` | `DesignPrinciple` | `Component` | `meta` | Princípios de design avaliam componentes |
| `TRACES_TO` | `Scenario` | `Requirement` | `forward` | Rastreabilidade de cenários para requisitos |
| `COVERED_BY` | `Requirement` | `Scenario` | `trace` | Relação inversa derivada de `TRACES_TO` para consultar cobertura de requisitos |
| `DEPENDS_ON` | `Node` | `Node` (mesmo tipo) | `forward` | Dependência entre nós do mesmo tipo |
| `DECIDES` | `Decision` | `Component` | `forward` | Decisão e componente na camada 3, permitidos pela igualdade em `forward` |
| `DEFINED_BY` | `Foundation` ou `Requirement` | `Glossary` | `forward` | Elementos de especificação dependem de definições terminológicas |
| `VISUALIZES` | `Diagram` | qualquer `Node` | `meta` | Diagramas visualizam elementos de especificação |

---

## 5. Definição de `Enum`s

| Propriedade | Valores |
| --- | --- |
| `direction` | `forward`, `trace`, `meta` |
| `section` | `background`, `issues`, `goals`, `approach`, `scope`, `constraints`, `limitations`, `notation`. A seção de glossário é extraída em nós `Glossary`, um por termo. |
| `kind` | `FR`, `NFR` |
| `ears_pattern` | `ubiquitous`, `event_driven`, `state_driven`, `unwanted_behavior`, `optional_feature`, `complex` |
| `ca_layer` | `entity`, `usecase`, `adapter`, `framework` |
| `decision_status` | `proposed`, `approved`, `rejected`, `superseded` |
| `diagram_type` | `component`, `class`, `sequence`, `state`, `activity`, `er` |
| `scenario_result` | `PASS`, `CONDITIONAL`, `FAIL`, `SKIP` |
| `test_level` | `unit`, `integration`, `e2e`, `performance` |
| `category` | `naming`, `dependency`, `simplicity`, `responsibility`, `solid`, `coupling`, `readability`, `testing`, `purity`, `state`, `concurrency`, `error`, `resource`, `immutability`, `efficiency` |
| `compliance_status` | `compliant`, `non_compliant`, `not_evaluated` |
