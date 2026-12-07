# AArch64 优化完整性能表

[完整 CSV](comparison.csv) · [环境与验证说明](README.md)

当前采用实现共 116 个候选、572 个参数、2252 行操作统计。耗时单位 ms；N 为该操作的实测样本数。各行后端、接口及其余统计量见 CSV。

均值、中位数的估算 cycles = 对应 µs × 4.5 GHz × 1000；µs 按 6 位小数计算，结果四舍五入到整数。mean_cycles_estimated、median_cycles_estimated 均为频率估算值，不是硬件计数器实测。ARM 使用 M4 Pro 性能核的假定频率，原测量未绑核且未记录实际运行频率。频率及依据见 [配置](../overview-frequencies.json)。

## hash

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | 均值 cycles（估算） | 中位数 cycles（估算） | N |
|---|---|---|---|---:|---:|---:|---:|---:|
| hash-01 | AFS-TrEDM | AFS-TrEDM-1024 | end_to_end | 0.002099 | 0.002000 | 9443 | 9000 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-1024 | hash | 0.002099 | 0.002000 | 9443 | 9000 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-512 | end_to_end | 0.000969 | 0.000750 | 4362 | 3375 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-512 | hash | 0.000969 | 0.000750 | 4362 | 3375 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-768 | end_to_end | 0.001026 | 0.000959 | 4619 | 4313 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-768 | hash | 0.001026 | 0.000959 | 4619 | 4313 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | end_to_end | 0.006034 | 0.005250 | 27154 | 23625 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | hash | 0.006034 | 0.005250 | 27154 | 23625 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | end_to_end | 0.003050 | 0.002958 | 13723 | 13311 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | hash | 0.003050 | 0.002958 | 13723 | 13311 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | end_to_end | 0.004297 | 0.003875 | 19335 | 17438 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | hash | 0.004297 | 0.003875 | 19335 | 17438 | 90 |
| hash-03 | C Hash | CHash_1024 | end_to_end | 0.001187 | 0.001180 | 5341 | 5310 | 90 |
| hash-03 | C Hash | CHash_1024 | hash | 0.001187 | 0.001180 | 5341 | 5310 | 90 |
| hash-03 | C Hash | CHash_512 | end_to_end | 0.001205 | 0.001218 | 5420 | 5483 | 90 |
| hash-03 | C Hash | CHash_512 | hash | 0.001205 | 0.001218 | 5420 | 5483 | 90 |
| hash-04 | CHAMP | CHAMP-1024 | end_to_end | 0.008823 | 0.008684 | 39705 | 39080 | 90 |
| hash-04 | CHAMP | CHAMP-1024 | hash | 0.008823 | 0.008684 | 39705 | 39080 | 90 |
| hash-04 | CHAMP | CHAMP-512 | end_to_end | 0.002134 | 0.002137 | 9605 | 9617 | 90 |
| hash-04 | CHAMP | CHAMP-512 | hash | 0.002134 | 0.002137 | 9605 | 9617 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-1024 | end_to_end | 0.006157 | 0.006166 | 27708 | 27747 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-1024 | hash | 0.006157 | 0.006166 | 27708 | 27747 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-512 | end_to_end | 0.001806 | 0.001708 | 8127 | 7686 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-512 | hash | 0.001806 | 0.001708 | 8127 | 7686 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-768 | end_to_end | 0.002467 | 0.002458 | 11102 | 11061 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-768 | hash | 0.002467 | 0.002458 | 11102 | 11061 | 90 |
| hash-06 | Cuishen | Cuishen-1024 | end_to_end | 0.000192 | 0.000181 | 863 | 815 | 90 |
| hash-06 | Cuishen | Cuishen-1024 | hash | 0.000192 | 0.000181 | 863 | 815 | 90 |
| hash-06 | Cuishen | Cuishen-512 | end_to_end | 0.000158 | 0.000151 | 710 | 680 | 90 |
| hash-06 | Cuishen | Cuishen-512 | hash | 0.000158 | 0.000151 | 710 | 680 | 90 |
| hash-06 | Cuishen | Cuishen-768 | end_to_end | 0.000181 | 0.000179 | 813 | 807 | 90 |
| hash-06 | Cuishen | Cuishen-768 | hash | 0.000181 | 0.000179 | 813 | 807 | 90 |
| hash-07 | Dragon Hash Family | Dragon-1024 | end_to_end | 0.000141 | 0.000140 | 635 | 631 | 90 |
| hash-07 | Dragon Hash Family | Dragon-1024 | hash | 0.000141 | 0.000140 | 635 | 631 | 90 |
| hash-07 | Dragon Hash Family | Dragon-512 | end_to_end | 0.000134 | 0.000135 | 605 | 609 | 90 |
| hash-07 | Dragon Hash Family | Dragon-512 | hash | 0.000134 | 0.000135 | 605 | 609 | 90 |
| hash-07 | Dragon Hash Family | Dragon-768 | end_to_end | 0.000148 | 0.000148 | 665 | 664 | 90 |
| hash-07 | Dragon Hash Family | Dragon-768 | hash | 0.000148 | 0.000148 | 665 | 664 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-256 | end_to_end | 0.000150 | 0.000146 | 673 | 656 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-256 | hash | 0.000150 | 0.000146 | 673 | 656 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-384 | end_to_end | 0.000151 | 0.000151 | 679 | 678 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-384 | hash | 0.000151 | 0.000151 | 679 | 678 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-512 | end_to_end | 0.000139 | 0.000139 | 624 | 626 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-512 | hash | 0.000139 | 0.000139 | 624 | 626 | 90 |
| hash-08 | Duet | Duet-1024 | end_to_end | 0.000889 | 0.000889 | 4001 | 3999 | 90 |
| hash-08 | Duet | Duet-1024 | hash | 0.000889 | 0.000889 | 4001 | 3999 | 90 |
| hash-08 | Duet | Duet-512 | end_to_end | 0.000687 | 0.000685 | 3090 | 3082 | 90 |
| hash-08 | Duet | Duet-512 | hash | 0.000687 | 0.000685 | 3090 | 3082 | 90 |
| hash-08 | Duet | Duet-768 | end_to_end | 0.000902 | 0.000892 | 4059 | 4016 | 90 |
| hash-08 | Duet | Duet-768 | hash | 0.000902 | 0.000892 | 4059 | 4016 | 90 |
| hash-09 | Eijen Hash Function | Eijen-1024 | end_to_end | 0.000140 | 0.000140 | 630 | 628 | 90 |
| hash-09 | Eijen Hash Function | Eijen-1024 | hash | 0.000140 | 0.000140 | 630 | 628 | 90 |
| hash-09 | Eijen Hash Function | Eijen-256 | end_to_end | 0.000140 | 0.000138 | 628 | 620 | 90 |
| hash-09 | Eijen Hash Function | Eijen-256 | hash | 0.000140 | 0.000138 | 628 | 620 | 90 |
| hash-09 | Eijen Hash Function | Eijen-384 | end_to_end | 0.000139 | 0.000139 | 625 | 623 | 90 |
| hash-09 | Eijen Hash Function | Eijen-384 | hash | 0.000139 | 0.000139 | 625 | 623 | 90 |
| hash-09 | Eijen Hash Function | Eijen-512 | end_to_end | 0.000140 | 0.000140 | 630 | 630 | 90 |
| hash-09 | Eijen Hash Function | Eijen-512 | hash | 0.000140 | 0.000140 | 630 | 630 | 90 |
| hash-09 | Eijen Hash Function | Eijen-768 | end_to_end | 0.000144 | 0.000140 | 646 | 631 | 90 |
| hash-09 | Eijen Hash Function | Eijen-768 | hash | 0.000144 | 0.000140 | 646 | 631 | 90 |
| hash-10 | FEILIAN | FEILIAN1024 | end_to_end | 0.000439 | 0.000417 | 1975 | 1877 | 90 |
| hash-10 | FEILIAN | FEILIAN1024 | hash | 0.000439 | 0.000417 | 1975 | 1877 | 90 |
| hash-10 | FEILIAN | FEILIAN512 | end_to_end | 0.000182 | 0.000182 | 820 | 817 | 90 |
| hash-10 | FEILIAN | FEILIAN512 | hash | 0.000182 | 0.000182 | 820 | 817 | 90 |
| hash-10 | FEILIAN | FEILIAN768 | end_to_end | 0.000190 | 0.000186 | 854 | 839 | 90 |
| hash-10 | FEILIAN | FEILIAN768 | hash | 0.000190 | 0.000186 | 854 | 839 | 90 |
| hash-11 | Garnet | Garnet_1024 | end_to_end | 0.001005 | 0.001000 | 4521 | 4500 | 90 |
| hash-11 | Garnet | Garnet_1024 | hash | 0.001005 | 0.001000 | 4521 | 4500 | 90 |
| hash-11 | Garnet | Garnet_1024_DM4x4 | end_to_end | 0.001068 | 0.001000 | 4806 | 4500 | 90 |
| hash-11 | Garnet | Garnet_1024_DM4x4 | hash | 0.001068 | 0.001000 | 4806 | 4500 | 90 |
| hash-11 | Garnet | Garnet_512_Cap1024 | end_to_end | 0.000907 | 0.000875 | 4083 | 3938 | 90 |
| hash-11 | Garnet | Garnet_512_Cap1024 | hash | 0.000907 | 0.000875 | 4083 | 3938 | 90 |
| hash-11 | Garnet | Garnet_512_Cap512 | end_to_end | 0.000901 | 0.000875 | 4056 | 3938 | 90 |
| hash-11 | Garnet | Garnet_512_Cap512 | hash | 0.000901 | 0.000875 | 4056 | 3938 | 90 |
| hash-11 | Garnet | Garnet_512_Cap640 | end_to_end | 0.001072 | 0.000917 | 4825 | 4127 | 90 |
| hash-11 | Garnet | Garnet_512_Cap640 | hash | 0.001072 | 0.000917 | 4825 | 4127 | 90 |
| hash-11 | Garnet | Garnet_512_Cap768 | end_to_end | 0.000910 | 0.000875 | 4096 | 3938 | 90 |
| hash-11 | Garnet | Garnet_512_Cap768 | hash | 0.000910 | 0.000875 | 4096 | 3938 | 90 |
| hash-11 | Garnet | Garnet_512_Cap896 | end_to_end | 0.000934 | 0.000875 | 4202 | 3938 | 90 |
| hash-11 | Garnet | Garnet_512_Cap896 | hash | 0.000934 | 0.000875 | 4202 | 3938 | 90 |
| hash-11 | Garnet | Garnet_768 | end_to_end | 0.000965 | 0.000917 | 4342 | 4127 | 90 |
| hash-11 | Garnet | Garnet_768 | hash | 0.000965 | 0.000917 | 4342 | 4127 | 90 |
| hash-12 | Iphe | Iphe-1024 | end_to_end | 0.000275 | 0.000277 | 1236 | 1246 | 90 |
| hash-12 | Iphe | Iphe-1024 | hash | 0.000275 | 0.000277 | 1236 | 1246 | 90 |
| hash-12 | Iphe | Iphe-512 | end_to_end | 0.000270 | 0.000275 | 1213 | 1237 | 90 |
| hash-12 | Iphe | Iphe-512 | hash | 0.000270 | 0.000275 | 1213 | 1237 | 90 |
| hash-12 | Iphe | Iphe-768 | end_to_end | 0.000271 | 0.000274 | 1220 | 1235 | 90 |
| hash-12 | Iphe | Iphe-768 | hash | 0.000271 | 0.000274 | 1220 | 1235 | 90 |
| hash-13 | JuziHash | JuziHash-1024 | end_to_end | 0.001625 | 0.001625 | 7312 | 7313 | 90 |
| hash-13 | JuziHash | JuziHash-1024 | hash | 0.001625 | 0.001625 | 7312 | 7313 | 90 |
| hash-13 | JuziHash | JuziHash-512 | end_to_end | 0.001652 | 0.001584 | 7435 | 7128 | 90 |
| hash-13 | JuziHash | JuziHash-512 | hash | 0.001652 | 0.001584 | 7435 | 7128 | 90 |
| hash-14 | Laurus | Laurus-1024 | end_to_end | 0.000235 | 0.000235 | 1060 | 1058 | 90 |
| hash-14 | Laurus | Laurus-1024 | hash | 0.000235 | 0.000235 | 1060 | 1058 | 90 |
| hash-14 | Laurus | Laurus-512 | end_to_end | 0.000233 | 0.000234 | 1048 | 1055 | 90 |
| hash-14 | Laurus | Laurus-512 | hash | 0.000233 | 0.000234 | 1048 | 1055 | 90 |
| hash-14 | Laurus | Laurus-768 | end_to_end | 0.000234 | 0.000234 | 1051 | 1052 | 90 |
| hash-14 | Laurus | Laurus-768 | hash | 0.000234 | 0.000234 | 1051 | 1052 | 90 |
| hash-14 | Laurus | Laurus-XOF | end_to_end | 0.000446 | 0.000447 | 2006 | 2010 | 90 |
| hash-14 | Laurus | Laurus-XOF | hash | 0.000446 | 0.000447 | 2006 | 2010 | 90 |
| hash-15 | Litchi | litchi_1024 | end_to_end | 0.000217 | 0.000218 | 977 | 981 | 90 |
| hash-15 | Litchi | litchi_1024 | hash | 0.000217 | 0.000218 | 977 | 981 | 90 |
| hash-15 | Litchi | litchi_512 | end_to_end | 0.000226 | 0.000226 | 1018 | 1015 | 90 |
| hash-15 | Litchi | litchi_512 | hash | 0.000226 | 0.000226 | 1018 | 1015 | 90 |
| hash-15 | Litchi | litchi_768 | end_to_end | 0.000219 | 0.000217 | 984 | 977 | 90 |
| hash-15 | Litchi | litchi_768 | hash | 0.000219 | 0.000217 | 984 | 977 | 90 |
| hash-15 | Litchi | litchi_xof | end_to_end | 0.000218 | 0.000218 | 979 | 981 | 90 |
| hash-15 | Litchi | litchi_xof | hash | 0.000218 | 0.000218 | 979 | 981 | 90 |
| hash-16 | LLH | LLH-1024 | end_to_end | 0.001194 | 0.001191 | 5374 | 5357 | 90 |
| hash-16 | LLH | LLH-1024 | hash | 0.001194 | 0.001191 | 5374 | 5357 | 90 |
| hash-16 | LLH | LLH-256 | end_to_end | 0.000260 | 0.000260 | 1168 | 1171 | 90 |
| hash-16 | LLH | LLH-256 | hash | 0.000260 | 0.000260 | 1168 | 1171 | 90 |
| hash-16 | LLH | LLH-512 | end_to_end | 0.000255 | 0.000255 | 1148 | 1146 | 90 |
| hash-16 | LLH | LLH-512 | hash | 0.000255 | 0.000255 | 1148 | 1146 | 90 |
| hash-16 | LLH | LLH-768 | end_to_end | 0.000989 | 0.000990 | 4449 | 4454 | 90 |
| hash-16 | LLH | LLH-768 | hash | 0.000989 | 0.000990 | 4449 | 4454 | 90 |
| hash-17 | MasterCube | MasterCube-1024 | end_to_end | 0.001569 | 0.001511 | 7060 | 6798 | 90 |
| hash-17 | MasterCube | MasterCube-1024 | hash | 0.001569 | 0.001511 | 7060 | 6798 | 90 |
| hash-17 | MasterCube | MasterCube-512 | end_to_end | 0.000432 | 0.000430 | 1945 | 1937 | 90 |
| hash-17 | MasterCube | MasterCube-512 | hash | 0.000432 | 0.000430 | 1945 | 1937 | 90 |
| hash-17 | MasterCube | MasterCube-768 | end_to_end | 0.000821 | 0.000833 | 3696 | 3747 | 90 |
| hash-17 | MasterCube | MasterCube-768 | hash | 0.000821 | 0.000833 | 3696 | 3747 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-1024 | end_to_end | 0.000150 | 0.000144 | 673 | 647 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-1024 | hash | 0.000150 | 0.000144 | 673 | 647 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384 | end_to_end | 0.000138 | 0.000136 | 620 | 614 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384 | hash | 0.000138 | 0.000136 | 620 | 614 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-1024 | end_to_end | 0.000140 | 0.000139 | 628 | 624 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-1024 | hash | 0.000140 | 0.000139 | 628 | 624 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-2048 | end_to_end | 0.000257 | 0.000257 | 1157 | 1157 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-2048 | hash | 0.000257 | 0.000257 | 1157 | 1157 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-256 | end_to_end | 0.000137 | 0.000137 | 618 | 617 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-256 | hash | 0.000137 | 0.000137 | 618 | 617 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512 | end_to_end | 0.000141 | 0.000137 | 633 | 617 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512 | hash | 0.000141 | 0.000137 | 633 | 617 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-1024 | end_to_end | 0.000142 | 0.000138 | 637 | 623 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-1024 | hash | 0.000142 | 0.000138 | 637 | 623 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-2048 | end_to_end | 0.000259 | 0.000259 | 1165 | 1165 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-2048 | hash | 0.000259 | 0.000259 | 1165 | 1165 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-256 | end_to_end | 0.000137 | 0.000137 | 618 | 616 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-256 | hash | 0.000137 | 0.000137 | 618 | 616 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-768 | end_to_end | 0.000151 | 0.000152 | 681 | 683 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-768 | hash | 0.000151 | 0.000152 | 681 | 683 | 90 |
| hash-19 | MoFang Hash Function | MoFang-1024 | end_to_end | 0.000136 | 0.000135 | 610 | 609 | 90 |
| hash-19 | MoFang Hash Function | MoFang-1024 | hash | 0.000136 | 0.000135 | 610 | 609 | 90 |
| hash-19 | MoFang Hash Function | MoFang-256 | end_to_end | 0.000074 | 0.000074 | 334 | 334 | 90 |
| hash-19 | MoFang Hash Function | MoFang-256 | hash | 0.000074 | 0.000074 | 334 | 334 | 90 |
| hash-19 | MoFang Hash Function | MoFang-256-XOF | end_to_end | 0.000089 | 0.000089 | 399 | 401 | 90 |
| hash-19 | MoFang Hash Function | MoFang-256-XOF | hash | 0.000089 | 0.000089 | 399 | 401 | 90 |
| hash-19 | MoFang Hash Function | MoFang-512 | end_to_end | 0.000084 | 0.000083 | 376 | 375 | 90 |
| hash-19 | MoFang Hash Function | MoFang-512 | hash | 0.000084 | 0.000083 | 376 | 375 | 90 |
| hash-19 | MoFang Hash Function | MoFang-768 | end_to_end | 0.000132 | 0.000132 | 595 | 595 | 90 |
| hash-19 | MoFang Hash Function | MoFang-768 | hash | 0.000132 | 0.000132 | 595 | 595 | 90 |
| hash-19 | MoFang Hash Function | MoFang-768-XOF | end_to_end | 0.000240 | 0.000241 | 1078 | 1083 | 90 |
| hash-19 | MoFang Hash Function | MoFang-768-XOF | hash | 0.000240 | 0.000241 | 1078 | 1083 | 90 |
| hash-20 | Mozi Hash Function | MOZI-1024 | end_to_end | 0.000212 | 0.000211 | 953 | 950 | 90 |
| hash-20 | Mozi Hash Function | MOZI-1024 | hash | 0.000212 | 0.000211 | 953 | 950 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384 | end_to_end | 0.000183 | 0.000183 | 825 | 825 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384 | hash | 0.000183 | 0.000183 | 825 | 825 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-1024 | end_to_end | 0.000201 | 0.000199 | 904 | 896 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-1024 | hash | 0.000201 | 0.000199 | 904 | 896 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-2048 | end_to_end | 0.000363 | 0.000362 | 1636 | 1627 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-2048 | hash | 0.000363 | 0.000362 | 1636 | 1627 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-256 | end_to_end | 0.000188 | 0.000185 | 848 | 835 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-256 | hash | 0.000188 | 0.000185 | 848 | 835 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512 | end_to_end | 0.000175 | 0.000174 | 787 | 782 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512 | hash | 0.000175 | 0.000174 | 787 | 782 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-1024 | end_to_end | 0.000200 | 0.000195 | 899 | 879 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-1024 | hash | 0.000200 | 0.000195 | 899 | 879 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-2048 | end_to_end | 0.000355 | 0.000356 | 1596 | 1601 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-2048 | hash | 0.000355 | 0.000356 | 1596 | 1601 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-256 | end_to_end | 0.000187 | 0.000181 | 841 | 813 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-256 | hash | 0.000187 | 0.000181 | 841 | 813 | 90 |
| hash-20 | Mozi Hash Function | MOZI-768 | end_to_end | 0.000216 | 0.000216 | 971 | 970 | 90 |
| hash-20 | Mozi Hash Function | MOZI-768 | hash | 0.000216 | 0.000216 | 971 | 970 | 90 |
| hash-21 | Neulaser | Neulaser-1024 | end_to_end | 0.001402 | 0.001398 | 6311 | 6293 | 90 |
| hash-21 | Neulaser | Neulaser-1024 | hash | 0.001402 | 0.001398 | 6311 | 6293 | 90 |
| hash-21 | Neulaser | Neulaser-512 | end_to_end | 0.000976 | 0.000950 | 4392 | 4276 | 90 |
| hash-21 | Neulaser | Neulaser-512 | hash | 0.000976 | 0.000950 | 4392 | 4276 | 90 |
| hash-21 | Neulaser | Neulaser-768 | end_to_end | 0.001137 | 0.001123 | 5115 | 5053 | 90 |
| hash-21 | Neulaser | Neulaser-768 | hash | 0.001137 | 0.001123 | 5115 | 5053 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | end_to_end | 0.001411 | 0.001125 | 6350 | 5063 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | hash | 0.001411 | 0.001125 | 6350 | 5063 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | end_to_end | 0.001056 | 0.000792 | 4752 | 3564 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | hash | 0.001056 | 0.000792 | 4752 | 3564 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | end_to_end | 0.000893 | 0.000750 | 4017 | 3375 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | hash | 0.000893 | 0.000750 | 4017 | 3375 | 90 |
| hash-23 | QILIN | QILIN-1024 | end_to_end | 0.000431 | 0.000427 | 1938 | 1922 | 90 |
| hash-23 | QILIN | QILIN-1024 | hash | 0.000431 | 0.000427 | 1938 | 1922 | 90 |
| hash-23 | QILIN | QILIN-512 | end_to_end | 0.000324 | 0.000323 | 1456 | 1453 | 90 |
| hash-23 | QILIN | QILIN-512 | hash | 0.000324 | 0.000323 | 1456 | 1453 | 90 |
| hash-23 | QILIN | QILIN-768 | end_to_end | 0.000377 | 0.000375 | 1697 | 1688 | 90 |
| hash-23 | QILIN | QILIN-768 | hash | 0.000377 | 0.000375 | 1697 | 1688 | 90 |
| hash-24 | QuantaSylva Hash | QSH-1024 | end_to_end | 0.001762 | 0.001739 | 7928 | 7824 | 90 |
| hash-24 | QuantaSylva Hash | QSH-1024 | hash | 0.001762 | 0.001739 | 7928 | 7824 | 90 |
| hash-24 | QuantaSylva Hash | QSH-512 | end_to_end | 0.001439 | 0.001418 | 6476 | 6379 | 90 |
| hash-24 | QuantaSylva Hash | QSH-512 | hash | 0.001439 | 0.001418 | 6476 | 6379 | 90 |
| hash-24 | QuantaSylva Hash | QSH-768 | end_to_end | 0.001768 | 0.001773 | 7956 | 7979 | 90 |
| hash-24 | QuantaSylva Hash | QSH-768 | hash | 0.001768 | 0.001773 | 7956 | 7979 | 90 |
| hash-25 | TaiChi | TaiChi-1024 | end_to_end | 0.001332 | 0.001250 | 5994 | 5625 | 90 |
| hash-25 | TaiChi | TaiChi-1024 | hash | 0.001332 | 0.001250 | 5994 | 5625 | 90 |
| hash-25 | TaiChi | TaiChi-512 | end_to_end | 0.000789 | 0.000708 | 3550 | 3186 | 90 |
| hash-25 | TaiChi | TaiChi-512 | hash | 0.000789 | 0.000708 | 3550 | 3186 | 90 |
| hash-25 | TaiChi | TaiChi-768 | end_to_end | 0.000747 | 0.000708 | 3363 | 3186 | 90 |
| hash-25 | TaiChi | TaiChi-768 | hash | 0.000747 | 0.000708 | 3363 | 3186 | 90 |
| hash-26 | The Hash Function CHIME | CHIME-1024 | end_to_end | 0.000231 | 0.000216 | 1039 | 972 | 90 |
| hash-26 | The Hash Function CHIME | CHIME-1024 | hash | 0.000231 | 0.000216 | 1039 | 972 | 90 |
| hash-26 | The Hash Function CHIME | CHIME-512 | end_to_end | 0.000088 | 0.000088 | 397 | 394 | 90 |
| hash-26 | The Hash Function CHIME | CHIME-512 | hash | 0.000088 | 0.000088 | 397 | 394 | 90 |
| hash-27 | Vedak | Vedak-1024 | end_to_end | 0.002529 | 0.002562 | 11379 | 11527 | 90 |
| hash-27 | Vedak | Vedak-1024 | hash | 0.002529 | 0.002562 | 11379 | 11527 | 90 |
| hash-27 | Vedak | Vedak-512 | end_to_end | 0.001324 | 0.001322 | 5960 | 5950 | 90 |
| hash-27 | Vedak | Vedak-512 | hash | 0.001324 | 0.001322 | 5960 | 5950 | 90 |
| hash-27 | Vedak | Vedak-768 | end_to_end | 0.001270 | 0.001279 | 5715 | 5756 | 90 |
| hash-27 | Vedak | Vedak-768 | hash | 0.001270 | 0.001279 | 5715 | 5756 | 90 |
| hash-28 | The XRH-1 Hash Function | XRH-1-1024 | end_to_end | 0.001935 | 0.001932 | 8707 | 8696 | 90 |
| hash-28 | The XRH-1 Hash Function | XRH-1-1024 | hash | 0.001935 | 0.001932 | 8707 | 8696 | 90 |
| hash-28 | The XRH-1 Hash Function | XRH-1-512 | end_to_end | 0.000249 | 0.000249 | 1121 | 1119 | 90 |
| hash-28 | The XRH-1 Hash Function | XRH-1-512 | hash | 0.000249 | 0.000249 | 1121 | 1119 | 90 |
| hash-28 | The XRH-1 Hash Function | XRH-1-768 | end_to_end | 0.000729 | 0.000727 | 3281 | 3272 | 90 |
| hash-28 | The XRH-1 Hash Function | XRH-1-768 | hash | 0.000729 | 0.000727 | 3281 | 3272 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1280-1024 | end_to_end | 0.000599 | 0.000563 | 2696 | 2532 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1280-1024 | hash | 0.000599 | 0.000563 | 2696 | 2532 | 90 |
| hash-30 | ZC-DM | ZC-DM-1280-512 | end_to_end | 0.000160 | 0.000160 | 722 | 719 | 90 |
| hash-30 | ZC-DM | ZC-DM-1280-512 | hash | 0.000160 | 0.000160 | 722 | 719 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1280-768 | end_to_end | 0.000340 | 0.000338 | 1528 | 1519 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1280-768 | hash | 0.000340 | 0.000338 | 1528 | 1519 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-1024 | end_to_end | 0.000418 | 0.000417 | 1881 | 1877 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-1024 | hash | 0.000418 | 0.000417 | 1881 | 1877 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-512 | end_to_end | 0.000235 | 0.000232 | 1056 | 1042 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-512 | hash | 0.000235 | 0.000232 | 1056 | 1042 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-768 | end_to_end | 0.000238 | 0.000231 | 1073 | 1039 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-768 | hash | 0.000238 | 0.000231 | 1073 | 1039 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-1024 | end_to_end | 0.001182 | 0.001178 | 5317 | 5301 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-1024 | hash | 0.001182 | 0.001178 | 5317 | 5301 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-512 | end_to_end | 0.000603 | 0.000604 | 2716 | 2716 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-512 | hash | 0.000603 | 0.000604 | 2716 | 2716 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-768 | end_to_end | 0.000978 | 0.000970 | 4403 | 4363 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-768 | hash | 0.000978 | 0.000970 | 4403 | 4363 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-1024 | end_to_end | 0.001287 | 0.001288 | 5793 | 5794 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-1024 | hash | 0.001287 | 0.001288 | 5793 | 5794 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-512 | end_to_end | 0.000710 | 0.000698 | 3197 | 3142 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-512 | hash | 0.000710 | 0.000698 | 3197 | 3142 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-768 | end_to_end | 0.000909 | 0.000897 | 4091 | 4039 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-768 | hash | 0.000909 | 0.000897 | 4091 | 4039 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | end_to_end | 0.000595 | 0.000586 | 2678 | 2636 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | hash | 0.000595 | 0.000586 | 2678 | 2636 | 90 |
| hash-32 | ZC-EDMC | ZC-EDMC-1280-512 | end_to_end | 0.000172 | 0.000170 | 774 | 764 | 90 |
| hash-32 | ZC-EDMC | ZC-EDMC-1280-512 | hash | 0.000172 | 0.000170 | 774 | 764 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | end_to_end | 0.000355 | 0.000354 | 1597 | 1592 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | hash | 0.000355 | 0.000354 | 1597 | 1592 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | end_to_end | 0.000439 | 0.000436 | 1977 | 1963 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | hash | 0.000439 | 0.000436 | 1977 | 1963 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | end_to_end | 0.000246 | 0.000245 | 1107 | 1105 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | hash | 0.000246 | 0.000245 | 1107 | 1105 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | end_to_end | 0.000245 | 0.000242 | 1103 | 1088 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | hash | 0.000245 | 0.000242 | 1103 | 1088 | 90 |
| hash-33 | Thunder | Thunder-1024 | end_to_end | 0.000287 | 0.000281 | 1291 | 1264 | 90 |
| hash-33 | Thunder | Thunder-1024 | hash | 0.000287 | 0.000281 | 1291 | 1264 | 90 |
| hash-33 | Thunder | Thunder-512 | end_to_end | 0.000282 | 0.000282 | 1268 | 1269 | 90 |
| hash-33 | Thunder | Thunder-512 | hash | 0.000282 | 0.000282 | 1268 | 1269 | 90 |
| hash-33 | Thunder | Thunder-768 | end_to_end | 0.000279 | 0.000280 | 1255 | 1258 | 90 |
| hash-33 | Thunder | Thunder-768 | hash | 0.000279 | 0.000280 | 1255 | 1258 | 90 |
| hash-33 | Thunder | Thunder-XOF-256 | end_to_end | 0.000291 | 0.000290 | 1312 | 1307 | 90 |
| hash-33 | Thunder | Thunder-XOF-256 | hash | 0.000291 | 0.000290 | 1312 | 1307 | 90 |
| hash-33 | Thunder | Thunder-XOF-384 | end_to_end | 0.000290 | 0.000290 | 1305 | 1304 | 90 |
| hash-33 | Thunder | Thunder-XOF-384 | hash | 0.000290 | 0.000290 | 1305 | 1304 | 90 |
| hash-33 | Thunder | Thunder-XOF-512 | end_to_end | 0.000292 | 0.000289 | 1316 | 1301 | 90 |
| hash-33 | Thunder | Thunder-XOF-512 | hash | 0.000292 | 0.000289 | 1316 | 1301 | 90 |
| hash-34 | WChain Hash Function | WChain-V1-512 | end_to_end | 0.000250 | 0.000247 | 1125 | 1113 | 90 |
| hash-34 | WChain Hash Function | WChain-V1-512 | hash | 0.000250 | 0.000247 | 1125 | 1113 | 90 |
| hash-34 | WChain Hash Function | WChain-V2-1024 | end_to_end | 0.000886 | 0.000837 | 3989 | 3766 | 90 |
| hash-34 | WChain Hash Function | WChain-V2-1024 | hash | 0.000886 | 0.000837 | 3989 | 3766 | 90 |
| hash-35 | Wish Hash Function | Wish1024 | end_to_end | 0.001235 | 0.001209 | 5558 | 5441 | 90 |
| hash-35 | Wish Hash Function | Wish1024 | hash | 0.001235 | 0.001209 | 5558 | 5441 | 90 |
| hash-35 | Wish Hash Function | Wish512 | end_to_end | 0.000800 | 0.000750 | 3602 | 3375 | 90 |
| hash-35 | Wish Hash Function | Wish512 | hash | 0.000800 | 0.000750 | 3602 | 3375 | 90 |

## kem

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | 均值 cycles（估算） | 中位数 cycles（估算） | N |
|---|---|---|---|---:|---:|---:|---:|---:|
| kem-01 | Aigis-Enc+ | Aigis-enc1 | decaps | 0.033373 | 0.031313 | 150177 | 140909 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | encaps | 0.030694 | 0.028875 | 138121 | 129938 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | end_to_end | 0.092365 | 0.088437 | 415642 | 397967 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | keygen | 0.028299 | 0.026417 | 127344 | 118877 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | decaps | 0.050490 | 0.048709 | 227204 | 219188 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | encaps | 0.043826 | 0.041729 | 197217 | 187781 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | end_to_end | 0.132311 | 0.126959 | 595398 | 571313 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | keygen | 0.037995 | 0.035667 | 170977 | 160502 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | decaps | 0.099381 | 0.095542 | 447216 | 429939 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | encaps | 0.092086 | 0.086542 | 414387 | 389439 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | end_to_end | 0.271806 | 0.259770 | 1223125 | 1168965 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | keygen | 0.080338 | 0.076875 | 361521 | 345938 | 90 |
| kem-02 | Amoeba | Amoeba128 | decaps | 0.031879 | 0.031563 | 143456 | 142031 | 90 |
| kem-02 | Amoeba | Amoeba128 | encaps | 0.029241 | 0.028416 | 131583 | 127872 | 90 |
| kem-02 | Amoeba | Amoeba128 | end_to_end | 0.081623 | 0.080208 | 367305 | 360936 | 90 |
| kem-02 | Amoeba | Amoeba128 | keygen | 0.020503 | 0.019875 | 92265 | 89438 | 90 |
| kem-02 | Amoeba | Amoeba192 | decaps | 0.045255 | 0.044395 | 203646 | 199780 | 90 |
| kem-02 | Amoeba | Amoeba192 | encaps | 0.039806 | 0.039813 | 179127 | 179156 | 90 |
| kem-02 | Amoeba | Amoeba192 | end_to_end | 0.113171 | 0.112626 | 509268 | 506815 | 90 |
| kem-02 | Amoeba | Amoeba192 | keygen | 0.028110 | 0.027625 | 126496 | 124313 | 90 |
| kem-02 | Amoeba | Amoeba256 | decaps | 0.054232 | 0.053521 | 244044 | 240845 | 90 |
| kem-02 | Amoeba | Amoeba256 | encaps | 0.046692 | 0.046437 | 210114 | 208967 | 90 |
| kem-02 | Amoeba | Amoeba256 | end_to_end | 0.134581 | 0.133562 | 605613 | 601029 | 90 |
| kem-02 | Amoeba | Amoeba256 | keygen | 0.033657 | 0.033250 | 151455 | 149625 | 90 |
| kem-02 | Amoeba | Amoeba384 | decaps | 0.079792 | 0.079812 | 359062 | 359156 | 90 |
| kem-02 | Amoeba | Amoeba384 | encaps | 0.069755 | 0.069041 | 313896 | 310685 | 90 |
| kem-02 | Amoeba | Amoeba384 | end_to_end | 0.199461 | 0.199083 | 897575 | 895874 | 90 |
| kem-02 | Amoeba | Amoeba384 | keygen | 0.049915 | 0.049854 | 224617 | 224343 | 90 |
| kem-02 | Amoeba | Amoeba512 | decaps | 0.110372 | 0.107479 | 496673 | 483656 | 90 |
| kem-02 | Amoeba | Amoeba512 | encaps | 0.096776 | 0.091646 | 435492 | 412407 | 90 |
| kem-02 | Amoeba | Amoeba512 | end_to_end | 0.275772 | 0.265729 | 1240973 | 1195781 | 90 |
| kem-02 | Amoeba | Amoeba512 | keygen | 0.068624 | 0.065062 | 308808 | 292779 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-128 | decaps | 7.469332 | 7.454605 | 33611994 | 33545720 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-128 | encaps | 3.574003 | 3.551479 | 16083013 | 15981656 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-128 | end_to_end | 15.064917 | 15.032792 | 67792125 | 67647564 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-128 | keygen | 4.021582 | 4.012520 | 18097118 | 18056342 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-256 | decaps | 20.942347 | 20.872312 | 94240560 | 93925406 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-256 | encaps | 8.968513 | 8.934333 | 40358310 | 40204499 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-256 | end_to_end | 45.150718 | 44.958876 | 203178229 | 202314942 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-256 | keygen | 15.239857 | 15.185666 | 68579358 | 68335499 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-384 | decaps | 43.093592 | 42.792437 | 193921162 | 192565969 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-384 | encaps | 19.628770 | 19.537230 | 88329465 | 87917533 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-384 | end_to_end | 98.876390 | 98.421583 | 444943757 | 442897124 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-384 | keygen | 36.154029 | 35.936166 | 162693129 | 161712749 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-512 | decaps | 59.567071 | 59.210687 | 268051821 | 266448094 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-512 | encaps | 28.596458 | 28.422292 | 128684062 | 127900312 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-512 | end_to_end | 153.387824 | 152.311542 | 690245206 | 685401939 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-512 | keygen | 65.224294 | 64.648583 | 293509323 | 290918624 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_128 | decaps | 0.766712 | 0.761730 | 3450202 | 3427783 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_128 | encaps | 0.200047 | 0.199458 | 900213 | 897563 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_128 | end_to_end | 1.082184 | 1.076125 | 4869830 | 4842563 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_128 | keygen | 0.115426 | 0.114479 | 519415 | 515156 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_256 | decaps | 3.023934 | 2.984875 | 13607704 | 13431938 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_256 | encaps | 0.781494 | 0.764625 | 3516721 | 3440813 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_256 | end_to_end | 4.178709 | 4.117501 | 18804190 | 18528752 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_256 | keygen | 0.373281 | 0.362397 | 1679765 | 1630784 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_384 | decaps | 7.420287 | 7.269626 | 33391292 | 32713315 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_384 | encaps | 1.901836 | 1.816333 | 8558261 | 8173499 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_384 | end_to_end | 10.377078 | 10.073604 | 46696850 | 45331218 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_384 | keygen | 1.054955 | 0.976146 | 4747298 | 4392657 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_512 | decaps | 16.289963 | 16.126771 | 73304833 | 72570470 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_512 | encaps | 4.396096 | 4.337833 | 19782431 | 19520251 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_512 | end_to_end | 23.381897 | 23.135375 | 105218536 | 104109185 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_512 | keygen | 2.695838 | 2.634375 | 12131271 | 11854688 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_128 | decaps | 7.672494 | 7.688396 | 34526223 | 34597782 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_128 | encaps | 0.046711 | 0.045812 | 210200 | 206154 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_128 | end_to_end | 10.122424 | 10.105958 | 45550908 | 45476811 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_128 | keygen | 2.403219 | 2.404500 | 10814485 | 10820250 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_256 | decaps | 35.988871 | 35.907250 | 161949921 | 161582625 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_256 | encaps | 0.177478 | 0.175521 | 798650 | 789845 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_256 | end_to_end | 62.326143 | 62.256604 | 280467642 | 280154718 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_256 | keygen | 26.159794 | 26.230271 | 117719071 | 118036220 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_512 | decaps | 274.728302 | 274.196875 | 1236277361 | 1233885938 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_512 | encaps | 1.064285 | 1.045459 | 4789283 | 4704563 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_512 | end_to_end | 643.543176 | 643.035729 | 2895944294 | 2893660778 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_512 | keygen | 367.750589 | 367.637355 | 1654877650 | 1654368095 | 90 |
| kem-06 | BRA | BRA-128 | decaps | 0.620379 | 0.608333 | 2791707 | 2737501 | 30 |
| kem-06 | BRA | BRA-128 | encaps | 0.164301 | 0.161729 | 739356 | 727783 | 30 |
| kem-06 | BRA | BRA-128 | end_to_end | 0.888796 | 0.883542 | 3999582 | 3975937 | 30 |
| kem-06 | BRA | BRA-128 | keygen | 0.104115 | 0.103730 | 468519 | 466783 | 30 |
| kem-06 | BRA | BRA-256 | decaps | 1.014451 | 0.996542 | 4565031 | 4484437 | 30 |
| kem-06 | BRA | BRA-256 | encaps | 0.280540 | 0.263541 | 1262432 | 1185937 | 30 |
| kem-06 | BRA | BRA-256 | end_to_end | 1.469661 | 1.452626 | 6613476 | 6536815 | 30 |
| kem-06 | BRA | BRA-256 | keygen | 0.174670 | 0.169563 | 786013 | 763034 | 30 |
| kem-06 | BRA | BRA-512 | decaps | 1.812418 | 1.794312 | 8155880 | 8074406 | 30 |
| kem-06 | BRA | BRA-512 | encaps | 0.458685 | 0.451479 | 2064081 | 2031658 | 30 |
| kem-06 | BRA | BRA-512 | end_to_end | 2.571004 | 2.540979 | 11569517 | 11434406 | 30 |
| kem-06 | BRA | BRA-512 | keygen | 0.299901 | 0.287916 | 1349556 | 1295624 | 30 |
| kem-07 | BRQC | BRQC-128 | decaps | 0.507425 | 0.494000 | 2283413 | 2223000 | 30 |
| kem-07 | BRQC | BRQC-128 | encaps | 0.178100 | 0.175313 | 801450 | 788906 | 30 |
| kem-07 | BRQC | BRQC-128 | end_to_end | 0.788358 | 0.777042 | 3547612 | 3496687 | 30 |
| kem-07 | BRQC | BRQC-128 | keygen | 0.102833 | 0.101166 | 462749 | 455249 | 30 |
| kem-07 | BRQC | BRQC-256 | decaps | 1.079254 | 1.074958 | 4856644 | 4837313 | 30 |
| kem-07 | BRQC | BRQC-256 | encaps | 0.334722 | 0.335021 | 1506250 | 1507595 | 30 |
| kem-07 | BRQC | BRQC-256 | end_to_end | 1.607474 | 1.599084 | 7233631 | 7195878 | 30 |
| kem-07 | BRQC | BRQC-256 | keygen | 0.193497 | 0.188812 | 870737 | 849656 | 30 |
| kem-07 | BRQC | BRQC-512 | decaps | 4.167601 | 4.110792 | 18754206 | 18498564 | 30 |
| kem-07 | BRQC | BRQC-512 | encaps | 0.916051 | 0.865895 | 4122232 | 3896530 | 30 |
| kem-07 | BRQC | BRQC-512 | end_to_end | 5.628872 | 5.459125 | 25329925 | 24566063 | 30 |
| kem-07 | BRQC | BRQC-512 | keygen | 0.545219 | 0.506250 | 2453487 | 2278123 | 30 |
| kem-08 | BW-KEM | BW_KEM_C128 | decaps | 0.027471 | 0.027334 | 123619 | 123001 | 90 |
| kem-08 | BW-KEM | BW_KEM_C128 | encaps | 0.023012 | 0.022709 | 103552 | 102191 | 90 |
| kem-08 | BW-KEM | BW_KEM_C128 | end_to_end | 0.073588 | 0.071688 | 331144 | 322596 | 90 |
| kem-08 | BW-KEM | BW_KEM_C128 | keygen | 0.023105 | 0.021416 | 103973 | 96374 | 90 |
| kem-08 | BW-KEM | BW_KEM_C256 | decaps | 0.099650 | 0.102084 | 448425 | 459376 | 90 |
| kem-08 | BW-KEM | BW_KEM_C256 | encaps | 0.079943 | 0.082437 | 359742 | 370969 | 90 |
| kem-08 | BW-KEM | BW_KEM_C256 | end_to_end | 0.255928 | 0.263125 | 1151677 | 1184063 | 90 |
| kem-08 | BW-KEM | BW_KEM_C256 | keygen | 0.076336 | 0.077104 | 343511 | 346968 | 90 |
| kem-08 | BW-KEM | BW_KEM_C512 | decaps | 0.163740 | 0.163875 | 736831 | 737438 | 90 |
| kem-08 | BW-KEM | BW_KEM_C512 | encaps | 0.130814 | 0.130729 | 588663 | 588283 | 90 |
| kem-08 | BW-KEM | BW_KEM_C512 | end_to_end | 0.421407 | 0.421541 | 1896333 | 1896937 | 90 |
| kem-08 | BW-KEM | BW_KEM_C512 | keygen | 0.126853 | 0.127250 | 570840 | 572625 | 90 |
| kem-09 | CheetahKEM | Cheetah128 | decaps | 0.034960 | 0.034417 | 157319 | 154877 | 90 |
| kem-09 | CheetahKEM | Cheetah128 | encaps | 0.030656 | 0.029834 | 137950 | 134253 | 90 |
| kem-09 | CheetahKEM | Cheetah128 | end_to_end | 0.088743 | 0.086875 | 399344 | 390938 | 90 |
| kem-09 | CheetahKEM | Cheetah128 | keygen | 0.023128 | 0.022291 | 104075 | 100312 | 90 |
| kem-09 | CheetahKEM | Cheetah256 | decaps | 0.112771 | 0.119083 | 507471 | 535874 | 90 |
| kem-09 | CheetahKEM | Cheetah256 | encaps | 0.099219 | 0.104958 | 446486 | 472311 | 90 |
| kem-09 | CheetahKEM | Cheetah256 | end_to_end | 0.294705 | 0.311374 | 1326171 | 1401183 | 90 |
| kem-09 | CheetahKEM | Cheetah256 | keygen | 0.082714 | 0.086980 | 372215 | 391408 | 90 |
| kem-09 | CheetahKEM | Cheetah384 | decaps | 0.200376 | 0.201542 | 901692 | 906937 | 90 |
| kem-09 | CheetahKEM | Cheetah384 | encaps | 0.179781 | 0.181375 | 809017 | 816188 | 90 |
| kem-09 | CheetahKEM | Cheetah384 | end_to_end | 0.537168 | 0.541749 | 2417258 | 2437873 | 90 |
| kem-09 | CheetahKEM | Cheetah384 | keygen | 0.157011 | 0.158583 | 706550 | 713624 | 90 |
| kem-09 | CheetahKEM | Cheetah512 | decaps | 0.262932 | 0.281166 | 1183196 | 1265247 | 90 |
| kem-09 | CheetahKEM | Cheetah512 | encaps | 0.238655 | 0.254875 | 1073946 | 1146940 | 90 |
| kem-09 | CheetahKEM | Cheetah512 | end_to_end | 0.717044 | 0.766541 | 3226700 | 3449437 | 90 |
| kem-09 | CheetahKEM | Cheetah512 | keygen | 0.215457 | 0.228979 | 969558 | 1030406 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | decaps | 1.098719 | 1.100666 | 4944237 | 4952999 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | encaps | 0.418529 | 0.413229 | 1883381 | 1859533 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | end_to_end | 1.781436 | 1.779562 | 8016463 | 8008027 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | keygen | 0.264188 | 0.257688 | 1188844 | 1159596 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | decaps | 1.975193 | 1.976541 | 8888368 | 8894437 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | encaps | 0.734500 | 0.740437 | 3305250 | 3331969 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | end_to_end | 3.186666 | 3.184020 | 14339999 | 14328092 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | keygen | 0.476974 | 0.481438 | 2146381 | 2166469 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | decaps | 6.566579 | 6.557459 | 29549607 | 29508563 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | encaps | 2.216350 | 2.195500 | 9973575 | 9879750 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | end_to_end | 10.230010 | 10.229626 | 46035045 | 46033315 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | keygen | 1.447081 | 1.439271 | 6511863 | 6476720 | 30 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | decaps | 0.015210 | 0.014875 | 68446 | 66938 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | encaps | 0.015437 | 0.014646 | 69469 | 65909 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | end_to_end | 0.046790 | 0.046000 | 210554 | 207002 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | keygen | 0.016142 | 0.015521 | 72640 | 69845 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | decaps | 0.039088 | 0.038416 | 175898 | 172872 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | encaps | 0.038723 | 0.038041 | 174252 | 171187 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | end_to_end | 0.119833 | 0.117958 | 539248 | 530813 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | keygen | 0.042022 | 0.040855 | 189098 | 183845 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | decaps | 0.057384 | 0.056563 | 258227 | 254531 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | encaps | 0.053226 | 0.052459 | 239519 | 236066 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | end_to_end | 0.161866 | 0.159729 | 728396 | 718781 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | keygen | 0.051256 | 0.050146 | 230650 | 225657 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | decaps | 0.083277 | 0.080896 | 374746 | 364032 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | encaps | 0.076919 | 0.076958 | 346137 | 346311 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | end_to_end | 0.240736 | 0.237500 | 1083310 | 1068748 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | keygen | 0.080539 | 0.079187 | 362427 | 356344 | 90 |
| kem-12 | CTL Algorithm | CTL-257-512 | decaps | 0.027257 | 0.027209 | 122658 | 122438 | 90 |
| kem-12 | CTL Algorithm | CTL-257-512 | encaps | 0.005999 | 0.005666 | 26994 | 25499 | 90 |
| kem-12 | CTL Algorithm | CTL-257-512 | end_to_end | 2.464855 | 2.355939 | 11091846 | 10601726 | 90 |
| kem-12 | CTL Algorithm | CTL-257-512 | keygen | 2.431599 | 2.318001 | 10942194 | 10431002 | 90 |
| kem-12 | CTL Algorithm | CTL-3329-2048 | decaps | 1.290778 | 1.286125 | 5808500 | 5787563 | 30 |
| kem-12 | CTL Algorithm | CTL-3329-2048 | encaps | 0.439604 | 0.430708 | 1978218 | 1938188 | 30 |
| kem-12 | CTL Algorithm | CTL-3329-2048 | end_to_end | 393.073576 | 357.427312 | 1768831093 | 1608422904 | 30 |
| kem-12 | CTL Algorithm | CTL-3329-2048 | keygen | 391.343194 | 355.677104 | 1761044375 | 1600546966 | 30 |
| kem-12 | CTL Algorithm | CTL-769-1024 | decaps | 0.046897 | 0.047251 | 211036 | 212627 | 90 |
| kem-12 | CTL Algorithm | CTL-769-1024 | encaps | 0.009300 | 0.008791 | 41850 | 39562 | 90 |
| kem-12 | CTL Algorithm | CTL-769-1024 | end_to_end | 12.056196 | 10.207959 | 54252881 | 45935813 | 90 |
| kem-12 | CTL Algorithm | CTL-769-1024 | keygen | 11.999999 | 10.149938 | 53999996 | 45674719 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | decaps | 0.010353 | 0.010479 | 46587 | 47156 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | encaps | 0.010261 | 0.010209 | 46175 | 45938 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | end_to_end | 0.031489 | 0.031521 | 141700 | 141845 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | keygen | 0.010875 | 0.010812 | 48938 | 48656 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | decaps | 0.026258 | 0.025646 | 118161 | 115407 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | encaps | 0.026126 | 0.025250 | 117569 | 113625 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | end_to_end | 0.081675 | 0.079084 | 367538 | 355876 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | keygen | 0.029291 | 0.028417 | 131809 | 127877 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | decaps | 0.052453 | 0.051605 | 236040 | 232220 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | encaps | 0.048871 | 0.048208 | 219919 | 216936 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | end_to_end | 0.148722 | 0.147020 | 669250 | 661592 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | keygen | 0.047398 | 0.046896 | 213292 | 211032 | 90 |
| kem-14 | DTRU | DTRU-1024 | decaps | 0.040513 | 0.039813 | 182308 | 179156 | 90 |
| kem-14 | DTRU | DTRU-1024 | encaps | 0.018392 | 0.018395 | 82764 | 82780 | 90 |
| kem-14 | DTRU | DTRU-1024 | end_to_end | 0.092769 | 0.091730 | 417462 | 412783 | 90 |
| kem-14 | DTRU | DTRU-1024 | keygen | 0.033864 | 0.034020 | 152389 | 153092 | 90 |
| kem-14 | DTRU | DTRU-1024-PACK_PK | decaps | 0.051885 | 0.052854 | 233483 | 237845 | 90 |
| kem-14 | DTRU | DTRU-1024-PACK_PK | encaps | 0.026160 | 0.026750 | 117721 | 120375 | 90 |
| kem-14 | DTRU | DTRU-1024-PACK_PK | end_to_end | 0.118069 | 0.122104 | 531312 | 549468 | 90 |
| kem-14 | DTRU | DTRU-1024-PACK_PK | keygen | 0.040024 | 0.041521 | 180108 | 186845 | 90 |
| kem-14 | DTRU | DTRU-1536 | decaps | 0.072467 | 0.074416 | 326100 | 334874 | 90 |
| kem-14 | DTRU | DTRU-1536 | encaps | 0.031840 | 0.032709 | 143279 | 147191 | 90 |
| kem-14 | DTRU | DTRU-1536 | end_to_end | 0.154735 | 0.159938 | 696306 | 719721 | 90 |
| kem-14 | DTRU | DTRU-1536 | keygen | 0.050428 | 0.052709 | 226927 | 237191 | 90 |
| kem-14 | DTRU | DTRU-1536-PACK_PK | decaps | 0.081820 | 0.082188 | 368192 | 369846 | 90 |
| kem-14 | DTRU | DTRU-1536-PACK_PK | encaps | 0.039916 | 0.040250 | 179621 | 181125 | 90 |
| kem-14 | DTRU | DTRU-1536-PACK_PK | end_to_end | 0.175665 | 0.177396 | 790491 | 798282 | 90 |
| kem-14 | DTRU | DTRU-1536-PACK_PK | keygen | 0.053929 | 0.055021 | 242679 | 247595 | 90 |
| kem-14 | DTRU | DTRU-2048 | decaps | 0.085528 | 0.084396 | 384875 | 379782 | 90 |
| kem-14 | DTRU | DTRU-2048 | encaps | 0.037205 | 0.036563 | 167423 | 164534 | 90 |
| kem-14 | DTRU | DTRU-2048 | end_to_end | 0.193328 | 0.191812 | 869977 | 863156 | 90 |
| kem-14 | DTRU | DTRU-2048 | keygen | 0.070595 | 0.070333 | 317679 | 316499 | 90 |
| kem-14 | DTRU | DTRU-2048-PACK_PK | decaps | 0.112693 | 0.117730 | 507117 | 529783 | 90 |
| kem-14 | DTRU | DTRU-2048-PACK_PK | encaps | 0.054658 | 0.057520 | 245960 | 258842 | 90 |
| kem-14 | DTRU | DTRU-2048-PACK_PK | end_to_end | 0.254806 | 0.267209 | 1146627 | 1202438 | 90 |
| kem-14 | DTRU | DTRU-2048-PACK_PK | keygen | 0.087456 | 0.091521 | 393550 | 411842 | 90 |
| kem-14 | DTRU | DTRU-648 | decaps | 0.028053 | 0.028520 | 126238 | 128342 | 90 |
| kem-14 | DTRU | DTRU-648 | encaps | 0.012757 | 0.013000 | 57406 | 58500 | 90 |
| kem-14 | DTRU | DTRU-648 | end_to_end | 0.068293 | 0.069791 | 307317 | 314062 | 90 |
| kem-14 | DTRU | DTRU-648 | keygen | 0.027483 | 0.027667 | 123673 | 124502 | 90 |
| kem-14 | DTRU | DTRU-648-PACK_PK | decaps | 0.035684 | 0.036188 | 160579 | 162846 | 90 |
| kem-14 | DTRU | DTRU-648-PACK_PK | encaps | 0.018079 | 0.018292 | 81354 | 82314 | 90 |
| kem-14 | DTRU | DTRU-648-PACK_PK | end_to_end | 0.087086 | 0.089147 | 391887 | 401159 | 90 |
| kem-14 | DTRU | DTRU-648-PACK_PK | keygen | 0.033323 | 0.033959 | 149954 | 152813 | 90 |
| kem-14 | DTRU | DTRU-768 | decaps | 0.036860 | 0.036626 | 165869 | 164815 | 90 |
| kem-14 | DTRU | DTRU-768 | encaps | 0.017778 | 0.017875 | 80000 | 80438 | 90 |
| kem-14 | DTRU | DTRU-768 | end_to_end | 0.087619 | 0.087501 | 394287 | 393752 | 90 |
| kem-14 | DTRU | DTRU-768 | keygen | 0.032982 | 0.032563 | 148419 | 146534 | 90 |
| kem-14 | DTRU | DTRU-768-PACK_PK | decaps | 0.051849 | 0.050459 | 233321 | 227063 | 90 |
| kem-14 | DTRU | DTRU-768-PACK_PK | encaps | 0.026957 | 0.026292 | 121306 | 118314 | 90 |
| kem-14 | DTRU | DTRU-768-PACK_PK | end_to_end | 0.121986 | 0.119355 | 548936 | 537095 | 90 |
| kem-14 | DTRU | DTRU-768-PACK_PK | keygen | 0.043180 | 0.042291 | 194308 | 190310 | 90 |
| kem-14 | DTRU | DTRU-Light | decaps | 0.021757 | 0.021791 | 97906 | 98062 | 90 |
| kem-14 | DTRU | DTRU-Light | encaps | 0.010130 | 0.010104 | 45585 | 45468 | 90 |
| kem-14 | DTRU | DTRU-Light | end_to_end | 0.044890 | 0.044729 | 202004 | 201281 | 90 |
| kem-14 | DTRU | DTRU-Light | keygen | 0.013003 | 0.012875 | 58513 | 57938 | 90 |
| kem-14 | DTRU | DTRU-Prime | decaps | 0.047975 | 0.047563 | 215890 | 214031 | 90 |
| kem-14 | DTRU | DTRU-Prime | encaps | 0.021759 | 0.021687 | 97917 | 97592 | 90 |
| kem-14 | DTRU | DTRU-Prime | end_to_end | 1.912057 | 1.927521 | 8604257 | 8673842 | 90 |
| kem-14 | DTRU | DTRU-Prime | keygen | 1.842322 | 1.855250 | 8290450 | 8348625 | 90 |
| kem-15 | FLIT | FLIT128_REF | decaps | 0.012929 | 0.013084 | 58181 | 58876 | 30 |
| kem-15 | FLIT | FLIT128_REF | encaps | 0.012501 | 0.012292 | 56256 | 55314 | 30 |
| kem-15 | FLIT | FLIT128_REF | end_to_end | 0.040883 | 0.038896 | 183975 | 175032 | 30 |
| kem-15 | FLIT | FLIT128_REF | keygen | 0.015453 | 0.013480 | 69538 | 60658 | 30 |
| kem-15 | FLIT | FLIT256_REF | decaps | 0.021378 | 0.020855 | 96200 | 93845 | 30 |
| kem-15 | FLIT | FLIT256_REF | encaps | 0.020156 | 0.019270 | 90700 | 86717 | 30 |
| kem-15 | FLIT | FLIT256_REF | end_to_end | 0.071364 | 0.070125 | 321137 | 315563 | 30 |
| kem-15 | FLIT | FLIT256_REF | keygen | 0.029831 | 0.027228 | 134237 | 122528 | 30 |
| kem-15 | FLIT | FLIT512_REF | decaps | 0.074058 | 0.073313 | 333262 | 329909 | 30 |
| kem-15 | FLIT | FLIT512_REF | encaps | 0.069365 | 0.069083 | 312144 | 310874 | 30 |
| kem-15 | FLIT | FLIT512_REF | end_to_end | 0.244687 | 0.243480 | 1101093 | 1095658 | 30 |
| kem-15 | FLIT | FLIT512_REF | keygen | 0.101264 | 0.097708 | 455687 | 439686 | 30 |
| kem-16 | HARE | HARE-128-kr | decaps | 0.446068 | 0.448250 | 2007306 | 2017123 | 90 |
| kem-16 | HARE | HARE-128-kr | encaps | 0.253903 | 0.256563 | 1142565 | 1154534 | 90 |
| kem-16 | HARE | HARE-128-kr | end_to_end | 0.766656 | 0.765563 | 3449952 | 3445034 | 90 |
| kem-16 | HARE | HARE-128-kr | keygen | 0.066685 | 0.065229 | 300081 | 293531 | 90 |
| kem-16 | HARE | HARE-256-kr | decaps | 1.330397 | 1.328124 | 5986785 | 5976560 | 90 |
| kem-16 | HARE | HARE-256-kr | encaps | 0.689390 | 0.686979 | 3102254 | 3091406 | 90 |
| kem-16 | HARE | HARE-256-kr | end_to_end | 2.229633 | 2.221105 | 10033350 | 9994973 | 90 |
| kem-16 | HARE | HARE-256-kr | keygen | 0.209847 | 0.205584 | 944311 | 925128 | 90 |
| kem-16 | HARE | HARE-384-kr | decaps | 3.066202 | 3.062021 | 13797910 | 13779092 | 90 |
| kem-16 | HARE | HARE-384-kr | encaps | 1.700307 | 1.692249 | 7651383 | 7615123 | 90 |
| kem-16 | HARE | HARE-384-kr | end_to_end | 5.334274 | 5.313522 | 24004233 | 23910847 | 90 |
| kem-16 | HARE | HARE-384-kr | keygen | 0.567764 | 0.559958 | 2554940 | 2519811 | 90 |
| kem-16 | HARE | HARE-512-kr | decaps | 6.191682 | 6.149167 | 27862569 | 27671249 | 90 |
| kem-16 | HARE | HARE-512-kr | encaps | 3.622891 | 3.608416 | 16303008 | 16237874 | 90 |
| kem-16 | HARE | HARE-512-kr | end_to_end | 11.201683 | 11.114937 | 50407573 | 50017219 | 90 |
| kem-16 | HARE | HARE-512-kr | keygen | 1.387110 | 1.372562 | 6241996 | 6176531 | 90 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | decaps | 15.776014 | 15.802291 | 70992062 | 71110312 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | encaps | 1.882299 | 1.878917 | 8470344 | 8455124 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | end_to_end | 32.927911 | 32.529812 | 148175599 | 146384156 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | keygen | 15.269599 | 14.660708 | 68713194 | 65973186 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | decaps | 36.152594 | 35.481271 | 162686675 | 159665720 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | encaps | 5.816638 | 5.754979 | 26174869 | 25897406 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | end_to_end | 75.682089 | 74.656186 | 340569399 | 335952839 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | keygen | 33.712857 | 32.641875 | 151707855 | 146888438 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | decaps | 64.155738 | 62.982959 | 288700819 | 283423313 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | encaps | 11.983353 | 11.938584 | 53925087 | 53723626 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | end_to_end | 135.149168 | 133.458647 | 608171256 | 600563909 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | keygen | 59.010078 | 58.015729 | 265545350 | 261070781 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | decaps | 290.636846 | 288.111541 | 1307865806 | 1296501937 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | encaps | 81.356230 | 80.406563 | 366103037 | 361829531 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | end_to_end | 707.835914 | 703.958125 | 3185261611 | 3167811565 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | keygen | 335.842837 | 332.922770 | 1511292768 | 1498152467 | 30 |
| kem-18 | LoongKEM | Loong128 | decaps | 0.566646 | 0.561145 | 2549906 | 2525155 | 90 |
| kem-18 | LoongKEM | Loong128 | encaps | 0.554599 | 0.551188 | 2495696 | 2480346 | 90 |
| kem-18 | LoongKEM | Loong128 | end_to_end | 1.667856 | 1.656271 | 7505353 | 7453220 | 90 |
| kem-18 | LoongKEM | Loong128 | keygen | 0.546611 | 0.542917 | 2459750 | 2443124 | 90 |
| kem-18 | LoongKEM | Loong256 | decaps | 1.194603 | 1.187583 | 5375713 | 5344124 | 90 |
| kem-18 | LoongKEM | Loong256 | encaps | 1.163944 | 1.156167 | 5237750 | 5202749 | 90 |
| kem-18 | LoongKEM | Loong256 | end_to_end | 3.498481 | 3.486874 | 15743166 | 15690935 | 90 |
| kem-18 | LoongKEM | Loong256 | keygen | 1.139934 | 1.133667 | 5129704 | 5101502 | 90 |
| kem-18 | LoongKEM | Loong384 | decaps | 2.220342 | 2.202917 | 9991538 | 9913127 | 90 |
| kem-18 | LoongKEM | Loong384 | encaps | 2.164945 | 2.158562 | 9742254 | 9713531 | 90 |
| kem-18 | LoongKEM | Loong384 | end_to_end | 6.485204 | 6.455958 | 29183418 | 29051813 | 90 |
| kem-18 | LoongKEM | Loong384 | keygen | 2.099917 | 2.085396 | 9449627 | 9384280 | 90 |
| kem-18 | LoongKEM | Loong512 | decaps | 3.895385 | 3.889708 | 17529231 | 17503686 | 90 |
| kem-18 | LoongKEM | Loong512 | encaps | 3.775018 | 3.774563 | 16987581 | 16985531 | 90 |
| kem-18 | LoongKEM | Loong512 | end_to_end | 11.356106 | 11.353521 | 51102477 | 51090845 | 90 |
| kem-18 | LoongKEM | Loong512 | keygen | 3.685703 | 3.675458 | 16585665 | 16539561 | 90 |
| kem-19 | Lore | Lore-SHAKE-L1 | decaps | 0.021181 | 0.019959 | 95313 | 89813 | 30 |
| kem-19 | Lore | Lore-SHAKE-L1 | encaps | 0.016731 | 0.016333 | 75288 | 73499 | 30 |
| kem-19 | Lore | Lore-SHAKE-L1 | end_to_end | 0.046849 | 0.045124 | 210819 | 203060 | 30 |
| kem-19 | Lore | Lore-SHAKE-L1 | keygen | 0.008937 | 0.008729 | 40219 | 39283 | 30 |
| kem-19 | Lore | Lore-SHAKE-L2 | decaps | 0.065994 | 0.065272 | 296975 | 293722 | 30 |
| kem-19 | Lore | Lore-SHAKE-L2 | encaps | 0.049826 | 0.049167 | 224219 | 221249 | 30 |
| kem-19 | Lore | Lore-SHAKE-L2 | end_to_end | 0.148655 | 0.146980 | 668950 | 661408 | 30 |
| kem-19 | Lore | Lore-SHAKE-L2 | keygen | 0.032835 | 0.032438 | 147756 | 145969 | 30 |
| kem-19 | Lore | Lore-SHAKE-L3 | decaps | 0.115874 | 0.112958 | 521432 | 508311 | 30 |
| kem-19 | Lore | Lore-SHAKE-L3 | encaps | 0.097078 | 0.094730 | 436850 | 426283 | 30 |
| kem-19 | Lore | Lore-SHAKE-L3 | end_to_end | 0.284695 | 0.277480 | 1281126 | 1248660 | 30 |
| kem-19 | Lore | Lore-SHAKE-L3 | keygen | 0.071743 | 0.069812 | 322844 | 314156 | 30 |
| kem-19 | Lore | Lore-SHAKE-L4 | decaps | 0.226317 | 0.210958 | 1018425 | 949313 | 30 |
| kem-19 | Lore | Lore-SHAKE-L4 | encaps | 0.182730 | 0.176729 | 822287 | 795281 | 30 |
| kem-19 | Lore | Lore-SHAKE-L4 | end_to_end | 0.537118 | 0.516813 | 2417031 | 2325661 | 30 |
| kem-19 | Lore | Lore-SHAKE-L4 | keygen | 0.128071 | 0.124833 | 576319 | 561749 | 30 |
| kem-19 | Lore | Lore-SM3-L1 | decaps | 0.045672 | 0.044687 | 205525 | 201092 | 30 |
| kem-19 | Lore | Lore-SM3-L1 | encaps | 0.044099 | 0.040729 | 198444 | 183281 | 30 |
| kem-19 | Lore | Lore-SM3-L1 | end_to_end | 0.116620 | 0.111168 | 524788 | 500254 | 30 |
| kem-19 | Lore | Lore-SM3-L1 | keygen | 0.026849 | 0.025417 | 120819 | 114377 | 30 |
| kem-19 | Lore | Lore-SM3-L2 | decaps | 0.129431 | 0.120896 | 582438 | 544030 | 30 |
| kem-19 | Lore | Lore-SM3-L2 | encaps | 0.112280 | 0.112145 | 505262 | 504655 | 30 |
| kem-19 | Lore | Lore-SM3-L2 | end_to_end | 0.330615 | 0.321854 | 1487768 | 1448343 | 30 |
| kem-19 | Lore | Lore-SM3-L2 | keygen | 0.088904 | 0.088313 | 400069 | 397406 | 30 |
| kem-19 | Lore | Lore-SM3-L3 | decaps | 0.153557 | 0.147375 | 691006 | 663188 | 30 |
| kem-19 | Lore | Lore-SM3-L3 | encaps | 0.133226 | 0.127417 | 599518 | 573377 | 30 |
| kem-19 | Lore | Lore-SM3-L3 | end_to_end | 0.388475 | 0.373313 | 1748137 | 1679909 | 30 |
| kem-19 | Lore | Lore-SM3-L3 | keygen | 0.101692 | 0.099520 | 457613 | 447842 | 30 |
| kem-19 | Lore | Lore-SM3-L4 | decaps | 0.266940 | 0.262416 | 1201231 | 1180874 | 30 |
| kem-19 | Lore | Lore-SM3-L4 | encaps | 0.229446 | 0.226813 | 1032507 | 1020656 | 30 |
| kem-19 | Lore | Lore-SM3-L4 | end_to_end | 0.670775 | 0.659499 | 3018488 | 2967746 | 30 |
| kem-19 | Lore | Lore-SM3-L4 | keygen | 0.174389 | 0.170063 | 784750 | 765284 | 30 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-128 | decaps | 0.383281 | 0.381021 | 1724766 | 1714592 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-128 | encaps | 0.323267 | 0.318188 | 1454702 | 1431846 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-128 | end_to_end | 0.946519 | 0.937667 | 4259335 | 4219499 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-128 | keygen | 0.239970 | 0.240563 | 1079867 | 1082531 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-192 | decaps | 0.810311 | 0.792854 | 3646398 | 3567843 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-192 | encaps | 0.713509 | 0.705333 | 3210792 | 3173999 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-192 | end_to_end | 2.110166 | 2.102916 | 9495746 | 9463124 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-192 | keygen | 0.586346 | 0.584271 | 2638556 | 2629222 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-256 | decaps | 1.549458 | 1.533791 | 6972560 | 6902062 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-256 | encaps | 1.394081 | 1.390625 | 6273367 | 6257813 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-256 | end_to_end | 4.210463 | 4.202501 | 18947085 | 18911252 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-256 | keygen | 1.266924 | 1.242001 | 5701159 | 5589002 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-384 | decaps | 3.922031 | 3.820167 | 17649142 | 17190752 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-384 | encaps | 3.576186 | 3.550125 | 16092837 | 15975563 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-384 | end_to_end | 9.987720 | 9.832896 | 44944741 | 44248032 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-384 | keygen | 2.489503 | 2.456501 | 11202762 | 11054252 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-512 | decaps | 8.553730 | 8.416853 | 38491786 | 37875841 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-512 | encaps | 8.030465 | 7.906645 | 36137094 | 35579905 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-512 | end_to_end | 21.147237 | 20.845875 | 95162565 | 93806440 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-512 | keygen | 4.563041 | 4.474896 | 20533685 | 20137032 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | decaps | 0.392756 | 0.387604 | 1767402 | 1744220 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | encaps | 0.337273 | 0.332646 | 1517727 | 1496907 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | end_to_end | 0.982512 | 0.972355 | 4421304 | 4375595 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | keygen | 0.252483 | 0.248895 | 1136175 | 1120030 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | decaps | 0.799403 | 0.792021 | 3597312 | 3564095 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | encaps | 0.714051 | 0.706792 | 3213229 | 3180562 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | end_to_end | 2.111714 | 2.099083 | 9502715 | 9445871 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | keygen | 0.598261 | 0.593729 | 2692173 | 2671781 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | decaps | 1.540907 | 1.522563 | 6934083 | 6851531 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | encaps | 1.393081 | 1.369792 | 6268865 | 6164064 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | end_to_end | 4.183352 | 4.143250 | 18825085 | 18644625 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | keygen | 1.249364 | 1.246292 | 5622137 | 5608312 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | decaps | 3.092172 | 3.079146 | 13914773 | 13856157 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | encaps | 2.904928 | 2.882791 | 13072177 | 12972562 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | end_to_end | 9.230914 | 9.181999 | 41539111 | 41318998 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | keygen | 3.233813 | 3.215583 | 14552161 | 14470124 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | decaps | 5.320262 | 5.318458 | 23941177 | 23933063 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | encaps | 5.119030 | 5.096292 | 23035635 | 22933312 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | end_to_end | 17.793218 | 17.714500 | 80069483 | 79715248 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | keygen | 7.353927 | 7.304292 | 33092671 | 32869312 | 90 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-128 | decaps | 0.027012 | 0.027083 | 121556 | 121874 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-128 | encaps | 0.025107 | 0.025479 | 112981 | 114656 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-128 | end_to_end | 0.066346 | 0.067583 | 298555 | 304124 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-128 | keygen | 0.014226 | 0.014209 | 64018 | 63938 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-192 | decaps | 0.079525 | 0.078729 | 357863 | 354281 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-192 | encaps | 0.074435 | 0.074708 | 334956 | 336186 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-192 | end_to_end | 0.202264 | 0.202165 | 910187 | 909745 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-192 | keygen | 0.048304 | 0.048312 | 217368 | 217404 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-256 | decaps | 0.110535 | 0.099708 | 497406 | 448686 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-256 | encaps | 0.106386 | 0.094250 | 478738 | 424125 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-256 | end_to_end | 0.292397 | 0.261667 | 1315788 | 1177502 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-256 | keygen | 0.075476 | 0.067938 | 339644 | 305721 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-384 | decaps | 0.236383 | 0.230750 | 1063725 | 1038377 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-384 | encaps | 0.233500 | 0.228146 | 1050750 | 1026657 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-384 | end_to_end | 0.661538 | 0.647438 | 2976919 | 2913471 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-384 | keygen | 0.191654 | 0.186500 | 862444 | 839252 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-512 | decaps | 0.343078 | 0.349583 | 1543850 | 1573124 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-512 | encaps | 0.339458 | 0.345104 | 1527563 | 1552968 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-512 | end_to_end | 0.970032 | 0.990187 | 4365144 | 4455842 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-512 | keygen | 0.287496 | 0.293833 | 1293731 | 1322249 | 30 |
| kem-22 | Mithril | Mithril-128 | decaps | 0.019328 | 0.019229 | 86975 | 86531 | 30 |
| kem-22 | Mithril | Mithril-128 | encaps | 0.018290 | 0.018125 | 82306 | 81563 | 30 |
| kem-22 | Mithril | Mithril-128 | end_to_end | 0.055812 | 0.055353 | 251156 | 249091 | 30 |
| kem-22 | Mithril | Mithril-128 | keygen | 0.018194 | 0.017937 | 81875 | 80717 | 30 |
| kem-22 | Mithril | Mithril-256 | decaps | 0.046550 | 0.047230 | 209475 | 212533 | 30 |
| kem-22 | Mithril | Mithril-256 | encaps | 0.041876 | 0.042771 | 188444 | 192470 | 30 |
| kem-22 | Mithril | Mithril-256 | end_to_end | 0.126437 | 0.129667 | 568968 | 583499 | 30 |
| kem-22 | Mithril | Mithril-256 | keygen | 0.038011 | 0.038583 | 171050 | 173624 | 30 |
| kem-22 | Mithril | Mithril-512 | decaps | 0.135369 | 0.130833 | 609162 | 588751 | 30 |
| kem-22 | Mithril | Mithril-512 | encaps | 0.116268 | 0.112812 | 523206 | 507656 | 30 |
| kem-22 | Mithril | Mithril-512 | end_to_end | 0.355028 | 0.351084 | 1597625 | 1579878 | 30 |
| kem-22 | Mithril | Mithril-512 | keygen | 0.103390 | 0.105563 | 465257 | 475031 | 30 |
| kem-23 | Mito | Mito-1-128 | decaps | 0.313600 | 0.312666 | 1411199 | 1406999 | 30 |
| kem-23 | Mito | Mito-1-128 | encaps | 0.208286 | 0.206250 | 937287 | 928125 | 30 |
| kem-23 | Mito | Mito-1-128 | end_to_end | 0.653796 | 0.645687 | 2942080 | 2905592 | 30 |
| kem-23 | Mito | Mito-1-128 | keygen | 0.131910 | 0.130000 | 593594 | 585000 | 30 |
| kem-23 | Mito | Mito-1-256 | decaps | 0.721968 | 0.697750 | 3248856 | 3139873 | 30 |
| kem-23 | Mito | Mito-1-256 | encaps | 0.449914 | 0.441312 | 2024613 | 1985906 | 30 |
| kem-23 | Mito | Mito-1-256 | end_to_end | 1.442427 | 1.412604 | 6490920 | 6356718 | 30 |
| kem-23 | Mito | Mito-1-256 | keygen | 0.270545 | 0.267563 | 1217451 | 1204034 | 30 |
| kem-23 | Mito | Mito-1-512 | decaps | 2.626618 | 2.608500 | 11819782 | 11738250 | 30 |
| kem-23 | Mito | Mito-1-512 | encaps | 1.664630 | 1.662458 | 7490837 | 7481061 | 30 |
| kem-23 | Mito | Mito-1-512 | end_to_end | 5.294753 | 5.292624 | 23826388 | 23816810 | 30 |
| kem-23 | Mito | Mito-1-512 | keygen | 1.003504 | 1.002938 | 4515769 | 4513221 | 30 |
| kem-23 | Mito | Mito-1-E-128 | decaps | 0.307721 | 0.307063 | 1384744 | 1381784 | 30 |
| kem-23 | Mito | Mito-1-E-128 | encaps | 0.204935 | 0.203833 | 922207 | 917251 | 30 |
| kem-23 | Mito | Mito-1-E-128 | end_to_end | 0.644099 | 0.642958 | 2898445 | 2893313 | 30 |
| kem-23 | Mito | Mito-1-E-128 | keygen | 0.131443 | 0.129167 | 591494 | 581252 | 30 |
| kem-23 | Mito | Mito-1-E-256 | decaps | 0.675188 | 0.664104 | 3038344 | 2988468 | 30 |
| kem-23 | Mito | Mito-1-E-256 | encaps | 0.432051 | 0.427083 | 1944231 | 1921874 | 30 |
| kem-23 | Mito | Mito-1-E-256 | end_to_end | 1.372939 | 1.355292 | 6178225 | 6098812 | 30 |
| kem-23 | Mito | Mito-1-E-256 | keygen | 0.265700 | 0.258688 | 1195650 | 1164094 | 30 |
| kem-23 | Mito | Mito-1-E-512 | decaps | 2.372733 | 2.374750 | 10677300 | 10686375 | 30 |
| kem-23 | Mito | Mito-1-E-512 | encaps | 1.537743 | 1.533188 | 6919844 | 6899346 | 30 |
| kem-23 | Mito | Mito-1-E-512 | end_to_end | 4.848713 | 4.848167 | 21819206 | 21816754 | 30 |
| kem-23 | Mito | Mito-1-E-512 | keygen | 0.938236 | 0.936063 | 4222063 | 4212284 | 30 |
| kem-23 | Mito | Mito-2-E-128 | decaps | 0.334450 | 0.332125 | 1505025 | 1494563 | 30 |
| kem-23 | Mito | Mito-2-E-128 | encaps | 0.221461 | 0.219625 | 996575 | 988313 | 30 |
| kem-23 | Mito | Mito-2-E-128 | end_to_end | 0.718847 | 0.716771 | 3234812 | 3225470 | 30 |
| kem-23 | Mito | Mito-2-E-128 | keygen | 0.162936 | 0.161333 | 733213 | 725999 | 30 |
| kem-23 | Mito | Mito-2-E-256 | decaps | 0.733510 | 0.733500 | 3300794 | 3300750 | 30 |
| kem-23 | Mito | Mito-2-E-256 | encaps | 0.509822 | 0.507271 | 2294200 | 2282720 | 30 |
| kem-23 | Mito | Mito-2-E-256 | end_to_end | 1.556485 | 1.554271 | 7004181 | 6994220 | 30 |
| kem-23 | Mito | Mito-2-E-256 | keygen | 0.313153 | 0.313312 | 1409188 | 1409904 | 30 |
| kem-23 | Mito | Mito-2-E-512 | decaps | 2.516946 | 2.518229 | 11326256 | 11332031 | 30 |
| kem-23 | Mito | Mito-2-E-512 | encaps | 1.826854 | 1.832979 | 8220844 | 8248406 | 30 |
| kem-23 | Mito | Mito-2-E-512 | end_to_end | 5.498961 | 5.495292 | 24745325 | 24728812 | 30 |
| kem-23 | Mito | Mito-2-E-512 | keygen | 1.155161 | 1.154001 | 5198225 | 5193002 | 30 |
| kem-24 | MORNING-Scabbard | scabbard128 | decaps | 0.053057 | 0.052542 | 238756 | 236439 | 30 |
| kem-24 | MORNING-Scabbard | scabbard128 | encaps | 0.051893 | 0.047104 | 233519 | 211968 | 30 |
| kem-24 | MORNING-Scabbard | scabbard128 | end_to_end | 0.156282 | 0.146958 | 703268 | 661311 | 30 |
| kem-24 | MORNING-Scabbard | scabbard128 | keygen | 0.051332 | 0.046687 | 230994 | 210094 | 30 |
| kem-24 | MORNING-Scabbard | scabbard256 | decaps | 0.083117 | 0.082062 | 374026 | 369281 | 30 |
| kem-24 | MORNING-Scabbard | scabbard256 | encaps | 0.088613 | 0.086313 | 398757 | 388406 | 30 |
| kem-24 | MORNING-Scabbard | scabbard256 | end_to_end | 0.252674 | 0.248230 | 1137032 | 1117035 | 30 |
| kem-24 | MORNING-Scabbard | scabbard256 | keygen | 0.080944 | 0.079229 | 364250 | 356531 | 30 |
| kem-24 | MORNING-Scabbard | scabbard512 | decaps | 0.157879 | 0.154979 | 710456 | 697408 | 30 |
| kem-24 | MORNING-Scabbard | scabbard512 | encaps | 0.160239 | 0.159167 | 721075 | 716249 | 30 |
| kem-24 | MORNING-Scabbard | scabbard512 | end_to_end | 0.464154 | 0.458271 | 2088694 | 2062217 | 30 |
| kem-24 | MORNING-Scabbard | scabbard512 | keygen | 0.146036 | 0.142708 | 657162 | 642188 | 30 |
| kem-25 | NEV | NEV_1024_1409_ICCS | decaps | 0.011373 | 0.011292 | 51177 | 50814 | 90 |
| kem-25 | NEV | NEV_1024_1409_ICCS | encaps | 0.013306 | 0.012709 | 59875 | 57188 | 90 |
| kem-25 | NEV | NEV_1024_1409_ICCS | end_to_end | 0.039162 | 0.038146 | 176229 | 171657 | 90 |
| kem-25 | NEV | NEV_1024_1409_ICCS | keygen | 0.014484 | 0.014125 | 65177 | 63563 | 90 |
| kem-25 | NEV | NEV_1024_3329_ICCS | decaps | 0.013472 | 0.012916 | 60623 | 58122 | 90 |
| kem-25 | NEV | NEV_1024_3329_ICCS | encaps | 0.015775 | 0.015584 | 70988 | 70128 | 90 |
| kem-25 | NEV | NEV_1024_3329_ICCS | end_to_end | 0.045463 | 0.044624 | 204583 | 200810 | 90 |
| kem-25 | NEV | NEV_1024_3329_ICCS | keygen | 0.016216 | 0.016042 | 72973 | 72189 | 90 |
| kem-25 | NEV | NEV_1024_769_C_ICCS | decaps | 0.013799 | 0.013875 | 62094 | 62438 | 90 |
| kem-25 | NEV | NEV_1024_769_C_ICCS | encaps | 0.010908 | 0.010917 | 49085 | 49127 | 90 |
| kem-25 | NEV | NEV_1024_769_C_ICCS | end_to_end | 0.037020 | 0.037208 | 166589 | 167436 | 90 |
| kem-25 | NEV | NEV_1024_769_C_ICCS | keygen | 0.012313 | 0.012375 | 55410 | 55688 | 90 |
| kem-25 | NEV | NEV_1024_769_ICCS | decaps | 0.013564 | 0.013416 | 61040 | 60372 | 90 |
| kem-25 | NEV | NEV_1024_769_ICCS | encaps | 0.013698 | 0.013166 | 61642 | 59249 | 90 |
| kem-25 | NEV | NEV_1024_769_ICCS | end_to_end | 0.039666 | 0.038458 | 178498 | 173063 | 90 |
| kem-25 | NEV | NEV_1024_769_ICCS | keygen | 0.012404 | 0.011980 | 55817 | 53908 | 90 |
| kem-25 | NEV | NEV_2048_1409_ICCS | decaps | 0.029569 | 0.028813 | 133060 | 129656 | 90 |
| kem-25 | NEV | NEV_2048_1409_ICCS | encaps | 0.039593 | 0.038333 | 178169 | 172501 | 90 |
| kem-25 | NEV | NEV_2048_1409_ICCS | end_to_end | 0.116451 | 0.113083 | 524029 | 508874 | 90 |
| kem-25 | NEV | NEV_2048_1409_ICCS | keygen | 0.047289 | 0.045770 | 212800 | 205967 | 90 |
| kem-25 | NEV | NEV_2048_3329_ICCS | decaps | 0.027711 | 0.027291 | 124700 | 122812 | 90 |
| kem-25 | NEV | NEV_2048_3329_ICCS | encaps | 0.039837 | 0.039292 | 179267 | 176812 | 90 |
| kem-25 | NEV | NEV_2048_3329_ICCS | end_to_end | 0.111200 | 0.110084 | 500402 | 495378 | 90 |
| kem-25 | NEV | NEV_2048_3329_ICCS | keygen | 0.043652 | 0.043312 | 196435 | 194906 | 90 |
| kem-25 | NEV | NEV_2048_769_C_ICCS | decaps | 0.029073 | 0.028355 | 130829 | 127595 | 90 |
| kem-25 | NEV | NEV_2048_769_C_ICCS | encaps | 0.031207 | 0.029395 | 140431 | 132280 | 90 |
| kem-25 | NEV | NEV_2048_769_C_ICCS | end_to_end | 0.096652 | 0.093145 | 434933 | 419153 | 90 |
| kem-25 | NEV | NEV_2048_769_C_ICCS | keygen | 0.036372 | 0.035146 | 163673 | 158157 | 90 |
| kem-25 | NEV | NEV_2048_769_ICCS | decaps | 0.031103 | 0.028938 | 139964 | 130219 | 90 |
| kem-25 | NEV | NEV_2048_769_ICCS | encaps | 0.037602 | 0.035520 | 169210 | 159842 | 90 |
| kem-25 | NEV | NEV_2048_769_ICCS | end_to_end | 0.104939 | 0.099603 | 472227 | 448216 | 90 |
| kem-25 | NEV | NEV_2048_769_ICCS | keygen | 0.036234 | 0.034542 | 163052 | 155439 | 90 |
| kem-25 | NEV | NEV_512_1409_ICCS | decaps | 0.005593 | 0.005417 | 25169 | 24377 | 90 |
| kem-25 | NEV | NEV_512_1409_ICCS | encaps | 0.006686 | 0.006605 | 30087 | 29720 | 90 |
| kem-25 | NEV | NEV_512_1409_ICCS | end_to_end | 0.020150 | 0.019792 | 90673 | 89062 | 90 |
| kem-25 | NEV | NEV_512_1409_ICCS | keygen | 0.007870 | 0.007750 | 35417 | 34875 | 90 |
| kem-25 | NEV | NEV_512_3329_ICCS | decaps | 0.008333 | 0.008188 | 37500 | 36844 | 90 |
| kem-25 | NEV | NEV_512_3329_ICCS | encaps | 0.010796 | 0.010750 | 48581 | 48375 | 90 |
| kem-25 | NEV | NEV_512_3329_ICCS | end_to_end | 0.031718 | 0.031271 | 142731 | 140720 | 90 |
| kem-25 | NEV | NEV_512_3329_ICCS | keygen | 0.012589 | 0.012334 | 56650 | 55503 | 90 |
| kem-25 | NEV | NEV_512_769_C_ICCS | decaps | 0.009333 | 0.008854 | 42000 | 39845 | 90 |
| kem-25 | NEV | NEV_512_769_C_ICCS | encaps | 0.007907 | 0.007417 | 35584 | 33377 | 90 |
| kem-25 | NEV | NEV_512_769_C_ICCS | end_to_end | 0.029355 | 0.027460 | 132096 | 123570 | 90 |
| kem-25 | NEV | NEV_512_769_C_ICCS | keygen | 0.012114 | 0.011167 | 54513 | 50252 | 90 |
| kem-25 | NEV | NEV_512_769_ICCS | decaps | 0.005712 | 0.005583 | 25702 | 25126 | 90 |
| kem-25 | NEV | NEV_512_769_ICCS | encaps | 0.006341 | 0.006083 | 28536 | 27376 | 90 |
| kem-25 | NEV | NEV_512_769_ICCS | end_to_end | 0.019044 | 0.018500 | 85698 | 83248 | 90 |
| kem-25 | NEV | NEV_512_769_ICCS | keygen | 0.006991 | 0.006812 | 31461 | 30656 | 90 |
| kem-26 | NSS-HQC | HQC-128 | decaps | 0.095084 | 0.094792 | 427877 | 426564 | 3 |
| kem-26 | NSS-HQC | HQC-128 | encaps | 0.049514 | 0.048500 | 222812 | 218250 | 3 |
| kem-26 | NSS-HQC | HQC-128 | end_to_end | 0.161931 | 0.161376 | 728688 | 726192 | 3 |
| kem-26 | NSS-HQC | HQC-128 | keygen | 0.017333 | 0.017541 | 78000 | 78935 | 3 |
| kem-26 | NSS-HQC | HQC-256 | decaps | 0.202236 | 0.202500 | 910063 | 911250 | 3 |
| kem-26 | NSS-HQC | HQC-256 | encaps | 0.095417 | 0.095375 | 429375 | 429188 | 3 |
| kem-26 | NSS-HQC | HQC-256 | end_to_end | 0.331445 | 0.331668 | 1491501 | 1492506 | 3 |
| kem-26 | NSS-HQC | HQC-256 | keygen | 0.033792 | 0.033833 | 152063 | 152249 | 3 |
| kem-26 | NSS-HQC | HQC-384 | decaps | 0.505375 | 0.519125 | 2274188 | 2336063 | 3 |
| kem-26 | NSS-HQC | HQC-384 | encaps | 0.277541 | 0.241208 | 1248936 | 1085436 | 3 |
| kem-26 | NSS-HQC | HQC-384 | end_to_end | 0.872708 | 0.863208 | 3927186 | 3884436 | 3 |
| kem-26 | NSS-HQC | HQC-384 | keygen | 0.089792 | 0.087375 | 404063 | 393188 | 3 |
| kem-26 | NSS-HQC | HQC-512 | decaps | 0.947375 | 0.926625 | 4263189 | 4169813 | 3 |
| kem-26 | NSS-HQC | HQC-512 | encaps | 0.459042 | 0.445542 | 2065689 | 2004939 | 3 |
| kem-26 | NSS-HQC | HQC-512 | end_to_end | 1.584320 | 1.559125 | 7129440 | 7016063 | 3 |
| kem-26 | NSS-HQC | HQC-512 | keygen | 0.177903 | 0.174792 | 800562 | 786564 | 3 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | decaps | 0.008262 | 0.008063 | 37177 | 36281 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | encaps | 0.009945 | 0.009583 | 44754 | 43124 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | end_to_end | 0.038983 | 0.037750 | 175423 | 169875 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | keygen | 0.020776 | 0.019750 | 93492 | 88875 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | decaps | 0.013772 | 0.013292 | 61975 | 59814 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | encaps | 0.015210 | 0.014771 | 68444 | 66470 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | end_to_end | 0.059916 | 0.059813 | 269621 | 269161 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | keygen | 0.030934 | 0.030896 | 139202 | 139032 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | decaps | 0.026299 | 0.026167 | 118344 | 117752 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | encaps | 0.027912 | 0.027291 | 125604 | 122812 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | end_to_end | 0.110620 | 0.109667 | 497791 | 493499 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | keygen | 0.056410 | 0.055875 | 253844 | 251438 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | decaps | 0.016609 | 0.016334 | 74740 | 73501 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | encaps | 0.031890 | 0.031688 | 143504 | 142596 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | end_to_end | 0.119140 | 0.118605 | 536131 | 533720 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | keygen | 0.070642 | 0.070020 | 317887 | 315092 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | decaps | 0.045340 | 0.044437 | 204029 | 199969 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | encaps | 0.073242 | 0.072021 | 329589 | 324092 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | end_to_end | 0.291765 | 0.287083 | 1312944 | 1291876 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | keygen | 0.173183 | 0.170125 | 779325 | 765563 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-648 | decaps | 0.009222 | 0.009042 | 41498 | 40689 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-648 | encaps | 0.012410 | 0.012000 | 55844 | 54000 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-648 | end_to_end | 0.051191 | 0.049813 | 230358 | 224159 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-648 | keygen | 0.029559 | 0.028500 | 133016 | 128250 | 90 |
| kem-29 | Polar-KEM | PolarKEM-128 | decaps | 0.079288 | 0.076417 | 356796 | 343877 | 90 |
| kem-29 | Polar-KEM | PolarKEM-128 | encaps | 0.041709 | 0.041188 | 187690 | 185346 | 90 |
| kem-29 | Polar-KEM | PolarKEM-128 | end_to_end | 0.132549 | 0.128875 | 596473 | 579935 | 90 |
| kem-29 | Polar-KEM | PolarKEM-128 | keygen | 0.011553 | 0.011229 | 51987 | 50531 | 90 |
| kem-29 | Polar-KEM | PolarKEM-256 | decaps | 0.109259 | 0.109124 | 491667 | 491060 | 90 |
| kem-29 | Polar-KEM | PolarKEM-256 | encaps | 0.058619 | 0.058937 | 263783 | 265219 | 90 |
| kem-29 | Polar-KEM | PolarKEM-256 | end_to_end | 0.190251 | 0.191188 | 856127 | 860344 | 90 |
| kem-29 | Polar-KEM | PolarKEM-256 | keygen | 0.022373 | 0.022605 | 100678 | 101720 | 90 |
| kem-29 | Polar-KEM | PolarKEM-512 | decaps | 0.211388 | 0.209521 | 951248 | 942845 | 90 |
| kem-29 | Polar-KEM | PolarKEM-512 | encaps | 0.112130 | 0.111354 | 504583 | 501095 | 90 |
| kem-29 | Polar-KEM | PolarKEM-512 | end_to_end | 0.366100 | 0.363707 | 1647452 | 1636684 | 90 |
| kem-29 | Polar-KEM | PolarKEM-512 | keygen | 0.042582 | 0.042395 | 191621 | 190780 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | decaps | 0.017627 | 0.017209 | 79323 | 77438 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | encaps | 0.012759 | 0.012333 | 57414 | 55499 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | end_to_end | 0.041047 | 0.040126 | 184711 | 180565 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | keygen | 0.010661 | 0.010521 | 47973 | 47342 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | decaps | 0.033006 | 0.032834 | 148529 | 147751 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | encaps | 0.023057 | 0.022458 | 103754 | 101061 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | end_to_end | 0.074492 | 0.073646 | 335214 | 331405 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | keygen | 0.018429 | 0.017959 | 82931 | 80813 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | decaps | 0.071837 | 0.070041 | 323264 | 315187 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | encaps | 0.051133 | 0.050021 | 230100 | 225095 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | end_to_end | 0.162492 | 0.160667 | 731214 | 722999 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | keygen | 0.039522 | 0.038958 | 177850 | 175311 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | decaps | 0.075641 | 0.076333 | 340384 | 343501 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | encaps | 0.055128 | 0.055167 | 248075 | 248249 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | end_to_end | 0.173976 | 0.175625 | 782894 | 790313 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | keygen | 0.043208 | 0.042730 | 194435 | 192283 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | decaps | 0.017168 | 0.016583 | 77254 | 74624 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | encaps | 0.012274 | 0.012000 | 55235 | 54000 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | end_to_end | 0.040243 | 0.039145 | 181096 | 176155 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | keygen | 0.010801 | 0.010521 | 48606 | 47342 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-1 | decaps | 24.700315 | 24.605750 | 111151419 | 110725875 | 30 |
| kem-31 | QIMEN-PIKE | NGCC-1 | encaps | 16.068243 | 16.025291 | 72307093 | 72113812 | 30 |
| kem-31 | QIMEN-PIKE | NGCC-1 | end_to_end | 90.728750 | 91.610896 | 408279375 | 412249032 | 30 |
| kem-31 | QIMEN-PIKE | NGCC-1 | keygen | 49.960192 | 50.431625 | 224820863 | 226942313 | 30 |
| kem-31 | QIMEN-PIKE | NGCC-2 | decaps | 101.597633 | 101.506917 | 457189350 | 456781124 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-2 | encaps | 65.400602 | 65.349042 | 294302710 | 294070689 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-2 | end_to_end | 368.968740 | 361.869250 | 1660359329 | 1628411625 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-2 | keygen | 201.970504 | 195.079667 | 908867269 | 877858499 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-3 | decaps | 817.572219 | 815.916083 | 3679074984 | 3671622376 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-3 | encaps | 532.801083 | 532.137292 | 2397604873 | 2394617814 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-3 | end_to_end | 2929.306047 | 2935.237979 | 13181877213 | 13208570906 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-3 | keygen | 1578.932746 | 1573.661792 | 7105197356 | 7081478064 | 90 |
| kem-33 | QUBE | qube-128 | decaps | 0.124998 | 0.122271 | 562492 | 550220 | 90 |
| kem-33 | QUBE | qube-128 | encaps | 0.069028 | 0.067667 | 310625 | 304499 | 90 |
| kem-33 | QUBE | qube-128 | end_to_end | 0.254909 | 0.251896 | 1147090 | 1133532 | 90 |
| kem-33 | QUBE | qube-128 | keygen | 0.060883 | 0.059666 | 273973 | 268497 | 90 |
| kem-33 | QUBE | qube-192 | decaps | 0.283961 | 0.282062 | 1277823 | 1269281 | 90 |
| kem-33 | QUBE | qube-192 | encaps | 0.149214 | 0.148917 | 671464 | 670124 | 90 |
| kem-33 | QUBE | qube-192 | end_to_end | 0.567979 | 0.565416 | 2555904 | 2544374 | 90 |
| kem-33 | QUBE | qube-192 | keygen | 0.134804 | 0.133105 | 606617 | 598970 | 90 |
| kem-33 | QUBE | qube-256 | decaps | 0.560391 | 0.557646 | 2521761 | 2509407 | 90 |
| kem-33 | QUBE | qube-256 | encaps | 0.285493 | 0.286646 | 1284719 | 1289907 | 90 |
| kem-33 | QUBE | qube-256 | end_to_end | 1.114060 | 1.116438 | 5013269 | 5023971 | 90 |
| kem-33 | QUBE | qube-256 | keygen | 0.268175 | 0.270937 | 1206789 | 1219219 | 90 |
| kem-33 | QUBE | qube-384 | decaps | 1.373288 | 1.352146 | 6179794 | 6084657 | 90 |
| kem-33 | QUBE | qube-384 | encaps | 0.724861 | 0.720104 | 3261875 | 3240468 | 90 |
| kem-33 | QUBE | qube-384 | end_to_end | 2.769307 | 2.751375 | 12461881 | 12381190 | 90 |
| kem-33 | QUBE | qube-384 | keygen | 0.671158 | 0.671208 | 3020213 | 3020438 | 90 |
| kem-33 | QUBE | qube-512 | decaps | 2.555719 | 2.520291 | 11500734 | 11341312 | 90 |
| kem-33 | QUBE | qube-512 | encaps | 1.421762 | 1.415000 | 6397929 | 6367500 | 90 |
| kem-33 | QUBE | qube-512 | end_to_end | 5.358447 | 5.325375 | 24113012 | 23964190 | 90 |
| kem-33 | QUBE | qube-512 | keygen | 1.380967 | 1.385500 | 6214350 | 6234750 | 90 |
| kem-34 | Rudraksh2 | lwekem128 | decaps | 0.210966 | 0.209563 | 949348 | 943031 | 90 |
| kem-34 | Rudraksh2 | lwekem128 | encaps | 0.218615 | 0.217667 | 983767 | 979502 | 90 |
| kem-34 | Rudraksh2 | lwekem128 | end_to_end | 0.644343 | 0.640083 | 2899542 | 2880376 | 90 |
| kem-34 | Rudraksh2 | lwekem128 | keygen | 0.214762 | 0.212355 | 966427 | 955595 | 90 |
| kem-34 | Rudraksh2 | lwekem256 | decaps | 0.400048 | 0.404917 | 1800217 | 1822127 | 90 |
| kem-34 | Rudraksh2 | lwekem256 | encaps | 0.398181 | 0.402375 | 1791817 | 1810685 | 90 |
| kem-34 | Rudraksh2 | lwekem256 | end_to_end | 1.200116 | 1.220229 | 5400523 | 5491031 | 90 |
| kem-34 | Rudraksh2 | lwekem256 | keygen | 0.401887 | 0.409042 | 1808490 | 1840687 | 90 |
| kem-34 | Rudraksh2 | lwekem512 | decaps | 0.641102 | 0.634875 | 2884960 | 2856935 | 90 |
| kem-34 | Rudraksh2 | lwekem512 | encaps | 0.636902 | 0.630917 | 2866058 | 2839127 | 90 |
| kem-34 | Rudraksh2 | lwekem512 | end_to_end | 1.918403 | 1.897188 | 8632812 | 8537344 | 90 |
| kem-34 | Rudraksh2 | lwekem512 | keygen | 0.640399 | 0.617042 | 2881794 | 2776687 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | decaps | 0.091595 | 0.091979 | 412179 | 413906 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | encaps | 0.101989 | 0.103104 | 458950 | 463968 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | end_to_end | 0.326366 | 0.327666 | 1468648 | 1474497 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | keygen | 0.132782 | 0.134042 | 597519 | 603189 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | decaps | 0.273575 | 0.274375 | 1231088 | 1234688 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | encaps | 0.281890 | 0.280584 | 1268506 | 1262626 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | end_to_end | 0.911850 | 0.909916 | 4103325 | 4094622 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | keygen | 0.356385 | 0.354021 | 1603731 | 1593095 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | decaps | 1.110841 | 1.111479 | 4998785 | 5001656 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | encaps | 1.140625 | 1.138187 | 5132812 | 5121844 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | end_to_end | 3.400536 | 3.395979 | 15302412 | 15281906 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | keygen | 1.149070 | 1.148604 | 5170815 | 5168718 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | decaps | 0.250302 | 0.228167 | 1126360 | 1026752 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | encaps | 0.233475 | 0.210437 | 1050636 | 946969 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | end_to_end | 0.732319 | 0.672250 | 3295434 | 3025125 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | keygen | 0.248542 | 0.232563 | 1118438 | 1046531 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | decaps | 0.556365 | 0.555458 | 2503642 | 2499561 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | encaps | 0.537365 | 0.537583 | 2418144 | 2419126 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | end_to_end | 1.711944 | 1.710604 | 7703748 | 7697720 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | keygen | 0.618214 | 0.614833 | 2781963 | 2766751 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | decaps | 2.108538 | 2.112062 | 9488423 | 9504281 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | encaps | 2.131989 | 2.139312 | 9593950 | 9626904 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | end_to_end | 6.357701 | 6.364229 | 28609654 | 28639028 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | keygen | 2.117174 | 2.128500 | 9527281 | 9578250 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | decaps | 0.449232 | 0.431167 | 2021544 | 1940252 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | encaps | 0.439375 | 0.423750 | 1977189 | 1906873 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | end_to_end | 1.386643 | 1.352438 | 6239891 | 6085971 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | keygen | 0.498035 | 0.477354 | 2241158 | 2148093 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | decaps | 1.075960 | 1.084729 | 4841821 | 4881283 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | encaps | 1.071876 | 1.079730 | 4823444 | 4858783 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | end_to_end | 3.375459 | 3.393521 | 15189564 | 15270842 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | keygen | 1.227622 | 1.228916 | 5524300 | 5530124 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | decaps | 4.228420 | 4.204938 | 19027888 | 18922221 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | encaps | 4.276462 | 4.265375 | 19244081 | 19194188 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | end_to_end | 12.839671 | 12.815479 | 57778521 | 57669656 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | keygen | 4.334789 | 4.332354 | 19506552 | 19495593 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | decaps | 0.973605 | 0.969395 | 4381223 | 4362280 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | encaps | 0.916263 | 0.907062 | 4123185 | 4081781 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | end_to_end | 2.800981 | 2.793020 | 12604413 | 12568592 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | keygen | 0.911112 | 0.903980 | 4100004 | 4067908 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | decaps | 2.296109 | 2.217208 | 10332492 | 9977436 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | encaps | 2.234928 | 2.212937 | 10057177 | 9958217 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | end_to_end | 6.880904 | 6.773813 | 30964067 | 30482156 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | keygen | 2.349866 | 2.328479 | 10574398 | 10478156 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | decaps | 8.214929 | 8.128395 | 36967181 | 36577780 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | encaps | 8.290292 | 8.239521 | 37306315 | 37077842 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | end_to_end | 24.620194 | 24.467208 | 110790871 | 110102436 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | keygen | 8.114972 | 8.092833 | 36517375 | 36417751 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | decaps | 1.937560 | 1.949500 | 8719021 | 8772750 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | encaps | 1.883409 | 1.887209 | 8475341 | 8492438 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | end_to_end | 5.680821 | 5.686626 | 25563694 | 25589817 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | keygen | 1.859851 | 1.858604 | 8369331 | 8363718 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | decaps | 4.433573 | 4.415083 | 19951077 | 19867874 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | encaps | 4.370647 | 4.364730 | 19667913 | 19641283 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | end_to_end | 13.549924 | 13.546042 | 60974657 | 60957189 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | keygen | 4.745704 | 4.740000 | 21355667 | 21330000 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | decaps | 17.323711 | 17.374958 | 77956702 | 78187311 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | encaps | 17.562713 | 17.578625 | 79032209 | 79103813 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | end_to_end | 51.514465 | 51.562188 | 231815094 | 232029844 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | keygen | 16.628041 | 16.554291 | 74826184 | 74494312 | 90 |
| kem-36 | TRIKE | TRIKE-2 | decaps | 0.701578 | 0.613042 | 3157100 | 2758687 | 30 |
| kem-36 | TRIKE | TRIKE-2 | encaps | 0.338828 | 0.307708 | 1524725 | 1384686 | 30 |
| kem-36 | TRIKE | TRIKE-2 | end_to_end | 2.460739 | 2.333563 | 11073325 | 10501031 | 30 |
| kem-36 | TRIKE | TRIKE-2 | keygen | 1.420333 | 1.399292 | 6391500 | 6296812 | 30 |
| kem-36 | TRIKE | TRIKE-5 | decaps | 1.790464 | 1.773375 | 8057088 | 7980188 | 30 |
| kem-36 | TRIKE | TRIKE-5 | encaps | 0.650299 | 0.648875 | 2926344 | 2919938 | 30 |
| kem-36 | TRIKE | TRIKE-5 | end_to_end | 5.450300 | 5.445896 | 24526350 | 24506532 | 30 |
| kem-36 | TRIKE | TRIKE-5 | keygen | 3.009537 | 2.980792 | 13542918 | 13413564 | 30 |
| kem-36 | TRIKE | TRIKE-7 | decaps | 4.592317 | 4.393583 | 20665425 | 19771124 | 30 |
| kem-36 | TRIKE | TRIKE-7 | encaps | 1.365042 | 1.312563 | 6142687 | 5906531 | 30 |
| kem-36 | TRIKE | TRIKE-7 | end_to_end | 14.123742 | 13.663916 | 63556837 | 61487624 | 30 |
| kem-36 | TRIKE | TRIKE-7 | keygen | 8.166383 | 7.956708 | 36748725 | 35805188 | 30 |
| kem-36 | TRIKE | TRIKE-9 | decaps | 9.159440 | 9.017979 | 41217481 | 40580906 | 30 |
| kem-36 | TRIKE | TRIKE-9 | encaps | 2.479690 | 2.470479 | 11158606 | 11117158 | 30 |
| kem-36 | TRIKE | TRIKE-9 | end_to_end | 27.895383 | 27.253979 | 125529224 | 122642906 | 30 |
| kem-36 | TRIKE | TRIKE-9 | keygen | 16.256253 | 15.705563 | 73153137 | 70675034 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | decaps | 0.136119 | 0.138313 | 612538 | 622406 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | encaps | 0.083226 | 0.084854 | 374518 | 381843 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | end_to_end | 0.273162 | 0.278292 | 1229230 | 1252314 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | keygen | 0.053817 | 0.054291 | 242174 | 244312 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | decaps | 0.806111 | 0.794521 | 3627500 | 3575345 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | encaps | 0.534508 | 0.524708 | 2405288 | 2361186 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | end_to_end | 1.617071 | 1.597625 | 7276818 | 7189310 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | keygen | 0.276451 | 0.269042 | 1244031 | 1210689 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | decaps | 1.466503 | 1.447646 | 6599262 | 6514405 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | encaps | 0.945603 | 0.928312 | 4255212 | 4177406 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | end_to_end | 2.909451 | 2.896083 | 13092530 | 13032374 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | keygen | 0.497346 | 0.489083 | 2238056 | 2200874 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | decaps | 3.318754 | 3.319062 | 14934393 | 14935781 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | encaps | 2.172779 | 2.175542 | 9777506 | 9789937 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | end_to_end | 6.593050 | 6.575958 | 29668725 | 29591813 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | keygen | 1.101517 | 1.083376 | 4956825 | 4875190 | 30 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | decaps | 71.266542 | 70.003708 | 320699438 | 315016686 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | encaps | 0.092175 | 0.090917 | 414788 | 409127 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | end_to_end | 104.361367 | 103.519959 | 469626151 | 465839816 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | keygen | 33.002650 | 32.986541 | 148511924 | 148439435 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | decaps | 708.522675 | 718.886500 | 3188352038 | 3234989250 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | encaps | 0.247308 | 0.245584 | 1112888 | 1105128 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | end_to_end | 1000.262492 | 970.491583 | 4501181214 | 4367212124 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | keygen | 291.492508 | 250.147000 | 1311716288 | 1125661500 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | decaps | 3106.286558 | 2920.904167 | 13978289512 | 13144068752 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | encaps | 2.507692 | 2.511958 | 11284613 | 11303811 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | end_to_end | 5104.683942 | 4929.932333 | 22971077738 | 22184695499 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | keygen | 1995.889692 | 1992.565792 | 8981503613 | 8966546064 | 5 |
| kem-39 | Weaver | WeaverKEM-128 | decaps | 0.060241 | 0.058687 | 271083 | 264092 | 90 |
| kem-39 | Weaver | WeaverKEM-128 | encaps | 0.056591 | 0.056021 | 254661 | 252092 | 90 |
| kem-39 | Weaver | WeaverKEM-128 | end_to_end | 0.169850 | 0.166563 | 764323 | 749534 | 90 |
| kem-39 | Weaver | WeaverKEM-128 | keygen | 0.053018 | 0.051812 | 238579 | 233156 | 90 |
| kem-39 | Weaver | WeaverKEM-256 | decaps | 0.091007 | 0.087854 | 409533 | 395343 | 90 |
| kem-39 | Weaver | WeaverKEM-256 | encaps | 0.084600 | 0.082395 | 380698 | 370780 | 90 |
| kem-39 | Weaver | WeaverKEM-256 | end_to_end | 0.247377 | 0.240687 | 1113195 | 1083092 | 90 |
| kem-39 | Weaver | WeaverKEM-256 | keygen | 0.071770 | 0.070166 | 322964 | 315749 | 90 |
| kem-39 | Weaver | WeaverKEM-512 | decaps | 0.191120 | 0.192062 | 860042 | 864281 | 90 |
| kem-39 | Weaver | WeaverKEM-512 | encaps | 0.188243 | 0.188042 | 847094 | 846187 | 90 |
| kem-39 | Weaver | WeaverKEM-512 | end_to_end | 0.524831 | 0.526604 | 2361737 | 2369718 | 90 |
| kem-39 | Weaver | WeaverKEM-512 | keygen | 0.145467 | 0.144833 | 654602 | 651751 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-1024 | decaps | 0.076524 | 0.076105 | 344356 | 342470 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-1024 | encaps | 0.054912 | 0.054709 | 247106 | 246191 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-1024 | end_to_end | 0.261143 | 0.259188 | 1175142 | 1166344 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-1024 | keygen | 0.129707 | 0.126938 | 583679 | 571219 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-2048 | decaps | 0.145038 | 0.146812 | 652669 | 660654 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-2048 | encaps | 0.098207 | 0.098563 | 441931 | 443534 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-2048 | end_to_end | 0.507682 | 0.500709 | 2284570 | 2253188 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-2048 | keygen | 0.264438 | 0.256917 | 1189971 | 1156127 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-512 | decaps | 0.042945 | 0.042791 | 193254 | 192562 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-512 | encaps | 0.032980 | 0.032855 | 148408 | 147845 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-512 | end_to_end | 0.142887 | 0.142270 | 642989 | 640215 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-512 | keygen | 0.066962 | 0.064854 | 301327 | 291845 | 90 |
| kem-41 | ZEN | ZEN_128 | decaps | 0.010546 | 0.010334 | 47458 | 46503 | 90 |
| kem-41 | ZEN | ZEN_128 | encaps | 0.009489 | 0.009250 | 42702 | 41625 | 90 |
| kem-41 | ZEN | ZEN_128 | end_to_end | 0.028877 | 0.028208 | 129948 | 126936 | 90 |
| kem-41 | ZEN | ZEN_128 | keygen | 0.008842 | 0.008562 | 39787 | 38529 | 90 |
| kem-41 | ZEN | ZEN_256 | decaps | 0.017814 | 0.017313 | 80165 | 77906 | 90 |
| kem-41 | ZEN | ZEN_256 | encaps | 0.013720 | 0.012729 | 61741 | 57283 | 90 |
| kem-41 | ZEN | ZEN_256 | end_to_end | 0.048587 | 0.047417 | 218640 | 213374 | 90 |
| kem-41 | ZEN | ZEN_256 | keygen | 0.017052 | 0.016750 | 76734 | 75375 | 90 |
| kem-41 | ZEN | ZEN_512 | decaps | 0.046926 | 0.046417 | 211168 | 208877 | 90 |
| kem-41 | ZEN | ZEN_512 | encaps | 0.037112 | 0.035854 | 167004 | 161343 | 90 |
| kem-41 | ZEN | ZEN_512 | end_to_end | 0.136193 | 0.134103 | 612870 | 603466 | 90 |
| kem-41 | ZEN | ZEN_512 | keygen | 0.052155 | 0.050126 | 234698 | 225565 | 90 |

## kex

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | 均值 cycles（估算） | 中位数 cycles（估算） | N |
|---|---|---|---|---:|---:|---:|---:|---:|
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | complete_protocol | 0.087284 | 0.087001 | 392777 | 391502 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | derive_a | 0.021450 | 0.021000 | 96523 | 94500 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | derive_b | 0.000489 | 0.000500 | 2202 | 2250 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | end_to_end | 0.087284 | 0.087001 | 392777 | 391502 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | init_a | 0.000221 | 0.000208 | 996 | 936 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | init_b | 0.010935 | 0.010750 | 49208 | 48375 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | pass_1 | 0.020127 | 0.019834 | 90571 | 89251 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | pass_2 | 0.030584 | 0.030125 | 137627 | 135563 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | complete_protocol | 0.231352 | 0.222688 | 1041083 | 1002094 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | derive_a | 0.050345 | 0.050459 | 226550 | 227063 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | derive_b | 0.000553 | 0.000500 | 2490 | 2250 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | end_to_end | 0.231352 | 0.222688 | 1041083 | 1002094 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | init_a | 0.000271 | 0.000209 | 1221 | 941 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | init_b | 0.032940 | 0.031917 | 148231 | 143627 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | pass_1 | 0.063475 | 0.059250 | 285636 | 266625 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | pass_2 | 0.080108 | 0.077083 | 360488 | 346876 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | complete_protocol | 0.381628 | 0.384604 | 1717327 | 1730718 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | derive_a | 0.092210 | 0.091916 | 414946 | 413624 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | derive_b | 0.001119 | 0.001125 | 5038 | 5063 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | end_to_end | 0.381628 | 0.384604 | 1717327 | 1730718 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | init_a | 0.000239 | 0.000208 | 1075 | 936 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | init_b | 0.048362 | 0.048501 | 217627 | 218252 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | pass_1 | 0.095400 | 0.095167 | 429302 | 428249 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | pass_2 | 0.140738 | 0.139604 | 633323 | 628218 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | complete_protocol | 0.291558 | 0.288250 | 1312010 | 1297125 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | derive_a | 0.000095 | 0.000083 | 429 | 374 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | derive_b | 0.000090 | 0.000042 | 406 | 189 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | end_to_end | 0.291558 | 0.288250 | 1312010 | 1297125 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | init_a | 0.051181 | 0.050291 | 230314 | 226312 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | init_b | 0.050336 | 0.049729 | 226512 | 223781 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | pass_1 | 0.030332 | 0.029708 | 136494 | 133686 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | pass_2 | 0.068039 | 0.067542 | 306175 | 303937 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | pass_3 | 0.062626 | 0.061020 | 281819 | 274592 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | pass_4 | 0.024290 | 0.023333 | 109304 | 104999 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | complete_protocol | 0.639169 | 0.640354 | 2876260 | 2881593 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | derive_a | 0.000073 | 0.000083 | 329 | 374 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | derive_b | 0.000056 | 0.000042 | 252 | 189 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | end_to_end | 0.639169 | 0.640354 | 2876260 | 2881593 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | init_a | 0.120270 | 0.119000 | 541215 | 535500 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | init_b | 0.119616 | 0.118479 | 538273 | 533156 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | pass_1 | 0.063030 | 0.063209 | 283634 | 284438 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | pass_2 | 0.142472 | 0.143396 | 641123 | 645280 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | pass_3 | 0.134155 | 0.135021 | 603696 | 607595 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | pass_4 | 0.054468 | 0.055209 | 245106 | 248441 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | complete_protocol | 1.230177 | 1.218750 | 5535796 | 5484375 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | derive_a | 0.000083 | 0.000083 | 375 | 374 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | derive_b | 0.000063 | 0.000042 | 285 | 189 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | end_to_end | 1.230177 | 1.218750 | 5535796 | 5484375 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | init_a | 0.229450 | 0.223812 | 1032525 | 1007156 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | init_b | 0.227046 | 0.218750 | 1021708 | 984377 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | pass_1 | 0.120459 | 0.115604 | 542067 | 520220 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | pass_2 | 0.277219 | 0.273188 | 1247484 | 1229344 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | pass_3 | 0.264199 | 0.261396 | 1188896 | 1176282 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | pass_4 | 0.106628 | 0.106041 | 479827 | 477187 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | complete_protocol | 0.159461 | 0.157688 | 717575 | 709594 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | derive_a | 0.047606 | 0.047063 | 214229 | 211781 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | derive_b | 0.000041 | 0.000042 | 186 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | end_to_end | 0.159461 | 0.157688 | 717575 | 709594 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | init_a | 0.011829 | 0.011625 | 53229 | 52313 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | init_b | 0.011695 | 0.011500 | 52627 | 51750 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | pass_1 | 0.027368 | 0.026980 | 123158 | 121408 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | pass_2 | 0.057738 | 0.056792 | 259819 | 255562 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | complete_protocol | 0.328341 | 0.316917 | 1477535 | 1426127 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | derive_a | 0.101353 | 0.097062 | 456088 | 436781 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | derive_b | 0.000056 | 0.000042 | 252 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | end_to_end | 0.328341 | 0.316917 | 1477535 | 1426127 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | init_a | 0.022765 | 0.021958 | 102442 | 98811 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | init_b | 0.022534 | 0.021875 | 101404 | 98438 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | pass_1 | 0.055214 | 0.053375 | 248465 | 240188 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | pass_2 | 0.122957 | 0.117855 | 553308 | 530345 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | complete_protocol | 0.689848 | 0.686791 | 3104315 | 3090562 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | derive_a | 0.233007 | 0.230375 | 1048531 | 1036688 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | derive_b | 0.000079 | 0.000083 | 356 | 374 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | end_to_end | 0.689848 | 0.686791 | 3104315 | 3090562 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | init_a | 0.047157 | 0.046458 | 212208 | 209063 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | init_b | 0.047115 | 0.046125 | 212017 | 207563 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | pass_1 | 0.113866 | 0.112834 | 512396 | 507751 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | pass_2 | 0.244453 | 0.243625 | 1100038 | 1096313 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | complete_protocol | 0.753773 | 0.751916 | 3391979 | 3383624 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | derive_a | 0.254635 | 0.255083 | 1145856 | 1147876 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | derive_b | 0.000112 | 0.000125 | 504 | 563 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | end_to_end | 0.753773 | 0.751916 | 3391979 | 3383624 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | init_a | 0.052651 | 0.051416 | 236931 | 231374 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | init_b | 0.051213 | 0.050875 | 230460 | 228938 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | pass_1 | 0.124117 | 0.123250 | 558527 | 554625 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | pass_2 | 0.266944 | 0.267666 | 1201246 | 1204499 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | complete_protocol | 0.134876 | 0.132542 | 606941 | 596437 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | derive_a | 0.039751 | 0.038687 | 178881 | 174094 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | derive_b | 0.000048 | 0.000042 | 214 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | end_to_end | 0.134876 | 0.132542 | 606941 | 596437 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | init_a | 0.013977 | 0.013688 | 62898 | 61594 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | init_b | 0.013906 | 0.013666 | 62579 | 61499 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | pass_1 | 0.023518 | 0.023375 | 105829 | 105188 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | pass_2 | 0.040447 | 0.038583 | 182012 | 173624 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | complete_protocol | 0.221689 | 0.218812 | 997600 | 984656 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | derive_a | 0.072145 | 0.070458 | 324654 | 317061 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | derive_b | 0.000049 | 0.000042 | 223 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | end_to_end | 0.221689 | 0.218812 | 997600 | 984656 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | init_a | 0.023095 | 0.022730 | 103927 | 102283 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | init_b | 0.022219 | 0.022021 | 99987 | 99095 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | pass_1 | 0.036169 | 0.035480 | 162762 | 159658 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | pass_2 | 0.064669 | 0.061917 | 291009 | 278627 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | complete_protocol | 0.539515 | 0.538895 | 2427819 | 2425030 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | derive_a | 0.170068 | 0.169375 | 765308 | 762190 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | derive_b | 0.000075 | 0.000083 | 335 | 374 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | end_to_end | 0.539515 | 0.538895 | 2427819 | 2425030 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | init_a | 0.060992 | 0.058875 | 274465 | 264938 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | init_b | 0.060482 | 0.057688 | 272167 | 259596 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | pass_1 | 0.086026 | 0.085437 | 387117 | 384467 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | pass_2 | 0.157713 | 0.160750 | 709709 | 723377 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | complete_protocol | 0.341645 | 0.316708 | 1537404 | 1425186 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | derive_a | 0.078008 | 0.075833 | 351038 | 341251 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | derive_b | 0.000052 | 0.000042 | 235 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | end_to_end | 0.341645 | 0.316708 | 1537404 | 1425186 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | init_a | 0.011965 | 0.011709 | 53844 | 52691 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | init_b | 0.039570 | 0.038666 | 178067 | 173999 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | pass_1 | 0.011097 | 0.010916 | 49938 | 49122 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | pass_2 | 0.197261 | 0.174417 | 887673 | 784874 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | complete_protocol | 0.676607 | 0.674646 | 3044733 | 3035905 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | derive_a | 0.206344 | 0.203249 | 928548 | 914623 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | derive_b | 0.000065 | 0.000042 | 293 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | end_to_end | 0.676607 | 0.674646 | 3044733 | 3035905 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | init_a | 0.022602 | 0.022083 | 101710 | 99374 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | init_b | 0.107247 | 0.105416 | 482610 | 474374 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | pass_1 | 0.021729 | 0.021250 | 97781 | 95625 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | pass_2 | 0.314706 | 0.302104 | 1416177 | 1359470 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | complete_protocol | 1.573083 | 1.431687 | 7078873 | 6442592 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | derive_a | 0.411657 | 0.403500 | 1852454 | 1815750 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | derive_b | 0.000090 | 0.000084 | 407 | 376 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | end_to_end | 1.573083 | 1.431687 | 7078873 | 6442592 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | init_a | 0.046778 | 0.046520 | 210500 | 209342 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | init_b | 0.203847 | 0.203104 | 917312 | 913970 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | pass_1 | 0.045958 | 0.045354 | 206810 | 204095 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | pass_2 | 0.859962 | 0.716958 | 3869829 | 3226311 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | complete_protocol | 0.339813 | 0.307812 | 1529158 | 1385156 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | derive_a | 0.067626 | 0.065396 | 304317 | 294282 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | derive_b | 0.000044 | 0.000042 | 198 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | end_to_end | 0.339813 | 0.307812 | 1529158 | 1385156 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | init_a | 0.014341 | 0.013813 | 64536 | 62156 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | init_b | 0.038855 | 0.038395 | 174848 | 172780 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | pass_1 | 0.011249 | 0.011125 | 50621 | 50063 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | pass_2 | 0.204209 | 0.174458 | 918939 | 785063 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | complete_protocol | 0.694338 | 0.607146 | 3124519 | 2732157 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | derive_a | 0.203204 | 0.181479 | 914417 | 816656 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | derive_b | 0.000089 | 0.000063 | 400 | 281 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | end_to_end | 0.694338 | 0.607146 | 3124519 | 2732157 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | init_a | 0.028897 | 0.024979 | 130035 | 112406 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | init_b | 0.117397 | 0.108791 | 528286 | 489562 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | pass_1 | 0.032147 | 0.018980 | 144662 | 85408 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | pass_2 | 0.308407 | 0.250583 | 1387833 | 1127624 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | complete_protocol | 1.381015 | 1.264792 | 6214567 | 5691562 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | derive_a | 0.366563 | 0.361250 | 1649536 | 1625627 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | derive_b | 0.000092 | 0.000083 | 415 | 374 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | end_to_end | 1.381015 | 1.264792 | 6214567 | 5691562 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | init_a | 0.061910 | 0.059041 | 278594 | 265687 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | init_b | 0.200287 | 0.197646 | 901294 | 889405 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | pass_1 | 0.043376 | 0.039334 | 195192 | 177001 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | pass_2 | 0.703528 | 0.556646 | 3165877 | 2504907 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | complete_protocol | 0.338624 | 0.299084 | 1523806 | 1345876 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | derive_a | 0.026878 | 0.026312 | 120952 | 118406 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | derive_b | 0.000043 | 0.000042 | 191 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | end_to_end | 0.338624 | 0.299084 | 1523806 | 1345876 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | init_a | 0.038782 | 0.038500 | 174521 | 173250 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | init_b | 0.011654 | 0.011542 | 52442 | 51939 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | pass_1 | 0.175626 | 0.135292 | 790317 | 608814 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | pass_2 | 0.082465 | 0.081042 | 371092 | 364689 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | complete_protocol | 0.358876 | 0.307229 | 1614944 | 1382533 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | derive_a | 0.026346 | 0.025666 | 118556 | 115499 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | derive_b | 0.000044 | 0.000042 | 200 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | end_to_end | 0.358876 | 0.307229 | 1614944 | 1382533 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | init_a | 0.039989 | 0.039000 | 179952 | 175500 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | init_b | 0.014082 | 0.013895 | 63367 | 62530 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | pass_1 | 0.205747 | 0.153562 | 925860 | 691031 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | pass_2 | 0.069068 | 0.067229 | 310804 | 302531 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | complete_protocol | 0.691518 | 0.668646 | 3111829 | 3008907 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | derive_a | 0.055512 | 0.053833 | 249802 | 242251 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | derive_b | 0.000054 | 0.000042 | 244 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | end_to_end | 0.691518 | 0.668646 | 3111829 | 3008907 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | init_a | 0.107607 | 0.105480 | 484233 | 474658 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | init_b | 0.022490 | 0.022020 | 101204 | 99092 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | pass_1 | 0.286435 | 0.250688 | 1288956 | 1128094 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | pass_2 | 0.215769 | 0.211333 | 970962 | 950999 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | complete_protocol | 0.653421 | 0.626792 | 2940394 | 2820564 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | derive_a | 0.050851 | 0.049230 | 228829 | 221533 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | derive_b | 0.000064 | 0.000042 | 288 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | end_to_end | 0.653421 | 0.626792 | 2940394 | 2820564 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | init_a | 0.108238 | 0.107041 | 487071 | 481687 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | init_b | 0.023262 | 0.022583 | 104677 | 101626 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | pass_1 | 0.289613 | 0.272562 | 1303261 | 1226531 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | pass_2 | 0.177868 | 0.172417 | 800406 | 775874 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | complete_protocol | 1.535743 | 1.419479 | 6910846 | 6387656 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | derive_a | 0.113014 | 0.111187 | 508564 | 500344 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | derive_b | 0.000084 | 0.000083 | 377 | 374 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | end_to_end | 1.535743 | 1.419479 | 6910846 | 6387656 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | init_a | 0.198832 | 0.195937 | 894746 | 881719 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | init_b | 0.047172 | 0.046146 | 212275 | 207657 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | pass_1 | 0.749560 | 0.629875 | 3373021 | 2834435 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | pass_2 | 0.422008 | 0.415313 | 1899035 | 1868909 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | complete_protocol | 1.443384 | 1.318417 | 6495227 | 5932874 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | derive_a | 0.112917 | 0.109479 | 508125 | 492656 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | derive_b | 0.000079 | 0.000083 | 354 | 374 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | end_to_end | 1.443384 | 1.318417 | 6495227 | 5932874 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | init_a | 0.198320 | 0.195980 | 892439 | 881908 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | init_b | 0.060055 | 0.057959 | 270248 | 260813 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | pass_1 | 0.720646 | 0.600166 | 3242906 | 2700747 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | pass_2 | 0.346203 | 0.342417 | 1557914 | 1540877 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | complete_protocol | 0.570259 | 0.527458 | 2566165 | 2373563 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | derive_a | 0.068483 | 0.066854 | 308175 | 300843 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | derive_b | 0.000048 | 0.000042 | 215 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | end_to_end | 0.570259 | 0.527458 | 2566165 | 2373563 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | init_a | 0.039410 | 0.038792 | 177346 | 174564 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | init_b | 0.038641 | 0.038187 | 173885 | 171844 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | pass_1 | 0.193968 | 0.174397 | 872856 | 784784 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | pass_2 | 0.225792 | 0.188438 | 1016063 | 847969 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | complete_protocol | 0.610410 | 0.591604 | 2746846 | 2662220 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | derive_a | 0.067880 | 0.067020 | 305458 | 301592 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | derive_b | 0.000046 | 0.000042 | 206 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | end_to_end | 0.610410 | 0.591604 | 2746846 | 2662220 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | init_a | 0.039680 | 0.039146 | 178558 | 176157 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | init_b | 0.038754 | 0.038375 | 174392 | 172688 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | pass_1 | 0.223066 | 0.126333 | 1003796 | 568501 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | pass_2 | 0.237424 | 0.179479 | 1068406 | 807656 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | complete_protocol | 1.072081 | 1.037937 | 4824362 | 4670719 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | derive_a | 0.180425 | 0.178500 | 811914 | 803250 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | derive_b | 0.000057 | 0.000042 | 256 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | end_to_end | 1.072081 | 1.037937 | 4824362 | 4670719 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | init_a | 0.106405 | 0.105167 | 478823 | 473252 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | init_b | 0.106269 | 0.104667 | 478209 | 471002 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | pass_1 | 0.276441 | 0.243605 | 1243983 | 1096220 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | pass_2 | 0.397548 | 0.376875 | 1788967 | 1695938 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | complete_protocol | 1.033601 | 1.017125 | 4651204 | 4577063 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | derive_a | 0.179701 | 0.177458 | 808654 | 798563 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | derive_b | 0.000069 | 0.000042 | 310 | 189 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | end_to_end | 1.033601 | 1.017125 | 4651204 | 4577063 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | init_a | 0.107443 | 0.106355 | 483494 | 478595 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | init_b | 0.106327 | 0.104938 | 478473 | 472219 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | pass_1 | 0.237624 | 0.213104 | 1069306 | 958968 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | pass_2 | 0.397483 | 0.379667 | 1788673 | 1708502 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | complete_protocol | 2.304397 | 2.202104 | 10369787 | 9909470 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | derive_a | 0.350925 | 0.348646 | 1579163 | 1568905 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | derive_b | 0.000083 | 0.000083 | 375 | 374 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | end_to_end | 2.304397 | 2.202104 | 10369787 | 9909470 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | init_a | 0.198627 | 0.197000 | 893821 | 886500 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | init_b | 0.195876 | 0.195375 | 881444 | 879188 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | pass_1 | 0.662057 | 0.669479 | 2979258 | 3012656 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | pass_2 | 0.891093 | 0.840771 | 4009917 | 3783470 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | complete_protocol | 2.287509 | 2.238646 | 10293790 | 10073907 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | derive_a | 0.364281 | 0.366374 | 1639264 | 1648685 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | derive_b | 0.000124 | 0.000083 | 558 | 374 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | end_to_end | 2.287509 | 2.238646 | 10293790 | 10073907 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | init_a | 0.200246 | 0.198667 | 901108 | 893999 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | init_b | 0.198774 | 0.197750 | 894481 | 889875 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | pass_1 | 0.652517 | 0.556604 | 2936327 | 2504718 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | pass_2 | 0.865117 | 0.814105 | 3893027 | 3663470 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | complete_protocol | 0.335370 | 0.326854 | 1509166 | 1470843 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | derive_a | 0.000440 | 0.000417 | 1981 | 1877 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | derive_b | 0.030533 | 0.030416 | 137398 | 136874 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | end_to_end | 0.335370 | 0.326854 | 1509166 | 1470843 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | init_a | 0.031518 | 0.031438 | 141831 | 141471 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | init_b | 0.030972 | 0.030895 | 139373 | 139030 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | pass_1 | 0.009010 | 0.008792 | 40546 | 39564 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | pass_2 | 0.101905 | 0.088083 | 458573 | 396376 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | pass_3 | 0.127352 | 0.107208 | 573083 | 482438 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | complete_protocol | 0.822355 | 0.783417 | 3700598 | 3525377 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | derive_a | 0.000435 | 0.000417 | 1958 | 1877 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | derive_b | 0.086702 | 0.086375 | 390160 | 388688 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | end_to_end | 0.822355 | 0.783417 | 3700598 | 3525377 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | init_a | 0.090249 | 0.090146 | 406123 | 405657 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | init_b | 0.089637 | 0.089687 | 403367 | 403592 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | pass_1 | 0.025893 | 0.025687 | 116517 | 115594 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | pass_2 | 0.229728 | 0.208438 | 1033777 | 937971 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | pass_3 | 0.295681 | 0.274917 | 1330562 | 1237124 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | complete_protocol | 0.837989 | 0.830812 | 3770950 | 3738656 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | derive_a | 0.000965 | 0.000958 | 4342 | 4311 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | derive_b | 0.087877 | 0.087458 | 395448 | 393561 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | end_to_end | 0.837989 | 0.830812 | 3770950 | 3738656 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | init_a | 0.090816 | 0.090750 | 408673 | 408375 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | init_b | 0.090170 | 0.089980 | 405767 | 404908 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | pass_1 | 0.045089 | 0.044770 | 202902 | 201467 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | pass_2 | 0.231757 | 0.203687 | 1042906 | 916594 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | pass_3 | 0.287171 | 0.272146 | 1292271 | 1224657 | 90 |
| kex-05 | Loom | LoomKEX-128 | complete_protocol | 2.750656 | 2.555563 | 12377954 | 11500031 | 90 |
| kex-05 | Loom | LoomKEX-128 | derive_a | 0.125908 | 0.122438 | 566587 | 550969 | 90 |
| kex-05 | Loom | LoomKEX-128 | derive_b | 0.001605 | 0.001584 | 7221 | 7128 | 90 |
| kex-05 | Loom | LoomKEX-128 | end_to_end | 2.750656 | 2.555563 | 12377954 | 11500031 | 90 |
| kex-05 | Loom | LoomKEX-128 | init_a | 0.818394 | 0.566333 | 3682775 | 2548499 | 90 |
| kex-05 | Loom | LoomKEX-128 | init_b | 0.760135 | 0.561917 | 3420608 | 2528624 | 90 |
| kex-05 | Loom | LoomKEX-128 | pass_1 | 0.051043 | 0.050750 | 229691 | 228375 | 90 |
| kex-05 | Loom | LoomKEX-128 | pass_2 | 0.058686 | 0.058584 | 264085 | 263626 | 90 |
| kex-05 | Loom | LoomKEX-128 | pass_3 | 0.404298 | 0.401958 | 1819340 | 1808813 | 90 |
| kex-05 | Loom | LoomKEX-128 | pass_4 | 0.523915 | 0.517583 | 2357619 | 2329126 | 90 |
| kex-05 | Loom | LoomKEX-256 | complete_protocol | 3.658166 | 3.330791 | 16461746 | 14988562 | 90 |
| kex-05 | Loom | LoomKEX-256 | derive_a | 0.174057 | 0.169270 | 783256 | 761717 | 90 |
| kex-05 | Loom | LoomKEX-256 | derive_b | 0.002662 | 0.002625 | 11977 | 11813 | 90 |
| kex-05 | Loom | LoomKEX-256 | end_to_end | 3.658166 | 3.330791 | 16461746 | 14988562 | 90 |
| kex-05 | Loom | LoomKEX-256 | init_a | 0.797794 | 0.773501 | 3590073 | 3480752 | 90 |
| kex-05 | Loom | LoomKEX-256 | init_b | 1.105782 | 0.776396 | 4976021 | 3493782 | 90 |
| kex-05 | Loom | LoomKEX-256 | pass_1 | 0.068394 | 0.068083 | 307775 | 306374 | 90 |
| kex-05 | Loom | LoomKEX-256 | pass_2 | 0.081985 | 0.081792 | 368933 | 368064 | 90 |
| kex-05 | Loom | LoomKEX-256 | pass_3 | 0.629279 | 0.623771 | 2831756 | 2806970 | 90 |
| kex-05 | Loom | LoomKEX-256 | pass_4 | 0.790686 | 0.780417 | 3558085 | 3511877 | 90 |
| kex-05 | Loom | LoomKEX-512 | complete_protocol | 7.552578 | 7.385562 | 33986600 | 33235031 | 90 |
| kex-05 | Loom | LoomKEX-512 | derive_a | 0.319839 | 0.314333 | 1439277 | 1414501 | 90 |
| kex-05 | Loom | LoomKEX-512 | derive_b | 0.005545 | 0.005521 | 24954 | 24842 | 90 |
| kex-05 | Loom | LoomKEX-512 | end_to_end | 7.552578 | 7.385562 | 33986600 | 33235031 | 90 |
| kex-05 | Loom | LoomKEX-512 | init_a | 2.126707 | 1.443001 | 9570181 | 6493502 | 90 |
| kex-05 | Loom | LoomKEX-512 | init_b | 1.997354 | 1.433999 | 8988092 | 6452998 | 90 |
| kex-05 | Loom | LoomKEX-512 | pass_1 | 0.139640 | 0.139333 | 628379 | 627001 | 90 |
| kex-05 | Loom | LoomKEX-512 | pass_2 | 0.186893 | 0.186875 | 841021 | 840938 | 90 |
| kex-05 | Loom | LoomKEX-512 | pass_3 | 1.243785 | 1.235958 | 5597034 | 5561813 | 90 |
| kex-05 | Loom | LoomKEX-512 | pass_4 | 1.523671 | 1.511688 | 6856521 | 6802594 | 90 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | complete_protocol | 0.102921 | 0.100604 | 463143 | 452718 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | derive_a | 0.001006 | 0.001000 | 4525 | 4500 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | derive_b | 0.020094 | 0.019980 | 90425 | 89908 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | end_to_end | 0.102921 | 0.100604 | 463143 | 452718 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | init_a | 0.019794 | 0.019083 | 89075 | 85876 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | init_b | 0.018746 | 0.018833 | 84356 | 84749 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | pass_1 | 0.040686 | 0.039084 | 183088 | 175876 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | complete_protocol | 0.106553 | 0.104813 | 479487 | 471656 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | derive_a | 0.001050 | 0.001020 | 4725 | 4592 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | derive_b | 0.020474 | 0.020188 | 92131 | 90846 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | end_to_end | 0.106553 | 0.104813 | 479487 | 471656 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | init_a | 0.020758 | 0.020438 | 93413 | 91969 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | init_b | 0.020719 | 0.020084 | 93238 | 90376 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | pass_1 | 0.040993 | 0.040521 | 184469 | 182342 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | complete_protocol | 0.113196 | 0.111229 | 509381 | 500531 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | derive_a | 0.001001 | 0.001000 | 4506 | 4500 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | derive_b | 0.020174 | 0.019855 | 90781 | 89345 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | end_to_end | 0.113196 | 0.111229 | 509381 | 500531 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | init_a | 0.023122 | 0.022812 | 104050 | 102656 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | init_b | 0.022883 | 0.022521 | 102975 | 101345 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | pass_1 | 0.043599 | 0.042750 | 196194 | 192375 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | complete_protocol | 0.292389 | 0.290042 | 1315750 | 1305189 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | derive_a | 0.001912 | 0.001917 | 8606 | 8627 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | derive_b | 0.058929 | 0.059084 | 265181 | 265876 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | end_to_end | 0.292389 | 0.290042 | 1315750 | 1305189 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | init_a | 0.056321 | 0.056563 | 253444 | 254531 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | init_b | 0.055287 | 0.055396 | 248793 | 249280 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | pass_1 | 0.117022 | 0.114687 | 526600 | 516094 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | complete_protocol | 0.314728 | 0.303000 | 1416275 | 1363498 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | derive_a | 0.001878 | 0.001875 | 8450 | 8438 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | derive_b | 0.059921 | 0.059042 | 269644 | 265689 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | end_to_end | 0.314728 | 0.303000 | 1416275 | 1363498 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | init_a | 0.065628 | 0.060916 | 295325 | 274124 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | init_b | 0.060628 | 0.059771 | 272825 | 268970 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | pass_1 | 0.123737 | 0.119104 | 556819 | 535968 | 30 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | complete_protocol | 0.176379 | 0.175437 | 793706 | 789469 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | derive_a | 0.059866 | 0.057729 | 269396 | 259781 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | derive_b | 0.000026 | 0.000041 | 119 | 185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | end_to_end | 0.176379 | 0.175437 | 793706 | 789469 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | init_a | 0.011572 | 0.011000 | 52075 | 49500 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | init_b | 0.011125 | 0.010834 | 50063 | 48753 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | pass_1 | 0.018047 | 0.017625 | 81212 | 79313 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | pass_2 | 0.071719 | 0.070771 | 322737 | 318467 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | complete_protocol | 0.162091 | 0.157750 | 729408 | 709873 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | derive_a | 0.056638 | 0.054291 | 254873 | 244312 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | derive_b | 0.000036 | 0.000042 | 160 | 189 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | end_to_end | 0.162091 | 0.157750 | 729408 | 709873 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | init_a | 0.008834 | 0.008396 | 39752 | 37780 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | init_b | 0.008414 | 0.008250 | 37865 | 37125 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | pass_1 | 0.015696 | 0.015417 | 70633 | 69377 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | pass_2 | 0.068577 | 0.065937 | 308598 | 296719 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | complete_protocol | 0.135247 | 0.130396 | 608613 | 586782 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | derive_a | 0.047679 | 0.045479 | 214557 | 204658 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | derive_b | 0.000030 | 0.000041 | 133 | 185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | end_to_end | 0.135247 | 0.130396 | 608613 | 586782 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | init_a | 0.007881 | 0.007646 | 35463 | 34405 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | init_b | 0.007566 | 0.007354 | 34046 | 33095 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | pass_1 | 0.012301 | 0.011958 | 55354 | 53811 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | pass_2 | 0.056873 | 0.055063 | 255929 | 247781 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | complete_protocol | 0.385636 | 0.376646 | 1735363 | 1694907 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | derive_a | 0.119520 | 0.115084 | 537839 | 517876 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | derive_b | 0.000035 | 0.000042 | 159 | 189 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | end_to_end | 0.385636 | 0.376646 | 1735363 | 1694907 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | init_a | 0.032028 | 0.031042 | 144127 | 139689 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | init_b | 0.031554 | 0.030645 | 141994 | 137905 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | pass_1 | 0.049021 | 0.047792 | 220594 | 215064 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | pass_2 | 0.149591 | 0.145687 | 673158 | 655594 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | complete_protocol | 0.335862 | 0.331854 | 1511379 | 1493343 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | derive_a | 0.112797 | 0.111104 | 507587 | 499968 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | derive_b | 0.000034 | 0.000041 | 152 | 185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | end_to_end | 0.335862 | 0.331854 | 1511379 | 1493343 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | init_a | 0.021839 | 0.020833 | 98275 | 93749 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | init_b | 0.020847 | 0.020458 | 93810 | 92061 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | pass_1 | 0.036588 | 0.036042 | 164648 | 162189 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | pass_2 | 0.138991 | 0.135687 | 625458 | 610594 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | complete_protocol | 0.291252 | 0.287562 | 1310635 | 1294031 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | derive_a | 0.097826 | 0.097500 | 440219 | 438750 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | derive_b | 0.000037 | 0.000041 | 169 | 185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | end_to_end | 0.291252 | 0.287562 | 1310635 | 1294031 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | init_a | 0.021496 | 0.020667 | 96731 | 93002 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | init_b | 0.020690 | 0.020375 | 93106 | 91688 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | pass_1 | 0.030435 | 0.030000 | 136958 | 135000 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | pass_2 | 0.117281 | 0.115375 | 527763 | 519188 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | complete_protocol | 0.092739 | 0.090771 | 417325 | 408470 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | derive_a | 0.029066 | 0.027937 | 130798 | 125717 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | derive_b | 0.000036 | 0.000041 | 160 | 185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | end_to_end | 0.092739 | 0.090771 | 417325 | 408470 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | init_a | 0.006677 | 0.006542 | 30048 | 29439 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | init_b | 0.006454 | 0.006417 | 29042 | 28877 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | pass_1 | 0.010689 | 0.010542 | 48100 | 47439 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | pass_2 | 0.036680 | 0.035958 | 165062 | 161811 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | complete_protocol | 0.085466 | 0.084667 | 384596 | 381002 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | derive_a | 0.027337 | 0.026833 | 123015 | 120749 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | derive_b | 0.000032 | 0.000041 | 146 | 185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | end_to_end | 0.085466 | 0.084667 | 384596 | 381002 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | init_a | 0.005715 | 0.005667 | 25719 | 25502 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | init_b | 0.005606 | 0.005583 | 25227 | 25124 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | pass_1 | 0.009356 | 0.009333 | 42100 | 41999 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | pass_2 | 0.033835 | 0.033500 | 152258 | 150750 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | complete_protocol | 0.075357 | 0.074041 | 339108 | 333185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | derive_a | 0.023576 | 0.023395 | 106094 | 105280 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | derive_b | 0.000030 | 0.000041 | 133 | 185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | end_to_end | 0.075357 | 0.074041 | 339108 | 333185 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | init_a | 0.005774 | 0.005583 | 25983 | 25124 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | init_b | 0.005531 | 0.005459 | 24890 | 24566 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | pass_1 | 0.008062 | 0.007959 | 36277 | 35813 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | pass_2 | 0.029251 | 0.028729 | 131629 | 129281 | 90 |
| kex-08 | NIIKE | NIIKE-lv128 | complete_protocol | 7175.569551 | 7194.551625 | 32290062979 | 32375482313 | 9 |
| kex-08 | NIIKE | NIIKE-lv128 | derive_a | 1627.062685 | 1615.728583 | 7321782083 | 7270778624 | 9 |
| kex-08 | NIIKE | NIIKE-lv128 | derive_b | 1621.975120 | 1628.840792 | 7298888042 | 7329783564 | 9 |
| kex-08 | NIIKE | NIIKE-lv128 | end_to_end | 7175.569551 | 7194.551625 | 32290062979 | 32375482313 | 9 |
| kex-08 | NIIKE | NIIKE-lv128 | init_a | 1964.456301 | 1970.636375 | 8840053354 | 8867863688 | 9 |
| kex-08 | NIIKE | NIIKE-lv128 | init_b | 1962.061019 | 1968.689000 | 8829274584 | 8859100500 | 9 |
| kex-08 | NIIKE | NIIKE-lv128 | pass_1 | 0.000301 | 0.000292 | 1354 | 1314 | 9 |
| kex-08 | NIIKE | NIIKE-lv128 | pass_2 | 0.000060 | 0.000042 | 270 | 189 | 9 |
| kex-08 | NIIKE | NIIKE-lv128 | pass_3 | 0.000042 | 0.000042 | 188 | 189 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | complete_protocol | 136342.261333 | 136311.730166 | 613540176000 | 613402785747 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | derive_a | 32464.373815 | 32486.376375 | 146089682168 | 146188693688 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | derive_b | 32430.274662 | 32458.242375 | 145936235979 | 146062090688 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | end_to_end | 136342.261333 | 136311.730166 | 613540176000 | 613402785747 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | init_a | 35656.614667 | 35668.211250 | 160454766000 | 160506950625 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | init_b | 35790.982370 | 35705.357750 | 161059420666 | 160674109875 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | pass_1 | 0.000324 | 0.000333 | 1458 | 1499 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | pass_2 | 0.000083 | 0.000083 | 374 | 374 | 9 |
| kex-08 | NIIKE | NIIKE-lv256 | pass_3 | 0.000032 | 0.000042 | 146 | 189 | 9 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | complete_protocol | 0.909219 | 0.912583 | 4091488 | 4106626 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | derive_a | 0.322609 | 0.322584 | 1451738 | 1451626 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | derive_b | 0.156249 | 0.154355 | 703119 | 694595 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | end_to_end | 0.909219 | 0.912583 | 4091488 | 4106626 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | init_a | 0.036465 | 0.036063 | 164094 | 162284 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | init_b | 0.036142 | 0.035896 | 162638 | 161532 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | pass_1 | 0.101464 | 0.101125 | 456588 | 455063 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | pass_2 | 0.253022 | 0.249312 | 1138601 | 1121906 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | complete_protocol | 4.970156 | 4.964291 | 22365700 | 22339312 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | derive_a | 1.470428 | 1.447083 | 6616926 | 6511876 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | derive_b | 0.480728 | 0.444896 | 2163275 | 2002032 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | end_to_end | 4.970156 | 4.964291 | 22365700 | 22339312 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | init_a | 0.247538 | 0.243105 | 1113920 | 1093970 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | init_b | 0.243492 | 0.240104 | 1095713 | 1080468 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | pass_1 | 0.740367 | 0.732146 | 3331650 | 3294657 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | pass_2 | 1.781425 | 1.780979 | 8016413 | 8014408 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | complete_protocol | 9.135165 | 9.098937 | 41108244 | 40945217 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | derive_a | 2.788221 | 2.758021 | 12546994 | 12411095 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | derive_b | 0.894579 | 0.872062 | 4025607 | 3924281 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | end_to_end | 9.135165 | 9.098937 | 41108244 | 40945217 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | init_a | 0.438974 | 0.432750 | 1975381 | 1947377 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | init_b | 0.441536 | 0.435146 | 1986912 | 1958157 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | pass_1 | 1.344667 | 1.339375 | 6051000 | 6027188 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | pass_2 | 3.220111 | 3.212729 | 14490500 | 14457281 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | complete_protocol | 21.221232 | 20.812875 | 95495544 | 93657938 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | derive_a | 6.211087 | 6.219417 | 27949893 | 27987374 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | derive_b | 1.496482 | 1.414667 | 6734169 | 6365999 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | end_to_end | 21.221232 | 20.812875 | 95495544 | 93657938 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | init_a | 1.084347 | 1.071333 | 4879563 | 4821001 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | init_b | 1.086860 | 1.071312 | 4890869 | 4820906 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | pass_1 | 3.306914 | 3.280542 | 14881112 | 14762439 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | pass_2 | 8.027725 | 7.808375 | 36124763 | 35137685 | 30 |

## sign

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | 均值 cycles（估算） | 中位数 cycles（估算） | N |
|---|---|---|---|---:|---:|---:|---:|---:|
| sign-01 | Aigis-Sig+ | Aigis-sig1 | end_to_end | 0.302455 | 0.265520 | 1361047 | 1194840 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | keygen | 0.063754 | 0.062542 | 286893 | 281439 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | sign | 0.185485 | 0.142854 | 834683 | 642843 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | verify | 0.053216 | 0.050876 | 239471 | 228940 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | end_to_end | 0.738827 | 0.690645 | 3324723 | 3107903 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | keygen | 0.197133 | 0.193604 | 887100 | 871218 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | sign | 0.356219 | 0.317416 | 1602986 | 1428374 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | verify | 0.185475 | 0.182854 | 834638 | 822843 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | end_to_end | 1.916790 | 1.829479 | 8625557 | 8232656 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | keygen | 0.511488 | 0.504229 | 2301698 | 2269031 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | sign | 0.895444 | 0.803750 | 4029498 | 3616875 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | verify | 0.509858 | 0.495646 | 2294361 | 2230407 | 90 |
| sign-02 | BiT | BiT-128 | end_to_end | 0.180704 | 0.167001 | 813167 | 751505 | 90 |
| sign-02 | BiT | BiT-128 | keygen | 0.036752 | 0.030145 | 165385 | 135655 | 90 |
| sign-02 | BiT | BiT-128 | sign | 0.123175 | 0.092980 | 554288 | 418408 | 90 |
| sign-02 | BiT | BiT-128 | verify | 0.020776 | 0.020125 | 93494 | 90563 | 90 |
| sign-02 | BiT | BiT-256 | end_to_end | 0.408376 | 0.415042 | 1837694 | 1867687 | 90 |
| sign-02 | BiT | BiT-256 | keygen | 0.077774 | 0.060521 | 349981 | 272345 | 90 |
| sign-02 | BiT | BiT-256 | sign | 0.282730 | 0.307229 | 1272286 | 1382533 | 90 |
| sign-02 | BiT | BiT-256 | verify | 0.047873 | 0.046791 | 215427 | 210560 | 90 |
| sign-02 | BiT | BiT-512 | end_to_end | 0.871335 | 0.754375 | 3921008 | 3394685 | 90 |
| sign-02 | BiT | BiT-512 | keygen | 0.208560 | 0.193250 | 938521 | 869625 | 90 |
| sign-02 | BiT | BiT-512 | sign | 0.528341 | 0.420396 | 2377533 | 1891780 | 90 |
| sign-02 | BiT | BiT-512 | verify | 0.134434 | 0.130771 | 604954 | 588470 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160f | end_to_end | 38.676600 | 38.674792 | 174044700 | 174036564 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160f | keygen | 0.909341 | 0.905583 | 4092035 | 4075126 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160f | sign | 35.667462 | 35.527958 | 160503581 | 159875811 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160f | verify | 2.099796 | 2.013270 | 9449083 | 9059717 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160s | end_to_end | 692.351500 | 685.048292 | 3115581748 | 3082717314 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160s | keygen | 40.477457 | 40.512667 | 182148556 | 182307002 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160s | sign | 649.089286 | 641.494688 | 2920901788 | 2886726094 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160s | verify | 2.784757 | 2.723896 | 12531404 | 12257532 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256f | end_to_end | 93.295477 | 93.325208 | 419829648 | 419963434 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256f | keygen | 2.911616 | 2.886541 | 13102271 | 12989437 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256f | sign | 87.544883 | 87.474958 | 393951973 | 393637311 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256f | verify | 2.838979 | 2.743146 | 12775405 | 12344159 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256s | end_to_end | 1036.597186 | 1030.576396 | 4664687338 | 4637593782 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256s | keygen | 62.457112 | 62.342666 | 281057006 | 280541999 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256s | sign | 969.457794 | 963.441021 | 4362560071 | 4335484595 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256s | verify | 4.682280 | 4.521354 | 21070261 | 20346093 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384f | end_to_end | 469.754059 | 468.546084 | 2113893264 | 2108457376 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384f | keygen | 18.143782 | 18.089416 | 81647021 | 81402374 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384f | sign | 441.210199 | 440.131229 | 1985445896 | 1980590531 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384f | verify | 10.400077 | 10.278896 | 46800348 | 46255032 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384s | end_to_end | 2516.009924 | 2483.356313 | 11322044657 | 11175103406 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384s | keygen | 135.279637 | 134.808000 | 608758365 | 606636000 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384s | sign | 2375.940613 | 2344.020771 | 10691732759 | 10548093470 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384s | verify | 4.789674 | 4.724625 | 21553533 | 21260813 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512f | end_to_end | 1002.078808 | 978.835209 | 4509354638 | 4404758441 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512f | keygen | 52.106057 | 50.919729 | 234477258 | 229138781 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512f | sign | 936.577858 | 914.632792 | 4214600361 | 4115847564 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512f | verify | 13.394893 | 13.338604 | 60277019 | 60023720 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512s | end_to_end | 4107.895950 | 4110.707001 | 18485531774 | 18498181502 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512s | keygen | 228.773410 | 222.928604 | 1029480345 | 1003178718 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512s | sign | 3868.501368 | 3868.457562 | 17408256154 | 17408059029 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512s | verify | 10.621172 | 10.516396 | 47795275 | 47323782 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | end_to_end | 42.931926 | 42.724730 | 193193669 | 192261283 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | keygen | 1.003893 | 1.003208 | 4517521 | 4514438 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | sign | 39.458465 | 39.200083 | 177563094 | 176400374 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | verify | 2.469568 | 2.341979 | 11113054 | 10538906 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | end_to_end | 564.178445 | 564.710625 | 2538803004 | 2541197813 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | keygen | 33.547531 | 33.524770 | 150963888 | 150861467 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | sign | 528.128394 | 528.743021 | 2376577771 | 2379343595 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | verify | 2.502521 | 2.463062 | 11261346 | 11083781 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | end_to_end | 104.395264 | 103.476271 | 469778689 | 465643222 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | keygen | 3.430624 | 3.427979 | 15437810 | 15425908 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | sign | 97.712864 | 96.906896 | 439707889 | 436081030 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | verify | 3.251775 | 3.130896 | 14632990 | 14089032 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | end_to_end | 902.077517 | 903.232250 | 4059348825 | 4064545125 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | keygen | 47.907092 | 48.109146 | 215581913 | 216491157 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | sign | 850.277487 | 851.350771 | 3826248690 | 3831078470 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | verify | 3.892938 | 3.795250 | 17518223 | 17078625 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | end_to_end | 623.056120 | 624.063708 | 2803752539 | 2808286686 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | keygen | 25.714961 | 25.733104 | 115717325 | 115798968 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | sign | 586.298814 | 587.069583 | 2638344664 | 2641813126 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | verify | 11.042344 | 11.001480 | 49690550 | 49506658 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | end_to_end | 2390.203050 | 2384.315605 | 10755913725 | 10729420223 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | keygen | 168.795976 | 168.223938 | 759581894 | 757007719 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | sign | 2214.987481 | 2209.739563 | 9967443666 | 9943828034 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | verify | 6.419592 | 6.175083 | 28888165 | 27787876 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | end_to_end | 933.830532 | 932.116376 | 4202237396 | 4194523690 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | keygen | 50.841798 | 50.500312 | 228788092 | 227251406 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | sign | 869.689978 | 868.395250 | 3913604902 | 3907778625 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | verify | 13.298756 | 13.097646 | 59844402 | 58939407 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | end_to_end | 3893.735608 | 3845.500459 | 17521810237 | 17304752066 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | keygen | 225.565543 | 221.773479 | 1015044942 | 997980658 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | sign | 3657.503580 | 3614.348479 | 16458766112 | 16264568156 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | verify | 10.666485 | 10.455042 | 47999183 | 47047687 | 90 |
| sign-05 | Chinith | sm4th_d3_128f_loose | end_to_end | 1303.394172 | 1302.562292 | 5865273772 | 5861530314 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_loose | keygen | 0.021255 | 0.021291 | 95646 | 95810 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_loose | sign | 653.273755 | 652.950458 | 2939731897 | 2938277061 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_loose | verify | 650.099162 | 647.097625 | 2925446229 | 2911939313 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_tight | end_to_end | 15.260153 | 15.305875 | 68670689 | 68876438 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_tight | keygen | 0.020857 | 0.021000 | 93855 | 94500 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_tight | sign | 8.632194 | 8.637416 | 38844875 | 38868372 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_tight | verify | 6.607102 | 6.623250 | 29731959 | 29804625 | 9 |
| sign-05 | Chinith | sm4th_d3_128s_loose | end_to_end | 9496.576238 | 9515.283375 | 42734593071 | 42818775188 | 90 |
| sign-05 | Chinith | sm4th_d3_128s_loose | keygen | 0.020911 | 0.020479 | 94098 | 92156 | 90 |
| sign-05 | Chinith | sm4th_d3_128s_loose | sign | 4753.874921 | 4759.650792 | 21392437146 | 21418428564 | 90 |
| sign-05 | Chinith | sm4th_d3_128s_loose | verify | 4742.680406 | 4752.416521 | 21342061827 | 21385874345 | 90 |
| sign-05 | Chinith | sm4th_d3_128s_tight | end_to_end | 88.102963 | 86.861042 | 396463334 | 390874689 | 9 |
| sign-05 | Chinith | sm4th_d3_128s_tight | keygen | 0.023231 | 0.021292 | 104541 | 95814 | 9 |
| sign-05 | Chinith | sm4th_d3_128s_tight | sign | 45.826056 | 44.691542 | 206217251 | 201111939 | 9 |
| sign-05 | Chinith | sm4th_d3_128s_tight | verify | 42.253676 | 42.148875 | 190141542 | 189669938 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128f_loose | end_to_end | 910.897700 | 920.605542 | 4099039648 | 4142724939 | 90 |
| sign-05 | Chinith | sm4th_em_d2_128f_loose | keygen | 0.020556 | 0.020417 | 92502 | 91877 | 90 |
| sign-05 | Chinith | sm4th_em_d2_128f_loose | sign | 458.011804 | 462.156313 | 2061053117 | 2079703406 | 90 |
| sign-05 | Chinith | sm4th_em_d2_128f_loose | verify | 452.865340 | 457.358687 | 2037894029 | 2058114094 | 90 |
| sign-05 | Chinith | sm4th_em_d2_128f_tight | end_to_end | 8.997699 | 8.975709 | 40489646 | 40390691 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128f_tight | keygen | 0.020157 | 0.020083 | 90708 | 90374 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128f_tight | sign | 4.519051 | 4.478459 | 20335730 | 20153066 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128f_tight | verify | 4.458491 | 4.499625 | 20063209 | 20248313 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_loose | end_to_end | 6767.311514 | 6766.032250 | 30452901812 | 30447145125 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_loose | keygen | 0.021509 | 0.021834 | 96792 | 98253 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_loose | sign | 3390.209468 | 3388.175250 | 15255942604 | 15246788625 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_loose | verify | 3377.080537 | 3366.235833 | 15196862416 | 15148061249 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_tight | end_to_end | 74.735921 | 71.806792 | 336311645 | 323130564 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_tight | keygen | 0.021176 | 0.020667 | 95292 | 93002 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_tight | sign | 38.879583 | 36.231542 | 174958125 | 163041939 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_tight | verify | 35.835162 | 35.645208 | 161258228 | 160403436 | 9 |
| sign-05 | Chinith | ublockith_d3_256f | end_to_end | 34.757241 | 34.590333 | 156407584 | 155656499 | 9 |
| sign-05 | Chinith | ublockith_d3_256f | keygen | 0.004560 | 0.004625 | 20520 | 20813 | 9 |
| sign-05 | Chinith | ublockith_d3_256f | sign | 17.701537 | 17.628459 | 79656917 | 79328066 | 9 |
| sign-05 | Chinith | ublockith_d3_256f | verify | 17.051144 | 17.059667 | 76730147 | 76768502 | 9 |
| sign-05 | Chinith | ublockith_d3_256s | end_to_end | 275.912963 | 275.721417 | 1241608334 | 1240746377 | 9 |
| sign-05 | Chinith | ublockith_d3_256s | keygen | 0.005269 | 0.004958 | 23709 | 22311 | 9 |
| sign-05 | Chinith | ublockith_d3_256s | sign | 138.107361 | 138.121791 | 621483125 | 621548060 | 9 |
| sign-05 | Chinith | ublockith_d3_256s | verify | 137.800333 | 137.632250 | 620101500 | 619345125 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256f | end_to_end | 28.633806 | 28.650001 | 128852126 | 128925005 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256f | keygen | 0.004560 | 0.004542 | 20520 | 20439 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256f | sign | 14.526320 | 14.535167 | 65368439 | 65408252 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256f | verify | 14.102926 | 14.045084 | 63463167 | 63202878 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256s | end_to_end | 233.476218 | 232.914001 | 1050642982 | 1048113005 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256s | keygen | 0.004792 | 0.004750 | 21564 | 21375 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256s | sign | 117.887496 | 117.354292 | 530493731 | 528094314 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256s | verify | 115.583931 | 115.393084 | 520127688 | 519268878 | 9 |
| sign-05 | Chinith | vistrutith_d3_512f | end_to_end | 10366.188195 | 10356.431666 | 46647846876 | 46603942497 | 9 |
| sign-05 | Chinith | vistrutith_d3_512f | keygen | 0.021139 | 0.019709 | 95126 | 88691 | 9 |
| sign-05 | Chinith | vistrutith_d3_512f | sign | 5201.718842 | 5195.695833 | 23407734791 | 23380631249 | 9 |
| sign-05 | Chinith | vistrutith_d3_512f | verify | 5164.448213 | 5159.953667 | 23240016959 | 23219791502 | 9 |
| sign-05 | Chinith | vistrutith_d3_512s | end_to_end | 93106.781445 | 93093.135625 | 418980516501 | 418919110313 | 9 |
| sign-05 | Chinith | vistrutith_d3_512s | keygen | 0.020537 | 0.020333 | 92417 | 91499 | 9 |
| sign-05 | Chinith | vistrutith_d3_512s | sign | 46592.735468 | 46560.773542 | 209667309605 | 209523480939 | 9 |
| sign-05 | Chinith | vistrutith_d3_512s | verify | 46514.025440 | 46524.565000 | 209313114480 | 209360542500 | 9 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | end_to_end | 0.201426 | 0.184625 | 906418 | 830813 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | keygen | 0.052793 | 0.052750 | 237569 | 237375 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | sign | 0.103506 | 0.093000 | 465777 | 418500 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | verify | 0.045127 | 0.045187 | 203073 | 203344 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | end_to_end | 0.591287 | 0.553980 | 2660792 | 2492910 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | keygen | 0.172507 | 0.169854 | 776281 | 764343 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | sign | 0.264778 | 0.230438 | 1191500 | 1036971 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | verify | 0.154002 | 0.153416 | 693010 | 690372 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | end_to_end | 0.892923 | 0.842979 | 4018154 | 3793408 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | keygen | 0.246783 | 0.238729 | 1110523 | 1074281 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | sign | 0.431233 | 0.392479 | 1940548 | 1766156 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | verify | 0.214907 | 0.208396 | 967083 | 937782 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | end_to_end | 1.355651 | 1.305667 | 6100429 | 5875504 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | keygen | 0.381863 | 0.382021 | 1718383 | 1719092 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | sign | 0.636716 | 0.592750 | 2865221 | 2667375 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | verify | 0.337072 | 0.335021 | 1516825 | 1507595 | 90 |
| sign-07 | CS | CS-128 | end_to_end | 0.562786 | 0.430729 | 2532535 | 1938283 | 90 |
| sign-07 | CS | CS-128 | keygen | 0.053426 | 0.053458 | 240417 | 240561 | 90 |
| sign-07 | CS | CS-128 | sign | 0.444198 | 0.300021 | 1998890 | 1350092 | 90 |
| sign-07 | CS | CS-128 | verify | 0.065162 | 0.062125 | 293229 | 279563 | 90 |
| sign-07 | CS | CS-256 | end_to_end | 1.519835 | 1.191312 | 6839258 | 5360902 | 90 |
| sign-07 | CS | CS-256 | keygen | 0.080534 | 0.079729 | 362402 | 358783 | 90 |
| sign-07 | CS | CS-256 | sign | 1.321090 | 0.972292 | 5944906 | 4375312 | 90 |
| sign-07 | CS | CS-256 | verify | 0.118211 | 0.118666 | 531950 | 533999 | 90 |
| sign-07 | CS | CS-512 | end_to_end | 4.774230 | 4.184874 | 21484033 | 18831933 | 90 |
| sign-07 | CS | CS-512 | keygen | 0.216042 | 0.210062 | 972189 | 945279 | 90 |
| sign-07 | CS | CS-512 | sign | 4.230904 | 3.662374 | 19039069 | 16480685 | 90 |
| sign-07 | CS | CS-512 | verify | 0.327283 | 0.323146 | 1472775 | 1454155 | 90 |
| sign-08 | DARTS | DARTS128 | end_to_end | 1.500614 | 1.062771 | 6752763 | 4782470 | 90 |
| sign-08 | DARTS | DARTS128 | keygen | 0.102053 | 0.084083 | 459237 | 378374 | 90 |
| sign-08 | DARTS | DARTS128 | sign | 1.346877 | 0.885354 | 6060948 | 3984093 | 90 |
| sign-08 | DARTS | DARTS128 | verify | 0.051684 | 0.051625 | 232577 | 232313 | 90 |
| sign-08 | DARTS | DARTS256 | end_to_end | 3.200211 | 2.345979 | 14400948 | 10556906 | 90 |
| sign-08 | DARTS | DARTS256 | keygen | 0.134887 | 0.115187 | 606993 | 518344 | 90 |
| sign-08 | DARTS | DARTS256 | sign | 2.971619 | 2.173874 | 13372283 | 9782435 | 90 |
| sign-08 | DARTS | DARTS256 | verify | 0.093705 | 0.093395 | 421671 | 420280 | 90 |
| sign-08 | DARTS | DARTS512 | end_to_end | 3.999961 | 2.389958 | 17999825 | 10754811 | 90 |
| sign-08 | DARTS | DARTS512 | keygen | 0.208207 | 0.154479 | 936931 | 695156 | 90 |
| sign-08 | DARTS | DARTS512 | sign | 3.652061 | 2.002938 | 16434275 | 9013221 | 90 |
| sign-08 | DARTS | DARTS512 | verify | 0.139693 | 0.140313 | 628619 | 631406 | 90 |
| sign-09 | DOVE | dove_classic_128 | end_to_end | 5.747762 | 5.800499 | 25864927 | 26102246 | 90 |
| sign-09 | DOVE | dove_classic_128 | keygen | 5.344611 | 5.391708 | 24050750 | 24262686 | 90 |
| sign-09 | DOVE | dove_classic_128 | sign | 0.213322 | 0.214750 | 959950 | 966375 | 90 |
| sign-09 | DOVE | dove_classic_128 | verify | 0.189828 | 0.191855 | 854227 | 863345 | 90 |
| sign-09 | DOVE | dove_classic_256 | end_to_end | 117.488320 | 117.372167 | 528697439 | 528174749 | 90 |
| sign-09 | DOVE | dove_classic_256 | keygen | 113.994561 | 113.922750 | 512975523 | 512652375 | 90 |
| sign-09 | DOVE | dove_classic_256 | sign | 2.124331 | 2.056541 | 9559491 | 9254437 | 90 |
| sign-09 | DOVE | dove_classic_256 | verify | 1.369428 | 1.368937 | 6162425 | 6160217 | 90 |
| sign-09 | DOVE | dove_classic_512 | end_to_end | 2562.398270 | 2556.538564 | 11530792217 | 11504423536 | 90 |
| sign-09 | DOVE | dove_classic_512 | keygen | 2524.253325 | 2518.574979 | 11359139963 | 11333587406 | 90 |
| sign-09 | DOVE | dove_classic_512 | sign | 22.299303 | 22.184396 | 100346865 | 99829784 | 90 |
| sign-09 | DOVE | dove_classic_512 | verify | 15.845642 | 15.788104 | 71305389 | 71046470 | 90 |
| sign-09 | DOVE | dove_pkc_skc_128 | end_to_end | 6.542915 | 6.534792 | 29443117 | 29406564 | 90 |
| sign-09 | DOVE | dove_pkc_skc_128 | keygen | 4.487051 | 4.484230 | 20191730 | 20179033 | 90 |
| sign-09 | DOVE | dove_pkc_skc_128 | sign | 1.464327 | 1.465854 | 6589471 | 6596343 | 90 |
| sign-09 | DOVE | dove_pkc_skc_128 | verify | 0.591537 | 0.588020 | 2661917 | 2646092 | 90 |
| sign-09 | DOVE | dove_pkc_skc_256 | end_to_end | 134.003808 | 133.179646 | 603017135 | 599308409 | 90 |
| sign-09 | DOVE | dove_pkc_skc_256 | keygen | 106.357989 | 106.262917 | 478610952 | 478183124 | 90 |
| sign-09 | DOVE | dove_pkc_skc_256 | sign | 22.020848 | 21.293167 | 99093815 | 95819252 | 90 |
| sign-09 | DOVE | dove_pkc_skc_256 | verify | 5.624971 | 5.608146 | 25312369 | 25236655 | 90 |
| sign-09 | DOVE | dove_pkc_skc_512 | end_to_end | 2793.357055 | 2807.343937 | 12570106746 | 12633047719 | 90 |
| sign-09 | DOVE | dove_pkc_skc_512 | keygen | 2417.102961 | 2428.038646 | 10876963323 | 10926173907 | 90 |
| sign-09 | DOVE | dove_pkc_skc_512 | sign | 314.056533 | 316.039396 | 1413254400 | 1422177282 | 90 |
| sign-09 | DOVE | dove_pkc_skc_512 | verify | 62.197561 | 62.680250 | 279889023 | 282061127 | 90 |
| sign-10 | Facto-DSA | Facto-DSA-128 | end_to_end | 0.598354 | 0.558063 | 2692595 | 2511284 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-128 | keygen | 0.244465 | 0.242458 | 1100094 | 1091063 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-128 | sign | 0.226296 | 0.175938 | 1018332 | 791721 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-128 | verify | 0.127593 | 0.125812 | 574169 | 566156 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-256 | end_to_end | 5.143386 | 4.938979 | 23145237 | 22225406 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-256 | keygen | 2.834311 | 2.820562 | 12754400 | 12692529 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-256 | sign | 0.856235 | 0.640125 | 3853056 | 2880563 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-256 | verify | 1.452840 | 1.438521 | 6537781 | 6473345 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-512 | end_to_end | 65.966496 | 65.336270 | 296849230 | 294013217 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-512 | keygen | 42.836871 | 42.573313 | 192765918 | 191579906 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-512 | sign | 5.141379 | 4.647230 | 23136206 | 20912533 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-512 | verify | 17.988246 | 17.819625 | 80947106 | 80188313 | 30 |
| sign-11 | FlexTree | Flextree-160f | end_to_end | 79.347883 | 79.059876 | 357065475 | 355769442 | 5 |
| sign-11 | FlexTree | Flextree-160f | keygen | 1.552567 | 1.554000 | 6986550 | 6993000 | 5 |
| sign-11 | FlexTree | Flextree-160f | sign | 76.072625 | 75.752417 | 342326813 | 340885877 | 5 |
| sign-11 | FlexTree | Flextree-160f | verify | 1.722692 | 1.725667 | 7752113 | 7765502 | 5 |
| sign-11 | FlexTree | Flextree-160s | end_to_end | 982.853758 | 982.385249 | 4422841909 | 4420733621 | 5 |
| sign-11 | FlexTree | Flextree-160s | keygen | 65.453741 | 64.872041 | 294541836 | 291924185 | 5 |
| sign-11 | FlexTree | Flextree-160s | sign | 915.056908 | 915.034625 | 4117756087 | 4117655813 | 5 |
| sign-11 | FlexTree | Flextree-160s | verify | 2.343108 | 2.339083 | 10543986 | 10525874 | 5 |
| sign-11 | FlexTree | Flextree-256f | end_to_end | 125.679026 | 110.603001 | 565555615 | 497713505 | 5 |
| sign-11 | FlexTree | Flextree-256f | keygen | 6.018375 | 4.937167 | 27082688 | 22217252 | 5 |
| sign-11 | FlexTree | Flextree-256f | sign | 116.730967 | 103.064917 | 525289352 | 463792127 | 5 |
| sign-11 | FlexTree | Flextree-256f | verify | 2.929684 | 2.655334 | 13183576 | 11949003 | 5 |
| sign-11 | FlexTree | Flextree-256s | end_to_end | 1043.436858 | 1037.411125 | 4695465862 | 4668350063 | 5 |
| sign-11 | FlexTree | Flextree-256s | keygen | 52.098908 | 51.953958 | 234445086 | 233792811 | 5 |
| sign-11 | FlexTree | Flextree-256s | sign | 987.210375 | 982.083250 | 4442446688 | 4419374625 | 5 |
| sign-11 | FlexTree | Flextree-256s | verify | 4.127575 | 4.128000 | 18574088 | 18576000 | 5 |
| sign-11 | FlexTree | Flextree-384f | end_to_end | 987.689783 | 984.767001 | 4444604025 | 4431451505 | 5 |
| sign-11 | FlexTree | Flextree-384f | keygen | 49.552734 | 49.085084 | 222987301 | 220882878 | 5 |
| sign-11 | FlexTree | Flextree-384f | sign | 928.623558 | 926.150000 | 4178806012 | 4167675000 | 5 |
| sign-11 | FlexTree | Flextree-384f | verify | 9.513492 | 9.515291 | 42810712 | 42818810 | 5 |
| sign-11 | FlexTree | Flextree-384s | end_to_end | 3628.160108 | 3616.614000 | 16326720488 | 16274763000 | 5 |
| sign-11 | FlexTree | Flextree-384s | keygen | 245.746458 | 244.421708 | 1105859062 | 1099897686 | 5 |
| sign-11 | FlexTree | Flextree-384s | sign | 3378.260725 | 3369.898625 | 15202173263 | 15164543813 | 5 |
| sign-11 | FlexTree | Flextree-384s | verify | 4.152925 | 4.147375 | 18688163 | 18663188 | 5 |
| sign-11 | FlexTree | Flextree-512f | end_to_end | 2120.425508 | 2122.326584 | 9541914788 | 9550469628 | 5 |
| sign-11 | FlexTree | Flextree-512f | keygen | 142.372292 | 137.630375 | 640675312 | 619336688 | 5 |
| sign-11 | FlexTree | Flextree-512f | sign | 1965.414250 | 1973.328042 | 8844364126 | 8879976189 | 5 |
| sign-11 | FlexTree | Flextree-512f | verify | 12.638967 | 12.394000 | 56875350 | 55773000 | 5 |
| sign-11 | FlexTree | Flextree-512s | end_to_end | 7383.922883 | 7350.018709 | 33227652975 | 33075084191 | 5 |
| sign-11 | FlexTree | Flextree-512s | keygen | 558.707033 | 551.503833 | 2514181650 | 2481767249 | 5 |
| sign-11 | FlexTree | Flextree-512s | sign | 6815.836492 | 6776.217917 | 30671264213 | 30492980627 | 5 |
| sign-11 | FlexTree | Flextree-512s | verify | 9.379358 | 9.332375 | 42207112 | 41995688 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160F | end_to_end | 59.717583 | 59.349000 | 268729125 | 267070500 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160F | keygen | 0.087892 | 0.083500 | 395512 | 375750 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160F | sign | 33.561675 | 33.360541 | 151027538 | 150122435 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160F | verify | 26.068017 | 25.888834 | 117306076 | 116499753 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160S | end_to_end | 212.191066 | 214.989457 | 954859799 | 967452557 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160S | keygen | 0.083725 | 0.083666 | 376762 | 376497 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160S | sign | 117.046967 | 117.632334 | 526711350 | 529345503 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160S | verify | 95.060375 | 94.153083 | 427771688 | 423688874 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256F | end_to_end | 188.793108 | 180.985209 | 849568987 | 814433441 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256F | keygen | 0.153167 | 0.146417 | 689250 | 658877 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256F | sign | 114.065933 | 106.298250 | 513296699 | 478342125 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256F | verify | 74.574008 | 74.548917 | 335583038 | 335470127 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256S | end_to_end | 1280.481533 | 1267.944916 | 5762166900 | 5705752122 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256S | keygen | 0.145908 | 0.143000 | 656587 | 643500 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256S | sign | 653.200600 | 645.921458 | 2939402700 | 2906646561 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256S | verify | 627.135025 | 621.876292 | 2822107613 | 2798443314 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384F | end_to_end | 595.087359 | 591.759126 | 2677893114 | 2662916067 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384F | keygen | 0.364358 | 0.347125 | 1639613 | 1562063 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384F | sign | 338.848942 | 339.822250 | 1524820238 | 1529200125 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384F | verify | 255.874058 | 255.926334 | 1151433263 | 1151668503 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384S | end_to_end | 2770.130108 | 2760.812667 | 12465585487 | 12423657002 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384S | keygen | 0.336600 | 0.332666 | 1514699 | 1496997 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384S | sign | 1420.118667 | 1419.958250 | 6390534000 | 6389812125 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384S | verify | 1349.674842 | 1340.512167 | 6073536788 | 6032304752 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512F | end_to_end | 1119.696017 | 1111.185000 | 5038632075 | 5000332500 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512F | keygen | 0.586675 | 0.580458 | 2640037 | 2612061 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512F | sign | 649.795117 | 646.479583 | 2924078026 | 2909158124 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512F | verify | 469.314225 | 464.124959 | 2111914013 | 2088562316 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512S | end_to_end | 5488.355809 | 5494.037875 | 24697601140 | 24723170438 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512S | keygen | 1.202417 | 0.578500 | 5410876 | 2603250 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512S | sign | 2856.043567 | 2847.812917 | 12852196052 | 12815158127 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512S | verify | 2631.109825 | 2623.919625 | 11839994213 | 11807638313 | 5 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128f | end_to_end | 11.809956 | 11.790500 | 53144802 | 53057250 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128f | keygen | 0.852151 | 0.733750 | 3834677 | 3301875 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128f | sign | 6.501338 | 6.473562 | 29256021 | 29131029 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128f | verify | 4.456468 | 4.458854 | 20054104 | 20064843 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128s | end_to_end | 45.583673 | 44.813042 | 205126529 | 201658689 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128s | keygen | 0.854166 | 0.734396 | 3843746 | 3304784 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128s | sign | 26.023818 | 24.932500 | 117107179 | 112196250 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128s | verify | 18.705690 | 18.665896 | 84175604 | 83996532 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192f | end_to_end | 34.085453 | 33.342124 | 153384539 | 150039560 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192f | keygen | 2.134073 | 1.511104 | 9603327 | 6799968 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192f | sign | 19.771320 | 19.609771 | 88970940 | 88243970 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192f | verify | 12.180061 | 12.050978 | 54810273 | 54229403 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192s | end_to_end | 106.866850 | 106.441313 | 480900823 | 478985909 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192s | keygen | 2.136022 | 1.506917 | 9612100 | 6781127 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192s | sign | 56.397262 | 56.171020 | 253787681 | 252769592 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192s | verify | 48.333565 | 48.037875 | 217501042 | 216170440 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256f | end_to_end | 80.691462 | 80.318583 | 363111579 | 361433626 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256f | keygen | 4.836246 | 4.391854 | 21763106 | 19763343 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256f | sign | 48.054108 | 47.973855 | 216243486 | 215882345 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256f | verify | 27.801108 | 27.717166 | 125104988 | 124727249 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256s | end_to_end | 182.794639 | 181.846813 | 822575875 | 818310659 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256s | keygen | 4.838617 | 4.365875 | 21773775 | 19646438 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256s | sign | 98.804477 | 98.334063 | 444620148 | 442503284 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256s | verify | 79.151545 | 78.440125 | 356181952 | 352980565 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512f | end_to_end | 1107.072690 | 1105.756708 | 4981827104 | 4975905186 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512f | keygen | 5.601690 | 4.258583 | 25207604 | 19163624 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512f | sign | 670.160866 | 669.451209 | 3015723896 | 3012530441 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512f | verify | 431.310134 | 430.082750 | 1940895604 | 1935372375 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512s | end_to_end | 3987.932106 | 3997.727833 | 17945694477 | 17989775249 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512s | keygen | 5.572865 | 4.259791 | 25077894 | 19169060 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512s | sign | 2102.243120 | 2111.077625 | 9460094040 | 9499849313 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512s | verify | 1880.116120 | 1882.350625 | 8460522541 | 8470577813 | 9 |
| sign-14 | Lynxer | Lynxer-160f | end_to_end | 102.910984 | 102.405228 | 463099430 | 460823528 | 90 |
| sign-14 | Lynxer | Lynxer-160f | keygen | 1.546443 | 1.544167 | 6958992 | 6948752 | 90 |
| sign-14 | Lynxer | Lynxer-160f | sign | 52.553996 | 52.289459 | 236492981 | 235302563 | 90 |
| sign-14 | Lynxer | Lynxer-160f | verify | 48.810546 | 48.410292 | 219647456 | 217846314 | 90 |
| sign-14 | Lynxer | Lynxer-160s | end_to_end | 774.619116 | 775.276249 | 3485786024 | 3488743121 | 5 |
| sign-14 | Lynxer | Lynxer-160s | keygen | 1.537008 | 1.526041 | 6916537 | 6867185 | 5 |
| sign-14 | Lynxer | Lynxer-160s | sign | 389.148125 | 389.131833 | 1751166563 | 1751093249 | 5 |
| sign-14 | Lynxer | Lynxer-160s | verify | 383.933983 | 384.637666 | 1727702924 | 1730869497 | 5 |
| sign-14 | Lynxer | Lynxer-256f | end_to_end | 258.234142 | 258.559000 | 1162053637 | 1163515500 | 5 |
| sign-14 | Lynxer | Lynxer-256f | keygen | 9.583800 | 9.571500 | 43127100 | 43071750 | 5 |
| sign-14 | Lynxer | Lynxer-256f | sign | 134.082375 | 133.912750 | 603370688 | 602607375 | 5 |
| sign-14 | Lynxer | Lynxer-256f | verify | 114.567967 | 114.606958 | 515555850 | 515731311 | 5 |
| sign-14 | Lynxer | Lynxer-256s | end_to_end | 2146.844858 | 2142.872000 | 9660801862 | 9642924000 | 5 |
| sign-14 | Lynxer | Lynxer-256s | keygen | 9.672200 | 9.609208 | 43524900 | 43241436 | 5 |
| sign-14 | Lynxer | Lynxer-256s | sign | 1082.343683 | 1080.687375 | 4870546574 | 4863093188 | 5 |
| sign-14 | Lynxer | Lynxer-256s | verify | 1054.828975 | 1053.371125 | 4746730388 | 4740170063 | 5 |
| sign-14 | Lynxer | Lynxer-384f | end_to_end | 750.065717 | 745.054000 | 3375295727 | 3352743000 | 5 |
| sign-14 | Lynxer | Lynxer-384f | keygen | 22.718592 | 21.842542 | 102233664 | 98291439 | 5 |
| sign-14 | Lynxer | Lynxer-384f | sign | 387.035075 | 383.569042 | 1741657838 | 1726060689 | 5 |
| sign-14 | Lynxer | Lynxer-384f | verify | 340.312050 | 336.203625 | 1531404225 | 1512916313 | 5 |
| sign-14 | Lynxer | Lynxer-384s | end_to_end | 6193.930950 | 6158.486334 | 27872689274 | 27713188503 | 5 |
| sign-14 | Lynxer | Lynxer-384s | keygen | 23.064217 | 22.989750 | 103788975 | 103453875 | 5 |
| sign-14 | Lynxer | Lynxer-384s | sign | 3110.721192 | 3096.637000 | 13998245362 | 13934866500 | 5 |
| sign-14 | Lynxer | Lynxer-384s | verify | 3060.145542 | 3055.332417 | 13770654937 | 13748995877 | 5 |
| sign-14 | Lynxer | Lynxer-512f | end_to_end | 393.721892 | 392.860335 | 1771748515 | 1767871508 | 5 |
| sign-14 | Lynxer | Lynxer-512f | keygen | 62.424308 | 62.373042 | 280909388 | 280678689 | 5 |
| sign-14 | Lynxer | Lynxer-512f | sign | 228.822967 | 227.444792 | 1029703351 | 1023501564 | 5 |
| sign-14 | Lynxer | Lynxer-512f | verify | 102.474617 | 102.561375 | 461135777 | 461526188 | 5 |
| sign-14 | Lynxer | Lynxer-512s | end_to_end | 950.749700 | 942.646792 | 4278373650 | 4241910564 | 5 |
| sign-14 | Lynxer | Lynxer-512s | keygen | 65.579417 | 63.605750 | 295107375 | 286225875 | 5 |
| sign-14 | Lynxer | Lynxer-512s | sign | 520.045350 | 499.681250 | 2340204076 | 2248565625 | 5 |
| sign-14 | Lynxer | Lynxer-512s | verify | 365.124933 | 360.165958 | 1643062199 | 1620746811 | 5 |
| sign-15 | MORNING-ATLAS | lwrdsa128 | end_to_end | 1.176644 | 1.033542 | 5294896 | 4650937 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa128 | keygen | 0.224108 | 0.229187 | 1008487 | 1031342 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa128 | sign | 0.716684 | 0.558791 | 3225079 | 2514562 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa128 | verify | 0.235851 | 0.240458 | 1061329 | 1082063 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa192 | end_to_end | 1.980114 | 1.739876 | 8910515 | 7829440 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa192 | keygen | 0.454320 | 0.446979 | 2044440 | 2011406 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa192 | sign | 1.060143 | 0.832125 | 4770642 | 3744563 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa192 | verify | 0.465652 | 0.460271 | 2095433 | 2071217 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa256 | end_to_end | 2.118939 | 1.732938 | 9535225 | 7798221 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa256 | keygen | 0.353861 | 0.348854 | 1592375 | 1569843 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa256 | sign | 1.400759 | 1.048750 | 6303417 | 4719375 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa256 | verify | 0.364319 | 0.358979 | 1639433 | 1615406 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa512 | end_to_end | 4.251257 | 3.903959 | 19130658 | 17567813 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa512 | keygen | 0.962886 | 0.954875 | 4332985 | 4296938 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa512 | sign | 2.253989 | 1.899979 | 10142950 | 8549908 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa512 | verify | 1.034383 | 1.030626 | 4654723 | 4637815 | 90 |
| sign-16 | Octarine | Octarine-128 | end_to_end | 0.240618 | 0.185063 | 1082781 | 832786 | 90 |
| sign-16 | Octarine | Octarine-128 | keygen | 0.062145 | 0.038979 | 279654 | 175406 | 90 |
| sign-16 | Octarine | Octarine-128 | sign | 0.121625 | 0.101604 | 547315 | 457218 | 90 |
| sign-16 | Octarine | Octarine-128 | verify | 0.056847 | 0.047813 | 255812 | 215156 | 90 |
| sign-16 | Octarine | Octarine-256 | end_to_end | 0.897605 | 0.808145 | 4039223 | 3636655 | 90 |
| sign-16 | Octarine | Octarine-256 | keygen | 0.171687 | 0.170583 | 772594 | 767626 | 90 |
| sign-16 | Octarine | Octarine-256 | sign | 0.499780 | 0.362917 | 2249008 | 1633127 | 90 |
| sign-16 | Octarine | Octarine-256 | verify | 0.226138 | 0.224105 | 1017621 | 1008470 | 90 |
| sign-16 | Octarine | Octarine-512 | end_to_end | 2.394462 | 2.157291 | 10775080 | 9707812 | 90 |
| sign-16 | Octarine | Octarine-512 | keygen | 0.370634 | 0.365771 | 1667852 | 1645970 | 90 |
| sign-16 | Octarine | Octarine-512 | sign | 1.566798 | 1.327917 | 7050592 | 5975627 | 90 |
| sign-16 | Octarine | Octarine-512 | verify | 0.457030 | 0.452916 | 2056635 | 2038124 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | end_to_end | 0.382500 | 0.377896 | 1721250 | 1700530 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | keygen | 0.125190 | 0.124730 | 563354 | 561283 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | sign | 0.132093 | 0.127750 | 594417 | 574875 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | verify | 0.125218 | 0.123417 | 563479 | 555377 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | end_to_end | 0.587702 | 0.580979 | 2644659 | 2614408 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | keygen | 0.181827 | 0.182605 | 818221 | 821720 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | sign | 0.226967 | 0.204792 | 1021350 | 921564 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | verify | 0.178908 | 0.181375 | 805087 | 816188 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | end_to_end | 1.041137 | 0.983688 | 4685114 | 4426596 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | keygen | 0.290710 | 0.291271 | 1308196 | 1310717 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | sign | 0.451630 | 0.366291 | 2032335 | 1648312 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | verify | 0.298796 | 0.300625 | 1344583 | 1352813 | 90 |
| sign-18 | Origami | Origami-128 | end_to_end | 5.082097 | 5.049376 | 22869438 | 22722190 | 30 |
| sign-18 | Origami | Origami-128 | keygen | 0.200303 | 0.199833 | 901362 | 899249 | 30 |
| sign-18 | Origami | Origami-128 | sign | 2.669488 | 2.631229 | 12012694 | 11840533 | 30 |
| sign-18 | Origami | Origami-128 | verify | 2.212307 | 2.217312 | 9955382 | 9977906 | 30 |
| sign-18 | Origami | Origami-256 | end_to_end | 761.478415 | 243.256876 | 3426652869 | 1094655940 | 30 |
| sign-18 | Origami | Origami-256 | keygen | 5.233644 | 5.149625 | 23551400 | 23173313 | 30 |
| sign-18 | Origami | Origami-256 | sign | 639.263853 | 119.158625 | 2876687338 | 536213813 | 30 |
| sign-18 | Origami | Origami-256 | verify | 116.980918 | 115.038979 | 526414131 | 517675406 | 30 |
| sign-18 | Origami | Origami-384 | end_to_end | 855.610328 | 839.964875 | 3850246475 | 3779841935 | 30 |
| sign-18 | Origami | Origami-384 | keygen | 10.262857 | 10.059563 | 46182856 | 45268031 | 30 |
| sign-18 | Origami | Origami-384 | sign | 448.587954 | 432.760083 | 2018645793 | 1947420374 | 30 |
| sign-18 | Origami | Origami-384 | verify | 396.759517 | 396.379395 | 1785417825 | 1783707280 | 30 |
| sign-18 | Origami | Origami-512 | end_to_end | 2242.613182 | 1681.431479 | 10091759319 | 7566441658 | 30 |
| sign-18 | Origami | Origami-512 | keygen | 15.968839 | 15.678541 | 71859775 | 70553437 | 30 |
| sign-18 | Origami | Origami-512 | sign | 1458.074705 | 895.047021 | 6561336175 | 4027711595 | 30 |
| sign-18 | Origami | Origami-512 | verify | 768.569638 | 767.044313 | 3458563369 | 3451699406 | 30 |
| sign-19 | Phoenix | Phoenix-SHAKE-128f | end_to_end | 25.483794 | 25.372291 | 114677075 | 114175312 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128f | keygen | 1.270513 | 1.258146 | 5717308 | 5661657 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128f | sign | 23.569807 | 23.441895 | 106064133 | 105488530 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128f | verify | 0.643474 | 0.637146 | 2895633 | 2867157 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128s | end_to_end | 449.759601 | 441.077563 | 2023918206 | 1984849034 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128s | keygen | 38.754880 | 38.672792 | 174396958 | 174027562 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128s | sign | 409.462268 | 400.795958 | 1842580208 | 1803581813 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128s | verify | 1.542453 | 1.533979 | 6941040 | 6902906 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192f | end_to_end | 37.547497 | 37.536104 | 168963737 | 168912468 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192f | keygen | 1.760955 | 1.753937 | 7924298 | 7892719 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192f | sign | 34.870229 | 34.863146 | 156916029 | 156884155 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192f | verify | 0.916313 | 0.912021 | 4123410 | 4104095 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192s | end_to_end | 741.682993 | 735.384209 | 3337573469 | 3309228943 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192s | keygen | 64.768378 | 64.713270 | 291457700 | 291209717 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192s | sign | 674.606704 | 667.776500 | 3035730169 | 3004994250 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192s | verify | 2.307911 | 2.303937 | 10385600 | 10367719 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256f | end_to_end | 74.059870 | 73.787437 | 333269415 | 332043469 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256f | keygen | 3.544730 | 3.527251 | 15951284 | 15872627 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256f | sign | 68.723985 | 68.484042 | 309257933 | 308178187 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256f | verify | 1.791155 | 1.780312 | 8060198 | 8011404 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256s | end_to_end | 657.556421 | 651.974457 | 2959003896 | 2933885059 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256s | keygen | 45.729563 | 45.445146 | 205783035 | 204503157 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256s | sign | 607.865035 | 602.428542 | 2735392658 | 2710928437 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256s | verify | 3.961823 | 3.948521 | 17828202 | 17768345 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384f | end_to_end | 259.046206 | 259.264563 | 1165707927 | 1166690534 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384f | keygen | 7.306452 | 7.291395 | 32879033 | 32811280 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384f | sign | 247.705367 | 247.812458 | 1114674152 | 1115156061 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384f | verify | 4.034387 | 4.018187 | 18154742 | 18081844 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384s | end_to_end | 1575.273900 | 1573.558584 | 7088732552 | 7081013628 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-384s | keygen | 104.925383 | 104.644959 | 472164225 | 470902316 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-384s | sign | 1460.992275 | 1457.688709 | 6574465238 | 6559599191 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-384s | verify | 9.356242 | 9.302292 | 42103088 | 41860314 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512f | end_to_end | 877.032050 | 872.410542 | 3946644225 | 3925847439 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512f | keygen | 35.850850 | 35.993625 | 161328825 | 161971313 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512f | sign | 821.905183 | 817.533750 | 3698573325 | 3678901875 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512f | verify | 19.276017 | 19.486041 | 86742075 | 87687185 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512s | end_to_end | 3834.878550 | 3794.847501 | 17256953475 | 17076813755 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512s | keygen | 373.536775 | 372.724083 | 1680915488 | 1677258374 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512s | sign | 3455.159508 | 3411.400834 | 15548217788 | 15351303753 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512s | verify | 6.182267 | 6.185500 | 27820200 | 27834750 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-128f | end_to_end | 29.911466 | 29.437188 | 134601596 | 132467344 | 90 |
| sign-19 | Phoenix | Phoenix-SM3-128f | keygen | 1.411491 | 1.374166 | 6351710 | 6183747 | 90 |
| sign-19 | Phoenix | Phoenix-SM3-128f | sign | 27.725709 | 27.266938 | 124765691 | 122701219 | 90 |
| sign-19 | Phoenix | Phoenix-SM3-128f | verify | 0.774265 | 0.757875 | 3484194 | 3410438 | 90 |
| sign-19 | Phoenix | Phoenix-SM3-128s | end_to_end | 578.857100 | 540.964792 | 2604856950 | 2434341564 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-128s | keygen | 44.218333 | 44.234458 | 198982500 | 199055061 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-128s | sign | 532.853658 | 495.597875 | 2397841462 | 2230190438 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-128s | verify | 1.785108 | 1.818125 | 8032988 | 8181563 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192f | end_to_end | 79.341258 | 77.054125 | 357035663 | 346743563 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192f | keygen | 3.570275 | 3.510958 | 16066237 | 15799311 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192f | sign | 73.798850 | 71.605084 | 332094826 | 322222878 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192f | verify | 1.972133 | 1.913125 | 8874600 | 8609063 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192s | end_to_end | 1613.512508 | 1603.847333 | 7260806288 | 7217312999 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192s | keygen | 142.140225 | 138.720167 | 639631014 | 624240752 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192s | sign | 1466.296625 | 1462.291541 | 6598334812 | 6580311935 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192s | verify | 5.075658 | 4.996375 | 22840462 | 22483688 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256f | end_to_end | 151.024334 | 150.579876 | 679609502 | 677609442 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256f | keygen | 7.204775 | 7.176917 | 32421488 | 32296127 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256f | sign | 140.075750 | 139.453875 | 630340874 | 627542438 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256f | verify | 3.743809 | 3.771292 | 16847140 | 16970814 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256s | end_to_end | 1382.706350 | 1377.819708 | 6222178575 | 6200188686 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256s | keygen | 96.459417 | 96.134750 | 434067375 | 432606375 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256s | sign | 1277.609800 | 1273.308625 | 5749244100 | 5729888813 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256s | verify | 8.637133 | 8.431500 | 38867100 | 37941750 | 5 |
| sign-20 | Qing Luan | QingLuan-128 | end_to_end | 2.374077 | 2.343500 | 10683348 | 10545750 | 90 |
| sign-20 | Qing Luan | QingLuan-128 | keygen | 0.018798 | 0.018312 | 84592 | 82406 | 90 |
| sign-20 | Qing Luan | QingLuan-128 | sign | 1.616690 | 1.593813 | 7275104 | 7172156 | 90 |
| sign-20 | Qing Luan | QingLuan-128 | verify | 0.738589 | 0.731396 | 3323652 | 3291282 | 90 |
| sign-20 | Qing Luan | QingLuan-256 | end_to_end | 10.740334 | 10.728333 | 48331502 | 48277496 | 90 |
| sign-20 | Qing Luan | QingLuan-256 | keygen | 0.061940 | 0.061500 | 278731 | 276750 | 90 |
| sign-20 | Qing Luan | QingLuan-256 | sign | 7.149338 | 7.139854 | 32172023 | 32129343 | 90 |
| sign-20 | Qing Luan | QingLuan-256 | verify | 3.529055 | 3.542791 | 15880748 | 15942562 | 90 |
| sign-20 | Qing Luan | QingLuan-384 | end_to_end | 22.999188 | 22.988063 | 103496348 | 103446281 | 90 |
| sign-20 | Qing Luan | QingLuan-384 | keygen | 0.123442 | 0.122104 | 555490 | 549468 | 90 |
| sign-20 | Qing Luan | QingLuan-384 | sign | 15.310873 | 15.311687 | 68898929 | 68902594 | 90 |
| sign-20 | Qing Luan | QingLuan-384 | verify | 7.564873 | 7.554229 | 34041929 | 33994031 | 90 |
| sign-20 | Qing Luan | QingLuan-512 | end_to_end | 40.472206 | 40.208624 | 182124926 | 180938808 | 90 |
| sign-20 | Qing Luan | QingLuan-512 | keygen | 0.209773 | 0.202583 | 943977 | 911626 | 90 |
| sign-20 | Qing Luan | QingLuan-512 | sign | 26.977986 | 26.830854 | 121400937 | 120738843 | 90 |
| sign-20 | Qing Luan | QingLuan-512 | verify | 13.284447 | 13.221042 | 59780012 | 59494687 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | end_to_end | 12.278447 | 12.234250 | 55253011 | 55054123 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | keygen | 0.809119 | 0.800834 | 3641034 | 3603753 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | sign | 6.376792 | 6.346792 | 28695562 | 28560564 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | verify | 5.092537 | 5.083771 | 22916414 | 22876970 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | end_to_end | 48.660028 | 47.819021 | 218970124 | 215185595 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | keygen | 0.910823 | 0.902563 | 4098704 | 4061531 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | sign | 26.193203 | 25.291666 | 117869414 | 113812499 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | verify | 21.556001 | 21.413479 | 97002006 | 96360656 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | end_to_end | 28.641582 | 28.624438 | 128887119 | 128809971 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | keygen | 2.130417 | 2.127646 | 9586877 | 9574405 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | sign | 14.732241 | 14.702792 | 66295084 | 66162564 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | verify | 11.778924 | 11.780209 | 53005158 | 53010938 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | end_to_end | 108.795794 | 107.812750 | 489581073 | 485157375 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | keygen | 2.300072 | 2.297084 | 10350323 | 10336878 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | sign | 58.115903 | 57.003312 | 261521562 | 256514904 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | verify | 48.379819 | 48.346542 | 217709187 | 217559437 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | end_to_end | 833.482025 | 833.592375 | 3750669113 | 3751165688 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | keygen | 8.050075 | 8.059750 | 36225336 | 36268875 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | sign | 420.822400 | 421.108542 | 1893700801 | 1894988439 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | verify | 404.609550 | 404.767292 | 1820742976 | 1821452814 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | end_to_end | 7548.570458 | 7545.431292 | 33968567063 | 33954440814 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | keygen | 8.368542 | 8.340500 | 37658437 | 37532250 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | sign | 3793.505692 | 3790.464541 | 17070775612 | 17057090435 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | verify | 3746.696225 | 3746.381084 | 16860133013 | 16858714878 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | end_to_end | 192.981925 | 192.519541 | 868418662 | 866337935 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | keygen | 8.982092 | 8.993833 | 40419412 | 40472249 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | sign | 98.112975 | 98.807625 | 441508388 | 444634313 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | verify | 85.886858 | 84.718083 | 386490862 | 381231374 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | end_to_end | 912.690475 | 904.234042 | 4107107138 | 4069053189 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | keygen | 8.730784 | 8.721333 | 39288526 | 39245999 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | sign | 478.744942 | 460.831792 | 2154352238 | 2073743064 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | verify | 425.214750 | 423.872750 | 1913466374 | 1907427375 | 5 |
| sign-22 | Rhyme | Rhyme-SHAKE-128 | end_to_end | 19.792954 | 10.760687 | 89068294 | 48423092 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-128 | keygen | 19.468074 | 10.483854 | 87606332 | 47177343 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-128 | sign | 0.267215 | 0.148271 | 1202469 | 667220 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-128 | verify | 0.057665 | 0.064500 | 259494 | 290248 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-256 | end_to_end | 82.795471 | 33.305417 | 372579619 | 149874377 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-256 | keygen | 82.104855 | 32.705729 | 369471850 | 147175781 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-256 | sign | 0.587493 | 0.455937 | 2643719 | 2051719 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-256 | verify | 0.103122 | 0.102230 | 464051 | 460033 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-384 | end_to_end | 363.278427 | 203.279833 | 1634752920 | 914759249 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-384 | keygen | 362.163363 | 202.530750 | 1629735132 | 911388375 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-384 | sign | 0.984790 | 0.875062 | 4431557 | 3937781 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-384 | verify | 0.130274 | 0.138708 | 586232 | 624188 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-512 | end_to_end | 346.922082 | 151.131146 | 1561149369 | 680090157 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-512 | keygen | 345.494172 | 149.846125 | 1554723775 | 674307563 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-512 | sign | 1.254092 | 1.142792 | 5643413 | 5142564 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-512 | verify | 0.173818 | 0.174125 | 782181 | 783563 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-128 | end_to_end | 18.591972 | 11.258417 | 83663875 | 50662877 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-128 | keygen | 17.132287 | 9.767396 | 77095293 | 43953282 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-128 | sign | 1.384488 | 0.999542 | 6230195 | 4497939 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-128 | verify | 0.075197 | 0.077729 | 338387 | 349781 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-256 | end_to_end | 83.435663 | 41.419666 | 375460482 | 186388499 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-256 | keygen | 78.851368 | 39.092500 | 354831156 | 175916250 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-256 | sign | 4.439732 | 2.088667 | 19978794 | 9399002 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-256 | verify | 0.144563 | 0.143937 | 650531 | 647719 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-384 | end_to_end | 323.829048 | 104.412897 | 1457230718 | 469858034 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-384 | keygen | 320.940790 | 101.684062 | 1444233556 | 457578281 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-384 | sign | 2.645650 | 2.899979 | 11905424 | 13049908 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-384 | verify | 0.242608 | 0.241833 | 1091737 | 1088251 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-512 | end_to_end | 389.548133 | 185.059729 | 1752966601 | 832768781 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-512 | keygen | 382.450168 | 171.644791 | 1721025756 | 772401562 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-512 | sign | 6.778404 | 4.210229 | 30502819 | 18946031 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-512 | verify | 0.319561 | 0.318771 | 1438025 | 1434470 | 30 |
| sign-23 | Shuttle | SHUTTLE-128 | end_to_end | 1.362265 | 1.100729 | 6130193 | 4953281 | 90 |
| sign-23 | Shuttle | SHUTTLE-128 | keygen | 0.846569 | 0.596896 | 3809562 | 2686030 | 90 |
| sign-23 | Shuttle | SHUTTLE-128 | sign | 0.400228 | 0.398521 | 1801027 | 1793345 | 90 |
| sign-23 | Shuttle | SHUTTLE-128 | verify | 0.115468 | 0.114354 | 519604 | 514593 | 90 |
| sign-23 | Shuttle | SHUTTLE-256 | end_to_end | 1.608298 | 1.502104 | 7237339 | 6759470 | 90 |
| sign-23 | Shuttle | SHUTTLE-256 | keygen | 0.843963 | 0.773479 | 3797835 | 3480656 | 90 |
| sign-23 | Shuttle | SHUTTLE-256 | sign | 0.606011 | 0.592792 | 2727050 | 2667564 | 90 |
| sign-23 | Shuttle | SHUTTLE-256 | verify | 0.158323 | 0.154021 | 712454 | 693092 | 90 |
| sign-23 | Shuttle | SHUTTLE-512 | end_to_end | 3.620156 | 3.012562 | 16290704 | 13556529 | 90 |
| sign-23 | Shuttle | SHUTTLE-512 | keygen | 2.139777 | 1.512312 | 9628996 | 6805406 | 90 |
| sign-23 | Shuttle | SHUTTLE-512 | sign | 1.202278 | 1.196271 | 5410250 | 5383217 | 90 |
| sign-23 | Shuttle | SHUTTLE-512 | verify | 0.278102 | 0.275271 | 1251458 | 1238720 | 90 |
| sign-24 | Sigurd | Sigurd-128 | end_to_end | 10.817809 | 10.741334 | 48680140 | 48336003 | 90 |
| sign-24 | Sigurd | Sigurd-128 | keygen | 3.403838 | 3.390521 | 15317271 | 15257345 | 90 |
| sign-24 | Sigurd | Sigurd-128 | sign | 5.621908 | 5.569562 | 25298588 | 25063031 | 90 |
| sign-24 | Sigurd | Sigurd-128 | verify | 1.792062 | 1.760709 | 8064281 | 7923188 | 90 |
| sign-24 | Sigurd | Sigurd-256 | end_to_end | 69.804109 | 68.900833 | 314118492 | 310053751 | 90 |
| sign-24 | Sigurd | Sigurd-256 | keygen | 15.431317 | 15.347062 | 69440925 | 69061781 | 90 |
| sign-24 | Sigurd | Sigurd-256 | sign | 43.816835 | 42.834875 | 197175756 | 192756938 | 90 |
| sign-24 | Sigurd | Sigurd-256 | verify | 10.555958 | 10.462896 | 47501811 | 47083032 | 90 |
| sign-24 | Sigurd | Sigurd-512 | end_to_end | 530.060195 | 528.800146 | 2385270877 | 2379600657 | 90 |
| sign-24 | Sigurd | Sigurd-512 | keygen | 71.587528 | 70.921146 | 322143875 | 319145157 | 90 |
| sign-24 | Sigurd | Sigurd-512 | sign | 373.337550 | 370.512167 | 1680018973 | 1667304752 | 90 |
| sign-24 | Sigurd | Sigurd-512 | verify | 85.135118 | 84.747667 | 383108029 | 381364499 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | end_to_end | 25.406255 | 25.104312 | 114328150 | 112969406 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | keygen | 5.091494 | 5.013791 | 22911725 | 22562062 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | sign | 16.944942 | 16.698125 | 76252239 | 75141565 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | verify | 3.369819 | 3.346646 | 15164186 | 15059907 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | end_to_end | 21.921552 | 21.524854 | 98646985 | 96861841 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | keygen | 2.901945 | 2.810520 | 13058754 | 12647342 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | sign | 15.994207 | 15.616188 | 71973933 | 70272844 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | verify | 3.025400 | 3.005396 | 13614298 | 13524282 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | end_to_end | 36.987377 | 36.863438 | 166443198 | 165885471 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | keygen | 7.425025 | 7.405500 | 33412613 | 33324750 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | sign | 24.629942 | 24.594146 | 110834740 | 110673657 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | verify | 4.932410 | 4.914042 | 22195846 | 22113189 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | end_to_end | 31.724057 | 31.343041 | 142758256 | 141043687 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | keygen | 3.975392 | 3.908916 | 17889264 | 17590124 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | sign | 23.431741 | 23.030438 | 105442834 | 103636969 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | verify | 4.316924 | 4.297750 | 19426158 | 19339875 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | end_to_end | 45.492394 | 44.563041 | 204715771 | 200533687 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | keygen | 8.759034 | 8.535334 | 39415654 | 38409001 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | sign | 30.168807 | 29.128478 | 135759631 | 131078153 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | verify | 6.564552 | 6.459125 | 29540486 | 29066063 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | end_to_end | 40.239384 | 39.353292 | 181077227 | 177089814 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | keygen | 4.713194 | 4.421271 | 21209371 | 19895720 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | sign | 29.540758 | 28.925791 | 132933412 | 130166062 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | verify | 5.985432 | 5.926250 | 26934443 | 26668125 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | end_to_end | 59.318880 | 58.279958 | 266934958 | 262259811 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | keygen | 12.053690 | 11.823751 | 54241606 | 53206877 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | sign | 39.169580 | 38.295458 | 176263108 | 172329561 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | verify | 8.095610 | 7.981250 | 36430244 | 35915625 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | end_to_end | 49.082351 | 48.196062 | 220870581 | 216882281 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | keygen | 6.559743 | 6.342020 | 29518842 | 28539092 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | sign | 35.360734 | 34.576709 | 159123302 | 155595188 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | verify | 7.161875 | 7.006645 | 32228438 | 31529905 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | end_to_end | 152.981526 | 152.327750 | 688416867 | 685474873 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | keygen | 29.719715 | 28.929833 | 133738719 | 130184249 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | sign | 101.145250 | 99.767437 | 455153627 | 448953467 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | verify | 22.116560 | 21.800438 | 99524521 | 98101969 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | end_to_end | 129.071952 | 127.691334 | 580823785 | 574611003 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | keygen | 16.205242 | 15.367688 | 72923589 | 69154596 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | sign | 93.317110 | 92.004812 | 419926994 | 414021656 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | verify | 19.549600 | 19.160166 | 87973202 | 86220749 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | end_to_end | 185.933286 | 185.530855 | 836699787 | 834888848 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | keygen | 37.951469 | 36.579937 | 170781612 | 164609719 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | sign | 122.685953 | 121.472000 | 552086787 | 546624000 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | verify | 25.295864 | 25.108958 | 113831387 | 112990313 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | end_to_end | 156.699700 | 156.215479 | 705148652 | 702969656 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | keygen | 20.530659 | 19.449542 | 92387967 | 87522939 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | sign | 113.594973 | 112.144020 | 511177379 | 504648092 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | verify | 22.574068 | 22.322271 | 101583306 | 100450220 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | end_to_end | 1355.367935 | 1342.941896 | 6099155707 | 6043238532 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | keygen | 271.806198 | 262.979271 | 1223127890 | 1183406720 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | sign | 894.590557 | 887.374188 | 4025657507 | 3993183846 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | verify | 188.971180 | 186.604437 | 850370310 | 839719969 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | end_to_end | 1139.666722 | 1129.032895 | 5128500250 | 5080648030 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | keygen | 145.949445 | 136.645250 | 656772504 | 614903625 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | sign | 828.238950 | 817.842854 | 3727075277 | 3680292843 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | verify | 165.478326 | 165.182563 | 744652469 | 743321534 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | end_to_end | 1596.821419 | 1590.492854 | 7185696387 | 7157217843 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | keygen | 324.162725 | 322.886188 | 1458732261 | 1452987844 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | sign | 1050.464481 | 1044.651229 | 4727090165 | 4700930531 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | verify | 222.194214 | 220.920521 | 999873962 | 994142342 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | end_to_end | 1364.672432 | 1342.733896 | 6141025943 | 6042302532 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | keygen | 171.080579 | 170.622417 | 769862604 | 767800877 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | sign | 992.654732 | 974.943042 | 4466946295 | 4387243687 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | verify | 200.937121 | 200.627396 | 904217044 | 902823282 | 90 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | end_to_end | 57.985809 | 58.220042 | 260936139 | 261990189 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | keygen | 19.780950 | 19.756000 | 89014276 | 88902000 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | sign | 33.933817 | 34.260917 | 152702176 | 154174127 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | verify | 4.271042 | 4.240417 | 19219687 | 19081877 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | end_to_end | 141.092958 | 136.154792 | 634918313 | 612696564 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | keygen | 52.328458 | 52.256125 | 235478063 | 235152563 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | sign | 77.902842 | 76.049250 | 350562788 | 342221625 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | verify | 10.861658 | 10.772708 | 48877462 | 48477186 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | end_to_end | 405.548317 | 391.511000 | 1824967427 | 1761799500 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | keygen | 134.491100 | 120.849750 | 605209950 | 543823875 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | sign | 244.126375 | 227.720209 | 1098568688 | 1024740941 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | verify | 26.930842 | 26.754750 | 121188788 | 120396375 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | end_to_end | 3024.170992 | 3059.370875 | 13608769464 | 13767168938 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | keygen | 1162.104842 | 1102.624834 | 5229471789 | 4961811753 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | sign | 1658.357267 | 1741.747959 | 7462607701 | 7837865816 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | verify | 203.708883 | 201.052375 | 916689974 | 904735688 | 5 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | end_to_end | 64.388108 | 63.202208 | 289746487 | 284409938 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | keygen | 21.366550 | 19.293937 | 96149473 | 86822719 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | sign | 39.453169 | 37.964020 | 177539258 | 170838092 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | verify | 3.568390 | 3.349229 | 16057756 | 15071531 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | end_to_end | 104.197012 | 101.457834 | 468886555 | 456560253 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | keygen | 29.964120 | 27.240833 | 134838540 | 122583749 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | sign | 68.201513 | 64.016563 | 306906807 | 288074531 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | verify | 6.031380 | 5.514687 | 27141209 | 24816092 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | end_to_end | 321.739008 | 325.877709 | 1447825537 | 1466449691 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | keygen | 97.106974 | 86.808562 | 436981385 | 390638531 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | sign | 205.195276 | 186.542229 | 923378744 | 839440031 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | verify | 19.436757 | 16.899729 | 87465408 | 76048781 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | end_to_end | 2569.993463 | 2469.316834 | 11564970582 | 11111925751 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | keygen | 776.958445 | 652.528166 | 3496313004 | 2936376749 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | sign | 1686.677454 | 1470.750188 | 7590048542 | 6618375844 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | verify | 106.357563 | 97.746625 | 478609036 | 439859813 | 90 |
| sign-28 | SYDO | sydo_160f | end_to_end | 89.264469 | 87.648062 | 401690113 | 394416281 | 90 |
| sign-28 | SYDO | sydo_160f | keygen | 0.185644 | 0.173708 | 835396 | 781688 | 90 |
| sign-28 | SYDO | sydo_160f | sign | 47.242346 | 46.602917 | 212590556 | 209713127 | 90 |
| sign-28 | SYDO | sydo_160f | verify | 41.836480 | 40.908958 | 188264160 | 184090311 | 90 |
| sign-28 | SYDO | sydo_160s | end_to_end | 246.464708 | 245.914271 | 1109091185 | 1106614220 | 90 |
| sign-28 | SYDO | sydo_160s | keygen | 0.154018 | 0.150000 | 693083 | 675000 | 90 |
| sign-28 | SYDO | sydo_160s | sign | 126.858128 | 126.367708 | 570861575 | 568654688 | 90 |
| sign-28 | SYDO | sydo_160s | verify | 119.452561 | 118.991021 | 537536527 | 535459595 | 90 |
| sign-28 | SYDO | sydo_256f | end_to_end | 183.632483 | 182.899521 | 826346175 | 823047847 | 90 |
| sign-28 | SYDO | sydo_256f | keygen | 0.262044 | 0.254375 | 1179200 | 1144688 | 90 |
| sign-28 | SYDO | sydo_256f | sign | 96.402087 | 96.218375 | 433809390 | 432982688 | 90 |
| sign-28 | SYDO | sydo_256f | verify | 86.968352 | 86.498688 | 391357585 | 389244094 | 90 |
| sign-28 | SYDO | sydo_256s | end_to_end | 476.158162 | 475.264229 | 2142711729 | 2138689031 | 90 |
| sign-28 | SYDO | sydo_256s | keygen | 0.259027 | 0.254625 | 1165621 | 1145810 | 90 |
| sign-28 | SYDO | sydo_256s | sign | 243.518816 | 242.484771 | 1095834673 | 1091181467 | 90 |
| sign-28 | SYDO | sydo_256s | verify | 232.380319 | 232.129938 | 1045711435 | 1044584719 | 90 |
| sign-28 | SYDO | sydo_512f | end_to_end | 486.556869 | 486.086687 | 2189505912 | 2187390094 | 90 |
| sign-28 | SYDO | sydo_512f | keygen | 0.078403 | 0.076980 | 352813 | 346408 | 90 |
| sign-28 | SYDO | sydo_512f | sign | 259.188321 | 258.779104 | 1166347446 | 1164505968 | 90 |
| sign-28 | SYDO | sydo_512f | verify | 227.290145 | 227.034146 | 1022805654 | 1021653655 | 90 |
| sign-28 | SYDO | sydo_512s | end_to_end | 828.915392 | 823.169062 | 3730119266 | 3704260779 | 90 |
| sign-28 | SYDO | sydo_512s | keygen | 0.078732 | 0.076000 | 354296 | 342000 | 90 |
| sign-28 | SYDO | sydo_512s | sign | 437.078914 | 432.218667 | 1966855114 | 1944984002 | 90 |
| sign-28 | SYDO | sydo_512s | verify | 391.757746 | 389.813959 | 1762909856 | 1754162813 | 90 |
| sign-29 | Tins | Tins128 | end_to_end | 287.699170 | 283.832146 | 1294646263 | 1277244659 | 90 |
| sign-29 | Tins | Tins128 | keygen | 0.103422 | 0.097709 | 465398 | 439688 | 90 |
| sign-29 | Tins | Tins128 | sign | 150.969339 | 147.919459 | 679362027 | 665637563 | 90 |
| sign-29 | Tins | Tins128 | verify | 136.626408 | 136.194729 | 614818838 | 612876281 | 90 |
| sign-29 | Tins | Tins256 | end_to_end | 1194.328883 | 1190.491916 | 5374479974 | 5357213622 | 5 |
| sign-29 | Tins | Tins256 | keygen | 0.386042 | 0.385792 | 1737187 | 1736064 | 5 |
| sign-29 | Tins | Tins256 | sign | 603.779341 | 605.926041 | 2717007036 | 2726667185 | 5 |
| sign-29 | Tins | Tins256 | verify | 590.163500 | 596.403125 | 2655735751 | 2683814063 | 5 |
| sign-29 | Tins | Tins512 | end_to_end | 5050.275933 | 5035.956208 | 22726241699 | 22661802936 | 5 |
| sign-29 | Tins | Tins512 | keygen | 2.265558 | 2.290541 | 10195011 | 10307435 | 5 |
| sign-29 | Tins | Tins512 | sign | 2531.485225 | 2516.803792 | 11391683513 | 11325617064 | 5 |
| sign-29 | Tins | Tins512 | verify | 2516.525150 | 2496.512084 | 11324363175 | 11234304378 | 5 |
| sign-30 | TRINE | TRINE-128-Balanced | end_to_end | 6038.362435 | 5903.194500 | 27172630959 | 26564375250 | 9 |
| sign-30 | TRINE | TRINE-128-Balanced | keygen | 0.910051 | 0.907250 | 4095230 | 4082625 | 9 |
| sign-30 | TRINE | TRINE-128-Balanced | sign | 3641.196319 | 3623.379083 | 16385383437 | 16305205874 | 9 |
| sign-30 | TRINE | TRINE-128-Balanced | verify | 2396.256065 | 2339.844917 | 10783152292 | 10529302127 | 9 |
| sign-30 | TRINE | TRINE-128-ShortSig | end_to_end | 2217.219398 | 2141.043625 | 9977487292 | 9634696313 | 9 |
| sign-30 | TRINE | TRINE-128-ShortSig | keygen | 2.367907 | 2.366042 | 10655583 | 10647189 | 9 |
| sign-30 | TRINE | TRINE-128-ShortSig | sign | 1567.624704 | 1636.551292 | 7054311167 | 7364480814 | 9 |
| sign-30 | TRINE | TRINE-128-ShortSig | verify | 647.226787 | 670.338667 | 2912520542 | 3016524002 | 9 |
| sign-30 | TRINE | TRINE-256-Balanced | end_to_end | 36768.683509 | 34958.359917 | 165459075791 | 157312619627 | 9 |
| sign-30 | TRINE | TRINE-256-Balanced | keygen | 3.689866 | 3.670750 | 16604396 | 16518375 | 9 |
| sign-30 | TRINE | TRINE-256-Balanced | sign | 22067.494268 | 21416.357583 | 99303724208 | 96373609124 | 9 |
| sign-30 | TRINE | TRINE-256-Balanced | verify | 14697.499375 | 13959.814709 | 66138747188 | 62819166191 | 9 |
| sign-30 | TRINE | TRINE-256-ShortSig | end_to_end | 13393.060315 | 13146.249751 | 60268771417 | 59158123880 | 9 |
| sign-30 | TRINE | TRINE-256-ShortSig | keygen | 11.642926 | 11.653125 | 52393167 | 52439063 | 9 |
| sign-30 | TRINE | TRINE-256-ShortSig | sign | 9460.422972 | 8994.365625 | 42571903374 | 40474645313 | 9 |
| sign-30 | TRINE | TRINE-256-ShortSig | verify | 3920.994417 | 4140.422709 | 17644474876 | 18631902191 | 9 |
| sign-30 | TRINE | TRINE-512-Balanced | end_to_end | 720164.425604 | 724384.796375 | 3240739915219 | 3259731583688 | 6 |
| sign-30 | TRINE | TRINE-512-Balanced | keygen | 41.448007 | 41.544979 | 186516032 | 186952406 | 6 |
| sign-30 | TRINE | TRINE-512-Balanced | sign | 435773.753736 | 439662.391937 | 1960981891813 | 1978480763719 | 6 |
| sign-30 | TRINE | TRINE-512-Balanced | verify | 284349.223861 | 284681.180459 | 1279571507375 | 1281065312063 | 6 |
| sign-30 | TRINE | TRINE-512-ShortSig | end_to_end | 260973.510153 | 256951.689333 | 1174380795688 | 1156282601999 | 9 |
| sign-30 | TRINE | TRINE-512-ShortSig | keygen | 122.061856 | 122.084791 | 549278353 | 549381560 | 9 |
| sign-30 | TRINE | TRINE-512-ShortSig | sign | 181306.584630 | 177760.184292 | 815879630834 | 799920829314 | 9 |
| sign-30 | TRINE | TRINE-512-ShortSig | verify | 79544.863667 | 79076.088792 | 357951886501 | 355842399564 | 9 |
| sign-31 | TSUOV | TSUOV_128 | end_to_end | 4.911134 | 4.843791 | 22100102 | 21797060 | 90 |
| sign-31 | TSUOV | TSUOV_128 | keygen | 1.413513 | 1.391792 | 6360810 | 6263062 | 90 |
| sign-31 | TSUOV | TSUOV_128 | sign | 1.933294 | 1.909687 | 8699823 | 8593594 | 90 |
| sign-31 | TSUOV | TSUOV_128 | verify | 1.564326 | 1.540292 | 7039469 | 6931314 | 90 |
| sign-31 | TSUOV | TSUOV_256 | end_to_end | 33.172207 | 32.858480 | 149274931 | 147863158 | 90 |
| sign-31 | TSUOV | TSUOV_256 | keygen | 9.466186 | 9.272875 | 42597835 | 41727938 | 90 |
| sign-31 | TSUOV | TSUOV_256 | sign | 12.941545 | 12.839647 | 58236952 | 57778409 | 90 |
| sign-31 | TSUOV | TSUOV_256 | verify | 10.764476 | 10.585333 | 48440144 | 47633999 | 90 |
| sign-31 | TSUOV | TSUOV_512 | end_to_end | 330.690929 | 328.329687 | 1488109179 | 1477483594 | 90 |
| sign-31 | TSUOV | TSUOV_512 | keygen | 110.595587 | 108.827313 | 497680142 | 489722909 | 90 |
| sign-31 | TSUOV | TSUOV_512 | sign | 111.762881 | 110.314812 | 502932963 | 496416654 | 90 |
| sign-31 | TSUOV | TSUOV_512 | verify | 108.332461 | 106.806500 | 487496075 | 480629252 | 90 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | end_to_end | 38.846850 | 35.868708 | 174810825 | 161409186 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | keygen | 27.279225 | 27.129958 | 122756512 | 122084811 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | sign | 11.537583 | 8.251250 | 51919125 | 37130625 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | verify | 0.030042 | 0.027625 | 135188 | 124313 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | end_to_end | 497.326567 | 496.140293 | 2237969551 | 2232631319 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | keygen | 491.901900 | 492.053209 | 2213558550 | 2214239441 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | sign | 4.940767 | 3.625750 | 22233451 | 16315875 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | verify | 0.483900 | 0.482667 | 2177550 | 2172002 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | end_to_end | 2171.780467 | 2124.359250 | 9773012100 | 9559616625 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | keygen | 2150.368166 | 2111.808666 | 9676656749 | 9503138997 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | sign | 20.565858 | 16.379292 | 92546363 | 73706814 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | verify | 0.846442 | 0.847708 | 3808988 | 3814686 | 5 |
| sign-34 | YuanYang.DSA | yuanyang-1024 | end_to_end | 4.817875 | 4.786209 | 21680437 | 21537941 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-1024 | keygen | 3.587710 | 3.554041 | 16144693 | 15993187 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-1024 | sign | 1.185265 | 1.157229 | 5333694 | 5207531 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-1024 | verify | 0.044900 | 0.045562 | 202050 | 205031 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-2048 | end_to_end | 15.926722 | 15.821709 | 71670251 | 71197688 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-2048 | keygen | 12.616896 | 12.271334 | 56776031 | 55221001 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-2048 | sign | 3.214961 | 2.487813 | 14467326 | 11195159 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-2048 | verify | 0.094865 | 0.090438 | 426894 | 406969 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-512 | end_to_end | 3.219018 | 2.979957 | 14485581 | 13409809 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-512 | keygen | 2.531726 | 2.356354 | 11392768 | 10603593 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-512 | sign | 0.664561 | 0.588020 | 2990525 | 2646092 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-512 | verify | 0.022731 | 0.022708 | 102288 | 102188 | 30 |
