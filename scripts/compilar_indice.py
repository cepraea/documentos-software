#!/usr/bin/env python3
"""Compila indice-historicos.sqlite e taxonomia-assuntos.yml enxuta a partir dos historicos YAML.

Uso:
    python3 scripts/compilar_indice.py --root .
    python3 scripts/compilar_indice.py --root . --dry-run
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import pathlib
import sqlite3
import sys
from typing import Any, NotRequired, TypedDict, cast

try:
    import yaml
except ImportError:
    print("ERRO [ENV]: PyYAML nao instalado. Instale com: pip install pyyaml", file=sys.stderr)
    sys.exit(2)


IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__", ".trash"}


class Subject(TypedDict):
    subject_key: str
    definition: str
    aliases: list[str]


class TaxonomyDocument(TypedDict):
    system: NotRequired[str]
    subjects: list[Subject]
    updated: NotRequired[str]


class DateRange(TypedDict):
    start: NotRequired[object]
    end: NotRequired[object]


class SourceRef(TypedDict):
    anchor: NotRequired[str]
    structural_path: NotRequired[str]
    locator: NotRequired[str]
    excerpt: NotRequired[str]


class Conversation(TypedDict):
    history_id: str
    source_url: NotRequired[str]
    system: NotRequired[str]
    title: NotRequired[str]
    source_file: NotRequired[str]
    date_range: NotRequired[DateRange]


class Message(TypedDict):
    id: str
    speaker: NotRequired[str]
    timestamp: NotRequired[object]
    reply_to: NotRequired[str]
    source_ref: NotRequired[str]
    content_ref: NotRequired[str]


class Sustains(TypedDict):
    target: NotRequired[str]
    relation: NotRequired[str]


class Relation(TypedDict):
    target_history: NotRequired[str]
    target_topic: NotRequired[str]
    relation: NotRequired[str]


class Topic(TypedDict):
    topic_id: str
    message_id: NotRequired[str]
    timestamp: NotRequired[object]
    subject_key: NotRequired[str]
    semantic_title: NotRequired[str]
    epistemic_role: NotRequired[str]
    epistemic_status: NotRequired[str]
    claim: NotRequired[str]
    source_ref: NotRequired[SourceRef]
    sustains: NotRequired[list[Sustains]]
    relations: NotRequired[list[Relation]]


class SupportedBy(TypedDict):
    ref: NotRequired[str]
    relation: NotRequired[str]


class Annotation(TypedDict):
    annotation_id: str
    message_id: NotRequired[str]
    type: NotRequired[str]
    statement: NotRequired[str]
    status: NotRequired[str]
    epistemic_status: NotRequired[str]
    decisor: NotRequired[str]
    condicao: NotRequired[str]
    data: NotRequired[object]
    estado_aprovacao: NotRequired[str]
    limitacao: NotRequired[str]
    source_ref: NotRequired[SourceRef | str]
    topic_ids: NotRequired[list[str]]
    subject_keys: NotRequired[list[str]]
    supported_by: NotRequired[list[SupportedBy]]


class Verification(TypedDict):
    status: NotRequired[str]


class HistoryDocument(TypedDict):
    conversation: Conversation
    messages: NotRequired[list[Message]]
    topics: NotRequired[list[Topic]]
    annotations: NotRequired[list[Annotation]]
    verification: NotRequired[Verification]

SCHEMA_SQL = """
PRAGMA foreign_keys = ON;

CREATE TABLE meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

CREATE TABLE subjects (
    subject_key TEXT PRIMARY KEY,
    definition TEXT NOT NULL,
    aliases_json TEXT NOT NULL
);

CREATE TABLE histories (
    history_id TEXT PRIMARY KEY,
    system TEXT NOT NULL,
    title TEXT NOT NULL,
    source_url TEXT NOT NULL,
    date_start TEXT NOT NULL,
    date_end TEXT NOT NULL,
    source_file TEXT NOT NULL,
    yaml_path TEXT NOT NULL,
    verification_status TEXT NOT NULL
);

CREATE TABLE messages (
    global_id TEXT PRIMARY KEY,
    history_id TEXT NOT NULL REFERENCES histories(history_id),
    msg_id TEXT NOT NULL,
    speaker TEXT NOT NULL,
    timestamp TEXT NOT NULL,
    reply_to TEXT,
    source_ref TEXT NOT NULL,
    content_ref TEXT NOT NULL
);

CREATE TABLE topics (
    global_id TEXT PRIMARY KEY,
    history_id TEXT NOT NULL REFERENCES histories(history_id),
    topic_id TEXT NOT NULL,
    message_id TEXT NOT NULL,
    timestamp TEXT NOT NULL,
    subject_key TEXT NOT NULL REFERENCES subjects(subject_key),
    semantic_title TEXT NOT NULL,
    epistemic_role TEXT NOT NULL,
    epistemic_status TEXT NOT NULL,
    claim TEXT NOT NULL,
    source_path TEXT NOT NULL,
    anchor TEXT NOT NULL,
    structural_path TEXT NOT NULL,
    locator TEXT NOT NULL
);

CREATE TABLE topic_sustains (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    history_id TEXT NOT NULL,
    topic_id TEXT NOT NULL,
    target TEXT NOT NULL,
    relation TEXT NOT NULL
);

CREATE TABLE topic_relations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source_history TEXT NOT NULL,
    source_topic TEXT NOT NULL,
    target_history TEXT NOT NULL,
    target_topic TEXT NOT NULL,
    relation TEXT NOT NULL
);

CREATE TABLE annotations (
    global_id TEXT PRIMARY KEY,
    history_id TEXT NOT NULL REFERENCES histories(history_id),
    annotation_id TEXT NOT NULL,
    message_id TEXT NOT NULL,
    type TEXT NOT NULL,
    statement TEXT NOT NULL,
    status TEXT NOT NULL,
    epistemic_status TEXT,
    decisor TEXT,
    condicao TEXT,
    data TEXT,
    estado_aprovacao TEXT,
    limitacao TEXT,
    source_path TEXT NOT NULL,
    anchor TEXT NOT NULL,
    locator TEXT NOT NULL,
    excerpt TEXT NOT NULL
);

CREATE TABLE annotation_topics (
    history_id TEXT NOT NULL,
    annotation_id TEXT NOT NULL,
    topic_id TEXT NOT NULL,
    PRIMARY KEY (history_id, annotation_id, topic_id)
);

CREATE TABLE annotation_subjects (
    history_id TEXT NOT NULL,
    annotation_id TEXT NOT NULL,
    subject_key TEXT NOT NULL,
    PRIMARY KEY (history_id, annotation_id, subject_key)
);

CREATE TABLE annotation_support (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    history_id TEXT NOT NULL,
    annotation_id TEXT NOT NULL,
    ref TEXT NOT NULL,
    relation TEXT NOT NULL
);

CREATE INDEX idx_topics_subject ON topics(subject_key);
CREATE INDEX idx_topics_history ON topics(history_id);
CREATE INDEX idx_topics_timestamp ON topics(timestamp);
CREATE INDEX idx_ann_type ON annotations(type);
CREATE INDEX idx_ann_history ON annotations(history_id);
CREATE INDEX idx_ann_subj ON annotation_subjects(subject_key);
CREATE INDEX idx_rel_target ON topic_relations(target_history, target_topic);
CREATE INDEX idx_rel_source ON topic_relations(source_history, source_topic);
"""


def is_history_yaml(path: pathlib.Path) -> bool:
    name = path.name
    if not name.endswith((".yml", ".yaml")):
        return False
    return (
        name == "registro-historico-mensagens.yml"
        or name.startswith("registro-")
        or name.endswith(".registro.yml")
    )


def discover_history_files(root: pathlib.Path) -> list[pathlib.Path]:
    found: list[pathlib.Path] = []
    for p in sorted(root.rglob("*")):
        if any(part in IGNORE_DIRS for part in p.parts):
            continue
        if p.is_file() and is_history_yaml(p):
            found.append(p)
    return found


def load_existing_taxonomy(root: pathlib.Path) -> tuple[str | None, dict[str, Subject]]:
    """Le definicoes e aliases de taxonomia-assuntos.yml ou, na migracao, de catalogo-assuntos-canonicos.yml."""
    subjects: dict[str, Subject] = {}
    system_name: str | None = None
    candidates = [
        root / "taxonomia-assuntos.yml",
        root / "catalogo-assuntos-canonicos.yml",
    ]
    for cpath in candidates:
        if cpath.is_file():
            raw = yaml.safe_load(cpath.read_text(encoding="utf-8"))
            if isinstance(raw, dict):
                tax_doc = cast(TaxonomyDocument, raw)
                if system_name is None and tax_doc.get("system"):
                    system_name = str(tax_doc.get("system", ""))
                for item in tax_doc.get("subjects") or []:
                    sk = item["subject_key"]
                    if sk not in subjects:
                        subjects[sk] = item
    return system_name, subjects


def as_iso_str(val: Any) -> str:
    if isinstance(val, (dt.datetime, dt.date)):
        return val.isoformat()
    return str(val) if val is not None else ""


def compile_vault(root: pathlib.Path, db_path: pathlib.Path, tax_path: pathlib.Path, dry_run: bool, no_write_tax: bool) -> int:
    history_files = discover_history_files(root)
    if not history_files:
        print(f"ERRO [REG-14]: Nenhum arquivo de registro encontrado em {root}", file=sys.stderr)
        return 1

    tax_system, subjects = load_existing_taxonomy(root)
    loaded_histories: list[tuple[pathlib.Path, HistoryDocument]] = []
    seen_hids: dict[str, pathlib.Path] = {}
    seen_urls: dict[str, tuple[str, pathlib.Path]] = {}
    system_name = tax_system

    for hpath in history_files:
        try:
            raw_data = yaml.safe_load(hpath.read_text(encoding="utf-8"))
        except Exception as exc:
            print(f"ERRO [YAML]: Falha ao ler {hpath}: {exc}", file=sys.stderr)
            return 1
        if not isinstance(raw_data, dict):
            print(f"ERRO [REG-15]: Estrutura 'conversation' ausente em {hpath}", file=sys.stderr)
            return 1
        raw_mapping = cast(dict[str, object], raw_data)
        raw_conversation_value = raw_mapping.get("conversation")
        if not isinstance(raw_conversation_value, dict):
            print(f"ERRO [REG-15]: Estrutura 'conversation' ausente em {hpath}", file=sys.stderr)
            return 1
        raw_conversation = cast(dict[str, object], raw_conversation_value)

        data = cast(HistoryDocument, raw_mapping)
        conv = cast(Conversation, raw_conversation)
        hid = str(conv.get("history_id", ""))
        surl = str(conv.get("source_url", "")).strip()
        if not hid:
            print(f"ERRO [REG-15]: history_id ausente em {hpath}", file=sys.stderr)
            return 1
        if hid in seen_hids:
            print(f"ERRO [COMP-01]: history_id duplicado '{hid}' em {seen_hids[hid]} e {hpath}", file=sys.stderr)
            return 1
        seen_hids[hid] = hpath

        if surl and surl in seen_urls:
            prev_hid, prev_path = seen_urls[surl]
            print(
                f"ERRO [COMP-02]: source_url duplicado '{surl}' entre {prev_hid} ({prev_path}) e {hid} ({hpath}). "
                "Arquivos com mesmo source_url sao versoes da mesma conversa.",
                file=sys.stderr,
            )
            return 1
        if surl:
            seen_urls[surl] = (hid, hpath)

        if system_name is None and conv.get("system"):
            system_name = str(conv.get("system", ""))

        for topic in data.get("topics") or []:
            sk = topic.get("subject_key", "")
            if sk and sk not in subjects:
                subjects[sk] = Subject(
                    subject_key=sk,
                    definition="[DEFINIR: definicao da chave na taxonomia]",
                    aliases=[],
                )

        loaded_histories.append((hpath, data))

    system_name = system_name or "validacao-textual"
    sorted_subjects = [subjects[k] for k in sorted(subjects.keys())]

    if dry_run:
        tot_m = sum(len(d.get("messages") or []) for _, d in loaded_histories)
        tot_t = sum(len(d.get("topics") or []) for _, d in loaded_histories)
        tot_a = sum(len(d.get("annotations") or []) for _, d in loaded_histories)
        print(
            f"DRY-RUN OK: {len(loaded_histories)} historicos, {len(sorted_subjects)} subject_keys, "
            f"{tot_m} mensagens, {tot_t} topics, {tot_a} annotations."
        )
        return 0

    # Escrita atomica do SQLite
    tmp_db = db_path.with_suffix(".sqlite.tmp")
    if tmp_db.exists():
        tmp_db.unlink()

    conn = sqlite3.connect(str(tmp_db))
    try:
        conn.executescript(SCHEMA_SQL)

        conn.executemany(
            "INSERT INTO subjects (subject_key, definition, aliases_json) VALUES (?, ?, ?)",
            [(s["subject_key"], s["definition"], json.dumps(s["aliases"], ensure_ascii=False)) for s in sorted_subjects],
        )

        tot_m = 0
        tot_t = 0
        tot_a = 0
        for hpath, data in loaded_histories:
            conv = data["conversation"]
            hid = str(conv["history_id"])
            dr = conv.get("date_range") or {}
            ver = data.get("verification") or {}
            rel_yaml = os.path.relpath(hpath, root).replace("\\", "/")
            # Resolve source_file relativo a raiz do cofre para navegacao direta
            src_abs = (hpath.parent / str(conv.get("source_file", ""))).resolve()
            rel_src = os.path.relpath(src_abs, root).replace("\\", "/")

            conn.execute(
                "INSERT INTO histories VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    hid,
                    str(conv.get("system", system_name)),
                    str(conv.get("title", "")),
                    str(conv.get("source_url", "")),
                    as_iso_str(dr.get("start", "")),
                    as_iso_str(dr.get("end", "")),
                    rel_src,
                    rel_yaml,
                    str(ver.get("status", "pendente")),
                ),
            )

            for m in data.get("messages") or []:
                mid = str(m["id"])
                conn.execute(
                    "INSERT INTO messages VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        f"{hid}#{mid}",
                        hid,
                        mid,
                        str(m.get("speaker", "")),
                        as_iso_str(m.get("timestamp", "")),
                        m.get("reply_to"),
                        str(m.get("source_ref", "")),
                        str(m.get("content_ref", "")),
                    ),
                )
                tot_m += 1

            for t in data.get("topics") or []:
                tid = str(t["topic_id"])
                sref = t.get("source_ref") or {}
                conn.execute(
                    "INSERT INTO topics VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        f"{hid}#{tid}",
                        hid,
                        tid,
                        str(t.get("message_id", "")),
                        as_iso_str(t.get("timestamp", "")),
                        str(t.get("subject_key", "")),
                        str(t.get("semantic_title", "")),
                        str(t.get("epistemic_role", "")),
                        str(t.get("epistemic_status", "")),
                        str(t.get("claim", "")),
                        rel_src,
                        str(sref.get("anchor", "")),
                        str(sref.get("structural_path", "")),
                        str(sref.get("locator", "")),
                    ),
                )
                tot_t += 1
                for sitem in t.get("sustains") or []:
                    conn.execute(
                        "INSERT INTO topic_sustains (history_id, topic_id, target, relation) VALUES (?, ?, ?, ?)",
                        (hid, tid, str(sitem.get("target", "")), str(sitem.get("relation", ""))),
                    )
                for rel in t.get("relations") or []:
                    if rel.get("relation") != "mesmo_assunto":
                        conn.execute(
                            "INSERT INTO topic_relations (source_history, source_topic, target_history, target_topic, relation) "
                            "VALUES (?, ?, ?, ?, ?)",
                            (
                                hid,
                                tid,
                                str(rel.get("target_history", hid)),
                                str(rel.get("target_topic", "")),
                                str(rel.get("relation", "")),
                            ),
                        )

            for a in data.get("annotations") or []:
                aid = str(a["annotation_id"])
                asref = a.get("source_ref")
                if isinstance(asref, dict):
                    a_anc = str(asref.get("anchor", ""))
                    a_loc = str(asref.get("locator", ""))
                    a_exc = str(asref.get("excerpt", ""))
                else:
                    a_anc, a_loc, a_exc = "", str(asref or ""), ""
                conn.execute(
                    "INSERT INTO annotations VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (
                        f"{hid}#{aid}",
                        hid,
                        aid,
                        str(a.get("message_id", "")),
                        str(a.get("type", "")),
                        str(a.get("statement", "")),
                        str(a.get("status", "")),
                        a.get("epistemic_status"),
                        a.get("decisor"),
                        a.get("condicao"),
                        as_iso_str(a.get("data")) if a.get("data") is not None else None,
                        a.get("estado_aprovacao"),
                        a.get("limitacao"),
                        rel_src,
                        a_anc,
                        a_loc,
                        a_exc,
                    ),
                )
                tot_a += 1
                for tid in a.get("topic_ids") or []:
                    conn.execute(
                        "INSERT OR IGNORE INTO annotation_topics VALUES (?, ?, ?)",
                        (hid, aid, str(tid)),
                    )
                for sk in a.get("subject_keys") or []:
                    conn.execute(
                        "INSERT OR IGNORE INTO annotation_subjects VALUES (?, ?, ?)",
                        (hid, aid, str(sk)),
                    )
                for sup in a.get("supported_by") or []:
                    conn.execute(
                        "INSERT INTO annotation_support (history_id, annotation_id, ref, relation) VALUES (?, ?, ?, ?)",
                        (hid, aid, str(sup.get("ref", "")), str(sup.get("relation", ""))),
                    )

        now_iso = dt.datetime.now().isoformat(timespec="seconds")
        meta_rows = [
            ("compiled_at", now_iso),
            ("system", system_name),
            ("histories_count", str(len(loaded_histories))),
            ("messages_count", str(tot_m)),
            ("topics_count", str(tot_t)),
            ("annotations_count", str(tot_a)),
            ("subjects_count", str(len(sorted_subjects))),
        ]
        conn.executemany("INSERT INTO meta VALUES (?, ?)", meta_rows)
        conn.commit()
    finally:
        conn.close()

    os.replace(tmp_db, db_path)

    if not no_write_tax:
        tax_doc = TaxonomyDocument(
            system=system_name,
            updated=dt.date.today().isoformat(),
            subjects=sorted_subjects,
        )
        tax_yaml = yaml.safe_dump(tax_doc, allow_unicode=True, sort_keys=False, width=120)
        tax_path.write_text(tax_yaml, encoding="utf-8")

    print(
        f"COMPILACAO CONCLUIDA: {len(loaded_histories)} historicos | {len(sorted_subjects)} chaves | "
        f"{tot_m} mensagens | {tot_t} topics | {tot_a} annotations -> {db_path.name}"
    )
    if not no_write_tax:
        print(f"TAXONOMIA ATUALIZADA: {tax_path.name} ({tax_path.stat().st_size} bytes)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Compila indice-historicos.sqlite e taxonomia-assuntos.yml enxuta.")
    parser.add_argument("--root", default=".", help="Raiz do cofre/repositorio (padrao: .).")
    parser.add_argument("--db", default=None, help="Caminho de saida do SQLite (padrao: <root>/indice-historicos.sqlite).")
    parser.add_argument("--taxonomy", default=None, help="Caminho da taxonomia enxuta (padrao: <root>/taxonomia-assuntos.yml).")
    parser.add_argument("--dry-run", action="store_true", help="Apenas valida e conta sem gravar arquivos.")
    parser.add_argument("--no-write-taxonomy", action="store_true", help="Nao reescreve taxonomia-assuntos.yml.")
    args = parser.parse_args()

    root = pathlib.Path(args.root).resolve()
    if not root.is_dir():
        print(f"ERRO [ENV]: Diretorio raiz nao encontrado: {root}", file=sys.stderr)
        return 2

    db_path = pathlib.Path(args.db).resolve() if args.db else root / "indice-historicos.sqlite"
    tax_path = pathlib.Path(args.taxonomy).resolve() if args.taxonomy else root / "taxonomia-assuntos.yml"
    return compile_vault(root, db_path, tax_path, dry_run=args.dry_run, no_write_tax=args.no_write_taxonomy)


if __name__ == "__main__":
    sys.exit(main())
