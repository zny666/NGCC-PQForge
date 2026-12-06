"""Independent N48 reversed-chain Alpha WOTS model."""
from next_cedrus384_model import xof

def leaf(pub,secret,index,signing,steps,initial_leaf,initial_pk,initial_sig):
    assert len(pub)==len(secret)==48 and len(steps)==80 and len(initial_sig)==48*80
    address=bytearray(initial_leaf)
    pk_address=bytearray(initial_pk)
    address[23]=pk_address[23]=index&255
    signature=bytearray(initial_sig)
    endpoints=[]
    limits=[28]*19+[29]*61
    for chain,top in enumerate(limits):
        address[27],address[31],address[19]=chain,0,5
        value=xof(secret+address)
        address[19]=0
        for k in range(top+1):
            if index==signing and k==steps[chain]:
                signature[48*chain:48*(chain+1)]=value
            if k==top: break
            address[31]=k
            value=xof(pub+address+value)
        endpoints.append(value)
    endpoints=b"".join(endpoints)
    return xof(pub+pk_address+endpoints),bytes(signature),bytes(address),bytes(pk_address),endpoints
