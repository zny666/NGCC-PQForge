#!/usr/bin/env python3
"""Add author shared dependencies, direct releases, and forum ZIP updates."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import zipfile


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--authors", type=Path, required=True)
    p.add_argument("--dkem", type=Path, required=True)
    p.add_argument("--darts", type=Path, required=True)
    p.add_argument("--weaver", type=Path, required=True)
    p.add_argument("--updates", type=Path, required=True)
    p.add_argument("--ledger", type=Path, required=True)
    a = p.parse_args()
    if a.ledger.exists():
        p.error("this completion ledger already exists; use a fresh adaptation source")
    root = a.source.resolve()
    ledger = []

    def write(path, data, origin):
        before = path.read_bytes() if path.exists() else b""
        if before == data:
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        ledger.append({"path": str(path.relative_to(root)), "origin": origin,
                       "before_sha256": hashlib.sha256(before).hexdigest(),
                       "after_sha256": hashlib.sha256(data).hexdigest()})

    def copy(src, dest, origin):
        for path in src.rglob("*"):
            if path.is_file() and not path.is_symlink() and ".git" not in path.parts:
                write(dest / path.relative_to(src), path.read_bytes(), origin)

    author_commit = subprocess.check_output(["git", "-C", str(a.authors), "rev-parse", "HEAD"], text=True).strip()
    origin = f"https://github.com/Tongsuo-Project/NGCC-candidates/tree/{author_commit}"
    copy(a.authors / "sign-02/Implementations/common", root / "sign-02/Implementations/common", origin)
    path = root / "sign-02/Makefile"
    text = path.read_text()
    start, end = text.index("BIT_REF_SRCS :="), text.index("BIT_AVX_SRCS :=")
    text = text[:start] + (
        "BIT_REF_SRCS := drng.c fips202.c ntt.c packing.c parabola.c poly.c \\\n"
        "                ../../common/sample.c ../../common/sign.c ../../common/spectral.c \\\n"
        "                ../../common/symmetric.c ../../common/signature_api.c\n"
    ) + text[end:]
    text = text.replace("SRCS_BiT-$(1) := $(BIT_REF_SRCS)",
        "SRCS_BiT-$(1) := $(BIT_REF_SRCS) $(if $(filter 512,$(1)),polyvec.c,"
        "$(if $(filter 128,$(1)),precomp.c) ../../common/polyvec_ref.c ../../common/signature_codec_$(1).c)\n"
        "INC_BiT-$(1) := -Isrc/BiT-$(1)/../../common\n"
        "DEFS_BiT-$(1) := -DBIT_IMPL_AVX=0")
    write(path, text.encode(), "PQForge reference source list for revised BiT shared layout")

    path = root / "kem-19/Makefile"
    text = path.read_text().replace(
        "LORE_SM3_SRCS   := $(LORE_COMMON) symmetric-sm3.c sm3_xof.c sm3.c auxfunc.c",
        "LORE_SM3_SRCS   := $(LORE_COMMON) lore_symmetric.c lore_sm3_wrapper.c lore_frame.c auxfunc.c\n"
        "LORE_OLD_SM3_SRCS := $(LORE_COMMON) symmetric-sm3.c sm3_xof.c sm3.c auxfunc.c")
    text = text.replace("SRCS_Lore-$(1)-L$(2)    := $$(LORE_$(1)_SRCS)",
        "SRCS_Lore-$(1)-L$(2) := $(if $(and $(filter SM3,$(1)),$(filter 3 4,$(2))),"
        "$$(LORE_OLD_SM3_SRCS),$$(LORE_$(1)_SRCS))")
    text = text.replace("-DLORE_LEVEL=$(2) -DLORE_USE_API_PKC_DRNG",
                        "-DLORE_LEVEL=$(2) -DLORE_USE_API_PKC_DRNG $(if $(filter SM3,$(1)),-DLORE_BACKEND_SM3)")
    write(path, text.encode(), "PQForge source list for revised Lore-SM3 framing")

    for identity, repository, prefix in (("kem-13", a.dkem, "DKEM"), ("sign-08", a.darts, ""),
                                          ("kem-39", a.weaver, "")):
        commit = subprocess.check_output(["git", "-C", str(repository), "rev-parse", "HEAD"], text=True).strip()
        remote = subprocess.check_output(["git", "-C", str(repository), "remote", "get-url", "origin"], text=True).strip()
        src = repository / prefix
        release_origin = f"{remote.removesuffix('.git')}/tree/{commit}"
        copy(src / "Implementations/Reference_Implementation",
             root / identity / "Implementations/Reference_Implementation", release_origin)
        if (src / "Test_Vectors").exists():
            copy(src / "Test_Vectors", root / identity / "Test_Vectors", release_origin)

    archives = [
        ("hash-17/MasterCube", "MasterCube.zip",
         "https://list.niccs.org.cn/archives/list/crypthashforum@list.niccs.org.cn/message/IG2TAQNA7YHL4JLOOWBTJGKBVVVESWZK/attachment/5/MasterCubeV2.1.zip"),
        ("kex-07", "NEV-AKE.zip",
         "https://list.niccs.org.cn/archives/list/pkcforum@list.niccs.org.cn/message/PFXL57I3TX6SVEHBKQAIEDJIFJLUP242/attachment/4/NEV-AKE.zip")]
    archive_records = []
    for prefix, name, url in archives:
        archive = a.updates / name
        archive_records.append({"url": url, "sha256": hashlib.sha256(archive.read_bytes()).hexdigest()})
        with zipfile.ZipFile(archive) as z:
            for info in z.infolist():
                if info.is_dir() or not ("/Reference_Implementation/" in info.filename or
                                         info.filename.startswith("Test_Vectors/") or
                                         "/Test_Vectors/" in info.filename):
                    continue
                dest = (root / prefix / info.filename).resolve()
                if root not in dest.parents:
                    p.error("archive member escapes source directory")
                write(dest, z.read(info), url)
    # Store provenance, then let the harness generate canonical digests from
    # downloaded author KAT files with its own `manifest` target.
    a.ledger.parent.mkdir(parents=True, exist_ok=True)
    a.ledger.write_text(json.dumps({"schema": 1, "archives": archive_records, "changes": ledger},
                                 ensure_ascii=False, indent=2) + "\n")
    print(f"Completed {len(ledger)} direct-author/shared-dependency changes")


if __name__ == "__main__":
    main()
