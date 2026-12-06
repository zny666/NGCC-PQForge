"""Screen NEON digest serialization in the private COMPASS signature stream."""
import ctypes as CT
import statistics
import time
import next_focus_compass_stream_screen as prior
from next_pair import H, R, C, budget, save, sha

L = C / "focus-compass-digest-r169"
old = (R / "vendor/ngcc-opt-aarch64/sign-06/matrix_stream.h").read_text()
scalar = '''    for (unsigned lane=0;lane<active;++lane)
        for (unsigned k=0;k<8;++k)
            for (unsigned b=0;b<4;++b)
                s->pending[lane*32+k*4+b]=(uint8_t)(state[k][lane]>>(24-8*b));'''
vector = '''    if (active == 4) {
        for (unsigned k=0;k<8;k+=4) {
            uint32x4_t a=vreinterpretq_u32_u8(vrev32q_u8(vreinterpretq_u8_u32(vld1q_u32(state[k]))));
            uint32x4_t b=vreinterpretq_u32_u8(vrev32q_u8(vreinterpretq_u8_u32(vld1q_u32(state[k+1]))));
            uint32x4_t c=vreinterpretq_u32_u8(vrev32q_u8(vreinterpretq_u8_u32(vld1q_u32(state[k+2]))));
            uint32x4_t d=vreinterpretq_u32_u8(vrev32q_u8(vreinterpretq_u8_u32(vld1q_u32(state[k+3]))));
            uint64x2_t ab0=vreinterpretq_u64_u32(vzip1q_u32(a,b));
            uint64x2_t cd0=vreinterpretq_u64_u32(vzip1q_u32(c,d));
            uint64x2_t ab1=vreinterpretq_u64_u32(vzip2q_u32(a,b));
            uint64x2_t cd1=vreinterpretq_u64_u32(vzip2q_u32(c,d));
            vst1q_u8(s->pending+k*4, vreinterpretq_u8_u64(vzip1q_u64(ab0,cd0)));
            vst1q_u8(s->pending+32+k*4, vreinterpretq_u8_u64(vzip2q_u64(ab0,cd0)));
            vst1q_u8(s->pending+64+k*4, vreinterpretq_u8_u64(vzip1q_u64(ab1,cd1)));
            vst1q_u8(s->pending+96+k*4, vreinterpretq_u8_u64(vzip2q_u64(ab1,cd1)));
        }
    } else {
''' + scalar + '''
    }'''
assert old.count(scalar) == 1
new = old.replace("#include <stdint.h>", "#include <stdint.h>\n#include <arm_neon.h>", 1).replace(scalar, vector)

if __name__ == "__main__":
    inputs = L / "inputs"
    inputs.mkdir(parents=True)
    (inputs / "compass_sig_matrix_stream.h").write_text(new)
    (inputs / "compass_sig_matrix_stream_screen.c").write_bytes((H / "compass_sig_matrix_stream_screen.c").read_bytes())
    prior.H = inputs
    prior.L = L / "checks"
    prior.main()
    reference = C / "focus-compass-sig-stream-screen-r146/probe.dylib"
    libraries = {s: CT.CDLL(str(path)) for s,path in (("current",reference),("candidate",prior.L/"probe.dylib"))}
    data, out = (CT.c_ubyte*32)(*range(32)), (CT.c_ubyte*4096)()
    result = {}
    with budget.slot():
        for length in (168,840,1680,4096):
            samples = {s:[] for s in libraries}
            for lib in libraries.values():
                fn=lib.pqf_sig_matrix_probe
                fn.argtypes=[CT.c_void_p,CT.c_void_p,CT.c_uint16,CT.c_size_t,CT.c_size_t,CT.c_uint64]
                fn.restype=None
            for batch in range(90):
                for side in (("current","candidate") if batch%2==0 else ("candidate","current")):
                    fn=libraries[side].pqf_sig_matrix_probe
                    begin=time.perf_counter_ns()
                    for _ in range(128):fn(out,data,257,0,length,0)
                    samples[side].append((time.perf_counter_ns()-begin)/128)
            stats={s:dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v)) for s,v in samples.items()}
            gains={m:100*(1-stats["candidate"][m]/stats["current"][m]) for m in ("mean_ns","median_ns")}
            result[str(length)]=dict(raw=samples,statistics=stats,reductions_percent=gains)
            print("COMPASS DIGEST SERIALIZATION SCREEN",length,gains,flush=True)
    save(L/"screen.json",dict(status="PASS",full_signature_verified=False,source_sha256=sha(inputs/"compass_sig_matrix_stream.h"),
         helper_sha256=sha(__file__),results=result,native_limit=4))
