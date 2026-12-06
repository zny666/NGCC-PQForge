"""Mechanically adapt immutable Thunder768 harnesses into this cache lane."""
from pathlib import Path
import shutil

L = Path(__file__).resolve().parent
OLD = L.parent / "thunder768-breadth-r08"
HEAD = "95a071083177ccf19fc1c9a5131566254bae957f"

for name in ("lane.py", "extra.py", "parent_hash_api.py", "review.py"):
    text = (OLD / name).read_text()
    text = text.replace("Thunder-768", "Thunder-1024").replace("thunder768", "thunder1024")
    text = text.replace("4b3a7cd11303037397425bde4b4fe79fd4db4ef2", HEAD)
    text = text.replace("breadth-r08/", "breadth-r10/")
    text = text.replace('[PY, str(SUP / "run_four_native.py")', '[PY, "-B", str(SUP / "run_four_native.py")')
    if name == "parent_hash_api.py":
        text = text.replace('"hash-33": (768,)', '"hash-33": (512,)')
        text = text.replace("written = 96", "written = 128").replace("fixed96", "fixed128")
    (L / name).write_text(text)

text = (OLD / "wrapper.c").read_text()
for old, new in (("digest_bytes == 96", "digest_bytes == 128"),
                 ("digest_bits == 768", "digest_bits == 1024"),
                 ("dst[176]", "dst[208]"), (", 96,", ", 128,"),
                 ("capacity = 95", "capacity = 127"),
                 ("length == 96", "length == 128"),
                 ("i = 128 + offset", "i = 160 + offset"),
                 ("i < 96", "i < 128")):
    text = text.replace(old, new)
(L / "wrapper.c").write_text(text)
text = (OLD / "sanitizer.c").read_text().replace("output[176]", "output[208]")
text = text.replace("i = 128 + offset", "i = 160 + offset").replace("fixed96", "fixed128")
(L / "sanitizer.c").write_text(text)

for name in ("verify.py",):
    shutil.copy2(OLD / name, L / ("legacy-" + name))
