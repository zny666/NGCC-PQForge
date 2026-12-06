"""Freeze the confirmed 384-only source selection before main integration."""
import json
import sys
import next_focus_compass_predecode as adapter

t=adapter.trial
old=(t.R/"vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h").read_text()
t.HEADER = ("#if defined(SECURITY_LEVEL) && SECURITY_LEVEL == 384\n"+
            adapter.header+"\n#else\n"+old+"\n#endif\n")
t.LANE=t.C/"focus-compass-predecode-selected-r159"
t.PARAMETERS=("COMPASS-KEM-384",)

if __name__=="__main__":
    if sys.argv[1]=="setup":
        confirmation=json.loads((t.C/"focus-compass-predecode-confirm-r156/completed.json").read_text())
        assert confirmation["decisions"]["COMPASS-KEM-384"]=="PROMOTE"
        t.setup()
        t.save(t.LANE/"selector-freeze.json",dict(sha256=t.sha(__file__),
            adapter_sha256=t.sha(adapter.__file__),selected=t.PARAMETERS,
            header_sha256=t.sha(t.LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h")))
    else:
        assert sys.argv[1]=="cohort"
        rec=json.loads((t.LANE/"selector-freeze.json").read_text())
        assert t.sha(__file__)==rec["sha256"] and t.sha(adapter.__file__)==rec["adapter_sha256"]
        t.cohort()
