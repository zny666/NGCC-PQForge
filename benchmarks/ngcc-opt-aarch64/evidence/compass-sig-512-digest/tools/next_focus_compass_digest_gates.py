"""Bind the new digest trial explicitly for clean second-build validation."""
import next_focus_compass_stream_gates as gate
import next_focus_compass_digest_trial as trial

gate.T = trial.T
gate.L = trial.T.lane
gate.G = gate.C / "focus-compass-digest-gates-r172"
gate.stream.T = gate.stream.original.T = trial.T

if __name__ == "__main__":
    gate.parent()
