"""Independent Duet bit-truth-table model and two-branch sponge construction."""
from functools import lru_cache
from next_pair import R
import importlib.util

path=R/"vendor/ngcc-opt-aarch64/hash-08/tests/oracle.py"
spec=importlib.util.spec_from_file_location("duet_truth_oracle",path)
oracle=importlib.util.module_from_spec(spec);spec.loader.exec_module(oracle)
PI=(
0x243f6a8885a308d3,0x13198a2e03707344,0xa4093822299f31d0,0x082efa98ec4e6c89,
0x452821e638d01377,0xbe5466cf34e90c6c,0xc0ac29b7c97c50dd,0x3f84d5b5b5470917,
0x9216d5d98979fb1b,0xd1310ba698dfb5ac,0x2ffd72dbd01adfb7,0xb8e1afed6a267e96,
0xba7c9045f12c7f99,0x24a19947b3916cf7,0x0801f2e2858efc16,0x636920d871574e69,
0xa458fea3f4933d7e,0x0d95748f728eb658,0x718bcd5882154aee,0x7b54a41dc25a59b5,
0x9c30d5392af26013,0xc5d1b023286085f0,0xca417918b8db38ef,0x8e79dcb0603a180e)
E=(
0xb7e151628aed2a6a,0xbf7158809cf4f3c7,0x62e7160f38b4da56,0xa784d9045190cfef,
0x324e7738926cfbe5,0xf4bf8d8d8c31d763,0xda06c80abb1185eb,0x4f7c7b5757f59584,
0x90cfd47d7c19bb42,0x158d9554f7b46bce,0xd55c4d79fd5f24d6,0x613c31c3839a2ddf,
0x8a9a276bcfbfa1c8,0x77c56284dab79cd4,0xc2b3293d20e9e5ea,0xf02ac60acc93ed87,
0x4422a52ecb238fee,0xe5ab6add835fd1a0,0x753d0a8f78e537d2,0xb95bb79d8dcaec64,
0x2c1e9f23b829b5c2,0x780bf38737df8bb3,0x00d01334a0d0bd86,0x45cbfa73a6160ffe,
0x393c48cbbbca060f,0x0ff8ec6d31beb5cc,0xeed7f2f0bb088017,0x163bc60df45a0ecb,
0x1bcd289b06cbbfea,0x21ad08e1847f3f73,0x78d56ced94640d6e,0xf0d3d37be67008e1,
0x86d1bf275b9b241d,0xeb64749a47dfdfb9,0x6632c3eb061b6472,0xbbf84c26144e49c2)
SIGMA={512:(3,0,5,1,4,2),768:(9,2,15,0,6,12,4,16,1,10,7,14,3,11,5,13,8),
       1024:(6,2,10,0,4,8,1,9,5,11,3,7)}

@lru_cache(maxsize=4096)
def digest(message,bits,width,outbits=None):
    outbits=width if outbits is None else outbits
    assert width in SIGMA and 0<bits+1 and 0<outbits<=8192
    rate={512:48,768:136,1024:96}[width];r=rate//8;n=15 if width==512 else 30
    rounds=12 if width==512 else 18;constants=PI if width==512 else E
    A,B,capacity=[0]*r,[0]*r,[0]*(n-r)
    def branch(data,cap,which):
        words=data+cap
        for constant in constants[which*rounds:(which+1)*rounds]:
            words=oracle.round_oracle(words,constant)
        return words[:r],[x^y for x,y in zip(words[r:],cap)]
    padded=bytearray(message[:bits//8])
    padded.append(((message[bits//8] if bits%8 else 0)&(255<<(8-bits%8)&255))|(128>>(bits%8)))
    padded.extend(bytes((-len(padded))%rate))
    for pos in range(0,len(padded),rate):
        block=[int.from_bytes(padded[pos+j:pos+j+8],"big") for j in range(0,rate,8)]
        A,capacity=branch([a^m for a,m in zip(A,block)],capacity,0)
        B,capacity=branch([b^block[j] for b,j in zip(B,SIGMA[width])],capacity,1)
    output=bytearray()
    which=0
    while True:
        output.extend(b"".join(x.to_bytes(8,"big") for x in capacity))
        if len(output)*8>=outbits:break
        if which==0:A,capacity=branch(A,capacity,0)
        else:B,capacity=branch(B,capacity,1)
        which^=1
    output=output[:(outbits+7)//8]
    if outbits%8:output[-1]&=255<<(8-outbits%8)&255
    return bytes(output)
