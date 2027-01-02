# Proposta de um Template de Especificação para a Era do Desenvolvimento de Software Orientado por IA

## Resumo (*Abstract*)

Com a rápida evolução dos LLMs (Grandes Modelos de Linguagem), o desenvolvimento de software está migrando de uma era em que humanos escrevem código para uma era em que a IA interpreta especificações e gera código. Entretanto, especificações tradicionais e extensas são redundantes para a IA, enquanto instruções fragmentadas provocam "perda de contexto" que compromete a consistência de todo o sistema. Este artigo propõe um novo template de especificação denominado *"AI-Native Minimal Spec (ANMS)"*, voltado a servir de base comum de design entre humanos e IA para automatizar quase integralmente o desenvolvimento. O `ANMS` adota a estrutura de capítulos *"STFB (Stable Top, Flexible Bottom — Topo Rígido, Base Flexível)"*, fundamentada no Princípio de Dependências Estáveis, combinando `EARS`, `Gherkin` e `Mermaid` para conciliar rigor lógico e sincronização visual de design. O objetivo é maximizar a eficiência da revisão humana e a precisão da implementação pela IA.

Esta proposta posiciona-se como o 1º nível de uma hierarquia de especificações em três níveis adequada ao porte do projeto: `ANMS` (arquivo único, cabe em 1 janela de contexto), `ANPS` (*AI-Native Plural Spec*: divisão em múltiplos arquivos, médio porte) e `ANGS` (*AI-Native Graph Spec*: uso de GraphDB, grande porte) [2]. Todos os três compartilham o princípio de design `STFB`. Este artigo define o `ANMS` e descreve também o caminho de escalabilidade para `ANPS` e `ANGS`.

## Palavras-Chave (*Keywords*)

LLM-driven Development, AI-Native Specification, Requirements Engineering, EARS, Gherkin, Mermaid, STFB, Human-in-the-Loop

## Introdução

As especificações tradicionais de desenvolvimento de software (como IEEE 830) tinham como foco principal a comunicação entre humanos. No desenvolvimento orientado por IA, porém, a especificação precisa atuar como "fonte de prompts" e como "especificação de inspeção para avaliar a corretude da implementação".

Os principais problemas atuais resumem-se a dois pontos:

1. **Discrepância entre verbosidade e custo:** normas rigorosas (como IEEE 29148 e AUTOSAR SRS) impõem custos de redação extremamente altos, prejudicando a velocidade do desenvolvimento ágil com IA.
2. **Alucinação causada por ambiguidade:** com instruções apenas em linguagem natural, a IA corre o risco de inferir restrições e condições de contorno por conta própria, introduzindo comportamentos indesejados (`fault`).

Para solucionar esses problemas, este artigo define um formato hierárquico de especificação que exerce controle máximo com o mínimo de texto. Abaixo apresenta-se o resumo da estrutura de capítulos do `ANMS` proposto (para os detalhes, consulte o próprio template [template ANMS](../process-rules/spec-template.md)).

| Capítulo | Nome | Papel | Estabilidade |
| --- | --- | --- | --- |
| 1 | `Foundation` (Fundamentos) | A Estrela Polar do projeto; premissa de todos os capítulos | Mais estável |
| 2 | `Requirements` (Requisitos) | Definição de requisitos via `EARS` + fórmulas + tabelas + diagramas | Estável |
| 3 | `Architecture` (Arquitetura) | Visualização de estrutura e decisões de design via `Mermaid` | Moderadamente estável |
| 4 | `Specification` (Especificação) | Concretização de critérios de aceite via `Gherkin` | Muda frequentemente |
| 5 | `Test Strategy` (Estratégia de Testes) | Diretrizes e matriz por nível de teste | Muda frequentemente |
| 6 | `Design Principles Compliance` | Verificação de conformidade com princípios de design de SW | Na revisão |

## Abordagem Proposta

### STFB — Princípio de Design de Topo Rígido e Base Flexível

A maior característica do *"AI-Native Minimal Spec (ANMS)"* proposto é sua estrutura de capítulos inspirada no Princípio de Dependências Estáveis (*Stable Dependencies Principle*) de Robert C. Martin: **`STFB` (*Stable Top, Flexible Bottom* — Topo Rígido, Base Flexível)**.

Quanto mais alto o capítulo, mais estável ele é e menor sua frequência de alteração; quanto mais baixo, mais concreto e maior sua frequência de alteração. Alterações em capítulos superiores exigem revisão dos capítulos inferiores, mas alterações em capítulos inferiores não afetam os capítulos superiores. Essa dependência unidirecional torna previsível o alcance do impacto de mudanças e indica estruturalmente a ordem de prioridade do contexto que a IA deve consultar.

**STFB_Layer_Structure:**

```mermaid
graph TD
    Ch1["Capítulo 1: Foundation"]:::stable -->|"restringe"| Ch2["Capítulo 2: Requirements"]:::stable2
    Ch2 -->|"estrutura"| Ch3["Capítulo 3: Architecture"]:::mid
    Ch3 -->|"detalha em"| Ch4["Capítulo 4: Specification"]:::flex
    Ch4 -->|"verificado por"| Ch5["Capítulo 5: Test Strategy"]:::flex
    Ch6["Capítulo 6: Design Principles"]:::meta
    Ch6 -.->|"avalia"| Ch1
    Ch6 -.->|"avalia"| Ch2
    Ch6 -.->|"avalia"| Ch3
    Ch6 -.->|"avalia"| Ch4
    Ch6 -.->|"avalia"| Ch5

    classDef stable fill:#1a5276,stroke:#333,color:#fff
    classDef stable2 fill:#2e86c1,stroke:#333,color:#fff
    classDef mid fill:#48c9b0,stroke:#333,color:#000
    classDef flex fill:#f9e79f,stroke:#333,color:#000
    classDef meta fill:#d5dbdb,stroke:#333,color:#000
```

O diagrama acima ilustra a estrutura de camadas do `STFB`. A concretude aumenta do Ch1 (mais estável) até o Ch4 (mais mutável); o Ch5 encarrega-se da verificação do Ch4 e o Ch6 encarrega-se da garantia de qualidade global em metanível.

### Notação Híbrida em 4 Camadas

O `ANMS` separa as informações em 4 camadas — "Fundamentos", "Requisitos", "Estrutura" e "Comportamento Concreto" — atribuindo a notação ideal a cada uma delas.

| Camada | Notação Principal | Papel |
| --- | --- | --- |
| `Foundation` | Linguagem natural + Tabelas | Humanos definem as fronteiras e premissas do projeto |
| `Requirements` | `EARS` + Fórmulas | Redigir requisitos unívocos em padrões estruturados |
| `Architecture` | `Mermaid` (codificação por cores obrigatória) | Sincronizar visualmente separação de responsabilidades e direção de dependência com a IA |
| `Specification` | `Gherkin` | Critérios de aceite usados diretamente pela IA na geração de código de testes |

### Ciclo de Vida da Especificação

O `ANMS` não é um documento fixo, mas operado como uma "planta dinâmica (*Living Documentation*)" na qual humanos apresentam requisitos e diagramas e lógica são enriquecidos pelo diálogo com a IA.

**Proposed_Specification_Lifecycle:**

```mermaid
flowchart TD
    User["Intencao_do_Usuario"] -->|"1_Entrada_de_Requisitos"| AI_Agent["Agente_de_Desenvolvimento_IA"]
    AI_Agent -->|"2_Entrevista_de_Esclarecimento"| User
    User -->|"3_Tomada_de_Decisao"| AI_Agent
    AI_Agent -->|"4_Gerar_Especificacao"| Spec["Especificacao_ANMS<br/>Ch1-Ch6_em_Markdown"]
    Spec -->|"5_Revisao_Humana"| User
    User -->|"6_Aprovacao"| AI_Agent
    AI_Agent -->|"7_Codificacao_Automatizada"| Code["Codigo_Fonte_e_Testes"]
    Code -->|"8_UAT"| User
```

O diagrama acima apresenta o ciclo de vida proposto da especificação, desde a intenção do usuário até a geração da especificação, codificação e `UAT`.

### Intenção de Design de Cada Capítulo

#### Capítulo 1. `Foundation` (Fundamentos)

A "Estrela Polar" do projeto. Composto por 9 seções: `Background`, `Issues`, `Goals`, `Approach`, `Scope`, `Constraints`, `Limitations`, `Glossary` e `Notation`. No desenvolvimento orientado por IA, três seções em especial exercem papel fundamental:

- **`Glossary` (Glossário):** alinha a interpretação de termos entre IA e humanos. Definir explicitamente o vocabulário de domínio evita equívocos da IA.
- **`Notation` (Convenção de Notação):** segue as RFCs 2119 e 8174, definindo as palavras-chave `SHALL`/`MUST` = obrigatório, `SHOULD` = recomendado e `MAY` = opcional. Explicita que `shall` na sintaxe `EARS` é sinônimo de `SHALL`.
- **`Limitations` (Limitações):** explicita os "compromissos conhecidos" situados entre `Scope` (o que não será feito) e `Constraints` (restrições invioláveis), evitando que a IA busque implementações perfeitas e caia em *over-engineering*.

#### Capítulo 2. `Requirements` (Requisitos)

Baseia-se na sintaxe `EARS`, combinando fórmulas matemáticas, tabelas e diagramas conforme adequado a cada requisito. O `EARS` oferece 6 padrões (`Ubiquitous`, `Event-driven`, `State-driven`, `Unwanted Behavior`, `Optional Feature` e `Complex`) para eliminar ambiguidades da linguagem natural. Como requisitos matemáticos (metas de desempenho, limiares etc.) não podem ser totalmente expressos apenas com `EARS`, admite-se o uso combinado de fórmulas.

#### Capítulo 3. `Architecture` (Arquitetura)

Ilustra a estrutura do software em `Mermaid` por meio de diagramas de componentes, de classes, de sequência e de transição de estados. É obrigatória a codificação por cores segundo as camadas arquiteturais em diagramas de componentes e de classes, pois o controle de layout do `Mermaid` é limitado e, sem cores, as fronteiras de responsabilidade ficam visualmente indistinguíveis. Como padrão, fornece-se a legenda das 4 camadas da `Clean Architecture` (`Entity` / `Use Case` / `Adapter` / `Framework`), substituível por legenda própria ao adotar outra arquitetura.

Decisões de design são alocadas neste mesmo capítulo como `ADRs` (*Architecture Decision Records*), para que design e justificativa possam ser lidos juntos; enviá-las ao apêndice gera o risco de quebra de referências.

#### Capítulo 4. `Specification` (Especificação)

Define critérios de aceite de `UAT` (*User Acceptance Testing*) em formato `Gherkin`. Concretiza os requisitos do Capítulo 2 em cenários verificáveis, assegurando rastreabilidade ao anotar o ID do requisito no formato `(traces: FR-xxx)` em cada cenário. Os resultados de teste (`PASS` / `CONDITIONAL` / `FAIL` / `SKIP`) são registrados logo abaixo de cada cenário, resultando em uma estrutura fácil para a IA preencher e para humanos revisarem.

#### Capítulo 5. `Test Strategy` (Estratégia de Testes)

Define diretrizes e matriz por nível de teste. Os detalhes individuais de casos de teste são delegados à IA, definindo-se aqui apenas "o que testar em qual nível". Isso torna clara a divisão de papéis: humanos focam na estratégia de testes e delegam à IA a produção em massa de casos de teste.

#### Capítulo 6. `Design Principles Compliance` (Conformidade com Princípios de Design de SW)

Camada de garantia de qualidade em metanível distinto do ciclo "definir, projetar, verificar" dos Capítulos 1 a 5. Verifica em formato de checklist a conformidade com 25 princípios de design de software, como `KISS`, `YAGNI`, `DRY` e `SOLID`, estruturando os critérios de revisão usados por humanos para verificar se o código gerado pela IA é tecnicamente adequado.

## Métodos

Para validar esta proposta, pesquisamos os principais formatos e frameworks de especificação em circulação:

- **IEEE 29148:** padrão internacional de engenharia de requisitos. Define qualidade de requisitos (univocidade, verificabilidade), mas tem alto custo de redação, sendo pesado demais na prática.
- **`arc42`:** template centrado em arquitetura. Alta afinidade com Markdown e excelente para definição estrutural.
- **RFC (*Request for Comments*):** processo de padronização da IETF especializado em compartilhar intenções de design, rico em contexto sobre "por que o design foi escolhido".
- **`Gherkin` (BDD):** especificação executável. Extremamente compatível com IA na geração de código de testes (*test-driven development*).
- **`EARS` (*Easy Approach to Requirements Syntax*):** padrões concisos em linguagem natural, adequados para definir rigorosamente regras do sistema, tratamento de exceções e comportamento dependente de estado.

## Resultados

Os resultados comparativos dos templates existentes pesquisados são apresentados abaixo.

**Comparação de Formatos de Especificação:**

| Formato | Abrangência | Custo de Redação | Legibilidade Humana | Adequação à IA | Observações |
| :--- | :---: | :---: | :---: | :---: | :--- |
| IEEE 29148 | ◎ | Alto | △ | △ | Rigoroso, mas verboso para IA |
| `arc42` | ○ | Médio | ○ | ○ | Ideal para compreensão estrutural |
| RFC | △ | Baixo | ◎ | △ | Bom para compartilhar intenção, falta estrutura |
| `Gherkin` | △ | Médio | ◎ | ◎ | Conectado diretamente à geração de testes |
| **`ANMS` (proposto)** | **◎** | **Baixo** | **◎** | **◎** | **`STFB` + notação híbrida** |

A análise revelou que nenhum formato isolado cobre todas as etapas do desenvolvimento com IA. Assim, concluiu-se que o "formato híbrido" — combinando `EARS` para requisitos de alto nível, `Gherkin` para comportamento detalhado e `Mermaid` para compreensão estrutural — é o mais eficiente para desenvolvimento com IA. Além disso, dispô-los em ordem de estabilidade segundo o princípio `STFB` permite controlar estruturalmente o alcance das alterações.

## Discussão

Esta seção discute a validade do formato proposto e considerações de design no desenvolvimento orientado por IA.

### 1. Resiliência a Alterações Proporcionada pelo `STFB`

Especificações tradicionais não possuem um princípio de design para a ordem dos capítulos, trazendo o risco de uma única alteração se propagar por todo o documento. No `STFB`, pelo Princípio de Dependências Estáveis, mudanças propagam-se sempre apenas aos capítulos inferiores. Por exemplo, adicionar ou alterar cenários `Gherkin` (Ch4) não afeta `Foundation` (Ch1) nem `Requirements` (Ch2). Isso também beneficia a IA, minimizando o escopo de contexto que precisa ser recarregado em caso de mudança.

### 2. Diagramas (`Mermaid`) São o Próprio "Design"

No desenvolvimento com IA, diagramas como `Mermaid` não são meros auxílios, mas o próprio design do software. Humanos têm dificuldade em encontrar falhas de design (como sobreposição de responsabilidades) em milhares de linhas de código, mas conseguem identificar distorções estruturais instantaneamente em diagramas. Para a IA também, os dados estruturados de diagramas em texto atuam como uma restrição poderosa (*blueprint*) para determinar com precisão estrutura de classes, divisão de arquivos e relações de herança. Tornar obrigatória a codificação por cores por camada assegura essa sincronização visual de design.

### 3. O Papel "Mínimo" que Cabe aos Humanos

Mesmo no desenvolvimento totalmente automatizado, as 3 etapas abaixo devem ser conduzidas por humanos:

1. **Apresentação de requisitos:** definição do conceito do software e dos problemas a resolver (Ch1 `Foundation`).
2. **Decisões importantes:** julgamento final em escolhas tecnológicas e pontos de bifurcação de especificação (Ch3 `Architecture Decisions`).
3. **Testes de aceitação (`UAT`):** aprovação final sobre se o produto atende aos requisitos de negócio (julgamento de `Result` do Ch4 `Specification`).

### 4. Definição Matemática de Validade

No conjunto de requisitos $R$ (*Requirements*), para que cada requisito individual $r$ (*requirement*), $r \in R$, seja válido (*Valid*), exige-se a seguinte condição:

$$
\forall r \in R, \quad Valid(r) \iff Unambiguous(r) \land Verifiable(r)
$$

Aqui, $Valid(r)$ designa "o estado em que a IA pode implementar sem hesitação e verificar automaticamente a corretude". O `EARS` ajuda a estabelecer a "univocidade ( $Unambiguous$ )" e o `Gherkin` ajuda a estabelecer a "verificabilidade ( $Verifiable$ )", cumprindo essa condição matemática e permitindo verificar automaticamente a corretude do código gerado pela IA. O Ch6 (`Design Principles Compliance`) atua como camada complementar, garantindo que a implementação gerada a partir desses requisitos válidos também seja tecnicamente adequada.

## Escalabilidade: Hierarquia de Especificação em Três Níveis

O `ANMS` foi projetado sob a premissa de "caber em 1 janela de contexto". Para atender projetos cuja escala rompe essa premissa, define-se o seguinte caminho de escalabilidade em três níveis.

| Nível | Sigla | Nome Oficial | Representação | Porte |
| :---: | --- | --- | --- | --- |
| 1 | `ANMS` | AI-Native Minimal Spec | Arquivo Markdown único | Cabe em 1 janela de contexto |
| 2 | `ANPS` | AI-Native Plural Spec | Múltiplos arquivos Markdown + `Common Block` | Não cabe, mas dispensa GraphDB |
| 3 | `ANGS` | AI-Native Graph Spec | GraphDB + Git (MD é uma visualização) | Grande porte |

**Princípios de design dos três níveis:**

- Todos os níveis compartilham a estrutura de capítulos `STFB` (topo rígido, base flexível)
- Níveis superiores são extensões dos inferiores, não propostas antagônicas
- O porte é avaliado no início do projeto para selecionar o nível adequado

**Visão geral do `ANPS` (Nível 2):**

O `ANPS` mantém a estrutura `STFB` do `ANMS` enquanto divide os arquivos por capítulo. A unidade de divisão segue a fronteira de *ownership* da especificação: `spec-foundation` (Ch1-2: elaborado pelo `srs-writer`) e `spec-architecture` (Ch3-6: detalhado pelo `architect`). Cada arquivo recebe um `Common Block` (identificação, estado e workflow do documento) e um `Form Block` (campos estruturados específicos do tipo), assegurando a coordenação entre agentes por meio da estrutura documental.

**Visão geral do `ANGS` (Nível 3):**

O `ANGS` transfere o corpo da especificação do Markdown para o GraphDB e redefine o Markdown como visualização (*view*). Conceitua Markdown, GraphDB e Git como uma relação triangular em teoria das categorias e viabiliza a minimização de contexto por meio do funtor esquecido (*forgetful functor*). Consulte o artigo complementar [2] para detalhes.

## Conclusão

Este artigo propôs o template `ANMS` para desenvolvimento quase totalmente automatizado com IA. A estrutura de capítulos `STFB` (topo rígido, base flexível) controla estruturalmente o alcance das alterações, enquanto a notação híbrida de `EARS`, `Gherkin` e `Mermaid` permite redigir cada camada em seu formato ideal. A composição em 6 capítulos (`Foundation` / `Requirements` / `Architecture` / `Specification` / `Test Strategy` / `Design Principles Compliance`) cobre todas as etapas de definição, design, verificação e garantia de qualidade, mantendo a concisão necessária para caber na janela de contexto da IA. Operar esse formato como documentação viva (*Living Documentation*) viabiliza um desenvolvimento resiliente a mudanças de especificação que maximiza a precisão das implementações geradas pela IA.

**Referenciais do formato.** O [artigo de Clean Architecture](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) fundamenta a separação em camadas, o [artigo de EARS](https://ieeexplore.ieee.org/document/5328509) e a [referência Gherkin](https://cucumber.io/docs/gherkin/reference/) descrevem as notações, o [template arc42](https://arc42.org/) e a [norma de engenharia de requisitos](https://www.iso.org/standard/72089.html) servem de referência para estrutura, e o [artigo de Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) descreve o registro de decisões arquiteturais.

## Referências

1. Martin, R.C. [Artigo The Clean Architecture por Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) — Stable Dependencies Principle (SDP), Stable Abstractions Principle (SAP)
2. [ANGS (AI-Native Graph Spec) — Gerenciamento de Especificações e Coordenação de Agentes via Estrutura de Grafo](angs-essay.md)
3. Mavin, A., et al. [Artigo IEEE EARS: Easy Approach to Requirements Syntax](https://ieeexplore.ieee.org/document/5328509) — IEEE, 2009
4. Cucumber. [Documentação oficial de referência do Gherkin](https://cucumber.io/docs/gherkin/reference/)
5. Starke, G. [Template de Arquitetura arc42](https://arc42.org/)
6. ISO/IEC/IEEE. [Norma ISO/IEC/IEEE 29148:2018 — Requirements Engineering](https://www.iso.org/standard/72089.html)
7. Bradner, S. [RFC 2119 — Palavras-chave para indicar níveis de requisitos em RFCs](https://datatracker.ietf.org/doc/html/rfc2119) — IETF, 1997
8. Leiba, B. [RFC 8174 — Ambiguidade entre maiúsculas e minúsculas nas palavras-chave da RFC 2119](https://datatracker.ietf.org/doc/html/rfc8174) — IETF, 2017
9. Nygard, M. [Artigo Documenting Architecture Decisions por Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — Referência do formato ADR

## Apêndice

### Apêndice A: Padrões Básicos de Sintaxe EARS

Utilizar os padrões abaixo ao instruir a IA permite eliminar ambiguidades.

| Padrão | Sintaxe | Uso |
| --- | --- | --- |
| Ubiquitous | The [System] shall [Response]. | Requisitos sempre válidos |
| Event-driven | **When** [Trigger], the [System] shall [Response]. | Requisitos disparados por evento |
| State-driven | **While** [In State], the [System] shall [Response]. | Requisitos dependentes de estado |
| Unwanted Behavior | **If** [Trigger], then the [System] shall [Response]. | Fluxos anômalos e tratamento de erros e exceções |
| Optional Feature | **Where** [Feature is included], the [System] shall [Response]. | Funcionalidades opcionais ou condicionais |
| Complex | **When** [Trigger], **while** [In State], the [System] shall [Response]. | Requisitos de condição composta |

### Apêndice B: Exemplo de Especificação de Direção Autônoma Usando `ANMS`

Abaixo apresenta-se um exemplo de especificação derivada segundo a estrutura de capítulos do `ANMS` a partir do conceito de "um carro com motorista particular", demonstrando o processo de estruturar especificações partindo da experiência do usuário em vez de detalhes técnicos de implementação.

~~~~markdown
**1. Foundation**

- **Background:** Clientes de alta renda buscam a experiência de deslocamento com motorista particular — basta informar o destino para chegar com segurança, conforto e pontualidade. Porém, motoristas humanos têm alto custo de contratação e dificultam disponibilidade 24 horas.
- **Issues:** Motoristas humanos apresentam variações de qualidade por fadiga ou condições de saúde, além de limitações no atendimento de madrugada e início da manhã.
- **Goals:** Oferecer a experiência "basta dizer o destino" 24 horas por dia, 365 dias por ano, sem motorista humano.
- **Approach:** Software de direção autônoma em 3 camadas: percepção ambiental via fusão de sensores (`LiDAR` + câmera), planejamento de rota e controle veicular.
- **Scope:** *In-scope*: condução autônoma em vias comuns e rodovias, definição de destino por diálogo com o passageiro. *Out-of-scope*: vias não pavimentadas e pistas com neve acumulada.
- **Constraints:** Tempo de resposta da frenagem de emergência em até 100ms (conformidade com legislação de trânsito e ISO 22737).
- **Limitations:** Em condições climáticas severas (chuva forte, neblina densa), interromper a condução autônoma e estacionar em local seguro. Suporte pleno a todos os climas fica para versão futura.
- **Glossary:** Modo Motorista Particular (`Chauffeur Mode`) = modo de condução no qual o passageiro informa apenas o destino e o sistema realiza integralmente seleção de rota, condução e estacionamento.
- **Notation:** `shall` indica obrigação. Os requisitos usam identificadores `FR-NNN` e os cenários referenciam esses identificadores. [RFC 2119][7] e [RFC 8174][8].

**2. Requirements (EARS)**

- **FR-001** — **Ubiquitous:** The System shall priorizar acima de tudo a segurança do passageiro e cumprir a legislação de trânsito.
- **FR-002** — **Event-driven:** When o passageiro informar o destino por voz, the System shall calcular a rota ótima e iniciar a condução após confirmação.
- **FR-003** — **Event-driven:** When um obstáculo for detectado a até 2m à frente, the System shall acionar imediatamente o freio de emergência.
- **FR-004** — **State-driven:** While trafegando no modo motorista particular, the System shall exibir ao passageiro a localização atual e o horário estimado de chegada.
- **FR-005** — **Unwanted Behavior:** If uma anomalia de sensor for detectada, then the System shall estacionar em local seguro no acostamento e notificar a situação ao passageiro.
- **FR-006** — **Complex:** When chegar ao destino, while houver vaga de estacionamento disponível, the System shall executar estacionamento automatizado.

**3. Architecture**

**Chauffeur_Mode_Sequence:**

```mermaid
sequenceDiagram
    participant P as Passageiro
    participant V as VoiceInterface
    participant N as Navigator
    participant D as DrivingController
    participant S as SensorFusion
    participant B as BrakeActuator

    P->>V : tell_destination(Tokyo_Station)
    V->>N : request_route(Tokyo_Station)
    N->>D : start_driving(optimal_route)
    S->>D : detect_obstacle(distance_1.5m)
    D->>B : trigger_emergency_brake
    B-->>D : brake_applied
    D-->>P : notify(emergency_stop_executed)
```

**4. Specification (Gherkin)**

```gherkin
Feature: Modo Motorista Particular

  Background:
    Given o veículo está iniciado no modo motorista particular

  Rule: Condução autônoma por indicação de destino

    Scenario: SC-001 Iniciar condução indicando destino por voz (traces: FR-002)
      Given o veículo está parado
      When o passageiro informa por voz "Até a Estação de Tóquio"
      Then o sistema calcula a rota ótima e exibe na tela
      And inicia a condução após confirmação do passageiro

```

**Result (SC-001):** SKIP  
**Remark:** Exemplo documental sem execução.

```gherkin
Feature: Chauffeur Mode

  Background:
    Given o veículo está iniciado no Chauffeur Mode

  Rule: Garantia de segurança do passageiro

    Scenario: SC-002 Parada de emergência ao detectar obstáculo à frente durante condução (traces: FR-003)
      Given o veículo trafega a 40km/h no modo motorista particular
      When um pedestre é detectado a 1,5m à frente
      Then o sistema aciona o freio de emergência em até 100ms
      And o veículo para em segurança
      But o risco de ferimento ao passageiro por frenagem brusca é minimizado

```

**Result (SC-002):** SKIP  
**Remark:** Exemplo documental sem execução.

```gherkin
Feature: Chauffeur Mode

  Background:
    Given o veículo está iniciado no Chauffeur Mode

  Rule: Garantia de segurança do passageiro

    Scenario: SC-003 Parada segura em anomalia de sensor (traces: FR-005)
      Given o veículo trafega no modo motorista particular
      When é detectada uma anomalia no sensor LiDAR
      Then o sistema estaciona em local seguro no acostamento
      And notifica o passageiro com "Parado devido a anomalia de sensor"
```

**Result (SC-003):** SKIP  
**Remark:** Exemplo documental sem execução.
~~~~

### Apêndice C: Exemplo de Instrução (*Prompt*) para IA

> "Leia a especificação `ANMS` anexada e proponha primeiro uma estrutura de diretórios com base nos diagramas de arquitetura (`Mermaid`). Após aprovação, gere a implementação e o código de testes que passem nos cenários `Gherkin`."
