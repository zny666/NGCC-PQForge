"""Screen exact ordered 12/13-bit KEM sampling with guarded byte boundaries."""
import inspect
import next_focus_compass_sig_rejection_screen as base
from next_pair import R, C

L = C/"focus-compass-kem-rejection-r189"
BODY = r'''
static unsigned int rej_uniform(int16_t *r,unsigned int len,const uint8_t *buf,unsigned int buflen)
{
    unsigned ctr=0,pos=0;
#if COMPASS_KEM_Q == 3329
    while(len-ctr>=16 && buflen-pos>=24) {
        uint8x8x3_t b=vld3_u8(buf+pos);
        uint16x8_t mid=vmovl_u8(b.val[1]);
        uint16x8_t x=vandq_u16(vorrq_u16(vmovl_u8(b.val[0]),vshlq_n_u16(mid,8)),vdupq_n_u16(4095));
        uint16x8_t y=vorrq_u16(vshrq_n_u16(mid,4),vshlq_n_u16(vmovl_u8(b.val[2]),4));
        if(vmaxvq_u16(vmaxq_u16(x,y))<COMPASS_KEM_Q) {
            uint16x8x2_t pair={{x,y}};vst2q_u16((uint16_t *)(r+ctr),pair);ctr+=16;
        } else {
            uint16_t a[8],b[8];vst1q_u16(a,x);vst1q_u16(b,y);
            for(unsigned i=0;i<8;++i) {
                if(a[i]<COMPASS_KEM_Q)r[ctr++]=a[i];
                if(b[i]<COMPASS_KEM_Q)r[ctr++]=b[i];
            }
        }
        pos+=24;
    }
    while(ctr<len && buflen-pos>=3) {
        uint16_t x=(buf[pos]|((uint16_t)buf[pos+1]<<8))&4095;
        uint16_t y=(buf[pos+1]>>4)|((uint16_t)buf[pos+2]<<4);pos+=3;
        if(x<COMPASS_KEM_Q)r[ctr++]=x;
        if(ctr<len && y<COMPASS_KEM_Q)r[ctr++]=y;
    }
#elif COMPASS_KEM_Q == 7681
    while(len-ctr>=8 && buflen-pos>=13) {
        uint64_t lo,hi=0;memcpy(&lo,buf+pos,8);memcpy(&hi,buf+pos+8,5);
        uint16_t a[8]={(lo>>0)&8191,(lo>>13)&8191,(lo>>26)&8191,(lo>>39)&8191,
                      ((lo>>52)|(hi<<12))&8191,(hi>>1)&8191,(hi>>14)&8191,(hi>>27)&8191};
        uint16x8_t v=vld1q_u16(a);
        if(vmaxvq_u16(v)<COMPASS_KEM_Q){vst1q_s16(r+ctr,vreinterpretq_s16_u16(v));ctr+=8;}
        else for(unsigned i=0;i<8;++i)if(a[i]<COMPASS_KEM_Q)r[ctr++]=a[i];
        pos+=13;
    }
    uint32_t bits=0;unsigned active=0;
    while(ctr<len) {
        while(active<13 && pos<buflen){bits|=(uint32_t)buf[pos++]<<active;active+=8;}
        if(active<13)break;
        uint16_t x=bits&8191;bits>>=13;active-=13;
        if(x<COMPASS_KEM_Q)r[ctr++]=x;
    }
#endif
    return ctr;
}
'''

def author():
    return (R/"vendor/ngcc/kem-11/Implementations and Test_Vectors/Implementations/Reference_Implementation/COMPASS-KEM-128/indcpa.c").read_text()

def reference():
    text=author()
    start=text.index("static unsigned int rej_uniform(")
    end=text.index("\n/*************************************************",start)
    return text[start:end]

def candidate():
    source=author()
    return '#include <arm_neon.h>\n'+source.replace(reference(),BODY)

def main():
    source=inspect.getsource(base.main)
    source=source.replace('(2081281,8380417)', '(3329,7681)')
    source=source.replace('int32_t', 'int16_t')
    source=source.replace('#define Q {q}', '#define Q {q}\\n#define COMPASS_KEM_Q Q')
    source=source.replace('"poly_stream_asm.c"', '"indcpa_rejection_reference.inc"')
    scope=dict(vars(base),L=L,BODY=BODY,reference=reference,candidate=candidate,
               TEST=base.TEST.replace("int32_t","int16_t"),__file__=__file__)
    exec(compile(source,__file__,"exec"),scope)
    scope["main"]()

if __name__=="__main__":
    main()
