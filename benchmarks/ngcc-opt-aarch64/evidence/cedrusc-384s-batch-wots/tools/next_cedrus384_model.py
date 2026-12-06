"""Independent byte-aligned ICCS counter XOF and N48 WOTS model."""
from next_cedrus_model import digest

def xof(message,n=48):
    return b"".join(digest(message+i.to_bytes(4,"big")) for i in range(1,(n+31)//32+1))[:n]

def leaf(pub,secret,index,signing,steps,initial_leaf,initial_pk,initial_sig):
    assert len(pub)==len(secret)==48 and len(steps)==76 and len(initial_sig)==48*76
    address=bytearray(initial_leaf)
    pk_address=bytearray(initial_pk)
    address[23]=pk_address[23]=index&255
    signature=bytearray(initial_sig)
    endpoints=[]
    for chain in range(76):
        address[27],address[31],address[19]=chain,0,5
        value=xof(pub+address+secret)
        address[19]=0
        for k in range(32):
            if index==signing and k==steps[chain]:
                signature[48*chain:48*(chain+1)]=value
            if k==31: break
            address[31]=k
            value=xof(pub+address+value)
        endpoints.append(value)
    endpoints=b"".join(endpoints)
    return xof(pub+pk_address+endpoints),bytes(signature),bytes(address),bytes(pk_address),endpoints
