"""Compile full-module verification harnesses against both selected headers."""
from next_pair import H, R, run, save, sha

dest = H / "resolved-small-harness-preflight"
dest.mkdir()
tests = R / "vendor/ngcc-opt-aarch64/sign-21/tests"
records = []
for csp in (160, 256):
    parameter = f"ReSolveD-alpha-{csp}s"
    headers = R / "vendor/ngcc/sign-21/Implementations/Reference_Implementation" / parameter
    run(dest, f"page-compile-{csp}", ["clang", "-O2", "-std=gnu11",
        "-I" + str(headers), tests / "page_abi.c", tests / "abi_probe.S",
        "-o", dest / f"page-{csp}"])
    run(dest, f"bridge-compile-{csp}", ["clang", "-O2", "-std=gnu11",
        "-I" + str(headers), "-dynamiclib", tests / "field_bridge.c",
        "-o", dest / f"bridge-{csp}.dylib"])
    records.append(dict(parameter=parameter, status="PASS",
        header_sha256={p.name: sha(p) for p in headers.glob("*.h")},
        page_binary_sha256=sha(dest / f"page-{csp}"),
        bridge_binary_sha256=sha(dest / f"bridge-{csp}.dylib")))
save(dest / "compile-preflight.json", dict(status="PASS", records=records,
    test_source_sha256={p.name: sha(p) for p in (
        tests / "page_abi.c", tests / "abi_probe.S", tests / "field_bridge.c")},
    runtime_checks_pending=True))
print("RESOLVED SMALL HEADER-SPECIFIC HARNESS COMPILE PASS", flush=True)
