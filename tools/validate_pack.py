#!/usr/bin/env python3
"""Basic structural checks for the Christmas Craft Bedrock resource pack."""
import json
import sys
from pathlib import Path
from uuid import UUID

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
errors, warnings = [], []
def fail(message): errors.append(message)

manifest_path = root / "manifest.json"
if not manifest_path.is_file():
    fail("manifest.json is missing from the pack root")
else:
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if manifest.get("format_version") != 2: fail("manifest format_version must be 2")
        header = manifest.get("header", {})
        UUID(str(header.get("uuid", "")))
        if not header.get("name"): fail("manifest header.name is missing")
        if not manifest.get("modules"): fail("manifest modules is empty")
        for module in manifest.get("modules", []): UUID(str(module.get("uuid", "")))
    except (json.JSONDecodeError, ValueError, TypeError) as exc:
        fail(f"manifest.json is invalid: {exc}")

lang_file = root / "texts" / "languages.json"
if lang_file.exists():
    try:
        languages = json.loads(lang_file.read_text(encoding="utf-8"))
        if not isinstance(languages, list) or not languages: fail("languages.json must be a non-empty array")
        for lang in languages:
            if not (root / "texts" / f"{lang}.lang").is_file(): fail(f"Missing language file: {lang}.lang")
    except json.JSONDecodeError as exc: fail(f"languages.json is invalid: {exc}")

textures = root / "textures"
if not textures.exists() or not any(p.is_file() for p in textures.rglob("*")):
    warnings.append("No texture assets found: this is not yet a visible texture overhaul.")
for item in warnings: print("WARNING:", item)
for item in errors: print("ERROR:", item)
if errors:
    print(f"Validation failed: {len(errors)} error(s), {len(warnings)} warning(s).")
    sys.exit(1)
print(f"Structural validation passed with {len(warnings)} warning(s).")
