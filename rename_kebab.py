import os
import re
import sys
import unicodedata
import urllib.parse
import pathlib

IGNORE_DIRS = {".git", ".obsidian", ".venv", "venv", "node_modules", "__pycache__"}

# Arquivos especiais na raiz que devem manter o nome original em maiúsculo
PRESERVE_NAMES = {"README.md", "AGENTS.md", "CLAUDE.md", "CHANGELOG.md", "LICENSE.md"}

def to_kebab_case(filename: str) -> str:
    if filename in PRESERVE_NAMES:
        return filename
    stem, ext = os.path.splitext(filename)
    # Remove acentos (ex: "Revisão" -> "Revisao")
    nfkd = unicodedata.normalize("NFKD", stem)
    ascii_str = "".join(c for c in nfkd if not unicodedata.combining(c))
    # Converte letras maiúsculas e espaços/underscores em hifens
    kebab = re.sub(r"[^a-zA-Z0-9]+", "-", ascii_str).strip("-").lower()
    return f"{kebab}{ext.lower()}" if kebab else filename

def collect_renames(root: pathlib.Path) -> dict:
    # Mapeia: caminho_resolvido_antigo -> caminho_resolvido_novo
    rename_map = dict()
    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fname in filenames:
            if fname.endswith(".md"):
                new_fname = to_kebab_case(fname)
                if new_fname != fname:
                    old_path = (pathlib.Path(dirpath) / fname).resolve()
                    new_path = (pathlib.Path(dirpath) / new_fname).resolve()
                    if not new_path.exists() or new_path == old_path:
                        rename_map[old_path] = new_path
                    else:
                        print(f"⚠️ Conflito ignorado (destino já existe): {fname} -> {new_fname}")
    return rename_map

def update_links_in_text(text: str, current_file: pathlib.Path, rename_map: dict, changes: list) -> str:
    # Captura links inline [texto](url)
    link_re = re.compile(r"\[([^\[\]]+)\]\(([^)]+)\)")

    def repl(match):
        label = match.group(1)
        url = match.group(2)

        if url.startswith(("http://", "https://", "mailto:", "obsidian://", "#")):
            return match.group(0)

        file_part, sep, anchor_part = url.partition("#")
        if not file_part:
            return match.group(0)

        decoded_file = urllib.parse.unquote(file_part)
        target_resolved = (current_file.parent / decoded_file).resolve()

        if target_resolved in rename_map:
            new_target_resolved = rename_map[target_resolved]
            # Calcula o novo caminho relativo mantendo a estrutura de pastas
            try:
                rel_path = os.path.relpath(new_target_resolved, current_file.parent)
                rel_posix = pathlib.Path(rel_path).as_posix()
            except ValueError:
                # Fallback se cruzar unidades diferentes no WSL: troca apenas o nome do arquivo
                rel_posix = pathlib.PurePosixPath(decoded_file).with_name(new_target_resolved.name).as_posix()

            new_url = f"{rel_posix}{sep}{anchor_part}"
            new_link = f"[{label}]({new_url})"
            if new_link != match.group(0):
                changes.append((match.group(0), new_link))
            return new_link

        return match.group(0)

    return link_re.sub(repl, text)

def main():
    apply_changes = "--apply" in sys.argv
    root = pathlib.Path(".")
    rename_map = collect_renames(root)

    if not rename_map:
        print("✅ Todos os arquivos Markdown já estão em kebab-case!")
        return

    print("📁 Arquivos que serão renomeados:")
    for old_p, new_p in rename_map.items():
        print(f"   - {old_p.name}  -->  {new_p.name}")

    # Passo 1: Atualiza links em todos os arquivos .md
    files_updated = 0
    for dirpath, dirnames, filenames in os.walk(root, followlinks=True):
        dirnames[:] = [d for d in dirnames if d not in IGNORE_DIRS]
        for fname in filenames:
            if fname.endswith(".md"):
                fpath = pathlib.Path(dirpath) / fname
                try:
                    raw = fpath.read_text(encoding="utf-8")
                except Exception:
                    continue
                changes = list()
                new_text = update_links_in_text(raw, fpath.resolve(), rename_map, changes)
                if new_text != raw:
                    files_updated += 1
                    print(f"\n🔗 Links atualizados em: {fpath}")
                    for old_l, new_l in changes:
                        print(f"   - Antes:  {old_l}")
                        print(f"   + Depois: {new_l}")
                    if apply_changes:
                        fpath.write_text(new_text, encoding="utf-8")

    # Passo 2: Renomeia os arquivos físicos
    if apply_changes:
        for old_p, new_p in rename_map.items():
            old_p.rename(new_p)
        print("\n" + "=" * 50)
        print(f"✅ Concluído! {len(rename_map)} arquivo(s) renomeado(s) e {files_updated} arquivo(s) com links atualizados.")
    else:
        print("\n" + "=" * 50)
        print(f"🔍 Modo Simulação (Dry-Run): {len(rename_map)} arquivo(s) para renomear, {files_updated} arquivo(s) teriam links ajustados.")
        print("👉 Para aplicar de fato, rode: python3 rename_kebab.py --apply")

if __name__ == "__main__":
    main()
