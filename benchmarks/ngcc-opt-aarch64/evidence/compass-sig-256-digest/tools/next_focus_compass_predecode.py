"""Fresh KEM trial amortizing invariant seed parsing across matrix refills."""
import json
import sys
from pathlib import Path
import next_focus_compass_matrix4 as trial

trial.LANE = trial.C/"focus-compass-predecode-r151"
current = (trial.R/"vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h").read_text()
header = current.replace("    uint8_t pending[128];", "    uint32_t seed_words[8], nonce_word;\n    uint8_t pending[128];")
needle = "    s->counter = 1;"
header = header.replace(needle, """    for (unsigned k = 0; k < 8; ++k) {
        const uint8_t *p = seed + 4*k;
        s->seed_words[k] = (uint32_t)p[0]<<24 | (uint32_t)p[1]<<16 |
                           (uint32_t)p[2]<<8 | p[3];
    }
    s->nonce_word = (uint32_t)x<<24 | (uint32_t)y<<16;
"""+needle)
start = header.index("        uint8_t block[64] = {0};")
end = header.index("\n        for (unsigned lane = 0; lane < 4; ++lane) {", start)+1
header = header[:start]+"""        for (unsigned k = 0; k < 8; ++k)
            for (unsigned lane = 0; lane < 4; ++lane)
                words[k][lane] = s->seed_words[k];
"""+header[end:]
header = header.replace("words[8][lane] |= c >> 16;", "words[8][lane] = s->nonce_word | (c >> 16);")
header = header.replace("words[9][lane] |= c << 16;", "words[9][lane] = (c << 16) | 0x8000;\n            words[15][lane] = 304;")
assert header != current and "block[64]" not in header
trial.HEADER = header
original_run = trial.run


def kem_run(lane, tag, argv, **kwargs):
    argv = list(argv)
    if tag.startswith("formal-"):
        assert argv[1] == "speed-cpu" and str(argv[-1]) == "256"
        argv[-1] = "1"
    result = original_run(lane, tag, argv, **kwargs)
    if tag.startswith("formal-"):
        raw = json.loads(Path(argv[4]).read_text())
        assert raw["hash_repetitions"] == 1 and raw["worker_threads"] == 1
    return result


trial.run = kem_run
if __name__ == "__main__":
    if sys.argv[1] == "setup":
        trial.setup()
        trial.save(trial.LANE/"predecode-freeze.json", {
            "coordinator": str(Path(__file__)), "sha256": trial.sha(__file__),
            "original_header_sha256": trial.sha(trial.R/"vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h"),
            "candidate_header_sha256": trial.sha(trial.LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h")})
    else:
        frozen = json.loads((trial.LANE/"predecode-freeze.json").read_text())
        assert trial.sha(__file__) == frozen["sha256"]
        assert trial.sha(trial.LANE/"candidate/project/vendor/ngcc-opt-aarch64/kem-11/matrix_stream.h") == frozen["candidate_header_sha256"]
        assert sys.argv[1] == "cohort"
        trial.cohort()
