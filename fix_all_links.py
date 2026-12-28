import os
import sys
import urllib.parse
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

def heading_to_obsidian_anchor(heading_text: str) -> str:
    clean = heading_text.replace("`", "").replace("**", "").strip()
    # Obsidian remove dois-pontos (:) mas mantém barras (/) e letras maiúsculas
    clean = clean.replace(":", "")
    return urllib.parse.quote(clean, safe="/áàâãéèêíïóôõöúçñÁÀÂÃÉÈÊÍÏÓÔÕÖÚÇÑ-_")

def normalize_key(text: str) -> str:
    unquoted = urllib.parse.unquote(text)
    cleaned = list()
    for ch in unquoted.lower():
        if ch.isalnum() or ch == "/":
            cleaned.append(ch)
        else:
            cleaned.append(" ")
    return " ".join("".join(cleaned).split())

def extract_headings(lines: list) -> dict:
    headings = dict()
    in_code = False
    fence = ""
    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            continue
        if not in_code and s.startswith("#"):
            stripped = s.lstrip("#")
            if stripped.startswith(" "):
                title = stripped.strip()
                headings[normalize_key(title)] = heading_to_obsidian_anchor(title)
    return headings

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

def resolve_anchor(file_part: str, anchor_part: str, label: str, current_headings: dict, file_cache: dict, current_dir: pathlib.Path) -> str:
    target_headings = current_headings
    if file_part:
        target_path = (current_dir / urllib.parse.unquote(file_part)).resolve()
        if target_path not in file_cache:
            if target_path.is_file():
                try:
                    t_lines = target_path.read_text(encoding="utf-8").splitlines()
                    file_cache[target_path] = extract_headings(t_lines)
                except Exception:
                    file_cache[target_path] = dict()
            else:
                file_cache[target_path] = dict()
        target_headings = file_cache[target_path]

    exact = target_headings.get(normalize_key(anchor_part)) or target_headings.get(normalize_key(label))
    return exact if exact else anchor_part

def process_line(line: str, refs: dict, used_ids: set, current_headings: dict, file_cache: dict, current_dir: pathlib.Path, changes: list) -> str:
    i = 0
    n = len(line)
    out = list()

    while i < n:
        if line[i] != "[":
            out.append(line[i])
            i += 1
            continue

        # Acha fechamento do primeiro colchete ]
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

        # Caso A: Link inline já existente [label](url)
        if k < n and line[k] == "(":
            p = k
            p_depth = 0
            while p < n:
                if line[p] == "(":
                    p_depth += 1
                elif line[p] == ")":
                    p_depth -= 1
                    if p_depth == 0:
                        break
                p += 1

            if p < n and line[p] == ")":
                url = line[k + 1 : p]
                new_url = url
                if "#" in url and not url.startswith(("http://", "https://")):
                    f_part, a_part = url.split("#", 1)
                    fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                    new_url = f"{f_part}#{fixed_a}"

                old_str = line[i : p + 1]
                new_str = f"[{label}]({new_url})"
                if new_str != old_str:
                    changes.append((old_str, new_str))
                out.append(new_str)
                i = p + 1
                continue

        # Caso B: Link de referência com rótulo [label][id]
        if k < n and line[k] == "[":
            r_end = line.find("]", k + 1)
            if r_end != -1:
                ref_id = line[k + 1 : r_end].strip().lower()
                if ref_id in refs:
                    used_ids.add(ref_id)
                    url = refs[ref_id]
                    if "#" in url and not url.startswith(("http://", "https://")):
                        f_part, a_part = url.split("#", 1)
                        fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                        url = f"{f_part}#{fixed_a}"
                    old_str = line[i : r_end + 1]
                    new_str = f"[{label}]({url})"
                    changes.append((old_str, new_str))
                    out.append(new_str)
                    i = r_end + 1
                    continue

        # Caso C: Referência numérica/curta solta [8] ou [30] que existe no rodapé
        ref_id = label.strip().lower()
        if ref_id in refs and (k >= n or line[k] not in ("(", "[", ":")):
            used_ids.add(ref_id)
            url = refs[ref_id]
            if "#" in url and not url.startswith(("http://", "https://")):
                f_part, a_part = url.split("#", 1)
                fixed_a = resolve_anchor(f_part, a_part, label, current_headings, file_cache, current_dir)
                url = f"{f_part}#{fixed_a}"
            old_str = line[i : j + 1]
            new_str = f"[[{label}]]({url})"
            changes.append((old_str, new_str))
            out.append(new_str)
            i = j + 1
            continue

        out.append(line[i])
        i += 1

    return "".join(out)

def process_file(path: pathlib.Path, file_cache: dict, apply_changes: bool) -> bool:
    try:
        raw_text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    lines = raw_text.splitlines(keepends=True)
    resolved = path.resolve()
    if resolved not in file_cache:
        file_cache[resolved] = extract_headings([l.rstrip("\r\n") for l in lines])
    current_headings = file_cache[resolved]

    # 1. Coleta definições [id]: url fora de blocos de código
    refs = dict()
    in_code = False
    fence = ""
    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            continue
        if not in_code:
            parsed = parse_ref_def(line)
            if parsed:
                refs[parsed[0]] = parsed[1]

    # 2. Processa linhas fora de blocos de código
    used_ids = set()
    changes = list()
    in_code = False
    fence = ""
    step2_lines = list()

    for line in lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
                in_code = False
            step2_lines.append(line)
            continue

        if not in_code and parse_ref_def(line) is None:
            step2_lines.append(process_line(line, refs, used_ids, current_headings, file_cache, path.parent, changes))
        else:
            step2_lines.append(line)

    # 3. Remove do rodapé apenas os [id]: url efetivamente utilizados
    in_code = False
    fence = ""
    final_lines = list()

    for line in step2_lines:
        s = line.lstrip(" \t")
        if s.startswith("```") or s.startswith("~~~"):
            marker = s[:3]
            if not in_code:
                in_code = True
                fence = marker
            elif marker == fence:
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
        for old, new in changes:
            print(f"   - Antes:  {old}")
            print(f"   + Depois: {new}")
        if apply_changes:
            path.write_text(new_text, encoding="utf-8")
        return True
    return False

def main():
    apply_changes = "--apply" in sys.argv
    file_cache = dict()
    modified_count = 0

    for dirpath, dirnames, filenames in os.walk(".", followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                if process_file(pathlib.Path(dirpath) / filename, file_cache, apply_changes):
                    modified_count += 1

    print("\n" + "=" * 50)
    if apply_changes:
        print(f"✅ Concluído! {modified_count} arquivo(s) atualizado(s).")
    else:
        print(f"🔍 Modo Simulação (Dry-Run): {modified_count} arquivo(s) seriam ajustados.")
        print("👉 Para aplicar, rode: python3 fix_all_links.py --apply")

if __name__ == "__main__":
    main()
