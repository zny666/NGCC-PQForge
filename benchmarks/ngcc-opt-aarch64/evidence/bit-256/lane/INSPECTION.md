# BiT-256 Source And Range Inspection

Frozen HEAD: 4b3a7cd11303037397425bde4b4fe79fd4db4ef2; baseline table: 2070 rows.
The actual Makefile selects Reference_Implementation/BiT-256: drng, fips202,
ntt, packing, parabola, poly and shared sample/sign/spectral/symmetric/
signature_api/polyvec_ref/signature_codec_256. Unlike BiT-128, no precomp.c.
params.h includes common/params_256.h; q=7681, N=512, K=L=3; pk/sk/sig
are 2528/3392/2976 bytes. Actual API signatures match the frozen complete
keygen/sign/verify runner. No reference or API files are modified.

The NTT has 256 components, eight layers, and two-coefficient residual
components. Forward block lengths are 256,128,64,32,16,8,4,2; reductions
are at layers 3,6,8. Canonical input grows to <2q,<3q,<4q; 4q=30724 fits
int16_t. Inverse lengths are 2,4,8,16,32,64,128,256; reductions are at
layers 2,4,6. Two-layer sums remain <4q; V is canonical and U is <q or
<2q, so U-V+2q is nonnegative and <4q. Final scaling stays scalar, with
INVERSE_N_BETA=256 for 256 components, not 512.

Montgomery radix=65536, INVERSE_Q=-7679, MONT_R2=5569, R inverse mod q=900.
The signed product and unsigned radix product retain both fixed negative
corrections. Forward products are <3q^2; inverse differences <4q times
twiddle <q. These fit int32_t and the pre-correction quotient fits int16_t.
The independent oracle covers these layer bounds and all 7681 twiddles.

The two-coefficient incomplete base multiplication uses paired zeta/-zeta
components; it is unchanged. dot3 accumulates three canonical products;
public subtraction permits signed representatives, followed by unchanged
Montgomery lift and inverse. Independent modular base multiplication checks
both signs; direct C parity exercises signed dot3/subtract/lift/inverse.

Only t>=8 dispatches to the new .S leaf. There are 1536 vector butterflies
and 512 retained scalar butterflies per transform. No vector tails exist:
all dispatched counts are positive multiples of eight, up to 256. The leaf
accepts disjoint u/v blocks, uses caller-saved x0-x5/v0-v6/v16-v20, has no
stack or calls, never uses x18, and requires only two-byte alignment.
No data-dependent branches; twiddle/count/reduction flags are public.

Keygen forward follows secret sampling/spectral rejection. Sign transforms
public vectors and each proposal, then performs matrix products, sparse
challenge multiplication and unchanged norm/codec rejections. Verify
transforms public/response polynomials and performs unchanged matrix/hint/
hash checks. These are static call chains, not runtime hotspot estimates.

All prior BiT-128 .S/glue bytes and its default configuration entry remain
exact. The config only appends BiT-256 and its new assembly/override.
The unchanged builder compiles both global .S entries; the new selection
uses only the BiT-256 glue. Full C ASan/UBSan passed without exclusions:
BiT-256 has a corrected unsigned rotate in drng.c. The prior BiT-128
shift-by-32 diagnosis remains in its immutable seal, not generalized here.
