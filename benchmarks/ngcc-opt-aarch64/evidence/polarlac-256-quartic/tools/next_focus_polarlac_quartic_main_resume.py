"""Resume actual main after restoring a missing Python import path."""
import inspect
import sys
import next_focus_polarlac_quartic_main as adapter
from next_pair import R
sys.path.insert(0,str(R/"tools"))

def main():
    release=adapter.release
    source=inspect.getsource(release.main)
    source=source.replace('G.mkdir()','G.mkdir(exist_ok=True)')
    source=source.replace('(G/p).mkdir()','(G/p).mkdir(exist_ok=True)')
    source=source.replace('trial.prior.decoder(p,"main")','bind_oracle(p,"main")')
    source=source.replace('for side in ("current","candidate","parent"):pointwise(p,side)',
                         'for side in ("current","candidate","parent"):\n'
                         '            if not (G/p/("pointwise-"+side+".json")).exists():pointwise(p,side)')
    scope=dict(vars(release),bind_oracle=adapter.bind_oracle)
    exec(compile(source,__file__,"exec"),scope)
    scope["main"]()

if __name__=="__main__":main()
