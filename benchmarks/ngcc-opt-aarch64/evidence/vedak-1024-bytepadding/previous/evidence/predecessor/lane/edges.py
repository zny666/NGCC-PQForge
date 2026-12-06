"""Additional actual failure contracts, large messages and every byte offset."""
import ctypes as C
import json
from pathlib import Path
import sys

L = Path(__file__).resolve().parent
sys.path.insert(0, str(L / "parent-tools"))
from parent_hash_api import API, Guard, sha

apis = [API(L/side/"build/modules/hash-27/lib/libVedak-1024.so")
        for side in ("installed", "candidate")]
records = []
for offset in range(16):
    for bits in (0, 1, 7, 8, 1022, 1023, 1024, 1025, 65535, 65536, 1048575, 1048576):
        message = bytes((i*37+bits) % 256 for i in range(max(1,(bits+7)//8)))
        for out in (512, 768, 1024):
            observed = [api.call(message, bits, out, offset) for api in apis]
            assert observed[0] == observed[1], (bits, out, offset)
            assert observed[0][0] == 0
            assert observed[0][1][out//8:] == b"\xa5"*(256-out//8)
            records.append({"bits": bits, "out_bits": out, "offset": offset,
                            "output_sha256": sha(observed[0][1]),
                            "post_drng_sha256": sha(observed[0][2]), "exact_equal": True})
failures = []
for side, api in zip(("installed", "candidate"), apis):
    for offset in range(16):
        msg, dst = Guard(16,b"\x37"*16,offset), Guard(256,offset=offset)
        for out in (-2147483648,-1,0,1,511,513,767,769,1023,1025,2147483647):
            assert api.lib.CryptHash(out,msg.pointer,8,dst.pointer) == -2
            assert dst.bytes() == b"\xa5"*256
            failures.append({"side": side,"offset":offset,"out_bits":out,"return":-2})
        for out in (512,768,1024):
            assert api.lib.CryptHash(out,None,1,dst.pointer) == -1
            assert api.lib.CryptHash(out,msg.pointer,8,None) == -1
            assert dst.bytes() == b"\xa5"*256
            # NULL input is valid for an empty message in the frozen implementation.
            a, b = Guard(128,offset=offset), Guard(128,offset=offset)
            assert api.lib.CryptHash(out,None,0,a.pointer) == 0
            assert api.lib.CryptHash(out,msg.pointer,0,b.pointer) == 0
            assert a.bytes() == b.bytes()
            failures.append({"side":side,"offset":offset,"out_bits":out,
                             "null_input_nonempty":-1,"null_output":-1,"null_input_empty":0})
        assert msg.bytes() == b"\x37"*16
(L/"edges.json").write_text(json.dumps({"status":"PASS","paired_exact_checks":len(records),
    "failure_contract_records":len(failures),"records":records,"failures":failures,
    "limitations":"No forced allocation failure, overflowing length, undersized input or overlapping restrict contracts."},indent=2)+"\n")
print(json.dumps({"status":"PASS","paired_exact_checks":len(records),"failure_contract_records":len(failures)}))
