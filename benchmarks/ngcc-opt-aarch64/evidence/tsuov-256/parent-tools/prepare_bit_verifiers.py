"""Create fixed BiT256 verification tools without changing older publications."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
OLD = HERE.parent / "breadth-r07"
text = (OLD / "verify_publication.py").read_text()
text = text.replace('HERE.parent / "breadth-r08/baseline.csv"', 'HERE.parent / "breadth-r10/baseline.csv"')
text = text.replace('HERE / "publication-review.json"', 'HERE / "bit256-publication/publication-review.json"')
text = text.replace('("chinith-128f", "vedak-768")', '("bit-256",)')
text = text.replace('== 2076', '== 2082').replace('== 2070', '== 2078')
text = text.replace('rows[-6:]', 'rows[-4:]')
text = text.replace('total_rows=2076, appended_rows=6', 'total_rows=2082, appended_rows=4')
text = text.replace('HERE / "publication-final-verification.json"',
    'HERE / "bit256-publication/publication-final-verification.json"')
(HERE / "verify_bit_publication.py").write_text(text)
text = (OLD / "verify_index.py").read_text()
text = text.replace('HERE / "publication-review.json"', 'HERE / "bit256-publication/publication-review.json"')
text = text.replace('("chinith128f", "vedak768")', '("bit256",)')
text = text.replace('HERE / "publication-index-verification.json"',
    'HERE / "bit256-publication/publication-index-verification.json"')
(HERE / "verify_bit_index.py").write_text(text)
print("Created fixed BiT256 verification tools.")
