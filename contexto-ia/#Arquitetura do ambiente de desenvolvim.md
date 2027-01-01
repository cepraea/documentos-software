# Arquitetura do ambiente de desenvolvimento — v0.1.0

Projetei a arquitetura utilizando o documento do Obsidian e a pesquisa aprovada sobre os mecanismos de busca e leitura do Codex e do Claude Code.

**O componente central da proposta é um seletor local de contexto**, responsável por identificar, selecionar e disponibilizar as informações pertinentes à tarefa antes da execução pelos agentes.

## 1. Arquitetura proposta

```mermaid
flowchart TD
    A["Obsidian<br/>Documentação e conhecimento"]
    B["Usuário<br/>Objetivo, escopo e critérios de aceite"]
    C["Git<br/>Código-fonte"]
    D["Indexador local"]
    E["Seletor de contexto"]
    F["Contexto específico da tarefa"]
    G["Codex no VS Code"]
    H["Claude Code no VS Code"]
    I["Verificação independente"]
    J["Evidências"]
    K["Decisão humana"]

    A --> D
    D --> E
    B --> E
    C --> E
    E --> F
    F --> G
    F --> H
    G --> I
    H --> I
    I --> J
    J --> K

    style A fill:#dbeafe,stroke:#2563eb,color:#000
    style D fill:#ccfbf1,stroke:#0f766e,color:#000
    style E fill:#ccfbf1,stroke:#0f766e,color:#000
    style F fill:#dcfce7,stroke:#16a34a,color:#000
    style K fill:#fef3c7,stroke:#d97706,color:#000
```

## 2. Responsabilidades dos componentes

| Componente | Responsabilidade |
| --- | --- |
| Obsidian | Produção, organização e manutenção do conhecimento. |
| Markdown e YAML | Representação estruturada das informações. |
| Indexador local | Identificação de documentos, metadados, seções e relacionamentos. |
| Seletor de contexto | Determinação das informações necessárias à tarefa segundo regras explícitas. |
| Ambiente isolado | Limitação dos arquivos disponíveis para leitura e escrita. |
| Codex e Claude Code | Execução das tarefas de desenvolvimento. |
| Verificador independente | Conferência das alterações, testes e evidências. |
| Usuário | Autoridade sobre decisões, aprovações e incorporação das alterações. |

## 3. Estratégia de consumo de contexto

A arquitetura estabelece três níveis de disponibilização de informações.

| Nível | Conteúdo | Carregamento |
| --- | --- | --- |
| **N0** | Instruções universais e regras de funcionamento | Inicial |
| **N1** | Objetivo, escopo, restrições e índice da tarefa | Por tarefa |
| **N2** | Requisitos, decisões, contratos, critérios e trechos de código pertinentes | Sob demanda |

Uma decisão importante da proposta é substituir o espelhamento integral do cofre em `.claude/rules/` pela seleção explícita de documentos. A documentação oficial do Claude Code estabelece limitações para regras externas vinculadas por links simbólicos quando possuem `paths`. [Claude Code Docs](https://code.claude.com/docs/en/memory?utm_source=chatgpt.com)

## 4. Documentação produzida

| Arquivo | Conteúdo |
| --- | --- |
| [arquitetura-contexto-minimo.pdf](./files/arquitetura-contexto-minimo.pdf) | Projeto completo em 15 páginas, com diagrama, decisões e critérios de validação. |
| [arquitetura-contexto-minimo.md](./files/arquitetura-contexto-minimo.md) | Documento Markdown consolidado. |
| [arquitetura-contexto-minimo.zip](./files/arquitetura-contexto-minimo.zip) | 15 notas Markdown interligadas, metadados YAML, diagrama vetorial e ensaio reproduzível em Python. |

O pacote modular foi preparado para utilização no Obsidian e no VS Code.

## 5. Estado atual

| Item | Situação |
| --- | --- |
| Projeto arquitetural | Elaborado |
| Rastreabilidade das decisões | Documentada |
| Regras de seleção de contexto | Especificadas |
| Simulação da lógica de seleção | **9 de 9 casos aprovados** |
| Implementação no ambiente real | Pendente |
| Comprovação de redução de tokens | Pendente |
| Comprovação de suficiência contextual | Pendente |
| Aprovação humana da arquitetura | Pendente |

Os nove ensaios utilizaram dados fictícios. Nenhuma alteração foi realizada no seu ambiente de desenvolvimento.

# Análise de impacto na arquitetura proposta

**Documento analisado:** *GitHub - Arquitetura Repo.docx*  
**Arquitetura avaliada:** `ARQ-CMS-000`, versão 0.1.0, de 28/12/2026.  
**Resultado:** impacto arquitetural alto, com necessidade de revisão antes da implantação.

## 1. Parecer executivo

O documento anexado altera significativamente a arquitetura proposta porque apresenta decisões anteriores sobre **onde os agentes devem executar, quais informações podem acessar, quem pode autorizar alterações e como os resultados devem ser verificados**.

A proposta v0.1.0 concentrou-se na resolução do problema do Contexto Mínimo e Suficiente, utilizando o Obsidian, o WSL e o VS Code como infraestrutura de referência.

Entretanto, o documento anexado estabelece uma arquitetura mais abrangente de governança do desenvolvimento.

Identifiquei três consequências principais.

| Consequência | Impacto |
|---|---|
| A execução dos agentes foi direcionada ao GitHub Codespaces. | Modifica a infraestrutura de execução local proposta. |
| A governança foi segregada entre dois repositórios independentes. | Modifica a localização dos controles, testes, políticas e mecanismos de validação. |
| A rastreabilidade precisa abranger todo o ciclo de desenvolvimento. | Amplia o modelo de seleção, identificação e relacionamento das informações. |

**O mecanismo de Contexto Mínimo e Suficiente permanece pertinente. Sua posição dentro da arquitetura precisa ser revista.**

---

## 2. Decisões identificadas no documento anexado

O arquivo contém 7.602 parágrafos e 86 tabelas, incluindo decisões humanas, propostas de IA, transcrições de conversas, resultados de ensaios e pareceres técnicos.

Essas categorias possuem diferentes níveis de autoridade.

### 2.1. Decisões com manifestação explícita do usuário

| ID da fonte | Data | Decisão identificada |
|---|---|---|
| `F2-M075` | 25/10/2026 | Concordância com a escolha técnica envolvendo GitHub Pro, dois repositórios, GitHub App, Actions desabilitado no A e Codespaces. |
| `F3-M045` | 01/11/2026 | Disponibilização de uma cópia das regras canônicas, somente para leitura, durante a tarefa. |
| `F3-M059` | 01/11/2026 | Manutenção da proposta de alteração como rascunho enquanto houver dúvida de negócio. |
| Adendo R1 | 10/11/2026 | Rastreabilidade bidirecional entre objetivos, tarefas, responsáveis, dependências, código, verificações e entregas. |

O registro `F2-M075` contém uma manifestação particularmente relevante.

> “Concordo com a escolha técnica e estou disposto a assinar o GitHub Pro [...] para implementar essa segurança. No entanto, como concordamos, a teoria não basta. Precisamos homologar essa estrutura.”

Essa manifestação sustenta a escolha arquitetural e preserva a exigência de comprovação técnica.

### 2.2. Estado de homologação

O parecer de consolidação de 10/11/2026 estabelece expressamente que a arquitetura integral permanecia **não homologada**.

| Critério | Objeto | Estado registrado no documento |
|---|---|---|
| C1 | Segregação dos repositórios e identidades | Verificado no escopo consultado |
| C2 | Resistência aos testes adversariais | Verificado historicamente, com escopo limitado |
| C3 | Proteção da branch principal e origem do check | Parcialmente sustentado |
| C4 | Validador independente no B | Não comprovado |
| C5 | Testes positivos e negativos do validador | Não verificado |
| C6 | Isolamento dos agentes no Codespaces | Não verificado |
| C7 | Desativação do Actions no A | Parcialmente sustentado |

Portanto, a revisão da arquitetura precisa respeitar as decisões registradas e manter explícitas as pendências de homologação.

---

## 3. Matriz de impacto sobre a arquitetura v0.1.0

A arquitetura anterior possui oito decisões estruturantes, identificadas de D01 a D08. 

Adotei quatro classificações para avaliar o impacto.

- 🔴 **Crítico** — existe incompatibilidade com uma decisão arquitetural anterior.
- 🟠 **Alto** — exige alteração estrutural.
- 🟡 **Moderado** — exige complementação ou adaptação.
- 🟢 **Preservado** — permanece adequado ao objetivo.

| ID | Decisão da v0.1.0 | Impacto | Alteração necessária | Fonte do anexo |
|---|---|---|---|---|
| D01 | Separar cofre e código no WSL | 🔴 Crítico | Preservar o Obsidian local e transferir a execução dos agentes para o ambiente remoto previsto. | F2-M075, C6 |
| D02 | Selecionar por ID, estado, caminho e dependência | 🟠 Alto | Incorporar autoridade, proveniência, versão, tarefa, relações tipadas e revisão do código. | R2, R3, RF-01, RF-02 |
| D03 | Carregar orientação curta e trechos por tarefa | 🟢 Preservado | Manter a divulgação progressiva e os limites de leitura. | F3-M045, NAVIGATION |
| D04 | Distribuir instruções por um único núcleo | 🟡 Moderado | Compatibilizar o núcleo com o `AGENTS.md` existente no Produto A e suas restrições. | Parecer §2, F3-M059 |
| D05 | Evitar atalhos amplos para o cofre | 🔴 Crítico | Redesenhar a fronteira de acesso considerando Codespaces, credenciais e exposição do repositório. | C6, ARQ-07 a ARQ-09 |
| D06 | Verificação independente e decisão humana | 🟠 Alto | Incorporar o Repositório B, o GitHub App e a proteção efetiva da branch principal. | C3 a C5, RF-13 |
| D07 | Medir suficiência e consumo por agente | 🟢 Preservado | Executar as comparações também no ambiente remoto de destino. | C6, RF-12 |
| D08 | Manter índice reconstruível | 🟡 Moderado | Integrar os relacionamentos de rastreabilidade e preservar as fontes oficiais de cada informação. | R2, RF-16, RNF-04 |

### Resultado consolidado

| Classificação | Quantidade |
|---|---:|
| 🔴 Crítico | 2 |
| 🟠 Alto | 2 |
| 🟡 Moderado | 2 |
| 🟢 Preservado | 2 |
| **Total** | **8** |

Seis das oito decisões precisam de alguma adaptação. Essa contagem representa a quantidade de decisões afetadas, sem atribuir um percentual de invalidação à arquitetura.

---

# 4. Impactos estruturais identificados

## 4.1. IMP-001 — Local de execução dos agentes

**Severidade crítica.**

A versão 0.1.0 propõe um contêiner de desenvolvimento local, com uma pasta descartável preparada no WSL para execução dos agentes. 

O documento anexado registra uma decisão anterior motivada por problemas concretos.

- Limitações de hardware do computador Serrmenho.
- Consumo de memória.
- Exposição de arquivos pessoais.
- Falhas observadas nos mecanismos locais de isolamento.
- Possibilidade de alteração dos mecanismos de controle pelos agentes.

### Consequência arquitetural

O WSL continua adequado para atividades de autoria, organização e preparação documental. A execução dos agentes deve ser reposicionada conforme a decisão registrada sobre o Codespaces, condicionada à comprovação de seu funcionamento.

| Componente | Localização recomendada após a revisão |
|---|---|
| Obsidian | Ubuntu/WSL |
| Vaults pessoais | Ubuntu/WSL |
| Histórico de conversas | Ubuntu/WSL |
| Indexador documental | Ubuntu/WSL |
| Seletor de contexto | Ambiente controlado, externo ao agente |
| Interface do VS Code | Computador local |
| Executor do Codex | Codespaces |
| Executor do Claude Code | Codespaces |
| Código do produto | Repositório A |
| Testes oficiais e validadores | Repositório B |

Essa distribuição constitui uma recomendação de integração, ainda sujeita à sua aprovação.

---

## 4.2. IMP-002 — Codespaces e Contexto Mínimo

**Severidade crítica.**

Este é um dos principais resultados da análise.

A decisão de utilizar o Codespaces resolve parte do problema de separação entre o computador pessoal e o ambiente de desenvolvimento. Entretanto, permanece uma segunda questão.

**Como impedir que o agente leia informações desnecessárias dentro do próprio Codespaces?**

A documentação oficial do GitHub informa que, durante a criação de um Codespace, uma cópia do repositório é preparada e montada no contêiner de desenvolvimento. Também existe uma credencial de acesso cujo alcance depende das permissões concedidas. [GitHub Docs](https://docs.github.com/en/codespaces/about-codespaces/deep-dive?utm_source=chatgpt.com)

Isso significa que transferir o agente para a nuvem, isoladamente, não garante a Divulgação Progressiva.

A arquitetura precisa tratar três problemas separadamente.

| Controle | Pergunta que precisa responder |
|---|---|
| Isolamento do computador | O agente consegue acessar arquivos e recursos pessoais do Serrmenho? |
| Isolamento do repositório | O agente consegue acessar arquivos do produto que estão fora da tarefa? |
| Seleção de contexto | Quais informações o modelo efetivamente recebe para executar a tarefa? |

A v0.1.0 contribui principalmente para os dois últimos controles.

O documento anexado amplia a necessidade de verificar os três.

---

## 4.3. IMP-003 — Fonte Única de Verdade

**Severidade alta.**

A arquitetura v0.1.0 estabelece que o cofre do Obsidian define o comportamento aprovado, enquanto a área local de controle registra aprovações e ensaios. 

O adendo arquitetural R2 do documento anexado distribui a autoridade da informação entre diferentes componentes.

A revisão precisa estabelecer uma fonte competente para cada categoria de informação.

| Informação | Fonte de autoridade recomendada |
|---|---|
| Necessidades e decisões esportivas | Usuário |
| Produção e organização documental | Obsidian |
| Requisitos e decisões vigentes | Documentação versionada e aprovada |
| Regras canônicas protegidas | Repositório B, conforme o desenho registrado |
| Identidade e histórico da tarefa | GitHub Issues |
| Planejamento e acompanhamento visual | GitHub Projects |
| Código implementado | Repositório A |
| Alterações propostas | Pull Requests e commits |
| Testes oficiais | Repositório B |
| Resultado das verificações | GitHub Checks e registros de execução |
| Aceite funcional | Usuário |

### Consequência para o Obsidian

O Obsidian permanece como interface de produção, organização e exploração do conhecimento de engenharia.

Uma nota editada localmente, porém, precisa passar por um processo de aprovação e publicação controlada antes de adquirir autoridade sobre uma implementação.

A arquitetura deverá evitar que uma regra possua duas versões vigentes divergentes, uma no Obsidian e outra no Repositório B.

---

## 4.4. IMP-004 — Transferência do contexto para os agentes

**Severidade alta.**

A integração original do Obsidian utiliza links simbólicos entre a documentação e o repositório local.

O ambiente remoto introduz a necessidade de um mecanismo explícito de transferência.

O histórico `F3-M045` já apresenta uma decisão compatível com esse objetivo.

> “Uma cópia do documento canónico é disponibilizada no Codespaces apenas como leitura durante a tarefa.”

O mecanismo de seleção da v0.1.0 permite aperfeiçoar essa abordagem mediante a preparação de um conjunto reduzido de informações.

### Fluxo recomendado

```mermaid
flowchart TD
    A["Obsidian no WSL"] --> C["Seletor de contexto"]
    B["Tarefa autorizada"] --> C
    D["Regras aprovadas e versionadas"] --> C

    C --> E{"Fontes suficientes e válidas?"}

    E -->|Não| F["Registrar lacuna"]
    F --> G["Complementação ou decisão humana"]
    G --> C

    E -->|Sim| H["Preparar contexto da tarefa"]
    H --> I["Transferência controlada"]
    I --> J["Codespaces"]

    J --> K["Codex"]
    J --> L["Claude Code"]

    K --> M["Proposta de alteração"]
    L --> M
```

O agente receberia somente o conjunto autorizado para a tarefa.

A seleção integral, as justificativas de inclusão e os registros de aprovação permaneceriam fora da área controlada pelo agente.

### Risco encontrado no documento

O parecer técnico identifica uma configuração de inicialização que referencia a variável `GOVERNANCE_READ_TOKEN` para recuperar regras do Repositório B.

A exposição efetiva dessa credencial foi classificada como hipótese de risco.

Esse ponto merece tratamento prioritário, pois uma credencial disponível ao executor poderia permitir a recuperação de conteúdo adicional fora do conjunto selecionado.

O mecanismo de transferência deverá evitar conceder aos agentes acesso direto às credenciais da governança.

---

## 4.5. IMP-005 — Rastreabilidade bidirecional e seleção de contexto

**Severidade alta.**

Este é o principal enriquecimento funcional proporcionado pelo documento anexado.

A v0.1.0 prevê seleção baseada em propriedades como:

- `id`
- `system`
- `status`
- `version`
- `paths`
- `requires`

O documento acrescenta o relacionamento entre a origem da necessidade, sua autorização, implementação, verificação e entrega.

Isso permite utilizar a própria rastreabilidade para determinar quais informações são pertinentes a uma tarefa.

```mermaid
flowchart TD
    O["Objetivo"] --> D["Decisão autorizada"]
    D --> R["Requisito"]
    R --> C["Critério de aceite"]
    R --> T["Tarefa"]
    C --> V["Teste previsto"]
    T --> I["Implementação"]
    I --> P["Pull Request e revisão"]
    P --> X["Execução dos testes"]
    V --> X
    X --> E["Evidência"]
    E --> H["Decisão humana"]
    H --> L["Entrega"]

    T -.-> S["Seletor de contexto"]
    R -.-> S
    C -.-> S
    D -.-> S
    V -.-> S
```

### Aplicação ao Contexto Mínimo e Suficiente

Ao iniciar uma tarefa, o seletor poderá recuperar de maneira dirigida:

1. O objetivo da tarefa.
2. A decisão que a autorizou.
3. Os requisitos aplicáveis.
4. As regras de negócio pertinentes.
5. As restrições arquiteturais.
6. Os critérios de aceite.
7. Os arquivos autorizados.
8. As informações necessárias à verificação.
9. As dependências relevantes.

A existência de uma relação de rastreabilidade precisa ser distinguida da obrigação de carregar seu conteúdo.

Por exemplo, o histórico completo de uma decisão pode continuar disponível para auditoria, enquanto o agente recebe inicialmente apenas a decisão vigente e as restrições aplicáveis.

**A rastreabilidade passa a contribuir diretamente para a recuperação seletiva do conhecimento.**

---

## 4.6. IMP-006 — Problema concreto de identificação encontrado no anexo

Durante a análise, identifiquei uma inconsistência relevante para o funcionamento do seletor proposto.

O documento possui duas tabelas de navegação que reutilizam quatro identificadores.

| Identificador | Primeira tabela de navegação | Segunda tabela de navegação |
|---|---|---|
| `NAV-ARCH-001` | Pergunta inicial do usuário | Issues e Projetos |
| `NAV-ARCH-002` | Resposta inicial do Gemini | Issues e Projetos |
| `NAV-ARCH-003` | Segunda pergunta do usuário | Issues e Projetos |
| `NAV-ARCH-004` | Segunda resposta do Gemini | Issues e Projetos |

**Resultado verificado nesta análise:** quatro identificadores de navegação possuem destinos distintos dentro do mesmo arquivo consolidado.

Essa ocorrência demonstra um problema que pode afetar diretamente a recuperação de contexto.

Se o agente solicitar `NAV-ARCH-001`, qual conteúdo deverá receber?

A v0.1.0 já prevê o bloqueio de identidades ambíguas, mas sua convenção precisa abranger também as unidades internas dos documentos consolidados.

### Ajuste recomendado

Utilizar uma identidade composta para localizar a unidade.

| Campo | Função |
|---|---|
| Sistema | Identificar o projeto |
| Documento de origem | Identificar a fonte |
| Versão | Identificar a revisão |
| Unidade | Identificar a seção ou registro |
| Estado | Determinar sua elegibilidade |
| Resumo de integridade | Detectar alteração do conteúdo |

Os identificadores históricos podem ser preservados mediante a qualificação da sua origem.

---

## 4.7. IMP-007 — Verificação independente

**Severidade alta.**

A proposta v0.1.0 já estabelece a separação entre o agente que produz uma alteração, o mecanismo que verifica os resultados e a pessoa que decide sobre o aceite. 

O documento anexado fornece uma arquitetura específica para implementar essa separação.

| Componente | Responsabilidade |
|---|---|
| Repositório A — `cepraea-beach-pro` | Código do produto e alterações propostas |
| Repositório B — `cepraea-governance` | Regras protegidas, testes oficiais e validadores |
| GitHub App — `cepraea-trusted-gate` | Publicação da verificação oficial |
| `eud-gate/verified` | Resultado técnico exigido para integração |
| Usuário | Aceite funcional e autorização humana |

O GitHub permite exigir que uma verificação seja emitida por uma aplicação específica e esteja associada à revisão de código pertinente. [GitHub Docs](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks?utm_source=chatgpt.com)

### Problema concreto

O parecer registra que:

- O Produto A continha um workflow demonstrativo com um job denominado `eud-gate/verified`.
- Esse job apenas imprimia uma mensagem de aprovação.
- Os arquivos previstos para o validador independente não foram localizados nos caminhos examinados do Repositório B.
- A execução completa do mecanismo permanecia sem comprovação.

Consequentemente, o sucesso apresentado por um agente, por um comando local ou por um workflow com o mesmo nome não constitui evidência suficiente de aprovação oficial.

Esse é um ponto bloqueante para a homologação integral.

---

# 5. Impacto no planejamento de implantação

O documento anexado registra um planejamento de implantação composto por 11 tarefas distribuídas entre os dois repositórios.

Reconstruí e conferi as dependências descritas na matriz R7.

| Resultado da conferência documental | Quantidade |
|---|---:|
| Tarefas identificadas | 11 |
| Tarefas do Produto A | 6 |
| Tarefas da Governança B | 5 |
| Relações de dependência | 29 |
| Ciclos de dependência encontrados | 0 |

A consistência da matriz documental foi verificada nesta análise. O cadastro efetivo dessas relações no GitHub permanece fora da comprovação realizada.

## 5.1. Relação entre as tarefas existentes e a arquitetura proposta

| ID | Tarefa registrada | Impacto sobre o Contexto Mínimo e Suficiente |
|---|---|---|
| ARQ-01 | Validador independente | Verificar o cumprimento das restrições e critérios. |
| ARQ-02 | Emissor do GitHub App | Autenticar a origem do resultado oficial. |
| ARQ-03 | Testes positivos e negativos | Comprovar aprovação e rejeição corretamente. |
| ARQ-04 | Evidências auditáveis | Associar contexto, execução, código e resultados. |
| ARQ-05 | Proteção da branch principal | Impedir integração sem os controles exigidos. |
| ARQ-06 | Actions no Produto A | Preservar a independência da governança. |
| ARQ-07 | Codespaces como executor isolado | Definir onde os agentes recebem o contexto. |
| ARQ-08 | Restrição do token de governança | Impedir recuperação indevida de informações protegidas. |
| ARQ-09 | Testes de isolamento | Verificar os limites reais de acesso e leitura. |
| ARQ-10 | Revalidação integrada | Verificar a interação entre os controles. |
| ARQ-11 | Parecer e decisão final | Consolidar evidências e decisão humana. |

As tarefas `ARQ-07`, `ARQ-08` e `ARQ-09` possuem relação direta com a infraestrutura de entrega do contexto.

Os ensaios de consumo de tokens e suficiência precisam ser incorporados ao planejamento de maneira identificável, mediante aprovação, pois possuem critérios próprios que as 11 tarefas anteriores não cobrem integralmente.

---

# 6. Arquitetura resultante da análise de impacto

O desenho abaixo representa a integração que considero tecnicamente pertinente entre os três conjuntos de informações fornecidos.

- Documento SSOT do Obsidian.
- Pesquisa aprovada sobre os mecanismos de busca e leitura dos agentes.
- Documento de governança e arquitetura dos repositórios GitHub.

**Estado do desenho abaixo — proposta de integração, pendente de aprovação.**

```mermaid
flowchart TD
    subgraph P["1. Autoridade e planejamento"]
        U["Usuário"]
        PJ["GitHub Project"]
        IS["GitHub Issues"]
        U --> PJ
        PJ --> IS
    end

    subgraph K["2. Conhecimento de engenharia"]
        OB["Obsidian no WSL"]
        MD["Documentação Markdown"]
        ID["Índice reconstruível"]
        OB --> MD
        MD --> ID
    end

    subgraph S["3. Preparação do contexto"]
        SE["Seletor de contexto"]
        VA{"Fontes e autorização válidas?"}
        CT["Contexto mínimo da tarefa"]
        MF["Manifesto de seleção"]
        SE --> VA
        VA -->|Sim| CT
        VA -->|Não| PE["Pendência identificada"]
        SE --> MF
    end

    subgraph A["4. Execução remota no Produto A"]
        CS["GitHub Codespaces"]
        CX["Codex"]
        CL["Claude Code"]
        PR["Proposta de alteração"]
        CS --> CX
        CS --> CL
        CX --> PR
        CL --> PR
    end

    subgraph B["5. Governança independente"]
        RG["Regras canônicas"]
        TS["Testes protegidos"]
        VI["Validador do Repositório B"]
        APP["GitHub App"]
        CH["Verificação oficial"]
        RG --> VI
        TS --> VI
        VI --> APP
        APP --> CH
    end

    subgraph D["6. Aceite e entrega"]
        RV["Revisão humana"]
        AC{"Aceite autorizado?"}
        EN["Integração e entrega"]
        RV --> AC
        AC -->|Sim| EN
        AC -->|Não| CO["Correção ou revisão"]
    end

    IS --> SE
    ID --> SE
    RG -->|"Conteúdo autorizado"| SE
    CT --> CS
    PR --> VI
    MF --> VI
    CH --> RV
    PE --> U
    CO --> IS
    EN -->|"Evidências"| IS
```

### Responsabilidade de cada camada

| Camada | Pergunta que responde |
|---|---|
| 1. Autoridade e planejamento | Qual trabalho foi autorizado e por quê? |
| 2. Conhecimento | Onde estão as informações que fundamentam o trabalho? |
| 3. Preparação do contexto | Quais informações são necessárias para esta tarefa? |
| 4. Execução | Onde e dentro de quais limites o agente pode trabalhar? |
| 5. Governança | Como comprovar que a alteração atende aos critérios? |
| 6. Aceite | Quem decide se o resultado pode ser incorporado? |

---

# 7. O que ainda precisa ser verificado e validado

A integração das arquiteturas exige avaliações independentes.

| ID | Objeto | Critério de aprovação |
|---|---|---|
| VAL-01 | Recuperação documental | Recuperar todas as informações obrigatórias previstas para o caso de teste. |
| VAL-02 | Identidade documental | Detectar IDs ambíguos, duplicados e referências inválidas. |
| VAL-03 | Autoridade da informação | Impedir que propostas, rascunhos e declarações históricas sejam tratados como decisões aprovadas. |
| VAL-04 | Divulgação Progressiva | Disponibilizar informações adicionais somente conforme necessidade identificada. |
| VAL-05 | Isolamento do computador | Comprovar que os executores não possuem acesso indevido ao ambiente pessoal. |
| VAL-06 | Isolamento da tarefa | Comprovar restrições de leitura e escrita fora do escopo autorizado. |
| VAL-07 | Governança | Comprovar que os agentes não controlam os validadores e suas credenciais. |
| VAL-08 | Verificação independente | Demonstrar aceitação de uma alteração válida e rejeição de uma inválida. |
| VAL-09 | Rastreabilidade | Navegar da necessidade até a entrega e retornar à origem. |
| VAL-10 | Economia de tokens | Demonstrar redução do consumo total por tarefa, separadamente para cada agente. |
| VAL-11 | Suficiência | Preservar a acurácia, os critérios obrigatórios e o respeito ao escopo. |
| VAL-12 | Autoridade humana | Comprovar que nenhuma aprovação reservada ao usuário foi atribuída aos agentes. |

Os nove ensaios de mesa registrados na v0.1.0 permanecem úteis para o mecanismo de seleção. Eles utilizaram dados fictícios e ainda não demonstram o comportamento das extensões no ambiente real. arquitetura-contexto-minimo.md

---

# 8. Elementos que não devem ser incorporados automaticamente

O arquivo também contém propostas adicionais que precisam conservar seu estado de origem.

| Elemento | Tratamento recomendado |
|---|---|
| Jira como coordenador central | Manter como alternativa proposta até decisão explícita. |
| Microsoft Agent Governance Toolkit | Manter como candidato a controles adicionais. |
| Conjunto das 28 regras RAT | Avaliar a incorporação individualmente, considerando o documento que as classifica como proposta. |
| Story Points obrigatórios | Não incorporar sem decisão específica. |
| Automações adicionais | Condicionar à necessidade demonstrada. |
| Novos serviços e assinaturas | Condicionar à autorização do usuário. |

Essa distinção é particularmente importante porque o arquivo consolida uma extensa sequência de diálogos e alternativas arquiteturais, algumas posteriormente descartadas ou revisadas.

---

# 9. Conclusão

| Questão | Parecer |
|---|---|
| O documento invalida o objetivo de Contexto Mínimo e Suficiente? | **Não.** |
| Invalida a utilização do Obsidian? | **Não.** |
| Invalida a pesquisa aprovada sobre os agentes? | **Não.** Exige verificar a disponibilidade das ferramentas no ambiente remoto. |
| Modifica a infraestrutura de execução proposta? | **Sim, significativamente.** |
| Modifica a governança das informações? | **Sim.** |
| Amplia a necessidade de rastreabilidade? | **Sim.** |
| A v0.1.0 está pronta para implantação no CEPRAEA BEACH PRO? | **Ainda não.** |
| A arquitetura GitHub está integralmente homologada segundo o anexo? | **Não.** |

## Recomendação arquitetural

Recomendo preservar a v0.1.0 como proposta do **subsistema de gestão do Contexto Mínimo e Suficiente**, incorporando-o à arquitetura mais abrangente de desenvolvimento e governança do CEPRAEA BEACH PRO.

A principal contribuição do documento anexado é estabelecer que o agente precisa receber simultaneamente:

- O conhecimento mínimo necessário.
- As informações suficientes para executar corretamente a tarefa.
- As permissões estritamente necessárias.
- Os critérios de conclusão previamente definidos.

E que o resultado produzido precisa ser submetido a verificação independente, rastreabilidade e decisão humana.

**O objetivo arquitetural passa a reunir minimização de contexto, suficiência de conhecimento, limitação de privilégios e comprovação independente dos resultados.**

Esta análise não alterou a arquitetura v0.1.0, os repositórios ou as configurações existentes. O estado operacional atual do GitHub também não foi reinspecionado. As conclusões sobre sua implantação respeitam os limites das evidências registradas no anex

**A arquitetura está em estado de proposta para revisão**, preservando sua autoridade sobre a aprovação das decisões arquiteturais.

`arquitetura-chatgpt/files/image(8).webp`
`arquitetura-chatgpt/files/image(9).webp`
`arquitetura-chatgpt/files/image(10).webp`
`arquitetura-chatgpt/files/image(20261228-123201).webp`
`arquitetura-chatgpt/files/image(20261228-123219).webp`
`arquitetura-chatgpt/files/image(20261228-123248).webp`
`arquitetura-chatgpt/files/image(20261228-123300).webp`
`arquitetura-chatgpt/files/image(20261228-123341).webp`
`arquitetura-chatgpt/files/image(20261228-123402).webp`
`arquitetura-chatgpt/files/image(20261228-123420).webp`
`arquitetura-chatgpt/files/image(20261228-123440).webp`
`arquitetura-chatgpt/files/image(20261228-123454).webp`
[DEC:PRAG]

Qual resultado você pretende obter com os 12 gráficos da Artificial Analysis?

1. **Analisar o impacto na arquitetura proposta** de Contexto Mínimo e Suficiente.
2. **Comparar Codex e Claude Code** quanto a consumo de tokens, cache, desempenho, custo, tempo e turnos.
3. **Identificar oportunidades de otimização** do consumo de contexto pelos agentes.
4. **Revisar as métricas e os critérios de validação** da arquitetura, especialmente D07, VAL-10 e VAL-11.
5. **Realizar todas as análises anteriores**, integrando os resultados em um único parecer técnico.

```mermaid
xychart-beta
    title "Expansão dos tipos de registro a partir de REQ"
    x-axis ["Origem", "1 passo", "2 passos"]
    y-axis "Tipos alcançados" 0 --> 15
    bar [1, 8, 15]
```

**Em apenas dois passos de navegação bidirecional, é possível alcançar todos os 15 tipos de registro da cadeia principal.**

O resultado se refere aos tipos permitidos pelo modelo. A quantidade de registros reais alcançados dependerá dos vínculos existentes no acervo.

Isso revela um risco arquitetural importante.

Se Codex e Claude Code receberem a instrução de consultar recursivamente todos os registros relacionados, a própria rastreabilidade bidirecional poderá ampliar excessivamente o contexto consumido.

A arquitetura precisa separar explicitamente:

- Relacionamentos existentes.
- Relacionamentos permitidos para consulta.
- Relacionamentos obrigatórios para determinada tarefa.
- Conteúdos efetivamente entregues ao agente.

#### 6.2. Arquitetura de recuperação recomendada

```mermaid
flowchart TB
    T["Tarefa identificada"] --> S["Seletor determinístico"]
    G["Grafo de conhecimento"] --> S
    P["Política de recuperação"] --> S

    S --> F["Filtrar tipo, versão, estado e escopo"]
    F --> D["Resolver dependências obrigatórias"]
    D --> C{"Critérios cobertos?"}

    C -->|Não| L["Identificar informação ausente"]
    L --> A{"Ampliação autorizada?"}
    A -->|Sim| S
    A -->|Não| B["Registrar impedimento"]

    C -->|Sim| M["Contexto mínimo candidato"]
    M --> AG["Codex ou Claude Code"]
    AG --> V["Verificação independente"]
    V --> E["Evidências e métricas"]

    classDef origem fill:#e8f1fb,stroke:#2563eb,color:#0f172a
    classDef controle fill:#fef3c7,stroke:#d97706,color:#451a03
    classDef sucesso fill:#ecfdf5,stroke:#059669,color:#064e3b
    classDef erro fill:#fef2f2,stroke:#dc2626,color:#7f1d1d
    class T,G,P,AG origem
    class S,F,D,C,L,A controle
    class M,V,E sucesso
    class B erro
```

O grafo completo permanece disponível ao mecanismo de seleção. Cada agente recebe os registros necessários à tarefa autorizada.

Esse desenho é compatível com a divulgação progressiva investigada anteriormente.

---

#### 7. Ampliação recomendada da auditoria da Etapa 7

A reciprocidade deve integrar uma auditoria composta por verificações independentes.

| ID proposto | Verificação | Condição examinada |
| --- | --- | --- |
| AUD-01 | Identidade | IDs únicos e válidos |
| AUD-02 | Existência | Todo destino referenciado existe |
| AUD-03 | Tipagem | A relação admite os tipos de origem e destino |
| AUD-04 | Reciprocidade | O inverso corresponde exatamente ao vínculo direto |
| AUD-05 | Cardinalidade | Quantidades mínimas e máximas respeitadas |
| AUD-06 | Orfandade | Registros obrigatoriamente vinculados possuem vínculos |
| AUD-07 | Conectividade | Registros possuem caminho até uma origem legítima |
| AUD-08 | Dependência | Ausência de ciclos proibidos |
| AUD-09 | Versionamento | Versões e substituições são consistentes |
| AUD-10 | Contradição | Conflitos estão identificados e tratados conforme política |
| AUD-11 | Evidência | Declarações de execução possuem comprovação |
| AUD-12 | Cobertura | Critérios obrigatórios possuem verificações correspondentes |
| AUD-13 | Autoridade | Aprovações foram realizadas por autoridade competente |
| AUD-14 | Rastreabilidade | A cadeia pode ser percorrida nos dois sentidos |

Os identificadores e controles acima constituem uma proposta para avaliação.

---

#### 8. Impacto nas decisões arquiteturais anteriores

| Decisão | Impacto do diagrama | Recomendação |
| --- | --- | --- |
| D01 — Separação entre cofre e código | Baixo | Preservar |
| D02 — Seleção determinística | Muito alto | Incorporar relacionamentos tipados |
| D03 — Divulgação progressiva | Muito alto | Definir políticas de expansão |
| D04 — Núcleo compartilhado | Alto | Padronizar instruções de consulta |
| D05 — Restrição de acesso | Alto | Restringir registros disponibilizados |
| D06 — Verificação independente | Muito alto | Incorporar auditoria de integridade |
| D07 — Medição de consumo | Alto | Medir expansão, releituras e consumo |
| D08 — Índice reconstruível | Muito alto | Reconstruir o grafo a partir dos registros |

---

### 9. Parecer técnico conclusivo

| Dimensão avaliada | Resultado |
| --- | --- |
| Representação semântica | Estruturada parcialmente |
| Rastreabilidade bidirecional | Conceitualmente adequada |
| Correspondência dos 14 pares de nomes | Consistente na verificação estrutural |
| Prevenção de registros órfãos | Insuficiente |
| Comprovação da execução | Insuficiente |
| Determinismo para produção por IA | Insuficiente |
| Recuperação seletiva | Viável mediante políticas adicionais |
| Controle do consumo de contexto | Pendente de especificação e ensaio |
| Homologação operacional | Não demonstrada |

**Recomendo aproveitar o diagrama como base do modelo semântico de rastreabilidade da arquitetura.**

Antes de sua adoção normativa, considero prioritário especificar cinco componentes.

1. Dicionário semântico dos registros e relacionamentos.
2. Matriz normativa das combinações permitidas e suas cardinalidades.
3. Contrato de auditoria da Etapa 7.
4. Política de recuperação seletiva por natureza da tarefa.
5. Contrato de produção, armazenamento e verificação das evidências.

A principal conclusão desta análise é que **a rastreabilidade deve ser abrangente, enquanto a recuperação do conhecimento deve ser seletiva**.

Essa separação permite preservar a capacidade de reconstruir toda a cadeia lógica de uma decisão, inclusive anos depois, e simultaneamente limitar o conhecimento consumido pelo Codex e pelo Claude Code durante cada tarefa de desenvolvimento.

---