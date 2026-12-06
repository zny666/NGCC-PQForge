"""Sponge model composed with the verified scalar MasterCube round oracle."""
from next_mcube_model import oracle

def transform(data):
    return bytes(a^b for a,b in zip(oracle(data,9),oracle(data,9,True)))

def digest(message,bits,width):
    rate={512:120,768:88,1024:56}[width]
    whole_blocks,tail=divmod(bits,rate*8)
    padded=bytearray(rate)
    start=whole_blocks*rate
    size=(tail+7)//8
    padded[:size]=message[start:start+size]
    whole,partial=divmod(tail,8)
    if partial:padded[whole]&=(255<<(8-partial))&255
    padded[whole]|=128>>partial
    padded[-1]|=1
    blocks=[message[i*rate:(i+1)*rate] for i in range(whole_blocks)]+[bytes(padded)]
    if tail==rate*8-1:blocks.append(bytes(rate-1)+b"\x01")
    state=bytes(192)
    for block in blocks:
        state=transform(bytes(a^b for a,b in zip(state,block+bytes(192-rate))))
    output=bytearray()
    while len(output)<width//8:
        output.extend(state[:min(rate,width//8-len(output))])
        if len(output)<width//8:state=transform(state)
    return bytes(output)
