"""Preserve the author matrix aliases in a fresh immutable KEM candidate."""
import inspect
import sys
import next_focus_compass_kem_rejection_trial as prior
from next_pair import C

t=prior.t
t.LANE=C/"focus-compass-kem-rejection-kem-r191"

def setup():
    source=inspect.getsource(prior.setup)
    source=source.replace('shutil.copy2(candidate, overlay/"indcpa_rejection_reference.inc")',
        '(overlay/"indcpa_rejection_reference.inc").write_text('
        '\'#define gen_a(A,B) gen_matrix(A,B,0)\\\\n#define gen_at(A,B) gen_matrix(A,B,1)\\\\n\'+candidate.read_text())')
    # The replacement is embedded inside the setup generator's triple string.
    scope=dict(vars(prior),__file__=__file__)
    exec(compile(source,__file__,"exec"),scope)
    scope["setup"]()

def cohort():
    scope=dict(vars(prior),__file__=__file__)
    exec(compile(inspect.getsource(prior.cohort),__file__,"exec"),scope)
    scope["cohort"]()

if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
