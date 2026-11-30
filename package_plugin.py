"""Construit l'archive du plugin Claude (dist/badminton-coach.zip)."""
import os
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ARCHIVE_FILE = ROOT / "dist" / "badminton-coach.zip"
INCLUDED = [".claude-plugin/plugin.json", "skills", "knowledge"]
FIXED_DATE = (2020, 1, 1, 0, 0, 0)  # archive reproductible : pas de diff si le contenu est identique


def plugin_files(root=ROOT):
    for entry in INCLUDED:
        path = Path(root) / entry
        if path.is_dir():
            yield from sorted(p for p in path.rglob("*") if p.is_file())
        elif path.is_file():
            yield path
        else:
            raise FileNotFoundError(f"Fichier ou dossier du plugin introuvable : {entry}")


def build_archive(root=ROOT, archive_file=ARCHIVE_FILE):
    root, archive_file = Path(root), Path(archive_file)
    os.makedirs(archive_file.parent, exist_ok=True)
    with zipfile.ZipFile(archive_file, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in plugin_files(root):
            info = zipfile.ZipInfo(path.relative_to(root).as_posix(), FIXED_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, path.read_bytes())
    print(f"Archive '{archive_file}' générée ({archive_file.stat().st_size // 1024} Ko).")
    return archive_file


if __name__ == "__main__":
    build_archive()
