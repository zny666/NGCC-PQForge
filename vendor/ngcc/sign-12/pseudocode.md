# sign-12 Galas：算法概要

[English](pseudocode-en.md)

Galas 是 VOLE-in-the-Head（VOLEitH）签名：经 Fiat–Shamir 编译的 QuickSilver 零知识知识证明，证明知道 F_{2^λ} 上 *Gala* 带密钥单向函数的某个原像。安全性依赖 (i) 单对、次数为 3 的 Gala 关系的单向性，(ii) 所继承 BAVC/VOLE/QuickSilver 机制的可靠性，(iii) 将 NGCC `pseudohash`/`pseudoXOF` 接口视为域分离的随机预言机/PRG。转录布局遵循 FAEST。签名为*确定性*（规范 §7.2），没有随机化变体。

规范：`sign-12-spec.pdf`（51 页），§3.1（概览）、§5（Gala OWF 与约束）、§6（BAVC/VOLE/QuickSilver）、§7（KeyGen/Sign/Verify）、§8.1（参数）。

## 参数

派生量：m = λ/2、d_QS = 3、ℓ = 5λ/2、B = 16 位、ℓ̂ = ℓ + 3λ + B、n_iv = 160 位、k_tree = ⌊(λ−w_grind)/τ⌋+1、τ₁ = (λ−w_grind) mod τ、τ₀ = τ−τ₁、L = τ₁·2^{k_tree} + τ₀·2^{k_tree−1}（§8.1.1–8.1.2，表 9）。

| 参数 | 160S | 160F | 256S | 256F | 384S | 384F | 512S | 512F | 含义 |
|---|---|---|---|---|---|---|---|---|---|
| λ | 160 | 160 | 256 | 256 | 384 | 384 | 512 | 512 | 域 F_{2^λ} / 安全参数 |
| τ | 14 | 20 | 21 | 35 | 32 | 48 | 42 | 64 | VOLE/BAVC 重复次数 |
| w_grind | 7 | 8 | 7 | 12 | 6 | 6 | 8 | 6 | Δ 中强制为零的位数 |
| T_open | 132 | 144 | 218 | 232 | 336 | 332 | 456 | 445 | 公开 BAVC 种子上限 |
| k_tree | 11 | 8 | 12 | 7 | 12 | 8 | 13 | 8 | BAVC 索引深度 |
| L | 27648 | 4096 | 79872 | 4416 | 118784 | 11520 | 172032 | 15616 | BAVC 叶总数 |
| ℓ = 5λ/2 | 400 | 400 | 640 | 640 | 960 | 960 | 1280 | 1280 | 见证位数 |
| d_QS | 3 | 3 | 3 | 3 | 3 | 3 | 3 | 3 | QuickSilver 次数界 |
| 声称的安全性 | 128(80) | 128(80) | 256(128) | 256(128) | 384(192) | 384(192) | 512(256) | 512(256) | 位，经典（量子），表 6 |

大小（字节）：规范（表 9 / 表 7）与已构建参考库的对比：

| 实例 | pk 规范 | pk 实现 | sk 规范 | sk 实现 | 签名规范 | 签名实现 | 一致 |
|---|---|---|---|---|---|---|---|
| Galas-160S | 40 | 40 | **20** | **40** | 4812 | 4812 | sk **不匹配** |
| Galas-160F | 40 | 40 | **20** | **40** | 5964 | 5964 | sk **不匹配** |
| Galas-256S | 64 | 64 | **32** | **64** | 12114 | 12114 | sk **不匹配** |
| Galas-256F | 64 | 64 | **32** | **64** | 15950 | 15950 | sk **不匹配** |
| Galas-384S | 96 | 96 | **48** | **96** | 27784 | 27784 | sk **不匹配** |
| Galas-384F | 96 | 96 | **48** | **96** | 33384 | 33384 | sk **不匹配** |
| Galas-512S | 128 | 128 | **64** | **128** | 49516 | 49516 | sk **不匹配** |
| Galas-512F | 128 | 128 | **64** | **128** | 59416 | 59416 | sk **不匹配** |

规范自身的大小公式（§3.1.3）`|σ| = (τ−1)ℓ̂ + (λ+B) + ℓ + (d_QS−1)λ + (2τ+T_open)λ + λ + n_iv + 32` 位，精确复现每个 `sig spec`（签名规范）条目（已检查 160S：38496 位 = 4812 B）。

## 伪代码

### Gala OWF（规范算法 1）与有效性谓词（算法 2）
```
GalaEval(k, x):                       # c0,c1,c2 ∈ F and F2-linear M0..M2, L0..L3
  a0 ← M0(x ⊕ k ⊕ c0); a1 ← M1(k ⊕ c1); a2 ← M2(k ⊕ c2)
  b0 ← S(a0); b1 ← S(a1); b2 ← S(a2)              # S(a) = a^{-1} = a^{2^λ−2}
  z  ← L0(b0) ⊕ L1(b1) ⊕ L2(b2)
  return y ← S(z) ⊕ L3(k)

Good(k, x): k[0]=k[1]=1  AND  a0,a1,a2 ≠ 0  AND  z ≠ 0
```
常量/映射*公开且按参数集固定*，通过 SHAKE256 程序离线生成（§5.1.1）；KeyGen/Sign/Verify 从不采样它们。

### KeyGen（规范算法 19，§7.1）
```
repeat
  k ←$ F ;  set the first two serialized bits of k to 1
  x ←$ F
  good ← Good(k, x)
until good = 1
y  ← GalaEval(k, x)
pk ← x ‖ y          # 2λ bits (Table 7)
sk ← k              # λ bits  (Table 7)
return (pk, sk)
```

### Sign（规范算法 20、21，§7.2）：确定性
```
BuildWitness(pk, sk):                  # Alg. 20
  a_i as in GalaEval; σ_i ← InvNormWitness(a_i)   # m-bit subfield-compressed
  return w = (k, σ0, σ1, σ2) ∈ {0,1}^ℓ            # inverse witness, §5.2

Sign(pk, sk, M):                       # Alg. 21
  w  ← BuildWitness(pk, sk)
  µ  ← H_msg(pk, M)                              # 2λ bits
  (K_root, iv_pre) ← H_seed(k, µ)                # λ + n_iv bits
  iv ← H_iv(iv_pre)
  (h, c, u, V, st_BAVC) ← VOLE.Commit(K_root, iv)
  chall_1 ← H_FS1(µ, h, c, iv)                   # 5λ + 64 bits
  d  ← w ⊕ u[0..ℓ)
  (π_VOLE, T_VOLE) ← VOLEHash.Prove(chall_1, u, V)
  chall_2 ← H_FS2(chall_1, π_VOLE, T_VOLE, d)    # 3λ + 64 bits
  (π_QS, χ_QS) ← QS.Prove(chall_2, w, u, V, pk);  abort ⊥ on failure
  for ctr = 0 .. 2^32 − 1:                        # grinding
     Δ ← H_FS3(chall_2, χ_QS, π_QS, ctr)          # λ bits
     I_Δ ← DecodeOpenChallenge(Δ)                 # Alg. 18; ⊥ if any of the
     if I_Δ = ⊥: continue                         #   top w_grind bits is set
     π_BAVC ← BAVC.Open(st_BAVC, I_Δ)
     if π_BAVC ≠ ⊥: return c ‖ π_VOLE ‖ d ‖ π_QS ‖ π_BAVC ‖ Δ ‖ iv_pre ‖ ctr
  return ⊥
```

### Verify（规范算法 22，§7.3）
```
Parse pk = x ‖ y; parse σ into the 8 fields of Table 8 (reject on wrong length)
I_Δ ← DecodeOpenChallenge(Δ);           if ⊥ → 0
iv ← H_iv(iv_pre);  µ ← H_msg(pk, M)
(h, Q) ← VOLE.Reconstruct(iv, I_Δ, π_BAVC, c)     # Q = V ⊕ Δ·u; ⊥ → 0
chall_1 ← H_FS1(µ, h, c, iv)
T_VOLE  ← VOLEHash.Verify(chall_1, π_VOLE, Q, Δ)
chall_2 ← H_FS2(chall_1, π_VOLE, T_VOLE, d)
χ_QS    ← QS.Verify(chall_2, pk, d, Q, Δ, π_QS);  if ⊥ → 0
return [ H_FS3(chall_2, χ_QS, π_QS, ctr) = Δ ]
```

### 哈希层（规范 §4.2，表 5、6）
```
H_D(input, n):  X ← concat(absorbed fields, little-endian)
                B_j ← pseudohash(r_λ, X ‖ sep_D ‖ uint32_le(j)),  j = 0,1,2,…
                return first n bits of B_0‖B_1‖B_2‖…
sep: H_com=0x01, H_seed=0x03, H_iv=0x04, H_msg=0x08, H_FS1=0x09,
     H_FS2=0x0a, H_FS3=0x0b        # no ASCII label or instance name absorbed
raw pseudohash block r_λ: 512 (λ=160,256), 768 (λ=384), 1024 (λ=512) bits
PRG/XOF frame: seed ‖ iv ‖ u32le(tweak) ‖ u32le(counter)   (§4.2.4)
```

## 实现与规范对照

检查范围：`src/Galas-160S/ngcc/SIG_AlgorithmInstance.c`（`sig_keygen`、`sig_sign`、`sig_verify`、序列化偏移、H1–H3 挑战包装）、`src/Galas-160S/galas/instances.c`（参数集）、`galas/owf.c`、`galas/galas_params_160.h`（公开常量）。八个实例目录除 `INSTANCE.txt` 外逐字节相同；参数集通过 `-DGALAS_INSTANCE=` 选择（见 `sign-12/Makefile`）。

一致项：
- `galas/instances.c:31-54` 中全部 32 个元组值（λ、τ、w_grind、T_open）及八个 `sig_bytes` 均精确符合表 9；对 160S/256F/512F 抽查 `w_grind`、`T_open`、`τ`。`k_tree`/`τ0`/`τ1`/`L` 通过 `K_OF`/`TAU0_OF`/`TAU1_OF`/`L_OF` 宏（`instances.c:6-13`）采用与 §8.1.2 相同的公式计算。`ℓ = 5λ/2`、`ℓ̂ = ℓ + 3λ + B`、`B = 16`、`|π_QS| = 2λ`、`n_iv = 160` 均由 `witness_bits`/`ell_hat_bits`/ `vole_check_bytes`/`qs_proof_bytes` 复现（`SIG_AlgorithmInstance.c:113-141`）。
- 签名字段顺序及长度（`sig_off_*`，第 143-152 行）符合表 8，包括定长零填充的 BAVC 打开信息。
- 转录逐步符合算法 21：µ（第 289 行）、从 H3(k, µ) 得到 (K_root, iv_pre)（第 296 行）、iv = H4(iv_pre)（第 297 行）、VOLE.Commit（310）、chall_1（313）、d = w ⊕ u（335）、VOLEHash 进入 H2 上下文（338）、chall_2（340）、QS.Prove（345）、带 DecodeOpenChallenge + BAVC.Open 的研磨循环（362-367）。存储的计数器 `ctr − 1`（第 375 行）对应成功尝试，因为 `for` 的递增在循环体后运行。
- 签名不抽取随机性，符合 §7.2 要求。

差异：

1. **(a) 真实偏离：KeyGen 忽略 API DRNG（已知问题；全部 8 个实例 KAT 不匹配，见 `security_findings.md`）。** 规范明确 KeyGen 的随机性入口：算法 19 第 2–3 行读取 `k ←$ F; set the first two serialized bits of k to 1` 及 `x ←$ F`，§9.3（“Gala 关系困难性”）再次要求*“随机有效公钥 (x, y) 由 k ←$ F、x ←$ F 生成，并对 Good(k, x) 拒绝采样”*。§1.1 的安全声明以公钥“由算法 19 生成”为条件。实现却在 `sig_keygen` 内构造**私有** DRNG 上下文：`src/Galas-160S/ngcc/SIG_AlgorithmInstance.c:69-73`
   ```c
   DRNG_ctx drng;
   uint8_t default_seed[32] = {0};
   const uint8_t* sd = (g_kat_seed && g_kat_seed_len) ? g_kat_seed : default_seed;
   unsigned long long sd_len = (g_kat_seed && g_kat_seed_len) ? g_kat_seed_len : sizeof(default_seed);
   init_random_number(&drng, sd, sd_len);
   ```
其中 `g_kat_seed` 仅由非 API 辅助函数 `galas_set_kat_seed()` 设置（`SIG_AlgorithmInstance.c:50-54`，声明于 `SIG_AlgorithmInstance.h:45`），而该函数仅由候选自身的 `ngcc/kat_gen.c` 调用。`k`、`x` 随后从此本地 `drng` 抽取（第 81-82 行），从不使用 NGCC API 初始化的 ICCS `drng_algorithm`。通过官方 API 的后果：**每个种子均产生相同密钥对**（默认 32 个零字节），故无法复现提交 KAT，公钥在记录 0 就已不同。签名本身确定且正确：在目录树外验证，从 `drng_algorithm` 提供 `k, x` 可逐字节复现 `KAT_SIG_Galas-160S.txt` 记录 0-2，因此*仅 RNG 接线发生偏离*。
2. **(a) 真实偏离：私钥长度。** 规范表 7 具有规范性：`sk` 仅有一个字段 `k`，长 `λ bits`；§8.1.3 称“sk = k 有 λ 位”（表 9 的 `pk/sk (B)` 列为 40/20、64/32、96/48、128/64）。实现存储 `sk = x ‖ k`，长 `2λ` 位（`SIG_AlgorithmInstance.c:39-44` 及 `:93-96`；`instances.c:31-54` 中 `sk_bytes` 设置为 `2*lambda/8`，注释为“私钥遵循 FAEST 参考约定 x‖k”）。因此八个实例实测 `sk` 均为规定大小的两倍。这自洽且功能上无害（`sig_sign` 从 `sk` 重算 `y`，`SIG_AlgorithmInstance.c:277-283`），但交付密钥大小不符合规范自己的规范性序列化表。
3. **(b) 规范歧义，次要。** 规范算法 21 接收 `(pk, sk, M)`；NGCC API `sig_sign` 仅接收 `sk`，实现从 `sk = x‖k` 重构 `pk = x ‖ GalaEval(k, x)`。在偏离 2 下等价，且 NGCC API 形式使之不可避免。

未验证：未对照 §6.1–6.5 检查 `bavc.c`、`vole.c`、`qs_*.c`、`universal_hashing.c` 内部（仅检查调用点及输出长度）；未将 `galas_params_*.h` 的附录 B 常量表与机器可读文件的 SHA-256 哈希比较。
