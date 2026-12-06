"""Fresh adapter supporting inline vector functions and author macro dimensions."""
import inspect
import re
import next_focus_scloud_rowpad_screen as base
from next_pair import C
L=C/"focus-scloud-rowpad-r228"

def function(text,name):
    match=re.search(r"(?:static\s+)?(?:inline\s+)?(?:void|uint16x8_t)\s+"+name+r"\s*\([^)]*\)\s*\{",text)
    assert match,name
    end,depth=match.end(),1
    while depth:
        depth+=(text[end]=="{")-(text[end]=="}");end+=1
    return match.start(),end,text[match.end():end-1]

def main():
    source=inspect.getsource(base.main)
    old='''dims={n:int(re.search(r"#define "+n+r" (\\d+)",text)[1])
              for n in ("scloudplus_n","scloudplus_a_bytes_per_row","scloudplus_a_blocks_per_row","scloudplus_a_padded_bytes_per_row","scloudplus_seedA_bytes")}'''
    new='''dims={n:int(re.search(r"#define "+n+r" (\\d+)",text)[1])
              for n in ("scloudplus_n","scloudplus_seedA_bytes")}
        for macro in ("#define scloudplus_a_bytes_per_row ((scloudplus_n * scloudplus_logq) / 8)",
                      "#define scloudplus_a_blocks_per_row SCLOUDPLUS_DIV_CEIL(scloudplus_a_bytes_per_row, 16)",
                      "#define scloudplus_a_padded_bytes_per_row (scloudplus_a_blocks_per_row * 16U)",
                      "#define scloudplus_logq 10"):
            assert macro in text
        dims["scloudplus_a_bytes_per_row"]=dims["scloudplus_n"]*10//8
        dims["scloudplus_a_blocks_per_row"]=(dims["scloudplus_a_bytes_per_row"]+15)//16
        dims["scloudplus_a_padded_bytes_per_row"]=dims["scloudplus_a_blocks_per_row"]*16'''
    assert old in source
    source=source.replace(old,new)
    scope=dict(vars(base),L=L,function=function,__file__=__file__)
    exec(compile(source,__file__,"exec"),scope);scope["main"]()

if __name__=="__main__":main()
