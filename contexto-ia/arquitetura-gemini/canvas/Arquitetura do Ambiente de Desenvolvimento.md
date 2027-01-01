---
id: CTX-ARQ-001
layer: N2
scope: cepraea-ecosystem
paths:
  - "AGENTS.md"
  - ".devcontainer/**"
  - ".claude/**"
  - ".codex/**"
  - "gates/**"
  - "scripts/docs/**"
status: draft
owner: autoridade-humana-eud
last_reviewed: "2026-12-28"
implements:
  - "AGENTS.md"
  - ".devcontainer/devcontainer.json"
  - ".claude/settings.json"
  - ".codex/config.toml"
  - "gates/stop-verify.sh"
verified_by:
  - "gates/stop-verify.sh"
  - "scripts/docs/check-traceability.py"
---

# Arquitetura do Ambiente de Desenvolvimento (CTX-ARQ-001)

> **Estatuto:** Especificação arquitetural reconciliada (`ARQ-004` rev. enxuta), subordinada à Arquitetura Canônica EUD/EUSE (`ARQ-003`), aos princípios de Contexto Frugal (Codex e Claude Code) e aos ganhos editoriais selecionados de `ARQ-CMS-000` (sem seletor SQLite nem Dev Container local no `Serrmenho`).

## 1. Diretrizes (Invariantes Arquiteturais)

### 1.1. Hierarquia de Autoridade e Camada Editorial Humana (Obsidian)
- **DEVE** manter a **Autoridade Humana Soberana (EUD/EUSE)** como única instância decisória sobre regras do Handebol de Praia, prioridades de produto, custos e aceite final (UAT). Decisões puramente técnicas ficam delegadas à engenharia.
- **DEVE** operar o **Obsidian** (`/home/davis/davis`) exclusivamente como **camada editorial humana** (Camadas 1 e 2B) para autoria, leitura, visualização em grafo e revisão das notas de domínio e especificações destinadas ao Cofre B.
- **NÃO DEVE** executar agentes de código (Codex, Claude Code) ou testes sobre o cofre local do Obsidian; a autoridade normativa reside no commit/SHA versionado no Git (**Cofre B**).
- **DEVE** padronizar notas portáveis entre Obsidian, VS Code e GitHub usando **YAML plano** no *frontmatter* (`id`, `status`, `paths`), nomes em minúsculas com hífens e **links relativos com extensão `.md`**.

### 1.2. Fronteira 1 — Isolamento de Execução (GitHub Codespaces)
- **DEVE** operar o computador local (`Serrmenho` — Windows 11, 7,77 GiB RAM) estritamente como **cliente fino (*thin client*)** para engenharia (GUI do VS Code) e **estação editorial humana** (Obsidian/navegador).
- **NÃO DEVE** executar agentes de IA, compiladores, servidores LSP/MCP, contêineres Docker locais ou suítes de testes no host local ou em distribuições WSL2 locais.
- **DEVE** confinar toda execução técnica na VM efêmera do **GitHub Codespaces** (2 vCPUs, 8 GB RAM, `idleTimeoutMinutes: 5`, teto de faturamento travado em `US$ 0,00` no GitHub Pro), sem montagens `drvfs` nem exposição de `~/.ssh` ou `.env` do host.

### 1.3. Fronteira 2 — Segregação de Repositórios e *Trusted Gate*
- **DEVE** manter separação física entre o **Repositório A (`cepraea-beach-pro`, Produto Web/PWA em TypeScript)** e o **Repositório B (`cepraea-governance`, Cofre privado de acesso exclusivo humano)**.
- **NÃO DEVE** habilitar GitHub Actions no Repositório A (`enabled: false`, monitorado pelo canário negativo `.github/workflows/audit-dispatch.yml` com retorno `HTTP 422`).
- **DEVE** proteger a branch `main` do Repositório A (`enforce_admins: true`, `CODEOWNERS`), exigindo o Check Run `eud-gate/verified` emitido exclusivamente pelo **GitHub App `cepraea-trusted-gate` (App ID `5476799`)** vinculado ao `HEAD SHA` exato do PR.
- **DEVE** disparar a validação oficial exclusivamente de forma manual (`workflow_dispatch`) no Repositório B, em dois *jobs* estanques: **Job 1** (sem chave PEM, construindo a PWA candidata e rodando os oráculos BDD `behave` + `Playwright` em Python para gerar a Documentação Viva como Artifact privado) e **Job 2** (sem checkout de código candidato, usando `CEPRAEA_GATE_PEM` apenas se Job 1 = `PASS`, em lógica *fail-closed*).

### 1.4. Contenção de Agentes, Orçamento Documental e Ficha de Tarefa
- **DEVE** restringir a escrita dos agentes no Repositório A **exclusivamente à pasta `src/`** (sem permissão de escrita em `tests/` ou governança), com parada obrigatória (*Hard Stop*) diante de lacunas de domínio e submissão unicamente via **Draft PR**.
- **DEVE** organizar a documentação em 3 níveis progressivos com orçamento rígido verificado por linter: **N0** (`AGENTS.md` único ≤ 150 linhas / 4–6 KiB, cascata ≤ 32 KiB, sem `CLAUDE.md` duplicado nem `@import`), **N1** (`.claude/rules/*.md` ≤ 100 linhas com `paths:`) e **N2** (`docs/specs/*.md` e `SKILL.md` ≤ 250 linhas). A faixa de **50 a 150 linhas** atua como **orientação editorial** para manter notas coesas sem fragmentação excessiva.
- **DEVE** iniciar cada sessão no Codespaces com uma **Ficha Curta de Tarefa** declarando objetivo, requisitos (`@REQ-*`), critérios de aceite (`@CA-*`), alvos de leitura/escrita e restrições.
- **DEVE** impor 4 camadas concêntricas de travas determinísticas no Codespaces: (1) montagens `:ro` (`EROFS`) no `devcontainer.json`, (2) `permissions.deny` espelhado em `sandbox.filesystem` no Claude Code e `decision = "prompt"` explícito em toda `prefix_rule` do Codex, (3) roteamento progressivo `E0–E3` e (4) pré-gate anti-fraude (`gates/stop-verify.sh` no hook `Stop` retornando `exit 2`).

## 2. Contexto (Mapa Estrutural do Ambiente)

### 2.1. Arquitetura em 5 Camadas e 2 Fronteiras

| Camada / Fronteira | Componentes Principais | Responsabilidade no Ecossistema |
| :--- | :--- | :--- |
| **Camada 1 — Autoridade Humana** | Especialista de Domínio + **Obsidian** (`/home/davis/davis`) + Apoio Cognitivo (Gemini Web, NotebookLM, ChatGPT Web) | Autoria e revisão humana de notas/regras (50–150 linhas), definição de prioridades, ficha de tarefa e aceite UAT. |
| **Camada 2A — Coordenação** | Jira Cloud / GitHub Projects (Protocolo HITL 4 Fases; veto a 13 SP) | Controla backlog e dependências; valor indicativo, sem poder de liberar *merge*. |
| **Camada 2B — Oráculos e Normas** | Repositório B (`cepraea-governance`): `REGRAS_DOMINIO.md`, `features/*.feature`, `steps/*_steps.py` | Custódia imutável das especificações EARS/Gherkin declarativas e testes oficiais (`behave` + `Playwright`). |
| **Camada 3 — Rastreabilidade** | Norma RAT (`RAT-001` a `RAT-028`), IDs `<TIPO>-<DOMÍNIO>-<NNN>`, `scripts/docs/check-*.py` | Garante rastreabilidade bidirecional (`REQ ↔ .feature ↔ src/ ↔ HEAD SHA`) e orçamento de contexto. |
| **Camada 4 — Fronteira 1** | `Serrmenho` (*thin client*) + **GitHub Codespaces** (Claude Code / Codex + `:ro` + `Stop` hook) | Execução isolada de codificação Web/PWA em `src/`, descoberta frugal (`E0–E3`) e checagens locais rápidas (`tsc`/linter). |
| **Camada 5 — Fronteira 2** | Repo A (`cepraea-beach-pro`) + Repo B (`cepraea-governance`) + **GitHub App `5476799`** | Validação visual/funcional independente (`workflow_dispatch`), Documentação Viva em Artifact privado e carimbo `eud-gate/verified`. |

### 2.2. Diagrama da Arquitetura Completa (`ARQ-004` rev. enxuta)

```mermaid
flowchart TB
    subgraph L1["CAMADA 1 — AUTORIDADE HUMANA E EDIÇÃO (SERMENHO LOCAL)"]
        Human["<b>Especialista de Domínio (Humano)</b><br/>Decisões de produto, Ficha de Tarefa e Aceite UAT"]
        Obs["<b>Obsidian (/home/davis/davis)</b><br/>Autoria e revisão humana (YAML plano · 50–150 linhas · links .md)<br/><i>Zero agentes de código locais</i>"]
        Cog["<b>Apoio Cognitivo Web</b><br/>Gemini · NotebookLM · ChatGPT"]
        Human <--> Obs
        Human <--> Cog
    end

    subgraph L2["CAMADA 2 — COORDENAÇÃO E NORMATIVA"]
        L2A["<b>2A. Coordenação</b><br/>Jira / Projects (HITL)"]
        L2B["<b>2B. Especificação STFB + BDD</b><br/>EARS (N2) + Gherkin (@REQ-*)<br/>REGRAS_DOMINIO.md"]
    end

    subgraph L3["CAMADA 3 — RASTREABILIDADE"]
        RAT["<b>Norma RAT + scripts/docs/</b><br/>check-token-budget · check-duplication · check-traceability"]
    end

    subgraph F1["CAMADA 4 — FRONTEIRA 1: EXECUÇÃO REMOTA ISOLADA"]
        Host["<b>Serrmenho (VS Code GUI — Thin Client)</b><br/><i>Zero agentes · Zero Docker local · Zero drvfs</i>"]
        subgraph CS["GitHub Codespaces (2 vCPUs / 8 GB RAM / Idle 5 min / US$ 0,00)"]
            Guard["<b>Travas Determinísticas</b><br/>devcontainer.json (:ro EROFS) · settings.json (deny+sandbox)<br/>config.toml + default.rules (decision=prompt)<br/>N0 AGENTS.md → N1 paths: → N2 docs/specs & SKILL.md"]
            Exec["<b>Execução Frugal (E0 → E1 → E2 → E3)</b><br/>Ficha Curta de Tarefa · 1 Executor (Codex/Claude) + Explore/rg<br/>Escrita 100% restrita a src/ (PWA/TS) · Hard Stop"]
            Stop["<b>Pré-Gate Local (Hook Stop → exit 2)</b><br/>gates/stop-verify.sh (100% src/ · sem supressões · tsc/lint)"]
            Guard --> Exec --> Stop
        end
        Host -. "VS Code Remote" .-> CS
    end

    subgraph F2["CAMADA 5 — FRONTEIRA 2: TRUSTED GATE (GITHUB PRO)"]
        subgraph RepoA["Repositório A — cepraea-beach-pro (PWA/TS · Actions DESATIVADO)"]
            MainA["main protegida (enforce_admins: true)<br/>Exige eud-gate/verified (App 5476799)"]
            PR["Branch feat/* → Draft PR (HEAD SHA)"]
            PR --> MainA
        end

        subgraph RepoB["Repositório B — cepraea-governance (Cofre Exclusivo Humano)"]
            Vault["Oráculos BDD (behave + Playwright + features/ + steps/)<br/>REGRAS_DOMINIO.md · behave.ini"]
            Job1["<b>Job 1 — Validação (sem PEM)</b><br/>workflow_dispatch manual (PR + SHA)<br/>Build PWA + python -m behave (Playwright) → Artifact privado"]
            Job2["<b>Job 2 — Publicador (com PEM)</b><br/>Somente se Job 1 = PASS (fail-closed)<br/>scripts/publish-check.py"]
            Vault --> Job1 -->|"PASS"| Job2
        end

        App["<b>GitHub App: cepraea-trusted-gate (ID 5476799)</b>"]
        Job2 --> App --> MainA
    end

    Obs -->|"Commit humano (Git)"| Vault
    Human --> L2A & L2B
    L2A & L2B --> RAT --> CS
    Vault -. "postCreateCommand (chmod 444)" .-> Guard
    Stop --> PR
    Human -->|"Disparo manual (PR + SHA)"| Job1
    Job1 -. "Documentação Viva (Artifact privado)" .-> Human
    Human -->|"UAT e Merge"| MainA
```

### 2.3. Ficha Curta de Tarefa (Entrada da Etapa E0 no Codespaces)

```yaml
tarefa: TAR-001
objetivo: "<Descrição objetiva do comportamento esperado na tela>"
requisitos: ["@REQ-DOM-001"]
aceite: ["@CA-001"]
leitura: ["docs/regras-canonicas/REGRAS_DOMINIO.md", "src/<modulo>.ts"]
escrita: ["src/<modulo>.ts"]
restricoes: ["Preservar contratos públicos; Hard Stop em lacuna de regra"]
```

### 2.4. Fluxo Operacional Reconciliado (6 Passos EUD/EUSE)
1. **Autoria e Oráculo (Obsidian → Cofre B):** Redigir/revisar notas de domínio no Obsidian (50–150 linhas, YAML plano, links `.md`), formalizar requisitos EARS e trancar os `.feature` (`@REQ-*`) e `steps` no **Cofre B** via commit humano.
2. **Abertura na Fronteira 1 (Codespaces):** Abrir o Repositório A no Codespaces; `postCreateCommand` injeta `docs/regras-canonicas/REGRAS_DOMINIO.md` e as 7 montagens `:ro` protegem a governança.
3. **Execução Frugal (`E0 → E1 → E2 → E3`):** Fornecer a **Ficha Curta de Tarefa** a um único executor (Claude Code ou Codex) com descoberta por metadados (`Explore`/`rg`), implementando em `src/` (PWA/TypeScript) e rodando checagens locais rápidas.
4. **Pré-Gate Local e Draft PR:** `gates/stop-verify.sh` valida diff 100% em `src/`, ausência de supressões, typecheck/linters e `scripts/docs/`; o agente abre **Draft PR** informando o `HEAD SHA` completo.
5. **Validação Independente no Cofre B:** A autoridade humana aciona `validador-cepraea.yml` (`workflow_dispatch` com `pr_number` e `head_sha`), que sobe a PWA candidata, executa os oráculos `behave` + `Playwright`, gera a Documentação Viva (`reports/index.html`) como Artifact privado e, em caso de `PASS`, aciona o App `5476799` para emitir `eud-gate/verified`.
6. **Aceite Humano (UAT) e Merge:** Após inspeção do Artifact privado e validação visual/funcional na rotina da equipe, a autoridade humana conclui o *merge* na `main` protegida.

## 3. Recomendações e Pendências de Implantação

### 3.1. Decisões Técnicas Fechadas (Resolução de `LAC-007` e `LAC-015`)
- **Produto Web/PWA + Validação `behave` com `Playwright` (`LAC-007` fechado):** Por decisão de produto (aplicativo visual para navegador/celular na rotina da equipe), `src/` adota Web/PWA (TypeScript) e o Cofre B valida o aplicativo pela interface real usando `behave` + `Playwright` (Python), mantendo os arquivos `.feature` independentes de linguagem.
- **Escrita 100% restrita a `src/` (`LAC-015` fechado):** Por decisão técnica de segurança, `gates/stop-verify.sh` permanece bloqueando qualquer escrita fora de `src/`, e os testes oficiais residem exclusivamente no Cofre B (alinhando `DIR-TST-001` para remover permissão de edição em `tests/unit/`).

### 3.2. Recomendações (Heurísticas)
- **RECOMENDA-SE** distinguir **visibilidade** (arquivos presentes no workspace) de **consumo real** (tokens efetivamente lidos/gerados nos logs JSONL e `/context`) ao avaliar a economia do Contexto Frugal (`A39–A40`).
- **RECOMENDA-SE** manter MCP no mínimo absoluto no Codespaces (desativando servidores ociosos e mantendo `ToolSearch` ativo no Claude Code) e desativar anexos automáticos irrelevantes do editor no início da tarefa.

### 3.3. Pendências Operacionais antes de Promover para `status: active`

| Lacuna | Pendência Objetiva | Ação Necessária |
| :--- | :--- | :--- |
| **`LAC-014`** | Artefatos auxiliares ausentes (`SKILL.md`, `audit-matrix.md`, `check-token-budget.py`, `check-duplication.py`) e Secret `GOVERNANCE_READ_TOKEN` | Criar/salvar os arquivos referenciados pelas montagens `:ro` e cadastrar `GOVERNANCE_READ_TOKEN` nas Secrets do Codespaces. |
| **`LAC-009`** | Ausência física de `REGRAS_DOMINIO.md` e das suítes `.feature`/`steps` reais do domínio | Versionar os oráculos BDD oficiais do Handebol de Praia no Repositório B (`cepraea-governance`). |
| **`LAC-008` / `LAC-013` / `LAC-016`** | Ausência de PR governado, execução empírica do Cofre B e teste de `bubblewrap`/Codex sob o Dev Container | Integrar a infraestrutura via PR validado no Cofre B, rodar o checklist no Codespaces (`findmnt`, `EROFS`, `execpolicy`, `stop-verify.sh`, `/doctor`) e executar o primeiro disparo manual de `validador-cepraea.yml`. |