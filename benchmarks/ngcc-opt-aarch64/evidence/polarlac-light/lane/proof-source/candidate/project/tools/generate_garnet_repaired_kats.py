#!/usr/bin/env python3
"""Cross-check the published Garnet profile, then generate full-state DM KATs."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import zipfile

from refresh_ngcc_author_kats import canonical
from repair_garnet_reference_profile import PIN


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--archive", type=Path, required=True)
    p.add_argument("--profile-script", type=Path,
                   default=Path(__file__).with_name("garnet_dm_profile.py"))
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--output", type=Path, required=True)
    a = p.parse_args()
    if a.output.exists() or sha(a.archive) != PIN:
        p.error("provide the pinned archive and a fresh oracle directory")
    spec = importlib.util.spec_from_file_location("portable_profile", a.profile_script)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    profile = module.DM_PROFILE
    subject = a.source / ("hash-11/Garnet/Implementations/API_CryptHash/Implementations/"
                          "Reference_Implementation/Garnet/Garnet_1024.c")
    if subject.read_text().count("state[word] = xor128(state[word], previous[word]);") != 2:
        raise ValueError("subject does not have both full-state absorbing updates")
    # Change only the independently transcribed absorbing update. The tested
    # implementation uses the author's different _st primitive code path.
    start = profile.index("static void dm_absorb(")
    end = profile.index("\nint CryptHash(", start)
    full = profile[:start] + """
static void dm_absorb(garnet_u128_t state[16], const uint8_t block[112]) {
    garnet_u128_t msg[7], injected[16];
    memcpy(msg, block, sizeof(msg));
    for (unsigned int i = 0; i < 7; ++i)
        state[dm_rate[i]] = xor128(state[dm_rate[i]], msg[i]);
    memcpy(injected, state, sizeof(injected));
    garnet_u128_t key = {{0, 0}};
    for (int round = 0; round < 12; ++round)
        permutation_p_4x4(state, key, round);
    for (unsigned int i = 0; i < 16; ++i)
        state[i] = xor128(state[i], injected[i]);
}
""" + profile[end:]
    prefix = ("Garnet/Implementations/API_CryptHash/Implementations/"
              "Reference_Implementation/Garnet/")
    assembly = ("Garnet/Implementations/API_CryptHash/Implementations/"
                "Optimized_Implementation/Garnet_1024_DM/Garnet_1024.S")
    a.output.mkdir(parents=True)
    originals = {}
    with zipfile.ZipFile(a.archive) as z:
        primitive = z.read(prefix + "Garnet_512_896.c")
        asm = z.read(assembly)
        iv = re.findall(r"\.quad (0x[0-9a-f]+), (0x[0-9a-f]+)",
                        asm.decode().split("Garnet_IV:", 1)[1].split("Fibonacci_4x4:", 1)[0])
        if len(iv) != 16:
            raise ValueError("pinned IV layout differs")
        iv_c = "\n".join("    {{%sULL, %sULL}}," % pair for pair in iv)
        primitives = primitive.decode().split("void pad_message(", 1)[0]
        for name in ("KAT_CryptHash.c", "drng.c", "drng.h", "CryptHash_Garnet.h",
                     "Garnet_512.h"):
            data = z.read(prefix + name)
            (a.output / name).write_bytes(data)
            originals[name] = hashlib.sha256(data).hexdigest()
        for kind in ("2_12", "2_23"):
            name = f"KAT_{kind}_Garnet_1024.txt"
            (a.output / ("published-" + name)).write_bytes(z.read("Garnet/Test_Vectors/" + name))
    header = a.output / "CryptHash_Garnet.h"
    header.write_text(header.read_text().replace(
        '#define ALGORITHM_INSTANCE "Garnet"', '#define ALGORITHM_INSTANCE "Garnet_1024"'
    ).replace("#define DIGEST_BIT_LENGTH 512", "#define DIGEST_BIT_LENGTH 1024"))
    (a.output / "wrapper.c").write_text(
        '#define main author_main\n#include "KAT_CryptHash.c"\n#undef main\n'
        'int main(void) {\n'
        '  int status = gen_KAT_2_12(ALGORITHM_INSTANCE, DIGEST_BIT_LENGTH);\n'
        '  return status ? status : gen_KAT_2_23(ALGORITHM_INSTANCE, DIGEST_BIT_LENGTH);\n'
        '}\n')
    vectors = []
    commands = []
    for name, text, optimization in (("baseline", profile, "-O2"), ("full", full, "-O0")):
        path = a.output / (name + ".c")
        path.write_text(primitives + text.replace("@IV@", iv_c))
        directory = a.output / name
        directory.mkdir()
        executable = (directory / "oracle").resolve()
        command = ["clang", optimization, "-std=gnu11", "-fwrapv",
                   "-fno-strict-aliasing", "-I", str(a.output.resolve()),
                   str(path.resolve()), str((a.output / "drng.c").resolve()),
                   str((a.output / "wrapper.c").resolve()), "-o", str(executable)]
        commands.append(command)
        inputs_before = {file.name: sha(file) for file in a.output.iterdir()
                         if file.suffix in (".c", ".h")}
        for stage, cmd in (("build", command), ("generate", [str(executable)])):
            with (directory / (stage + ".log")).open("w") as log:
                result = subprocess.run(cmd, cwd=directory, stdout=log, stderr=subprocess.STDOUT)
            if result.returncode:
                raise RuntimeError(f"{name} {stage} failed: {directory / (stage + '.log')}")
        if any(sha(a.output / name) != digest for name, digest in inputs_before.items()):
            raise ValueError("oracle input changed during generation")
        for kind, count in (("2_12", 4097), ("2_23", 3)):
            filename = f"KAT_{kind}_Garnet_1024.txt"
            path = directory / "output" / filename
            if len(re.findall(r"^Dst = ", path.read_text(), re.M)) != count:
                raise ValueError("oracle did not generate the complete bounded KAT")
            digest = canonical(path.read_text(), "strict")
            if name == "baseline":
                published = a.output / ("published-" + filename)
                if digest != canonical(published.read_text(), "strict"):
                    raise ValueError(f"portable baseline disagrees with published {kind}")
            else:
                vectors.append({"path": str(path.resolve()), "sha256": sha(path),
                                "canonical_sha256": digest, "records": count})
        print(f"Garnet {name}: 4097 short and 3 one-MiB records generated", flush=True)
    inputs = {path.name: sha(path) for path in a.output.iterdir()
              if path.suffix in (".c", ".h")}
    (a.output / "receipt.json").write_text(json.dumps({
        "id": "hash-11", "kind": "pqforge-full-state-dm-portable-author-driver",
        "source_archive_sha256": PIN, "published_vector": False,
        "basis": "Garnet specification page 10: S_next=P(S XOR I_r(M)) XOR (S XOR I_r(M))",
        "published_baseline_cross_check": True,
        "tested_implementation": "Garnet_1024.c permutation_p_4x4_st",
        "oracle": "Garnet_512_896.c permutation_p_4x4 with independent absorbing transcription",
        "primitive_sha256": hashlib.sha256(primitive).hexdigest(),
        "assembly_sha256": hashlib.sha256(asm).hexdigest(),
        "profile_script_sha256": sha(a.profile_script),
        "subject_source_sha256": sha(subject),
        "original_source_files": originals,
        "source_directory": str(a.output.resolve()), "source_files": inputs,
        "build_commands": commands, "build_exit": 0, "exit": 0,
        "vectors": vectors,
        "scope": "0..4096 message bits and three 1-MiB messages; 1-GiB/loop not regenerated",
    }, indent=2) + "\n")


if __name__ == "__main__":
    main()
