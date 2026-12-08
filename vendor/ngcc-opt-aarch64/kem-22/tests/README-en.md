# Mithril validation

[中文](README.md)

All three production modules passed the independent leaf/poly/ring/PKE/KEM
differential test with 32 iterations, complete frozen KAT, and AAPCS64
callee-save checks. Protocol comparison includes all returned bytes,
lengths, tampered ciphertexts, invalid secret-key length, and final DRNG
state. It preserves the reference decoder's behavior.

The 32×32 NEON leaf computes ordinary convolution modulo 2^16. Reference
Toom interpolation and ring folding retain their original intermediate
widths and signed shifts. Seven internal output arrays hold 64 coefficients;
interpolation consumes the original 63 coefficients.

Run `differential.py --reference-dir BASELINE_LIB_DIRECTORY
--optimized-dir OPTIMIZED_LIB_DIRECTORY --iterations 32`. Dimensions
come from the module's public size getters; Mithril-256 uses LOGT=4.

Formal performance uses serial paired 10×3 API measurements. Results are
in `benchmarks/ngcc-opt-aarch64/comparison.csv`; build, differential and
timing evidence is under the campaign cache `round2-resume/kem-22/`.

Two runs measured end-to-end 2.749644–2.762951× (128),
3.074755–3.081945× (256), and 3.464163–3.620456× (512). The table uses
the final run. The largest parameter crosses 3.5× in that run; its two-run
range straddles that threshold.
