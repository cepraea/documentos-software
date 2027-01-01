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