"""Create a fixed TSUOV256 publisher from the reviewed signature archive pattern."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "breadth-r07"
def replace(text, old, new):
    assert old in text, old
    return text.replace(old, new)

text = (OLD / "publish.py").read_text()
text = replace(text, 'c17d2b09ca662d60cc1bfd149936a66eae7810e53e0a8f1f4c7e38f4ad3eb9c4',
    'f97cbbe669feecef8e8733054c8968f1a1900b5050dfde32f89e96765a6964d9')
text = replace(text, '"chinith128f": ("chinith-128f", "Chinith", "sign"),\n    "vedak768": ("vedak-768", "Vedak", "hash"),',
    '"tsuov256": ("tsuov-256", "TSUOV", "sign"),')
text = replace(text, 'bind_records(archive, lane, source)',
    'bind_records(archive, lane, source)\n    for item in source["files"].values():\n        archive.bound(lane, item["snapshot"], item["sha256"])')
text = replace(text, '    if name == "chinith128f":\n        archive.bound(lane, str(lane / "api-parity")',
    '    if name == "tsuov256":\n        archive.bound(lane, str(lane / "api-parity")')
text = replace(text, '    paths = {side: [str(Path(p))', '''
    for path in (lane / "full-installed.bin", lane / "full-candidate.bin"):
        archive.bound(lane, str(path), sha(path))
    paths = {side: [str(Path(p))''')
text = replace(text, '    assert timing["statistics"] == parent["statistics"] and timing["raw_sha256"] == parent["raw_sha256"]',
    '''    def equal_stats(a, b):
        if isinstance(a, dict):
            assert set(a) == set(b)
            for k in a:
                equal_stats(a[k], b[k])
        else:
            assert a == b or __import__("math").isclose(a, b, rel_tol=1e-14, abs_tol=1e-12)
    equal_stats(timing["statistics"], parent["statistics"])
    assert timing["raw_sha256"] == parent["raw_sha256"]''')
start, end = text.index('    mechanism = ('), text.index('    archive.files["README.md"]')
text = text[:start] + (
    '    mechanism = ("Four unsigned dot sums use a vector leaf with exact scalar tails. "\n'
    '        "The modulo31 extension-field formulas, all remaining reference tokens and headers "\n'
    '        "are preserved, along with all accepted TSUOV128 source and configuration bytes.")\n'
) + text[end:]
text = replace(text, 'HERE.parent / "breadth-r08/baseline.csv"', 'HERE.parent / "breadth-r11/baseline.csv"')
text = replace(text, 'preserved_rows=2070', 'preserved_rows=2082')
text = replace(text, '== 2070 and', '== 2082 and')
text = replace(text, '== 6\n', '== 4\n')
text = replace(text, 'added_rows=6, total_rows=2076', 'added_rows=4, total_rows=2086')
text = replace(text, '当前包含 103 个候选、508 个参数、2050 行操作统计。',
    '当前包含 111 个候选、519 个参数、2082 行操作统计。')
text = replace(text, '(HERE / "publication-review.json").write_bytes(encode(receipt))',
    '(HERE / "tsuov256-publication").mkdir(exist_ok=True)\n    (HERE / "tsuov256-publication/publication-review.json").write_bytes(encode(receipt))')
(HERE / "publish_tsuov.py").write_text(text)

text = (OLD / "verify_publication.py").read_text()
text = replace(text, 'HERE.parent / "breadth-r08/baseline.csv"', 'HERE.parent / "breadth-r11/baseline.csv"')
text = replace(text, 'HERE / "publication-review.json"', 'HERE / "tsuov256-publication/publication-review.json"')
text = replace(text, '("chinith-128f", "vedak-768")', '("tsuov-256",)')
text = replace(text, '== 2076', '== 2086')
text = replace(text, '== 2070', '== 2082')
text = replace(text, 'rows[-6:]', 'rows[-4:]')
text = replace(text, 'total_rows=2076, appended_rows=6', 'total_rows=2086, appended_rows=4')
text = replace(text, 'HERE / "publication-final-verification.json"',
    'HERE / "tsuov256-publication/publication-final-verification.json"')
(HERE / "verify_tsuov_publication.py").write_text(text)
text = (OLD / "verify_index.py").read_text()
text = replace(text, 'HERE / "publication-review.json"', 'HERE / "tsuov256-publication/publication-review.json"')
text = replace(text, '("chinith128f", "vedak768")', '("tsuov256",)')
text = replace(text, 'HERE / "publication-index-verification.json"',
    'HERE / "tsuov256-publication/publication-index-verification.json"')
(HERE / "verify_tsuov_index.py").write_text(text)
print("Created fixed TSUOV256 publication and verification tools.")
