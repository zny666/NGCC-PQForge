"""Compare staged evidence blobs with exact working-copy bytes."""
import hashlib
import json
import subprocess
from pathlib import Path
from next_pair import R

def main():
    entries = subprocess.check_output(["git", "diff", "--cached", "--name-only", "-z"], cwd=R).split(b"\0")
    paths = [entry.decode() for entry in entries if entry]
    assert paths
    proc = subprocess.Popen(["git", "cat-file", "--batch"], cwd=R, stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    evidence = 0
    try:
        for rel in paths:
            proc.stdin.write((":"+rel+"\n").encode())
            proc.stdin.flush()
            header = proc.stdout.readline().split()
            assert len(header) == 3 and header[1] == b"blob", (rel,header)
            size = int(header[2])
            content = proc.stdout.read(size)
            assert len(content) == size and proc.stdout.read(1) == b"\n"
            actual = (R/rel).read_bytes()
            assert hashlib.sha256(content).digest() == hashlib.sha256(actual).digest(), rel
            evidence += rel.startswith("benchmarks/ngcc-opt-aarch64/evidence/")
    finally:
        proc.stdin.close()
        assert proc.wait() == 0
    print(json.dumps(dict(status="PASS", staged_files=len(paths), exact_evidence_files=evidence), indent=2))

if __name__ == "__main__":
    main()
