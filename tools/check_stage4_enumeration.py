#!/usr/bin/env python3
"""Check path coverage when author modules share an instance label."""
from pathlib import Path

from record_stage4_integration import verify_enumeration


def main():
    package = Path("/tmp/public package")
    modules = [{"id": "kem-40", "path": f"kem-40/lib/libYuanYang-{level}.so"}
               for level in (128, 256, 512)]
    lines = [f"INFO kem-40 YuanYang-KEM type=1 module={package / row['path']}"
             for row in modules]
    text = "\n".join(lines)
    assert verify_enumeration(text, package, modules) == [
        {"id": "kem-40", "instance": "YuanYang-KEM", "module_count": 3}]
    for name, invalid in (
        ("duplicate path", "\n".join([lines[0], lines[0], lines[2]])),
        ("missing parameter", "\n".join(lines[:2])),
        ("wrong candidate", text.replace("INFO kem-40", "INFO kem-39", 1)),
        ("unexpected path", text.replace("libYuanYang-128.so", "libOther.so")),
        ("missing path", "\n".join(line.partition(" module=")[0] for line in lines)),
        ("failed load", text + "\nLOAD_FAIL public-module"),
    ):
        try:
            verify_enumeration(invalid, package, modules)
        except ValueError:
            print(f"{name}: rejected PASS")
        else:
            raise AssertionError(name)
    print("Shared labels and exact module coverage PASS")


if __name__ == "__main__":
    main()
