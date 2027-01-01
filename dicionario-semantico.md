# Dicionário Semântico

Este dicionário normativo consolida o diagrama Mermaid e o parecer técnico da guia ativa com os contratos do **ARQ-CMS-000** (Proposta `0.1.0`, especialmente **D02**, **D04**, **D06** e **D08**).

Conforme ressalvado na seção `4.4` do parecer, as expansões das siglas partem da interpretação adotada na análise e devem ser ratificadas no glossário oficial do projeto.

---

## 1. Dicionário dos 15 Tipos de Registro

Cada registro é identificado pela chave única `system + id` (ARQ-CMS-000, parte 03) e classificado em um único tipo normativo.

### Bloco A — Origem, Demanda e Contexto

**`NEC` — Necessidade**

* **Definição normativa:** demanda legítima de negócio, operação ou governança que expressa *o que precisa ser alcançado* ou qual valor deve existir.
* **Inclui / Exclui:** inclui objetivos e demandas de interesse do responsável; exclui defeitos observados (`PRB`), soluções técnicas (`ARQ`) e especificações testáveis (`REQ`).
* **Papel no grafo:** ponto de entrada da cadeia (`origina` `REQ` e `ACA`; `motiva` `DEC` e `ACA`) e referência final de validação (`validado_por` `VAL`).

**`PRB` — Problema**

* **Definição normativa:** desvio, falha, risco, gargalo ou incoerência constatada entre o estado atual e o estado esperado.
* **Inclui / Exclui:** inclui defeitos de código, lacunas operacionais e falhas expostas em auditoria; exclui desejos futuros sem falha prévia (`NEC`) e argumentos opinativos (`JUS`).
* **Papel no grafo:** surge de `EVI`, `ACA` ou `VER` (`exposto_por`); `origina` `REQ` e `motiva` `DEC` e `ACA`. **Regra restritiva do diagrama:** `PRB` não `origina` `ACA` diretamente (pode apenas motivá-la).

**`MOT` — Motivação**

* **Definição normativa:** fator de impulso, contexto estratégico, restrição externa ou razão catalisadora que explica *por que agir ou decidir agora*.
* **Inclui / Exclui:** inclui pressões de prazo, custo, privacidade ou oportunidade; exclui a demonstração técnica da escolha (`JUS`) e os fatos empíricos (`EVI`).
* **Papel no grafo:** exclusivamente gatilho deliberativo ou operacional (`motiva` `DEC` e `ACA`).

---

### Bloco B — Fundamentação e Conhecimento Derivado

**`EVI` — Evidência**

* **Definição normativa:** dado, artefato, log, medição, saída de comando ou registro observável e verificável de um fato ocorrido.
* **Inclui / Exclui:** inclui relatórios do verificador independente, diffs, saídas de teste e hashes SHA-256 (ARQ-CMS-000, parte 09); exclui relatos não comprovados de agentes e argumentos interpretativos (`JUS`, `INT`).
* **Papel no grafo:** `produzido_por` `ACA`; `expoe` `PRB`; `fundamenta` `DEC`, `CON` e `INT`. *(Lacuna crítica pendente: no diagrama atual não há aresta direta ligando `VER` ou `VAL` a `EVI`.)*


**`JUS` — Justificativa**

* **Definição normativa:** encadeamento racional que explica *por que uma escolha, conclusão ou leitura é defensável* diante de alternativas e restrições.
* **Inclui / Exclui:** inclui análise de trade-offs, critérios de descarte de alternativas e raciocínio normativo; exclui dados brutos (`EVI`) e o impulso inicial (`MOT`).
* **Papel no grafo:** atua unicamente como base argumentativa (`fundamenta` `DEC`, `CON` e `INT`).

**`CON` — Conclusão**

* **Definição normativa:** síntese fechada e objetiva derivada de evidências, justificativas ou arquitetura, com valor de parecer ou fechamento analítico.
* **Inclui / Exclui:** inclui diagnósticos fechados, resultados de pareceres técnicos e veredictos analíticos; exclui decisões vinculantes (`DEC`) e leituras ainda subjetivas (`INT`).
* **Papel no grafo:** `fundamentado_por` `EVI`, `JUS` ou `ARQ`; `produzido_por` `ACA`.

**`INT` — Interpretação**

* **Definição normativa:** leitura semântica atribuída a um texto, norma, dado ou resultado quando há margem de entendimento ou necessidade de tradução conceitual.
* **Inclui / Exclui:** inclui leituras provisórias de siglas, inferências sobre documentos externos e hipóteses explicativas; exclui fatos empíricos (`EVI`) e fechamentos homologados (`CON`).
* **Papel no grafo:** `fundamentado_por` `EVI`, `JUS` ou `ARQ`. Não possui saídas diretas na cadeia principal (evitando que interpretações não ratificadas determinem implementações).

---

### Bloco C — Especificação, Decisão e Estrutura

**`REQ` — Requisito**

* **Definição normativa:** especificação verificável de um comportamento, restrição ou propriedade que o sistema ou processo deve satisfazer.
* **Inclui / Exclui:** corresponde às notas `type: requisito` (ex.: `REQ-022` no ARQ-CMS-000, parte 03); exclui a necessidade bruta (`NEC`) e a lista de passos de execução (`ACA`).
* **Papel no grafo:** `originado_por` `NEC` ou `PRB`; `determinado_por` `DEC` ou `ARQ`; `especifica` `CAC` e `IMP`; `implementado_por` `IMP`; `verificado_por` `VER`.

**`DEC` — Decisão**

* **Definição normativa:** deliberação formal e vinculante tomada por autoridade competente entre alternativas possíveis, com impacto normativo no projeto.
* **Inclui / Exclui:** corresponde a ADRs e decisões arquiteturais (ex.: `ADR-014` e `D01`–`D08` no ARQ-CMS-000); exclui conclusões meramente descritivas (`CON`) e propostas ainda não deliberadas.
* **Papel no grafo:** `motivado_por` `MOT`, `PRB`, `NEC`; `fundamentado_por` `EVI`, `JUS`, `ARQ`; `determina` `IMP`, `ACA`, `REQ`; `implementado_por` `IMP`; `validado_por` `VAL`; versionável via `substitui`.

**`ARQ` — Arquitetura**

* **Definição normativa:** definição estrutural de componentes, fronteiras, fluxos, contratos e invariantes do sistema ou ambiente.
* **Inclui / Exclui:** inclui modelos estruturais como o `ARQ-CMS-000` (separação cofre/código/controle/execução, níveis `N0/N1/N2`); exclui mudanças pontuais de código (`IMP`) e decisões isoladas sem modelo estrutural (`DEC`).
* **Papel no grafo:** `produzido_por` `ACA`; `fundamenta` `DEC`, `CON`, `INT`; `especifica` `CAC`, `IMP`; `determina` `IMP`, `ACA`, `REQ`; `implementado_por` `IMP`; versionável via `substitui`.

**`CAC` — Critério de Aceitação**

* **Definição normativa:** condição concreta, observável e binária (passa/falha) que define quando um requisito ou especificação arquitetural foi atendido.
* **Inclui / Exclui:** corresponde às seções `CA-NN` no ARQ-CMS-000 (ex.: `REQ-022#CA-01`, parte 03); exclui a regra geral (`REQ`) e a execução do teste em si (`VER`).
* **Papel no grafo:** `especificado_por` `REQ` ou `ARQ`; `verificado_por` `VER`; `validado_por` `VAL`.

---

### Bloco D — Execução, Entrega e Garantia

**`ACA` — Ação**

* **Definição normativa:** atividade, procedimento operacional, tarefa delimitada ou intervenção executada por humano ou agente para produzir um resultado.
* **Inclui / Exclui:** corresponde à ficha de tarefa (ex.: `TAR-007`, parte 04 do ARQ-CMS-000), auditorias e análises executadas; exclui o artefato final materializado (`IMP`, `EVI`, `CON`, `ARQ`).
* **Papel no grafo:** `originado_por` `NEC`; `motivado_por` `MOT`, `PRB`, `NEC`; `determinado_por` `DEC`, `ARQ`; `expoe` `PRB`; `produz` `IMP`, `EVI`, `CON`, `ARQ`.

**`IMP` — Implementação**

* **Definição normativa:** artefato técnico, alteração de código, configuração ou componente materializado que concretiza requisitos, arquitetura ou decisões.
* **Inclui / Exclui:** inclui commits, patches admitidos e configurações efetivas no repositório; exclui o ato de executar a tarefa (`ACA`) e a especificação documental (`REQ`, `ARQ`).
* **Papel no grafo:** `produzido_por` `ACA`; `especificado_por` `REQ`, `ARQ`; `determinado_por` `DEC`, `ARQ`; `implementa` `REQ`, `ARQ`, `DEC`; `verificado_por` `VER`; versionável via `substitui`.

**`VER` — Verificação**

* **Definição normativa:** checagem objetiva e preferencialmente independente (ARQ-CMS-000, **D06** e parte 09) que confere se o produto foi construído *em conformidade com a especificação*.
* **Inclui / Exclui:** inclui execução de testes automatizados protegidos, conferência de escopo/hash e auditorias da Etapa 7; exclui juízo de valor sobre atendimento à necessidade original (`VAL`).
* **Papel no grafo:** `verifica` `IMP`, `REQ`, `CAC`; `expoe` `PRB`.

**`VAL` — Validação**

* **Definição normativa:** avaliação de mérito e suficiência que confirma se o resultado atende efetivamente à necessidade, aos critérios de aceite e às decisões pretendidas (*construiu-se o produto certo*).
* **Inclui / Exclui:** inclui decisão humana identificada (`ACEITA` ou `DEVOLVIDA`, ARQ-CMS-000, parte 09) e ensaios de validação comparativa (parte 12); exclui conferência meramente mecânica de conformidade (`VER`).
* **Papel no grafo:** `valida` `NEC`, `CAC`, `DEC`.

---

### Entidade Transversal de Governança (fora dos 15 da cadeia principal)

**`LAC` (`LAC-NNN`) — Lacuna**

* **Definição normativa:** registro formal de ausência de regra, critério, aprovação, evidência ou definição que impede ou limita a completude do conhecimento ou a passagem de etapa.
* **Aderência ao ARQ-CMS-000:** materializa pendências e impedimentos previstos nas etapas `E1/E2` (parte 05) e no estado `PENDENTE` (parte 09). Conectada a qualquer registro via `R14`.

---

## 2. Dicionário dos 14 Pares de Relacionamentos Recíprocos

Todos os 14 pares obedecem à regra formal de reciprocidade da Etapa 7:

$$(A, r, B) \iff (B, r^{-1}, A)$$

em que o vínculo só é válido quando o par exato `(Origem, Predicado, Destino)` admite a tipagem normativa e o inverso $r^{-1}$ corresponde exatamente a $r$.

### Cadeia Lógica Principal (R01 a R10 — 44 combinações diretas / 88 com inversos)

**R01 — `origina` / `originado_por`**

* **Combinações (3):** `NEC → REQ`, `NEC → ACA`, `PRB → REQ`. *(Exceção explícita: proibido `PRB → origina → ACA`.)*
* **Semântica:** cria a razão constitutiva de existência do destino; sem a origem, o registro de destino não deveria ter nascido.

**R02 — `expoe` / `exposto_por`**

* **Combinações (3):** `EVI → PRB`, `ACA → PRB`, `VER → PRB`.
* **Semântica:** torna visível, revela ou comprova a existência de um problema até então oculto ou não formalizado.

**R03 — `motiva` / `motivado_por`**

* **Combinações (6):** `MOT | PRB | NEC → DEC | ACA`.
* **Semântica:** fornece o impulso, a urgência ou o motivo contextual que desencadeia uma decisão ou ação, sem necessariamente definir sua estrutura formal.

**R04 — `fundamenta` / `fundamentado_por`**

* **Combinações (9):** `EVI | JUS | ARQ → DEC | CON | INT`.
* **Semântica:** fornece lastro probatório, racional ou estrutural que sustenta a validade de uma decisão, conclusão ou interpretação.

**R05 — `especifica` / `especificado_por`**

* **Combinações (4):** `REQ | ARQ → CAC | IMP`.
* **Semântica:** detalha propriedades, comportamentos esperados, contratos ou condições mensuráveis que o destino deve satisfazer.

**R06 — `determina` / `determinado_por`**

* **Combinações (6):** `DEC | ARQ → IMP | ACA | REQ`.
* **Semântica:** impõe diretriz, restrição ou obrigação vinculante que o destino é obrigado a cumprir.

**R07 — `implementa` / `implementado_por`**

* **Combinações (3):** `IMP → REQ | ARQ | DEC`.
* **Semântica:** concretiza tecnicamente no artefato final aquilo que foi especificado ou decidido.

**R08 — `verifica` / `verificado_por`**

* **Combinações (3):** `VER → IMP | REQ | CAC`.
* **Semântica:** submete o destino a checagem objetiva (teste, inspeção, auditoria) para confirmar aderência técnica à especificação.

**R09 — `valida` / `validado_por`**

* **Combinações (3):** `VAL → NEC | CAC | DEC`.
* **Semântica:** confirma por juízo de aceite ou ensaio de adequação se o destino foi efetivamente atendido quanto ao propósito e valor.

**R10 — `produz` / `produzido_por`**

* **Combinações (4):** `ACA → IMP | EVI | CON | ARQ`.
* **Semântica:** registra a relação causal de geração entre uma atividade executada e o artefato concreto por ela criado.

---

### Vínculos Transversais e Governança (R11 a R14)

**R11 — `substitui` / `substituido_por`**

* **Tipagem:** `DEC | IMP | ARQ` (versão nova) `→` Versão histórica anterior do mesmo tipo.
* **Semântica:** estabelece sucessão temporal de versões, retirando vigência da versão anterior sem apagar o histórico (alinhado ao arquivamento de versões fora da pasta corrente no ARQ-CMS-000, parte 03, e controle `AUD-09`).

**R12 — `depende_de` / `condiciona`**

* **Tipagem:** `Registro A → Registro B` (dependência técnica ou lógica não linear).
* **Semântica:** declara que `A` não pode ser interpretado, selecionado ou executado corretamente sem `B`. É o equivalente semântico do campo `requires` no ARQ-CMS-000 (partes 03 e 05), devendo ser acíclico no grafo de dependências (`AUD-08`).

**R13 — `contradiz` / `contradito_por`**

* **Tipagem:** `Fonte A → Fonte B` (ex.: `NB-AUTODEV → NB-ARQ`).
* **Semântica:** explicita conflito material ou incompatibilidade normativa entre dois registros ou fontes. No ARQ-CMS-000 (partes 05 e 09), conflito material aberto impede a passagem de `E1/E2` e leva a entrega ao estado `BLOQUEADA` até decisão humana (`AUD-10`).

**R14 — `registra_lacuna` / `lacuna_em`**

* **Tipagem:** `Qualquer registro → LAC-NNN`.
* **Semântica:** vincula explicitamente uma ausência de informação, regra ou comprovação ao registro afetado, evitando suposições silenciosas por agentes.

---

## 3. Fronteiras Normativas entre Conceitos Sobrepostos

Para eliminar decisões interpretativas por humanos e agentes (**D02** e **D04**), aplique o teste de decisão rápida em cada par crítico identificado nas seções `4.1` e `4.4` do parecer:

### 1. `NEC` (Necessidade) vs. `PRB` (Problema)

* **Fronteira:** `NEC` olha para o *valor ou capacidade desejada*; `PRB` olha para a *falha ou desvio constatado*.
* **Teste rápido:** se o sistema ainda nem existisse, a frase continuaria fazendo sentido? Se **sim**, é `NEC` ("selecionar contexto mínimo por tarefa"). Se **não**, pois depende de algo estar falhando ou quebrado, é `PRB` ("a busca por `A1` retorna `A10`").

### 2. `MOT` (Motivação) vs. `JUS` (Justificativa)

* **Fronteira:** `MOT` é o *porquê de abrir a pauta* (impulso/contexto); `JUS` é o *porquê de escolher esta opção e não outra* (argumentação defensiva).
* **Teste rápido:** o texto explica o gatilho que levou a deliberar (`MOT` → `motiva`) ou defende racionalmente o mérito da decisão/conclusão tomada (`JUS` → `fundamenta`)?

### 3. `EVI` (Evidência) vs. `JUS` (Justificativa)

* **Fronteira:** `EVI` é *fato observável e reproduzível*; `JUS` é *raciocínio construído sobre fatos ou princípios*.
* **Teste rápido:** pode ser conferido objetivamente por arquivo, hash, log ou saída de teste sem depender de persuasão? Se **sim**, é `EVI`. Se depende de ponderação lógica entre opções, é `JUS`.

### 4. `CON` (Conclusão) vs. `INT` (Interpretação)

* **Fronteira:** `CON` fecha um diagnóstico com base consolidada (e pode ser produzida por uma `ACA`); `INT` atribui sentido a algo ambíguo ou não formalizado.
* **Teste rápido:** a afirmação representa o resultado fechado de uma análise (`CON`, ex.: "reciprocidade isolada falha em 4 de 8 cenários") ou uma leitura sujeita à confirmação de terceiros (`INT`, ex.: "assumimos que `CAC` significa Critério de Aceitação")?

### 5. `ACA` (Ação) vs. `IMP` (Implementação)

* **Fronteira:** `ACA` é o *verbo/processo* executado em um momento; `IMP` é o *substantivo/artefato* durável resultante no código ou ambiente.
* **Teste rápido:** quando a execução termina, aquilo desaparece deixando apenas registros de execução (`ACA`, ex.: `TAR-007`) ou permanece versionado no sistema podendo ser substituído depois (`IMP`, ex.: alteração em `src/catalogo/busca.py`)?

### 6. `VER` (Verificação) vs. `VAL` (Validação)

* **Fronteira:** `VER` checa *conformidade técnica* ("fizemos certo segundo `REQ`/`CAC`/`IMP`?"); `VAL` checa *adequação ao propósito* ("fizemos a coisa certa frente a `NEC`/`CAC`/`DEC`?").
* **Teste rápido:** um verificador automático ou auditoria de conformidade consegue decidir sozinho? Se **sim**, é `VER`. Se exige confirmar suficiência diante da necessidade ou decisão do responsável, é `VAL`.

### 7. `origina` vs. `motiva` (crítico no par `NEC → ACA`)

* **Fronteira:** `origina` indica *vínculo gerador direto* (a ação existe especificamente para nascer daquela necessidade); `motiva` indica *fator influenciador ou contextual* (a necessidade impulsionou a ação, mas não é sua única ou formal fonte constitutiva).
* **Teste rápido:** se removermos esta `NEC`, a `ACA` perde totalmente sua razão de existir? Se **sim**, use `origina`. Se a `ACA` apenas se apoia nessa `NEC` como contexto ou prioridade adicional, use `motiva`.

### 8. `especifica` vs. `determina` (crítico no par `ARQ → IMP`)

* **Fronteira:** `especifica` descreve *como a implementação deve ser estruturada ou qual contrato detalha* (dimensão descritiva/contratual); `determina` impõe *o que é obrigatório ou proibido cumprir* (dimensão mandatória/restritiva).
* **Teste rápido:** a relação está entregando o desenho/contrato detalhado que molda a implementação (`especifica`, ex.: formato do manifesto e estrutura `N0/N1/N2`) ou impondo um limite vinculante que não pode ser violado (`determina`, ex.: "executar sem acesso ao cofre completo")?

### 9. Fronteira complementar do `ARQ-CMS-000`: `REQ` vs. `CAC`

* **Fronteira:** `REQ` estabelece a obrigação comportamental geral (ex.: `REQ-022#RN-01`: comparar o identificador inteiro); `CAC` traduz essa obrigação em um critério observável de passagem (ex.: `REQ-022#CA-01`: buscar `A1` quando só há `A10` deve retornar vazio).

---

## 4. Pendências Normativas para Ratificação

Ao cruzar as duas guias compartilhadas, três alinhamentos precisam ser fechados antes de congelar o glossário oficial:

1. **Ratificação das siglas:** confirmar formalmente as expansões provisórias do parecer (`CON`, `INT`, `CAC`, `ACA`, etc.) e decidir se `DEC` absorve os `ADR-NNN` e se `CAC` absorve os `CA-NN` do `ARQ-CMS-000`.
2. **Fechamento da lacuna `VER`/`VAL` → `EVI`:** o diagrama atual não prevê vínculo direto ligando `VER` ou `VAL` à `EVI` que comprova a execução — ponto obrigatório para atender `D06` (ARQ-CMS-000, parte 09 e 14) e prevenir declarações sem lastro.
3. **Mapeamento para o cabeçalho YAML (`ARQ-CMS-000`, parte 03):** hoje o exemplo YAML traz apenas `type: requisito` e `requires: [...]`. Para suportar `D02` e `D08`, o esquema YAML precisará padronizar os valores de `type` para os 15 tipos (mais `lacuna`) e distinguir vínculos semânticos gerais dos vínculos obrigatórios de dependência (`depende_de` / `requires`).
