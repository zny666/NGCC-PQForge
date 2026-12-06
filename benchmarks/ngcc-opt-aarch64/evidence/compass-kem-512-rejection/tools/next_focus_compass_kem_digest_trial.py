"""Paired COMPASS KEM screening for vector digest output packing."""
import json
import sys
import next_focus_compass_matrix4_kem as base
import next_focus_compass_digest_screen as signature

t = base.trial
t.LANE = t.C / "focus-compass-kem-digest-r171"
original = (t.R / "vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h").read_text()
scalar = '''        for (unsigned lane = 0; lane < active; ++lane)
            for (unsigned k = 0; k < 8; ++k)
                for (unsigned byte = 0; byte < 4; ++byte)
                    s->pending[lane*32+k*4+byte] =
                        (uint8_t)(state[k][lane] >> (24-8*byte));'''
assert original.count(scalar) == 1
first = signature.vector.split("    } else {")[0]
replacement = first + "    } else {\n" + scalar + "\n    }"
t.HEADER = original.replace("#include <stdint.h>", "#include <stdint.h>\n#include <arm_neon.h>", 1).replace(scalar, replacement)

if __name__ == "__main__":
    if sys.argv[1] == "setup":
        t.setup()
        t.save(t.LANE / "digest-adapter-freeze.json", dict(sha256=t.sha(__file__),
               signature_adapter_sha256=t.sha(signature.__file__)))
    else:
        frozen = json.loads((t.LANE / "digest-adapter-freeze.json").read_text())
        assert t.sha(__file__) == frozen["sha256"] and t.sha(signature.__file__) == frozen["signature_adapter_sha256"]
        t.cohort()
        overlay = t.LANE / "candidate/project/vendor/ngcc-opt-aarch64/kem-11"
        t.run(t.LANE, "compile-stream-model", ["clang", "-O2", "-std=gnu11", "-UNDEBUG",
              "-I" + str(overlay), "-I" + str(overlay / "tests"),
              overlay / "tests/stream_matrix4_check.c", "-o", t.LANE / "stream-model"])
        for p in t.PARAMETERS:
            t.run(t.LANE, "stream-model-" + p, [t.LANE / "stream-model", t.module(p, "candidate")])
        t.save(t.LANE / "stream-completed.json", dict(status="PASS",parameters=t.PARAMETERS))
