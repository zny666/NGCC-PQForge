# TSUOV256 Four-Dot Leaf

One approach, one formal sequence. The frozen sign-31 Makefile selects the
TSUOV_256 API_PKC scalar reference sources with TSUOV_VARIANT=256. The overlay
replaces only tsuov_core.c and retains every header byte. The unchanged builder
adds the two listed assembly files; the old TSUOV128 leaf is linked but never
called by this parameter. Its source and override are preserved exactly.

Parameters: q=31, L=2, V=114, O=5, N=119, k=16, m1=114, m2=160.
Both targeted matrix functions pad the contracted column length to 128.
The four sums are ordered a0*b0, a1*b1, a0*b1, a1*b0. C still computes
(sum0+3*sum1)%31 and (sum2+sum3)%31 and stores in the original column-major
planar layout. All padding bytes are read exactly as in the reference;
no assumption of zero padding is needed for equivalence.

KeyGen calls this leaf 114*(119*5+5*5)=70680 times; Sign calls it
114*16*(114+5+5)=226176 times; Verify calls it 114*16*119=217056 times.
Expansion, phi, polynomial reduction, sampling, echelon solving, encoding,
rejection, and seed generation are untouched. In particular phi's sequential
in-place semantics and multiplication-by-E category-3 tables remain C.

Each byte is in 0..255, including malformed encodings or untouched padding.
UMULL's maximum product 65025 fits unsigned 16 bits. UADALP widens each
pair before adding, so a pair of maximum products 130050 never overflows a
16-bit intermediate. For length128 each lane contains 32 products, bounded
by 2080800, and each horizontal sum by 8323200. The weighted C sum is at
most 33292800, below 2^32. For canonical 0..30 inputs the corresponding
sum and weighted bounds are 115200 and 460800; decoded 31 is also covered.
All grouping changes are addition in Z/(2^32), including the tested
70000-byte wrap case. The independent oracle uses uint64 integer products
and sums, then casts only the final four results.

The 16-byte loop advances all four inputs equally; a remaining 0..15-byte
scalar tail uses LDRB/MADD and never loads beyond length. Length0 does not
dereference inputs. Input planes may alias each other; the output is a
local four-word array, disjoint from inputs. Protected-page tests include
length0 pointers at the inaccessible boundary. Guards and immutable input
snapshots test writes. All offsets0..15 and lengths0..1024 are covered,
including the actual padded length128, field and full-byte patterns.

ABI: a six-argument leaf using x0..x13 and v0..v7/v16..v19, all caller-saved.
No x18, callee-saved GPR/SIMD registers, stack access, calls or frame changes.
Source and actual module disassembly are retained. No dynamic register
sentinel probe is claimed. ASan/UBSan covers the independent C harness;
assembly is uninstrumented and the full API libraries are ordinary O2.

The API deliberately ignores sk/pk/signature length arguments and requires
fully backed buffers; tests preserve that behavior rather than treating
short backing as supported. Actual corrupted signatures, public keys and
messages reject with -1. KeyGen draws two 32-byte seeds, Sign draws three,
Verify draws none. Every 165-byte DRNG state and cloned next64 is compared;
draw replay uses 256 bits, not the TSUOV128 128-bit draw size.

Generated KAT parity is not an official-vector claim. Untimed full-output
replay uses the original runner's 48-byte sample-index seeds and messages
0..55. It retains full pk/sk/sig, lengths, seeds, messages and DRNG states;
its checksum includes the runner's post-rejection message flip. Formal
outputs remain the frozen runner's actual unmodified checksum and sample
files, with replay evidence explicitly separate.
