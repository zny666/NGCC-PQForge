# kex-06 MAMBA-NIKE：算法概要

[English](<pseudocode-en.md>)

在 `Rq = Zq[X]/(X^n+1)`、`q = 2^13` 上的 NewHope 风格环密钥交换，其中 RLWE 误差不通过采样获得，而是*由公开抖动量化产生*：每个传输的环元素均为量化标签，其“正规形”重构携带有界、与输入无关的误差。困难性假设为 Z 上的带量化环学习（RLWQ-Z）。两个接近的环乘积通过 NewHope 的 D4 协调转成原始密钥，再由 SHAKE256 将原始串绑定到转录。尽管名称为 NIKE，分发公钥后协议仍需**一条在线消息**（`kex_get_passes_num()` 返回 1），且完全不使用发起方自身的长期密钥（参见下述发现）。

规范：`kex-06-spec.pdf`（34 页），§2.2（算法 1-3）、§3.1-3.2（表 3-4）、§8.2-8.9（实现规则）、附录 A.3（量化器及 D4）、附录 C（正确性）。英文规范。

## 参数

| 参数 | -128 | -192 | -256 | -384 | -512 | 含义 |
|---|---|---|---|---|---|---|
| `n` | 1024 | 1024 | 1024 | 2048 | 2048 | 环次数 |
| `q` | 2^13 | 2^13 | 2^13 | 2^13 | 2^13 | 二的幂模数（§1.1.2） |
| `t_pk` | 9 | 10 | 10 | 11 | 11 | 公钥压缩宽度 |
| `t_u` | 10 | 10 | 10 | 11 | 11 | 响应压缩宽度 |
| `t_v` | 6 | 6 | 6 | 6 | 6 | 本地协调宽度（不发送） |
| `Delta_pk = q/2^t_pk` | 16 | 8 | 8 | 4 | 4 | 量化步长 |
| `Delta_u` | 8 | 8 | 8 | 4 | 4 | |
| `Delta_v` | 128 | 128 | 128 | 128 | 128 | |
| `eta_s, eta_r` | 2,2 | 3,3 | 7,7 | 2,2 | 5,5 | 中心二项分布 |
| `kappa = n/4` | 256 | 256 | 256 | 512 | 512 | D4 块数 = 原始密钥位数 |
| 辅助字节数 `n/4` | 256 | 256 | 256 | 512 | 512 | 4 two-bit values per byte |
| `r_D` | 2 | 2 | 2 | 2 | 2 | D4 半径；`T_D4 = floor(3q/4)-2 = 6142` |
| 声称的目标 | 128 | 192 | 256 | 384 | 512 | 位，经典安全性 |
| MATZOV 经典安全性 | 272.1 | 279.3 | 294.3 | 538.6 | 590.2 | 表 3 |
| MATZOV 量子安全性 | 251.1 | 258.4 | 273.9 | 512.5 | 512.5 | 表 3 |
| 密钥拒绝概率 | 2^-42.4 | 2^-40.7 | 2^-40.0 | 2^-39.7 | 2^-37.8 | 表 3 |

长度（字节）：规范表 4 与构建出的参考库（`OBSERVED/kex-06.txt`）对比：

| 实例 | 规范 pk | 实现 pk | 规范 sk | 实现 sk | 规范 M1 | 实现消息 | 规范 ss | 实现 ss | 实现 sta/stb | 一致 |
|---|---|---|---|---|---|---|---|---|---|---|
| MAMBA-NIKE-128 | 1184 | 1184 | 3232 | 3232 | 1568 | 1568 | 32 | 32 | 32 / 0 | 是 |
| MAMBA-NIKE-192 | 1312 | 1312 | 3360 | 3360 | 1568 | 1568 | 32 | 32 | 32 / 0 | 是 |
| MAMBA-NIKE-256 | 1312 | 1312 | 3360 | 3360 | 1568 | 1568 | 32 | 32 | 32 / 0 | 是 |
| MAMBA-NIKE-384 | 2848 | 2848 | 6944 | 6944 | 3360 | 3360 | 48 | 48 | 48 / 0 | 是 |
| MAMBA-NIKE-512 | 2848 | 2848 | 6944 | 6944 | 3360 | 3360 | 64 | 64 | 64 / 0 | 是 |

十个长度公式均精确复现：`|pk| = 32 + n*t_pk/8`、`|sk| = 2n + |pk|`、`|M1| = 32 + n*t_u/8 + n/4`。

## 量化函数（创新组件）

对每个量化组件 `x in {pk, u, v}`：`p_x = 2^{t_x}`、`Delta_x = q/p_x`、`g_x = log2(q) - t_x`。从相关种子派生公开抖动 `d`，其系数在 `{0, ..., Delta_x - 1}` 上均匀分布。

```
# split label (what is transmitted), spec §8.7 / §2.1
Q_{Lambda_x, d}(a)[i] = ( ( a[i] + d[i] + 2^{g_x - 1} ) >> g_x ) & (2^{t_x} - 1)

# compensated normal form (what all arithmetic uses), spec §8.7
ahat[i] = ( ( b[i] << g_x ) - d[i] ) & (q - 1)
```

抖动的作用在于使 `e = ahat - a` 成为有界误差，其分布 `chi_{q,p}` **独立于隐藏值 `a`**（附录 A.3.1，定理 A.1），从而 `(a, bhat)` 为普通 RLWE 类型正规形样本 `bhat = a*s + e`，整个安全论证归约到标准格问题。这让压缩成为“一等原语”而非后处理：传输对象是 `t_x` 位标签，从不传输 13 位系数，但代数行为如同 RLWE。由于 `q`、`p_x` 均为二的幂，两个方向只需移位、加法和掩码，无模约减，也无依赖数据的分支。

抖动派生（规范 §8.5）：对 `domain || seed` 使用 SHAKE-128，按 16 位小端字读取系数，并以 `Delta_x - 1` 掩码。域字节：`d_pk`（来自 `rho`）使用 `0xA0`，`d_u` 使用 `0xB0`，`d_v` 使用 `0xB1`（后二者均来自 `mu`）。

## 伪代码（轮次结构）

`kex_get_passes_num() = 1`。按 NGCC 术语，A 为发起方（发送唯一消息），B 为响应方；规范自身也规定*响应方*持有长期密钥，*发起方*发送 `M1`。

### Init_A / Init_B：规范算法 1 `KeyGen()`

双方执行相同密钥生成；实际仅使用 B 的密钥。

```
Init_X():
 1  rho <- {0,1}^256                                 # public seed
 2  (a, d_pk) <- GenPublic(rho)                      # a via SHAKE128(rho), d_pk via 0xA0||rho
 3  s <- B_eta_s^n                                   # ChaCha20-expanded CBD
 4  b <- Q_{Lambda_pk, d_pk}( a*s )                  # split label in R_{p_pk}
 5  pk <- Pack_{t_pk}(b) || rho                      # 32 + n*t_pk/8 bytes
 6  sk <- serialize(s) || pk                         # 2n + |pk| bytes
 7  st <- empty                                      # sta/stb both length 0 here
```

### pass1（A -> B）：规范算法 2 `Pass1(pk_B)`

```
Pass1(sk_A, pk_B):                                   # NOTE: sk_A is NOT used
 1  (b, rho) <- parse(pk_B)
 2  (a, d_pk) <- GenPublic(rho)
 3  bhat <- (b << g_pk) - d_pk    (mod q)            # normal form of B's pk
 4  mu <- {0,1}^256
 5  r <- B_eta_r^n                                   # ephemeral secret
 6  (d_u, d_v) <- GenDither(mu)
 7  u <- Q_{Lambda_u, d_u}( a*r )                    # transmitted label
 8  v <- Q_{Lambda_v, d_v}( bhat*r ) ;  vhat <- (v << g_v) - d_v  (mod q)
 9  h <- HelpRec(vhat, rand)                         # kappa blocks, 2 bits x 4 per block
10  nu_A <- Rec(vhat, h)                             # kappa = n/4 raw bits
11  M1 <- mu || Pack_{t_u}(u) || Pack2(h)            # 32 + n*t_u/8 + n/4 bytes
12  K_A <- KDF(nu_A, pk_B, M1)
13  state_A <- K_A                                   # cached; sta = SS_BYTES
```

第 1 轮消息内容：`M1 = (mu, u, h)`，即 32 字节在线抖动种子、按 `t_u` 位打包的响应标签，以及打包 D4 辅助值。第 1 轮后状态：A 持有已完成的共享秘密（`sta = |ss|` 字节）；B 无状态（`stb = 0`）。

### 第 2、3 轮

不使用。`kex_generate_pass2_msg_b` 和 `kex_generate_pass3_msg_a` 是兼容桩函数，将输出清零并返回 0，不产生消息（规范 §8.1）。

### DeriveSS_A

```
DeriveSS_A(state_A): return state_A          # the cached K_A, no recomputation
```

### DeriveSS_B：规范算法 3 `Derive(sk_B, pk_B, M1)`

```
 1  (mu, u, h) <- parse(M1)
 2  (d_u, d_v) <- GenDither(mu)               # d_v is regenerated but unused
 3  uhat <- (u << g_u) - d_u   (mod q)
 4  w <- uhat * s_B
 5  nu_B <- Rec(w, h)
 6  K_B <- KDF(nu_B, pk_B, M1)
```

正确性：所有 `kappa` 个块必须满足 `vhat - w = e_pk*r - e_u*s + e_v` 的 `|| blk_j(vhat - w) ||_1 < T_D4 = floor(3q/4) - 2 = 6142`（规范 §8.9、附录 C）。

### KDF

`K = SHAKE256( "MAMBA-NIKE-KDF20" || nu || pk_B || M1 , |ss| )`，其中 `|nu| = n/32` 字节，`|ss|` 见表 4。

### D4 协调（规范 §8.9、附录 A.3.2）

块 `j` 为 `(x_j, x_{j+kappa}, x_{j+2kappa}, x_{j+3kappa})`，其中 `kappa = n/4`；`HelpRec` 每块输出四个 2 位值，用每块一个 ChaCha20 派生位随机化；`Rec` 每块恢复一个原始位。

## 实现与规范对照

已检查：`kex-06/src/MAMBA-NIKE-128/{params.h, nike.c, poly.c, error_correction.c, toom.c, KEX_AlgorithmInstance.c}`，以及全部五个实例的 `params.h`。五个实例目录仅在 `params.h` 上不同（通过检查参数块验证）。

一致项：

- **五组参数均精确符合表 3**：`PARAM_N`、`PARAM_Q`、`PARAM_T_PK`、`PARAM_T_U`、`PARAM_T_V`、`PARAM_K`（= eta）分别为 `1024/8192/9/10/6/2`、`1024/../10/10/6/3`、`1024/../10/10/6/7`、`2048/../11/11/6/2`、`2048/../11/11/6/5`。`params.h` 还含 `#error` 防护，断言 `q = 2^LOG2Q` 及 `t_x = LOG2Q - h_x`。
- **所有字节长度均符合表 4 和 OBSERVED 值**（上表），`params.h` 以 `#if NIKE_SENDABYTES != 1184` 形式的检查作硬断言。
- **量化/补偿**（`nike.c:146-163`）与 §8.7 规则逐字符一致，包括 `2^{g-1}` 舍入项及最终掩码。
- **抖动生成**（`nike.c:108-144`）使用 SHAKE-128 和不同域字节 `0xA0 / 0xB0 / 0xB1`，每个系数以 `Delta_x - 1` 掩码，符合 §8.5。
- **协议流程**：`nike_keygen` = 算法 1，`nike_sharedb` = 算法 2，`nike_shareda` = 算法 3，逐步一致，包括算法 2 第 7-10 行的 `quantize v -> dequantize v -> HelpRec -> Rec`（量化 v、反量化 v、生成辅助值、协调）顺序。
- **KDF**（`nike.c:165-186`）对 16 字节字面量 `"MAMBA-NIKE-KDF20"`、`nu`、接收公钥及完整 `M1` 使用 `SHAKE256`，符合 §8.5 和算法 2/3。
- **算术**：`poly_convolution()` 使用 `int64_t` 上的 Toom-Cook-4，随后执行负循环折叠 `r[i] = prod[i] - prod[i+n]` 和 `q-1` 掩码，完全符合 §8.8。`poly_ntt()` / `poly_invntt()` 不执行操作，`poly_pointwise()` 是完整卷积的别名，符合 §8.8。
- **D4**：`error_correction.c` 的 `helprec`/`rec` 为 NewHope 例程，使用二的幂快捷计算 `t = x >> LOG2Q` 和 `t = x >> (LOG2Q+2)`；块索引 `(i, i+n/4, i+2n/4, i+3n/4)` 和 `kappa = n/4` 符合 §8.9，每块消耗一个 ChaCha20 位。已将 `f`、`g` 和 `LDDecode` 与公开 NewHope 参考实现核对：比较方向（`helprec` 的 `k = (2q-1-k) >> 31`，`LDDecode` 的 `t -= 8q; t >>= 31`）未变，因此没有比较反向或 min/max 混淆。所有移位输入可证明非负（`helprec` 中 `x in [0, 8q)`，`rec` 中 `tmp in [7q, 24q]`），因此算术移位快捷计算正确。
- **常数时间**：在 `poly_getnoise`、`poly_quantize`、`poly_dequantize`、`poly_pack_bits`、`poly_convolution`、`helprec` 和 `rec` 中未见依赖秘密的分支或索引；`helprec` 按 §8.10 要求使用 NewHope 掩码选择，而非分支。

差异：

- **(a) 实际偏离：§8.5 对 `a` 展开的描述与代码不符。** §8.5 写“将 `a` 系数按 16 位小端字读取，并以掩码对 q 取模”。`poly_uniform()`（`poly.c:42-100`）却在 `q == 8192` 时通过累加器，将 SHAKE-128 流解包为**连续 13 位比特流**（`acc |= buf[pos] << bits; while (bits >= 13) coeff = acc & 0x1FFF`）。同一种子会生成完全不同的多项式 `a`。五个提交配置均使用 `q = 8192`，所以始终执行 13 位路径。严格遵循 §8.5 的实现会生成不同公钥，所有 KAT 均失败。（16 位字加掩码的描述*确实*适用于抖动，即同一句话的后半部分；这更像是在引入 13 位打包器后未更新规范。）**这是本候选最值得提出的发现。**
- **(a) 声明/名称不一致：从不使用发起方长期密钥，因此这不是 NIKE。** `kex_generate_pass1_msg_a()`（`KEX_AlgorithmInstance.c:233-262`）接收 `ska`，却仅将 `pkb` 传给 `nike_sharedb(ss, m1, pkb)`；`ska` 仅用于长度及规范编码检查。`nike_sharedb` 采样*新鲜临时* `r`，共享秘密为 `KDF(nu, pk_B, M1)`，只依赖 B 的静态密钥和 A 的临时密钥。后果：(i) 这是未经认证的单轮临时-静态交换（实质上向 B 作 IND-CPA KEM 封装），而非非交互密钥交换；(ii) 任何人均可向 B 生成有效 `M1`，完全没有对 A 的隐式认证；(iii) `kex_init_a` 的密钥对是无用负担（每个实例 1184-3232 字节）。规范与代码一致（§2.2“一轮在线交互足够”、§8.1、附录 B.4 排除主动/CCA 声明），因此这是**命名和产品定位问题，而非代码错误**；但“非交互密钥交换”的标题并不描述提交原语，仅读标题的审查者会得出错误结论。
- **(b) 规范空白：未规定 `HelpRec` 的随机性来源。** §8.9 仅写“每块一个 ChaCha20 派生随机位”。代码（`nike.c:261`）调用 `helprec(&c, &v, noiseseed, 3)`，使用**与临时秘密 `r` 采样相同的 32 字节种子**，仅通过 ChaCha20 nonce 分离（`poly_getnoise` 用 `n[0]=nonce`，`helprec` 用 `n[7]=nonce`，因此种子 0 和 3 不碰撞）。这是继承自 NewHope 的做法，本身不是攻破，但规范任何位置均未说明将临时秘密种子复用于公开辅助值随机性，应明确补充；另选新鲜种子的实现会无法通过 KAT。
- **(b) 规范表格疑似错误：表 3 的量子列。** MAMBA-NIKE-384 和 MAMBA-NIKE-512 均报告 `MATZOV-Q = 512.5`，但经典列不同（538.6 与 590.2）。不同参数组（eta = 2 与 5）的量子估计精确到一位小数仍*完全相同*，更像复制粘贴而非真实估计器输出。此外，两个 n=2048 配置均声称比 n=1024 配置的 251-274 更高的量子安全性（512.5），尽管 `MAMBA-NIKE-384` 的目标为 384；这一行至少容易引起混淆。
- **(b) 过时注释。** `error_correction.c` 写“仅协调前 NIKE_RECGROUPS 组”，但 `NIKE_RECGROUPS == PARAM_N/4 == group`，因此使用*全部*块（符合 §8.9）。无害，但注释暗示不存在的截断，会误导审查者认为部分状态未使用。
- **(b) `poly_dither` 缓冲区算术**（`nike.c:124`）在 `pos > SHAKE128_RATE - 2` 时补充数据；`SHAKE128_RATE = 168` 时恰好正确（最后读取 `pos = 166,167`），没有越界，但边界只差一位就会读过缓冲区。记录于此，并非缺陷。
- **未验证：** 未重跑估计器，未验证表 3 的密钥拒绝概率（规范自身注明 `compute_rejection.py` 在 1e-13 处截断），除阅读外未验证 Toom-Cook-4 实现正确性，也未验证优化/AVX2 路径，只比较了文件（仅构建 Reference 树）：每个等级与 Reference 树仅在 `Makefile`、`README.txt`、ChaCha20 后端（`crypto_stream_chacha20.c`、`chacha.S`）及 `poly.c`/`poly.h`/`nike.c` 上不同，四个协议乘法改为调用 AVX2 学校式 `poly_mul_small`，而非 `poly_pointwise`。五个实例均通过构建中的候选 KAT（`kex-06/security_findings.md`）。
