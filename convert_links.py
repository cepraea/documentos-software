import os
import sys
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

def parse_ref_def(line: str):
    stripped = line.lstrip(" \t")
    if not stripped.startswith("["):
        return None
    close_idx = stripped.find("]:")
    if close_idx <= 1:
        return None
    ref_id = stripped[1:close_idx].strip().lower()
    target = stripped[close_idx + 2:].strip()
    if not ref_id or not target:
        return None
    return ref_id, target

def replace_links_in_line(line: str, refs: dict, used_ids: set, changes: list) -> str:
    i = 0
    n = len(line)
    out = []

    while i < n:
        if line[i] != "[":
            out.append(line[i])
            i += 1
            continue

        # Lê o texto do primeiro colchete respeitando colchetes internos
        depth = 0
        j = i
        while j < n:
            if line[j] == "[":
                depth += 1
            elif line[j] == "]":
                depth -= 1
                if depth == 0:
                    break
            j += 1

        if j >= n or line[j] != "]":
            out.append(line[i])
            i += 1
            continue

        label = line[i + 1 : j]
        k = j + 1
        existing_url = None

        # Verifica se há (url) opcional logo após o primeiro colchete
        if k < n and line[k] == "(":
            p_depth = 0
            p = k
            while p < n:
                if line[p] == "(":
                    p_depth += 1
                elif line[p] == ")":
                    p_depth -= 1
                    if p_depth == 0:
                        break
                p += 1
            if p < n and line[p] == ")":
                existing_url = line[k + 1 : p]
                k = p + 1

        # Verifica se há [id] de referência em seguida
        if k < n and line[k] == "[":
            r_end = line.find("]", k + 1)
            if r_end != -1:
                raw_id = line[k + 1 : r_end]
                ref_id = raw_id.strip().lower()
                if ref_id in refs:
                    used_ids.add(ref_id)
                    target_url = existing_url if existing_url else refs[ref_id]
                    old_str = line[i : r_end + 1]
                    new_str = f"[{label}]({target_url})"
                    changes.append((old_str, new_str))
                    out.append(new_str)
                    i = r_end + 1
                    continue

        out.append(line[i])
        i += 1

    return "".join(out)

def process_file(path: pathlib.Path, apply_changes: bool) -> bool:
    try:
        raw_text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    lines = raw_text.splitlines(keepends=True)

    # Passo 1: Mapeia definições [id]: destino ignorando blocos de código
    refs = {}
    in_code = False
    fence_char = ""

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            continue

        if not in_code:
            parsed = parse_ref_def(line)
            if parsed:
                refs[parsed[0]] = parsed[1]

    if not refs:
        return False

    # Passo 2: Substitui os links fora de blocos de código
    used_ids = set()
    changes_preview = []
    in_code = False
    fence_char = ""
    step2_lines = []

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            step2_lines.append(line)
            continue

        if not in_code and parse_ref_def(line) is None:
            step2_lines.append(replace_links_in_line(line, refs, used_ids, changes_preview))
        else:
            step2_lines.append(line)

    # Passo 3: Remove apenas as linhas de rodapé [id]: destino que foram usadas
    in_code = False
    fence_char = ""
    final_lines = []

    for line in step2_lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence_char = marker
            elif marker == fence_char:
                in_code = False
            final_lines.append(line)
            continue

        if not in_code:
            parsed = parse_ref_def(line)
            if parsed and parsed[0] in used_ids:
                continue

        final_lines.append(line)

    new_text = "".join(final_lines)

    if new_text != raw_text:
        print(f"\n📄 Arquivo: {path}")
        for old, new in changes_preview:
            print(f"   - Antes:  {old}")
            print(f"   + Depois: {new}")
        if apply_changes:
            path.write_text(new_text, encoding="utf-8")
        return True

    return False

def main():
    apply_changes = "--apply" in sys.argv
    root = pathlib.Path(".")
    modified_count = 0

    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                file_path = pathlib.Path(dirpath) / filename
                if process_file(file_path, apply_changes):
                    modified_count += 1

    print("\n" + "=" * 50)
    if apply_changes:
        print(f"✅ Concluído! {modified_count} arquivo(s) atualizado(s) com sucesso.")
    else:
        print(f"🔍 Modo Simulação (Dry-Run): {modified_count} arquivo(s) seriam alterados.")
        print("👉 Para aplicar as alterações de fato, rode: python3 convert_links.py --apply")

if __name__ == "__main__":
    main()
