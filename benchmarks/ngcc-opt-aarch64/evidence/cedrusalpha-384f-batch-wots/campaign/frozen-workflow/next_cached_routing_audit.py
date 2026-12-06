"""Read-only syntax and default/cached lane routing audit."""
import ast
import os
from pathlib import Path
from next_pair import H, paths, evidence_folder

scripts = sorted(H.glob("next_*.py")) + [Path("/tmp/pqforge_progress.py")]
for script in scripts:
    ast.parse(script.read_text(), filename=str(script))
cases = {
    "alpha160f": ("PQF_ALPHA160_ROUND", "r33", "r59"),
    "alpha160s": ("PQF_ALPHA_S_ROUND", "r36", "r60"),
    "alpha256f": ("PQF_ALPHA256_ROUND", "r40", "r62"),
    "alpha256s": ("PQF_ALPHA_S_ROUND", "r37", "r63"),
    "alpha384f": ("PQF_ALPHA384_ROUND", "r42", "r68"),
    "alpha384s": ("PQF_N48_S_ROUND", "r46", "r69"),
    "alpha512f": ("PQF_ALPHA512_ROUND", "r54", "r64"),
    "alpha512s": ("PQF_ALPHA512_ROUND", "r55", "r65"),
    "cedrus160f": ("PQF_CEDRUS160_ROUND", "r29", "r58"),
    "cedrus160s": ("PQF_CEDRUS_S_ROUND", "r30", "r61"),
    "cedrus256f": ("PQF_CEDRUS256_ROUND", "r27", "r66"),
    "cedrus256s": ("PQF_CEDRUS_S_ROUND", "r31", "r67"),
    "cedrus384f": ("PQF_CEDRUS384_ROUND", "r41", "r70"),
    "cedrus384s": ("PQF_N48_S_ROUND", "r45", "r71"),
    "cedrus512f": ("PQF_CEDRUS512_ROUND", "r56", "r72"),
    "cedrus512s": ("PQF_CEDRUS512_ROUND", "r57", "r73"),
}
saved = {key: os.environ.get(key) for key, _, _ in cases.values()}
try:
    for name, (key, ordinary, cached) in cases.items():
        os.environ.pop(key, None)
        identity, parameter, lane = paths(name)
        assert lane.name == f"{name}-breadth-{ordinary}"
        ordinary_folder = evidence_folder(name)
        os.environ[key] = cached
        assert paths(name) == (identity, parameter, lane.with_name(f"{name}-breadth-{cached}"))
        assert evidence_folder(name) == parameter.lower() + "-cached-words-wots"
        assert ordinary_folder != evidence_folder(name)
        os.environ.pop(key)
    for name, key, prefix in (
        ("alpha384f", "PQF_ALPHA384_ROUND", "r47"),
        ("alpha384s", "PQF_N48_S_ROUND", "r49"),
        ("cedrus384s", "PQF_N48_S_ROUND", "r48"),
        ("cedrus384f", "PQF_CEDRUS384_ROUND", "r44"),
    ):
        os.environ[key] = prefix
        assert paths(name)[2].name == f"{name}-breadth-{prefix}"
        assert evidence_folder(name).endswith("-leaf-prefix-wots")
        os.environ.pop(key)
finally:
    for key, value in saved.items():
        if value is None:
            os.environ.pop(key, None)
        else:
            os.environ[key] = value
print("CACHED ROUTING AUDIT PASS", len(scripts), "syntax", len(cases), "ordinary/cached lanes", flush=True)
