#!/usr/bin/env python3
"""Valida convenção de IDs e rastreabilidade bidirecional (A24.10 / A24.11 / A24.12)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ID_PATTERN = re.compile(r"^(DIR|CTX|REC|SKL|GAT)-[A-Z0-9]+-\d{3}$")
BOTTOM_UP_PATTERN = re.compile(
    r"@(?:spec|rule|gate)\s+((?:DIR|CTX|REC|SKL|GAT)-[A-Z0-9]+-\d{3})"
)
SKIP_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "dist",
    "build",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
}

def parse_frontmatter(text: str) -> dict[str, str | list[str]]:
    """Parser enxuto de frontmatter YAML (chaves escalares e listas simples)."""
    normalized = text.replace("\r\n", "\n")
    if not normalized.startswith("---\n"):
        return {}
    end = normalized.find("\n---", 4)
    if end == -1:
        return {}

    block = normalized[4:end].splitlines()
    data: dict[str, str | list[str]] = {}
    current_list_key: str | None = None

    for raw_line in block:
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("- ") and current_list_key:
            val = line[2:].strip().strip("\"'")
            assert isinstance(data[current_list_key], list)
            data[current_list_key].append(val)
            continue

        current_list_key = None
        if ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if not val:
            data[key] = []
            current_list_key = key
        elif val.startswith("[") and val.endswith("]"):
            items = [i.strip().strip("\"'") for i in val[1:-1].split(",") if i.strip()]
            data[key] = items
        else:
            data[key] = val.strip("\"'")

    return data

def iter_files(root: Path, suffixes: set[str]) -> list[Path]:
    result: list[Path] = []
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in suffixes:
            result.append(path)
    return sorted(result)

def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verifica rastreabilidade bidirecional de IDs."
    )
    parser.add_argument("--root", type=Path, default=Path("."), help="Raiz do repositório")
    args = parser.parse_args()

    root = args.root.resolve()
    errors: list[str] = []

    doc_roots = [root / ".claude" / "rules", root / "docs" / "specs"]
    doc_files: list[Path] = []
    for directory in doc_roots:
        if directory.is_dir():
            doc_files.extend(sorted(directory.rglob("*.md")))
    doc_files.extend(
        p for p in root.rglob("SKILL.md") if not any(s in p.parts for s in SKIP_DIRS)
    )

    declared_ids: dict[str, Path] = {}
    active_ids: set[str] = set()

    # 1. Validação Top-Down (frontmatter dos documentos N1 e N2)
    for doc in sorted(set(doc_files)):
        rel = doc.relative_to(root)
        fm = parse_frontmatter(doc.read_text(encoding="utf-8", errors="replace"))
        if not fm:
            continue

        doc_id = fm.get("id")
        if isinstance(doc_id, str):
            if not ID_PATTERN.match(doc_id):
                errors.append(
                    f"[ERRO] {rel}: ID inválido '{doc_id}' (esperado <TIPO>-<DOMÍNIO>-<NNN>)."
                )
            elif doc_id in declared_ids:
                prev = declared_ids[doc_id].relative_to(root)
                errors.append(f"[ERRO] ID duplicado '{doc_id}' em {rel} e {prev}.")
            else:
                declared_ids[doc_id] = doc
                if fm.get("status", "active") == "active":
                    active_ids.add(doc_id)

        for field in ("implements", "verified_by"):
            targets = fm.get(field, [])
            if isinstance(targets, str):
                targets = [targets]
            for target in targets:
                if not (root / target).exists():
                    errors.append(
                        f"[ERRO] {rel}: '{field}' aponta para caminho inexistente '{target}'."
                    )

    # 2. Validação Bottom-Up (referências @spec/@rule/@gate no código e scripts)
    code_suffixes = {".py", ".ts", ".tsx", ".js", ".jsx", ".sh", ".go", ".rs"}
    for code_file in iter_files(root, code_suffixes):
        rel = code_file.relative_to(root)
        content = code_file.read_text(encoding="utf-8", errors="replace")
        for ref_id in set(BOTTOM_UP_PATTERN.findall(content)):
            if ref_id not in declared_ids:
                errors.append(
                    f"[ERRO] {rel}: referência órfã '{ref_id}' sem documento correspondente."
                )

    # 3. Integridade da matriz de auditoria (se existir)
    audit_matrix = root / "docs" / "audit-matrix.md"
    if audit_matrix.is_file():
        matrix_text = audit_matrix.read_text(encoding="utf-8", errors="replace")
        for active_id in sorted(active_ids):
            if active_id not in matrix_text:
                errors.append(
                    f"[ERRO] docs/audit-matrix.md: ID ativo '{active_id}' ausente na matriz."
                )

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    print(
        f"OK: Rastreabilidade validada ({len(declared_ids)} IDs declarados, 0 referências quebradas)."
    )
    return 0

if __name__ == "__main__":
    sys.exit(main())