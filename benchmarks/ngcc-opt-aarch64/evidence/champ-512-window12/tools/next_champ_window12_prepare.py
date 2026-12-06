"""Prepare window trial, explicitly count the deduplicated boundary cases."""
from next_pair import H


def main():
    trial = (H/"next_champ_identity_trial.py").read_text()
    trial = trial.replace("next_champ_identity", "next_champ_window12")
    trial = trial.replace("champ-identity-r118", "champ-window12-r119")
    trial = trial.replace("FIRST BYTE IDENTITY", "TWELVE BIT WINDOW")
    trial = trial.replace('    fns, libs = {}, {}', '    sizes = sorted(set(sizes) | set(range(17,49)))\n    fns, libs = {}, {}')
    (H/"next_champ_window12_trial.py").write_text(trial)
    audit = (H/"next_champ_identity_audit_fixed.py").read_text()
    audit = audit.replace("next_champ_identity", "next_champ_window12")
    audit = audit.replace("champ-identity-api-attempt", "champ-window12-api-attempt")
    audit = audit.replace("count = 64", "count = 96")
    audit = audit.replace("FIRST BYTE IDENTITY", "TWELVE BIT WINDOW")
    (H/"next_champ_window12_audit_fixed.py").write_text(audit)
    print("CHAMP WINDOW HELPERS PREPARED: 96 DISTINCT LENGTHS", flush=True)


if __name__ == "__main__":
    main()
