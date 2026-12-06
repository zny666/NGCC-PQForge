"""Four native workers sharing the fixed lock files of existing jobs."""
from contextlib import contextmanager
import fcntl
import os
from pathlib import Path
import subprocess
import sys
import time

HERE = Path(__file__).resolve().parent
BUDGET = Path("/Users/bytedance/Library/Caches/pqforge-arm-optimization/round2-resume/selected-release-three-worker/slots")
LIMIT = 4
ORIGINAL_RUN = subprocess.run
THREADS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS",
           "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS")


@contextmanager
def slots(count=1):
    if type(count) is not int or not 1 <= count <= LIMIT:
        raise ValueError("reserve between one and four slots")
    BUDGET.mkdir(exist_ok=True)
    while True:
        acquired = []
        try:
            for number in range(LIMIT):
                stream = (BUDGET / str(number)).open("a+b")
                try:
                    fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
                except BlockingIOError:
                    stream.close()
                    continue
                acquired.append(stream)
                if len(acquired) == count:
                    yield acquired
                    return
        finally:
            for stream in acquired:
                stream.close()
        time.sleep(0.05)


@contextmanager
def slot():
    with slots() as leases:
        yield leases[0]


def run(command, *args, **kwargs):
    return _run(command, args, kwargs, python_coordinator=True)


def native_run(command, *args, **kwargs):
    return _run(command, args, kwargs, python_coordinator=False)


def _run(command, args, kwargs, python_coordinator):
    if kwargs.get("shell") or not isinstance(command, (list, tuple)):
        raise RuntimeError("budget requires explicit argv without shell")
    env = dict(kwargs.get("env") or os.environ)
    if env.get("PQF_THREE_SLOT_BUDGET") != str(BUDGET):
        raise RuntimeError("shared allocation required")
    env.update({key: "1" for key in THREADS})
    env["PQF_NATIVE_SLOT_LIMIT"] = str(LIMIT)
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    env["PYTHONPATH"] = str(HERE) + os.pathsep + env.get("PYTHONPATH", "")
    kwargs["env"] = env
    executable = Path(str(command[0])).name.lower()
    if python_coordinator and executable.startswith("python"):
        return ORIGINAL_RUN(command, *args, **kwargs)
    with slot() as lease:
        kwargs["pass_fds"] = (*kwargs.get("pass_fds", ()), lease.fileno())
        return ORIGINAL_RUN(command, *args, **kwargs)


def install():
    if not getattr(subprocess.run, "_four_slot_wrapper", False):
        run._four_slot_wrapper = True
        subprocess.run = run


if __name__ == "__main__":
    os.environ["PQF_THREE_SLOT_BUDGET"] = str(BUDGET)
    raise SystemExit(run(sys.argv[1:]).returncode)
