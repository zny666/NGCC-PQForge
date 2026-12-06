"""Untimed full-output and frozen-tree checks; admitted computing Python."""
import ctypes as C
import hashlib
import json
from pathlib import Path
import sys
import tarfile

L = Path(__file__).resolve().parent
sys.path.insert(0, str(L / "parent-tools"))
from parent_hash_api import API, Guard


def sha(data):
    return hashlib.sha256(data).hexdigest()


def checksum(*buffers):
    value = 14695981039346656037
    for data in buffers:
        for byte in len(data).to_bytes(8, "little") + data:
            value = ((value ^ byte) * 1099511628211) & ((1 << 64) - 1)
    return value


message = bytes(range(56))
mutated = bytes([message[0] ^ 128]) + message[1:]
records = []
for side in ("installed", "candidate"):
    api = API(L / side / "build/modules/hash-27/lib/libVedak-1024.so")
    api.lib.init_random_number.argtypes = [C.c_void_p, C.c_void_p, C.c_ulonglong]
    api.lib.get_random_number.argtypes = [C.c_void_p, C.c_void_p, C.c_ulonglong]
    for batch in range(3):
        raw = json.loads((L / f"formal-{side}-{batch}.json").read_text())
        for sample in range(30):
            seed = bytes((j + (sample >> ((j % 8) * 8))) & 255 for j in range(48))
            seedbuf = Guard(48, seed)
            state = (C.c_ubyte * 165)()
            assert api.lib.init_random_number(state, seedbuf.pointer, 48) == 0
            initial_state = bytes(state)
            assert api.lib.ngcc_seed(seedbuf.pointer, 48) == 0
            src, dst = Guard(56, message), Guard(128)
            outputs = []
            for repetition in range(256):
                assert api.lib.CryptHash(1024, src.pointer, 448, dst.pointer) == 0
                outputs.append(dst.bytes().hex())
            assert len(set(outputs)) == 1
            original_digest = bytes.fromhex(outputs[0])
            assert api.lib.CryptHash(1024, src.pointer, 448, dst.pointer) == 0
            assert dst.bytes() == original_digest
            flip = Guard(56, mutated)
            assert api.lib.CryptHash(1024, flip.pointer, 448, dst.pointer) == 0
            changed_digest = dst.bytes()
            assert changed_digest != original_digest
            probe, expected = Guard(37), Guard(37)
            assert api.lib.ngcc_random(probe.pointer, 296) == 0
            assert api.lib.get_random_number(state, expected.pointer, 296) == 0
            assert probe.bytes() == expected.bytes()
            observed = checksum(mutated, original_digest)
            raw_checksum = raw["public_case_fnv1a64"][sample]
            assert observed == (int(raw_checksum, 16) if isinstance(raw_checksum, str) else raw_checksum)
            assert src.bytes() == message and flip.bytes() == mutated
            records.append({
                "side": side, "batch": batch, "sample": sample,
                "seed_hex": seed.hex(), "timed_message_hex": message.hex(),
                "checksum_message_hex": mutated.hex(), "message_bits": 448,
                "digest_bits": 1024, "all_256_digest_hex": outputs,
                "validation_mutated_digest_hex": changed_digest.hex(),
                "checksum": raw_checksum, "initial_drng_state_hex": initial_state.hex(),
                "post_hash_drng_probe_hex": probe.bytes().hex(),
                "post_probe_model_state_hex": bytes(state).hex(),
                "raw_sha256": sha((L / f"formal-{side}-{batch}.json").read_bytes())})
for i in range(90):
    a, b = records[i], records[i + 90]
    for key in ("seed_hex", "all_256_digest_hex", "initial_drng_state_hex",
                "post_hash_drng_probe_hex", "post_probe_model_state_hex", "checksum"):
        assert a[key] == b[key]
(L / "formal-full-binding.json").write_text(json.dumps({
    "status": "PASS", "samples_per_side": 90, "full_calls_per_sample": 256,
    "scope": "Untimed exact replay of full calls and validation; binds all 90 retained checksums per side. Hidden shim DRNG state inferred by exact next-output equivalence with explicit initialized state, not direct hidden-state introspection.",
    "records": records}, indent=2) + "\n")
vendor = {}
with tarfile.open(L / "frozen.tar.gz") as archive:
    for member in archive:
        if not member.isfile() or not member.name.startswith("vendor/ngcc/"):
            continue
        digest = sha(archive.extractfile(member).read())
        for side in ("installed", "candidate"):
            assert sha((L / side / "project" / member.name).read_bytes()) == digest
        vendor[member.name] = digest
(L / "all-vendor-preservation.json").write_text(json.dumps({
    "status": "PASS", "files": len(vendor), "both_sides_exact_archive_equal": True,
    "sha256": vendor}, indent=2) + "\n")
print(json.dumps({"status": "PASS", "samples_per_side": 90,
                  "bound_full_digests_per_side": 23040, "vendor_files": len(vendor)}))
