"""Fresh isolated release gates; no main source publication at this stage."""
import sys
import next_focus_compass_gates as gate
import next_focus_compass_predecode as adapter

gate.t = adapter.trial
gate.G = gate.C/"focus-compass-predecode-gates-r153"
sys.path.insert(0, str(gate.G/"parent/project/tools"))

if __name__ == "__main__":
    gate.gates()
