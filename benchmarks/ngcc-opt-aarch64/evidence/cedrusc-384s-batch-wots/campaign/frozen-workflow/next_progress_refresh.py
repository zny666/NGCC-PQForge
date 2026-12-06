"""Refresh paired reports from one stable published table and evidence state."""
import fcntl
from pathlib import Path

home = Path(__file__).resolve().parent
script = Path("/tmp/pqforge_progress.py")
with (home.parent/"main-publication.lock").open("a+b") as lease:
    fcntl.flock(lease,fcntl.LOCK_EX)
    exec(compile(script.read_text(),str(script),"exec"),
         {"__name__":"__main__","__file__":str(script)})
