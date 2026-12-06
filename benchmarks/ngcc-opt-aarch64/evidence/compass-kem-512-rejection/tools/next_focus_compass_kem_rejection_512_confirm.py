"""Fresh confirmation adapter for the narrower 512-only release."""
import inspect
import next_focus_compass_kem_rejection_select_confirm as prior
import next_focus_compass_kem_rejection_512_gates as adapter

g = adapter.gate
L = g.C/"focus-compass-kem-rejection-512-confirm-r197"

if __name__ == "__main__":
    source = inspect.getsource(prior)
    source = source[source.index('if __name__ == "__main__":'):]
    exec(compile(source, __file__, "exec"), dict(vars(prior), g=g, L=L, __name__="__main__"))
