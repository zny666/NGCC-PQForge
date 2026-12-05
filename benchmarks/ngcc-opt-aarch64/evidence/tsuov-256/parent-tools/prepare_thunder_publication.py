"""Create a fixed Thunder-only publication tool from the verified r07 pattern."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "breadth-r07"

def replace(text, old, new):
    assert old in text, old
    return text.replace(old, new)

text = (OLD / "publish.py").read_text()
text = replace(text, '"""Archive independently verified Chinith128f/Vedak768 and append six rows."""',
    '"""Archive independently verified Thunder768 and append two rows."""')
text = replace(text, 'c17d2b09ca662d60cc1bfd149936a66eae7810e53e0a8f1f4c7e38f4ad3eb9c4',
    'f8a65f1db5647421e2915299b0cf90de435bef785db822cadb061a11d2b5560d')
text = replace(text, '"chinith128f": ("chinith-128f", "Chinith", "sign"),\n    "vedak768": ("vedak-768", "Vedak", "hash"),',
    '"thunder768": ("thunder-768", "Thunder", "hash"),')
text = replace(text, 'for installed in kats:\n', 'for installed in kats:\n')
text = replace(text, '(lane / "kat-installed").glob("KAT_*.txt")',
    '(lane / "complete-kat-installed").glob("KAT_*.txt")')
text = replace(text, 'lane / "kat-candidate" / installed.name',
    'lane / "complete-kat-candidate" / installed.name')
text = replace(text, 'bind_records(archive, lane, source)',
    'bind_records(archive, lane, source)\n    for item in source["files"].values():\n        archive.bound(lane, item["snapshot"], item["sha256"])')
text = replace(text, '    mechanism = ("The GF256', '    mechanism = ("The GF256')
start = text.index('    mechanism = (')
end = text.index('    archive.files["README.md"]', start)
text = text[:start] + (
    '    mechanism = ("A leaf rotates all 25 state lanes using the exact PHO constants. "\n'
    '        "All other executable reference tokens and the submitted header are preserved. "\n'
    '        "The accepted Thunder512 implementation and configuration remain byte-exact. "\n'
    '        "The selected Thunder-X86 API emits 96 digest bytes and ignores its requested digest width.")\n'
) + text[end:]
text = replace(text, 'HERE.parent / "breadth-r08/baseline.csv"', 'HERE.parent / "breadth-r09/baseline.csv"')
text = replace(text, 'preserved_rows=2070', 'preserved_rows=2076')
text = replace(text, '== 2070 and', '== 2076 and')
text = replace(text, '== 6\n', '== 2\n')
text = replace(text, 'added_rows=6, total_rows=2076', 'added_rows=2, total_rows=2078')
text = replace(text, '当前包含 103 个候选、508 个参数、2050 行操作统计。',
    '当前包含 111 个候选、517 个参数、2076 行操作统计。')
(HERE / "publish_thunder.py").write_text(text)

text = (OLD / "verify_publication.py").read_text()
text = replace(text, 'HERE.parent / "breadth-r08/baseline.csv"', 'HERE.parent / "breadth-r09/baseline.csv"')
text = replace(text, '("chinith-128f", "vedak-768")', '("thunder-768",)')
text = replace(text, '== 2076', '== 2078')
text = replace(text, '== 2070', '== 2076')
text = replace(text, 'rows[-6:]', 'rows[-2:]')
text = replace(text, 'total_rows=2076, appended_rows=6', 'total_rows=2078, appended_rows=2')
(HERE / "verify_thunder_publication.py").write_text(text)

text = (OLD / "verify_index.py").read_text()
text = replace(text, '("chinith128f", "vedak768")', '("thunder768",)')
(HERE / "verify_thunder_index.py").write_text(text)
print("Created fixed Thunder publication and verification tools.")
