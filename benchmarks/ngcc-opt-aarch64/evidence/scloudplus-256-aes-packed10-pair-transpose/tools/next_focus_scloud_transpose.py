"""Fresh SIMD pair-major preparation trial; retain SME fallback row data."""
import json
import shutil
import sys
import subprocess
from pathlib import Path
import next_focus_scloud_fused as trial

trial.L = trial.C/"focus-scloud-transpose-r152"
trial.PARAMETERS = tuple(f"Scloudplus-{n}-{mode}-packed10"
                        for n in (128, 512) for mode in ("AES", "SHAKE", "SM3"))
SOURCE = trial.R/"vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c"
original = SOURCE.read_text()
old = """        for (size_t k = 0; k < scloudplus_n; k += 2)
            for (size_t r = 0; r < 16; ++r)
                for (size_t t = 0; t < 2; ++t)
                    ap[k/2][r][t] = rows[r*scloudplus_n+k+t];"""
new = """        for (size_t k = 0; k < scloudplus_n; k += 8)
            for (size_t r = 0; r < 16; r += 4) {
                uint32x4_t a = vreinterpretq_u32_u16(vld1q_u16(rows+(r+0)*scloudplus_n+k));
                uint32x4_t b0 = vreinterpretq_u32_u16(vld1q_u16(rows+(r+1)*scloudplus_n+k));
                uint32x4_t c = vreinterpretq_u32_u16(vld1q_u16(rows+(r+2)*scloudplus_n+k));
                uint32x4_t d = vreinterpretq_u32_u16(vld1q_u16(rows+(r+3)*scloudplus_n+k));
                uint64x2_t ab0 = vreinterpretq_u64_u32(vzip1q_u32(a,b0));
                uint64x2_t cd0 = vreinterpretq_u64_u32(vzip1q_u32(c,d));
                uint64x2_t ab1 = vreinterpretq_u64_u32(vzip2q_u32(a,b0));
                uint64x2_t cd1 = vreinterpretq_u64_u32(vzip2q_u32(c,d));
                vst1q_u16(&ap[k/2+0][r][0], vreinterpretq_u16_u64(vzip1q_u64(ab0,cd0)));
                vst1q_u16(&ap[k/2+1][r][0], vreinterpretq_u16_u64(vzip2q_u64(ab0,cd0)));
                vst1q_u16(&ap[k/2+2][r][0], vreinterpretq_u16_u64(vzip1q_u64(ab1,cd1)));
                vst1q_u16(&ap[k/2+3][r][0], vreinterpretq_u16_u64(vzip2q_u64(ab1,cd1)));
            }"""
assert original.count(old) == 1
candidate = original.replace(old, new)


def setup():
    trial.L.mkdir()
    for side in ("current", "candidate"):
        root = trial.L/side/"project"
        root.mkdir(parents=True)
        for name in ("tools", "metadata"):
            shutil.copytree(trial.R/name, root/name,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
        (root/"vendor").mkdir()
        (root/"vendor/ngcc").symlink_to(trial.R/"vendor/ngcc", target_is_directory=True)
        shutil.copytree(trial.R/"vendor/ngcc-opt-aarch64/kem-35",
                        root/"vendor/ngcc-opt-aarch64/kem-35")
    (trial.L/"candidate/project/vendor/ngcc-opt-aarch64/kem-35/matrix_asm.c").write_text(candidate)
    for name in ("timing-runner", "runner-freeze.json"):
        shutil.copy2(trial.C/"feilian512-breadth-r23"/name, trial.L/name)
    shutil.copy2(trial.H.parent/"breadth-r03/parent_kem_api.py", trial.L/"parent_kem_api.py")
    shutil.copy2(trial.R/"benchmarks/ngcc-opt-aarch64/comparison.csv", trial.L/"previous-comparison.csv")
    trial.save(trial.L/"freeze.json", dict(
        parameters=trial.PARAMETERS, helper_sha256=trial.sha(trial.__file__),
        adapter_sha256=trial.sha(__file__),
        source_commit=subprocess.check_output(["git","rev-parse","HEAD"],cwd=trial.R,text=True).strip(),
        sources={str(f.relative_to(trial.L)):trial.sha(f) for side in ("current","candidate")
                 for f in (trial.L/side/"project").rglob("*") if f.is_file() and not f.is_symlink()},
        verifier_sha256=trial.sha(trial.L/"parent_kem_api.py")))
    print("SCLOUD TRANSPOSE FROZEN", flush=True)


def cohort():
    rec = json.loads((trial.L/"freeze.json").read_text())
    assert trial.sha(__file__) == rec["adapter_sha256"]
    trial.frozen()
    api = trial.R/"vendor/ngcc/api"
    trial.run(trial.L,"compile-kat",["clang","-O2","-std=gnu11","-I"+str(api),
              api/"ngcc_kat.c",api/"drng.c","-o",trial.L/"ngcc_kat"])
    for p in trial.PARAMETERS:
        for side in ("current","candidate"):
            trial.build(p,side)
        trial.verify(p)
    trial.frozen()
    trial.save(trial.L/"completed.json",dict(status="PASS",publication_pending=True,
        decisions={p:json.loads((trial.L/p/"timing-review.json").read_text())["decision"]
                   for p in trial.PARAMETERS}))


if __name__ == "__main__":
    {"setup":setup, "cohort":cohort}[sys.argv[1]]()
