"""Clean build and actual-tree gates for the selective SIG384 sampler."""
import inspect
import sys
import next_focus_compass_stream_gates as gate
import next_focus_compass_sig_rejection_select_trial as trial
from next_pair import C

gate.T = trial.T
gate.L = trial.T.lane
gate.G = C/"focus-compass-rejection-select-gates-r187"
gate.stream.T = gate.stream.original.T = trial.T

def main():
    source = inspect.getsource(gate.main)
    source = source.replace(
        '("poly_stream_asm.c", "matrix_stream.h", "implementation.json")',
        '("poly_rejection_asm.c", "implementation.json")')
    scope = dict(vars(gate))
    exec(compile(source, __file__, "exec"), scope)
    scope["main"]()

if __name__ == "__main__":
    {"parent":gate.parent, "main":main}[sys.argv[1]]()
