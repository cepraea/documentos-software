#!/usr/bin/env python3
"""CLI de consulta transversal em poucos tokens sobre indice-historicos.sqlite.

Zero dependencias externas (apenas biblioteca padrao Python).

Exemplos:
    python3 scripts/consultar_contexto.py --stats
    python3 scripts/consultar_contexto.py --list-keys --prefix "arquitetura/" --min-histories 1
    python3 scripts/consultar_contexto.py --key "contexto/minimo-suficiente" --format md
    python3 scripts/consultar_contexto.py --decisoes --estado aceita --prefix "arquitetura/" --format md
    python3 scripts/consultar_contexto.py --ref "HIST-20261228-avt#ASS-0010"
    python3 scripts/consultar_contexto.py --search "Codespaces" --prefix "isolamento/" --limit 10
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sqlite3
import sys
from typing import Any

DECISION_STATES = ("proposta", "pendente", "aceita", "rejeitada", "substituida")


def md_cell(val: Any) -> str:
    if val is None:
        return ""
    return str(val).replace("|", "\\|").replace("\r", " ").replace("\n", " ").strip()


def connect_db(db_path: pathlib.Path) -> sqlite3.Connection:
    if not db_path.is_file():
        print(
            f"ERRO [DB-01]: Indice SQLite nao encontrado em {db_path}. "
            "Execute: python3 scripts/compilar_indice.py --root .",
            file=sys.stderr,
        )
        sys.exit(1)
    conn = sqlite3.connect(str(db_path))
    conn.row_factory = sqlite3.Row
    return conn


def get_history_verification_map(conn: sqlite3.Connection, history_ids: set[str]) -> dict[str, str]:
    if not history_ids:
        return {}
    placeholders = ",".join("?" for _ in history_ids)
    rows = conn.execute(
        f"SELECT history_id, verification_status FROM histories WHERE history_id IN ({placeholders}) ORDER BY history_id",
        sorted(history_ids),
    ).fetchall()
    return {str(r["history_id"]): str(r["verification_status"]) for r in rows}


def format_verification_warning(conn: sqlite3.Connection, history_ids: set[str]) -> str | None:
    vmap = get_history_verification_map(conn, history_ids)
    by_status: dict[str, list[str]] = {}
    for hid, st in vmap.items():
        if st != "aprovado":
            by_status.setdefault(st, []).append(hid)
    if not by_status:
        return None
    parts = [f"verification.status={st} em {', '.join(hids)}" for st, hids in sorted(by_status.items())]
    return "Aviso: " + "; ".join(parts)


def cmd_stats(conn: sqlite3.Connection, fmt: str) -> int:
    meta = dict(conn.execute("SELECT key, value FROM meta").fetchall())
    histories = [dict(r) for r in conn.execute(
        "SELECT h.history_id, h.title, h.date_start, h.date_end, h.verification_status, "
        "(SELECT COUNT(*) FROM messages m WHERE m.history_id = h.history_id) AS messages, "
        "(SELECT COUNT(*) FROM topics t WHERE t.history_id = h.history_id) AS topics, "
        "(SELECT COUNT(*) FROM annotations a WHERE a.history_id = h.history_id) AS annotations "
        "FROM histories h ORDER BY h.date_start"
    ).fetchall()]
    shared = conn.execute(
        "SELECT COUNT(*) FROM (SELECT subject_key FROM topics GROUP BY subject_key HAVING COUNT(DISTINCT history_id) >= 2)"
    ).fetchone()[0]

    payload = {"meta": meta, "shared_subject_keys": shared, "histories": histories}
    if fmt == "json":
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 0

    print(
        f"# Indice: {meta.get('system')} | compilado: {meta.get('compiled_at')} | "
        f"{meta.get('histories_count')} historicos | {meta.get('subjects_count')} chaves ({shared} compartilhadas) | "
        f"{meta.get('topics_count')} topics | {meta.get('annotations_count')} annotations"
    )
    for h in histories:
        print(
            f"- {h['history_id']} ({h['date_start']} .. {h['date_end']}) [{h['verification_status']}]: "
            f"{h['messages']} msgs, {h['topics']} topics, {h['annotations']} anns — {h['title']}"
        )
    return 0


def cmd_list_keys(conn: sqlite3.Connection, prefix: str | None, min_histories: int, limit: int, fmt: str) -> int:
    sql = """
        SELECT s.subject_key, s.definition,
               COUNT(t.global_id) AS occurrences,
               COUNT(DISTINCT t.history_id) AS histories
        FROM subjects s
        LEFT JOIN topics t ON t.subject_key = s.subject_key
        WHERE (? IS NULL OR s.subject_key LIKE ?)
        GROUP BY s.subject_key
        HAVING COUNT(DISTINCT t.history_id) >= ?
        ORDER BY histories DESC, occurrences DESC, s.subject_key ASC
        LIMIT ?
    """
    like_arg = f"{prefix}%" if prefix else None
    rows = [dict(r) for r in conn.execute(sql, (prefix, like_arg, min_histories, limit)).fetchall()]
    if fmt == "json":
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    print(f"# Chaves canonicas retornadas: {len(rows)}")
    if fmt == "md":
        print("| Chave (`subject_key`) | Ocorrencias | Historicos | Definicao |")
        print("| --- | ---: | ---: | --- |")
        for r in rows:
            print(f"| `{md_cell(r['subject_key'])}` | {r['occurrences']} | {r['histories']} | {md_cell(r['definition'])} |")
    else:
        for r in rows:
            print(f"- {r['subject_key']} ({r['occurrences']} occ / {r['histories']} hist): {r['definition']}")
    return 0


def cmd_key(conn: sqlite3.Connection, key: str, history: str | None, role: str | None,
            ts_from: str | None, ts_to: str | None, limit: int, fmt: str) -> int:
    subj = conn.execute("SELECT subject_key, definition, aliases_json FROM subjects WHERE subject_key = ?", (key,)).fetchone()
    if not subj:
        print(f"ERRO [QRY-01]: subject_key '{key}' nao encontrada no indice.", file=sys.stderr)
        return 1

    clauses = ["t.subject_key = ?"]
    params: list[Any] = [key]
    if history:
        clauses.append("t.history_id = ?")
        params.append(history)
    if role:
        clauses.append("t.epistemic_role = ?")
        params.append(role)
    if ts_from:
        clauses.append("t.timestamp >= ? AND t.timestamp NOT LIKE '[DEFINIR%'")
        params.append(ts_from)
    if ts_to:
        clauses.append("t.timestamp <= ? AND t.timestamp NOT LIKE '[DEFINIR%'")
        params.append(ts_to)

    sql = f"""
        SELECT t.global_id, t.history_id, t.topic_id, t.message_id, t.timestamp,
               t.semantic_title, t.epistemic_role, t.epistemic_status, t.claim,
               t.source_path, t.anchor, t.locator
        FROM topics t
        WHERE {" AND ".join(clauses)}
        ORDER BY CASE WHEN t.timestamp LIKE '[DEFINIR%' THEN 1 ELSE 0 END, t.timestamp ASC, t.global_id ASC
        LIMIT ?
    """
    params.append(limit)
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]

    for r in rows:
        sust = conn.execute(
            "SELECT target, relation FROM topic_sustains WHERE history_id = ? AND topic_id = ?",
            (r["history_id"], r["topic_id"]),
        ).fetchall()
        r["sustains"] = [f"{s['relation']}:{s['target']}" for s in sust]

    hids = {r["history_id"] for r in rows}
    if fmt == "json":
        vmap = get_history_verification_map(conn, hids)
        print(json.dumps({"subject": dict(subj), "verification_status_by_history": vmap, "count": len(rows), "occurrences": rows}, ensure_ascii=False, indent=2))
        return 0

    print(f"# {subj['subject_key']} ({len(rows)} ocorrencias em {len(hids)} historico(s))")
    print(f"Definicao: {subj['definition']}")
    warn = format_verification_warning(conn, hids)
    if warn:
        print(warn)
    if fmt == "md":
        print("| Global ID | Timestamp | Papel / Estatuto | Proposicao (claim) | Fonte |")
        print("| --- | --- | --- | --- | --- |")
        for r in rows:
            print(
                f"| `{md_cell(r['global_id'])}` | `{md_cell(r['timestamp'])}` | "
                f"{md_cell(r['epistemic_role'])} / {md_cell(r['epistemic_status'])} | "
                f"{md_cell(r['claim'])} | `{md_cell(r['source_path'])}#{md_cell(r['anchor'])}` |"
            )
    else:
        for r in rows:
            sust_txt = f" | sustains=[{', '.join(r['sustains'])}]" if r["sustains"] else ""
            print(
                f"- [{r['timestamp']}] {r['global_id']} ({r['epistemic_role']} | {r['epistemic_status']}) "
                f"{r['semantic_title']}: {r['claim']}{sust_txt} | {r['source_path']}#{r['anchor']}"
            )
    return 0


def cmd_annotations(conn: sqlite3.Connection, atype: str | None, key: str | None, prefix: str | None,
                    history: str | None, estado: str | None, with_excerpt: bool, limit: int, fmt: str) -> int:
    clauses = ["1=1"]
    params: list[Any] = []
    join_subj = ""
    if atype:
        clauses.append("a.type = ?")
        params.append(atype)
    if history:
        clauses.append("a.history_id = ?")
        params.append(history)
    if estado:
        clauses.append("a.estado_aprovacao = ?")
        params.append(estado)
    if key or prefix:
        join_subj = "JOIN annotation_subjects s ON s.history_id = a.history_id AND s.annotation_id = a.annotation_id"
        if key:
            clauses.append("s.subject_key = ?")
            params.append(key)
        if prefix:
            clauses.append("s.subject_key LIKE ?")
            params.append(f"{prefix}%")

    sql = f"""
        SELECT DISTINCT a.global_id, a.history_id, a.annotation_id, a.message_id, a.type,
               a.statement, a.status, a.epistemic_status, a.decisor, a.condicao, a.data,
               a.estado_aprovacao, a.limitacao, a.source_path, a.anchor, a.excerpt
        FROM annotations a
        {join_subj}
        WHERE {" AND ".join(clauses)}
        ORDER BY COALESCE(a.data, '') ASC, a.global_id ASC
        LIMIT ?
    """
    params.append(limit)
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    for r in rows:
        tids = [x[0] for x in conn.execute(
            "SELECT topic_id FROM annotation_topics WHERE history_id = ? AND annotation_id = ? ORDER BY topic_id",
            (r["history_id"], r["annotation_id"]),
        ).fetchall()]
        skeys = [x[0] for x in conn.execute(
            "SELECT subject_key FROM annotation_subjects WHERE history_id = ? AND annotation_id = ? ORDER BY subject_key",
            (r["history_id"], r["annotation_id"]),
        ).fetchall()]
        r["topic_ids"] = tids
        r["subject_keys"] = skeys

    hids = {r["history_id"] for r in rows}
    vmap = get_history_verification_map(conn, hids)
    for r in rows:
        r["verification_status"] = vmap.get(r["history_id"], "pendente")

    if fmt == "json":
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0

    filters = [f"type={atype}" if atype else "todas"]
    if estado:
        filters.append(f"estado={estado}")
    if key:
        filters.append(f"key={key}")
    if prefix:
        filters.append(f"prefix={prefix}")
    if history:
        filters.append(f"history={history}")
    print(f"# Anotacoes ({', '.join(filters)}): {len(rows)} registro(s)")
    warn = format_verification_warning(conn, hids)
    if warn:
        print(warn)

    if fmt == "md":
        if atype == "decisao":
            hdr = "| Global ID | Data | Estado | Decisor | Chaves (`subjects`) | Decisao | Condicao | Fonte |"
            sep = "| --- | --- | --- | --- | --- | --- | --- | --- |"
            if with_excerpt:
                hdr += " Trecho |"
                sep += " --- |"
            print(hdr)
            print(sep)
            for r in rows:
                subjs = ", ".join(f"`{s}`" for s in r["subject_keys"])
                line = (
                    f"| `{md_cell(r['global_id'])}` | `{md_cell(r['data'])}` | `{md_cell(r['estado_aprovacao'])}` | "
                    f"{md_cell(r['decisor'])} | {subjs} | {md_cell(r['statement'])} | {md_cell(r['condicao'])} | "
                    f"`{md_cell(r['source_path'])}#{md_cell(r['anchor'])}` |"
                )
                if with_excerpt:
                    line += f" {md_cell((r['excerpt'] or '')[:260])} |"
                print(line)
        else:
            hdr = "| Global ID | Tipo | Estatuto | Chaves (`subjects`) | Enunciado | Fonte |"
            sep = "| --- | --- | --- | --- | --- | --- |"
            if with_excerpt:
                hdr += " Trecho |"
                sep += " --- |"
            print(hdr)
            print(sep)
            for r in rows:
                subjs = ", ".join(f"`{s}`" for s in r["subject_keys"])
                line = (
                    f"| `{md_cell(r['global_id'])}` | `{md_cell(r['type'])}` | "
                    f"{md_cell(r['epistemic_status'] or r['status'])} | {subjs} | {md_cell(r['statement'])} | "
                    f"`{md_cell(r['source_path'])}#{md_cell(r['anchor'])}` |"
                )
                if with_excerpt:
                    line += f" {md_cell((r['excerpt'] or '')[:260])} |"
                print(line)
        return 0

    for r in rows:
        extra = ""
        if r["type"] == "decisao":
            extra = f" | decisor={r['decisor']} | estado={r['estado_aprovacao']} | data={r['data']} | condicao={r['condicao']}"
        elif r["limitacao"]:
            extra = f" | limitacao={r['limitacao']}"
        subj_txt = ",".join(r["subject_keys"])
        topic_txt = ",".join(r["topic_ids"])
        print(
            f"- {r['global_id']} [{r['type']} | {r['epistemic_status'] or r['status']}] "
            f"(subjects={subj_txt} | topics={topic_txt}): {r['statement']}{extra} | {r['source_path']}#{r['anchor']}"
        )
        if with_excerpt and r["excerpt"]:
            print(f"    excerpt: {r['excerpt'][:260]}")
    return 0


def cmd_ref(conn: sqlite3.Connection, ref: str, fmt: str) -> int:
    if "#" not in ref:
        print("ERRO [QRY-02]: Use referencia composta <history_id>#<id> (ex.: HIST-20261228-avt#ASS-0010).", file=sys.stderr)
        return 2
    hid, local_id = ref.split("#", 1)

    if local_id.startswith("ASS-"):
        row = conn.execute("SELECT * FROM topics WHERE global_id = ?", (ref,)).fetchone()
        if not row:
            print(f"ERRO [QRY-01]: Referencia nao encontrada: {ref}", file=sys.stderr)
            return 1
        out = dict(row)
        out["sustains"] = [dict(r) for r in conn.execute(
            "SELECT target, relation FROM topic_sustains WHERE history_id = ? AND topic_id = ?", (hid, local_id)
        ).fetchall()]
        out["relations_out"] = [dict(r) for r in conn.execute(
            "SELECT target_history, target_topic, relation FROM topic_relations WHERE source_history = ? AND source_topic = ?",
            (hid, local_id),
        ).fetchall()]
        out["relations_in"] = [dict(r) for r in conn.execute(
            "SELECT source_history, source_topic, relation FROM topic_relations WHERE target_history = ? AND target_topic = ?",
            (hid, local_id),
        ).fetchall()]
        if fmt == "json":
            print(json.dumps(out, ensure_ascii=False, indent=2))
            return 0
        print(f"# {out['global_id']} [{out['subject_key']}] ({out['epistemic_role']} | {out['epistemic_status']})")
        warn = format_verification_warning(conn, {hid})
        if warn:
            print(warn)
        print(f"Titulo: {out['semantic_title']} | Timestamp: {out['timestamp']} | Msg: {out['message_id']}")
        print(f"Claim: {out['claim']}")
        print(f"Fonte: {out['source_path']}#{out['anchor']} ({out['locator']})")
        if out["sustains"]:
            print("Sustains: " + ", ".join(f"{s['relation']}->{s['target']}" for s in out["sustains"]))
        if out["relations_out"]:
            print("Relacoes (->): " + ", ".join(f"{r['relation']}:{r['target_history']}#{r['target_topic']}" for r in out["relations_out"]))
        if out["relations_in"]:
            print("Relacoes (<-): " + ", ".join(f"{r['relation']}:{r['source_history']}#{r['source_topic']}" for r in out["relations_in"]))
        return 0

    if local_id.startswith("ANN-"):
        row = conn.execute("SELECT * FROM annotations WHERE global_id = ?", (ref,)).fetchone()
        if not row:
            print(f"ERRO [QRY-01]: Referencia nao encontrada: {ref}", file=sys.stderr)
            return 1
        out = dict(row)
        out["topic_ids"] = [r[0] for r in conn.execute(
            "SELECT topic_id FROM annotation_topics WHERE history_id = ? AND annotation_id = ?", (hid, local_id)
        ).fetchall()]
        out["subject_keys"] = [r[0] for r in conn.execute(
            "SELECT subject_key FROM annotation_subjects WHERE history_id = ? AND annotation_id = ?", (hid, local_id)
        ).fetchall()]
        out["supported_by"] = [dict(r) for r in conn.execute(
            "SELECT ref, relation FROM annotation_support WHERE history_id = ? AND annotation_id = ?", (hid, local_id)
        ).fetchall()]
        print(json.dumps(out, ensure_ascii=False, indent=2))
        return 0

    if local_id.startswith("MSG-"):
        row = conn.execute("SELECT * FROM messages WHERE global_id = ?", (ref,)).fetchone()
        if not row:
            print(f"ERRO [QRY-01]: Referencia nao encontrada: {ref}", file=sys.stderr)
            return 1
        print(json.dumps(dict(row), ensure_ascii=False, indent=2))
        return 0

    print(f"ERRO [QRY-02]: Prefixo de ID nao reconhecido em '{ref}'.", file=sys.stderr)
    return 2


def cmd_search(conn: sqlite3.Connection, term: str, history: str | None, key: str | None,
               prefix: str | None, limit: int, fmt: str) -> int:
    like = f"%{term}%"
    clauses = ["(t.semantic_title LIKE ? OR t.claim LIKE ? OR t.locator LIKE ?)"]
    params: list[Any] = [like, like, like]
    if history:
        clauses.append("t.history_id = ?")
        params.append(history)
    if key:
        clauses.append("t.subject_key = ?")
        params.append(key)
    if prefix:
        clauses.append("t.subject_key LIKE ?")
        params.append(f"{prefix}%")

    sql = f"""
        SELECT t.global_id, t.history_id, t.timestamp, t.subject_key, t.epistemic_role, t.epistemic_status,
               t.semantic_title, t.claim, t.source_path, t.anchor
        FROM topics t
        WHERE {" AND ".join(clauses)}
        ORDER BY CASE WHEN t.timestamp LIKE '[DEFINIR%' THEN 1 ELSE 0 END, t.timestamp ASC
        LIMIT ?
    """
    params.append(limit)
    rows = [dict(r) for r in conn.execute(sql, params).fetchall()]
    hids = {r["history_id"] for r in rows}
    if fmt == "json":
        print(json.dumps(rows, ensure_ascii=False, indent=2))
        return 0
    print(f"# Busca por '{term}': {len(rows)} ocorrencia(s)")
    warn = format_verification_warning(conn, hids)
    if warn:
        print(warn)
    if fmt == "md":
        print("| Global ID | Timestamp | Chave | Papel | Proposicao (claim) | Fonte |")
        print("| --- | --- | --- | --- | --- | --- |")
        for r in rows:
            print(
                f"| `{md_cell(r['global_id'])}` | `{md_cell(r['timestamp'])}` | `{md_cell(r['subject_key'])}` | "
                f"{md_cell(r['epistemic_role'])} | {md_cell(r['claim'])} | `{md_cell(r['source_path'])}#{md_cell(r['anchor'])}` |"
            )
    else:
        for r in rows:
            print(
                f"- [{r['timestamp']}] {r['global_id']} [{r['subject_key']}] ({r['epistemic_role']}) "
                f"{r['semantic_title']}: {r['claim']} | {r['source_path']}#{r['anchor']}"
            )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Consulta transversal em poucos tokens sobre indice-historicos.sqlite.")
    parser.add_argument("--db", default="indice-historicos.sqlite", help="Caminho para indice-historicos.sqlite.")
    parser.add_argument("--stats", action="store_true", help="Exibe estatisticas globais do acervo.")
    parser.add_argument("--list-keys", action="store_true", help="Lista chaves canonicas com contagem de ocorrencias.")
    parser.add_argument("--min-histories", type=int, default=0, help="Filtro de historicos minimos em --list-keys.")
    parser.add_argument("--prefix", default=None, help="Prefixo de dominio em --list-keys, --decisoes, --anotacoes e --search (ex.: arquitetura/).")
    parser.add_argument("--key", default=None, help="Consulta ocorrencias de uma subject_key (ou filtra --decisoes/--anotacoes/--search).")
    parser.add_argument("--decisoes", action="store_true", help="Lista decisoes humanas registradas em annotations.")
    parser.add_argument("--anotacoes", action="store_true", help="Lista anotacoes analiticas.")
    parser.add_argument("--type", dest="ann_type", default=None, help="Filtra tipo em --anotacoes.")
    parser.add_argument("--estado", choices=DECISION_STATES, default=None, help="Filtra estado_aprovacao em --decisoes.")
    parser.add_argument("--with-excerpt", action="store_true", help="Inclui excerpt literal em --decisoes/--anotacoes.")
    parser.add_argument("--ref", default=None, help="Consulta referencia composta <history_id>#<id>.")
    parser.add_argument("--search", default=None, help="Busca textual em semantic_title, claim e locator.")
    parser.add_argument("--history", default=None, help="Filtra por history_id.")
    parser.add_argument("--role", default=None, help="Filtra por epistemic_role em --key.")
    parser.add_argument("--from", dest="ts_from", default=None, help="Filtro timestamp inicial ISO.")
    parser.add_argument("--to", dest="ts_to", default=None, help="Filtro timestamp final ISO.")
    parser.add_argument("--limit", type=int, default=50, help="Limite de linhas retornadas (padrao: 50).")
    parser.add_argument("--format", choices=["compact", "md", "json"], default="compact", help="Formato de saida.")
    args = parser.parse_args()

    conn = connect_db(pathlib.Path(args.db).resolve())
    try:
        if args.stats:
            return cmd_stats(conn, args.format)
        if args.list_keys:
            return cmd_list_keys(conn, args.prefix, args.min_histories, args.limit, args.format)
        if args.ref:
            return cmd_ref(conn, args.ref, args.format)
        if args.decisoes:
            return cmd_annotations(conn, "decisao", args.key, args.prefix, args.history, args.estado, args.with_excerpt, args.limit, args.format)
        if args.anotacoes:
            return cmd_annotations(conn, args.ann_type, args.key, args.prefix, args.history, args.estado, args.with_excerpt, args.limit, args.format)
        if args.search:
            return cmd_search(conn, args.search, args.history, args.key, args.prefix, args.limit, args.format)
        if args.key:
            return cmd_key(conn, args.key, args.history, args.role, args.ts_from, args.ts_to, args.limit, args.format)
        parser.print_help()
        return 2
    finally:
        conn.close()


if __name__ == "__main__":
    sys.exit(main())
