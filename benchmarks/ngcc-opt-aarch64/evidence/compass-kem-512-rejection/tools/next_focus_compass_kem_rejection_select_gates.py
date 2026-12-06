"""Fresh clean selective KEM gates, binding shared trial globals last."""
import next_focus_compass_gates as gate
import next_focus_compass_kem_rejection_select_trial as trial

gate.t = trial.t
gate.G = gate.C / "focus-compass-kem-rejection-select-gates-r193"

if __name__ == "__main__":
    gate.gates()
