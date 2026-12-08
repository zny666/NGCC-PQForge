# GF384 Component Optimization

[中文](GF384.md)

384f/384s share `asm/gf384.S` and `glue/gf384/fields.c`, connecting to VOLE/ZK through their respective
`glue/<参数>/universal_hashing.c`. `implementation.json` retains all eight parameters,
adding field multiplication, universal-hash replacements, and assembly files only for these two.

Full multiplication uses two Karatsuba layers and 18 PMULL instructions; 384×64 narrow multiplication uses 6 PMULL instructions.
The modulus remains `X^384 + X^16 + X^15 + X^6 + 1`, and output remains 48 bytes.
The assembly leaf completes multiplication and two folding reductions in registers; the C wrapper retains the original aggregate-type ABI.
`bf384_mul_128` and other field widths retain their original implementations.

VOLE reduces power multiplications through forward Horner accumulation, retaining tail-block copying,
seed offsets, final mixing, and output layout. ZK 1/2/3-stream updates use narrow multiplication.
Input-length domains and existing nonoverlapping hash-call conventions remain unchanged; field-multiplication output may overlap inputs.

Validation is complete: each candidate parameter passed 233,544 independent integer arithmetic checks and
1,573 hash-transcript checks; protected pages, unaligned accesses, aliases, AAPCS64, negative controls,
and full frozen KAT for all eight parameters. Component data resides in the external workspace cache,
with 90 aggregate timing samples per item. Long-running byte-by-byte algorithm rejection tests are paused;
complete algorithm acceptance and end-to-end performance measurement remain pending.

`tests/math_oracle384.py`, `field_bridge384.c`, and `page_abi384.c` are the executed component validation sources;
`tests/component_benchmark.{c,py}` is the component timing entry. Test and build outputs belong in new external cache directories. Example:

```sh
PARENT_EXCLUSIVE_TIMING=1 python3 \
  vendor/ngcc-opt-aarch64/sign-21/tests/component_benchmark.py \
  --root "$PWD" \
  --candidate /path/to/candidate/sign-21.build.json \
  --predecessor /path/to/predecessor/sign-21.build.json \
  --output /path/to/fresh-component-cache
```

Before execution, confirm that other build, validation, and timing processes have stopped, and have the coordinator
wrap the command with the shared measurement lock. Both sides must be actual assembly modules from the same environment;
the original narrow-multiplication control zero-extends the right operand before calling full multiplication.
Optimize and check each component first, combine them once stable, then perform full-algorithm KAT,
protocol checks, and end-to-end control measurements.
