# Bundled algorithm source

`ngcc/` contains the actual reference source, PQForge repairs, parameter tables,
compatibility code and per-candidate Makefiles for all 119 retained candidates.
It also contains the four separately named Phoenix Wide v1 experimental
instances. `scloud/` and `frost/` contain the source and regression inputs needed
by the existing PQForge library and OpenSSL Provider.

Clone PQForge, install the system dependencies listed in `docs/build.md`, and
build directly. No second algorithm repository or manual repair step is needed:

```sh
python3 tools/build_ngcc.py --source vendor/ngcc --output /tmp/pqforge-ngcc-build
cmake -S . -B build -DCMAKE_BUILD_TYPE=Release
cmake --build build --parallel 4
ctest --test-dir build --output-on-failure
build/pqforge ngcc list vendor/ngcc
build/pqforge ngcc test vendor/ngcc/kem-01/lib/libAigis-enc1.so
```

Each `upstream.json` records the original repository, pinned commit and SHA-256
of every distributed input. The build checks those hashes. Author notices and
required precomputed source tables are retained. Generated objects, libraries,
local source symlinks and build logs are not versioned.

The NGCC baseline snapshot follows the exact origins of the current 589-module
integration package. Its provenance is in `pqforge-source-promotion.json` and
`validated-modules.json`; those module hashes describe the previously measured
package, not a promise that local rebuilds have identical binary bytes.
`pending-source-revisions.json` records the additional corrected UVW source.
UVW's complete validation remains pending; the four original Phoenix-SM3 wide
profiles remain guarded. The four experimental profiles carry no assessed
security-level claim.

Frozen KAT digest manifests are distributed. The harness regenerates vectors
from source and compares those digests, so the large original text files are
not required for ordinary replay. Local repaired KAT provenance is retained in
`metadata/ngcc/` and the generation tools. The experimental profiles use their
separate local KAT workflow rather than claiming compatibility with the
original guarded profiles.
