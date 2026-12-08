# sign-03 CEDRUS+C：算法概要

[English](pseudocode-en.md)

SPHINCS+ 家族的无状态哈希签名：由 XMSS Merkle 树构成的 `d` 层超树，其叶节点为*非均匀* WOTS+C 一次性密钥（每条链采用各自的 Winternitz 参数 `w = (w_0,...,w_{len-1})`，并通过计数器搜索得到恒定和“免校验和”编码），在底层签署 FORS+C 有限次密钥。安全性仅依赖 SM3 及其派生 XOF 的（第 2）原像 / 碰撞抗性。规范为英文（53 页），几乎逐字改写自 SLH-DSA/SPHINCS+ 文档；§5.1 明确说明差别（非均匀链、逐层树高、WOTS+C 与 FORS+C 计数器）。

规范：`sign-03-spec.pdf`（53 页），第 1 章 §1.1–§1.11（算法 1–18）；参数集见表 1.1（第 36 页），哈希实例化见表 1.2/1.3（第 37 页）。

## 参数

规范表 1.1。`h_i` 未列于表 1.1；§2.3（第 43 页）将其固定为 `h_0..h_{κ-1} = ⌈h/d⌉`、`h_κ..h_{d-1} = ⌊h/d⌋`、`κ = h − d⌊h/d⌋`。所有参数集均有 `n_ctr^OTS = n_ctr^FTS = 4`。

| 参数 | 160s | 160f | 256s | 256f | 384s | 384f | 512s | 512f | 含义 |
|---|---|---|---|---|---|---|---|---|---|
| n | 20 | 20 | 32 | 32 | 48 | 48 | 64 | 64 | 哈希/节点大小（字节） |
| h | 67 | 66 | 65 | 66 | 67 | 64 | 65 | 67 | 超树总高度 |
| d | 9 | 17 | 9 | 14 | 8 | 12 | 8 | 11 | XMSS 层数 |
| a | 12 | 7 | 13 | 8 | 13 | 10 | 14 | 11 | FORS 子树高度 |
| k | 13 | 30 | 22 | 44 | 33 | 55 | 44 | 59 | FORS 子树数 |
| a' | 15 | 9 | 14 | 10 | 17 | 12 | 15 | 12 | 消息摘要中强制为零的位数 |
| w | [32]²×[64]²⁴ | [8]²×[16]³⁸ | [32]×[64]⁴¹ | [8]²×[16]⁶² | [16]⁹⁴ | [32]⁷⁶ | [32]¹⁰¹ | [16]×[32]¹⁰¹ | 逐链 Winternitz 参数 |
| z_b | 6 | 2 | 5 | 2 | 8 | 4 | 7 | 3 | OTS 摘要中强制为零的位数 |
| len | 26 | 40 | 42 | 64 | 94 | 76 | 101 | 102 | WOTS+C 链数 |
| 声称的安全性 | 160 | 160 | 256 | 256 | 384 | 384 | 512 | 512 | 经典安全位数（规范声称） |

大小（字节）。规范列 = 表 1.1；实现列 = 实测。`pk = 2n`、`sk = 4n`、`|σ| = n + n_ctr^FTS + k(a+1)n + d·n_ctr^OTS + (d·len + h)n`（算法 18 第 1 行）。

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| CEDRUSC-160s | 40 | 40 | 80 | 80 | 9460 | 9460 | 是 |
| CEDRUSC-160f | 40 | 40 | 80 | 80 | 19812 | 19812 | 是 |
| CEDRUSC-256s | 64 | 64 | 128 | 128 | 24104 | 24104 | 是 |
| CEDRUSC-256f | 64 | 64 | 128 | 128 | 43548 | 43548 | 是 |
| CEDRUSC-384s | 96 | 96 | 192 | 192 | 61572 | 61572 | 是 |
| CEDRUSC-384f | 96 | 96 | 192 | 192 | 75988 | 75988 | 是 |
| CEDRUSC-512s | 128 | 128 | 256 | 256 | 98212 | 98212 | 是 |
| CEDRUSC-512f | 128 | 128 | 256 | 256 | 121520 | 121520 | 是 |

全部 8 个参数集：规范大小均精确复现实测值。没有大小不匹配。

## 伪代码

### KeyGen（算法 16）
```
ADRS ← toByte(0,32); ADRS.setLayerAddress(d-1)
PK.root ← xmssNode(SK.seed, 0, h_{d-1}, PK.seed, ADRS)     // Alg. 7, recursive Merkle
return SK = (SK.seed, SK.prf, PK.seed, PK.root), PK = (PK.seed, PK.root)
// leaf of an XMSS tree = pkGenOTS (Alg. 4): for i<len, sk←PRF(PK.seed,SK.seed,skADRS[i]),
//   tmp[i] ← chain(sk, 0, w_i-1, ...); pk ← T_len(PK.seed, otspkADRS, tmp)
```

### Sign（算法 17；子算法 14、10、8、5、3）
```
optRand ← addrnd (hedged) or PK.seed (deterministic)
R ← PRF_MSG(SK.prf, optRand, msg)
ctrFTS ← 0
repeat  ctrFTS++ ; digest ← H_MSG(R, PK.seed, PK.root, msg, ctrFTS)
until   trailingBits(digest[0 : ⌈a'/8⌉], a') = 0^{a'}          // Alg. 17 l.5-10
md      ← digest[⌈a'/8⌉ .. +⌈k·a/8⌉]                            // FORS message
idxTree ← toInt(next ⌈(h-h_0)/8⌉ bytes) mod 2^{h-h_0}
idxLeaf ← toInt(next ⌈h_0/8⌉  bytes) mod 2^{h_0}
ADRS ← (layer 0, tree idxTree, type FORS_TREE, keypair idxLeaf)
σ_FORS ← signFORS(ctrFTS, md, SK.seed, PK.seed, ADRS)          // Alg. 14
   indices ← base2b(md, a, k)
   for i<k: σ ‖= skGenFORS(.., i·2^a + indices[i])              // Alg. 12 = PRF
            for j<a: Auth[j] ← nodeFORS(.., i·2^{a-j} + (⌊indices[i]/2^j⌋⊕1), j, ..)
pkFORS ← pkFromSigFORS(σ_FORS, md, PK.seed, ADRS)              // Alg. 15
σ_HT   ← signHT(pkFORS, SK.seed, PK.seed, idxTree, idxLeaf)    // Alg. 10
   root ← pkFORS
   for j = 0..d-1:  σ_XMSS ← SignXMSS(root, SK.seed, idxLeaf, PK.seed, ADRS@layer j)
                        Auth[t] ← xmssNode(SK.seed, ⌊idxLeaf/2^t⌋⊕1, t, ..), t < h_j
                        σ_OTS ← SignOTS(root, ..)              // Alg. 5, see below
                    root ← pkFromSigXMSS(...); idxLeaf ← idxTree mod 2^{h_{j+1}};
                    idxTree ← idxTree ≫ h_{j+1}
σ ← R ‖ ctrFTS ‖ σ_FORS ‖ σ_HT                                 // Fig. 1.14
```
SignOTS（算法 5）：替代传统校验和的 WOTS+C 计数器搜索：
```
digest ← H_Root(PK.seed, rootHashAddr, n); s ← ⌊Σ_j (w_j-1)/2⌋
while leadingBits(digest, z_b) ≠ 0^{z_b}
      or Σ IntSeq_w(trailingBits(digest, 8n-z_b)) ≠ s:
    rootHashAddr.counterIncrement(); digest ← H_Root(PK.seed, rootHashAddr, n)
(s_0..s_{len-1}) ← IntSeq_w(trailingBits(digest, 8n-z_b))
for i<len: sig[i] ← chain(PRF(PK.seed,SK.seed,skADRS[i]), 0, s_i, PK.seed, ADRS)
return ctr ‖ sig                                               // Fig. 1.10
```

### Verify（算法 18）
```
if |SIG| ≠ n + 4 + k(a+1)n + d(4 + len·n) + h·n: return false
R, ctr, SIG_FORS, SIG_HT ← parse(SIG)
digest ← H_MSG(R, PK.seed, PK.root, msg, ctr)
if trailingBits(digest[0:⌈a'/8⌉], a') ≠ 0^{a'}: return false    // recheck the counter
md, idxTree, idxLeaf ← split(digest)   as in Sign
pkFORS ← pkFromSigFORS(SIG_FORS, md, PK.seed, ADRS)            // Alg. 15
return verifyHT(pkFORS, SIG_HT, PK.seed, idxTree, idxLeaf, PK.root)   // Alg. 11
   // d× pkFromSigXMSS (Alg. 9): pkFromSigOTS (Alg. 6) then hash up the auth path;
   // each layer first checks its 4-byte ctr_OTS is "valid" (spec does not define this)
```

### 哈希 / PRF 实例化（表 1.2、1.3）
```
n ≤ 32 (160, 256):  F/H/T_l/H_Root/PRF(PK.seed,ADRS,M) = Trunc_n(SM3(PK.seed ‖ toByte(0,64-n)
                                                        ‖ ADRS_c ‖ M))   // ADRS_c = 22 bytes
                    PRF_MSG = Trunc_n(SM3(SK.prf ‖ optRand ‖ M))
n > 32  (384, 512): same functions = XOF_SM3(PK.seed ‖ ADRS ‖ M, 8n)   // full 32-byte ADRS
all sets:           H_MSG = XOF_SM3(R ‖ PK.seed ‖ PK.root ‖ M ‖ ctr, 8m)
                    m = ⌈a'/8⌉ + ⌈k·a/8⌉ + ⌈(h-h_0)/8⌉ + ⌈h_0/8⌉
```
8 种地址类型（§1.5）：OTS_HASH 0、OTS_PK 1、XMSS_TREE 2、FORS_TREE 3、FORS_ROOT 4、OTS_PRF 5、FTS_PRF 6、ROOT_HASH 7（最后一种携带 WOTS+C 计数器）。

## 实现与规范对照

将 `src/CEDRUSC-160s` 与第 1 章逐行核对，并比较全部 8 个实例的参数头文件及 `hash_sm3.c`。`sign.c` = 算法 16/17/18，`merkle.c`+`utilsx1.c` = 算法 7/8/9，`wots.c`+`wotsx1.c` = 算法 3/4/5/6，`fors.c` = 算法 12–15，`hash_sm3.c` = H_MSG/PRF_MSG，`thash_sm3_simple.c` = F/H/T_l/H_Root，`address.c`/`address.h` = §1.5。

一致项。全部 8 个 `params/params-cedrusc-sm3-*.h` 均复现表 1.1；抽查了 160s、160f、256s、384s、512f 的 `SPX_N`/`SPX_FULL_HEIGHT`/`SPX_D`/`SPX_FORS_HEIGHT`/`SPX_FORS_TREES`/`SPX_WOTS_LEN`/
`WOTS_ZERO_BITS`/`SPX_FORS_ZERO_LAST_BITS`/`SPX_WOTS_W_ARRAY`，均一致。在重新计算的每个实例中，`WANTED_CHECKSUM` 均等于 `⌊Σ(w_j-1)/2⌋`（787、292、1307、705、1573），`csum = Σ(w_i-1-x_i) = WANTED_CHECKSUM` 等价于规范的 `x ∈ C_s(Π[w_j])`。`sign.c:146-152` 的逐层高度精确实现 §2.3 的 `⌈h/d⌉`/`⌊h/d⌋` 划分。密钥/签名格式、8 种地址类型（`address.h:7-14`）、`SPX_DGST_BYTES` = 规范 `m` 均一致。

- **(a) 严重的真实偏离：底层树索引固定为零。** `hash_sm3.c:172` 为 `*tree = 0;`（全部 8 个实例相同，均位于第 172 行）。摘要中 `⌈(h-h_0)/8⌉` 字节的 `idxTree` 字段被跳过而非解码（算法 17 第 11/13 行、算法 18 第 13/15 行要求 `idxTree ← toInt(...) mod 2^{h-h_0}`）。签名与验证共用此例程，因此 KAT 通过，但仅能访问唯一的底层 XMSS 树 #0。此外，`SPX_BOTTOM_TREE_HEIGHT` 被不带括号地定义为 `SPX_TREE_HEIGHT + 1`（`params/params-cedrusc-sm3-*.h:37`），叶掩码移位 `32 - SPX_LEAF_BITS`（`hash_sm3.c:78,176`）因此展开为 `32 - SPX_TREE_HEIGHT + 1`，仅保留 `h_0 - 2` 位。不同 FORS+C 密钥对数量由 `2^h`（2^67…2^64）降为 `2^{h_0-2}`：160f/160s/256f/256s/384f/384s/512f/512s 分别为 4/64/8/64/16/128/32/128。FORS 有限次安全性崩塌，超树的 1..d-1 层也成为无效负担。已在 `report.md` 记录为 sign-03-1。
- **(a) 真实偏离：未实现表 1.2 中 n ≤ 32 的实例化。** `thash_sm3_simple.c:16-31` 对所有 n 都哈希 `PK.seed(n) ‖ ADRS(32) ‖ M`，即缺少表 1.2 的单块填充 `toByte(0, 64-n)` 与 22 字节压缩地址 `ADRS_c`（整个目录没有构造 `ADRS_c`；`sm3_offsets.h` 仅命名完整 32 字节地址内的字段偏移）。因此 160/256 使用表 1.3 的输入格式，并将 SM3-256 截断到 n。遵循规范的实现将无法互操作。§1.11 所述填充动机（复用 Merkle–Damgård 状态）同样未实现。
- **(a) 编码偏离：4 字节 `ctr_OTS` 位于每层块末尾。** `counters.c:14-28` 在偏移 `SPX_WOTS_BYTES + h_i·n` 处读写，即位于 WOTS 链及认证路径*之后*；图 1.10/1.11 则将 `ctr_OTS` 放在最前、链之前。总长度不变，因此大小表仍一致。相对地，FORS 计数器位于偏移 `n`（`counters.c:11,37`），符合图 1.14。
- **(a) 偏离：WOTS+C 零位窗口位置错误。** 算法 5 第 6 行要求 `leadingBits(digest, z_b) = 0`，并从*末尾* `8n-z_b` 位提取 base-w 数字。`wots.c:116,138` 测试 `digest[n-1] & (0xFF << (8-z_b))`，而 `base_w`（`wots.c:49-64`）读取*开头* `Σ log2 w_j = 8n-z_b` 位。对 160s，这约束位 152..157，其中两位已位于最后一个 base-w 数字中，位 158..159 则既未使用也未检查。签名与验证自洽（KAT 通过），但规范没有描述实际部署的编码。参考与优化目录在所有参数集中使用相同掩码；最后字节中既未编码也未测试的低位数量，在 160f/160s/256f/256s/384f/384s/512f/512s 分别为 2/2/2/3/4/0/3/1（`min(z_b, 8-z_b)`），因此仅 384s 精确一致（sign-03-3）。
- **(b) 规范不一致：`ctrFTS` 重复计数。** 算法 14 第 1 行设 `σ_FORS ← ctrFTS`，算法 17 第 22 行却输出 `R ‖ ctrFTS ‖ σ_FORS ‖ σ_HT`。图 1.14 及算法 18 第 1 行的长度测试仅计一次。实现也仅计一次（`sign.c:134-135`，`fors.c` 不写计数器），这是自洽的解读。
- **(b) 规范笔误。** 算法 6 第 10 行在非均匀方案中使用标量 `w` 写作 `chain(sig[i], s_i, w-1-s_i, ..)`（`wots.c:146` 正确使用 `w_i`）；算法 9 第 16 行括号错位；算法 15 第 19 行写作 `FORS_ROOTS`，而 §1.5 定义为 `FORS_ROOT`；算法 18 第 19 行写作 `PORS_TREE`/`pk_PORS`（前代方案残留）。均不影响代码。
- **(c) 等价。** 规范未定义算法 11 第 5/13 行“`ctr_OTS` 有效”的含义；代码拒绝 `ctr == 0`（`sign.c:249-251`），并在 `wots_pk_from_sig`（`wots.c:138-141`）中，当校验和或零位测试失败时将重算的 WOTS 公钥置零，使根比较失败，等价于返回假。`merkle_gen_root` 为顶层传入 `SPX_TREE_HEIGHT` 是正确的，因为 `⌈h/d⌉` 层是底部的 `κ ≤ d-1` 层，因此 `merkle.c:98` 的 `auth_path` 缓冲区大小正确。

未验证：未对照 NICCS API 参考检查 `auxfunc.c` 的 SM3/XOF 原语；已阅读 `treehashx1`/`wotsx1` 的结构，但未穷尽重推索引运算；未执行任何代码，因此 `*tree = 0` 的后果是源码层面的解读，而非已展示的伪造。
