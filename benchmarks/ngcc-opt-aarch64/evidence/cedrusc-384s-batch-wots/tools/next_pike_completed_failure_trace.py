"""Trace the closed PIKE API failure without changing its frozen workflow."""
import functools
import json
from pathlib import Path
import sys

from next_pair import H, PY, libraries, paths, run, save, sha

WORK = H / "pike-completed-failure-trace-01"


def traced():
    import next_pike_verify as verifier
    from next_pike_support import check

    _, _, lane = paths("pike2")
    check(lane)
    verifier.save = lambda path, value: save(WORK / Path(path).name, value)
    installed, candidate = map(Path, libraries("pike2"))
    original_init = verifier.API.__init__

    def initialize(self, path):
        original_init(self, path)
        self.trace_side = ("installed" if self.path == installed.resolve()
                           else "candidate")
        self.trace_case = -1

    verifier.API.__init__ = initialize

    def instrument(method, original):
        @functools.wraps(original)
        def wrapper(self, *args, **kwargs):
            if method == "seed":
                self.trace_case += 1
            fields = dict(event="BEGIN", side=self.trace_side,
                          case=self.trace_case, operation=method)
            fields["args"] = [dict(bytes=len(arg)) if isinstance(arg, bytes)
                              else arg for arg in args]
            fields["kwargs"] = kwargs
            print(json.dumps(fields), flush=True)
            result = original(self, *args, **kwargs)
            print(json.dumps(dict(event="END", side=self.trace_side,
                                  case=self.trace_case, operation=method)),
                  flush=True)
            return result
        return wrapper

    for method in ("seed", "keygen", "enc", "dec", "probe"):
        setattr(verifier.API, method,
                instrument(method, getattr(verifier.API, method)))
    print("TRACE FROZEN PIKE2 API VALIDATION; OUTPUT REDIRECTED", flush=True)
    verifier.verify("pike2", "candidate", False)


def supervise():
    WORK.mkdir()
    _, _, lane = paths("pike2")
    assert json.loads((lane / "api-candidate.exit.json").read_text())["exit"] == 250
    immutable = {str(path): sha(path) for path in (
        H / "next_pike_verify.py", H / "next_pike_support.py",
        lane / "verification-support.json", *map(Path, libraries("pike2")))}
    save(WORK / "plan.json", dict(
        failed_phase="pike2-acceptance/step-00",
        unchanged_inputs_sha256=immutable, native_limit=4,
        reproduction_only=True, publication_commands=False))
    run(WORK, "api-trace", [
        PY, "-B", H.parent / "run_four_native.py",
        PY, "-B", __file__, "trace"], allowed=(0, 250))
    assert all(sha(path) == digest for path, digest in immutable.items())
    receipt = json.loads((WORK / "api-trace.exit.json").read_text())
    events = []
    for line in (WORK / "api-trace.log").read_text().splitlines():
        if line.startswith("{"):
            value = json.loads(line)
            if "event" in value:
                events.append(value)
    save(WORK / "result.json", dict(
        status="OBSERVED", exit=receipt["exit"], immutable_inputs_unchanged=True,
        last_events=events[-8:], full_log=str(WORK / "api-trace.log")))
    print((WORK / "result.json").read_text(), flush=True)


if __name__ == "__main__":
    if sys.argv[1:] == ["trace"]:
        traced()
    else:
        supervise()
