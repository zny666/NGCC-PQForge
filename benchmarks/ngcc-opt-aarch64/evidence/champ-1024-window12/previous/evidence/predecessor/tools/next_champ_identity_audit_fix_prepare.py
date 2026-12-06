"""Preserve the original audit and qualify the 64 distinct CHAMP lengths."""
from next_pair import H


def main():
    original = (H/"next_champ_identity_audit.py").read_text()
    assert original.count("count = 66") == 1
    corrected = original.replace("count = 66", "count = 64")
    corrected = corrected.replace('dest/"next_champ_identity_audit.py"', 'dest/"next_champ_identity_audit_fixed.py"')
    (H/"next_champ_identity_audit_fixed.py").write_text(corrected)
    print("CHAMP AUDIT COUNT CORRECTED: 64 DISTINCT LENGTHS", flush=True)


if __name__ == "__main__":
    main()
