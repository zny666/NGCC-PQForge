"""Draft paired state loads and routed stores; never modifies published inputs."""
import re
from next_pair import R

def assembly(text=None):
    if text is None:text=(R/"vendor/ngcc-opt-aarch64/hash-20/asm/mozi.S").read_text()
    for i in range(0,16,2):
        old=f"    ldr q{i}, [x0, #{i*16}]\n    ldr q{i+1}, [x0, #{(i+1)*16}]\n"
        new=f"    ldp q{i}, q{i+1}, [x0, #{i*16}]\n"
        assert text.count(old)==1;text=text.replace(old,new)
    begin=text.index(".macro mozi_store ")
    end=text.index(".endm",begin)
    body=text[begin:end]
    lines=body.splitlines(keepends=True)
    header,stores=lines[0],lines[1:]
    assert len(stores)==16
    result=[header]
    for i in range(0,16,2):
        first=re.fullmatch(r"    str (\\[abcd][0-3]), \[x0, #(\d+)\]\n",stores[i])
        second=re.fullmatch(r"    str (\\[abcd][0-3]), \[x0, #(\d+)\]\n",stores[i+1])
        assert first and second
        assert int(first[2])==i*16 and int(second[2])==(i+1)*16
        result.append(f"    stp {first[1]}, {second[1]}, [x0, #{first[2]}]\n")
    return text[:begin]+"".join(result)+text[end:]
