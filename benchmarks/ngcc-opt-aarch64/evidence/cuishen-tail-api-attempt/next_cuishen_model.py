"""Independent Cuishen bit-level digest with immutable literal constants."""
from next_cuishen_oracle import array, digest as integer_digest
from pathlib import Path
from next_pair import H


def digest(msg, bits, width):
    assert width in (512, 768, 1024) and bits >= 0 and len(msg) >= (bits+7)//8
    source = (H/f"next_cuishen_constants_{width}.c").read_text()
    n = 4 if width == 512 else 8
    return integer_digest(msg, bits, array(source, "IV_1", n),
        array(source, "IV_2", n), array(source, "PI" if n == 4 else "E_CONST", 64), width)
