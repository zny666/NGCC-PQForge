"""Prepare Thunder1024 and BiT512 reviews with separate native parent outputs."""
from pathlib import Path
H=Path(__file__).resolve().parent
C=Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume")
text=(H.parent/"breadth-r08/review_thunder.py").read_text()
text=text.replace("thunder768-breadth-r08","thunder1024-breadth-r10").replace("Thunder-768","Thunder-1024").replace("thunder768","thunder1024")
text=text.replace('load(HERE / "baseline.json")','load(HERE.parent / "breadth-r10/baseline.json")')
text=text.replace('assert new["parameters"] == ["Thunder-512", "Thunder-1024"]',
                  'assert new["parameters"] == old["parameters"] + ["Thunder-1024"]')
text=text.replace('retained["overrides"] = {"Thunder-512": new["overrides"]["Thunder-512"]}',
                  'retained["overrides"] = {p:new["overrides"][p] for p in old["parameters"]}')
text=text.replace("{192}","{256}")
(H/"review_thunder1024.py").write_text(text)
text=(H.parent/"breadth-r08/parent_thunder.py").read_text()
text=text.replace("Thunder-768","Thunder-1024").replace("thunder768","thunder1024")
for a,b in (
    ("list(reversed(IV)) + [0]*12","list(reversed(IV)) + [0]*8"),
    ("for word in range(12):","for word in range(8):"),
    ("retained = state[:13]","retained = state[:17]"),
    ("for word in range(13):","for word in range(17):"),
    ("divmod(bits, 768)","divmod(bits, 512)"),
    ("message[96*block:96*block+96]","message[64*block:64*block+64]"),
    ("message[96*full:]","message[64*full:]"),
    ("767-remainder","511-remainder"),
    ('.to_bytes(96, "big")','.to_bytes(64, "big")'),
    ("remainder != 767","remainder != 511"),
    ("remainder == 767","remainder == 511"),
    ("absorb(bytes(96), 1)","absorb(bytes(64), 1)"),
    ("reversed(state[:12])","reversed(state[:16])"),
    ("len(IV) == 13","len(IV) == 17"),
    ("(768,1536,2304,3072)","(512,1024,1536,2048)"),
    ("[:96]","[:128]"),("[96:]","[128:]"),
    ('b"\\xa5"*160','b"\\xa5"*128'),
    ("Guard(96,offset=","Guard(128,offset="),
    ("api.lib.CryptHash(768,","api.lib.CryptHash(1024,"),
    ("fixed96","fixed128")):
    assert a in text,a
    text=text.replace(a,b)
(H/"parent_thunder1024.py").write_text(text)
L=C/"bit512-breadth-r11"
text=(L/"validate.py").read_text()
text=text.replace("L = Path(__file__).resolve().parent",f"L = Path({str(L)!r})")
target=H/"bit512-parent-build/build/modules/sign-02/lib/libBiT-512.so"
text=text.replace('L/"candidate/build/modules/sign-02/lib/libBiT-512.so"',f"Path({str(target)!r})")
text=text.replace('(L/("full-binding.json" if formal_paths else "independent-checks.json")).write_text(',
                  f'Path({str(H/"bit512-parent-build/integer-api.json")!r}).write_text(')
(H/"parent_bit512.py").write_text(text)
print("Prepared separate Thunder and BiT parent models.")
