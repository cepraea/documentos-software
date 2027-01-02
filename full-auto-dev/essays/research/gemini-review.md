# Relatório de Revisão da Arquitetura de Especificação `ANMS`

> Revisão histórica. O ensaio [ANGS vigente](../angs-essay.md) define o GraphDB como corpo da especificação e o Git como histórico. A análise de CQRS (*Command Query Responsibility Segregation*) nesta revisão se refere à versão avaliada.

## 1. Mudança de Paradigma na Engenharia de Software e Contexto de Avaliação

Na história da engenharia de software, os métodos de desenvolvimento sempre evoluíram no sentido de elevar o nível de abstração do código escrito por humanos. Entretanto, o salto tecnológico ocorrido entre 2024 e 2026 não representou uma simples abstração de linguagem, mas o surgimento de um novo paradigma que trata o próprio Modelo de Linguagem Grande (`LLM`) como um "ambiente de execução (*runtime*)" não determinístico. Com essa transição, vem se consolidando um novo campo denominado *"Promptware Engineering"* (Engenharia de Promptware), que gerencia sistematicamente prompts em linguagem natural como artefatos de software de primeira classe (*First-class artifacts*) [1, 2, 3].

Enquanto o software tradicional dependia de linguagens de programação determinísticas, o promptware depende da linguagem natural — ambígua e sensível ao contexto —, tornando indispensável uma nova governança em todo o processo, da definição de requisitos à implementação (referências originais 2 e 4).

Simultaneamente, vem se disseminando rapidamente o *"Spec-Driven Development (`SDD`: Desenvolvimento Orientado por Especificação)"*, representado por ferramentas como o `Spec Kit` proposto pelo GitHub. O `SDD` é uma abordagem que define especificações detalhadas antes da escrita do código como um "contrato vivo (*Living contract*)", atuando como fonte absoluta de verdade (*Source of Truth*) para agentes de IA [GitHub Spec Kit](https://github.com/github/spec-kit) (referência original 6). O papel do desenvolvedor transforma-se fundamentalmente de "digitador" que escreve código manualmente para "guardião" que supervisiona a arquitetura gerada pela IA [GitHub Spec Kit](https://github.com/github/spec-kit).

Este relatório avalia de forma multifacetada e objetiva, à luz de um amplo conjunto de pesquisas prévias e tendências tecnológicas, o valor estratégico e a validade técnica de uma arquitetura específica de gestão de especificações caracterizada pela unificação de especificação de requisitos (`SRS`) e especificação de trabalho (`SWS`) em um único documento, pelo princípio `STFB` (*Stable Top, Flexible Bottom*), pela aplicação das sintaxes `EARS` e `Gherkin`, pela manutenção de `ADRs` (Registros de Decisão Arquitetural) e pela explicitação cromática da `Clean Architecture` com `Mermaid`.

## 2. Estabilidade Arquitetural e Otimização do Contexto de Prompt

### 2.1 Princípio `STFB` e o Princípio de Dependências Estáveis (`SDP`)

O princípio `STFB` (*Stable Top, Flexible Bottom*), que desempenha papel central na arquitetura avaliada, pode ser considerado uma elevação sofisticada do Princípio de Dependências Estáveis (*Stable Dependencies Principle*: `SDP`), proposto por Robert C. Martin, aplicado à gestão estrutural de documentos.

No design orientado a objetos tradicional, o acoplamento e a estabilidade entre pacotes são quantificados pela fórmula abaixo:

$$
I = \frac{C_e}{C_e + C_a}
$$

Aqui, $I$ representa a instabilidade (*Instability*), $C_e$ representa o acoplamento eferente (número de componentes externos dos quais se depende) e $C_a$ representa o acoplamento aferente (número de componentes externos que dependem deste).

Aplicar esse arcabouço teórico à estrutura documental — aproximando a instabilidade das camadas superiores (`Foundation`, `Requirements`) de $I = 0$ e a das camadas inferiores (`Specification`, `Test Strategy`) de $I = 1$ — apresenta afinidade extremamente elevada com o mecanismo de processamento de contexto dos agentes de IA.

LLMs baseados na arquitetura Transformer calculam o mecanismo de autoatenção (*Self-Attention*) sobre toda a sequência de tokens de entrada, mas tendem a atribuir pesos de atenção mais fortes às instruções de sistema e restrições absolutas (`Constraints`) posicionadas próximas ao início do prompt [artigo dos Transformers](https://arxiv.org/abs/1706.03762) (referência original 8).

Seguindo o princípio `STFB`, fixar no topo do documento os requisitos abstratos de baixa frequência de mudança — a "Estrela Polar" do projeto — funciona como uma âncora poderosa para o processo probabilístico de inferência do LLM. Mesmo que detalhes concretos das camadas inferiores mudem com frequência nos sprints diários, os conceitos superiores permanecem invariáveis, reduzindo matemática e estruturalmente o risco de a IA desviar-se do objetivo original do projeto em sessões prolongadas.

### 2.2 Comparação entre Unificação em Documento Único (*Unified SRS/SWS*) e Abordagem Multifile

Um dos principais debates no ecossistema atual de `SDD` diz respeito à estratégia de divisão de arquivos para especificações e informações de design. Nos workflows padrão propostos pelo `GitHub Spec Kit` e pela `SoftwareSeni`, predomina a abordagem de separar requisitos (`requirements.md`), design (`design.md`) e tarefas (`tasks.md`) em arquivos independentes [GitHub Spec Kit](https://github.com/github/spec-kit) (referência original 9). Em contrapartida, a arquitetura avaliada adota a unificação desses elementos em um único documento.

Essa decisão de design atua como uma resposta clara aos desafios específicos do desenvolvimento orientado por IA: a "fragmentação de contexto" e a "alucinação entre arquivos (*cross-file hallucination*)". Em sistemas baseados em LLMs, manter o contexto com precisão ao longo de múltiplos arquivos é extremamente difícil, sendo frequente que restrições definidas em um arquivo sejam negligenciadas ao processar outro.

Unificar a especificação de requisitos e a especificação de trabalho dentro de uma única janela de contexto, permitindo que a rastreabilidade direta de cenários até IDs de requisitos feche-se dentro do mesmo documento, é altamente racional para garantir consistência semântica sem interromper o raciocínio *Chain-of-Thought* (Cadeia de Pensamento) do LLM (referência original 8).

A tabela a seguir compara as características técnicas da abordagem multifile distribuída e da abordagem unificada em documento único:

| Eixo de Avaliação | Multifile Distribuído (*Multi-file*) | Documento Único Unificado (*Unified*) | Impacto e Implicações para Agentes de IA |
| :--- | :--- | :--- | :--- |
| **Continuidade de contexto** | Baixa (ruptura entre arquivos) | Alta (completa no mesmo fluxo) | O modelo unificado mitiga a perda de contexto (*Lost in the middle*) no mecanismo de autoatenção do LLM, elevando a precisão da inferência |
| **Risco de alucinação** | Alto (omissões em referências cruzadas) | Baixo (todas as restrições sempre visíveis) | O modelo unificado força a geração de código sempre ciente das restrições absolutas (`Constraints`) de todo o sistema (referência original 11) |
| **Rastreabilidade** | Dependente de links via ferramentas externas | Referência direta no próprio documento | O rastreamento baseado em IDs (ex.: `FR-xxx`) resolve-se no mesmo contexto, facilitando a verificação autônoma (referência original 12) |
| **Consumo de tokens e custo** | Otimizável por tarefa | Sobrecarga pela leitura integral | O modelo unificado eleva o consumo de tokens, mas pode ser otimizado com *chunking* dinâmico via `RAG` (referência original 13) |

**Unified Context Architecture Flow:**

```mermaid
flowchart TD
    LLM_Context_Window -->|"Processa_Fluxo_Unico"| Unified_Document
    Unified_Document -->|"Topo_Estavel"| Foundation_Requirements
    Unified_Document -->|"Base_Flexivel"| Specific_Tasks
    Foundation_Requirements -->|"Ancora_Atencao"| LLM_Inference
    Specific_Tasks -->|"Vinculo_Rastreabilidade"| Foundation_Requirements
    LLM_Inference -->|"Gera"| Coherent_Implementation
```

Este fluxograma demonstra como a estrutura em documento único atua como âncora de atenção na janela de contexto do LLM, mantendo a rastreabilidade das tarefas até os requisitos e conduzindo a uma implementação coerente.

## 3. Controle de Variáveis Aleatórias por Linguagem Estruturada e Consistência Semântica

O desafio mais proeminente da engenharia de promptware é a ambiguidade inerente à linguagem natural. Embora a linguagem natural seja uma ferramenta flexível e poderosa para a comunicação humana, quando usada como instrução para LLMs, a multiplicidade de interpretações torna-se terreno fértil para alucinações.

Reinterpretando esse problema sob a ótica da teoria da informação, o alto grau de liberdade da linguagem natural aumenta a entropia da distribuição de probabilidade na previsão do próximo token pelo LLM. A entropia da informação $H(X)$ é definida pela equação abaixo:

$$
H(X) = -\sum_{i=1}^{n} P(x_i) \log P(x_i)
$$

A arquitetura avaliada reduz essa entropia de forma deliberada e drástica ao aplicar rigorosamente os formatos `EARS` (*Easy Approach to Requirements Syntax*) e `Gherkin` na redação das especificações de requisitos.

### 3.1 Restrição Sintática de Requisitos e Eliminação de Ambiguidade com `EARS`

O `EARS` é um método que restringe a liberdade sintática da linguagem natural ao enquadrar obrigatoriamente os requisitos em padrões específicos (`Ubiquitous`, `Event-driven`, `State-driven` etc.).

Adotar o `EARS` no desenvolvimento orientado por IA tem o efeito de estreitar gramaticalmente o conjunto de opções de $P(x_i)$ na equação acima. Pesquisas recentes em engenharia de requisitos também apontam quedas de desempenho quando LLMs baseados em prompts lidam com terminologia específica de domínio ou expressões ambíguas, reforçando a importância de um design estruturado de prompts.

A sintaxe padronizada do `EARS` atua como um *parser* para que o LLM mapeie com exatidão a relação causal entre "condição" e "resultado" de cada requisito, elevando drasticamente a precisão na conversão da especificação em arquitetura.

### 3.2 `Gherkin` como Ponte para a Geração de Testes Orientada por IA (`AI-TDD`)

A adoção do `Gherkin` (sintaxe `Given-When-Then`) nas camadas de especificação de trabalho e estratégia de testes possui valor estratégico crucial na concretização do desenvolvimento orientado a testes (`TDD`) por agentes de IA.

Em múltiplos artigos publicados entre 2024 e 2025, o `Gherkin` é altamente valorizado como uma "ponte semântica" que preenche a lacuna de significado entre requisitos em linguagem natural e código executável. Por exemplo, estudos empíricos dos frameworks `AgileGen` e `HEPH` (da NVIDIA) comprovaram que histórias de usuário e critérios de aceite redigidos em `Gherkin` viabilizam a conversão contínua de especificações em código de testes E2E, constituindo fator decisivo para assegurar a consistência semântica do código gerado.

A obrigatoriedade imposta pela arquitetura avaliada de anotar a rastreabilidade do ID de requisito (`traces: FR-xxx`) nos cenários `Gherkin` vai além da simples automação de testes: estabelece a base para um ciclo de avaliação em que o LLM verifica autonomamente o cumprimento dos requisitos e executa autorreparo (*Self-healing*).

## 4. Visualização Arquitetural e Injeção Semântica por Meio de Cores

No desenvolvimento moderno de software com IA, a gestão de diagramas de design de sistemas migrou completamente de uma abordagem orientada a capturas de tela para *"Diagrams as Code"* (Diagramas como Código). Documentos baseados em imagens estáticas não conseguem acompanhar a rápida evolução do código, tornam-se obsoletos de imediato e acumulam débito técnico.

Nesse contexto, o uso do `Mermaid` consolidou-se como padrão de fato por contar com suporte nativo em plataformas como o GitHub e por ser facilmente gerado e editado por LLMs.

Contudo, a geração de diagramas `Mermaid` por LLMs apresenta uma limitação fundamental: LLMs são modelos de linguagem que processam tokens textuais e carecem de percepção espacial bidimensional ou compreensão intuitiva de layout. Como o próprio `Mermaid` oferece controle limitado de layout, à medida que o sistema cresce, o posicionamento dos componentes torna-se desordenado e as fronteiras arquiteturais (*Responsibility Boundaries*) ficam visual e semanticamente indistintas.

### 4.1 Avanço pela Obrigatoriedade de `Clean Architecture` e Metadados Cromáticos

O elemento mais inovador e singular da arquitetura avaliada é tornar obrigatórios códigos cromáticos estritos por camada da `Clean Architecture` (`Entity`: `#FF8C00`, `Use Case`: `#FFD700`, `Adapter`: `#90EE90`, `Framework`: `#87CEEB`) em diagramas de componentes e de classes em `Mermaid`.

Essa abordagem não é mera decoração visual, mas uma técnica sofisticada de engenharia de prompts chamada "injeção semântica (*Semantic Injection*)" direcionada ao LLM. Ao impor metadados cromáticos como definições de classe em cada nó, o LLM aprende e associa fortemente determinados códigos hexadecimais de cor a camadas arquiteturais específicas no nível dos tokens.

Como resultado, ao gerar ou interpretar código `Mermaid`, o LLM consegue detectar e evitar uma seta de dependência partindo de um nó laranja da camada `Entity` para um nó verde da camada `Adapter` (violação do Princípio da Inversão de Dependência) como uma pura "sequência anômala de tokens", sem depender de layout espacial.

A tabela a seguir compara a evolução dos métodos de visualização arquitetural e sua eficácia na transmissão de informação para LLMs:

| Método de Visualização | Formato de Representação | Manutenibilidade e Aderência | Compreensão Arquitetural pelo LLM | Avaliação e Significado Técnico |
| :--- | :--- | :--- | :--- | :--- |
| Imagem estática (`PNG`/`JPEG`) | Pixels | Extremamente baixa (obsolescência imediata) | Nula (mesmo com VLMs, a extração de relações lógicas é incompleta) | Método obsoleto, inadequado a ambientes ágeis de desenvolvimento com IA |
| `Mermaid` padrão | Texto (código) | Alta (versionável por diff no Git etc.) | Média (compreende relações entre nós, mas com fraca percepção das fronteiras globais de camadas) | Permite autorreparo de erros sintáticos, mas fronteiras de responsabilidade ficam difusas em sistemas complexos |
| `Mermaid` com metadados cromáticos | Texto + tags semânticas | Alta (herda os benefícios de código) | Extremamente alta (tags de cor atuam como tokens de restrição de camada) | Domínio original da abordagem proposta: converte restrições visuais em restrições de tokens textuais, prevenindo violações |

**Semantic Color Injection Mechanism:**

```mermaid
flowchart LR
    Clean_Architecture_Rules -->|"Define_Camadas"| Entity_UseCase_Adapter
    Entity_UseCase_Adapter -->|"Mapeia_Para"| Hex_Color_Codes
    Hex_Color_Codes -->|"Injetado_Como"| Mermaid_Class_Defs
    Mermaid_Class_Defs -->|"Processado_Por"| LLM_Tokenizer
    LLM_Tokenizer -->|"Impoe"| Dependency_Rule_Checks
    Dependency_Rule_Checks -->|"Previne"| Architecture_Violations
```

Conforme ilustra o diagrama, princípios abstratos de design são injetados no tokenizador do LLM por meio de códigos cromáticos concretos, construindo um mecanismo de verificação programática das regras de dependência e prevenção de violações arquiteturais.

## 5. Persistência de Estado e Governança da IA por Princípios de Design

Entre os problemas graves recorrentes na geração autônoma de código e refatoração por agentes de IA destacam-se o "acúmulo acelerado de débito técnico" e a "perda de contexto histórico". A IA tende a produzir código *"Quick & dirty"* para resolver a tarefa solicitada da forma mais rápida possível, frequentemente sacrificando a manutenibilidade de longo prazo do sistema.

### 5.1 Sistematização de Decisões via Registros de Decisão Arquitetural (`ADR`)

A recomendação da arquitetura avaliada de utilizar `ADRs` (*Architecture Decision Records*) no formato de Michael Nygard no Capítulo 3 constitui uma barreira decisiva contra a "perda de contexto".

Quando uma sessão é reiniciada ou informações são deslocadas para fora da janela de contexto, o LLM esquece completamente o histórico de trade-offs — por exemplo, por que um banco de dados específico foi escolhido ou por que determinado padrão assíncrono foi adotado. Ao persistir `ADRs` como parte da especificação, elimina-se o risco de a IA interpretar erroneamente decisões arquiteturais deliberadas do passado como "bugs" ou "ineficiências" e destruí-las em refatorações futuras.

### 5.2 Auditoria de Conformidade com Princípios de Design (*Design Principles*)

Adicionalmente, instituir explicitamente no Capítulo 6 uma camada de auditoria de conformidade com princípios universais de design de software — como `SOLID`, `KISS` (*Keep It Simple, Stupid*), `YAGNI` (*You Aren't Gonna Need It*), `DRY`, `SoC` (Separação de Preocupações) e `LoD` (Lei de Demeter) — merece alta avaliação como um conjunto robusto de *guardrails* para a IA.

Segundo os achados da engenharia de promptware, estabilizar o comportamento de LLMs exige incorporar explicitamente no prompt não apenas requisitos funcionais, mas também atributos não funcionais de qualidade e filosofia de design. Embutir esses princípios como checklist de conformidade na especificação faz operar uma revisão por pares automatizada sobre o código gerado, contendo a erosão arquitetural (*Architecture Erosion*) típica do desenvolvimento com IA ainda nos estágios iniciais do ciclo de vida.

## 6. Desafios Potenciais e Limites Arquiteturais sob uma Perspectiva Imparcial

Embora a arquitetura avaliada possua uma base lógica excelente e plenamente alinhada às tendências mais recentes de pesquisa, uma análise objetiva e multifacetada também evidencia desafios potenciais de escalabilidade que precisam ser resolvidos para operação real.

### 6.1 Esgotamento da Janela de Contexto e o Dilema da Densidade Informacional

Consolidar todas as informações em um único documento é poderoso para preservar consistência semântica, mas em sistemas de porte corporativo enfrenta um risco elevadíssimo de esbarrar no limite físico do "esgotamento da janela de contexto (*Context Window Exhaustion*)" devido ao crescimento do documento.

Embora LLMs atuais aceitem centenas de milhares de tokens de entrada, sabe-se que o custo de inferência cresce substancialmente com o tamanho da entrada e a precisão na recuperação de informações no meio do texto degrada-se. Em especial, ao desdobrar requisitos em cenários `Gherkin` detalhados, se casos de borda e fluxos de exceção crescerem exponencialmente, gerenciar tudo em um único arquivo Markdown pode ultrapassar o limite de carga cognitiva tanto da IA quanto dos humanos.

### 6.2 Descasamento de Impedância com Arquiteturas Orientadas a Agentes

Na fronteira do desenvolvimento de software com IA a partir de 2025, observa-se a transição de um único LLM monolítico executando tudo para Sistemas Multiagente (`MAS`), nos quais múltiplos agentes especializados (analista de requisitos, desenvolvedor front-end, arquiteto de banco de dados, engenheiro de testes etc.) operam de forma cooperativa.

Nesse ambiente `MAS`, fornecer constantemente o documento único inteiro do projeto a todos os agentes pode gerar um descasamento de impedância (*impedance mismatch*), introduzindo ruído informacional e desperdício de tokens. Torna-se necessário um mecanismo capaz de extrair e fornecer dinamicamente apenas o subconjunto da especificação necessário a cada agente especializado.

## 7. Escala em Grande Porte e Coordenação de Agentes: Rede em Grafo para Gestão de Especificações (Avaliação do 2º Artigo)

O segundo artigo, *"ANMS Large-Scale Scaling"*, apresenta uma solução elegante sob as perspectivas matemática e arquitetural para o limite físico de "esgotamento da janela de contexto em documento único" apontado no Capítulo 6.

Redefinir o Markdown como mera visualização (*View*) para leitura humana e migrar a verdadeira fonte única da verdade (*Source of Truth*) para uma estrutura em grafo (`GraphDB`) constitui uma resposta altamente sofisticada para o principal desafio do desenvolvimento agêntico em 2025: a "gestão dinâmica de contexto".

### 7.1 Demonstração de Comutatividade de Especificações Baseada em Teoria das Categorias (*Category Theory*)

A contribuição teórica mais notável do artigo é formalizar a relação entre os três elementos — Markdown ( $\mathcal{M}$ ), GraphDB ( $\mathcal{G}$ ) e Git ( $\mathcal{V}$ ) — como um modelo de três categorias na teoria das categorias (*Category Theory*).

Nos últimos anos, a aplicação da teoria das categorias à formalização rigorosa da engenharia de requisitos e arquitetura de sistemas vem ganhando destaque na fronteira da pesquisa, e o artigo aplica essa abordagem de forma prática à verificação de consistência do ferramental de desenvolvimento orientado por IA.

Em particular, definir a condição de comutatividade (*Commutativity Condition*: $F \circ H \cong J$) — exigindo que a composição do funtor de *parse* de Markdown para GraphDB ( $F$ ) com o funtor de *checkout* de Git para Markdown ( $H$ ) coincida com o funtor de reconstrução direta de Git para GraphDB ( $J$ ) — é notável. Essa restrição matemática estabelece uma base robusta para detectar e barrar mecanicamente "corrupções silenciosas de especificações causadas por alucinação" durante edições em Markdown como inconsistências nos processos de transformação.

### 7.2 Arquitetura `CQRS` e Uso do `GraphDB` como *Read Model*

Como decisão técnica, adotar o padrão `CQRS` (*Command Query Responsibility Segregation*) tratando o Git como *Event Store* (gestão de histórico e operações de escrita) e o GraphDB como puro *Read Model* (busca estrutural e operações de leitura) é extremamente coerente.

Na operação convencional de bancos de dados de grafos, armazenar alterações temporais (*Temporal data*) como propriedades de nós e arestas frequentemente causava crescimento exponencial na complexidade das consultas e degradação de desempenho. Ao delegar integralmente o complexo domínio de gestão de histórico ao Git (especializado em versionamento) e depurar o schema do GraphDB apenas para a "estrutura de snapshot atual (`SpecNode` e `SpecEdge`)", a manutenibilidade geral do sistema e o desempenho de busca pelos agentes de IA melhoram dramaticamente.

**Category Theory Functors and CQRS:**

```mermaid
flowchart TD
    Git_V["Git (Category V)<br/>Event Store"]
    Markdown_M["Markdown (Category M)<br/>View"]
    GraphDB_G["GraphDB (Category G)<br/>Read Model"]

    Git_V -->|"H: Checkout"| Markdown_M
    Markdown_M -->|"F: Parse"| GraphDB_G
    Git_V -->|"J: Rebuild"| GraphDB_G

    Markdown_M -->|"H_inv: Commit"| Git_V
    GraphDB_G -->|"K: Snapshot"| Git_V
    GraphDB_G -->|"G: Render"| Markdown_M
```

Este diagrama modela as transformações entre Git, Markdown e GraphDB como funtores da teoria das categorias, separando seus respectivos papéis sob a ótica do padrão `CQRS`.

### 7.3 Otimização Dinâmica de Contexto via *Agentic Graph RAG*

O valor prático definitivo dessa arquitetura em grafo reside em atuar como eixo central da coordenação multiagente (*Multi-agent Cooperation*) em sistemas de grande porte.

Entre 2024 e 2025, para aprimorar a compreensão de repositórios de código por LLMs, acelerou-se tanto na academia quanto na indústria a migração de buscas vetoriais simples (*No-Graph Naive RAG*) para o `Graph RAG` baseado em árvores sintáticas abstratas (`AST`) e relações de dependência.

A arquitetura analisada define não o código-fonte, mas a própria "especificação" como uma rede em grafo dotada de camadas `STFB` (1 a 6) e relacionamentos (`forward`, `trace`, `meta`). O mecanismo pelo qual o `Organizer Agent` percorre essa estrutura de grafo, extrai apenas o subgrafo necessário a uma tarefa específica e o entrega aos agentes implementadores subordinados merece alto reconhecimento como uma implementação de ponta de *"Agentic Graph RAG"*, contendo o desperdício de janela de contexto e erradicando alucinações por omissão de dependências.

### 7.4 Integração Fractal entre o Princípio `STFB` e a `Clean Architecture`

Além disso, é extremamente perspicaz a percepção de que a estrutura hierárquica `STFB` (*Stable Top, Flexible Bottom*) do documento e a direção de dependência da `Clean Architecture` (`CA`) — das camadas externas flexíveis para as camadas internas estáveis — possuem estrutura topológica essencialmente isomorfa.

Ao fazer com que as arestas `forward` de `SpecEdge` imponham essa regra de inversão de dependência `CA`/`STFB`, a própria organização da especificação forma uma estrutura fractal que materializa excelentes princípios de arquitetura de software.

## 8. Conclusão Geral (Síntese)

A técnica micro de engenharia de promptware do 1º artigo — "redução de entropia dentro de um documento único" com `EARS`, `Gherkin` e `Mermaid` — articula-se com maestria à arquitetura macro de sistemas do 2º artigo — "distribuição dinâmica de contexto baseada em teoria das categorias e GraphDB".

Conclui-se, portanto, que esta arquitetura de especificações alcança um grau de maturidade que a posiciona como referência definitiva de "Desenvolvimento Orientado por Especificação AI-Native (`SDD`)", capaz de estabilizar a inferência da IA e conter o débito técnico em qualquer escala, de pequenos projetos a ambientes corporativos complexos com múltiplos agentes.

## Referências

- [GitHub Spec Kit](https://github.com/github/spec-kit). Referência oficial do projeto mencionado no texto.
- [Attention Is All You Need](https://arxiv.org/abs/1706.03762). Referência para o mecanismo de autoatenção da arquitetura Transformer.
- [Ensaio ANGS vigente](../angs-essay.md). Fonte para a nomenclatura e o desenho atuais.

**Referências históricas pendentes:** o texto recebido contém os números 2, 4, 6, 8, 9, 11, 12 e 13 sem a bibliografia original. As afirmações correspondentes continuam atribuídas ao relatório histórico até que a fonte de cada número seja identificada.
