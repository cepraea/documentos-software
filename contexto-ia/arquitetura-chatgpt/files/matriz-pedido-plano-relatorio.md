# Contexto Frugal no VS Code

**Matriz de rastreabilidade entre pedido, plano e relatório** · 28 de dezembro de 2026

O Apêndice A preserva os 77 enunciados do pedido. O relatório, porém, não demonstra nenhum dos quatro critérios de validação expressos no pedido. A diferença já aparece nas alíneas 1(c) e 6(b) do plano, que preveem elaborar procedimentos sem incluir de forma explícita a execução necessária para produzir os resultados.

[Critérios de validação](#criterios) · [Comparação por ID](#itens) · [Consulta pelas 18 alíneas do plano](#plano) · [Localização no relatório](#fontes)

<a id="criterios"></a>

## Onde a evidência faz diferença

| Pedido | Como o plano o tratou | O que o relatório entrega | Evidência necessária para decidir |
| --- | --- | --- | --- |
| [A18](#r-a18) · Executar cada comando | [1(c)](#p-1c) levanta meios para estruturar um protocolo. | Cinco passos de inspeção, com uma sondagem de quatro operações. | Relação dos comandos aplicáveis, ambiente, resultado e registro de cada execução no VS Code. |
| [A19](#r-a19) · Confirmar 100% das ferramentas ativas | [1(c)](#p-1c) conserva a meta de 100%. | Recomenda comparar registros e inventário. | Lista de referência das ferramentas ativas, determinada de forma independente das chamadas observadas no teste, e resultado individual por ferramenta. |
| [A39](#r-a39) · Comprovar economia de tokens | [6(b)](#p-6b) define método e métricas. | Um exemplo ilustrativo e um experimento proposto. | Consumo por sessão nas mesmas tarefas, nos dois modos de trabalho, separado por agente e com critério de contagem explícito. |
| [A40](#r-a40) · Preservar a acurácia ao economizar | [6(b)](#p-6b) prevê comparação. | Define acurácia com base em testes de aceitação. | Resultados das mesmas execuções de A39, obtidos segundo critérios comuns, que permitam comparar acertos e identificar perdas por tarefa. |

**Leitura do resultado.** Há 0 de 4 critérios com cumprimento demonstrado no material. A porcentagem de ferramentas ativas confirmadas continua indeterminada. O material não permite determinar se houve execuções sem registro no relatório.

### Resultados e hipóteses têm funções diferentes

- **A14 a A17.** O inventário está organizado em categorias. Sua abrangência permanece em aberto para interfaces de programação, extensões e comandos de inspeção.
- **A37 e A38.** Há um fluxo descrito. Para avançar à edição, o diagrama usa “Contexto suficiente carregado” sem mostrar como reconhecer essa condição de forma objetiva nem apresentar uma execução do fluxo.
- **A34 a A36.** A redução de tokens e os ganhos de precisão são hipóteses. Preservar a acurácia pode atender a A40 quando A39 também for comprovado. Isso ainda deixa em aberto o aumento de precisão em cada agente.
- **A31.13.** O pedido trata da emissão de uma declaração falsa. A métrica do relatório mede sua aprovação. A rotina apresentada reexecuta testes, sem comparar o relato com registros das ações anteriores.

### Duas limitações do experimento proposto

O plano 6(b) inclui a taxa de regressão. A tabela do relatório não a define separadamente. Em um exemplo hipotético, o primeiro modo acerta as tarefas 1 e 2, e o segundo acerta as tarefas 2 e 3. Ambos atingem dois acertos em três, mas o segundo perdeu a tarefa 1. Um resultado por tarefa permite enxergar essa diferença. A taxa de regressão consta do plano e não foi adicionada aqui como novo critério de aceite do pedido.

A comparação proposta altera ao mesmo tempo a documentação, o isolamento, as permissões e a leitura por etapas. Ela pode avaliar o conjunto dessas mudanças. Para atribuir uma economia a um componente específico, seria necessário separá-lo na comparação. Esse limite de interpretação não cria outra exigência para A39.

## Como a comparação foi feita

1. O pedido original foi usado como referência. Comparei o identificador, a ordem e o texto de cada enunciado com o Apêndice A. Dos 77 enunciados, 58 coincidem literalmente e 19 diferem só por marcação de negrito, itálico ou código. A31 e A31.01 repetem o mesmo enunciado desde a origem. Ambos foram preservados.
2. As sete etapas abrangem os 77 identificadores em seus intervalos declarados. A05, A06 e A07 estão em duas etapas. A cobertura nominal conta cada ID uma vez. A coluna “Plano” associa por conteúdo as alíneas relevantes, inclusive as de outras etapas que ajudam a explicar um item.
3. Para avaliar a entrega usei o corpo do relatório e os exemplos do Apêndice B. A cópia do pedido no Apêndice A serviu apenas para conferir fidelidade. O texto intitulado “Plano Executado” foi usado como descrição do trabalho planejado. Ele não fornece os registros de execução.
4. Os apontamentos dizem respeito ao material apresentado. Não conferi páginas externas, não examinei as extensões instaladas nem executei os comandos ou o experimento. Nenhuma classificação representa aprovação do usuário.

### Critérios de leitura da matriz

| Classificação | Significado |
| --- | --- |
| **Documentado** | A definição, a finalidade ou a descrição solicitada está identificável no corpo do relatório. Essa classificação não certifica a exatidão técnica da fonte ou o funcionamento local. |
| **Parcial** | Há material pertinente, mas falta parte da abrangência solicitada, da relação entre mecanismo e finalidade ou da demonstração de conformidade. A observação identifica a diferença. |
| **Sem comprovação** | O item pede explicitamente uma execução, um resultado observado ou funcionamento. O relatório não apresenta prova suficiente desse resultado. |
| **Hipótese aberta** | O próprio pedido a classifica como hipótese. O relatório não traz resultados que permitam aceitá-la ou rejeitá-la. |

A classificação é uma leitura documental proposta para esta comparação. Requisitos de escopo, finalidades, hipóteses e resultados têm naturezas diferentes. Por isso, a matriz não calcula uma nota geral.

<a id="itens"></a>

## Comparação por item do pedido

Cada linha preserva o enunciado original. A coluna final localiza a discussão no relatório, fora da reprodução dos requisitos. Se o leitor não reconhecer os links internos, a busca pelo ID ou pela alínea leva ao mesmo conteúdo.

### Escopo geral

| ID | Enunciado do pedido | Plano | Situação e fundamento | Linhas |
| --- | --- | --- | --- | --- |
| <a id="r-a01"></a>**A01** | A ação principal consiste em investigar o funcionamento de agentes no ambiente VS Code. | [1(a)](#p-1a) · [1(b)](#p-1b) · [1(c)](#p-1c) | **Documentado.** A investigação situa os dois agentes no VS Code. O texto também usa dados de terminal, que precisam ser identificados como tais. | 22–26 |
| <a id="r-a02"></a>**A02** | O primeiro agente alvo da investigação é o Codex, referenciado visualmente no print 1. | [1(a)](#p-1a) · [1(b)](#p-1b) | **Documentado.** O Codex é identificado com a configuração atribuída ao primeiro print. O enquadramento está presente. A imagem original não foi autenticada nesta comparação. | 7, 13, 24 |
| <a id="r-a03"></a>**A03** | O segundo agente alvo da investigação é o Claude Code, referenciado visualmente no print 2. | [1(a)](#p-1a) · [1(b)](#p-1b) | **Documentado.** O Claude Code é identificado com a configuração atribuída ao segundo print. A descrição consta do texto. | 9, 14, 26 |
| <a id="r-a04"></a>**A04** | O primeiro eixo de investigação é a leitura de arquivos pelos agentes no VS Code. | [1(a)](#p-1a) | **Documentado.** A investigação distingue localizar arquivos, ler trechos e consultar diagnósticos. | 34–36, 234 |
| <a id="r-a05"></a>**A05** | O segundo eixo de investigação é a gestão da janela de contexto pelos agentes no VS Code. | [1(a)](#p-1a) · [2(b)](#p-2b) | **Documentado.** O eixo de gestão da janela está presente. O detalhamento por agente é avaliado em A20. | 54–74 |
| <a id="r-a06"></a>**A06** | O terceiro eixo de investigação é o consumo de conhecimento pelos agentes no VS Code. | [1(a)](#p-1a) · [2(a)](#p-2a) | **Documentado.** O texto discute como as regras e informações chegam à sessão. | 58–66 |
| <a id="r-a07"></a>**A07** | O quarto eixo de investigação é a utilização de tokens pelos agentes no VS Code. | [1(a)](#p-1a) · [2(c)](#p-2c) | **Documentado.** O uso de tokens é abordado. O gráfico é uma ilustração do Claude Code. A medição solicitada em A39 é outra questão. | 76–91 |

### Ferramentas, inventário e validação direta

| ID | Enunciado do pedido | Plano | Situação e fundamento | Linhas |
| --- | --- | --- | --- | --- |
| <a id="r-a08"></a>**A08** | Deve-se identificar as ferramentas de busca utilizadas pelos agentes no ambiente VS Code. | [1(a)](#p-1a) | **Documentado.** A tabela identifica meios de busca por arquivo, conteúdo e símbolo para cada agente. A disponibilidade local é objeto de A19. | 34–35 |
| <a id="r-a09"></a>**A09** | Deve-se identificar as ferramentas de leitura utilizadas pelos agentes no ambiente VS Code. | [1(a)](#p-1a) | **Documentado.** O texto identifica meios de leitura de arquivos e de seleção de trechos. | 36, 264 |
| <a id="r-a10"></a>**A10** | Deve-se identificar as ferramentas de memória utilizadas pelos agentes no ambiente VS Code. | [1(a)](#p-1a) | **Documentado.** São descritas instruções persistentes e informações associadas a sessões anteriores. | 37, 62–65 |
| <a id="r-a11"></a>**A11** | Deve-se identificar os comandos utilizados pelos agentes no ambiente VS Code. | [1(a)](#p-1a) · [1(b)](#p-1b) | **Documentado.** São apresentados comandos por agente. A exigência de inventário exaustivo dos comandos de inspeção aparece em A16. | 34–40 |
| <a id="r-a12"></a>**A12** | O propósito das ferramentas e comandos identificados (A08–A11) é ler arquivos no ambiente VS Code. | [1(a)](#p-1a) | **Documentado.** O relatório relaciona ferramentas de leitura à recuperação de trechos. O inventário também inclui operações com outras finalidades. | 36, 186 |
| <a id="r-a13"></a>**A13** | O propósito das ferramentas e comandos identificados (A08–A11) é recuperar informações no ambiente VS Code. | [1(a)](#p-1a) · [1(b)](#p-1b) | **Documentado.** A tabela relaciona busca, memória e consulta de diagnósticos à recuperação de informações. | 34–37, 39 |
| <a id="r-a14"></a>**A14** | [Resultado Pretendido] Deve-se produzir um inventário completo de todas as APIs consumidas pelos agentes. | [1(b)](#p-1b) | **Parcial.** Há exemplos de interfaces e integrações. O relatório não discrimina todas as interfaces consumidas por cada extensão nem como demonstrou a exaustividade. | 26, 30, 39–40 |
| <a id="r-a15"></a>**A15** | [Resultado Pretendido] O inventário deve incluir todas as extensões consumidas pelos agentes. | [1(b)](#p-1b) | **Parcial.** São citadas extensões e integrações. Falta a relação completa das dependências efetivamente utilizadas por agente. | 24–26, 35, 40 |
| <a id="r-a16"></a>**A16** | [Resultado Pretendido] O inventário deve incluir todos os comandos de inspeção consumidos pelos agentes. | [1(b)](#p-1b) · [1(c)](#p-1c) | **Parcial.** Há comandos de inspeção em diversos contextos. Não foi estabelecido o conjunto completo aplicável a cada ambiente. | 40, 46–50 |
| <a id="r-a17"></a>**A17** | [Resultado Pretendido] O inventário produzido (A14–A16) deve ser categorizado. | [1(a)](#p-1a) · [1(b)](#p-1b) | **Documentado.** A categorização por função e por agente é visível na tabela, mesmo com a abrangência de A14 a A16 em aberto. | 28–40 |
| <a id="r-a18"></a>**A18** | [Critério de Validação] O mapeamento deve ser validado por meio da execução direta de cada comando no VS Code. | [1(c)](#p-1c) | **Sem comprovação.** O relatório indica como testar e propõe quatro operações. Não apresenta um resultado de execução para cada comando no VS Code. | 18, 42–50 |
| <a id="r-a19"></a>**A19** | [Critério de Validação] A execução direta deve confirmar 100% das ferramentas ativas. | [1(c)](#p-1c) | **Sem comprovação.** Faltam a relação independente de ferramentas ativas e a confirmação individual das que foram exercitadas. A porcentagem real é indeterminada. | 18, 44, 49–50 |

### Gestão e uso do contexto

| ID | Enunciado do pedido | Plano | Situação e fundamento | Linhas |
| --- | --- | --- | --- | --- |
| <a id="r-a20"></a>**A20** | Deve-se compreender como os agentes gerenciam o limite da janela de contexto. | [2(b)](#p-2b) | **Parcial.** A compactação está explicada sobretudo para o Claude Code. Para o Codex, o limite de arquivos de instrução e o cache não descrevem por completo a gestão da janela ao se aproximar do limite. | 56, 64, 68–74 |
| <a id="r-a21"></a>**A21** | Deve-se compreender como os agentes descobrem informações. | [2(a)](#p-2a) | **Documentado.** A tabela distingue descoberta global, por projeto, por diretório e sob demanda. | 58–66 |
| <a id="r-a22"></a>**A22** | Deve-se compreender como os agentes consomem informações. | [2(a)](#p-2a) · [2(b)](#p-2b) · [2(c)](#p-2c) | **Documentado.** O texto explica carregamento inicial, ativação posterior, recuperação de contexto e uso de resumos. | 62–74 |

### Convenção documental

| ID | Enunciado do pedido | Plano | Situação e fundamento | Linhas |
| --- | --- | --- | --- | --- |
| <a id="r-a23"></a>**A23** | Deve-se identificar as configurações que garantem a aplicação da Divulgação Progressiva (Progressive Disclosure). | [3(a)](#p-3a) · [4(a)](#p-4a) · [5(a)](#p-5a) · [5(b)](#p-5b) · [6(b)](#p-6b) | **Parcial.** Há configurações candidatas. Falta uma regra observável que associe cada etapa ao que o agente pode consultar e ao momento de avançar. | 105–109, 131–133, 215–227 |
| <a id="r-a24"></a>**A24** | Uma configuração a ser identificada é a estrutura dos arquivos que serão consumidos pelos agentes para executar tarefas de desenvolvimento. | [3(a)](#p-3a) | **Documentado.** A estrutura é proposta em três níveis, da orientação geral à especificação consultada sob demanda. | 104–106, 114 |
| <a id="r-a24-01"></a>**A24.01** | A configuração a ser identificada não se limita apenas à estrutura dos arquivos. | [3(a)](#p-3a) · [3(b)](#p-3b) · [3(c)](#p-3c) | **Documentado.** A convenção vai além da estrutura e inclui ciclo de vida, escrita, vínculos e verificações. | 103–115 |
| <a id="r-a24-02"></a>**A24.02** | Deve-se identificar a convenção que trata do ciclo de vida dos arquivos consumidos pelos agentes. | [3(a)](#p-3a) | **Documentado.** A proposta contém cinco estados, responsável e gatilhos de revisão. | 103 |
| <a id="r-a24-03"></a>**A24.03** | A convenção deve tratar da criação dos arquivos. | [3(a)](#p-3a) | **Documentado.** O texto prevê modelo versionado e identificação do nível antes do registro da alteração. | 104 |
| <a id="r-a24-04"></a>**A24.04** | A convenção deve tratar da formatação dos arquivos. | [3(a)](#p-3a) | **Documentado.** Há regras de formatação, codificação do texto e metadados. | 105 |
| <a id="r-a24-05"></a>**A24.05** | A convenção deve tratar da estrutura dos arquivos. | [3(a)](#p-3a) | **Documentado.** A tabela define o papel dos níveis N0, N1 e N2. | 106 |
| <a id="r-a24-06"></a>**A24.06** | A convenção deve tratar da forma de escrita dos arquivos. | [3(a)](#p-3a) | **Documentado.** O texto recomenda regras atômicas, comandos de verificação e verbos para distinguir obrigação de preferência. | 107 |
| <a id="r-a24-07"></a>**A24.07** | A convenção deve tratar das diretrizes dos arquivos. | [3(a)](#p-3a) | **Documentado.** O texto distingue diretrizes obrigatórias e recomendações. Indica onde associar um controle automático. | 108, 117 |
| <a id="r-a24-08"></a>**A24.08** | A convenção deve tratar das boas práticas aplicáveis. | [3(a)](#p-3a) · [3(c)](#p-3c) | **Documentado.** Há boas práticas de organização por caminho, redução de duplicações e roteamento. | 109 |
| <a id="r-a24-09"></a>**A24.09** | A convenção deve tratar das técnicas atuais utilizáveis. | [3(c)](#p-3c) | **Documentado.** Técnicas são relacionadas. A atualidade de cada uma para as versões instaladas requer verificação externa. | 109 |
| <a id="r-a24-10"></a>**A24.10** | A convenção deve tratar da rastreabilidade bidirecional. | [3(b)](#p-3b) | **Documentado.** A proposta prevê vínculos do documento para implementação e testes, além de referências no sentido inverso. | 110 |
| <a id="r-a24-11"></a>**A24.11** | A convenção deve tratar da convenção dos IDs. | [3(b)](#p-3b) | **Documentado.** Há um padrão de identificação com tipo, domínio, número e regra de aposentadoria. | 111 |
| <a id="r-a24-12"></a>**A24.12** | A convenção deve tratar dos scripts. | [3(b)](#p-3b) · [3(c)](#p-3c) | **Documentado.** O relatório nomeia scripts e suas funções. O pedido exige abordar esses scripts na convenção. | 112 |
| <a id="r-a24-13"></a>**A24.13** | A convenção deve tratar dos linters. | [3(c)](#p-3c) | **Documentado.** São indicados verificadores de Markdown, metadados e links. | 113 |
| <a id="r-a24-14"></a>**A24.14** | A convenção deve tratar da organização do conteúdo. | [3(a)](#p-3a) | **Documentado.** O relatório associa tipos de conteúdo aos diretórios e arquivos propostos. | 114 |
| <a id="r-a24-15"></a>**A24.15** | A convenção deve tratar do tamanho dos arquivos. | [3(a)](#p-3a) · [3(c)](#p-3c) | **Documentado.** Há limites propostos por nível. A faixa de 120 a 150 linhas no quadro e o teto de 150 no texto devem ser distinguidos ao automatizar a regra. | 115, 265, 269 |
| <a id="r-a24-16"></a>**A24.16** | Esses arquivos têm a função de fornecer diretrizes para os agentes executarem as tarefas de desenvolvimento. | [3(a)](#p-3a) | **Documentado.** A função das diretrizes aparece separada das explicações e preferências. | 108, 117 |
| <a id="r-a24-17"></a>**A24.17** | Esses arquivos têm a função de fornecer contexto para os agentes executarem as tarefas de desenvolvimento. | [3(a)](#p-3a) | **Documentado.** A função do contexto é exemplificada por caminhos de módulos e contratos. | 108 |
| <a id="r-a24-18"></a>**A24.18** | Esses arquivos têm a função de fornecer recomendações para os agentes executarem as tarefas de desenvolvimento. | [3(a)](#p-3a) | **Documentado.** As recomendações são apresentadas como preferências que não bloqueiam a tarefa. | 108 |

### Visibilidade dos arquivos e governança

| ID | Enunciado do pedido | Plano | Situação e fundamento | Linhas |
| --- | --- | --- | --- | --- |
| <a id="r-a25"></a>**A25** | Uma configuração a ser identificada é o uso de containers de desenvolvimento para limitar o acesso a arquivos. | [4(a)](#p-4a) · [4(b)](#p-4b) | **Documentado.** O texto identifica técnicas para limitar o acesso. O campo `image` do exemplo contém a marcação de um link Markdown. A proposta de uso está identificada e o exemplo não foi executado. | 125–140, 390–405 |
| <a id="r-a26"></a>**A26** | A limitação de acesso via containers de desenvolvimento tem como finalidade garantir a exibição gradual de informações. | [4(a)](#p-4a) · [4(b)](#p-4b) | **Parcial.** O texto associa visibilidade e etapas, mas o exemplo mostra um conjunto fixo de montagens. Falta mostrar a mudança de visibilidade ao avançar de etapa. | 131–133, 224–227, 396–404 |
| <a id="r-a27"></a>**A27** | Uma configuração a ser identificada é a lista de comandos permitidos para os agentes. | [5(a)](#p-5a) | **Documentado.** Há uma lista por agente e por finalidade. A lista documentada e a política efetivamente aplicada são objetos diferentes. | 179–187, 411–424, 470–485 |
| <a id="r-a28"></a>**A28** | Os comandos permitidos têm como finalidade possibilitar a leitura das informações necessárias. | [5(a)](#p-5a) | **Documentado.** O texto vincula descoberta e leitura de trechos às informações necessárias. Não define como medir a necessidade de cada trecho. | 185–186 |
| <a id="r-a29"></a>**A29** | Os comandos permitidos têm como finalidade possibilitar a execução da tarefa. | [5(a)](#p-5a) | **Documentado.** O texto relaciona comandos de construção, testes e verificação à execução da tarefa. | 187 |
| <a id="r-a30"></a>**A30** | Uma configuração a ser identificada é a lista de comandos bloqueados para os agentes. | [5(b)](#p-5b) · [5(c)](#p-5c) | **Documentado.** Há uma matriz de comportamentos bloqueados e exemplos de comandos. Parte dos controles está descrita apenas como proposta. | 189–199, 425–447 |
| <a id="r-a31"></a>**A31** | Os comandos bloqueados têm como finalidade impedir que o agente leia informações desnecessárias. | [5(b)](#p-5b) | **Documentado.** A finalidade de evitar leituras desnecessárias está expressa. A redação se repete em A31.01 desde o pedido. | 195, 425–429 |
| <a id="r-a31-01"></a>**A31.01** | Os comandos bloqueados têm como finalidade impedir que o agente leia informações desnecessárias. | [5(b)](#p-5b) | **Documentado.** A matriz lista caminhos potencialmente irrelevantes. Este registro repete A31. Ambos foram preservados na comparação. | 195, 425–429 |
| <a id="r-a31-02"></a>**A31.02** | Os comandos bloqueados têm como finalidade impedir que o agente leia todo o repositório. | [5(b)](#p-5b) | **Parcial.** O texto propõe bloquear leituras massivas. O exemplo não contém o controle anterior à execução que a própria matriz prevê para verificar tamanho e escopo. | 196, 444–465 |
| <a id="r-a31-03"></a>**A31.03** | Os comandos bloqueados têm como finalidade impedir que o agente edite seus próprios arquivos de configuração. | [5(b)](#p-5b) | **Parcial.** A matriz protege várias configurações. As listas dos exemplos cobrem conjuntos diferentes e não materializam toda a relação apresentada. | 197, 398–403, 430–443, 452 |
| <a id="r-a31-04"></a>**A31.04** | Entre os arquivos de configuração protegidos contra edição estão os hooks. | [5(b)](#p-5b) | **Documentado.** Os mecanismos automáticos de execução, chamados hooks, constam entre os alvos de proteção. O exemplo inclui diretórios de configuração. | 197, 400–401, 432–433 |
| <a id="r-a31-05"></a>**A31.05** | Entre os arquivos de configuração protegidos contra edição estão os gates. | [5(b)](#p-5b) | **Documentado.** O diretório de verificadores de aprovação consta da matriz e de exemplos de proteção. | 197, 402, 435, 442 |
| <a id="r-a31-06"></a>**A31.06** | Entre os arquivos de configuração protegidos contra edição está o arquivo AGENTS.md. | [5(b)](#p-5b) | **Documentado.** O arquivo AGENTS.md aparece expressamente na matriz e nos exemplos. | 197, 398, 430, 437 |
| <a id="r-a31-07"></a>**A31.07** | Entre os arquivos de configuração protegidos contra edição está o arquivo CLAUDE.md. | [5(b)](#p-5b) | **Documentado.** O arquivo CLAUDE.md aparece expressamente na matriz e nos exemplos. | 197, 399, 431, 438 |
| <a id="r-a31-08"></a>**A31.08** | Entre os arquivos de configuração protegidos contra edição estão arquivos em .git. | [5(b)](#p-5b) | **Documentado.** O diretório .git é citado nas regras de proteção. O exemplo de montagens não menciona esse diretório. | 197, 398–403, 434, 441, 452 |
| <a id="r-a31-09"></a>**A31.09** | A proteção contra edição abrange outros arquivos de configuração além dos explicitamente listados ("entre outros"). | [5(b)](#p-5b) | **Parcial.** A matriz acrescenta configurações como .vscode e .devcontainer. Esses dois caminhos não constam das listas de edição e escrita transcritas no exemplo. | 197, 430–443, 452 |
| <a id="r-a31-10"></a>**A31.10** | Os comandos bloqueados têm como finalidade impedir que o agente modifique testes apenas para passar. | [5(c)](#p-5c) | **Parcial.** A matriz cita testes de contrato e de regressão. O exemplo de proteção final cita somente os de contrato e reexecuta a suíte unitária. | 198, 403, 436, 443, 494–505 |
| <a id="r-a31-11"></a>**A31.11** | Os comandos bloqueados têm como finalidade impedir que o agente modifique gates apenas para passar. | [5(c)](#p-5c) | **Parcial.** O diretório de aprovação é contemplado. A rotina final não inclui a comparação de integridade prevista na matriz para esses controles. | 198, 402, 494–505 |
| <a id="r-a31-12"></a>**A31.12** | Os comandos bloqueados têm como finalidade impedir que o agente modifique validadores apenas para passar. | [5(c)](#p-5c) | **Parcial.** A matriz cita validadores e scripts de análise. Os respectivos caminhos não aparecem na lista que o verificador final examina. | 198, 452, 494–505 |
| <a id="r-a31-13"></a>**A31.13** | Os comandos bloqueados têm como finalidade impedir que o agente declare ter feito algo sem tê-lo efetivamente executado ("diga que fez, porém não fez"). | [5(c)](#p-5c) | **Parcial.** A promessa de impedir uma declaração falsa muda para impedir sua aceitação. O exemplo não confronta o relato com o registro de execução. Executar testes depois não prova que o agente já os havia executado. | 199, 250, 487–509 |

### Contexto Frugal e validação experimental

| ID | Enunciado do pedido | Plano | Situação e fundamento | Linhas |
| --- | --- | --- | --- | --- |
| <a id="r-a32"></a>**A32** | O objetivo de conhecer o funcionamento dos agentes é fazer com que eles recebam o Contexto Frugal. | [6(a)](#p-6a) · [6(b)](#p-6b) | **Documentado.** O texto coloca a seleção do contexto a serviço da tarefa. | 205–215 |
| <a id="r-a33"></a>**A33** | O Contexto Frugal é definido como o contexto mínimo, porém suficiente, para a execução das tarefas. | [6(a)](#p-6a) · [6(b)](#p-6b) | **Documentado.** A definição de mínimo e suficiente foi preservada. A definição não fornece um teste que identifique o menor conjunto válido. | 207, 226 |
| <a id="r-a34"></a>**A34** | [Hipótese] Estima-se que o fornecimento do Contexto Frugal reduza o consumo de tokens pelos agentes. | [6(a)](#p-6a) · [6(b)](#p-6b) | **Hipótese aberta.** Uma sessão ilustrativa mostra distribuição do consumo. Faltam medições comparáveis para concluir se a estratégia economiza tokens. | 18, 78–89, 209, 248 |
| <a id="r-a35"></a>**A35** | [Hipótese] Estima-se que o fornecimento do Contexto Frugal aumente a precisão das respostas do Codex no VS Code. | [6(a)](#p-6a) · [6(b)](#p-6b) | **Hipótese aberta.** Aumento de precisão no Codex é uma hipótese. A mesma taxa de acerto nas duas condições pode atender a A40, mas não demonstra aumento. | 211, 242, 249 |
| <a id="r-a36"></a>**A36** | [Hipótese] Estima-se que o fornecimento do Contexto Frugal aumente a precisão das respostas do Claude no VS Code. | [6(a)](#p-6a) · [6(b)](#p-6b) | **Hipótese aberta.** O ganho no Claude Code precisa de resultado próprio. Uma média dos dois agentes poderia ocultar efeitos opostos. | 211, 242, 249 |
| <a id="r-a37"></a>**A37** | [Resultado Pretendido] Deve-se produzir uma estratégia documentada de leitura em etapas para chamadas de contexto. | [6(b)](#p-6b) | **Documentado.** A estratégia documenta quatro etapas e o retorno para correção. A descrição atende à exigência de documentar o fluxo. | 213–235 |
| <a id="r-a38"></a>**A38** | [Resultado Pretendido] A estratégia de leitura em etapas (A37) deve ser funcional. | [6(b)](#p-6b) | **Sem comprovação.** O fluxo depende de reconhecer quando o contexto é suficiente. Falta um critério observável para a passagem à edição e uma execução que mostre a estratégia funcionando. | 215–235 |
| <a id="r-a39"></a>**A39** | [Critério de Validação] Deve haver redução comprovada no consumo total de tokens por sessão. | [6(b)](#p-6b) | **Sem comprovação.** O relatório descreve uma comparação e define contadores. Não traz os consumos de sessões equivalentes nas duas condições. | 18, 78–89, 239–248 |
| <a id="r-a40"></a>**A40** | [Critério de Validação] A redução de tokens (A39) deve ocorrer sem perda de acurácia na resposta dos agentes. | [6(b)](#p-6b) | **Sem comprovação.** A comparação prevê testes independentes. Faltam resultados pareados de acurácia vinculados às sessões em que se teria economizado tokens. | 239–251 |

### Conformidade das instruções de uso

| ID | Enunciado do pedido | Plano | Situação e fundamento | Linhas |
| --- | --- | --- | --- | --- |
| <a id="r-a41"></a>**A41** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de busca do Codex. | [7(a)](#p-7a) · [7(b)](#p-7b) | **Parcial.** A orientação comum descreve busca por caminhos e ocorrências. Falta estabelecer sua correspondência com as ferramentas efetivamente habilitadas no Codex. | 263 |
| <a id="r-a42"></a>**A42** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de leitura de arquivos do Codex. | [7(a)](#p-7a) · [7(b)](#p-7b) | **Parcial.** A proposta descreve como selecionar trechos. A evidência de que as instruções são compatíveis com as opções de leitura da instalação do Codex está incompleta. | 264 |
| <a id="r-a43"></a>**A43** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de consumo de conhecimento do Codex. | [7(a)](#p-7a) · [7(b)](#p-7b) | **Parcial.** A proposta depende do diretório de início e das regras carregadas. Falta evidência do conjunto de instruções que o Codex efetivamente recebe nessa configuração. | 265, 269–271 |
| <a id="r-a44"></a>**A44** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de busca do Claude. | [7(a)](#p-7a) · [7(b)](#p-7b) | **Parcial.** O texto cita mais de um caminho de busca para o Claude Code. Falta determinar qual se aplica à extensão considerada. | 263 |
| <a id="r-a45"></a>**A45** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de leitura de arquivos do Claude. | [7(a)](#p-7a) · [7(b)](#p-7b) | **Parcial.** A leitura prévia está contemplada na orientação. Falta demonstrar a conformidade das instruções com as condições de leitura e edição na extensão considerada. | 264 |
| <a id="r-a46"></a>**A46** | Deve-se garantir que as instruções de uso estejam em conformidade com os padrões de consumo de conhecimento do Claude. | [7(a)](#p-7a) · [7(b)](#p-7b) | **Parcial.** A proposta descreve duas opções de consumo de AGENTS.md pelo Claude Code. Falta demonstrar qual delas se aplica na configuração investigada e quais regras chegam à sessão. | 257, 265, 269–271 |

<a id="plano"></a>

## Consulta pelas 18 alíneas do plano

Cada trecho em destaque reproduz a respectiva alínea do plano fornecido. Os vínculos abaixo indicam quais itens do pedido ajudam a avaliar cada alínea. Os intervalos declarados nos títulos das etapas são registrados separadamente.

### Etapa 1 · Ferramentas e inventário · A01–A19

<a id="p-1a"></a>

#### 1(a) · Catálogo de ferramentas

> catalogar todas as ferramentas nativas de busca (glob, grep/ripgrep, busca por símbolos/LSP), leitura de arquivos, execução de shell e memória persistente/de sessão de cada agente

O inventário separa funções por agente. A tabela reúne ferramentas, comandos e recursos condicionais. Não há um levantamento da disponibilidade de cada item na instalação descrita. Ver linhas 28–40 do relatório.

**Itens relacionados** · [A01](#r-a01) · [A02](#r-a02) · [A03](#r-a03) · [A04](#r-a04) · [A05](#r-a05) · [A06](#r-a06) · [A07](#r-a07) · [A08](#r-a08) · [A09](#r-a09) · [A10](#r-a10) · [A11](#r-a11) · [A12](#r-a12) · [A13](#r-a13) · [A17](#r-a17)

<a id="p-1b"></a>

#### 1(b) · Interfaces, extensões e comandos

> mapear as APIs do VS Code, extensões dependentes, integrações MCP e comandos de inspeção consumidos por ambos os agentes

Há exemplos. A relação completa entre cada agente, a extensão de que depende e a interface efetivamente consumida permanece em aberto. Ver linhas 24–40 do relatório.

**Itens relacionados** · [A01](#r-a01) · [A02](#r-a02) · [A03](#r-a03) · [A11](#r-a11) · [A13](#r-a13) · [A14](#r-a14) · [A15](#r-a15) · [A16](#r-a16) · [A17](#r-a17)

<a id="p-1c"></a>

#### 1(c) · Protocolo de inspeção

> levantar os mecanismos oficiais de diagnóstico, logs de execução, transcrições de chamadas de ferramentas e comandos de verificação que estruturam um protocolo prático para confirmar diretamente no VS Code 100% das ferramentas ativas

O plano produz um protocolo. A18 exige executar cada comando. A19 exige demonstrar a cobertura. O relatório apresenta o procedimento e remete sua conclusão ao ambiente local. Ver linhas 18, 42–50 do relatório.

**Itens relacionados** · [A01](#r-a01) · [A16](#r-a16) · [A18](#r-a18) · [A19](#r-a19)

### Etapa 2 · Contexto e consumo · A05–A07 e A20–A22

<a id="p-2a"></a>

#### 2(a) · Descoberta e precedência

> hierarquia, precedência e gatilhos de descoberta automática de arquivos de contexto e regras (como AGENTS.md, CLAUDE.md, diretórios .claude/ e .codex/, regras por subdiretório, skills e comandos personalizados)

O relatório compara instruções globais, regras locais e procedimentos sob demanda. A fidelidade às versões instaladas permanece por verificar. Ver linhas 56–66, 257–271 do relatório.

**Itens relacionados** · [A06](#r-a06) · [A21](#r-a21) · [A22](#r-a22)

<a id="p-2b"></a>

#### 2(b) · Gestão do limite da janela

> mecanismos de gerenciamento de limite de contexto, incluindo compactação automática e manual, truncamento de saídas de ferramentas, cache de prompt, delegação a subagentes e carregamento sob demanda

A compactação é detalhada sobretudo para Claude Code. Falta uma explicação equivalente do limite de contexto do Codex e do corte de saídas por ferramenta. Ver linhas 56–74 do relatório.

**Itens relacionados** · [A05](#r-a05) · [A20](#r-a20) · [A22](#r-a22)

<a id="p-2c"></a>

#### 2(c) · Composição do consumo

> decomposição do consumo de tokens por camada (instruções de sistema, definições de ferramentas/MCP, histórico conversacional, leituras de arquivos e raciocínio) e identificação dos principais pontos de desperdício em repositórios locais

O gráfico agrupa custos de uma sessão ilustrativa do Claude Code. Não há decomposição de todas as camadas, como o raciocínio, nem comparação equivalente para o Codex. Ver linhas 76–91 do relatório.

**Itens relacionados** · [A07](#r-a07) · [A22](#r-a22)

### Etapa 3 · Convenção documental · A23–A24.18

<a id="p-3a"></a>

#### 3(a) · Estrutura e redação

> padrões atuais de criação, estrutura modular (índices enxutos e roteamento por demanda), formatação (Markdown estruturado e frontmatter), estilo de escrita prescritivo, organização do conteúdo e limites recomendados de tamanho por arquivo

A matriz distingue práticas atribuídas aos fornecedores e opções propostas pelo autor. O pedido exige tratar essas dimensões. Implementá-las em um repositório seria outra entrega. Ver linhas 97–115 do relatório.

**Itens relacionados** · [A23](#r-a23) · [A24](#r-a24) · [A24.01](#r-a24-01) · [A24.02](#r-a24-02) · [A24.03](#r-a24-03) · [A24.04](#r-a24-04) · [A24.05](#r-a24-05) · [A24.06](#r-a24-06) · [A24.07](#r-a24-07) · [A24.08](#r-a24-08) · [A24.14](#r-a24-14) · [A24.15](#r-a24-15) · [A24.16](#r-a24-16) · [A24.17](#r-a24-17) · [A24.18](#r-a24-18)

<a id="p-3b"></a>

#### 3(b) · Vínculos e identificadores

> práticas de rastreabilidade bidirecional e convenções padronizadas de IDs conectando diretrizes, especificações, código, testes e auditorias

Há uma convenção proposta para identificação e vínculos nos dois sentidos. A existência da regra difere da sua aplicação ao próprio relatório. Ver linhas 110–112 do relatório.

**Itens relacionados** · [A24.01](#r-a24-01) · [A24.10](#r-a24-10) · [A24.11](#r-a24-11) · [A24.12](#r-a24-12)

<a id="p-3c"></a>

#### 3(c) · Técnicas e verificadores

> ecossistema de boas práticas, técnicas contemporâneas, scripts de verificação e linters automatizados (validação estrutural, de estilo, de links e de orçamento de tamanho) aplicáveis a esses arquivos

O texto apresenta técnicas e nomeia verificadores. A24.12 e A24.13 pedem que a convenção trate deles. Não exigem entregar aqui uma suíte de programas. Ver linhas 109, 112–115 do relatório.

**Itens relacionados** · [A24.01](#r-a24-01) · [A24.08](#r-a24-08) · [A24.09](#r-a24-09) · [A24.12](#r-a24-12) · [A24.13](#r-a24-13) · [A24.15](#r-a24-15)

### Etapa 4 · Contêineres de desenvolvimento · A25–A26

<a id="p-4a"></a>

#### 4(a) · Visibilidade por etapa

> técnicas de isolamento de filesystem via devcontainer.json, incluindo montagens seletivas (bind mounts), mascaramento de diretórios com volumes anônimos, montagens somente leitura e escopos de workspace por etapa

Há técnicas descritas e um exemplo fixo de configuração. Falta ligar a troca de arquivos visíveis a uma condição verificável de cada etapa. Ver linhas 125–134, 390–405 do relatório.

**Itens relacionados** · [A23](#r-a23) · [A25](#r-a25) · [A26](#r-a26)

<a id="p-4b"></a>

#### 4(b) · Operação das extensões

> comportamento e limitações das extensões Codex e Claude Code dentro do servidor remoto de Dev Containers, avaliando impacto sobre sandboxing, desempenho e visibilidade controlada de artefatos

O relatório discute compatibilidade e limitações. Não localizei uma avaliação específica do impacto no desempenho, dimensão que o plano acrescentou. Ver linhas 136–140 do relatório.

**Itens relacionados** · [A25](#r-a25) · [A26](#r-a26)

### Etapa 5 · Governança e comandos · A27–A31.13

<a id="p-5a"></a>

#### 5(a) · Permissões

> definição de listas de comandos permitidos (allowlists) que habilitem exclusivamente leitura direcionada de informações necessárias e execução controlada das tarefas de desenvolvimento

A tabela agrupa comandos por finalidade. Não estabelece como decidir, tarefa a tarefa, se um trecho é necessário. Ver linhas 179–187, 411–424, 470–485 do relatório.

**Itens relacionados** · [A23](#r-a23) · [A27](#r-a27) · [A28](#r-a28) · [A29](#r-a29)

<a id="p-5b"></a>

#### 5(b) · Bloqueios e proteção da configuração

> definição de listas de comandos bloqueados (denylists), regras de permissão de filesystem e hooks de pré-execução para impedir leitura de dados irrelevantes, varredura integral do repositório e edição pelo agente de seus próprios arquivos de configuração e governança (hooks, gates, AGENTS.md, CLAUDE.md, arquivos em .git e configurações das extensões)

A matriz prevê controles anteriores à execução. O exemplo de configurações do Claude Code mostra apenas `Stop` entre os eventos automáticos. A cobertura de caminhos também varia entre matriz e exemplos. Ver linhas 195–197, 425–467 do relatório.

**Itens relacionados** · [A23](#r-a23) · [A30](#r-a30) · [A31](#r-a31) · [A31.01](#r-a31-01) · [A31.02](#r-a31-02) · [A31.03](#r-a31-03) · [A31.04](#r-a31-04) · [A31.05](#r-a31-05) · [A31.06](#r-a31-06) · [A31.07](#r-a31-07) · [A31.08](#r-a31-08) · [A31.09](#r-a31-09)

<a id="p-5c"></a>

#### 5(c) · Integridade e comprovação

> controles técnicos contra adulteração de critérios de qualidade (impedir alteração de testes, gates e validadores apenas para forçar aprovação) e mecanismos determinísticos de verificação de evidências para bloquear falsas declarações de conclusão de tarefas

A rotina final procura mudanças em certos caminhos e executa testes unitários. Ela não recebe o relato do agente para compará-lo com as ações registradas. Ver linhas 198–199, 487–509 do relatório.

**Itens relacionados** · [A30](#r-a30) · [A31.10](#r-a31-10) · [A31.11](#r-a31-11) · [A31.12](#r-a31-12) · [A31.13](#r-a31-13)

### Etapa 6 · Contexto Frugal e resultados · A32–A40

<a id="p-6a"></a>

#### 6(a) · Fundamentação das hipóteses

> análise de estudos técnicos e dados comparativos sobre o efeito da Divulgação Progressiva e do contexto mínimo suficiente na redução do consumo de tokens e no ganho de precisão em agentes como Codex e Claude Code

O relatório discute mecanismos e números ilustrativos. O próprio texto ressalva a falta de um estudo comparativo direto identificado pelo autor. As três hipóteses continuam abertas. Ver linhas 18, 76–91, 205–211 do relatório.

**Itens relacionados** · [A32](#r-a32) · [A33](#r-a33) · [A34](#r-a34) · [A35](#r-a35) · [A36](#r-a36)

<a id="p-6b"></a>

#### 6(b) · Experimento e métricas

> estruturação de um fluxo documentado e operacional de leitura em etapas para chamadas de contexto, acompanhado de métricas e protocolo de validação experimental (consumo total de tokens por sessão, taxa de acerto, taxa de regressão e aderência ao escopo) para comprovar redução de tokens sem perda de acurácia

Há fluxo e protocolo. O plano menciona taxa de regressão, que não recebe uma fórmula própria na tabela. Faltam os resultados comparáveis de A39 e A40. Ver linhas 213–251 do relatório.

**Itens relacionados** · [A23](#r-a23) · [A32](#r-a32) · [A33](#r-a33) · [A34](#r-a34) · [A35](#r-a35) · [A36](#r-a36) · [A37](#r-a37) · [A38](#r-a38) · [A39](#r-a39) · [A40](#r-a40)

### Etapa 7 · Alinhamento de instruções · A41–A46

<a id="p-7a"></a>

#### 7(a) · Comparação dos agentes

> levantamento das semelhanças e divergências operacionais entre os dois agentes na interpretação de instruções, escolha de ferramentas de busca/leitura e uso de memória e comandos customizados

A comparação se organiza em busca, leitura e uso de conhecimento. As condições de aplicação variam por agente, versão e modo descrito. Ver linhas 257–265 do relatório.

**Itens relacionados** · [A41](#r-a41) · [A42](#r-a42) · [A43](#r-a43) · [A44](#r-a44) · [A45](#r-a45) · [A46](#r-a46)

<a id="p-7b"></a>

#### 7(b) · Instruções compartilhadas

> definição de padrões de redação e arquitetura de instruções interoperáveis (como alinhar AGENTS.md, CLAUDE.md, ponteiros progressivos e fluxos de aprovação manual) que mantenham conformidade simultânea com ambos os agentes sem duplicação de contexto

Há recomendações comuns e uma arquitetura proposta. Para concluir pela conformidade, cabe confrontar as instruções com o comportamento de cada agente na configuração correspondente. Ver linhas 263–271 do relatório.

**Itens relacionados** · [A41](#r-a41) · [A42](#r-a42) · [A43](#r-a43) · [A44](#r-a44) · [A45](#r-a45) · [A46](#r-a46)

<a id="fontes"></a>

## Localização no relatório

**Fontes da comparação**

- Pedido e plano transcritos na mensagem do usuário. Os enunciados e as alíneas foram preservados nas duas seções anteriores.
- Relatório “Arquitetura, Governança e Contexto Frugal para OpenAI Codex e Anthropic Claude Code no VS Code”, arquivo `Texto colado(20261228-032344).txt`, com 595 linhas. A numeração inclui linhas em branco e se refere a esta cópia. Os identificadores e os nomes das seções permitem recuperar os assuntos se a paginação mudar.

A tabela relaciona as seções aos itens para os quais foram usadas como evidência nesta comparação. Uma seção pode também mencionar outros itens.

| Seção do relatório | Linhas | Itens associados na matriz |
| --- | --- | --- |
| Introdução, ambiente declarado e ressalvas | 3–18 | [A02](#r-a02) · [A03](#r-a03) · [A18](#r-a18) · [A19](#r-a19) · [A34](#r-a34) · [A39](#r-a39) |
| Funcionamento e inventário | 22–40 | [A01](#r-a01) · [A02](#r-a02) · [A03](#r-a03) · [A04](#r-a04) · [A08](#r-a08) · [A09](#r-a09) · [A10](#r-a10) · [A11](#r-a11) · [A12](#r-a12) · [A13](#r-a13) · [A14](#r-a14) · [A15](#r-a15) · [A16](#r-a16) · [A17](#r-a17) |
| Protocolo de validação direta | 42–50 | [A16](#r-a16) · [A18](#r-a18) · [A19](#r-a19) |
| Descoberta, instruções e gestão da janela | 54–74 | [A05](#r-a05) · [A06](#r-a06) · [A10](#r-a10) · [A20](#r-a20) · [A21](#r-a21) · [A22](#r-a22) |
| Consumo ilustrativo de tokens | 76–91 | [A07](#r-a07) · [A34](#r-a34) · [A39](#r-a39) |
| Convenção do ciclo de vida | 95–117 | [A23](#r-a23) · [A24](#r-a24) · [A24.01](#r-a24-01) · [A24.02](#r-a24-02) · [A24.03](#r-a24-03) · [A24.04](#r-a24-04) · [A24.05](#r-a24-05) · [A24.06](#r-a24-06) · [A24.07](#r-a24-07) · [A24.08](#r-a24-08) · [A24.09](#r-a24-09) · [A24.10](#r-a24-10) · [A24.11](#r-a24-11) · [A24.12](#r-a24-12) · [A24.13](#r-a24-13) · [A24.14](#r-a24-14) · [A24.15](#r-a24-15) · [A24.16](#r-a24-16) · [A24.17](#r-a24-17) · [A24.18](#r-a24-18) |
| Isolamento e limitações no ambiente de desenvolvimento | 121–140 | [A23](#r-a23) · [A25](#r-a25) · [A26](#r-a26) |
| Camadas de governança e permissões | 144–177 | Contexto geral da proposta. |
| Comandos permitidos | 179–187 | [A12](#r-a12) · [A27](#r-a27) · [A28](#r-a28) · [A29](#r-a29) |
| Comandos bloqueados e proteção de arquivos | 189–201 | [A30](#r-a30) · [A31](#r-a31) · [A31.01](#r-a31-01) · [A31.02](#r-a31-02) · [A31.03](#r-a31-03) · [A31.04](#r-a31-04) · [A31.05](#r-a31-05) · [A31.06](#r-a31-06) · [A31.07](#r-a31-07) · [A31.08](#r-a31-08) · [A31.09](#r-a31-09) · [A31.10](#r-a31-10) · [A31.11](#r-a31-11) · [A31.12](#r-a31-12) · [A31.13](#r-a31-13) |
| Hipóteses de economia e precisão | 205–211 | [A32](#r-a32) · [A33](#r-a33) · [A34](#r-a34) · [A35](#r-a35) · [A36](#r-a36) |
| Fluxo de leitura em etapas | 213–235 | [A04](#r-a04) · [A23](#r-a23) · [A26](#r-a26) · [A32](#r-a32) · [A33](#r-a33) · [A37](#r-a37) · [A38](#r-a38) |
| Protocolo experimental e métricas | 237–251 | [A31.13](#r-a31-13) · [A34](#r-a34) · [A35](#r-a35) · [A36](#r-a36) · [A39](#r-a39) · [A40](#r-a40) |
| Alinhamento de instruções | 255–271 | [A09](#r-a09) · [A24.15](#r-a24-15) · [A41](#r-a41) · [A42](#r-a42) · [A43](#r-a43) · [A44](#r-a44) · [A45](#r-a45) · [A46](#r-a46) |
| Apêndice A · Enunciados reproduzidos | 275–384 | 77 enunciados usados apenas na conferência de fidelidade. |
| Apêndice B · devcontainer.json | 390–406 | [A25](#r-a25) · [A26](#r-a26) · [A31.03](#r-a31-03) · [A31.04](#r-a31-04) · [A31.05](#r-a31-05) · [A31.06](#r-a31-06) · [A31.07](#r-a31-07) · [A31.08](#r-a31-08) · [A31.10](#r-a31-10) · [A31.11](#r-a31-11) |
| Apêndice B · Configuração do Claude Code | 408–468 | [A27](#r-a27) · [A30](#r-a30) · [A31](#r-a31) · [A31.01](#r-a31-01) · [A31.02](#r-a31-02) · [A31.03](#r-a31-03) · [A31.04](#r-a31-04) · [A31.05](#r-a31-05) · [A31.06](#r-a31-06) · [A31.07](#r-a31-07) · [A31.08](#r-a31-08) · [A31.09](#r-a31-09) · [A31.10](#r-a31-10) · [A31.12](#r-a31-12) |
| Apêndice B · Configuração do Codex | 470–485 | [A27](#r-a27) |
| Apêndice B · Rotina de encerramento | 487–510 | [A31.10](#r-a31-10) · [A31.11](#r-a31-11) · [A31.12](#r-a31-12) · [A31.13](#r-a31-13) |

[Voltar aos critérios de validação](#criterios)
