#!/usr/bin/env python3
"""Generate independent ZC-DMC revision goldens after a published-profile check."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile

from refresh_ngcc_author_kats import canonical


PIN = "b6da323d388d3411b882228152f25626999502b8c246cc0c9b64a0a9d72eaaac"
NOTICE = "https://list.niccs.org.cn/archives/list/crypthashforum@list.niccs.org.cn/message/R4Y2U6SYSDUPFSVPGYIYSXGWVGQKVIDJ/"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def execute(command, cwd, log):
    with log.open("w") as out:
        code = subprocess.run(command, cwd=cwd, stdout=out, stderr=subprocess.STDOUT).returncode
    if code:
        raise RuntimeError(f"command failed: {log}")


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or sha(a.archive) != PIN:
        p.error("provide the pinned official archive and a fresh output directory")
    a.output.mkdir(parents=True)
    source = a.output / "author"
    with zipfile.ZipFile(a.archive) as z:
        # Only C/header inputs are needed; no executable or symlink extraction.
        for name in z.namelist():
            rel = Path(name)
            if rel.suffix not in (".c", ".h") or "Implementations" not in rel.parts:
                continue
            if rel.is_absolute() or ".." in rel.parts:
                raise ValueError("invalid archive path")
            dest = source / rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(z.read(name))
        inputs = {str(f.relative_to(source)): sha(f) for f in source.rglob("*") if f.is_file()}
        rows = []
        root = source / "ZC-DMC/Implementations"
        for width in (1280, 1536):
            for bits in (512, 768, 1024):
                instance = f"ZC-DMC-{width}-{bits}"
                ref = root / "Implementations/Reference_Implementation" / instance
                plain = root / f"lib/low/ZuD-{width}/plain"
                driver = a.output / (instance + ".driver.c")
                driver.write_text(
                    '#define main pqf_unused_author_main\n'
                    f'#include "{ref / "KAT_CryptHash.c"}"\n'
                    '#undef main\n'
                    'int main(void) {\n'
                    '  int result = gen_KAT_2_12(ALGORITHM_INSTANCE, DIGEST_BIT_LENGTH);\n'
                    '  return result ? result : gen_KAT_2_23(ALGORITHM_INSTANCE, DIGEST_BIT_LENGTH);\n'
                    '}\n')
                # The subject uses Initialize + AddBytes. The independent oracle
                # replaces only initialization with a direct last-lane constant.
                init = a.output / (instance + ".initialize.c")
                tag = {512: 1, 768: 2, 1024: 4}[bits]
                init.write_text(
                    f'#include "{plain / ("ZuD" + str(width) + "-plain.h")}"\n'
                    '#include <string.h>\n'
                    f'void pqf_revision_initialize(ZuD{width}_plain64_state *s) {{\n'
                    '  memset(s, 0, sizeof(*s));\n'
                    f'  s->A[{width // 64 - 1}] = (uint64_t){tag} << 56;\n'
                    '}\n')
                for mode in ("published-zero", "revised-tag"):
                    work = a.output / instance / mode
                    work.mkdir(parents=True)
                    obj = work / "hash.o"
                    flags = ["clang", "-O0", "-std=gnu11", "-fwrapv", "-fno-strict-aliasing",
                             "-I" + str(root / "lib/common"), "-I" + str(ref)]
                    defines = ([f"-DZuD{width}_plain_Initialize=pqf_revision_initialize"]
                               if mode == "revised-tag" else [])
                    execute([*flags, *defines, "-c", str(ref / "CryptHash_AlgorithmInstance.c"),
                             "-o", str(obj)], work, work / "compile-hash.log")
                    executable = work / "author-kat"
                    execute([*flags, str(driver), str(obj), str(ref / "drng.c"),
                             str(plain / f"ZuD{width}-plain.c"),
                             *([str(init)] if mode == "revised-tag" else []),
                             "-o", str(executable)], work, work / "link.log")
                    execute([str(executable)], work, work / "run.log")
                    vectors = []
                    for test in ("2_12", "2_23"):
                        filename = f"KAT_{test}_{instance}.txt"
                        vector = work / "output" / filename
                        expected = z.read("ZC-DMC/Test_Vectors/" + filename)
                        if mode == "published-zero" and canonical(
                                vector.read_text(), "strict") != canonical(expected.decode(), "strict"):
                            raise ValueError(f"independent baseline differs from published vector: {instance}")
                        vectors.append({"path": str(vector.resolve()), "sha256": sha(vector),
                                        "canonical_sha256": canonical(vector.read_text(), "strict"),
                                        "published_sha256": hashlib.sha256(expected).hexdigest()})
                    rows.append({"instance": instance, "mode": mode, "build_exit": 0, "exit": 0,
                                 "vectors": vectors, "driver_wrapper_sha256": sha(driver),
                                 "initialization_wrapper_sha256": sha(init) if mode == "revised-tag" else None})
                    print(f"{instance} {mode}: two complete KAT files generated", flush=True)
    if any(sha(source / name) != digest for name, digest in inputs.items()):
        raise ValueError("author inputs changed during generation")
    (a.output / "oracle.json").write_text(json.dumps({
        "kind": "independent-specification-adapted-author-driver",
        "source_archive_sha256": PIN, "author_inputs_unchanged": True,
        "source_directory": str(source.resolve()), "source_files": inputs,
        "revision_notice": NOTICE, "revised_vectors_published": False,
        "scope": "All 4097 lengths 0..4096 bits and the 1 MiB record; no KAT_2_33 or Loop",
        "compiler": "clang -O0", "results": rows,
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
