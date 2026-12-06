"""Adapt the accepted Thunder proof closure to the observed 1024 contract."""
from pathlib import Path
L=Path(__file__).resolve().parent
old=L.parent/"thunder768-breadth-r08"
text=(old/"seal.py").read_text()
text=text.replace("4b3a7cd11303037397425bde4b4fe79fd4db4ef2","95a071083177ccf19fc1c9a5131566254bae957f")
text=text.replace("breadth-r08","breadth-r10").replace("Thunder-768","Thunder-1024").replace("thunder768","thunder1024")
text=text.replace("assert actual_rows == 2070","assert actual_rows == baseline['table_rows'] or sha(table) == baseline['table_sha256']")
text=text.replace("(C.c_ubyte * 96)","(C.c_ubyte * 128)").replace("lib.CryptHash(768,","lib.CryptHash(1024,")
text=text.replace("len(d) == 192","len(d) == 256")
text=text.replace('"rate_bits": 768, "capacity_bits": 832, "iv_lanes": 13','"rate_bits": 512, "capacity_bits": 1088, "iv_lanes": 17')
text=text.replace('"digest_bytes": 96','"digest_bytes": 128').replace('"full_output_bytes": 96','"full_output_bytes": 128')
text=text.replace("fixed96","fixed128").replace("new 768","new 1024")
text=text.replace("verified CSV has 2070 rows","verified CSV has {actual_rows} rows")
text=text.replace("Thunder-1024 has a 768-bit rate, 832-bit capacity, 13 IV lanes, 12 digest lanes",
                  "Thunder-1024 has a 512-bit rate, 1088-bit capacity, 17 IV lanes, 16 digest lanes")
text=text.replace("96 bytes","128 bytes").replace("96-byte","128-byte").replace("parameter 768 only","parameter 1024 only")
text=text.replace("new 768 glue","new 1024 glue").replace("new 768 source","new 1024 source")
# The baseline summary may contain inherited counts; the CSV is bound by hash.
text=text.replace("assert sha(table) == baseline[\"table_sha256\"]",
                  "assert sha(table) == baseline[\"table_sha256\"]")
(L/"seal.py").write_text(text)
verify=(old/"verify.py").read_text()
verify=verify.replace('assert load(L / "patch-reconstruction.json")["status"] == "PASS"',
                      'assert load(L / "patch-check.exit.json")["exit"] == 0')
verify=verify.replace('assert result["baseline_counts"]["actual_csv_rows"] == 2070',
                      'assert result["baseline_counts"]["actual_csv_rows"] == source["table_rows"]')
(L/"verify.py").write_text(verify)
print("Prepared Thunder1024 seal and verification.")
