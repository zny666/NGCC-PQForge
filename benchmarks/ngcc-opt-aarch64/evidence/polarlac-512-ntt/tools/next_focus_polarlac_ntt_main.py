"""Fresh actual-main adapter for independently confirmed NTT butterflies."""
import inspect
import next_focus_polarlac_pointwise_release as release
import next_focus_polarlac_ntt_trial as trial
import next_focus_polarlac_ntt_confirm as confirmation
from next_pair import C

T = trial.T
base_module = T.module
T.module = lambda p,s: T.lane/"main"/p/"build/modules/kem-30/lib"/("lib"+p+".so") if s == "main" else base_module(p,s)
release.T = T
release.G = C/"focus-polarlac-ntt-release-r179"
release.trial = trial.base
release.trial.T = release.trial.prior.T = T
release.confirmation = confirmation
confirmation.T = T
confirmation.recompute = trial.recompute

if __name__ == "__main__":
    source = inspect.getsource(release.main)
    assert source.count('trial.prior.decoder(p,"main")') == 1
    source = source.replace('trial.prior.decoder(p,"main")', 'confirmation.transform(p,"main")')
    scope = dict(vars(release))
    exec(compile(source, __file__, "exec"), scope)
    scope["main"]()
