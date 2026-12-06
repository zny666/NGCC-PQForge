"""Load CHIME-1024 full message blocks directly; retain its original tail path."""
from next_pair import R


def source(width):
    assert width == 1024
    text = (R/"vendor/ngcc-opt-aarch64/hash-26/glue/CHIME-1024.c").read_text()
    original = '''    uint8_t blk[64]={0};
    for (unsigned long long i=0;i<full;i++) {
        memcpy(blk,msg+i*rate,rate);
        pqf_chime_step(&s,blk,0);
    }
    memset(blk,0,sizeof(blk));'''
    replacement = '''    for (unsigned long long i=0;i<full;i++)
        pqf_chime_step(&s,msg+i*rate,0);
    uint8_t blk[64]={0};'''
    assert text.count(original) == 1
    return text.replace(original, replacement)
