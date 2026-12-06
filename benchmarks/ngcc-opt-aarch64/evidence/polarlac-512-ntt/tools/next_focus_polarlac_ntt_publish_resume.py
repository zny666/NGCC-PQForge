"""Resume incomplete NTT packaging without modifying frozen adapters."""
import inspect
import next_focus_polarlac_ntt_publish as adapter

source = inspect.getsource(adapter.main)
source = source.replace('source = source.replace(\'p.lower() + "-pointwise"\'',
    'source = source.replace("d.mkdir()", "d.mkdir(exist_ok=True)")\n    source = source.replace(\'p.lower() + "-pointwise"\'')
scope = dict(vars(adapter))
exec(compile(source, __file__, "exec"), scope)
if __name__ == "__main__":
    scope["main"]()
