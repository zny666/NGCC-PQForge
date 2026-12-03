#!/usr/bin/env python3
"""Mechanically instantiate frozen parameter definitions for the local overlay."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parents[1]


def main():
    reference = ROOT / "vendor/ngcc/kem-20/Implementations/Reference_Implementation"
    config = {
        "schema": 1, "id": "kem-20", "parameters": [],
        "assembly": ["asm/aes.S", "asm/matrix.S"],
        "required_features": ["AdvSIMD", "FEAT_AES"],
        "overrides": {},
    }
    for folder in sorted(reference.iterdir()):
        if not folder.is_dir():
            continue
        cc = "-CC-" in folder.name
        level = folder.name.rsplit("-", 1)[1]
        core = f"frost{'cc' if cc else ''}{level}.c"
        core_dir = "Frost-CC" if cc else "Frost"
        source = folder / core_dir / "src" / core
        text = source.read_text()
        old = '#include "frost_macrify_reference.c"'
        assert text.count(old) == 1
        (BASE / "glue" / core).write_text(text.replace(old, '#include "matrix.inc"'))
        config["parameters"].append(folder.name)
        config["overrides"][folder.name] = {
            "replace": {f"/{core}": f"glue/{core}", "common/aes/aes_c.c": "glue/aes.c"},
            "include_dirs": ["glue"],
        }
    (BASE / "implementation.json").write_text(json.dumps(config, indent=2) + "\n")


if __name__ == "__main__":
    main()
