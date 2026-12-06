"""Independent raw-byte Alpha N20 leaf model; PRF omits public seed."""
from next_cedrus_model import digest

def leaf(pub,secret,index,sign_leaf,steps,leaf_addr,pk_addr,signature):
    n,chains=len(pub),len(steps)
    assert len(secret)==n and len(signature)==n*chains
    limits={(20,40):[16]*5+[17]*35,(20,30):[47]*28+[48]*2,
            (32,48):[44]*41+[45]*7,(32,63):[17]*63}[n,chains]
    address=bytearray(leaf_addr)
    pk_address=bytearray(pk_addr)
    address[23]=pk_address[23]=index&255
    result=bytearray(signature)
    endpoints=[]
    # The reference traverses the declared array from its last entry.
    for chain,top in enumerate(limits):
        address[27],address[31],address[19]=chain,0,5
        value=digest(secret+address)[:n]
        address[19]=0
        for k in range(top+1):
            if index==sign_leaf and k==steps[chain]:
                result[n*chain:n*(chain+1)]=value
            if k==top: break
            address[31]=k
            value=digest(pub+address+value)[:n]
        endpoints.append(value)
    pk=b"".join(endpoints)
    return digest(pub+pk_address+pk)[:n],bytes(result),bytes(address),bytes(pk_address),pk
