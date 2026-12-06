"""Clean second builds and full closures for remaining six Scloud profiles."""
from types import SimpleNamespace
import next_focus_scloud_transpose_gates as prior
import next_focus_scloud_transpose_remaining as supplement

g=prior.gate
t=supplement.adapter.trial
g.final=SimpleNamespace(base=t,L=t.L,PARAMETERS=t.PARAMETERS)
g.G=g.C/"focus-scloud-transpose-remaining-gates-r160"

if __name__=="__main__":
    g.parent()
    g.finish()
