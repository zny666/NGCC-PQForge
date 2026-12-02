#!/usr/bin/env python3
"""Apply explicit reference portability repairs and record before/after hashes."""
import argparse
import hashlib
import json
import platform
import subprocess
from pathlib import Path


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--ledger", type=Path, required=True)
    p.add_argument("--functional", action="store_true")
    a = p.parse_args()
    root = a.source.resolve()
    changes = []

    def modify(path, transform, reason):
        before = path.read_bytes()
        text = before.decode()
        normalized = text.replace("\r\n", "\n")
        transformed = transform(normalized)
        if transformed == normalized:
            return
        after = transformed.replace("\n", "\r\n").encode() if "\r\n" in text else transformed.encode()
        changes.append({"path": str(path.relative_to(root)), "reason": reason,
                        "before_sha256": hashlib.sha256(before).hexdigest(),
                        "after_sha256": hashlib.sha256(after).hexdigest()})
        path.write_bytes(after)

    for path in (root / "sign-07/Implementations/Reference_Implementation").glob("*/ntt.c"):
        modify(path, lambda s: s.replace("static void MultiplyNTT(", "void MultiplyNTT("),
               "Match existing public NTT prototype on case-insensitive filesystems")
    if platform.machine() in ("arm64", "aarch64"):
        for identity in ("sign-26", "kem-31"):
            modify(root / identity / "Makefile", lambda s: s.replace("-DTARGET_AMD64", "-DTARGET_ARM64"),
                   "Select existing generic ARM target instead of x86 timer")
        for identity in ("kem-06", "kem-07", "kem-10"):
            for path in (root / identity / "Implementations/Reference_Implementation").glob("*/src/rbc-*/rbc_elt.c"):
                modify(path, lambda s: s.replace(
                    '__asm__ volatile("bsr %1,%0;" : "=r"(index) : "r"(e[i]));',
                    'index = e[i] ? 63 - __builtin_clzll(e[i]) : 0;'),
                    "Replace x86 bit-scan with equivalent defined nonzero bit index")
        for path in (root / "kem-04/Implementations/Reference_Implementation").glob("*/src/common/tools.h"):
            modify(path, lambda s: s.replace(
                "#if defined(_WIN32)\n  return __rdtsc();",
                "#if defined(__aarch64__)\n  struct timespec t;\n  clock_gettime(CLOCK_MONOTONIC, &t);\n  return (uint64_t)t.tv_sec * 1000000000 + t.tv_nsec;\n#elif defined(_WIN32)\n  return __rdtsc();"),
                "Use monotonic nanoseconds for unused reference timing helper on ARM")
        for path in (root / "sign-32/Implementations/Reference_Implementation").glob("*/macros.h"):
            modify(path, lambda s: s.replace("#if defined(_MSC_VER)\n", "#if defined(__aarch64__)\n    static inline uint64_t cycle_now() { return time_now(); }\n#elif defined(_MSC_VER)\n"),
                   "Port reference diagnostic timer to existing wall clock on ARM")
    if a.functional:
        for path in (root / "sign-32/Implementations/Reference_Implementation").glob("*/SIG_AlgorithmInstance.c"):
            modify(path, lambda s: s.replace(
                "uvw_free_signature(sn_obj);\n    return 0;",
                "uvw_free_signature(sn_obj);\n    return result;"),
                "Return the actual signature verification result")
        for path in (root / "sign-15/Implementation/Reference_Implementation").glob("*/SIG_*.c"):
            modify(path, lambda s: s.replace(
                "*sn_len_bytes = m_len_bytes + CRYPTO_BYTES;", "*sn_len_bytes = CRYPTO_BYTES;").replace(
                "/* All good, copy msg, return 0 */\n  for(i = 0; i < m_len_bytes; ++i)\n    m[i] = sn[CRYPTO_BYTES + i];",
                "/* Detached signature verified; the input message is already supplied. */"),
                "Fix detached signature length and remove out-of-bounds signed-message copy")
    a.ledger.parent.mkdir(parents=True, exist_ok=True)
    old = json.loads(a.ledger.read_text()) if a.ledger.exists() else []
    seen = set()
    for entry in old + changes:
        if entry["path"] not in seen:
            original = subprocess.check_output(["git", "-C", str(root), "show", "HEAD:" + entry["path"]])
            entry["source_sha256"] = hashlib.sha256(original).hexdigest()
            entry["before_sha256"] = entry["source_sha256"]
            seen.add(entry["path"])
    a.ledger.write_text(json.dumps(old + changes, indent=2) + "\n")
    print(f"Applied {len(changes)} repairs; ledger: {a.ledger}")


if __name__ == "__main__":
    main()
