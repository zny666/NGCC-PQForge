"""Supply the standard project-tools import path for resumable clean gates."""
import sys
import next_focus_compass_kem_rejection_512_gates as adapter

sys.path.insert(0, str(adapter.gate.R/"tools"))

if __name__ == "__main__":
    adapter.gate.gates()
