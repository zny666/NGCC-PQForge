"""Clean-build full KEM gates for the 512-only candidate."""
import next_focus_compass_gates as gate
import next_focus_compass_kem_rejection_512_trial as trial

gate.t = trial.t
gate.G = gate.C/"focus-compass-kem-rejection-512-gates-r196"

if __name__ == "__main__":
    gate.gates()
