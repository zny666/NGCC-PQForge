"""Independent integer N48 WOTS model with explicit reference chain lengths."""
from next_cedrus384_model import xof


def leaf(pub, secret, index, signing, steps, initial_leaf, initial_pk, initial_sig,
         limits, alpha=False):
    n = 48
    chains = len(limits)
    assert len(pub) == len(secret) == n
    assert len(steps) == chains and len(initial_sig) == n * chains
    address, pk_address = bytearray(initial_leaf), bytearray(initial_pk)
    # Both 384s references have a nine-bit bottom tree and store two bytes.
    address[22] = pk_address[22] = (index >> 8) & 255
    address[23] = pk_address[23] = index & 255
    signature = bytearray(initial_sig)
    endpoints = []
    for chain, top in enumerate(limits):
        address[27], address[31], address[19] = chain, 0, 5
        value = xof(secret + address if alpha else pub + address + secret)
        address[19] = 0
        for k in range(top + 1):
            if index == signing and k == steps[chain]:
                signature[n * chain:n * (chain + 1)] = value
            if k == top:
                break
            address[31] = k
            value = xof(pub + address + value)
        endpoints.append(value)
    endpoints = b"".join(endpoints)
    return (xof(pub + pk_address + endpoints), bytes(signature), bytes(address),
            bytes(pk_address), endpoints)
