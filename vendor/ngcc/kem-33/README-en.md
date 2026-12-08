# QUBE reference KAT binding

[中文](README.md)

All five reference profiles use their published
`Implementations/Reference_Implementation/qube-*/KAT/` vectors from the
official QUBE archive, SHA-256
`f5eedd8a4bf786cd5a56a21f2c7ad5cf3307939a1bf0aeca5041920067880396`.
Each vector has ten records and a matching author `SHA256SUMS` file.
The reference profiles' 180 C/header source files match the archive exactly.

The archive's top-level `Test_Vectors/` provides four vectors for a different
implementation profile. The binding repair archives the previous expectations
and adds the published reference vector for the 192 profile.

`tools/repair_qube_reference_vectors.py` reproduces the binding and records
vector and source-file hashes. The constant-time witness remains separately
available through `make -C kem-33 exploit`.
