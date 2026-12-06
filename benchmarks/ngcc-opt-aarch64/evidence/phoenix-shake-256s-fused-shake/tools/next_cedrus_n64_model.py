"""Independent N64 CEDRUSC leaf model with explicit chain/address dimensions."""
from next_cedrus384_model import xof


def leaf(pub, secret, index, signing, steps, initial_leaf, initial_pk, initial_sig,
         limits, bottom_tree_height):
    n, chains = 64, len(limits)
    assert len(pub) == len(secret) == n
    assert len(steps) == chains and len(initial_sig) == n * chains
    address, pk_address = bytearray(initial_leaf), bytearray(initial_pk)
    if bottom_tree_height > 8:
        address[22] = pk_address[22] = (index >> 8) & 255
    address[23] = pk_address[23] = index & 255
    signature = bytearray(initial_sig)
    endpoints = []
    for chain, top in enumerate(limits):
        address[27], address[31], address[19] = chain, 0, 5
        value = xof(pub + address + secret, n)
        address[19] = 0
        for k in range(top + 1):
            if index == signing and k == steps[chain]:
                signature[n * chain:n * (chain + 1)] = value
            if k == top:
                break
            address[31] = k
            value = xof(pub + address + value, n)
        endpoints.append(value)
    endpoints = b"".join(endpoints)
    return (xof(pub + pk_address + endpoints, n), bytes(signature), bytes(address),
            bytes(pk_address), endpoints)
