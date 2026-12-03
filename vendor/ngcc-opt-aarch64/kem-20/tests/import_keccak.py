#!/usr/bin/env python3
"""Copy the permitted Scloud register-renamed SHA3 kernel into Frost ownership."""
from pathlib import Path

base = Path(__file__).resolve().parents[1]
for name in ("keccak", "keccak_sme"):
    source = base.parent / f"kem-35/asm/{name}.S"
    dest = base / f"asm/{name}.S"
    if dest.exists():
        continue
    dest.write_text(source.read_text().replace("pqf_scloud_", "pqf_frost_"))
