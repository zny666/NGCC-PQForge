# kex-07 NEV-AKE 算法概述

[English](<pseudocode-en.md>)

这是 CK+ 模型下的两轮认证密钥交换，通过 ROM/QROM 通用构造 **GC-AKE**，由一个 OW-CPA PKE 和一个 OW-CPA KEM 构建；二者均以 `Rq = Zq[x]/(x^n+1)` 上的 NEV 族实例化（判定 NTRU + sspRLWE）。各方持有长期 NTRU 密钥 `h = g/f`，其中 `f = f' + v^{-1}`，以及长期随机串 `s`；每个会话另生成临时 NTRU KEM 密钥对。认证来自两个静态密钥加密密文 `c_j`（发给响应方）和 `c_i`（发给发起方）；前向保密来自临时 KEM。FO 变换被*分解*：只使用去随机化（`rho = G(m)`）和重加密检查，并通过 `H_init`/`H_resp` 实现隐式拒绝。其特色是随机向量编码 `Pt2noise`/`Noise2Pt`，将一个消息位编码到 `k = 4` 个系数中。

规范：`kex-07-spec.pdf`（110 页），§3 + 图 5 + 算法 1-4（GC-AKE），§4.1（Pt2noise/Noise2Pt，引理 3），§4.2（NEV-PKE-OW、NEV-KEM-OW、注 7），§5 + 表 2（参数），§6（实现细节），§8（证明）。规范为英文。

## 参数

规范表 2 给出**六组**参数（C1/C2/C3“紧凑型”和 R1/R2/R3“推荐型”），另有压缩变体 C1*/C2*/C3*，其“使用相同参数”，仅将 `T_{1/3}` 换为 `chi_r = T*_{1/3}`（舍入）。提交构建了**九个**实例：上述六个及三个压缩实例（目录后缀 `-c`、标签后缀 `_C`）。全部采用 `k = 4` 和 `v = 1 - x^{n/4}`。

| 规范参数组 | 实现标签 | `n` | `q` | `chi_f` | `chi_g` | `chi_r` | `chi_e` | 压缩 | 解密失败概率 | 目标 |
|---|---|---|---|---|---|---|---|---|---|---|
| NEV-AKE-C1 | `NEV_AKE_512_769` | 512 | 769 | B1 | B2 | T_1/3 | B2 | 否 | 2^-160 | >=128 C / >=80 Q |
| NEV-AKE-C1* | `NEV_AKE_512_769_C` | 512 | 769 | B1 | B2 | T*_1/3 | B2 | 是 | 2^-160 | >=128 |
| NEV-AKE-R1 | `NEV_AKE_512_1409` | 512 | 1409 | B3 | B3 | B3 | B3 | 否 | 2^-133 | >=128 |
| NEV-AKE-C2 | `NEV_AKE_1024_769` | 1024 | 769 | B1 | T_1/8 | T_1/3 | B2 | 否 | 2^-162 | >=256 |
| NEV-AKE-C2* | `NEV_AKE_1024_769_C` | 1024 | 769 | B1 | T_1/8 | T*_1/3 | B2 | 是 | 2^-162 | >=256 |
| NEV-AKE-R2 | `NEV_AKE_1024_1409` | 1024 | 1409 | B2 | B2 | B2 | B2 | 否 | 2^-158 | >=256 |
| NEV-AKE-C3 | `NEV_AKE_2048_769` | 2048 | 769 | T_1/8 | T_1/8 | T_1/3 | B1 | 否 | 2^-163 | >=512 |
| NEV-AKE-C3* | `NEV_AKE_2048_769_C` | 2048 | 769 | T_1/8 | T_1/8 | T*_1/3 | B1 | 是 | 2^-163 | >=512 |
| NEV-AKE-R3 | `NEV_AKE_2048_1409` | 2048 | 1409 | T_1/3 | T_1/3 | T_1/3 | B2 | 否 | 2^-147 | >=512 |

Core-SVP / MATZOV† 估计（表 2）：分别列出 NTRU-primal（经典、量子）和 RLWE MATZOV†：C1 (132,116)/129、R1 (135,119)/134、C2 (266,234)/268、R2 (284,250)/261、C3 (546,480)/521、R3 (583,513)/526。规范**推荐 R1/R2/R3**，指出 C*/C 变体依赖舍入假设和启发式独立性，并称未压缩形式是“更适合标准化的选择”。

会话密钥/种子长度：`n` = 512 / 1024 / 2048 时，`SEED_BYTES` = 16 / 32 / 64，与明文空间 `{0,1}^{n/k}` = 128 / 256 / 512 位相符。

长度（字节）：将规范公式计算值与已构建参考库（`OBSERVED/kex-07.txt`）比较。这里 `P` = `POLY_BYTES`（打包后的 `Rq` 元素），`S` = `SEED_BYTES`：

| 实例 | `P` | pk = `P` | sk = `2P+S` | `M1`/`M2` | sta = `3P+S` 或 `2P+S+ct` | stb = `S` | ss = `S` | 实现 pk/sk/消息/sta/stb/ss | 一致 |
|---|---|---|---|---|---|---|---|---|---|
| `NEV_AKE_512_769` | 615 | 615 | 1246 | 1230 | 1861 | 16 | 16 | 615/1246/1230/1861/16/16 | 是 |
| `NEV_AKE_512_769_C` | 615 | 615 | 1246 | 1127 | 1758 | 16 | 16 | 615/1246/1127/1758/16/16 | 是 |
| `NEV_AKE_512_1409` | 672 | 672 | 1360 | 1344 | 2032 | 16 | 16 | 672/1360/1344/2032/16/16 | 是 |
| `NEV_AKE_1024_769` | 1229 | 1229 | 2490 | 2458 | 3719 | 32 | 32 | 1229/2490/2458/3719/32/32 | 是 |
| `NEV_AKE_1024_769_C` | 1229 | 1229 | 2490 | 2253 | 3514 | 32 | 32 | 1229/2490/2253/3514/32/32 | 是 |
| `NEV_AKE_1024_1409` | 1344 | 1344 | 2720 | 2688 | 4064 | 32 | 32 | 1344/2720/2688/4064/32/32 | 是 |
| `NEV_AKE_2048_769` | 2458 | 2458 | 4980 | 4916 | 7438 | 64 | 64 | 2458/4980/4916/7438/64/64 | 是 |
| `NEV_AKE_2048_769_C` | 2458 | 2458 | 4980 | 4506 | 7028 | 64 | 64 | 2458/4980/4506/7028/64/64 | 是 |
| `NEV_AKE_2048_1409` | 2688 | 2688 | 5440 | 5376 | 8128 | 64 | 64 | 2688/5440/5376/8128/64/64 | 是 |

九个实例全部精确一致。压缩变体将 PKE 密文长度 `P` 替换为 `n` 字节（`R769 -> R256`），按 §5 所述减少 16.7% 的密文长度。

## 伪代码（轮次结构）

`kex_get_passes_num() = 2`（与 OBSERVED 的 `passes=2` 相符）。A = 发起方 `P_i`，B = 响应方 `P_j`。

### Init_A / Init_B：规范算法 1 `GC-AKE.KeyGen`

```
Init_X():
 1  (f', g) <- chi_f x chi_g, resampling until f = f' + v^{-1} and g are invertible
 2  pk <- h = g/f  in Rq                       # P bytes
 3  s  <- {0,1}^{8*S}                          # long-term reject string
 4  sk <- (f, pk, s)                           # P + P + S bytes
 5  st <- 0                                    # sta = 3P+S zeroed, stb = S zeroed
```

### pass1（A -> B）：`M = (c_j, pk~)`，规范算法 2 `GC-AKE.Init`

```
Pass1(sk_A, pk_B):
 1  m_j  <- {0,1}^{8*S}                        # note: sk_A is unused here (per spec)
 2  rho  <- G(m_j)                             # G = KDF(0x01 || m_j)
 3  c_j  <- PKE-OW.Enc(pk_B, m_j ; rho)        # derandomised
 4  (pk~, sk~) <- KEM-OW.KeyGen()              # ephemeral NTRU key pair
 5  M    <- c_j || pk~
 6  st_A <- (pk~, sk~, m_j, c_j)               # sta = 3P + S bytes
```

消息内容：`M1 = c_j || pk~`（`PKE_OW_CT_BYTES + POLY_BYTES`）。pass1 后状态：A 持有临时密钥对、`m_j` 和 `c_j`；B 尚未持有状态。

### pass2（B -> A）：`M' = (c_i, c~)`，规范算法 3 `GC-AKE.Der_resp`

```
Pass2(sk_B, pk_A, M):
 1  (c_j, pk~) <- parse(M)
 2  m_i  <- {0,1}^{8*S}
 3  c_i  <- PKE-OW.Enc(pk_A, m_i ; G(m_i))
 4  (K~, c~) <- KEM-OW.Encap(pk~)
 5  m_j' <- PKE-OW.Dec(sk_B, c_j)
 6  M'   <- c_i || c~
 7  fail <- [ c_j != PKE-OW.Enc(pk_B, m_j' ; G(m_j')) ]      # re-encryption check
 8  K_good <- H     (m_i, m_j', K~, i, j, M, M')
 9  K_bad  <- H_resp(s_B, m_i, c_j, K~, i, j, M, M')
10  K_B    <- cmov(K_good, K_bad, fail)                      # implicit rejection
11  st_B <- K_B                                              # stb = S bytes
```

消息内容：`M2 = c_i || c~`。pass2 后状态：B 持有已完成的会话密钥。

### DeriveSS_A：规范算法 4 `GC-AKE.Der_init`

```
DeriveSS_A(sk_A, st_A, M'):
 1  (pk~, sk~, m_j, c_j) <- st_A ;  M <- c_j || pk~
 2  m_i' <- PKE-OW.Dec(sk_A, c_i)
 3  K~'  <- KEM-OW.Decap(sk~, c~)                 # never outputs bottom
 4  fail <- [ c_i != PKE-OW.Enc(pk_A, m_i' ; G(m_i')) ]
 5  K_good <- H     (m_i', m_j, K~', i, j, M, M')
 6  K_bad  <- H_init(s_A, c_i, m_j, K~', i, j, M, M')
 7  return cmov(K_good, K_bad, fail)
```

### DeriveSS_B

```
DeriveSS_B(st_B): return st_B          # the key computed during pass2
```

### NEV-PKE-OW / NEV-KEM-OW：规范 §4.2

```
KeyGen : f' <- chi_f ; g <- chi_g ; f = f' + v^{-1} ; require f, g invertible
         pk = h = g/f ;  sk = f
Enc(h, M; rho) : r <- chi_r ; m <- Pt2noise(M, eta) ; c = h*r + m
Dec(f, c)      : u = f*c ;  M' = Noise2Pt(u)
Encap(h)       : r <- chi_r ; m <- B_eta ; c = h*r + m ; K = Ext(v_bar * m mod 2)
Decap(f, c)    : u = f*c ; K = Noise2Pt(u)          # identical to Dec
```

压缩变体（规范注 7）：`pk = h^{-1}`、`sk = g`、`c' = round( h^{-1} m * 256/769 ) in R_256`、`Dec: u = g * decompress(c')`。舍入误差代替 `r`，因此 `chi_r` 变为 `T*_{1/3}`。

### 向量编码/解码：规范 §4.1（创新组件）

`v = 1 - x^{n/k}`，`v^{-1} = ((q+1)/2)(1 + x^{n/k} + ... + x^{(k-1)n/k})`。

```
Pt2noise(M, eta):  sample s_0..s_{2k*eta-2} <- {0,1}^{n/k}
                   s_{2k*eta-1} <- M XOR (XOR_i s_i)       # secret-sharing of M
                   m_{i*n/k + j} <- sum_t ( s_{2i*eta+t, j} - s_{2i*eta+eta+t, j} )
Noise2Pt(w):       w~_i <- (w_i - (q+1)/2) mod+- q
                   t_j  <- sum_{i = j mod n/k} |w~_i|
                   M_j  <- 1 if t_j < k*(q-1)/4 else 0
```

每个消息位分散到 `k = 4` 个系数，其奇偶性异或得到该消息位，因此解码只要求四个绝对值的*和*小于 `k(q-1)/4`（引理 3），条件比逐系数解码宽松得多。

## 实现与规范对照

已检查：`kex-07/src/NEV_AKE_512_769/{params.h, ake.c/h, owpke.c, owkem.c, pack.c, poly.c, verify.c, kat_test/KEX_AlgorithmInstance.c}`。`ake.c`、`params.h` 和 `kat_test/KEX_AlgorithmInstance.c` 在**全部九个实例目录中逐字节相同**（以 `diff` 验证）；构建通过 `-DPARAMS=N` 和 `-DUSE_ICCS` 选择参数组。

一致项：

- **九组参数均符合表 2。** `params.h` 以 `ETA_*` 编码分布，其中 `9 = T_{1/3}`、`8 = T_{1/8}`（依文件内注释）。C1 `(1,2,9,2)`、R1 `(3,3,3,3)`、C2 `(1,8,9,2)`、R2 `(2,2,2,2)`、C3 `(8,8,9,1)`、R3 `(9,9,9,2)` 与表 2 的 `(chi_f, chi_g, chi_r, chi_e)` 完全对应。只有三个 `-c` 目录的 `COMPRESS` 为 1，即 C1*/C2*/C3* 行。
- **全部 54 个字节长度（9 个实例 x 6 个量）均符合**长度公式和 OBSERVED 值（上表），包括压缩变体的 `PKE_OW_CT_BYTES = n`。
- **GC-AKE 流程**：`ake_init` = 算法 2、`ake_der_response` = 算法 3、`ake_der_init` = 算法 4，逐步一致，哈希参数顺序完全遵循图 5 和算法 3/4（`H(m_i, m_j, K~, i, j, M, M')`、`H_resp(s_j, m_i, c_j, K~, ...)`、`H_init(s_i, c_i, m_j, K~', ...)`）。`ake_init` 正确忽略 `ski`，`ake_der_init` 正确忽略 `pkj`，符合算法输入。
- **隐式拒绝为常数时间。** 始终计算 `K_good` 和 `K_bad`，并通过 `cmov` 选择（`verify()` 恰返回 0/1，`cmov` 为标准掩码移动），所以没有依赖重加密结果的分支或时间通道。四个哈希使用不同的 1 字节域分离符 `0x01..0x04`（比仅将它们建模为独立随机预言机的规范更明确）。
- **NEV-PKE-OW**（`owpke.c`、`COMPRESS==0`）：密钥生成以 `f = f' + v^{-1}` 计算 `h = g * f^{-1}`（`poly_add_vinv` 在四个位置 `0, NTT_DIM/4, NTT_DIM/2, 3*NTT_DIM/4` 加上 `(q+1)/2`，即置换 NTT 布局中的 `v^{-1}`），保存 `sk = f`；加密计算 `h*r + Pt2noise(m)`；解密计算 `f*c` 后执行 `Noise2Pt`。完全符合 §4.2。
- **压缩变体**（`COMPRESS==1`）：密钥生成保存 `pk = f/g = h^{-1}` 和 `sk = g`；加密计算 `h^{-1} * Pt2noise(m)`，**不加 `r`**，随后执行 `poly_compress`；解密乘以 `g`。这正是注 7 的 `c' = round(h^{-1} m * 256/769)`，由舍入误差吸收 `r`。
- **`poly_compress`** 为 `((a*341 + 469) >> 10) & 0xff`。已检查全部 769 个输入：它精确等于 `floor(a*256/769 + 1/2) mod 256`；特殊常数 469（而非直观的 512）是正确的定点调校，不是错误。`poly_decompress` 为 `round(a*769/256)`。
- **`Noise2Pt` 块索引。** `poly_tomsg` 在 `NTT_DIM` 大小的块内按偏移 `+NTT_DIM/4, +NTT_DIM/2, +3*NTT_DIM/4` 分组，而非 §4.1 字面规定的 `+n/4, +n/2, +3n/4`。已推导 §6.1 的部分 NTT 布局（`a(x) = sum_l x^l a_l(x^{n/NTT_DIM})`，子多项式 `l` 在偏移 `NTT_DIM*l` 处连续存储）：该置换下，规范的组 `{j, j+n/4, j+n/2, j+3n/4}` 恰映射到实现的偏移。**这不是错误**，但正确性依赖置换存储，而规范从未给出存储顺序，重新实现时容易出错。

差异：

- **(a) 实际缺陷：参与方身份 `i` 和 `j` 被硬编码为全零。** `kat_test/KEX_AlgorithmInstance.c:105-106` 和 `:165-166` 声明 `unsigned char idi[SEED_BYTES] = {0}; unsigned char idj[SEED_BYTES] = {0};`，并将其传给 `ake_der_response` / `ake_der_init`。九个实例全部如此。GC-AKE（图 5、算法 3 第 8 行、算法 4 第 5 行）的会话密钥为 `H(m_i, m_j, K~, i, j, M, M')`：身份是显式输入，§8 的 CK+ 证明依赖身份将密钥绑定到预期对端。二者均为零时：(i) 密钥**完全没有身份绑定**，缺少模型要求的未知密钥共享/身份错绑保护；(ii) `i == j`，两个身份槽位也对称，不能区分发起方和响应方角色。NGCC KEX API 不携带身份串，但封装层在 `kex_generate_pass2_msg_b` 中*确实*收到 `pka`，在 `kex_derive_ss_a` 中收到 `pkb`，本可将公钥绑定为身份（常见替代方法），却未这样做。密钥仍绑定到 `M` 和 `M'`，其中含 `pk_i` 和 `pk_j` 下的密文，因此不是即时密钥恢复攻击；但它删除了算法声明的输入，令安全论证的身份部分失效。**这是本候选最值得提出的发现。**
- **(a) `Noise2Pt` 中心常数和阈值存在差一错误。** §4.1 定义 `w~_i = (w_i - (q+1)/2) mod+- q` 和 `M_j = 1 iff t_j < k(q-1)/4`。`flipabs()`（`pack.c:355-363`）计算 `|w_i - floor(q/2)|`，即以 `(q-1)/2` 为中心（`q = 769` 时为 384，`q = 1409` 时为 704），而非 `(q+1)/2`；`poly_tomsg` 按 `t - q < 0` 判定，即阈值为 `q`，而非 `k(q-1)/4 = q-1`。两个常数分别比规范大/小一。代数上，实现的 `|w~|` 等于规范在 `w+1` 处的值，因此判定区域在 `q` 个单位中平移一个单位。解密失败概率为 `2^-133` 至 `2^-163`，解码余量达数百，因此对正确性和安全性的影响可忽略；但确实存在常数不一致，使严格遵循规范的独立实现对（极其罕见的）边界输入得出不同结果。应统一规范和代码。
- **(b) 提交提供九个实例，而规范表格列出六个。** 三个 `-c` 实例为 C1*/C2*/C3*；§5 和注 7 明确指出其依赖基于舍入的（sspRLWR）假设及 Kyber 式系数独立性启发式。规范自身称它们“面向能够接受上述弱点的人”，同时指出“未压缩版本更适合标准化”。将其与推荐 R 组并列作为正式实例提交，与规范自身建议不一致，且表 2 未分别给出它们的安全性或失败概率。
- **(b) 压缩变体的 KEM 密文未压缩。** `COMPRESS == 1` 时，`PKE_OW_CT_BYTES = n`，但 `KEM_OW_CT_BYTES = POLY_BYTES`。注 7 称压缩“性质也适用于 NEV 族其他方案”，读者可能预期 `c~` 也缩短，实际并未如此；`M1` 节省 8.4%，而非 16.7%。这不违背任何显式声明，但规范的 16.7% 仅指密文本身，可能被误读为协议带宽降幅。
- **(b) `kex_generate_pass3_msg_a` 返回 -1**，而非无害的“无此轮”值；由于 `kex_get_passes_num() = 2`，此处无影响，但与 kex-06 未使用轮次桩函数返回 0 的约定不同。属于表面差异，记录供跨候选一致性检查。
- **未验证：** §8 的 CK+ 证明、表 2 的解密失败概率、core-SVP/MATZOV† 估计、上述布局论证之外的 NTT/部分 NTT 算术、`ow_pke_keypair` 的可逆性拒绝循环（时间随重试次数变化，是标准且可接受的 NTRU 行为，因为重试次数只依赖新鲜随机性），以及 AVX2 路径。九个实例均通过构建中的候选 KAT（`kex-07/security_findings.md`）。
