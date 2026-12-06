"""Prepare a distinct Vedak byte-copy padding experiment."""
from next_pair import H, R


def main():
    model = (H/"parent_vedak1024.py").read_text()
    start = model.index("MASK32, MASK64")
    stop = model.index("\ndef checksum(")
    model = "from pathlib import Path\nimport re\n"+model[start:stop]
    model = model.replace("REPO / ", "Path('/Users/bytedance/dev/PQForge') / ")
    (H/"next_vedak_bytepadding_model.py").write_text(model)
    trial = (H/"next_champ_window12_trial.py").read_text()
    trial = trial.replace("next_champ_window12", "next_vedak_bytepadding")
    trial = trial.replace("next_champ_model", "next_vedak_bytepadding_model")
    trial = trial.replace('("CHAMP-512", "CHAMP-1024")', '("Vedak-512", "Vedak-768", "Vedak-1024")')
    trial = trial.replace('HashTrial("hash-04"', 'HashTrial("hash-27"')
    trial = trial.replace("champ-window12-r119", "vedak-bytepadding-r120")
    trial = trial.replace("for width in (512,1024):", "for width in (512,768,1024):")
    trial = trial.replace('rel = f"vendor/ngcc-opt-aarch64/hash-04/glue/CHAMP-{width}.c"',
                          'rel = f"vendor/ngcc-opt-aarch64/hash-27/glue/Vedak-{width}/CryptHash_AlgorithmInstance.c"')
    trial = trial.replace('for name in ("mul512.S", "mul1024.S"):', 'for name in ("sbox.S", "sbox768.S", "sbox1024.S"):')
    trial = trial.replace('"vendor/ngcc-opt-aarch64/hash-04/asm/"', '"vendor/ngcc-opt-aarch64/hash-27/asm/"')
    trial = trial.replace("rate = 512", "rate = 2560-2*width")
    trial = trial.replace("CHAMP", "VEDAK").replace("TWELVE BIT WINDOW", "BYTE COPY PADDING")
    trial = trial.replace("independent field matrix digest", "independent integer sponge and forty-round permutation")
    (H/"next_vedak_bytepadding_trial.py").write_text(trial)
    audit = (H/"next_champ_window12_audit_fixed.py").read_text()
    audit = audit.replace("next_champ_window12", "next_vedak_bytepadding")
    audit = audit.replace("champ-window12-api-attempt", "vedak-bytepadding-api-attempt")
    audit = audit.replace("count = 96", 'count = 96 if p == "Vedak-1024" else 98')
    audit = audit.replace("hash-04.build.json", "hash-27.build.json")
    audit = audit.replace("raw_records=18, total_samples=540", "raw_records=27, total_samples=810")
    audit = audit.replace("CHAMP TWELVE BIT WINDOW", "VEDAK BYTE COPY PADDING")
    (H/"next_vedak_bytepadding_audit.py").write_text(audit)
    print("VEDAK BYTE PADDING HELPERS PREPARED", flush=True)


if __name__ == "__main__":
    main()
