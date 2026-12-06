"""Prepare an independent S-box trial using the immutable Vedak API oracle."""
from next_pair import H


def main():
    trial = (H/"next_vedak_bytepadding_trial.py").read_text()
    trial = trial.replace("from next_vedak_bytepadding import source", "from next_vedak_sboxfour import source")
    trial = trial.replace('H/"next_vedak_bytepadding.py"', 'H/"next_vedak_sboxfour.py"')
    trial = trial.replace("vedak-bytepadding-r120", "vedak-sboxfour-r122")
    start = trial.index("    for width in (512,768,1024):")
    end = trial.index("    TRIAL.stage(changes)", start)
    trial = trial[:start]+'''    for name in ("sbox.S", "sbox768.S", "sbox1024.S"):
        rel = "vendor/ngcc-opt-aarch64/hash-27/asm/"+name
        changes[rel] = ((R/rel).read_text(), source(name))
'''+trial[end:]
    start = trial.index('    for name in ("sbox.S", "sbox768.S", "sbox1024.S"):', trial.index('    TRIAL.stage(changes)'))
    end = trial.index("\n\ndef full", start)
    trial = trial[:start]+trial[end:]
    trial = trial.replace("BYTE COPY PADDING", "FOUR CHAIN SBOX")
    (H/"next_vedak_sboxfour_trial.py").write_text(trial)
    audit = (H/"next_vedak_bytepadding_audit.py").read_text()
    audit = audit.replace("next_vedak_bytepadding_trial", "next_vedak_sboxfour_trial")
    audit = audit.replace("next_vedak_bytepadding_audit", "next_vedak_sboxfour_audit")
    audit = audit.replace("vedak-bytepadding-api-attempt", "vedak-sboxfour-api-attempt")
    audit = audit.replace("BYTE COPY PADDING", "FOUR CHAIN SBOX")
    (H/"next_vedak_sboxfour_audit.py").write_text(audit)
    print("VEDAK FOUR CHAIN SBOX HELPERS PREPARED", flush=True)


if __name__ == "__main__":
    main()
