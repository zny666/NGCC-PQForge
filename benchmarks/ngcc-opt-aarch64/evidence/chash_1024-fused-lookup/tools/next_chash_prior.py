"""Preserve exact current C Hash comparison rows and bound raw evidence."""
from next_pair import budget
from next_chash_fused_trial import TRIAL
from next_hash_tail_prior_archive import collect
import json


if __name__=="__main__":
    TRIAL.frozen()
    rows=json.loads((TRIAL.lane/"previous-table-rows.json").read_text())
    with budget.slot():
        for p in TRIAL.parameters:collect(TRIAL.lane,TRIAL.identity,p,rows)
