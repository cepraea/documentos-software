# ANMS v0.33 — Template de Especificação Minimalista AI-Native

## Princípio de Design da Especificação: STFB (*Stable Top, Flexible Bottom*) — Topo Rígido, Base Flexível

Uma estrutura de capítulos inspirada no Princípio de Dependências Estáveis (*Stable Dependencies Principle*, ou `SDP`) de Robert C. Martin. Os capítulos superiores são rígidos (estáveis e com baixa frequência de alteração), enquanto os capítulos inferiores são flexíveis (concretos e com alta frequência de alteração). Alterações nos capítulos superiores exigem revisão dos capítulos inferiores, mas alterações restritas aos capítulos inferiores não exigem revisão dos capítulos superiores.

```text
  Capítulo 1  Foundation       ← Rígido: Mais estável / Mais abstrato
  Capítulo 2  Requirements
  Capítulo 3  Architecture
  Capítulo 4  Specification    ← Flexível: Mais mutável / Mais concreto
```

Este template foi projetado como o primeiro nível (`ANMS`) da hierarquia de especificações em três níveis (`ANMS` / `ANPS` / `ANGS`). Em escalas que cabem em 1 janela de contexto, utiliza-se como arquivo único. Quando não couber, divide-se em arquivos por capítulo como `ANPS` (*AI-Native Plural Spec*):

- **`spec-foundation`** (Ch1-2: Foundation e Requirements) — `Owner`: `srs-writer`
- **`spec-architecture`** (Ch3-6: Architecture, Specification, Test Strategy e Design Principles) — `Owner`: `architect`

No formato `ANPS`, cada arquivo recebe um `Common Block` + `Form Block` (conforme as regras de gestão documental). A estrutura `STFB` é mantida mesmo com a divisão em arquivos.

**3 responsabilidades lideradas por humanos:**

Mesmo no desenvolvimento totalmente automatizado, as três atividades abaixo são lideradas por humanos (consulte §1.1 das Regras de Processo):

1. **Apresentação do conceito** (entrada do Ch1 Foundation) — o que deseja construir e por que é necessário
2. **Decisões importantes** (decisões do Ch3 Architecture Decisions) — seleção tecnológica e direcionamento arquitetural
3. **Testes de aceitação** (veredito de `Result` do Ch4 Specification) — verificar se o produto final atende aos requisitos de negócio

---

## Estrutura de Capítulos

| # | Inglês | Português | Notação Principal | Estabilidade |
| --- | --- | --- | --- | --- |
| 1 | **Foundation** | Fundamentos | Linguagem natural + Tabelas | Mais estável |
| 2 | **Requirements** | Requisitos | EARS + Fórmulas + Tabelas + Diagramas | Estável |
| 3 | **Architecture** | Arquitetura | Mermaid + Tabelas | Moderadamente estável |
| 4 | **Specification** | Especificação | Gherkin + Tabelas + Blocos de código | Muda frequentemente |
| 5 | **Test Strategy** | Estratégia de Testes | Tabelas | Muda frequentemente |
| 6 | **Design Principles Compliance** | Conformidade com Princípios de Design de SW | Tabelas | Variável (atualizado nas revisões) |
| A | **Appendix** | Apêndice | Formato livre | — |

---

## Estrutura de Seções

### Capítulo 1. Foundation (Fundamentos)

A "Estrela Polar" do projeto. Premissa de todos os capítulos seguintes. A camada mais estável e menos sujeita a mudanças.

| Seção | Inglês | Português | Conteúdo |
| --- | --- | --- | --- |
| 1.1 | Background | Contexto | Por que este software é necessário; situação atual do domínio |
| 1.2 | Issues | Problemas | Problemas concretos da situação atual |
| 1.3 | Goals | Objetivos | Definição de sucesso; estado a ser alcançado |
| 1.4 | Approach | Abordagem de Solução | Stack tecnológica e direcionamento arquitetural |
| 1.5 | Scope | Escopo | O que será feito (*In-scope*) e o que não será feito (*Out-of-scope*) neste projeto |
| 1.6 | Constraints | Restrições | Restrições invioláveis do projeto (técnicas, legais, regulatórias, éticas, de patentes etc.) |
| 1.7 | Limitations | Limitações | Compromissos conhecidos que não atendem plenamente aos requisitos, mas são aceitáveis |
| 1.8 | Glossary | Glossário | Definições de termos específicos do projeto; alinha a interpretação de termos entre IA e humanos |
| 1.9 | Notation | Convenção de Notação | Conforme RFC 2119/8174. Exemplos de palavras-chave: `SHALL`/`MUST` = obrigatório, `SHOULD` = recomendado, `MAY` = opcional. O `shall` do EARS é sinônimo de `SHALL` |

### Capítulo 2. Requirements (Requisitos)

Requisitos que o sistema deve atender. Descritos no formato adequado a cada requisito: sintaxe EARS, fórmulas, tabelas, diagramas etc.

| Seção | Inglês | Português | Conteúdo |
| --- | --- | --- | --- |
| 2.1 | Functional Requirements | Requisitos Funcionais | Requisitos das funcionalidades oferecidas pelo sistema |
| 2.2 | Non-Functional Requirements | Requisitos Não Funcionais | Requisitos de desempenho, segurança, disponibilidade etc. |

Padrões de Sintaxe EARS:

| Padrão | Sintaxe | Uso |
| --- | --- | --- |
| Ubiquitous | The [System] shall [Response]. | Requisitos sempre válidos |
| Event-driven | **When** [Trigger], the [System] shall [Response]. | Requisitos disparados por evento |
| State-driven | **While** [In State], the [System] shall [Response]. | Requisitos dependentes de estado |
| Unwanted Behavior | **If** [Trigger], then the [System] shall [Response]. | Fluxos anômalos e tratamento de erros e exceções |
| Optional Feature | **Where** [Feature is included], the [System] shall [Response]. | Funcionalidades opcionais ou condicionais |
| Complex | **When** [Trigger], **while** [In State], the [System] shall [Response]. | Requisitos de condição composta |

Nota: o termo `shall` na sintaxe EARS é sinônimo de `SHALL`, definido na seção 1.9 (*Notation*).

### Capítulo 3. Architecture (Arquitetura)

Estrutura do software e decisões de design. Define a estrutura técnica necessária para concretizar os requisitos do Capítulo 2.

| Seção | Inglês | Português | Conteúdo |
| --- | --- | --- | --- |
| 3.1 | Architecture Concept | Conceito Arquitetural | Tipo de arquitetura adotada (CA, Hexagonal, Layered etc.) e definição da legenda |
| 3.2 | Components | Componentes | Divisão de partes e responsabilidades; diagrama de componentes (colorido pela legenda de 3.1). Quando houver integração com IA/LLM, definir também o posicionamento dos templates de prompt (`src/prompts/` etc.), esquemas de entrada e saída, estratégia e diretrizes de testes e contramedidas contra alucinações |
| 3.3 | File Structure | Estrutura de Arquivos | Estrutura de diretórios e correspondência entre componentes e pastas |
| 3.4 | Domain Model | Modelo de Domínio | Definição de estrutura, relacionamentos e estados; diagrama de classes (colorido pela legenda de 3.1), diagrama ER e diagrama de transição de estados |
| 3.5 | Behavior | Comportamento | Fluxos de processamento e interações; diagramas de sequência e diagramas de atividades |
| 3.6 | Decisions | Decisões de Design | ADR (*Architecture Decision Records*): motivos da decisão, alternativas e decisor. Recomenda-se o formato ADR de Michael Nygard (`Status` / `Context` / `Decision` / `Consequences`) |

É obrigatória a codificação por cores baseada nas camadas arquiteturais em diagramas de componentes e de classes. O padrão utiliza as 4 camadas da Clean Architecture (legenda abaixo). Ao adotar outra arquitetura, defina uma legenda própria na seção 3.1.

**Legenda Padrão: Camadas da Clean Architecture (comum a diagramas de componentes e de classes):**

```mermaid
graph RL
    subgraph Legend["Legenda de Camadas CA (direção de dependência)"]
        direction RL

        L_F["Framework"]:::framework -->|"depende de"| L_A["Adapter"]:::adapter
        L_A -->|"depende de"| L_U["Use Case"]:::usecase
        L_U -->|"depende de"| L_E["Entity"]:::entity
    end

    classDef entity fill:#FF8C00,stroke:#333,color:#000
    classDef usecase fill:#FFD700,stroke:#333,color:#000
    classDef adapter fill:#90EE90,stroke:#333,color:#000
    classDef framework fill:#87CEEB,stroke:#333,color:#000
```

| Camada CA | Papel | Cor | Hex |
| --- | --- | --- | --- |
| Entity | Dados de domínio e lógica central | Laranja | `#FF8C00` |
| Use Case | Orquestração da lógica de negócios | Dourado | `#FFD700` |
| Adapter | Adaptação de interfaces externas | Verde | `#90EE90` |
| Framework | UI, dispositivos e serviços externos | Azul | `#87CEEB` |

### Capítulo 4. Specification (Especificação)

Camada concreta e frequentemente alterada. Definições em nível diretamente conversível em código pela IA.

A seção 4.1 (*Scenarios*, em Gherkin) tem posição fixa; as seções a partir de 4.2 são selecionadas conforme a natureza do projeto.

#### 4.1 Scenarios (Cenários)

Critérios de aceitação de UAT (*User Acceptance Testing*) em formato Gherkin. Concretiza os requisitos do Capítulo 2 em cenários verificáveis. Os resultados de teste são registrados imediatamente abaixo de cada cenário. Para assegurar rastreabilidade, anote em cada linha `Scenario` o ID do requisito correspondente no formato `(traces: FR-xxx)`.

Definições de status de `Result` (excluir os status não aplicáveis ao utilizar):

| Status | Significado |
| --- | --- |
| `PASS` | Atende aos critérios de aceitação |
| `CONDITIONAL` | Basicamente OK, mas condicional; registrar melhorias em `Remark` |
| `FAIL` | Não atende aos critérios de aceitação; correção obrigatória |
| `SKIP` | Não testado ou não aplicável; registrar motivo em `Remark` |

Template Gherkin:

~~~markdown
```gherkin
Feature: [Nome da Funcionalidade]

  Background:
    Given [Pré-condição comum a todos os cenários]

  Rule: [Nome da Regra de Negócio]

    Scenario: SC-001 [Nome do Cenário] (traces: FR-xxx)
      Given [Pré-condição]
      And [Pré-condição adicional]
      When [Operação / Evento]
      Then [Resultado esperado]
      And [Resultado esperado adicional]
      But [O que não deve ocorrer]
```

**Result:** PASS  CONDITIONAL  FAIL  SKIP
**Remark:**

---

```gherkin
Scenario: SC-002 [Nome do Cenário] (traces: FR-xxx)
  Given [Pré-condição]
  When [Operação / Evento]
  Then [Resultado esperado]
```

**Result:** PASS  CONDITIONAL  FAIL  SKIP
**Remark:**
~~~

#### Candidatos de Seção a Partir de 4.2

Selecionar conforme o projeto:

| Candidato | Inglês | Português | Cenário de Aplicação |
| --- | --- | --- | --- |
| 4.x | UI Elements Map | Mapa de Elementos de UI | Aplicações com UI |
| 4.x | Configuration | Definição de Configurações | Aplicações com objetos de configuração |
| 4.x | API Definition | Definição de API | Aplicações que fornecem ou consomem APIs |
| 4.x | Data Schema | Schema de Dados | Aplicações que usam banco de dados |
| 4.x | State Management | Gestão de Estados | Aplicações com transições de estado complexas |
| 4.x | Algorithm | Algoritmo | Lógica matemática, criptográfica ou de cálculo |
| 4.x | Error Handling | Tratamento de Erros | Aplicações que exigem definições sistemáticas ou uma taxonomia formal de erros |

### Capítulo 5. Test Strategy (Estratégia de Testes)

Diretrizes por nível de teste. Os detalhes individuais de casos de teste são delegados à IA; aqui define-se "o que testar em qual nível".

Matriz de Testes (exemplo de template; adicionar ou remover linhas conforme o projeto):

| Nível de Teste | Alvo | Diretriz | Ferramenta / Framework | Critério de Aprovação |
| --- | --- | --- | --- | --- |
| Teste Unitário | Toda a lógica de negócios | Geração automática pela IA; meta de cobertura: [X]% | [ex.: Vitest] | Taxa de aprovação >= [X]% |
| Teste de Integração | [Listar pontos de integração] | [Diretriz] | [ex.: Vitest] | Taxa de aprovação 100% |
| Teste de Desempenho | [APIs/processos alvo] | Baseado nas metas numéricas de NFR do Capítulo 2 | [ex.: k6] | [Valores-alvo] |
| Teste E2E | [Principais fluxos de usuário] | Corresponde aos cenários Gherkin do Capítulo 4.1 | [ex.: Playwright] | Todos os cenários `PASS` |

### Capítulo 6. Design Principles Compliance (Conformidade com Princípios de Design de SW)

Verifica se a arquitetura e a implementação respeitam os princípios de design de software. Camada de garantia de qualidade em um metanível distinto do ciclo "definir, projetar, verificar" dos Capítulos 1 a 5.

Princípios podem ser adicionados ou removidos conforme a natureza do projeto.

| Categoria | Identificador | Nome Oficial | Perspectiva de Verificação |
| --- | --- | --- | --- |
| Nomeação | Naming | — | Os nomes transmitem a intenção? Estão alinhados ao vocabulário de domínio (Capítulo 1.8)? |
| Dependências | Dependency Direction | — | A direção de dependência respeita as camadas arquiteturais do Capítulo 3.1? |
| Dependências | SDP | Stable Dependencies Principle | A dependência aponta para um módulo mais estável (menor frequência de mudança) do que o próprio? |
| Simplicidade | KISS | Keep It Simple, Stupid | Escolheu-se a solução mais simples que funciona? |
| Simplicidade | YAGNI | You Aren't Gonna Need It | Não há funcionalidades desnecessárias no momento? Evitou-se *over-engineering*? |
| Simplicidade | DRY | Don't Repeat Yourself | Não há duplicação de código, lógica ou definições? |
| Separação de responsabilidades | SoC | Separation of Concerns | As preocupações estão adequadamente separadas? |
| Separação de responsabilidades | SRP | Single Responsibility Principle | Cada classe/módulo possui uma única responsabilidade? |
| Separação de responsabilidades | SLAP | Single Level of Abstraction Principle | O nível de abstração dentro de cada função é uniforme? |
| SOLID | OCP | Open-Closed Principle | Está aberto para extensão e fechado para modificação? |
| SOLID | LSP | Liskov Substitution Principle | Classes filhas podem substituir classes pais sem quebrar o comportamento? |
| SOLID | ISP | Interface Segregation Principle | As interfaces estão devidamente segregadas? |
| SOLID | DIP | Dependency Inversion Principle | As dependências são em abstrações e não em implementações concretas? |
| Acoplamento | LoD | Law of Demeter | Evita-se explorar estruturas internas de outros objetos (usando apenas colaboradores diretos)? |
| Acoplamento | CQS | Command-Query Separation | Comandos e consultas estão separados? |
| Legibilidade | POLA | Principle of Least Astonishment | O comportamento corresponde ao que o leitor espera? |
| Legibilidade | PIE | Program Intently and Expressively | O código expressa claramente sua intenção? |
| Testes | Testability | — | O código facilita a escrita de testes unitários e a injeção de dublês de teste (*mocks* e *stubs*)? |
| Pureza | Pure/Impure | — | Funções puras e funções com efeitos colaterais estão separadas e organizadas? |
| Transição de estados | State Transition | — | A verificação das condições de transição e a execução da transição estão separadas? |
| Concorrência | Concurrency Safety | — | Evitam-se deadlocks, race conditions e glitches? |
| Erros | Error Propagation | — | Os erros não são silenciados, sendo propagados e tratados adequadamente? |
| Gestão de recursos | Resource Lifecycle | — | Aquisição e liberação de recursos (conexões, arquivos, memória) estão pareadas? |
| Imutabilidade | Immutability | — | Valores que não precisam ser modificados são imutáveis (*immutable*)? |
| Eficiência de recursos | Resource Efficiency | — | Carga de CPU, uso de memória e desgaste de armazenamento estão dentro dos limites aceitáveis? |

### Appendix (Apêndice)

| Seção | Inglês | Português | Conteúdo |
| --- | --- | --- | --- |
| A.1 | References | Referências | Links para normas e materiais externos |
| A.2 | Licenses | Licenças | Informações de licença de bibliotecas dependentes |
| A.3 | Changelog | Histórico de Alterações | Histórico de versões deste documento |
| A.x | (Outros) | (Outros) | Materiais suplementares específicos do projeto |

---

> As seções de justificativa e referências documentam o próprio template. Podem ser removidas ao redigir a especificação de um projeto.

## Justificativa da estrutura

| Decisão | Justificativa |
| --- | --- |
| STFB / Topo rígido, base flexível (aplicação de SDP) | A ordem dos capítulos segue o *Stable Dependencies Principle*: superior = estável/abstrato, inferior = mutável/concreto |
| Unificação de SRS/SWS → documento único | Para inserir toda a informação na janela de contexto da IA; referências fragmentadas induzem alucinações (*hallucination*) |
| 5 padrões EARS + Complex | `When`/`While`/`If`/`Where` + `Ubiquitous` + padrão composto; cobertura completa |
| Híbrido EARS + fórmulas matemáticas | O EARS isoladamente não expressa especificações matemáticas; usar cada um conforme o domínio |
| Codificação por cores obrigatória por camada no Mermaid | O controle de layout do Mermaid é fraco; sem cores, fronteiras de responsabilidade ficam visualmente indistinguíveis |
| CA como legenda padrão, substituível | Ao adotar arquiteturas além da CA (Hexagonal, Layered etc.), definir legenda própria em 3.1 |
| Cores padrão da legenda | Entity (laranja `#FF8C00`), UseCase (dourado `#FFD700`), Adapter (verde `#90EE90`), Framework (azul `#87CEEB`) |
| Inclusão de Architecture Concept em 3.1 | O ponto de partida para colorir é escolher o conceito arquitetural; estrutura a sequência: escolha → design → visualização colorida |
| File Structure independente em Ch3.3 | Alterar pastas = alterar arquitetura; seção crucial para explicitar o mapeamento componente-pasta |
| ADR posicionado no capítulo Architecture | Permite ler design e justificativa juntos; enviar ao apêndice cria risco de referências quebradas |
| Gherkin fixo em Ch4.1 | Gherkin são critérios de aceitação UAT = concretização da especificação; menos estável que EARS → posicionado abaixo pelo SDP |
| Cobertura de todas as palavras-chave Gherkin | `Feature`, `Background`, `Rule`, `Scenario`, `Given`/`And`/`When`/`Then`/`And`/`But`; o template apresenta todas as construções |
| `Result`/`Remark` logo abaixo do cenário | Cenário e resultado adjacentes; fácil para a IA preencher e para humanos revisarem |
| Rastreabilidade de ID de requisito no cenário | O formato `(traces: FR-xxx)` vincula o ID do requisito e assegura rastreabilidade |
| 4 opções de `Result` (`PASS`/`CONDITIONAL`/`FAIL`/`SKIP`) | Explicita aprovação condicional; operação por exclusão dos não aplicáveis; separação por espaço evita conflitos de delimitadores |
| Capítulo Specification por seções candidatas | Para aplicar a qualquer desenvolvimento de software; seleção conforme o domínio |
| Test Strategy independente em Ch5 | Detalhes de casos de teste delegados à IA; define-se apenas diretriz e matriz |
| Design Principles Compliance independente em Ch6 | Camada de garantia de qualidade em metanível distinto do ciclo "definir, projetar, verificar" dos Ch1-5 |
| Cobertura de princípios do Ch6 por categoria | Naming → Dependências → Simplicidade → Separação → SOLID → Acoplamento → Legibilidade; nomeação e direção de dependência como prioridade; coluna de nome oficial incluída para explicar siglas |
| Adição de SDP ao Ch6 | Princípio central do STFB; também deve ser verificado em nível de código; diferente de `Dependency Direction` (direção vs. estabilidade) |
| Adição de Limitations | Explicita os "compromissos aceitos" entre `Scope` (não fazer) e `Constraints` (não violar) |
| Adição de Glossary | Sincronização de vocabulário com a IA |
| Notation posicionado em Ch1.9 | Regras de notação aplicáveis a todo o documento pertencem à camada Foundation; conforme RFC 2119/8174; relação com `shall` do EARS explicitada |

---

## Referências

1. Martin, R.C. [Artigo The Clean Architecture por Robert C. Martin](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html) — Stable Dependencies Principle (SDP), Stable Abstractions Principle (SAP)
2. Mavin, A., et al. [Artigo IEEE EARS: Easy Approach to Requirements Syntax](https://ieeexplore.ieee.org/document/5328509) — IEEE, 2009
3. Cucumber. [Documentação oficial de referência do Gherkin](https://cucumber.io/docs/gherkin/reference/)
4. Starke, G. [Template de Arquitetura arc42](https://arc42.org/)
5. ISO/IEC/IEEE. [Norma ISO/IEC/IEEE 29148:2018 — Requirements Engineering](https://www.iso.org/standard/72089.html)
6. Bradner, S. [RFC 2119 — Palavras-chave para indicar níveis de requisitos em RFCs](https://datatracker.ietf.org/doc/html/rfc2119) — IETF, 1997
7. Leiba, B. [RFC 8174 — Ambiguidade entre maiúsculas e minúsculas nas palavras-chave da RFC 2119](https://datatracker.ietf.org/doc/html/rfc8174) — IETF, 2017
8. Nygard, M. [Artigo Documenting Architecture Decisions por Michael Nygard](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions) — Referência do formato ADR
