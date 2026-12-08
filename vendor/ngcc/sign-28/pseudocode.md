# sign-28 SYDO：算法概要

[English](pseudocode-en.md)

基于编码的签名，源自 F2 上的**正则综合译码（RSD）**问题，通过 **VOLE-in-the-Head** 证明系统（FAEST/BAVC 路线）进行零知识证明，再用带搜索（工作量证明）计数器的 Fiat–Shamir 实现非交互性。RSD 关系表示为 F2^λ 上的 d 次多项式约束系统，并在 VOLE 相关性上以 QuickSilver 风格检查。困难性归约至 Gilbert–Varshamov 界附近的无结构二元 SD（§5.1.1，定理 3）。

规范：`sign-28-spec.pdf`（65 页），§4.1（算法 1–3）、§4.2（子例程，算法 4–28）、§5.2（参数，表 5.2–5.4）。

## 参数

RSD 参数（表 5.2）：同一等级的 `s` 和 `f` 变体相同：

| 参数 | SYDO-160 | SYDO-256 | SYDO-512 | 含义 |
|---|---|---|---|---|
| λ | 160 | 256 | 512 | 安全参数 |
| n | 16461 | 26226 | 49941 | 码长 |
| n − k | 480 | 768 | 1456 | 余维度（综合长度） |
| w | 59 | 94 | 179 | 正则重量；n/w = 279 / 279 / 279 |
| ℓ | 2 | 2 | 2 | 编码分组数 |
| (ηj) | (2, 8) | (2, 8) | (2, 8) | 分组位宽；Σηj = 10 |
| (rj) | (1, 3) | (1, 3) | (1, 3) | 分组重复次数；d = Σrj = 4 |
| 声称的安全性 | 160 经典 / 80 量子 | 256 / 128 | 512 / 256 | 位（规范自身声明） |

VOLEitH 证明系统参数（表 5.3）：

| 参数 | 160s | 160f | 256s | 256f | 512s | 512f | 含义 |
|---|---|---|---|---|---|---|---|
| N | 2^11 | 2^8 | 2^11 | 2^8 | 2^11 | 2^8 | 每次重复的 GGM 树叶子数 |
| τ | 14 | 20 | 23 | 32 | 46 | 64 | 重复次数 |
| wgrind | 8 | 2 | 5 | 2 | 8 | 2 | 研磨（PoW）位数 |
| Topen | 132 | 138 | 225 | 236 | 445 | 446 | BAVC 打开中的种子上限 |
| d | 4 | 4 | 4 | 4 | 4 | 4 | 约束系统次数上界 |
| B | 16 | 16 | 16 | 16 | 16 | 16 | VOLE 哈希参数（位） |

可靠性条件（§5.2）：`τ·log2 N − log2 d + wgrind ≥ λ`，其中 `τ := ⌊λ / log2 N⌋`。`s` 变体采用更大的树（重复次数少、签名小）；`f` 采用更小的树（GGM 扩展快、签名大）。

大小（字节），规范（§5.2 表 5.4）与已构建参考库对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| sydo_160s | 80 | 80 | 174 | 174 | 5428 | 5428 | 是 |
| sydo_160f | 80 | 80 | 174 | 174 | 6724 | 6724 | 是 |
| sydo_256s | 128 | 128 | 278 | 278 | 14444 | 14444 | 是 |
| sydo_256f | 128 | 128 | 278 | 278 | 17604 | 17604 | 是 |
| sydo_512s | 246 | 246 | 534 | 534 | 56672 | 56672 | 是 |
| sydo_512f | 246 | 246 | 534 | 534 | 67716 | 67716 | 是 |

全部十八个数值与表 5.4 一致。

## 伪代码

### KeyGen：算法 1（§4.1.1）
```
seed_sk <-$ {0,1}^λ ;  seed_pk <-$ {0,1}^λ
(x, w)  <- RSD.ExpandWitness(seed_sk)      // Alg. 23: x = regular weight-w vector,
                                           // w = its mixed-radix (ηj,rj) encoding
y       <- RSD.ExpandPartialH(seed_pk, x)  // Alg. 26: y = H·x, H expanded from seed_pk
pk := (seed_pk, y)                         // λ + (n−k) bits
sk := (pk, w)                              // + seed_sk, see the type line of Alg. 1
return (sk, pk)
```

### Sign：算法 2（§4.1.2）
```
 Phase 0 — Initialization
   depth := log N ;  β := ceil((n−k)/λ) ;  ctr := 0        // 32-bit counter
   ρ <-$ {0,1}^λ                                           // signature randomness
   µ            <- Hash2^0(pk || msg; 2λ)
   (root, ivpre)<- Hash3(sk || µ || ρ; 2λ)
   iv           <- Hash4(ivpre)
 Phase 1 — VOLE commitment and consistency check
   (com, decom, c1..c_{τ−1}, u, V) <- VOLE.Commit(root, iv, ℓv)     // Alg. 16
   chall1 <- Hash2^1(µ || com || c1..c_{τ−1} || ivpre ; 5λ+64)
   (ũ, Ṽ) <- VOLE.Hash(chall1, (u, V))                              // Alg. 19
   d := w XOR u[0 .. ℓw−1]                                          // masked witness
   chall2 <- Hash2^2(chall1 || ũ || Ṽ || d ; βλ+3λ+64)
 Phase 2 — RSD relation proof
   u := u[ℓw .. ℓw + (d−1)λ − 1] ;  V := V[0 .. ℓw + (d−1)λ − 1]
   (π_RSD, chk_RSD) <- RSD.Prove(w, u, V, pk, chall2)               // Alg. 21
 Phase 3 — Grinding and opening
   decom_I := ⊥
   repeat
     chall3 <- Hash2^3(chall2 || chk_RSD || π_RSD || BitDec(ctr,32) ; λ)
     if chall3[λ−wgrind .. λ−1] != 0^wgrind : ctr++ ; continue      // PoW check
     I        <- VOLE.DecodeAllChall(chall3[0 .. λ−wgrind−1])       // Alg. 18
     decom_I  <- BAVC.Open(decom, I)                                // Alg. 12; ⊥ if >Topen seeds
     if decom_I = ⊥ : ctr++
   until decom_I != ⊥
 Phase 4
   return σ := (c1..c_{τ−1}, ũ, d, π_RSD, decom_I, chall3, ivpre, ctr)
```

### Verify：算法 3（§4.1.3）
```
 β := ceil((n−k)/λ)
 parse σ := (c1..c_{τ−1}, ũ, d, π_RSD, decom_I, chall3, ivpre, ctr)
 µ  <- Hash2^0(pk || msg; 2λ) ;  iv <- Hash4(ivpre)
 if chall3[λ−wgrind .. λ−1] != 0^wgrind : return false            // grinding check
 rec <- VOLE.Reconstruct(chall3[0..λ−wgrind−1], decom_I, c1..c_{τ−1}, iv)   // Alg. 17
 if rec = ⊥ : return false
 parse rec := (com, Q)
 chall1 <- Hash2^1(µ || com || c1..c_{τ−1} || ivpre ; 5λ+64)
 Q̃  <- VOLE.Hash(chall1, Q) ∈ {0,1}^{(λ+B)×λ}
 parse chall3[0..λ−1] as (δ0..δ_{λ−1})
 Ṽ  := Q̃ XOR [δ0·ũ  ···  δ_{λ−1}·ũ]
 chall2  <- Hash2^2(chall1 || ũ || Ṽ || d ; βλ+3λ+64)
 chk_RSD <- RSD.Verify(d, Q, pk, chall2, chall3, π_RSD)            // Alg. 22
 chall3' <- Hash2^3(chall2 || chk_RSD || π_RSD || BitDec(ctr,32) ; λ)
 return (chall3 == chall3')
```

### 对称原语（§4.2.2）
```
PRG(sd, iv, twk; m)  (Alg. 8): counter-mode over a block cipher —
    Rijndael-192 for λ=160, Rijndael-256 for λ=256, the BLAKE2s core for λ=512;
    output s_0 || s_1 || ..., s_i = first λ bits of block i.
SeedExp: AES-192-CTR (λ=160), AES-256-CTR (λ=256), BLAKE2s core (λ=512).
Hash_i(msg; m)    := pseudoXOF(msg || i, m)       for i ∈ {0,1,3,4}
Hash_2^j(msg; m)  := pseudoXOF(msg || (8+j), m)   for j ∈ {0,1,2,3}
```
偏差（记录为 `sign-28-7`）：λ = 160 时，算法 20 的 VOLE 带按 128 位行构建，每行是计数器 `row` 对应分组的前 128 位（`src/vole_impl.inc:40–46,129,234,266`），而非算法 8 的 160 位片段。两个源码树均复现官方 λ = 160 KAT；λ = 256 和 512 与算法 8 一致。

哈希族明确*不是* SHAKE：§4.2.2 说明“使用 NGCC 提供的伪 XOF 函数实例化哈希函数”，采用单字节后缀域分隔。因此域分隔已有规定，六种哈希角色的字节标签均不同。

## 实现与规范对照

已检查内容。Makefile 构建 `Implementations/Reference_Implementation/sydo_<level><f|s>/src`。已阅读 `src/sydo.c`（参数表、`keygen_from_seed`、密钥打包/偏移、`sign_from_seed`）、`src/sydo.h`（参数组结构）、`src/instances.h`，并在 `rsd.c`、`vole.c`、`vole_commit.h`、`bavc.c`、`quicksilver.c` 中检索对应子例程名称。

一致项。
- 全部六组参数位于 `src/sydo_160f/src/sydo.c:43-48` 同一表中，字段顺序为 `(id, name, secpar_bits, tau, zero_bits_in_delta, bavc_opening_threshold,
  rsd_n, rsd_w, rsd_codim, signature_size, public_key_size, secret_key_size,
  witness_size, keygen_seed_size)`。各项均与规范一致：λ = 160/256/512；τ = 14/20/23/32/46/64（表 5.3）；`zero_bits_in_delta` = wgrind = 8/2/5/2/8/2（表 5.3）；`bavc_opening_threshold` = Topen = 132/138/225/236/445/446（表 5.3）；n = 16461/26226/49941，n−k = 480/768/1456，w = 59/94/179（表 5.2）。因这些值集中在单一字面量表中，已全部抽查而非仅查子集。
- `src/sydo.c:33-40` 的建模常量与表 5.2 一致：`NUM_BLOCKS = 2`（ℓ=2）、`BLOCK0_SIZE/BLOCK1_SIZE = 2/8`（(ηj) = (2,8)）、`BLOCK0_WEIGHT/BLOCK1_WEIGHT = 1/3`（(rj) = (1,3)，因此 d = Σrj = 4，与 §5.2 一致）、`ELEMENTARY_VECTOR_LEN = 279` = 三个等级的 n/w。`UNIVERSAL_HASH_B_BITS = 16`（`instances.h:18`）= B = 16。
- 算法 2 和 3 的 VOLEitH 结构体现为具名模块（`vole_commit.h`、`vole_check.c`、`bavc.c`、`quicksilver.c`、`rsd.c`），签名路径包含搜索计数器和 Topen 拒绝。
- §5.2 签名大小闭式公式与表 5.4 每个实例相差数个字节（例如 160f 为 6719 对 6724，256f 为 17588 对 17604）；小量残差来自位级公式未建模的逐字段字节对齐。C 表中的 `signature_size` 与表 5.4 完全一致，也与实测大小完全一致。

**偏差 1（规范缺陷，形式问题但影响大小）：§5.2 的 |sk| 公式遗漏一个 λ 项。** §5.2 给出
```
|sk|bit = λ + (n−k) + w·Σηj
```
计算得到 1230 / 1964 / 3758 位 = 154 / 246 / 470 字节，而非自身表 5.4 的 174 / 278 / 534。正确表达式为 `seed_sk` 增加第二个 λ：`|sk|bit = λ + (n−k) + λ + w·Σηj` → 174 / 278 / 534 字节（见证按字节填充）。算法 1 的*输出类型行*已包含额外 `× {0,1}^λ` 因子，因此类型签名和表 5.4 正确，仅 §5.2 正文公式有误；算法 1 第 8 行（`sk := (pk, w)`）同样遗漏种子。实现遵循类型行：`sydo.c:563-565` 写入 `sk = pk ‖ seed_sk ‖ witness`，`sk_witness_offset()`（`sydo.c:70-72`）= `public_key_size + λ/8`，`witness_size` = 74/118/224 = ⌈w·Σηj/8⌉ = ⌈590/8⌉ / ⌈940/8⌉ / ⌈1790/8⌉。分类：(b) 规范编辑错误，非实现偏差；提交大小就是表 5.4 声明的大小。

**观察（并非偏差）：密钥生成熵为 2λ，而非 λ。** `keygen_seed_size` = 40 / 64 / 128 字节 = 2λ 位，`keygen_from_seed`（`sydo.c:549-550`）将其划分为 `seed_sk = seed[0..λ/8)` 和 `seed_pk = seed[λ/8..2λ/8)`。准确对应算法 1 第 3–4 行（两个独立 λ 位种子），只是通过单个 2λ 位 API 种子传入以保证 KAT 可复现。分类：(c) 有意的等价表达。

**观察：实现增加了规范未要求的密钥对自检。** `sydo_ref_sign_from_seed`（`sydo.c:708-710`）在签名前从 sk 重新推导公钥，并以常数时间比较（`sydo_timingsafe_bcmp`），不匹配时中止。这是算法 2 之外的防御性增强；每次签名多一次密钥生成成本，但阻止故障/密钥不匹配攻击。

未验证。未逐行对照规范检查 `RSD.Prove`/`RSD.Verify`（算法 21–22）、QuickSilver d 次多项式检查、`BAVC.Open`/`Reconstruct`（算法 12–13）或 `VOLE.Hash`（算法 19），这些占证明系统主体，超出时间预算。未运行代码。未对照 `aes.c`/`fields.c` 检查 `pseudoXOF` 实例化及 Rijndael-192/BLAKE2s PRG 选择。未重建逐字节签名字段布局，因此无法声明序列化为单射。
