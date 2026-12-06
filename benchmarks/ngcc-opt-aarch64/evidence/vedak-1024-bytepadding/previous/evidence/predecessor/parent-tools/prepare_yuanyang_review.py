"""Adapt parent checks to the observed, frozen runner and KAT schemas."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "breadth-r08"
text = (OLD / "review_yuanyang1024.py").read_text()
before = '''    for path, digest in runner["sources"].items():
        assert sha(path) == digest, path'''
after = '''    assert isinstance(runner["sources"], list) and runner["sources"]
    for unit in runner["sources"]:
        assert sha(unit["source"]) == unit["source_sha256"], unit["source"]
        assert sha(unit["object"]) == unit["object_sha256"], unit["object"]
        assert isinstance(unit["flags"], list) and unit["flags"]'''
assert text.count(before) == 1
text = text.replace(before, after)
text = text.replace('(48 if name == "Seed" else SIZES[name.lower()])',
                    '(64 if name == "Seed" else SIZES[name.lower()])')
before = '''        source = Path(args[-1]).name
        if source.endswith(".S"):'''
after = '''        source = Path(args[-1]).name
        if source == "link_shim.c":
            variant = "Reference_Implementation" if item["side"] == "installed" else "AArch64_Assembly"
            metadata = [arg for arg in normalized if arg.startswith(("-DNGCC_VARIANT=", "-DNGCC_FLAGS="))]
            assert len(metadata) == 2
            assert next(arg for arg in metadata if arg.startswith("-DNGCC_VARIANT=")) == '-DNGCC_VARIANT="' + variant + '"'
            flags_text = next(arg for arg in metadata if arg.startswith("-DNGCC_FLAGS=")).split("=", 1)[1]
            assert flags_text.startswith('"') and flags_text.endswith('"')
            effective = shlex.split(flags_text[1:-1])
            effective = [arg.replace(str(LANE / (item["side"] + "/project")), "<PROJECT>") for arg in effective]
            if item["side"] == "candidate":
                assert effective.count("-march=armv8.4-a+crypto+sha3") == 1
                effective.remove("-march=armv8.4-a+crypto+sha3")
            assert sorted(effective) == sorted(arg for arg in normalized if arg not in metadata)
            normalized = [arg for arg in normalized if arg not in metadata]
        if source.endswith(".S"):'''
assert text.count(before) == 1
text = text.replace(before, after)
text = text.replace('remove only verified candidate march flag.',
                    'validate shim backend and flags metadata separately; remove verified candidate march flag.')
(HERE / "review_yuanyang1024.py").write_text(text)
for name in ("parent_yuanyang1024.py", "check_yuanyang_parent.py"):
    (HERE / name).write_bytes((OLD / name).read_bytes())
print("Prepared separate parent review; original diagnostics preserved.")
