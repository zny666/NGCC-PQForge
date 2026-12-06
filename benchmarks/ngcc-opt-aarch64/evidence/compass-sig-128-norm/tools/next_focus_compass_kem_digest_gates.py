"""Full clean-build gates for the new COMPASS KEM digest packing."""
import sys
import next_focus_compass_gates as gate
import next_focus_compass_kem_digest_trial as trial

gate.t = trial.t
gate.G = gate.C / "focus-compass-kem-digest-gates-r174"
sys.path.insert(0, str(gate.R / "tools"))

if __name__ == "__main__":
    gate.gates()
