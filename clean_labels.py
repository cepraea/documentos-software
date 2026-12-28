import os
import re
import sys
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

# Isola blocos de código delimitados por ``` ou ~~~
CODE_BLOCK_RE = re.compile(r"(^[ \t]*```[\s\S]*?^[ \t]*```|^[ \t]*~~~[\s\S]*?^[ \t]*~~~)", flags=re.M)

# Captura:
# Grupo 1: Título antes dos parênteses internos
# Grupo 2: Nome do arquivo (com ou sem crases) dentro dos parênteses internos
# Grupo 3: Texto opcional de seção após o arquivo dentro dos parênteses (ex: " §9.4")
# Grupo 4: Destino real do link entre parênteses externos
INLINE_LINK_RE = re.compile(
    r"\[([^\[\]]+?)\s*\(\s*`?([^)`\s]+)`?(?:\s+([^)]+?))?\s*\)\]\(([^)]+)\)"
)

def process_chunk(chunk: str, changes: list) -> str:
    def repl(match):
        clean_title = match.group(1).strip()
        label_file = match.group(2).strip()
        extra_section = match.group(3).strip() if match.group(3) else ""
        target_url = match.group(4).strip()

        target_basename = pathlib.PurePosixPath(target_url.split("#")[0]).name
        label_basename = pathlib.PurePosixPath(label_file).name

        # Só limpa se o arquivo citado no rótulo for igual ao arquivo de destino
        if label_basename == target_basename and clean_title:
            suffix = f" {extra_section}" if extra_section else ""
            new_link = f"[{clean_title}]({target_url}){suffix}"
            changes.append((match.group(0), new_link))
            return new_link
        return match.group(0)

    return INLINE_LINK_RE.sub(repl, chunk)

def process_file(path: pathlib.Path, apply_changes: bool) -> bool:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception:
        return False

    parts = CODE_BLOCK_RE.split(text)
    changes = []

    for i in range(0, len(parts), 2):
        parts[i] = process_chunk(parts[i], changes)

    new_text = "".join(parts)

    if new_text != text:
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
    modified_count = 0

    for dirpath, dirnames, filenames in os.walk(".", followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for filename in filenames:
            if filename.endswith(".md"):
                if process_file(pathlib.Path(dirpath) / filename, apply_changes):
                    modified_count += 1

    print("\n" + "=" * 50)
    if apply_changes:
        print(f"✅ Concluído! {modified_count} arquivo(s) atualizado(s).")
    else:
        print(f"🔍 Modo Simulação (Dry-Run): {modified_count} arquivo(s) seriam limpos.")
        print("👉 Para aplicar, rode: python3 clean_labels.py --apply")

if __name__ == "__main__":
    main()
