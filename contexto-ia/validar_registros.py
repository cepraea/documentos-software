#!/usr/bin/env python3
"""Validador automatizado de conformidade para GUIA-001 (v0.4.0) e GUIA-002 (v1.3.0).

Uso:
    python3 validar_registros.py "caminho/para/registro-historico-mensagens.yml"
"""

from __future__ import annotations

import pathlib
import re
import sys
from typing import Any

try:
    import yaml
except ImportError:
    print("ERRO: PyYAML nao instalado. Instale com: pip install pyyaml", file=sys.stderr)
    sys.exit(2)


ALLOWED_INDEX_ROOT = {"conversation", "messages", "topics", "annotations", "verification"}
ALLOWED_CONVERSATION_KEYS = {
    "history_id",
    "system",
    "title",
    "source_url",
    "date_range",
    "source_file",
    "canonical_catalog",
    "subject",
    "scope",
    "objective_current",
    "objective_evolution",
}
REQUIRED_CONVERSATION_KEYS = {
    "history_id",
    "system",
    "title",
    "source_url",
    "date_range",
    "source_file",
    "canonical_catalog",
}
ALLOWED_MESSAGE_KEYS = {"id", "speaker", "source_ref", "timestamp", "reply_to", "content_ref"}
ALLOWED_TOPIC_KEYS = {
    "topic_id",
    "history_id",
    "message_id",
    "timestamp",
    "subject_key",
    "canonical_path",
    "semantic_title",
    "epistemic_role",
    "epistemic_status",
    "claim",
    "sustains",
    "source_ref",
    "relations",
}
REQUIRED_TOPIC_KEYS = ALLOWED_TOPIC_KEYS - {"canonical_path"}
ALLOWED_TOPIC_RELATION_KEYS = {"target_history", "target_topic", "relation"}
ALLOWED_ANNOTATION_KEYS = {
    "annotation_id",
    "message_id",
    "topic_ids",
    "subject_keys",
    "type",
    "statement",
    "source_ref",
    "status",
    "epistemic_status",
    "supported_by",
    "relations",
    "limitacao",
    "decisor",
    "condicao",
    "data",
    "estado_aprovacao",
}
REQUIRED_ANNOTATION_KEYS = {
    "annotation_id",
    "message_id",
    "topic_ids",
    "subject_keys",
    "type",
    "statement",
    "source_ref",
    "status",
    "relations",
}
ALLOWED_ANNOTATION_SOURCE_REF_KEYS = {"path", "anchor", "locator", "excerpt"}
ALLOWED_VERIFICATION_KEYS = {"validated_at", "validator", "responsible", "status", "checks"}
ALLOWED_CHECK_KEYS = {"check_id", "name", "result", "evidence"}
ALLOWED_CATALOG_ROOT = {"system", "updated", "subjects"}
ALLOWED_SUBJECT_KEYS = {"subject_key", "definition", "aliases", "occurrences"}
ALLOWED_OCCURRENCE_KEYS = {"history_id", "topic_id", "timestamp", "epistemic_role"}

VALID_ANNOTATION_TYPES = {
    "assunto",
    "escopo",
    "objetivo",
    "necessidade",
    "problema",
    "regra",
    "acao",
    "criterio_aceitacao",
    "decisao",
    "avaliacao",
    "verificacao",
    "validacao",
}
VALID_EPISTEMIC_ROLES = {
    "define",
    "delimita",
    "especifica",
    "propoe",
    "fundamenta",
    "evidencia",
    "verifica",
    "valida",
    "contesta",
    "restringe",
    "decide",
    "substitui",
    "questiona",
}
VALID_EPISTEMIC_STATUS = {
    "fato_documentado",
    "evidencia_observavel",
    "hipotese",
    "proposta_ia",
    "avaliacao_ia",
    "decisao_humana",
    "regra_usuario",
    "lacuna_aberta",
}
VALID_TOPIC_RELATIONS = {
    "detalha",
    "fundamenta",
    "contesta",
    "revisa",
    "substitui",
    "evidencia",
    "valida",
    "depende_de",
}
DECISION_STATES = {"proposta", "pendente", "aceita", "rejeitada", "substituida"}
VERIFICATION_STATUS = {"aprovado", "reprovado", "pendente"}
CHECK_RESULTS = {"ok", "erro", "alerta"}
GENERIC_TITLES = {
    "conclusao",
    "conclusão",
    "parecer preliminar",
    "parecer técnico conclusivo",
    "parecer tecnico conclusivo",
    "estado atual",
    "entregas",
    "referencias",
    "referências",
    "resultado consolidado",
    "resultado final",
}

RE_HISTORY_ID = re.compile(r"^HIST-\d{8}-[a-z0-9-]+$")
RE_MSG_ID = re.compile(r"^MSG-(U|IA)-\d{4}$")
RE_TOPIC_ID = re.compile(r"^ASS-\d{4}$")
RE_ANN_ID = re.compile(r"^ANN-\d{4}$")
RE_SUBJECT_KEY = re.compile(r"^[a-z0-9-]+(/[a-z0-9-]+){1,2}$")
RE_NUMBERED_TITLE = re.compile(r"^\d+(\.\d+)*\.?\s+")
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


def load_yaml(path: pathlib.Path, report: ValidationReport, label: str) -> Any:
    if not path.is_file():
        report.error("REG-14", f"Arquivo {label} nao encontrado: {path}")
        return None
    try:
        return yaml.safe_load(path.read_text(encoding="utf-8"))
    except Exception as exc:
        report.error("YAML", f"Falha ao fazer parse de {label} ({path}): {exc}")
        return None


def check_timestamp_is_str(value: Any, rule: str, context: str, report: ValidationReport) -> None:
    if not isinstance(value, str) or not value.strip():
        report.error(
            rule,
            f"{context} possui timestamp invalido ou sem aspas (tipo={type(value).__name__}); deve ser string ISO 8601 entre aspas.",
        )


def inspect_markdown(md_path: pathlib.Path, report: ValidationReport) -> tuple[set[str], set[str]]:
    ass_anchors: set[str] = set()
    msg_anchors: set[str] = set()
    if not md_path.is_file():
        report.error("REG-14", f"Markdown de origem nao encontrado: {md_path}")
        return ass_anchors, msg_anchors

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
                report.error("ASS-018", f"Ancora inserida dentro de bloco de codigo na linha {lineno} de {md_path.name}.")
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
                report.error("ASS-019", f"Ancora {anchor} empilhada consecutivamente sem conteudo entre ancoras (linha {lineno}).")
            if anchor in ass_anchors:
                report.error("ASS-004", f"Ancora de assunto duplicada no Markdown: {anchor} (linha {lineno}).")
            ass_anchors.add(anchor)
            prev_was_ass_anchor = True
            continue

        if stripped:
            prev_was_ass_anchor = False

    return msg_anchors, ass_anchors


def validate_index(index_path: pathlib.Path) -> int:
    report = ValidationReport()
    data = load_yaml(index_path, report, "indice YAML")
    if not isinstance(data, dict):
        return print_report(report)

    # 1. Schema fechado na raiz
    extra_root = set(data.keys()) - ALLOWED_INDEX_ROOT
    if extra_root:
        report.error("REG-19", f"Chaves raiz nao autorizadas no indice YAML: {sorted(extra_root)}")

    conv = data.get("conversation")
    if not isinstance(conv, dict):
        report.error("REG-15", "Secao 'conversation' ausente ou invalida.")
        return print_report(report)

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
        check_timestamp_is_str(dr.get("start"), "REG-03", "conversation.date_range.start", report)
        check_timestamp_is_str(dr.get("end"), "REG-03", "conversation.date_range.end", report)

    base_dir = index_path.parent
    md_path = (base_dir / str(conv.get("source_file", ""))).resolve()
    cat_path = (base_dir / str(conv.get("canonical_catalog", ""))).resolve()

    # Carrega o catalogo antecipadamente para validar definitions em sustains e sincronismo
    cat_data = load_yaml(cat_path, report, "catalogo canonico")
    cat_definitions: set[str] = set()
    cat_keys: set[str] = set()
    cat_occ_map: dict[str, tuple[str, Any, str]] = {}

    if isinstance(cat_data, dict):
        extra_cat = set(cat_data.keys()) - ALLOWED_CATALOG_ROOT
        if extra_cat:
            report.error("REG-19", f"Chaves raiz nao autorizadas no catalogo canonico: {sorted(extra_cat)}")
        if cat_data.get("system") != conv.get("system"):
            report.error("REG-18", "Campo 'system' do catalogo diverge de conversation.system.")
        check_timestamp_is_str(cat_data.get("updated"), "REG-03", "catalogo.updated", report)

        for idx, subj in enumerate(cat_data.get("subjects") or [], start=1):
            if not isinstance(subj, dict):
                report.error("REG-18", f"Entrada subjects[{idx}] invalida no catalogo.")
                continue
            extra_s = set(subj.keys()) - ALLOWED_SUBJECT_KEYS
            if extra_s:
                report.error("REG-19", f"Campos nao autorizados em subjects[{idx}] no catalogo: {sorted(extra_s)}")
            skey = str(subj.get("subject_key", ""))
            cat_keys.add(skey)
            defn = str(subj.get("definition", "")).strip()
            if defn:
                cat_definitions.add(defn.rstrip(".").lower())

            for oidx, occ in enumerate(subj.get("occurrences") or [], start=1):
                if not isinstance(occ, dict):
                    report.error("REG-18", f"Ocorrencia occurrences[{oidx}] de '{skey}' invalida.")
                    continue
                extra_o = set(occ.keys()) - ALLOWED_OCCURRENCE_KEYS
                if extra_o:
                    report.error(
                        "REG-19",
                        f"Campos nao autorizados em occurrences[{oidx}] de '{skey}' no catalogo: {sorted(extra_o)}",
                    )
                check_timestamp_is_str(
                    occ.get("timestamp"),
                    "REG-03",
                    f"catalogo.subjects['{skey}'].occurrences[{oidx}]",
                    report,
                )
                if occ.get("history_id") == history_id:
                    tid = str(occ.get("topic_id", ""))
                    if tid in cat_occ_map:
                        report.error("REG-18", f"Ocorrencia duplicada no catalogo para {history_id}#{tid}.")
                    cat_occ_map[tid] = (skey, occ.get("timestamp"), str(occ.get("epistemic_role", "")))

    md_msg_anchors, md_ass_anchors = inspect_markdown(md_path, report)

    # 2. Mensagens
    messages = data.get("messages") or []
    msg_ids: set[str] = set()
    for idx, msg in enumerate(messages, start=1):
        if not isinstance(msg, dict):
            report.error("REG-02", f"Mensagem #{idx} invalida.")
            continue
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
        check_timestamp_is_str(msg.get("timestamp"), "REG-03", f"messages[{mid}]", report)

        expected_anchor = mid.lower()
        if md_msg_anchors and expected_anchor not in md_msg_anchors:
            report.error("REG-14", f"Ancora '{expected_anchor}' da mensagem {mid} nao encontrada em {md_path.name}.")

    for msg in messages:
        if isinstance(msg, dict):
            reply_to = msg.get("reply_to")
            if reply_to is not None and reply_to not in msg_ids:
                report.error("REG-04", f"Mensagem {msg.get('id')} aponta reply_to inexistente: '{reply_to}'.")

    # 3. Topics (GUIA-001)
    topics = data.get("topics") or []
    topic_ids: set[str] = set()
    topic_by_id: dict[str, dict[str, Any]] = {}
    used_ass_anchors: set[str] = set()
    used_subject_keys: set[str] = set()

    for idx, topic in enumerate(topics, start=1):
        if not isinstance(topic, dict):
            report.error("ASS-007", f"Topic #{idx} invalido.")
            continue
        extra_t = set(topic.keys()) - ALLOWED_TOPIC_KEYS
        missing_t = REQUIRED_TOPIC_KEYS - set(topic.keys())
        if extra_t:
            report.error("ASS-020", f"Campos nao autorizados em topics[{idx}] ({topic.get('topic_id')}): {sorted(extra_t)}")
        if missing_t:
            report.error("ASS-020", f"Campos obrigatorios ausentes em topics[{idx}] ({topic.get('topic_id')}): {sorted(missing_t)}")

        tid = str(topic.get("topic_id", ""))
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
        check_timestamp_is_str(topic.get("timestamp"), "ASS-008", f"topics[{tid}]", report)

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

        claim = str(topic.get("claim", "")).strip()
        if not claim:
            report.error("ASS-016", f"{tid} possui claim vazio.")

        sustains = topic.get("sustains")
        if not isinstance(sustains, list) or (not sustains and role != "questiona"):
            report.error("ASS-016", f"{tid} deve declarar 'sustains' nao vazio (exceto quando epistemic_role == questiona).")
        elif isinstance(sustains, list):
            for sitem in sustains:
                if isinstance(sitem, dict):
                    tgt = str(sitem.get("target", "")).strip()
                    if tgt.rstrip(".").lower() in cat_definitions:
                        report.error(
                            "ASS-016",
                            f"{tid} copia a definicao generica do catalogo em sustains[].target: '{tgt}'.",
                        )

        sref = topic.get("source_ref")
        if isinstance(sref, dict):
            anchor = str(sref.get("anchor", ""))
            used_ass_anchors.add(anchor)
            if md_ass_anchors and anchor not in md_ass_anchors:
                report.error("ASS-005", f"{tid} aponta ancora inexistente no Markdown: '{anchor}'.")
            if not str(sref.get("structural_path", "")).strip():
                report.error("ASS-008", f"{tid} nao informa source_ref.structural_path.")
            if not str(sref.get("locator", "")).strip():
                report.error("ASS-008", f"{tid} nao informa source_ref.locator.")
        else:
            report.error("ASS-008", f"{tid} possui source_ref invalido.")

    # Validar relations de topics (proibir mesmo_assunto e conferir destinos locais)
    for tid, topic in topic_by_id.items():
        rels = topic.get("relations")
        if not isinstance(rels, list):
            report.error("ASS-017", f"{tid} possui campo 'relations' invalido.")
            continue
        for ridx, rel in enumerate(rels, start=1):
            if not isinstance(rel, dict):
                report.error("ASS-017", f"{tid}.relations[{ridx}] deve ser objeto.")
                continue
            extra_r = set(rel.keys()) - ALLOWED_TOPIC_RELATION_KEYS
            missing_r = ALLOWED_TOPIC_RELATION_KEYS - set(rel.keys())
            if extra_r or missing_r:
                report.error("ASS-017", f"{tid}.relations[{ridx}] fora do schema (esperado target_history, target_topic, relation).")
                continue
            rtype = str(rel.get("relation", ""))
            if rtype == "mesmo_assunto":
                report.error("ASS-017", f"{tid}.relations[{ridx}] usa 'mesmo_assunto' (proibido; agrupamento pertence ao catalogo).")
            elif rtype not in VALID_TOPIC_RELATIONS:
                report.error("ASS-017", f"{tid}.relations[{ridx}] possui tipo de relacao invalido: '{rtype}'.")
            if rel.get("target_history") == history_id and rel.get("target_topic") not in topic_by_id:
                report.error("REG-14", f"{tid}.relations[{ridx}] aponta target_topic local inexistente: '{rel.get('target_topic')}'.")

    orphan_anchors = md_ass_anchors - used_ass_anchors
    if orphan_anchors:
        report.error("ASS-007", f"Ancoras de assunto presentes no Markdown sem registro em topics: {sorted(orphan_anchors)}")

    # Sincronismo 1:1 de topics com occurrences no catalogo
    if isinstance(cat_data, dict):
        missing_in_cat = used_subject_keys - cat_keys
        if missing_in_cat:
            report.error("REG-18", f"subject_keys usadas no indice e ausentes no catalogo: {sorted(missing_in_cat)}")

        for tid, topic in topic_by_id.items():
            if tid not in cat_occ_map:
                report.error("REG-18", f"Topic {tid} ausente em occurrences do catalogo para {history_id}.")
            else:
                c_skey, c_ts, c_role = cat_occ_map[tid]
                if c_skey != topic.get("subject_key"):
                    report.error("REG-18", f"{tid}: subject_key diverge entre indice ('{topic.get('subject_key')}') e catalogo ('{c_skey}').")
                if c_ts != topic.get("timestamp"):
                    report.error("REG-18", f"{tid}: timestamp diverge entre indice ('{topic.get('timestamp')}') e catalogo ('{c_ts}').")
                if c_role != topic.get("epistemic_role"):
                    report.error("REG-18", f"{tid}: epistemic_role diverge entre indice ('{topic.get('epistemic_role')}') e catalogo ('{c_role}').")

        extra_in_cat = set(cat_occ_map.keys()) - set(topic_by_id.keys())
        if extra_in_cat:
            report.error("REG-18", f"Ocorrencias no catalogo para {history_id} sem topic correspondente no indice: {sorted(extra_in_cat)}")

    # 4. Annotations (GUIA-002)
    annotations = data.get("annotations") or []
    ann_ids: set[str] = set()
    claims_set = {str(t.get("claim", "")).strip() for t in topics if isinstance(t, dict)}

    if len(topics) > 10 and len(annotations) == len(topics):
        report.error(
            "REG-07",
            f"Espelhamento mecanico 1:1 detectado: {len(annotations)} annotations para {len(topics)} topics.",
        )

    for idx, ann in enumerate(annotations, start=1):
        if not isinstance(ann, dict):
            report.error("REG-05", f"Annotation #{idx} invalida.")
            continue
        extra_a = set(ann.keys()) - ALLOWED_ANNOTATION_KEYS
        missing_a = REQUIRED_ANNOTATION_KEYS - set(ann.keys())
        if extra_a:
            report.error("REG-19", f"Campos nao autorizados em annotations[{idx}] ({ann.get('annotation_id')}): {sorted(extra_a)}")
        if missing_a:
            report.error("REG-16", f"Campos obrigatorios ausentes em annotations[{idx}] ({ann.get('annotation_id')}): {sorted(missing_a)}")

        aid = str(ann.get("annotation_id", ""))
        if not RE_ANN_ID.match(aid):
            report.error("REG-02", f"annotation_id invalido: '{aid}'.")
        elif aid in ann_ids:
            report.error("REG-02", f"annotation_id duplicado: '{aid}'.")
        ann_ids.add(aid)

        if ann.get("message_id") not in msg_ids:
            report.error("REG-05", f"{aid} aponta message_id inexistente: '{ann.get('message_id')}'.")

        asref = ann.get("source_ref")
        if not isinstance(asref, dict):
            report.error("REG-05", f"{aid} deve usar source_ref estruturado (objeto com path, anchor, locator e excerpt).")
        else:
            extra_sr = set(asref.keys()) - ALLOWED_ANNOTATION_SOURCE_REF_KEYS
            missing_sr = ALLOWED_ANNOTATION_SOURCE_REF_KEYS - set(asref.keys())
            if extra_sr or missing_sr:
                report.error("REG-05", f"{aid}.source_ref fora do schema (esperado path, anchor, locator, excerpt).")

        atype = str(ann.get("type", ""))
        if atype not in VALID_ANNOTATION_TYPES:
            report.error("REG-08", f"{aid} possui type invalido: '{atype}'.")

        stmt = str(ann.get("statement", "")).strip()
        if stmt in claims_set:
            report.warn("REG-07", f"{aid} possui statement identico ao claim de um topic (possivel espelhamento mecanico).")

        tids = ann.get("topic_ids") or []
        skeys = ann.get("subject_keys") or []
        if not isinstance(tids, list) or not tids:
            report.error("REG-16", f"{aid} deve vincular ao menos um topic_id em topic_ids.")
        else:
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
            if ann.get("estado_aprovacao") not in DECISION_STATES:
                report.error("REG-10", f"Decisao {aid} com estado_aprovacao invalido: '{ann.get('estado_aprovacao')}'.")

    # Validar relations locais de annotations
    for ann in annotations:
        if isinstance(ann, dict):
            aid = str(ann.get("annotation_id", ""))
            for rel_id in ann.get("relations") or []:
                rel_str = str(rel_id)
                if "#" not in rel_str and rel_str not in ann_ids:
                    report.error("REG-14", f"{aid} aponta annotation local inexistente em relations: '{rel_str}'.")

    # 5. Secao verification (schema fechado)
    verif = data.get("verification")
    if isinstance(verif, dict):
        extra_v = set(verif.keys()) - ALLOWED_VERIFICATION_KEYS
        missing_v = ALLOWED_VERIFICATION_KEYS - set(verif.keys())
        if extra_v or missing_v:
            report.error("REG-19", f"Secao 'verification' fora do schema (extra={sorted(extra_v)}, missing={sorted(missing_v)}).")
        check_timestamp_is_str(verif.get("validated_at"), "REG-03", "verification.validated_at", report)
        if verif.get("status") not in VERIFICATION_STATUS:
            report.error("REG-19", f"verification.status invalido: '{verif.get('status')}'.")
        checks = verif.get("checks")
        if not isinstance(checks, list) or not checks:
            report.error("REG-19", "verification.checks deve ser uma lista nao vazia.")
        else:
            for cidx, chk in enumerate(checks, start=1):
                if not isinstance(chk, dict):
                    report.error("REG-19", f"verification.checks[{cidx}] invalido.")
                    continue
                if set(chk.keys()) != ALLOWED_CHECK_KEYS:
                    report.error("REG-19", f"verification.checks[{cidx}] fora do schema (esperado check_id, name, result, evidence).")
                if chk.get("result") not in CHECK_RESULTS:
                    report.error("REG-19", f"verification.checks[{cidx}].result invalido: '{chk.get('result')}'.")
    elif verif is not None:
        report.error("REG-19", "Secao 'verification' deve ser um objeto.")

    return print_report(report)


def print_report(report: ValidationReport) -> int:
    if report.warnings:
        print(f"ALERTAS ({len(report.warnings)}):")
        for w in report.warnings:
            print(f"  - {w}")
    if report.errors:
        print(f"ERROS ({len(report.errors)}):")
        for e in report.errors:
            print(f"  - {e}")
        print("\nRESULTADO: REPROVADO")
        return 1
    print("RESULTADO: APROVADO (0 erros)")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print('Uso: python3 validar_registros.py "caminho/para/registro-historico-mensagens.yml"')
        sys.exit(2)
    sys.exit(validate_index(pathlib.Path(sys.argv[1]).resolve()))