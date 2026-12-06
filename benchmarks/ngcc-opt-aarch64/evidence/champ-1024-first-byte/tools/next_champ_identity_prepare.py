"""Prepare independent full API and timing trial for the first-byte shortcut."""
from next_pair import H


def main():
    text = (H/"next_chime_fullblock_trial.py").read_text()
    text = text.replace("CHIME", "CHAMP").replace("next_chime_fullblock", "next_champ_identity")
    text = text.replace("next_chime_model", "next_champ_model")
    text = text.replace('PARAMETERS = ("CHAMP-1024",)', 'PARAMETERS = ("CHAMP-512", "CHAMP-1024")')
    text = text.replace('"hash-26"', '"hash-04"').replace("chime-fullblock-r116", "champ-identity-r118")
    text = text.replace("for width in (1024,):", "for width in (512,1024):")
    text = text.replace("vendor/ngcc-opt-aarch64/hash-26", "vendor/ngcc-opt-aarch64/hash-04")
    text = text.replace('H/"next_chime_perm_model.py", ', "")
    text = text.replace('    asm = "vendor/ngcc-opt-aarch64/hash-04/asm/permutation.S"\n    assert sha(TRIAL.lane/"current/project"/asm) == sha(TRIAL.lane/"candidate/project"/asm)',
        '''    for name in ("mul512.S", "mul1024.S"):
        asm = "vendor/ngcc-opt-aarch64/hash-04/asm/"+name
        assert sha(TRIAL.lane/"current/project"/asm) == sha(TRIAL.lane/"candidate/project"/asm)''')
    text = text.replace('    rate = 512 if width == 512 else 448', '    rate = 512')
    text = text.replace("independent sponge", "independent field matrix digest")
    text = text.replace("DIRECT FULL BLOCK", "FIRST BYTE IDENTITY")
    (H/"next_champ_identity_trial.py").write_text(text)
    audit = (H/"next_chime_fullblock_audit.py").read_text()
    audit = audit.replace("next_chime_fullblock", "next_champ_identity")
    audit = audit.replace("count = {'CHIME-512': 64, 'CHIME-1024': 65}[p]", "count = 66")
    audit = audit.replace("build/hash-26", "build/hash-04")
    audit = audit.replace("chime-fullblock-api-attempt", "champ-identity-api-attempt")
    audit = audit.replace("CHIME DIRECT FULL BLOCK", "CHAMP FIRST BYTE IDENTITY")
    audit = audit.replace("raw_records=9, total_samples=270", "raw_records=18, total_samples=540")
    (H/"next_champ_identity_audit.py").write_text(audit)
    print("CHAMP FIRST BYTE IDENTITY HELPERS PREPARED", flush=True)


if __name__ == "__main__":
    main()
