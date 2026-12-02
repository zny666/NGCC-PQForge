# 全部候选性能对比

**覆盖全部 119 个候选、619 个参数/后端/接口条目。** 610 项有成功采样，5 项按范围排除，4 项官方受限。

每个耗时单元格为 **均值 / 中位数，单位 ms**，均值放在前。CSV 保留逐操作的均值、中位数、P95、标准差、最大/最小值、样本数及数据来源，耗时单位为 µs。

四个已复测条目使用三批共 90 次测量，其他条目沿用原始基线。固定输入的 Scloud+ 对照单独保留在复测报告中，未混入普通新密钥采样。原始基线文件不变。

环境：Apple M4 Pro/macOS，单线程执行、未硬绑核。参考接口与 native/EVP 的实现和编译配置分别记录；实验参数明确标注，不据参数名称推定安全等级。

[下载完整 CSV](comparison.csv) · [原始全量样本](results/20261202-macos-reference/performance.json) · [追加复测及 CPU 对照](results/20261203-macos-recheck/README.md)

## KEM（219 条目）

| 候选 | 参数 | 后端 / 接口 | 状态 | N | 密钥生成 | 封装 | 解封装 | 来源 / 说明 |
|---|---|---|---|---|---|---|---|---|
| kem-01 Aigis-Enc+ | Aigis-enc1 | Reference_Implementation / reference | pass | 30 | 0.037889 / 0.037396 | 0.0473348 / 0.0460625 | 0.0527291 / 0.05275 | 原始基线 |
| kem-01 Aigis-Enc+ | Aigis-enc2 | Reference_Implementation / reference | pass | 30 | 0.0605654 / 0.060042 | 0.0820431 / 0.082 | 0.0966181 / 0.0973335 | 原始基线 |
| kem-01 Aigis-Enc+ | Aigis-enc3 | Reference_Implementation / reference | pass | 30 | 0.130517 / 0.131813 | 0.176551 / 0.179437 | 0.215206 / 0.216729 | 原始基线 |
| kem-02 Amoeba | Amoeba128 | Reference_Implementation / reference | pass | 30 | 0.0464973 / 0.0466255 | 0.0630707 / 0.063 | 0.0696681 / 0.070146 | 原始基线 |
| kem-02 Amoeba | Amoeba192 | Reference_Implementation / reference | pass | 30 | 0.0689543 / 0.0638545 | 0.0895458 / 0.087625 | 0.0994763 / 0.0965415 | 原始基线 |
| kem-02 Amoeba | Amoeba256 | Reference_Implementation / reference | pass | 30 | 0.0775986 / 0.0767085 | 0.102389 / 0.100688 | 0.113188 / 0.114042 | 原始基线 |
| kem-02 Amoeba | Amoeba384 | Reference_Implementation / reference | pass | 30 | 0.113351 / 0.112687 | 0.151185 / 0.150312 | 0.169068 / 0.16723 | 原始基线 |
| kem-02 Amoeba | Amoeba512 | Reference_Implementation / reference | pass | 30 | 0.149054 / 0.149105 | 0.19895 / 0.198708 | 0.22495 / 0.226042 | 原始基线 |
| kem-03 BAG-Loong | BAG-Loong-128 | Reference_Implementation / reference | pass | 30 | 7.04891 / 6.9435 | 7.19951 / 7.11919 | 13.2736 / 13.2479 | 原始基线 |
| kem-03 BAG-Loong | BAG-Loong-256 | Reference_Implementation / reference | pass | 30 | 23.3892 / 22.9234 | 17.0277 / 16.7661 | 35.3075 / 35.2126 | 原始基线 |
| kem-03 BAG-Loong | BAG-Loong-384 | Reference_Implementation / reference | pass | 30 | 51.7499 / 51.618 | 34.4573 / 34.2267 | 70.4116 / 70.1093 | 原始基线 |
| kem-03 BAG-Loong | BAG-Loong-512 | Reference_Implementation / reference | pass | 30 | 88.673 / 88.7807 | 51.6318 / 51.3629 | 102.902 / 102.553 | 原始基线 |
| kem-04 BAG-Piglet | bag_piglet_128 | Reference_Implementation / reference | pass | 30 | 0.25149 / 0.252229 | 0.602032 / 0.609292 | 2.07792 / 2.06979 | 原始基线 |
| kem-04 BAG-Piglet | bag_piglet_256 | Reference_Implementation / reference | pass | 30 | 1.58777 / 1.56702 | 5.67154 / 5.66298 | 17.6129 / 17.5409 | 原始基线 |
| kem-04 BAG-Piglet | bag_piglet_384 | Reference_Implementation / reference | pass | 30 | 4.35323 / 4.36358 | 13.9078 / 13.8031 | 43.1704 / 42.972 | 原始基线 |
| kem-04 BAG-Piglet | bag_piglet_512 | Reference_Implementation / reference | pass | 30 | 14.2288 / 14.0082 | 33.4935 / 33.1096 | 107.65 / 107.801 | 原始基线 |
| kem-05 BIKE-MLThre | BIKE_v2_128 | Reference_Implementation / reference | pass | 30 | 260.91 / 260.483 | 2.41793 / 2.48594 | 10.2612 / 10.5138 | 原始基线 |
| kem-05 BIKE-MLThre | BIKE_v2_256 | Reference_Implementation / reference | pass | 5 | 3112.14 / 3160.84 | 16.4657 / 16.3433 | 54.7472 / 54.6272 | 原始基线 |
| kem-05 BIKE-MLThre | BIKE_v2_512 | Reference_Implementation / reference | pass | 3 | 42356.3 / 42344.9 | 136.398 / 135.798 | 414.545 / 413.228 | 原始基线 |
| kem-06 BRA | BRA-128 | Reference_Implementation / reference | pass | 30 | 0.419467 / 0.419021 | 0.898301 / 0.898542 | 10.4203 / 10.4405 | 原始基线 |
| kem-06 BRA | BRA-256 | Reference_Implementation / reference | pass | 30 | 0.930894 / 0.913792 | 1.95691 / 1.93523 | 21.823 / 21.7901 | 原始基线 |
| kem-06 BRA | BRA-512 | Reference_Implementation / reference | pass | 30 | 1.87594 / 1.85156 | 3.98433 / 3.95988 | 58.6687 / 58.5413 | 原始基线 |
| kem-07 BRQC | BRQC-128 | Reference_Implementation / reference | pass | 30 | 0.649535 / 0.645292 | 1.41283 / 1.40719 | 20.8891 / 20.8993 | 原始基线 |
| kem-07 BRQC | BRQC-256 | Reference_Implementation / reference | pass | 30 | 1.67863 / 1.6581 | 3.50471 / 3.49569 | 52.5975 / 52.5284 | 原始基线 |
| kem-07 BRQC | BRQC-512 | Reference_Implementation / reference | pass | 30 | 3.4956 / 3.42233 | 7.21392 / 7.15546 | 138.271 / 138.136 | 原始基线 |
| kem-08 BW-KEM | BW_KEM_C128 | Reference_Implementation / reference | pass | 30 | 0.0343653 / 0.034104 | 0.0385679 / 0.038479 | 0.0459556 / 0.0458125 | 原始基线 |
| kem-08 BW-KEM | BW_KEM_C256 | Reference_Implementation / reference | pass | 30 | 0.0860236 / 0.085188 | 0.0888265 / 0.088125 | 0.102947 / 0.101062 | 原始基线 |
| kem-08 BW-KEM | BW_KEM_C512 | Reference_Implementation / reference | pass | 30 | 0.281483 / 0.279209 | 0.285435 / 0.282292 | 0.325874 / 0.323146 | 原始基线 |
| kem-09 CheetahKEM | Cheetah128 | Reference_Implementation / reference | pass | 30 | 0.0341597 / 0.0337295 | 0.0452237 / 0.044396 | 0.0497723 / 0.0490625 | 原始基线 |
| kem-09 CheetahKEM | Cheetah256 | Reference_Implementation / reference | pass | 30 | 0.0899 / 0.08825 | 0.103218 / 0.102291 | 0.113769 / 0.111979 | 原始基线 |
| kem-09 CheetahKEM | Cheetah384 | Reference_Implementation / reference | pass | 30 | 0.274553 / 0.276313 | 0.298046 / 0.297896 | 0.321283 / 0.320146 | 原始基线 |
| kem-09 CheetahKEM | Cheetah512 | Reference_Implementation / reference | pass | 30 | 0.452347 / 0.452854 | 0.4794 / 0.473666 | 0.501588 / 0.500104 | 原始基线 |
| kem-10 C-Multi-UR-AG | CMultiURAG-128 | Reference_Implementation / reference | pass | 30 | 2.70896 / 2.64419 | 4.86029 / 4.77346 | 26.7291 / 26.5068 | 原始基线 |
| kem-10 C-Multi-UR-AG | CMultiURAG-256 | Reference_Implementation / reference | pass | 30 | 9.22767 / 8.7334 | 12.1764 / 12.0511 | 75.3656 / 75.2846 | 原始基线 |
| kem-10 C-Multi-UR-AG | CMultiURAG-512 | Reference_Implementation / reference | pass | 30 | 34.8699 / 34.7505 | 51.1164 / 50.8595 | 292.13 / 292.352 | 原始基线 |
| kem-11 COMPASS-KEM | COMPASS-KEM-128 | Reference_Implementation / reference | pass | 30 | 0.208822 / 0.205146 | 0.214132 / 0.208229 | 0.224758 / 0.215479 | 原始基线 |
| kem-11 COMPASS-KEM | COMPASS-KEM-256 | Reference_Implementation / reference | pass | 30 | 0.822798 / 0.794479 | 0.900276 / 0.796562 | 0.912243 / 0.810063 | 原始基线 |
| kem-11 COMPASS-KEM | COMPASS-KEM-384 | Reference_Implementation / reference | pass | 30 | 0.490607 / 0.479083 | 0.509879 / 0.501688 | 0.529778 / 0.520958 | 原始基线 |
| kem-11 COMPASS-KEM | COMPASS-KEM-512 | Reference_Implementation / reference | pass | 30 | 0.828518 / 0.819083 | 0.869125 / 0.853292 | 0.882017 / 0.868646 | 原始基线 |
| kem-12 CTL Algorithm | CTL-257-512 | Reference_Implementation / reference | pass | 30 | 2.75084 / 2.65873 | 0.00759857 / 0.0070415 | 0.0308237 / 0.0298125 | 原始基线 |
| kem-12 CTL Algorithm | CTL-3329-2048 | Reference_Implementation / reference | pass | 90 | 598.946 / 336.272 | 2.3343 / 2.32252 | 18.1061 / 18.0878 | 复测 3×30 |
| kem-12 CTL Algorithm | CTL-769-1024 | Reference_Implementation / reference | pass | 30 | 12.8978 / 10.8833 | 0.00976953 / 0.009458 | 0.0509945 / 0.0503955 | 原始基线 |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-128 | Reference_Implementation / reference | pass | 30 | 0.0287139 / 0.028688 | 0.0345208 / 0.032604 | 0.0397972 / 0.0375 | 原始基线 |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-256 | Reference_Implementation / reference | pass | 30 | 0.0861625 / 0.082688 | 0.0989221 / 0.0847295 | 0.0951112 / 0.093625 | 原始基线 |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-512 | Reference_Implementation / reference | pass | 30 | 0.274604 / 0.273062 | 0.283785 / 0.281417 | 0.306794 / 0.305625 | 原始基线 |
| kem-14 DTRU | DTRU-1024 | Reference_Implementation / reference | pass | 30 | 0.0396111 / 0.0394375 | 0.0260596 / 0.025854 | 0.0511529 / 0.0510415 | 原始基线 |
| kem-14 DTRU | DTRU-1024-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.0411071 / 0.040646 | 0.0301529 / 0.0296465 | 0.0549096 / 0.0546045 | 原始基线 |
| kem-14 DTRU | DTRU-1536 | Reference_Implementation / reference | pass | 30 | 0.0538347 / 0.0538125 | 0.0437277 / 0.043646 | 0.0832708 / 0.0835415 | 原始基线 |
| kem-14 DTRU | DTRU-1536-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.055875 / 0.055229 | 0.0502971 / 0.050229 | 0.0917181 / 0.0900205 | 原始基线 |
| kem-14 DTRU | DTRU-2048 | Reference_Implementation / reference | pass | 30 | 0.0858957 / 0.0841455 | 0.0597597 / 0.0598955 | 0.115642 / 0.115229 | 原始基线 |
| kem-14 DTRU | DTRU-2048-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.0880321 / 0.0861465 | 0.0679582 / 0.067854 | 0.129593 / 0.123854 | 原始基线 |
| kem-14 DTRU | DTRU-648 | Reference_Implementation / reference | pass | 30 | 0.0368668 / 0.0347505 | 0.0202541 / 0.018771 | 0.0381611 / 0.036333 | 原始基线 |
| kem-14 DTRU | DTRU-648-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.0351443 / 0.034875 | 0.0210542 / 0.020542 | 0.0403764 / 0.0383955 | 原始基线 |
| kem-14 DTRU | DTRU-768 | Reference_Implementation / reference | pass | 30 | 0.052511 / 0.035958 | 0.0395723 / 0.023604 | 0.0583194 / 0.0434795 | 原始基线 |
| kem-14 DTRU | DTRU-768-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.0377056 / 0.0366455 | 0.0258013 / 0.025562 | 0.0449848 / 0.0450625 | 原始基线 |
| kem-14 DTRU | DTRU-Light | Reference_Implementation / reference | pass | 30 | 0.01475 / 0.0145835 | 0.0136917 / 0.0124585 | 0.0248555 / 0.024375 | 原始基线 |
| kem-14 DTRU | DTRU-Prime | Reference_Implementation / reference | pass | 30 | 1.95519 / 1.96296 | 0.0324041 / 0.0329995 | 0.0657195 / 0.06625 | 原始基线 |
| kem-15 FLIT | FLIT128_REF | Reference_Implementation / reference | pass | 30 | 0.020025 / 0.0192085 | 0.0170763 / 0.016313 | 0.0227765 / 0.0225625 | 原始基线 |
| kem-15 FLIT | FLIT256_REF | Reference_Implementation / reference | pass | 30 | 0.0499084 / 0.046521 | 0.0344486 / 0.034021 | 0.0508084 / 0.050125 | 原始基线 |
| kem-15 FLIT | FLIT512_REF | Reference_Implementation / reference | pass | 30 | 0.184971 / 0.176021 | 0.116861 / 0.117334 | 0.153143 / 0.154333 | 原始基线 |
| kem-16 HARE | HARE-128-kr | Reference_Implementation / reference | pass | 30 | 0.770261 / 0.766479 | 1.63927 / 1.63206 | 2.51 / 2.4904 | 原始基线 |
| kem-16 HARE | HARE-256-kr | Reference_Implementation / reference | pass | 30 | 3.11549 / 3.10785 | 6.47784 / 6.45785 | 10.0367 / 9.99638 | 原始基线 |
| kem-16 HARE | HARE-384-kr | Reference_Implementation / reference | pass | 30 | 9.42 / 9.15606 | 19.4179 / 19.0579 | 29.4634 / 28.9265 | 原始基线 |
| kem-16 HARE | HARE-512-kr | Reference_Implementation / reference | pass | 30 | 22.5996 / 21.1049 | 45.063 / 42.927 | 67.8294 / 65.8992 | 原始基线 |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | Reference_Implementation / reference | pass | 30 | 36.6824 / 36.4975 | 1.99143 / 1.95825 | 30.5294 / 30.4557 | 原始基线 |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | Reference_Implementation / reference | pass | 30 | 82.525 / 81.9916 | 5.9758 / 5.87429 | 63.7016 / 62.836 | 原始基线 |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | Reference_Implementation / reference | pass | 30 | 156.159 / 153.733 | 12.2846 / 12.1769 | 108.104 / 107.191 | 原始基线 |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | Reference_Implementation / reference | pass | 11 | 844.167 / 837.282 | 81.7913 / 80.5008 | 442.78 / 433.679 | 原始基线 |
| kem-18 LoongKEM | Loong128 | Reference_Implementation / reference | pass | 30 | 0.878378 / 0.858521 | 0.88544 / 0.865124 | 0.895343 / 0.873395 | 原始基线 |
| kem-18 LoongKEM | Loong256 | Reference_Implementation / reference | pass | 30 | 2.0283 / 1.99444 | 2.02075 / 2.00496 | 2.06268 / 2.03723 | 原始基线 |
| kem-18 LoongKEM | Loong384 | Reference_Implementation / reference | pass | 30 | 6.09617 / 5.9371 | 6.08155 / 5.96975 | 6.07346 / 6.01044 | 原始基线 |
| kem-18 LoongKEM | Loong512 | Reference_Implementation / reference | pass | 30 | 9.94941 / 9.65492 | 10.0219 / 9.825 | 10.0239 / 9.83502 | 原始基线 |
| kem-19 Lore | Lore-SHAKE-L1 | Reference_Implementation / reference | pass | 30 | 0.0137457 / 0.0135625 | 0.0259222 / 0.025354 | 0.0328986 / 0.032625 | 原始基线 |
| kem-19 Lore | Lore-SHAKE-L2 | Reference_Implementation / reference | pass | 30 | 0.0385374 / 0.0385 | 0.0591084 / 0.059209 | 0.0769861 / 0.0767085 | 原始基线 |
| kem-19 Lore | Lore-SHAKE-L3 | Reference_Implementation / reference | pass | 30 | 0.079768 / 0.079313 | 0.108343 / 0.108063 | 0.130179 / 0.12975 | 原始基线 |
| kem-19 Lore | Lore-SHAKE-L4 | Reference_Implementation / reference | pass | 30 | 0.139883 / 0.139708 | 0.195199 / 0.194208 | 0.234064 / 0.232875 | 原始基线 |
| kem-19 Lore | Lore-SM3-L1 | Reference_Implementation / reference | pass | 30 | 0.0440071 / 0.043 | 0.0719278 / 0.069417 | 0.0837319 / 0.0791455 | 原始基线 |
| kem-19 Lore | Lore-SM3-L2 | Reference_Implementation / reference | pass | 30 | 0.147513 / 0.144083 | 0.179253 / 0.178437 | 0.19019 / 0.189833 | 原始基线 |
| kem-19 Lore | Lore-SM3-L3 | Reference_Implementation / reference | pass | 30 | 0.235131 / 0.232125 | 0.271946 / 0.264875 | 0.290074 / 0.287125 | 原始基线 |
| kem-19 Lore | Lore-SM3-L4 | Reference_Implementation / reference | pass | 30 | 0.528801 / 0.522021 | 0.592179 / 0.582187 | 0.630025 / 0.62273 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-128 | Reference_Implementation / reference | pass | 30 | 2.84109 / 2.62192 | 3.71206 / 3.70148 | 3.86995 / 3.76654 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-192 | Reference_Implementation / reference | pass | 30 | 7.63284 / 7.61879 | 8.34514 / 8.2905 | 8.39819 / 8.35683 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-256 | Reference_Implementation / reference | pass | 30 | 16.2855 / 16.2105 | 18.6142 / 18.5445 | 18.735 / 18.5993 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-384 | Reference_Implementation / reference | pass | 30 | 36.8597 / 36.294 | 50.6932 / 50.2852 | 50.4132 / 50.434 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-512 | Reference_Implementation / reference | pass | 30 | 66.007 / 65.4556 | 66.2269 / 66.0837 | 66.7661 / 66.7185 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-128 | Reference_Implementation / reference | pass | 30 | 2.67003 / 2.66377 | 3.7342 / 3.73304 | 3.83711 / 3.78156 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-192 | Reference_Implementation / reference | pass | 30 | 7.64714 / 7.64646 | 8.37215 / 8.36648 | 8.4189 / 8.40383 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-256 | Reference_Implementation / reference | pass | 30 | 16.4904 / 16.4608 | 18.8031 / 18.7561 | 18.9847 / 18.9573 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-384 | Reference_Implementation / reference | pass | 30 | 37.4265 / 37.2631 | 45.7201 / 45.5522 | 46.3647 / 45.5812 | 原始基线 |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-512 | Reference_Implementation / reference | pass | 30 | 71.9813 / 68.9988 | 65.1634 / 64.1286 | 70.4321 / 66.8405 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-128-aes-apipkc | scalar / evp | pass | 30 | 3.32202 / 3.28362 | 3.28218 / 3.24642 | 3.3319 / 3.29327 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-128-aes-apipkc | scalar / native | pass | 30 | 3.2312 / 3.23002 | 3.18408 / 3.15892 | 3.28965 / 3.27854 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-192-aes-apipkc | scalar / evp | pass | 30 | 9.4415 / 9.36671 | 9.0664 / 9.03673 | 9.28407 / 9.20079 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-192-aes-apipkc | scalar / native | pass | 30 | 9.38534 / 9.37396 | 9.16438 / 9.09512 | 9.24908 / 9.23502 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-256-aes-apipkc | scalar / evp | pass | 30 | 19.8799 / 19.8306 | 19.1552 / 19.1918 | 19.4691 / 19.4199 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-256-aes-apipkc | scalar / native | pass | 30 | 20.0488 / 19.9181 | 19.3676 / 19.2112 | 19.58 / 19.4075 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-384-aes-apipkc | scalar / evp | pass | 30 | 44.4728 / 44.187 | 47.0078 / 46.9429 | 47.817 / 47.4348 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-384-aes-apipkc | scalar / native | pass | 30 | 44.1805 / 44.0181 | 47.0445 / 46.9875 | 47.5271 / 47.4108 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-512-aes-apipkc | scalar / evp | pass | 30 | 79.9603 / 79.9122 | 92.855 / 92.7704 | 93.5594 / 93.5071 | 原始基线 |
| kem-20 MAMBA-Frost | mamba-frost-ngcc2026-512-aes-apipkc | scalar / native | pass | 30 | 79.9432 / 79.8555 | 92.8255 / 92.5864 | 93.7675 / 93.6579 | 原始基线 |
| kem-21 MAMBA-Viper | MAMBA-Viper-128 | Reference_Implementation / reference | pass | 30 | 0.0215694 / 0.021375 | 0.0355041 / 0.035146 | 0.0408153 / 0.0404375 | 原始基线 |
| kem-21 MAMBA-Viper | MAMBA-Viper-192 | Reference_Implementation / reference | pass | 30 | 0.043625 / 0.0434585 | 0.0624277 / 0.0621455 | 0.0686986 / 0.0684795 | 原始基线 |
| kem-21 MAMBA-Viper | MAMBA-Viper-256 | Reference_Implementation / reference | pass | 30 | 0.0733277 / 0.072042 | 0.0973167 / 0.0940625 | 0.102401 / 0.10175 | 原始基线 |
| kem-21 MAMBA-Viper | MAMBA-Viper-384 | Reference_Implementation / reference | pass | 30 | 0.196092 / 0.197542 | 0.267318 / 0.268875 | 0.242137 / 0.241063 | 原始基线 |
| kem-21 MAMBA-Viper | MAMBA-Viper-512 | Reference_Implementation / reference | pass | 30 | 0.323379 / 0.324792 | 0.368994 / 0.368917 | 0.380204 / 0.376104 | 原始基线 |
| kem-22 Mithril | Mithril-128 | Reference_Implementation / reference | pass | 30 | 0.0472278 / 0.04675 | 0.0514528 / 0.051042 | 0.0566222 / 0.056125 | 原始基线 |
| kem-22 Mithril | Mithril-256 | Reference_Implementation / reference | pass | 30 | 0.115658 / 0.115459 | 0.132976 / 0.133375 | 0.156442 / 0.155522 | 原始基线 |
| kem-22 Mithril | Mithril-512 | Reference_Implementation / reference | pass | 30 | 0.363179 / 0.366584 | 0.433186 / 0.438188 | 0.516858 / 0.515083 | 原始基线 |
| kem-23 Mito | Mito-1-128 | Reference_Implementation / reference | pass | 30 | 1.49598 / 1.49519 | 2.48567 / 2.4811 | 3.47873 / 3.47675 | 原始基线 |
| kem-23 Mito | Mito-1-256 | Reference_Implementation / reference | pass | 30 | 5.56706 / 5.17979 | 8.70869 / 8.61144 | 12.3679 / 12.0951 | 原始基线 |
| kem-23 Mito | Mito-1-512 | Reference_Implementation / reference | pass | 30 | 27.5324 / 27.3474 | 46.407 / 45.9861 | 64.1421 / 64.0813 | 原始基线 |
| kem-23 Mito | Mito-1-E-128 | Reference_Implementation / reference | pass | 30 | 1.37482 / 1.36919 | 2.2778 / 2.27167 | 3.20809 / 3.20642 | 原始基线 |
| kem-23 Mito | Mito-1-E-256 | Reference_Implementation / reference | pass | 30 | 4.64073 / 4.63 | 7.77405 / 7.71546 | 10.8421 / 10.8248 | 原始基线 |
| kem-23 Mito | Mito-1-E-512 | Reference_Implementation / reference | pass | 30 | 26.188 / 25.9977 | 43.5875 / 43.3615 | 60.893 / 60.7244 | 原始基线 |
| kem-23 Mito | Mito-2-E-128 | Reference_Implementation / reference | pass | 30 | 2.28093 / 2.2821 | 3.27281 / 3.26873 | 4.32198 / 4.3154 | 原始基线 |
| kem-23 Mito | Mito-2-E-256 | Reference_Implementation / reference | pass | 30 | 6.8759 / 6.86921 | 9.8834 / 9.87144 | 12.9933 / 12.9873 | 原始基线 |
| kem-23 Mito | Mito-2-E-512 | Reference_Implementation / reference | pass | 30 | 40.5312 / 40.4182 | 61.4689 / 58.4551 | 76.9214 / 76.7338 | 原始基线 |
| kem-24 MORNING-Scabbard | scabbard128 | Reference_Implementation / reference | pass | 30 | 0.0837736 / 0.0816035 | 0.0861667 / 0.0842295 | 0.094575 / 0.093208 | 原始基线 |
| kem-24 MORNING-Scabbard | scabbard256 | Reference_Implementation / reference | pass | 30 | 0.158079 / 0.155479 | 0.188776 / 0.188167 | 0.160946 / 0.161438 | 原始基线 |
| kem-24 MORNING-Scabbard | scabbard512 | Reference_Implementation / reference | pass | 30 | 0.41239 / 0.411417 | 0.446746 / 0.445396 | 0.44174 / 0.442437 | 原始基线 |
| kem-25 NEV | NEV_1024_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.023368 / 0.0226665 | 0.0192348 / 0.0194165 | 0.0190626 / 0.01925 | 原始基线 |
| kem-25 NEV | NEV_1024_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.0253374 / 0.0245415 | 0.0241528 / 0.0237705 | 0.0238139 / 0.022896 | 原始基线 |
| kem-25 NEV | NEV_1024_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.0178347 / 0.0172705 | 0.0154805 / 0.01525 | 0.0206417 / 0.0202915 | 原始基线 |
| kem-25 NEV | NEV_1024_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.0167707 / 0.0167495 | 0.0171584 / 0.017208 | 0.0183707 / 0.018354 | 原始基线 |
| kem-25 NEV | NEV_2048_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.0553056 / 0.054583 | 0.0522098 / 0.051542 | 0.0473472 / 0.0467915 | 原始基线 |
| kem-25 NEV | NEV_2048_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.0697598 / 0.0688125 | 0.0636903 / 0.063146 | 0.0545361 / 0.054208 | 原始基线 |
| kem-25 NEV | NEV_2048_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.0554638 / 0.0551455 | 0.0387834 / 0.0385205 | 0.0498125 / 0.0489375 | 原始基线 |
| kem-25 NEV | NEV_2048_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.0550278 / 0.0545835 | 0.0447361 / 0.044187 | 0.0423264 / 0.0419165 | 原始基线 |
| kem-25 NEV | NEV_512_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.012518 / 0.012208 | 0.0104638 / 0.010229 | 0.00983613 / 0.009792 | 原始基线 |
| kem-25 NEV | NEV_512_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.01875 / 0.0182295 | 0.0166639 / 0.0163125 | 0.0152972 / 0.0150205 | 原始基线 |
| kem-25 NEV | NEV_512_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.0105416 / 0.01025 | 0.00701943 / 0.006917 | 0.009043 / 0.009063 | 原始基线 |
| kem-25 NEV | NEV_512_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.00972917 / 0.0095835 | 0.00825133 / 0.007979 | 0.00832227 / 0.0082085 | 原始基线 |
| kem-26 NSS-HQC | HQC-128 | Reference_Implementation / reference | pass | 30 | 6.60378 / 6.79769 | 12.6991 / 12.1959 | 31.0006 / 30.9644 | 原始基线 |
| kem-26 NSS-HQC | HQC-256 | Reference_Implementation / reference | pass | 30 | 20.2743 / 20.1781 | 37.286 / 36.7922 | 74.4392 / 73.517 | 原始基线 |
| kem-26 NSS-HQC | HQC-384 | Reference_Implementation / reference | pass | 30 | 69.071 / 68.6864 | 125.141 / 123.546 | 219.623 / 217.35 | 原始基线 |
| kem-26 NSS-HQC | HQC-512 | Reference_Implementation / reference | pass | 16 | 164.624 / 162.395 | 298.121 / 294.341 | 498.284 / 493.744 | 原始基线 |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-128 | Reference_Implementation / reference | pass | 30 | 0.0192666 / 0.0192915 | 0.0117903 / 0.011958 | 0.0105806 / 0.010625 | 原始基线 |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-256 | Reference_Implementation / reference | pass | 30 | 0.0310417 / 0.0306255 | 0.0202735 / 0.0198125 | 0.0187945 / 0.0186875 | 原始基线 |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-512 | Reference_Implementation / reference | pass | 30 | 0.0589819 / 0.0583545 | 0.0444792 / 0.0433125 | 0.0429111 / 0.042417 | 原始基线 |
| kem-28 OAEP-NTRU | OAEP-NTRU-1296 | Reference_Implementation / reference | pass | 30 | 0.0662681 / 0.066375 | 0.0428944 / 0.0419165 | 0.0292791 / 0.028792 | 原始基线 |
| kem-28 OAEP-NTRU | OAEP-NTRU-2592 | Reference_Implementation / reference | pass | 30 | 0.157278 / 0.156875 | 0.117651 / 0.11723 | 0.0924292 / 0.0938955 | 原始基线 |
| kem-28 OAEP-NTRU | OAEP-NTRU-648 | Reference_Implementation / reference | pass | 30 | 0.028793 / 0.028562 | 0.0152556 / 0.015 | 0.0120541 / 0.011833 | 原始基线 |
| kem-29 Polar-KEM | PolarKEM-128 | Reference_Implementation / reference | pass | 30 | 0.0215376 / 0.021417 | 0.0665777 / 0.065771 | 0.131863 / 0.130979 | 原始基线 |
| kem-29 Polar-KEM | PolarKEM-256 | Reference_Implementation / reference | pass | 30 | 0.0424791 / 0.0413745 | 0.0852736 / 0.0823955 | 0.168635 / 0.166146 | 原始基线 |
| kem-29 Polar-KEM | PolarKEM-512 | Reference_Implementation / reference | pass | 30 | 0.0812251 / 0.0804375 | 0.159462 / 0.158958 | 0.318497 / 0.322354 | 原始基线 |
| kem-30 PolarLAC | POLARLAC-128 | Reference_Implementation / reference | pass | 30 | 0.0197514 / 0.019229 | 0.0247972 / 0.0242295 | 0.0305598 / 0.029979 | 原始基线 |
| kem-30 PolarLAC | POLARLAC-256 | Reference_Implementation / reference | pass | 30 | 0.0364679 / 0.0363545 | 0.0498402 / 0.0500205 | 0.0620459 / 0.0624795 | 原始基线 |
| kem-30 PolarLAC | POLARLAC-512 | Reference_Implementation / reference | pass | 30 | 0.121689 / 0.111479 | 0.152011 / 0.149562 | 0.184475 / 0.181375 | 原始基线 |
| kem-30 PolarLAC | POLARLAC-512-Star | Reference_Implementation / reference | pass | 30 | 0.112825 / 0.111062 | 0.150075 / 0.148688 | 0.180197 / 0.181146 | 原始基线 |
| kem-30 PolarLAC | POLARLAC-Light | Reference_Implementation / reference | pass | 30 | 0.0181 / 0.01775 | 0.0225262 / 0.021875 | 0.0284723 / 0.0272085 | 原始基线 |
| kem-31 QIMEN-PIKE | NGCC-1 | Reference_Implementation / reference | pass | 30 | 50.8119 / 49.3676 | 16.7647 / 16.728 | 25.7614 / 25.6662 | 原始基线 |
| kem-31 QIMEN-PIKE | NGCC-2 | Reference_Implementation / reference | pass | 30 | 197.445 / 190.505 | 63.457 / 63.2722 | 98.8444 / 98.4291 | 原始基线 |
| kem-31 QIMEN-PIKE | NGCC-3 | Reference_Implementation / reference | pass | 6 | 1523.2 / 1576.56 | 531.395 / 528.874 | 811.93 / 811.408 | 原始基线 |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM128 | Reference_Implementation / reference | pass | 3 | 6547.91 / 5759.1 | 2.89532 / 2.69196 | 792.023 / 789.132 | 原始基线 |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM256 | Reference_Implementation / reference | pass | 3 | 29687.4 / 24975.7 | 7.04642 / 6.91425 | 4588.78 / 4373.39 | 原始基线 |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM512 | Reference_Implementation / reference | pass | 3 | 187077 / 141667 | 33.2111 / 32.2583 | 31189.8 / 31717.4 | 原始基线 |
| kem-33 QUBE | qube-128 | Reference_Implementation / reference | pass | 30 | 0.0807348 / 0.0793125 | 0.0874014 / 0.0858955 | 0.141105 / 0.139771 | 原始基线 |
| kem-33 QUBE | qube-192 | Reference_Implementation / reference | pass | 30 | 0.173571 / 0.173708 | 0.190448 / 0.186937 | 0.321857 / 0.321188 | 原始基线 |
| kem-33 QUBE | qube-256 | Reference_Implementation / reference | pass | 30 | 0.366078 / 0.362479 | 0.372242 / 0.37125 | 0.645664 / 0.646 | 原始基线 |
| kem-33 QUBE | qube-384 | Reference_Implementation / reference | pass | 30 | 0.860185 / 0.858271 | 0.880815 / 0.869395 | 1.52523 / 1.51329 | 原始基线 |
| kem-33 QUBE | qube-512 | Reference_Implementation / reference | pass | 30 | 2.28404 / 2.26148 | 2.29857 / 2.26365 | 3.43833 / 3.39592 | 原始基线 |
| kem-34 Rudraksh2 | lwekem128 | Reference_Implementation / reference | pass | 30 | 0.412432 / 0.395271 | 0.408456 / 0.394937 | 0.413596 / 0.397312 | 原始基线 |
| kem-34 Rudraksh2 | lwekem256 | Reference_Implementation / reference | pass | 30 | 0.788811 / 0.771583 | 0.785161 / 0.768208 | 0.79735 / 0.780541 | 原始基线 |
| kem-34 Rudraksh2 | lwekem512 | Reference_Implementation / reference | pass | 30 | 2.50822 / 2.48835 | 2.52249 / 2.49446 | 2.50605 / 2.49269 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-128-AES-packed10 | Reference_Implementation / reference | pass | 30 | 1.83322 / 1.82031 | 1.85802 / 1.84554 | 1.8614 / 1.84377 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-128-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 0.666512 / 0.667021 | 0.693576 / 0.69348 | 0.68096 / 0.679021 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-128-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 2.95914 / 2.90458 | 2.99246 / 2.93198 | 2.94683 / 2.90806 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-192-AES-packed10 | Reference_Implementation / reference | pass | 30 | 3.37236 / 3.3626 | 3.44988 / 3.43838 | 3.49474 / 3.45442 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-192-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 1.19094 / 1.18612 | 1.27072 / 1.26594 | 1.27854 / 1.27673 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-192-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 5.69656 / 5.43075 | 5.78146 / 5.55692 | 5.77487 / 5.58802 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-256-AES-packed10 | Reference_Implementation / reference | pass | 30 | 7.20212 / 7.20542 | 7.34673 / 7.36777 | 7.30353 / 7.27825 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-256-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 2.51956 / 2.50429 | 2.62522 / 2.6216 | 2.63298 / 2.6125 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-256-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 11.6981 / 11.4085 | 11.8195 / 11.5742 | 11.5972 / 11.5124 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-384-AES-packed10 | Reference_Implementation / reference | pass | 30 | 14.1235 / 14.1037 | 14.2484 / 14.2299 | 14.3663 / 14.3293 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-384-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 4.87303 / 4.87035 | 5.31419 / 5.24752 | 5.32967 / 5.31727 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-384-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 22.0969 / 21.9579 | 22.621 / 22.301 | 22.3871 / 22.1922 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-512-AES-packed10 | Reference_Implementation / reference | pass | 30 | 29.7292 / 29.6526 | 30.0978 / 30.0942 | 30.3084 / 30.2448 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-512-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 10.4088 / 10.3528 | 10.8916 / 10.8421 | 10.9553 / 10.9418 | 原始基线 |
| kem-35 Scloud+ | Scloudplus-512-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 50.4215 / 50.4667 | 52.3098 / 52.1773 | 51.56 / 51.7464 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-128-aes | neon / evp | pass | 30 | 0.10664 / 0.106375 | 0.100014 / 0.101479 | 0.087068 / 0.087354 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-128-aes | scalar / evp | pass | 90 | 2.64388 / 2.62281 | 2.67847 / 2.64058 | 2.64644 / 2.62938 | 复测 3×30 |
| kem-35 Scloud+ | scloudplus-ngcc2026-128-aes | neon / native | pass | 30 | 0.114318 / 0.108666 | 0.111585 / 0.104166 | 0.0931375 / 0.090708 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-128-aes | scalar / native | pass | 30 | 2.60842 / 2.6061 | 2.64254 / 2.63927 | 2.64238 / 2.62192 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-192-aes | neon / evp | pass | 30 | 0.228558 / 0.222875 | 0.221114 / 0.220167 | 0.228724 / 0.223896 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-192-aes | scalar / evp | pass | 30 | 5.41753 / 5.42558 | 5.75157 / 5.71415 | 5.67307 / 5.67806 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-192-aes | neon / native | pass | 30 | 0.233204 / 0.221542 | 0.223946 / 0.220188 | 0.226835 / 0.22675 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-192-aes | scalar / native | pass | 30 | 5.47588 / 5.39733 | 5.62033 / 5.59094 | 5.64796 / 5.61113 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-256-aes | neon / evp | pass | 30 | 0.514482 / 0.477104 | 0.467415 / 0.46125 | 0.470432 / 0.452146 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-256-aes | scalar / evp | pass | 30 | 10.9713 / 10.9588 | 11.3976 / 11.3687 | 11.4934 / 11.45 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-256-aes | neon / native | pass | 30 | 0.492581 / 0.490458 | 0.460683 / 0.465 | 0.450457 / 0.448917 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-256-aes | scalar / native | pass | 30 | 10.9376 / 10.9205 | 11.5946 / 11.4546 | 11.4791 / 11.4662 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-384-aes | neon / evp | pass | 30 | 1.22591 / 1.21437 | 1.00342 / 1.00362 | 1.05183 / 1.01398 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-384-aes | scalar / evp | pass | 30 | 25.2765 / 25.2124 | 25.638 / 25.5722 | 25.6831 / 25.6252 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-384-aes | neon / native | pass | 30 | 1.17786 / 1.16075 | 0.985847 / 0.974479 | 0.995739 / 0.983646 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-384-aes | scalar / native | pass | 30 | 25.869 / 25.5725 | 26.173 / 25.841 | 26.5004 / 25.924 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-512-aes | neon / evp | pass | 30 | 2.37768 / 2.3429 | 1.86705 / 1.84277 | 1.8381 / 1.83202 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-512-aes | scalar / evp | pass | 30 | 52.7492 / 52.5944 | 52.9613 / 52.732 | 53.0922 / 52.7027 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-512-aes | neon / native | pass | 30 | 2.35879 / 2.3419 | 1.89602 / 1.85769 | 1.85803 / 1.8319 | 原始基线 |
| kem-35 Scloud+ | scloudplus-ngcc2026-512-aes | scalar / native | pass | 30 | 52.9288 / 52.4805 | 52.6005 / 52.1363 | 52.637 / 52.23 | 原始基线 |
| kem-36 TRIKE | TRIKE-2 | Reference_Implementation / reference | pass | 30 | 9.57404 / 9.45588 | 0.96801 / 0.966146 | 7.63955 / 7.58692 | 原始基线 |
| kem-36 TRIKE | TRIKE-5 | Reference_Implementation / reference | pass | 30 | 73.4402 / 71.81 | 6.67178 / 6.62744 | 34.7543 / 34.1953 | 原始基线 |
| kem-36 TRIKE | TRIKE-7 | Reference_Implementation / reference | pass | 30 | 80.0836 / 80.0789 | 7.09606 / 7.08596 | 93.8165 / 93.5819 | 原始基线 |
| kem-36 TRIKE | TRIKE-9 | Reference_Implementation / reference | pass | 30 | 230.358 / 226.762 | 20.073 / 19.956 | 214.309 / 213.278 | 原始基线 |
| kem-37 TriQ-KEM | TriQ-KEM-128 | Reference_Implementation / reference | pass | 30 | 0.545503 / 0.543188 | 1.03073 / 1.02887 | 1.53018 / 1.5345 | 原始基线 |
| kem-37 TriQ-KEM | TriQ-KEM-256 | Reference_Implementation / reference | pass | 30 | 2.49647 / 2.49744 | 4.8929 / 4.90108 | 7.34551 / 7.32948 | 原始基线 |
| kem-37 TriQ-KEM | TriQ-KEM-384 | Reference_Implementation / reference | pass | 30 | 5.91586 / 5.87998 | 11.6847 / 11.654 | 17.4899 / 17.4434 | 原始基线 |
| kem-37 TriQ-KEM | TriQ-KEM-512 | Reference_Implementation / reference | pass | 30 | 12.8052 / 12.5973 | 24.8575 / 24.7847 | 37.1295 / 36.9335 | 原始基线 |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-128 | Reference_Implementation / reference | pass | 30 | 169.836 / 169.954 | 0.100919 / 0.098667 | 316.919 / 315.79 | 原始基线 |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-256 | Reference_Implementation / reference | pass | 4 | 1867.39 / 1526.47 | 0.29225 / 0.259292 | 2469.1 / 2454.49 | 原始基线 |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-512 | Reference_Implementation / reference | pass | 3 | 10322.4 / 10245.6 | 2.50647 / 2.4925 | 15311.1 / 15371.2 | 原始基线 |
| kem-39 Weaver | WeaverKEM-128 | Reference_Implementation / reference | pass | 30 | 0.112153 / 0.082417 | 0.12131 / 0.091166 | 0.140747 / 0.0957295 | 原始基线 |
| kem-39 Weaver | WeaverKEM-256 | Reference_Implementation / reference | pass | 30 | 0.0968487 / 0.094979 | 0.110678 / 0.108771 | 0.116754 / 0.1165 | 原始基线 |
| kem-39 Weaver | WeaverKEM-512 | Reference_Implementation / reference | pass | 30 | 0.326701 / 0.320646 | 0.383207 / 0.377959 | 0.399615 / 0.38975 | 原始基线 |
| kem-40 YuanYang.KEM | yuanyang-1024 | Reference_Implementation / reference | pass | 30 | 0.131089 / 0.128188 | 0.0569013 / 0.056229 | 0.0845626 / 0.0842505 | 原始基线 |
| kem-40 YuanYang.KEM | yuanyang-2048 | Reference_Implementation / reference | pass | 30 | 0.27338 / 0.264062 | 0.104779 / 0.104188 | 0.167345 / 0.165396 | 原始基线 |
| kem-40 YuanYang.KEM | yuanyang-512 | Reference_Implementation / reference | pass | 30 | 0.0682973 / 0.066333 | 0.032328 / 0.032167 | 0.0453055 / 0.04525 | 原始基线 |
| kem-41 ZEN | ZEN_128 | Reference_Implementation / reference | pass | 30 | 0.0152569 / 0.014875 | 0.016593 / 0.0159165 | 0.017918 / 0.0176875 | 原始基线 |
| kem-41 ZEN | ZEN_256 | Reference_Implementation / reference | pass | 30 | 0.0304251 / 0.030021 | 0.0180362 / 0.018146 | 0.0244722 / 0.0241875 | 原始基线 |
| kem-41 ZEN | ZEN_512 | Reference_Implementation / reference | pass | 30 | 0.0934583 / 0.0886255 | 0.0525236 / 0.051604 | 0.0710014 / 0.0703545 | 原始基线 |

## 签名（202 条目）

| 候选 | 参数 | 后端 / 接口 | 状态 | N | 密钥生成 | 签名 | 验签 | 来源 / 说明 |
|---|---|---|---|---|---|---|---|---|
| sign-01 Aigis-Sig+ | Aigis-sig1 | Reference_Implementation / reference | pass | 30 | 0.0800737 / 0.0797915 | 0.370297 / 0.276562 | 0.0685819 / 0.0662705 | 原始基线 |
| sign-01 Aigis-Sig+ | Aigis-sig2 | Reference_Implementation / reference | pass | 30 | 0.242269 / 0.247292 | 0.618077 / 0.581354 | 0.235439 / 0.235708 | 原始基线 |
| sign-01 Aigis-Sig+ | Aigis-sig3 | Reference_Implementation / reference | pass | 30 | 0.772776 / 0.759667 | 2.396 / 1.8379 | 0.786749 / 0.787104 | 原始基线 |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-128 | Reference_Implementation / reference | pass | 30 | 0.0404903 / 0.0327085 | 0.126782 / 0.095125 | 0.0265111 / 0.025667 | 原始基线 |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-256 | Reference_Implementation / reference | pass | 30 | 0.0802971 / 0.0676875 | 0.284617 / 0.295063 | 0.0566597 / 0.0583545 | 原始基线 |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-512 | Reference_Implementation / reference | pass | 30 | 0.208978 / 0.193125 | 0.532411 / 0.423375 | 0.15586 / 0.157104 | 原始基线 |
| sign-03 CEDRUS+C | CEDRUSC-160f | Reference_Implementation / reference | pass | 30 | 1.73057 / 1.69252 | 63.7208 / 63.0729 | 1.90832 / 1.87823 | 原始基线 |
| sign-03 CEDRUS+C | CEDRUSC-160s | Reference_Implementation / reference | pass | 14 | 73.8522 / 72.1341 | 1062.32 / 1058.63 | 2.63412 / 2.57879 | 原始基线 |
| sign-03 CEDRUS+C | CEDRUSC-256f | Reference_Implementation / reference | pass | 30 | 5.74998 / 5.54306 | 153.19 / 151.786 | 2.56382 / 2.56138 | 原始基线 |
| sign-03 CEDRUS+C | CEDRUSC-256s | Reference_Implementation / reference | pass | 9 | 116.385 / 116.225 | 1562.6 / 1557.51 | 4.27756 / 4.22142 | 原始基线 |
| sign-03 CEDRUS+C | CEDRUSC-384f | Reference_Implementation / reference | pass | 9 | 84.451 / 82.6962 | 1581.15 / 1565.97 | 16.2711 / 15.9949 | 原始基线 |
| sign-03 CEDRUS+C | CEDRUSC-384s | Reference_Implementation / reference | pass | 3 | 420.755 / 420.128 | 5807.37 / 5748.66 | 7.04103 / 6.74679 | 原始基线 |
| sign-03 CEDRUS+C | CEDRUSC-512f | Reference_Implementation / reference | pass | 5 | 224.851 / 223.334 | 3118.34 / 3107.6 | 20.3057 / 20.1173 | 原始基线 |
| sign-03 CEDRUS+C | CEDRUSC-512s | Reference_Implementation / reference | pass | 3 | 895.478 / 895.521 | 11010.1 / 11089.4 | 14.5707 / 14.4535 | 原始基线 |
| sign-04 CEDRUSɑ | CEDRUSALPHA-160f | Reference_Implementation / reference | pass | 30 | 1.95436 / 1.91225 | 72.937 / 71.4793 | 2.21125 / 2.17456 | 原始基线 |
| sign-04 CEDRUSɑ | CEDRUSALPHA-160s | Reference_Implementation / reference | pass | 15 | 64.6857 / 63.8798 | 951.485 / 949.259 | 2.39161 / 2.34762 | 原始基线 |
| sign-04 CEDRUSɑ | CEDRUSALPHA-256f | Reference_Implementation / reference | pass | 30 | 6.22686 / 6.19058 | 162.311 / 161.479 | 2.89636 / 2.9001 | 原始基线 |
| sign-04 CEDRUSɑ | CEDRUSALPHA-256s | Reference_Implementation / reference | pass | 10 | 94.5678 / 94.4654 | 1453.2 / 1451.85 | 3.61025 / 3.53473 | 原始基线 |
| sign-04 CEDRUSɑ | CEDRUSALPHA-384f | Reference_Implementation / reference | pass | 9 | 81.3795 / 80.0745 | 1569.37 / 1568.47 | 15.8758 / 15.5599 | 原始基线 |
| sign-04 CEDRUSɑ | CEDRUSALPHA-384s | Reference_Implementation / reference | pass | 3 | 511.294 / 511.692 | 5569.94 / 5572.4 | 8.52194 / 8.45513 | 原始基线 |
| sign-04 CEDRUSɑ | CEDRUSALPHA-512f | Reference_Implementation / reference | pass | 6 | 199.87 / 197.663 | 2627.72 / 2627.15 | 18.5012 / 18.2546 | 原始基线 |
| sign-04 CEDRUSɑ | CEDRUSALPHA-512s | Reference_Implementation / reference | pass | 3 | 959.707 / 957.851 | 11105.2 / 11110.5 | 15.9986 / 16.1103 | 原始基线 |
| sign-05 Chinith | sm4th_d3_128f_loose | Reference_Implementation / reference | pass | 8 | 0.0211664 / 0.0208955 | 708.412 / 707.797 | 690.052 / 690.366 | 原始基线 |
| sign-05 Chinith | sm4th_d3_128f_tight | Reference_Implementation / reference | pass | 30 | 0.0219738 / 0.0212295 | 37.2815 / 37.3612 | 22.1438 / 22.134 | 原始基线 |
| sign-05 Chinith | sm4th_d3_128s_loose | Reference_Implementation / reference | pass | 3 | 0.0221387 / 0.020875 | 5088.67 / 5103.63 | 5050.3 / 5032.01 | 原始基线 |
| sign-05 Chinith | sm4th_d3_128s_tight | Reference_Implementation / reference | pass | 30 | 0.0233291 / 0.023104 | 72.8486 / 71.9454 | 55.6327 / 55.1942 | 原始基线 |
| sign-05 Chinith | sm4th_em_d2_128f_loose | Reference_Implementation / reference | pass | 11 | 0.0204886 / 0.020416 | 487.253 / 486.78 | 479.972 / 479.636 | 原始基线 |
| sign-05 Chinith | sm4th_em_d2_128f_tight | Reference_Implementation / reference | pass | 30 | 0.0220501 / 0.02075 | 5.55683 / 5.26746 | 5.1947 / 5.0876 | 原始基线 |
| sign-05 Chinith | sm4th_em_d2_128s_loose | Reference_Implementation / reference | pass | 3 | 0.0227087 / 0.02275 | 3640.02 / 3666.58 | 3571.97 / 3574.22 | 原始基线 |
| sign-05 Chinith | sm4th_em_d2_128s_tight | Reference_Implementation / reference | pass | 30 | 0.0216903 / 0.021 | 35.4603 / 34.952 | 34.2365 / 34.1393 | 原始基线 |
| sign-05 Chinith | ublockith_d3_256f | Reference_Implementation / reference | pass | 30 | 0.00469583 / 0.0044585 | 26.0616 / 26.0058 | 27.9777 / 27.9373 | 原始基线 |
| sign-05 Chinith | ublockith_d3_256s | Reference_Implementation / reference | pass | 30 | 0.00466533 / 0.0044165 | 140.892 / 139.487 | 141.217 / 141.067 | 原始基线 |
| sign-05 Chinith | ublockith_em_d3_256f | Reference_Implementation / reference | pass | 30 | 0.00389167 / 0.003729 | 20.4697 / 20.4865 | 21.937 / 21.9614 | 原始基线 |
| sign-05 Chinith | ublockith_em_d3_256s | Reference_Implementation / reference | pass | 30 | 0.0042791 / 0.0041665 | 117.466 / 117.33 | 116.88 / 116.704 | 原始基线 |
| sign-05 Chinith | vistrutith_d3_512f | Reference_Implementation / reference | pass | 3 | 0.0177777 / 0.018 | 4886.84 / 4892.11 | 4842.84 / 4815.93 | 原始基线 |
| sign-05 Chinith | vistrutith_d3_512s | Reference_Implementation / reference | pass | 3 | 0.0180417 / 0.01725 | 43437 / 42861 | 43849.7 / 43468.3 | 原始基线 |
| sign-06 COMPASS-SIG | COMPASS-SIG-128 | Reference_Implementation / reference | pass | 30 | 0.191714 / 0.190083 | 0.379521 / 0.3315 | 0.183629 / 0.181667 | 原始基线 |
| sign-06 COMPASS-SIG | COMPASS-SIG-256 | Reference_Implementation / reference | pass | 30 | 0.677583 / 0.667959 | 1.0059 / 0.889771 | 0.663764 / 0.663042 | 原始基线 |
| sign-06 COMPASS-SIG | COMPASS-SIG-384 | Reference_Implementation / reference | pass | 30 | 0.50394 / 0.503562 | 0.996972 / 0.91748 | 0.461631 / 0.463584 | 原始基线 |
| sign-06 COMPASS-SIG | COMPASS-SIG-512 | Reference_Implementation / reference | pass | 30 | 0.815265 / 0.798937 | 1.45862 / 1.32321 | 0.783464 / 0.765146 | 原始基线 |
| sign-07 CS | CS-128 | Reference_Implementation / reference | pass | 30 | 0.0708722 / 0.0675835 | 0.647742 / 0.444291 | 0.0820708 / 0.080417 | 原始基线 |
| sign-07 CS | CS-256 | Reference_Implementation / reference | pass | 30 | 0.106975 / 0.106479 | 1.77979 / 1.17687 | 0.152229 / 0.150625 | 原始基线 |
| sign-07 CS | CS-512 | Reference_Implementation / reference | pass | 30 | 0.335097 / 0.327333 | 8.10653 / 6.66098 | 0.470138 / 0.463958 | 原始基线 |
| sign-08 DARTS | DARTS128 | Reference_Implementation / reference | pass | 30 | 0.135082 / 0.111187 | 3.68028 / 2.37017 | 0.070939 / 0.0688335 | 原始基线 |
| sign-08 DARTS | DARTS256 | Reference_Implementation / reference | pass | 30 | 0.218989 / 0.186417 | 8.46608 / 6.09713 | 0.152654 / 0.150688 | 原始基线 |
| sign-08 DARTS | DARTS512 | Reference_Implementation / reference | pass | 30 | 0.364414 / 0.302354 | 10.4948 / 5.70017 | 0.254654 / 0.249729 | 原始基线 |
| sign-09 DOVE | dove_classic_128 | Reference_Implementation / reference | pass | 30 | 7.16982 / 6.503 | 0.231153 / 0.215896 | 0.195875 / 0.188812 | 原始基线 |
| sign-09 DOVE | dove_classic_256 | Reference_Implementation / reference | pass | 30 | 130.656 / 129.973 | 2.18654 / 2.08044 | 1.41433 / 1.38992 | 原始基线 |
| sign-09 DOVE | dove_classic_512 | Reference_Implementation / reference | pass | 6 | 2726.02 / 2721.31 | 22.5907 / 22.5552 | 16.1966 / 16.0929 | 原始基线 |
| sign-09 DOVE | dove_pkc_skc_128 | Reference_Implementation / reference | pass | 30 | 4.9871 / 4.98706 | 1.93195 / 1.91967 | 1.0468 / 1.0296 | 原始基线 |
| sign-09 DOVE | dove_pkc_skc_256 | Reference_Implementation / reference | pass | 30 | 113.239 / 113.017 | 27.4509 / 26.5214 | 10.4733 / 10.3953 | 原始基线 |
| sign-09 DOVE | dove_pkc_skc_512 | Reference_Implementation / reference | pass | 5 | 2540.38 / 2539.04 | 379.404 / 377.14 | 117.695 / 117.216 | 原始基线 |
| sign-10 Facto-DSA | Facto-DSA-128 | Reference_Implementation / reference | pass | 30 | 0.781767 / 0.786354 | 0.297753 / 0.209625 | 0.125933 / 0.124229 | 原始基线 |
| sign-10 Facto-DSA | Facto-DSA-256 | Reference_Implementation / reference | pass | 30 | 10.7033 / 10.6813 | 1.01104 / 0.778021 | 1.44786 / 1.40254 | 原始基线 |
| sign-10 Facto-DSA | Facto-DSA-512 | Reference_Implementation / reference | pass | 30 | 238.26 / 237.014 | 6.14382 / 4.2281 | 17.6925 / 17.6603 | 原始基线 |
| sign-11 FlexTree | Flextree-160f | Reference_Implementation / reference | pass | 30 | 1.84343 / 1.79629 | 77.5526 / 74.4104 | 1.98812 / 1.9609 | 原始基线 |
| sign-11 FlexTree | Flextree-160s | Reference_Implementation / reference | pass | 14 | 75.9768 / 75.5853 | 1051.76 / 1050.96 | 2.7477 / 2.69481 | 原始基线 |
| sign-11 FlexTree | Flextree-256f | Reference_Implementation / reference | pass | 30 | 5.88145 / 5.6991 | 122.356 / 122.217 | 3.3601 / 3.13577 | 原始基线 |
| sign-11 FlexTree | Flextree-256s | Reference_Implementation / reference | pass | 13 | 61.1454 / 60.6091 | 1138.08 / 1136.63 | 4.87204 / 4.82467 | 原始基线 |
| sign-11 FlexTree | Flextree-384f | Reference_Implementation / reference | pass | 9 | 84.6936 / 83.2658 | 1586.3 / 1589.97 | 16.4109 / 15.9751 | 原始基线 |
| sign-11 FlexTree | Flextree-384s | Reference_Implementation / reference | pass | 3 | 412.71 / 413.22 | 5681.56 / 5702.79 | 6.94425 / 6.89683 | 原始基线 |
| sign-11 FlexTree | Flextree-512f | Reference_Implementation / reference | pass | 5 | 224.145 / 221.704 | 3147.81 / 3149.25 | 20.4022 / 20.0164 | 原始基线 |
| sign-11 FlexTree | Flextree-512s | Reference_Implementation / reference | pass | 3 | 892.696 / 892.963 | 10863.3 / 10822.8 | 14.7361 / 14.7099 | 原始基线 |
| sign-12 Galas Signature Scheme | Galas-160F | Reference_Implementation / reference | pass | 22 | 3.60172 / 3.59621 | 310.015 / 309.835 | 195.766 / 195.754 | 原始基线 |
| sign-12 Galas Signature Scheme | Galas-160S | Reference_Implementation / reference | pass | 17 | 3.58568 / 3.56983 | 391.741 / 385.047 | 267.669 / 266.738 | 原始基线 |
| sign-12 Galas Signature Scheme | Galas-256F | Reference_Implementation / reference | pass | 6 | 9.29773 / 9.321 | 1276.64 / 1270.61 | 804.574 / 801.419 | 原始基线 |
| sign-12 Galas Signature Scheme | Galas-256S | Reference_Implementation / reference | pass | 4 | 9.21411 / 9.18567 | 1851.86 / 1841.73 | 1372.88 / 1374.26 | 原始基线 |
| sign-12 Galas Signature Scheme | Galas-384F | Reference_Implementation / reference | pass | 3 | 21.9932 / 21.9916 | 4634.96 / 4636.53 | 2927.86 / 2909.23 | 原始基线 |
| sign-12 Galas Signature Scheme | Galas-384S | Reference_Implementation / reference | pass | 3 | 21.8787 / 21.9197 | 5833.56 / 5833.46 | 4137.81 / 4111.76 | 原始基线 |
| sign-12 Galas Signature Scheme | Galas-512F | Reference_Implementation / reference | pass | 3 | 40.458 / 40.4315 | 11804.5 / 11789.1 | 7175.6 / 7178.03 | 原始基线 |
| sign-12 Galas Signature Scheme | Galas-512S | Reference_Implementation / reference | pass | 3 | 42.1251 / 42.3177 | 14754.9 / 14593.8 | 9934.09 / 9954 | 原始基线 |
| sign-13 GreatWall Signature Algorithm | GreatWall128f | Reference_Implementation / reference | pass | 30 | 0.821354 / 0.713187 | 10.9692 / 10.9334 | 8.81012 / 8.82508 | 原始基线 |
| sign-13 GreatWall Signature Algorithm | GreatWall128s | Reference_Implementation / reference | pass | 30 | 0.824419 / 0.703104 | 58.6027 / 57.3343 | 51.7916 / 51.4261 | 原始基线 |
| sign-13 GreatWall Signature Algorithm | GreatWall192f | Reference_Implementation / reference | pass | 30 | 2.22666 / 1.57248 | 34.4736 / 33.7983 | 26.2973 / 26.0732 | 原始基线 |
| sign-13 GreatWall Signature Algorithm | GreatWall192s | Reference_Implementation / reference | pass | 27 | 1.80878 / 1.48792 | 194.629 / 191.894 | 184.337 / 183.387 | 原始基线 |
| sign-13 GreatWall Signature Algorithm | GreatWall256f | Reference_Implementation / reference | pass | 30 | 4.7504 / 4.23567 | 76.9249 / 77.0096 | 56.7211 / 56.6776 | 原始基线 |
| sign-13 GreatWall Signature Algorithm | GreatWall256s | Reference_Implementation / reference | pass | 16 | 4.38183 / 3.61269 | 342.153 / 341.952 | 321.51 / 321.216 | 原始基线 |
| sign-13 GreatWall Signature Algorithm | GreatWall512f | Reference_Implementation / reference | pass | 10 | 16.049 / 11.2548 | 688.078 / 686.358 | 456.06 / 457.364 | 原始基线 |
| sign-13 GreatWall Signature Algorithm | GreatWall512s | Reference_Implementation / reference | pass | 3 | 5.58749 / 4.20362 | 2411.31 / 2412.69 | 2202.23 / 2209.73 | 原始基线 |
| sign-14 Lynxer | Lynxer-160f | Reference_Implementation / reference | pass | 30 | 3.25522 / 3.15344 | 59.6638 / 57.1809 | 50.9516 / 50.1184 | 原始基线 |
| sign-14 Lynxer | Lynxer-160s | Reference_Implementation / reference | pass | 13 | 3.2129 / 3.19979 | 417.25 / 415.528 | 406.842 / 403.96 | 原始基线 |
| sign-14 Lynxer | Lynxer-256f | Reference_Implementation / reference | pass | 30 | 22.3156 / 22.2202 | 179.415 / 178.902 | 133.743 / 133.079 | 原始基线 |
| sign-14 Lynxer | Lynxer-256s | Reference_Implementation / reference | pass | 5 | 22.0559 / 22.2355 | 1186.41 / 1187.96 | 1153.71 / 1136.54 | 原始基线 |
| sign-14 Lynxer | Lynxer-384f | Reference_Implementation / reference | pass | 10 | 93.6017 / 93.3349 | 620.538 / 617.024 | 426.117 / 425.612 | 原始基线 |
| sign-14 Lynxer | Lynxer-384s | Reference_Implementation / reference | pass | 3 | 91.3098 / 91.1169 | 3390.78 / 3365.69 | 3184.95 / 3189.42 | 原始基线 |
| sign-14 Lynxer | Lynxer-512f | Reference_Implementation / reference | pass | 9 | 270.306 / 266.516 | 848.752 / 847.566 | 323.182 / 319.857 | 原始基线 |
| sign-14 Lynxer | Lynxer-512s | Reference_Implementation / reference | pass | 6 | 271.03 / 271.221 | 1281.4 / 1263.08 | 681.547 / 681.851 | 原始基线 |
| sign-15 MORNING-ATLAS | lwrdsa128 | Reference_Implementation / reference | pass | 30 | 0.333665 / 0.333729 | 0.961735 / 0.72377 | 0.352789 / 0.346 | 原始基线 |
| sign-15 MORNING-ATLAS | lwrdsa192 | Reference_Implementation / reference | pass | 30 | 0.808742 / 0.795166 | 1.69149 / 1.33342 | 0.850563 / 0.830208 | 原始基线 |
| sign-15 MORNING-ATLAS | lwrdsa256 | Reference_Implementation / reference | pass | 30 | 0.496067 / 0.495188 | 1.38642 / 1.08619 | 0.516314 / 0.508521 | 原始基线 |
| sign-15 MORNING-ATLAS | lwrdsa512 | Reference_Implementation / reference | pass | 30 | 1.40045 / 1.36481 | 3.12924 / 2.67902 | 1.46598 / 1.43406 | 原始基线 |
| sign-16 Octarine | Octarine-128 | Reference_Implementation / reference | pass | 30 | 0.116883 / 0.115687 | 0.321008 / 0.223479 | 0.137314 / 0.138208 | 原始基线 |
| sign-16 Octarine | Octarine-256 | Reference_Implementation / reference | pass | 30 | 0.210517 / 0.208063 | 0.611025 / 0.414229 | 0.263035 / 0.262458 | 原始基线 |
| sign-16 Octarine | Octarine-512 | Reference_Implementation / reference | pass | 30 | 0.565517 / 0.566 | 2.57934 / 2.16138 | 0.683387 / 0.674208 | 原始基线 |
| sign-17 OPS Digital Signature Algorithm | OPSsig-128 | Reference_Implementation / reference | pass | 30 | 0.315424 / 0.310333 | 0.360418 / 0.3415 | 0.30079 / 0.296374 | 原始基线 |
| sign-17 OPS Digital Signature Algorithm | OPSsig-256 | Reference_Implementation / reference | pass | 30 | 0.503276 / 0.505229 | 0.639353 / 0.54548 | 0.48572 / 0.479166 | 原始基线 |
| sign-17 OPS Digital Signature Algorithm | OPSsig-512 | Reference_Implementation / reference | pass | 30 | 1.0059 / 0.998854 | 1.47205 / 1.22477 | 0.976189 / 0.96227 | 原始基线 |
| sign-18 Origami | Origami-128 | Reference_Implementation / reference | pass | 30 | 0.33831 / 0.328646 | 4.24682 / 3.84019 | 3.62971 / 3.54637 | 原始基线 |
| sign-18 Origami | Origami-256 | Reference_Implementation / reference | pass | 90 | 11.2027 / 11.0287 | 927.484 / 202.14 | 195.109 / 193.903 | 复测 3×30 |
| sign-18 Origami | Origami-384 | Reference_Implementation / reference | pass | 6 | 38.7132 / 38.6493 | 980.67 / 969.007 | 920.843 / 921.239 | 原始基线 |
| sign-18 Origami | Origami-512 | Reference_Implementation / reference | pass | 3 | 65.9636 / 64.6438 | 1817.92 / 1764.4 | 1722.98 / 1718.72 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-128f | Reference_Implementation / reference | pass | 30 | 1.45631 / 1.44985 | 28.1096 / 28.0082 | 0.798313 / 0.786438 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-128s | Reference_Implementation / reference | pass | 27 | 48.1135 / 48.0066 | 505.977 / 496.207 | 1.93478 / 1.90046 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-192f | Reference_Implementation / reference | pass | 30 | 2.242 / 2.19004 | 43.7568 / 43.2091 | 1.2231 / 1.18227 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-192s | Reference_Implementation / reference | pass | 16 | 81.7836 / 81.8723 | 855.678 / 846.93 | 2.95393 / 2.9295 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-256f | Reference_Implementation / reference | pass | 30 | 4.56559 / 4.55235 | 89.0444 / 88.5018 | 2.40884 / 2.39804 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-256s | Reference_Implementation / reference | pass | 18 | 60.3854 / 60.0324 | 804.271 / 792.64 | 5.26873 / 5.2234 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-384f | Reference_Implementation / reference | pass | 30 | 10.9119 / 10.867 | 340.221 / 340.198 | 6.0314 / 6.03862 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-384s | Reference_Implementation / reference | pass | 10 | 107.131 / 107.198 | 1490.8 / 1487.95 | 9.46839 / 9.46623 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-512f | Reference_Implementation / reference | pass | 17 | 36.8592 / 36.8418 | 844.338 / 837.973 | 19.8194 / 19.8101 | 原始基线 |
| sign-19 Phoenix | Phoenix-SHAKE-512s | Reference_Implementation / reference | pass | 4 | 383.959 / 382.391 | 3553.12 / 3508.39 | 6.27385 / 6.27842 | 原始基线 |
| sign-19 Phoenix | Phoenix-SM3-128f | Reference_Implementation / reference | pass | 30 | 1.47826 / 1.45294 | 30.0955 / 29.8259 | 0.839743 / 0.820604 | 原始基线 |
| sign-19 Phoenix | Phoenix-SM3-128s | Reference_Implementation / reference | pass | 25 | 48.0156 / 47.463 | 559.116 / 550.931 | 1.93636 / 1.89771 | 原始基线 |
| sign-19 Phoenix | Phoenix-SM3-192f | Reference_Implementation / reference | pass | 30 | 3.88722 / 3.87669 | 76.9297 / 77.0748 | 2.04317 / 2.00731 | 原始基线 |
| sign-19 Phoenix | Phoenix-SM3-192s | Reference_Implementation / reference | pass | 10 | 143.924 / 143.879 | 1496.05 / 1491.96 | 5.051 / 5.05977 | 原始基线 |
| sign-19 Phoenix | Phoenix-SM3-256f | Reference_Implementation / reference | pass | 30 | 7.83219 / 7.74502 | 152.433 / 152.027 | 4.03398 / 3.95896 | 原始基线 |
| sign-19 Phoenix | Phoenix-SM3-256s | Reference_Implementation / reference | pass | 11 | 103.377 / 103.142 | 1354.83 / 1335.39 | 8.97458 / 8.91408 | 原始基线 |
| sign-19 Phoenix | Phoenix-SM3-384f | 未测量 / reference | restricted | 0 | — | — | — | 原始基线；author wide SM3 profile is explicitly unavailable; experimental profiles are separate |
| sign-19 Phoenix | Phoenix-SM3-384f-PQForge-Wide-v1 | Reference_Implementation / reference | pass | 13 | 42.6731 / 42.5931 | 1173.61 / 1174.68 | 22.8605 / 22.5385 | 原始基线；实验参数 |
| sign-19 Phoenix | Phoenix-SM3-384s | 未测量 / reference | restricted | 0 | — | — | — | 原始基线；author wide SM3 profile is explicitly unavailable; experimental profiles are separate |
| sign-19 Phoenix | Phoenix-SM3-384s-PQForge-Wide-v1 | Reference_Implementation / reference | pass | 3 | 422.971 / 425.283 | 5544.1 / 5554.91 | 36.017 / 36.0718 | 原始基线；实验参数 |
| sign-19 Phoenix | Phoenix-SM3-512f | 未测量 / reference | restricted | 0 | — | — | — | 原始基线；author wide SM3 profile is explicitly unavailable; experimental profiles are separate |
| sign-19 Phoenix | Phoenix-SM3-512f-PQForge-Wide-v1 | Reference_Implementation / reference | pass | 8 | 85.2712 / 85.016 | 1935.38 / 1907.68 | 46.1857 / 45.662 | 原始基线；实验参数 |
| sign-19 Phoenix | Phoenix-SM3-512s | 未测量 / reference | restricted | 0 | — | — | — | 原始基线；author wide SM3 profile is explicitly unavailable; experimental profiles are separate |
| sign-19 Phoenix | Phoenix-SM3-512s-PQForge-Wide-v1 | Reference_Implementation / reference | pass | 3 | 879.86 / 884.25 | 8004.98 / 7943.48 | 14.2622 / 14.2928 | 原始基线；实验参数 |
| sign-20 Qing Luan | QingLuan-128 | Reference_Implementation / reference | pass | 30 | 0.0406819 / 0.0401665 | 2.46349 / 2.4684 | 1.09161 / 1.09606 | 原始基线 |
| sign-20 Qing Luan | QingLuan-256 | Reference_Implementation / reference | pass | 30 | 0.222347 / 0.217771 | 14.6224 / 14.5411 | 6.38377 / 6.31187 | 原始基线 |
| sign-20 Qing Luan | QingLuan-384 | Reference_Implementation / reference | pass | 30 | 0.489729 / 0.477334 | 36.373 / 36.3599 | 16.0761 / 15.9618 | 原始基线 |
| sign-20 Qing Luan | QingLuan-512 | Reference_Implementation / reference | pass | 30 | 1.17183 / 1.15315 | 85.2758 / 85.3254 | 37.1958 / 37.0763 | 原始基线 |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-160f | Reference_Implementation / reference | pass | 30 | 1.76704 / 1.75848 | 70.1205 / 67.7889 | 64.3666 / 63.9635 | 原始基线 |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-160s | Reference_Implementation / reference | pass | 10 | 1.80972 / 1.77552 | 504.819 / 503.499 | 496.286 / 495.869 | 原始基线 |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-256f | Reference_Implementation / reference | pass | 30 | 4.15558 / 4.10148 | 157.171 / 156.572 | 149.473 / 149.042 | 原始基线 |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-256s | Reference_Implementation / reference | pass | 4 | 4.09137 / 4.0874 | 1428.8 / 1429.11 | 1420.25 / 1419.64 | 原始基线 |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-384f | Reference_Implementation / reference | pass | 12 | 10.3626 / 10.1488 | 439.985 / 439.844 | 420.046 / 419.06 | 原始基线 |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-384s | Reference_Implementation / reference | pass | 3 | 10.2025 / 10.0702 | 3842.53 / 3811.5 | 3789.26 / 3786.22 | 原始基线 |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-512f | Reference_Implementation / reference | pass | 30 | 18.128 / 17.8438 | 126.721 / 126.532 | 107.26 / 104.049 | 原始基线 |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-512s | Reference_Implementation / reference | pass | 9 | 18.247 / 18.157 | 600.642 / 580.8 | 529.155 / 526.708 | 原始基线 |
| sign-22 Rhyme | Rhyme-SHAKE-128 | Reference_Implementation / reference | pass | 30 | 104.886 / 99.5494 | 0.332568 / 0.237063 | 0.0688916 / 0.0683335 | 原始基线 |
| sign-22 Rhyme | Rhyme-SHAKE-256 | Reference_Implementation / reference | pass | 30 | 341.345 / 126.282 | 0.600379 / 0.466417 | 0.123465 / 0.107666 | 原始基线 |
| sign-22 Rhyme | Rhyme-SHAKE-384 | Reference_Implementation / reference | pass | 16 | 983.776 / 650.875 | 1.01852 / 0.890417 | 0.14487 / 0.142417 | 原始基线 |
| sign-22 Rhyme | Rhyme-SHAKE-512 | Reference_Implementation / reference | pass | 15 | 1147.9 / 442.982 | 1.27023 / 1.33638 | 0.182581 / 0.176208 | 原始基线 |
| sign-22 Rhyme | Rhyme-SM3-128 | Reference_Implementation / reference | pass | 30 | 68.3146 / 39.3374 | 1.53704 / 1.12006 | 0.0921097 / 0.0885 | 原始基线 |
| sign-22 Rhyme | Rhyme-SM3-256 | Reference_Implementation / reference | pass | 30 | 283.597 / 124.568 | 3.26425 / 2.00325 | 0.170235 / 0.166313 | 原始基线 |
| sign-22 Rhyme | Rhyme-SM3-384 | Reference_Implementation / reference | pass | 20 | 776.141 / 270.852 | 4.20095 / 2.85721 | 0.255387 / 0.248958 | 原始基线 |
| sign-22 Rhyme | Rhyme-SM3-512 | Reference_Implementation / reference | pass | 14 | 1084.71 / 389.237 | 6.07098 / 4.10423 | 0.312753 / 0.312604 | 原始基线 |
| sign-23 Shuttle | SHUTTLE-128 | Reference_Implementation / reference | pass | 30 | 1.17942 / 0.790145 | 0.535647 / 0.530396 | 0.145146 / 0.142771 | 原始基线 |
| sign-23 Shuttle | SHUTTLE-256 | Reference_Implementation / reference | pass | 30 | 1.14656 / 1.09027 | 0.838864 / 0.82625 | 0.194908 / 0.193958 | 原始基线 |
| sign-23 Shuttle | SHUTTLE-512 | Reference_Implementation / reference | pass | 30 | 3.10987 / 2.15498 | 1.65859 / 1.62779 | 0.360153 / 0.354229 | 原始基线 |
| sign-24 Sigurd | Sigurd-128 | Reference_Implementation / reference | pass | 30 | 3.61372 / 3.61277 | 5.79702 / 5.77963 | 2.00975 / 1.98625 | 原始基线 |
| sign-24 Sigurd | Sigurd-256 | Reference_Implementation / reference | pass | 30 | 18.881 / 18.9384 | 46.8854 / 45.0423 | 13.5514 / 13.2654 | 原始基线 |
| sign-24 Sigurd | Sigurd-512 | Reference_Implementation / reference | pass | 23 | 93.7063 / 93.1348 | 383.608 / 381.839 | 108.971 / 107.485 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | Reference_Implementation / reference | pass | 30 | 5.08897 / 4.98552 | 17.0404 / 16.7608 | 3.41606 / 3.40408 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | Reference_Implementation / reference | pass | 30 | 2.93431 / 2.83415 | 15.8941 / 15.8788 | 3.02412 / 2.99063 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | Reference_Implementation / reference | pass | 30 | 7.47705 / 7.46685 | 24.7295 / 24.7631 | 5.01786 / 4.99835 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | Reference_Implementation / reference | pass | 30 | 4.09828 / 3.87017 | 23.9764 / 23.3843 | 4.34684 / 4.30558 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | Reference_Implementation / reference | pass | 30 | 8.71022 / 8.39646 | 29.8818 / 29.1886 | 6.57598 / 6.45731 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | Reference_Implementation / reference | pass | 30 | 4.65133 / 4.36975 | 28.8368 / 28.3002 | 5.7608 / 5.65835 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | Reference_Implementation / reference | pass | 30 | 12.0181 / 11.6652 | 38.9021 / 38.5994 | 8.21583 / 8.10431 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | Reference_Implementation / reference | pass | 30 | 6.57038 / 6.31767 | 35.1865 / 34.3721 | 7.05804 / 7.04656 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | Reference_Implementation / reference | pass | 30 | 29.8574 / 29.1169 | 100.808 / 99.1923 | 21.9824 / 21.7762 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | Reference_Implementation / reference | pass | 30 | 15.8783 / 15.1161 | 91.5845 / 90.6062 | 19.3728 / 19.3537 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | Reference_Implementation / reference | pass | 30 | 37.4373 / 36.033 | 120.716 / 119.713 | 25.3096 / 25.095 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | Reference_Implementation / reference | pass | 30 | 19.8808 / 18.9454 | 111.049 / 109.538 | 22.0554 / 22.0793 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | Reference_Implementation / reference | pass | 10 | 270.617 / 262.3 | 892.809 / 882.959 | 193.19 / 190.056 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | Reference_Implementation / reference | pass | 12 | 143.23 / 137.127 | 813.534 / 808.671 | 168.442 / 168.234 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | Reference_Implementation / reference | pass | 8 | 328.835 / 330.741 | 1084.99 / 1086.83 | 230.973 / 230.052 | 原始基线 |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | Reference_Implementation / reference | pass | 10 | 174.988 / 175.402 | 994.279 / 988.451 | 202.045 / 202.1 | 原始基线 |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl1 | Reference_Implementation / reference | pass | 30 | 22.3487 / 20.954 | 37.4521 / 34.2 | 4.39008 / 4.33475 | 原始基线 |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl2 | Reference_Implementation / reference | pass | 90 | 55.4534 / 53.8927 | 246.65 / 84.0614 | 11.4416 / 11.4545 | 复测 3×30 |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl3 | Reference_Implementation / reference | pass | 30 | 136.962 / 127.905 | 208.451 / 190.775 | 25.693 / 25.4348 | 原始基线 |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl4 | Reference_Implementation / reference | pass | 5 | 1156.28 / 1110.19 | 1662.53 / 1752.75 | 202.786 / 201.485 | 原始基线 |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl1 | Reference_Implementation / reference | pass | 30 | 21.3527 / 19.5661 | 39.7766 / 37.961 | 4.36218 / 3.52831 | 原始基线 |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl2 | Reference_Implementation / reference | pass | 30 | 30.1388 / 27.2566 | 71.5265 / 67.8351 | 9.41137 / 6.51315 | 原始基线 |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl5 | Reference_Implementation / reference | pass | 30 | 96.3824 / 85.9925 | 214.725 / 194.457 | 38.2459 / 22.534 | 原始基线 |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl6 | Reference_Implementation / reference | pass | 5 | 1210.69 / 979.545 | 1453.18 / 1364.92 | 189.644 / 191.14 | 原始基线 |
| sign-28 SYDO | sydo_160f | Reference_Implementation / reference | pass | 30 | 0.157657 / 0.15 | 47.8687 / 47.7444 | 42.9632 / 42.8634 | 原始基线 |
| sign-28 SYDO | sydo_160s | Reference_Implementation / reference | pass | 30 | 0.155457 / 0.1495 | 131.444 / 130.916 | 123.366 / 123.072 | 原始基线 |
| sign-28 SYDO | sydo_256f | Reference_Implementation / reference | pass | 30 | 0.263601 / 0.253958 | 99.4488 / 99.295 | 89.4508 / 89.3203 | 原始基线 |
| sign-28 SYDO | sydo_256s | Reference_Implementation / reference | pass | 20 | 0.31384 / 0.323854 | 266.395 / 266.724 | 262.111 / 255.976 | 原始基线 |
| sign-28 SYDO | sydo_512f | Reference_Implementation / reference | pass | 18 | 0.0994004 / 0.0989165 | 299.318 / 300.755 | 266.124 / 266.186 | 原始基线 |
| sign-28 SYDO | sydo_512s | Reference_Implementation / reference | pass | 10 | 0.0830996 / 0.083062 | 549.237 / 546.182 | 504.437 / 503.962 | 原始基线 |
| sign-29 Tins | Tins128 | Reference_Implementation / reference | pass | 30 | 0.200881 / 0.190042 | 178.951 / 173.91 | 164.742 / 163.968 | 原始基线 |
| sign-29 Tins | Tins256 | Reference_Implementation / reference | pass | 8 | 1.16816 / 1.15379 | 646.21 / 642.781 | 627.966 / 621.959 | 原始基线 |
| sign-29 Tins | Tins512 | Reference_Implementation / reference | pass | 3 | 7.62435 / 7.62904 | 2711.68 / 2705.52 | 2695.96 / 2700.87 | 原始基线 |
| sign-30 TRINE | TRINE-128-Balanced | Reference_Implementation / reference | pass | 3 | 1.34226 / 1.31958 | 5221.78 / 5262.01 | 3401.33 / 3289.98 | 原始基线 |
| sign-30 TRINE | TRINE-128-ShortSig | Reference_Implementation / reference | pass | 4 | 3.22658 / 3.2359 | 2440.17 / 2369.2 | 1021.51 / 1086.77 | 原始基线 |
| sign-30 TRINE | TRINE-256-Balanced | Reference_Implementation / reference | pass | 3 | 7.67797 / 7.68517 | 44834 / 43380.8 | 29635.7 / 28075.7 | 原始基线 |
| sign-30 TRINE | TRINE-256-ShortSig | Reference_Implementation / reference | pass | 3 | 21.4788 / 21.5072 | 19056 / 18229.7 | 7738.1 / 8206 | 原始基线 |
| sign-30 TRINE | TRINE-512-Balanced | 未测量 / reference | excluded | 0 | — | — | — | 原始基线；Temporarily excluded from performance collection due to high runtime; source and functional coverage retained |
| sign-30 TRINE | TRINE-512-ShortSig | 未测量 / reference | excluded | 0 | — | — | — | 原始基线；Temporarily excluded from performance collection due to high runtime; source and functional coverage retained |
| sign-31 TSUOV | TSUOV_128 | Reference_Implementation / reference | pass | 30 | 1.51095 / 1.5209 | 2.12324 / 2.10354 | 1.72875 / 1.69802 | 原始基线 |
| sign-31 TSUOV | TSUOV_256 | Reference_Implementation / reference | pass | 30 | 9.66256 / 9.5684 | 14.4974 / 14.4725 | 12.1486 / 12.0582 | 原始基线 |
| sign-31 TSUOV | TSUOV_512 | Reference_Implementation / reference | pass | 30 | 126.78 / 126.126 | 125.613 / 124.858 | 122.977 / 121.561 | 原始基线 |
| sign-32 UVW signature | UVW-128 | 未测量 / reference | excluded | 0 | — | — | — | 原始基线；UVW signature is retained for source and functional integration only; baseline measurement and optimization are excluded by project scope |
| sign-32 UVW signature | UVW-256 | 未测量 / reference | excluded | 0 | — | — | — | 原始基线；UVW signature is retained for source and functional integration only; baseline measurement and optimization are excluded by project scope |
| sign-32 UVW signature | UVW-512 | 未测量 / reference | excluded | 0 | — | — | — | 原始基线；UVW signature is retained for source and functional integration only; baseline measurement and optimization are excluded by project scope |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | Reference_Implementation / reference | pass | 30 | 94.3321 / 94.2905 | 27.1027 / 18.0249 | 0.145753 / 0.14525 | 原始基线 |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | Reference_Implementation / reference | pass | 3 | 5387.42 / 5386.92 | 47.1731 / 38.1902 | 0.505416 / 0.499166 | 原始基线 |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | Reference_Implementation / reference | pass | 3 | 43072.1 / 43080 | 560.667 / 521.552 | 1.12614 / 1.11637 | 原始基线 |
| sign-34 YuanYang.DSA | yuanyang-1024 | Reference_Implementation / reference | pass | 30 | 3.92469 / 3.96623 | 1.88 / 1.6786 | 0.0697765 / 0.069917 | 原始基线 |
| sign-34 YuanYang.DSA | yuanyang-2048 | Reference_Implementation / reference | pass | 30 | 15.2897 / 13.5111 | 4.62604 / 3.60215 | 0.148138 / 0.147937 | 原始基线 |
| sign-34 YuanYang.DSA | yuanyang-512 | Reference_Implementation / reference | pass | 30 | 2.51775 / 2.16219 | 1.00423 / 0.801791 | 0.0315862 / 0.0316455 | 原始基线 |

## 密钥交换（57 条目）

| 候选 | 参数 | 后端 / 接口 | 状态 | N | 完整协议 | 来源 / 说明 |
|---|---|---|---|---|---|---|
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation / reference | pass | 30 | 0.208776 / 0.20623 | 原始基线 |
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation / reference | pass | 30 | 0.559172 / 0.549896 | 原始基线 |
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation / reference | pass | 30 | 1.84434 / 1.82985 | 原始基线 |
| kex-02 AFS-KEX | AFS_KEX_C128 | Reference_Implementation / reference | pass | 30 | 0.378686 / 0.371459 | 原始基线 |
| kex-02 AFS-KEX | AFS_KEX_C256 | Reference_Implementation / reference | pass | 30 | 0.88264 / 0.88025 | 原始基线 |
| kex-02 AFS-KEX | AFS_KEX_C512 | Reference_Implementation / reference | pass | 30 | 2.85541 / 2.82942 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation / reference | pass | 30 | 0.234907 / 0.232354 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation / reference | pass | 30 | 0.481251 / 0.475187 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation / reference | pass | 30 | 1.59245 / 1.58352 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation / reference | pass | 30 | 1.66057 / 1.64304 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation / reference | pass | 30 | 0.177689 / 0.175687 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation / reference | pass | 30 | 0.315799 / 0.311979 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation / reference | pass | 30 | 0.957874 / 0.942084 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation / reference | pass | 30 | 0.474 / 0.436396 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation / reference | pass | 30 | 0.994331 / 0.98625 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation / reference | pass | 30 | 3.50728 / 3.11385 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation / reference | pass | 30 | 0.493646 / 0.428374 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation / reference | pass | 30 | 0.858008 / 0.833958 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation / reference | pass | 30 | 2.87959 / 2.6614 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation / reference | pass | 30 | 0.484233 / 0.438041 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation / reference | pass | 30 | 0.485301 / 0.435416 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation / reference | pass | 30 | 1.03041 / 1.0121 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation / reference | pass | 30 | 0.91764 / 0.887813 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation / reference | pass | 30 | 3.55506 / 3.2995 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation / reference | pass | 30 | 3.01226 / 2.76769 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation / reference | pass | 30 | 0.800749 / 0.739563 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation / reference | pass | 30 | 0.863271 / 0.807792 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation / reference | pass | 30 | 1.54279 / 1.49644 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation / reference | pass | 30 | 1.48554 / 1.49965 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation / reference | pass | 30 | 5.03878 / 4.86552 | 原始基线 |
| kex-03 CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation / reference | pass | 30 | 4.81773 / 4.72752 | 原始基线 |
| kex-04 DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation / reference | pass | 30 | 0.592805 / 0.56602 | 原始基线 |
| kex-04 DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation / reference | pass | 30 | 1.46483 / 1.35102 | 原始基线 |
| kex-04 DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation / reference | pass | 30 | 1.74892 / 1.72317 | 原始基线 |
| kex-05 Loom | LoomKEX-128 | Reference_Implementation / reference | pass | 30 | 3.8304 / 3.55631 | 原始基线 |
| kex-05 Loom | LoomKEX-256 | Reference_Implementation / reference | pass | 30 | 5.0961 / 4.62985 | 原始基线 |
| kex-05 Loom | LoomKEX-512 | Reference_Implementation / reference | pass | 30 | 10.8956 / 10.8941 | 原始基线 |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation / reference | pass | 30 | 1.59566 / 1.60635 | 原始基线 |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation / reference | pass | 30 | 1.60823 / 1.60594 | 原始基线 |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation / reference | pass | 30 | 1.60433 / 1.60919 | 原始基线 |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation / reference | pass | 30 | 3.25319 / 3.25669 | 原始基线 |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation / reference | pass | 30 | 3.25954 / 3.24873 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation / reference | pass | 30 | 0.211809 / 0.209625 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation / reference | pass | 30 | 0.192714 / 0.195687 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation / reference | pass | 30 | 0.181875 / 0.17748 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation / reference | pass | 30 | 0.641111 / 0.639 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation / reference | pass | 30 | 0.578876 / 0.571708 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation / reference | pass | 30 | 0.531021 / 0.527646 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation / reference | pass | 30 | 0.118122 / 0.116876 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_512_769 | Reference_Implementation / reference | pass | 30 | 0.097932 / 0.0982085 | 原始基线 |
| kex-07 NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation / reference | pass | 30 | 0.0937374 / 0.093958 | 原始基线 |
| kex-08 NIIKE | NIIKE-lv128 | Reference_Implementation / reference | pass | 3 | 8729.13 / 8705.32 | 原始基线 |
| kex-08 NIIKE | NIIKE-lv256 | Reference_Implementation / reference | pass | 3 | 143562 / 142983 | 原始基线 |
| kex-09 TriQ-KEX | TriQ-KEX-128 | Reference_Implementation / reference | pass | 30 | 8.10123 / 8.18346 | 原始基线 |
| kex-09 TriQ-KEX | TriQ-KEX-256 | Reference_Implementation / reference | pass | 30 | 39.1439 / 39.2096 | 原始基线 |
| kex-09 TriQ-KEX | TriQ-KEX-384 | Reference_Implementation / reference | pass | 30 | 98.4225 / 94.7911 | 原始基线 |
| kex-09 TriQ-KEX | TriQ-KEX-512 | Reference_Implementation / reference | pass | 30 | 198.619 / 198.337 | 原始基线 |

## 哈希（141 条目）

| 候选 | 参数 | 后端 / 接口 | 状态 | N | 哈希 | 来源 / 说明 |
|---|---|---|---|---|---|---|
| hash-01 AFS-TrEDM | AFS-TrEDM-1024 | Reference_Implementation / reference | pass | 30 | 0.0071722 / 0.007083 | 原始基线 |
| hash-01 AFS-TrEDM | AFS-TrEDM-512 | Reference_Implementation / reference | pass | 30 | 0.00210277 / 0.0019795 | 原始基线 |
| hash-01 AFS-TrEDM | AFS-TrEDM-768 | Reference_Implementation / reference | pass | 30 | 0.00310143 / 0.003042 | 原始基线 |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | Reference_Implementation / reference | pass | 30 | 0.0197902 / 0.0182915 | 原始基线 |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | Reference_Implementation / reference | pass | 30 | 0.010575 / 0.0105205 | 原始基线 |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | Reference_Implementation / reference | pass | 30 | 0.0139806 / 0.013312 | 原始基线 |
| hash-03 C Hash | CHash_1024 | Reference_Implementation / reference | pass | 30 | 0.0380528 / 0.0386245 | 原始基线 |
| hash-03 C Hash | CHash_512 | Reference_Implementation / reference | pass | 30 | 0.0383568 / 0.0387915 | 原始基线 |
| hash-04 CHAMP | CHAMP-1024 | Reference_Implementation / reference | pass | 30 | 0.0575126 / 0.0586665 | 原始基线 |
| hash-04 CHAMP | CHAMP-512 | Reference_Implementation / reference | pass | 30 | 0.0106208 / 0.0107085 | 原始基线 |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-1024 | Reference_Implementation / reference | pass | 30 | 0.0414417 / 0.040625 | 原始基线 |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-512 | Reference_Implementation / reference | pass | 30 | 0.0109376 / 0.010667 | 原始基线 |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-768 | Reference_Implementation / reference | pass | 30 | 0.0165582 / 0.0158125 | 原始基线 |
| hash-06 Cuishen | Cuishen-1024 | Reference_Implementation / reference | pass | 30 | 0.0006319 / 0.000584 | 原始基线 |
| hash-06 Cuishen | Cuishen-512 | Reference_Implementation / reference | pass | 30 | 0.0005652 / 0.0005 | 原始基线 |
| hash-06 Cuishen | Cuishen-768 | Reference_Implementation / reference | pass | 30 | 0.0007069 / 0.0006455 | 原始基线 |
| hash-07 Dragon Hash Family | Dragon-1024 | Reference_Implementation / reference | pass | 30 | 0.000637467 / 0.0005 | 原始基线 |
| hash-07 Dragon Hash Family | Dragon-512 | Reference_Implementation / reference | pass | 30 | 0.000429167 / 0.000417 | 原始基线 |
| hash-07 Dragon Hash Family | Dragon-768 | Reference_Implementation / reference | pass | 30 | 0.000341667 / 0.000333 | 原始基线 |
| hash-07 Dragon Hash Family | Dragon-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.00242363 / 0.002062 | 原始基线 |
| hash-07 Dragon Hash Family | Dragon-XOF-384 | Reference_Implementation / reference | pass | 30 | 0.00219453 / 0.0018955 | 原始基线 |
| hash-07 Dragon Hash Family | Dragon-XOF-512 | Reference_Implementation / reference | pass | 30 | 0.00196123 / 0.001667 | 原始基线 |
| hash-08 Duet | Duet-1024 | Reference_Implementation / reference | pass | 30 | 0.00389577 / 0.003583 | 原始基线 |
| hash-08 Duet | Duet-512 | Reference_Implementation / reference | pass | 30 | 0.00145287 / 0.001417 | 原始基线 |
| hash-08 Duet | Duet-768 | Reference_Implementation / reference | pass | 30 | 0.00391663 / 0.003583 | 原始基线 |
| hash-09 Eijen Hash Function | Eijen-1024 | Reference_Implementation / reference | pass | 30 | 0.0003986 / 0.0003545 | 原始基线 |
| hash-09 Eijen Hash Function | Eijen-256 | Reference_Implementation / reference | pass | 30 | 0.0003708 / 0.0003335 | 原始基线 |
| hash-09 Eijen Hash Function | Eijen-384 | Reference_Implementation / reference | pass | 30 | 0.0004903 / 0.0003955 | 原始基线 |
| hash-09 Eijen Hash Function | Eijen-512 | Reference_Implementation / reference | pass | 30 | 0.0004305 / 0.0003545 | 原始基线 |
| hash-09 Eijen Hash Function | Eijen-768 | Reference_Implementation / reference | pass | 30 | 0.000369467 / 0.000375 | 原始基线 |
| hash-10 FEILIAN | FEILIAN1024 | Reference_Implementation / reference | pass | 30 | 0.000456867 / 0.0003955 | 原始基线 |
| hash-10 FEILIAN | FEILIAN512 | Reference_Implementation / reference | pass | 30 | 0.000429133 / 0.000375 | 原始基线 |
| hash-10 FEILIAN | FEILIAN768 | Reference_Implementation / reference | pass | 30 | 0.000424933 / 0.000416 | 原始基线 |
| hash-11 Garnet | Garnet_1024 | Reference_Implementation / reference | pass | 30 | 0.00287083 / 0.002771 | 原始基线 |
| hash-11 Garnet | Garnet_1024_DM4x4 | Reference_Implementation / reference | pass | 30 | 0.00289167 / 0.002709 | 原始基线 |
| hash-11 Garnet | Garnet_512_Cap1024 | Reference_Implementation / reference | pass | 30 | 0.00244037 / 0.002375 | 原始基线 |
| hash-11 Garnet | Garnet_512_Cap512 | Reference_Implementation / reference | pass | 30 | 0.00237223 / 0.002375 | 原始基线 |
| hash-11 Garnet | Garnet_512_Cap640 | Reference_Implementation / reference | pass | 30 | 0.00246253 / 0.002417 | 原始基线 |
| hash-11 Garnet | Garnet_512_Cap768 | Reference_Implementation / reference | pass | 30 | 0.00260837 / 0.002437 | 原始基线 |
| hash-11 Garnet | Garnet_512_Cap896 | Reference_Implementation / reference | pass | 30 | 0.0025764 / 0.002375 | 原始基线 |
| hash-11 Garnet | Garnet_768 | Reference_Implementation / reference | pass | 30 | 0.0025416 / 0.002542 | 原始基线 |
| hash-12 Iphe | Iphe-1024 | Reference_Implementation / reference | pass | 30 | 0.003289 / 0.002958 | 原始基线 |
| hash-12 Iphe | Iphe-512 | Reference_Implementation / reference | pass | 30 | 0.00350157 / 0.003167 | 原始基线 |
| hash-12 Iphe | Iphe-768 | Reference_Implementation / reference | pass | 30 | 0.0033152 / 0.003 | 原始基线 |
| hash-13 JuziHash | JuziHash-1024 | Reference_Implementation / reference | pass | 30 | 0.0134875 / 0.0126455 | 原始基线 |
| hash-13 JuziHash | JuziHash-512 | Reference_Implementation / reference | pass | 30 | 0.0122736 / 0.012437 | 原始基线 |
| hash-14 Laurus | Laurus-1024 | Reference_Implementation / reference | pass | 30 | 0.000709733 / 0.0006045 | 原始基线 |
| hash-14 Laurus | Laurus-512 | Reference_Implementation / reference | pass | 30 | 0.0006418 / 0.000584 | 原始基线 |
| hash-14 Laurus | Laurus-768 | Reference_Implementation / reference | pass | 30 | 0.000694567 / 0.000584 | 原始基线 |
| hash-14 Laurus | Laurus-XOF | Reference_Implementation / reference | pass | 30 | 0.00112637 / 0.001042 | 原始基线 |
| hash-15 Litchi | litchi_1024 | Reference_Implementation / reference | pass | 30 | 0.000679033 / 0.0005835 | 原始基线 |
| hash-15 Litchi | litchi_512 | Reference_Implementation / reference | pass | 30 | 0.000620833 / 0.000583 | 原始基线 |
| hash-15 Litchi | litchi_768 | Reference_Implementation / reference | pass | 30 | 0.000602733 / 0.000583 | 原始基线 |
| hash-15 Litchi | litchi_xof | Reference_Implementation / reference | pass | 30 | 0.000638833 / 0.000625 | 原始基线 |
| hash-16 LLH | LLH-1024 | Reference_Implementation / reference | pass | 30 | 0.0020846 / 0.002083 | 原始基线 |
| hash-16 LLH | LLH-256 | Reference_Implementation / reference | pass | 30 | 0.000569367 / 0.0005 | 原始基线 |
| hash-16 LLH | LLH-512 | Reference_Implementation / reference | pass | 30 | 0.000527767 / 0.0004795 | 原始基线 |
| hash-16 LLH | LLH-768 | Reference_Implementation / reference | pass | 30 | 0.00156387 / 0.0015 | 原始基线 |
| hash-17 MasterCube | MasterCube-1024 | Reference_Implementation / reference | pass | 30 | 0.0076569 / 0.007667 | 原始基线 |
| hash-17 MasterCube | MasterCube-512 | Reference_Implementation / reference | pass | 30 | 0.00324017 / 0.003208 | 原始基线 |
| hash-17 MasterCube | MasterCube-768 | Reference_Implementation / reference | pass | 30 | 0.00470007 / 0.0047085 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-1024 | Reference_Implementation / reference | pass | 30 | 0.000822233 / 0.00075 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-384 | Reference_Implementation / reference | pass | 30 | 0.00114587 / 0.000709 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.000938867 / 0.000792 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.00132507 / 0.00125 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0008958 / 0.00075 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-512 | Reference_Implementation / reference | pass | 30 | 0.000701433 / 0.000708 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.000834867 / 0.000792 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.00131527 / 0.00125 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.000784733 / 0.00075 | 原始基线 |
| hash-18 Megascon Hash Function | MEGASCON-768 | Reference_Implementation / reference | pass | 30 | 0.00102233 / 0.0008125 | 原始基线 |
| hash-19 MoFang Hash Function | MoFang-1024 | Reference_Implementation / reference | pass | 30 | 0.000591567 / 0.0005 | 原始基线 |
| hash-19 MoFang Hash Function | MoFang-256 | Reference_Implementation / reference | pass | 30 | 0.000374967 / 0.0003335 | 原始基线 |
| hash-19 MoFang Hash Function | MoFang-256-XOF | Reference_Implementation / reference | pass | 30 | 0.0005014 / 0.000334 | 原始基线 |
| hash-19 MoFang Hash Function | MoFang-512 | Reference_Implementation / reference | pass | 30 | 0.000543067 / 0.0004585 | 原始基线 |
| hash-19 MoFang Hash Function | MoFang-768 | Reference_Implementation / reference | pass | 30 | 0.000701367 / 0.0005205 | 原始基线 |
| hash-19 MoFang Hash Function | MoFang-768-XOF | Reference_Implementation / reference | pass | 30 | 0.000761133 / 0.000708 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-1024 | Reference_Implementation / reference | pass | 30 | 0.000944367 / 0.000917 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-384 | Reference_Implementation / reference | pass | 30 | 0.0008458 / 0.00075 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-384-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.000926367 / 0.000791 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-384-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.00171383 / 0.0014375 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-384-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0011111 / 0.00075 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-512 | Reference_Implementation / reference | pass | 30 | 0.000769367 / 0.000708 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-512-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.000747233 / 0.0007085 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-512-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.0012055 / 0.001208 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-512-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.000773733 / 0.0007295 | 原始基线 |
| hash-20 Mozi Hash Function | MOZI-768 | Reference_Implementation / reference | pass | 30 | 0.000911133 / 0.000792 | 原始基线 |
| hash-21 Neulaser | Neulaser-1024 | Reference_Implementation / reference | pass | 30 | 0.00320273 / 0.003167 | 原始基线 |
| hash-21 Neulaser | Neulaser-512 | Reference_Implementation / reference | pass | 30 | 0.00215133 / 0.002125 | 原始基线 |
| hash-21 Neulaser | Neulaser-768 | Reference_Implementation / reference | pass | 30 | 0.0026667 / 0.002646 | 原始基线 |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | Reference_Implementation / reference | pass | 30 | 0.00868747 / 0.0085 | 原始基线 |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | Reference_Implementation / reference | pass | 30 | 0.00476667 / 0.0045835 | 原始基线 |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | Reference_Implementation / reference | pass | 30 | 0.00459447 / 0.0045 | 原始基线 |
| hash-23 QILIN | QILIN-1024 | Reference_Implementation / reference | pass | 30 | 0.00285553 / 0.0028545 | 原始基线 |
| hash-23 QILIN | QILIN-512 | Reference_Implementation / reference | pass | 30 | 0.0022222 / 0.002209 | 原始基线 |
| hash-23 QILIN | QILIN-768 | Reference_Implementation / reference | pass | 30 | 0.0025847 / 0.0025625 | 原始基线 |
| hash-24 QuantaSylva Hash | QSH-1024 | Reference_Implementation / reference | pass | 30 | 0.0164321 / 0.0162295 | 原始基线 |
| hash-24 QuantaSylva Hash | QSH-512 | Reference_Implementation / reference | pass | 30 | 0.00850413 / 0.0084375 | 原始基线 |
| hash-24 QuantaSylva Hash | QSH-768 | Reference_Implementation / reference | pass | 30 | 0.0167666 / 0.0165 | 原始基线 |
| hash-25 TaiChi | TaiChi-1024 | Reference_Implementation / reference | pass | 30 | 0.00561947 / 0.005625 | 原始基线 |
| hash-25 TaiChi | TaiChi-512 | Reference_Implementation / reference | pass | 30 | 0.0037265 / 0.003 | 原始基线 |
| hash-25 TaiChi | TaiChi-768 | Reference_Implementation / reference | pass | 30 | 0.00317773 / 0.0030835 | 原始基线 |
| hash-26 The Hash Function CHIME | CHIME-1024 | Reference_Implementation / reference | pass | 30 | 0.000723667 / 0.000708 | 原始基线 |
| hash-26 The Hash Function CHIME | CHIME-512 | Reference_Implementation / reference | pass | 30 | 0.0004264 / 0.0003955 | 原始基线 |
| hash-27 The Vedak Hash Function Family | Vedak-1024 | Reference_Implementation / reference | pass | 30 | 0.00623743 / 0.0061455 | 原始基线 |
| hash-27 The Vedak Hash Function Family | Vedak-512 | Reference_Implementation / reference | pass | 30 | 0.00375143 / 0.0035835 | 原始基线 |
| hash-27 The Vedak Hash Function Family | Vedak-768 | Reference_Implementation / reference | pass | 30 | 0.00390967 / 0.0035205 | 原始基线 |
| hash-28 The XRH-1 Hash Function | XRH-1-1024 | Reference_Implementation / reference | pass | 30 | 0.0023026 / 0.002209 | 原始基线 |
| hash-28 The XRH-1 Hash Function | XRH-1-512 | Reference_Implementation / reference | pass | 30 | 0.0006486 / 0.0005625 | 原始基线 |
| hash-28 The XRH-1 Hash Function | XRH-1-768 | Reference_Implementation / reference | pass | 30 | 0.0010238 / 0.000959 | 原始基线 |
| hash-29 The XRH-2 Hash Function | XRH-2-1024 | Reference_Implementation / reference | pass | 30 | 0.0022278 / 0.002208 | 原始基线 |
| hash-29 The XRH-2 Hash Function | XRH-2-512 | Reference_Implementation / reference | pass | 30 | 0.000608333 / 0.000542 | 原始基线 |
| hash-29 The XRH-2 Hash Function | XRH-2-768 | Reference_Implementation / reference | pass | 30 | 0.00110137 / 0.0009795 | 原始基线 |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00102073 / 0.0009795 | 原始基线 |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-512 | Reference_Implementation / reference | pass | 30 | 0.000388967 / 0.000375 | 原始基线 |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-768 | Reference_Implementation / reference | pass | 30 | 0.000655533 / 0.000625 | 原始基线 |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.000756867 / 0.000708 | 原始基线 |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-512 | Reference_Implementation / reference | pass | 30 | 0.000479133 / 0.000458 | 原始基线 |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-768 | Reference_Implementation / reference | pass | 30 | 0.000498667 / 0.000459 | 原始基线 |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00189023 / 0.001875 | 原始基线 |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-512 | Reference_Implementation / reference | pass | 30 | 0.0010056 / 0.0009585 | 原始基线 |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-768 | Reference_Implementation / reference | pass | 30 | 0.00158193 / 0.0015205 | 原始基线 |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.00192507 / 0.001875 | 原始基线 |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-512 | Reference_Implementation / reference | pass | 30 | 0.00111117 / 0.001083 | 原始基线 |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-768 | Reference_Implementation / reference | pass | 30 | 0.0015041 / 0.001417 | 原始基线 |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00107087 / 0.001 | 原始基线 |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-512 | Reference_Implementation / reference | pass | 30 | 0.000531967 / 0.000521 | 原始基线 |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | Reference_Implementation / reference | pass | 30 | 0.000627833 / 0.000625 | 原始基线 |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.00156937 / 0.0011455 | 原始基线 |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | Reference_Implementation / reference | pass | 30 | 0.000856933 / 0.00075 | 原始基线 |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | Reference_Implementation / reference | pass | 30 | 0.000609633 / 0.0006045 | 原始基线 |
| hash-33 Thunder Hash Family | Thunder-1024 | Reference_Implementation / reference | pass | 30 | 0.000541633 / 0.0005 | 原始基线 |
| hash-33 Thunder Hash Family | Thunder-512 | Reference_Implementation / reference | pass | 30 | 0.000513833 / 0.0005 | 原始基线 |
| hash-33 Thunder Hash Family | Thunder-768 | Reference_Implementation / reference | pass | 30 | 0.000794467 / 0.000667 | 原始基线 |
| hash-33 Thunder Hash Family | Thunder-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0029347 / 0.0022085 | 原始基线 |
| hash-33 Thunder Hash Family | Thunder-XOF-384 | Reference_Implementation / reference | pass | 30 | 0.00222087 / 0.001917 | 原始基线 |
| hash-33 Thunder Hash Family | Thunder-XOF-512 | Reference_Implementation / reference | pass | 30 | 0.00259443 / 0.0018125 | 原始基线 |
| hash-34 WChain Hash Function | WChain-V1-512 | Reference_Implementation / reference | pass | 30 | 0.000487433 / 0.000459 | 原始基线 |
| hash-34 WChain Hash Function | WChain-V2-1024 | Reference_Implementation / reference | pass | 30 | 0.00111817 / 0.001125 | 原始基线 |
| hash-35 Wish Hash Function | Wish1024 | Reference_Implementation / reference | pass | 30 | 0.0890624 / 0.0872495 | 原始基线 |
| hash-35 Wish Hash Function | Wish512 | Reference_Implementation / reference | pass | 30 | 0.0347402 / 0.0315 | 原始基线 |

排除项和受限项的耗时为空，不能解释为零耗时。KEX 的各轮、初始化和导出步骤详列于 CSV；极短步骤按计时分辨率受限解读。

复测的三个 NGCC 条目重复同一组 30 个种子案例，90 次测量不代表 90 个独立随机输入。

生成来源 SHA-256：原始全量 JSON `cb153564e32a394e038d9ece4be125702ea691c0c1ce4fde9a2bb8760e8abc07`；复测 JSON `86f3e95adc92156b1a9606693c22abba5dfea1286ea2c2a26d5b7c1dd8c51e20`。
