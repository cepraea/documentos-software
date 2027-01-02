# Escalonamento em Grande Escala do `ANMS` — Síntese de Pontos-Chave

## 1. Objetivo

**Aplicar o desenvolvimento de software quase totalmente automatizado a projetos de grande porte.**

O `ANMS` foi otimizado para software de pequeno e médio porte, sendo projetado sob a premissa de que uma única especificação cabe na janela de contexto da IA. Em software de grande porte essa premissa deixa de valer, tornando necessário um mecanismo de particionamento e distribuição de especificações.

## 2. Desafios

| # | Desafio | Descrição |
| --- | --- | --- |
| 1 | Limite do tamanho de contexto | A totalidade de uma especificação de grande porte não cabe na janela de contexto de um LLM |
| 2 | Gestão de grandes conjuntos de especificações | É impossível rastrear manualmente as dependências entre centenas ou milhares de requisitos, componentes e cenários |

## 3. Princípios de Design Definidos

### 3.1 Qualquer `GraphDB` Serve (Desde que Seja Substituível)

- A escolha do produto específico de banco de dados é apenas uma decisão da camada `Framework`
- Seguindo o `DIP` da Clean Architecture, o acesso ocorre por meio de interfaces
- O design garante que a substituição do banco de dados não afete o código do lado dos agentes

### 3.2 Conceituação da Gestão de Especificações com Teoria das Categorias

Relação triangular entre três categorias:

| Categoria | Objeto de Gestão | Objetos | Morfismos |
| --- | --- | --- | --- |
| `G` (`GraphDB`) | Estrutura (eixo espacial) | Nós = elementos de especificação | Arestas = relações de dependência |
| `V` (`Git`) | Evolução (eixo temporal) | Commits = snapshots | `diff` = transições de estado |
| `M` (`Markdown`) | Representação (*view*) | Seções | Referências textuais |

Quatro pares de operações cognitivas descrevem todas as operações de design de especificações:

| Par | Papel |
| --- | --- |
| Divisão / Nomeação | Dividir a especificação em elementos e atribuir IDs; pré-requisito de todas as operações |
| Analogia / Contraste | Identificar semelhanças e diferenças; clusterização do grafo e identificação de fronteiras |
| Indução / Dedução | Extrair leis a partir de casos concretos e derivar casos concretos a partir de leis; travessia bidirecional no `STFB` |
| Concretização / Abstração | Adicionar e esquecer parâmetros; navegação entre camadas `STFB` |

### 3.3 Markdown Não é Ponto Intermediário, mas uma Visualização (*View*)

- O Markdown é renderizado a partir do texto e das relações no GraphDB.
- O corpo da especificação reside no GraphDB e o histórico é preservado no Git.
- O MD não é obrigatório para a comunicação entre agentes
- Renderiza-se em MD apenas nos momentos de revisão humana

### 3.4 O Próprio `GraphDB` Dispensa Recursos de Versionamento

- O Git registra snapshots. Para consultar um estado anterior, use `J` (`rebuild`) para reconstruir o grafo a partir da versão desejada.
- Não é necessário implementar *Temporal Tables* nem *History Tables* no grafo

## 4. Solução

Modelar a especificação em grafo respeitando sua hierarquia (`STFB`), permitindo que o agente organizador (*organizer agent*) aloque tarefas e contexto aos subagentes.

**Solution_Overview:**

```mermaid
flowchart TD
    s1["Especificacao em Grande Escala<br/>centenas de requisitos<br/>milhares de nos"]
    s2["Etapa 1 Divisao e Nomeacao<br/>Todos os elementos recebem IDs<br/>FND FR CMP SC ADR DGM GLO TST DP"]
    s3["Etapa 2 Grafo<br/>Armazenamento no GraphDB<br/>nos e arestas com camadas STFB"]
    s5["Etapa 3 Organizacao<br/>Organizer Agent consulta o grafo<br/>extrai subgrafos por tarefa"]
    s6["Etapa 4 Distribuicao<br/>Cada subagente recebe contexto minimo<br/>via Funtor Esquecido"]
    s7["Etapa 5 Renderizacao<br/>MD gerado como visualizacao<br/>apenas para revisao humana"]
    s4["Git<br/>Historico de versoes"]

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

O diagrama acima ilustra o fluxo geral de operação do `ANMS` em grande escala. Após a atribuição de IDs e a modelagem em grafo, o organizador extrai subgrafos e distribui contexto mínimo para cada agente. O MD é gerado apenas no estágio final como visualização para revisão humana.

## 5. Próximas Decisões a Tomar

| # | Camada `CA` | Tema | Estado | Prioridade |
| --- | --- | --- | --- | --- |
| 1 | `Entity` | **Convenção de nomenclatura e granularidade do sistema de IDs** | Indefinido | **Obrigatório; divisão/nomeação é o primeiro princípio** |
| 2 | `Entity` | **Detalhes do schema de grafo (tipos de nós, tipos de arestas e propriedades)** | Rascunho v1 disponível; requer revisão | **Obrigatório; é a própria definição da estrutura de dados** |
| 3 | `Use Case` | **Algoritmo de extração de subgrafos do organizador** | Apenas conceitual; algoritmo concreto indefinido | **Obrigatório; é o núcleo do objetivo** |
| 4 | `Adapter` | Diretriz de implementação do funtor `J` (`rebuild`) | Reconstrução a partir do Git definida. Parser pendente | Postergado; diretriz já definida |
| 5 | `Adapter` | Design da interface do servidor `MCP` | Não iniciado | Postergado; `Entity`/`UseCase` têm prioridade |
| 6 | `Framework` | Seleção do banco de dados para a PoC | Diretriz definida (qualquer um serve) | Postergado; qualquer um serve |
