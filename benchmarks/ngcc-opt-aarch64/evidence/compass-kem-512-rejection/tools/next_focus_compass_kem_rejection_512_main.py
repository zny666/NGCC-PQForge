"""Fresh 512-only integration adapter with full source rollback."""
import inspect
import next_focus_compass_kem_rejection_select_main as prior
import next_focus_compass_kem_rejection_512_gates as adapter

g = adapter.gate
prior.main_adapter.main.g = g

if __name__ == "__main__":
    source = inspect.getsource(prior.integrate).replace(
        "focus-compass-kem-rejection-select-confirm-r194",
        "focus-compass-kem-rejection-512-confirm-r197")
    scope = dict(vars(prior), g=g)
    exec(compile(source, __file__, "exec"), scope)
    scope["integrate"]()
