"""Scan the faces/ folder and write face_files.js (the FACE_FILES list used by index.html).

Usage:  python make_face_list.py            (run from the experiment folder)
"""
import json
from pathlib import Path

FACE_DIR = Path(__file__).parent / "faces"
EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp"}

files = sorted(p.name for p in FACE_DIR.iterdir() if p.suffix.lower() in EXTENSIONS)

out = Path(__file__).parent / "face_files.js"
out.write_text("const FACE_FILES = " + json.dumps(files, indent=2) + ";\n", encoding="utf-8")
print(f"Wrote {len(files)} filenames to {out.name}")
if len(files) != 50:
    print("Note: index.html expects exactly N_FACES (default 50) files.")
