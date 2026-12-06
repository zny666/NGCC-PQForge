"""Independent MOZI sponge and F-sponge wrapper around GF(16) matrix oracle."""
import importlib.util
from pathlib import Path

PATH=Path("/Users/bytedance/dev/PQForge/vendor/ngcc-opt-aarch64/hash-20/tests/model.py")
spec=importlib.util.spec_from_file_location("mozi_matrix",PATH)
matrix=importlib.util.module_from_spec(spec);spec.loader.exec_module(matrix)

def digest(message,bits,strength,outbits,xof=False):
    rate={384:160,512:128,768:152,1024:120}[strength]
    rounds=20 if strength<=512 else 24
    padded=bytearray((bits//(rate*8)+1)*rate)
    whole,tail=divmod(bits,8)
    padded[:whole]=message[:whole]
    padded[whole]=((message[whole]&(255<<(8-tail))) if tail else 0)|(128>>tail)
    state=bytearray(256)
    blocks=len(padded)//rate
    for i in range(blocks):
        for j in range(rate):state[j]^=padded[i*rate+j]
        if strength>512 and i==blocks-1:state[rate]^=128
        old=bytes(state)
        state=bytearray(matrix.oracle(state,rounds,matrix.RCON))
        if strength>512:
            for j in range(rate,256):state[j]^=old[j]
    if not xof:
        assert outbits==strength
        return bytes(state[:strength//8] if strength<=512 else state[256-strength//8:])
    output=bytearray()
    size=(outbits+7)//8
    while len(output)<size:
        output.extend(state[:min(rate,size-len(output))])
        if len(output)<size:state=bytearray(matrix.oracle(state,rounds,matrix.RCON))
    if outbits%8:output[-1]&=(255<<(8-outbits%8))&255
    return bytes(output)
