# Otimização Prospectiva de Consumo de Tokens no OpenAI Codex para VS Code

## Regra-Principal

>Este material deve incorporar integralmente a convenção estabelecida em seu próprio conteúdo.
> Dessa forma, os modelos de Inteligência Artificial aprendem e replicam os padrões estruturais diretamente pelos exemplos apresentados.

Quando o texto define uma diretriz mas desrespeita a própria regra, a tendência da IA é ignorar a instrução escrita e imitar o padrão prático observado.

A adoção desse alinhamento traz os seguintes benefícios:

- **Aprendizado por imitação (*In-Context Learning*):** O modelo de IA concede maior relevância aos padrões concretos do texto do que a orientações abstratas.
- **Minimização de falhas e alucinações:** A convergência entre norma e prática evita que o sistema precise deduzir o formato correto.
- **Padronização em arquiteturas RAG (Bases de Conhecimento):** Ao servir como fonte de consulta, a estrutura do documento é adotada pela IA como matriz para novos conteúdos.

---

## Índice de Seções

- [Otimização Prospectiva de Consumo de Tokens no OpenAI Codex para VS Code](#otimização-prospectiva-de-consumo-de-tokens-no-openai-codex-para-vs-code)
  - [Regra-Principal](#regra-principal)
  - [Índice de Seções](#índice-de-seções)
  - [Glossário Operacional para Medição e Decisão](#glossário-operacional-para-medição-e-decisão)
  - [Definição Inequívoca do Resultado Pretendido e Delimitação do Referencial](#definição-inequívoca-do-resultado-pretendido-e-delimitação-do-referencial)
    - [Declaração formal do resultado pretendido](#declaração-formal-do-resultado-pretendido)
    - [Delimitação explícita do referencial](#delimitação-explícita-do-referencial)
    - [Rastreabilidade multidirecional dos requisitos obrigatórios](#rastreabilidade-multidirecional-dos-requisitos-obrigatórios)
  - [Observabilidade Real e Método de Medição por Superfície](#observabilidade-real-e-método-de-medição-por-superfície)
    - [Mapa de observabilidade por superfície aplicável](#mapa-de-observabilidade-por-superfície-aplicável)
    - [Deficiências declaradas e protocolo de medição em quatro vetores](#deficiências-declaradas-e-protocolo-de-medição-em-quatro-vetores)
    - [Por que modelo, cache e velocidade dominam o consumo real](#por-que-modelo-cache-e-velocidade-dominam-o-consumo-real)
  - [Análise Causal de Componente, Versão, Configuração e Modo de Operação](#análise-causal-de-componente-versão-configuração-e-modo-de-operação)
  - [Mapa Completo e Atômico de Conhecimentos sobre Otimização](#mapa-completo-e-atômico-de-conhecimentos-sobre-otimização)
    - [Unidades de conhecimento atômicas em XML](#unidades-de-conhecimento-atômicas-em-xml)
  - [Matriz Consolidada de Fatores, Riscos e Ações Operacionais](#matriz-consolidada-de-fatores-riscos-e-ações-operacionais)
  - [Procedimento Prospectivo Pré-Ação e Custo Total da Ação](#procedimento-prospectivo-pré-ação-e-custo-total-da-ação)
    - [As 12 verificações obrigatórias antes de cada ação (PRO-PRE-ACAO)](#as-12-verificações-obrigatórias-antes-de-cada-ação-pro-pre-acao)
    - [Contabilidade do consumo total da ação](#contabilidade-do-consumo-total-da-ação)
  - [Suficiência por Ação, Demonstração de Minimização e Viabilidade Econômica do Método](#suficiência-por-ação-demonstração-de-minimização-e-viabilidade-econômica-do-método)
    - [Regra verificável de suficiência por ação (REQ-09)](#regra-verificável-de-suficiência-por-ação-req-09)
    - [Demonstração de minimização: menor consumo demonstrado vs. mínimo absoluto (REQ-10)](#demonstração-de-minimização-menor-consumo-demonstrado-vs-mínimo-absoluto-req-10)
    - [Verificação da viabilidade econômica do próprio método (REQ-12)](#verificação-da-viabilidade-econômica-do-próprio-método-req-12)
  - [Cobertura Progressiva de Todas as Ações Reais do Projeto](#cobertura-progressiva-de-todas-as-ações-reais-do-projeto)
    - [Matriz de tratamento prospectivo para as 12 classes de ações de um projeto](#matriz-de-tratamento-prospectivo-para-as-12-classes-de-ações-de-um-projeto)
  - [Procedimento de Verificação e Validação em Ordem de Menor Custo](#procedimento-de-verificação-e-validação-em-ordem-de-menor-custo)
    - [Protocolos de verificação e testes controlados mínimos (TST-01 a TST-08)](#protocolos-de-verificação-e-testes-controlados-mínimos-tst-01-a-tst-08)
  - [Matriz de Sustentação das Conclusões e Limitações Materiais](#matriz-de-sustentação-das-conclusões-e-limitações-materiais)
    - [Registro explícito de limitações materiais e itens não verificados](#registro-explícito-de-limitações-materiais-e-itens-não-verificados)
  - [Instruções de Aplicação desde a Primeira Ação de um Projeto](#instruções-de-aplicação-desde-a-primeira-ação-de-um-projeto)
    - [Etapa 0 — Levantamento direto do ambiente sem gastar tokens (executar uma única vez)](#etapa-0--levantamento-direto-do-ambiente-sem-gastar-tokens-executar-uma-única-vez)
    - [Etapa 1 — Execução da Primeira Ação real (A₀ = {A₁}) sob tratamento](#etapa-1--execução-da-primeira-ação-real-a--a-sob-tratamento)
    - [Regra de crescimento orgânico dos artefatos de apoio](#regra-de-crescimento-orgânico-dos-artefatos-de-apoio)
    - [Referências citadas](#referências-citadas)

---

> **Conclusão determinante:** No OpenAI Codex autenticado com conta ChatGPT no VS Code (referencial documental e observacional vigente em dezembro de 2026), encurtar o primeiro prompt de forma isolada **não garante economia real** e frequentemente eleva o consumo total ao provocar ambiguidade, erros de escopo e novas rodadas de contexto.

A redução sustentada do consumo da franquia e de créditos depende primariamente de cinco alavancas comprovadas:

1. **Seleção proporcional de modelo e esforço de raciocínio:** na tabela oficial de créditos do Codex, o modelo GPT-6.2 Astra custa 4× mais por token que GPT-6.2 Sol e 80× mais na entrada fresca e na saída que GPT-6 Luna (40× na entrada em cache), enquanto tokens internos de raciocínio pesam como saída, que custa 5× a entrada fresca [1].
2. **Manutenção da velocidade Standard:** evita a cobrança oficial de 2× em créditos no modo Fast e multiplicadores de 2× a 2,5× (Fast) e de 3× a 8× (Ultrafast) relatados em compilações da tabela de preços do Codex [2].
3. **Estabilidade do prefixo para maximizar entrada em cache:** reduz o custo de entrada em até 95% (20× menos) nos modelos GPT-6.2 sem cobrança por gravação de cache no login ChatGPT [2].
4. **Higiene de contexto na thread principal:** aplicada via arquivos `AGENTS.md` enxutos, divulgação progressiva de *skills*, filtragem de ferramentas MCP, truncamento de saídas de ferramentas e delegação de explorações ruidosas a subagentes [9].
5. **Priorização da execução local frente a tarefas em nuvem:** aplicando um portão prospectivo de 12 decisões antes de cada ação para eliminar artefatos desnecessários e retrabalho [14].

Uma limitação material precisa ser reconhecida desde o início para impedir falsa precisão: **na autenticação com conta ChatGPT, a OpenAI não publica a fórmula exata que converte tokens brutos em percentual consumido da franquia incluída** (janela móvel de 5 horas e eventuais limites semanais), divulgando apenas faixas estimadas de mensagens locais [8]. Ainda assim, a contagem granular de tokens (`input_tokens`, `cached_input_tokens`, `output_tokens`, `reasoning_output_tokens`) e *snapshots* reais de percentual consumido (`rate_limits`) ficam observáveis localmente nos arquivos de sessão `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl`, complementados pelos comandos `/status` e `/usage` e por exportação opcional via OpenTelemetry (`[otel]`) [15].

O método operacional estruturado a seguir substitui estimativas opacas por auditoria local, aplica o tratamento desde a primeira ação de um projeto inexistente — sem exigir nenhum artefato prévio sem tratamento — e condiciona qualquer alegação de economia à comparação controlada do **custo total da ação** (incluindo tentativas, correções, compactações e o custo de preparação do próprio método).

**Fontes de destaque da síntese:**

- [Guia de precificação do Codex para equipes: planos, limites e custos de API — Moring AI](https://www.moring.ai/blogs/codex-pricing-for-teams/)
- [Página oficial de precificação do Codex — ChatGPT Learn](https://learn.chatgpt.com/docs/pricing)
- [Documentação de configuração avançada do Codex — ChatGPT Learn](https://learn.chatgpt.com/docs/config-file/config-advanced)
- [Referência de comandos slash do Codex — ChatGPT Learn](https://learn.chatgpt.com/docs/reference/slash-commands)
- [Issue sobre exposição de `reasoning_output_tokens` em `turn.completed.usage` no GitHub](https://github.com/openai/codex/issues/190)

---

## Glossário Operacional para Medição e Decisão

Para que qualquer pessoa — inclusive iniciante em desenvolvimento de software — utilize este método sem confundir grandezas distintas de medição e cobrança, o glossário abaixo define operacionalmente todos os termos relevantes (Entregável `ENT-002`; Requisito `REQ-02`).

| Termo | Explicação simples (para iniciantes) | Definição operacional e distinção rigorosa | Aplicabilidade |
| --- | --- | --- | --- |
| **Token** | Pedaço de texto (palavra curta, parte de palavra ou símbolo) que a IA lê ou escreve. | Unidade discreta de processamento do modelo. Não equivale a "1 palavra" nem a "1 mensagem". | Login ChatGPT e API |
| **Tokens de entrada (`input_tokens`)** | Tudo o que o Codex envia ao modelo para ler antes de responder (pedido, histórico, arquivos e regras). | Soma total de tokens enviados na requisição. Conforme guias técnicos de auditoria dos arquivos locais `rollout-*.jsonl`, `cached_input_tokens` é um **subconjunto** de `input_tokens`; portanto, a entrada fresca (não cacheada) é `input_tokens - cached_input_tokens` [20]. | Login ChatGPT e API |
| **Tokens de entrada em cache (`cached_input_tokens`)** | Parte repetida do início da conversa que o servidor reaproveitou de turnos anteriores, custando muito menos. | Fração do prefixo reaproveitada pelo *Prompt Caching* [7]. Na tabela oficial de créditos do Codex, custa 20× menos que entrada fresca em GPT-6.2 Sol/Astra e GPT-6.1 Sol/Terra (5% do valor) e 10× menos em GPT-6 Luna/Sol/Astra [2]. | Login ChatGPT e API |
| **Tokens de gravação em cache (`cache_write_input_tokens`)** | Custo extra que alguns sistemas cobram apenas para salvar um prefixo na memória rápida. | Volume de tokens gravados em cache estendido (ex.: janelas de 30 min ou 12 h). **Não é cobrado** no Codex autenticado com conta ChatGPT (*Codex does not charge for cache writes*) [2]; possui tarifa própria na API paga [4]. | Cobrança exclusiva na API; campo pode faltar nos logs [2] |
| **Tokens de saída (`output_tokens`)** | Tudo o que o modelo produz como resposta, incluindo código, explicações, chamadas de ferramenta e raciocínio interno. | Total de tokens gerados pelo modelo em um turno. Na tabela oficial de créditos do Codex, cada token de saída custa **5×** um token de entrada fresca e até **100×** um token em cache nos modelos GPT-6.2 [2]. | Login ChatGPT e API |
| **Tokens de raciocínio (`reasoning_output_tokens`)** | O "rascunho mental" invisível que o modelo elabora para planejar antes de responder. | Subconjunto interno dos tokens de saída gerado por modelos de raciocínio [1]. Embora ocultos na saída padrão, **ocupam espaço na janela de contexto e são contabilizados/cobrados como tokens de saída** [1]. | Login ChatGPT e API |
| **Franquia incluída do plano (*included usage*)** | A "cota" de uso já incluída na assinatura mensal do ChatGPT (Plus, Pro, Business etc.). | Cota dinâmica compartilhada entre ChatGPT Work e Codex [14]. Não corresponde a um número fixo de tokens nem de mensagens; varia conforme modelo, tarefa, modo de velocidade e execução local/nuvem [14]. | Exclusivo Login ChatGPT |
| **Limites de uso (*rate limits*)** | Os "freios" temporários da assinatura que impedem gastar além da cota em um intervalo. | Restrições temporais de uso. Em Plus e Business Standard aplicam-se janelas móveis de **5 horas** e podem aplicar-se **limites semanais**; planos Pro e Business Premium atualmente não possuem limite de 5 horas, mas mantêm limites de uso mais amplos e controles contra abuso [8]. | Exclusivo Login ChatGPT (API usa limites próprios de taxa) |
| **Créditos (*ChatGPT credits*)** | Saldo adicional comprado (ou incluído em contrato) que entra em ação quando a franquia do plano se esgota. | Unidade contábil de extensão de uso no ChatGPT/Codex, cobrada por milhão de tokens conforme tabela oficial do modelo e multiplicador de velocidade [2]. O preço unitário em dólar por crédito não é único nem publicado de forma geral, variando conforme plano ou contrato [8]. | Exclusivo Login ChatGPT |
| **Mensagens ou tarefas contabilizadas** | Cada pedido enviado no chat local ou tarefa enviada para rodar em nuvem. | Faixa ilustrativa usada pela OpenAI para dar ordem de grandeza (ex.: estimativa oficial de 17–180 mensagens locais por 5 horas em GPT-6.2 Sol no Plus) [8]. **Não é unidade fixa de cobrança**: uma mensagem com arquivos extensos consome muito mais que uma pergunta curta [8]. | Ilustração de capacidade no Login ChatGPT |
| **Janela de contexto (*context window*)** | O tamanho máximo da "mesa de trabalho" onde cabem conversa, arquivos e respostas ao mesmo tempo. | Limite máximo de tokens ativos em uma única requisição (padrão documentado de 272.000 ou 500.000 tokens no Codex, conforme o modelo) [25]. **Não confundir** com tokens cumulativos de uma sessão com muitas chamadas [18]. | Login ChatGPT e API |
| **Compactação (*compaction*)** | Pedir ao Codex para resumir a conversa longa e liberar espaço na mesa de trabalho. | Substituição do histórico anterior por um resumo (via `/compact` ou gatilhos automáticos no `config.toml`) [13]. Reduz o contexto futuro, mas gasta tokens para resumir e **pode reduzir o reuso do cache** [7]. | Login ChatGPT e API |
| **Poluição e degradação de contexto (*context pollution* / *context rot*)** | Quando a conversa fica cheia de logs e texto velho e a IA passa a se confundir e errar. | Perda de foco e queda de desempenho à medida que saídas intermediárias ruidosas ou detalhes pouco relevantes acumulam na thread principal [9]. | Login ChatGPT e API |
| **Instruções persistentes (`AGENTS.md`)** | Arquivo de regras fixas do projeto que o Codex lê automaticamente antes de começar. | Arquivos descobertos em cascata da pasta global (`~/.codex/`) até a pasta atual do projeto (no máximo 1 por pasta; teto padrão de 32 KiB) [6]. | Codex local (VS Code, CLI, Desktop) |
| **Skills (`.agents/skills`)** | "Receitas" reutilizáveis que o Codex só lê por completo quando realmente precisa usar. | Fluxos empacotados com divulgação progressiva: inicialmente entram apenas nome, descrição e caminho (orçamento configurável até 10.000 tokens); o `SKILL.md` completo só é lido sob ativação [12]. | ChatGPT Work e Codex |
| **MCP (*Model Context Protocol*)** | "Tomadas" padronizadas que ligam o Codex a ferramentas externas (bancos de dados, APIs, apps). | Protocolo de exposição de ferramentas externas. Ferramentas habilitadas injetam definições no contexto e podem retornar cargas volumosas se não filtradas por `enabled_tools` / `disabled_tools` [11]. | Login ChatGPT e API |
| **Subagentes (*subagents*)** | "Ajudantes" temporários que executam buscas ou análises pesadas fora do chat principal e devolvem só o resumo. | Threads especializadas executadas em paralelo ou delegadas, evitando contaminar o chat principal com ruído, mas gerando chamadas de modelo próprias [9]. | ChatGPT Work e Codex local |
| **Custo total da ação (`T(a)`)** | A conta completa de uma tarefa, somando preparação, ferramentas, erros e correções — não só o 1º prompt. | Soma de todos os recursos gastos da concepção à validação aprovada de uma ação, incluindo leitura, ferramentas, compactações, subagentes e retrabalho (`REQ-08`). | Método Operacional |

---

## Definição Inequívoca do Resultado Pretendido e Delimitação do Referencial

Antes de analisar qualquer técnica de redução de tokens, formaliza-se o resultado pretendido (Entregável `ENT-001`; Requisito `REQ-01`) e o referencial técnico sobre o qual a completude é delimitada.

### Declaração formal do resultado pretendido

O resultado pretendido é **estabelecer um sistema de conhecimento atômico, verificável e rastreável, convertido em um procedimento operacional prospectivo**, que permita a qualquer usuário do OpenAI Codex no VS Code (autenticado inicialmente mediante conta ChatGPT) conduzir **100% das ações reais de um projeto de software** — desde a primeira ação, sem exigir nenhum artefato prévio sem tratamento — buscando, para cada ação, o **menor consumo total demonstrado** (em tokens ponderados, consumo de franquia e/ou créditos) que **atinja integralmente o resultado esperado e satisfaça todos os critérios de aceite sem retrabalho causado por omissão de contexto**, assegurando ainda que o custo acumulado de preparação, testes e manutenção do método seja menor que a economia obtida no projeto.

### Delimitação explícita do referencial

A completude deste documento é **relativa ao seguinte referencial explicitamente delimitado**:

1. **Recorte temporal:** Documentação pública oficial da OpenAI (páginas de produto Codex, ChatGPT Work, precificação, configuração `config.toml`, referência de comandos e guias de API) e evidências técnicas verificadas até **dezembro de 2026**.
2. **Superfície primária:** Extensão oficial do Codex para VS Code (`openai.chatgpt`), operada sobre o protocolo compartilhado `codex app-server` e o arquivo `~/.codex/config.toml`, em conjunto com o Codex CLI (`@openai/codex`) no terminal integrado do VS Code para diagnóstico e auditoria local.
3. **Regime de autenticação primário:** Autenticação mediante **conta ChatGPT** (Plus, Pro, Business, Enterprise ou Edu). Toda conclusão ou regra tarifária aplicável **exclusivamente a chave de API paga** (como sobretaxa acima de 272.000 tokens de entrada, cobrança de gravação de cache em 30 min/12 h, adicional regional de residência de dados e faturamento em USD por token) é segregada e marcada explicitamente como `[EXCLUSIVO API]`.
4. **Fronteira do universo de alternativas:** Como atualizações futuras do Codex, novos modelos, ajustes internos da franquia da OpenAI e especificidades do projeto ainda inexistente formam um universo **aberto**, o padrão científico aplicável é **"menor consumo demonstrado"**, reservando-se **"mínimo absoluto"** apenas a subproblemas fechados e controlados (`REQ-10`).

### Rastreabilidade multidirecional dos requisitos obrigatórios

Cada tarefa obrigatória recebe um identificador de requisito (`REQ-01` a `REQ-13`) conectado de ponta a ponta às 22 unidades de conhecimento (`UC-01` a `UC-22`), 22 fatores (`FAT-01` a `FAT-22`), 22 ações operacionais (`AO-01` a `AO-22`), 22 grupos de evidência (`EV-01` a `EV-22`), 8 protocolos de validação (`TST-01` a `TST-08`) e 17 conclusões avaliadas (`CON-01` a `CON-17`):

| ID | Origem | Obrigação operacional | Entregáveis atendidos | Conclusões vinculadas |
| --- | --- | --- | --- | --- |
| `REQ-01` | `TAR-001` | Formalizar o resultado pretendido antes de analisar técnicas de redução. | `ENT-001` | Transversal |
| `REQ-02` | `TAR-002` | Definir operacionalmente e diferenciar tokens, cache, saída/raciocínio, franquia, créditos, limites e mensagens. | `ENT-002`, `ENT-006` | `CON-04`, `CON-05`, `CON-13`, `CON-16`, `CON-17` |
| `REQ-03` | `TAR-003` | Mapear observabilidade real por superfície e declarar deficiências sem precisão fictícia. | `ENT-006`, `ENT-009` | `CON-02`, `CON-17` |
| `REQ-04` | `TAR-004` | Identificar todos os fatores documentados ou observáveis que alteram o consumo. | `ENT-003`, `ENT-004` | `CON-01` a `CON-16` |
| `REQ-05` | `TAR-005` | Decompor cada fator em unidade atômica com exatamente os 10 campos obrigatórios. | `ENT-003`, `ENT-004` | `CON-01` a `CON-16` |
| `REQ-06` | `TAR-006` | Separar causalidade de correlação para componente, versão, configuração e modo de operação. | `ENT-004`, `ENT-009` | `CON-01`, `CON-02`, `CON-03`, `CON-04`, `CON-06`, `CON-07` |
| `REQ-07` | `TAR-007` | Estruturar procedimento prospectivo de 12 decisões antes de cada ação. | `ENT-005`, `ENT-011` | `CON-08`, `CON-09`, `CON-10` |
| `REQ-08` | `TAR-008` | Contabilizar o consumo total da ação, incluindo retrabalho, ferramentas, compactações e subagentes. | `ENT-005`, `ENT-006` | `CON-08`, `CON-12`, `CON-14`, `CON-15` |
| `REQ-09` | `TAR-009` | Estabelecer regra verificável de suficiência por ação. | `ENT-007` | `CON-08`, `CON-17` |
| `REQ-10` | `TAR-010` | Definir método comparativo controlado para menor consumo demonstrado vs. mínimo absoluto. | `ENT-007`, `ENT-010` | `CON-17` |
| `REQ-11` | `TAR-011` | Garantir cobertura progressiva de 100% das ações reais (`A₀ → Aₙ → A_final`) sem circularidade. | `ENT-008`, `ENT-011` | Transversal |
| `REQ-12` | `TAR-012` | Verificar viabilidade líquida global incluindo o custo `B` do próprio método e dos testes. | `ENT-007`, `ENT-010` | Transversal |
| `REQ-13` | `TAR-013` | Validar em ordem de menor custo (documentação → ambiente → histórico existente → teste controlado mínimo). | `ENT-010` | `CON-17` |

---

## Observabilidade Real e Método de Medição por Superfície

Para otimizar o consumo sem produzir precisão fictícia, é indispensável distinguir **o que a plataforma realmente mede**, **o que ela expõe em cada superfície** e **onde permanecem zonas cegas** (Entregável `ENT-006`; Requisitos `REQ-02`, `REQ-03`, `REQ-08`).

### Mapa de observabilidade por superfície aplicável

| Superfície | Como acessar | Métricas realmente observáveis | O que NÃO é observável (deficiências) | Consequência operacional |
| --- | --- | --- | --- | --- |
| **Extensão VS Code (`openai.chatgpt`)** | Composer com `/status`, `/usage` e painel de subagentes [9] | ID do chat, preenchimento atual da janela de contexto, limites de taxa restantes (*rate limits*), status de subagentes ativos e atalho para configurações de uso/cobrança [9]. | Não exibe de forma nativa no composer o detalhamento por turno de `input_tokens`, `cached_input_tokens`, `output_tokens` e `reasoning_output_tokens`, nem a fórmula de conversão de tokens para % da franquia. | Olhar apenas a interface da extensão impede distinguir se um gasto alto veio de perda de cache, raciocínio oculto ou saída extensa. |
| **Codex CLI interativo (no terminal do VS Code)** | Comandos `/status`, `/copy`, `/mcp verbose`, `/subagents`, `/statusline` [9] | ID da sessão, uso da janela de contexto, limites de taxa restantes, indicador de modo Fast no rodapé, servidores/ferramentas MCP ativos e threads de subagentes [9]. | Mesma opacidade sobre a fórmula interna de abatimento da franquia incluída. | Eficiente para conferência instantânea pré/pós-ação, mas insuficiente sozinho para auditar taxa de cache e raciocínio. |
| **Codex CLI não interativo (`codex exec --json`)** | Stream JSON em `stdout` [17] | Em `turn.completed.usage`: `input_tokens`, `cached_input_tokens` e `output_tokens` [17]. | Omite `reasoning_output_tokens` no stream JSON (registrado na issue oficial `#19022`); se executado com `--ephemeral`, não grava arquivo `rollout-*.jsonl` em disco [17]. | Impede separar saída visível de raciocínio oculto via `stdout` e elimina o log local quando `--ephemeral` é ativado. |
| **Registros locais de sessão (`~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl`)** | Leitura direta linha a linha no disco (incluindo `archived_sessions`) [17] | Eventos `token_count` com `last_token_usage` e `total_token_usage` (`input_tokens`, `cached_input_tokens`, `output_tokens`, `reasoning_output_tokens`, `total_tokens` e `cache_write_input_tokens` quando disponível), `model_context_window`, modelo ativo (`turn_context`) e *snapshots* de `rate_limits` (`plan_type`, `primary`/`secondary`, `used_percent`, `window_minutes`, `resets_at`) [17]. | Inexistente para execuções `--ephemeral` ou tarefas exclusivamente remotas sem log local; `cache_write_input_tokens` pode estar ausente em certos modelos; não registra valor faturado em créditos por chamada [17]. | **Melhor fonte gratuita e auditável de medição local.** Requer parsing cuidadoso para não duplicar contagens nem confundir janelas de limite. |
| **Painel Web (*Usage Dashboard*) e Perfil ChatGPT** | Comando `/usage` ou menu *Profile* nas configurações [14] | Limites vigentes do plano, horários de reset, saldo de créditos, métricas agregadas históricas (*lifetime tokens*, *peak tokens*, maior tarefa e atividade de tokens) [14]. | Visão agregada; não isola facilmente o gasto de uma única subação no VS Code sem cruzar timestamps locais. | Fonte de verdade para limites da conta, resets e consumo conjunto do pool (ChatGPT Work + Codex + revisões). |
| **OpenTelemetry (`[otel]` em `config.toml`)** | Bloco `[otel]` opt-in para coletor OTel [15] | Eventos estruturados como `codex.conversation_starts` e `codex.api_request` (tentativa, status/sucesso, duração e erros) [30]. | Requer infraestrutura de coleta (coletor OTel); exporta apenas eventos do módulo OTel local, não substituindo faturamento [38]. | Recomendável apenas em equipes já dotadas de telemetria; dispensável para uso individual inicial pelo custo de implantação (`B`). |

### Deficiências declaradas e protocolo de medição em quatro vetores

Como a OpenAI não publica a equação interna que converte tokens em percentual da franquia incluída (Plus, Pro ou Business), qualquer previsão de "economia exata de X% da cota de 5 horas" sem medição empírica constitui precisão fictícia [14]. Para medir de forma verificável e honesta, o método combina **quatro vetores de medição paralelos** extraídos dos arquivos locais `rollout-*.jsonl` e do comando `/status`:

1. **Vetor 1 — Tokens granulares por chamada (sem dupla contagem):** Em cada arquivo `rollout-*.jsonl` (deduplicando por UUID entre `sessions/` e `archived_sessions/`, conforme boas práticas técnicas da comunidade para parsing desses logs), deve-se somar exclusivamente `payload.info.last_token_usage` de cada evento `token_count` — ou, quando ausente, a diferença entre eventos consecutivos de `total_token_usage` — **nunca somando** `total_token_usage` **diretamente**, pois ele é cumulativo e provoca dupla contagem [17]. Sendo `cached_input_tokens` um subconjunto de `input_tokens`, a entrada fresca de cada chamada é obtida pela equação abaixo [20]:

   ![Fórmula de cálculo dos tokens de entrada fresca a partir de input_tokens e cached_input_tokens — imagem ausente no original][image1]

   O peso do raciocínio oculto dentro da saída é auditado comparando `reasoning_output_tokens` e `output_tokens` [17].

2. **Vetor 2 — Índice de Créditos Equivalentes (`I_cred`):** Para unificar entrada fresca, entrada em cache, saída e multiplicador de velocidade em uma única escala comparável no login ChatGPT — exata quando se operam créditos e usada como **proxy transparente de peso relativo** dentro da franquia incluída — aplica-se a tabela oficial de créditos do ChatGPT Work e Codex [2]:

   ![Fórmula do Índice de Créditos Equivalentes (I_cred) ponderando entrada fresca, entrada em cache, saída e multiplicador de velocidade — imagem ausente no original][image2]

   Nesta equação, ![Símbolo matemático do multiplicador de velocidade — imagem ausente no original][image3] é o multiplicador de velocidade aplicável (1 em Standard; 2 em Fast sobre créditos pela tabela oficial da OpenAI, ou o multiplicador vigente de Ultrafast quando usado) e ![Símbolos matemáticos das taxas oficiais em créditos por milhão de tokens — imagem ausente no original][image4] são as taxas oficiais em créditos por milhão de tokens do modelo na chamada ![Índice matemático da chamada — imagem ausente no original][image5] [2]. Não se inclui parcela de gravação de cache porque o Codex não cobra por *cache writes* no login ChatGPT [2].

3. **Vetor 3 — Delta observado na franquia (`Δ%janela`):** Antes e depois da ação (com a conta livre de uso concorrente no ChatGPT Work ou revisões automáticas no GitHub), registra-se `rate_limits.*.used_percent` nos logs ou via `/status`. Conforme relatos técnicos de auditoria dos *snapshots* locais, deve-se **sempre agrupar pelo campo** `window_minutes` (por exemplo, 300 minutos para a janela de 5 horas versus janela semanal), jamais presumindo que `primary` corresponde automaticamente ao limite semanal [19].

4. **Vetor 4 — Custo API equivalente (`[EXCLUSIVO API]`):** Utilizado somente se alguma etapa migrar para chave de API paga. Substituem-se as taxas em créditos pelos preços oficiais em USD da API, aplicando sobretaxa de contexto longo apenas quando **uma única chamada** exceder 272.000 tokens de entrada (conforme compilações de preços de dezembro de 2026) e contabilizando `cache_write_input_tokens` apenas quando o campo estiver presente na telemetria, sem fabricar valores quando ausente [4].

### Por que modelo, cache e velocidade dominam o consumo real

A estrutura tarifária oficial do Codex e os multiplicadores de velocidade mostram uma assimetria acentuada entre tipos de token e configurações. O painel composto abaixo reúne, em duas escalas separadas, as tarifas oficiais de créditos por milhão de tokens no Codex (login ChatGPT) e os multiplicadores de consumo dos modos de velocidade.

![Painel comparativo em duas escalas exibindo tarifas oficiais de créditos por milhão de tokens no Codex e multiplicadores de consumo dos modos de velocidade — imagem ausente no original][image6]

As consequências práticas dessa tabela são imediatas. Em GPT-6.2 Sol, enviar 100.000 tokens de entrada em cache custa 0,25 crédito (100.000 × 2,5 / 1.000.000) — exatamente o mesmo peso de gerar apenas **1.000 tokens de saída/raciocínio** (1.000 × 250 / 1.000.000) [2]. Portanto, acrescentar algumas dezenas de tokens de entrada para eliminar ambiguidade e acertar na primeira tentativa gera economia muito superior a encurtar o prompt à custa de uma rodada extra de correção.

Da mesma forma, enquanto a documentação oficial da OpenAI confirma a taxa de 2× em créditos para o modo Fast (com isenção promocional para assentos ChatGPT Business até 31/12/2026) e ganhos de geração de até 1,5× em Fast e até 4,5× em Ultrafast nos modelos GPT-6.2 [2], compilações independentes da página de preços de novembro–dezembro de 2026 registram multiplicadores de 2,5× na franquia de modelos anteriores (Fast) e de 6× na franquia dos GPT-6.2 (3× em créditos até 28/02/2027, passando a 6× em 01/03/2027) e 8× em GPT-6.1 Sol e GPT-6 Astra no Ultrafast [3]. Mesmo sem teste adicional, manter Standard (1×) preserva entre metade e quase sete oitavos da cota efetiva sem sacrificar qualidade.

---

## Análise Causal de Componente, Versão, Configuração e Modo de Operação

Em cumprimento ao Requisito `REQ-06`, é essencial distinguir causalidade demonstrada de simples correlação ou variação de ambiente. A tabela abaixo avalia cada dimensão estrutural frente às cinco variáveis exigidas.

| Dimensão analisada | Quantidade bruta de tokens | Consumo da franquia | Consumo de créditos | Qualidade do resultado | Quantidade de tentativas | Diagnóstico causal vs. correlação |
| --- | --- | --- | --- | --- | --- | --- |
| **Componente / superfície** (Extensão VS Code vs. CLI no terminal vs. Desktop vs. Web) | **Indireto / condicional:** Extensão VS Code e CLI compartilham o mesmo motor (`app-server`) e `~/.codex/config.toml` [31]. Diferenças de tokens surgem apenas se a UI anexar arquivos abertos/seleções ou mudar o fluxo de contexto [32]. | **Sem diferença tarifária documentada** entre CLI e extensão em modo local; ambos consomem o mesmo pool compartilhado do ChatGPT Work e Codex [14]. | **Mesma tabela oficial de créditos** por milhão de tokens [2]. | **Sem evidência de alteração intrínseca** pelo cliente; variações refletem apenas o contexto efetivamente enviado [32]. | **Variação de fluxo operacional:** guias práticos relatam diferença de atrito na reaprovação de comandos entre extensão e CLI, e diferenças de visualização de subagentes [9]. | **Diferença de ambiente/ergonomia, não causalidade do binário:** atribuir economia ao CLI só é válido se contexto, modelo e configuração forem idênticos. |
| **Versão** (CLI, extensão VS Code, catálogo de modelos) | **Causal condicional:** versões determinam quais recursos existem (ex.: subagentes habilitados por padrão, chaves de compactação/truncamento, suporte a novos modelos) [9]. | **Causal via catálogo/bugs:** versões desatualizadas podem impedir o uso de modelos mais eficientes [43] ou sofrer bugs como a sobrescrita de `config.toml` removendo blocos MCP no Desktop Windows (issue `#24718`) [44]. | **Causal via catálogo de modelos:** gerações novas podem ter tarifas menores (ex.: GPT-6.2 Astra 200/1.000 vs. GPT-6 Astra 250/1.250 créditos/1M) [2]. | **Causal via modelo e runtime:** atualizações alteram o agente e o conjunto de recursos disponíveis [9]. | **Causal condicional:** bugs de fluxo ou ausência de controles elevam retentativas [44]. | **Causalidade verificável somente fixando modelo e chaves carregadas** após cada atualização. |
| **Configuração** (`config.toml`, `AGENTS.md`, skills, MCP, hooks, auto-review) | **Causal direta:** define o teto fixo injetado por turno (`project_doc_max_bytes`, lista de skills até `skills.max_context_tokens`, ferramentas MCP), truncamento de saída (`tool_output_token_limit`), gatilhos de compactação (`model_auto_compact_token_limit`, `model_post_turn_compact_threshold_percent`), threads (`agents.max_threads`) e chamadas extras de auto-review [6]. | **Causal direta:** mais entrada não cacheada, revisões automáticas extras e mais threads drenam mais franquia [8]. | **Causal direta:** escala linearmente com os tokens faturáveis gerados [2]. | **Causal bidirecional:** regras curtas e precisas aumentam acerto na 1ª tentativa; excesso gera *context rot* e truncamento agressivo demais oculta falhas reais [9]. | **Causal direta:** comandos exatos de build/teste em `AGENTS.md` reduzem erros repetitivos; omissão aumenta retrabalho [6]. | **Causalidade forte e controlável localmente** por inspeção e teste controlado. |
| **Modo de operação: Local vs. Nuvem (*Cloud*)** | **Causal operacional:** tarefas em nuvem operam em sandboxes remotos assíncronos independentes [14]. | **Causal documentada:** a página oficial de preços afirma que *tarefas em nuvem podem consumir mais da franquia do que mensagens locais* [14]. | **Causal condicional:** fluxos remotos mais longos e revisões de PR no GitHub (que segundo análises de preços rodam em GPT-5.3-Codex, listado na tabela oficial a 43,75/350 créditos/1M) ampliam o consumo [2]. | **Sem evidência de superioridade intrínseca:** o ganho da nuvem é isolamento e paralelismo assíncrono, não inteligência adicional do mesmo modelo [32]. | **Depende da clareza prévia:** tarefa vaga enviada à nuvem gera ciclos autônomos desperdiçados antes da revisão humana. | **Causalidade documental sobre franquia**; razão exata de sobrecusto não é publicada. |
| **Modo de operação: Velocidade (Standard, Fast, Ultrafast)** | **Sem evidência de alteração direta no volume de tokens** para o mesmo prompt e modelo. | **Causal direta (multiplicativa):** Fast consome 2× (GPT-6.2) ou 2,5× (modelos anteriores, segundo compilações de preços); Ultrafast consome 6× (GPT-6.2) ou 8× (GPT-6.1 Sol / GPT-6 Astra), segundo essas mesmas compilações [3]. | **Causal direta (multiplicativa):** Fast custa 2× na tabela oficial (com isenção promocional Business até 31/12/2026); Ultrafast é reportado a 3× em GPT-6.2 até 28/02/2027 e 6× a partir de 01/03/2027 [2]. | **Sem evidência documental de ganho de qualidade:** altera velocidade de geração (1,5× a 8×), não acurácia [5]. | **Sem efeito causal na redução de tentativas:** reduz apenas tempo de espera por resposta. | **Causalidade pura sobre franquia e créditos**, independente da contagem bruta de tokens. |

---

## Mapa Completo e Atômico de Conhecimentos sobre Otimização

A anatomia de uma ação no Codex no VS Code evidencia que o texto digitado no prompt é apenas uma fração do consumo real. Antes do primeiro turno, camadas persistentes empilham-se no prefixo; ao longo dos turnos, arquivos anexados, histórico e saídas de ferramentas são reenviados; e na saída, tokens de raciocínio ocultos somam-se à resposta visível.

![Diagrama da anatomia de consumo de tokens em uma ação no OpenAI Codex no VS Code, mostrando camadas persistentes de prefixo, histórico, arquivos, saídas de ferramentas e tokens de raciocínio — imagem ausente no original][image7]

### Unidades de conhecimento atômicas em XML

Em atendimento rigoroso ao Requisito `REQ-05` (`TAR-005`) e ao Entregável `ENT-003`, todos os 19 fatores obrigatórios de `TAR-004` somados a 3 fatores adicionais sustentados pelas fontes — totalizando **22 unidades atômicas** aplicáveis e verificáveis de forma independente — são formalizados no bloco XML abaixo.

Cada `<unidade_conhecimento>` contém **exclusivamente os 10 elementos obrigatórios** (`definicao`, `mecanismo`, `condicao_de_aplicabilidade`, `efeito_esperado`, `efeito_contrario_possivel`, `custo_de_aplicacao`, `risco`, `evidencia`, `limite_da_conclusao`, `acao_operacional_correspondente`), com rastreabilidade multidirecional completa nos atributos da tag raiz (`id`, `fator_id`, `requisito_id`, `acao_id`, `evidencia_id`, `teste_id`, `conclusao_id`). As citações correspondentes a cada código `EV-01` a `EV-22` constam na Matriz Consolidada (`ENT-004`) e na Matriz de Sustentação (`ENT-009`).

```xml
<mapa_conhecimento_codex referencial="OpenAI Codex VS Code / Login ChatGPT / Dezembro 2026" total_unidades="22">

  <unidade_conhecimento id="UC-01" fator_id="FAT-01" requisito_id="REQ-04,REQ-05,REQ-06" acao_id="AO-01" evidencia_id="EV-01" teste_id="TST-01" conclusao_id="CON-01">
    <definicao>Componente ou superfície de execução do Codex utilizada no fluxo de desenvolvimento (extensão oficial openai.chatgpt no VS Code, Codex CLI no terminal integrado, Codex Desktop ou interface web).</definicao>
    <mecanismo>A extensão do VS Code e o CLI compartilham o mesmo protocolo app-server e o arquivo ~/.codex/config.toml, mas diferem na ergonomia de seleção visual de arquivos, exibição de diffs, comandos slash e fluxo de reaprovação de comandos.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável antes da configuração inicial do ambiente e sempre que houver alternância entre sidebar do VS Code, terminal integrado e aplicativo Desktop.</condicao_de_aplicabilidade>
    <efeito_esperado>Padronização de uma configuração única entre extensão e CLI, reduzindo atrito operacional e permitindo diagnóstico imediato via /status.</efeito_esperado>
    <efeito_contrario_possivel>Alternar entre clientes sem disciplina pode fragmentar sessões sob CODEX_HOME ou expor ~/.codex/config.toml a sobrescrita pelo aplicativo Desktop no Windows.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; poucos minutos de inspeção inicial do ambiente.</custo_de_aplicacao>
    <risco>Atribuir diferenças de consumo ao cliente quando a causa real foi anexo implícito de arquivos abertos ou mudança de modelo.</risco>
    <evidencia>EV-01: Documentação oficial do app-server e da extensão IDE da OpenAI; relatos técnicos de compartilhamento de ~/.codex/config.toml e histórico centralizado em CODEX_HOME.</evidencia>
    <limite_da_conclusao>Não existe tarifa diferenciada por cliente local; variações de gasto decorrem apenas do contexto efetivamente enviado e do fluxo de aprovações.</limite_da_conclusao>
    <acao_operacional_correspondente>Fixar a extensão do VS Code como superfície primária com padrões centralizados em ~/.codex/config.toml, usar o CLI no terminal integrado apenas para diagnóstico (/status) e auditoria local, e evitar rodar o Desktop em paralelo quando houver blocos customizados em config.toml.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-02" fator_id="FAT-02" requisito_id="REQ-04,REQ-05,REQ-06" acao_id="AO-02" evidencia_id="EV-02" teste_id="TST-01" conclusao_id="CON-02">
    <definicao>Versão instalada da extensão do VS Code, do Codex CLI e do catálogo de modelos suportados no ambiente local.</definicao>
    <mecanismo>Versões determinam quais chaves de controle de contexto existem (compactação, truncamento de saída, subagentes padrão), quais modelos econômicos podem ser selecionados e quais bugs de configuração ou telemetria estão presentes.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável antes da Ação 1 do projeto e antes de qualquer teste comparativo controlado.</condicao_de_aplicabilidade>
    <efeito_esperado>Acesso às gerações mais eficientes de modelos (como GPT-6.2 Sol) e às chaves de controle em config.toml.</efeito_esperado>
    <efeito_contrario_possivel>Atualizar o cliente no meio de uma comparação A/B quebra o controle experimental; versões específicas podem apresentar regressões de inicialização.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; requer apenas registro das versões instaladas e cópia de segurança de config.toml.</custo_de_aplicacao>
    <risco>Configurar chaves incompatíveis com a build instalada ou sofrer remoção silenciosa de blocos manuais de config.toml por bug de versão.</risco>
    <evidencia>EV-02: Guias oficiais de requisitos mínimos de versão; issue oficial #24718 (sobrescrita de config.toml no Desktop Windows) e issue oficial #19022 (omissão de reasoning_output_tokens no stream --json).</evidencia>
    <limite_da_conclusao>O comportamento exato depende da build instalada localmente e deve ser conferido após cada atualização.</limite_da_conclusao>
    <acao_operacional_correspondente>Registrar a versão da extensão VS Code e do CLI antes da Ação 1, manter backup de ~/.codex/config.toml e congelar atualizações durante execuções comparativas.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-03" fator_id="FAT-03" requisito_id="REQ-04,REQ-05,REQ-06" acao_id="AO-03" evidencia_id="EV-03" teste_id="TST-01" conclusao_id="CON-03">
    <definicao>Configuração persistente carregada via ~/.codex/config.toml (e seções por caminho de projeto) controlando modelo padrão, esforço, compactação, limites de ferramentas, busca web e telemetria.</definicao>
    <mecanismo>Impõe limites automáticos (tool_output_token_limit, project_doc_max_bytes, skills.max_context_tokens, model_auto_compact_token_limit, model_post_turn_compact_threshold_percent, agents.max_threads, web_search) que operam em 100% das sessões sem depender de intervenção manual a cada turno.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável antes da primeira ação do projeto e sempre que um repositório exigir perfil dedicado.</condicao_de_aplicabilidade>
    <efeito_esperado>Prevenção sistêmica de seleção acidental de modelo caro, inundação por saídas de ferramentas e compactação prematura.</efeito_esperado>
    <efeito_contrario_possivel>Tetos excessivamente baixos podem truncar mensagens de erro essenciais ou disparar compactações precoces que invalidam o cache.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens para editar o arquivo; verificação rápida via /status após reiniciar.</custo_de_aplicacao>
    <risco>Editar config.toml sem reiniciar a extensão do VS Code e operar assumindo que as novas restrições já foram carregadas.</risco>
    <evidencia>EV-03: Referência oficial de config.toml da OpenAI (documentando as chaves de modelo, compactação, truncamento de saída, limite de instruções, threads de subagentes e web_search).</evidencia>
    <limite_da_conclusao>Certos campos dependem do provedor (como model_verbosity) e políticas administrativas corporativas podem sobrepor configurações locais.</limite_da_conclusao>
    <acao_operacional_correspondente>Configurar um ~/.codex/config.toml enxuto com modelo padrão proporcional, web_search em cached, limiar alto de compactação pós-turno (ex.: 80%) e controle de saída de ferramentas, reiniciando a extensão e conferindo via /status.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-04" fator_id="FAT-04" requisito_id="REQ-04,REQ-05,REQ-06" acao_id="AO-04" evidencia_id="EV-04" teste_id="TST-02" conclusao_id="CON-04">
    <definicao>Escolha do modelo de linguagem ativo para executar a ação (ex.: GPT-6 Luna, GPT-6.1 Terra, GPT-6.2 Sol, GPT-6.2 Astra).</definicao>
    <mecanismo>As taxas oficiais em créditos por milhão de tokens (entrada / cache / saída) variam drasticamente: GPT-6.2 Astra custa 200 / 10 / 1.000; GPT-6.2 Sol custa 50 / 2,5 / 250 (4× menos); GPT-6.1 Terra custa 25 / 1,25 / 125 (8× menos); GPT-6 Luna custa 2,5 / 0,25 / 12,5 (80× menos em entrada fresca/saída e 40× menos em cache). Na franquia Plus, a estimativa oficial por 5 horas sobe de 6–50 mensagens em Astra para 17–180 em Sol.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável na decisão pré-ação de dimensionamento proporcional para cada tarefa ou fase.</condicao_de_aplicabilidade>
    <efeito_esperado>Redução de 4× a 80× no custo unitário de créditos e ampliação substancial do número de ações por janela de franquia ao reservar Astra para problemas complexos.</efeito_esperado>
    <efeito_contrario_possivel>Usar modelo subdimensionado (como Luna) em depuração complexa ou arquitetura gera falhas e rodadas extras de correção que anulam a economia unitária.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; exige apenas classificar a complexidade real da ação antes do envio.</custo_de_aplicacao>
    <risco>Trocar de modelo no meio de uma sessão longa sem necessidade pode prejudicar a continuidade do cache de prefixo.</risco>
    <evidencia>EV-04: Tabela oficial de créditos do ChatGPT Work e Codex (OpenAI Help), tabela oficial de uso incluído Plus/Business e guia oficial de recomendação de modelos.</evidencia>
    <limite_da_conclusao>O catálogo disponível depende do plano contratado (Free/Go restritos a Luna no desktop; Enterprise exige habilitação por admin; API segue modelos liberados na chave).</limite_da_conclusao>
    <acao_operacional_correspondente>Aplicar escada de escalonamento: usar GPT-6 Luna para tarefas mecânicas e repetitivas, GPT-6.2 Sol como padrão de codificação e revisão cotidiana, e escalar para GPT-6.2 Astra apenas em depuração complexa multisseriço ou após insuficiência comprovada de Sol.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-05" fator_id="FAT-05" requisito_id="REQ-04,REQ-05" acao_id="AO-05" evidencia_id="EV-05" teste_id="TST-03" conclusao_id="CON-05">
    <definicao>Nível de esforço de raciocínio configurado (reasoning_effort, ex.: Light, Medium, High) e volume gerado de tokens internos de raciocínio.</definicao>
    <mecanismo>Modelos de raciocínio produzem tokens internos ocultos para planejar e resolver ambiguidades antes da resposta final; esses tokens ocupam a janela de contexto e são contabilizados como tokens de saída, cuja tarifa é 5× a da entrada fresca.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável antes de cada ação conforme o grau de ambiguidade técnica e profundidade analítica exigida.</condicao_de_aplicabilidade>
    <efeito_esperado>Manter esforço padrão (Light em tarefas fechadas ou Medium em codificação regular) reduz reasoning_output_tokens sem perda de precisão.</efeito_esperado>
    <efeito_contrario_possivel>Esforço baixo demais em problemas com restrições sutis gera soluções incompletas e retrabalho; além disso, em modelos anteriores, variar reasoning_effort no meio da conversa pode reduzir o reaproveitamento do cache.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; configuração direta no seletor ou config.toml.</custo_de_aplicacao>
    <risco>Supor que uma resposta visualmente curta foi econômica quando houve alto consumo oculto de reasoning_output_tokens (invisível no stream --json).</risco>
    <evidencia>EV-05: Guia oficial de raciocínio da OpenAI (cobrança de reasoning tokens como output e raciocínio adaptativo), guia oficial de modelos Codex, guia de diagnóstico de prompt caching e issue oficial #19022.</evidencia>
    <limite_da_conclusao>GPT-6 Astra não aceita esforço none (retorna HTTP 400 na API); o nível ótimo depende da classe de tarefa e deve ser conferido no rollout-*.jsonl.</limite_da_conclusao>
    <acao_operacional_correspondente>Iniciar com esforço padrão (Light para tarefas bem delimitadas, Medium para implementação padrão), elevar somente diante de complexidade real e auditar reasoning_output_tokens no rollout-*.jsonl sempre que o gasto de saída parecer desproporcional.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-06" fator_id="FAT-06" requisito_id="REQ-04,REQ-05,REQ-06" acao_id="AO-06" evidencia_id="EV-06" teste_id="TST-04" conclusao_id="CON-06">
    <definicao>Modo de execução local (máquina do usuário no VS Code) versus execução em nuvem (Codex Cloud via /cloud ou seletor remoto).</definicao>
    <mecanismo>A execução local interage diretamente com o workspace do usuário permitindo interrupção rápida; a execução em nuvem roda tarefas assíncronas em sandboxes remotos conectados ao GitHub e, segundo a documentação oficial, pode consumir mais da franquia do plano do que mensagens locais.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável sempre que a tarefa puder ser realizada localmente no VS Code versus delegada à nuvem (disponível a partir do plano Plus; ausente em sessões por chave de API).</condicao_de_aplicabilidade>
    <efeito_esperado>Priorizar execução local preserva a franquia incluída e permite corrigir desvios de escopo antes que múltiplos ciclos remotos ocorram.</efeito_esperado>
    <efeito_contrario_possivel>Executar localmente tarefas que exigem isolamento completo de ambiente ou paralelismo assíncrono longo pode ocupar a máquina ou poluir o diretório local.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; decisão binária no portão pré-ação.</custo_de_aplicacao>
    <risco>Delegar uma tarefa mal especificada para a nuvem consome parcela expressiva da franquia em um diff descartável.</risco>
    <evidencia>EV-06: Documentação oficial de preços do Codex ("Cloud tasks may use more of your allowance than local messages") e referência oficial de comandos slash da extensão IDE (/cloud).</evidencia>
    <limite_da_conclusao>A OpenAI não publica a razão numérica de sobrecusto entre execução em nuvem e local.</limite_da_conclusao>
    <acao_operacional_correspondente>Usar modo local como padrão no VS Code e restringir Codex Cloud a tarefas assíncronas onde o isolamento remoto seja necessário e os critérios de aceite já estejam completamente fechados.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-07" fator_id="FAT-07" requisito_id="REQ-04,REQ-05,REQ-06" acao_id="AO-07" evidencia_id="EV-07" teste_id="TST-04" conclusao_id="CON-07">
    <definicao>Modo de velocidade de inferência ativo: Standard (1×), Fast ou Ultrafast.</definicao>
    <mecanismo>Modos acelerados aumentam a taxa de geração (Fast ~1,5×; Ultrafast até 4,5× em GPT-6.2 e até 8× em GPT-6 Astra), mas multiplicam o consumo: a tabela oficial fixa Fast em 2× em créditos, e compilações da precificação de dez/2026 registram 2,5× na franquia de modelos anteriores (Fast) e 3× promo a 6×/8× no Ultrafast.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável a todas as sessões com login ChatGPT (Fast disponível no CLI e extensão IDE; Ultrafast em Pro 200/500 e Enterprise/Edu habilitados).</condicao_de_aplicabilidade>
    <efeito_esperado>Permanecer em Standard evita multiplicar o gasto da franquia e de créditos por 2× a 8× sem qualquer perda de qualidade técnica.</efeito_esperado>
    <efeito_contrario_possivel>Maior latência de resposta em segundos durante sessões interativas sob restrição severa de tempo humano.</efeito_contrario_possivel>
    <custo_de_aplicacao>Zero tokens; exige apenas verificar se /fast ou /ultrafast não permaneceu salvo da sessão anterior.</custo_de_aplicacao>
    <risco>Esquecer Fast ativo (o CLI persiste a seleção) e consumir o dobro da cota continuamente; no Ultrafast de GPT-6.2 há também restrição de residência de dados apenas nos EUA.</risco>
    <evidencia>EV-07: Documentação oficial de Speed (Standard/Fast/Ultrafast), Rate Card oficial OpenAI Help (2× créditos em Fast e exceção Business até 31/12/2026) e compilações independentes de precificação de nov–dez/2026.</evidencia>
    <limite_da_conclusao>Até 31/12/2026, assentos ChatGPT Business possuem isenção promocional de Fast à taxa Standard em créditos; multiplicadores ChatGPT não incidem em sessões por chave de API.</limite_da_conclusao>
    <acao_operacional_correspondente>Manter Standard como padrão permanente, verificar o indicador de velocidade antes de sessões longas e somente ativar modo acelerado quando o valor do tempo humano economizado superar o multiplicador de consumo.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-08" fator_id="FAT-08" requisito_id="REQ-04,REQ-05,REQ-07,REQ-08" acao_id="AO-08" evidencia_id="EV-08" teste_id="TST-05" conclusao_id="CON-08">
    <definicao>Clareza, delimitação de escopo, explicitação de critérios de aceite e restrição de formato de saída no prompt enviado ao Codex.</definicao>
    <mecanismo>Prompts ambíguos induzem o agente a ler arquivos irrelevantes, gerar raciocínio especulativo extenso e produzir respostas longas (saída custa 5× entrada fresca) ou incorretas (exigindo rodadas de correção).</mecanismo>
    <condicao_de_aplicabilidade>Aplicável antes do envio de 100% das ações no composer do VS Code.</condicao_de_aplicabilidade>
    <efeito_esperado>Maior taxa de acerto na primeira tentativa e redução direta de output_tokens e chamadas exploratórias.</efeito_esperado>
    <efeito_contrario_possivel>Comprimir o prompt omitindo restrições ou critérios de aceite induz erros e retrabalho, elevando o consumo total da ação.</efeito_contrario_possivel>
    <custo_de_aplicacao>Acréscimo pequeno de dezenas de tokens de entrada (baixo custo unitário) e breve estruturação prévia fora do modelo.</custo_de_aplicacao>
    <risco>Confundir "prompt mais curto" com "menor consumo total", sacrificando clareza indispensável.</risco>
    <evidencia>EV-08: Assimetria oficial de custo saída/entrada (5×), guia oficial de modelos de raciocínio (recuperação de ambiguidade gera tokens extras) e princípio de contabilidade do custo total da ação.</evidencia>
    <limite_da_conclusao>O ganho líquido depende da qualidade dos critérios de aceite e deve ser demonstrado comparando o custo total da ação, nunca o tamanho do 1º prompt.</limite_da_conclusao>
    <acao_operacional_correspondente>Redigir todo prompt em 4 blocos objetivos: Objetivo verificável + Escopo/Arquivos exatos + Restrições invioláveis + Formato mínimo de saída (ex.: "aplique o patch e responda em até 5 linhas com o resultado do teste").</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-09" fator_id="FAT-09" requisito_id="REQ-04,REQ-05,REQ-07" acao_id="AO-09" evidencia_id="EV-09" teste_id="TST-05" conclusao_id="CON-09">
    <definicao>Arquivos abertos, seleções de código e menções (@arquivo ou /mention) fornecidos diretamente ao Codex no VS Code.</definicao>
    <mecanismo>Na extensão do VS Code, arquivos abertos e seleções podem ser trazidos ao prompt, e menções @ levam o Codex a ler os arquivos referenciados integralmente, mantendo esse volume no histórico dos turnos seguintes.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável a toda ação que envolva leitura, edição ou revisão de arquivos do repositório.</condicao_de_aplicabilidade>
    <efeito_esperado>Selecionar apenas os trechos ou arquivos mínimos evita injetar arquivos extensos inteiros e simultaneamente dispensa buscas cegas em múltiplos turnos.</efeito_esperado>
    <efeito_contrario_possivel>Omitir um arquivo de interface ou tipo realmente necessário provoca erro de contrato ou leituras adicionais posteriores.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; exige seleção deliberada do trecho mínimo no editor antes do envio.</custo_de_aplicacao>
    <risco>Anexar abas irrelevantes abertas por acaso ou mencionar via @ arquivos extensos quando apenas uma função isolada é pertinente.</risco>
    <evidencia>EV-09: Documentação oficial da extensão IDE ("Bring open files and selections into the prompt") e guias práticos sobre menções @ lendo arquivos referenciados na íntegra.</evidencia>
    <limite_da_conclusao>A extensão não exibe previamente o peso em tokens de cada anexo na interface; o impacto real deve ser conferido via /status ou rollout-*.jsonl.</limite_da_conclusao>
    <acao_operacional_correspondente>Priorizar seleções específicas ou indicação de caminho e intervalo de linhas em arquivos longos; remover anexos que não contribuem diretamente para os critérios de aceite da ação.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-10" fator_id="FAT-10" requisito_id="REQ-04,REQ-05,REQ-07" acao_id="AO-10" evidencia_id="EV-10" teste_id="TST-06" conclusao_id="CON-10">
    <definicao>Acúmulo de histórico de conversa em múltiplos turnos na mesma thread e gestão de fronteira entre continuar e iniciar nova sessão (/new).</definicao>
    <mecanismo>Cada novo turno reenvia o histórico acumulado da thread; embora o prefixo estável receba desconto de cache, o volume acumulado continua consumindo cota, aproxima o limite da janela e induz context pollution e context rot quando assuntos distintos se misturam.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável na transição entre ações do projeto e após sequências longas de depuração.</condicao_de_aplicabilidade>
    <efeito_esperado>Abrir /new ao mudar para tarefa independente elimina ruído obsoleto; manter a mesma thread em subtarefas fortemente acopladas sobre os mesmos arquivos maximiza o reaproveitamento do cache.</efeito_esperado>
    <efeito_contrario_possivel>Abrir /new no meio de uma tarefa acoplada força o Codex a reler os mesmos arquivos como entrada fresca (até 20× mais cara que entrada em cache).</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens para iniciar /new; exige apenas transferir um resumo verificado mínimo quando houver dependência.</custo_de_aplicacao>
    <risco>Conduzir o projeto inteiro em uma única conversa gigante, pagando repetidamente por dezenas de turnos obsoletos e degradando a precisão.</risco>
    <evidencia>EV-10: Documentação oficial de subagentes (context pollution e context rot), referência de comandos slash (/new, /compact, /status) e guia de prompt caching.</evidencia>
    <limite_da_conclusao>O ponto de equilíbrio entre continuar com cache e abrir /new depende da proporção de contexto ainda útil na thread para o próximo turno.</limite_da_conclusao>
    <acao_operacional_correspondente>Manter a mesma thread apenas para turnos fortemente acoplados ao mesmo conjunto de arquivos; executar /new ao mudar de módulo, requisito ou após encerrar depuração ruidosa, levando somente a evidência mínima verificada.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-11" fator_id="FAT-11" requisito_id="REQ-04,REQ-05" acao_id="AO-11" evidencia_id="EV-11" teste_id="TST-01" conclusao_id="CON-11">
    <definicao>Instruções persistentes em arquivos AGENTS.md e AGENTS.override.md (escopo global ~/.codex/ e diretórios do repositório).</definicao>
    <mecanismo>Antes de iniciar o trabalho, o Codex lê e concatena até um arquivo por diretório da raiz até a pasta atual, respeitando o teto padrão de 32 KiB (project_doc_max_bytes). Esse bloco integra o prefixo de todas as sessões: é estável para cache, mas se ficar extenso gera custo fixo de entrada fresca em toda nova thread e dilui a atenção do modelo.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável desde a inicialização do repositório e quando surgirem convenções realmente recorrentes.</condicao_de_aplicabilidade>
    <efeito_esperado>Um AGENTS.md enxuto com comandos reais de build/teste e restrições críticas reduz tentativas erradas recorrentes em todas as sessões futuras.</efeito_esperado>
    <efeito_contrario_possivel>Transformar AGENTS.md em documentação geral do projeto desperdiça tokens em ações que não precisam daquele texto.</efeito_contrario_possivel>
    <custo_de_aplicacao>Baixo esforço editorial único; zero custo antecipado se só for criado quando a recorrência se confirmar.</custo_de_aplicacao>
    <risco>Sobreposição não percebida entre ~/.codex/AGENTS.md global e regras locais, ou truncamento silencioso acima de 32 KiB.</risco>
    <evidencia>EV-11: Documentação oficial de AGENTS.md (ordem de precedência, concatenação, limite padrão de 32 KiB, orientação explícita "Keep it small" e overrides em subdiretórios).</evidencia>
    <limite_da_conclusao>Somente regras aplicáveis à grande maioria das ações de um diretório justificam estar em AGENTS.md; fluxos eventuais pertencem a Skills.</limite_da_conclusao>
    <acao_operacional_correspondente>Não criar AGENTS.md extenso antes da Ação 1; iniciar vazio e incluir apenas comandos de teste e normas comprovadamente recorrentes (mantendo-o conciso e alocando regras específicas em subpastas).</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-12" fator_id="FAT-12" requisito_id="REQ-04,REQ-05" acao_id="AO-12" evidencia_id="EV-12" teste_id="TST-06" conclusao_id="CON-12">
    <definicao>Ferramentas invocadas pelo agente durante a execução (comandos shell, leitura/busca no repositório e busca web em modo cached vs. live).</definicao>
    <mecanismo>Cada chamada de ferramenta dispara um novo ciclo do modelo reenviando todo o histórico mais o resultado retornado. Além disso, web_search usa por padrão um índice em cache mantido pela OpenAI (web_search = "cached"), evitando buscas ao vivo e reduzindo exposição a prompt injection.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável a qualquer ação que execute comandos locais, buscas em código ou consultas web.</condicao_de_aplicabilidade>
    <efeito_esperado>Substituir múltiplas chamadas exploratórias fragmentadas por um comando direcionado ou teste focado reduz drasticamente o número de ciclos de reenvio.</efeito_esperado>
    <efeito_contrario_possivel>Suprimir verificações essenciais (como deixar de rodar o teste unitário afetado) adia a detecção do defeito para correção posterior mais cara.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; exige informar o comando pontual de teste/busca no prompt ou em AGENTS.md.</custo_de_aplicacao>
    <risco>Permitir busca web ao vivo sem necessidade ou loops sucessivos de comandos sem teto de interrupção.</risco>
    <evidencia>EV-12: Referência oficial de config.toml (web_search = "cached" por padrão) e arquitetura de turnos/ferramentas onde cada ciclo reenvia o contexto acumulado.</evidencia>
    <limite_da_conclusao>A economia obtida ao evitar uma chamada extra de ferramenta cresce proporcionalmente ao tamanho do contexto já acumulado na thread.</limite_da_conclusao>
    <acao_operacional_correspondente>Manter web_search em "cached" (ou desligado quando não houver pesquisa externa), indicar sempre o comando exato de teste pontual e interromper loops exploratórios redundantes.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-13" fator_id="FAT-13" requisito_id="REQ-04,REQ-05" acao_id="AO-13" evidencia_id="EV-13" teste_id="TST-06" conclusao_id="CON-13">
    <definicao>Volume de saída produzido por ferramentas (logs de compilação, testes, stack traces extensos, listagens) e controle via tool_output_token_limit.</definicao>
    <mecanismo>Todo texto retornado por uma ferramenta entra como entrada no turno seguinte e permanece no histórico até compactação ou /new. A chave tool_output_token_limit trunca o retorno antes de devolvê-lo ao modelo.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável em toda ação que execute testes, linters, builds, consultas ou scripts no terminal.</condicao_de_aplicabilidade>
    <efeito_esperado>Filtrar saídas no comando (flags silenciosas, apenas falhas ou últimas linhas) combinado com tool_output_token_limit impede que um único log gigante sature a janela de contexto.</efeito_esperado>
    <efeito_contrario_possivel>Truncamento cego pode cortar a causa-raiz no final de um stack trace, obrigando o modelo a repetir o comando.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; configuração única em config.toml e uso de flags concisas nos comandos.</custo_de_aplicacao>
    <risco>Executar suítes completas ou instaladores verbosos sem filtro, despejando dezenas de milhares de tokens inúteis no histórico.</risco>
    <evidencia>EV-13: Referência oficial de config.toml (chave tool_output_token_limit) e documentação oficial sobre poluição de contexto por saídas intermediárias ruidosas.</evidencia>
    <limite_da_conclusao>O valor padrão exato quando tool_output_token_limit é omitido depende do catálogo/versão do modelo; o valor ideal deve ser calibrado conforme os logs reais do projeto.</limite_da_conclusao>
    <acao_operacional_correspondente>Instruir o Codex a executar comandos com saída resumida/filtrada (exibindo apenas falhas), configurar tool_output_token_limit de forma proporcional aos logs do projeto e redirecionar saídas massivas para arquivo temporário lido sob demanda.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-14" fator_id="FAT-14" requisito_id="REQ-04,REQ-05" acao_id="AO-14" evidencia_id="EV-14" teste_id="TST-06" conclusao_id="CON-11">
    <definicao>Recuperação estruturada de fluxos e conhecimento prévio por meio de Skills (divulgação progressiva) e Memories locais.</definicao>
    <mecanismo>Skills carregam inicialmente apenas nome, descrição e caminho (dentro do orçamento skills.max_context_tokens de até 10.000 tokens), lendo o SKILL.md completo somente quando a skill é selecionada. Memories locais preservam aprendizados locais separadamente da memória web do ChatGPT.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável quando fluxos multi-etapas se repetem no projeto ou quando há reaproveitamento de aprendizado entre sessões.</condicao_de_aplicabilidade>
    <efeito_esperado>Transferir procedimentos eventuais de AGENTS.md para Skills evita pagá-los em todas as sessões, enquanto o controle de skills.max_context_tokens limita o catálogo inicial.</efeito_esperado>
    <efeito_contrario_possivel>Descrições imprecisas provocam ativação implícita indevida (carregando SKILL.md inteiro sem necessidade) ou omissão quando a skill era necessária.</efeito_contrario_possivel>
    <custo_de_aplicacao>Baixo esforço de redação, justificável apenas após recorrência real verificada.</custo_de_aplicacao>
    <risco>Instalar excesso de skills/plugins infla a lista inicial ou gera descarte de skills relevantes; confiar em memória implícita para regras obrigatórias causa inconsistência.</risco>
    <evidencia>EV-14: Documentação oficial de Skills (divulgação progressiva, skills.max_context_tokens até 10.000, escopos repo/user/admin/system) e documentação oficial de Memories.</evidencia>
    <limite_da_conclusao>O teto skills.max_context_tokens limita apenas o índice inicial; ao ativar uma skill, o arquivo SKILL.md inteiro é carregado.</limite_da_conclusao>
    <acao_operacional_correspondente>Criar skills apenas após recorrência comprovada (regra prática: a partir da 3ª repetição), escrever descrições explícitas de quando acionar e não acionar, preferir invocação explícita ($skill) em tarefas críticas e manter normas obrigatórias em AGENTS.md.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-15" fator_id="FAT-15" requisito_id="REQ-04,REQ-05" acao_id="AO-15" evidencia_id="EV-15" teste_id="TST-07" conclusao_id="CON-13">
    <definicao>Prompt Caching (reaproveitamento de prefixo de entrada idêntico entre turnos consecutivos).</definicao>
    <mecanismo>Quando o início do prompt (instruções de sistema, AGENTS.md, esquemas de ferramentas e histórico prévio) permanece inalterado, os tokens repetidos são contabilizados como cached_input_tokens, com desconto oficial de 95% (20× menos) nos modelos GPT-6.2 Sol/Astra e GPT-6.1 Sol/Terra e sem taxa de gravação de cache no login ChatGPT.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável a qualquer sessão com 2 ou mais turnos dentro da janela de retenção do cache.</condicao_de_aplicabilidade>
    <efeito_esperado>Redução expressiva do custo de entrada em sessões iterativas acopladas (ex.: em um cenário ilustrativo de 85% de acerto de cache, a maior parte da entrada pesa 1/20 da tarifa cheia).</efeito_esperado>
    <efeito_contrario_possivel>Insistir em manter uma thread já poluída apenas para preservar o cache pode gerar erros por context rot que custam mais caro que recomeçar limpo.</efeito_contrario_possivel>
    <custo_de_aplicacao>Zero tokens; exige disciplina operacional de manter o prefixo estável durante sequências acopladas.</custo_de_aplicacao>
    <risco>Alterar AGENTS.md, ativar/desativar MCPs ou compactar no meio de uma sequência curta quebra o prefixo e força cobrança como entrada fresca.</risco>
    <evidencia>EV-15: Guias oficiais de Prompt Caching e diagnóstico ("Keep the prefix unchanged"), Rate Card oficial de créditos (cached = 5% em GPT-6.2 e sem taxa de cache-write) e nota técnica de Responses API GPT-6.2.</evidencia>
    <limite_da_conclusao>Taxas de gravação de cache (30m/12h) incidem apenas na API paga; a taxa real de acerto local varia conforme o intervalo entre turnos e deve ser auditada no rollout-*.jsonl.</limite_da_conclusao>
    <acao_operacional_correspondente>Congelar AGENTS.md, ferramentas MCP e modelo durante sequências de turnos acoplados, aplicar ajustes de configuração apenas entre sessões e auditar cached_input_tokens / input_tokens após sessões longas.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-16" fator_id="FAT-16" requisito_id="REQ-04,REQ-05" acao_id="AO-16" evidencia_id="EV-16" teste_id="TST-07" conclusao_id="CON-13">
    <definicao>Compactação manual (/compact) ou automática (model_auto_compact_token_limit e model_post_turn_compact_threshold_percent) do histórico da conversa.</definicao>
    <mecanismo>Substitui o histórico extenso por um resumo para liberar espaço na janela (exemplo oficial em config-sample: 80% da janela utilizável). Entretanto, a sumarização consome tokens próprios e altera o prefixo anterior, podendo reduzir o reuso de prompt caching nos turnos imediatos.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável somente em tarefas longas e indivisíveis que precisam prosseguir na mesma thread sem estourar a janela de contexto.</condicao_de_aplicabilidade>
    <efeito_esperado>Previne estouro da janela e contém o crescimento da entrada em jornadas longas e contínuas.</efeito_esperado>
    <efeito_contrario_possivel>Compactar cedo demais ou quando restam apenas 1–2 turnos quebra o cache de prefixo e pode descartar detalhes críticos (nomes exatos de símbolos ou restrições), provocando retrabalho.</efeito_contrario_possivel>
    <custo_de_aplicacao>Tokens da chamada de sumarização somados à perda temporária de cache no turno seguinte.</custo_de_aplicacao>
    <risco>Usar /compact no lugar de /new ao mudar de assunto, carregando um resumo inútil para a nova tarefa.</risco>
    <evidencia>EV-16: Guia oficial de Prompt Caching ("Compaction can reduce cache reuse"), referência oficial de config.toml e config-sample (exemplo 80%) e documentação de /compact.</evidencia>
    <limite_da_conclusao>O ganho líquido depende de quantos turnos ainda serão executados após a compactação; em tarefas próximas do fim, compactar tende a elevar o custo total.</limite_da_conclusao>
    <acao_operacional_correspondente>Usar /new entre ações independentes; reservar /compact apenas para tarefas indivisíveis longas que ainda terão vários turnos e manter o gatilho automático em patamar alto (ex.: 80%).</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-17" fator_id="FAT-17" requisito_id="REQ-04,REQ-05" acao_id="AO-17" evidencia_id="EV-17" teste_id="TST-01" conclusao_id="CON-11">
    <definicao>Servidores MCP (Model Context Protocol), plugins instalados e filtragem seletiva de ferramentas (enabled_tools e disabled_tools).</definicao>
    <mecanismo>Cada servidor MCP ou plugin ativo expõe definições de ferramentas no contexto (e plugins podem incluir hooks de ciclo de vida). As chaves enabled_tools e disabled_tools (lista de negação aplicada após enabled_tools) limitam exatamente quais ferramentas entram no contexto do agente.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável sempre que houver servidores MCP ou plugins configurados em ~/.codex/config.toml ou no workspace.</condicao_de_aplicabilidade>
    <efeito_esperado>Manter zero MCPs ociosos e restringir ferramentas via enabled_tools/disabled_tools elimina peso fixo desnecessário em todas as sessões e reduz risco de chamadas externas acidentais.</efeito_esperado>
    <efeito_contrario_possivel>Desabilitar uma ferramenta MCP realmente útil para consultas estruturadas pode exigir cópia manual mais lenta ou sujeita a erro.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; auditoria rápida via /mcp verbose.</custo_de_aplicacao>
    <risco>Deixar servidores MCP ligados "por precaução" pagando seus esquemas em 100% das tarefas locais; no Windows Desktop, bug documentado (#24718) pode sobrescrever blocos MCP manuais em config.toml.</risco>
    <evidencia>EV-17: Documentação oficial de MCP e plugins, referência oficial de config.toml (enabled_tools, disabled_tools), comando /mcp verbose e issue oficial #24718.</evidencia>
    <limite_da_conclusao>O consumo exato em tokens depende do número e do tamanho dos esquemas expostos por cada servidor específico.</limite_da_conclusao>
    <acao_operacional_correspondente>Iniciar o projeto com zero MCPs habilitados, conectar um servidor apenas quando sua necessidade para uma ação concreta for demonstrada, restringir suas funções via enabled_tools e auditar com /mcp verbose.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-18" fator_id="FAT-18" requisito_id="REQ-04,REQ-05" acao_id="AO-18" evidencia_id="EV-18" teste_id="TST-06" conclusao_id="CON-14">
    <definicao>Agentes auxiliares: subagentes delegados (threads paralelas customizáveis), modo Ultra e limite agents.max_threads.</definicao>
    <mecanismo>Subagentes executam explorações, testes ou análise de logs extensos fora da thread principal e devolvem apenas resumos destilados, combatendo context pollution e context rot. Contudo, cada subagente abre seu próprio ciclo de chamadas com contexto e saída próprios (o modo Ultra dispara subagentes para acelerar trabalhos complexos).</mecanismo>
    <condicao_de_aplicabilidade>Aplicável a explorações amplas, análise de logs massivos ou documentos extensos paralelizáveis; contraindicado em tarefas pequenas e pontuais.</condicao_de_aplicabilidade>
    <efeito_esperado>Em tarefas ruidosas, evita contaminar a thread principal (reduzindo tokens reenviados nos turnos futuros e evitando erros por context rot), podendo delegar a busca a subagentes com modelo econômico.</efeito_esperado>
    <efeito_contrario_possivel>Acionar subagentes ou modo Ultra em tarefas simples multiplica o consumo total de tokens (custo fixo de múltiplos contextos mais síntese) sem ganho líquido.</efeito_contrario_possivel>
    <custo_de_aplicacao>Custo adicional de inicialização do contexto de cada subagente mais tokens do resumo retornado.</custo_de_aplicacao>
    <risco>Deixar múltiplos subagentes ativos consumindo a franquia de 5 horas sem monitoramento (inspecionável via /subagents ou painel acima do composer).</risco>
    <evidencia>EV-18: Documentação oficial de Subagents (isolamento de ruído, context pollution/rot, /subagents, configuração customizada por subagente), guia de modo Ultra e chave agents.max_threads em config.toml.</evidencia>
    <limite_da_conclusao>Não há benchmark oficial determinando o limiar exato em tokens no qual subagentes passam a economizar; a economia líquida só ocorre quando o ruído evitado na thread principal supera o custo do subagente.</limite_da_conclusao>
    <acao_operacional_correspondente>Não usar modo Ultra nem subagentes em tarefas simples; delegar explicitamente a subagentes (preferencialmente configurados com modelo econômico) apenas explorações volumosas ou análise de logs extensos, exigindo resumo estruturado curto e limitando agents.max_threads.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-19" fator_id="FAT-19" requisito_id="REQ-04,REQ-05,REQ-08" acao_id="AO-19" evidencia_id="EV-19" teste_id="TST-05" conclusao_id="CON-08">
    <definicao>Tentativas malsucedidas, erros de especificação, correções em cadeia, bloqueios de sandbox e comportamento de follow-up (steer vs. wait).</definicao>
    <mecanismo>Cada tentativa frustrada soma integralmente novos tokens de entrada, raciocínio e saída ao custo total da ação e incorpora o rastro do erro ao histórico, encarecendo os turnos seguintes. O comportamento de follow-up em modo steer permite redirecionar uma execução em andamento antes que ela conclua um turno inteiro na direção errada.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável a 100% das ações durante execução e depuração.</condicao_de_aplicabilidade>
    <efeito_esperado>Interromper desvios rapidamente e impedir loops cegos de correção evita multiplicação de 2× a 10× no consumo total da ação.</efeito_esperado>
    <efeito_contrario_possivel>Interromper prematuramente uma execução que estava convergindo desperdiça os tokens parciais já gerados naquele turno.</efeito_contrario_possivel>
    <custo_de_aplicacao>Zero tokens extras; exige acompanhamento ativo e regra de parada definida antes de enviar.</custo_de_aplicacao>
    <risco>Entrar em espiral de "tente de novo" por vários turnos dentro de uma thread já degradada pelo histórico de falhas.</risco>
    <evidencia>EV-19: Documentação oficial de configurações de follow-up (steer vs. wait), política de sandbox/aprovações (falhas fecham e bloqueiam execução exigindo reaprovação) e definição do custo total da ação.</evidencia>
    <limite_da_conclusao>Nenhuma micro-otimização de prompt compensa retrabalho recorrente; o limite de 2 tentativas corretivas é uma regra prática do método calibrável por projeto.</limite_da_conclusao>
    <acao_operacional_correspondente>Adotar condição de parada de no máximo 2 tentativas corretivas na mesma thread; se falhar na 2ª tentativa, parar, diagnosticar fora do modelo o contexto ausente e reiniciar limpo em /new; usar follow-up em modo steer durante acompanhamento ativo.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-20" fator_id="FAT-20" requisito_id="REQ-04,REQ-05" acao_id="AO-20" evidencia_id="EV-20" teste_id="TST-08" conclusao_id="CON-15">
    <definicao>Pool compartilhado de franquia, limites e créditos entre ChatGPT Work, Codex (VS Code/CLI/Cloud), revisões automáticas de PR no GitHub e construção/edição de Sites.</definicao>
    <mecanismo>ChatGPT Work e Codex compartilham a mesma franquia incluída, limites de uso e saldo de créditos. Sessões no ChatGPT Work, revisões no GitHub (@Codex ou automáticas) e criação/edição de Sites abatem a mesma cota utilizada no VS Code.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável a qualquer conta ChatGPT que utilize Work, integrações GitHub ou Sites em paralelo ao Codex no VS Code.</condicao_de_aplicabilidade>
    <efeito_esperado>Isolar uso paralelo evita atribuir falsamente ao VS Code quedas da franquia e previne esgotamento inesperado da janela de 5 horas.</efeito_esperado>
    <efeito_contrario_possivel>Desativar revisões automáticas de PR sem processo alternativo pode transferir esforço de revisão para o editor local.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; conferência periódica em /usage e nas configurações do GitHub.</custo_de_aplicacao>
    <risco>Executar um teste controlado no VS Code enquanto revisões automáticas ou chats pesados no Work drenam o mesmo pool, invalidando a medição de franquia.</risco>
    <evidencia>EV-20: Documentação oficial de Pricing, What's New e Sites ("ChatGPT Work and Codex share pricing, credits, and usage limits"; edição de Sites e revisões GitHub contam para o uso do Codex).</evidencia>
    <limite_da_conclusao>Aplicável exclusivamente ao login ChatGPT; sessões por chave de API são faturadas separadamente e não compartilham o pool da assinatura.</limite_da_conclusao>
    <acao_operacional_correspondente>Isolar medições controladas no VS Code sem uso concorrente no ChatGPT Work ou revisões automáticas ativas; preferir revisão de PR sob demanda (@Codex) em vez de automática em todo commit quando a franquia for restrita.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-21" fator_id="FAT-21" requisito_id="REQ-04,REQ-05" acao_id="AO-21" evidencia_id="EV-21" teste_id="TST-08" conclusao_id="CON-15">
    <definicao>Revisão automática interna (auto-review) e hooks de ciclo de vida sem limite estrito de saída.</definicao>
    <mecanismo>O auto-review dispara chamadas extras de modelo que se somam ao consumo do Codex. Hooks configurados com limite 0 e sem teto próprio de saída podem retornar texto suficiente para preencher toda a janela de contexto em uma única execução.</mecanismo>
    <condicao_de_aplicabilidade>Aplicável sempre que auto-review de política/segurança ou hooks customizados/de plugins estiverem ativos.</condicao_de_aplicabilidade>
    <efeito_esperado>Impor tetos de saída em hooks e monitorar disparos de auto-review evita picos silenciosos de consumo não visíveis no prompt.</efeito_esperado>
    <efeito_contrario_possivel>Desabilitar revisões de segurança exigidas por política interna pode violar governança corporativa.</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; auditoria única dos hooks instalados.</custo_de_aplicacao>
    <risco>Um único hook de plugin mal dimensionado despejar dezenas ou centenas de milhares de tokens no contexto.</risco>
    <evidencia>EV-21: Documentação oficial do Codex (auto-review usa chamadas extras de modelo somadas ao uso) e documentação oficial de Hooks ("Avoid setting the limit to 0 unless the hook enforces a strict output cap; otherwise, a single hook can consume the entire context window").</evidencia>
    <limite_da_conclusao>Em contas Business/Enterprise, regras de auto-review podem ser impostas pelo administrador sem permissão local de alteração.</limite_da_conclusao>
    <acao_operacional_correspondente>Auditar hooks ativos antes da Ação 1, proibir limite 0 sem teto rigoroso no script do hook e incluir eventuais chamadas de auto-review na contabilidade total da ação.</acao_operacional_correspondente>
  </unidade_conhecimento>

  <unidade_conhecimento id="UC-22" fator_id="FAT-22" requisito_id="REQ-04,REQ-05" acao_id="AO-22" evidencia_id="EV-22" teste_id="TST-08" conclusao_id="CON-16">
    <definicao>[EXCLUSIVO API vs. ChatGPT] Sobretaxa de contexto longo acima de 272.000 tokens de entrada em uma única chamada, taxas de gravação de cache (30m/12h) e adicional de residência regional.</definicao>
    <mecanismo>Na cobrança por chave de API paga, compilações de preços de dez/2026 relatam que ultrapassar 272.000 tokens de entrada em uma única chamada eleva a tarifa (GPT-6.2 Sol de $2/$10 para $4/$15; Astra de $8/$40 para $16/$60), além de a tabela oficial da API cobrar cache-write (30m/12h) e análises relatarem +10% para residência regional. No login ChatGPT, essas sobretaxas não existem, mas contextos muito extensos ainda aumentam context rot e drenam a franquia.</mecanismo>
    <condicao_de_aplicabilidade>Sobretaxas tarifárias aplicáveis EXCLUSIVAMENTE a sessões por chave de API paga; higiene de janela aplicável a ambos os regimes.</condicao_de_aplicabilidade>
    <efeito_esperado>Separar claramente regras de API e de ChatGPT evita decisões econômicas distorcidas (como temer cache-write no login ChatGPT) e previne salto abrupto de custo caso migre para API.</efeito_esperado>
    <efeito_contrario_possivel>Fracionar artificialmente uma análise que exige visão conjunta sem síntese estruturada pode perder relações entre partes (mitigável via subagentes).</efeito_contrario_possivel>
    <custo_de_aplicacao>Nulo em tokens; conferência via /status.</custo_de_aplicacao>
    <risco>Aplicar heurísticas da API ao login ChatGPT ou migrar scripts para chave de API sem barreira abaixo de 272.000 tokens por chamada.</risco>
    <evidencia>EV-22: Tabela oficial de preços da OpenAI API (tarifas base e cache-write 30m/12h), Rate Card oficial ChatGPT (sem taxa de cache-write) e compilações independentes de precificação GPT-6.2 de nov–dez/2026 sobre o limiar de 272K e +10% de residência.</evidencia>
    <limite_da_conclusao>Preços de API não estimam tarefas incluídas na assinatura ChatGPT ("API prices don't estimate included tasks") e estão sujeitos a alteração pela OpenAI.</limite_da_conclusao>
    <acao_operacional_correspondente>No login ChatGPT, manter o contexto bem abaixo da janela utilizável padrão do modelo sob o gatilho de compactação de 80% sem temer cache-write; caso migre qualquer fluxo para chave de API, impor barreira rígida abaixo de 272.000 tokens por chamada e avaliar o retorno de cache-write.</acao_operacional_correspondente>
  </unidade_conhecimento>

</mapa_conhecimento_codex>
```

---

## Matriz Consolidada de Fatores, Riscos e Ações Operacionais

A tabela abaixo entrega a matriz completa exigida em `ENT-004`, ligando cada fator (`FAT-01` a `FAT-22`) ao seu mecanismo, variável afetada, evidências com citações verificadas e ação operacional correspondente.

| Fator | Mecanismo | Variável afetada | Condição | Efeito | Custo | Risco | Evidência | Limite | Ação operacional |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `FAT-01` Componente / superfície | Compartilham `app-server` e `config.toml`; diferem em anexos de UI e fluxos de aprovação. | Tokens (indireto), tentativas | Alternância entre extensão, CLI e Desktop | Padronização e menor atrito operacional | Zero tokens | Confundir efeito de UI com custo do motor | `EV-01` [31] | Sem tarifa distinta por cliente local | `AO-01` Centralizar em extensão + `config.toml`; CLI só para diagnóstico |
| `FAT-02` Versão | Habilita modelos novos, chaves de controle e corrige/introduz bugs. | Tokens, franquia, créditos, tentativas | Início do projeto e pré-testes | Acesso a modelos/chaves eficientes | Zero tokens | Quebra de comparabilidade ou sobrescrita de config | `EV-02` [9] | Depende da build local instalada | `AO-02` Registrar versões, fazer backup de `config.toml` e congelar em testes |
| `FAT-03` Configuração (`config.toml`) | Impõe tetos automáticos de modelo, saída de ferramentas, skills e compactação. | Tokens, franquia, créditos, qualidade | Antes da Ação 1 e por projeto | Bloqueia desperdício sistêmico | Zero tokens | Tetos baixos truncarem erros; esquecer reinício | `EV-03` [6] | Políticas admin podem sobrescrever | `AO-03` Criar `config.toml` enxuto, reiniciar extensão e conferir `/status` |
| `FAT-04` Modelo | Taxas diferem até 80× (Luna 2,5/12,5 vs. Sol 50/250 vs. Astra 200/1.000 créditos/1M). | Franquia, créditos, qualidade, tentativas | Antes de cada ação | Redução de 4× a 80× no custo unitário | Zero tokens | Subdimensionar e gerar retrabalho | `EV-04` [2] | Disponibilidade depende do plano | `AO-04` Escada Luna → Sol → Astra só por complexidade comprovada |
| `FAT-05` Esforço de raciocínio | Tokens de raciocínio ocultos ocupam janela e pesam como saída (5× entrada). | Tokens de saída, franquia, créditos, qualidade | Antes de cada ação | Menos raciocínio ocioso em tarefas claras | Zero tokens | Esforço baixo demais gerar erro; gasto oculto | `EV-05` [1] | GPT-6 Astra não aceita `none` | `AO-05` Iniciar em Light/Medium; auditar `reasoning_output_tokens` no JSONL |
| `FAT-06` Modo local vs. nuvem | Tarefas em nuvem rodam em sandboxes remotos e podem consumir mais franquia. | Franquia, créditos, tentativas | Tarefa executável localmente vs. assíncrona | Preserva franquia e permite ajuste rápido | Zero tokens | Tarefa vaga na nuvem gastar cota em diff inútil | `EV-06` [14] | Razão exata nuvem/local não publicada | `AO-06` Local por padrão; Cloud só com critério fechado e necessidade real |
| `FAT-07` Modo de velocidade | Fast cobra 2× em créditos (oficial); compilações relatam 2,5× (Fast) e 3×–8× (Ultrafast). | Franquia, créditos | Login ChatGPT com Fast/Ultrafast | Economiza 50%–87,5% da cota | Mais tempo de espera (s) | Deixar Fast salvo por descuido; residência EUA | `EV-07` [2] | Isenção promo Business Fast até 31/12/2026 | `AO-07` Fixar Standard permanente; checar rodapé antes de sessões longas |
| `FAT-08` Prompt | Clareza e formato mínimo reduzem exploração cega, saída verbosa e erros. | Tokens de saída, tentativas, retrabalho | 100% das ações | Mais acerto na 1ª tentativa, saída enxuta | Dezenas de tokens de entrada | Encurtar demais e omitir requisito | `EV-08` [1] | Avaliar sempre pelo custo total, não 1º prompt | `AO-08` Usar bloco de 4 campos (Objetivo, Escopo, Restrições, Formato) |
| `FAT-09` Arquivos e trechos | `@arquivo` lê arquivo inteiro e o mantém no histórico da thread. | Tokens de entrada, janela, qualidade | Leitura ou edição de arquivos | Menos volume morto e menos buscas cegas | Zero tokens | Anexar arquivos gigantes ou omitir dependência | `EV-09` [32] | Sem contador pré-envio por anexo na UI | `AO-09` Preferir seleção/intervalo de linhas; anexar só o indispensável |
| `FAT-10` Histórico da conversa | Histórico reenvia em cada turno; excesso gera *context pollution* e *context rot*. | Tokens de entrada, qualidade, tentativas | Transição entre ações ou depuração longa | Isola ruído com `/new` ou aproveita cache | Zero tokens | Resetar cedo perde cache; tarde gera erros | `EV-10` [7] | Ponto ótimo depende de afinidade entre turnos | `AO-10` Mesma thread só em subtarefas acopladas; `/new` ao mudar de assunto |
| `FAT-11` Instruções persistentes (`AGENTS.md`) | Concatenado da raiz à pasta atual antes de qualquer tarefa (teto padrão 32 KiB). | Tokens fixos de entrada, tentativas | Repositório e subpastas | Evita erros repetitivos em toda sessão | Baixo esforço editorial | Virar manual extenso pago em toda sessão | `EV-11` [6] | Só regras universais pertencem a `AGENTS.md` | `AO-11` Começar mínimo e especializar por subpasta conforme recorrência |
| `FAT-12` Ferramentas | Cada chamada adiciona turno com reenvio total; `web_search` padrão é `cached`. | Tokens acumulados, número de turnos | Inspeção, testes, pesquisa web | Menos ciclos de reenvio | Zero tokens | Busca web ao vivo desnecessária ou loop | `EV-12` [13] | Ganho proporcional ao tamanho do contexto | `AO-12` `web_search = "cached"`, comando de teste direcionado, teto de ciclos |
| `FAT-13` Resultados de ferramentas | Logs longos entram na entrada e ficam retidos no histórico; `tool_output_token_limit` trunca. | Tokens de entrada, janela, qualidade | Testes, builds, comandos shell | Bloqueia inundação por logs | Zero tokens | Truncamento cortar a mensagem real de erro | `EV-13` [9] | Padrão varia por catálogo se omitido | `AO-13` Flags silenciosas/filtros + `tool_output_token_limit` calibrado |
| `FAT-14` Recuperação (Skills e Memories) | Skills carregam metadados primeiro (`skills.max_context_tokens` ≤ 10K) e `SKILL.md` sob demanda. | Tokens fixos iniciais, qualidade | Fluxos recorrentes e contexto prévio | Evita carregar fluxos raros sempre | Baixo esforço de autoria | Descrição vaga disparar skill sem precisar | `EV-14` [10] | Orçamento limita só a lista, não o `SKILL.md` | `AO-14` Criar skill só após recorrência; preferir `$skill` explícito |
| `FAT-15` Cache (*Prompt Caching*) | Prefixo idêntico dá desconto de 95% (20×) em GPT-6.2, sem taxa de gravação no ChatGPT. | Créditos, franquia, latência | Sessões com ≥ 2 turnos no TTL | Corta custo de entrada em até 20× | Zero tokens | Mutar prefixo no meio da sessão quebra cache | `EV-15` [2] | Cache-write cobrado só na API | `AO-15` Congelar prefixo durante tarefas acopladas; auditar taxa de cache |
| `FAT-16` Compactação | Resumo via `/compact` ou gatilho (ex.: 80%) reduz janela, mas pode quebrar reuso de cache. | Janela, cache, tokens de resumo, qualidade | Tarefa única muito longa e indivisível | Evita estouro de janela | Tokens de resumo + cache miss | Perder detalhe crítico ou compactar tarde/cedo | `EV-16` [7] | Contraindicada se restam 1–2 turnos | `AO-16` Usar `/new` entre ações; `/compact` só em tarefa longa contínua (80%) |
| `FAT-17` MCPs e Plugins | Esquemas de ferramentas entram no contexto; `enabled_tools`/`disabled_tools` filtram. | Tokens fixos de entrada, segurança | Uso de ferramentas externas | Elimina esquemas mortos em todo turno | Zero tokens | Manter MCPs ociosos ou bug de sobrescrita | `EV-17` [11] | Peso varia conforme o servidor MCP | `AO-17` Começar com zero MCPs; filtrar por `enabled_tools` e checar `/mcp verbose` |
| `FAT-18` Agentes auxiliares (Subagentes / Ultra) | Isolam trabalho ruidoso e retornam resumo; cada subagente gera chamadas próprias. | Tokens brutos vs. contexto principal | Exploração grande ou logs massivos | Evita *context rot* na thread principal | Custo fixo de novos contextos | Usar em tarefa simples multiplica consumo | `EV-18` [9] | Só compensa se ruído evitado > custo do subagente | `AO-18` Proibir em tarefas simples; delegar buscas ruidosas a subagente econômico |
| `FAT-19` Tentativas, erros e retrabalho | Cada erro repete entrada + raciocínio + saída e polui turnos futuros; `steer` corrige cedo. | Consumo total da ação | 100% das ações | Evita multiplicação no custo total | Zero tokens | Espiral de correções em thread degradada | `EV-19` [30] | Retrabalho anula qualquer economia de 1º prompt | `AO-19` Teto prático de 2 correções; se falhar, parar e reiniciar limpo em `/new` |
| `FAT-20` Pool compartilhado (Work/GitHub/Sites) | ChatGPT Work, Codex, revisões de PR e edição de Sites drenam a mesma franquia. | Franquia, créditos | Uso paralelo na mesma conta | Medição limpa e previsão de cota | Zero tokens | Contaminação de testes e bloqueio inesperado | `EV-20` [8] | Exclusivo do login ChatGPT | `AO-20` Isolar testes; usar revisão GitHub sob demanda (`@Codex`) |
| `FAT-21` Auto-review e Hooks | Auto-review faz chamadas extras; hook com limite 0 sem teto pode encher a janela. | Tokens, janela, franquia | Auto-review ou hooks ativos | Previne picos ocultos de consumo | Zero tokens | Hook de terceiro consumir janela inteira | `EV-21` [30] | Políticas admin podem tornar obrigatório | `AO-21` Auditar hooks; nunca usar limite 0 sem teto estrito no script |
| `FAT-22` `[EXCLUSIVO API]` Limiar > 272K e taxas API | Compilações relatam sobrecusto acima de 272K e +10% residência; API cobra cache-write. | Custo USD (API); qualidade (ambos) | Chave de API paga vs. ChatGPT | Evita salto de 1,5×–2× na fatura API | Zero tokens | Confundir regras de API com login ChatGPT | `EV-22` [2] | Sobretaxa não existe no login ChatGPT | `AO-22` Segregar regras; impor barreira rígida `< 272K` apenas se migrar para API |

---

## Procedimento Prospectivo Pré-Ação e Custo Total da Ação

O eixo operacional deste método é um **portão prospectivo de 12 decisões** (Entregável `ENT-005`; Requisitos `REQ-07`, `REQ-08`) aplicado **antes de toda ação no Codex** — inclusive antes de planejar, pesquisar, ler arquivos, criar requisitos, criar/alterar artefatos, escrever código, executar ferramentas, testar, revisar, corrigir, documentar ou validar resultados. O portão foi projetado para rodar fora do modelo (sem gastar tokens extras), eliminando a armadilha circular de criar artefatos sem tratamento para só depois tentar reduzi-los.

![Fluxograma do portão prospectivo pré-ação de 12 verificações antes de acionar o Codex — imagem ausente no original][image8]

### As 12 verificações obrigatórias antes de cada ação (PRO-PRE-ACAO)

Execute em ordem contínua as 12 verificações a seguir antes de enviar qualquer pedido ao Codex no VS Code (`REQ-07`, `REQ-08`):

1. **Qual é o resultado da ação?** Formule em uma única frase o estado verificável esperado ao término da ação (por exemplo: "Função `parseConfig` validando 3 campos obrigatórios com testes unitários passando"). Se o resultado ou critério de produto não estiver definido, **interrompa e obtenha apenas essa decisão de escopo** antes de acionar o Codex.
2. **A ação é necessária?** Confirme se a ação contribui diretamente para o resultado do projeto ou desbloqueia a próxima etapa indispensável. Se for organização preventiva ou documentação especulativa sem uso imediato, **cancele a ação (economia integral de 100%)**.
3. **Algum artefato é necessário?** Verifique se é realmente preciso criar ou alterar um arquivo novo. Se um artefato existente puder ser reutilizado ou se uma checagem direta bastar, **não crie artefato adicional**; quando criar, produza-o já sob o tratamento mínimo suficiente.
4. **Qual conhecimento o Codex já possui?** Considere o que já consta no prefixo ativo (`AGENTS.md`, thread atual em caso de continuidade acoplada) e o que o modelo domina por treinamento geral (sintaxe padrão e bibliotecas usuais). **Evite repetir explicações genéricas ou reenviar arquivos já presentes na thread.**
5. **Qual conhecimento adicional é indispensável?** Selecione apenas o *delta* específico do projeto que o Codex não consegue deduzir: regras de negócio, contratos exatos de entrada/saída, trechos específicos de arquivos afetados ou mensagens de erro reais. Descarte todo material acessório.
6. **Quando esse conhecimento deve ser disponibilizado?** Escolha entre entregar no prompt inicial (quando essencial para evitar erro de abordagem), sob demanda por busca direcionada ou *skill* (quando condicional a descobertas intermediárias), ou em subagente isolado (quando depender de leitura de logs extensos ou busca ampla no repositório) [9].
7. **Qual configuração é proporcional à ação?** Defina expressamente os cinco parâmetros de execução: modo **Local** no VS Code como padrão (reservando Cloud a exceções justificadas) [14]; modelo proporcional na escada GPT-6 Luna (repetitivo/mecânico) → GPT-6.2 Sol (cotidiano) → GPT-6.2 Astra (complexidade multisseriço) [2]; esforço de raciocínio Light (escopo fechado) ou Medium (codificação padrão), elevando apenas diante de ambiguidade real [1]; velocidade Standard (1×) por padrão [5]; e fronteira de sessão (continuar a thread atual se houver acoplamento direto aos mesmos arquivos para preservar cache, ou abrir `/new` se mudar de escopo ou houver ruído acumulado) [7].
8. **Qual resultado e formato são suficientes?** Restrinja a saída explicitamente para conter tokens de saída (que pesam 5× a entrada fresca) [2], especificando por exemplo: "edite apenas o arquivo X sem reescrevê-lo no chat e responda em até 5 linhas com o resumo das alterações e o resultado do teste".
9. **Como verificar o resultado?** Fixe o **oráculo objetivo** antes da execução: comando exato de teste unitário, verificador de tipos/linter, revisão visual do diff no VS Code ou checagem direta contra os critérios de aceite do Passo 1.
10. **Quando interromper a ação?** Estabeleça a condição de parada antes de começar: redirecionar imediatamente (`steer`) ou cancelar caso o agente leia arquivos fora do escopo ou proponha refatorações não solicitadas [37], adotando como regra prática do método o teto de **2 tentativas corretivas** na mesma thread antes de interromper, diagnosticar fora do modelo e reiniciar limpo em `/new`.
11. **Qual evidência precisa ser preservada?** Determine o registro mínimo durável que comprova a conclusão (por exemplo, o patch commitado, um resumo de 3 linhas de decisão arquitetural, o status "testes aprovados" e a linha de consumo registrada a partir do `rollout-*.jsonl`).
12. **O que não deve permanecer no contexto seguinte?** Defina o descarte imediato após a validação: logs de erro resolvidos, tentativas descartadas e leituras exploratórias temporárias. Se a próxima ação não compartilhar os mesmos arquivos, encerre a thread com `/new`; se compartilhar e a janela aproximar o patamar de 80%, utilize `/compact` preservando apenas a evidência do Passo 11 [29].

### Contabilidade do consumo total da ação

Conforme `REQ-08`, nenhuma técnica pode ser julgada pelo tamanho do primeiro prompt. O **consumo total de uma ação** `a` engloba todas as parcelas ocorridas até o cumprimento verificado dos critérios de aceite:

![Fórmula de contabilidade do custo total da ação T(a) somando preparação, prompt, contexto, leituras, saída, ferramentas, validação, erros, correções, retrabalho, compactações e subagentes — imagem ausente no original][image9]

Cada termo contabiliza, na ordem: preparação feita via Codex (zero quando realizada fora do modelo), prompt inicial, contexto fixo/histórico reenviado, leituras e recuperações de arquivos ou *skills*, respostas visíveis e tokens internos de raciocínio, ciclos de ferramentas (incluindo saídas retornadas e chamadas de *auto-review*), turnos de validação, tentativas malsucedidas, correções incrementais, retrabalho posterior causado por retirada indevida de contexto, compactações ocorridas na ação e consumo de subagentes auxiliares.

> **Regra invariante:** Qualquer redução no primeiro prompt que aumente falhas, correções ou retrabalho em montante igual ou superior **não é economia total, mas prejuízo**.

---

## Suficiência por Ação, Demonstração de Minimização e Viabilidade Econômica do Método

Esta seção formaliza a regra de suficiência, o critério comparativo rigoroso de minimização e a verificação de retorno líquido do método (Entregável `ENT-007`; Requisitos `REQ-09`, `REQ-10`, `REQ-12`).

### Regra verificável de suficiência por ação (REQ-09)

Uma ação `a` somente é classificada como **SUFICIENTE** quando satisfaz simultaneamente cinco critérios binários objetivos:

| Critério | Verificação objetiva (Sim/Não) | Consequência em caso de falha |
| --- | --- | --- |
| **S1 — Resultado alcançado** | O estado final produzido atende exatamente ao resultado formalizado no Passo 1 do portão? | Ação incompleta; não pode ser contabilizada como economia. |
| **S2 — Critérios de aceite cumpridos** | Todos os testes, validações ou requisitos definidos no oráculo (Passo 9) passaram sem pendências? | Exige correção (somada no custo total da ação) ou reprovação da alternativa. |
| **S3 — Restrições preservadas** | Escopo de arquivos, arquitetura, segurança e restrições já decididas pelo usuário permaneceram intactos? | Alternativa reprovada mesmo com consumo menor de tokens. |
| **S4 — Evidências produzidas** | A evidência mínima definida no Passo 11 foi gerada e registrada de modo auditável? | Exige geração da evidência antes de encerrar a ação. |
| **S5 — Ausência de retrabalho por omissão** | Nenhuma ação posterior precisou refazer ou remendar o resultado de `a` por falta de contexto retirado indevidamente? | Se surgir retrabalho posterior, seu gasto é debitado retroativamente em `T(a)`, invalidando a suficiência prévia. |

Quando o resultado esperado ou o critério de produto ainda não estiver definido, **somente essa decisão de escopo/negócio deve ser solicitada ao usuário**, nunca respostas técnicas sobre tokens, cache ou configuração.

### Demonstração de minimização: menor consumo demonstrado vs. mínimo absoluto (REQ-10)

Para comparar duas estratégias equivalentes — uma baseline sem tratamento (`E1`) e uma estratégia tratada (`E2`) — aplicam-se quatro exigências metodológicas:

1. **Equivalência obrigatória de suficiência:** Tanto `E1` quanto `E2` precisam cumprir integralmente `S1–S5`. Uma alternativa mais barata que descumpre qualquer critério de suficiência é **inválida**, não vencedora.
2. **Controle das variáveis de ambiente:** Fixar versão da extensão e do CLI, commit inicial do repositório, parâmetros não testados em `config.toml`, ausência de consumo paralelo no pool compartilhado (ChatGPT Work / GitHub PR review / Sites) e estado inicial idêntico da sessão (como `/new` limpo ou prefixo equivalente).
3. **Comparação multi-métrica:** Avaliar `T(E2)` frente a `T(E1)` simultaneamente em Índice de Créditos Equivalentes (`I_cred` derivado de `rollout-*.jsonl`), tokens granulares decompostos (entrada fresca, cache, saída, raciocínio), variação observada da franquia (`Δ%janela`, quando acima da resolução de leitura) e quantidade de tentativas.
4. **Disciplina estrita de classificação:** Usar **"menor consumo demonstrado"** em todo cenário prático de engenharia de software onde novas formulações de prompt, modelos futuros ou decomposições alternativas continuam possíveis. Reservar **"mínimo absoluto"** **somente** quando quatro condições forem satisfeitas ao mesmo tempo: (a) o universo de alternativas for fechado (por exemplo, escolher entre os exatos três modos de velocidade `{Standard, Fast, Ultrafast}` com modelo e prompt fixos); (b) todas as alternativas relevantes do universo fechado tiverem sido examinadas; (c) o mesmo critério de suficiência `S1–S5` tiver sido aplicado; e (d) todas as variáveis de ambiente tiverem sido controladas.

### Verificação da viabilidade econômica do próprio método (REQ-12)

Um método que consuma mais tokens em preparação, ajustes e testes do que economiza durante o projeto falha em seu propósito. A demonstração de economia global exige satisfazer a inequação abaixo:

![Inequação de viabilidade econômica global do método relacionando custo B de preparação e testes, consumo tratado O(a) e consumo sem tratamento C(a) — imagem ausente no original][image10]

Nesta relação, `B` representa todos os tokens/créditos gastos no Codex para pesquisar, preparar, manter e testar o método (incluindo todos os testes de validação executados para provar economia); `O(a)` representa o consumo total tratado da ação `a`; e `C(a)` representa o consumo comparável sem tratamento para a mesma classe de ação.

Quando o usuário adota este documento diretamente e configura `~/.codex/config.toml` manualmente fora do Codex, o custo inicial de adoção tende a `B ≈ 0` **em tokens do Codex**. Antes de executar qualquer teste controlado pago em tokens (Nível 4), deve-se confirmar que o custo do teste é inferior à economia projetada na soma das ações futuras daquela classe; se uma classe de ação ocorrer apenas uma vez no projeto, aplicam-se diretamente as regras sustentadas pela documentação oficial (Nível 1) sem gastar tokens em teste A/B.

---

## Cobertura Progressiva de Todas as Ações Reais do Projeto

Para garantir 100% de cobertura das ações reais **sem exigir planejamento completo ou artefatos pré-produzidos sem tratamento** (Entregável `ENT-008`; Requisito `REQ-11`), utiliza-se um registro de **Cobertura Progressiva em Conjunto Aberto**:

- **`A₀` (Conjunto inicial mínimo):** Contém apenas a próxima ação real indispensável que precisa ser executada agora, sem obrigar o mapeamento prévio de todo o projeto futuro.
- **`Aₙ` (Conjunto progressivo no passo `n`):** A cada ação concluída ou nova necessidade identificada, incorpora-se a nova ação ao registro **antes de executá-la** (`Aₙ = Aₙ₋₁ ∪ {novas ações necessárias}`), submetendo-a ao portão prospectivo `PRO-PRE-ACAO`.
- **`A_final` (Conjunto de encerramento):** Totalidade das ações efetivamente realizadas no Codex do início ao fim do projeto.

A completude operacional ao final (e em checagens parciais) é medida objetivamente pela equação abaixo:

![Fórmula de cálculo da cobertura operacional progressiva entre ações tratadas e totalidade A_final — imagem ausente no original][image11]

O critério de completude operacional exige **Cobertura = 100%**. Qualquer ação executada no Codex sem passagem prévia pelo portão entra no denominador (`A_final`) mas não no numerador, derrubando a cobertura abaixo de 100% e exigindo registro da causa para correção do fluxo.

### Matriz de tratamento prospectivo para as 12 classes de ações de um projeto

Cada classe de ação prevista no ciclo de vida de um projeto recebe diretrizes operacionais antecipadas, permitindo execução imediata desde o dia zero sem pré-requisitos sem tratamento:

| Classe de ação no projeto | Modelo e esforço inicial | Regra específica de contexto mínimo | Artefato mínimo suficiente | Higiene pós-ação |
| --- | --- | --- | --- | --- |
| **1. Planejar** | GPT-6.2 Sol / Light–Medium | Apenas objetivo pretendido e restrições já decididas; sem especular fases distantes. | Lista enxuta somente da próxima fatia executável (`Aₙ`). | Preservar apenas a próxima ação definida; descartar rascunhos rejeitados. |
| **2. Pesquisar** | GPT-6.2 Sol / Light (`web_search = "cached"`) | Pergunta fechada com critério de decisão; delegar a subagente se exigir muitas fontes ruidosas [9]. | Síntese comparativa curta com decisão e evidência. | Descartar trechos brutos; manter só a conclusão verificada. |
| **3. Ler arquivos** | GPT-6 Luna ou Sol / Light (ou subagente) | Ler apenas arquivos ou intervalos de linhas estritamente necessários; evitar varreduras integrais. | Resumo estruturado de assinaturas e pontos críticos (sem copiar o arquivo). | Não manter arquivos lidos por exploração na thread principal. |
| **4. Criar requisitos** | GPT-6.2 Sol / Medium | Apenas contexto indispensável da fatia atual e critérios de aceite verificáveis. | Requisitos mínimos da fatia atual em formato estruturado enxuto. | Solicitar ao usuário apenas decisões de negócio ausentes; `/new` após fechar. |
| **5. Criar/alterar artefatos** | GPT-6.2 Sol / Light–Medium | Confirmar antes se o artefato é necessário (Passo 3); fornecer só o trecho afetado. | Diff mínimo focado no artefato aprovado. | Não reenviar o artefato inteiro em turnos futuros se ele já estiver estável. |
| **6. Escrever código** | GPT-6.2 Sol / Medium (Astra apenas em arquitetura multisseriço) | Anexar somente interfaces/arquivos diretamente tocados, critérios de aceite e comando de teste. | Patch aplicado diretamente no arquivo e resumo curto das mudanças. | Manter a thread apenas para o teste imediato dessa fatia (capturando cache). |
| **7. Executar ferramentas** | Mesmo modelo da thread / Light | Comando exato com flags silenciosas e filtro de saída (`tool_output_token_limit` configurado) [13]. | Apenas status de aprovação ou linhas exatas da falha. | Nunca manter logs completos de build ou instalação na conversa principal. |
| **8. Testar** | GPT-6 Luna ou Sol / Light | Apenas o arquivo implementado e os casos de borda dos critérios de aceite. | Teste focado e saída resumida da execução. | Com testes aprovados, salvar evidência e abrir `/new` antes do próximo módulo. |
| **9. Revisar** | GPT-6.2 Sol / Medium | Fornecer somente o `git diff` da mudança e os critérios de aceite (não o repositório inteiro). | Lista objetiva de defeitos reais com linha e severidade. | Descartar comentários já corrigidos. |
| **10. Corrigir** | GPT-6.2 Sol / Medium (Astra só após 2 falhas ou bug multisseriço) | Mensagem exata do erro, trecho mínimo causador e comportamento esperado pelo teste. | Correção cirúrgica e reexecução do teste específico. | Teto prático de 2 tentativas na mesma thread; se persistir, parar e abrir `/new`. |
| **11. Documentar** | GPT-6 Luna ou GPT-6.1 Terra / Light | Apenas o comportamento final verificado (diff e assinaturas públicas); documentar só o útil. | Documentação objetiva limitada ao uso real. | Executar em `/new` limpo para não arrastar histórico de depuração. |
| **12. Validar resultados** | Determinístico (0 tokens) ou GPT-6.2 Sol / Light | Priorizar testes e scripts locais sem IA; acionar o Codex somente para checagem semântica indispensável. | Checklist binário `S1–S5` com evidências vinculadas. | Encerrar sessão e registrar linha na tabela de cobertura progressiva. |

---

## Procedimento de Verificação e Validação em Ordem de Menor Custo

Para validar configurações e hipóteses sem desperdiçar a própria franquia que se busca economizar (Entregável `ENT-010`; Requisito `REQ-13`), toda verificação obedece estritamente a uma **escada de quatro níveis de menor custo**, avançando ao nível seguinte apenas quando o anterior não responder à questão:

1. **Nível 1 — Documentação oficial competente (custo = 0 tokens):** Consultar regras já publicadas pela OpenAI (tabela oficial de créditos, multiplicadores de velocidade, precedência de `AGENTS.md`, divulgação progressiva de Skills, `tool_output_token_limit`, `web_search = "cached"`, *Prompt Caching* e compactação). *Nunca consumir tokens para "testar" se GPT-6.2 Astra custa 4× mais que GPT-6.2 Sol ou se Fast custa 2× em créditos.*
2. **Nível 2 — Configuração e dados observáveis do ambiente (custo = 0 tokens):** Inspecionar localmente `~/.codex/config.toml`, arquivos `AGENTS.md` presentes na árvore do projeto, pastas `.agents/skills`, versão da extensão/CLI e executar `/status` e `/mcp verbose`.
3. **Nível 3 — Evidências de execuções já existentes (custo = 0 tokens):** Auditar arquivos locais já gravados em `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl` para extrair taxa de acerto de cache (`cached_input_tokens / input_tokens`), proporção de raciocínio (`reasoning_output_tokens / output_tokens`) e variações reais de `rate_limits.used_percent`.
4. **Nível 4 — Menor teste controlado suficiente (custo > 0, somado em `B`):** Acionado somente quando os Níveis 1–3 não bastarem (por exemplo, comprovar se GPT-6 Luna cumpre `S1–S5` em uma classe repetitiva do seu projeto específico). **É estritamente proibido construir um projeto completo ou artefatos extensos apenas para testar o método.**

### Protocolos de verificação e testes controlados mínimos (TST-01 a TST-08)

Cada protocolo abaixo fixa antecipadamente os oito parâmetros obrigatórios de `REQ-13` (entrada, ambiente, variável examinada, baseline, oráculo, métrica, critério de decisão e condição de parada):

| ID | Nível | Entrada fixa | Ambiente controlado | Variável examinada | Baseline | Oráculo | Métrica | Critério de decisão | Condição de parada |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `TST-01` | Nível 2 (0 tokens) | Leitura de `~/.codex/config.toml`, versão CLI/extensão, `/status` e `/mcp verbose` | VS Code no diretório-alvo após reinício | Configuração efetivamente carregada (`FAT-01,02,03,11,17`) | Valores padrão documentados | Conformidade com perfil enxuto (Standard, modelo proporcional, zero MCP ocioso, `AGENTS.md` ≤ 32 KiB) | Checklist binário de chaves ativas | Aprovado se 100% das chaves conferem; corrigir antes da Ação 1 caso contrário | 1 inspeção completa |
| `TST-02` | Nível 4 (mínimo) | 1 tarefa real pequena da próxima ação do projeto (nunca sintética extensa) | `/new` limpo, Local, Standard, mesmo commit e mesmo contexto | Modelo (GPT-6.2 Sol vs. GPT-6 Luna, ou Sol vs. Astra) (`FAT-04`) | Execução no modelo imediatamente superior da escada | Critérios de aceite `S1–S5` da tarefa real | `I_cred(a)`, tentativas, `S1–S5` | Adotar o modelo mais econômico para esta classe de ação se cumprir `S1–S5` com `I_cred` menor e zero retrabalho | 1 par A/B (máx. 2 tentativas por variante); somar em `B` |
| `TST-03` | Nível 3 → 4 | Histórico existente (`rollout-*.jsonl`) ou 1 tarefa real em Light vs. Medium | Mesmo modelo, Standard, `/new` limpo | Esforço de raciocínio (`FAT-05`) | Esforço padrão da sessão anterior | `S1–S5` + razão `reasoning_output_tokens / output_tokens` | `reasoning_output_tokens`, `I_cred(a)` | Reduzir esforço se `S1–S5` permanecer satisfeito com queda consistente de saída | Encerrar após 1 par se Nível 3 não bastar |
| `TST-04` | Nível 1 + 2 (0 tokens) | Documentação oficial de Speed e Cloud + conferência em `/status` | Sessão local sem paralelismo no Work | Modo Local vs. Cloud e Velocidade (`FAT-06,07`) | Modo Standard local | Regras de multiplicadores e sobrecusto documental de nuvem | Multiplicador documentado e flag ativa | Manter Local + Standard salvo justificativa documentada de prazo ou isolamento | Imediata (zero tokens em teste redundante) |
| `TST-05` | Nível 3 → 4 | 1 tarefa real de codificação com prompt em 4 blocos + seleção mínima | Mesmo modelo, esforço e commit | Prompt estruturado + seleção mínima + teto de tentativas (`FAT-08,09,19`) | Execução equivalente anterior sem estrutura | `S1–S5` + contagem de tentativas | `T(a)` completo (`I_cred`, turnos, retrabalho) | Consolidar padrão se reduzir `T(a)` total preservando `S1–S5` | Máx. 1 execução pareada; encerrar se falhar 2× |
| `TST-06` | Nível 3 (0 tokens) | Logs `rollout-*.jsonl` de sessões reais já executadas | Mesma conta e repositório | Histórico, ferramentas, truncamento, skills e subagentes (`FAT-10,12,13,14,18`) | Sessões anteriores com logs brutos ou threads extensas | Preenchimento em `/status` e número de turnos por ação | `input_tokens` médio por turno, nº de chamadas de ferramenta | Acionar `/new`, filtros de log, `tool_output_token_limit` ou subagente quando o contexto crescer sem retorno útil | Análise de até 5 arquivos `rollout-*.jsonl` recentes |
| `TST-07` | Nível 3 (0 tokens) | Eventos `token_count` consecutivos no `rollout-*.jsonl` de sessão multi-turno | Sessão local sem mutação de `AGENTS.md`/MCP no meio | Taxa de acerto de Prompt Caching e impacto de `/compact` (`FAT-15,16`) | Turno 1 (entrada fresca) vs. Turnos 2..N | Razão `cached_input_tokens / input_tokens` nos turnos 2..N e pós-compactação | Taxa de cache (%) e `I_cred` antes/depois | Se a taxa de cache cair abruptamente em turnos acoplados, identificar mutação de prefixo ou compactação precoce | 1 auditoria por sessão longa (> 10 turnos) |
| `TST-08` | Nível 2 + 3 (0 tokens) | Painel `/usage`, auditoria de hooks/PR review e verificação de login (ChatGPT vs. API) | Sem sessões concorrentes no ChatGPT Work | Pool compartilhado, auto-review/hooks e fronteira API (`FAT-20,21,22`) | Estado limpo da conta e hooks com teto | `rate_limits` agrupado por `window_minutes`; hooks com teto > 0; regime de autenticação confirmado | `Δ%janela` coerente com atividade local | Isolar testes quando houver uso paralelo; impor barreira `< 272K` somente ao migrar para API | 1 conferência antes de baterias de medição ou troca de login |

---

## Matriz de Sustentação das Conclusões e Limitações Materiais

Em estrito atendimento às Regras de Evidência e ao Entregável `ENT-009`, todas as 17 conclusões (`CON-01` a `CON-17`) — cobrindo integralmente `UC-01` a `UC-22` — registram a cadeia completa `evidência → premissa → inferência → conclusão → condições → limites` e sua classificação formal.

| ID | Vínculos (UC / FAT / TST) | Conclusão | Cadeia lógica (evidência → premissa → inferência → conclusão) | Condições | Limites | Classificação |
| --- | --- | --- | --- | --- | --- | --- |
| `CON-01` | `UC-01` / `FAT-01` / `TST-01` | Extensão VS Code e CLI compartilham o mesmo motor (`app-server`) e `config.toml`; diferenças de consumo decorrem do contexto/fluxo, não de tarifa distinta. | **Ev:** Docs oficiais `app-server`, extensão IDE e guias de config [31]. **Prem:** Mesmo backend e mesma conta ChatGPT. **Inf:** O binário não aplica tarifa diferente. **Conc:** Otimizações em `config.toml` valem para ambos. | Uso local autenticado na mesma conta e máquina. | Histórico de chats permanece agrupado sob `CODEX_HOME` (`~/.codex`) entre workspaces [46]. | **SUSTENTADO INTEGRALMENTE** |
| `CON-02` | `UC-02` / `FAT-02` / `TST-01` | Versões do cliente alteram acesso a modelos/controles e podem introduzir bugs de configuração ou telemetria. | **Ev:** Docs de versão mínima [42]; issues oficiais `#24718` (sobrescrita `config.toml` no Desktop) e `#19022` (`--json` omite raciocínio) [17]. **Prem:** Comportamento depende da build. **Inf:** Versão é variável de controle obrigatória. **Conc:** Registrar e congelar versão durante medições. | Ambiente local sujeito a atualizações. | Bugs específicos podem ser corrigidos em versões posteriores a dezembro de 2026. | **SUSTENTADO INTEGRALMENTE** |
| `CON-03` | `UC-03` / `FAT-03` / `TST-01` | Chaves de `config.toml` controlam diretamente tetos de contexto, truncamento de ferramentas, compactação e threads. | **Ev:** Referência oficial de `config.toml` (`tool_output_token_limit`, `project_doc_max_bytes`, `model_auto_compact_token_limit`, `agents.max_threads`, `web_search`) [6]. **Prem:** O agente carrega `config.toml` na inicialização. **Inf:** Tetos impedem excessos automáticos. **Conc:** Configurar `config.toml` antes da Ação 1. | Extensão/CLI reiniciados após edição; sem override administrativo bloqueante. | Certos campos (como `model_verbosity`) dependem do provedor; valores padrão nem sempre são publicados. | **SUSTENTADO INTEGRALMENTE** |
| `CON-04` | `UC-04` / `FAT-04` / `TST-02` | Escolher o modelo proporcional altera a taxa unitária em créditos em até 80× e expande fortemente a capacidade da franquia de 5 horas. | **Ev:** Rate Card oficial OpenAI Help (Luna 2,5/0,25/12,5 vs. Sol 50/2,5/250 vs. Astra 200/10/1.000 créditos/1M) e estimativa oficial Plus (Astra 6–50 vs. Sol 17–180 msgs/5h) [2]. **Prem:** Tarefas rotineiras não exigem Astra. **Inf:** Escalonamento progressivo reduz gasto base em 4×–80×. **Conc:** Adotar escada Luna → Sol → Astra. | Plano elegível aos modelos; suficiência `S1–S5` verificada. | Modelo subdimensionado em tarefa complexa pode elevar tentativas e anular a economia unitária. | **SUSTENTADO INTEGRALMENTE** |
| `CON-05` | `UC-05` / `FAT-05` / `TST-03` | Tokens de raciocínio ocultos ocupam janela, pesam como saída (5× entrada fresca) e podem dominar o custo de respostas curtas. | **Ev:** Guia oficial de raciocínio (ocupam janela e são cobrados como saída) [1]; Rate Card (saída = 5× entrada fresca) [2]; issue `#19022` (47 output tokens para resposta de 6 caracteres) [17]. **Prem:** Esforço maior tende a gerar mais raciocínio. **Inf:** Esforço excessivo desperdiça saída cara. **Conc:** Iniciar em Light/Medium e auditar `reasoning_output_tokens`. | Modelos de raciocínio no Codex. | A curva ótima qualidade vs. esforço varia por tarefa e requer verificação empírica local. | **SUSTENTADO INTEGRALMENTE** |
| `CON-06` | `UC-06` / `FAT-06` / `TST-04` | Tarefas em nuvem podem consumir mais da franquia do plano do que mensagens locais. | **Ev:** Página oficial de preços Codex (*Cloud tasks may use more of your allowance than local messages*) [14]. **Prem:** Ações cotidianas podem rodar no VS Code local. **Inf:** Uso indiscriminado de Cloud drena a cota mais depressa. **Conc:** Priorizar modo local; acionar Cloud apenas por necessidade comprovada. | Planos com Codex Cloud (Plus e superiores). | A razão exata de sobrecusto nuvem/local **não é documentada** pela OpenAI. | **SUSTENTADO PARCIALMENTE** |
| `CON-07` | `UC-07` / `FAT-07` / `TST-04` | Modos Fast e Ultrafast multiplicam o consumo de franquia/créditos (2× oficial em créditos para Fast; 2,5× a 8× relatados em análises de preços) sem evidência de ganho de qualidade. | **Ev:** Docs oficiais de Speed e Rate Card oficial (Fast = 2× créditos; ganhos de 1,5× a 4,5×/8× na velocidade) + análises independentes da tabela de preços de nov–dez/2026 (Fast 2,5× em modelos anteriores; Ultrafast 3× promo / 6× / 8×) [2]. **Prem:** Velocidade de geração não reduz tokens necessários. **Inf:** Acelerar reduz fortemente ações por cota. **Conc:** Fixar Standard (1×). | Login ChatGPT; salvo promoção Business Fast até 31/12/2026 [2]. | Multiplicadores de créditos ChatGPT não incidem na API paga [30]; valores de Ultrafast citados em fontes secundárias mudam em 01/03/2027 [4]. | **SUSTENTADO INTEGRALMENTE** (Fast 2× em créditos e princípio geral) / **SUSTENTADO PARCIALMENTE** (multiplicadores exatos de Ultrafast via fontes secundárias) |
| `CON-08` | `UC-08`, `UC-19` / `FAT-08`, `FAT-19` / `TST-05` | Prompts curtos que omitem restrições não garantem economia; clareza mínima e limite de tentativas previnem retrabalho que domina o custo total. | **Ev:** Saída = 5× entrada [2]; modelos de raciocínio gastam tokens recuperando ambiguidade [1]; modo `steer` e bloqueios de sandbox afetam ciclos [30]. **Prem:** Economia exige cumprir `S1–S5` no custo total `T(a)`. **Inf:** Evitar tentativas falhas economiza mais que cortar dezenas de tokens do 1º prompt. **Conc:** Usar prompt estruturado de 4 blocos e teto de tentativas. | Ações com requisitos não triviais. | O tamanho ótimo exato e o teto de 2 tentativas são heurísticas calibráveis que requerem validação em `T(a)`. | **SUSTENTADO PARCIALMENTE** |
| `CON-09` | `UC-09` / `FAT-09` / `TST-05` | Anexar arquivos extensos inteiros via `@` aumenta a entrada acumulada e o risco de *context rot*. | **Ev:** Docs oficiais da extensão IDE e prática de `@` lendo arquivos completos [32]; docs de *context rot* [9]. **Prem:** Nem todas as linhas de um arquivo grande são pertinentes à ação. **Inf:** Seleções pontuais reduzem entrada morta e ruído. **Conc:** Preferir seleções ou intervalos de linhas em arquivos longos. | Arquivos extensos onde só parte do código é afetada. | Omitir dependência essencial pode forçar chamadas adicionais de leitura. | **SUSTENTADO PARCIALMENTE** |
| `CON-10` | `UC-10` / `FAT-10` / `TST-06` | Alternar entre continuidade de thread (para cache em tarefas acopladas) e `/new` (ao mudar de escopo) reduz custo e *context rot*. | **Ev:** Docs oficiais de Prompt Caching [7], Subagentes (*context pollution* / *context rot*) [9] e `/new` [29]. **Prem:** Turnos acoplados compartilham prefixo; turnos independentes carregam lixo histórico. **Inf:** Higiene de fronteira maximiza valor por token. **Conc:** Continuar thread só em subtarefas acopladas; `/new` ao mudar de assunto. | Projetos com múltiplas ações sequenciais. | O ponto exato de troca em sessões mistas varia e deve ser monitorado via `/status`. | **SUSTENTADO PARCIALMENTE** |
| `CON-11` | `UC-11`, `UC-14`, `UC-17` / `FAT-11`, `FAT-14`, `FAT-17` / `TST-01`, `TST-06` | `AGENTS.md` enxuto, Skills sob demanda e MCP filtrado reduzem o custo fixo de entrada em todas as sessões. | **Ev:** Docs oficiais de `AGENTS.md` (32 KiB, *"Keep it small"*), Skills (divulgação progressiva, teto 10K) e MCP (`enabled_tools`/`disabled_tools`) [6]. **Prem:** Conteúdo fixo entra no início de toda sessão. **Inf:** Cortar peso morto reduz o piso de consumo de 100% das ações. **Conc:** Iniciar com `AGENTS.md` mínimo, zero MCPs e Skills só para fluxos recorrentes. | Uso recorrente no mesmo repositório. | O ganho absoluto em tokens depende do tamanho do material evitado em cada projeto. | **SUSTENTADO INTEGRALMENTE** |
| `CON-12` | `UC-12`, `UC-13` / `FAT-12`, `FAT-13` / `TST-06` | Reduzir chamadas exploratórias de ferramentas, manter `web_search = "cached"` e filtrar/truncar saídas de terminal contém o crescimento do histórico. | **Ev:** Referência oficial de `config.toml` (`web_search = "cached"`, `tool_output_token_limit`) [13] e docs sobre poluição de contexto por saídas ruidosas [9]. **Prem:** Cada chamada reenvia histórico e incorpora a saída retornada. **Inf:** Comandos direcionados com saída filtrada cortam turnos e volume de entrada. **Conc:** Filtrar logs no comando e calibrar `tool_output_token_limit`. | Ações com execução de testes, builds ou buscas. | Truncamento agressivo demais pode omitir a linha exata da falha; padrão de `tool_output_token_limit` varia por catálogo. | **SUSTENTADO INTEGRALMENTE** |
| `CON-13` | `UC-15`, `UC-16` / `FAT-15`, `FAT-16` / `TST-07` | Prompt Caching reduz o custo da entrada repetida em até 95% (20×) no Codex via ChatGPT sem taxa de gravação, mas mutações no prefixo ou compactações precoces reduzem esse reuso. | **Ev:** Rate Card oficial (cached = 5% em GPT-6.2 Sol/Astra; *"Codex does not charge for cache writes"*) [2]; guia oficial de Prompt Caching (*"Keep the prefix unchanged"*; *"Compaction can reduce cache reuse"*) [6]. **Prem:** Turnos consecutivos compartilham prefixo. **Inf:** Estabilidade de prefixo é alavanca central; compactar tarde demais ou cedo demais desperdiça cota. **Conc:** Congelar prefixo em tarefas acopladas e manter gatilho de compactação alto (ex.: 80%). | Sessões multi-turno dentro do TTL do cache. | O TTL real e a taxa efetiva de acerto variam conforme ritmo de uso e devem ser auditados em `rollout-*.jsonl`. | **SUSTENTADO INTEGRALMENTE** |
| `CON-14` | `UC-18` / `FAT-18` / `TST-06` | Subagentes combatem *context pollution* em tarefas ruidosas, mas multiplicam o consumo se acionados em tarefas simples. | **Ev:** Docs oficiais de Subagents (isolamento de saídas brutas e *context rot*) e modo Ultra (dispara múltiplos subagentes) [9]. **Prem:** Cada subagente paga contexto e chamadas próprias. **Inf:** Só há economia líquida quando o ruído evitado na thread principal supera o custo do subagente. **Conc:** Proibir em tarefas simples; delegar buscas/logs volumosos a subagentes econômicos. | Explorações amplas, logs extensos ou tarefas paralelizáveis. | **Não há benchmark oficial** fixando o limiar exato em tokens para retorno positivo de subagentes. | **SUSTENTADO PARCIALMENTE** |
| `CON-15` | `UC-20`, `UC-21` / `FAT-20`, `FAT-21` / `TST-08` | Uso concorrente no pool compartilhado (ChatGPT Work, revisões GitHub, Sites), auto-review e hooks sem teto consomem a mesma cota ou saturam a janela silenciosamente. | **Ev:** Docs oficiais de Pricing/Sites (pool compartilhado) [14], docs de auto-review (chamadas extras) [30] e docs de Hooks (limite 0 sem teto pode encher a janela) [45]. **Prem:** O consumo da conta não vem apenas do prompt visível no VS Code. **Inf:** Ignorar essas fontes distorce medições e esgota a franquia inesperadamente. **Conc:** Isolar testes e auditar hooks/revisões automáticas. | Contas ChatGPT com Work/GitHub/Sites ou plugins com hooks. | Em ambientes corporativos, políticas de auto-review podem ser obrigatórias. | **SUSTENTADO INTEGRALMENTE** |
| `CON-16` | `UC-22` / `FAT-22` / `TST-08` | `[EXCLUSIVO API]` A cobrança por chave de API possui regras próprias (cache-write 30m/12h oficial; sobretaxa > 272K e +10% residência relatados em compilações) que não se aplicam ao login ChatGPT. | **Ev:** Página oficial de preços Codex (*"API prices don't estimate included tasks"*) [14], tabela oficial API (cache-write 30m/12h) [21], Rate Card ChatGPT (sem cache-write) [2] e compilações de dez/2026 (limiar 272K e +10% residência) [4]. **Prem:** Regimes de cobrança são separados. **Inf:** Misturar regras leva a decisões erradas. **Conc:** Segregar estritamente regras de API e impor barreira `< 272K` somente sob chave de API. | Migração ou uso híbrido com chave de API paga. | Tarifas da API e limiares de contexto longo estão sujeitos a alteração pela OpenAI. | **SUSTENTADO INTEGRALMENTE** (segregação e cache-write) / **SUSTENTADO PARCIALMENTE** (sobretaxa 272K e +10% via compilações secundárias) |
| `CON-17` | Transversal (`REQ-02`, `REQ-03`, `REQ-10`, `REQ-13`) | A fórmula interna que converte tokens em % da franquia incluída e o preço padrão em USD por crédito são opacos; a medição local de `rollout-*.jsonl` + `I_cred` + `Δ%janela` é o melhor método honesto disponível. | **Ev:** Docs oficiais de Pricing divulgam apenas faixas estimadas de mensagens (*"not fixed message limits"*) [14]; análise de dez/2026 aponta ausência de preço público único por crédito [8]; issue `#19022` e registros locais documentam `token_count` e `rate_limits` em `rollout-*.jsonl` [17]. **Prem:** Não é permitido fabricar precisão. **Inf:** Medição empírica local combinada com taxa oficial em créditos substitui palpites. **Conc:** Usar os 4 vetores de medição e nunca alegar % de franquia sem observar `Δ%janela`. | Login ChatGPT em ambiente local com gravação de sessão ativa (sem `--ephemeral`). | Sujeito a revisão caso a OpenAI publique tabela direta de conversão de franquia no futuro. | **NÃO DOCUMENTADO** (sobre a fórmula interna) / **SUSTENTADO INTEGRALMENTE** (sobre a deficiência e o método de observação) |

### Registro explícito de limitações materiais e itens não verificados

Para garantir transparência total, permanecem formalmente classificados como **NÃO DOCUMENTADO** ou **NÃO VERIFICADO**:

1. **Conversão exata tokens → % da franquia de 5 horas e semanal (`NÃO DOCUMENTADO`):** A OpenAI não divulga o orçamento interno exato em tokens ou créditos contido na franquia incluída de Plus, Pro ou Business [8]. Por isso, o método combina contagem exata de tokens, `I_cred` e observação empírica de `Δ%janela`.
2. **Multiplicador exato de sobrecusto de tarefas Codex Cloud vs. Local (`NÃO DOCUMENTADO`):** A documentação confirma que tarefas em nuvem podem consumir mais da franquia [14], sem publicar um fator numérico fixo.
3. **Taxa efetiva de acerto de cache e redução real de `T(a)` no projeto específico do usuário (`NÃO VERIFICADO`):** Só poderá ser comprovada após as primeiras ações reais do projeto no ambiente do usuário por meio de `TST-06` e `TST-07` sobre os arquivos `rollout-*.jsonl`.
4. **Comportamento exato de anexação automática de abas abertas na build local da extensão VS Code (`NÃO VERIFICADO`):** Deve ser confirmado localmente na Etapa 0 (`TST-01`) e na auditoria do primeiro evento `token_count` da Ação 1.
5. **Políticas administrativas ativas em contas Business, Enterprise ou Edu (`NÃO VERIFICADO`):** Liberação de modelos GPT-6.2, permissões de Ultrafast, limites mensais por usuário e políticas de auto-review dependem da configuração definida pelo administrador da organização [30].

---

## Instruções de Aplicação desde a Primeira Ação de um Projeto

Este guia prático (Entregável `ENT-011`) permite aplicar o método **antes de existir qualquer código, backlog, arquitetura ou documento do projeto**, cumprindo integralmente o princípio de não circularidade e o uso exclusivo de entradas iniciais mínimas.

### Etapa 0 — Levantamento direto do ambiente sem gastar tokens (executar uma única vez)

Antes de enviar qualquer pedido ao Codex no VS Code, execute estas cinco verificações locais (custo = **0 tokens**):

1. **Confirme autenticação, plano e cota inicial:** Na barra lateral do Codex no VS Code, execute `/usage` (ou verifique no menu da conta) para confirmar o login com sua conta ChatGPT, identificar o plano ativo (Plus, Pro, Business etc.) e anotar o percentual inicial da franquia e o horário de reset [16].
2. **Inspecione versão e configuração atual:** No terminal integrado do VS Code, consulte a versão instalada (`codex --version`, caso use o CLI) e abra `~/.codex/config.toml` (no Windows: `%USERPROFILE%\.codex\config.toml`) [43]. Se o arquivo já existir, salve uma cópia de segurança (`config.toml.bak`) antes de qualquer edição.
3. **Configure o perfil base enxuto em `~/.codex/config.toml`:** Ajuste o arquivo para adotar o modelo cotidiano disponível no seu plano (como `gpt-6.2-sol` ou `gpt-6.1-sol`) [13], mantenha a velocidade em **Standard** (sem ativar `/fast` ou `/ultrafast`) [30], preserve `web_search = "cached"` (ou desativado quando não precisar de busca externa) [13], defina o gatilho de compactação pós-turno em patamar alto (como `model_post_turn_compact_threshold_percent = 80`, seguindo o exemplo oficial para preservar o prompt cache) [7], configure `tool_output_token_limit` de modo proporcional aos logs do seu ambiente (calibrando via `TST-06` caso saídas extensas ocorram) [13], comece com **zero servidores MCP** habilitados e certifique-se de que nenhum hook possua limite 0 sem teto estrito no script [11].
4. **Reinicie a extensão do VS Code e valide o carregamento (`TST-01`):** Após salvar `config.toml`, reinicie a extensão e execute `/status` e `/mcp verbose` no Codex para confirmar que modelo, contexto e ferramentas carregados correspondem exatamente ao configurado [16].
5. **Mantenha o repositório limpo de artefatos prematuros:** Não crie `AGENTS.md`, Skills, backlog completo nem documentos extensos de arquitetura antes da primeira ação real. Cada artefato só será criado se uma ação concreta provar sua necessidade, já nascendo sob o tratamento mínimo suficiente.

### Etapa 1 — Execução da Primeira Ação real (A₀ = {A₁}) sob tratamento

Crie um arquivo local simples de controle (editado fora do Codex, custo = **0 tokens**) com uma tabela progressiva contendo: `ID da Ação | Descrição | Portão Pré-Ação (S/N) | Modelo / Esforço / Vel | Tentativas | Tokens (In fresco / Cache / Out / Raciocínio) | I_cred | Δ%janela | Suficiência S1–S5`. Para executar a **Ação 1** (por exemplo, formalizar o escopo mínimo da primeira entrega ou criar o primeiro módulo executável):

1. **Reúna apenas as entradas mínimas:** o resultado pretendido do projeto em poucas linhas, as restrições já decididas pelo usuário e o objetivo exato da Ação 1.
2. **Aplique as 12 verificações do Portão Prospectivo (`PRO-PRE-ACAO`):** confirme que a ação é necessária, selecione GPT-6.2 Sol (ou GPT-6 Luna se for tarefa mecânica simples) em velocidade Standard e modo Local, fixe o formato curto de saída e defina o oráculo de verificação.
3. **Envie o prompt no formato estruturado de 4 blocos:** comece pelo **Objetivo verificável** (o que precisa ficar pronto agora), seguido pelo **Escopo e contexto indispensável** (somente o delta que o Codex não sabe), pelas **Restrições invioláveis** (por exemplo: não criar documentação extensa, não instalar dependências sem aprovação, não editar arquivos fora do escopo) e pelo **Formato mínimo de saída** (resposta concisa + comando exato de verificação).
4. **Monitore e aplique a condição de parada:** se o Codex desviar do escopo, intervenha cedo (`steer`) ou interrompa o turno; não ultrapasse o limite prático de 2 tentativas corretivas na mesma thread [37].
5. **Verifique suficiência (`S1–S5`) e registre o consumo real:** valide o resultado contra o oráculo. Em seguida, consulte o arquivo mais recente em `~/.codex/sessions/YYYY/MM/DD/rollout-*.jsonl` (além de `/status`), extraia `last_token_usage` (`input_tokens - cached_input_tokens`, `cached_input_tokens`, `output_tokens`, `reasoning_output_tokens`) e `rate_limits` agrupado por `window_minutes`, e preencha a linha da Ação 1 na tabela de cobertura progressiva [17].
6. **Faça a higiene de contexto para a Ação 2 (`A₁ → A₂`):** se a Ação 2 trabalhar diretamente sobre os mesmos arquivos recém-editados, prossiga na mesma thread para capturar o desconto de 95% do Prompt Caching [2]; se mudar de módulo ou fase, execute `/new`, leve apenas o resumo mínimo da evidência validada e submeta a Ação 2 ao mesmo portão prospectivo, mantendo **Cobertura = 100%** até o encerramento do projeto.

### Regra de crescimento orgânico dos artefatos de apoio

A partir da Ação 2, só introduza artefatos de customização do Codex quando houver evidência concreta de retorno líquido positivo (`B + ∑O(a) < ∑C(a)`):

- **Crie `AGENTS.md` conciso** somente na primeira vez em que você precisar repetir o mesmo comando de build/teste ou a mesma regra de projeto em duas ações distintas [10].
- **Crie uma Skill** somente quando um fluxo multi-etapas específico se repetir a partir da terceira ocorrência e não se aplicar a todas as tarefas do repositório [12].
- **Conecte um servidor MCP** somente quando uma ação concreta exigir acesso a um sistema externo cujo manuseio manual geraria mais erros ou retrabalho, restringindo imediatamente suas ferramentas por meio de `enabled_tools` [11].

Seguindo essa disciplina desde a primeira ação, nenhum artefato nasce sem tratamento, o custo de inicialização `B` permanece próximo de zero em tokens, cada medição se apoia em registros reais sem precisão fictícia e todas as decisões técnicas permanecem rastreáveis às evidências verificadas.

---

### Referências citadas

1. [Reasoning models | OpenAI API](https://developers.openai.com/api/docs/guides/reasoning)
2. [ChatGPT Rate Card (Business, Enterprise/Edu credit-based pricing) — OpenAI Help Center](https://help.openai.com/en/articles/11481834-chatgpt-rate-card-business-enterpriseedu-credit-based-pricing)
3. [Codex Pricing (December 2026): Every Plan, Usage Limit and Details — AI Eating The World](https://www.aieatingtheworld.com/articles/codex-pricing)
4. [OpenAI Codex Pricing (2026): Plans, Usage Limits & API Costs — Replicas](https://replicas.dev/resources/codex-pricing)
5. [GPT-6.2 Sol Ultrafast: 4.5× Speed for 6× the Allowance — OrcaRouter](https://www.orcarouter.ai/blog/gpt-6-2-sol-ultrafast-pro-200-allowance)
6. [Custom instructions with AGENTS.md — ChatGPT Learn](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
7. [Prompt caching | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching)
8. [Codex pricing for teams: plans, limits and API costs — Moring AI](https://www.moring.ai/blogs/codex-pricing-for-teams/)
9. [Subagents — ChatGPT Learn](https://learn.chatgpt.com/docs/agent-configuration/subagents)
10. [Customization — ChatGPT Learn](https://learn.chatgpt.com/docs/customization/overview)
11. [Model Context Protocol — ChatGPT Learn](https://learn.chatgpt.com/docs/extend/mcp)
12. [Build skills — ChatGPT Learn](https://learn.chatgpt.com/docs/build-skills)
13. [Configuration Reference — ChatGPT Learn](https://learn.chatgpt.com/docs/config-file/config-reference)
14. [Pricing — ChatGPT Learn](https://learn.chatgpt.com/docs/pricing)
15. [Advanced Configuration | ChatGPT Learn](https://learn.chatgpt.com/docs/config-file/config-advanced)
16. [Slash commands — ChatGPT Learn](https://learn.chatgpt.com/docs/reference/slash-commands)
17. [Issue #19022: Surface reasoning_output_tokens in turn.completed.usage — GitHub openai/codex](https://github.com/openai/codex/issues/19022)
18. [Analyze your Codex Usage — Reddit r/codex](https://www.reddit.com/r/codex/comments/1vrlbfd/analyze_your_codex_usage/)
19. [tibo-reset-codex Skill | AI SkillHub — Baizhi Cloud](https://baizhi.cloud/landing/skillhub/detail/daymade/claude-code-skills/tibo-reset-codex)
20. [How Codex token usage is calculated — AgentsTrack](https://agentstrack.ai/guides/codex-token-usage-rollout)
21. [Pricing | OpenAI API](https://developers.openai.com/api/docs/pricing)
22. [What's new — OpenAI Codex / ChatGPT Learn](https://developers.openai.com/codex/whats-new)
23. [Codex | AI Coding Partner from OpenAI](https://openai.com/codex/)
24. [Codex usage limits: 5-hour and weekly windows — Kunavo](https://kunavo.com/guides/codex-usage-limits)
25. [Models — ChatGPT Learn](https://learn.chatgpt.com/docs/models)
26. [Glossary — ChatGPT Learn](https://learn.chatgpt.com/docs/glossary)
27. [Issue #5276: Add reasoning token usage on json output — GitHub openai/codex](https://github.com/openai/codex/issues/5276)
28. [Developer commands | ChatGPT Learn](https://learn.chatgpt.com/docs/developer-commands)
29. [Codex CLI Slash Commands: All 58 (2026) — Developers Digest](https://www.developersdigest.tech/reference/codex/slash-commands)
30. [llms-full.txt — ChatGPT Learn](https://learn.chatgpt.com/docs/llms-full.txt)
31. [Codex App Server | ChatGPT Learn](https://learn.chatgpt.com/docs/app-server)
32. [A practical guide to OpenAI Codex integrations with VS Code (2026) — eesel AI](https://www.eesel.ai/blog/openai-codex-integrations-with-vs-code)
33. [Codex for VS Code Configuration Guide — Ace Data Cloud](https://platform.acedata.cloud/documents/codex-vscode-integration)
34. [Codex IDE extension slash commands — ChatGPT Learn](https://learn.chatgpt.com/docs/ide/slash-commands)
35. [VSC Codex extension not working — OpenAI Developer Community](https://community.openai.com/t/vsc-codex-extension-not-working/1371125)
36. [Issue #2: Support Codex CLI sessions via a source adapter layer — GitHub hindcast](https://github.com/karanb192/hindcast/issues/2)
37. [Settings — ChatGPT Learn](https://learn.chatgpt.com/docs/reference/settings)
38. [Agent approvals & security | ChatGPT Learn](https://learn.chatgpt.com/docs/agent-approvals-security)
39. [Governance — ChatGPT Learn](https://learn.chatgpt.com/docs/enterprise/governance)
40. [Fast and Ultrafast modes — ChatGPT Learn](https://learn.chatgpt.com/docs/agent-configuration/speed)
41. [Codex IDE extension — ChatGPT Learn](https://learn.chatgpt.com/docs/codex/ide)
42. [Configure Codex with Amazon Bedrock | OpenAI Help Center](https://help.openai.com/en/articles/20001253-configure-codex-with-amazon-bedrock)
43. [Codex CLI Custom Provider Setup (config.toml) — WorldRouter](https://router.worldclaw.ai/docs/cli/codex)
44. [Issue #24718: Codex Desktop startup rewrites config.toml and removes user blocks — GitHub openai/codex](https://github.com/openai/codex/issues/24718)
45. [Hooks — ChatGPT Learn](https://learn.chatgpt.com/docs/hooks)
46. [Isolating Chats/Tasks per project/workspace in VS Code — Reddit r/codex](https://www.reddit.com/r/codex/comments/1uwgwws/isolating_chatstasks_per_projectworkspace_in/)
47. [GPT-6.2 — ChatGPT Learn](https://learn.chatgpt.com/docs/whats-new/gpt-62-astra-sol)
48. [Prompt cache diagnostics | OpenAI API](https://developers.openai.com/api/docs/guides/prompt-caching/diagnostics)
49. [Codex — Developer Roadmaps](https://roadmap.sh/codex)
50. [Automation payloads — OpenClaw Docs](https://docs.openclaw.ai/automation/cron-jobs/payloads)
51. [Skills & Plugins | ChatGPT Learn](https://learn.chatgpt.com/docs/skills-and-plugins)
52. [Memories | ChatGPT Learn](https://learn.chatgpt.com/docs/customization/memories)
53. [Sample Configuration — ChatGPT Learn](https://learn.chatgpt.com/docs/config-file/config-sample)
54. [Usage and cost — ChatGPT Learn](https://learn.chatgpt.com/docs/sites/usage-and-cost)
55. [GPT-6.2 Pricing: API, Plans, Real Costs — Zentor Blog](https://zentor.ai/blog/gpt-6-2-pricing)
56. [ChatGPT Work: usage and cost — OpenAI Developers](https://developers.openai.com/codex/enterprise/chatgpt-work-usage-and-cost)


