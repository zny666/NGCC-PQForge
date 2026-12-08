# WeaverKEM — KAT Testing Guide

[中文](TESTING.md)

This guide explains how to build and test the Reference and Optimized implementations on **Unix/Linux** and **Windows (MSYS2 MINGW64)**, and verify the test vectors.

---

## Directory structure

After extracting the submission archive, the directory structure is:

```text
<submission-root>/
├── Implementations/
│   ├── Reference_Implementation/
│   │   ├── WeaverKEM-128/                # WEAVER_MODE=1, 128-bit classical security
│   │   ├── WeaverKEM-256/                # WEAVER_MODE=3, 256-bit classical security
│   │   └── WeaverKEM-512/                # WEAVER_MODE=5, 512-bit classical security
│   └── Optimized_Implementation/         # AVX2 optimized implementation (requires OpenSSL)
│       ├── WeaverKEM-128/
│       ├── WeaverKEM-256/
│       └── WeaverKEM-512/
└── Test_Vectors/
    ├── KAT_KEM_WeaverKEM-128.txt
    ├── KAT_KEM_WeaverKEM-256.txt
    └── KAT_KEM_WeaverKEM-512.txt
```

Run the verification diff commands from **`<submission-root>/`**; confirm the working directory before building:

```bash
cd ~/weaverkem    # Replace with your project root
ls Implementations Test_Vectors   # Both directories should exist
```

---

## Method 1: Unix / Linux testing (recommended)

### Prerequisites

**Reference Implementation:**

```bash
# Ubuntu / Debian
sudo apt update && sudo apt install -y gcc cmake make

# CentOS / RHEL / Fedora
sudo yum install -y gcc cmake make
```

**Optimized Implementation** (also requires OpenSSL):

```bash
# Ubuntu / Debian
sudo apt install -y libssl-dev
```

Verify the toolchain:

```bash
gcc --version
cmake --version
```

### Reference: build and generate test vectors

```bash
cd ~/weaverkem/Implementations/Reference_Implementation
mkdir -p build && cd build
cmake ..
cmake --build . --target generate_kat
```

To configure again from scratch:

```bash
cd ..
rm -rf build
```

A successful build prints the following line three times:

```text
Files have been saved in the 'output' folder within the working directory.
```

The generated `.txt` files are in `Implementations/Reference_Implementation/build/bin/output/`.

### Optimized: build and generate test vectors

```bash
cd ~/weaverkem/Implementations/Optimized_Implementation
mkdir -p build && cd build
cmake ..
cmake --build . --target generate_kat
```

The generated `.txt` files are in `Implementations/Optimized_Implementation/build/bin/output/`.

### Verify that output exactly matches Test_Vectors

Run from **`~/weaverkem/`** (the project root):

```bash
cd ~/weaverkem
```

**Reference:**

```bash
for NAME in WeaverKEM-128 WeaverKEM-256 WeaverKEM-512; do
    FILE1="Implementations/Reference_Implementation/build/bin/output/KAT_KEM_$NAME.txt"
    FILE2="Test_Vectors/KAT_KEM_$NAME.txt"
    if diff -q "$FILE1" "$FILE2" > /dev/null 2>&1; then
        echo "$NAME: PASS (output == Test_Vectors)"
    else
        echo "$NAME: FAIL (files differ)"
    fi
done
```

**Optimized (manual diff):**

```bash
for NAME in WeaverKEM-128 WeaverKEM-256 WeaverKEM-512; do
    FILE1="Implementations/Optimized_Implementation/build/bin/output/KAT_KEM_$NAME.txt"
    FILE2="Test_Vectors/KAT_KEM_$NAME.txt"
    if diff -q "$FILE1" "$FILE2" > /dev/null 2>&1; then
        echo "$NAME: PASS (output == Test_Vectors)"
    else
        echo "$NAME: FAIL (files differ)"
    fi
done
```

**Optimized (one-command CMake verification):**

```bash
cd ~/weaverkem/Implementations/Optimized_Implementation/build
cmake --build . --target verify_kat
```

Expected output (all three parameter sets PASS):

```text
WeaverKEM-128: PASS (output == Test_Vectors)
WeaverKEM-256: PASS (output == Test_Vectors)
WeaverKEM-512: PASS (output == Test_Vectors)
```

---

## Method 2: Windows MSYS2 MINGW64 testing

> Use the **MSYS2 MINGW64 terminal** (with `MINGW64` in its title bar).
> PowerShell and cmd.exe are not supported for this procedure.

### Prerequisites

```bash
pacman -S mingw-w64-x86_64-gcc make cmake
# Optimized also requires:
pacman -S mingw-w64-x86_64-openssl
```

### Build and verify

Follow the Linux procedure, using `cmake --build . --target generate_kat` in place of `make generate_kat` (both commands work in MSYS2).

Use paths without special characters, Chinese characters, or spaces.

---

## Interpreting test results

| Program output | Meaning |
|----------|------|
| `Files have been saved in the 'output' folder` | Build succeeded; all 10 encap/decap self-checks passed |
| `ERROR: decapsulation shared secret key != ...` | Decapsulation results differ, indicating an implementation error |
| `ERROR: kem_keygen returned ...` | Key generation failed |
| diff prints nothing (PASS) | output and Test_Vectors are byte-identical; reproducibility verification passed |
| diff reports differences (FAIL) | If an implementation fix generates new correct KATs, update Test_Vectors with output before submission |

---

## Expected parameter sizes

After building and running, each test-vector record must have the exact field lengths listed below:

| Instance | PK (bytes) | SK (bytes) | CT (bytes) | SS (bytes) |
|------|------------|------------|------------|------------|
| WeaverKEM-128 | 752 | 1776 | 816 | 16 |
| WeaverKEM-256 | 1312 | 3072 | 1536 | 32 |
| WeaverKEM-512 | 2880 | 6400 | 3392 | 64 |
