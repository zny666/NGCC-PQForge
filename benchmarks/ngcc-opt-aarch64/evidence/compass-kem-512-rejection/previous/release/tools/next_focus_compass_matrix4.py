"""Private focused trial; preserve the submitted matrix stream byte order."""
from next_pair import H, R, C, PY, budget, run, save, sha
import importlib.util
import json
import shutil
import subprocess
import sys
import statistics
from pathlib import Path

LANE = C / "focus-compass-matrix4-r124"
PARAMETERS = tuple("COMPASS-KEM-" + str(n) for n in (128, 256, 384, 512))
REFERENCE = Path("/Users/bytedance/Library/Caches/pqforge/bundled-delivery-verification-20261202/modules")
RUNNER = C / "feilian512-breadth-r23"

HEADER = r'''#ifndef PQF_COMPASS_MATRIX_STREAM_H
#define PQF_COMPASS_MATRIX_STREAM_H
#include <stddef.h>
#include <stdint.h>
#include <string.h>

void pqf_sm3_compress4(uint32_t state[8][4], const uint32_t words[16][4]);

/* Private matrix stream: compute only consumed digests, with byte carry.
 * Rejection sampling still restarts at each original request boundary. */
typedef struct {
    uint8_t input[COMPASS_KEM_SYMBYTES + 2 + 4];
    uint8_t pending[128];
    uint32_t counter;
    size_t pos, available;
} pqf_compass_matrix_stream;

static void pqf_compass_matrix_absorb(pqf_compass_matrix_stream *s,
                                     const uint8_t *seed, uint8_t x, uint8_t y)
{
    memcpy(s->input, seed, COMPASS_KEM_SYMBYTES);
    s->input[COMPASS_KEM_SYMBYTES] = x;
    s->input[COMPASS_KEM_SYMBYTES + 1] = y;
    s->counter = 1;
    s->pos = s->available = 0;
}

static void pqf_compass_matrix_refill(pqf_compass_matrix_stream *s, size_t bytes)
{
    _Static_assert(COMPASS_KEM_SYMBYTES == 32, "Submitted COMPASS seed size");
    static const uint32_t iv[8] = {
        0x7380166f, 0x4914b2b9, 0x172442d7, 0xda8a0600,
        0xa96f30bc, 0x163138aa, 0xe38dee4d, 0xb0fb0e4e
    };
    unsigned active = bytes > 96 ? 4 : (unsigned)((bytes + 31) / 32);
    if (active == 1) {
        uint8_t *p = s->input + COMPASS_KEM_SYMBYTES + 2;
        uint32_t c = s->counter++;
        p[0] = (uint8_t)(c >> 24); p[1] = (uint8_t)(c >> 16);
        p[2] = (uint8_t)(c >> 8); p[3] = (uint8_t)c;
        sm3hash(256, s->input, sizeof(s->input) * 8, s->pending);
    } else {
        uint32_t words[16][4] = {{0}}, state[8][4];
        uint8_t block[64] = {0};
        memcpy(block, s->input, COMPASS_KEM_SYMBYTES + 2);
        block[38] = 0x80; block[62] = 1; block[63] = 0x30;
        for (unsigned k = 0; k < 16; ++k) {
            const uint8_t *p = block + 4*k;
            uint32_t w = (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16 |
                         (uint32_t)p[2]<<8 | p[3];
            for (unsigned lane = 0; lane < 4; ++lane) words[k][lane] = w;
        }
        for (unsigned lane = 0; lane < 4; ++lane) {
            uint32_t c = s->counter + (lane < active ? lane : 0);
            words[8][lane] |= c >> 16;
            words[9][lane] |= c << 16;
            for (unsigned k = 0; k < 8; ++k) state[k][lane] = iv[k];
        }
        pqf_sm3_compress4(state, words);
        for (unsigned lane = 0; lane < active; ++lane)
            for (unsigned k = 0; k < 8; ++k)
                for (unsigned byte = 0; byte < 4; ++byte)
                    s->pending[lane*32+k*4+byte] =
                        (uint8_t)(state[k][lane] >> (24-8*byte));
        s->counter += active;
    }
    s->pos = 0;
    s->available = active*32;
}

static void pqf_compass_matrix_squeeze(uint8_t *out, size_t nblocks,
                                      pqf_compass_matrix_stream *s)
{
    size_t bytes = nblocks * XOF_BLOCKBYTES;
    while (bytes != 0) {
        if (s->pos == s->available) pqf_compass_matrix_refill(s, bytes);
        size_t take = s->available - s->pos;
        if (take > bytes) take = bytes;
        memcpy(out, s->pending + s->pos, take);
        s->pos += take; out += take; bytes -= take;
    }
}
#endif
'''

def module(p, side):
    if side == "reference": return REFERENCE/"kem-11/lib"/("lib"+p+".so")
    return LANE/side/p/"build/modules/kem-11/lib"/("lib"+p+".so")

def setup():
    LANE.mkdir()
    for side in ("current", "candidate"):
        root = LANE/side/"project"; root.mkdir(parents=True)
        for folder in ("tools", "metadata"):
            shutil.copytree(R/folder, root/folder,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(R/"vendor/ngcc", target_is_directory=True)
        overlay = root/"vendor/ngcc-opt-aarch64"; overlay.mkdir()
        for name in ("kem-11", "_shared"):
            shutil.copytree(R/"vendor/ngcc-opt-aarch64"/name, overlay/name)
    (LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h").write_text(HEADER)
    shutil.copy2(RUNNER/"timing-runner", LANE/"timing-runner")
    frozen = json.loads((RUNNER/"runner-freeze.json").read_text())
    assert sha(LANE/"timing-runner") == frozen["sha256"]
    save(LANE/"runner-freeze.json", frozen)
    shutil.copy2(R/"benchmarks/ngcc-opt-aarch64/comparison.csv", LANE/"previous-comparison.csv")
    save(LANE/"frozen-inputs.json", dict(
        identity="kem-11", parameters=PARAMETERS, native_limit=4,
        source_commit=subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=R, text=True).strip(),
        sources={str(p.relative_to(LANE)):sha(p) for side in ("current","candidate")
                 for p in (LANE/side/"project").rglob("*") if p.is_file() and not p.is_symlink()},
        helpers={str(Path(__file__)):sha(__file__),str(H/"next_pair.py"):sha(H/"next_pair.py")},
        baseline={p:sha(module(p,"reference")) for p in PARAMETERS},
        publication_pending=True))
    print("FOCUS MATRIX4 FROZEN", flush=True)

def check_frozen():
    d=json.loads((LANE/"frozen-inputs.json").read_text())
    for p,h in d["sources"].items(): assert sha(LANE/p)==h,p
    for p,h in d["helpers"].items(): assert sha(p)==h,p
    for p,h in d["baseline"].items(): assert sha(module(p,"reference"))==h

def build(p,side):
    root=LANE/side/"project"
    sys.path.insert(0,str(root/"tools"))
    spec=importlib.util.spec_from_file_location("focused_arm_"+side, root/"tools/arm_optimization.py")
    arm=importlib.util.module_from_spec(spec);spec.loader.exec_module(arm)
    arm.subprocess.check_output=lambda argv,**kw:budget.run(argv,check=True,stdout=subprocess.PIPE,**kw).stdout
    work=LANE/side/p
    arm.build("kem-11",[p],work/"work",work/"build",jobs=1)
    print("FOCUS BUILD PASS",p,side,flush=True)

def verify(p):
    work=LANE/p;work.mkdir()
    run(work,"independent-api",[LANE/"verifier",p.split("-")[-1],
        module(p,"reference"),module(p,"current"),module(p,"candidate"),work/"full-transcript.bin"])
    save(work/"independent-api.json",dict(status="PASS",source=sha(
        LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11/tests/verify.c"),
        transcript_sha256=sha(work/"full-transcript.bin"),
        libraries={s:sha(module(p,s)) for s in ("reference","current","candidate")}))
    arrays={clock:{s:[] for s in ("reference","current","candidate")} for clock in ("wall","cpu")}
    digests={};fingerprints={}
    for batch,order in enumerate((("reference","current","candidate"),
                                 ("candidate","reference","current"),
                                 ("current","candidate","reference"))):
        for side in order:
            tag=f"formal-{side}-{batch}";path=work/(tag+".json")
            run(work,tag,[LANE/"timing-runner","speed-cpu",module(p,side),"30",path,"56","256"])
            raw=json.loads(path.read_text())
            assert raw["id"]=="kem-11" and raw["instance"]==p
            assert raw["validation"]=="pass" and raw["complete"] is True
            assert raw["actual_backend"]==("Reference_Implementation" if side=="reference" else "AArch64_Assembly")
            assert raw["samples"]==30 and raw["worker_threads"]==1
            fingerprints[tag]=raw["public_case_fnv1a64"]
            assert len({json.dumps(v) for v in fingerprints.values()})==1
            for clock,key in (("wall","measurements"),("cpu","cpu_measurements")):
                assert len(raw[key])==30
                for row in raw[key]:
                    assert set(row)=={"keygen","encaps","decaps"}
                    assert all(v>0 for v in row.values())
                    arrays[clock][side].append(sum(row.values()))
            digests[tag]=sha(path)
    result={};accept=True
    for clock,sides in arrays.items():
        st={side:dict(mean_ns=statistics.mean(v),median_ns=statistics.median(v)) for side,v in sides.items()}
        reduction={side:{metric:100*(1-st["candidate"][metric]/st[side][metric])
                         for metric in ("mean_ns","median_ns")} for side in ("reference","current")}
        accept &= all(v >= 1 if clock=="wall" else v>0 for row in reduction.values() for v in row.values())
        result[clock]=dict(statistics=st,reductions_percent=reduction)
    save(work/"timing-review.json",dict(status="PASS",decision="PROMOTE" if accept else "HOLD",
        statistics=result,raw_sha256=digests,fingerprints=fingerprints,publication_pending=True,
        remaining_gates="Full KAT, independent stream oracle, second build, dependency closure and actual main verification."))
    print("FOCUS TIMING",p,"PROMOTE" if accept else "HOLD",result["wall"]["reductions_percent"],flush=True)

def cohort():
    check_frozen()
    tests=LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11/tests"
    run(LANE,"build-verifier",["clang","-O2","-std=gnu11","-fwrapv","-fno-strict-aliasing",
        tests/"verify.c",tests/"abi.S","-o",LANE/"verifier"])
    # Build and verify sequentially per parameter; the global native admission
    # budget also governs nested compiler and library execution.
    for p in PARAMETERS:
        for side in ("current","candidate"):build(p,side)
        verify(p)
    check_frozen()
    save(LANE/"cohort-completed.json",dict(status="PASS",publication_pending=True,
        decisions={p:json.loads((LANE/p/"timing-review.json").read_text())["decision"] for p in PARAMETERS}))

if __name__=="__main__":
    {"setup":setup,"cohort":cohort}[sys.argv[1]]()
