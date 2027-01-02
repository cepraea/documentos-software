# Proposta de Melhoria para `angs-essay.md`

## Situação das propostas

| Proposta | Seção vigente | Estado |
| --- | --- | --- |
| Relação com o primeiro artigo | §1.4 | Aplicada com GraphDB como corpo da especificação |
| Papel da teoria das categorias | §2.1 | Aplicada. O ensaio explicita o uso conceitual |
| Limites da visualização em Markdown | §2.2 | Parcial. A geração para revisão humana está descrita e a integração de ferramentas depende da implementação |
| Complexidade de CQRS | §2.3 | Superada pela decisão de usar Git para histórico |
| Posicionamento da proposta | §6.3 | O título vigente evita alegar superioridade comprovada |
| Limitações e trabalhos futuros | §7 | Parcial. A demonstração prática continua pendente |

## Diretriz de Melhoria

Integrar os apontamentos das duas revisões (`claude-chat-review` e `gemini-review`) com o objetivo de **calibrar adequadamente a intensidade das afirmações** do artigo, contendo exageros, reconhecendo com transparência as limitações cabíveis e elevando o rigor e a integridade do texto como artigo técnico.

---

## Mapa de Melhorias

**Improvement_Map:**

```mermaid
flowchart TD
    H1["H1 Ausencia de dados empiricos"]
    H2["H2 Complexidade do CQRS"]
    H3["H3 Rigor da teoria das categorias"]
    H4["H4 Desalinhamento semantico Git=ES"]
    M1["M5 MD como view vs ferramentas atuais"]
    M2["M6 Descontinuidade com o 1o artigo"]
    U1["U Apontamento do usuario<br/>6.3 Afirmacao forte demais"]

    H1 -->|"Adicionar ao Cap 7"| Fix_Future["Adicionar Limitations and Future Work<br/>no Cap 7 Conclusao"]
    H2 -->|"Reforcar Secao 2.3"| Fix_CQRS["Adicionar resposta ao alerta de Fowler<br/>na Secao 2.3"]
    H3 -->|"Reforcar Secao 2.1"| Fix_CT["Declarar posicionamento sobre teoria<br/>das categorias na Secao 2.1"]
    H4 -->|"Reforcar Secao 2.3"| Fix_Git["Discutir explicitamente a granularidade<br/>do Git na Secao 2.3"]
    M1 -->|"Reforcar Secao 2.2"| Fix_View["Reconhecer distancia das ferramentas<br/>atuais na Secao 2.2"]
    M2 -->|"Reforcar Cap 1"| Fix_Cont["Explicitar relacao com o 1o artigo<br/>na Secao 1.3"]
    U1 -->|"Reescrever Secao 6.3"| Fix_63["Moderar Secao 6.3 de evolucao legitima<br/>para posicionamento"]

    style H1 fill:#e74c3c,stroke:#333,color:#fff
    style H2 fill:#e74c3c,stroke:#333,color:#fff
    style H3 fill:#e74c3c,stroke:#333,color:#fff
    style H4 fill:#e74c3c,stroke:#333,color:#fff
    style M1 fill:#f39c12,stroke:#333,color:#000
    style M2 fill:#f39c12,stroke:#333,color:#000
    style U1 fill:#2e86c1,stroke:#333,color:#fff
```

---

## Melhoria 1: Seção 1.4 — Explicitar a Relação com o 1º Artigo (Atende `M6`)

**Alvo:** Seção 1.4 "Objetivo Deste Artigo"

**Problema atual:** não há menção à descontinuidade em relação ao 1º artigo (a mudança de paradigma de foco em MD para foco em `G × V`), o que pode levar o leitor a interpretar incorretamente a relação entre os dois artigos.

**Proposta de melhoria:** adicionar o trecho abaixo ao final da Seção 1.4:

```markdown
### 1.3 Objetivo Deste Artigo

O objetivo deste artigo é apresentar um design para gestão de especificações e coordenação de agentes em projetos de grande porte, preservando a estrutura hierárquica `STFB` do `ANMS`.

Ressalta-se que o 1º artigo [1] posicionou a consolidação de todas as informações em um único arquivo Markdown no centro da arquitetura. Este artigo transfere o corpo da especificação para $\mathcal{G} \times \mathcal{V}$ (GraphDB × Git) e redefine o Markdown como visualização (*view*). Não se trata de uma extensão do 1º artigo, mas de uma mudança de premissas. O 1º artigo permanece plenamente válido para "escalas que cabem em uma única janela de contexto", enquanto este artigo apresenta uma solução alternativa para "escalas que não cabem". Ambos mantêm uma relação de escolha conforme o porte do projeto.
```

**Intenção:** explicitar a descontinuidade sem ocultá-la, posicionando os dois trabalhos não como antagônicos, mas como opções selecionadas conforme a escala.

---

## Melhoria 2: Seção 2.1 — Declaração de Posicionamento sobre a Teoria das Categorias (Atende `H3`)

**Alvo:** Seção 2.1 "Conceituação da Gestão de Especificações com Teoria das Categorias"

**Problema atual:** fica ambíguo se a teoria das categorias é usada como "ferramenta de conceituação" ou como "ferramenta de garantia formal". Em especial, não é evidente se a composição de morfismos (`diff`) em $\mathcal{V}$ (Git) satisfaz os axiomas de categoria.

**Proposta de melhoria:** inserir o trecho abaixo no início da Seção 2.1 (antes da tabela de definição das categorias):

```markdown
**Posicionamento da teoria das categorias neste artigo:**
Neste design, a teoria das categorias é empregada como **ferramenta de conceituação** — isto é, como linguagem para descrever uniformemente a relação entre os três elementos e detectar violações de comutatividade em nível de design. A demonstração formal dos axiomas categóricos (associatividade e existência de elementos neutros) está fora do escopo deste artigo, e verificar se os morfismos (`diff`) de $\mathcal{V}$ (Git) atendem rigorosamente aos axiomas de categoria exige validação adicional. Observe-se que a condição de comutatividade $F \circ H \cong J$ atua como diretriz de teste de consistência na implementação, e não como prova matemática de equivalência.
```

**Intenção:** explicitar o posicionamento para neutralizar preventivamente críticas sobre falta de rigor formal, sem perder a utilidade conceitual da abordagem.

---

## Melhoria 3: Seção 2.2 — Reconhecer o Distanciamento em Relação às Ferramentas Atuais (Atende `M5`)

**Alvo:** Seção 2.2 "Markdown Não é Ponto Intermediário, mas uma Visualização (*View*)"

**Problema atual:** afirma-se que "MD é apenas uma visualização", mas os agentes de IA atuais (incluindo o Claude Code) utilizam Markdown como entrada principal, e não existem agentes capazes de receber consultas diretamente de um GraphDB.

**Proposta de melhoria:** adicionar o trecho abaixo ao final da Seção 2.2:

```markdown
**Distanciamento frente ao estado atual:** em 2026, os principais agentes de codificação com IA (Claude Code, Cursor, GitHub Copilot etc.) são projetados tendo arquivos Markdown como formato principal de entrada. Agentes capazes de receber resultados de consulta diretamente de um GraphDB e raciocinar sobre eles ainda não estão em estágio prático. Consequentemente, o princípio "MD é uma visualização" deste design apresenta um descasamento de impedância frente ao ferramental vigente. No curto prazo, é realista uma operação em que o agente organizador extrai subgrafos do GraphDB e os renderiza em Markdown para entregá-los aos subagentes — utilizando temporariamente o MD como "formato de serialização entre agentes".
```

**Intenção:** reconhecer com transparência a lacuna entre ideal e realidade, convertendo a crítica "não dá para usar" em uma estratégia de transição gradual.

---

## Melhoria 4: Seção 2.3 — Complexidade do `CQRS` e Desalinhamento de Granularidade do Git (Atende `H2` + `H4`)

**Alvo histórico:** discussão sobre versionamento, hoje em §2.3

**Problemas atuais:**

- Ausência de resposta ao alerta de Martin Fowler de que `CQRS` é excessivo na maioria dos sistemas
- Ausência de menção ao desalinhamento semântico de granularidade entre commits do Git e eventos de domínio

**Proposta de melhoria:** adicionar o trecho abaixo ao final da Seção 2.3:

```markdown
**Nota sobre a complexidade do `CQRS`:**
Martin Fowler adverte que "na maioria dos sistemas, o `CQRS` acrescenta uma complexidade que traz riscos excessivos" ([Martin Fowler, *CQRS*](https://martinfowler.com/bliki/CQRS.html)). O motivo para adotar `CQRS` neste design é que a gestão de especificações é um domínio essencialmente *read-heavy*: agentes consultam especificações com alta frequência (*read*), enquanto alterações (*write*) ocorrem em baixa frequência após revisão humana. Essa assimetria entre leitura e escrita justifica o trade-off do `CQRS`. Em escalas que cabem em uma única janela de contexto, a abordagem de arquivo Markdown único do 1º artigo é adequada e dispensa a introdução de `CQRS`.

**Desalinhamento de granularidade ao tratar o Git como *Event Store*:**
No `CQRS`, um *Event Store* é um log *append-only* de eventos de domínio (como "requisito `FR-042` adicionado" ou "dependência do componente `CMP-003` alterada") otimizado para reconstrução (*replay*) de estados passados. Já um commit do Git representa "diferenças em arquivos", podendo misturar múltiplos eventos de domínio em um único commit. Reconhecemos esse desalinhamento de granularidade como um desafio de implementação. Como contramedida, pode-se conceber incluir tags estruturadas de eventos de domínio nas mensagens de commit (ex.: `[ADD:FR-042] [MOD:CMP-003:depends_on]`), permitindo que o funtor $J$ (`rebuild`) interprete essas tags e as traduza em operações de grafo. Contudo, a eficácia dessa contramedida requer validação em implementação.
```

**Intenção:** responder diretamente ao alerta de Fowler delimitando claramente as condições de aplicabilidade, além de admitir o desalinhamento de granularidade do Git apresentando uma proposta concreta de mitigação.

---

## Melhoria 5: Seção 6.3 — Moderação da Intensidade da Afirmação (Atende ao Apontamento do Usuário)

**Alvo:** Seção 6.3 "Posicionamento Desta Proposta" (título anterior cogitado: *"O ANMS é a Evolução Legítima"*)

**Problema atual:** afirmar "é a evolução legítima" é uma tese forte demais.

**Proposta de melhoria:** embora o título atual da Seção 6.3 já seja "Posicionamento Desta Proposta", ajustar também a afirmação conclusiva no final do texto.

Trecho final atual:

```text
Esta não é uma proposta exótica. É o próximo passo no padrão consistente da história da programação de "elevar a abstração e garantir qualidade por meio de restrições".
```

Trecho após a melhoria:

```markdown
O `ANMS` situa-se no prolongamento dessa linhagem. Diante do padrão histórico segundo o qual o aumento da abstração exige novas restrições, esta proposta apresenta uma alternativa de restrição para a geração de AI Code. Não é a única solução, nem há garantia de que seja a melhor. Contudo, a direção de responder à estrutura do problema (perda de contexto → alucinação) por meio de restrições estruturais é coerente com o caminho trilhado pelas gerações anteriores.
```

**Intenção:** recalibrar de "é o próximo passo" (afirmação categórica) para "situa-se no prolongamento" e "uma alternativa" (afirmação moderada).

---

## Melhoria 6: Capítulo 7 — Inclusão de *Limitations and Future Work* (Atende `H1`)

**Alvo:** Capítulo 7 "Conclusão"

**Problema atual:** a ausência de dados empíricos é a maior fragilidade do artigo, porém o texto não faz menção a isso.

**Proposta de melhoria:** criar uma nova seção `7. Limitações e Trabalhos Futuros` antes da conclusão e renumerar a atual `7. Conclusão` para `8. Conclusão`:

```markdown
## 7. Limitações e Trabalhos Futuros

### 7.1 Ausência de Validação em Implementação

Este artigo é uma proposta teórica de design e não está acompanhado de validação em implementação. As afirmações abaixo permanecem no plano teórico sem verificação empírica:

| Afirmação | O que é Necessário para Validação |
| --- | --- |
| A violação da comutatividade $F \circ H \ncong J$ é eficaz na detecção de bugs | Implementação dos funtores $F$, $H$ e $J$ e medição da taxa de detecção de inconsistências |
| A minimização de contexto pelo funtor esquecido reduz alucinações | Comparação da taxa de alucinação entre contexto completo e contexto mínimo fornecido a agentes |
| A restrição `direction` unificando `STFB × CA` previne violações de direção de dependência | Detecção de violações de restrição no GraphDB e comparação de qualidade de implementação frente a especificações com violações |

Como trabalho futuro, planejam-se uma implementação de referência e uma validação piloto em um projeto de médio porte (cerca de 50 a 200 requisitos).

### 7.2 Custo de Adoção do `CQRS`

A arquitetura em 4 componentes (`GraphDB` + `Git` + `Organizer Agent` + `Markdown Renderer`) eleva significativamente o custo de adoção em comparação ao arquivo Markdown único. Identificar o limiar de porte de projeto (número de requisitos e de agentes) que justifica esse design também permanece como trabalho futuro.

### 7.3 Verificação Formal da Teoria das Categorias

Neste artigo a teoria das categorias foi utilizada como ferramenta de conceituação, sem prova formal de que $\mathcal{M}$, $\mathcal{G}$ e $\mathcal{V}$ satisfaçam rigorosamente os axiomas categóricos. Em especial, verificar se a composição de morfismos em $\mathcal{V}$ (Git) satisfaz a associatividade depende da representação dos diffs e da ordem de aplicação, demandando exame formal adicional.
```

**Intenção:** reconhecer proativamente as fraquezas para elevar a honestidade acadêmica do artigo, substituindo a impressão de "desconhecimento" pela postura de "reconhecido e endereçado como trabalho futuro".

---

## Prioridade das Melhorias

| Prioridade | Melhoria | Apontamento Atendido | Esforço Estimado |
| --- | --- | --- | --- |
| 1 | Melhoria 6: Adição de *Limitations* | `H1` Ausência de dados empíricos | Adição de nova seção |
| 2 | Melhoria 4: `CQRS` + granularidade do Git | `H2` + `H4` | Adição ao final da Seção 2.3 |
| 3 | Melhoria 2: Posicionamento sobre teoria das categorias | `H3` | Inserção no início da Seção 2.1 |
| 4 | Melhoria 5: Moderação da Seção 6.3 | Apontamento do usuário | Reescrita do trecho final |
| 5 | Melhoria 3: Distanciamento de MD como visualização | `M5` | Adição ao final da Seção 2.2 |
| 6 | Melhoria 1: Relação com o 1º artigo | `M6` | Adição ao final da Seção 1.4 |

## O que Não Alterar (Manter como Pontos Fortes)

Os elementos abaixo, avaliados positivamente nas revisões, devem permanecer inalterados:

- Honestidade na formulação do problema (autocrítica aos limites do 1º artigo)
- Formulação da condição de comutatividade $F \circ H \cong J$
- Incorporação da unificação `STFB × CA` no schema de grafo
- Originalidade da correspondência funtor esquecido = minimização de contexto
- Arcabouço dos 4 pares de operações cognitivas
- Enquadramento dos estágios de abstração na história da programação (ajustando apenas a intensidade da conclusão)
