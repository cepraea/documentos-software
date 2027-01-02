#!/usr/bin/env python3
"""Validador deterministico de conformidade para o Guia Unificado (v2.0.0).

Suporta:
  - Validacao individual: python3 scripts/validar_registros.py <arquivo-registro.yml>
  - Validacao global:     python3 scripts/validar_registros.py --all <diretorio-raiz>

Compatibilidade:
  - Aceita nomes novos (registro-<history_id>.yml / *.registro.yml) e legado (registro-historico-mensagens.yml).
  - Aceita taxonomia enxuta (taxonomia-assuntos.yml) e catalogo legado (catalogo-assuntos-canonicos.yml).
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys
from typing import Any, cast

try:
    import yaml
except ImportError:
    print("ERRO [ENV]: PyYAML nao instalado. Instale com: pip install pyyaml", file=sys.stderr)
    sys.exit(2)


IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__", ".trash"}

ALLOWED_INDEX_ROOT = {"conversation", "messages", "topics", "annotations", "verification"}
ALLOWED_CONVERSATION_KEYS = {
    "history_id", "system", "title", "source_url", "date_range",
    "source_file", "canonical_catalog", "subject", "scope",
    "objective_current", "objective_evolution",
}
REQUIRED_CONVERSATION_KEYS = {
    "history_id", "system", "title", "source_url", "date_range",
    "source_file", "canonical_catalog",
}
ALLOWED_MESSAGE_KEYS = {"id", "speaker", "source_ref", "timestamp", "reply_to", "content_ref"}
ALLOWED_TOPIC_KEYS = {
    "topic_id", "history_id", "message_id", "timestamp", "subject_key",
    "canonical_path", "semantic_title", "epistemic_role", "epistemic_status",
    "claim", "sustains", "source_ref", "relations",
}
REQUIRED_TOPIC_KEYS = ALLOWED_TOPIC_KEYS - {"canonical_path"}
ALLOWED_TOPIC_SREF_KEYS = {"path", "anchor", "structural_path", "locator"}
ALLOWED_TOPIC_REL_KEYS = {"target_history", "target_topic", "relation"}
ALLOWED_SUSTAIN_KEYS = {"target", "relation"}

ALLOWED_ANNOTATION_KEYS = {
    "annotation_id", "message_id", "topic_ids", "subject_keys", "type",
    "statement", "source_ref", "status", "epistemic_status", "supported_by",
    "relations", "limitacao", "decisor", "condicao", "data", "estado_aprovacao",
}
REQUIRED_ANNOTATION_KEYS = {
    "annotation_id", "message_id", "topic_ids", "subject_keys", "type",
    "statement", "source_ref", "status", "relations",
}
ALLOWED_ANN_SREF_KEYS = {"path", "anchor", "locator", "excerpt"}
ALLOWED_VERIFICATION_KEYS = {"validated_at", "validator", "responsible", "status", "checks"}
ALLOWED_CHECK_KEYS = {"check_id", "name", "result", "evidence"}

ALLOWED_TAXONOMY_ROOT = {"system", "updated", "subjects"}
ALLOWED_TAXONOMY_SUBJECT_KEYS = {"subject_key", "definition", "aliases"}
ALLOWED_LEGACY_SUBJECT_KEYS = {"subject_key", "definition", "aliases", "occurrences"}
ALLOWED_OCCURRENCE_KEYS = {"history_id", "topic_id", "timestamp", "epistemic_role"}

VALID_ANNOTATION_TYPES = {
    "assunto", "escopo", "objetivo", "necessidade", "problema", "regra",
    "acao", "criterio_aceitacao", "decisao", "avaliacao", "verificacao", "validacao",
}
VALID_EPISTEMIC_ROLES = {
    "define", "delimita", "especifica", "propoe", "fundamenta", "evidencia",
    "verifica", "valida", "contesta", "restringe", "decide", "substitui", "questiona",
}
VALID_EPISTEMIC_STATUS = {
    "fato_documentado", "evidencia_observavel", "hipotese", "proposta_ia",
    "avaliacao_ia", "decisao_humana", "regra_usuario", "lacuna_aberta",
}
VALID_RELATION_TYPES = {
    "detalha", "fundamenta", "depende_de", "contesta", "revisa",
    "substitui", "evidencia", "valida", "condiciona",
}
DECISION_STATES = {"proposta", "pendente", "aceita", "rejeitada", "substituida"}
VERIFICATION_STATUS = {"aprovado", "reprovado", "pendente"}
CHECK_RESULTS = {"ok", "erro", "alerta"}
GENERIC_TITLES = {
    "conclusao", "conclusão", "parecer preliminar", "parecer técnico conclusivo",
    "parecer tecnico conclusivo", "estado atual", "entregas", "referencias",
    "referências", "resultado consolidado", "resultado final",
}

RE_HISTORY_ID = re.compile(r"^HIST-\d{8}-[a-z0-9-]+$")
RE_MSG_ID = re.compile(r"^MSG-(U|IA)-\d{4}$")
RE_TOPIC_ID = re.compile(r"^ASS-\d{4}$")
RE_ANN_ID = re.compile(r"^ANN-\d{4}$")
RE_SUBJECT_KEY = re.compile(r"^[a-z0-9-]+(/[a-z0-9-]+){1,2}$")
RE_NUMBERED_TITLE = re.compile(r"^\d+(\.\d+)*\.?\s+")
RE_ISO_TS = re.compile(r"^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}(:\d{2})?([+-]\d{2}:\d{2}|Z)?$")
RE_ISO_DATE_OR_TS = re.compile(r"^\d{4}-\d{2}-\d{2}(T\d{2}:\d{2}(:\d{2})?([+-]\d{2}:\d{2}|Z)?)?$")
RE_ANCHOR_ASS = re.compile(r'<a\s+id="(assunto-ass-\d{4})"\s*></a>')
RE_ANCHOR_MSG = re.compile(r'<a\s+id="(msg-(?:u|ia)-\d{4})"\s*></a>')


class ValidationReport:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, rule: str, msg: str) -> None:
        self.errors.append(f"[{rule}] {msg}")

    def warn(self, rule: str, msg: str) -> None:
        self.warnings.append(f"[{rule}] {msg}")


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


def check_timestamp_str(val: Any, rule: str, context: str, report: ValidationReport, allow_missing: bool = True, allow_date_only: bool = False) -> None:
    if not isinstance(val, str):
        report.error(rule, f"{context} possui timestamp nao-string ({type(val).__name__}); envolva entre aspas.")
        return
    if allow_missing and val == "[DEFINIR: timestamp ausente]":
        return
    pat = RE_ISO_DATE_OR_TS if allow_date_only else RE_ISO_TS
    if not pat.match(val):
        report.error(rule, f"{context} possui timestamp fora do padrao ISO 8601: '{val}'.")


def load_yaml(path: pathlib.Path, report: ValidationReport, label: str) -> Any:
    if not path.is_file():
        report.error("REG-14", f"Arquivo {label} nao encontrado: {path}")
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:
        report.error("YAML", f"Falha ao fazer parse de {label} ({path}): {exc}")
        return None


def inspect_markdown(md_path: pathlib.Path, report: ValidationReport) -> tuple[set[str], set[str]]:
    ass_anchors: set[str] = set()
    msg_anchors: set[str] = set()
    if not md_path.is_file():
        report.error("REG-14", f"Markdown de origem nao encontrado: {md_path}")
        return msg_anchors, ass_anchors

    lines = md_path.read_text(encoding="utf-8").splitlines()
    in_code = False
    fence = ""
    prev_was_ass_anchor = False

    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            marker = stripped[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
                fence = ""
            prev_was_ass_anchor = False
            continue

        m_ass = RE_ANCHOR_ASS.search(line)
        m_msg = RE_ANCHOR_MSG.search(line)

        if in_code:
            if m_ass or m_msg:
                report.error("ASS-018", f"Ancora dentro de bloco de codigo na linha {lineno} de {md_path.name}.")
            continue

        if m_msg:
            anchor = m_msg.group(1)
            if anchor in msg_anchors:
                report.error("REG-02", f"Ancora de mensagem duplicada no Markdown: {anchor} (linha {lineno}).")
            msg_anchors.add(anchor)
            prev_was_ass_anchor = False
            continue

        if m_ass:
            anchor = m_ass.group(1)
            if stripped != m_ass.group(0):
                report.error("ASS-005", f"Ancora {anchor} nao esta em linha propria (inline) na linha {lineno}.")
            if prev_was_ass_anchor:
                report.error("ASS-019", f"Ancora {anchor} empilhada consecutivamente sem conteudo (linha {lineno}).")
            if anchor in ass_anchors:
                report.error("ASS-004", f"Ancora de assunto duplicada no Markdown: {anchor} (linha {lineno}).")
            ass_anchors.add(anchor)
            prev_was_ass_anchor = True
            continue

        if stripped:
            prev_was_ass_anchor = False

    return msg_anchors, ass_anchors


def validate_index(index_path: pathlib.Path, skip_md: bool = False) -> ValidationReport:
    report = ValidationReport()
    data = load_yaml(index_path, report, "indice YAML")
    if not isinstance(data, dict):
        return report
    data = cast(dict[str, Any], data)

    extra_root = set(data.keys()) - ALLOWED_INDEX_ROOT
    if extra_root:
        report.error("REG-19", f"Chaves raiz nao autorizadas no indice YAML: {sorted(extra_root)}")

    conv = data.get("conversation")
    if not isinstance(conv, dict):
        report.error("REG-15", "Secao 'conversation' ausente ou invalida.")
        return report
    conv = cast(dict[str, Any], conv)

    missing_conv = REQUIRED_CONVERSATION_KEYS - set(conv.keys())
    extra_conv = set(conv.keys()) - ALLOWED_CONVERSATION_KEYS
    if missing_conv:
        report.error("REG-15", f"Campos obrigatorios ausentes em 'conversation': {sorted(missing_conv)}")
    if extra_conv:
        report.error("REG-19", f"Campos nao autorizados em 'conversation': {sorted(extra_conv)}")

    history_id = str(conv.get("history_id", ""))
    if not RE_HISTORY_ID.match(history_id):
        report.error("REG-15", f"history_id invalido: '{history_id}' (esperado HIST-YYYYMMDD-slug).")

    dr = conv.get("date_range")
    if isinstance(dr, dict):
        dr = cast(dict[str, Any], dr)
        for k in ("start", "end"):
            check_timestamp_str(dr.get(k), "REG-03", f"conversation.date_range.{k}", report, allow_missing=False)
    else:
        report.error("REG-15", "conversation.date_range deve ser um objeto com 'start' e 'end'.")

    base_dir = index_path.parent
    md_path = (base_dir / str(conv.get("source_file", ""))).resolve()
    cat_rel = str(conv.get("canonical_catalog", ""))
    cat_path = (base_dir / cat_rel).resolve()

    if skip_md:
        md_msg_anchors, md_ass_anchors = set[str](), set[str]()
    else:
        md_msg_anchors, md_ass_anchors = inspect_markdown(md_path, report)

    # Carrega taxonomia / catalogo previamente para detectar copia de definition em sustains
    cat_data = load_yaml(cat_path, report, "taxonomia/catalogo")
    cat_defs_norm: set[str] = set()
    cat_keys: set[str] = set()
    cat_is_legacy = False
    if isinstance(cat_data, dict):
        cat_data = cast(dict[str, Any], cat_data)
        extra_cat = set(cat_data.keys()) - ALLOWED_TAXONOMY_ROOT
        if extra_cat:
            report.error("REG-19", f"Chaves raiz nao autorizadas em {cat_path.name}: {sorted(extra_cat)}")
        if cat_data.get("system") != conv.get("system"):
            report.error("REG-18", f"Campo 'system' de {cat_path.name} diverge de conversation.system.")
        if not isinstance(cat_data.get("updated"), str):
            report.error("REG-18", f"Campo 'updated' de {cat_path.name} deve ser string entre aspas.")
        for idx, subj in enumerate(cat_data.get("subjects") or [], start=1):
            if not isinstance(subj, dict):
                report.error("REG-18", f"Entrada subjects[{idx}] invalida em {cat_path.name}.")
                continue
            subj = cast(dict[str, Any], subj)
            if "occurrences" in subj:
                cat_is_legacy = True
                extra_s = set(subj.keys()) - ALLOWED_LEGACY_SUBJECT_KEYS
            else:
                extra_s = set(subj.keys()) - ALLOWED_TAXONOMY_SUBJECT_KEYS
            if extra_s:
                report.error("REG-19", f"Campos nao autorizados em subjects[{idx}] de {cat_path.name}: {sorted(extra_s)}")
            sk = str(subj.get("subject_key", ""))
            if not RE_SUBJECT_KEY.match(sk):
                report.error("ASS-014", f"subject_key invalida em {cat_path.name}: '{sk}'.")
            cat_keys.add(sk)
            defn = str(subj.get("definition", "")).strip().rstrip(".").lower()
            if defn:
                cat_defs_norm.add(defn)
            for oidx, occ in enumerate(subj.get("occurrences") or [], start=1):
                if isinstance(occ, dict):
                    occ = cast(dict[str, Any], occ)
                    extra_o = set(occ.keys()) - ALLOWED_OCCURRENCE_KEYS
                    if extra_o:
                        report.error("REG-19", f"Campos nao autorizados em occurrences[{oidx}] de '{sk}': {sorted(extra_o)}")
                    check_timestamp_str(occ.get("timestamp"), "REG-03", f"catalogo.{sk}.occurrences[{oidx}]", report)

    # Mensagens
    messages = cast(list[Any], data.get("messages") or [])
    msg_ids: set[str] = set()
    for idx, msg in enumerate(messages, start=1):
        if not isinstance(msg, dict):
            report.error("REG-02", f"Mensagem #{idx} invalida.")
            continue
        msg = cast(dict[str, Any], msg)
        extra_m = set(msg.keys()) - ALLOWED_MESSAGE_KEYS
        missing_m = ALLOWED_MESSAGE_KEYS - set(msg.keys())
        if extra_m:
            report.error("REG-19", f"Campos nao autorizados em messages[{idx}]: {sorted(extra_m)}")
        if missing_m:
            report.error("REG-03", f"Campos obrigatorios ausentes em messages[{idx}]: {sorted(missing_m)}")
        mid = str(msg.get("id", ""))
        if not RE_MSG_ID.match(mid):
            report.error("REG-02", f"ID de mensagem invalido: '{mid}'.")
        elif mid in msg_ids:
            report.error("REG-02", f"ID de mensagem duplicado: '{mid}'.")
        msg_ids.add(mid)
        check_timestamp_str(msg.get("timestamp"), "REG-03", f"messages[{mid}]", report)
        if not skip_md and md_msg_anchors and mid.lower() not in md_msg_anchors:
            report.error("REG-14", f"Ancora '{mid.lower()}' da mensagem {mid} nao encontrada em {md_path.name}.")

    for msg in messages:
        if isinstance(msg, dict):
            msg = cast(dict[str, Any], msg)
            rt = msg.get("reply_to")
            if rt is not None and rt not in msg_ids:
                report.error("REG-04", f"Mensagem {msg.get('id')} aponta reply_to inexistente: '{rt}'.")

    # Topics
    topics = cast(list[Any], data.get("topics") or [])
    topic_ids: set[str] = set()
    topic_by_id: dict[str, dict[str, Any]] = {}
    used_ass_anchors: set[str] = set()
    used_subject_keys: set[str] = set()

    for idx, topic in enumerate(topics, start=1):
        if not isinstance(topic, dict):
            report.error("ASS-007", f"Topic #{idx} invalido.")
            continue
        topic = cast(dict[str, Any], topic)
        tid = str(topic.get("topic_id", f"#{idx}"))
        extra_t = set(topic.keys()) - ALLOWED_TOPIC_KEYS
        missing_t = REQUIRED_TOPIC_KEYS - set(topic.keys())
        if extra_t:
            report.error("ASS-020", f"Campos nao autorizados em topics[{tid}]: {sorted(extra_t)}")
        if missing_t:
            report.error("ASS-020", f"Campos obrigatorios ausentes em topics[{tid}]: {sorted(missing_t)}")
        if not RE_TOPIC_ID.match(tid):
            report.error("ASS-004", f"topic_id invalido: '{tid}'.")
        elif tid in topic_ids:
            report.error("ASS-004", f"topic_id duplicado: '{tid}'.")
        topic_ids.add(tid)
        topic_by_id[tid] = topic

        if topic.get("history_id") != history_id:
            report.error("ASS-008", f"{tid} possui history_id divergente de conversation.history_id.")
        if topic.get("message_id") not in msg_ids:
            report.error("ASS-008", f"{tid} aponta message_id inexistente: '{topic.get('message_id')}'.")
        check_timestamp_str(topic.get("timestamp"), "REG-03", f"topics[{tid}]", report)

        skey = str(topic.get("subject_key", ""))
        if not RE_SUBJECT_KEY.match(skey):
            report.error("ASS-014", f"{tid} possui subject_key invalida: '{skey}'.")
        else:
            used_subject_keys.add(skey)

        stitle = str(topic.get("semantic_title", "")).strip()
        if RE_NUMBERED_TITLE.match(stitle):
            report.error("ASS-013", f"{tid} possui semantic_title iniciado por numeracao posicional: '{stitle}'.")
        if stitle.lower() in GENERIC_TITLES:
            report.error("ASS-013", f"{tid} possui semantic_title generico proibido: '{stitle}'.")

        role = str(topic.get("epistemic_role", ""))
        if role not in VALID_EPISTEMIC_ROLES:
            report.error("ASS-016", f"{tid} possui epistemic_role invalido: '{role}'.")
        estatus = str(topic.get("epistemic_status", ""))
        if estatus not in VALID_EPISTEMIC_STATUS:
            report.error("ASS-016", f"{tid} possui epistemic_status invalido: '{estatus}'.")

        if not str(topic.get("claim", "")).strip():
            report.error("ASS-016", f"{tid} possui claim vazio.")

        sustains = topic.get("sustains")
        if not isinstance(sustains, list):
            report.error("ASS-016", f"{tid} deve declarar 'sustains' nao vazio (exceto quando epistemic_role == questiona).")
        elif not sustains and role != "questiona":
            report.error("ASS-016", f"{tid} deve declarar 'sustains' nao vazio (exceto quando epistemic_role == questiona).")
        else:
            sustains = cast(list[Any], sustains)
            for sidx, sitem in enumerate(sustains, start=1):
                if not isinstance(sitem, dict):
                    report.error("ASS-020", f"{tid}.sustains[{sidx}] deve conter exatamente 'target' e 'relation'.")
                    continue
                sitem = cast(dict[str, Any], sitem)
                if set(sitem.keys()) != ALLOWED_SUSTAIN_KEYS:
                    report.error("ASS-020", f"{tid}.sustains[{sidx}] deve conter exatamente 'target' e 'relation'.")
                    continue
                tgt_norm = str(sitem.get("target", "")).strip().rstrip(".").lower()
                if tgt_norm in cat_defs_norm:
                    report.error("ASS-016", f"{tid}.sustains[{sidx}] copia a definicao da taxonomia em vez de apontar ID ou objeto concreto.")

        sref = topic.get("source_ref")
        if isinstance(sref, dict):
            sref = cast(dict[str, Any], sref)
            if set(sref.keys()) != ALLOWED_TOPIC_SREF_KEYS:
                report.error("ASS-020", f"{tid}.source_ref deve conter exatamente {sorted(ALLOWED_TOPIC_SREF_KEYS)}.")
            anchor = str(sref.get("anchor", ""))
            used_ass_anchors.add(anchor)
            if not skip_md and md_ass_anchors and anchor not in md_ass_anchors:
                report.error("ASS-005", f"{tid} aponta ancora inexistente no Markdown: '{anchor}'.")
            if not str(sref.get("structural_path", "")).strip():
                report.error("ASS-008", f"{tid} nao informa source_ref.structural_path.")
            if not str(sref.get("locator", "")).strip():
                report.error("ASS-008", f"{tid} nao informa source_ref.locator.")
        else:
            report.error("ASS-008", f"{tid} possui source_ref invalido.")

        rels = topic.get("relations")
        if not isinstance(rels, list):
            report.error("ASS-017", f"{tid}.relations deve ser uma lista.")
        else:
            rels = cast(list[Any], rels)
            for ridx, rel in enumerate(rels, start=1):
                if not isinstance(rel, dict):
                    report.error("ASS-020", f"{tid}.relations[{ridx}] deve conter exatamente {sorted(ALLOWED_TOPIC_REL_KEYS)}.")
                    continue
                rel = cast(dict[str, Any], rel)
                if set(rel.keys()) != ALLOWED_TOPIC_REL_KEYS:
                    report.error("ASS-020", f"{tid}.relations[{ridx}] deve conter exatamente {sorted(ALLOWED_TOPIC_REL_KEYS)}.")
                    continue
                rtype = str(rel.get("relation", ""))
                if rtype == "mesmo_assunto":
                    report.error("ASS-017", f"{tid}.relations[{ridx}] usa 'mesmo_assunto' (proibido; agrupamento pertence ao indice SQLite).")
                elif rtype not in VALID_RELATION_TYPES:
                    report.error("ASS-017", f"{tid}.relations[{ridx}] usa tipo de relacao invalido: '{rtype}'.")

    # Verifica alvos locais de topics[].relations
    for tid, topic in topic_by_id.items():
        for ridx, rel in enumerate(cast(list[Any], topic.get("relations") or []), start=1):
            if isinstance(rel, dict):
                rel = cast(dict[str, Any], rel)
                if rel.get("target_history") == history_id:
                    tt = str(rel.get("target_topic", ""))
                    if tt not in topic_by_id:
                        report.error("ASS-017", f"{tid}.relations[{ridx}] aponta target_topic local inexistente: '{tt}'.")

    if not skip_md:
        orphan_anchors = md_ass_anchors - used_ass_anchors
        if orphan_anchors:
            report.error("ASS-007", f"Ancoras no Markdown sem registro em topics: {sorted(orphan_anchors)}")

    # Annotations
    annotations = cast(list[Any], data.get("annotations") or [])
    ann_ids: set[str] = set()
    claims_set = {
        str(cast(dict[str, Any], t).get("claim", "")).strip()
        for t in topics
        if isinstance(t, dict)
    }

    if len(topics) > 10 and len(annotations) == len(topics):
        report.error("REG-07", f"Espelhamento mecanico 1:1 detectado: {len(annotations)} annotations para {len(topics)} topics.")

    for idx, ann in enumerate(annotations, start=1):
        if not isinstance(ann, dict):
            report.error("REG-05", f"Annotation #{idx} invalida.")
            continue
        ann = cast(dict[str, Any], ann)
        aid = str(ann.get("annotation_id", f"#{idx}"))
        extra_a = set(ann.keys()) - ALLOWED_ANNOTATION_KEYS
        missing_a = REQUIRED_ANNOTATION_KEYS - set(ann.keys())
        if extra_a:
            report.error("REG-19", f"Campos nao autorizados em annotations[{aid}]: {sorted(extra_a)}")
        if missing_a:
            report.error("REG-16", f"Campos obrigatorios ausentes em annotations[{aid}]: {sorted(missing_a)}")
        if not RE_ANN_ID.match(aid):
            report.error("REG-02", f"annotation_id invalido: '{aid}'.")
        elif aid in ann_ids:
            report.error("REG-02", f"annotation_id duplicado: '{aid}'.")
        ann_ids.add(aid)

        if ann.get("message_id") not in msg_ids:
            report.error("REG-05", f"{aid} aponta message_id inexistente: '{ann.get('message_id')}'.")

        asref = ann.get("source_ref")
        if isinstance(asref, dict):
            asref = cast(dict[str, Any], asref)
            if set(asref.keys()) != ALLOWED_ANN_SREF_KEYS:
                report.error("REG-05", f"{aid}.source_ref deve conter exatamente {sorted(ALLOWED_ANN_SREF_KEYS)}.")
            elif not str(asref.get("excerpt", "")).strip():
                report.error("REG-05", f"{aid}.source_ref.excerpt vazio.")
        else:
            report.error("REG-05", f"{aid}.source_ref deve ser objeto estruturado {sorted(ALLOWED_ANN_SREF_KEYS)}.")

        atype = str(ann.get("type", ""))
        if atype not in VALID_ANNOTATION_TYPES:
            report.error("REG-08", f"{aid} possui type invalido: '{atype}'.")

        stmt = str(ann.get("statement", "")).strip()
        if not stmt:
            report.error("REG-07", f"{aid} possui statement vazio.")
        elif stmt in claims_set:
            report.warn("REG-07", f"{aid} possui statement identico ao claim de um topic.")

        tids: Any = ann.get("topic_ids") or []
        skeys = cast(list[Any], ann.get("subject_keys") or [])
        if not isinstance(tids, list) or not tids:
            report.error("REG-16", f"{aid} deve vincular ao menos um topic_id em topic_ids.")
        else:
            tids = cast(list[Any], tids)
            cited_skeys: set[str] = set()
            for tid in tids:
                if tid not in topic_by_id:
                    report.error("REG-16", f"{aid} referencia topic_id inexistente: '{tid}'.")
                else:
                    cited_skeys.add(str(topic_by_id[tid].get("subject_key", "")))
            for sk in skeys:
                if sk not in cited_skeys:
                    report.error("REG-16", f"{aid} declara subject_key '{sk}' ausente nos topic_ids citados.")

        if atype in {"avaliacao", "verificacao", "validacao", "decisao", "regra"}:
            if ann.get("epistemic_status") not in VALID_EPISTEMIC_STATUS:
                report.error("REG-17", f"{aid} ({atype}) exige epistemic_status valido.")
            if not isinstance(ann.get("supported_by"), list) or not ann.get("supported_by"):
                report.error("REG-17", f"{aid} ({atype}) exige supported_by nao vazio.")

        if atype == "decisao":
            for req_field in ("decisor", "condicao", "data", "estado_aprovacao"):
                if not ann.get(req_field):
                    report.error("REG-10", f"Decisao {aid} sem campo obrigatorio '{req_field}'.")
            check_timestamp_str(ann.get("data"), "REG-10", f"annotations[{aid}].data", report, allow_missing=False, allow_date_only=True)
            if ann.get("estado_aprovacao") not in DECISION_STATES:
                report.error("REG-10", f"Decisao {aid} com estado_aprovacao invalido: '{ann.get('estado_aprovacao')}'.")

    for ann in annotations:
        if isinstance(ann, dict):
            ann = cast(dict[str, Any], ann)
            aid = str(ann.get("annotation_id", ""))
            for r in cast(list[Any], ann.get("relations") or []):
                rs = str(r)
                if "#" not in rs and rs not in ann_ids:
                    report.error("REG-14", f"Anotacao {aid} referencia anotacao local inexistente: '{rs}'.")

    # Verification
    ver = data.get("verification")
    if not isinstance(ver, dict):
        report.error("REG-19", "Secao 'verification' ausente ou invalida.")
    else:
        ver = cast(dict[str, Any], ver)
        extra_v = set(ver.keys()) - ALLOWED_VERIFICATION_KEYS
        missing_v = ALLOWED_VERIFICATION_KEYS - set(ver.keys())
        if extra_v:
            report.error("REG-19", f"Campos nao autorizados em verification: {sorted(extra_v)}")
        if missing_v:
            report.error("REG-19", f"Campos obrigatorios ausentes em verification: {sorted(missing_v)}")
        check_timestamp_str(ver.get("validated_at"), "REG-03", "verification.validated_at", report, allow_missing=False)
        if ver.get("status") not in VERIFICATION_STATUS:
            report.error("REG-19", f"verification.status invalido: '{ver.get('status')}'.")
        checks = ver.get("checks")
        if not isinstance(checks, list) or not checks:
            report.error("REG-19", "verification.checks deve ser uma lista nao vazia.")
        else:
            checks = cast(list[Any], checks)
            for cidx, chk in enumerate(checks, start=1):
                if not isinstance(chk, dict):
                    report.error("REG-19", f"verification.checks[{cidx}] deve conter exatamente {sorted(ALLOWED_CHECK_KEYS)}.")
                else:
                    chk = cast(dict[str, Any], chk)
                    if set(chk.keys()) != ALLOWED_CHECK_KEYS:
                        report.error("REG-19", f"verification.checks[{cidx}] deve conter exatamente {sorted(ALLOWED_CHECK_KEYS)}.")
                    elif chk.get("result") not in CHECK_RESULTS:
                        report.error("REG-19", f"verification.checks[{cidx}].result invalido: '{chk.get('result')}'.")

    # Consistencia com taxonomia / catalogo legado
    if isinstance(cat_data, dict):
        cat_data = cast(dict[str, Any], cat_data)
        missing_in_cat = used_subject_keys - cat_keys
        if missing_in_cat:
            report.error("REG-18", f"subject_keys usadas no indice e ausentes em {cat_path.name}: {sorted(missing_in_cat)}")
        if cat_is_legacy:
            cat_occs: dict[str, tuple[str, Any, Any]] = {}
            for subj in cast(list[Any], cat_data.get("subjects") or []):
                if not isinstance(subj, dict):
                    continue
                subj = cast(dict[str, Any], subj)
                sk = str(subj.get("subject_key", ""))
                for occ in cast(list[Any], subj.get("occurrences") or []):
                    if isinstance(occ, dict):
                        occ = cast(dict[str, Any], occ)
                        if occ.get("history_id") == history_id:
                            cat_occs[str(occ.get("topic_id", ""))] = (
                                sk,
                                occ.get("timestamp"),
                                occ.get("epistemic_role"),
                            )
            missing_occ = set(topic_by_id.keys()) - set(cat_occs.keys())
            extra_occ = set(cat_occs.keys()) - set(topic_by_id.keys())
            if missing_occ:
                report.error("REG-18", f"Topics ausentes nas occurrences do catalogo legado: {sorted(missing_occ)[:10]}")
            if extra_occ:
                report.error("REG-18", f"Occurrences orfas no catalogo legado para {history_id}: {sorted(extra_occ)[:10]}")
            for tid in sorted(set(topic_by_id.keys()) & set(cat_occs.keys())):
                t = topic_by_id[tid]
                if (t.get("subject_key"), t.get("timestamp"), t.get("epistemic_role")) != cat_occs[tid]:
                    report.error("REG-18", f"Dessincronismo entre {tid} no indice e no catalogo legado.")

    return report


def print_report(path: pathlib.Path, report: ValidationReport) -> int:
    print(f"=== {path} ===")
    if report.warnings:
        print(f"ALERTAS ({len(report.warnings)}):")
        for w in report.warnings:
            print(f"  - {w}")
    if report.errors:
        print(f"ERROS ({len(report.errors)}):")
        for e in report.errors:
            print(f"  - {e}")
        print("RESULTADO: REPROVADO")
        return 1
    print("RESULTADO: APROVADO (0 erros)")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Validador de registros de historicos (Guia Unificado v2.0.0).")
    parser.add_argument("target", nargs="?", help="Caminho para um arquivo registro-*.yml ou registro-historico-mensagens.yml.")
    parser.add_argument("--all", dest="all_root", help="Valida todos os arquivos de registro sob o diretorio informado.")
    parser.add_argument("--skip-md", action="store_true", help="Ignora inspecao do Markdown (uso apenas em testes isolados de YAML).")
    args = parser.parse_args()

    if args.all_root:
        root = pathlib.Path(args.all_root).resolve()
        if not root.is_dir():
            print(f"ERRO [ENV]: Diretorio nao encontrado: {root}", file=sys.stderr)
            return 2
        files = discover_history_files(root)
        if not files:
            print(f"ERRO [REG-14]: Nenhum arquivo de registro encontrado em {root}", file=sys.stderr)
            return 1
        exit_code = 0
        for f in files:
            rc = print_report(f, validate_index(f, skip_md=args.skip_md))
            exit_code = max(exit_code, rc)
        return exit_code

    if not args.target:
        parser.print_help()
        return 2

    target_path = pathlib.Path(args.target).resolve()
    return print_report(target_path, validate_index(target_path, skip_md=args.skip_md))


if __name__ == "__main__":
    sys.exit(main())
