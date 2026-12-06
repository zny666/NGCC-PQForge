"""Fresh 512-only trial after 384 failed the selective median gate."""
import inspect
import sys
import next_focus_compass_kem_rejection_select_trial as prior
from next_pair import C

t = prior.t
t.LANE = C/"focus-compass-kem-rejection-512-r195"
t.PARAMETERS = ("COMPASS-KEM-512",)

def setup():
    scope = dict(vars(prior), __file__=__file__)
    exec(compile(inspect.getsource(prior.setup), __file__, "exec"), scope)
    scope["setup"]()

def cohort():
    scope = dict(vars(prior.full), __file__=__file__)
    exec(compile(inspect.getsource(prior.full.cohort), __file__, "exec"), scope)
    scope["cohort"]()

if __name__ == "__main__":
    {"setup":setup, "cohort":cohort}[sys.argv[1]]()
