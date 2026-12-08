# sign-19 Phoenix：算法概要

[English](pseudocode-en.md)

SPHINCS+/SLH-DSA 框架中的无状态哈希签名（安全性仅依赖底层哈希的 PRF/ITSR/SM-TCR/SM-DSPR 性质）。Phoenix 保留标准 XMSS + 超树认证层，但用 **GWOTS+C** 替代 WOTS+（采用混合位宽数字配置的 Winternitz，并通过计数器搜索找到*校验和偏移窗口* `[L,U]`），用 **TFORS** 替代 FORS（转置 FORS，通过 Octopus 算法剪除 Merkle 重叠，得到*可变长度*的少次签名）。

规范：`sign-19-spec.pdf`（51 页），§2.3（哈希/PRF 接口）、§3（GWOTS+C，算法 1–3）、§4（TFORS/Octopus）、§5（XMSS/超树，算法 14–16）、§6（Phoenix，算法 17–19）、§8（参数，表 3–4）。

## 参数

使用规范 §8.1 的记号；数值来自规范表 4（SM3 参数组；表 3 说明 `SHAKE/SM3` 共用 GWOTS+C 配置）。两个哈希后端使用相同参数数值，因此一张表覆盖全部 20 个实例。

| 参数 | 128s | 128f | 192s | 192f | 256s | 256f | 384s | 384f | 512s | 512f | 含义 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| n | 16 | 16 | 24 | 24 | 32 | 32 | 48 | 48 | 64 | 64 | 哈希/种子长度（字节） |
| h | 70 | 68 | 63 | 68 | 66 | 64 | 66 | 68 | 64 | 68 | 超树总高度 |
| d | 10 | 17 | 9 | 17 | 11 | 16 | 11 | 17 | 8 | 17 | 超树层数（h' = h/d） |
| a (t = 2^a) | 9 | 7 | 12 | 8 | 12 | 8 | 12 | 11 | 12 | 11 | TFORS 集合大小指数 |
| k | 14 | 19 | 19 | 29 | 24 | 47 | 37 | 39 | 57 | 58 | 选中的 TFORS 集合数 |
| k' | 16 | 32 | 32 | 32 | 32 | 64 | 64 | 64 | 64 | 64 | 可用 TFORS 集合数 |
| m（消息链） | 20 | 37 | 29 | 57 | 38 | 59 | 56 | 75 | 101 | 86 | GWOTS+C，表 3 |
| m + d_off | 21 | 38 | 30 | 58 | 39 | 60 | 57 | 76 | 102 | 87 | 含 1 条偏移链 |
| [L,U] | [870,901] | [189,204] | [1473,1504] | [275,290] | [2077,2108] | [594,609] | [3284,3315] | [1298,1313] | [1661,1692] | [2637,2652] | 校验和窗口 |
| 声称的安全性 | 128 | 128 | 192 | 192 | 256 | 256 | 384 | 384 | 512 | 512 | 位，经典（表 9：量子为一半） |

大小（字节）。规范：`pk = 2n`、`sk = 4n`（§6.1）；签名大小来自表 4（SHAKE 和 SM3 使用同一列）。实现：`OBSERVED/sign-19.txt`。各等级的 `-SHAKE-` 和 `-SM3-` 实例对数值相同，因此每个等级列一行。

| 等级 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| 128s | 32 | 32 | 64 | 64 | 6258 | 6258 | 是 |
| 128f | 32 | 32 | 64 | 64 | 13670 | 13670 | 是 |
| 192s | 48 | 48 | 96 | 96 | 13356 | 13332 | **不一致 (-24)** |
| 192f | 48 | 48 | 96 | 96 | 30766 | 30766 | 是 |
| 256s | 64 | 64 | 128 | 128 | 24618 | 24618 | 是 |
| 256f | 64 | 64 | 128 | 128 | 44906 | 44906 | 是 |
| 384s | 96 | 96 | 192 | 192 | 54726 | 54726 | 是 |
| 384f | 96 | 96 | 192 | 192 | 88442 | 88442 | 是 |
| 512s | 128 | 128 | 256 | 256 | 98476 | 98476 | 是 |
| 512f | 128 | 128 | 256 | 256 | 138454 | 138454 | 是 |

## 伪代码

### KeyGen（规范算法 17，§6.1）
```
SK.seed, SK.prf, PK.seed  <-R  B^n each
addr <- toByte(0,32); addr.setLayerAddress(d-1)
PK.root <- XMSS_node(SK.seed, 0, h', PK.seed, addr)      # root of top XMSS tree
SK <- (SK.seed, SK.prf, PK.seed, PK.root);  PK <- (PK.seed, PK.root)
```

### Sign（规范算法 18，§6.2）
```
opt_rand <- addrnd            # hedged: n random bytes; deterministic: PK.seed
R <- PRF_msg(SK.prf, opt_rand, M)
ctr <- 0
loop:                                          # TFORS length grinding
  (md, idx_tree, idx_leaf) <- H_msg(R, PK.seed, PK.root, M || ctr)
  indices    <- message_to_indices(md, PK.seed)            # via H2 -> I_{k,k'}
  authCount  <- |Octopus_Auth_Indices(indices, h_TFORS)|
  siglen_TF  <- (k + authCount) * n
  if siglen_TF <= TFORS_SIG_MAX: break else ctr <- ctr+1
SIG <- R || toByte(ctr,4) || toByte(siglen_TF,2)
addr.setTreeAddress(idx_tree); addr.setKeyPairAddress(idx_leaf)
(SIG_TFORS, PK_TFORS) <- TFORS_sign(indices, SK.seed, PK.seed, addr)
SIG <- SIG || SIG_TFORS || HT_sign(PK_TFORS, SK.seed, PK.seed, idx_tree, idx_leaf)
```
内部 GWOTS+C 签名（算法 2，§3.3），每个超树层执行一次：搜索 4 字节计数器，直到摘要的混合位宽数字 `a_i` 给出满足 `L <= C(a) <= U` 的校验和 `C(a) = sum_i (2^{s_i}-1-a_i)`；传输 `m` 条消息链，以及在 `d_off` 条链中采用混合进制编码的偏移 `C(a)-L`。

### Verify（规范算法 19，§6.3）
```
parse SIG as (R, ctr, siglen_TF, SIG_TFORS, SIG_HT)
(md, idx_tree, idx_leaf) <- H_msg(R, PK.seed, PK.root, M || ctr)
indices   <- message_to_indices(md, PK.seed)
authCount <- |Octopus_Auth_Indices(indices, h_TFORS)|
if siglen_TF != (k + authCount) * n: return REJECT          # length check
PK_TFORS  <- TFORS_pkFromSig(PK.seed, addr, md, SIG_TFORS)
return HT_verify(PK_TFORS, SIG_HT, PK.seed, idx_tree, idx_leaf, PK.root)
```
`HT_verify`（算法 16）遍历 j = 0..d-1，重新计算 `node <-
XMSS_pkFromSig(idx_leaf, SIG_XMSS[j], node, PK.seed, otsAddr)`，并移位 `idx_leaf <- idx_tree mod 2^{h'}`、`idx_tree <- floor(idx_tree / 2^{h'})`；当且仅当 `node = PK.root` 时接受。

### 哈希 / PRF 接口（规范 §2.3）
```
PRF_msg(SK.prf, opt_rand, M) : B^n x B^n x B* -> B^n
H_msg(R, PK.seed, PK.root, M) : ... -> B^{l_msg},
      l_msg = L_TFORS + ceil((h-h')/8) + ceil(h'/8),  L_TFORS = max(n, ceil(k*a/8))
PRF(K1, K2, addr) : B^n x B^n x B^32 -> B^n
T_l(PK.seed, addr, M_l) : B^n x B^32 x B^{l n} -> B^n      # H = T_2, F = T_1
H2(PK.seed, M) -> I_{k,k'} = { distinct k-tuples over {0..k'-1} }
addr: 32 bytes, eight big-endian 32-bit words, SPHINCS+ layout extended with
      GWOTS_CHAIN / GWOTSPK / HASHTREE / TFORSTREE / GWOTSPRF / TFORSPRF /
      COMPRESS_GWOTS type constants (Appendix A); setTypeAndClear zeroes the
      last 12 bytes.
```
**规范从未给出这七个函数的具体实例化。** §2.3 末尾写道“这些函数的具体实例化取决于参数组，并将与完整 Phoenix 方案一同在第 6 节给出”，但 §6（算法 17–19）没有实例化，§8 也没有。仅 §1.3（“可使用相同的对称原语实例化，如 SHA-256、SHAKE256 等”）、实例名称和 §9.1 构建命令提到原语。因此**规范没有任何文本明确 SHAKE256 的填充/域分隔或 SM3 的工作模式**。

## 实现与规范对照

已检查内容。构建规则 `sign-19/Makefile`（20 个实例，每个一个目录，`-DPARAMS=phoenix-<hash>-<level>`）。对应关系：`sign.c` → 算法 17/18/19，`tfors.c` + `octopus.c` → §4，`gwots.c`/`gwotsx1.c` + `counter.c` → 算法 1–3，`merkle.c` + `utils.c` → 算法 14–16，`address.c` → 附录 A，`hash_shake.c` / `thash_shake_simple.c` 和 `hash_sm3.c` / `thash_sm3_simple.c` → §2.3，`randombytes.c` → `addrnd` 来源。

一致项。抽查 `params/params-phoenix-{sm3,shake}-{128s,192s}.h` 并与规范表 3–4 对照：`SPX_N`、`SPX_FULL_HEIGHT`、`SPX_D`、`SPX_TFORS_A`、`SPX_TFORS_K`、`SPX_TFORS_K_PRIME` 全部一致（128s：16/70/10/9/14/16；192s：24/63/9/12/19/32）。表 3 配置也一致：128s 的 `S = 12x6 + 8x7` 对应 `SPX_GWOTS_W1_LEN 12` 和 `LOGW1 6`，以及 `W2_LEN 8` 和 `LOGW2 7`；`T = 1x5` 对应 `SPX_GWOTS_LEN2 1` / `CHECKSUM_LOGW 5`；窗口 `[870,901]` 由 `GWOTS_SUM_BASE = (12*63+8*127)/2 - 16 = 870` 和 `GWOTS_SUM_RANGE = 31` 精确复现（192s 同样得到 `[1473,1504]`）。`SPX_PK_BYTES =
2*SPX_N`、`SPX_SK_BYTES = 4*SPX_N` 与 §6.1 一致。验证的长度检查（算法 19 第 10–12 行）和签名布局 `R || ctr(4) || len(2) ||
SIG_TFORS || d*(GWOTS || ctr(4)) || h*n` 均已实现。

**偏差 (a)，192s 签名大小。** 规范表 4 给出 Phoenix-192s 为 13,356 字节；`Phoenix-SHAKE-192s` 和 `Phoenix-SM3-192s` 均报告 13,332。采用 `SPX_TFORS_SIG_MAX 5274`（params-phoenix-sm3-192s.h:54）时，`SPX_BYTES = n + 4 + 2 + TFORS_SIG_MAX + d*(GWOTS_BYTES+4) + h*n` 恰好得到 13,332；规范数值多了一个 `n` 字节元素。其他等级均与表 4 逐字节一致，因此这是规范中孤立的过时数值（或 `TFORS_SIG_MAX` 在表格写成后变更）。规范表 5 的“签名大小”列在大多数 SHAKE 行中与表 4 不同（例如 6,252 / 13,668 / 26,624 / 47,464 / 121,961）；这些是可变长度签名的*实测*长度，不是 `CRYPTO_BYTES`，不应视为大小声明。

**偏差 (b)，哈希/PRF 实例化未规定：已知 KAT 问题的背景。** 交叉参考 RESULTS.md（此处未重新调查）：十个 `Phoenix-SM3-*` 实例与提交的 KAT 不匹配；十个 `Phoenix-SHAKE-*` 实例仅在链接官方 ICCS `drng.c` 而非各目录自带 `drng.c` 时复现。规范无法裁定这些问题，因为 §2.3 承诺的实例化章节不存在。代码实际行为：
- SHAKE 后端：`hash_shake.c:38-43` 中 `PRF_msg = SHAKE256(SK.prf || opt_rand ||
  M)`，`:63-68` 中 `H_msg = SHAKE256(R || PK || M)`，提取 `SPX_DGST_BYTES`，并缓存预吸收 `PK.seed` 的状态（`:13-14`、`:34-35`、`:51-52`）。随附 `MODIFICATION_NOTES.md` §3 将其记录为对上游 `Love-MaShiro/phoenix` 仓库的本地优化，并记录为 TFORS 长度字段“在全部 SHAKE 参数头文件的 `SPX_BYTES` 中增加 +2 字节”。
- SM3 后端：`hash_sm3.c:59` 中 `PRF_msg = HMAC-SM3`，`:97` 中 `H_msg` 由 SM3 + `mgf1_sm3` 构建（`thash_sm3_simple.c:41`）。这与 SHAKE 分支的工作模式不同，并非简单替换哈希；规范未认可任一选择。
- H2 密钥集合选择：`h2_generate_indices`（`hash_shake.c:89`、`hash_sm3.c:184`）将 `md[0..n-1] || PK.seed` 扩展为固定 512 字节池，读取为 64 个八字节样本，标记 `k' − k` 个不同的拒绝位置；输出为 `k` 个未标记位置。若池先耗尽，则在写入任何索引前返回 −1（`hash_shake.c:130`、`hash_sm3.c:208`）。`message_to_indices`（`tfors.c:61`）忽略返回值，然后读取本地 `indices1[]`。每个摘要发生该返回的精确概率为：384s 的 2^-27.6、384f 的 2^-35.3、128f 和 192s 的 2^-62.9、256f 的 2^-79.6，其他参数组低于 2^-118（sign-19-7）。
- 随机性：算法 18 的 `addrnd` 来自 `randombytes()`（`sign.c:127,175`），在 `-DSUBMISSION_DRNG` 下调用 `get_random_number(&drng_algorithm, ...)`（`randombytes.c:22`），否则读取 `/dev/urandom`（`randombytes.c:46`）。规范仅区分“对冲”与“确定性（opt_rand = PK.seed）”，未指定生成器。
- `Phoenix-SHAKE-*/drng.c` 文件**不是**官方 ICCS DRNG：它们基于 `shake256()` 定义 `SHAKE256_df` / `SHAKE256_DRNG_Instantiate` / `SHAKE256_DRNG_Generate`（`src/Phoenix-SHAKE-128s/drng.c:65,102,130`），而 `api/drng.c` 基于 SM3（`api/drng.c:44,128`）。由于规范未要求特定 DRNG，这偏离的是 *ICCS API 契约*，而非规范。

未验证。TFORS/Octopus 剪枝内部实现（§4.2–4.3）和附录 A 地址字节布局仅在函数名层面阅读，未逐行对照 `octopus.c` / `address.c`。未重新构建或运行任何实例；上述 `-192s` 大小偏差由参数头文件算术推导，与实测一致。
