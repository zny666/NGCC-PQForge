# kem-36 TRIKE：算法概述

[English](pseudocode-en.md)

TRIKE（“三重准循环码 KEM”）是在 `R = F2[x]/(x^r - 1)` 上的基于编码 IND-CCA2 KEM。安全性依赖准循环伴随式译码（QCSD）及新的比值准循环码字寻找（RQCCF）假设：稀疏秘密 `(h0,h1,h2)` 隐藏在两次*环除法*后，使公钥可缩小为一个环元素。先构建 IND-CPA PKE，再通过带隐式拒绝的 Fujisaki–Okamoto 变换得到 KEM。译码使用 BIKE 风格的位翻转译码器，并在密钥生成时进行弱密钥拒绝测试。

规范：`kem-36-spec.pdf`（35 页），第 1.4 节（算法 1–8），参数见第 1.5 节（表 1–3）。

## 参数

| 参数 | TRIKE-2 | TRIKE-5 | TRIKE-7 | TRIKE-9 | 含义 |
|---|---|---|---|---|---|
| r | 15581 | 35363 | 69691 | 114043 | 块长（素数，2 是模 r 的本原元） |
| w | 105 | 165 | 249 | 333 | 秘密总重量；d = w/3 为奇数 |
| d = w/3 | 35 | 55 | 83 | 111 | 每块秘密重量（`PARAM_D`） |
| t | 263 | 429 | 659 | 877 | 3 个块上的错误总重量 |
| l | 256 | 256 | 512 | 512 | 种子/消息长度，位（`PARAM_M`） |
| c_a | 0.0026330727 | 0.0018298784 | 0.0013203507 | 0.0010658397 | 仿射阈值斜率 |
| c_b | 16.52 | 21.05 | 25.52 | 30.25 | 仿射阈值截距 |
| δ | 4 | 6 | 6 | 7 | 阈值偏移 |
| I_max | 7 | 7 | 7 | 7 | BF 迭代次数（**规范未给出**，见下文） |
| 声称的安全性 | 128 | 256 | 384 | 512 | 经典位数（量子 80/128/192/256） |
| 声明的 DFR | 2^-128 | 2^-256 | 2^-384 | 2^-512 | 规范表 1 |

规范大小公式（§2.2）：`|sk| = 4w + 3⌈r/8⌉ + 2⌈l/8⌉`、`|pk| = ⌈r/8⌉ + ⌈l/8⌉`、`|ct| = 2⌈r/8⌉ + ⌈l/8⌉`。大小（字节），规范表 3 与构建的参考库比较：

| 实例 | pk 规范值 | pk 实现值 | sk 规范值 | sk 实现值 | ct 规范值 | ct 实现值 | ss | 是否一致 |
|---|---|---|---|---|---|---|---|---|
| TRIKE-2 | 1980 | 1980 | 6328 | 6328 | 3928 | 3928 | 32 | 是 |
| TRIKE-5 | 4453 | 4453 | 13988 | 13988 | 8874 | 8874 | 32 | 是 |
| TRIKE-7 | 8776 | 8776 | 27260 | 27260 | 17488 | 17488 | 64 | 是 |
| TRIKE-9 | 14320 | 14320 | 44228 | 44228 | 28576 | 28576 | 64 | 是 |

四组均精确一致。（由于 `uint32_t` 索引数组，`sizeof(secret_key_t)` 向上取整至 4 字节倍数；规范表 3 已反映此点，例如 TRIKE-5 13987 → 13988。）

## 伪代码

哈希函数（规范 §1.4.1）：`H1,H2: M → R_even`、`H3: M → R_odd`、`H4: M × R_odd → E(t)`、`K: M×R×R → M`、`L: E(t) → M`，其中 `K(w) = {(h0,h1,h2) : wt(hi) = w/3}`、`E(t) = {(e0,e1,e2) : Σ wt(ei) = t}`。

### KeyGen（算法 4）
```
1: (h0,h1,h2) <-$ K(w);  sigma <-$ M;  sigma' <-$ M
2: t1,t2,r1 <- H1(sigma), H2(sigma), H3(sigma)
3: t0 <- (h0*r1 + h1) / (t1 + r1)          # ring division in R
   r2 <- (t0*t2 + h2) / (t0 + h0)
4: pk <- (sigma, r2)
   sk <- (sigma, sigma', h0, h1, h2)       # impl also caches h0, t0, r2
5: return (pk, sk)
```

### Encaps（算法 5）
```
1: m <-$ M                                  # l bits
2: (e0,e1,e2) <- H4(m, r2)                  # weight t over the 3 blocks
3: t1,t2,r1 <- H1(sigma), H2(sigma), H3(sigma)
4: u <- e0 + e1*r1 + e2*r2
5: v <- e0 + e1*t1 + e2*t2
6: c <- (u, v, m + L(e0,e1,e2))
7: K <- K(m, c)
8: return (K, c)
```

### Decaps（算法 6）
```
1: (u, v, c2) <- c
2: t1,t2,r1 <- H1(sigma), H2(sigma), H3(sigma)
3: t0 <- (h0*r1+h1)/(t1+r1);  r2 <- (t0*t2+h2)/(t0+h0)
4: s <- (h0 + t0)*u - t0*v                  # over F2 "-" is "+"
5: (e0',e1',e2') <- Decoder(h0,h1,h2, s)
6: m' <- c2 + L(e0',e1',e2')
7: if (e0',e1',e2') == H4(m', r2) then K <- K(m', c)
8: else                                      K <- K(sigma', c)   # implicit rejection
```

### 位翻转译码器（算法 8）
```
e' <- 0;  s' <- s;  w <- wt(s)
for it = 1..I_max:
    T <- threshold(w, wt(s'), it)
    for j in {0,1,2}: for i in 0..r-1:
        if wt(Col_i(hj) * s') >= T then flip bit i of e'_j     # "*" = Schur product
    s' <- h0*e'0 + h1*e'1 + h2*e'2
return e'

threshold(w, w', it):  M <- (d+1)/2;  Tnow <- ca*w' + cb;  Tinit <- ca*w + cb
    T' <- Tinit + d            if it = 1
          (2*Tinit + M)/3 + d  if it = 2
          (Tinit + 2*M)/3 + d  if it = 3
          M + d                if it >= 4
    return max(Tnow, T')       # <-- implementation returns min, see below
```

## 实现与规范的对照

已检查：全部四种构建实例的 `src/TRIKE-*/src/{KEM_AlgorithmInstance.c, sample.c, decoder.c, gf2x.c,
trike_params.h, trike_types.h}`，以及 RNG/哈希接线对应的 `src/*/ICCS/{drng.c,auxfunc.c}`。

**一致之处。** 从全部四种实例的 `trike_params.h` 读取上表每个参数，均精确符合规范表 1–2，包括定点编码 `COA/1e10`、`COB/1e2`。密钥生成从官方 `drng_algorithm` 抽取三个独立值（`seed`、`sigma2`、`sigma`）（`KEM_AlgorithmInstance.c:178-180`）；秘密 `(h0,h1,h2)` 从 `seed` 派生，*不是*从公开 `sigma` 派生，因此公开 `sigma` 不泄露密钥。FO 重加密检查、基于 `sigma'` 的隐式拒绝分支、`E(t)` 采样器（从 `3r` 中抽 t 个不同位置，再分配到各块，`sample.c:230-255`），以及实现 `R_even`/`R_odd` 的奇偶性强制（`sample.c:204-213`，还将末字节未使用高位清零，使编码规范），均遵循规范。`gf2x.c` 乘法采用掩码/无分支实现，`gf2x_mod` 掩蔽高位。

**(a) 实际偏差：译码器阈值在规范要求 `max` 的位置使用 `min`。** `decoder.c:44-48`：
```c
uint32_t fs = (uint32_t)ceil(COA_FP * unsat + COB_FP);
uint32_t mask = -(fs < t);
return (t & ~mask) | (fs & mask);     /* fs < t  ->  returns fs */
```
这里返回 `min(Tnow, T')`，但算法 8 的 `threshold()`（规范第 9 页，第 13 行）规定 `return max(Tnow, T')`。其影响不只是表面差异：`T'` 本应是*下限*，在伴随式缩小时将阈值保持在 `M + δ`（TRIKE-2 约为 22）；采用 `min` 后，下限从不生效，阈值降向 `c_b`（16.52 → 17）。首轮 `unsat == wt(s)`，因此实现返回 `ceil(Tp)`，规范返回 `ceil(Tp) + δ`，相差固定 δ（4…7）。IND-CCA2 主张所依赖的规范表 1 DFR（2^-128 … 2^-512），是按文档规则推导的（“译码器使用两者中较大的值作为阈值”，§1.4.4），因此随附译码器不是已分析的那个。KAT 通过只说明向量由同一代码生成。

**(a) 实际偏差：未达到常数时间主张。** 规范 §2.3 称“参考实现……设计为常数时间”，译码器采用“定点算术，确保可预测运行时间和对计时侧信道攻击的抵抗”。实际情况：
- `decoder.c:22-44` 从依赖秘密的伴随式重量，以双精度浮点（`double`、`ceil()`）计算阈值。除侧信道主张外，这还带来跨平台复现风险（x87 额外精度、FMA 融合、`-ffast-math`）。
- `sample.c:22-144` 的 `weak_key_test` 全面使用分支，以 `calloc` 分配内存（未检查返回值），`sample.c:189-194` 根据秘密支撑集，以*依赖数据*的次数重试密钥生成。
- `KEM_AlgorithmInstance.c:131-134` 的 `compare_vec` 用 `memcmp` 对秘密派生数据实现 FO 重加密比较，提前退出，并非常数时间。

**(a) 解封装内存泄漏。** `KEM_AlgorithmInstance.c:306` 用 `aligned_alloc` 分配 `h0`，但第 367–377 行的释放列表漏掉 `free(h0)`（其他缓冲区均释放）。每次 `kem_dec` 泄漏 `PADDED_R_SIZE_BYTES`（TRIKE-2 为 2 KiB，TRIKE-9 为 16 KiB）。该文件任何位置都未检查 `aligned_alloc`/`calloc` 返回值；`sample.c:233` 和 `decoder.c:89,119` 则在分配失败时静默返回，这会留下全零错误向量或未译码伴随式，而非报告错误。

**(b) 规范歧义：弱密钥拒绝未记载。** `sample.c` 拒绝秘密块距离谱超过 `PARAM_S` / `PARAM_SS` 的密钥（TRIKE-2/5/7/9 分别为 46/83、105/172、235/405、433/737）。规范宣传弱密钥拒绝（§1.1、附录 A），但任何参数表都没有这两个阈值或谱统计量，因此无法按规范核对该规则。

**(b) 规范歧义：从未给出 `I_max`。** 算法 8 将 `I_max` 作为输入，§2.3 称“固定迭代次数”，但没有表列出它；实现为全部四种实例硬编码 `BIT_FLIP_ITER 7`。

**(b) 规范内部不一致。** §1.4.3 文字写 `pk = (σ, σ′, r2)`，而算法 4 第 4 行写 `pk ← (σ, r2)`；大小公式 `⌈r/8⌉ + ⌈l/8⌉` 和实现均符合算法 4（公开 σ′ 会破坏隐式拒绝）。算法 7 第 6 行测试 `H4(m, r2)`，本应使用 `m′`。算法 8 第 19 行设置 `s′ = h0e0′+h1e1′+h2e2′`，没有加上输入伴随式；实现计算残差 `s′ = s + Σ hj ej′`（`decoder.c:87`），这是唯一能译码的形式，规范该行是笔误。

**(c) 有意采用的等价实现。** `H1,H2,H3` 实例化为从以 σ 播种的同一 DRNG 流连续读取三次，而非三个独立函数（`sample.c:216-227`）；`L` 在补零、ZMM 对齐的错误缓冲区上求值，而非 `3⌈r/8⌉` 个打包字节（`KEM_AlgorithmInstance.c:262`）；封装和解封装一致，因此行为不变。私钥存储 `h0`、`t0`、`r2` 和支撑集列表，符合 §2.2 所述时间/空间权衡。

**未验证。** 未重新推导表 1 的 DFR 主张和附录 A 的弱密钥分析；上述 `min`/`max` 发现说明随附译码器不同于已分析版本，但量化由此造成的 DFR 不在范围内。对 `gf2x_inv`（用于两次环除法）只阅读了结构（Itoh–Tsujii 风格，`INV_MAX_ITER 14`），未针对 r 验证。
