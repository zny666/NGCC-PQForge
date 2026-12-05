#!/usr/bin/env python3
"""Run a low-priority, single-thread repair command in a shared CPU slot."""
import argparse
import errno
import fcntl
import json
import os
from pathlib import Path
import signal
import subprocess
import sys
import time


def main():
    cache = Path.home() / "Library/Caches/pqforge"
    cache.mkdir(parents=True, exist_ok=True)
    settings_path = cache / "repair-resources.json"
    settings = json.loads(settings_path.read_text()) if settings_path.exists() else {}
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--duty", type=float, default=settings.get("duty", 0.4))
    p.add_argument("--cores", type=int, default=settings.get("cores", 1))
    p.add_argument("command", nargs=argparse.REMAINDER)
    a = p.parse_args()
    command = a.command[1:] if a.command[:1] == ["--"] else a.command
    if not command or not 0 < a.duty <= 1 or not 1 <= a.cores <= 4:
        p.error("provide a command, duty in (0, 1], and one to four shared CPU slots")
    if a.cores > settings.get("cores", 1):
        p.error("requested slots exceed the configured repair resource budget")
    env = dict(os.environ)
    for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
                "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
        env[key] = "1"
    env["MAKEFLAGS"] = "-j1"
    if sys.platform == "darwin":
        command = ["/usr/sbin/taskpolicy", "-b", *command]
    command = ["/usr/bin/nice", "-n", "19", *command]
    def interrupted(signum, frame):
        raise SystemExit(128 + signum)
    for sig in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(sig, interrupted)
    # Slot zero retains the old lock name so live serial commands remain
    # counted while subsequent commands use the enlarged shared budget.
    lock = None
    try:
        while lock is None:
            for slot in range(a.cores):
                name = "quiet-compute.lock" if slot == 0 else f"quiet-compute-{slot}.lock"
                candidate = (cache / name).open("a")
                try:
                    fcntl.flock(candidate, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except OSError as error:
                    candidate.close()
                    if error.errno not in (errno.EACCES, errno.EAGAIN):
                        raise
                else:
                    lock = candidate
                    break
            if lock is None:
                time.sleep(0.1)
        child = subprocess.Popen(command, start_new_session=True, env=env)
        def group(sig):
            try:
                os.killpg(child.pid, sig)
            except ProcessLookupError:
                pass
            except PermissionError:
                # Darwin can report EPERM for the vanished process group
                # during the short interval before its leader is reaped.
                if child.poll() is None:
                    raise
        try:
            while child.poll() is None:
                if a.duty == 1:
                    time.sleep(0.1)
                    continue
                group(signal.SIGCONT)
                time.sleep(0.25 * a.duty)
                group(signal.SIGSTOP)
                time.sleep(0.25 * (1 - a.duty))
            return child.returncode
        finally:
            group(signal.SIGCONT)
            if child.poll() is None:
                group(signal.SIGTERM)
    finally:
        if lock is not None:
            lock.close()


if __name__ == "__main__":
    raise SystemExit(main())
