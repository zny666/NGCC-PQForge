"""Fresh confirmation driver with its own frozen adapter identity."""
import json
import next_focus_scloud_transpose_confirm as confirmation

t = confirmation.t
t.L = t.C / "focus-scloud-transpose-confirm-r162"

if __name__ == "__main__":
    confirmation.setup()
    assert t.sha(confirmation.__file__) == json.loads((t.L / "freeze.json").read_text())["adapter_sha256"]
    t.frozen()
    api = t.R / "vendor/ngcc/api"
    t.run(t.L, "compile-kat", ["clang", "-O2", "-std=gnu11", "-I" + str(api),
          api / "ngcc_kat.c", api / "drng.c", "-o", t.L / "ngcc_kat"])
    for p in t.PARAMETERS:
        for side in ("current", "candidate"):
            t.build(p, side)
        t.verify(p)
    t.frozen()
    t.save(t.L / "completed.json", dict(status="PASS", publication_pending=True,
           decisions={p: json.loads((t.L / p / "timing-review.json").read_text())["decision"]
                      for p in t.PARAMETERS}))
