"""Search S-box SSA schedules minimizing live scalar registers."""
import json
from next_pair import H, budget, save

OPS=[
 ("t0","eor",("a","b")),("t1","eor",("c","e")),("t2","orr",("a","c")),
 ("t3","mvn",("t0",)),("t4","eor",("d","t3")),
 ("be","and",("b","e")),("t5","eor",("t1","be")),
 ("ae","eor",("a","e")),("dt1","and",("d","t1")),("ct4","and",("c","t4")),
 ("dt5","eor",("d","t5")),("u0","and",("ae","t3")),("u1","and",("e","t1")),
 ("u2","eor",("u0","u1")),("y0","eor",("u2","ct4")),
 ("u3","and",("a","e")),("u4","eor",("t2","u3")),
 ("u5","orr",("b","dt5")),("y1","eor",("u4","u5")),
 ("u6","orr",("ae","t4")),("u7","eor",("c","dt1")),("y2","eor",("u7","u6")),
 ("u8","eor",("b","t2")),("y3","eor",("u8","dt1")),("y4","eor",("dt5","ct4"))]
OUTPUTS=set("y"+str(i) for i in range(5))


def schedule():
    inputs=set("abcde")
    states={0:(5,[],inputs)}
    for depth in range(len(OPS)):
        nextstates={}
        for mask,(peak,order,live) in states.items():
            done=inputs|{OPS[i][0] for i in range(len(OPS)) if mask>>i&1}
            for i,(dest,op,args) in enumerate(OPS):
                if mask>>i&1 or not set(args)<=done: continue
                newmask=mask|(1<<i)
                needed=OUTPUTS|set(a for j,(_,_,aa) in enumerate(OPS) if not newmask>>j&1 for a in aa)
                newlive=(live|{dest})&needed
                newpeak=max(peak,len(newlive),len(live))
                score=(newpeak,len(newlive))
                previous=nextstates.get(newmask)
                if previous is None or score<(previous[0],len(previous[2])):
                    nextstates[newmask]=(newpeak,order+[i],newlive)
        states=dict(sorted(nextstates.items(),key=lambda item:(item[1][0],len(item[1][2])))[:1024])
    peak,order,_=next(iter(states.values()))
    return peak,[OPS[i] for i in order]


if __name__=="__main__":
    with budget.slot(): peak,ops=schedule()
    save(H/"xrh-scalar-sbox-schedule.json",dict(peak_local_registers=peak,operations=ops))
    print(json.dumps(dict(peak_local_registers=peak,operations=ops),indent=2))
