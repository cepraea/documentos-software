# Convenção de Critérios de Revisão (R1 a R6)

> **Posicionamento deste documento:** fonte única da verdade (*Single Source of Truth*) dos critérios de revisão consultados pelo `review-agent`. A seção §9.2 de `process-rules` é um resumo deste documento; para os detalhes completos, consulte este arquivo.
>
> **Documentos relacionados:** [Regras de Processo](full-auto-dev-process-rules.md) (§9 Framework de Gestão da Qualidade) e [Regras de Gestão Documental](full-auto-dev-document-rules.md).

---

## Severidade dos apontamentos

| Severidade | Critério | Efeito no gate |
| --- | --- | --- |
| `Critical` | Risco imediato de dano grave, exposição material ou inviabilidade de uma função essencial | Bloqueia |
| `High` | Requisito obrigatório descumprido ou falha material de qualidade | Bloqueia |
| `Medium` | Deficiência relevante sem bloqueio imediato | Encaminhar ao `lead` para tratamento |
| `Low` | Melhoria menor sem impacto material | Registrar |

## R1: Critérios de Revisão de Qualidade de Requisitos (Alvo: Especificação Ch1-2)

### R1a: Qualidade Estrutural dos Requisitos

- Todos os requisitos funcionais possuem um ID atribuído (`FR-xxx`)?
- Restam expressões não testáveis ("adequadamente", "suficientemente", "rapidamente" etc.)?
- Existem requisitos contraditórios (por exemplo, múltiplos resultados distintos definidos para a mesma operação)?
- Os casos de uso definem o cenário principal e os cenários alternativos (fluxos de erro)?
- Os requisitos não funcionais possuem critérios numéricos mensuráveis (por exemplo, "em até 200ms", "99,9% ou superior")?
- Os nomes de entidades e operações são utilizados de forma consistente (sem múltiplos nomes para o mesmo conceito)?
- Siglas e termos técnicos possuem definição (existência de glossário)?

### R1b: Qualidade de Redação dos Requisitos (Perspectiva de Engenharia de Requisitos)

**Eliminação de ambiguidades:**

- Restam expressões ambíguas como "o mais rápido possível", "adequadamente", "conforme necessário" ou "na medida do possível"?
- Quando houver refinamento gradual (expressão provisória → concretização), existe anotação explícita indicando isso (ex.: "a ser quantificado na fase `design`")?
- O sujeito (quem/o quê) e a ação (o que faz) estão claros em cada requisito?

**Eliminação de forma negativa e voz passiva:**

- Requisitos na forma negativa ("não deve fazer X") definem o comportamento alternativo esperado em seu lugar?
- O uso da voz passiva ("os dados são salvos") torna ambígua a atribuição de responsabilidade? Pode ser reescrito na voz ativa ("o sistema salva os dados no banco de dados")?
- Existem duplas negações ("caso não seja inválido")?

**Cobertura de fluxos anômalos e quase normais:**

- Para cada requisito funcional, os cenários abaixo foram considerados?
  - Timeout (serviço externo sem resposta)
  - Interrupção (usuário cancela a operação no meio)
  - Operação concorrente (múltiplos usuários alteram o mesmo recurso simultaneamente)
  - Falta de permissão (autenticação expirada, ausência de privilégios)
  - Inconsistência de dados (referência inexistente, tipo inválido)
  - Esgotamento de recursos (disco cheio, falta de memória)
- Além do fluxo normal, os fluxos quase normais (normais, porém especiais) e os fluxos anômalos estão explicitados?

**Eliminação de duplicação e conflitos na especificação (*DRY for Specs*):**

- O mesmo requisito está espalhado em múltiplos locais (quando disperso, fica ambíguo qual é o correto, gerando `defect`s)?
- Evita-se escrever a mesma coisa duas vezes, referenciando diretamente a única definição canônica quando necessário?
- Existem contradições implícitas entre requisitos de seções diferentes (ex.: pré-condição de `FR-001` conflitando com o comportamento de `FR-015`)?
- As dependências entre requisitos estão explícitas (ex.: "`FR-005` pressupõe a conclusão de `FR-001`")?

**Verificação de completude:**

- Os requisitos estão organizados sob o critério MECE (mutuamente exclusivos e coletivamente exaustivos)?
- Não há omissões de requisitos sob a perspectiva de cada stakeholder (administrador / usuário comum / sistemas externos)?
- As condições de contorno (valor mínimo, valor máximo, vazio, `null`) estão explicitadas?

---

### R1c: Acessibilidade quando aplicável

- Os requisitos não funcionais identificam o escopo de conformidade com as Diretrizes de Acessibilidade para Conteúdo Web (WCAG) 2.1 nível AA?
- Os critérios de aceite permitem verificar navegação por teclado, foco, contraste e alternativas textuais quando pertinentes?

## R2: Critérios de Revisão de Princípios de Design de SW (Alvo: Especificação Ch3-4 e Código)

### Princípios SOLID

**SRP (Princípio da Responsabilidade Única)**

- Uma classe ou módulo possui múltiplos motivos para mudar?
- Atenção a nomes no formato "faz X e Y" ou classes com múltiplos métodos não relacionados
- Exemplo de apontamento: `UserService` concentrando autenticação, gestão de perfil e envio de e-mails ao mesmo tempo

**OCP (Princípio Aberto-Fechado)**

- Adicionar uma nova funcionalidade exige alterar código existente (especialmente adicionar ramos `if`/`switch`)?
- Existem pontos de extensão via padrões como Strategy ou Template Method?

**LSP (Princípio da Substituição de Liskov)**

- Alguma subclasse fortalece as pré-condições ou enfraquece as pós-condições da classe pai?
- Algum método sobrescrito altera o contrato da classe pai (tipos de exceção ou semântica do valor de retorno)?

**ISP (Princípio da Segregação de Interfaces)**

- Alguma classe implementa uma interface que contém métodos não utilizados por ela?
- Interfaces extensas podem ser segmentadas por finalidade de uso?

**DIP (Princípio da Inversão de Dependência)**

- Módulos de alto nível (lógica de negócios) dependem diretamente de classes concretas de baixo nível (DB, APIs externas)?
- A direção de dependência passa por interfaces ou abstrações?

### Outros Princípios de Design

**DRY (*Don't Repeat Yourself*)**

- A mesma lógica está duplicada em múltiplos locais?
- Existem números mágicos ou strings mágicas espalhadas (deveriam estar em constantes)?
- A mesma validação está implementada de forma duplicada em múltiplas camadas?

**KISS (*Keep It Simple, Stupid*)**

- A solução está desnecessariamente complexa para o problema?
- A profundidade de aninhamento em funções chega a 4 ou mais níveis?
- Ramificações condicionais complexas podem ser achatadas com retornos antecipados (*early return*)?

**YAGNI (*You Aren't Gonna Need It*)**

- Foram implementadas antecipadamente funcionalidades que não existem nos requisitos atuais?
- Existe generalização ou abstração excessiva (por exemplo, classe abstrata com apenas um caso concreto no momento)?
- Existem parâmetros, flags ou configurações sem uso?

**SoC (*Separation of Concerns*)**

- Lógica de UI e lógica de negócios estão misturadas?
- Lógica de acesso a dados vaza para a camada de lógica de negócios?
- Validação, transformação e persistência estão misturadas na mesma função?

**SLAP (*Single Level of Abstraction Principle*)**

- A mesma função mistura "intenção de alto nível (o que fazer)" com "detalhes de implementação de baixo nível (como fazer)"?
- Exemplo de apontamento: tratamento HTTP e montagem de string SQL na mesma função

**LOD (*Law of Demeter* / Princípio do Menor Conhecimento)**

- Há uso excessivo de chamadas encadeadas como `a.b.c.doSomething()` (dependência excessiva da estrutura interna)?
- Objetos dependem de detalhes além de seus "amigos diretos"?

**CQS (*Command-Query Separation*)**

- Existe algum método que altera estado (efeito colateral) e retorna valor simultaneamente?
- Exemplo de apontamento: `getNextId()` modificando um contador interno enquanto retorna o valor

**POLA (*Principle of Least Astonishment*)**

- O comportamento real de funções e métodos corresponde ao esperado pelos seus nomes?
- Existem efeitos colaterais ocultos (alterações de estado além de logging) fora da visibilidade do chamador?
- Existem flags booleanas invertidas (duplas negações como `isNotInvalid`)?

**PIE (*Program Intently and Expressively*)**

- Nomes de variáveis e funções expressam não apenas "o que fazem", mas também "por que fazem"?
- Os comentários explicam "por que" (em vez de repetir "o que" já é óbvio no código)?
- Há trechos onde nomear resultados intermediários com variáveis temporárias esclareceria a intenção?

**CA (*Clean Architecture* / Arquitetura em Camadas)**

- A direção das dependências aponta para a camada de domínio (de fora para dentro apenas)?
- Entidades de domínio estão livres de contaminação por detalhes de framework ou banco de dados (anotações etc.)?
- Alterações na camada de infraestrutura (DB, APIs externas) não se propagam para a lógica de negócios?
- **Correção da classificação de camadas:** a divisão entre `Entity`, `UseCase`, `Adapter` e `Framework` é adequada? Algum conceito pertencente ao domínio foi classificado erroneamente na camada `Framework`? Ou algo próprio de `Framework` foi promovido indevidamente a `Entity`? Avaliar pelo critério "para o propósito deste projeto, isso é essência ou meio?"
- **Adequação da camada Adapter:** a camada `Adapter` é fina demais a ponto de vazar dependências externas para o domínio? Ou espessa demais a ponto de concentrar lógica de negócios?

**Naming (Nomeação)**

- Os nomes de variáveis expressam com precisão o seu papel (ausência de nomes genéricos como `data`, `info`, `tmp`, `obj`)?
- Nomes de funções seguem o formato verbo + objeto (ausência de verbos vagos como `process`, `handle`, `manage`)?
- Variáveis e funções booleanas começam com `is`/`has`/`can`/`should`?
- Nomes de variáveis de coleções estão no plural?
- Abreviações são usadas de forma consistente (sem misturar `Usr` e `User`)?

**Prompt Engineering (quando a integração com IA/LLM estiver ativa)**

- Os templates de prompt do produto estão alocados sob `src/` (sem mistura com a camada meta sob `.claude/`)?
- Cada prompt explicita o schema de entrada e saída (tipos esperados de entrada e saída)?
- As instruções dentro dos prompts estão livres de expressões ambíguas (aplicando o mesmo critério de eliminação de ambiguidades de R1b)?
- Existem testes de prompt (pares entrada → saída esperada) em `tests/`?
- Há uma política definida de versionamento de prompts (tratamento de variações de comportamento ao atualizar modelos)?
- Estão projetadas contramedidas contra alucinações (lógica de validação de saída e técnicas de *grounding*)?

---

### Princípios complementares do Ch6

- **Dependency Direction:** A direção de dependência segue as camadas arquiteturais definidas no Ch3.1?
- **SDP:** A dependência aponta para um módulo mais estável (menor frequência de mudança) do que o próprio?
- **Testability:** Os testes unitários são fáceis de escrever? Mocks e stubs podem ser injetados facilmente?
- **Pure/Impure:** Funções puras e funções com efeitos colaterais estão separadas?
- **State Transition:** A obtenção das condições de transição e a execução da transição estão separadas?
- **Concurrency Safety:** Deadlocks, race conditions e glitches são prevenidos?
- **Error Propagation:** Os erros são propagados e tratados adequadamente, sem serem silenciados?
- **Resource Lifecycle:** A aquisição e a liberação de recursos (conexões, arquivos, memória) estão pareadas?
- **Immutability:** Valores que não precisam mudar são imutáveis?
- **Resource Efficiency:** A carga de CPU, o uso de memória e o desgaste de armazenamento estão dentro dos limites aceitáveis?

## R3: Critérios de Revisão de Qualidade de Codificação (Alvo: Código)

### Tratamento de Erros

- Todas as operações de E/S externas (rede, banco de dados, arquivos) capturam erros?
- Nenhum erro é silenciado (blocos `catch` vazios ou descartados com `_`)?
- As mensagens de erro incluem o contexto necessário para depuração?
- As mensagens de erro retornadas ao usuário omitem detalhes internos de implementação (stack traces, erros de banco de dados)?

### Programação Defensiva

- Todas as entradas externas (argumentos de API, variáveis de ambiente, arquivos de configuração) são validadas?
- Casos de `null`, `undefined` e arrays vazios são tratados?
- Type assertions (`as Type`) são evitadas sem verificação prévia de segurança?

---

## R4: Critérios de Revisão de Concorrência e Transição de Estados (Alvo: design e código)

### Deadlock

**Nível de design:**

- Em fluxos que utilizam múltiplos recursos simultaneamente (DB, cache, arquivos etc.), a ordem de aquisição é definida de forma uniforme em todos os caminhos?
- O documento de design explicita a "restrição de ordem de aquisição de recursos"?
- O nível de isolamento das transações de banco de dados e os padrões de acesso sujeitos a deadlock foram analisados?

**Nível de código:**

- Locks aninhados (adquirir `lock B` dentro de `lock A`) são acessados sempre na mesma ordem?
- Evitam-se chamadas a APIs externas ou processamentos longos dentro de transações de DB (retenção prolongada de locks)?
- Ao utilizar `SELECT ... FOR UPDATE`, a ordem de aquisição é consistente?

### Race Condition

**Nível de design:**

- Fluxos com potencial acesso concorrente a estados compartilhados foram identificados e dotados de contramedidas no design?
- Padrões *Check-Then-Act* ("verificar existência antes de usar") estão projetados para execução atômica?

**Nível de código (voltado a JavaScript/TypeScript):**

- Há leitura e escrita de estado compartilhado atravessando múltiplos `await`, sujeitas a condições de corrida?

  ```typescript
  // Exemplo perigoso
  const count = await getCount();   // Outro fluxo pode alterar count neste ponto
  await setCount(count + 1);        // Atualização baseada em um count desatualizado
  ```

- Existem manipuladores de eventos executados em paralelo capazes de causar inconsistência em filas ou contadores?
- Operações paralelas em `Promise.all` disputam a atualização do mesmo recurso?
- Em operações de banco de dados do tipo *Read-Modify-Write* não atômicas, foi aplicado lock otimista ou pessimista?

**Nível de código (voltado a linguagens multithread):**

- O acesso a variáveis compartilhadas usa locks adequados, operações atômicas ou modificadores de volatilidade?
- Coleções que não são thread-safe (como `HashMap`) estão sendo usadas em ambiente multithread?

### Glitch (Estado Inválido Momentâneo Durante Transição de Estados)

**Nível de design:**

- O diagrama de transição de estados do Ch3 da especificação está definido de forma implementável (explicitando estados intermediários durante transições)?
- Quando múltiplos campos precisam ser atualizados simultaneamente, o design garante a atomicidade?

**Nível de código:**

- O código implementado corresponde exatamente ao diagrama de transição de estados do Ch3 da especificação (sem transições inválidas)?
- Atualizações simultâneas de múltiplos campos ocorrem dentro de uma transação?

  ```typescript
  // Exemplo perigoso (estado intermediário entre order.status e order.completedAt fica observável)
  order.status = 'completed';     // Neste ponto status é completed, mas completedAt ainda é null
  order.completedAt = new Date();
  ```

- Na sincronização de estado entre front-end e back-end, existem janelas em que atualizações parciais ficam observáveis?
- Está claro se o disparo de notificações de eventos ocorre "antes" ou "depois" da mudança de estado?

---

## R5: Critérios de Revisão de Desempenho (Alvo: design e código)

### Algoritmos e Estruturas de Dados

**Nível de design:**

- A complexidade computacional dos algoritmos críticos foi analisada para atender aos requisitos de desempenho (NFRs do Ch2 da especificação)?
- Em processamentos de grandes volumes de dados, evitou-se escolher algoritmos de complexidade $O(n^2)$ ou pior?

**Nível de código:**

- Cálculos invariantes dentro de laços estão sendo executados repetidamente (falha em extrair invariantes de laço)?
- Buscas lineares podem ser substituídas por acesso $O(1)$ usando `Map` ou `Set`?
- Deixou-se de aplicar busca binária em arrays já ordenados?

### Banco de Dados e E/S

**Nível de design:**

- O design de índices foi considerado para as consultas acessadas com frequência?
- Consultas de grandes volumes de dados preveem paginação ou cursores no design?

**Nível de código:**

- Há ocorrência de consultas N+1 (consultas dentro de laços causadas por *lazy loading* de ORM)?

  ```typescript
  // Exemplo perigoso
  const users = await User.findAll();
  for (const user of users) {
    const orders = await user.getOrders(); // Dispara N consultas
  }
  ```

- O uso de `SELECT *` está trazendo colunas desnecessárias?
- Estão sendo executados `INSERT`/`UPDATE` individuais em laço onde operações em lote (*bulk*) seriam possíveis?
- Há chamadas de rede ou operações demoradas dentro de transações de banco de dados?

### Memória e Recursos

**Nível de código:**

- Carregamentos completos de grandes volumes de dados em memória podem ser convertidos em processamento por streaming?
- Há falhas na remoção de `EventListener`s ou timers (causa de vazamento de memória)?
- Estão sendo geradas referências circulares que impedem a coleta pelo garbage collector (GC)?
- Os caches possuem tempo de expiração (TTL) e tamanho máximo configurados?

### Rede e Front-End

**Nível de código:**

- Chamadas de API independentes estão sendo serializadas desnecessariamente com `await` (quando poderiam ser paralelizadas com `Promise.all`)?
- As respostas de API incluem campos desnecessários (*overfetching*)?
- Ocorrem re-renderizações desnecessárias no front-end (ex.: array de dependências incorreto no `useEffect` do React)?
- Importações estáticas estão sendo usadas onde *lazy loading* ou *code splitting* seriam aplicáveis?

---

## R6: Critérios de Revisão de Qualidade de Testes (Alvo: Código de Testes)

- Os nomes dos testes expressam sua intenção no formato "pré-condição → operação → resultado esperado" ou "`should` + comportamento esperado"?
- Os testes são independentes (sem dependência de ordem de execução nem estado compartilhado entre testes)?
- Além do fluxo normal, valores de contorno, fluxos anômalos e casos de borda (*edge cases*) estão cobertos?
- Há uso excessivo de mocks e stubs impedindo a verificação do comportamento real?
- Existem testes instáveis (*flaky tests*, dependentes de temporização ou aleatoriedade)?
- O confronto com a rastreabilidade da especificação (`traces: FR-xxx`) confirma que não há lacunas na cobertura de requisitos?

- O `performance-report` vincula cada meta numérica dos requisitos não funcionais aos testes, valores medidos e vereditos? A taxa `nfr_pass_rate` usa `N/M` e o gate de entrega exige `M/M`?
