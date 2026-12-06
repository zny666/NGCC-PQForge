"""Resume the unmodified release gate with its copied tools import directory."""
import sys
import next_focus_compass_gates as gate
sys.path.insert(0,str(gate.G/"parent/project/tools"))
if __name__=="__main__":
    gate.gates()
