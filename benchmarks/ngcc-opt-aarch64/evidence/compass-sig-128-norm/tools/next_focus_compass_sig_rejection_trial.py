"""Fresh full signature cohort for screened eight-coefficient rejection."""
import inspect
import sys
import next_focus_compass_digest_trial as base
import next_focus_compass_sig_rejection_screen as screen
from next_small_hash_trial import HashTrial
from next_pair import C

T = HashTrial("sign-06",tuple(f"COMPASS-SIG-{n}" for n in (128,256,384,512)),
              C/"focus-compass-sig-rejection-kem-r183",base.T.runner_lane,__file__)
base.T = base.stream.T = base.stream.original.T = T
base.screen = screen

def setup():
    source=inspect.getsource(base.setup)
    source=source.replace('screen.L / "screen.json"', 'screen.L / "completed.json"', 1)
    source=source.replace('screen.L / "inputs/compass_sig_matrix_stream.h"', 'screen.L / "poly_stream_asm.c"')
    source=source.replace('screen.L / "screen.json"', 'screen.L / "2081281/screen.json"')
    source=source.replace('"candidate/project/vendor/ngcc-opt-aarch64/sign-06/matrix_stream.h"',
                          '"candidate/project/vendor/ngcc-opt-aarch64/sign-06/poly_stream_asm.c"')
    scope=dict(vars(base),__file__=__file__)
    exec(compile(source,__file__,"exec"),scope)
    scope["setup"]()

if __name__=="__main__":
    {"setup":setup,"cohort":base.stream.original.cohort}[sys.argv[1]]()
