#!/usr/bin/env python3
"""Package repository root as a Bedrock .mcpack archive."""
import json
import sys
import zipfile
from pathlib import Path

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
out = root / "dist" / "Christmas_Craft_Bedrock_1.26.60.mcpack"
manifest = root / "manifest.json"
if not manifest.is_file(): raise SystemExit("manifest.json not found at pack root")
json.loads(manifest.read_text(encoding="utf-8"))
excluded = {".git", ".github", "__pycache__", "dist", ".venv"}
out.parent.mkdir(parents=True, exist_ok=True)
with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as archive:
    for path in sorted(root.rglob("*")):
        if not path.is_file() or any(part in excluded for part in path.relative_to(root).parts): continue
        if path.suffix == ".pyc": continue
        archive.write(path, path.relative_to(root).as_posix())
with zipfile.ZipFile(out) as archive:
    names = archive.namelist()
    if "manifest.json" not in names: raise SystemExit("manifest.json is not at archive root")
    bad = archive.testzip()
    if bad: raise SystemExit(f"Corrupt archive member: {bad}")
print(f"Created {out} with {len(names)} files")
