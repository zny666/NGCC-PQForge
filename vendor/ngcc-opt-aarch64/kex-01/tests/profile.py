"""Archive macOS stack sampling without treating it as a benchmark."""
import argparse
from pathlib import Path
import subprocess
import time

p = argparse.ArgumentParser()
p.add_argument("--runner", required=True)
p.add_argument("--module", required=True)
p.add_argument("--output", type=Path, required=True)
a = p.parse_args()
a.output.mkdir(parents=True, exist_ok=True)
with (a.output / "runner.log").open("w") as log:
    process = subprocess.Popen([a.runner, "speed-cpu", a.module, "10000",
                                str(a.output / "raw.json"), "56"], stdout=log, stderr=log)
    try:
        time.sleep(0.3)
        subprocess.run(["sample", str(process.pid), "5", "1", "-file",
                        str(a.output / "sample.txt")], check=True)
    finally:
        code = process.wait()
    assert code == 0
