"""Draft Duet two-bank round schedule; preserve alias writeback each round."""
from next_pair import R
import re


def swapped(text):
    def register(match):
        kind,index=match[1],int(match[2])
        if 0<=index<=14:index+=17
        elif 17<=index<=31:index-=17
        return kind+str(index)
    return re.sub(r"\b([vd])(\d+)\b",register,text)


def function(text,size):
    round_label=f".Lduet{size}_round:"
    start=text.index(round_label)
    end=text.index("    mov v17.16b, v0.16b",start)
    count=text.index("    subs w2, w2, #1",end)
    copies=text[end:count]
    assert copies=="".join(f"    mov v{17+i}.16b, v{i}.16b\n" for i in range(15))
    body=text[start+len(round_label)+1:end]
    store_label=f".Lduet{size}_store:"
    store_start=text.index(store_label,count)
    after_store=text.index(f"    cbnz w2, .Lduet{size}_round",store_start)
    stores=text[store_start+len(store_label)+1:after_store]
    epilogue_start=text.index("    ldp d10, d11, [sp, #16]",after_store)
    epilogue=text[epilogue_start:]
    # Returned source includes the original no-op return label and ret.
    assert epilogue.rstrip().endswith("ret")
    return (text[:start]+round_label+"\n"+body+
            f"    subs w2, w2, #1\n    cbnz x7, .Lduet{size}_store_low\n"
            f"    cbz w2, .Lduet{size}_store_low\n.Lduet{size}_round_b:\n"+
            swapped(body)+
            f"    subs w2, w2, #1\n    cbnz x7, {store_label[:-1]}\n"
            f"    b.ne .Lduet{size}_round\n"+store_label+"\n"+stores+
            f"    cbnz w2, .Lduet{size}_round\n.Lduet{size}_epilogue:\n"+epilogue+
            f".Lduet{size}_store_low:\n"+swapped(stores)+
            f"    cbnz w2, .Lduet{size}_round_b\n    b .Lduet{size}_epilogue\n")


def assembly():
    text=(R/"vendor/ngcc-opt-aarch64/hash-08/asm/duet.S").read_text()
    first=text.index(".p2align 4\n.globl FN(pqf_duet960)")
    second=text.index(".p2align 4\n.globl FN(pqf_duet1920)")
    return text[:first]+function(text[first:second],960)+function(text[second:],1920)
