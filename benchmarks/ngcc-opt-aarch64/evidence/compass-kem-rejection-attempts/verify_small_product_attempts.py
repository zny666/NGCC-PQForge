"""Verify archived exact bytes, timing hashes and complete build snapshots."""
import gzip
import hashlib
import json
from pathlib import Path

def validate(directory, expected_failed_builds=()):
    d=Path(directory)
    index=json.loads((d/"index.json").read_text())
    manifest=json.loads((d/"manifest.json").read_text())
    assert set(manifest)=={str(p.relative_to(d)) for p in d.rglob("*")
                          if p.is_file() and p.name!="manifest.json"}
    for rel,value in manifest.items():
        assert not Path(rel).is_absolute() and ".." not in Path(rel).parts
        assert hashlib.sha256((d/rel).read_bytes()).hexdigest()==value,rel
    def content(label):
        value=index[label]
        result=gzip.decompress((d/"objects"/(value+".gz")).read_bytes())
        assert hashlib.sha256(result).hexdigest()==value,label
        return result
    for label in index:
        assert not Path(label).is_absolute() and ".." not in Path(label).parts
        content(label)
    builds=raws=reviews=0
    failures=set()
    for label in index:
        if label.endswith("/timing-review.json"):
            rec=json.loads(content(label))
            assert rec["status"]=="PASS" and rec["decision"] in ("PROMOTE","HOLD")
            prefix=str(Path(label).parent)
            for tag,value in rec["raw_sha256"].items():
                assert index[prefix+"/"+tag+".json"]==value
                raw=json.loads(content(prefix+"/"+tag+".json"))
                assert raw["complete"] and raw["validation"]=="pass" and raw["worker_threads"]==1
                raws+=1
            reviews+=1
        elif label.endswith(".build.json"):
            rec=json.loads(content(label))
            if label in expected_failed_builds:
                assert rec["build_exit"] != 0 and rec["modules"] == []
                log = label.removesuffix(".json")+".log"
                assert b"gen_a" in content(log) and b"gen_at" in content(log)
                failures.add(label)
            else:
                assert rec["build_exit"]==0
            lane=Path(label).parts[1]
            snapshot=Path(rec["source_snapshot"])
            parts=snapshot.parts
            assert lane in parts
            relative=Path(*parts[parts.index(lane)+1:])
            for rel,value in rec["inputs_sha256"].items():
                key="trials/"+lane+"/"+str(relative/rel)
                assert index[key]==value,key
            builds+=1
    assert failures == set(expected_failed_builds)
    assert reviews and builds and raws==reviews*9
    return dict(status="PASS",paths=len(index),objects=len(set(index.values())),
                reviews=reviews,builds=builds,raw_records=raws)

if __name__=="__main__":
    import sys
    print(json.dumps(validate(sys.argv[1]),indent=2))
