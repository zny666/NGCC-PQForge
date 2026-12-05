"""Independent modular N=512 transform and incomplete product model."""
import ctypes as C
from pathlib import Path
import random
import re

REPO = Path("/Users/bytedance/dev/PQForge")

def bit_oracle(apis):
    q, n, ri = 7681, 512, pow(65536, -1, 7681)
    source = (REPO / "vendor/ngcc/sign-02/Implementations/Reference_Implementation/BiT-256/ntt.c").read_text()
    tables = {name: list(map(int, re.findall(r"\d+", re.search(
        r"static const int16_t " + name + r"\[BIT_N\] = \{(.*?)\};", source, re.S)[1])))
        for name in ("M", "Mn")}
    assert all(len(v) == 256 for v in tables.values())

    def transform(vector, inverse):
        result = list(vector)
        if inverse:
            distance, groups = 2, 128
            while groups:
                for group in range(groups):
                    factor = tables["Mn"][groups + group] * ri % q
                    for index in range(2 * group * distance, (2 * group + 1) * distance):
                        left, right = result[index], result[index + distance]
                        result[index] = (left + right) % q
                        result[index + distance] = (left - right) * factor % q
                distance *= 2
                groups //= 2
            return [value * 256 * ri % q for value in result]
        distance, groups = n // 2, 1
        while groups < n // 2:
            for group in range(groups):
                factor = tables["M"][groups + group] * ri % q
                for index in range(2 * group * distance, (2 * group + 1) * distance):
                    left, right = result[index], result[index + distance] * factor % q
                    result[index] = (left + right) % q
                    result[index + distance] = (left - right) % q
            distance //= 2
            groups *= 2
        return result

    def product(a, b):
        mul = lambda x, y: x * y * ri % q
        output = [0] * n
        for index in range(0, n, 4):
            factor = tables["M"][n // 4 + index // 4]
            for offset, twiddle in ((0, factor), (2, -factor)):
                i = index + offset
                output[i] = (mul(a[i], b[i]) + mul(mul(a[i+1], b[i+1]), twiddle)) % q
                output[i+1] = (mul(a[i], b[i+1]) + mul(a[i+1], b[i])) % q
        return output

    rng = random.Random(0x424954504152454E54323536)
    vectors = [[value] * n for value in (0, 1, q-1, q//2)]
    vectors += [[q-1 if i == position else 0 for i in range(n)] for position in (0, 1, 255, 256, 510, 511)]
    vectors += [[rng.randrange(q) for _ in range(n)] for _ in range(118)]
    checks = 0
    for api in apis:
        for name in ("ntt_forward", "ntt_inverse"):
            getattr(api.lib, name).argtypes = [C.POINTER(C.c_int16)]
            getattr(api.lib, name).restype = None
        api.lib.ntt_basemul_raw.argtypes = [C.POINTER(C.c_int16)] * 3
        api.lib.ntt_basemul_raw.restype = None
        for vector in vectors:
            for inverse in (False, True):
                raw = (C.c_int16 * (n+32))(*([23130]*16 + vector + [23130]*16))
                getattr(api.lib, "ntt_inverse" if inverse else "ntt_forward")(
                    C.cast(C.byref(raw, 32), C.POINTER(C.c_int16)))
                observed = list(raw)[16:n+16]
                assert all(0 <= v < q for v in observed)
                assert observed == transform(vector, inverse)
                assert list(raw)[:16] == list(raw)[n+16:] == [23130]*16
                checks += 1
            other = [rng.randrange(q) for _ in range(n)]
            a, b = (C.c_int16 * n)(*vector), (C.c_int16 * n)(*other)
            raw = (C.c_int16 * (n+32))(*([23130] * (n+32)))
            api.lib.ntt_basemul_raw(C.cast(C.byref(raw, 32), C.POINTER(C.c_int16)), a, b)
            assert list(raw)[16:n+16] == product(vector, other)
            assert list(raw)[:16] == list(raw)[n+16:] == [23130]*16
            assert list(a) == vector and list(b) == other
            checks += 1
    return checks
