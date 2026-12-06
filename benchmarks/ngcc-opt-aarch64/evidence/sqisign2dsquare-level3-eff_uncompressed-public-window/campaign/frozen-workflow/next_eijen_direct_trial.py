"""Eijen five-profile one-shot direct absorption, retained streaming semantics."""
import ctypes as CT
import json
import random
import re
import shutil
import sys
from next_pair import H,R,C,budget,save,sha
from next_small_hash_trial import HashTrial
from next_hash_trial_verify import prepare,verify,kat
from next_eijen_model import digest,RATES
from next_guarded_region import EndRegion

PARAMETERS = tuple("Eijen-"+str(w) for w in RATES)
TRIAL = HashTrial("hash-09",PARAMETERS,C/"eijen-direct-r82",
                  C/"llh256-breadth-r20",__file__)
HELPERS = (H/"next_hash_trial_verify.py",H/"next_eijen_model.py")

REPLACEMENT = """/* One-shot absorption initializes only the state; each final buffer byte
   is written before use. Streaming entry points retain their exact behavior. */
static int eijen_oneshot(int digest_bits, const uint8_t *msg, size_t len,
                         unsigned int partial_bits, uint8_t partial_byte,
                         uint8_t *digest) {
    eijen_ctx ctx;
    const eijen_config *cfg = eijen_get_config(digest_bits);
    size_t rb;
    int i, ds;
    if (cfg == NULL || digest == NULL || (msg == NULL && len != 0U)) {
        return -1;
    }
    memset(ctx.state, 0, sizeof(ctx.state));
    ctx.cfg = cfg;
    rb = (size_t)cfg->rate_bytes;
    while (len >= rb) {
        eijen_absorb_block(&ctx, msg, 0);
        msg += rb;
        len -= rb;
    }
    if (len != 0U) memcpy(ctx.buf, msg, len);
    if (partial_bits == 0U) {
        ctx.buf[len] = 0x01U;
    } else {
        uint8_t keep = (uint8_t)(0xffU << (8U - partial_bits));
        uint8_t pad = (uint8_t)(0x80U >> partial_bits);
        ctx.buf[len] = (uint8_t)((partial_byte & keep) | pad);
    }
    memset(ctx.buf + len + 1U, 0, rb - len - 1U);
    eijen_absorb_block(&ctx, ctx.buf, 1);
    ds = EIJEN_STATE_WORDS - cfg->digest_words;
    for (i = 0; i < cfg->digest_words; i++) {
        eijen_store64_le(digest + ((size_t)i * 8U), ctx.state[ds + i]);
    }
    return 0;
}

int eijen_hash(int digest_bits, const uint8_t *msg, size_t len, uint8_t *digest) {
    return eijen_oneshot(digest_bits, msg, len, 0U, 0U, digest);
}

int eijen_hash_bits(int digest_bits, const uint8_t *msg,
                    unsigned long long msg_len_bits, uint8_t *digest) {
    unsigned long long full_bytes = msg_len_bits / 8ULL;
    unsigned int partial_bits = (unsigned int)(msg_len_bits & 7ULL);
    uint8_t partial_byte = 0U;
    if ((msg == NULL && msg_len_bits != 0ULL) || digest == NULL ||
        full_bytes > (unsigned long long)((size_t)-1)) {
        return -1;
    }
    if (eijen_get_config(digest_bits) == NULL) return -1;
    if (partial_bits != 0U) partial_byte = msg[full_bytes];
    return eijen_oneshot(digest_bits, msg, (size_t)full_bytes,
                         partial_bits, partial_byte, digest);
}
"""

def setup():
    changes = {}
    for p in PARAMETERS:
        rel = "vendor/ngcc-opt-aarch64/hash-09/glue/"+p+"/eijen_ref.c"
        old = (R/rel).read_text()
        start = old.index("/* Hash a byte-aligned message in one call. */")
        changes[rel] = (old,old[:start]+REPLACEMENT)
    ref = R/"vendor/ngcc/hash-09/Eijen/Implementations/Reference_Implementation/Eijen-256/eijen_internal.h"
    text = ref.read_text()
    constants = {}
    for name in ("rc0","rc1"):
        body = re.search("EIJEN_"+name.upper()+r"\[16\]\s*=\s*\{([^}]+)",text).group(1)
        constants[name] = [int(x,16) for x in re.findall(r"0x([0-9a-fA-F]+)",body)]
        assert len(constants[name]) == 16
    constants.update(reference_path=str(ref),reference_sha256=sha(ref))
    TRIAL.stage(changes)
    save(TRIAL.lane/"oracle-constants.json",constants)
    save(TRIAL.lane/"extra-helper-freeze.json",
         {str(p):sha(p) for p in (*HELPERS,TRIAL.lane/"oracle-constants.json")})
    for p in HELPERS:
        shutil.copy2(p,TRIAL.lane/p.name)

class Context(CT.Structure):
    _fields_ = [("state",CT.c_uint64*32),("buf",CT.c_ubyte*216),
                ("buf_len",CT.c_size_t),("cfg",CT.c_void_p)]

def streaming(parameter,constants,side="candidate"):
    records = []
    with budget.slot():
        for label in ("reference","current",side):
            lib = CT.CDLL(str(TRIAL.module(parameter,label)))
            lib.eijen_init.argtypes = [CT.POINTER(Context),CT.c_int]
            lib.eijen_update.argtypes = [CT.POINTER(Context),CT.c_void_p,CT.c_size_t]
            lib.eijen_final.argtypes = [CT.POINTER(Context),CT.c_void_p]
            lib.eijen_hash.argtypes = [CT.c_int,CT.c_void_p,CT.c_size_t,CT.c_void_p]
            for width,rate in RATES.items():
                for size in (0,1,56,rate-1,rate,rate+1,2*rate,2*rate+1,4096):
                    message = bytes((i*37+11)&255 for i in range(size))
                    expected = digest(message,size*8,width,constants)
                    source,out = EndRegion(message),EndRegion(b"\xa5"*(width//8))
                    try:
                        assert lib.eijen_hash(width,source.pointer,size,out.pointer) == 0
                        assert out.bytes() == expected and source.bytes() == message
                        for chunks in ((1,),(rate,),(rate-1,1,rate+1)):
                            ctx = Context()
                            assert lib.eijen_init(CT.byref(ctx),width) == 0
                            offset,index = 0,0
                            assert lib.eijen_update(CT.byref(ctx),None,0) == 0
                            while offset < size:
                                take = min(chunks[index%len(chunks)],size-offset)
                                assert lib.eijen_update(CT.byref(ctx),source.pointer+offset,take) == 0
                                offset += take
                                index += 1
                            assert lib.eijen_final(CT.byref(ctx),out.pointer) == 0
                            assert out.bytes() == expected
                        records.append({"side":label,"width":width,"bytes":size,"digest":expected.hex()})
                    finally:
                        source.close()
                        out.close()
            out = (CT.c_ubyte*128)(*([165]*128))
            assert lib.eijen_hash(0,None,0,out) == -1
            assert lib.eijen_hash(256,None,1,out) == -1
            assert lib.eijen_hash(256,None,0,None) == -1
            assert bytes(out) == b"\xa5"*128
    save(TRIAL.lane/parameter/("streaming-"+side+".json"),{"status":"PASS","records":records,
         "libraries":{label:sha(TRIAL.module(parameter,label)) for label in ("reference","current",side)}})
    print("EIJEN STREAMING PASS",parameter,side,len(records),flush=True)

def cohort():
    TRIAL.frozen()
    for path,value in json.loads((TRIAL.lane/"extra-helper-freeze.json").read_text()).items():
        assert sha(path) == value
    constants = json.loads((TRIAL.lane/"oracle-constants.json").read_text())
    assert sha(constants["reference_path"]) == constants["reference_sha256"]
    prepare(TRIAL)
    decisions = {}
    for p in PARAMETERS:
        width = int(p.split("-")[1])
        (TRIAL.lane/p).mkdir()
        for side in ("current","candidate"):
            TRIAL.build(p,side)
        oracle = lambda message,bits: digest(message,bits,width,constants)
        fingerprints = verify(TRIAL,p,oracle,width,RATES[width]*8)
        streaming(p,constants)
        for side in ("reference","current","candidate"):
            kat(TRIAL,p,side)
        promote = TRIAL.timing(p,fingerprints)
        decisions[p] = "PROMOTE" if promote else "HOLD"
        if promote:
            TRIAL.build(p,"parent")
            assert verify(TRIAL,p,oracle,width,RATES[width]*8,"parent") == fingerprints
            streaming(p,constants,"parent")
            kat(TRIAL,p,"parent")
    TRIAL.frozen()
    save(TRIAL.lane/"cohort-completed.json",{"status":"PASS","decisions":decisions,"publication_pending":True})
    print("EIJEN DIRECT COHORT FINISHED",decisions,flush=True)

if __name__ == "__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
