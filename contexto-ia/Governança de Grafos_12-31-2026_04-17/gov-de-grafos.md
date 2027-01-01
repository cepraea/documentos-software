---
id: DOC-006
type: guia
status: em-revisao
version: 1.0.0
system: validacao-textual
owner: "[DEFINIR: responsável pela manutenção]"
tags:
  - historico-conversacional
  - rastreabilidade
aliases: []
title: "Governança de Grafos"
created: 2026-12-29T13:31:28.000Z
updated: 2026-12-31
source_updated: 2026-12-29T21:33:44.000Z
exported: 2026-12-31T07:17:49.335Z
models: ["gemini-4-neon"]
source: "https://gemini.google.com/app/4bdc7fb26c5ab9f5"
platform: "Gemini"
---

# Governança de Grafos

> Navegação analítica: [Registro de mensagens](./registro-historico-mensagens.yml) · [Catálogo de assuntos](../catalogo-assuntos-canonicos.yml)

---

<a id="msg-u-0001"></a>
## MSG-U-0001 — Utilizador — source #1 — 2026-12-29T10:31

## #1 · Utilizador · 12/29/2026, 10:31

<a id="assunto-ass-0001"></a>
**Assunto [grafo/rastreabilidade]: Justificação das afirmações**

Explique detalhadamente, justificando as afirmações

---

<a id="msg-ia-0001"></a>
## MSG-IA-0001 — IA (Gemini) — source #2 — responde a MSG-U-0001 — 2026-12-29T10:31

## #2 · Gemini · 12/29/2026, 10:31 · gemini-4-neon

<a id="assunto-ass-0002"></a>
**Assunto [grafo/rastreabilidade]: Origem do diagnóstico de rastreabilidade**

O [trecho selecionado](../arquitetura-chatgpt/analise-validacao-textual.md#parecer_técnico_análise_do_diagrama_de_rastreabilidade_bidirecional) sintetiza o diagnóstico central do parecer: o diagrama atual é uma boa fundação conceitual para rastreabilidade, mas ainda é **insuficiente como especificação normativa** porque deixa margem para ambiguidade interpretativa, falhas silenciosas de integridade e explosão de contexto nos agentes de IA.

Abaixo está o detalhamento de cada afirmação e as justificativas técnicas que a sustentam, com base nos achados estruturais e nas simulações apresentadas na análise.

---

<a id="assunto-ass-0003"></a>
#### Por que os cinco componentes são prioritários

<a id="assunto-ass-0004"></a>
##### 1. Dicionário semântico dos registros e relacionamentos
**O que define:** o significado normativo, o escopo e as fronteiras exatas de cada um dos 15 tipos de registro (`NEC`, `PRB`, `MOT`, `EVI`, `JUS`, `REQ`, `DEC`, `ARQ`, `CON`, `INT`, `CAC`, `ACA`, `IMP`, `VER`, `VAL`) e dos 14 pares de relacionamentos (28 denominações diretas e inversas).

**Justificativa:**
* **Sobreposição conceitual no diagrama:** as siglas aparecem sem definição oficial embutida, e vários pares têm fronteiras tênues — como `NEC` (necessidade) vs. `PRB` (problema), `MOT` (motivação) vs. `JUS` (justificativa), `EVI` (evidência) vs. `JUS`, `CON` vs. `INT`, `ACA` vs. `IMP`, `VER` vs. `VAL`, além dos predicados `origina` vs. `motiva` e `especifica` vs. `determina`.
* **Risco operacional:** sem definições rígidas, o determinismo cai. Agentes de IA (ou humanos em momentos diferentes) classificam o mesmo fato sob tipos distintos, fragmentando o histórico e quebrando filtros determinísticos de busca (impactando diretamente **D02** e **D04**).

---

<a id="assunto-ass-0005"></a>
##### 2. Matriz normativa das combinações permitidas e suas cardinalidades
**O que define:** quais triplas exatas `(Origem, Predicado, Destino)` são válidas (e seus inversos) e quais são as quantidades mínimas e máximas de vínculos exigidos por tipo de registro (cardinalidade).

**Justificativa:**
* **Ambiguidade de nós agrupados:** no diagrama, origens e destinos convergem em nós intermediários de relacionamento, o que gera **44 combinações diretas** (88 contando os inversos) por combinação cruzada. O próprio diagrama precisou criar uma exceção explícita para bloquear `PRB → origina → ACA`, evidenciando que a leitura visual por si só não garante quais cruzamentos são realmente normativos.
* **Múltiplos predicados entre o mesmo par de tipos:** dois pares aceitam mais de uma relação direta — `NEC` para `ACA` (`origina` ou `motiva`) e `ARQ` para `IMP` (`especifica` ou `determina`). Por isso, validar apenas se um ID aponta para outro não basta; a regra precisa operar sobre a tripla completa.

<a id="assunto-ass-0006"></a>
**Assunto [grafo/cardinalidade]: Ausência de mínimos por tipo**

* **Vazio de obrigatoriedade (cardinalidade):** o diagrama não define regras mínimas de existência — por exemplo, se todo `REQ` aprovado exige uma origem (`NEC`/`PRB`), se toda `IMP` precisa apontar para `REQ`/`DEC`, se uma `DEC` pode existir sem fundamentação ou se uma lacuna (`LAC`) aberta bloqueia a implementação. Sem isso, o agente decide por conta própria o que vincular.

---

<a id="assunto-ass-0007"></a>
##### 3. Contrato de auditoria da Etapa 7
**O que define:** o conjunto formal de regras verificáveis que a Etapa 7 deve executar para aprovar ou reprovar o grafo, expandindo a checagem de simples reciprocidade para um pacote de integridade completo (como os controles propostos `AUD-01` a `AUD-14`).

**Justificativa:**

<a id="assunto-ass-0008"></a>
**Assunto [grafo/reciprocidade]: Falhas que escapam à reciprocidade**

* **Ambiguidade formal na reciprocidade:** escrever `A → B` e `B ← A` sem o nome da relação representa a mesma orientação, não duas declarações distintas. A integridade precisa ser formalizada com predicados explícitos: $(A, r, B) \iff (B, r^{-1}, A)$, garantindo que o inverso $r^{-1}$ seja o par exato de $r$.
* **Reciprocidade isolada falha em 50% dos cenários críticos:** na simulação de 8 cenários da análise, a regra de reciprocidade sozinha **aprovou indevidamente 4 casos problemáticos**:
  * Vínculo simétrico entre tipos incompatíveis;
  * Registro completamente isolado (órfão, sem nenhum vínculo);
  * Subgrafo fechado entre si, mas desconectado de qualquer origem legítima;
  * Cadeia formalmente conectada, porém sem evidência real de execução.

<a id="assunto-ass-0009"></a>
**Assunto [grafo/ciclos]: Distinção entre ciclos semânticos e de dependência**

* **Existência de ciclos diretos:** 7 tipos (`PRB`, `ACA`, `EVI`, `DEC`, `ARQ`, `REQ`, `IMP`) formam ciclos mesmo olhando apenas arestas diretas. O contrato de auditoria precisa separar **ciclos semânticos aceitáveis** (grafo de conhecimento) de **ciclos bloqueantes** (grafo de dependências e fluxo de execução), impedindo travamentos ou precedências impossíveis.

---

<a id="assunto-ass-0010"></a>
##### 4. Política de recuperação seletiva por natureza da tarefa
**O que define:** regras determinísticas indicando, conforme o tipo de tarefa solicitada ao agente, quais tipos de registro, relações, estados, versões e profundidade de navegação entram no contexto inicial — e quando é permitido expandir esse conjunto (divulgação progressiva).

**Justificativa:**

<a id="assunto-ass-0011"></a>
**Assunto [grafo/alcance]: Expansão a partir de um requisito**

* **Risco de explosão de contexto em 2 saltos:** a simulação estrutural a partir de um único requisito (`REQ`) mostrou que a navegação bidirecional irrestrita atinge rapidamente todo o modelo:

| Profundidade | Cobertura dos tipos da cadeia |
| :--- | :--- |
| **0 passos** | 1 tipo (`REQ`) — **6,7%** |
| **1 passo** | 8 tipos acumulados — **53,3%** |
| **2 passos** | 15 tipos acumulados — **100%** |

<a id="assunto-ass-0012"></a>
**Assunto [grafo/ciclos]: Prevenção de releituras no grafo**

* **Proteção contra loops e excesso de tokens:** além da rápida expansão de tipos, a presença de ciclos exige rastreamento de nós já visitados para evitar releituras redundantes. Sem uma política por tarefa, o agente puxa contexto irrelevante, eleva custo/latência e viola as decisões de seleção determinística (**D02**), divulgação progressiva (**D03**) e restrição de acesso (**D05**).

---

<a id="assunto-ass-0013"></a>
##### 5. Contrato de produção, armazenamento e verificação das evidências
**O que define:** o que conta como evidência válida (`EVI`), como ela deve ser produzida e armazenada, e como se vincula obrigatoriamente às verificações (`VER`) e validações (`VAL`).

**Justificativa:**
* **Quebra na cadeia de comprovação:** no diagrama atual, uma ação (`ACA`) pode produzir uma evidência (`EVI`), mas **não existe vínculo direto** conectando `VER` (verificação) ou `VAL` (validação) a `EVI`.

<a id="assunto-ass-0014"></a>
**Assunto [governanca/veracidade-conclusao]: Risco de declarar conclusão sem prova**

* **Vulnerabilidade a falsas conclusões por IA:** essa lacuna permite que um agente registre que uma verificação ou validação foi concluída sem apontar qual artefato concreto comprova a execução. Isso compromete diretamente o requisito **A31.13** (prevenção de falsas declarações de conclusão) e o princípio de verificação independente (**D06**).

---

<a id="assunto-ass-0015"></a>
#### A tese central: rastreabilidade abrangente vs. recuperação seletiva

> *"A rastreabilidade deve ser abrangente, enquanto a recuperação do conhecimento deve ser seletiva."*

Essa conclusão resolve uma tensão estrutural da arquitetura de **Contexto Mínimo e Suficiente**:

* **Por que a rastreabilidade precisa ser abrangente:** o cofre de conhecimento funciona como memória institucional e trilha de auditoria. Ele precisa registrar toda a cadeia causal (necessidades, decisões, versões substituídas, contradições, lacunas e evidências) para permitir reconstruir o porquê de qualquer escolha técnica, inclusive anos depois. Se a gravação for rasa, a governança se perde.

<a id="assunto-ass-0016"></a>
**Assunto [contexto/efeito-tokens-acuracia]: Atribuição inicial de ganho de eficiência**

* **Por que a recuperação precisa ser seletiva:** o modelo de linguagem não precisa — e não deve — enxergar o grafo inteiro para executar uma tarefa pontual. Como o grafo alcança 100% dos tipos de registro em apenas dois saltos bidirecionais, entregar tudo o que está conectado sobrecarrega a janela de contexto, aumenta o consumo de tokens (conflitando com o ganho de eficiência observado na análise anterior do próprio parecer) e dilui o foco do agente.

<a id="assunto-ass-0017"></a>
**Assunto [contexto/selecao]: Separação das camadas de consulta**

Na prática, a arquitetura precisa separar quatro camadas distintas no uso do grafo: o que **existe** registrado (abrangente), o que é **permitido consultar**, o que é **obrigatório para aquela tarefa** e o que é **efetivamente entregue** ao agente naquele turno.

---

<a id="msg-u-0002"></a>
## MSG-U-0002 — Utilizador — source #3 — responde a MSG-IA-0001 — 2026-12-29T14:43

## #3 · Utilizador · 12/29/2026, 14:43

<a id="assunto-ass-0018"></a>
**Assunto [contexto/fontes]: Influência das sete guias compartilhadas**

Analise o impacto gerado pelo conteúdo das 7 guias compartilhadas, na resposta anterior

---

<a id="msg-ia-0002"></a>
## MSG-IA-0002 — IA (Gemini) — source #4 — responde a MSG-U-0002 — 2026-12-29T14:43

## #4 · Gemini · 12/29/2026, 14:43 · gemini-4-neon

<a id="assunto-ass-0019"></a>
**Assunto [contexto/fontes]: Concentração da resposta em uma fonte**

O compartilhamento simultâneo das 7 guias teve um **balanço líquido negativo de eficiência**: cerca de **85% a 90% da resposta anterior** apoiou-se exclusivamente na **Guia 1** (o parecer do ChatGPT), enquanto as outras 6 guias trouxeram contribuições apenas pontuais ou nulas, elevaram a redundância, provocaram **truncamento por tamanho em todas as 7 guias** e favoreceram um deslize sutil de atribuição entre pareceres.

| Guia compartilhada | Impacto | Papel efetivo na resposta |
| :--- | :--- | :--- |
| **1. ChatGPT (`Análise validação textual`)** | **Alto (primário)** | Base do diagrama, dos 5 itens e da tese central |
| **2. Google Docs (`GitHub - Arquitetura Repo`)** | **Nulo no conteúdo** | Truncada antes do texto; só entrou no chip final |
| **3. `arquitetura-contexto-minimo.md`** | **Baixo / conceitual** | Enquadramento de cofre vs. entrega seletiva |
| **4. `arquitetura-contexto-minimo.pdf`** | **Zero (duplicada)** | Cópia exata da Guia 3; apenas gerou volume |
| **5. `parecer-contexto-codex-claude-code.pdf`** | **Baixo / ruído** | Pano de fundo de tokens; gerou imprecisão na tese |
| **6. `analise-validacao-textual.md`** | **Pontual + ruído** | Definição de `A31.13`; muito texto fora de escopo |
| **7. `Texto colado(20261228-032344).txt`** | **Quase nulo** | Eco indireto de Divulgação Progressiva |

---

<a id="assunto-ass-0020"></a>
#### Impacto detalhado por guia

<a id="assunto-ass-0021"></a>
##### 1. ChatGPT — `Análise validação textual` (guia ativa)
Foi a fonte determinante da resposta anterior. Dela vieram o diagrama Mermaid completo (os 15 tipos de registro, os 14 pares de relacionamentos e a exceção explícita de `PRB → origina → ACA`), o início do parecer técnico e a captura visual do encerramento (tabela de avaliação, os 5 componentes prioritários e a frase central sobre rastreabilidade abrangente vs. recuperação seletiva).

<a id="assunto-ass-0022"></a>
**Assunto [contexto/janela]: Limite da leitura da guia ativa**

**Efeito colateral:** no estado atual do contexto compartilhado, o texto dessa guia está **truncado logo na seção 2.1 (`Inventário quantitativo`)**. Isso significa que justificativas específicas usadas na resposta anterior — como `AUD-01` a `AUD-14`, a simulação de 8 cenários (4 aprovados indevidamente) e a tabela de cobertura em 0, 1 e 2 passos — dependem do trecho intermediário dessa guia que deixa de ficar auditável quando o volume total das 7 guias comprime a janela disponível.

<a id="assunto-ass-0023"></a>
##### 2. Google Docs — `GitHub - Arquitetura Repo`
**Impacto técnico: zero.** O texto capturado da guia foi truncado ainda na barra de ferramentas e no cabeçalho do editor (mostrando apenas o título e a menção `"Guias no documento / Governança"`), sem entregar nenhum parágrafo do documento. O único efeito observável na resposta anterior foi o aproveitamento do título da guia para sugerir uma comparação no primeiro botão de próximo passo.

<a id="assunto-ass-0024"></a>
##### 3. `arquitetura-contexto-minimo.md` e 4. `arquitetura-contexto-minimo.pdf`
Ambas representam o **mesmo documento** (`ARQ-CMS-000`, Proposta `0.1.0`, truncadas na seção 07).
* **Contribuição real:** reforçaram o enquadramento final da resposta anterior ao distinguir o cofre (memória oficial) da entrega seletiva por tarefa para Codex e Claude Code. Nenhum detalhe técnico exclusivo do documento (como `requires`, hash SHA-256 ou níveis `N0/N1/N2`) foi de fato exigido para justificar os 5 pontos do diagrama.
* **Custo sem benefício:** manter a versão `.md` e a versão `.pdf` abertas ao mesmo tempo **duplicou o consumo de contexto** sem acrescentar um único dado novo.

<a id="assunto-ass-0025"></a>
##### 5. `parecer-contexto-codex-claude-code.pdf` (`PT-CMS-001`)
Teve impacto baixo nas justificativas diretas, mas introduziu uma **contaminação sutil de premissas** no trecho final da resposta anterior.
* A resposta anterior escreveu: *"aumenta o consumo de tokens (conflitando com o ganho de eficiência observado na análise anterior do próprio parecer)"*.
* Entretanto, o `PT-CMS-001` afirma explicitamente o oposto sobre a arquitetura: os gráficos compararam modelos/agentes no benchmark externo (Codex vs. Claude Code), **não testaram o seletor do projeto** e *"a redução de tokens com esse mecanismo e a preservação da qualidade seguem sem medição no ambiente do projeto"*.

A convivência de dois pareceres distintos no mesmo contexto favoreceu essa generalização imprecisa.

<a id="assunto-ass-0026"></a>
##### 6. `analise-validacao-textual.md`
É a exportação em Markdown do início da **mesma conversa da Guia 1** (`MSG-U-0001` a `MSG-U-0003`, truncada na Etapa 6).
* **Contribuição pontual:** forneceu o enunciado exato de **`A31.13`** (*impedir falsas declarações de conclusão — "diga que fez, porém não fez"*), usado na justificativa do componente 5, além da base das 77 atomicidades.
* **Ruído elevado:** uma fração expressiva do trecho carregado descreve comandos de instalação/upgrade do pacote `.deb` do Obsidian no WSL, `jq` e `cron` (`MSG-U-0003`), completamente alheios ao diagrama analisado.

<a id="assunto-ass-0027"></a>
##### 7. `Texto colado(20261228-032344).txt`
É o relatório de pesquisa anexado na `MSG-U-0001` (truncado em `A24.13`). Não menciona o diagrama Mermaid, a Etapa 7 nem os 15 tipos de registro. Seu papel foi meramente periférico — reforçando conceitos de fundo já presentes na Guia 6 (Divulgação Progressiva e diferença entre instruções textuais probabilísticas e controles determinísticos) — ao custo de aumentar ainda mais o volume total de entrada.

---

<a id="assunto-ass-0028"></a>
#### Efeitos sistêmicos observados

1. **Truncamento em cascata (7 de 7 guias cortadas):** nenhuma guia chegou integralmente. O compartilhamento amplo reduziu a profundidade útil das guias que realmente importavam (especialmente a Guia 1 e a Guia 2).
2. **Baixa relação sinal-ruído por redundância estrutural:** duas guias eram idênticas (`.md` + `.pdf` do `ARQ-CMS-000`) e três pertenciam à mesma linhagem documental (chat ativo + exportação `.md` do mesmo chat + anexo desse chat), somando trechos irrelevantes de ambiente WSL.
3. **Mistura de fontes na síntese:** além da generalização sobre "ganho de eficiência" (misturando o parecer do diagrama com o `PT-CMS-001`), o modelo incorporou referências transversais (`D02`–`D06`, `A31.13`, título do Google Doc) cuja origem não ficou explicitamente separada para o leitor.
4. **Confirmação prática da própria tese analisada:** o comportamento dessa interação reproduz exatamente o risco diagnosticado no parecer — entregar contexto abrangente e redundante não melhora a precisão; ao contrário, comprime o que é essencial por truncamento e aumenta a chance de misturar premissas entre documentos.

<a id="assunto-ass-0029"></a>
**Assunto [contexto/minimo-suficiente]: Suficiência da fonte primária para a explicação**

Para a pergunta anterior (*justificar os 5 pontos e a conclusão do diagrama*), apenas a **Guia 1** (idealmente sem truncamento) e, no máximo, a referência pontual às decisões `D02–D06` e `A31.13` teriam entregado maior precisão e auditabilidade com uma fração do volume.

---

<a id="msg-u-0003"></a>
## MSG-U-0003 — Utilizador — source #5 — responde a MSG-IA-0002 — 2026-12-29T14:47

## #5 · Utilizador · 12/29/2026, 14:47

<a id="assunto-ass-0030"></a>
**Assunto [contexto/minimo-suficiente]: Conjunto mínimo de arquivos para especificação**

Com base no conteúdo das 7 guias atuais, recomende um conjunto mínimo e suficiente de arquivos para manter compartilhado durante a especificação dos 5 componentes prioritários.

---

<a id="msg-ia-0003"></a>
## MSG-IA-0003 — IA (Gemini) — source #6 — responde a MSG-U-0003 — 2026-12-29T14:47

## #6 · Gemini · 12/29/2026, 14:47 · gemini-4-neon

<a id="assunto-ass-0031"></a>
**Assunto [contexto/fontes]: Redução das fontes permanentes**

Para especificar os 5 componentes prioritários sem truncamento nem ruído, o conjunto mínimo e suficiente cai de **7 para 2 guias fixas** — com **1 arquivo auxiliar opcional** (limpo) apenas para referenciar decisões e requisitos específicos.

---

<a id="assunto-ass-0032"></a>
#### Classificação das 7 guias atuais

| Guia | Ação | Motivo |
| :--- | :--- | :--- |
| **1. ChatGPT (`Análise validação textual`)** | **Manter (fixa)** | Fonte primária do diagrama, dos 15 tipos, dos 14 pares e da Etapa 7 |
| **3. `arquitetura-contexto-minimo.md`** | **Manter (fixa)** | Base do `ARQ-CMS-000` (cofre, `N0/N1/N2`, `requires`, SHA-256) em formato limpo |
| **6. `analise-validacao-textual.md`** | **Substituir por extrato** | Útil só por `A31.13` e `D02–D06`; carrega alto ruído de setup WSL/Obsidian |
| **2. Google Docs (`GitHub - Arquitetura Repo`)** | **Desmarcar (ou exportar `.md`)** | A interface do Docs trunca antes do texto; só compensa como arquivo local limpo |
| **4. `arquitetura-contexto-minimo.pdf`** | **Remover** | Cópia exata da Guia 3; apenas dobra o consumo de contexto |
| **5. `parecer-contexto-codex-claude-code.pdf`** | **Remover** | Trata de benchmark externo de tokens (`PT-CMS-001`), fora do escopo normativo |
| **7. `Texto colado(...).txt`** | **Remover** | Pesquisa de base já absorvida nas decisões do projeto; não trata do diagrama |

---

<a id="assunto-ass-0033"></a>
#### O que manter e como ajustar

<a id="assunto-ass-0034"></a>
##### Núcleo permanente (2 guias)
1. **Guia 1 (`ChatGPT — Análise validação textual`):** é o artefato central da tarefa. Reduzir o total de guias compartilhadas libera espaço de janela exatamente para impedir que o texto do parecer volte a ser cortado na seção `2.1`.
2. **Guia 3 (`arquitetura-contexto-minimo.md`):** preferível à versão PDF por ser estruturada, mais enxuta e livre de artefatos de paginação. Garante que as regras de auditoria, recuperação seletiva e armazenamento de evidências nasçam alinhadas ao `ARQ-CMS-000`.

<a id="assunto-ass-0035"></a>
##### Dois ajustes práticos para zerar ruído e truncamento
* **Substituir a Guia 6 por um mini-extrato:** em vez de manter o histórico completo da conversa (que traz comandos de instalação do Obsidian no WSL, `jq` e `cron`), extraia apenas um pequeno bloco de referência com as decisões arquiteturais (**D02–D06**) e os requisitos diretamente citados no parecer (como **A31.13**).
* **Tirar o Google Docs (Guia 2) do compartilhamento direto de aba:** se o documento `GitHub - Arquitetura Repo` contiver convenções de pastas, nomenclatura ou governança que impactem o repositório, baixe-o em **Markdown (`.md`)** e abra o arquivo local no navegador somente na etapa em que precisar mapear os contratos para a estrutura do repositório.

---

<a id="assunto-ass-0036"></a>
#### Aplicação prática: conjunto mínimo por componente

Aplicando a própria tese de **recuperação seletiva por natureza da tarefa** ao seu fluxo de especificação, você nem precisa manter todas as referências ativas ao mesmo tempo:

| Componente em foco | Conjunto mínimo recomendado |
| :--- | :--- |
| **1. Dicionário semântico** | **Guia 1** (+ extrato de `D02` e `D04`) |
| **2. Matriz normativa e cardinalidades** | **Guia 1** |
| **3. Contrato de auditoria (Etapa 7)** | **Guia 1** + **Guia 3 (`.md`)** |
| **4. Política de recuperação seletiva** | **Guia 1** + **Guia 3 (`.md`)** (+ extrato de `D02`, `D03`, `D05`) |
| **5. Contrato de evidências (`EVI`/`VER`/`VAL`)** | **Guia 1** + **Guia 3 (`.md`)** (+ `A31.13`, `D06` e, se aplicável, `.md` da Guia 2) |

Manter apenas as **Guias 1 e 3** como padrão — trazendo o mini-extrato de decisões/requisitos só nos componentes 1, 4 e 5 — maximiza a profundidade de leitura da análise do diagrama e elimina o risco de mistura de premissas entre pareceres.

---

<a id="msg-u-0004"></a>
## MSG-U-0004 — Utilizador — source #7 — responde a MSG-IA-0003 — 2026-12-29T14:53

## #7 · Utilizador · 12/29/2026, 14:53

<a id="assunto-ass-0037"></a>
**Assunto [grafo/dicionario]: Escopo do dicionário semântico**

Com base nas guias mantidas elabore o dicionário semântico normativo dos 15 tipos de registro e dos 14 pares de relacionamentos, destacando as fronteiras entre conceitos sobrepostos.

---

<a id="msg-ia-0004"></a>
## MSG-IA-0004 — IA (Gemini) — source #8 — responde a MSG-U-0004 — 2026-12-29T14:53

## #8 · Gemini · 12/29/2026, 14:53 · gemini-4-neon

<a id="assunto-ass-0038"></a>
**Assunto [contexto/fontes]: Indisponibilidade de guias relatada pelo Gemini**

Nenhuma guia está compartilhada nesta mensagem — provavelmente, ao reduzir o conjunto de 7 para 2 guias, o compartilhamento das abas acabou desativado antes do envio.

<a id="assunto-ass-0039"></a>
**Assunto [grafo/dicionario]: Informações ausentes para a definição normativa**

Para elaborar um **dicionário semântico normativo** fiel ao seu modelo sem inventar rótulos, faltam dados que não constam no histórico da conversa:

* **Os 14 pares completos de relacionamentos (28 nomes diretos e inversos):** no histórico anterior apareceram apenas 4 predicados citados pontualmente (`origina`, `motiva`, `especifica`, `determina`).
* **A nomenclatura exata de parte das 15 siglas:** o histórico traz as 15 siglas (`NEC`, `PRB`, `MOT`, `EVI`, `JUS`, `REQ`, `DEC`, `ARQ`, `CON`, `INT`, `CAC`, `ACA`, `IMP`, `VER`, `VAL`), mas sem a expansão oficial de itens como `CON`, `INT` e `CAC` (nem a confirmação de como `LAC` se enquadra no diagrama).
* **O texto das guias mantidas:** tanto o parecer/diagrama da guia do ChatGPT quanto as definições do `arquitetura-contexto-minimo.md` (`ARQ-CMS-000`).

<a id="assunto-ass-0040"></a>
**Assunto [contexto/fontes]: Recuperação das fontes necessárias**

**Como prosseguir:** compartilhe novamente apenas as **2 guias mantidas** (`Análise validação textual` no ChatGPT e `arquitetura-contexto-minimo.md`) — ou cole diretamente o bloco **Mermaid** do diagrama aqui (com o extrato de `D02` e `D04`, se quiser amarrá-los já nesta etapa). Assim que o contexto estiver visível, gero o dicionário completo com definições normativas, critérios de inclusão/exclusão, os 14 pares direto/inverso e as fronteiras entre todos os conceitos sobrepostos.

---

<a id="msg-u-0005"></a>
## MSG-U-0005 — Utilizador — source #9 — responde a MSG-IA-0004 — 2026-12-29T14:55

## #9 · Utilizador · 12/29/2026, 14:55

<a id="assunto-ass-0041"></a>
**Assunto [contexto/fontes]: Confirmação do compartilhamento**

As guias estão selecionadas e compartilhadas

---

<a id="msg-ia-0005"></a>
## MSG-IA-0005 — IA (Gemini) — source #10 — responde a MSG-U-0005 — 2026-12-29T14:55

## #10 · Gemini · 12/29/2026, 14:55 · gemini-4-neon

<a id="assunto-ass-0042"></a>
**Assunto [grafo/dicionario]: Referências do dicionário proposto**

Este dicionário normativo consolida o diagrama Mermaid e o parecer técnico da guia ativa com os contratos do **ARQ-CMS-000** (Proposta `0.1.0`, especialmente **D02**, **D04**, **D06** e **D08**). Conforme ressalvado na seção `4.4` do parecer, as expansões das siglas partem da interpretação adotada na análise e devem ser ratificadas no glossário oficial do projeto.

---

<a id="assunto-ass-0043"></a>
#### 1. Dicionário dos 15 Tipos de Registro

Cada registro é identificado pela chave única `system + id` (ARQ-CMS-000, parte 03) e classificado em um único tipo normativo.

<a id="assunto-ass-0044"></a>
##### Bloco A — Origem, Demanda e Contexto

<a id="assunto-ass-0045"></a>
**Assunto [grafo/registro/necessidade]: Demanda de valor ou capacidade (NEC)**

* **`NEC` — Necessidade**
  * **Definição normativa:** demanda legítima de negócio, operação ou governança que expressa *o que precisa ser alcançado* ou qual valor deve existir.
  * **Inclui / Exclui:** inclui objetivos e demandas de interesse do responsável; exclui defeitos observados (`PRB`), soluções técnicas (`ARQ`) e especificações testáveis (`REQ`).
  * **Papel no grafo:** ponto de entrada da cadeia (`origina` `REQ` e `ACA`; `motiva` `DEC` e `ACA`) e referência final de validação (`validado_por` `VAL`).

<a id="assunto-ass-0046"></a>
**Assunto [grafo/registro/problema]: Desvio entre estado observado e esperado (PRB)**

* **`PRB` — Problema**
  * **Definição normativa:** desvio, falha, risco, gargalo ou incoerência constatada entre o estado atual e o estado esperado.
  * **Inclui / Exclui:** inclui defeitos de código, lacunas operacionais e falhas expostas em auditoria; exclui desejos futuros sem falha prévia (`NEC`) e argumentos opinativos (`JUS`).
  * **Papel no grafo:** surge de `EVI`, `ACA` ou `VER` (`exposto_por`); `origina` `REQ` e `motiva` `DEC` e `ACA`. **Regra restritiva do diagrama:** `PRB` não `origina` `ACA` diretamente (pode apenas motivá-la).

<a id="assunto-ass-0047"></a>
**Assunto [grafo/registro/motivacao]: Fator que impulsiona uma decisão ou ação (MOT)**

* **`MOT` — Motivação**
  * **Definição normativa:** fator de impulso, contexto estratégico, restrição externa ou razão catalisadora que explica *por que agir ou decidir agora*.
  * **Inclui / Exclui:** inclui pressões de prazo, custo, privacidade ou oportunidade; exclui a demonstração técnica da escolha (`JUS`) e os fatos empíricos (`EVI`).
  * **Papel no grafo:** exclusivamente gatilho deliberativo ou operacional (`motiva` `DEC` e `ACA`).

---

<a id="assunto-ass-0048"></a>
##### Bloco B — Fundamentação e Conhecimento Derivado

<a id="assunto-ass-0049"></a>
**Assunto [grafo/registro/evidencia]: Prova observável de um fato (EVI)**

* **`EVI` — Evidência**
  * **Definição normativa:** dado, artefato, log, medição, saída de comando ou registro observável e verificável de um fato ocorrido.
  * **Inclui / Exclui:** inclui relatórios do verificador independente, diffs, saídas de teste e hashes SHA-256 (ARQ-CMS-000, parte 09); exclui relatos não comprovados de agentes e argumentos interpretativos (`JUS`, `INT`).
  * **Papel no grafo:** `produzido_por` `ACA`; `expoe` `PRB`; `fundamenta` `DEC`, `CON` e `INT`. *(Lacuna crítica pendente: no diagrama atual não há aresta direta ligando `VER` ou `VAL` a `EVI`.)*

<a id="assunto-ass-0050"></a>
**Assunto [grafo/registro/justificativa]: Argumento que sustenta uma escolha (JUS)**

* **`JUS` — Justificativa**
  * **Definição normativa:** encadeamento racional que explica *por que uma escolha, conclusão ou leitura é defensável* diante de alternativas e restrições.
  * **Inclui / Exclui:** inclui análise de trade-offs, critérios de descarte de alternativas e raciocínio normativo; exclui dados brutos (`EVI`) e o impulso inicial (`MOT`).
  * **Papel no grafo:** atua unicamente como base argumentativa (`fundamenta` `DEC`, `CON` e `INT`).

<a id="assunto-ass-0051"></a>
**Assunto [grafo/registro/conclusao]: Síntese analítica encerrada (CON)**

* **`CON` — Conclusão**
  * **Definição normativa:** síntese fechada e objetiva derivada de evidências, justificativas ou arquitetura, com valor de parecer ou fechamento analítico.
  * **Inclui / Exclui:** inclui diagnósticos fechados, resultados de pareceres técnicos e veredictos analíticos; exclui decisões vinculantes (`DEC`) e leituras ainda subjetivas (`INT`).
  * **Papel no grafo:** `fundamentado_por` `EVI`, `JUS` ou `ARQ`; `produzido_por` `ACA`.

<a id="assunto-ass-0052"></a>
**Assunto [grafo/registro/interpretacao]: Atribuição de significado sujeita a revisão (INT)**

* **`INT` — Interpretação**
  * **Definição normativa:** leitura semântica atribuída a um texto, norma, dado ou resultado quando há margem de entendimento ou necessidade de tradução conceitual.
  * **Inclui / Exclui:** inclui leituras provisórias de siglas, inferências sobre documentos externos e hipóteses explicativas; exclui fatos empíricos (`EVI`) e fechamentos homologados (`CON`).
  * **Papel no grafo:** `fundamentado_por` `EVI`, `JUS` ou `ARQ`. Não possui saídas diretas na cadeia principal (evitando que interpretações não ratificadas determinem implementações).

---

<a id="assunto-ass-0053"></a>
##### Bloco C — Especificação, Decisão e Estrutura

<a id="assunto-ass-0054"></a>
**Assunto [grafo/registro/requisito]: Obrigação verificável do sistema ou processo (REQ)**

* **`REQ` — Requisito**
  * **Definição normativa:** especificação verificável de um comportamento, restrição ou propriedade que o sistema ou processo deve satisfazer.
  * **Inclui / Exclui:** corresponde às notas `type: requisito` (ex.: `REQ-022` no ARQ-CMS-000, parte 03); exclui a necessidade bruta (`NEC`) e a lista de passos de execução (`ACA`).
  * **Papel no grafo:** `originado_por` `NEC` ou `PRB`; `determinado_por` `DEC` ou `ARQ`; `especifica` `CAC` e `IMP`; `implementado_por` `IMP`; `verificado_por` `VER`.

<a id="assunto-ass-0055"></a>
**Assunto [grafo/registro/decisao]: Deliberação de autoridade competente (DEC)**

* **`DEC` — Decisão**
  * **Definição normativa:** deliberação formal e vinculante tomada por autoridade competente entre alternativas possíveis, com impacto normativo no projeto.
  * **Inclui / Exclui:** corresponde a ADRs e decisões arquiteturais (ex.: `ADR-014` e `D01`–`D08` no ARQ-CMS-000); exclui conclusões meramente descritivas (`CON`) e propostas ainda não deliberadas.
  * **Papel no grafo:** `motivado_por` `MOT`, `PRB`, `NEC`; `fundamentado_por` `EVI`, `JUS`, `ARQ`; `determina` `IMP`, `ACA`, `REQ`; `implementado_por` `IMP`; `validado_por` `VAL`; versionável via `substitui`.

<a id="assunto-ass-0056"></a>
**Assunto [grafo/registro/arquitetura]: Estrutura de componentes e contratos (ARQ)**

* **`ARQ` — Arquitetura**
  * **Definição normativa:** definição estrutural de componentes, fronteiras, fluxos, contratos e invariantes do sistema ou ambiente.
  * **Inclui / Exclui:** inclui modelos estruturais como o `ARQ-CMS-000` (separação cofre/código/controle/execução, níveis `N0/N1/N2`); exclui mudanças pontuais de código (`IMP`) e decisões isoladas sem modelo estrutural (`DEC`).
  * **Papel no grafo:** `produzido_por` `ACA`; `fundamenta` `DEC`, `CON`, `INT`; `especifica` `CAC`, `IMP`; `determina` `IMP`, `ACA`, `REQ`; `implementado_por` `IMP`; versionável via `substitui`.

<a id="assunto-ass-0057"></a>
**Assunto [grafo/registro/criterio-aceitacao]: Condição observável de aprovação (CAC)**

* **`CAC` — Critério de Aceitação**
  * **Definição normativa:** condição concreta, observável e binária (passa/falha) que define quando um requisito ou especificação arquitetural foi atendido.
  * **Inclui / Exclui:** corresponde às seções `CA-NN` no ARQ-CMS-000 (ex.: `REQ-022#CA-01`, parte 03); exclui a regra geral (`REQ`) e a execução do teste em si (`VER`).
  * **Papel no grafo:** `especificado_por` `REQ` ou `ARQ`; `verificado_por` `VER`; `validado_por` `VAL`.

---

<a id="assunto-ass-0058"></a>
##### Bloco D — Execução, Entrega e Garantia

<a id="assunto-ass-0059"></a>
**Assunto [grafo/registro/acao]: Intervenção delimitada de pessoa ou agente (ACA)**

* **`ACA` — Ação**
  * **Definição normativa:** atividade, procedimento operacional, tarefa delimitada ou intervenção executada por humano ou agente para produzir um resultado.
  * **Inclui / Exclui:** corresponde à ficha de tarefa (ex.: `TAR-007`, parte 04 do ARQ-CMS-000), auditorias e análises executadas; exclui o artefato final materializado (`IMP`, `EVI`, `CON`, `ARQ`).
  * **Papel no grafo:** `originado_por` `NEC`; `motivado_por` `MOT`, `PRB`, `NEC`; `determinado_por` `DEC`, `ARQ`; `expoe` `PRB`; `produz` `IMP`, `EVI`, `CON`, `ARQ`.

<a id="assunto-ass-0060"></a>
**Assunto [grafo/registro/implementacao]: Materialização técnica de uma especificação (IMP)**

* **`IMP` — Implementação**
  * **Definição normativa:** artefato técnico, alteração de código, configuração ou componente materializado que concretiza requisitos, arquitetura ou decisões.
  * **Inclui / Exclui:** inclui commits, patches admitidos e configurações efetivas no repositório; exclui o ato de executar a tarefa (`ACA`) e a especificação documental (`REQ`, `ARQ`).
  * **Papel no grafo:** `produzido_por` `ACA`; `especificado_por` `REQ`, `ARQ`; `determinado_por` `DEC`, `ARQ`; `implementa` `REQ`, `ARQ`, `DEC`; `verificado_por` `VER`; versionável via `substitui`.

<a id="assunto-ass-0061"></a>
**Assunto [grafo/registro/verificacao]: Inspeção objetiva de conformidade (VER)**

* **`VER` — Verificação**
  * **Definição normativa:** checagem objetiva e preferencialmente independente (ARQ-CMS-000, **D06** e parte 09) que confere se o produto foi construído *em conformidade com a especificação*.
  * **Inclui / Exclui:** inclui execução de testes automatizados protegidos, conferência de escopo/hash e auditorias da Etapa 7; exclui juízo de valor sobre atendimento à necessidade original (`VAL`).
  * **Papel no grafo:** `verifica` `IMP`, `REQ`, `CAC`; `expoe` `PRB`.

<a id="assunto-ass-0062"></a>
**Assunto [grafo/registro/validacao]: Avaliação da adequação ao propósito (VAL)**

* **`VAL` — Validação**
  * **Definição normativa:** avaliação de mérito e suficiência que confirma se o resultado atende efetivamente à necessidade, aos critérios de aceite e às decisões pretendidas (*construiu-se o produto certo*).
  * **Inclui / Exclui:** inclui decisão humana identificada (`ACEITA` ou `DEVOLVIDA`, ARQ-CMS-000, parte 09) e ensaios de validação comparativa (parte 12); exclui conferência meramente mecânica de conformidade (`VER`).
  * **Papel no grafo:** `valida` `NEC`, `CAC`, `DEC`.

---

<a id="assunto-ass-0063"></a>
##### Entidade Transversal de Governança (fora dos 15 da cadeia principal)

<a id="assunto-ass-0064"></a>
**Assunto [grafo/lacunas]: Ausência de informação ou comprovação (LAC)**

* **`LAC` (`LAC-NNN`) — Lacuna**
  * **Definição normativa:** registro formal de ausência de regra, critério, aprovação, evidência ou definição que impede ou limita a completude do conhecimento ou a passagem de etapa.
  * **Aderência ao ARQ-CMS-000:** materializa pendências e impedimentos previstos nas etapas `E1/E2` (parte 05) e no estado `PENDENTE` (parte 09). Conectada a qualquer registro via `R14`.

---

<a id="assunto-ass-0065"></a>
#### 2. Dicionário dos 14 Pares de Relacionamentos Recíprocos

Todos os 14 pares obedecem à regra formal de reciprocidade da Etapa 7:
$$(A, r, B) \iff (B, r^{-1}, A)$$
em que o vínculo só é válido quando o par exato `(Origem, Predicado, Destino)` admite a tipagem normativa e o inverso $r^{-1}$ corresponde exatamente a $r$.

<a id="assunto-ass-0066"></a>
##### Cadeia Lógica Principal (R01 a R10 — 44 combinações diretas / 88 com inversos)

<a id="assunto-ass-0067"></a>
**Assunto [grafo/relacao/origina]: Origem constitutiva no grafo**

* **R01 — `origina` / `originado_por`**
  * **Combinações (3):** `NEC → REQ`, `NEC → ACA`, `PRB → REQ`. *(Exceção explícita: proibido `PRB → origina → ACA`.)*
  * **Semântica:** cria a razão constitutiva de existência do destino; sem a origem, o registro de destino não deveria ter nascido.

<a id="assunto-ass-0068"></a>
**Assunto [grafo/relacao/expoe]: Revelação de problemas no grafo**

* **R02 — `expoe` / `exposto_por`**
  * **Combinações (3):** `EVI → PRB`, `ACA → PRB`, `VER → PRB`.
  * **Semântica:** torna visível, revela ou comprova a existência de um problema até então oculto ou não formalizado.

<a id="assunto-ass-0069"></a>
**Assunto [grafo/relacao/motiva]: Impulso para agir ou decidir no grafo**

* **R03 — `motiva` / `motivado_por`**
  * **Combinações (6):** `MOT | PRB | NEC → DEC | ACA`.
  * **Semântica:** fornece o impulso, a urgência ou o motivo contextual que desencadeia uma decisão ou ação, sem necessariamente definir sua estrutura formal.

<a id="assunto-ass-0070"></a>
**Assunto [grafo/relacao/fundamenta]: Sustentação de juízos no grafo**

* **R04 — `fundamenta` / `fundamentado_por`**
  * **Combinações (9):** `EVI | JUS | ARQ → DEC | CON | INT`.
  * **Semântica:** fornece lastro probatório, racional ou estrutural que sustenta a validade de uma decisão, conclusão ou interpretação.

<a id="assunto-ass-0071"></a>
**Assunto [grafo/relacao/especifica]: Detalhamento das condições exigidas no grafo**

* **R05 — `especifica` / `especificado_por`**
  * **Combinações (4):** `REQ | ARQ → CAC | IMP`.
  * **Semântica:** detalha propriedades, comportamentos esperados, contratos ou condições mensuráveis que o destino deve satisfazer.

<a id="assunto-ass-0072"></a>
**Assunto [grafo/relacao/determina]: Imposição de obrigações no grafo**

* **R06 — `determina` / `determinado_por`**
  * **Combinações (6):** `DEC | ARQ → IMP | ACA | REQ`.
  * **Semântica:** impõe diretriz, restrição ou obrigação vinculante que o destino é obrigado a cumprir.

<a id="assunto-ass-0073"></a>
**Assunto [grafo/relacao/implementa]: Concretização de especificações no grafo**

* **R07 — `implementa` / `implementado_por`**
  * **Combinações (3):** `IMP → REQ | ARQ | DEC`.
  * **Semântica:** concretiza tecnicamente no artefato final aquilo que foi especificado ou decidido.

<a id="assunto-ass-0074"></a>
**Assunto [grafo/relacao/verifica]: Conferência da conformidade técnica no grafo**

* **R08 — `verifica` / `verificado_por`**
  * **Combinações (3):** `VER → IMP | REQ | CAC`.
  * **Semântica:** submete o destino a checagem objetiva (teste, inspeção, auditoria) para confirmar aderência técnica à especificação.

<a id="assunto-ass-0075"></a>
**Assunto [grafo/relacao/valida]: Avaliação de mérito e adequação no grafo**

* **R09 — `valida` / `validado_por`**
  * **Combinações (3):** `VAL → NEC | CAC | DEC`.
  * **Semântica:** confirma por juízo de aceite ou ensaio de adequação se o destino foi efetivamente atendido quanto ao propósito e valor.

<a id="assunto-ass-0076"></a>
**Assunto [grafo/relacao/produz]: Geração de artefatos por ações no grafo**

* **R10 — `produz` / `produzido_por`**
  * **Combinações (4):** `ACA → IMP | EVI | CON | ARQ`.
  * **Semântica:** registra a relação causal de geração entre uma atividade executada e o artefato concreto por ela criado.

---

<a id="assunto-ass-0077"></a>
##### Vínculos Transversais e Governança (R11 a R14)

<a id="assunto-ass-0078"></a>
**Assunto [grafo/sucessao]: Sucessão sem perda do histórico**

* **R11 — `substitui` / `substituido_por`**
  * **Tipagem:** `DEC | IMP | ARQ` (versão nova) `→` Versão histórica anterior do mesmo tipo.
  * **Semântica:** estabelece sucessão temporal de versões, retirando vigência da versão anterior sem apagar o histórico (alinhado ao arquivamento de versões fora da pasta corrente no ARQ-CMS-000, parte 03, e controle `AUD-09`).

<a id="assunto-ass-0079"></a>
**Assunto [grafo/dependencias]: Pré-requisito de seleção ou execução**

* **R12 — `depende_de` / `condiciona`**
  * **Tipagem:** `Registro A → Registro B` (dependência técnica ou lógica não linear).
  * **Semântica:** declara que `A` não pode ser interpretado, selecionado ou executado corretamente sem `B`. É o equivalente semântico do campo `requires` no ARQ-CMS-000 (partes 03 e 05), devendo ser acíclico no grafo de dependências (`AUD-08`).

<a id="assunto-ass-0080"></a>
**Assunto [grafo/contradicoes]: Incompatibilidade material entre registros**

* **R13 — `contradiz` / `contradito_por`**
  * **Tipagem:** `Fonte A → Fonte B` (ex.: `NB-AUTODEV → NB-ARQ`).
  * **Semântica:** explicita conflito material ou incompatibilidade normativa entre dois registros ou fontes. No ARQ-CMS-000 (partes 05 e 09), conflito material aberto impede a passagem de `E1/E2` e leva a entrega ao estado `BLOQUEADA` até decisão humana (`AUD-10`).

<a id="assunto-ass-0081"></a>
**Assunto [grafo/lacunas]: Ligação de uma ausência ao registro afetado**

* **R14 — `registra_lacuna` / `lacuna_em`**
  * **Tipagem:** `Qualquer registro → LAC-NNN`.
  * **Semântica:** vincula explicitamente uma ausência de informação, regra ou comprovação ao registro afetado, evitando suposições silenciosas por agentes.

---

<a id="assunto-ass-0082"></a>
#### 3. Fronteiras Normativas entre Conceitos Sobrepostos

Para eliminar decisões interpretativas por humanos e agentes (**D02** e **D04**), aplique o teste de decisão rápida em cada par crítico identificado nas seções `4.1` e `4.4` do parecer:

<a id="assunto-ass-0083"></a>
##### 1. `NEC` (Necessidade) vs. `PRB` (Problema)
* **Fronteira:** `NEC` olha para o *valor ou capacidade desejada*; `PRB` olha para a *falha ou desvio constatado*.
* **Teste rápido:** se o sistema ainda nem existisse, a frase continuaria fazendo sentido? Se **sim**, é `NEC` ("selecionar contexto mínimo por tarefa"). Se **não**, pois depende de algo estar falhando ou quebrado, é `PRB` ("a busca por `A1` retorna `A10`").

<a id="assunto-ass-0084"></a>
##### 2. `MOT` (Motivação) vs. `JUS` (Justificativa)
* **Fronteira:** `MOT` é o *porquê de abrir a pauta* (impulso/contexto); `JUS` é o *porquê de escolher esta opção e não outra* (argumentação defensiva).
* **Teste rápido:** o texto explica o gatilho que levou a deliberar (`MOT` → `motiva`) ou defende racionalmente o mérito da decisão/conclusão tomada (`JUS` → `fundamenta`)?

<a id="assunto-ass-0085"></a>
##### 3. `EVI` (Evidência) vs. `JUS` (Justificativa)
* **Fronteira:** `EVI` é *fato observável e reproduzível*; `JUS` é *raciocínio construído sobre fatos ou princípios*.
* **Teste rápido:** pode ser conferido objetivamente por arquivo, hash, log ou saída de teste sem depender de persuasão? Se **sim**, é `EVI`. Se depende de ponderação lógica entre opções, é `JUS`.

<a id="assunto-ass-0086"></a>
##### 4. `CON` (Conclusão) vs. `INT` (Interpretação)
* **Fronteira:** `CON` fecha um diagnóstico com base consolidada (e pode ser produzida por uma `ACA`); `INT` atribui sentido a algo ambíguo ou não formalizado.
* **Teste rápido:** a afirmação representa o resultado fechado de uma análise (`CON`, ex.: "reciprocidade isolada falha em 4 de 8 cenários") ou uma leitura sujeita à confirmação de terceiros (`INT`, ex.: "assumimos que `CAC` significa Critério de Aceitação")?

<a id="assunto-ass-0087"></a>
##### 5. `ACA` (Ação) vs. `IMP` (Implementação)
* **Fronteira:** `ACA` é o *verbo/processo* executado em um momento; `IMP` é o *substantivo/artefato* durável resultante no código ou ambiente.
* **Teste rápido:** quando a execução termina, aquilo desaparece deixando apenas registros de execução (`ACA`, ex.: `TAR-007`) ou permanece versionado no sistema podendo ser substituído depois (`IMP`, ex.: alteração em `src/catalogo/busca.py`)?

<a id="assunto-ass-0088"></a>
##### 6. `VER` (Verificação) vs. `VAL` (Validação)
* **Fronteira:** `VER` checa *conformidade técnica* ("fizemos certo segundo `REQ`/`CAC`/`IMP`?"); `VAL` checa *adequação ao propósito* ("fizemos a coisa certa frente a `NEC`/`CAC`/`DEC`?").
* **Teste rápido:** um verificador automático ou auditoria de conformidade consegue decidir sozinho? Se **sim**, é `VER`. Se exige confirmar suficiência diante da necessidade ou decisão do responsável, é `VAL`.

<a id="assunto-ass-0089"></a>
##### 7. `origina` vs. `motiva` (crítico no par `NEC → ACA`)
* **Fronteira:** `origina` indica *vínculo gerador direto* (a ação existe especificamente para nascer daquela necessidade); `motiva` indica *fator influenciador ou contextual* (a necessidade impulsionou a ação, mas não é sua única ou formal fonte constitutiva).
* **Teste rápido:** se removermos esta `NEC`, a `ACA` perde totalmente sua razão de existir? Se **sim**, use `origina`. Se a `ACA` apenas se apoia nessa `NEC` como contexto ou prioridade adicional, use `motiva`.

<a id="assunto-ass-0090"></a>
##### 8. `especifica` vs. `determina` (crítico no par `ARQ → IMP`)
* **Fronteira:** `especifica` descreve *como a implementação deve ser estruturada ou qual contrato detalha* (dimensão descritiva/contratual); `determina` impõe *o que é obrigatório ou proibido cumprir* (dimensão mandatória/restritiva).
* **Teste rápido:** a relação está entregando o desenho/contrato detalhado que molda a implementação (`especifica`, ex.: formato do manifesto e estrutura `N0/N1/N2`) ou impondo um limite vinculante que não pode ser violado (`determina`, ex.: "executar sem acesso ao cofre completo")?

<a id="assunto-ass-0091"></a>
##### 9. Fronteira complementar do `ARQ-CMS-000`: `REQ` vs. `CAC`
* **Fronteira:** `REQ` estabelece a obrigação comportamental geral (ex.: `REQ-022#RN-01`: comparar o identificador inteiro); `CAC` traduz essa obrigação em um critério observável de passagem (ex.: `REQ-022#CA-01`: buscar `A1` quando só há `A10` deve retornar vazio).

---

<a id="assunto-ass-0092"></a>
#### 4. Pendências Normativas para Ratificação

Ao cruzar as duas guias compartilhadas, três alinhamentos precisam ser fechados antes de congelar o glossário oficial:

1. **Ratificação das siglas:** confirmar formalmente as expansões provisórias do parecer (`CON`, `INT`, `CAC`, `ACA`, etc.) e decidir se `DEC` absorve os `ADR-NNN` e se `CAC` absorve os `CA-NN` do `ARQ-CMS-000`.

<a id="assunto-ass-0093"></a>
**Assunto [evidencias/vinculacao]: Pendência de ligação entre resultado e prova**

2. **Fechamento da lacuna `VER`/`VAL` → `EVI`:** o diagrama atual não prevê vínculo direto ligando `VER` ou `VAL` à `EVI` que comprova a execução — ponto obrigatório para atender `D06` (ARQ-CMS-000, parte 09 e 14) e prevenir declarações sem lastro.

<a id="assunto-ass-0094"></a>
**Assunto [documentacao/metadados]: Representação do dicionário nos metadados**

3. **Mapeamento para o cabeçalho YAML (`ARQ-CMS-000`, parte 03):** hoje o exemplo YAML traz apenas `type: requisito` e `requires: [...]`. Para suportar `D02` e `D08`, o esquema YAML precisará padronizar os valores de `type` para os 15 tipos (mais `lacuna`) e distinguir vínculos semânticos gerais dos vínculos obrigatórios de dependência (`depende_de` / `requires`).

---

<a id="msg-u-0006"></a>
## MSG-U-0006 — Utilizador — source #11 — responde a MSG-IA-0005 — 2026-12-29T14:57

## #11 · Utilizador · 12/29/2026, 14:57

<a id="assunto-ass-0095"></a>
**Assunto [grafo/matriz]: Escopo da matriz de combinações**

Com base no dicionário semântico elaborado e nas duas guias compartilhadas, construa a matriz normativa completa das 44 combinações permitidas, definindo cardinalidades mínimas e máximas por tipo de registro e as regras de exceção.

---

<a id="msg-ia-0006"></a>
## MSG-IA-0006 — IA (Gemini) — source #12 — responde a MSG-U-0006 — 2026-12-29T14:57

## #12 · Gemini · 12/29/2026, 14:57 · gemini-4-neon

<a id="assunto-ass-0096"></a>
**Assunto [grafo/matriz]: Compatibilização da matriz com o ciclo de vida**

Esta especificação consolida integralmente o que está **fixado no diagrama** (as 44 combinações diretas da cadeia principal, os 4 vínculos transversais e a exceção de `PRB → origina → ACA`) e formaliza as **cardinalidades e regras de exceção operacionais** ausentes no diagrama, alinhadas ao ciclo de vida e aos portões do **ARQ-CMS-000** (`D02`, `D04`, `D06`, `D08`, `E1/E2` e Etapa 7).

<a id="assunto-ass-0097"></a>
**Assunto [grafo/reciprocidade]: Convenção de leitura das triplas**

**Convenção de leitura das matrizes:**
* Toda tripla direta `(Origem, r, Destino)` exige o inverso exato `(Destino, r⁻¹, Origem)`.
* Cardinalidade na forma `O→D / D←O`: quantos destinos cada origem pode apontar / quantas origens cada destino pode receber **nessa tripla específica** (os mínimos obrigatórios globais — inclusive alternativas do tipo "pelo menos 1 entre `NEC` ou `PRB`" — estão na Seção 3).

---

<a id="assunto-ass-0098"></a>
#### 1. Matriz Normativa das 44 Combinações Permitidas (`R01`–`R10`)

<a id="assunto-ass-0099"></a>
##### R01 — `origina` / `originado_por` (3)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T01** | `NEC → REQ` | `0..N` / `0..N` |
| **T02** | `NEC → ACA` | `0..N` / `0..N` *(multipred.)* |
| **T03** | `PRB → REQ` | `0..N` / `0..N` |

<a id="assunto-ass-0100"></a>
##### R02 — `expoe` / `exposto_por` (3)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T04** | `EVI → PRB` | `0..N` / `0..N` |
| **T05** | `ACA → PRB` | `0..N` / `0..N` |
| **T06** | `VER → PRB` | `0..N` / `0..N` |

<a id="assunto-ass-0101"></a>
##### R03 — `motiva` / `motivado_por` (6)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T07** | `MOT → DEC` | `0..N` / `0..N` |
| **T08** | `MOT → ACA` | `0..N` / `0..N` |
| **T09** | `PRB → DEC` | `0..N` / `0..N` |
| **T10** | `PRB → ACA` | `0..N` / `0..N` |
| **T11** | `NEC → DEC` | `0..N` / `0..N` |
| **T12** | `NEC → ACA` | `0..N` / `0..N` *(multipred.)* |

<a id="assunto-ass-0102"></a>
##### R04 — `fundamenta` / `fundamentado_por` (9)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T13** | `EVI → DEC` | `0..N` / `0..N` |
| **T14** | `EVI → CON` | `0..N` / `0..N` |
| **T15** | `EVI → INT` | `0..N` / `0..N` |
| **T16** | `JUS → DEC` | `0..N` / `0..N` |
| **T17** | `JUS → CON` | `0..N` / `0..N` |
| **T18** | `JUS → INT` | `0..N` / `0..N` |
| **T19** | `ARQ → DEC` | `0..N` / `0..N` |
| **T20** | `ARQ → CON` | `0..N` / `0..N` |
| **T21** | `ARQ → INT` | `0..N` / `0..N` |

<a id="assunto-ass-0103"></a>
##### R05 — `especifica` / `especificado_por` (4)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T22** | `REQ → CAC` | `0..N` / `0..N` |
| **T23** | `REQ → IMP` | `0..N` / `0..N` |
| **T24** | `ARQ → CAC` | `0..N` / `0..N` |
| **T25** | `ARQ → IMP` | `0..N` / `0..N` *(multipred.)* |

<a id="assunto-ass-0104"></a>
##### R06 — `determina` / `determinado_por` (6)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T26** | `DEC → IMP` | `0..N` / `0..N` |
| **T27** | `DEC → ACA` | `0..N` / `0..N` |
| **T28** | `DEC → REQ` | `0..N` / `0..N` |
| **T29** | `ARQ → IMP` | `0..N` / `0..N` *(multipred.)* |
| **T30** | `ARQ → ACA` | `0..N` / `0..N` |
| **T31** | `ARQ → REQ` | `0..N` / `0..N` |

<a id="assunto-ass-0105"></a>
##### R07 — `implementa` / `implementado_por` (3)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T32** | `IMP → REQ` | `0..N` / `0..N` |
| **T33** | `IMP → ARQ` | `0..N` / `0..N` |
| **T34** | `IMP → DEC` | `0..N` / `0..N` |

<a id="assunto-ass-0106"></a>
##### R08 — `verifica` / `verificado_por` (3)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T35** | `VER → IMP` | `0..N` / `0..N` |
| **T36** | `VER → REQ` | `0..N` / `0..N` |
| **T37** | `VER → CAC` | `0..N` / `0..N` |

<a id="assunto-ass-0107"></a>
##### R09 — `valida` / `validado_por` (3)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T38** | `VAL → NEC` | `0..N` / `0..N` |
| **T39** | `VAL → CAC` | `0..N` / `0..N` |
| **T40** | `VAL → DEC` | `0..N` / `0..N` |

<a id="assunto-ass-0108"></a>
##### R10 — `produz` / `produzido_por` (4)
| ID | Origem → Destino | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- |
| **T41** | `ACA → IMP` | `0..N` / `1..1` *(vigente)* |
| **T42** | `ACA → EVI` | `0..N` / `1..1` *(vigente)* |
| **T43** | `ACA → CON` | `0..N` / `0..1` |
| **T44** | `ACA → ARQ` | `0..N` / `0..N` |

<a id="assunto-ass-0109"></a>
**Assunto [grafo/matriz]: Total de declarações na cadeia principal**

**Total da cadeia principal:** `3 + 3 + 6 + 9 + 4 + 6 + 3 + 3 + 3 + 4 = 44` triplas diretas (`88` declarações contando os inversos).

---

<a id="assunto-ass-0110"></a>
#### 2. Matriz das Relações Transversais (`R11`–`R14`)

Complementam a matriz principal e são auditadas sob regras próprias na Etapa 7:

| Rel. | Direto / Inverso | Escopo e Card. |
| :--- | :--- | :--- |
| **R11** | `substitui` / `substituido_por` | Mesmo tipo em `{DEC, ARQ, IMP}`; `0..N` novas→antigas / `0..1` antiga→sucessora |
| **R12** | `depende_de` / `condiciona` | Qualquer dos 15 tipos (equiv. `requires`); `0..N` / `0..N`, **acíclico** |
| **R13** | `contradiz` / `contradito_por` | Qualquer par de registros/fontes; `0..N` / `0..N`, **bloqueia `E1/E2` se aberta** |
| **R14** | `registra_lacuna` / `lacuna_em` | Qualquer dos 15 tipos `→ LAC`; `0..N` / `1..N` (toda `LAC` vincula ≥1 registro) |

---

<a id="assunto-ass-0111"></a>
#### 3. Cardinalidades Mínimas e Máximas por Tipo de Registro

Para evitar paralisia durante a escrita sem permitir registros órfãos em produção, as cardinalidades operam em dois regimes: **Rascunho** (criação/análise em andamento) e **Vigente / Concluído** (após aprovação ou passagem pela Etapa 7). Onde há múltiplas rotas válidas, o mínimo incide sobre a **união das relações do grupo**.

<a id="assunto-ass-0112"></a>
##### Bloco A — Origem, Demanda e Contexto

<a id="assunto-ass-0113"></a>
**Assunto [grafo/registro/necessidade]: Vínculos exigidos para NEC**

* **`NEC` — Necessidade** *(nó raiz permitido)*
  * **Entradas:** `0..N` (`validado_por` `VAL`). Em estado *Atendida/Fechada*: exige `1..N` `VAL`.
  * **Saídas:** em *Rascunho*: `0..N`. Em *Vigente*: recomenda `1..N` na união `{origina (REQ|ACA), motiva (DEC|ACA)}` (caso contrário, registrar `LAC` de demanda não tratada).

<a id="assunto-ass-0114"></a>
**Assunto [grafo/registro/problema]: Vínculos exigidos para PRB**

* **`PRB` — Problema**
  * **Entradas:** `1..N` em `exposto_por` (`EVI | ACA | VER`) em *Vigente* (`0..N` em *Rascunho* apenas se acompanhado de `LAC` de comprovação).
  * **Saídas:** `0..N` em `{origina REQ, motiva (DEC|ACA)}`. Em estado *Tratado*: exige `1..N` nessa união.

<a id="assunto-ass-0115"></a>
**Assunto [grafo/registro/motivacao]: Vínculos exigidos para MOT**

* **`MOT` — Motivação** *(nó raiz contextual)*
  * **Entradas:** `0..0` na cadeia principal.
  * **Saídas:** `1..N` em `motiva` (`DEC | ACA`) em *Vigente* (`0..N` em *Rascunho*). Uma `MOT` sem nenhuma `DEC` ou `ACA` associada é registro órfão.

---

<a id="assunto-ass-0116"></a>
##### Bloco B — Fundamentação e Conhecimento Derivado

<a id="assunto-ass-0117"></a>
**Assunto [grafo/registro/evidencia]: Vínculos exigidos para EVI**

* **`EVI` — Evidência**
  * **Entradas:** `1..1` em `produzido_por` (`ACA`) em *Vigente* — toda evidência precisa rastrear a ação/execução que a gerou (impedindo evidência fabricada sem origem).
  * **Saídas:** `1..N` na união `{expoe PRB, fundamenta (DEC|CON|INT)}` em *Vigente* (ou uso direto em `VER`/`VAL` após emenda do Componente 5). Evidência não ligada a nada é descartável ou pendente de triagem.

<a id="assunto-ass-0118"></a>
**Assunto [grafo/registro/justificativa]: Vínculos exigidos para JUS**

* **`JUS` — Justificativa** *(nó raiz argumentativo)*
  * **Entradas:** `0..0` na cadeia principal.
  * **Saídas:** `1..N` em `fundamenta` (`DEC | CON | INT`) em *Vigente* (`0..N` em *Rascunho*). Não existe justificativa solta no cofre vigente.

<a id="assunto-ass-0119"></a>
**Assunto [grafo/registro/conclusao]: Vínculos exigidos para CON**

* **`CON` — Conclusão** *(nó folha analítico)*
  * **Entradas:** `1..N` em `fundamentado_por` (`EVI | JUS | ARQ`) obrigatório em *Vigente*; `0..1` em `produzido_por` (`ACA`).
  * **Saídas:** `0..0` na cadeia principal (pode ligar-se transversalmente via `R12`–`R14`).

<a id="assunto-ass-0120"></a>
**Assunto [grafo/registro/interpretacao]: Vínculos exigidos para INT**

* **`INT` — Interpretação** *(nó folha interpretativo)*
  * **Entradas:** `1..N` em `fundamentado_por` (`EVI | JUS | ARQ`) obrigatório em *Vigente*.
  * **Saídas:** `0..0` na cadeia principal (regra proposital: interpretação não ratificada não pode determinar `REQ`, `ACA` ou `IMP`).

---

<a id="assunto-ass-0121"></a>
##### Bloco C — Especificação, Decisão e Estrutura

<a id="assunto-ass-0122"></a>
**Assunto [grafo/registro/requisito]: Vínculos exigidos para REQ**

* **`REQ` — Requisito**
  * **Entradas de origem (obrigatório em *Vigente*):** `1..N` na união `{originado_por (NEC|PRB), determinado_por (DEC|ARQ)}`. Nenhum requisito aprovado nasce sem fonte.
  * **Entradas de entrega/checagem:** `0..N` `implementado_por` (`IMP`); `0..N` `verificado_por` (`VER`). Em estado *Atendido*: exige `1..N` `IMP` e `1..N` `VER`.
  * **Saídas:** `1..N` em `especifica` (`CAC`) obrigatório para `REQ` *Pronto para Execução* (`0..N` em *Rascunho*); `0..N` em `especifica` (`IMP`).

<a id="assunto-ass-0123"></a>
**Assunto [grafo/registro/decisao]: Vínculos exigidos para DEC**

* **`DEC` — Decisão**
  * **Entradas obrigatórias em *Vigente*:** `1..N` em `motivado_por` (`MOT | PRB | NEC`) **E** `1..N` em `fundamentado_por` (`EVI | JUS | ARQ`). Decisão sem motivo ou sem fundamento é bloqueada.
  * **Entradas de efetivação:** `0..N` `implementado_por` (`IMP`); `0..N` `validado_por` (`VAL`). Em estado *Validada*: exige `1..N` `VAL`.
  * **Saídas:** `1..N` em `determina` (`IMP | ACA | REQ`) para decisões operacionais vigentes (`0..N` se for decisão puramente de rejeição/encerramento, desde que documentada); `0..N` em `substitui` (`DEC`).

<a id="assunto-ass-0124"></a>
**Assunto [grafo/registro/arquitetura]: Vínculos exigidos para ARQ**

* **`ARQ` — Arquitetura**
  * **Entradas:** `0..N` em `produzido_por` (`ACA`) (obrigatório `1..N` para revisões nascidas de tarefa); `0..N` em `implementado_por` (`IMP`).
  * **Saídas:** `1..N` na união `{fundamenta (DEC|CON|INT), especifica (CAC|IMP), determina (IMP|ACA|REQ)}` em *Vigente* (arquitetura vigente precisa governar ao menos um elemento); `0..N` em `substitui` (`ARQ`).

<a id="assunto-ass-0125"></a>
**Assunto [grafo/registro/criterio-aceitacao]: Vínculos exigidos para CAC**

* **`CAC` — Critério de Aceitação**
  * **Entradas obrigatórias em *Vigente*:** `1..N` em `especificado_por` (`REQ | ARQ`). Não existe critério de aceite sem requisito ou arquitetura que o especifique.
  * **Entradas de fechamento:** `0..N` `verificado_por` (`VER`) e `0..N` `validado_por` (`VAL`). Em estado *Aprovado*: exige `1..N` na união `{VER, VAL}` (e `1..N` `VER` para critérios automatizáveis).
  * **Saídas:** `0..0` na cadeia principal.

---

<a id="assunto-ass-0126"></a>
##### Bloco D — Execução, Entrega e Garantia

<a id="assunto-ass-0127"></a>
**Assunto [grafo/registro/acao]: Vínculos exigidos para ACA**

* **`ACA` — Ação**
  * **Entradas obrigatórias em *Vigente/Executada*:** `1..N` na união `{originado_por NEC, motivado_por (MOT|PRB|NEC), determinado_por (DEC|ARQ)}`. Nenhuma tarefa pode ser executada sem mandato ou motivo rastreável.
  * **Saídas:** em *Concluída*, exige `1..N` na união `{produz (IMP|EVI|CON|ARQ), expoe PRB}` (toda ação encerrada gera ao menos um artefato ou expõe um problema; caso contrário, deve registrar `LAC` ou status de cancelamento).

<a id="assunto-ass-0128"></a>
**Assunto [grafo/registro/implementacao]: Vínculos exigidos para IMP**

* **`IMP` — Implementação**
  * **Entradas obrigatórias em *Concluída/Admitida*:** `1..1` em `produzido_por` (`ACA`); `0..N` em `especificado_por` (`REQ | ARQ`) e `determinado_por` (`DEC | ARQ`); `1..N` em `verificado_por` (`VER`) obrigatório para promoção a *Admitida/Aceita* (**D06**).
  * **Saídas obrigatórias em *Vigente*:** `1..N` em `implementa` (`REQ | ARQ | DEC`) — nenhuma implementação existe sem declarar qual requisito, arquitetura ou decisão concretiza; `0..N` em `substitui` (`IMP`).

<a id="assunto-ass-0129"></a>
**Assunto [grafo/registro/verificacao]: Vínculos exigidos para VER**

* **`VER` — Verificação**
  * **Entradas:** `0..0` na cadeia principal.
  * **Saídas obrigatórias em *Concluída*:** `1..N` em `verifica` (`IMP | REQ | CAC`); `0..N` em `expoe` (`PRB`) (obrigatório `1..N` se o veredicto da verificação for *Reprovado/Falhou*).

<a id="assunto-ass-0130"></a>
**Assunto [grafo/registro/validacao]: Vínculos exigidos para VAL**

* **`VAL` — Validação**
  * **Entradas:** `0..0` na cadeia principal.
  * **Saídas obrigatórias em *Concluída*:** `1..N` em `valida` (`NEC | CAC | DEC`).

---

<a id="assunto-ass-0131"></a>
##### Entidade Transversal

<a id="assunto-ass-0132"></a>
**Assunto [grafo/lacunas]: Vínculos exigidos para LAC**

* **`LAC` — Lacuna**
  * **Entradas (`lacuna_em`):** `1..N` (toda lacuna deve apontar para pelo menos um dos 15 registros afetados; proibida `LAC` órfã ou apontando para outra `LAC`).
  * **Saídas:** `0..0` na cadeia principal.

---

<a id="assunto-ass-0133"></a>
#### 4. Regras de Exceção e Controles de Fronteira

Estas 7 regras governam casos especiais, bloqueios obrigatórios e desambiguações na auditoria (Etapa 7):

<a id="assunto-ass-0134"></a>
**Assunto [grafo/matriz]: Proibição de origem direta de ação por problema**

1. **Proibição explícita do diagrama (`PRB → origina → ACA`):**
   * Um problema **nunca** pode originar diretamente uma ação (`R01`).
   * **Caminhos normativos aceitos:** `PRB → origina → REQ` (formalizar o requisito corretivo), `PRB → motiva → DEC` (deliberar a correção) ou `PRB → motiva → ACA` (ação paliativa, investigativa ou de contenção claramente motivada pelo problema, mas sem criar vínculo constitutivo de origem).

<a id="assunto-ass-0135"></a>
**Assunto [grafo/matriz]: Rejeição de triplas fora da matriz**

2. **Política de lista fechada (*Default-Deny*):**
   * Qualquer tripla `(Origem, r, Destino)` fora de **T01–T44** e **R11–R14** é **rejeitada automaticamente**, mesmo quando ambos os arquivos declararem reciprocidade entre si. A reciprocidade é condição necessária, nunca suficiente.

<a id="assunto-ass-0136"></a>
**Assunto [grafo/multiplos-predicados]: Exclusão de predicados e distinção de escopos**

3. **Desambiguação dos dois pares multipredicados:**
   * A validação opera sempre sobre a tripla completa $(A, r, B)$ e verifica a correspondência exata do inverso $(B, r^{-1}, A)$ — é erro grave declarar `NEC → origina → ACA` de um lado e `ACA → motivado_por → NEC` do outro.
   * **Par `NEC → ACA` (`T02` vs. `T12`):** `origina` e `motiva` são **mutuamente exclusivos** entre o mesmo par de instâncias. Se a necessidade originou a ação (`T02`), proíbe-se duplicar `motiva` (`T12`).
   * **Par `ARQ → IMP` (`T25` vs. `T29`):** `especifica` (`T25`) e `determina` (`T29`) podem coexistir entre o mesmo par **somente** se apontarem para escopos distintos da arquitetura (ex.: `T25` para contrato/formato de dados e `T29` para restrição obrigatória de isolamento), devendo essa distinção constar no registro ou âncora de seção (`#secao`).

<a id="assunto-ass-0137"></a>
**Assunto [grafo/predicados]: Vínculo principal da implementação**

4. **Coerência entre especificação/determinação e implementação (`IMP`):**
   * Para evitar duplicidade inconsistente nas rotas bidirecionais (`T23/T32`, `T25/T29/T33` e `T26/T34`), define-se **`R07` (`IMP → implementa → REQ|ARQ|DEC`) como o vínculo obrigatório mínimo de rastreabilidade da entrega**.
   * `T23` (`REQ → especifica → IMP`), `T25`/`T29` (`ARQ → IMP`) e `T26` (`DEC → IMP`) são **complementares** (usados quando a especificação ou decisão pré-define uma implementação específica), mas nunca substituem `R07`.

<a id="assunto-ass-0138"></a>
**Assunto [grafo/ciclos]: Ciclos permitidos e ciclos bloqueantes**

5. **Separação normativa de ciclos (permitidos vs. bloqueantes):**
   * **Ciclos semânticos permitidos:** fechamentos de retroalimentação na cadeia principal — como `ACA → produz → EVI → expoe → PRB → motiva → ACA` ou `REQ → especifica → IMP → implementa → REQ` — são válidos no grafo de conhecimento (desde que o motor de busca marque nós visitados).
   * **Ciclos estritamente proibidos (bloqueantes):**
     * Qualquer ciclo em **`R12` (`depende_de` / `requires`)**;
     * Qualquer ciclo ou ramificação divergente não resolvida em **`R11` (`substitui`)**;
     * Qualquer **auto-laço** `(X, r, X)` em qualquer uma das 14 relações.

<a id="assunto-ass-0139"></a>
**Assunto [grafo/governanca]: Restrições por estado e vigência**

6. **Exceções de governança por estado (`R11`, `R13`, `R14`):**
   * **Homogeneidade e vigência em `R11` (`substitui`):** restrito a pares do **mesmo tipo** (`DEC→DEC`, `ARQ→ARQ`, `IMP→IMP`). Uma versão `substituida` não pode receber novos vínculos ativos de `implementa`, `determina` ou `especifica` (exceção única: registros de auditoria histórica ou `VER`/`VAL` retroativas).
   * **Bloqueio por conflito (`R13` — `contradiz`):** enquanto existir aresta `contradiz` ativa entre dois registros vigentes, ambos ficam em estado **`BLOQUEADA`** nos portões `E1/E2` do `ARQ-CMS-000` até que uma `DEC` ou `substitui` encerre formalmente o conflito.
   * **Bloqueio por lacuna (`R14` — `LAC`):** uma `LAC` classificada como *bloqueante* impede a transição do registro afetado de *Rascunho* para *Vigente* e impede que `IMP`, `VER` ou `VAL` atinjam estado *ACEITA*. Lacunas *não bloqueantes* (ex.: pendência cosmética) exigem aprovação explícita de risco em `DEC`.

<a id="assunto-ass-0140"></a>
**Assunto [evidencias/vinculacao]: Solução transitória para vincular evidências**

7. **Exceção estrutural conhecida — Lacuna `VER`/`VAL` → `EVI` (emenda pendente):**
   * No diagrama atual (T01–T44), **não existe tripla direta** ligando `VER` ou `VAL` a `EVI`.
   * **Regra transitória obrigatória até a revisão do diagrama:** nenhuma `VER` ou `VAL` pode ser encerrada como *Aprovada/Aceita* apenas com texto declarativo; exige-se vínculo transversal via `R12` (`VER/VAL → depende_de → EVI`) ou referência direta ao artefato de evidência produzido pela `ACA` correspondente, sob pena de violar **`D06`** e **`A31.13`**.
   * **Proposta de fechamento (Componente 5):** adicionar formalmente à matriz a relação `comprovado_por / comprova` gerando duas novas triplas (`T45`: `VER → comprovado_por → EVI` e `T46`: `VAL → comprovado_por → EVI`), elevando a matriz para 46 combinações diretas.

---

<a id="msg-u-0007"></a>
## MSG-U-0007 — Utilizador — source #13 — responde a MSG-IA-0006 — 2026-12-29T15:06

## #13 · Utilizador · 12/29/2026, 15:06

<a id="assunto-ass-0141"></a>
**Assunto [grafo/matriz]: Escopo citado para representar a matriz**

Considerando a sua citação: "Esta especificação consolida integralmente o que está fixado no diagrama (as 44 combinações diretas da cadeia principal, os 4 vínculos transversais e a exceção de PRB → origina → ACA) e formaliza as cardinalidades e regras de exceção operacionais ausentes no diagrama, alinhadas ao ciclo de vida e aos portões do ARQ-CMS-000 (D02, D04, D06, D08, E1/E2 e Etapa 7)."

<a id="assunto-ass-0142"></a>
**Assunto [arquitetura/diagrama]: Diagrama consolidado da matriz**

Entregue o diagrama

---

<a id="msg-ia-0007"></a>
## MSG-IA-0007 — IA (Gemini) — source #14 — responde a MSG-U-0007 — 2026-12-29T15:06

## #14 · Gemini · 12/29/2026, 15:06 · gemini-4-neon

<a id="assunto-ass-0143"></a>
**Assunto [arquitetura/diagrama]: Representação gráfica da matriz ampliada**

Abaixo está o diagrama Mermaid consolidado (`flowchart TB`), mantendo integralmente a estrutura original (44 combinações diretas em `R01`–`R10`, 4 vínculos transversais `R11`–`R14` e a exceção de `PRB → origina → ACA`) e incorporando formalmente as cardinalidades mínimas/máximas, as 7 regras de exceção, a emenda transitória `VER/VAL → EVI` e os portões do **ARQ-CMS-000** (`D02`, `D04`, `D06`, `D08`, `E1/E2` e Etapa 7).

<a id="assunto-ass-0144"></a>
**Assunto [grafo/auditoria]: Sequência de decisão da auditoria no diagrama**

```mermaid
flowchart TB
    %% =================================================================
    %% 1. CONTRATO DE AUDITORIA (ETAPA 7) E PORTÕES ARQ-CMS-000
    %% =================================================================
    subgraph SG_ETAPA7 ["1. Contrato de Auditoria (Etapa 7) e Portões ARQ-CMS-000 (D02, D04, D06, D08, E1/E2)"]
        direction LR
        ORIG_A["Registro A (Origem)<br/>Chave: system + id | SHA-256"]
        DEST_B["Registro B (Destino)<br/>Regime: Rascunho vs. Vigente/Concluído"]

        E7_REC{"Etapa 7A — Reciprocidade Formal<br/>(A, r, B) ⇔ (B, r⁻¹, A)<br/>Par de predicados exato"}
        E7_MAT{"Etapa 7B — Matriz & Cardinalidade<br/>Default-Deny (T01–T44, R11–R14)<br/>Mínimos globais, sem órfãos nem (X,r,X)"}
        E7_GOV{"Etapa 7C — Portões E1/E2 & D06<br/>Sem ciclo em R11/R12<br/>Sem R13 aberta / LAC bloqueante<br/>VER/VAL com lastro em EVI"}

        E7_OK["APROVADO / EM_REVISAO<br/>Índice reconstruível (D08)<br/>Decisão humana: ACEITA / DEVOLVIDA"]
        E7_ERR["REPROVADO / BLOQUEADA<br/>Tripla proibida, inverso divergente,<br/>ciclo em R11/R12, conflito R13,<br/>LAC bloqueante ou falta de EVI"]

        ORIG_A -->|"Declara (A, r, B)"| DEST_B
        DEST_B -.->|"Exige inverso exato (B, r⁻¹, A)"| ORIG_A
        DEST_B --> E7_REC
        E7_REC -->|"Sim"| E7_MAT
        E7_REC -->|"Não"| E7_ERR
        E7_MAT -->|"Sim"| E7_GOV
        E7_MAT -->|"Não"| E7_ERR
        E7_GOV -->|"Sim"| E7_OK
        E7_GOV -->|"Não"| E7_ERR
    end

    %% =================================================================
    %% 2. CADEIA LÓGICA PRINCIPAL (15 TIPOS | 10 PARES | 44 TRIPLAS DIRETAS)
    %% =================================================================
    subgraph SG_CADEIA ["2. Cadeia Lógica Principal — 15 Tipos, Cardinalidades (Vigente/Concluído) e 44 Triplas (T01–T44)"]
        direction LR

        %% Bloco A — Origem, Demanda e Contexto
        NEC["NEC — Necessidade (Raiz)<br/>Saída vig.: rec. 1..N orig/mot<br/>Fechada: 1..N VAL"]
        PRB["PRB — Problema<br/>Entrada vig.: 1..N exposto_por<br/>Tratado: 1..N orig REQ / mot"]
        MOT["MOT — Motivação (Raiz)<br/>Entrada: 0..0<br/>Saída vig.: 1..N motiva"]

        %% Bloco B — Fundamentação e Conhecimento Derivado
        EVI["EVI — Evidência<br/>Entrada vig.: 1..1 prod. ACA<br/>Saída vig.: 1..N exp/fund/VER-VAL"]
        JUS["JUS — Justificativa (Raiz)<br/>Entrada: 0..0<br/>Saída vig.: 1..N fundamenta"]
        CON["CON — Conclusão (Folha)<br/>Entrada vig.: 1..N fund. | 0..1 ACA<br/>Saída cadeia: 0..0"]
        INT["INT — Interpretação (Folha)<br/>Entrada vig.: 1..N fundamentado_por<br/>Saída cadeia: 0..0"]

        %% Bloco C — Especificação, Decisão e Estrutura
        REQ["REQ — Requisito<br/>Entrada vig.: 1..N orig/det<br/>Pronto: 1..N CAC | Atend.: 1..N IMP+VER"]
        DEC["DEC — Decisão<br/>Entrada vig.: 1..N mot E 1..N fund<br/>Saída op.: 1..N det | Val.: 1..N VAL"]
        ARQ["ARQ — Arquitetura<br/>Entrada: 0..N ACA / IMP<br/>Saída vig.: 1..N fund/esp/det"]
        CAC["CAC — Critério de Aceitação (Folha)<br/>Entrada vig.: 1..N espec. REQ/ARQ<br/>Aprov.: 1..N VER/VAL | Saída: 0..0"]

        %% Bloco D — Execução, Entrega e Garantia
        ACA["ACA — Ação<br/>Entrada vig.: 1..N orig/mot/det<br/>Concluída: 1..N prod/expoe PRB"]
        IMP["IMP — Implementação<br/>Entrada: 1..1 ACA | Adm.: 1..N VER<br/>Saída vig.: 1..N implementa (obrig.)"]
        VER["VER — Verificação<br/>Entrada cadeia: 0..0<br/>Concl.: 1..N verif | Repr.: 1..N PRB"]
        VAL["VAL — Validação<br/>Entrada cadeia: 0..0<br/>Concluída: 1..N valida"]

        %% R01. origina / originado_por (3 triplas: T01–T03 | PROIBIDO PRB -> origina -> ACA)
        NEC -->|"R01 [T01] → origina<br/>← originado_por (0..N / 0..N)"| REQ
        NEC -->|"R01 [T02] → origina<br/>← originado_por (excl. T12)"| ACA
        PRB -->|"R01 [T03] → origina<br/>← originado_por (0..N / 0..N)"| REQ

        %% R02. expoe / exposto_por (3 triplas: T04–T06)
        R_EXP(["R02 [T04–T06]<br/>→ expoe<br/>← exposto_por"])
        EVI --> R_EXP
        ACA --> R_EXP
        VER --> R_EXP
        R_EXP -->|"0..N / 0..N"| PRB

        %% R03. motiva / motivado_por (6 triplas: T07–T12)
        R_MOT(["R03 [T07–T12]<br/>→ motiva<br/>← motivado_por"])
        MOT --> R_MOT
        PRB --> R_MOT
        NEC --> R_MOT
        R_MOT -->|"0..N / 0..N"| DEC
        R_MOT -->|"0..N / 0..N (T12 excl. T02)"| ACA

        %% R04. fundamenta / fundamentado_por (9 triplas: T13–T21)
        R_FUN(["R04 [T13–T21]<br/>→ fundamenta<br/>← fundamentado_por"])
        EVI --> R_FUN
        JUS --> R_FUN
        ARQ --> R_FUN
        R_FUN -->|"0..N / 0..N"| DEC
        R_FUN -->|"0..N / 0..N"| CON
        R_FUN -->|"0..N / 0..N"| INT

        %% R05. especifica / especificado_por (4 triplas: T22–T25)
        R_ESP(["R05 [T22–T25]<br/>→ especifica<br/>← especificado_por"])
        REQ --> R_ESP
        ARQ --> R_ESP
        R_ESP -->|"0..N / 0..N"| CAC
        R_ESP -->|"0..N / 0..N (T25: #secao)"| IMP

        %% R06. determina / determinado_por (6 triplas: T26–T31)
        R_DET(["R06 [T26–T31]<br/>→ determina<br/>← determinado_por"])
        DEC --> R_DET
        ARQ --> R_DET
        R_DET -->|"0..N / 0..N (T29: #secao)"| IMP
        R_DET -->|"0..N / 0..N"| ACA
        R_DET -->|"0..N / 0..N"| REQ

        %% R07. implementa / implementado_por (3 triplas: T32–T34)
        R_IMP(["R07 [T32–T34]<br/>→ implementa (obrig. p/ IMP)<br/>← implementado_por"])
        IMP --> R_IMP
        R_IMP -->|"0..N / 0..N"| REQ
        R_IMP -->|"0..N / 0..N"| ARQ
        R_IMP -->|"0..N / 0..N"| DEC

        %% R08. verifica / verificado_por (3 triplas: T35–T37)
        R_VER(["R08 [T35–T37]<br/>→ verifica<br/>← verificado_por"])
        VER --> R_VER
        R_VER -->|"0..N / 0..N"| IMP
        R_VER -->|"0..N / 0..N"| REQ
        R_VER -->|"0..N / 0..N"| CAC

        %% R09. valida / validado_por (3 triplas: T38–T40)
        R_VAL(["R09 [T38–T40]<br/>→ valida<br/>← validado_por"])
        VAL --> R_VAL
        R_VAL -->|"0..N / 0..N"| NEC
        R_VAL -->|"0..N / 0..N"| CAC
        R_VAL -->|"0..N / 0..N"| DEC

        %% R10. produz / produzido_por (4 triplas: T41–T44)
        R_PRO(["R10 [T41–T44]<br/>→ produz<br/>← produzido_por"])
        ACA --> R_PRO
        R_PRO -->|"T41: 0..N / 1..1 (vig.)"| IMP
        R_PRO -->|"T42: 0..N / 1..1 (vig.)"| EVI
        R_PRO -->|"T43: 0..N / 0..1"| CON
        R_PRO -->|"T44: 0..N / 0..N"| ARQ

        %% Emenda pendente / regra transitória (T45–T46 — D06 e A31.13)
        R_COM(["Emenda [T45–T46] (D06 / A31.13)<br/>Provisório: R12 depende_de<br/>Proposto: → comprovado_por / ← comprova"])
        VER -.-> R_COM
        VAL -.-> R_COM
        R_COM -.->|"1..N (obrig. p/ Aprov./Aceita)"| EVI
    end

    %% =================================================================
    %% 3. VÍNCULOS TRANSVERSAIS E GOVERNANÇA (4 PARES RECÍPROCOS: R11–R14)
    %% =================================================================
    subgraph SG_TRANS ["3. Vínculos Transversais e Governança (R11–R14 | Alinhados ao ARQ-CMS-000)"]
        direction LR

        %% R11. substitui / substituido_por
        NOVO["DEC / ARQ / IMP<br/>(versão nova — mesmo tipo)"]
        HIST["Versão histórica anterior<br/>(sem novos vínculos ativos)"]
        NOVO -->|"R11: → substitui / ← substituido_por<br/>0..N / 0..1 | ACÍCLICO (AUD-09)"| HIST

        %% R12. depende_de / condiciona
        DEP_A["Registro A<br/>(qualquer dos 15 tipos)"]
        DEP_B["Registro B<br/>(equiv. requires no ARQ-CMS-000)"]
        DEP_A -->|"R12: → depende_de / ← condiciona<br/>0..N / 0..N | ACÍCLICO (AUD-08)"| DEP_B

        %% R13. contradiz / contradito_por
        CONF_A["Fonte / Registro A<br/>(ex.: NB-AUTODEV)"]
        CONF_B["Fonte / Registro B<br/>(ex.: NB-ARQ)"]
        CONF_A -->|"R13: → contradiz / ← contradito_por<br/>0..N / 0..N | Aberta BLOQUEIA E1/E2 (AUD-10)"| CONF_B

        %% R14. registra_lacuna / lacuna_em
        ANY_REG["Qualquer dos 15 registros<br/>(proibido LAC → LAC)"]
        LAC["LAC-NNN — Lacuna<br/>Entrada: 1..N | Saída cadeia: 0..0<br/>Bloqueante impede Vigente/ACEITA"]
        ANY_REG -->|"R14: → registra_lacuna / ← lacuna_em<br/>0..N / 1..N (sem LAC órfã)"| LAC
    end

    %% =================================================================
    %% 4. REGRAS DE EXCEÇÃO E CONTROLES DE FRONTEIRA
    %% =================================================================
    subgraph SG_EXC ["4. Regras de Exceção e Controles de Fronteira (Normativas)"]
        direction LR
        EX1[["EX-01 | Proibição explícita<br/>PRB → origina → ACA é PROIBIDO.<br/>Rotas válidas: PRB→origina→REQ,<br/>PRB→motiva→DEC ou PRB→motiva→ACA."]]
        EX2[["EX-02 | Lista Fechada (Default-Deny)<br/>Qualquer tripla fora de T01–T44 e<br/>R11–R14 é rejeitada na Etapa 7,<br/>mesmo quando recíproca."]]
        EX3[["EX-03 | Pares Multipredicados<br/>NEC→ACA: T02 (origina) e T12 (motiva)<br/>são mutuamente exclusivos.<br/>ARQ→IMP: T25 e T29 coexistem só em<br/>escopos/#secao distintos."]]
        EX4[["EX-04 | Rastreabilidade de IMP<br/>R07 (IMP→implementa→REQ/ARQ/DEC)<br/>é obrigatório. T23, T25, T26 e T29<br/>são vínculos complementares."]]
        EX5[["EX-05 | Separação de Ciclos<br/>Ciclos semânticos são permitidos na<br/>cadeia principal (marcar visitados).<br/>PROIBIDOS: ciclos em R11/R12 e<br/>auto-laços (X, r, X)."]]
        EX6[["EX-06 | Governança de Estado<br/>R11 substitui bloqueia novos vínculos<br/>ativos na versão antiga. R13 aberta e<br/>LAC bloqueante travam E1/E2 e aceite."]]
        EX7[["EX-07 | Lastro de VER/VAL (D06)<br/>Proibido encerrar VER/VAL sem EVI.<br/>Regra transitória: usar R12 depende_de<br/>até aprovação formal de T45/T46."]]
    end

    %% =================================================================
    %% ESTILOS VISUAIS
    %% =================================================================
    classDef entidade fill:#e8f1fb,stroke:#2563eb,stroke-width:1.5px,color:#0f172a
    classDef vinculo fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#451a03
    classDef governanca fill:#f3e8ff,stroke:#7c3aed,stroke-width:1.5px,color:#2e1065
    classDef gate fill:#ecfdf5,stroke:#059669,stroke-width:2px,color:#064e3b
    classDef erro fill:#fef2f2,stroke:#dc2626,stroke-width:1.5px,color:#7f1d1d
    classDef emenda fill:#fff7ed,stroke:#ea580c,stroke-width:2px,stroke-dasharray: 5 5,color:#7c2d12
    classDef excecao fill:#f8fafc,stroke:#475569,stroke-width:1.5px,color:#0f172a

    class NEC,PRB,MOT,EVI,JUS,REQ,DEC,ARQ,CON,INT,CAC,ACA,IMP,VER,VAL,ORIG_A,DEST_B entidade
    class R_EXP,R_MOT,R_FUN,R_ESP,R_DET,R_IMP,R_VER,R_VAL,R_PRO vinculo
    class NOVO,HIST,DEP_A,DEP_B,CONF_A,CONF_B,ANY_REG,LAC governanca
    class E7_REC,E7_MAT,E7_GOV,E7_OK gate
    class E7_ERR erro
    class R_COM emenda
    class EX1,EX2,EX3,EX4,EX5,EX6,EX7 excecao
```

---

<a id="assunto-ass-0150"></a>
##### O que foi consolidado sobre o diagrama original

* **Etapa 7 expandida em 3 portões (`7A`, `7B`, `7C`):** substituiu a notação ambígua `A → B / B ← A` por `(A, r, B) ⇔ (B, r⁻¹, A)`, incorporou *Default-Deny*, cardinalidades, bloqueios de `E1/E2`, aciclicidade de `R11/R12` e exigência de lastro em `EVI` (`D06`).
* **15 entidades com cardinalidades normativas embutidas:** cada nó exibe seus mínimos globais em regime *Vigente/Concluído* (distinguindo raízes `NEC`/`MOT`/`JUS` e folhas `CON`/`INT`/`CAC`).
* **44 triplas intactas (`T01`–`T44`) + marcação de exceções:** os pares multipredicados (`T02` vs. `T12` e `T25` vs. `T29`) e as cardinalidades `1..1` de `ACA → IMP/EVI` aparecem diretamente nas arestas.
* **Emenda visual diferenciada (tracejada em laranja):** `T45`/`T46` (`VER/VAL → EVI`) está separada visualmente das 44 triplas fixas, sinalizando a regra transitória via `R12` (`depende_de`) até a ratificação formal.
* **Bloco 4 (`EX-01` a `EX-07`):** transforma as 7 regras de exceção em artefato visual auditável no próprio diagrama.

---

<a id="msg-u-0008"></a>
## MSG-U-0008 — Utilizador — source #15 — responde a MSG-IA-0007 — 2026-12-29T15:50

## #15 · Utilizador · 12/29/2026, 15:50

<a id="assunto-ass-0151"></a>
**Assunto [grafo/auditoria]: Especificação da auditoria do grafo**

Com base no diagrama consolidado e no ARQ-CMS-000, especifique o contrato formal de auditoria da Etapa 7 detalhando cada controle AUD-01 a AUD-14, regras de severidade, bloqueios em E1/E2 e integração com o indexador SQLite.

---

<a id="msg-ia-0008"></a>
## MSG-IA-0008 — IA (Gemini) — source #16 — responde a MSG-U-0008 — 2026-12-29T15:50

## #16 · Gemini · 12/29/2026, 15:50 · gemini-4-neon

<a id="assunto-ass-0152"></a>
**Assunto [grafo/auditoria]: Auditoria como controle de passagem**

O contrato formal da **Etapa 7** converte o grafo de rastreabilidade em um **verificador determinístico de portões** alinhado ao **ARQ-CMS-000** (**D02**, **D04**, **D06**, **D08** e **A31.13**). Ele substitui a checagem isolada de reciprocidade por **14 controles auditáveis (`AUD-01` a `AUD-14`)**, executados sobre o índice reconstruível em SQLite antes de liberar contexto (**E1**) ou admitir entregas (**E2**).

---

<a id="assunto-ass-0153"></a>
#### 1. Modelo de Severidade e Regimes de Execução

A severidade varia conforme o ciclo de vida do registro (**Rascunho** vs. **Vigente/Concluído**), evitando travar a escrita inicial sem abrir brechas na produção:

| Nível | Em *Rascunho* | Em *Vigente / E1 / E2* |
| :--- | :--- | :--- |
| **S0 — Bloqueante** | Rejeita gravação no índice | Bloqueia **E1**, **E2** e promoção (`BLOQUEADA`) |
| **S1 — Crítica** | Registra pendência (`PENDENTE`) | Bloqueia **E2** e promoção a *Vigente/Aceita* |
| **S2 — Alerta** | Aviso no relatório | Exige `LAC` ou `DEC` de risco para avançar |
| **S3 — Informativa** | Log de auditoria | Não bloqueia; orienta busca e manutenção |

<a id="assunto-ass-0154"></a>
**Assunto [auditoria/portoes]: Critério de aprovação de um lote**

**Regra de decisão do contrato:** um lote só recebe status **`APROVADO`** (liberando seleção em **E1** ou passagem a **`EM_REVISAO`** em **E2**) quando possui **zero falhas `S0`** e **zero falhas `S1`** aplicáveis ao portão avaliado.

---

<a id="assunto-ass-0155"></a>
#### 2. Catálogo dos 14 Controles (`AUD-01` a `AUD-14`)

<a id="assunto-ass-0156"></a>
##### Base Estrutural e Índice (`D02`, `D04`, `D08`)

<a id="assunto-ass-0157"></a>
**Assunto [documentacao/identidade]: Unicidade e validade de cada nota**

* **`AUD-01` — Identidade Única, Esquema e Hash (`S0`)**
  * **Regra:** toda nota no cofre deve possuir chave única `system + id`, `type` pertencente ao conjunto fechado (15 tipos + `LAC`), `status` válido e hash **SHA-256** calculado do conteúdo bruto.
  * **Bloqueio:** impede a indexação e trava **E1** e **E2** em caso de ID duplicado, tipo fora do dicionário ou cabeçalho YAML malformado.

<a id="assunto-ass-0158"></a>
**Assunto [grafo/integridade-referencial]: Resolução de todas as referências**

* **`AUD-02` — Integridade Referencial (`S0`)**
  * **Regra:** todo `target_id` citado em `R01`–`R14` ou em `requires` deve resolver para um registro existente na tabela `nodes`.
  * **Bloqueio:** falha imediata se houver ponteiro quebrado ou referência a arquivo removido sem registro de arquivamento.

<a id="assunto-ass-0159"></a>
**Assunto [grafo/sincronismo]: Atualidade do índice antes das consultas**

* **`AUD-14` — Sincronismo e Reprodutibilidade do Índice SQLite (`S0`)**
  * **Regra:** o SQLite é um índice derivado e descartável (**D08**). Antes de qualquer leitura em **E1** ou validação em **E2**, compara-se o SHA-256 dos arquivos no disco com `nodes.sha256`.
  * **Bloqueio:** qualquer divergência invalida a consulta determinística (**D02**) e exige `rebuild` completo antes de liberar contexto (`N0/N1/N2`).

---

<a id="assunto-ass-0160"></a>
##### Portão 7A — Reciprocidade Formal e Matriz Normativa

<a id="assunto-ass-0161"></a>
**Assunto [grafo/reciprocidade]: Correspondência dos predicados inversos**

* **`AUD-03` — Reciprocidade Formal de Predicados (`S0`)**
  * **Regra:** para toda aresta declarada, exige correspondência exata do par direto/inverso: $(A, r, B) \iff (B, r^{-1}, A)$.
  * **Bloqueio:** reprova tanto aresta unilateral quanto inverso trocado (ex.: `NEC → origina → ACA` pareado com `ACA → motivado_por → NEC`).

<a id="assunto-ass-0162"></a>
**Assunto [grafo/matriz]: Admissibilidade das triplas**

* **`AUD-04` — Lista Fechada (*Default-Deny*) e Exceções Proibidas (`S0`)**
  * **Regra:** toda tripla `(Origem.type, r, Destino.type)` deve constar na tabela normativa **T01–T44** ou **R11–R14** (**EX-02**).
  * **Bloqueio:** rejeita automaticamente qualquer combinação fora da matriz — inclusive `PRB → origina → ACA` (**EX-01**) e `LAC → LAC` — mesmo que ambos os arquivos declarem reciprocidade.

<a id="assunto-ass-0163"></a>
**Assunto [grafo/multiplos-predicados]: Controle de autorrelações e predicados concorrentes**

* **`AUD-05` — Pares Multipredicados e Proibição de Auto-Laços (`S0`)**
  * **Regra:** proíbe qualquer auto-laço $(X, r, X)$ (**EX-05**); impõe exclusão mútua entre `T02` (`origina`) e `T12` (`motiva`) no mesmo par de instâncias `NEC → ACA`; permite coexistência de `T25` (`especifica`) e `T29` (`determina`) em `ARQ → IMP` apenas quando declararem âncoras `#secao` distintas (**EX-03**).
  * **Bloqueio:** reprova o registro imediatamente nos portões **E1** e **E2**.

---

<a id="assunto-ass-0164"></a>
##### Portão 7B — Cardinalidades e Conectividade do Grafo

<a id="assunto-ass-0165"></a>
**Assunto [grafo/cardinalidade]: Conferência de mínimos e máximos por regime**

* **`AUD-06` — Cardinalidades Mínimas e Máximas por Regime (`S1` em Vigente / `S2` em Rascunho)**
  * **Regra:** valida os mínimos globais por tipo e tetos máximos da matriz normativa:
    * `IMP` vigente exige `1..1` `produzido_por` (`ACA`) e `1..N` `implementa` (`REQ|ARQ|DEC`) (**EX-04**).
    * `EVI` vigente exige `1..1` `produzido_por` (`ACA`) e `1..N` vínculos de uso (`PRB`, `DEC`, `CON`, `INT` ou `VER`/`VAL`).
    * `DEC` vigente exige simultaneamente `1..N` `motivado_por` **e** `1..N` `fundamentado_por`.
    * `REQ` *Pronto para Execução* exige `1..N` origem (`NEC|PRB|DEC|ARQ`) e `1..N` `especifica` (`CAC`).
    * `CAC`, `CON`, `INT` e `LAC` exigem suas entradas mínimas (`1..N`) e mantêm saída `0..0` na cadeia principal.
    * Tetos máximos: `0..1` em `R11` (`substituido_por`) e `0..1` em `T43` (`ACA → CON`).
  * **Bloqueio:** impede promoção para *Vigente/Pronto* e bloqueia **E2**.

<a id="assunto-ass-0166"></a>
**Assunto [grafo/conectividade]: Identificação de órfãos e ilhas**

* **`AUD-07` — Detecção de Órfãos e Subgrafos Desconectados (`S1`)**
  * **Regra:** nenhum registro *Vigente* pode ter grau zero (órfão), e nenhum componente conexo fechado pode existir sem alcançar pelo menos um nó raiz legítimo (`NEC`, `MOT`, `JUS`, ou `PRB` ancorado em `EVI`/`ACA`/`VER`).
  * **Bloqueio:** elimina os dois cenários críticos em que a reciprocidade isolada falhava (nó isolado e "ilha" autorreferente desconectada de origem).

---

<a id="assunto-ass-0167"></a>
##### Portão 7C — Ciclos, Governança de Estado e Lastro (`E1/E2`, `D06`)

<a id="assunto-ass-0168"></a>
**Assunto [grafo/ciclos]: Aciclicidade das dependências**

* **`AUD-08` — Aciclicidade do Grafo de Dependências (`R12` / `requires`) (`S0`)**
  * **Regra:** o subgrafo formado exclusivamente por `R12` (`depende_de`) deve ser estritamente acíclico (DAG). Ciclos semânticos na cadeia principal (`R01`–`R10`, como `ACA → EVI → PRB → ACA`) são classificados como **`S3` (Informativa)** e exigem conjunto de visitados na travessia (**EX-05**).
  * **Bloqueio:** qualquer ciclo em `R12` trava **E1** (impossibilita resolução determinística de `requires`) e **E2**.

<a id="assunto-ass-0169"></a>
**Assunto [grafo/sucessao]: Verificação da cadeia de versões**

* **`AUD-09` — Cadeia de Sucessão e Vigência (`R11` — `substitui`) (`S0` para ciclos/tipos / `S1` para vínculo em obsoleto)**
  * **Regra:** `R11` aceita apenas pares do **mesmo tipo** (`DEC→DEC`, `ARQ→ARQ`, `IMP→IMP`), sem ciclos nem bifurcações não resolvidas (`0..1` sucessora ativa). Versões em estado `Substituído` ficam impedidas de receber novos vínculos ativos (`implementa`, `determina`, `especifica`), salvo auditoria histórica ou `VER`/`VAL` retroativas (**EX-06**).
  * **Bloqueio:** trava **E1** se o pacote de contexto tentar puxar norma substituída como vigente; trava **E2** se uma nova entrega implementar versão obsoleta.

<a id="assunto-ass-0170"></a>
**Assunto [grafo/contradicoes]: Bloqueio por incompatibilidade aberta**

* **`AUD-10` — Conflito Material Aberto (`R13` — `contradiz`) (`S0`)**
  * **Regra:** qualquer aresta `R13` ativa envolvendo dois registros vigentes (ou fontes no escopo da tarefa) coloca automaticamente os registros afetados em estado **`BLOQUEADA`** até resolução formal por `DEC` ou `R11` (**EX-06**).
  * **Bloqueio:** impede a montagem de contexto em **E1** (o agente não pode executar sob premissas contraditórias) e bloqueia a admissão em **E2**.

<a id="assunto-ass-0171"></a>
**Assunto [grafo/lacunas]: Efeito de lacunas impeditivas**

* **`AUD-11` — Governança de Lacunas (`R14` — `LAC`) (`S0` se bloqueante / `S2` se não bloqueante)**
  * **Regra:** uma `LAC` marcada com `blocking = 1` impede que o registro vinculado passe para *Vigente*, bloqueia execução em **E1** quando afeta o escopo da tarefa e impede que `IMP`, `VER` ou `VAL` avancem para `ACEITA`. Lacunas não bloqueantes exigem `DEC` registrando aceite de risco (**EX-06**).
  * **Bloqueio:** trava **E1/E2** enquanto houver lacuna bloqueante em aberto no fecho da tarefa.

<a id="assunto-ass-0172"></a>
**Assunto [evidencias/vinculacao]: Prova obrigatória para concluir verificações e validações**

* **`AUD-12` — Lastro Probatório de `VER` e `VAL` em `EVI` (`S0` — `D06` e `A31.13`)**
  * **Regra:** proíbe concluir `VER` ou `VAL` sem vínculo verificável a pelo menos uma `EVI` válida (regra transitória via `R12 depende_de → EVI` até ratificação de `T45`/`T46` `comprovado_por`) cujo artefato físico possua SHA-256 conferido (**EX-07**). Se o veredicto de `VER` for *Reprovado*, exige `1..N` arestas `T06` (`VER → expoe → PRB`).
  * **Bloqueio:** impede falsas declarações de conclusão por agentes (**A31.13**) e bloqueia **E2**.

<a id="assunto-ass-0173"></a>
**Assunto [governanca/verificacao-independente]: Independência no fechamento da entrega**

* **`AUD-13` — Fechamento de Entrega e Independência de Verificação (`S1` — `D06`)**
  * **Regra:** para promoção de entrega em **E2** (`EM_REVISAO` → `ACEITA`):
    * `IMP` exige `1..N` `VER` aprovada cujo `actor_id` seja distinto do agente executor da `ACA`/`IMP` (verificação independente, **D06**);
    * `REQ` *Atendido* exige `1..N` `IMP` + `1..N` `VER`;
    * `NEC` *Fechada* exige `1..N` `VAL` com decisão humana identificada (`ACEITA` ou `DEVOLVIDA`).
  * **Bloqueio:** impede autoaprovação por agente e bloqueia fechamento sem cadeia completa de garantia.

---

<a id="assunto-ass-0174"></a>
#### 3. Matriz de Bloqueios nos Portões `E1` e `E2` (`ARQ-CMS-000`)

No fluxo do `ARQ-CMS-000`, a Etapa 7 não roda apenas "no final": ela atua em três momentos específicos com escopos diferentes:

| Portão | Controles obrigatórios | Ação em caso de falha |
| :--- | :--- | :--- |
| **E1 — Pré-execução** *(montagem de contexto `N0/N1/N2`)* | `AUD-01`, `02`, `03`, `04`, `05`, `08`, `09`, `10`, `11`, `14` *(no fecho da tarefa)* | **Não gera pacote de contexto**; marca tarefa como `BLOQUEADA` ou `PENDENTE` |
| **E2 — Pós-execução** *(admissão da entrega do agente)* | **Todos (`AUD-01` a `AUD-14`)** sobre artefatos criados/alterados e vizinhança | **Rejeita admissão**; entrega permanece `BLOQUEADA` ou `DEVOLVIDA` (não vai a `ACEITA`) |
| **Promoção no Cofre** *(*Rascunho* → *Vigente*)* | `AUD-01` a `AUD-11` e `AUD-14` *(no subgrafo promovido)* | Mantém nota em `Rascunho`; exige correção ou registro de `DEC`/`LAC` |

---

<a id="assunto-ass-0175"></a>
#### 4. Integração com o Indexador SQLite (`D08`)

O indexador lê os arquivos Markdown + cabeçalho YAML do cofre, reconstrói o banco SQLite de forma determinística (`rebuild` completo ou incremental validado por SHA-256) e executa a auditoria diretamente sobre quatro tabelas centrais.

<a id="assunto-ass-0176"></a>
##### 4.1 Esquema Mínimo do Índice e Auditoria

<a id="assunto-ass-0177"></a>
**Assunto [grafo/indice-sqlite]: Persistência dos registros e vínculos**

```sql
-- 1. Nós indexados (chave única system + id, hash SHA-256)
CREATE TABLE nodes (
  node_key   TEXT PRIMARY KEY,        -- ex.: 'CMS:REQ-022'
  system     TEXT NOT NULL,
  id         TEXT NOT NULL,
  type       TEXT NOT NULL CHECK (type IN (
               'NEC','PRB','MOT','EVI','JUS','REQ','DEC','ARQ',
               'CON','INT','CAC','ACA','IMP','VER','VAL','LAC'
             )),
  status     TEXT NOT NULL CHECK (status IN (
               'RASCUNHO','VIGENTE','PRONTO','CONCLUIDO',
               'SUBSTITUIDO','BLOQUEADA','PENDENTE',
               'EM_REVISAO','ACEITA','DEVOLVIDA'
             )),
  blocking   INTEGER NOT NULL DEFAULT 0, -- usado em LAC (1 = bloqueante)
  actor_id   TEXT,                       -- executor/verificador/humano (D06)
  verdict    TEXT,                       -- APROVADO/REPROVADO/ACEITA/DEVOLVIDA
  file_path  TEXT NOT NULL UNIQUE,
  sha256     TEXT NOT NULL,
  UNIQUE(system, id)
);

-- 2. Arestas declaradas nos cabeçalhos YAML (diretas e inversas)
CREATE TABLE edges (
  src_key    TEXT NOT NULL,
  predicate  TEXT NOT NULL,
  dst_key    TEXT NOT NULL,
  section    TEXT DEFAULT '',         -- âncora #secao (obrig. em EX-03 ARQ->IMP)
  resolved   INTEGER NOT NULL DEFAULT 0, -- 1 quando R13 foi encerrada
  PRIMARY KEY (src_key, predicate, dst_key, section)
);

-- 3. Matriz normativa fechada (T01-T44, T45/T46 opcional, R11-R14)
CREATE TABLE allowed_triples (
  src_type   TEXT NOT NULL,           -- '*' para curinga em R12/R13/R14
  predicate  TEXT NOT NULL,
  inv_pred   TEXT NOT NULL,
  dst_type   TEXT NOT NULL,
  rel_group  TEXT NOT NULL,           -- 'R01'..'R14' ou 'EMENDA'
  same_type  INTEGER NOT NULL DEFAULT 0, -- 1 para R11 (substitui)
  PRIMARY KEY (src_type, predicate, dst_type)
);

-- 4. Trilha imutável das execuções da Etapa 7
CREATE TABLE audit_runs (
  run_id     TEXT PRIMARY KEY,
  gate       TEXT NOT NULL CHECK (gate IN ('E1','E2','PROMOCAO','FULL')),
  started_at TEXT NOT NULL,
  status     TEXT NOT NULL CHECK (status IN ('APROVADO','REPROVADO','BLOQUEADA')),
  s0_count   INTEGER NOT NULL,
  s1_count   INTEGER NOT NULL,
  s2_count   INTEGER NOT NULL
);

CREATE TABLE audit_findings (
  run_id     TEXT NOT NULL REFERENCES audit_runs(run_id),
  control_id TEXT NOT NULL,           -- 'AUD-01'..'AUD-14'
  severity   TEXT NOT NULL CHECK (severity IN ('S0','S1','S2','S3')),
  node_key   TEXT,
  detail     TEXT NOT NULL
);
```

<a id="assunto-ass-0180"></a>
##### 4.2 Estratégia de Execução dos Controles no SQLite

A maior parte dos controles roda em SQL puro (determinístico e rápido); apenas `AUD-07` (conectividade) e `AUD-08`/`AUD-09` (aciclicidade) usam CTE recursiva ou travessia em memória no script do verificador:

* **`AUD-02` (referências quebradas):** `LEFT JOIN nodes` sobre `edges.dst_key` retornando linhas onde `nodes.node_key IS NULL`.
* **`AUD-03` (reciprocidade formal):** auto-junção de `edges e1` com `allowed_triples m` verificando se existe `edges e2` com `e2.src_key = e1.dst_key`, `e2.dst_key = e1.src_key` e `e2.predicate = m.inv_pred`.
* **`AUD-04` (*Default-Deny*):** junta `edges` com `nodes` (origem e destino) e rejeita qualquer linha sem correspondência em `allowed_triples` (respeitando `same_type = 1` em `R11` e bloqueando `LAC → LAC` e `PRB → origina → ACA`).
* **`AUD-05` (multipredicado e auto-laço):** consulta `src_key = dst_key`; checa pares `NEC → ACA` com `COUNT(DISTINCT predicate) > 1` em `('origina','motiva')`; checa pares `ARQ → IMP` com `('especifica','determina')` onde `section = ''` ou `section` é idêntica.
* **`AUD-06`, `10`, `11`, `12`, `13` (cardinalidades e governança):** agregações `GROUP BY node_key` filtradas por `status` e `type`, comparando contagens contra os mínimos da matriz, checando `e.predicate = 'contradiz' AND e.resolved = 0` (`AUD-10`), `LAC.blocking = 1` (`AUD-11`), existência de `EVI` com `sha256` validado (`AUD-12`) e `ver.actor_id!= imp.actor_id` (`AUD-13`).
* **`AUD-07` e `AUD-08`/`AUD-09` (grafo):** ordenação topológica (algoritmo de Kahn) em Python sobre as arestas `depende_de` (`R12`) e `substitui` (`R11`) para detectar ciclos em tempo linear $O(V + E)$, seguida de BFS/DFS não direcionada a partir dos nós raiz para identificar ilhas desconectadas (`AUD-07`).

<a id="assunto-ass-0181"></a>
##### 4.3 Ordem Determinística do Pipeline da Etapa 7

1. **Sincronismo (`AUD-14` + `AUD-01`):** varre o cofre, recalcula SHA-256 e reconstrói o SQLite se houver diferença; aborta se houver erro de esquema/ID.
2. **Integridade Estrutural (`AUD-02` → `AUD-05`):** valida ponteiros, reciprocidade exata, lista fechada e multipredicados.
3. **Integridade de Grafo e Cardinalidade (`AUD-06` → `AUD-09`):** valida mínimos/máximos por regime, ilhas/órfãos e aciclicidade de `R11`/`R12`.
4. **Governança e Lastro (`AUD-10` → `AUD-13`):** aplica bloqueios de conflito (`R13`), lacunas (`R14`), lastro probatório em `EVI` (`D06`/`A31.13`) e independência de verificação.
5. **Emissão do Manifesto de Auditoria:** grava `audit_runs` e `audit_findings` e retorna veredicto binário ao orquestrador dos portões **E1** ou **E2**.

---

<a id="msg-u-0009"></a>
## MSG-U-0009 — Utilizador — source #17 — responde a MSG-IA-0008 — 2026-12-29T16:22

## #17 · Utilizador · 12/29/2026, 16:22

<a id="assunto-ass-0182"></a>
**Assunto [documentacao/metadados]: Escopo do primeiro padrão de cabeçalho**

Com base no contrato da Etapa 7 e no esquema SQLite proposto, defina o padrão oficial de cabeçalho YAML das notas do cofre para suportar os 15 tipos de registro, LAC, as 14 relações recíprocas e o campo requires.

---

<a id="msg-ia-0009"></a>
## MSG-IA-0009 — IA (Gemini) — source #18 — responde a MSG-U-0009 — 2026-12-29T16:22

## #18 · Gemini · 12/29/2026, 16:22 · gemini-4-neon

<a id="assunto-ass-0183"></a>
**Assunto [documentacao/metadados]: Cabeçalho como fonte de dados do índice**

O cabeçalho YAML (*frontmatter*) é a fonte única de verdade de cada nota do cofre (**ARQ-CMS-000**, **D08**). Ele é estruturado sob política fechada (*strict schema*): toda chave mapeia deterministicamente para `nodes` e `edges` no SQLite, eliminando campos livres e garantindo que os 14 controles da **Etapa 7** rodem sem ambiguidade (**D02**, **D04**).

---

<a id="assunto-ass-0184"></a>
#### 1. Estrutura Canônica do Cabeçalho YAML

Todo arquivo Markdown do cofre inicia com o bloco delimitado por `---` em **UTF-8 (sem BOM)** e quebras de linha **LF**.

<a id="assunto-ass-0185"></a>
**Assunto [documentacao/metadados]: Propriedades comuns e condicionais em inglês**

```yaml
---
schema_version: "1.0"
system: "CMS"
id: "REQ-022"
type: "REQ"          # 15 tipos normativos ou LAC
title: "Comparação exata de identificador na busca"
status: "PRONTO"     # Enum fechado do SQLite
version: "1.0.0"     # Obrigatório em DEC, ARQ, IMP
updated_at: "2026-12-29T16:00:00-03:00"

# Campos condicionais por tipo (omitir quando não aplicáveis)
blocking: false      # Obrigatório apenas em LAC
actor_id: "usr:ana"  # Obrigatório em ACA, IMP, VER, VAL (Vigente/Concl.)
verdict: "APROVADO"  # Obrigatório em VER e VAL concluídos
artifact:            # Obrigatório em EVI vigente
  path: "evidencias/TAR-007/pytest.log"
  sha256: "e3b0c44298fc1c149afbf4c8996fb924..."

# Fonte canônica da direção direta de R12 (depende_de)
requires:
  - "CMS:ARQ-000#secao-03"
  - "CMS:DEC-014"

# Demais relações recíprocas (R01-R11, R12 inverso, R13, R14)
relations:
  originado_por:
    - "CMS:NEC-001"
  especifica:
    - "CMS:CAC-022-01"
  condiciona:
    - "CMS:IMP-022"
  contradiz:
    - target: "CMS:REQ-019"
      resolved: false
      resolved_by: null
  registra_lacuna:
    - "CMS:LAC-004"
---
```

<a id="assunto-ass-0188"></a>
**Assunto [grafo/sincronismo]: Cálculo externo da integridade da nota**

> **Regra de integridade de hash (`AUD-01` / `AUD-14`):** o campo `nodes.sha256` do SQLite é **sempre calculado externamente** sobre os bytes do arquivo `.md` e **nunca** declarado no YAML da própria nota (evitando dependência circular). Apenas `EVI` declara `artifact.sha256`, que aponta para o arquivo de prova externo.

---

<a id="assunto-ass-0189"></a>
#### 2. Dicionário de Campos e Mapeamento para o SQLite

| Campo YAML | Exigência | Destino SQLite |
| :--- | :--- | :--- |
| `schema_version` | Obrigatório (`"1.0"`) | Validação `AUD-01` |
| `system` | Obrigatório (`^[A-Z0-9_-]+$`) | `nodes.system` e prefixo de `node_key` |
| `id` | Obrigatório (`^[A-Z]+-[0-9A-Z-]+$`) | `nodes.id` e sufixo de `node_key` |
| `type` | Obrigatório (15 tipos ou `LAC`) | `nodes.type` |
| `title` | Obrigatório (string não vazia) | Metadado de índice (`N0`) |
| `status` | Obrigatório (10 estados fechados) | `nodes.status` |
| `updated_at` | Obrigatório (ISO-8601 com fuso) | Metadado de auditoria |
| `version` | Obrigatório em `DEC`, `ARQ`, `IMP` | Controle de sucessão (`R11`) |
| `blocking` | Obrigatório apenas em `LAC` (bool) | `nodes.blocking` (`0` ou `1`) |
| `actor_id` | Obrigatório em `ACA`, `IMP`, `VER`, `VAL` | `nodes.actor_id` (`AUD-13`) |
| `verdict` | Obrigatório em `VER` e `VAL` concluídos | `nodes.verdict` (`AUD-12`/`13`) |
| `artifact` | Obrigatório em `EVI` vigente (`path`, `sha256`) | Lastro físico conferido no `AUD-12` |
| `requires` | Obrigatório (lista, pode ser `[]`) | `edges` com `predicate = 'depende_de'` |
| `relations` | Obrigatório (mapa, pode ser `{}`) | `edges` (demais predicados) |

<a id="assunto-ass-0190"></a>
##### Domínios Fechados (`AUD-01`)

* **`type` (16 valores exatos):** `NEC`, `PRB`, `MOT`, `EVI`, `JUS`, `REQ`, `DEC`, `ARQ`, `CON`, `INT`, `CAC`, `ACA`, `IMP`, `VER`, `VAL`, `LAC`.
* **`status` (10 valores exatos):** `RASCUNHO`, `VIGENTE`, `PRONTO`, `CONCLUIDO`, `SUBSTITUIDO`, `BLOQUEADA`, `PENDENTE`, `EM_REVISAO`, `ACEITA`, `DEVOLVIDA`.
* **`verdict` por tipo:**
  * Em `VER`: `APROVADO` ou `REPROVADO`.
  * Em `VAL`: `ACEITA` ou `DEVOLVIDA`.
* **`actor_id` (prefixo obrigatório para `AUD-13` / `D06`):** `hum:<identificador>` (humano), `agt:<nome-sessao>` (agente executor) ou `ver:<nome-instancia>` (verificador independente). Em `VAL` concluída, o prefixo `hum:` é obrigatório.

---

<a id="assunto-ass-0191"></a>
#### 3. Contrato do Campo `requires` e das 14 Relações Recíprocas

<a id="assunto-ass-0192"></a>
##### 3.1 Integração entre `requires` e `R12` (Fonte Única de Verdade)

Para manter compatibilidade nativa com o **ARQ-CMS-000** (partes 03 e 05) sem criar duplicidade com `R12`:

1. **`requires` é o único local permitido para a direção direta de `R12` (`depende_de`).** Declarar a chave `depende_de` dentro de `relations` gera falha imediata **`S0` no `AUD-01`**.
2. Durante a indexação SQLite, cada entrada em `requires` é projetada em `edges` com `predicate = 'depende_de'`.
3. A nota referenciada declara a direção inversa em `relations.condiciona`, permitindo ao **`AUD-03`** validar `(A, depende_de, B) ⇔ (B, condiciona, A)` e ao **`AUD-08`** garantir que o grafo de `requires` seja acíclico (DAG).

<a id="assunto-ass-0193"></a>
##### 3.2 Formato das Referências nas Arestas

* **Padrão geral (`requires`, `R01`–`R11`, `R12` inverso, `R14` e emenda):** string canônica `"SYSTEM:ID"` ou `"SYSTEM:ID#secao"`.
  * O indexador divide no caractere `#`: a parte esquerda preenche `edges.dst_key` e a direita preenche `edges.section` (vazio `''` quando ausente).
  * **Regra `EX-03` (`AUD-05`):** quando uma mesma `ARQ` apontar para a mesma `IMP` simultaneamente em `especifica` (`T25`) e `determina` (`T29`), **ambas** as referências devem incluir `#secao` distinto (ex.: `CMS:IMP-022#contrato-yaml` e `CMS:IMP-022#isolamento-cofre`).

<a id="assunto-ass-0194"></a>
**Assunto [grafo/contradicoes]: Resolução estruturada de contradições**

* **Padrão estruturado exclusivo para `R13` (`contradiz` e `contradito_por`):** lista de objetos com estado explícito para alimentar `edges.resolved` no **`AUD-10`**:
  * `target`: `"SYSTEM:ID"` (ou com `#secao`);
  * `resolved`: booleano (`false` bloqueia `E1/E2`; `true` exige `resolved_by`);
  * `resolved_by`: `"SYSTEM:DEC-NNN"` ou `"SYSTEM:ARQ-NNN"` (obrigatório quando `resolved: true`, caso contrário `null`).

<a id="assunto-ass-0195"></a>
##### 3.3 Catálogo Fechado de Chaves Permitidas em `relations`

| Grupo | Chave direta | Chave inversa |
| :--- | :--- | :--- |
| **R01** | `origina` | `originado_por` |
| **R02** | `expoe` | `exposto_por` |
| **R03** | `motiva` | `motivado_por` |
| **R04** | `fundamenta` | `fundamentado_por` |
| **R05** | `especifica` | `especificado_por` |
| **R06** | `determina` | `determinado_por` |
| **R07** | `implementa` | `implementado_por` |
| **R08** | `verifica` | `verificado_por` |
| **R09** | `valida` | `validado_por` |
| **R10** | `produz` | `produzido_por` |
| **R11** | `substitui` | `substituido_por` |
| **R12** | *(usar `requires` no nível raiz)* | `condiciona` |
| **R13** | `contradiz` *(objeto)* | `contradito_por` *(objeto)* |
| **R14** | `registra_lacuna` | `lacuna_em` |
| **Emenda*** | `comprovado_por` *(T45/T46)* | `comprova` *(T45/T46)* |

<a id="assunto-ass-0196"></a>
**Assunto [evidencias/vinculacao]: Habilitação condicionada do novo par de comprovação**

*\*As chaves `comprovado_por` e `comprova` ficam habilitadas no parser somente após ratificação formal da emenda `T45`/`T46`; enquanto vigorar a regra transitória (`EX-07`), `VER` e `VAL` declaram sua `EVI` em `requires` (com inverso `condiciona` na `EVI`).*

---

<a id="assunto-ass-0197"></a>
#### 4. Exemplos Normativos de Cabeçalhos por Cenário Crítico

<a id="assunto-ass-0198"></a>
##### 4.1 `ARQ` com Multipredicado (`EX-03`) e Conflito Aberto (`R13`)

```yaml
---
schema_version: "1.0"
system: "CMS"
id: "ARQ-000"
type: "ARQ"
title: "Arquitetura de Contexto Mínimo e Suficiente"
status: "VIGENTE"
version: "0.1.0"
updated_at: "2026-12-29T16:00:00-03:00"
requires: []
relations:
  especifica:
    - "CMS:IMP-010#manifesto-n0-n2"
  determina:
    - "CMS:IMP-010#isolamento-cofre"
    - "CMS:REQ-022"
  contradiz:
    - target: "NB-AUTODEV:ARQ-003"
      resolved: false
      resolved_by: null
---
```

<a id="assunto-ass-0199"></a>
##### 4.2 `VER` Concluída com Lastro Transitório em `EVI` (`AUD-12` e `AUD-13`)

```yaml
---
schema_version: "1.0"
system: "CMS"
id: "VER-022"
type: "VER"
title: "Verificação independente da busca exata em REQ-022"
status: "CONCLUIDO"
updated_at: "2026-12-29T16:10:00-03:00"
actor_id: "ver:ci-runner-01"
verdict: "APROVADO"
requires:
  - "CMS:EVI-022"   # Regra transitória EX-07 (futuro: comprovado_por)
relations:
  verifica:
    - "CMS:IMP-022"
    - "CMS:REQ-022"
    - "CMS:CAC-022-01"
---
```

<a id="assunto-ass-0200"></a>
##### 4.3 `EVI` com Prova Externa e Reciprocidade de `ACA` e `VER`

```yaml
---
schema_version: "1.0"
system: "CMS"
id: "EVI-022"
type: "EVI"
title: "Log de execução da suíte protegida pytest para REQ-022"
status: "VIGENTE"
updated_at: "2026-12-29T16:08:00-03:00"
artifact:
  path: "evidencias/TAR-007/pytest-req-022.log"
  sha256: "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"
requires: []
relations:
  produzido_por:
    - "CMS:ACA-007"
  condiciona:
    - "CMS:VER-022"   # Inverso obrigatório do requires em VER-022
  fundamenta:
    - "CMS:CON-022"
---
```

<a id="assunto-ass-0201"></a>
##### 4.4 `LAC` Bloqueante (`R14` e `AUD-11`)

```yaml
---
schema_version: "1.0"
system: "CMS"
id: "LAC-004"
type: "LAC"
title: "Falta ratificação formal da emenda T45/T46 no diagrama"
status: "VIGENTE"
updated_at: "2026-12-29T16:15:00-03:00"
blocking: true
requires: []
relations:
  lacuna_em:
    - "CMS:ARQ-000"
---
```

---

<a id="assunto-ass-0202"></a>
#### 5. Regras Rígidas do Parser no `AUD-01`

Antes de gravar qualquer linha no SQLite, o indexador aplica seis travas determinísticas (todas **`S0 — Bloqueante`**):

1. **Zero chaves extras:** qualquer campo fora do catálogo da Seção 2 ou predicado fora da Seção 3.3 rejeita o arquivo (equivalente a `additionalProperties: false`).
2. **Proibição de tipos implícitos do YAML:** `id`, `version`, `schema_version` e datas devem ser strings; listas vazias devem ser explícitas (`[]`) e nunca `null`, evitando interpretações divergentes entre parsers.
3. **Sem duplicatas na mesma lista:** repetir o mesmo `target` (e mesma `#secao`) dentro de `requires` ou de um predicado de `relations` gera falha no `AUD-01`.
4. **Proibição de `depende_de` em `relations`:** reforça `requires` como única fonte da direção direta de `R12`.
5. **Isolamento de campos condicionais:** declarar `blocking` fora de `LAC`, `verdict` fora de `VER`/`VAL` ou `artifact` fora de `EVI` falha na validação de esquema.
6. **Compatibilidade de migração do `ARQ-CMS-000`:** notas legadas que ainda usem `type: requisito` ou `ADR-NNN` sem `system` devem passar por migração única para o formato `system + id` e `type` em código de 3 letras (`REQ`, `DEC`, `CAC`) antes de entrar no índice produtivo.

---

<a id="msg-u-0010"></a>
## MSG-U-0010 — Utilizador — source #19 — responde a MSG-IA-0009 — 2026-12-29T16:35

## #19 · Utilizador · 12/29/2026, 16:35

<a id="assunto-ass-0203"></a>
**Assunto [documentacao/idioma-propriedades]: Idioma dos metadados do cofre**

O padrão oficial para o Frontmatter YAML deve ser em português BR. Apenas os campos `tags`, `aliases` e `cssclasses` devem permanecer em ingles.

<a id="assunto-ass-0204"></a>
**Assunto [documentacao/metadados]: Revisão dos metadados à luz das guias**

Leia os conteúdos das Guias compartilhadas e analise o impacto gerado por elas no cabeçalho YAML das notas do cofre para suportar os 15 tipos de registro, LAC, as 14 relações recíprocas e o campo requires.

---

<a id="msg-ia-0010"></a>
## MSG-IA-0010 — IA (Gemini) — source #20 — responde a MSG-U-0010 — 2026-12-29T16:35

## #20 · Gemini · 12/29/2026, 16:35 · gemini-4-neon

<a id="assunto-ass-0205"></a>
**Assunto [documentacao/propriedades-planas]: Incompatibilidade atribuída aos campos aninhados**

A leitura das guias compartilhadas exige uma **revisão estrutural profunda** no cabeçalho YAML definido anteriormente: além da tradução para português BR, a documentação oficial de [Propriedades do Obsidian](https://obsidian.md/pt-BR/help/properties) **inviabiliza o uso de blocos aninhados** (`relations:`, `artifact:` e objetos dentro de `contradiz:`), enquanto o **`ARQ-CMS-000` (PDF completo)** e o **catálogo de ADRs (`ADR-DEV-007`, `ADR-DEV-011`)** revelam campos obrigatórios que haviam ficado de fora.

---

<a id="assunto-ass-0206"></a>
#### 1. Mapa de Impacto das Guias Compartilhadas

| Guia compartilhada | Impacto no YAML | Principal efeito |
| :--- | :--- | :--- |
| **Propriedades — Ajuda do Obsidian** | **Crítico (estrutural)** | Proíbe aninhamento na UI; fixa tipos globais por chave no cofre e formato nativo de datas |
| **Pesquisa Google (Propriedades)** | **Alto (regras 1.9+)** | Confirma `tags`, `aliases`, `cssclasses` em inglês, no plural e como lista obrigatória |
| **`arquitetura-contexto-minimo.pdf`** | **Alto (funcional)** | Resgata `paths` (`caminhos`), `owner` (`responsavel`), `created` (`criado_em`), normas universais e rigor do parser |
| **ChatGPT (`Análise validação textual`)** | **Médio (governança)** | `ADR-DEV-007` exige *autoridade* e *aplicabilidade*; `ADR-DEV-011` exige autoria fluida no Obsidian |
| **4 guias restantes da Ajuda Obsidian** | **Nulo** | Carregaram apenas o título (*Visão de propriedades* aparece duplicada, *Pesquisa* e *Modelos* sem corpo) |

---

<a id="assunto-ass-0207"></a>
#### 2. Os 6 Impactos Críticos no Frontmatter YAML

<a id="assunto-ass-0208"></a>
##### 1. Eliminação total de propriedades aninhadas (Obsidian Docs + `ADR-DEV-011`)
A página [Propriedades - Ajuda do Obsidian](https://obsidian.md/pt-BR/help/properties) declara explicitamente na seção **Não suportado**:
> *Propriedades aninhadas: Para visualizar propriedades aninhadas, recomendamos usar o modo de origem.*

Como a **`ADR-DEV-011`** define o Obsidian como interface humana de autoria e o painel de Propriedades / *Bases* depende de propriedades planas, **três blocos do padrão anterior precisam ser achatados (*flat*)**:
* **`relations:`** desaparece como contêiner — cada predicado ativo passa a ser uma chave **Lista** de primeiro nível.
* **`artifact: {path, sha256}`** (em `EVI`) vira duas chaves **Texto** de primeiro nível: `artefato_caminho` e `artefato_sha256`.
* **`contradiz:` com objetos `{target, resolved, resolved_by}`** vira chaves **Lista** planas: `contradiz` / `contradito_por` (somente conflitos **abertos**, bloqueantes no `AUD-10`) e `contradicao_resolvida` (histórico no formato `"SISTEMA:ID|SISTEMA:DEC-NNN"`).

<a id="assunto-ass-0209"></a>
##### 2. Unificação de `requires` em `depende_de` (Regra PT-BR + `ARQ-CMS-000` + `R12`)
Pela diretriz definida por você — manter em inglês **exclusivamente** `tags`, `aliases` e `cssclasses` —, o campo `requires` do `ARQ-CMS-000` (Parte 03) é traduzido e fundido com a direção direta de **`R12`** em uma única chave plana de primeiro nível: **`depende_de`** (com inverso plano **`condiciona`**). Isso elimina a duplicidade anterior entre `requires` (inglês) e `R12` (português) sem perder a semântica do seletor (`D02`).

<a id="assunto-ass-0210"></a>
##### 3. Regra estrita das 3 chaves nativas no Obsidian 1.9+
* Apenas **`tags`**, **`aliases`** e **`cssclasses`** permanecem em inglês e no **plural** (as formas `tag`, `alias` e `cssclass` perderam suporte nativo no Obsidian 1.9).
* Todas as três devem ser formatadas obrigatoriamente como **lista YAML com hífen (`-`)**, nunca como string separada por vírgula.
* Chaves do *Obsidian Publish* (`publish`, `permalink`, etc.) ficam **proibidas** no esquema, pois a Parte 13 do `ARQ-CMS-000` exclui exposição pública do acervo.
* Para as chaves em PT-BR, recomenda-se **grafia sem acentos em `snake_case`** (`titulo`, `versao`, `responsavel`, `atualizado_em`): embora o Obsidian aceite acentos, evitar diacríticos previne divergências de normalização Unicode entre Python, SQLite, grep e *Bases*. *(Mantém-se `status`, já dicionarizado em PT-BR e presente no seu padrão de busca, ou `estado` se preferir 100% vernáculo — abaixo adota-se `status`.)*

<a id="assunto-ass-0211"></a>
##### 4. Resgate de campos obrigatórios do `ARQ-CMS-000` e da `ADR-DEV-007`
O texto integral do PDF (Partes 03, 05 e 10) e a **`ADR-DEV-007`** (*identidade, estado, versão, autoridade e aplicabilidade verificáveis*) mostraram lacunas na versão anterior do YAML:
* **`caminhos`** *(equiv. `paths`, Lista)*: indispensável para **D02** (seleção por caminho com glob `*` e `**`). Sem ele, notas só entram por ID, vínculo ou regra universal (Parte 10).
* **`responsavel`** *(equiv. `owner`, Texto)*: registra a autoridade humana titular da nota (`ADR-DEV-001`, `ADR-DEV-007` e `ARQ-C02`).
* **`criado_em`** *(equiv. `created`, Data)*: presente na Parte 03 do `ARQ-CMS-000`.
* **`escopo_universal`** *(Caixa de seleção / booleano)*: operacionaliza as *"normas de projeto declaradas universais"* citadas nas Partes 05 e 10 do `ARQ-CMS-000` (substituindo listas paralelas manuais).

<a id="assunto-ass-0212"></a>
##### 5. Risco de colisão global de tipos no cofre `/home/davis/davis`
A documentação do Obsidian adverte que **um nome de propriedade possui um único tipo em todo o cofre**. Como a Parte 02 do `ARQ-CMS-000` informa que `/home/davis/davis` abriga **outros projetos e notas pessoais** além de `<cofre>/projetos/<sistema>/`:
* Se alguma nota pessoal já usar `tipo` como Lista ou `versao` como Número, o Obsidian forçará conflito visual ou de tipo nas notas do projeto.
* **Mitigação obrigatória:** auditar tipos existentes via [Visão de propriedades](https://obsidian.md/pt-BR/help/plugins/properties) antes do piloto, usar nomes compostos inequívocos (`esquema_versao`, `criado_em`, `atualizado_em`, `artefato_caminho`, `artefato_sha256`, `ator_id`) e manter `versao` como **Texto** (entre aspas, ex.: `"1.0.0"`, para não colidir com número decimal).

<a id="assunto-ass-0213"></a>
##### 6. Compatibilidade com os tipos nativos de Data, Links e Parser Seguro
* **Datas nativas do Obsidian:** `criado_em` usa tipo **Data** (`YYYY-MM-DD`); `atualizado_em` usa tipo **Data & hora** (`YYYY-MM-DDTHH:mm:ss`, formato oficial do editor do Obsidian — o fuso horário padrão do projeto, ex. `America/Sao_Paulo`, fica fixado no cadastro local do `ARQ-CMS-000` para não quebrar o seletor visual do Obsidian).
* **Links e referências:** a Parte 03 do `ARQ-CMS-000` reforça que links Markdown/wikilinks servem à navegação humana e **não ampliam a seleção automaticamente**. Portanto, as chaves de relacionamento armazenam strings canônicas entre aspas (`"CMS:REQ-022"` ou `"CMS:ARQ-000#secao-03"`), garantindo independência das âncoras do editor (Parte 03) e portabilidade no leitor YAML seguro (Parte 10, sem tipos executáveis e sem chaves duplicadas).

---

<a id="assunto-ass-0214"></a>
#### 3. Padrão Oficial Revisado do Frontmatter YAML (PT-BR e Plano)

<a id="assunto-ass-0215"></a>
##### 3.1 Exemplo Canônico — Nota `REQ` (100% compatível com o painel do Obsidian)

```yaml
---
# --- Identidade, Versão e Autoridade (obrigatórios) ---
esquema_versao: "1.0"
sistema: "CMS"
id: "REQ-022"
tipo: "REQ"
titulo: "Comparacao exata de identificador na busca"
status: "PRONTO"
versao: "1.0.0"
responsavel: "hum:davis"
criado_em: 2026-12-26
atualizado_em: 2026-12-29T16:35:00

# --- Aplicabilidade (ARQ-CMS-000 / D02 / ADR-DEV-007) ---
escopo_universal: false
caminhos:
  - "src/catalogo/busca.py"

# --- Propriedades nativas do Obsidian (únicas em inglês, plural e lista) ---
tags:
  - "docs/requisito"
aliases:
  - "Busca por identificador exato"
cssclasses: []

# --- Relações recíprocas planas (incluir apenas os predicados usados na nota) ---
depende_de:
  - "CMS:ARQ-000#secao-03"
  - "CMS:DEC-014#REG-01"
condiciona:
  - "CMS:IMP-022"
originado_por:
  - "CMS:NEC-001"
especifica:
  - "CMS:CAC-022-01"
contradiz:
  - "CMS:REQ-019"
contradicao_resolvida: []
registra_lacuna:
  - "CMS:LAC-004"
---
```

<a id="assunto-ass-0216"></a>
##### 3.2 Exemplos dos Campos Condicionais Planos (`EVI`, `VER` e `LAC`)

<a id="assunto-ass-0217"></a>
**Assunto [evidencias/integridade]: Caminho e resumo em chaves separadas**

**Em `EVI` (substitui o bloco aninhado `artifact:`):**
```yaml
artefato_caminho: "evidencias/TAR-007/pytest-req-022.log"
artefato_sha256: "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"
produzido_por:
  - "CMS:ACA-007"
condiciona:
  - "CMS:VER-022"
```

<a id="assunto-ass-0218"></a>
**Assunto [evidencias/vinculacao]: Prova transitória em propriedades planas**

**Em `VER` / `VAL` (com `ator_id`, `veredito` e lastro transitório `EX-07`):**
```yaml
ator_id: "ver:ci-runner-01"
veredito: "APROVADO"
depende_de:
  - "CMS:EVI-022"
verifica:
  - "CMS:IMP-022"
  - "CMS:REQ-022"
  - "CMS:CAC-022-01"
```

<a id="assunto-ass-0219"></a>
**Assunto [grafo/lacunas]: Referência plana da lacuna**

**Em `LAC` (sem `LAC → LAC`):**
```yaml
bloqueante: true
lacuna_em:
  - "CMS:ARQ-000"
```

---

<a id="assunto-ass-0220"></a>
#### 4. Tabela Canônica de Propriedades e Tipos no Obsidian

<a id="assunto-ass-0221"></a>
##### 4.1 Metadados Estruturais, Governança e Nativos

| Chave YAML | Tipo Obsidian | Exigência / Destino SQLite |
| :--- | :--- | :--- |
| `esquema_versao` | Texto | Obrig. (`"1.0"`); validação `AUD-01` |
| `sistema` | Texto | Obrig.; `nodes.system` |
| `id` | Texto | Obrig.; `nodes.id` (chave `sistema:id`) |
| `tipo` | Texto | Obrig. (15 tipos ou `LAC`); `nodes.type` |
| `titulo` | Texto | Obrig.; metadado `N0` |
| `status` | Texto | Obrig. (10 estados fechados); `nodes.status` |
| `versao` | Texto | Obrig. em `DEC`, `ARQ`, `IMP` (ex. `"1.0.0"`) |
| `responsavel` | Texto | Obrig. (`hum:<id>`); titular (`ADR-DEV-007`) |
| `criado_em` | Data | Obrig. (`YYYY-MM-DD`) |
| `atualizado_em` | Data & hora | Obrig. (`YYYY-MM-DDTHH:mm:ss`) |
| `escopo_universal` | Caixa de seleção | Obrig. (`true`/`false`); normas universais |
| `caminhos` | Lista | Obrig. (pode ser `[]`); globs `*` / `**` (`D02`) |
| `tags` | Etiquetas (Lista) | Obrig. (inglês, plural, lista `-`) |
| `aliases` | Lista | Opcional (inglês, plural, lista `-`) |
| `cssclasses` | Lista | Opcional (inglês, plural, lista `-`) |
| `bloqueante` | Caixa de seleção | Obrig. **apenas** em `LAC`; `nodes.blocking` |
| `ator_id` | Texto | Obrig. em `ACA`, `IMP`, `VER`, `VAL`; `nodes.actor_id` |
| `veredito` | Texto | Obrig. em `VER`/`VAL` concluídos; `nodes.verdict` |
| `artefato_caminho` | Texto | Obrig. **apenas** em `EVI` vigente (`AUD-12`) |
| `artefato_sha256` | Texto | Obrig. **apenas** em `EVI` vigente (`AUD-12`) |

<a id="assunto-ass-0222"></a>
##### 4.2 Chaves Planas das 14 Relações Recíprocas (todas do tipo **Lista**)

Cada nota declara **somente** as chaves aplicáveis ao seu `tipo` (ausência equivale a lista vazia no indexador, evitando poluir o painel de Propriedades do Obsidian):

| Grupo | Direta (Lista) | Inversa (Lista) |
| :--- | :--- | :--- |
| **R01** | `origina` | `originado_por` |
| **R02** | `expoe` | `exposto_por` |
| **R03** | `motiva` | `motivado_por` |
| **R04** | `fundamenta` | `fundamentado_por` |
| **R05** | `especifica` | `especificado_por` |
| **R06** | `determina` | `determinado_por` |
| **R07** | `implementa` | `implementado_por` |
| **R08** | `verifica` | `verificado_por` |
| **R09** | `valida` | `validado_por` |
| **R10** | `produz` | `produzido_por` |
| **R11** | `substitui` | `substituido_por` |
| **R12** | `depende_de` *(substitui `requires`)* | `condiciona` |
| **R13** | `contradiz` *(abertas)* | `contradito_por` *(abertas)* |
| **R13-hist** | `contradicao_resolvida` *(`ALVO\|DEC`)* | — *(auditável via `DEC`)* |
| **R14** | `registra_lacuna` | `lacuna_em` |
| **Emenda*** | `comprovado_por` *(T45/T46)* | `comprova` *(T45/T46)* |

<a id="assunto-ass-0223"></a>
**Assunto [evidencias/vinculacao]: Uso condicionado dos campos de comprovação**

*\*Ativadas após ratificação de `T45`/`T46`; até lá, usar `depende_de` / `condiciona` em `VER`/`VAL` → `EVI`.*

---

<a id="assunto-ass-0224"></a>
#### 5. Impactos Decorrentes no Indexador SQLite e na Etapa 7

<a id="assunto-ass-0225"></a>
**Assunto [documentacao/leitura-yaml]: Rejeição de aninhamento na entrada**

1. **Simplificação do parser (`AUD-01`):** o leitor YAML (usando `yaml.SafeLoader` com checagem de chaves duplicadas, conforme Parte 10 do `ARQ-CMS-000`) rejeita **qualquer valor do tipo `dict`/mapa aninhado** ou lista contendo objetos, garantindo 100% de aderência ao Obsidian.

<a id="assunto-ass-0226"></a>
**Assunto [grafo/indice-sqlite]: Ampliação das colunas de registros**

2. **Tabela `nodes` atualizada:** acrescentar as colunas `owner TEXT NOT NULL` (`responsavel`), `is_universal INTEGER NOT NULL DEFAULT 0` (`escopo_universal`), `artifact_path TEXT` e `artifact_sha256 TEXT`, além de uma tabela auxiliar `node_paths(node_key, glob_pattern)` populada a partir de `caminhos` para alimentar a seleção por caminho (**D02**).

<a id="assunto-ass-0227"></a>
**Assunto [grafo/contradicoes]: Mapeamento de contradições abertas**

3. **Resolução de `R13` no `AUD-10`:** toda entrada em `contradiz` / `contradito_por` é gravada em `edges` com `resolved = 0` (bloqueando **E1/E2** automaticamente). Quando uma `DEC` encerra o conflito, remove-se o alvo de `contradiz`/`contradito_por` e registra-se `"SISTEMA:ALVO|SISTEMA:DEC-NNN"` em `contradicao_resolvida` (gravado com `resolved = 1` em `edges`, após o `AUD-02` validar que ambos os IDs existem).

<a id="assunto-ass-0228"></a>
**Assunto [documentacao/migracao]: Migração das notas legadas em inglês**

4. **Migração única do `ARQ-CMS-000`:** notas já escritas com o exemplo em inglês da Parte 03 (`title`, `type: requisito`, `paths`, `requires`, `owner`, `created`, `updated`) passam por um script determinístico de conversão para o novo padrão PT-BR plano antes da indexação produtiva.

---

<a id="msg-u-0011"></a>
## MSG-U-0011 — Utilizador — source #21 — responde a MSG-IA-0010 — 2026-12-29T16:58

## #21 · Utilizador · 12/29/2026, 16:58

<a id="assunto-ass-0229"></a>
**Assunto [grafo/indice-sqlite]: Funções do indexador e da auditoria**

Explique o que é Indexador SQLite e Etapa 7

---

<a id="msg-ia-0011"></a>
## MSG-IA-0011 — IA (Gemini) — source #22 — responde a MSG-U-0011 — 2026-12-29T16:58

## #22 · Gemini · 12/29/2026, 16:58 · gemini-4-neon

<a id="assunto-ass-0230"></a>
**Assunto [grafo/indice-sqlite]: Diferença entre organização e auditoria**

O **Indexador SQLite** é o componente técnico que lê suas notas Markdown do cofre e organiza seus metadados e vínculos em um banco de dados local rápido e descartável; já a **Etapa 7** é o portão de auditoria que roda sobre esse índice para verificar se as regras, os vínculos e as evidências estão íntegros antes de liberar contexto para um agente ou aceitar uma entrega.

---

<a id="assunto-ass-0231"></a>
#### O que é o Indexador SQLite

No **ARQ-CMS-000** (Partes 02, 10 e 14 — decisões **D02** e **D08**; e **ADR-DEV-018**), o Indexador SQLite é um programa local (previsto em Python) que fica na área de controle (`/home/davis/controle/{sistema}/`, fora do alcance dos agentes) e transforma o seu acervo de texto em uma base estruturada consultável.

* **O que ele faz na prática:** varre as notas `.md` do projeto, lê o cabeçalho YAML (frontmatter) e os títulos de seção (`#RN-01`, `#CA-01`), calcula o hash **SHA-256** de cada arquivo e grava tudo em um único arquivo de banco de dados **SQLite** no disco — leve, local e sem precisar instalar servidor de banco de dados.
* **O que ele guarda:** identificadores (`sistema:id`), tipos, status, versões, seções, `caminhos` de código aplicáveis, vínculos diretos e inversos (`origina`, `depende_de`, `contradiz`, etc.) e o resumo SHA-256 para detectar qualquer edição posterior.
* **Por que usar um índice SQLite em vez de ler o Obsidian direto:**
  1. **Seleção rápida e determinística (`D02`):** o seletor encontra exatamente o que entra em uma tarefa usando consultas exatas por ID, caminho ou dependência, sem depender de busca textual imprecisa nem expor o cofre inteiro ao modelo.
  2. **Descartável e reconstruível (`D08`):** o SQLite **nunca é a fonte oficial da verdade** — a verdade continua nos arquivos `.md` do cofre. Se o banco for apagado ou ficar desatualizado após uma edição ou renomeação, basta rodar o indexador para recriá-lo do zero.
  3. **Segurança operacional:** opera fora da pasta de execução dos agentes e não segue links simbólicos, impedindo vazamento de notas externas ao projeto.

---

<a id="assunto-ass-0232"></a>
#### O que é a Etapa 7

A **Etapa 7** é a etapa de **auditoria formal de integridade do grafo de rastreabilidade** definida no seu diagrama de validação e integrada aos portões do **ARQ-CMS-000**.

* **Como ela surgiu:** no desenho inicial do diagrama, a Etapa 7 tinha a função de conferir a **reciprocidade** (`ADR-DEV-014`) — ou seja, garantir que, se a nota `A` declara apontar para `B`, a nota `B` declara o vínculo inverso correspondente apontando de volta para `A`.
* **Por que ela evoluiu para um contrato completo (`AUD-01` a `AUD-14`):** na análise técnica do diagrama, ficou demonstrado que verificar reciprocidade sozinha ainda aprova falhas graves (como notas órfãs, grupos isolados sem origem, combinações de tipos proibidas ou verificações sem prova). Por isso, a Etapa 7 passou a atuar em três frentes automáticas:
  1. **Reciprocidade e matriz fechada (Portão 7A):** valida se o par direto/inverso é exato (ex.: `origina` ↔ `originado_por`) e bloqueia qualquer combinação fora das 44 triplas permitidas (como `PRB → origina → ACA`).
  2. **Cardinalidade e conectividade (Portão 7B):** confere mínimos obrigatórios por tipo (`DEC` exige motivação e fundamentação; `IMP` exige `implementa`) e detecta registros órfãos ou "ilhas" desconectadas de uma origem legítima.
  3. **Governança e lastro probatório (Portão 7C):** impede ciclos em dependências (`depende_de`), trava a execução ou admissão se houver contradição aberta (`contradiz`) ou lacuna bloqueante (`LAC`), e proíbe aprovar `VER` ou `VAL` sem evidência verificável (`EVI`, atendendo à **D06**).

---

<a id="assunto-ass-0233"></a>
#### Como os dois trabalham juntos

Pense nas suas notas do Obsidian como os **livros oficiais de uma biblioteca**:

* O **Indexador SQLite** é o **catálogo informatizado** que lê a ficha de cada livro para saber onde tudo está e o que aponta para o quê — se o catálogo sumir, você o refaz lendo os livros de novo.
* A **Etapa 7** é o **auditor da biblioteca** que consulta esse catálogo para checar se nenhuma referência está quebrada, se nenhuma regra contradiz outra e se toda entrega tem comprovante antes de dar o sinal verde.

| Aspecto | Indexador SQLite | Etapa 7 |
| :--- | :--- | :--- |
| **Papel** | Ler `.md`/YAML e montar o mapa de dados | Auditar se o mapa obedece às regras |
| **Quando roda** | Antes da seleção e após mudanças no cofre | Nos portões **E1** (pré-tarefa), **E2** (entrega) e promoção |
| **Se falhar** | Reconstrói o índice ou barra YAML inválido | Bloqueia a tarefa ou rejeita a entrega (`BLOQUEADA`) |

Na prática, o fluxo é sempre sequencial: você edita as notas no **Obsidian** → o **Indexador SQLite** lê os arquivos e atualiza as tabelas locais → a **Etapa 7** executa os controles sobre o SQLite → somente se a Etapa 7 aprovar, o **Seletor** libera o pacote de contexto para o agente (em **E1**) ou encaminha a entrega para revisão humana (em **E2**).

---

<a id="msg-u-0012"></a>
## MSG-U-0012 — Utilizador — source #23 — responde a MSG-IA-0011 — 2026-12-29T17:43

## #23 · Utilizador · 12/29/2026, 17:43

<a id="assunto-ass-0234"></a>
**Assunto [arquitetura/diagrama]: Fluxo da autoria até a decisão humana**

Desenhe um diagrama Mermaid mostrando o fluxo ponta a ponta entre Obsidian, Indexador SQLite, Etapa 7 (portões E1 e E2), Seletor de Contexto, Agente e Decisão Humana.

---

<a id="msg-ia-0012"></a>
## MSG-IA-0012 — IA (Gemini) — source #24 — responde a MSG-U-0012 — 2026-12-29T17:43

## #24 · Gemini · 12/29/2026, 17:43 · gemini-4-neon

<a id="assunto-ass-0235"></a>
**Assunto [arquitetura/diagrama]: Fluxo de trabalho em quatro zonas**

```mermaid
flowchart TB
    %% =================================================================
    %% ZONA 1: COFRE E AUTORIA HUMANA (FONTE ÚNICA DE VERDADE - D08)
    %% =================================================================
    subgraph Z1 ["1. Cofre e Autoria Humana — Obsidian (/home/davis/davis)"]
        direction TB
        OBS["Obsidian (ADR-DEV-011)<br/>Edição humana de notas .md<br/>Frontmatter YAML PT-BR plano<br/>(únicas em inglês: tags, aliases, cssclasses)"]
        TAR["Ficha de Tarefa (ACA)<br/>Escopo, IDs-alvo e caminhos<br/>Dispara ciclo de execução"]
        OBS --> TAR
    end

    %% =================================================================
    %% ZONA 2: ÁREA DE CONTROLE — INDEXAÇÃO, PORTÃO E1 E SELEÇÃO
    %% =================================================================
    subgraph Z2 ["2. Área de Controle — Fora do alcance dos agentes (/home/davis/controle/{sistema})"]
        direction TB
        IDX["Indexador SQLite (D08)<br/>Lê .md/YAML (SafeLoader, sem aninhamento,<br/>sem symlinks), calcula SHA-256 e reconstrói<br/>tabelas: nodes, edges, node_paths"]

        E1{"Etapa 7 — Portão E1 (Pré-execução)<br/>AUD-01..05, 08..11 e 14<br/>Sincronismo, reciprocidade, Default-Deny,<br/>DAG em depende_de, sem R13/LAC bloqueante"}

        BLK_E1["BLOQUEADA / PENDENTE<br/>Não gera pacote de contexto<br/>Exige ajuste de YAML, DEC ou LAC"]

        SEL["Seletor de Contexto (D02 / D03)<br/>Consulta determinística no SQLite:<br/>IDs + caminhos (glob) + escopo_universal<br/>+ fecho de depende_de (marca visitados)"]

        PAC["Pacote Mínimo e Suficiente<br/>Camadas N0 / N1 / N2 + Manifesto SHA-256<br/>(somente o necessário para a tarefa)"]

        IDX --> E1
        E1 -->|"Falha S0/S1"| BLK_E1
        E1 -->|"Aprovado"| SEL
        SEL --> PAC
    end

    %% =================================================================
    %% ZONA 3: ÁREA DE EXECUÇÃO ISOLADA — AGENTE E VERIFICAÇÃO (D05 / D06)
    %% =================================================================
    subgraph Z3 ["3. Área de Execução Isolada — Sem acesso ao Cofre completo (D05 / D06)"]
        direction TB
        AGT["Agente Executor (Codex / Claude Code)<br/>ator_id: agt:...<br/>Recebe apenas Pacote N0/N1/N2 + código-alvo<br/>Produz alteração (IMP) e registro da ACA"]

        VER["Verificador Independente (D06 / A31.13)<br/>ator_id: ver:... (distinto do agente)<br/>Executa testes protegidos, confere escopo/hash<br/>Gera EVI (artefato_sha256) e VER (APROVADO/REPROVADO)"]

        PRB_AUTO["Registra PRB (T06: VER → expoe → PRB)<br/>Devolve diagnóstico com evidência"]

        AGT -->|"Entrega candidata (IMP + ACA)"| VER
        VER -->|"Reprovado"| PRB_AUTO
    end

    %% =================================================================
    %% ZONA 4: ADMISSÃO (PORTÃO E2) E DECISÃO HUMANA (VAL)
    %% =================================================================
    subgraph Z4 ["4. Admissão Pós-Execução (Portão E2) e Decisão Humana (VAL)"]
        direction TB
        REIDX["Reindexação SQLite + Auditoria Completa<br/>Incorpora IMP, ACA, EVI e VER candidatos"]

        E2{"Etapa 7 — Portão E2 (Pós-execução)<br/>Todos os controles: AUD-01 a AUD-14<br/>Cardinalidades, sem órfãos/ilhas,<br/>lastro VER→EVI (SHA-256) e ver != agt"}

        BLK_E2["BLOQUEADA / DEVOLVIDA<br/>Rejeita admissão automática<br/>(impede falsa conclusão — A31.13)"]

        REV["Status: EM_REVISAO<br/>Pacote de entrega + EVI + relatório Etapa 7"]

        HUM{"Decisão Humana (VAL)<br/>ator_id: hum:...<br/>Valida atendimento a NEC, CAC e DEC"}

        ACE["Status: ACEITA<br/>Consolida IMP, VER, EVI e VAL no Cofre<br/>Atualiza vigência/sucessão (R11 substitui)"]

        DEV["Status: DEVOLVIDA<br/>Registra PRB ou LAC no Cofre<br/>Reabre ciclo com feedback rastreável"]

        REIDX --> E2
        E2 -->|"Falha S0/S1"| BLK_E2
        E2 -->|"Zero S0/S1"| REV
        REV --> HUM
        HUM -->|"Aprova mérito"| ACE
        HUM -->|"Rejeita / ajusta"| DEV
    end

    %% =================================================================
    %% CONEXÕES ENTRE ZONAS
    %% =================================================================
    TAR --> IDX
    BLK_E1 -.->|"Corrige notas no Cofre"| OBS
    PAC -->|"Entrega isolada (D05)"| AGT
    VER -->|"Aprovado com EVI + SHA-256"| REIDX
    PRB_AUTO -.->|"Nova tentativa ou triagem"| REIDX
    BLK_E2 -.->|"Correção / resolução de bloqueio"| OBS
    ACE -.->|"Grava versão oficial (.md)"| OBS
    DEV -.->|"Registra PRB/LAC (.md)"| OBS

    %% =================================================================
    %% ESTILOS VISUAIS
    %% =================================================================
    classDef cofre fill:#e8f1fb,stroke:#2563eb,stroke-width:1.5px,color:#0f172a
    classDef controle fill:#f3e8ff,stroke:#7c3aed,stroke-width:1.5px,color:#2e1065
    classDef gate fill:#ecfdf5,stroke:#059669,stroke-width:2px,color:#064e3b
    classDef execucao fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#451a03
    classDef erro fill:#fef2f2,stroke:#dc2626,stroke-width:1.5px,color:#7f1d1d
    classDef humano fill:#e0f2fe,stroke:#0284c7,stroke-width:2px,color:#0c4a6e

    class OBS,TAR,ACE cofre
    class IDX,SEL,PAC,REIDX,REV controle
    class E1,E2 gate
    class AGT,VER execucao
    class BLK_E1,BLK_E2,PRB_AUTO,DEV erro
    class HUM humano
```

---

<a id="assunto-ass-0241"></a>
#### Pontos-chave representados no fluxo

* **Isolamento em 4 zonas (`D05` e `D08`):** o agente nunca lê o cofre do Obsidian nem escreve no banco SQLite; ele opera exclusivamente sobre o pacote `N0/N1/N2` montado na Área de Controle.

<a id="assunto-ass-0242"></a>
**Assunto [auditoria/portoes]: Duas passagens pela auditoria**

* **Dupla atuação da Etapa 7 (`E1` e `E2`):**
  * **Portão `E1` (antes do agente):** impede executar tarefa com índice defasado (`AUD-14`), ciclo em `depende_de` (`AUD-08`), contradição aberta (`AUD-10`) ou lacuna bloqueante (`AUD-11`).
  * **Portão `E2` (depois do verificador):** roda todos os 14 controles (`AUD-01` a `AUD-14`), barrando entregas sem evidência com SHA-256 (`AUD-12`), sem independência entre executor e verificador (`AUD-13`) ou com registros órfãos/incompletos (`AUD-06`/`AUD-07`).

<a id="assunto-ass-0243"></a>
**Assunto [governanca/homologacao]: Separação entre conformidade e aceite**

* **Separação entre Verificação (`VER`) e Validação (`VAL`):** o verificador independente (`ver:...`) garante conformidade técnica e gera `EVI`, mas somente a decisão humana (`hum:...`) promove a entrega de `EM_REVISAO` para `ACEITA` e consolida o novo estado oficial no Obsidian.

---

<a id="msg-u-0013"></a>
## MSG-U-0013 — Utilizador — source #25 — responde a MSG-IA-0012 — 2026-12-29T17:45

## #25 · Utilizador · 12/29/2026, 17:45

<a id="assunto-ass-0244"></a>
**Assunto [grafo/recuperacao]: Seleção de contexto por natureza da tarefa**

Com base no fluxo ponta a ponta, no frontmatter PT-BR plano e no ARQ-CMS-000, elabore a política de recuperação seletiva por natureza da tarefa (implementação, correção, revisão, arquitetura e auditoria), definindo níveis N0/N1/N2, tipos iniciais e limite de saltos.

---

<a id="msg-ia-0013"></a>
## MSG-IA-0013 — IA (Gemini) — source #26 — responde a MSG-U-0013 — 2026-12-29T17:45

## #26 · Gemini · 12/29/2026, 17:45 · gemini-4-neon

<a id="assunto-ass-0245"></a>
**Assunto [grafo/alcance]: Risco de expansão sem restrição direcional**

A **Política de Recuperação Seletiva** resolve o principal risco estrutural identificado no diagrama: sem restrições direcionais, uma busca a partir de um único `REQ` atinge **53,3%** dos tipos em 1 salto e **100%** em 2 saltos. Alinhada ao **ARQ-CMS-000** (**D02**, **D03**, **D05**, **D06** e **D08**), esta política opera exclusivamente na Área de Controle, sobre o índice SQLite validado pelo **Portão E1**, traduzindo o frontmatter PT-BR plano em pacotes enxutos de contexto.

---

<a id="assunto-ass-0246"></a>
#### 1. Camadas de Entrega Progressiva (`N0`, `N1` e `N2` — D03)

Todo registro elegível entra no pacote em exatamente um dos três níveis de detalhe, definidos pela natureza da tarefa e pelas seções referenciadas (`#secao`):

| Nível | Conteúdo entregue ao agente | Função no contexto |
| :--- | :--- | :--- |
| **`N0` — Catálogo** | `sistema:id`, `tipo`, `titulo`, `status`, `versao`, `caminhos` e resumo de 1 linha | Mapa de existência sem poluir tokens; base para escalonamento |
| **`N1` — Contratual** | Metadados `N0` + **seções-alvo** (`#RN-NN`, `#CA-NN`, `#secao`), regras vinculantes e relações do escopo | Núcleo operacional: entrega o que o agente precisa cumprir |
| **`N2` — Integral** | Arquivo `.md` completo + artefatos físicos de `EVI` (logs/diffs conferidos por `artefato_sha256`) | Profundidade máxima: usado apenas nas sementes críticas ou sob escalonamento |

<a id="assunto-ass-0247"></a>
**Assunto [contexto/selecao]: Ordem e delimitação dos trechos selecionados**

* **Ordem determinística de empacotamento (`D02`):** dentro de cada camada, os registros são ordenados por prioridade (`escopo_universal` → sementes da `ACA` → fecho `depende_de` → vizinhança permitida) e desempatados por `sistema:id` crescente.
* **Regra de corte (`#secao`):** quando uma aresta em `depende_de`, `especifica` ou `determina` trouxer âncora `#secao` (ex.: `CMS:ARQ-000#secao-03`), o seletor extrai **apenas** aquela seção em `N1`, em vez de promover o documento inteiro a `N2`.

---

<a id="assunto-ass-0248"></a>
#### 2. Invariantes Transversais do Seletor (Válidos para Todas as Tarefas)

Antes de aplicar o perfil específico da tarefa, o seletor aplica seis travas determinísticas no SQLite:

1. **Pré-requisito de Portão (`E1`):** nenhuma seleção ocorre se `AUD-14` (sincronismo SHA-256), `AUD-08` (DAG em `depende_de`), `AUD-10` (`contradiz` aberta) ou `AUD-11` (`LAC` bloqueante) falharem no fecho da tarefa.
2. **Filtro de vigência por padrão:** somente notas em `VIGENTE`, `PRONTO`, `CONCLUIDO` ou `ACEITA` entram automaticamente. Notas `RASCUNHO` entram apenas quando forem alvo explícito da `ACA`; notas `SUBSTITUIDO` ficam **ocultas** por padrão (exceto nos perfis de *Arquitetura* e *Auditoria*).
3. **Injeção obrigatória por aplicabilidade (`D02`):**
   * Toda nota com `escopo_universal: true` e status vigente entra automaticamente (em `N1`, ou `N0` quando exceder orçamento e não tocar nos `caminhos` da tarefa).
   * Toda nota cujos globs em `caminhos` (`*` / `**`) casem com os arquivos-alvo da `ACA` entra como semente secundária (em `N1`).

<a id="assunto-ass-0249"></a>
**Assunto [grafo/dependencias]: Expansão limitada de dependências**

4. **Fecho acíclico de `depende_de` (`R12`):** o seletor expande `depende_de` usando o conjunto `visitados` até o teto de saltos do perfil. A direção inversa (`condiciona`) **nunca** é expandida livremente, evitando puxar dependentes não relacionados.

<a id="assunto-ass-0250"></a>
**Assunto [grafo/recuperacao]: Exclusão de links de leitura e prevenção de repetição**

5. **Isolamento de links de leitura:** wikilinks (`[[...]]`) e links Markdown no corpo da nota são ignorados pelo seletor; apenas as chaves planas do frontmatter governam a travessia.
6. **Bloqueio de ciclos semânticos (`EX-05`):** toda travessia mantém tabela em memória `visitados(node_key, nivel)` — um nó já visitado em nível maior ou igual não é reexpandido.

---

<a id="assunto-ass-0251"></a>
#### 3. Perfis Normativos por Natureza da Tarefa

<a id="assunto-ass-0252"></a>
##### 3.1 Implementação (nova funcionalidade ou evolução)
* **Objetivo:** entregar alteração técnica (`IMP`) aderente a requisitos, critérios de aceite e restrições arquiteturais sem distrair o agente com histórico deliberativo.
* **Tipos iniciais (sementes):** `ACA` (ficha da tarefa), `REQ` alvo, `ARQ`/`DEC` vinculadas aos `caminhos` da tarefa e normas `escopo_universal: true`.
* **Travessia permitida (predicados e direção):**
  * `REQ → especifica → CAC` (critérios que a entrega precisa satisfazer);
  * `REQ ← determinado_por ← DEC | ARQ` e `ARQ → especifica | determina → IMP` (apenas âncora `#secao` quando houver);
  * `depende_de` (fecho técnico obrigatório);
  * `registra_lacuna → LAC` (somente não bloqueantes aceitas, para ciência de limites).
* **Limite de saltos:**
  * Cadeia principal (`R01`–`R10`): **máximo 1 salto** a partir das sementes.
  * `depende_de` (`R12`): **até 2 saltos** (somente seções `#secao` no 2º salto).
* **Alocação `N0` / `N1` / `N2`:**
  * **`N2`:** `ACA` da tarefa e `REQ` diretamente alvo.
  * **`N1`:** `CAC` vinculados, seções de `ARQ`/`DEC` aplicáveis, normas `escopo_universal`, `IMP` vigente nos mesmos `caminhos` e itens do 1º salto de `depende_de`.
  * **`N0`:** `NEC` de origem (`originado_por`), 2º salto de `depende_de` e `LAC` não bloqueantes.
* **Exclusões explícitas:** `MOT`, `JUS`, `INT`, `CON`, `VAL`, `EVI` históricas e qualquer nota `SUBSTITUIDO`.

---

<a id="assunto-ass-0253"></a>
##### 3.2 Correção (depuração e correção de defeito)
* **Objetivo:** diagnosticar causa raiz e corrigir desvio comprovado (`PRB`) mantendo aderência ao contrato original (`REQ`/`CAC`) sem regressão.
* **Tipos iniciais (sementes):** `ACA` de correção, `PRB` alvo, `EVI` que expôs o problema e `IMP` afetada nos `caminhos`.
* **Travessia permitida (predicados e direção):**
  * `PRB ← exposto_por ← EVI | VER` (provas da falha);
  * `PRB → origina → REQ` e `IMP → implementa → REQ | ARQ | DEC` (contrato violado);
  * `REQ → especifica → CAC` (testes de regressão);
  * `depende_de` (dependências imediatas do componente afetado).
* **Limite de saltos:**
  * Cadeia principal: **máximo 2 saltos** estritamente direcionados (`PRB → EVI/VER` e `IMP → REQ → CAC`), nunca bidirecional irrestrito.
  * `depende_de` (`R12`): **até 2 saltos**.
* **Alocação `N0` / `N1` / `N2`:**
  * **`N2`:** `ACA`, `PRB`, `EVI` da falha (incluindo log/stacktrace conferido por `artefato_sha256`) e `VER` reprovada correspondente.
  * **`N1`:** `REQ`, `CAC` afetados, `IMP` atual e seções de `ARQ`/`DEC` que governam os `caminhos` tocados.
  * **`N0`:** `PRB` correlatos já tratados no mesmo caminho e 2º salto de `depende_de`.
* **Exclusões explícitas:** `MOT`, `INT`, `VAL`, `NEC` (salvo escalonamento), `DEC` fora dos `caminhos` e `SUBSTITUIDO`.

---

<a id="assunto-ass-0254"></a>
##### 3.3 Revisão e Verificação Independente (`VER` — D06)
* **Objetivo:** conferir conformidade técnica da entrega candidata (`IMP` + `ACA`) contra `REQ`, `CAC` e `ARQ` com **isolamento de viés do executor**.
* **Tipos iniciais (sementes):** `IMP` candidata (diff/arquivos alterados), `REQ` e `CAC` declarados em `implementa`, e normas `escopo_universal: true`.
* **Travessia permitida (predicados e direção):**
  * `IMP → implementa → REQ | ARQ | DEC`;
  * `REQ | ARQ → especifica → CAC`;
  * `IMP ← produzido_por ← ACA` (apenas escopo e `caminhos` autorizados para checagem de fronteira);
  * `depende_de` (contrato das dependências usadas);
  * `registra_lacuna → LAC` e `contradiz` (checagem de restrições no escopo).
* **Limite de saltos:**
  * Cadeia principal: **máximo 1 salto** a partir de `IMP` (2º salto permitido **apenas** na rota `IMP → REQ → CAC`).
  * `depende_de` (`R12`): **até 1 salto**.
* **Alocação `N0` / `N1` / `N2`:**
  * **`N2`:** `IMP` candidata (diff), `CAC` aplicáveis e `EVI` geradas na rodada de verificação.
  * **`N1`:** `REQ`, `ARQ`/`DEC` implementadas, normas `escopo_universal` e cabeçalho/escopo de `ACA`.
  * **`N0`:** `depende_de` de 1º salto e `LAC` abertas não bloqueantes.
* **Exclusões explícitas (proteção de D06):** rascunhos de raciocínio do agente executor, `JUS`/`MOT`/`INT` paralelas que possam induzir complacência, e acesso de escrita às suítes de testes protegidas.

---

<a id="assunto-ass-0255"></a>
##### 3.4 Arquitetura (concepção, revisão estrutural e deliberação `ARQ`/`DEC`)
* **Objetivo:** avaliar impactos sistêmicos, trade-offs, conflitos entre decisões e evolução de contratos com visão de contexto e precedentes.
* **Tipos iniciais (sementes):** `ACA` de arquitetura, `NEC` ou `PRB` motivadores, `ARQ` e `DEC` vigentes no domínio afetado.
* **Travessia permitida (predicados e direção):**
  * `DEC ← motivado_por ← MOT | PRB | NEC` e `DEC ← fundamentado_por ← EVI | JUS | ARQ`;
  * `ARQ | DEC → determina | especifica → REQ | ARQ | IMP` (para análise de impacto);
  * `R11` (`substitui` / `substituido_por`): **até 1 geração histórica anterior** (único perfil além de *Auditoria* que vê `SUBSTITUIDO`);
  * `R12` (`depende_de` e `condiciona` — este último **somente em `N0`** para mapa de impacto);
  * `R13` (`contradiz` / `contradicao_resolvida`) e `R14` (`registra_lacuna`).
* **Limite de saltos:**
  * Cadeia principal: **máximo 2 saltos** nas rotas permitidas.
  * `depende_de` (`R12`): **até 3 saltos** (2º e 3º em `N0`).
  * `substitui` (`R11`): **1 salto** (somente antecessora imediata, em `N0`/`N1`).
* **Alocação `N0` / `N1` / `N2`:**
  * **`N2`:** `ACA`, `ARQ`/`DEC` em revisão, `NEC`/`PRB` disparadores e registros em conflito (`R13`).
  * **`N1`:** `MOT`, `JUS`, `EVI`/`CON` que fundamentam decisões vigentes, `REQ` diretamente determinados e `LAC` relevantes.
  * **`N0`:** `IMP` impactadas (via `implementado_por`/`condiciona`), `INT`, antecessoras `SUBSTITUIDO` e `depende_de` de 2º–3º salto.
* **Exclusões explícitas:** logs brutos completos de `EVI` de execução rotineira (mantém apenas resumo `N0`/`N1`), código detalhado de `IMP` sem relação direta com a fronteira arquitetural e histórico `R11` com mais de 1 geração (salvo escalonamento).

---

<a id="assunto-ass-0256"></a>
##### 3.5 Auditoria (conformidade, governança e investigação de rastreabilidade)
* **Objetivo:** auditar aderência a **AUD-01..AUD-14**, verificar cadeias completas de ponta a ponta (`NEC → REQ → IMP → VER → EVI → VAL`) e apurar incidentes ou lacunas.
* **Tipos iniciais (sementes):** alvo da auditoria (lote de entrega, `NEC`/`DEC` auditada ou lista de achados de `audit_findings` da Etapa 7).
* **Travessia permitida (predicados e direção):**
  * **Todas as 14 relações (`R01`–`R14` + emenda `T45/T46`)** conforme o controle auditado, porém **sempre em modo `N0` primeiro** para evitar explosão de contexto.
  * Cadeia histórica `R11` (`substitui`), conflitos `R13` (abertos e `contradicao_resolvida`) e lacunas `R14` integralmente visíveis.
* **Limite de saltos:**
  * Navegação estrutural em **`N0`**: **até 4 saltos** (ou componente conexo inteiro em metadados/grafo SQLite).
  * Carregamento de conteúdo **`N1`/`N2`**: **máximo 1 salto** em torno apenas dos nós com achado (`S0`–`S2`) ou sob amostragem declarada.
* **Alocação `N0` / `N1` / `N2`:**
  * **`N2`:** somente os registros com não conformidade apontada em `audit_findings`, mais `VER`/`VAL` e `EVI` (`artefato_sha256`) sob checagem de lastro (`AUD-12`).
  * **`N1`:** vizinhos imediatos necessários para confirmar coerência semântica de fronteiras (`origina` vs. `motiva`, `especifica` vs. `determina`).
  * **`N0`:** todo o subgrafo auditado (tabela de nós, arestas, status, `ator_id`, `veredito` e hashes).
* **Exclusões explícitas:** nunca carrega o corpo integral (`N2`) de todo o cofre simultaneamente; notas saudáveis fora do ponto de falha permanecem estritamente em `N0`.

---

<a id="assunto-ass-0257"></a>
#### 4. Resumo Comparativo de Limites de Travessia

| Natureza da tarefa | Cadeia (`R01–10`) | `depende_de` (`R12`) |
| :--- | :--- | :--- |
| **Implementação** | 1 salto | 2 saltos |
| **Correção** | 2 saltos *(direc.)* | 2 saltos |
| **Revisão (`VER`)** | 1 salto *(2 p/ `CAC`)* | 1 salto |
| **Arquitetura** | 2 saltos *(+1 `R11`)* | 3 saltos *(2º–3º `N0`)* |
| **Auditoria** | 4 saltos em `N0` | Completo em `N0` |

---

<a id="assunto-ass-0258"></a>
#### 5. Protocolo de Divulgação Progressiva (`N0 → N1 → N2` — D03)

Quando o agente constata que um item listado em `N0` (ou resumido em `N1`) é indispensável para continuar sem suposições, ele **não** acessa o cofre: emite uma **Requisição de Expansão** tipada para a Área de Controle.

1. **Pedido explícito e delimitado:** o agente informa `sistema:id`, o nível desejado (`N1` com `#secao` ou `N2`) e a justificativa vinculada à `ACA` (máximo de **3 itens por rodada** e **2 rodadas de expansão** por tarefa antes de exigir revisão humana de escopo).
2. **Validação de permissão (`D05`):** o seletor confere no SQLite se o item solicitado existe no catálogo `N0` entregue (ou está a 1 salto permitido de um item já entregue), não está bloqueado por `AUD-10`/`AUD-11` e não viola exclusão do perfil (ex.: agente de `VER` não pode pedir notas de raciocínio do executor).
3. **Recálculo de manifesto:** se aprovado, o seletor emite um **adendo versionado** ao pacote com o novo conteúdo e atualiza o manifesto SHA-256.
4. **Sinal de subespecificação:** se a tarefa exigir mais de 2 rodadas de expansão ou pedir registros fora do domínio da `ACA`, o orquestrador interrompe e registra uma `LAC` (falha de decomposição ou de mapeamento em `caminhos`/`depende_de`), retroalimentando a qualidade do cofre.

---

<a id="assunto-ass-0259"></a>
#### 6. Manifesto Determinístico do Pacote (Saída de `E1`)

Todo pacote entregue ao agente na Área de Execução Isolada é acompanhado por um `manifesto_contexto.json` imutável gerado pela Área de Controle:

```json
{
  "manifesto_versao": "1.0",
  "tarefa_id": "CMS:ACA-007",
  "natureza_tarefa": "implementacao",
  "gate_e1_run_id": "RUN-20261229-174500",
  "limites": {
    "saltos_cadeia": 1,
    "saltos_depende_de": 2,
    "rodadas_expansao_restantes": 2
  },
  "itens": [
    {
      "node_key": "CMS:REQ-022",
      "nivel": "N2",
      "origem_selecao": "semente_aca",
      "salto": 0,
      "secoes": ["*"],
      "sha256": "3a7bd3e2360a3d29eea436fcfb7e44c7..."
    },
    {
      "node_key": "CMS:ARQ-000",
      "nivel": "N1",
      "origem_selecao": "depende_de",
      "salto": 1,
      "secoes": ["#secao-03"],
      "sha256": "b1946ac92492d2347c6235b4d2611184..."
    },
    {
      "node_key": "CMS:NEC-001",
      "nivel": "N0",
      "origem_selecao": "originado_por",
      "salto": 1,
      "secoes": [],
      "sha256": "8d969eef6ecad3c29a3a629280e686cf..."
    }
  ]
}
```

<a id="assunto-ass-0260"></a>
**Assunto [contexto/manifesto]: Uso do manifesto para conferir a entrega**

Esse manifesto permite auditar exatamente **o que o agente recebeu** (para comparar qualidade e consumo de tokens nos ensaios do `ARQ-CMS-000`), impede o carregamento silencioso de arquivos externos (**D05**) e garante que o mesmo estado do SQLite gere sempre o mesmo pacote (**D02**).

---

<a id="msg-u-0014"></a>
## MSG-U-0014 — Utilizador — source #27 — responde a MSG-IA-0013 — 2026-12-29T18:22

## #27 · Utilizador · 12/29/2026, 18:22

<a id="assunto-ass-0261"></a>
**Assunto [evidencias/vinculacao]: Contrato de evidências e emenda de comprovação**

Especifique o contrato formal de produção, armazenamento, conferência de artefato_sha256 e vinculação obrigatória das evidências (EVI) às verificações (VER) e validações (VAL), fechando formalmente a emenda T45/T46 em conformidade com D06 e A31.13.

---

<a id="msg-ia-0014"></a>
## MSG-IA-0014 — IA (Gemini) — source #28 — responde a MSG-U-0014 — 2026-12-29T18:22

## #28 · Gemini · 12/29/2026, 18:22 · gemini-4-neon

<a id="assunto-ass-0262"></a>
**Assunto [governanca/veracidade-conclusao]: Prevenção de encerramento sem comprovação**

O **Contrato de Evidências (`EVI`, `VER` e `VAL`)** encerra o quinto e último componente prioritário da especificação, eliminando a vulnerabilidade estrutural que permitia registrar verificações ou validações sem prova material (**D06** e **A31.13**). Ele estabelece regras determinísticas de produção, armazenamento imutável, conferência criptográfica (`artefato_sha256`) e promove a emenda **T45/T46** à relação oficial **`R15` (`comprovado_por` / `comprova`)**, elevando a matriz normativa para **46 combinações diretas** (**92 declarações recíprocas**) e **15 pares de relacionamentos**.

---

<a id="assunto-ass-0263"></a>
#### 1. Contrato de Produção de Evidências (`EVI`)

Uma evidência só é admissível no cofre quando registra **comportamento observável e reproduzível**, gerado fora do controle unilateral do agente executor (**D06** e **A31.13**).

<a id="assunto-ass-0264"></a>
##### 1.1 O que constitui uma `EVI` válida vs. pseudo-evidência rejeitada

| Categoria | Evidência válida (`APROVADA` no `AUD-12`) | Pseudo-evidência (rejeitada como `S0`) |
| :--- | :--- | :--- |
| **Execução técnica (`VER`)** | Log bruto de suíte protegida (`pytest`, linter, build) com código de saída (`exit_code`), timestamp e ambiente | Relato textual do agente afirmando *"todos os testes passaram"* sem artefato |
| **Integridade de entrega (`VER`)** | `git diff` consolidado, lista de arquivos alterados vs. `caminhos` da `ACA` e manifesto `audit_runs` da Etapa 7 | Print recortado, log truncado sem resultado final ou arquivo vazio (0 bytes) |
| **Validação de mérito (`VAL`)** | Registro estruturado de aceite humano (ata de homologação, resultado de ensaio comparativo ou checklist assinado por `hum:...`) | Autoaprovação por agente (`agt:...`) ou aprovação verbal sem arquivo anexado |
| **Defeito observado (`PRB`)** | Stacktrace completo, entrada mínima reproduzível ou saída de falha capturada em execução registrada | Descrição genérica de suspeita sem dado observável |

<a id="assunto-ass-0265"></a>
##### 1.2 Regra de Independência e Nexo Causal com `ACA` (`T42` + `D06`)

Para manter intacta a cardinalidade `1..1` de **`T42` (`ACA → produz → EVI`)** sem quebrar a independência do verificador (**D06**), toda `EVI` obedece a três invariantes:

1. **Origem obrigatória em `ACA`:** nenhuma `EVI` nasce solta; ela sempre declara `produzido_por` apontando para a `ACA` exata cuja execução gerou o artefato.
2. **Separação de papéis na `VER` (`AUD-13`):** uma `EVI` vinculada a uma `VER` (`T45`) **não pode** ter sido produzida pela mesma `ACA` nem pelo mesmo `ator_id` (`agt:...`) que produziu a `IMP` avaliada. A verificação roda sob uma `ACA` própria de verificação na Área de Controle/Verificação (`ator_id: ver:...`), garantindo que o agente executor não fabrica a própria prova (**A31.13**).

<a id="assunto-ass-0266"></a>
**Assunto [governanca/homologacao]: Autoridade da validação de mérito**

3. **Autoridade humana na `VAL` (`AUD-13`):** toda `VAL` concluída exige `ator_id` com prefixo `hum:...` e pelo menos uma `EVI` via `T46` — podendo reutilizar a `EVI` técnica da `VER` **somente** quando acompanhada de uma `EVI` de registro de decisão humana (ou quando o próprio artefato da `EVI` de homologação consolidar ambos os registros).

<a id="assunto-ass-0267"></a>
##### 1.3 Conteúdo Mínimo Obrigatório do Corpo da Nota `EVI`

Além do frontmatter PT-BR plano, o corpo Markdown da nota `EVI-NNN.md` deve declarar de forma concisa:
* **Comando ou procedimento executado** (exatamente como reproduzir);
* **Escopo conferido** (commit/hash do código, versão do manifesto de contexto e IDs avaliados);
* **Resultado observável** (ex.: `exit_code: 0`, `12 passed, 0 failed`, ou veredicto de homologação).

---

<a id="assunto-ass-0268"></a>
#### 2. Contrato de Armazenamento e Imutabilidade

Para preservar a leveza do Obsidian (**ADR-DEV-011**) e impedir adulteração de provas por agentes (**D05**, **D06** e **D08**), o contrato separa a **nota de rastreabilidade** do **artefato físico bruto**:

| Camada | Localização canônica | Permissão / Regime |
| :--- | :--- | :--- |
| **Nota `EVI` (metadados + resumo)** | `/home/davis/davis/projetos/{sistema}/evidencias/EVI-NNN.md` | Cofre Obsidian; fonte única de metadados e vínculos no índice SQLite |
| **Artefato físico bruto (prova)** | `/home/davis/controle/{sistema}/evidencias/{ANO}/{ACA-ID}/{EVI-ID}.{ext}` | Área de Controle; gravação única pelo verificador/orquestrador e **somente leitura (`chmod 444`)** |

<a id="assunto-ass-0269"></a>
##### Regras de Armazenamento e Segurança de Caminho
1. **Isolamento total de agentes (`D05`):** agentes executores (`agt:...`) não possuem permissão de leitura nem de escrita sobre `/home/davis/controle/{sistema}/evidencias/`. O artefato só entra na área isolada em modo somente leitura quando explicitamente entregue em nível `N2` pelo Seletor (ex.: perfil *Correção* ou *Auditoria*).
2. **Normalização de `artefato_caminho`:** o valor no YAML é sempre um **caminho relativo** à raiz de evidências do sistema (ex.: `2026/ACA-007-VER/EVI-022.log`), usando `/` como separador.
3. **Proibições de segurança (`S0` no `AUD-01`/`AUD-12`):** rejeita caminhos absolutos (iniciados por `/`), travessia de diretório (`..`), caracteres de controle e **qualquer link simbólico (symlink)** em qualquer segmento do caminho.

<a id="assunto-ass-0270"></a>
**Assunto [evidencias/armazenamento]: Preservação após vigência**

4. **Imutabilidade pós-vigência:** após uma `EVI` atingir status `VIGENTE`, o artefato físico **nunca é sobrescrito**. Nova rodada de testes ou revalidação gera obrigatoriamente uma nova `EVI` (`EVI-023`) vinculada à nova `ACA` de execução.
5. **Retenção:** o cofre e o índice SQLite nunca apagam notas `EVI` vinculadas a `VER`/`VAL` concluídas; em caso de expurgo futuro de arquivos brutos muito antigos, uma `DEC` formal deve documentar a política de retenção antes de arquivar o diretório de controle.

---

<a id="assunto-ass-0271"></a>
#### 3. Contrato de Conferência de `artefato_sha256`

O campo `artefato_sha256` garante o vínculo criptográfico entre a nota `EVI` no cofre e o arquivo físico na Área de Controle, impedindo alteração silenciosa ou troca de logs após a verificação.

<a id="assunto-ass-0272"></a>
##### 3.1 Regras de Geração e Validação (`AUD-12`)

1. **Formato estrito:** exatamente 64 caracteres hexadecimais minúsculos (`^[a-f0-9]{64}$`), calculado diretamente sobre os bytes brutos do artefato após `flush`/`fsync` e antes de alterar a permissão para somente leitura (`0444`).
2. **Bloqueio de arquivo vazio (`S0`):** o hash SHA-256 de 0 bytes (`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`) é **explicitamente banido** como evidência válida. Um log vazio falha imediatamente no `AUD-12`, mesmo que o hash bata com o arquivo em disco.
3. **Separação de hashes (`AUD-01` vs. `AUD-12`):**
   * `nodes.sha256` (no SQLite): hash do arquivo `.md` no cofre, calculado externamente pelo Indexador (nunca escrito dentro do YAML).
   * `nodes.artifact_sha256` (no SQLite, vindo de `artefato_sha256` no YAML da `EVI`): hash do arquivo físico de prova na Área de Controle.

<a id="assunto-ass-0273"></a>
##### 3.2 Momentos Obrigatórios de Conferência

O verificador da Etapa 7 recalcula o SHA-256 do arquivo físico em disco e compara byte a byte com `artefato_sha256` em quatro pontos:

* **Registro da `EVI`:** ao promover `EVI` de `RASCUNHO` para `VIGENTE`.
* **Portão `E2` (Pós-execução):** obrigatório para todas as `EVI` que comprovam a `VER` da entrega candidata antes de liberá-la para `EM_REVISAO`.
* **Fechamento da `VAL`:** antes de consolidar a transição `EM_REVISAO` → `ACEITA` no cofre.
* **Perfil *Auditoria*:** sob demanda ou em varredura periódica (`FULL`) sobre o histórico de provas.

<a id="assunto-ass-0274"></a>
##### 3.3 Tratamento de Divergência ou Ausência

Qualquer uma das falhas abaixo dispara severidade **`S0 — Bloqueante`** no `AUD-12`:
* Arquivo ausente em `artefato_caminho`;
* Caminho inválido, fora da raiz permitida ou contendo symlink;
* Arquivo com 0 bytes;
* SHA-256 recalculado diferente de `artefato_sha256`.

**Consequência imediata:** a entrega ou promoção é marcada como **`BLOQUEADA`**, a `VER`/`VAL` vinculada perde validade de aprovação até nova execução verificada e o achado é gravado em `audit_findings` (recomendando abertura de `PRB` de integridade quando houver divergência de hash em arquivo já `VIGENTE`).

---

<a id="assunto-ass-0275"></a>
#### 4. Fechamento Formal da Emenda `T45`/`T46` (`R15`)

A regra transitória **`EX-07`** (que usava `R12` `depende_de` / `condiciona` provisoriamente) é formalmente encerrada e substituída pela relação normativa **`R15`**, fechando a lacuna estrutural entre garantia (`VER`/`VAL`) e lastro probatório (`EVI`).

<a id="assunto-ass-0276"></a>
##### 4.1 Atualização da Matriz Normativa (46 Triplas Diretas / 15 Pares)

| ID | Rel. | Origem → Destino | Inverso (`Destino → Origem`) | Card. (`O→D` / `D←O`) |
| :--- | :--- | :--- | :--- | :--- |
| **T45** | **R15** | `VER → comprovado_por → EVI` | `EVI → comprova → VER` | `1..N` *(concl.)* / `0..N` |
| **T46** | **R15** | `VAL → comprovado_por → EVI` | `EVI → comprova → VAL` | `1..N` *(concl.)* / `0..N` |

<a id="assunto-ass-0277"></a>
**Assunto [evidencias/vinculacao]: Incorporação de R15 ao dicionário**

**Efeitos consolidados nos componentes anteriores:**
* **Dicionário semântico:** inclui **`R15` (`comprovado_por` / `comprova`)** — relação de lastro probatório que vincula uma verificação técnica ou validação de mérito ao artefato verificável que comprova sua execução e resultado.

<a id="assunto-ass-0278"></a>
**Assunto [grafo/cardinalidade]: Quantidade de provas e ações produtoras**

* **Cardinalidades de `VER`, `VAL` e `EVI`:**
  * `VER` em `CONCLUIDO`: exige **`1..N` em `comprovado_por` (`EVI`)** (além de `1..N` `verifica` e, se `veredito: REPROVADO`, `1..N` `expoe PRB`).
  * `VAL` em `CONCLUIDO`: exige **`1..N` em `comprovado_por` (`EVI`)** (além de `1..N` `valida`).
  * `EVI` em `VIGENTE`: mantém `1..1` `produzido_por` (`ACA`) e passa a admitir `1..N` na união `{expoe PRB, fundamenta (DEC|CON|INT), comprova (VER|VAL)}`.

<a id="assunto-ass-0279"></a>
**Assunto [evidencias/vinculacao]: Nova condição de encerramento com evidência**

* **Regra `EX-07` atualizada (definitiva):** proibido encerrar `VER` ou `VAL` sem vínculo `R15` (`comprovado_por`) para pelo menos uma `EVI` vigente com `artefato_sha256` validado em disco; o uso de `R12` (`depende_de`) de `VER`/`VAL` para `EVI` deixa de suprir `AUD-12`.

<a id="assunto-ass-0280"></a>
##### 4.2 Atualização da Tabela `allowed_triples` e da Checagem `AUD-12` no SQLite

<a id="assunto-ass-0281"></a>
**Assunto [grafo/matriz]: Inclusão das triplas na tabela de permissões**

```sql
-- Promoção definitiva de T45 e T46 para R15 na tabela normativa
INSERT INTO allowed_triples (src_type, predicate, inv_pred, dst_type, rel_group, same_type)
VALUES
  ('VER', 'comprovado_por', 'comprova', 'EVI', 'R15', 0),
  ('VAL', 'comprovado_por', 'comprova', 'EVI', 'R15', 0);

-- Consulta determinística base do AUD-12:
-- retorna VER ou VAL concluídas sem nenhuma EVI vigente com hash válido
SELECT n.node_key, n.type, n.status
FROM nodes n
WHERE n.type IN ('VER', 'VAL')
  AND n.status IN ('CONCLUIDO', 'ACEITA', 'EM_REVISAO')
  AND NOT EXISTS (
    SELECT 1
    FROM edges e
    JOIN nodes evi ON evi.node_key = e.dst_key
    WHERE e.src_key = n.node_key
      AND e.predicate = 'comprovado_por'
      AND evi.type = 'EVI'
      AND evi.status = 'VIGENTE'
      AND evi.artifact_path IS NOT NULL
      AND length(evi.artifact_sha256) = 64
      AND evi.artifact_sha256 <> 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
  );
```

<a id="assunto-ass-0283"></a>
**Assunto [evidencias/integridade]: Conferência complementar no sistema de arquivos**

Sobre cada `evi.node_key` encontrada nessa consulta, o script verificador da Etapa 7 executa a etapa física complementar:
1. Resolve `evi.artifact_path` sob `/home/davis/controle/{sistema}/evidencias/` rejeitando symlinks e `..`;
2. Confere se o arquivo existe, tem tamanho maior que 0 bytes e se o SHA-256 calculado em disco coincide com `evi.artifact_sha256`;

<a id="assunto-ass-0284"></a>
**Assunto [governanca/verificacao-independente]: Conferência dos atores de verificação e validação**

3. Para `VER`, cruza via `AUD-13` que `ver.actor_id` e o `actor_id` da `ACA` produtora da `EVI` são ambos distintos do `actor_id` da `IMP` verificada;
4. Para `VAL`, confere que `val.actor_id` inicia com `hum:`.

<a id="assunto-ass-0285"></a>
##### 4.3 Protocolo de Migração da Regra Transitória (`EX-07` → `R15`)

Caso já existam notas criadas durante a vigência transitória (`depende_de` / `condiciona`):
1. Localizar no SQLite todas as arestas onde `src.type IN ('VER','VAL')`, `predicate = 'depende_de'` e `dst.type = 'EVI'`.
2. Mover cada destino dessas arestas da chave `depende_de` para **`comprovado_por`** nas notas `VER`/`VAL`, e mover o inverso de `condiciona` para **`comprova`** nas respectivas notas `EVI`.
3. Atualizar `allowed_triples` e habilitar as chaves `comprovado_por` e `comprova` no validador do `AUD-01`.
4. Executar reconstrução completa do índice SQLite (`AUD-14`) e auditoria `FULL` da Etapa 7 confirmando **zero falhas `S0`/`S1`** em `AUD-03`, `AUD-04`, `AUD-12` e `AUD-13`.

---

<a id="assunto-ass-0286"></a>
#### 5. Exemplos Canônicos de Frontmatter PT-BR Plano (`R15` Ativa)

Todos os exemplos respeitam integralmente a regra de propriedades planas do Obsidian e português BR (apenas `tags`, `aliases` e `cssclasses` em inglês, no plural e em lista).

<a id="assunto-ass-0287"></a>
##### 5.1 Nota `EVI` (gerada por `ACA` de verificação independente)

```yaml
---
esquema_versao: "1.0"
sistema: "CMS"
id: "EVI-022"
tipo: "EVI"
titulo: "Log da suite protegida pytest para REQ-022"
status: "VIGENTE"
responsavel: "hum:davis"
criado_em: 2026-12-29
atualizado_em: 2026-12-29T18:10:00
escopo_universal: false
caminhos:
  - "src/catalogo/busca.py"
tags:
  - "docs/evidencia"
aliases: []
cssclasses: []
artefato_caminho: "2026/ACA-007-VER/EVI-022.log"
artefato_sha256: "9f86d081884c7d659a2feaa0c55ad015a3bf4f1b2b0b822cd15d6c15b0f00a08"
produzido_por:
  - "CMS:ACA-007-VER"
comprova:
  - "CMS:VER-022"
  - "CMS:VAL-022"
---
```

<a id="assunto-ass-0288"></a>
##### 5.2 Nota `VER` Concluída (`T45` + Independência `D06`)

```yaml
---
esquema_versao: "1.0"
sistema: "CMS"
id: "VER-022"
tipo: "VER"
titulo: "Verificacao independente da busca exata em REQ-022"
status: "CONCLUIDO"
responsavel: "hum:davis"
criado_em: 2026-12-29
atualizado_em: 2026-12-29T18:12:00
escopo_universal: false
caminhos:
  - "src/catalogo/busca.py"
tags:
  - "docs/verificacao"
aliases: []
cssclasses: []
ator_id: "ver:ci-runner-01"
veredito: "APROVADO"
verifica:
  - "CMS:IMP-022"
  - "CMS:REQ-022"
  - "CMS:CAC-022-01"
comprovado_por:
  - "CMS:EVI-022"
---
```

<a id="assunto-ass-0289"></a>
##### 5.3 Nota `VAL` Concluída (`T46` + Decisão Humana Identificada)

```yaml
---
esquema_versao: "1.0"
sistema: "CMS"
id: "VAL-022"
tipo: "VAL"
titulo: "Validacao humana de atendimento a NEC-001 e CAC-022-01"
status: "CONCLUIDO"
responsavel: "hum:davis"
criado_em: 2026-12-29
atualizado_em: 2026-12-29T18:18:00
escopo_universal: false
caminhos:
  - "src/catalogo/busca.py"
tags:
  - "docs/validacao"
aliases: []
cssclasses: []
ator_id: "hum:davis"
veredito: "ACEITA"
valida:
  - "CMS:NEC-001"
  - "CMS:CAC-022-01"
  - "CMS:DEC-014"
comprovado_por:
  - "CMS:EVI-022"
  - "CMS:EVI-023"
---
```

<a id="assunto-ass-0290"></a>
**Assunto [grafo/rastreabilidade]: Alcance declarado da especificação dos cinco componentes**

Com o encerramento deste quinto componente, o conjunto normativo completo está especificado de ponta a ponta — do dicionário dos 15 tipos e 15 pares recíprocos (`T01`–`T46` + `R11`–`R14`) ao frontmatter PT-BR plano compatível com Obsidian, passando pelos 14 controles da Etapa 7 no SQLite, pela política de recuperação seletiva (`N0`/`N1`/`N2`) e pela cadeia probatória verificada por SHA-256.

---

<a id="msg-u-0015"></a>
## MSG-U-0015 — Utilizador — source #29 — responde a MSG-IA-0014 — 2026-12-29T18:24

## #29 · Utilizador · 12/29/2026, 18:24

<a id="assunto-ass-0291"></a>
**Assunto [documentacao/validacao-esquema]: Requisitos para o esquema de validação das notas**

Gere o JSON Schema (Draft 2020-12) completo e pronto para uso que valide o frontmatter YAML em português BR plano (com tags, aliases e cssclasses em inglês), cobrindo os 15 tipos, LAC, R01-R15 (incluindo comprovado_por/comprova), bloqueio de aninhamento e validações do AUD-01 e AUD-12.

---

<a id="msg-ia-0015"></a>
## MSG-IA-0015 — IA (Gemini) — source #30 — responde a MSG-U-0015 — 2026-12-29T18:24

## #30 · Gemini · 12/29/2026, 18:24 · gemini-4-neon

<a id="assunto-ass-0292"></a>
**Assunto [documentacao/validacao-esquema]: Validação de uma nota por tipo de registro**

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://arq-cms.local/schemas/frontmatter-ptbr-plano-v1.0.schema.json",
  "title": "Frontmatter YAML PT-BR Plano — Cofre ARQ-CMS-000 (R01-R15)",
  "description": "Valida o cabeçalho YAML plano em português BR (apenas tags, aliases e cssclasses em inglês), cobrindo os 15 tipos normativos, LAC, R01-R15 (incluindo comprovado_por/comprova), bloqueio estrutural de aninhamento e checagens locais de AUD-01, AUD-04, AUD-06, AUD-12 e AUD-13.",
  "type": "object",
  "required": [
    "esquema_versao",
    "sistema",
    "id",
    "tipo",
    "titulo",
    "status",
    "responsavel",
    "criado_em",
    "atualizado_em",
    "escopo_universal",
    "caminhos",
    "tags"
  ],
  "properties": {
    "esquema_versao": {
      "const": "1.0"
    },
    "sistema": {
      "type": "string",
      "pattern": "^[A-Z0-9_-]+$"
    },
    "id": {
      "type": "string",
      "pattern": "^[A-Z]+-[0-9A-Z-]+$"
    },
    "tipo": {
      "type": "string",
      "enum": [
        "NEC",
        "PRB",
        "MOT",
        "EVI",
        "JUS",
        "REQ",
        "DEC",
        "ARQ",
        "CON",
        "INT",
        "CAC",
        "ACA",
        "IMP",
        "VER",
        "VAL",
        "LAC"
      ]
    },
    "titulo": {
      "type": "string",
      "minLength": 1
    },
    "status": {
      "type": "string",
      "enum": [
        "RASCUNHO",
        "VIGENTE",
        "PRONTO",
        "CONCLUIDO",
        "SUBSTITUIDO",
        "BLOQUEADA",
        "PENDENTE",
        "EM_REVISAO",
        "ACEITA",
        "DEVOLVIDA"
      ]
    },
    "versao": {
      "type": "string",
      "pattern": "^\\d+\\.\\d+\\.\\d+([.-][0-9A-Za-z.-]+)?$"
    },
    "responsavel": {
      "type": "string",
      "pattern": "^hum:[a-z0-9._-]+$"
    },
    "criado_em": {
      "type": "string",
      "format": "date",
      "pattern": "^\\d{4}-\\d{2}-\\d{2}$"
    },
    "atualizado_em": {
      "type": "string",
      "pattern": "^\\d{4}-\\d{2}-\\d{2}T\\d{2}:\\d{2}:\\d{2}$"
    },
    "escopo_universal": {
      "type": "boolean"
    },
    "caminhos": {
      "$ref": "#/$defs/lista_strings_plana"
    },
    "tags": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "type": "string",
        "pattern": "^[A-Za-z0-9/_-]+$"
      }
    },
    "aliases": {
      "$ref": "#/$defs/lista_strings_plana"
    },
    "cssclasses": {
      "$ref": "#/$defs/lista_strings_plana"
    }
  },
  "oneOf": [
    {
      "title": "NEC — Necessidade",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "NEC" },
            "origina": { "$ref": "#/$defs/lista_refs" },
            "motiva": { "$ref": "#/$defs/lista_refs" },
            "validado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["CONCLUIDO", "ACEITA"] } }
          },
          "then": {
            "required": ["validado_por"],
            "properties": {
              "validado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "PRB — Problema",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "PRB" },
            "exposto_por": { "$ref": "#/$defs/lista_refs" },
            "origina": { "$ref": "#/$defs/lista_refs" },
            "motiva": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["VIGENTE", "CONCLUIDO", "ACEITA"] } }
          },
          "then": {
            "required": ["exposto_por"],
            "properties": {
              "exposto_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "MOT — Motivação",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "MOT" },
            "motiva": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "const": "VIGENTE" } }
          },
          "then": {
            "required": ["motiva"],
            "properties": {
              "motiva": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "EVI — Evidência",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "EVI" },
            "artefato_caminho": { "$ref": "#/$defs/artefato_caminho" },
            "artefato_sha256": { "$ref": "#/$defs/artefato_sha256" },
            "produzido_por": { "$ref": "#/$defs/lista_ref_max_um" },
            "expoe": { "$ref": "#/$defs/lista_refs" },
            "fundamenta": { "$ref": "#/$defs/lista_refs" },
            "comprova": { "$ref": "#/$defs/lista_refs" }
          },
          "dependentRequired": {
            "artefato_caminho": ["artefato_sha256"],
            "artefato_sha256": ["artefato_caminho"]
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["VIGENTE", "CONCLUIDO", "ACEITA"] } }
          },
          "then": {
            "required": ["artefato_caminho", "artefato_sha256", "produzido_por"],
            "properties": {
              "produzido_por": { "$ref": "#/$defs/lista_ref_unica" }
            },
            "anyOf": [
              {
                "required": ["expoe"],
                "properties": { "expoe": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["fundamenta"],
                "properties": { "fundamenta": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["comprova"],
                "properties": { "comprova": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              }
            ]
          }
        }
      ]
    },
    {
      "title": "JUS — Justificativa",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "JUS" },
            "fundamenta": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "const": "VIGENTE" } }
          },
          "then": {
            "required": ["fundamenta"],
            "properties": {
              "fundamenta": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "CON — Conclusão",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "CON" },
            "fundamentado_por": { "$ref": "#/$defs/lista_refs" },
            "produzido_por": { "$ref": "#/$defs/lista_ref_max_um" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["VIGENTE", "CONCLUIDO", "ACEITA"] } }
          },
          "then": {
            "required": ["fundamentado_por"],
            "properties": {
              "fundamentado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "INT — Interpretação",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "INT" },
            "fundamentado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "const": "VIGENTE" } }
          },
          "then": {
            "required": ["fundamentado_por"],
            "properties": {
              "fundamentado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "REQ — Requisito",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "REQ" },
            "originado_por": { "$ref": "#/$defs/lista_refs" },
            "determinado_por": { "$ref": "#/$defs/lista_refs" },
            "especifica": { "$ref": "#/$defs/lista_refs" },
            "implementado_por": { "$ref": "#/$defs/lista_refs" },
            "verificado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["VIGENTE", "PRONTO", "CONCLUIDO", "ACEITA"] } }
          },
          "then": {
            "anyOf": [
              {
                "required": ["originado_por"],
                "properties": { "originado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["determinado_por"],
                "properties": { "determinado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              }
            ]
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["PRONTO", "CONCLUIDO", "ACEITA"] } }
          },
          "then": {
            "required": ["especifica"],
            "properties": {
              "especifica": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["CONCLUIDO", "ACEITA"] } }
          },
          "then": {
            "required": ["implementado_por", "verificado_por"],
            "properties": {
              "implementado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" },
              "verificado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "DEC — Decisão",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        { "$ref": "#/$defs/rel_sucessao" },
        {
          "required": ["versao"],
          "properties": {
            "tipo": { "const": "DEC" },
            "motivado_por": { "$ref": "#/$defs/lista_refs" },
            "fundamentado_por": { "$ref": "#/$defs/lista_refs" },
            "determina": { "$ref": "#/$defs/lista_refs" },
            "implementado_por": { "$ref": "#/$defs/lista_refs" },
            "validado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["VIGENTE", "ACEITA"] } }
          },
          "then": {
            "required": ["motivado_por", "fundamentado_por"],
            "properties": {
              "motivado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" },
              "fundamentado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "ARQ — Arquitetura",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        { "$ref": "#/$defs/rel_sucessao" },
        {
          "required": ["versao"],
          "properties": {
            "tipo": { "const": "ARQ" },
            "produzido_por": { "$ref": "#/$defs/lista_refs" },
            "fundamenta": { "$ref": "#/$defs/lista_refs" },
            "especifica": { "$ref": "#/$defs/lista_refs" },
            "determina": { "$ref": "#/$defs/lista_refs" },
            "implementado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "const": "VIGENTE" } }
          },
          "then": {
            "anyOf": [
              {
                "required": ["fundamenta"],
                "properties": { "fundamenta": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["especifica"],
                "properties": { "especifica": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["determina"],
                "properties": { "determina": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              }
            ]
          }
        }
      ]
    },
    {
      "title": "CAC — Critério de Aceitação",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "CAC" },
            "especificado_por": { "$ref": "#/$defs/lista_refs" },
            "verificado_por": { "$ref": "#/$defs/lista_refs" },
            "validado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["VIGENTE", "PRONTO", "ACEITA"] } }
          },
          "then": {
            "required": ["especificado_por"],
            "properties": {
              "especificado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "const": "ACEITA" } }
          },
          "then": {
            "anyOf": [
              {
                "required": ["verificado_por"],
                "properties": { "verificado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["validado_por"],
                "properties": { "validado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              }
            ]
          }
        }
      ]
    },
    {
      "title": "ACA — Ação",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "ACA" },
            "ator_id": { "$ref": "#/$defs/ator_id_geral" },
            "originado_por": { "$ref": "#/$defs/lista_refs" },
            "motivado_por": { "$ref": "#/$defs/lista_refs" },
            "determinado_por": { "$ref": "#/$defs/lista_refs" },
            "expoe": { "$ref": "#/$defs/lista_refs" },
            "produz": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["VIGENTE", "PRONTO", "CONCLUIDO", "EM_REVISAO", "ACEITA"] } }
          },
          "then": {
            "required": ["ator_id"],
            "anyOf": [
              {
                "required": ["originado_por"],
                "properties": { "originado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["motivado_por"],
                "properties": { "motivado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["determinado_por"],
                "properties": { "determinado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              }
            ]
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["CONCLUIDO", "ACEITA"] } }
          },
          "then": {
            "anyOf": [
              {
                "required": ["produz"],
                "properties": { "produz": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              },
              {
                "required": ["expoe"],
                "properties": { "expoe": { "$ref": "#/$defs/lista_refs_obrigatoria" } }
              }
            ]
          }
        }
      ]
    },
    {
      "title": "IMP — Implementação",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        { "$ref": "#/$defs/rel_sucessao" },
        {
          "required": ["versao"],
          "properties": {
            "tipo": { "const": "IMP" },
            "ator_id": { "$ref": "#/$defs/ator_id_geral" },
            "produzido_por": { "$ref": "#/$defs/lista_ref_max_um" },
            "especificado_por": { "$ref": "#/$defs/lista_refs" },
            "determinado_por": { "$ref": "#/$defs/lista_refs" },
            "implementa": { "$ref": "#/$defs/lista_refs" },
            "verificado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["VIGENTE", "CONCLUIDO", "EM_REVISAO", "ACEITA"] } }
          },
          "then": {
            "required": ["ator_id", "produzido_por", "implementa"],
            "properties": {
              "produzido_por": { "$ref": "#/$defs/lista_ref_unica" },
              "implementa": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "const": "ACEITA" } }
          },
          "then": {
            "required": ["verificado_por"],
            "properties": {
              "verificado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "VER — Verificação",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "VER" },
            "ator_id": { "$ref": "#/$defs/ator_id_verificador" },
            "veredito": {
              "type": "string",
              "enum": ["APROVADO", "REPROVADO"]
            },
            "verifica": { "$ref": "#/$defs/lista_refs" },
            "expoe": { "$ref": "#/$defs/lista_refs" },
            "comprovado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["CONCLUIDO", "EM_REVISAO", "ACEITA", "DEVOLVIDA"] } }
          },
          "then": {
            "required": ["ator_id", "veredito", "verifica", "comprovado_por"],
            "properties": {
              "verifica": { "$ref": "#/$defs/lista_refs_obrigatoria" },
              "comprovado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        },
        {
          "if": {
            "required": ["veredito"],
            "properties": { "veredito": { "const": "REPROVADO" } }
          },
          "then": {
            "required": ["expoe"],
            "properties": {
              "expoe": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "VAL — Validação",
      "allOf": [
        { "$ref": "#/$defs/rel_transversais_padrao" },
        {
          "properties": {
            "tipo": { "const": "VAL" },
            "ator_id": { "$ref": "#/$defs/ator_id_humano" },
            "veredito": {
              "type": "string",
              "enum": ["ACEITA", "DEVOLVIDA"]
            },
            "valida": { "$ref": "#/$defs/lista_refs" },
            "comprovado_por": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "enum": ["CONCLUIDO", "ACEITA", "DEVOLVIDA"] } }
          },
          "then": {
            "required": ["ator_id", "veredito", "valida", "comprovado_por"],
            "properties": {
              "valida": { "$ref": "#/$defs/lista_refs_obrigatoria" },
              "comprovado_por": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    },
    {
      "title": "LAC — Lacuna",
      "allOf": [
        {
          "required": ["bloqueante"],
          "properties": {
            "tipo": { "const": "LAC" },
            "bloqueante": { "type": "boolean" },
            "lacuna_em": { "$ref": "#/$defs/lista_refs" }
          }
        },
        {
          "if": {
            "required": ["status"],
            "properties": { "status": { "const": "VIGENTE" } }
          },
          "then": {
            "required": ["lacuna_em"],
            "properties": {
              "lacuna_em": { "$ref": "#/$defs/lista_refs_obrigatoria" }
            }
          }
        }
      ]
    }
  ],
  "unevaluatedProperties": false,
  "$defs": {
    "lista_strings_plana": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "type": "string",
        "minLength": 1
      }
    },
    "ref_canonica": {
      "type": "string",
      "pattern": "^[A-Z0-9_-]+:[A-Z]+-[0-9A-Z-]+(#[A-Za-z0-9._-]+)?$"
    },
    "lista_refs": {
      "type": "array",
      "uniqueItems": true,
      "items": { "$ref": "#/$defs/ref_canonica" }
    },
    "lista_refs_obrigatoria": {
      "type": "array",
      "minItems": 1,
      "uniqueItems": true,
      "items": { "$ref": "#/$defs/ref_canonica" }
    },
    "lista_ref_unica": {
      "type": "array",
      "minItems": 1,
      "maxItems": 1,
      "uniqueItems": true,
      "items": { "$ref": "#/$defs/ref_canonica" }
    },
    "lista_ref_max_um": {
      "type": "array",
      "maxItems": 1,
      "uniqueItems": true,
      "items": { "$ref": "#/$defs/ref_canonica" }
    },
    "lista_contradicao_resolvida": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "type": "string",
        "pattern": "^[A-Z0-9_-]+:[A-Z]+-[0-9A-Z-]+(#[A-Za-z0-9._-]+)?\\|[A-Z0-9_-]+:(DEC|ARQ)-[0-9A-Z-]+(#[A-Za-z0-9._-]+)?$"
      }
    },
    "ator_id_geral": {
      "type": "string",
      "pattern": "^(hum|agt|ver):[a-z0-9._-]+$"
    },
    "ator_id_verificador": {
      "type": "string",
      "pattern": "^(ver|hum):[a-z0-9._-]+$"
    },
    "ator_id_humano": {
      "type": "string",
      "pattern": "^hum:[a-z0-9._-]+$"
    },
    "artefato_caminho": {
      "type": "string",
      "minLength": 1,
      "pattern": "^[A-Za-z0-9._-]+(/[A-Za-z0-9._-]+)*$",
      "not": {
        "pattern": "(^|/)\\.\\.?(/|$)"
      }
    },
    "artefato_sha256": {
      "type": "string",
      "pattern": "^[a-f0-9]{64}$",
      "not": {
        "const": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
      }
    },
    "rel_transversais_padrao": {
      "properties": {
        "depende_de": { "$ref": "#/$defs/lista_refs" },
        "condiciona": { "$ref": "#/$defs/lista_refs" },
        "contradiz": { "$ref": "#/$defs/lista_refs" },
        "contradito_por": { "$ref": "#/$defs/lista_refs" },
        "contradicao_resolvida": { "$ref": "#/$defs/lista_contradicao_resolvida" },
        "registra_lacuna": { "$ref": "#/$defs/lista_refs" }
      }
    },
    "rel_sucessao": {
      "properties": {
        "substitui": { "$ref": "#/$defs/lista_refs" },
        "substituido_por": { "$ref": "#/$defs/lista_ref_max_um" }
      }
    }
  }
}
```

---

<a id="assunto-ass-0316"></a>
#### Como o Schema Aplica as Regras do `AUD-01` e `AUD-12`

* **Bloqueio estrutural de aninhamento (Obsidian):** todas as propriedades avaliadas são estritamente escalares (`string`, `boolean`) ou listas planas de strings (`array` de `string`). Qualquer objeto aninhado (`relations:`, `artifact:`), lista de objetos ou chave fora do dicionário — como `requires`, `tag`, `alias`, `cssclass`, `publish` ou `permalink` — falha imediatamente em `unevaluatedProperties: false`.
* **Isolamento por `tipo` (`oneOf` + `unevaluatedProperties: false`):** cada um dos 16 tipos habilita apenas seus campos condicionais e seus predicados permitidos em `R01`–`R15`:
  * `bloqueante` e `lacuna_em` só são aceitos em `LAC` (que por sua vez não aceita `registra_lacuna`, impedindo `LAC → LAC` já na leitura da nota);
  * `substitui` / `substituido_por` (`R11`) só são aceitos em `DEC`, `ARQ` e `IMP` (com `maxItems: 1` em `substituido_por`);
  * `artefato_caminho` e `artefato_sha256` só existem em `EVI`, vinculados por `dependentRequired`.

<a id="assunto-ass-0317"></a>
**Assunto [evidencias/integridade]: Regras locais sobre arquivos de evidência**

* **Validações locais do `AUD-12` e `AUD-13`:**
  * `artefato_caminho` rejeita caminho absoluto (`/`), barra invertida (`\`), espaços/caracteres de controle e travessia (`.` ou `..`) sem depender de *lookahead* regex;
  * `artefato_sha256` exige 64 hexadecimais minúsculos e bane explicitamente o hash de arquivo vazio (`0 bytes`);

<a id="assunto-ass-0318"></a>
**Assunto [evidencias/vinculacao]: Condições locais para o encerramento**

  * `VER` concluída exige `comprovado_por` (`minItems: 1`), bloqueia `agt:...` em `ator_id` e exige `expoe` (`minItems: 1`) quando `veredito == "REPROVADO"`;
  * `VAL` concluída exige `comprovado_por` (`minItems: 1`), `valida` (`minItems: 1`) e prefixo humano `hum:...` em `ator_id`.

---

<a id="assunto-ass-0319"></a>
#### Pré-processamento Obrigatório no Indexador Python

Como o JSON Schema valida apenas o dicionário resultante de **uma nota isolada**, o Indexador Python deve executar três cuidados ao acoplar este schema com `yaml.SafeLoader` e `jsonschema.Draft202012Validator`:

1. **Rejeitar chaves duplicadas no YAML bruto** usando um `SafeLoader` customizado antes de converter para `dict` (`ARQ-CMS-000`, Parte 10).
2. **Normalizar datas do PyYAML:** o `SafeLoader` converte `2026-12-29` em `datetime.date` e `2026-12-29T18:10:00` em `datetime.datetime`; normalize apenas `criado_em` e `atualizado_em` com `.isoformat()` antes de chamar `validator.validate(doc)`.

<a id="assunto-ass-0320"></a>
**Assunto [grafo/indice-sqlite]: Checagens externas ao esquema de uma nota**

3. **Executar no SQLite as checagens entre notas e de disco:** unicidade global `sistema + id` (`AUD-01`), existência de alvos (`AUD-02`), reciprocidade (`AUD-03`), tipo exato do destino como bloqueio de `PRB → origina → ACA` (`AUD-04`), auto-laços e multipredicados (`AUD-05`), conectividade (`AUD-07`), DAG de `depende_de` e `substitui` (`AUD-08`/`AUD-09`), bloqueios `R13`/`R14` (`AUD-10`/`AUD-11`), existência física/symlink/SHA-256 real em disco (`AUD-12`), `ver.ator_id!= imp.ator_id` (`AUD-13`) e sincronismo (`AUD-14`).

---

<a id="msg-u-0016"></a>
## MSG-U-0016 — Utilizador — source #31 — responde a MSG-IA-0015 — 2026-12-29T18:27

## #31 · Utilizador · 12/29/2026, 18:27

<a id="assunto-ass-0321"></a>
**Assunto [documentacao/modelos]: Primeiro conjunto de modelos para Obsidian**

Crie os arquivos de Modelo (Templates) prontos para o Obsidian no padrão Frontmatter YAML PT-BR plano compatíveis com este JSON Schema para os tipos REQ, DEC, ARQ, CAC, ACA, IMP, EVI, VER, VAL e LAC.

---

<a id="msg-ia-0016"></a>
## MSG-IA-0016 — IA (Gemini) — source #32 — responde a MSG-U-0016 — 2026-12-29T18:27

## #32 · Gemini · 12/29/2026, 18:27 · gemini-4-neon

<a id="assunto-ass-0322"></a>
**Assunto [documentacao/modelos]: Estado inicial dos dez modelos**

Os 10 modelos abaixo estão prontos para o plugin nativo **Modelos (Templates)** do Obsidian (ex.: salvos em `modelos/arq-cms/`). Todos iniciam em `status: "RASCUNHO"` sem comentários no YAML (evitando perda ao editar pelo painel de Propriedades) e **passam imediatamente no JSON Schema Draft 2020-12** assim que o Obsidian expandir `{{title}}` e `{{date:...}}`.

<a id="assunto-ass-0323"></a>
**Assunto [documentacao/identidade]: Correspondência entre nome da nota e identidade**

**Convenções de uso no Obsidian:**
* **Nome do arquivo = `id`:** crie a nota já com o identificador canônico (ex.: `REQ-023.md`, `DEC-015.md`, `LAC-005.md`) para que `id: "{{title}}"` cumpra o padrão `^[A-Z]+-[0-9A-Z-]+$`.

<a id="assunto-ass-0324"></a>
**Assunto [documentacao/metadados]: Inclusão de campos conforme o uso**

* **Chaves transversais opcionais sob demanda:** `condiciona`, `contradiz`, `contradito_por` e `contradicao_resolvida` (todas **Lista**) foram omitidas nos modelos para manter o painel limpo; adicione-as apenas quando houver vínculo (exceto em `LAC`, que não aceita transversais).
* **Campos de fechamento (`EVI`, `VER`, `VAL`):** `artefato_caminho`, `artefato_sha256` e `veredito` têm formato/enum estrito e são adicionados na conclusão/promoção (conforme o callout de cada modelo).

---

<a id="assunto-ass-0325"></a>
##### 1. `TPL-REQ.md` — Requisito (`REQ`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "REQ"
titulo: "Preencher titulo verificavel do requisito"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/requisito"
aliases: []
cssclasses: []
originado_por: []
determinado_por: []
especifica: []
implementado_por: []
verificado_por: []
depende_de: []
registra_lacuna: []
---

## Enunciado do Requisito

Descreva o comportamento, restrição ou propriedade verificável.

### RN-01 — Regra Normativa Principal

Detalhe a regra de negócio ou restrição técnica (endereçável via `#RN-01`).

> [!note]- Checklist de promoção (Etapa 7)
> - **Para `VIGENTE`:** preencher `1..N` em `originado_por` (`NEC`/`PRB`) **ou** `determinado_por` (`DEC`/`ARQ`).
> - **Para `PRONTO`:** preencher `1..N` em `especifica` apontando para `CAC`.
> - **Para `CONCLUIDO` / `ACEITA`:** preencher `1..N` em `implementado_por` (`IMP`) e `verificado_por` (`VER`).
```

---

<a id="assunto-ass-0326"></a>
##### 2. `TPL-DEC.md` — Decisão (`DEC`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "DEC"
titulo: "Preencher titulo da decisao vinculante"
status: "RASCUNHO"
versao: "0.1.0"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/decisao"
aliases: []
cssclasses: []
motivado_por: []
fundamentado_por: []
determina: []
implementado_por: []
validado_por: []
substitui: []
substituido_por: []
depende_de: []
registra_lacuna: []
---

## Contexto e Alternativas Avaliadas

Resuma o problema/motivação e as opções consideradas.

## Decisão Tomada

### REG-01 — Diretriz Vinculante

Declare a regra escolhida e seus limites de aplicação.

## Consequências e Riscos Aceitos

Liste impactos operacionais e eventuais lacunas não bloqueantes aceitas.

> [!note]- Checklist de promoção (Etapa 7)
> - **Para `VIGENTE` / `ACEITA`:** exige simultaneamente `1..N` em `motivado_por` (`MOT`/`PRB`/`NEC`) **e** `1..N` em `fundamentado_por` (`EVI`/`JUS`/`ARQ`).
> - **Sucessão (`R11`):** `substitui` / `substituido_por` aceita apenas outra `DEC` (acíclico, máximo 1 sucessora).
```

---

<a id="assunto-ass-0327"></a>
##### 3. `TPL-ARQ.md` — Arquitetura (`ARQ`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "ARQ"
titulo: "Preencher titulo da especificacao arquitetural"
status: "RASCUNHO"
versao: "0.1.0"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/arquitetura"
aliases: []
cssclasses: []
produzido_por: []
fundamenta: []
especifica: []
determina: []
implementado_por: []
substitui: []
substituido_por: []
depende_de: []
registra_lacuna: []
---

## Escopo e Fronteiras

Defina componentes, responsabilidades e limites de isolamento.

### secao-01 — Contratos e Invariantes

Descreva contratos endereçáveis por âncora (`#secao-01`) para recuperação em nível `N1`.

> [!note]- Checklist de promoção (Etapa 7)
> - **Para `VIGENTE`:** exige `1..N` em `fundamenta`, `especifica` ou `determina`.
> - **Regra `EX-03` (multipredicado `ARQ → IMP`):** usar `especifica` e `determina` para a mesma `IMP` exige âncoras `#secao` distintas em ambas as listas.
```

---

<a id="assunto-ass-0328"></a>
##### 4. `TPL-CAC.md` — Critério de Aceitação (`CAC`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "CAC"
titulo: "Preencher condicao binaria de aceitacao"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/criterio-aceitacao"
aliases: []
cssclasses: []
especificado_por: []
verificado_por: []
validado_por: []
depende_de: []
registra_lacuna: []
---

## Condição Observável (Passa / Falha)

* **Dado:** estado inicial ou massa de dados.
* **Quando:** ação ou entrada executada.
* **Então:** resultado exato e verificável esperado.

> [!note]- Checklist de promoção (Etapa 7)
> - **Para `VIGENTE` / `PRONTO`:** exige `1..N` em `especificado_por` (`REQ` ou `ARQ`).
> - **Para `ACEITA`:** exige `1..N` em `verificado_por` (`VER`) ou `validado_por` (`VAL`).
```

---

<a id="assunto-ass-0329"></a>
##### 5. `TPL-ACA.md` — Ação / Ficha de Tarefa (`ACA`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "ACA"
titulo: "Preencher objetivo delimitado da acao ou tarefa"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/acao"
aliases: []
cssclasses: []
ator_id: "hum:davis"
originado_por: []
motivado_por: []
determinado_por: []
produz: []
expoe: []
depende_de: []
registra_lacuna: []
---

## Escopo da Execução

* **Natureza da tarefa:** `implementacao` | `correcao` | `revisao` | `arquitetura` | `auditoria`
* **Alvos permitidos:** listar `caminhos` e IDs no escopo desta tarefa.

## Procedimento / Entregáveis Esperados

Descreva a intervenção delimitada e quais artefatos (`IMP`, `EVI`, `CON` ou `ARQ`) devem ser produzidos.

> [!note]- Checklist de promoção (Etapa 7)
> - **Prefixo `ator_id`:** `hum:<id>`, `agt:<sessao>` ou `ver:<instancia>`.
> - **Para `VIGENTE` / `PRONTO`:** exige `1..N` em `originado_por` (`NEC`), `motivado_por` (`MOT`/`PRB`/`NEC`) ou `determinado_por` (`DEC`/`ARQ`). **Proibido (`EX-01`):** colocar `PRB` em `originado_por` (use `motivado_por`).
> - **Para `CONCLUIDO` / `ACEITA`:** exige `1..N` em `produz` ou `expoe` (`PRB`).
```

---

<a id="assunto-ass-0330"></a>
##### 6. `TPL-IMP.md` — Implementação (`IMP`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "IMP"
titulo: "Preencher resumo da alteracao tecnica materializada"
status: "RASCUNHO"
versao: "0.1.0"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/implementacao"
aliases: []
cssclasses: []
ator_id: "agt:executor-01"
produzido_por: []
implementa: []
especificado_por: []
determinado_por: []
verificado_por: []
substitui: []
substituido_por: []
depende_de: []
registra_lacuna: []
---

## Resumo da Alteração

* **Commit / Branch:** preencher referência no repositório.
* **Arquivos alterados:** refletir exatamente o escopo em `caminhos`.

## Notas Técnicas

Descreva decisões locais de implementação sem alterar contratos vigentes.

> [!note]- Checklist de promoção (Etapa 7)
> - **Para `VIGENTE` / `CONCLUIDO` / `EM_REVISAO`:** exige `produzido_por` (`1..1` de `ACA`) e `implementa` (`1..N` de `REQ`/`ARQ`/`DEC` — regra `EX-04`).
> - **Para `ACEITA`:** exige `1..N` em `verificado_por` (`VER` aprovada com `ator_id` distinto do executor — `D06`).
```

---

<a id="assunto-ass-0331"></a>
##### 7. `TPL-EVI.md` — Evidência (`EVI`)

<a id="assunto-ass-0332"></a>
**Assunto [evidencias/producao]: Reprodução e delimitação da prova**

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "EVI"
titulo: "Preencher descricao objetiva da evidencia capturada"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/evidencia"
aliases: []
cssclasses: []
produzido_por: []
comprova: []
expoe: []
fundamenta: []
depende_de: []
registra_lacuna: []
---

## Comando ou Procedimento Executado

```bash
# Inserir comando exato reproduzível (ou método de homologação)
```

#### Escopo Conferido

* **Commit / Manifesto:** preencher hash/ID do manifesto de contexto.
* **Artefato físico (`chmod 444`):** `/home/davis/controle/{sistema}/evidencias/...`

#### Resultado Observável

Registre código de saída (`exit_code`), contagens de teste ou veredicto factual.

> [!note]- Checklist de promoção para `VIGENTE` (`AUD-12`)
> - Adicionar as duas propriedades planas abaixo no YAML antes de alterar `status` para `VIGENTE`:
>   - `artefato_caminho: "2026/ACA-000-VER/EVI-000.log"` *(relativo, sem `/` inicial, sem `..`, sem symlink)*
>   - `artefato_sha256: "<64 hex minúsculos>"` *(proibido hash de 0 bytes)*
> - Preencher `produzido_por` (`1..1` de `ACA`) e `1..N` em `comprova` (`VER`/`VAL`), `expoe` (`PRB`) ou `fundamenta` (`DEC`/`CON`/`INT`).
```

---

<a id="assunto-ass-0334"></a>
### 8. `TPL-VER.md` — Verificação Independente (`VER`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "VER"
titulo: "Preencher escopo da verificacao independente"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/verificacao"
aliases: []
cssclasses: []
ator_id: "ver:ci-runner-01"
verifica: []
comprovado_por: []
expoe: []
depende_de: []
registra_lacuna: []
---

## Itens Conferidos

* **Conformidade técnica:** listar `IMP`, `REQ` e `CAC` avaliados.
* **Independência (`D06`):** confirmar que `ator_id` (`ver:...` ou `hum:...`) difere do `ator_id` da `IMP` e da `ACA` executora.

## Síntese do Resultado

Aponte desvios encontrados ou confirmação objetiva de aderência apoiada nas `EVI` listadas em `comprovado_por`.

> [!note]- Checklist de fechamento (`AUD-12` e `AUD-13`)
> - Antes de mudar `status` para `CONCLUIDO` / `EM_REVISAO`:
>   - Adicionar `veredito: "APROVADO"` ou `veredito: "REPROVADO"`.
>   - Preencher `verifica` (`1..N`) e `comprovado_por` (`1..N` de `EVI` vigente com `artefato_sha256` validado — `R15` / `T45`).
>   - Se `veredito: "REPROVADO"`, é obrigatório preencher `expoe` (`1..N` de `PRB`).
```

---

<a id="assunto-ass-0335"></a>
##### 9. `TPL-VAL.md` — Validação Humana (`VAL`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "VAL"
titulo: "Preencher escopo da validacao de merito e adequacao"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/validacao"
aliases: []
cssclasses: []
ator_id: "hum:davis"
valida: []
comprovado_por: []
depende_de: []
registra_lacuna: []
---

## Avaliação de Adequação ao Propósito

Avalie se o resultado atende efetivamente à necessidade (`NEC`), aos critérios de aceitação (`CAC`) e às decisões (`DEC`).

## Deliberação Humana

Justifique a decisão (`ACEITA` ou `DEVOLVIDA`) referenciando as evidências técnicas e de homologação em `comprovado_por`.

> [!note]- Checklist de fechamento (`AUD-12` e `AUD-13`)
> - `ator_id` deve obrigatoriamente iniciar com `hum:`.
> - Antes de mudar `status` para `CONCLUIDO` / `ACEITA` / `DEVOLVIDA`:
>   - Adicionar `veredito: "ACEITA"` ou `veredito: "DEVOLVIDA"`.
>   - Preencher `valida` (`1..N` de `NEC`/`CAC`/`DEC`) e `comprovado_por` (`1..N` de `EVI` vigente — `R15` / `T46`).
```

---

<a id="assunto-ass-0336"></a>
##### 10. `TPL-LAC.md` — Lacuna (`LAC`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "LAC"
titulo: "Preencher o que falta definir, decidir ou comprovar"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/lacuna"
aliases: []
cssclasses: []
bloqueante: true
lacuna_em: []
---

## Descrição da Lacuna

Explicite exatamente qual regra, definição, decisão ou evidência está ausente.

## Critério de Encerramento

Indique qual registro (`DEC`, `REQ`, `ARQ` ou `EVI`) precisa ser criado ou atualizado para sanar esta lacuna.

> [!note]- Checklist de governança (`AUD-11`)
> - **Para `VIGENTE`:** exige `1..N` em `lacuna_em` apontando para um dos 15 tipos normativos (proibido `LAC → LAC` e proibido adicionar `depende_de`, `contradiz` ou `registra_lacuna`).
> - **`bloqueante: true`:** trava portões `E1/E2` e impede promoção do registro afetado até o encerramento.
> - **`bloqueante: false`:** exige `DEC` registrando aceite formal do risco.
```

---

<a id="msg-u-0017"></a>
## MSG-U-0017 — Utilizador — source #33 — responde a MSG-IA-0016 — 2026-12-29T18:32

## #33 · Utilizador · 12/29/2026, 18:32

<a id="assunto-ass-0337"></a>
**Assunto [documentacao/modelos]: Segundo conjunto de modelos para Obsidian**

Crie os 6 arquivos de Modelo (Templates) restantes para o Obsidian no mesmo padrão Frontmatter YAML PT-BR plano compatível com o JSON Schema para os tipos NEC, PRB, MOT, JUS, CON e INT.

---

<a id="msg-ia-0017"></a>
## MSG-IA-0017 — IA (Gemini) — source #34 — responde a MSG-U-0017 — 2026-12-29T18:32

## #34 · Gemini · 12/29/2026, 18:32 · gemini-4-neon

<a id="assunto-ass-0338"></a>
**Assunto [documentacao/modelos]: Complemento dos dez modelos iniciais**

Estes 6 modelos completam o conjunto integral de **16 templates oficiais** (os 15 tipos normativos + `LAC`), mantendo exatamente as mesmas convenções do lote anterior: `status: "RASCUNHO"`, YAML plano em PT-BR (apenas `tags`, `aliases` e `cssclasses` em inglês), sem comentários no frontmatter e 100% aderentes ao JSON Schema Draft 2020-12.

---

<a id="assunto-ass-0339"></a>
##### 11. `TPL-NEC.md` — Necessidade (`NEC`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "NEC"
titulo: "Preencher demanda de valor ou capacidade desejada"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/necessidade"
aliases: []
cssclasses: []
origina: []
motiva: []
validado_por: []
depende_de: []
registra_lacuna: []
---

## Demanda e Valor Esperado

Descreva o que precisa ser alcançado e qual benefício operacional, de negócio ou de governança essa necessidade entrega (sem descrever ainda a solução técnica).

## Fronteira com Problema (`PRB`)

Confirme que esta nota representa uma capacidade desejada e não um defeito observado em algo já existente.

> [!note]- Checklist de promoção (Etapa 7)
> - **Nó raiz permitido:** não exige entradas na cadeia principal para passar a `VIGENTE`.
> - **Em `VIGENTE`:** recomenda-se `1..N` em `origina` (`REQ`/`ACA`) ou `motiva` (`DEC`/`ACA`); se ainda não tratada, vincular `LAC` em `registra_lacuna`.
> - **Regra `EX-03` (`NEC → ACA`):** `origina` (`T02`) e `motiva` (`T12`) são **mutuamente exclusivos** para a mesma instância de `ACA`.
> - **Para `CONCLUIDO` / `ACEITA`:** exige `1..N` em `validado_por` (`VAL` com decisão humana `hum:...`).
```

---

<a id="assunto-ass-0340"></a>
##### 12. `TPL-PRB.md` — Problema (`PRB`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "PRB"
titulo: "Preencher desvio, falha ou risco constatado"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/problema"
aliases: []
cssclasses: []
exposto_por: []
origina: []
motiva: []
depende_de: []
registra_lacuna: []
---

## Comportamento Observado vs. Esperado

* **Estado atual (desvio):** o que está falhando, quebrando ou divergindo.
* **Estado esperado:** qual contrato, requisito ou padrão foi violado.

## Impacto e Reprodutibilidade

Descreva o impacto operacional e referencie a evidência (`EVI`), ação (`ACA`) ou verificação reprovada (`VER`) que comprovou o problema.

> [!note]- Checklist de promoção (Etapa 7)
> - **Para `VIGENTE` / `CONCLUIDO` / `ACEITA`:** exige `1..N` em `exposto_por` (`EVI`, `ACA` ou `VER`). Em `RASCUNHO` sem comprovação, registrar `LAC`.
> - **Proibição explícita (`EX-01`):** `PRB → origina → ACA` é **PROIBIDO**. Use `origina` **apenas** para `REQ` (`T03`); para encaminhar `DEC` ou `ACA`, use `motiva` (`T09`/`T10`).
> - **Quando tratado:** vincular `1..N` em `origina` (`REQ`) ou `motiva` (`DEC`/`ACA`).
```

---

<a id="assunto-ass-0341"></a>
##### 13. `TPL-MOT.md` — Motivação (`MOT`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "MOT"
titulo: "Preencher fator catalisador ou contexto de impulso"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/motivacao"
aliases: []
cssclasses: []
motiva: []
depende_de: []
registra_lacuna: []
---

## Contexto e Gatilho

Explique *por que agir ou decidir agora* (restrição de prazo, custo, privacidade, risco externo ou oportunidade estratégica).

## Fronteira com Justificativa (`JUS`)

Limite esta nota ao impulso que abriu a pauta; a defesa técnica entre alternativas pertence a uma nota `JUS`.

> [!note]- Checklist de promoção (Etapa 7)
> - **Nó raiz contextual:** entrada `0..0` na cadeia principal.
> - **Para `VIGENTE`:** exige `1..N` em `motiva` apontando para `DEC` (`T07`) ou `ACA` (`T08`). Uma `MOT` sem saída é reprovada como órfã (`AUD-06`/`AUD-07`).
```

---

<a id="assunto-ass-0342"></a>
##### 14. `TPL-JUS.md` — Justificativa (`JUS`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "JUS"
titulo: "Preencher raciocinio tecnico ou analise de trade-offs"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/justificativa"
aliases: []
cssclasses: []
fundamenta: []
depende_de: []
registra_lacuna: []
---

## Alternativas e Trade-offs

Compare as opções avaliadas, critérios de descarte e por que o caminho defendido é tecnicamente ou normativamente superior.

## Base Racional

Explicite princípios, restrições e premissas que sustentam o argumento (fatos brutos observáveis devem ficar em `EVI`).

> [!note]- Checklist de promoção (Etapa 7)
> - **Nó raiz argumentativo:** entrada `0..0` na cadeia principal.
> - **Para `VIGENTE`:** exige `1..N` em `fundamenta` apontando para `DEC` (`T16`), `CON` (`T17`) ou `INT` (`T18`). Justificativa solta sem alvo é rejeitada no `AUD-06`.
```

---

<a id="assunto-ass-0343"></a>
##### 15. `TPL-CON.md` — Conclusão (`CON`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "CON"
titulo: "Preencher sintese fechada ou veredicto analitico"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/conclusao"
aliases: []
cssclasses: []
fundamentado_por: []
produzido_por: []
depende_de: []
registra_lacuna: []
---

## Síntese Analítica Fechada

Apresente o diagnóstico consolidado ou veredicto objetivo derivado das evidências, justificativas ou especificações arquiteturais.

## Limites da Conclusão

Indique o escopo exato em que a conclusão é válida e eventuais lacunas (`LAC`) ainda abertas.

> [!note]- Checklist de promoção (Etapa 7)
> - **Nó folha analítico:** saída `0..0` na cadeia principal (uma `CON` descreve achados, não cria obrigação vinculante — para isso, abra uma `DEC`).
> - **Para `VIGENTE` / `CONCLUIDO` / `ACEITA`:** exige `1..N` em `fundamentado_por` (`EVI`, `JUS` ou `ARQ`).
> - **Cardinalidade de `produzido_por`:** `0..1` (`ACA` que gerou o parecer/análise, máximo 1 item).
```

---

<a id="assunto-ass-0344"></a>
##### 16. `TPL-INT.md` — Interpretação (`INT`)

```markdown
---
esquema_versao: "1.0"
sistema: "CMS"
id: "{{title}}"
tipo: "INT"
titulo: "Preencher leitura semantica ou hipotese explicativa"
status: "RASCUNHO"
responsavel: "hum:davis"
criado_em: {{date:YYYY-MM-DD}}
atualizado_em: {{date:YYYY-MM-DDTHH:mm:ss}}
escopo_universal: false
caminhos: []
tags:
  - "docs/interpretacao"
aliases: []
cssclasses: []
fundamentado_por: []
depende_de: []
registra_lacuna: []
---

## Objeto Interpretado

Indique qual texto, sigla, norma externa ou conjunto de dados apresentou margem de entendimento.

## Leitura Atribuída e Grau de Confiança

Registre a interpretação adotada provisoriamente e o que precisa ser confirmado para ratificá-la em uma `DEC` ou glossário oficial.

> [!note]- Checklist de promoção (Etapa 7)
> - **Nó folha interpretativo:** saída `0..0` na cadeia principal — regra proposital para impedir que interpretações não ratificadas determinem `REQ`, `ACA` ou `IMP`.
> - **Para `VIGENTE`:** exige `1..N` em `fundamentado_por` (`EVI`, `JUS` ou `ARQ`).
> - Se a ambiguidade bloquear uma entrega, vincule uma `LAC` em `registra_lacuna`.
```

---

<a id="assunto-ass-0345"></a>
**Assunto [obsidian/tipos-propriedades]: Alegação de compatibilidade integral dos modelos**

Com os 16 modelos (`TPL-REQ` a `TPL-INT` + `TPL-LAC`), toda a ontologia do cofre está coberta no Obsidian com **zero risco de colisão de tipos** no painel de Propriedades e validação direta no `AUD-01`.

---

<a id="msg-u-0018"></a>
## MSG-U-0018 — Utilizador — source #35 — responde a MSG-IA-0017 — 2026-12-29T18:33

## #35 · Utilizador · 12/29/2026, 18:33

<a id="assunto-ass-0346"></a>
**Assunto [obsidian/integracao]: Configuração do cofre para os dezesseis tipos**

Elabore um guia prático de configuração do Obsidian no cofre /home/davis/davis/projetos/{sistema} cobrindo estrutura de pastas para os 16 tipos, configuração do plugin Modelos, auditoria prévia na Visão de Propriedades para evitar colisão de tipos e convenção de nomenclatura de arquivos.

---

<a id="msg-ia-0018"></a>
## MSG-IA-0018 — IA (Gemini) — source #36 — responde a MSG-U-0018 — 2026-12-29T18:33

## #36 · Gemini · 12/29/2026, 18:33 · gemini-4-neon

<a id="assunto-ass-0347"></a>
**Assunto [obsidian/integracao]: Integração entre autoria e controle do projeto**

A configuração do projeto no cofre `/home/davis/davis/projetos/{sistema}` precisa equilibrar dois requisitos simultâneos: **autoria fluida no Obsidian** (`ADR-DEV-011`) e **leitura determinística pelo Indexador SQLite** (`D02`, `D08`), sem contaminar nem sofrer colisão com notas pessoais e outros projetos do mesmo cofre `/home/davis/davis`.

---

<a id="assunto-ass-0348"></a>
#### 1. Estrutura de Pastas para os 16 Tipos

Organize a pasta do projeto com **subpastas dedicadas por bloco do dicionário semântico**, mantendo profundidade uniforme, leitura imediata no explorador do Obsidian e isolamento físico para registros substituídos (`R11`).

```text
/home/davis/davis/
├── .obsidian/
│   └── types.json                  # Registro global de tipos de propriedade do cofre
├── _modelos/
│   └── arq-cms/                    # 16 arquivos TPL-*.md (fora do escopo do Indexador)
│       ├── TPL-NEC.md
│       ├── ...
│       └── TPL-LAC.md
└── projetos/
    └── {sistema}/                  # Raiz varrida pelo Indexador SQLite (ex.: CMS)
        ├── 01-origem/
        │   ├── necessidades/       # NEC
        │   ├── problemas/          # PRB
        │   └── motivacoes/         # MOT
        ├── 02-fundamentacao/
        │   ├── evidencias/         # EVI (notas .md; arquivos brutos ficam em /controle)
        │   ├── justificativas/     # JUS
        │   ├── conclusoes/         # CON
        │   └── interpretacoes/     # INT
        ├── 03-especificacao/
        │   ├── requisitos/         # REQ
        │   ├── decisoes/           # DEC
        │   ├── arquitetura/        # ARQ
        │   └── criterios-aceite/   # CAC
        ├── 04-execucao/
        │   ├── acoes/              # ACA
        │   ├── implementacoes/     # IMP
        │   ├── verificacoes/       # VER
        │   └── validacoes/         # VAL
        ├── 05-governanca/
        │   └── lacunas/            # LAC
        └── _arquivo/               # Notas com status: "SUBSTITUIDO" (histórico R11)
            ├── decisoes/
            ├── arquitetura/
            └── implementacoes/
```

<a id="assunto-ass-0349"></a>
##### Regras Operacionais da Estrutura

<a id="assunto-ass-0350"></a>
**Assunto [evidencias/armazenamento]: Exclusão de arquivos brutos do cofre**

* **Separação entre cofre e Área de Controle:** artefatos físicos de `EVI` (`.log`, `.diff`, relatórios de CI em `chmod 444`) **nunca** entram em `/home/davis/davis/projetos/{sistema}/02-fundamentacao/evidencias/`; ficam exclusivamente em `/home/davis/controle/{sistema}/evidencias/{ANO}/{ACA-ID}/`.

<a id="assunto-ass-0351"></a>
**Assunto [grafo/sucessao]: Arquivamento das versões substituídas**

* **Pasta `_arquivo/` e vigência (`R11`):** quando uma `DEC`, `ARQ` ou `IMP` passa para `status: "SUBSTITUIDO"`, mova o arquivo `.md` para a subpasta correspondente em `_arquivo/`. O Indexador SQLite continua lendo `_arquivo/` para validar `AUD-02` (integridade referencial) e `AUD-09` (cadeia `substitui`), enquanto o Seletor a exclui automaticamente fora dos perfis *Arquitetura* e *Auditoria*.

<a id="assunto-ass-0352"></a>
**Assunto [obsidian/plugin-modelos]: Isolamento dos modelos da área indexada**

* **Modelos fora de `projetos/{sistema}/`:** manter os 16 `TPL-*.md` em `/home/davis/davis/_modelos/arq-cms/` impede que o Indexador tente validar os placeholders `{{title}}` e `{{date:...}}` como notas reais do projeto.

<a id="assunto-ass-0353"></a>
**Assunto [isolamento/restricao-acesso-arquivos]: Restrição de links simbólicos na árvore do projeto**

* **Proibição de links simbólicos:** nenhum diretório ou arquivo dentro de `/home/davis/davis/projetos/{sistema}/` pode ser symlink (`D05` e trava de segurança do Indexador).

---

<a id="assunto-ass-0354"></a>
#### 2. Auditoria Prévia na Visão de Propriedades (Colisão de Tipos)

No Obsidian, **o tipo de uma propriedade é global para todo o cofre `/home/davis/davis`** e fica persistido em `.obsidian/types.json`. Se qualquer nota pessoal antiga já tiver gravado `versao` como *Número* ou `status` como *Lista*, todas as notas do projeto sofrerão conflito de tipo na interface.

Execute esta auditoria **antes** de criar a primeira nota do projeto:

1. **Ative o plugin nativo:** em `Configurações` → `Plugins nativos`, ative **Visão de propriedades**.
2. **Inspecione o painel "Todas as propriedades":** abra a barra lateral direita e liste todas as propriedades já existentes no cofre.
3. **Confronte diretamente `.obsidian/types.json` no terminal:** em vez de conferir manualmente uma a uma, filtre o arquivo global do cofre contra as 51 chaves do esquema:

```bash
cat /home/davis/davis/.obsidian/types.json
```

<a id="assunto-ass-0355"></a>
##### Mapa Esperado no `.obsidian/types.json` (51 Chaves Canônicas)

| Tipo no Obsidian (`types.json`) | Chaves do padrão PT-BR plano |
| :--- | :--- |
| **Texto** (`"text"`) | `esquema_versao`, `sistema`, `id`, `tipo`, `titulo`, `status`, `versao`, `responsavel`, `ator_id`, `veredito`, `artefato_caminho`, `artefato_sha256` |
| **Data** (`"date"`) | `criado_em` |
| **Data & hora** (`"datetime"`) | `atualizado_em` |
| **Caixa de seleção** (`"checkbox"`) | `escopo_universal`, `bloqueante` |
| **Etiquetas** (`"tags"`) | `tags` |
| **Aliases** (`"aliases"`) | `aliases` |
| **Lista** (`"multitext"`) | `cssclasses`, `caminhos`, `contradicao_resolvida` e **todas as 30 chaves diretas/inversas de `R01`–`R15`** (`origina`, `originado_por`, `expoe`, `exposto_por`, `motiva`, `motivado_por`, `fundamenta`, `fundamentado_por`, `especifica`, `especificado_por`, `determina`, `determinado_por`, `implementa`, `implementado_por`, `verifica`, `verificado_por`, `valida`, `validado_por`, `produz`, `produzido_por`, `substitui`, `substituido_por`, `depende_de`, `condiciona`, `contradiz`, `contradito_por`, `registra_lacuna`, `lacuna_em`, `comprovado_por`, `comprova`) |

<a id="assunto-ass-0356"></a>
##### Pontos de Maior Risco e Como Resolver Colisões

* **Chaves com maior chance de já existirem em notas pessoais:** `tipo`, `status`, `titulo`, `versao`, `responsavel`, `id` e `sistema`.
* **Atenção especial a `versao`:** o Obsidian tende a inferir `"1.0"` como **Número** se não houver aspas. No padrão oficial, `versao` é **Texto** (`"0.1.0"`, `"1.0.0"`). Confirme que ela aparece como `"text"` em `types.json`.
* **Se houver colisão com notas pessoais:**
  * **Caso A (chave usada só em notas pessoais com tipo incompatível):** abra o painel *Todas as propriedades*, clique com o botão direito na propriedade conflitante e use **Renomear** (ex.: renomear `versao` pessoal para `edicao_pessoal` ou `status` pessoal para `situacao_pessoal`). O Obsidian atualiza em lote todas as notas pessoais afetadas.
  * **Caso B (chave existente com tipo compatível, ex.: `titulo` já é `text`):** nenhuma ação necessária — a chave já está pronta para reuso.
  * **Nunca altere** o nome de uma chave normativa no projeto para driblar uma nota pessoal sem atualizar simultaneamente o JSON Schema, os 16 templates e o Indexador SQLite.

---

<a id="assunto-ass-0357"></a>
#### 3. Configuração do Plugin Nativo "Modelos" (Templates)

O plugin nativo **Modelos** do Obsidian aceita **apenas uma pasta raiz de modelos por cofre**. Por isso, o uso de subpasta (`_modelos/arq-cms/`) convive sem conflito com eventuais modelos pessoais já presentes em `/home/davis/davis`.

<a id="assunto-ass-0358"></a>
##### 3.1 Parâmetros do Plugin

Acesse `Configurações` → `Plugins nativos` → ative **Modelos** → clique no ícone de engrenagem e configure:

| Parâmetro | Valor exato | Motivo |
| :--- | :--- | :--- |
| **Localização da pasta de modelos** | `_modelos` *(ou `_modelos/arq-cms` se o cofre não tiver outros modelos)* | Permite listar os 16 `TPL-*.md` sem poluir `projetos/{sistema}` |
| **Formato de data** | `YYYY-MM-DD` | Compatível com `criado_em` (tipo Data e regex `^\d{4}-\d{2}-\d{2}$`) |
| **Formato de hora** | `HH:mm:ss` | Alinhado a `atualizado_em` (`{{date:YYYY-MM-DDTHH:mm:ss}}`) |

* **Atalho recomendado:** em `Configurações` → `Teclas de atalho`, pesquise por **`Modelos: Inserir modelo`** e atribua um atalho rápido (ex.: `Alt+T`).
* **Múltiplos sistemas no mesmo cofre:** se futuramente gerenciar mais de um sistema em `projetos/{sistema}`, mantenha `sistema: "CMS"` nos modelos padrão ou crie subpastas por sistema dentro de `_modelos/arq-cms/` (ex.: `_modelos/arq-cms/CMS/`, `_modelos/arq-cms/OUTRO/`).

<a id="assunto-ass-0359"></a>
##### 3.2 Ajustes Complementares do Obsidian para Proteger o YAML

Em `Configurações` → `Editor` e `Arquivos e links`:

* **`Propriedades no documento`:** deixe em **Visível** para edição guiada sem risco de digitar YAML inválido; use o comando *Alternar modo de origem* apenas para inspeção pontual.
* **`Local padrão para novas notas`:** configure como **Mesma pasta do arquivo atual** — ao trabalhar em `03-especificacao/requisitos/`, novas notas já nascem na pasta correta.
* **`Formato de link` / `Usar [[Wikilinks]]`:** livre para navegação humana no corpo da nota, lembrando que o Seletor ignora wikilinks do corpo e lê exclusivamente as chaves planas do frontmatter (`"CMS:REQ-022"`).

<a id="assunto-ass-0360"></a>
**Assunto [documentacao/metadados]: Atualização de datas após a criação**

* **Atualização de `atualizado_em`:** o plugin nativo **Modelos** só preenche `{{date:...}}` no momento da inserção. Ao editar uma nota existente antes de rodar `E1`/`E2`, atualize `atualizado_em` no painel de Propriedades (ou deixe um script auxiliar de pré-auditoria na Área de Controle sinalizar notas modificadas cuja data ficou para trás).

---

<a id="assunto-ass-0361"></a>
#### 4. Convenção de Nomenclatura de Arquivos e Identificadores

A convenção foi desenhada para que o nome do arquivo no disco **seja idêntico ao campo `id`**, permitindo que `id: "{{title}}"` nos 16 templates produza uma nota válida no primeiro segundo.

<a id="assunto-ass-0362"></a>
##### 4.1 Padrão de Nomes por Tipo

Todos os nomes seguem a expressão regular do JSON Schema (`^[A-Z]+-[0-9A-Z-]+$` + extensão `.md`):

| Grupo / Tipo | Padrão do arquivo | Exemplos válidos |
| :--- | :--- | :--- |
| **Geral** (`NEC`, `PRB`, `MOT`, `JUS`, `CON`, `INT`, `REQ`, `DEC`, `IMP`, `VER`, `VAL`, `LAC`) | `{TIPO}-{NNN}.md` | `NEC-001.md`, `REQ-022.md`, `DEC-014.md`, `LAC-004.md` |
| **Arquitetura (`ARQ`)** | `ARQ-{NNN}.md` ou `ARQ-{NNN}-V{N}.md` | `ARQ-000.md`, `ARQ-000-V2.md` |
| **Critério de Aceitação (`CAC`)** | `CAC-{REQ}-{NN}.md` ou `CAC-{NNN}.md` | `CAC-022-01.md`, `CAC-022-02.md` |
| **Ação (`ACA`)** | `ACA-{NNN}.md` *(execução)* / `ACA-{NNN}-VER.md` *(verificação `D06`)* | `ACA-007.md`, `ACA-007-VER.md` |
| **Evidência (`EVI`)** | `EVI-{NNN}.md` *(espelha `{EVI-NNN}.{ext}` em `/controle`)* | `EVI-022.md` ↔ `2026/ACA-007-VER/EVI-022.log` |

<a id="assunto-ass-0363"></a>
##### 4.2 Regras Estritas de Nomenclatura e Sucessão

1. **Zero espaços, minúsculas ou acentos no nome do arquivo:** nunca crie `REQ-022 Busca Exata.md` ou `req-022.md`. Coloque o nome descritivo em `titulo:` e repita termos fáceis de lembrar em `aliases:` — assim o **Seletor Rápido (`Ctrl+O`)** do Obsidian encontra `REQ-022.md` quando você digitar *"Busca por identificador exato"*, mantendo `id` 100% canônico.
2. **Padronização com 3 dígitos (`001` a `999`):** garante ordenação lexicográfica estável no explorador do Obsidian e nas consultas SQLite (`ORDER BY node_key`).

<a id="assunto-ass-0364"></a>
**Assunto [grafo/sucessao]: Identificadores independentes para sucessores**

3. **Unicidade de `id` na sucessão (`R11` — `substitui`):** como `nodes` exige `UNIQUE(system, id)` incluindo `_arquivo/`, uma nova versão **nunca reutiliza o nome de arquivo da nota substituída**:
   * Para `DEC` e `IMP`: abra novo número sequencial (`DEC-015.md` com `substitui: ["CMS:DEC-014"]`), altere `DEC-014.md` para `status: "SUBSTITUIDO"` com `substituido_por: ["CMS:DEC-015"]` e mova `DEC-014.md` para `_arquivo/decisoes/`.
   * Para `ARQ` quando quiser manter o número de família: adote sufixo de versão no ID (`ARQ-000-V1.md` arquivada e `ARQ-000-V2.md` vigente).

<a id="assunto-ass-0365"></a>
**Assunto [documentacao/ancoras]: Referências estáveis a seções contratuais**

4. **Âncoras de seção (`#secao`) para recuperação `N1`:** use identificadores curtos e estáveis nos cabeçalhos internos que serão referenciados em `depende_de`, `especifica` ou `determina` (ex.: `### RN-01`, `### CA-01`, `### REG-01`, `### secao-03`), sem acentos nem pontuação que mude o slug entre parsers.

<a id="assunto-ass-0366"></a>
**Assunto [documentacao/leitura-yaml]: Codificação dos arquivos do cofre**

5. **Codificação de arquivo (ambiente Linux/WSL):** salve sempre em **UTF-8 sem BOM** com quebras de linha **LF** (padrão nativo do Obsidian no Linux).

---

<a id="assunto-ass-0367"></a>
#### 5. Teste de Validação da Configuração (Smoke Test em 4 Passos)

Após criar as pastas, salvar os 16 modelos em `/home/davis/davis/_modelos/arq-cms/` e concluir a auditoria de `types.json`:

1. Na pasta `projetos/{sistema}/03-especificacao/requisitos/`, crie uma nota de teste chamada **`REQ-999`**.
2. Pressione o atalho do plugin **Modelos** (`Alt+T`) e selecione **`TPL-REQ`**.
3. Verifique no painel **Propriedades** se:
   * `id` foi preenchido automaticamente como `REQ-999`;
   * `criado_em` exibiu ícone de calendário (`Data`) e `atualizado_em` exibiu ícone de relógio (`Data & hora`);
   * `escopo_universal` apareceu como caixa de seleção desmarcada;
   * `caminhos`, `tags`, `aliases`, `cssclasses` e os predicados apareceram como campos de lista, **sem nenhum ícone de aviso de incompatibilidade de tipo**.
4. Apague `REQ-999.md` (ou converta-a na primeira nota real) e confirme no terminal que `.obsidian/types.json` registrou exatamente os tipos esperados da Seção 2.

---
