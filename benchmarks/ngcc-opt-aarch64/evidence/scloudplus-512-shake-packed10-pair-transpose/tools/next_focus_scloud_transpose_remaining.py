"""Complete the other Scloud AES/SHAKE levels in an independently frozen lane."""
import json
import sys
import next_focus_scloud_transpose as adapter

adapter.trial.L = adapter.trial.C/"focus-scloud-transpose-remaining-r157"
adapter.trial.PARAMETERS = tuple(f"Scloudplus-{n}-{mode}-packed10"
                                for n in (192,256,384) for mode in ("AES","SHAKE"))
if __name__=="__main__":
    if sys.argv[1]=="setup":
        adapter.setup()
        adapter.trial.save(adapter.trial.L/"supplement-freeze.json",
                           {"sha256":adapter.trial.sha(__file__)})
    else:
        assert sys.argv[1]=="cohort"
        assert adapter.trial.sha(__file__)==json.loads(
            (adapter.trial.L/"supplement-freeze.json").read_text())["sha256"]
        adapter.cohort()
