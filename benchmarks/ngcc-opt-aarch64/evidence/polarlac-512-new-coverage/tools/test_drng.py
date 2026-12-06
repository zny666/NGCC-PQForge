"""Differential DRNG outputs and all 165 bytes of state, including BE carries."""
import ctypes as C
import random


def differential(ref, opt):
    rng = random.Random(20261203)
    for lib in (ref, opt):
        lib.init_random_number.argtypes = [C.c_void_p,C.c_void_p,C.c_ulonglong]
        lib.get_random_number.argtypes = [C.c_void_p,C.c_void_p,C.c_ulonglong]
        lib.init_random_number.restype = lib.get_random_number.restype = C.c_int
    tests = 0
    for seedlen in (0,1,32,55,56,128):
        seed = C.create_string_buffer(rng.randbytes(seedlen))
        contexts = [C.create_string_buffer(165) for _ in range(2)]
        for lib, ctx in zip((ref,opt), contexts):
            assert lib.init_random_number(ctx,seed,seedlen) == 0
        assert contexts[0].raw == contexts[1].raw
        for value in (None, b"\xff"*55, b"\0"+b"\xff"*54, bytes(55)):
            if value is not None:
                for ctx in contexts: C.memmove(ctx,value,55)
            for bits in (0,1,7,8,9,255,256,257,511,512,513,767,768,
                         769,1023,1024,1025,4096,8199,65535):
                buffers = [C.create_string_buffer((bits+7)//8+16) for _ in range(2)]
                for buf in buffers: C.memset(buf,0xa5,C.sizeof(buf))
                codes = [lib.get_random_number(ctx,buf,bits) for lib,ctx,buf in zip((ref,opt),contexts,buffers)]
                assert codes == [0,0] and buffers[0].raw == buffers[1].raw, ("drng",seedlen,value,bits)
                assert contexts[0].raw == contexts[1].raw, ("drng-state",bits)
                assert buffers[0].raw[(bits+7)//8:] == b"\xa5"*16, ("drng-overrun",bits)
                tests += 1
    return tests
