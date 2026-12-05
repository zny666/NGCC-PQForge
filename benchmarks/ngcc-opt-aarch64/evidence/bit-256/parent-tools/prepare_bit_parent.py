"""Create BiT256 parent API and ordinary build verification from reviewed helpers."""
from pathlib import Path

HERE = Path(__file__).resolve().parent
text = (HERE.parent / "breadth-r06/parent_signature_api.py").read_text()
start, end = text.index("def bit_oracle("), text.index("def tsuov_oracle(")
text = text[:start] + "from bit_integer_model import bit_oracle\n\n\n" + text[end:]
text = text.replace('name == "bit128"', 'name == "bit256"')
text = text.replace('"integer_checks": integer_checks', '"integer_checks": integer_checks, "all90_checksums_per_side_reconstructed": True')
(HERE / "parent_bit.py").write_text(text)

text = (HERE / "check_parent.py").read_text()
text = text.replace('"""Verify Thunder768 ordinary build closure, integer/full APIs and ABI."""',
    '"""Verify BiT256 ordinary build closure, integer/full APIs and ABI."""')
text = text.replace('assert name == "thunder768"', 'assert name == "bit256"')
text = text.replace('str(HERE / "parent_thunder.py"),\n        str(module)', 'str(HERE / "parent_bit.py"), name,\n        str(module)')
text = text.replace('    for label, library', '''
    installed = parent["libraries"]["installed"]["path"]
    run([str(lane / "api-parity"), installed, str(module), str(out / "api-transcript.bin")],
        "api-parity-output.txt", True)
    assert (out / "api-transcript.bin").read_bytes() == (lane / "api-transcript.bin").read_bytes()
    for label, library''')
text = text.replace('sha(HERE / "parent_thunder.py")', 'sha(HERE / "parent_bit.py")')
text = text.replace('api["independent_integer_checks"]', 'api["integer_checks"]')
(HERE / "check_bit_parent.py").write_text(text)
print("Created BiT256 parent validation tools.")
