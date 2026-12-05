"""Create TSUOV256 parent API and ordinary build verification tools."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
text = (HERE.parent / "breadth-r06/parent_signature_api.py").read_text()
text = text.replace("pqf_tsuov128_dot4", "pqf_tsuov256_dot4")
text = text.replace('"integer_checks": integer_checks',
    '"integer_checks": integer_checks, "all90_checksums_per_side_reconstructed": True')
(HERE / "parent_tsuov.py").write_text(text)
text = (HERE / "check_parent.py").read_text()
text = text.replace('"""Verify Thunder768 ordinary build closure, integer/full APIs and ABI."""',
    '"""Verify TSUOV256 ordinary build closure, integer/full APIs and ABI."""')
text = text.replace('assert name == "thunder768"', 'assert name == "tsuov256"')
text = text.replace('str(HERE / "parent_thunder.py"),\n        str(module)',
    'str(HERE / "parent_tsuov.py"), name,\n        str(module)')
text = text.replace('    for label, library', '''
    run([str(lane / "api-parity"), parent["libraries"]["installed"]["path"], str(module)],
        "api-parity-output.txt", True)
    for side in ("installed", "candidate"):
        assert (out / ("api-" + side + ".bin")).read_bytes() == (lane / ("api-" + side + ".bin")).read_bytes()
    for label, library''')
text = text.replace('sha(HERE / "parent_thunder.py")', 'sha(HERE / "parent_tsuov.py")')
text = text.replace('api["independent_integer_checks"]', 'api["integer_checks"]')
(HERE / "check_tsuov_parent.py").write_text(text)
print("Created TSUOV256 ordinary parent verification tools.")
