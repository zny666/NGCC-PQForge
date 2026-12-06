"""Independent raw-byte Alpha N20 leaf model; PRF omits public seed."""
from next_cedrus_model import digest

def leaf(pub,secret,index,sign_leaf,steps,leaf_addr,pk_addr,signature):
    assert len(pub)==len(secret)==20 and len(steps)==40 and len(signature)==800
    address=bytearray(leaf_addr)
    pk_address=bytearray(pk_addr)
    address[23]=pk_address[23]=index&255
    result=bytearray(signature)
    endpoints=[]
    # The reference traverses the declared array from its last entry.
    for chain,top in enumerate([16]*5+[17]*35):
        address[27],address[31],address[19]=chain,0,5
        value=digest(secret+address)[:20]
        address[19]=0
        for k in range(top+1):
            if index==sign_leaf and k==steps[chain]:
                result[20*chain:20*(chain+1)]=value
            if k==top: break
            address[31]=k
            value=digest(pub+address+value)[:20]
        endpoints.append(value)
    pk=b"".join(endpoints)
    return digest(pub+pk_address+pk)[:20],bytes(result),bytes(address),bytes(pk_address),pk
