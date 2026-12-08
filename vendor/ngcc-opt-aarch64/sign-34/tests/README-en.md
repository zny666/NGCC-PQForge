# YuanYang.DSA validation

[中文](README.md)

All three parameter modules passed 14,208 independent kernel arithmetic,
alias and guard checks. The oracle uses mathematical modular arithmetic
and the original Q1/Q2 tables.

Independent protocol subprocesses compare every public/private key and
signature byte, lengths, guards, return codes, DRNG state and consumption,
message boundaries, altered signatures, and invalid lengths. The original
Q2 normalization behavior is preserved. Complete frozen KAT and all six
kernel ABI checks passed for each parameter.

Run `differential.py --kernel-library OPTIMIZED_MODULE
--reference-root BASELINE_MODULE_ROOT --optimized-root OPTIMIZED_MODULE_ROOT
--rounds 16`. The production module exports the six NTT kernel symbols.

Serial paired 10×3 measurements cover KeyGen, Sign, Verify and their
end-to-end total. Raw build, correctness, ABI and performance evidence
remains in the campaign cache `round2-resume/sign-34/`.
