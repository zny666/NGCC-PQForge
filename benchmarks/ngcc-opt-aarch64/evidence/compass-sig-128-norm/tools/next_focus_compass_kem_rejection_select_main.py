"""Install confirmed selective KEM sources and verify the actual main build."""
import fcntl
import json
import shutil
import next_focus_compass_main_resume as main_adapter
import next_focus_compass_kem_rejection_select_gates as adapter
from next_pair import R, C, H, sha, save

g = adapter.gate
main_adapter.main.g = g

def integrate():
    result = json.loads((C/"focus-compass-kem-rejection-select-confirm-r194/completed.json").read_text())
    assert result["status"] == "PASS" and set(result["decisions"].values()) == {"PROMOTE"}
    root = "vendor/ngcc-opt-aarch64/kem-11"
    control = g.t.LANE/"current/project"/root
    candidate = g.t.LANE/"candidate/project"/root
    dest = R/root
    changed = []
    with (H.parent/"main-publication.lock").open("a+b") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for file in control.rglob("*"):
            if file.is_file():
                assert sha(file) == sha(dest/file.relative_to(control))
        try:
            for name in ("indcpa_rejection_asm.c", "indcpa_rejection_reference.inc", "implementation.json"):
                file = dest/name
                changed.append((file, file.read_bytes() if file.exists() else None))
                shutil.copy2(candidate/name, file)
            main_adapter.main.main()
        except BaseException:
            for file, content in changed:
                if content is None:
                    file.unlink(missing_ok=True)
                else:
                    file.write_bytes(content)
            save(g.G/"rollback.json", dict(status="RESTORED_PREDECESSOR"))
            raise

if __name__ == "__main__":
    integrate()
