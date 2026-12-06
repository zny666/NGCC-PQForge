"""Preserve failed packaging and bind exact full submitted ten-record KATs."""
import gzip
import json
import shutil
import next_focus_scloud_publish as p
old_seal=p.seal
def seal(d):
    a=json.loads((d/"acceptance.json").read_text())
    a["submitted_kat_sha256"]={}
    for name in a["full_kat_sha256"]:
        source=p.R/"vendor/ngcc/kem-35/Implementations and Test_Vectors/Test_Vectors"/name
        assert p.sha(source)==a["full_kat_sha256"][name]
        target=d/"submitted-kat"/(name+".gz")
        target.parent.mkdir(exist_ok=True)
        target.write_bytes(gzip.compress(source.read_bytes(),mtime=0))
        a["submitted_kat_sha256"][name]=p.sha(source)
    p.save(d/"acceptance.json",a)
    p.copy(__file__,d/"tools/next_focus_scloud_publish_resume.py")
    old_seal(d)
p.seal=seal
if __name__=="__main__":
    for parameter in p.g.final.PARAMETERS:
        dest=p.R/"benchmarks/ngcc-opt-aarch64/evidence"/(parameter.lower()+"-fused-squeeze")
        if dest.exists():
            target=p.C/"focus-scloud-package-failure-r143"/parameter
            target.parent.mkdir(exist_ok=True)
            assert not target.exists()
            shutil.move(str(dest),target)
    p.publish()
