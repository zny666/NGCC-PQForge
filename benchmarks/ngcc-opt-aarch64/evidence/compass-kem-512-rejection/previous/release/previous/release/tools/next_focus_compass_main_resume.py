"""Normalize copied API work paths while preserving exact compiled bytes."""
from pathlib import Path
import next_focus_compass_main as main
original=main.normalized
def normalized(closure,root,snapshot):
    work=Path(snapshot).parents[2]/"work"
    normalized_={}
    remainder={}
    for path,value in closure.items():
        p=Path(path)
        if p.is_relative_to(work):
            normalized_["WORK/"+str(p.relative_to(work))]=value
        else:remainder[path]=value
    normalized_.update(original(remainder,root,snapshot))
    return normalized_
main.normalized=normalized
if __name__=="__main__":main.main()
