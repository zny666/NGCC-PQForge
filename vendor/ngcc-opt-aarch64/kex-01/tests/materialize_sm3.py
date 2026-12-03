"""Retain reference SM3 interfaces/padding; substitute only compression."""
from pathlib import Path

base = Path(__file__).resolve().parents[1]
root = base.parents[2]
source = root / "vendor/ngcc/kex-01/Implementations/Reference_Implementation/ADKEX-128/sm3.c"
text = source.read_text()
start = text.index("/* ---- SM3 compression function ---- */")
end = text.index("/* ---- Full SM3 hash (bit-level) ---- */")
text = text[:start] + """/* Candidate-local native assembly compression. */
void pqf_sm3_compress(unsigned int *, const unsigned char *, unsigned long long);
void dke_sm3_compress(unsigned int *s, const unsigned char *m, unsigned long long n) {
    pqf_sm3_compress(s, m, n);
}

""" + text[end:]
(base / "glue/sm3.c").write_text(text)
