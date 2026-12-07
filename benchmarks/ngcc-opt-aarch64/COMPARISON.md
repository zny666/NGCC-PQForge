# AArch64 优化完整性能表

[完整 CSV](comparison.csv) · [环境与验证说明](README.md)

当前采用实现共 114 个候选、567 个参数、2228 行操作统计。耗时单位 ms；N 为该操作的实测样本数。各行后端、接口及其余统计量见 CSV。

## hash

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| hash-01 | AFS-TrEDM | AFS-TrEDM-1024 | end_to_end | 0.002099 | 0.002000 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-1024 | hash | 0.002099 | 0.002000 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-512 | end_to_end | 0.000969 | 0.000750 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-512 | hash | 0.000969 | 0.000750 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-768 | end_to_end | 0.001026 | 0.000959 | 90 |
| hash-01 | AFS-TrEDM | AFS-TrEDM-768 | hash | 0.001026 | 0.000959 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | end_to_end | 0.006034 | 0.005250 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | hash | 0.006034 | 0.005250 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | end_to_end | 0.003050 | 0.002958 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | hash | 0.003050 | 0.002958 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | end_to_end | 0.004297 | 0.003875 | 90 |
| hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | hash | 0.004297 | 0.003875 | 90 |
| hash-03 | C Hash | CHash_1024 | end_to_end | 0.001187 | 0.001180 | 90 |
| hash-03 | C Hash | CHash_1024 | hash | 0.001187 | 0.001180 | 90 |
| hash-03 | C Hash | CHash_512 | end_to_end | 0.001205 | 0.001218 | 90 |
| hash-03 | C Hash | CHash_512 | hash | 0.001205 | 0.001218 | 90 |
| hash-04 | CHAMP | CHAMP-1024 | end_to_end | 0.008823 | 0.008684 | 90 |
| hash-04 | CHAMP | CHAMP-1024 | hash | 0.008823 | 0.008684 | 90 |
| hash-04 | CHAMP | CHAMP-512 | end_to_end | 0.002134 | 0.002137 | 90 |
| hash-04 | CHAMP | CHAMP-512 | hash | 0.002134 | 0.002137 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-1024 | end_to_end | 0.006157 | 0.006166 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-1024 | hash | 0.006157 | 0.006166 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-512 | end_to_end | 0.001806 | 0.001708 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-512 | hash | 0.001806 | 0.001708 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-768 | end_to_end | 0.002467 | 0.002458 | 90 |
| hash-05 | Cryptographic Hash Algorithm uHash | uHash-768 | hash | 0.002467 | 0.002458 | 90 |
| hash-06 | Cuishen | Cuishen-1024 | end_to_end | 0.000192 | 0.000181 | 90 |
| hash-06 | Cuishen | Cuishen-1024 | hash | 0.000192 | 0.000181 | 90 |
| hash-06 | Cuishen | Cuishen-512 | end_to_end | 0.000158 | 0.000151 | 90 |
| hash-06 | Cuishen | Cuishen-512 | hash | 0.000158 | 0.000151 | 90 |
| hash-06 | Cuishen | Cuishen-768 | end_to_end | 0.000181 | 0.000179 | 90 |
| hash-06 | Cuishen | Cuishen-768 | hash | 0.000181 | 0.000179 | 90 |
| hash-07 | Dragon Hash Family | Dragon-1024 | end_to_end | 0.000141 | 0.000140 | 90 |
| hash-07 | Dragon Hash Family | Dragon-1024 | hash | 0.000141 | 0.000140 | 90 |
| hash-07 | Dragon Hash Family | Dragon-512 | end_to_end | 0.000134 | 0.000135 | 90 |
| hash-07 | Dragon Hash Family | Dragon-512 | hash | 0.000134 | 0.000135 | 90 |
| hash-07 | Dragon Hash Family | Dragon-768 | end_to_end | 0.000148 | 0.000148 | 90 |
| hash-07 | Dragon Hash Family | Dragon-768 | hash | 0.000148 | 0.000148 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-256 | end_to_end | 0.000150 | 0.000146 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-256 | hash | 0.000150 | 0.000146 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-384 | end_to_end | 0.000151 | 0.000151 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-384 | hash | 0.000151 | 0.000151 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-512 | end_to_end | 0.000139 | 0.000139 | 90 |
| hash-07 | Dragon Hash Family | Dragon-XOF-512 | hash | 0.000139 | 0.000139 | 90 |
| hash-08 | Duet | Duet-1024 | end_to_end | 0.000889 | 0.000889 | 90 |
| hash-08 | Duet | Duet-1024 | hash | 0.000889 | 0.000889 | 90 |
| hash-08 | Duet | Duet-512 | end_to_end | 0.000687 | 0.000685 | 90 |
| hash-08 | Duet | Duet-512 | hash | 0.000687 | 0.000685 | 90 |
| hash-08 | Duet | Duet-768 | end_to_end | 0.000902 | 0.000892 | 90 |
| hash-08 | Duet | Duet-768 | hash | 0.000902 | 0.000892 | 90 |
| hash-09 | Eijen Hash Function | Eijen-1024 | end_to_end | 0.000140 | 0.000140 | 90 |
| hash-09 | Eijen Hash Function | Eijen-1024 | hash | 0.000140 | 0.000140 | 90 |
| hash-09 | Eijen Hash Function | Eijen-256 | end_to_end | 0.000140 | 0.000138 | 90 |
| hash-09 | Eijen Hash Function | Eijen-256 | hash | 0.000140 | 0.000138 | 90 |
| hash-09 | Eijen Hash Function | Eijen-384 | end_to_end | 0.000139 | 0.000139 | 90 |
| hash-09 | Eijen Hash Function | Eijen-384 | hash | 0.000139 | 0.000139 | 90 |
| hash-09 | Eijen Hash Function | Eijen-512 | end_to_end | 0.000140 | 0.000140 | 90 |
| hash-09 | Eijen Hash Function | Eijen-512 | hash | 0.000140 | 0.000140 | 90 |
| hash-09 | Eijen Hash Function | Eijen-768 | end_to_end | 0.000144 | 0.000140 | 90 |
| hash-09 | Eijen Hash Function | Eijen-768 | hash | 0.000144 | 0.000140 | 90 |
| hash-10 | FEILIAN | FEILIAN1024 | end_to_end | 0.000439 | 0.000417 | 90 |
| hash-10 | FEILIAN | FEILIAN1024 | hash | 0.000439 | 0.000417 | 90 |
| hash-10 | FEILIAN | FEILIAN512 | end_to_end | 0.000182 | 0.000182 | 90 |
| hash-10 | FEILIAN | FEILIAN512 | hash | 0.000182 | 0.000182 | 90 |
| hash-10 | FEILIAN | FEILIAN768 | end_to_end | 0.000190 | 0.000186 | 90 |
| hash-10 | FEILIAN | FEILIAN768 | hash | 0.000190 | 0.000186 | 90 |
| hash-11 | Garnet | Garnet_1024 | end_to_end | 0.001005 | 0.001000 | 90 |
| hash-11 | Garnet | Garnet_1024 | hash | 0.001005 | 0.001000 | 90 |
| hash-11 | Garnet | Garnet_1024_DM4x4 | end_to_end | 0.001068 | 0.001000 | 90 |
| hash-11 | Garnet | Garnet_1024_DM4x4 | hash | 0.001068 | 0.001000 | 90 |
| hash-11 | Garnet | Garnet_512_Cap1024 | end_to_end | 0.000907 | 0.000875 | 90 |
| hash-11 | Garnet | Garnet_512_Cap1024 | hash | 0.000907 | 0.000875 | 90 |
| hash-11 | Garnet | Garnet_512_Cap512 | end_to_end | 0.000901 | 0.000875 | 90 |
| hash-11 | Garnet | Garnet_512_Cap512 | hash | 0.000901 | 0.000875 | 90 |
| hash-11 | Garnet | Garnet_512_Cap640 | end_to_end | 0.001072 | 0.000917 | 90 |
| hash-11 | Garnet | Garnet_512_Cap640 | hash | 0.001072 | 0.000917 | 90 |
| hash-11 | Garnet | Garnet_512_Cap768 | end_to_end | 0.000910 | 0.000875 | 90 |
| hash-11 | Garnet | Garnet_512_Cap768 | hash | 0.000910 | 0.000875 | 90 |
| hash-11 | Garnet | Garnet_512_Cap896 | end_to_end | 0.000934 | 0.000875 | 90 |
| hash-11 | Garnet | Garnet_512_Cap896 | hash | 0.000934 | 0.000875 | 90 |
| hash-11 | Garnet | Garnet_768 | end_to_end | 0.000965 | 0.000917 | 90 |
| hash-11 | Garnet | Garnet_768 | hash | 0.000965 | 0.000917 | 90 |
| hash-12 | Iphe | Iphe-1024 | end_to_end | 0.000275 | 0.000277 | 90 |
| hash-12 | Iphe | Iphe-1024 | hash | 0.000275 | 0.000277 | 90 |
| hash-12 | Iphe | Iphe-512 | end_to_end | 0.000270 | 0.000275 | 90 |
| hash-12 | Iphe | Iphe-512 | hash | 0.000270 | 0.000275 | 90 |
| hash-12 | Iphe | Iphe-768 | end_to_end | 0.000271 | 0.000274 | 90 |
| hash-12 | Iphe | Iphe-768 | hash | 0.000271 | 0.000274 | 90 |
| hash-13 | JuziHash | JuziHash-1024 | end_to_end | 0.001625 | 0.001625 | 90 |
| hash-13 | JuziHash | JuziHash-1024 | hash | 0.001625 | 0.001625 | 90 |
| hash-13 | JuziHash | JuziHash-512 | end_to_end | 0.001652 | 0.001584 | 90 |
| hash-13 | JuziHash | JuziHash-512 | hash | 0.001652 | 0.001584 | 90 |
| hash-14 | Laurus | Laurus-1024 | end_to_end | 0.000235 | 0.000235 | 90 |
| hash-14 | Laurus | Laurus-1024 | hash | 0.000235 | 0.000235 | 90 |
| hash-14 | Laurus | Laurus-512 | end_to_end | 0.000233 | 0.000234 | 90 |
| hash-14 | Laurus | Laurus-512 | hash | 0.000233 | 0.000234 | 90 |
| hash-14 | Laurus | Laurus-768 | end_to_end | 0.000234 | 0.000234 | 90 |
| hash-14 | Laurus | Laurus-768 | hash | 0.000234 | 0.000234 | 90 |
| hash-14 | Laurus | Laurus-XOF | end_to_end | 0.000446 | 0.000447 | 90 |
| hash-14 | Laurus | Laurus-XOF | hash | 0.000446 | 0.000447 | 90 |
| hash-15 | Litchi | litchi_1024 | end_to_end | 0.000217 | 0.000218 | 90 |
| hash-15 | Litchi | litchi_1024 | hash | 0.000217 | 0.000218 | 90 |
| hash-15 | Litchi | litchi_512 | end_to_end | 0.000226 | 0.000226 | 90 |
| hash-15 | Litchi | litchi_512 | hash | 0.000226 | 0.000226 | 90 |
| hash-15 | Litchi | litchi_768 | end_to_end | 0.000219 | 0.000217 | 90 |
| hash-15 | Litchi | litchi_768 | hash | 0.000219 | 0.000217 | 90 |
| hash-15 | Litchi | litchi_xof | end_to_end | 0.000218 | 0.000218 | 90 |
| hash-15 | Litchi | litchi_xof | hash | 0.000218 | 0.000218 | 90 |
| hash-16 | LLH | LLH-1024 | end_to_end | 0.001194 | 0.001191 | 90 |
| hash-16 | LLH | LLH-1024 | hash | 0.001194 | 0.001191 | 90 |
| hash-16 | LLH | LLH-256 | end_to_end | 0.000260 | 0.000260 | 90 |
| hash-16 | LLH | LLH-256 | hash | 0.000260 | 0.000260 | 90 |
| hash-16 | LLH | LLH-512 | end_to_end | 0.000255 | 0.000255 | 90 |
| hash-16 | LLH | LLH-512 | hash | 0.000255 | 0.000255 | 90 |
| hash-16 | LLH | LLH-768 | end_to_end | 0.000989 | 0.000990 | 90 |
| hash-16 | LLH | LLH-768 | hash | 0.000989 | 0.000990 | 90 |
| hash-17 | MasterCube | MasterCube-1024 | end_to_end | 0.001569 | 0.001511 | 90 |
| hash-17 | MasterCube | MasterCube-1024 | hash | 0.001569 | 0.001511 | 90 |
| hash-17 | MasterCube | MasterCube-512 | end_to_end | 0.000432 | 0.000430 | 90 |
| hash-17 | MasterCube | MasterCube-512 | hash | 0.000432 | 0.000430 | 90 |
| hash-17 | MasterCube | MasterCube-768 | end_to_end | 0.000821 | 0.000833 | 90 |
| hash-17 | MasterCube | MasterCube-768 | hash | 0.000821 | 0.000833 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-1024 | end_to_end | 0.000150 | 0.000144 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-1024 | hash | 0.000150 | 0.000144 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384 | end_to_end | 0.000138 | 0.000136 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384 | hash | 0.000138 | 0.000136 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-1024 | end_to_end | 0.000140 | 0.000139 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-1024 | hash | 0.000140 | 0.000139 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-2048 | end_to_end | 0.000257 | 0.000257 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-2048 | hash | 0.000257 | 0.000257 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-256 | end_to_end | 0.000137 | 0.000137 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-384-XOF-256 | hash | 0.000137 | 0.000137 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512 | end_to_end | 0.000141 | 0.000137 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512 | hash | 0.000141 | 0.000137 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-1024 | end_to_end | 0.000142 | 0.000138 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-1024 | hash | 0.000142 | 0.000138 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-2048 | end_to_end | 0.000259 | 0.000259 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-2048 | hash | 0.000259 | 0.000259 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-256 | end_to_end | 0.000137 | 0.000137 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-512-XOF-256 | hash | 0.000137 | 0.000137 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-768 | end_to_end | 0.000151 | 0.000152 | 90 |
| hash-18 | Megascon Hash Function | MEGASCON-768 | hash | 0.000151 | 0.000152 | 90 |
| hash-19 | MoFang Hash Function | MoFang-1024 | end_to_end | 0.000136 | 0.000135 | 90 |
| hash-19 | MoFang Hash Function | MoFang-1024 | hash | 0.000136 | 0.000135 | 90 |
| hash-19 | MoFang Hash Function | MoFang-256 | end_to_end | 0.000074 | 0.000074 | 90 |
| hash-19 | MoFang Hash Function | MoFang-256 | hash | 0.000074 | 0.000074 | 90 |
| hash-19 | MoFang Hash Function | MoFang-256-XOF | end_to_end | 0.000089 | 0.000089 | 90 |
| hash-19 | MoFang Hash Function | MoFang-256-XOF | hash | 0.000089 | 0.000089 | 90 |
| hash-19 | MoFang Hash Function | MoFang-512 | end_to_end | 0.000084 | 0.000083 | 90 |
| hash-19 | MoFang Hash Function | MoFang-512 | hash | 0.000084 | 0.000083 | 90 |
| hash-19 | MoFang Hash Function | MoFang-768 | end_to_end | 0.000132 | 0.000132 | 90 |
| hash-19 | MoFang Hash Function | MoFang-768 | hash | 0.000132 | 0.000132 | 90 |
| hash-19 | MoFang Hash Function | MoFang-768-XOF | end_to_end | 0.000240 | 0.000241 | 90 |
| hash-19 | MoFang Hash Function | MoFang-768-XOF | hash | 0.000240 | 0.000241 | 90 |
| hash-20 | Mozi Hash Function | MOZI-1024 | end_to_end | 0.000212 | 0.000211 | 90 |
| hash-20 | Mozi Hash Function | MOZI-1024 | hash | 0.000212 | 0.000211 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384 | end_to_end | 0.000183 | 0.000183 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384 | hash | 0.000183 | 0.000183 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-1024 | end_to_end | 0.000201 | 0.000199 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-1024 | hash | 0.000201 | 0.000199 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-2048 | end_to_end | 0.000363 | 0.000362 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-2048 | hash | 0.000363 | 0.000362 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-256 | end_to_end | 0.000188 | 0.000185 | 90 |
| hash-20 | Mozi Hash Function | MOZI-384-XOF-256 | hash | 0.000188 | 0.000185 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512 | end_to_end | 0.000175 | 0.000174 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512 | hash | 0.000175 | 0.000174 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-1024 | end_to_end | 0.000200 | 0.000195 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-1024 | hash | 0.000200 | 0.000195 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-2048 | end_to_end | 0.000355 | 0.000356 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-2048 | hash | 0.000355 | 0.000356 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-256 | end_to_end | 0.000187 | 0.000181 | 90 |
| hash-20 | Mozi Hash Function | MOZI-512-XOF-256 | hash | 0.000187 | 0.000181 | 90 |
| hash-20 | Mozi Hash Function | MOZI-768 | end_to_end | 0.000216 | 0.000216 | 90 |
| hash-20 | Mozi Hash Function | MOZI-768 | hash | 0.000216 | 0.000216 | 90 |
| hash-21 | Neulaser | Neulaser-1024 | end_to_end | 0.001402 | 0.001398 | 90 |
| hash-21 | Neulaser | Neulaser-1024 | hash | 0.001402 | 0.001398 | 90 |
| hash-21 | Neulaser | Neulaser-512 | end_to_end | 0.000976 | 0.000950 | 90 |
| hash-21 | Neulaser | Neulaser-512 | hash | 0.000976 | 0.000950 | 90 |
| hash-21 | Neulaser | Neulaser-768 | end_to_end | 0.001137 | 0.001123 | 90 |
| hash-21 | Neulaser | Neulaser-768 | hash | 0.001137 | 0.001123 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | end_to_end | 0.001411 | 0.001125 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | hash | 0.001411 | 0.001125 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | end_to_end | 0.001056 | 0.000792 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | hash | 0.001056 | 0.000792 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | end_to_end | 0.000893 | 0.000750 | 90 |
| hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | hash | 0.000893 | 0.000750 | 90 |
| hash-23 | QILIN | QILIN-1024 | end_to_end | 0.000431 | 0.000427 | 90 |
| hash-23 | QILIN | QILIN-1024 | hash | 0.000431 | 0.000427 | 90 |
| hash-23 | QILIN | QILIN-512 | end_to_end | 0.000324 | 0.000323 | 90 |
| hash-23 | QILIN | QILIN-512 | hash | 0.000324 | 0.000323 | 90 |
| hash-23 | QILIN | QILIN-768 | end_to_end | 0.000377 | 0.000375 | 90 |
| hash-23 | QILIN | QILIN-768 | hash | 0.000377 | 0.000375 | 90 |
| hash-24 | QuantaSylva Hash | QSH-1024 | end_to_end | 0.001762 | 0.001739 | 90 |
| hash-24 | QuantaSylva Hash | QSH-1024 | hash | 0.001762 | 0.001739 | 90 |
| hash-24 | QuantaSylva Hash | QSH-512 | end_to_end | 0.001439 | 0.001418 | 90 |
| hash-24 | QuantaSylva Hash | QSH-512 | hash | 0.001439 | 0.001418 | 90 |
| hash-24 | QuantaSylva Hash | QSH-768 | end_to_end | 0.001768 | 0.001773 | 90 |
| hash-24 | QuantaSylva Hash | QSH-768 | hash | 0.001768 | 0.001773 | 90 |
| hash-25 | TaiChi | TaiChi-1024 | end_to_end | 0.001332 | 0.001250 | 90 |
| hash-25 | TaiChi | TaiChi-1024 | hash | 0.001332 | 0.001250 | 90 |
| hash-25 | TaiChi | TaiChi-512 | end_to_end | 0.000789 | 0.000708 | 90 |
| hash-25 | TaiChi | TaiChi-512 | hash | 0.000789 | 0.000708 | 90 |
| hash-25 | TaiChi | TaiChi-768 | end_to_end | 0.000747 | 0.000708 | 90 |
| hash-25 | TaiChi | TaiChi-768 | hash | 0.000747 | 0.000708 | 90 |
| hash-26 | The Hash Function CHIME | CHIME-1024 | end_to_end | 0.000231 | 0.000216 | 90 |
| hash-26 | The Hash Function CHIME | CHIME-1024 | hash | 0.000231 | 0.000216 | 90 |
| hash-26 | The Hash Function CHIME | CHIME-512 | end_to_end | 0.000088 | 0.000088 | 90 |
| hash-26 | The Hash Function CHIME | CHIME-512 | hash | 0.000088 | 0.000088 | 90 |
| hash-27 | Vedak | Vedak-1024 | end_to_end | 0.002529 | 0.002562 | 90 |
| hash-27 | Vedak | Vedak-1024 | hash | 0.002529 | 0.002562 | 90 |
| hash-27 | Vedak | Vedak-512 | end_to_end | 0.001324 | 0.001322 | 90 |
| hash-27 | Vedak | Vedak-512 | hash | 0.001324 | 0.001322 | 90 |
| hash-27 | Vedak | Vedak-768 | end_to_end | 0.001270 | 0.001279 | 90 |
| hash-27 | Vedak | Vedak-768 | hash | 0.001270 | 0.001279 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1280-1024 | end_to_end | 0.000599 | 0.000563 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1280-1024 | hash | 0.000599 | 0.000563 | 90 |
| hash-30 | ZC-DM | ZC-DM-1280-512 | end_to_end | 0.000160 | 0.000160 | 90 |
| hash-30 | ZC-DM | ZC-DM-1280-512 | hash | 0.000160 | 0.000160 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1280-768 | end_to_end | 0.000340 | 0.000338 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1280-768 | hash | 0.000340 | 0.000338 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-1024 | end_to_end | 0.000418 | 0.000417 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-1024 | hash | 0.000418 | 0.000417 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-512 | end_to_end | 0.000235 | 0.000232 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-512 | hash | 0.000235 | 0.000232 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-768 | end_to_end | 0.000238 | 0.000231 | 90 |
| hash-30 | The ZC-DM Hash Function | ZC-DM-1536-768 | hash | 0.000238 | 0.000231 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-1024 | end_to_end | 0.001182 | 0.001178 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-1024 | hash | 0.001182 | 0.001178 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-512 | end_to_end | 0.000603 | 0.000604 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-512 | hash | 0.000603 | 0.000604 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-768 | end_to_end | 0.000978 | 0.000970 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-768 | hash | 0.000978 | 0.000970 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-1024 | end_to_end | 0.001287 | 0.001288 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-1024 | hash | 0.001287 | 0.001288 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-512 | end_to_end | 0.000710 | 0.000698 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-512 | hash | 0.000710 | 0.000698 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-768 | end_to_end | 0.000909 | 0.000897 | 90 |
| hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-768 | hash | 0.000909 | 0.000897 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | end_to_end | 0.000595 | 0.000586 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | hash | 0.000595 | 0.000586 | 90 |
| hash-32 | ZC-EDMC | ZC-EDMC-1280-512 | end_to_end | 0.000172 | 0.000170 | 90 |
| hash-32 | ZC-EDMC | ZC-EDMC-1280-512 | hash | 0.000172 | 0.000170 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | end_to_end | 0.000355 | 0.000354 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | hash | 0.000355 | 0.000354 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | end_to_end | 0.000439 | 0.000436 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | hash | 0.000439 | 0.000436 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | end_to_end | 0.000246 | 0.000245 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | hash | 0.000246 | 0.000245 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | end_to_end | 0.000245 | 0.000242 | 90 |
| hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | hash | 0.000245 | 0.000242 | 90 |
| hash-33 | Thunder | Thunder-1024 | end_to_end | 0.000287 | 0.000281 | 90 |
| hash-33 | Thunder | Thunder-1024 | hash | 0.000287 | 0.000281 | 90 |
| hash-33 | Thunder | Thunder-512 | end_to_end | 0.000282 | 0.000282 | 90 |
| hash-33 | Thunder | Thunder-512 | hash | 0.000282 | 0.000282 | 90 |
| hash-33 | Thunder | Thunder-768 | end_to_end | 0.000279 | 0.000280 | 90 |
| hash-33 | Thunder | Thunder-768 | hash | 0.000279 | 0.000280 | 90 |
| hash-33 | Thunder | Thunder-XOF-256 | end_to_end | 0.000291 | 0.000290 | 90 |
| hash-33 | Thunder | Thunder-XOF-256 | hash | 0.000291 | 0.000290 | 90 |
| hash-33 | Thunder | Thunder-XOF-384 | end_to_end | 0.000290 | 0.000290 | 90 |
| hash-33 | Thunder | Thunder-XOF-384 | hash | 0.000290 | 0.000290 | 90 |
| hash-33 | Thunder | Thunder-XOF-512 | end_to_end | 0.000292 | 0.000289 | 90 |
| hash-33 | Thunder | Thunder-XOF-512 | hash | 0.000292 | 0.000289 | 90 |
| hash-34 | WChain Hash Function | WChain-V1-512 | end_to_end | 0.000250 | 0.000247 | 90 |
| hash-34 | WChain Hash Function | WChain-V1-512 | hash | 0.000250 | 0.000247 | 90 |
| hash-34 | WChain Hash Function | WChain-V2-1024 | end_to_end | 0.000886 | 0.000837 | 90 |
| hash-34 | WChain Hash Function | WChain-V2-1024 | hash | 0.000886 | 0.000837 | 90 |
| hash-35 | Wish Hash Function | Wish1024 | end_to_end | 0.001235 | 0.001209 | 90 |
| hash-35 | Wish Hash Function | Wish1024 | hash | 0.001235 | 0.001209 | 90 |
| hash-35 | Wish Hash Function | Wish512 | end_to_end | 0.000800 | 0.000750 | 90 |
| hash-35 | Wish Hash Function | Wish512 | hash | 0.000800 | 0.000750 | 90 |

## kem

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| kem-01 | Aigis-Enc+ | Aigis-enc1 | decaps | 0.033373 | 0.031313 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | encaps | 0.030694 | 0.028875 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | end_to_end | 0.092365 | 0.088437 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | keygen | 0.028299 | 0.026417 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | decaps | 0.050490 | 0.048709 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | encaps | 0.043826 | 0.041729 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | end_to_end | 0.132311 | 0.126959 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | keygen | 0.037995 | 0.035667 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | decaps | 0.099381 | 0.095542 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | encaps | 0.092086 | 0.086542 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | end_to_end | 0.271806 | 0.259770 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | keygen | 0.080338 | 0.076875 | 90 |
| kem-02 | Amoeba | Amoeba128 | decaps | 0.031879 | 0.031563 | 90 |
| kem-02 | Amoeba | Amoeba128 | encaps | 0.029241 | 0.028416 | 90 |
| kem-02 | Amoeba | Amoeba128 | end_to_end | 0.081623 | 0.080208 | 90 |
| kem-02 | Amoeba | Amoeba128 | keygen | 0.020503 | 0.019875 | 90 |
| kem-02 | Amoeba | Amoeba192 | decaps | 0.045255 | 0.044395 | 90 |
| kem-02 | Amoeba | Amoeba192 | encaps | 0.039806 | 0.039813 | 90 |
| kem-02 | Amoeba | Amoeba192 | end_to_end | 0.113171 | 0.112626 | 90 |
| kem-02 | Amoeba | Amoeba192 | keygen | 0.028110 | 0.027625 | 90 |
| kem-02 | Amoeba | Amoeba256 | decaps | 0.054232 | 0.053521 | 90 |
| kem-02 | Amoeba | Amoeba256 | encaps | 0.046692 | 0.046437 | 90 |
| kem-02 | Amoeba | Amoeba256 | end_to_end | 0.134581 | 0.133562 | 90 |
| kem-02 | Amoeba | Amoeba256 | keygen | 0.033657 | 0.033250 | 90 |
| kem-02 | Amoeba | Amoeba384 | decaps | 0.079792 | 0.079812 | 90 |
| kem-02 | Amoeba | Amoeba384 | encaps | 0.069755 | 0.069041 | 90 |
| kem-02 | Amoeba | Amoeba384 | end_to_end | 0.199461 | 0.199083 | 90 |
| kem-02 | Amoeba | Amoeba384 | keygen | 0.049915 | 0.049854 | 90 |
| kem-02 | Amoeba | Amoeba512 | decaps | 0.110372 | 0.107479 | 90 |
| kem-02 | Amoeba | Amoeba512 | encaps | 0.096776 | 0.091646 | 90 |
| kem-02 | Amoeba | Amoeba512 | end_to_end | 0.275772 | 0.265729 | 90 |
| kem-02 | Amoeba | Amoeba512 | keygen | 0.068624 | 0.065062 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-128 | decaps | 7.469332 | 7.454605 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-128 | encaps | 3.574003 | 3.551479 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-128 | end_to_end | 15.064917 | 15.032792 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-128 | keygen | 4.021582 | 4.012520 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-256 | decaps | 20.942347 | 20.872312 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-256 | encaps | 8.968513 | 8.934333 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-256 | end_to_end | 45.150718 | 44.958876 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-256 | keygen | 15.239857 | 15.185666 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-384 | decaps | 43.093592 | 42.792437 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-384 | encaps | 19.628770 | 19.537230 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-384 | end_to_end | 98.876390 | 98.421583 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-384 | keygen | 36.154029 | 35.936166 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-512 | decaps | 59.567071 | 59.210687 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-512 | encaps | 28.596458 | 28.422292 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-512 | end_to_end | 153.387824 | 152.311542 | 90 |
| kem-03 | BAG-Loong | BAG-Loong-512 | keygen | 65.224294 | 64.648583 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_128 | decaps | 0.766712 | 0.761730 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_128 | encaps | 0.200047 | 0.199458 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_128 | end_to_end | 1.082184 | 1.076125 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_128 | keygen | 0.115426 | 0.114479 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_256 | decaps | 3.023934 | 2.984875 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_256 | encaps | 0.781494 | 0.764625 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_256 | end_to_end | 4.178709 | 4.117501 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_256 | keygen | 0.373281 | 0.362397 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_384 | decaps | 7.420287 | 7.269626 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_384 | encaps | 1.901836 | 1.816333 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_384 | end_to_end | 10.377078 | 10.073604 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_384 | keygen | 1.054955 | 0.976146 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_512 | decaps | 16.289963 | 16.126771 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_512 | encaps | 4.396096 | 4.337833 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_512 | end_to_end | 23.381897 | 23.135375 | 90 |
| kem-04 | BAG-Piglet | bag_piglet_512 | keygen | 2.695838 | 2.634375 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_128 | decaps | 7.672494 | 7.688396 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_128 | encaps | 0.046711 | 0.045812 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_128 | end_to_end | 10.122424 | 10.105958 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_128 | keygen | 2.403219 | 2.404500 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_256 | decaps | 35.988871 | 35.907250 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_256 | encaps | 0.177478 | 0.175521 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_256 | end_to_end | 62.326143 | 62.256604 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_256 | keygen | 26.159794 | 26.230271 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_512 | decaps | 274.728302 | 274.196875 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_512 | encaps | 1.064285 | 1.045459 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_512 | end_to_end | 643.543176 | 643.035729 | 90 |
| kem-05 | BIKE-MLThre | BIKE_v2_512 | keygen | 367.750589 | 367.637355 | 90 |
| kem-06 | BRA | BRA-128 | decaps | 0.620379 | 0.608333 | 30 |
| kem-06 | BRA | BRA-128 | encaps | 0.164301 | 0.161729 | 30 |
| kem-06 | BRA | BRA-128 | end_to_end | 0.888796 | 0.883542 | 30 |
| kem-06 | BRA | BRA-128 | keygen | 0.104115 | 0.103730 | 30 |
| kem-06 | BRA | BRA-256 | decaps | 1.014451 | 0.996542 | 30 |
| kem-06 | BRA | BRA-256 | encaps | 0.280540 | 0.263541 | 30 |
| kem-06 | BRA | BRA-256 | end_to_end | 1.469661 | 1.452626 | 30 |
| kem-06 | BRA | BRA-256 | keygen | 0.174670 | 0.169563 | 30 |
| kem-06 | BRA | BRA-512 | decaps | 1.812418 | 1.794312 | 30 |
| kem-06 | BRA | BRA-512 | encaps | 0.458685 | 0.451479 | 30 |
| kem-06 | BRA | BRA-512 | end_to_end | 2.571004 | 2.540979 | 30 |
| kem-06 | BRA | BRA-512 | keygen | 0.299901 | 0.287916 | 30 |
| kem-07 | BRQC | BRQC-128 | decaps | 0.507425 | 0.494000 | 30 |
| kem-07 | BRQC | BRQC-128 | encaps | 0.178100 | 0.175313 | 30 |
| kem-07 | BRQC | BRQC-128 | end_to_end | 0.788358 | 0.777042 | 30 |
| kem-07 | BRQC | BRQC-128 | keygen | 0.102833 | 0.101166 | 30 |
| kem-07 | BRQC | BRQC-256 | decaps | 1.079254 | 1.074958 | 30 |
| kem-07 | BRQC | BRQC-256 | encaps | 0.334722 | 0.335021 | 30 |
| kem-07 | BRQC | BRQC-256 | end_to_end | 1.607474 | 1.599084 | 30 |
| kem-07 | BRQC | BRQC-256 | keygen | 0.193497 | 0.188812 | 30 |
| kem-07 | BRQC | BRQC-512 | decaps | 4.167601 | 4.110792 | 30 |
| kem-07 | BRQC | BRQC-512 | encaps | 0.916051 | 0.865895 | 30 |
| kem-07 | BRQC | BRQC-512 | end_to_end | 5.628872 | 5.459125 | 30 |
| kem-07 | BRQC | BRQC-512 | keygen | 0.545219 | 0.506250 | 30 |
| kem-08 | BW-KEM | BW_KEM_C128 | decaps | 0.027471 | 0.027334 | 90 |
| kem-08 | BW-KEM | BW_KEM_C128 | encaps | 0.023012 | 0.022709 | 90 |
| kem-08 | BW-KEM | BW_KEM_C128 | end_to_end | 0.073588 | 0.071688 | 90 |
| kem-08 | BW-KEM | BW_KEM_C128 | keygen | 0.023105 | 0.021416 | 90 |
| kem-08 | BW-KEM | BW_KEM_C256 | decaps | 0.099650 | 0.102084 | 90 |
| kem-08 | BW-KEM | BW_KEM_C256 | encaps | 0.079943 | 0.082437 | 90 |
| kem-08 | BW-KEM | BW_KEM_C256 | end_to_end | 0.255928 | 0.263125 | 90 |
| kem-08 | BW-KEM | BW_KEM_C256 | keygen | 0.076336 | 0.077104 | 90 |
| kem-08 | BW-KEM | BW_KEM_C512 | decaps | 0.163740 | 0.163875 | 90 |
| kem-08 | BW-KEM | BW_KEM_C512 | encaps | 0.130814 | 0.130729 | 90 |
| kem-08 | BW-KEM | BW_KEM_C512 | end_to_end | 0.421407 | 0.421541 | 90 |
| kem-08 | BW-KEM | BW_KEM_C512 | keygen | 0.126853 | 0.127250 | 90 |
| kem-09 | CheetahKEM | Cheetah128 | decaps | 0.034960 | 0.034417 | 90 |
| kem-09 | CheetahKEM | Cheetah128 | encaps | 0.030656 | 0.029834 | 90 |
| kem-09 | CheetahKEM | Cheetah128 | end_to_end | 0.088743 | 0.086875 | 90 |
| kem-09 | CheetahKEM | Cheetah128 | keygen | 0.023128 | 0.022291 | 90 |
| kem-09 | CheetahKEM | Cheetah256 | decaps | 0.112771 | 0.119083 | 90 |
| kem-09 | CheetahKEM | Cheetah256 | encaps | 0.099219 | 0.104958 | 90 |
| kem-09 | CheetahKEM | Cheetah256 | end_to_end | 0.294705 | 0.311374 | 90 |
| kem-09 | CheetahKEM | Cheetah256 | keygen | 0.082714 | 0.086980 | 90 |
| kem-09 | CheetahKEM | Cheetah384 | decaps | 0.200376 | 0.201542 | 90 |
| kem-09 | CheetahKEM | Cheetah384 | encaps | 0.179781 | 0.181375 | 90 |
| kem-09 | CheetahKEM | Cheetah384 | end_to_end | 0.537168 | 0.541749 | 90 |
| kem-09 | CheetahKEM | Cheetah384 | keygen | 0.157011 | 0.158583 | 90 |
| kem-09 | CheetahKEM | Cheetah512 | decaps | 0.262932 | 0.281166 | 90 |
| kem-09 | CheetahKEM | Cheetah512 | encaps | 0.238655 | 0.254875 | 90 |
| kem-09 | CheetahKEM | Cheetah512 | end_to_end | 0.717044 | 0.766541 | 90 |
| kem-09 | CheetahKEM | Cheetah512 | keygen | 0.215457 | 0.228979 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | decaps | 1.098719 | 1.100666 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | encaps | 0.418529 | 0.413229 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | end_to_end | 1.781436 | 1.779562 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | keygen | 0.264188 | 0.257688 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | decaps | 1.975193 | 1.976541 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | encaps | 0.734500 | 0.740437 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | end_to_end | 3.186666 | 3.184020 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | keygen | 0.476974 | 0.481438 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | decaps | 6.566579 | 6.557459 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | encaps | 2.216350 | 2.195500 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | end_to_end | 10.230010 | 10.229626 | 30 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | keygen | 1.447081 | 1.439271 | 30 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | decaps | 0.015210 | 0.014875 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | encaps | 0.015437 | 0.014646 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | end_to_end | 0.046790 | 0.046000 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | keygen | 0.016142 | 0.015521 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | decaps | 0.039088 | 0.038416 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | encaps | 0.038723 | 0.038041 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | end_to_end | 0.119833 | 0.117958 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | keygen | 0.042022 | 0.040855 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | decaps | 0.057384 | 0.056563 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | encaps | 0.053226 | 0.052459 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | end_to_end | 0.161866 | 0.159729 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | keygen | 0.051256 | 0.050146 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | decaps | 0.083277 | 0.080896 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | encaps | 0.076919 | 0.076958 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | end_to_end | 0.240736 | 0.237500 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | keygen | 0.080539 | 0.079187 | 90 |
| kem-12 | CTL Algorithm | CTL-257-512 | decaps | 0.027257 | 0.027209 | 90 |
| kem-12 | CTL Algorithm | CTL-257-512 | encaps | 0.005999 | 0.005666 | 90 |
| kem-12 | CTL Algorithm | CTL-257-512 | end_to_end | 2.464855 | 2.355939 | 90 |
| kem-12 | CTL Algorithm | CTL-257-512 | keygen | 2.431599 | 2.318001 | 90 |
| kem-12 | CTL Algorithm | CTL-3329-2048 | decaps | 1.290778 | 1.286125 | 30 |
| kem-12 | CTL Algorithm | CTL-3329-2048 | encaps | 0.439604 | 0.430708 | 30 |
| kem-12 | CTL Algorithm | CTL-3329-2048 | end_to_end | 393.073576 | 357.427312 | 30 |
| kem-12 | CTL Algorithm | CTL-3329-2048 | keygen | 391.343194 | 355.677104 | 30 |
| kem-12 | CTL Algorithm | CTL-769-1024 | decaps | 0.046897 | 0.047251 | 90 |
| kem-12 | CTL Algorithm | CTL-769-1024 | encaps | 0.009300 | 0.008791 | 90 |
| kem-12 | CTL Algorithm | CTL-769-1024 | end_to_end | 12.056196 | 10.207959 | 90 |
| kem-12 | CTL Algorithm | CTL-769-1024 | keygen | 11.999999 | 10.149938 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | decaps | 0.010353 | 0.010479 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | encaps | 0.010261 | 0.010209 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | end_to_end | 0.031489 | 0.031521 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | keygen | 0.010875 | 0.010812 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | decaps | 0.026258 | 0.025646 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | encaps | 0.026126 | 0.025250 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | end_to_end | 0.081675 | 0.079084 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | keygen | 0.029291 | 0.028417 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | decaps | 0.052453 | 0.051605 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | encaps | 0.048871 | 0.048208 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | end_to_end | 0.148722 | 0.147020 | 90 |
| kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | keygen | 0.047398 | 0.046896 | 90 |
| kem-14 | DTRU | DTRU-1024 | decaps | 0.040513 | 0.039813 | 90 |
| kem-14 | DTRU | DTRU-1024 | encaps | 0.018392 | 0.018395 | 90 |
| kem-14 | DTRU | DTRU-1024 | end_to_end | 0.092769 | 0.091730 | 90 |
| kem-14 | DTRU | DTRU-1024 | keygen | 0.033864 | 0.034020 | 90 |
| kem-14 | DTRU | DTRU-1024-PACK_PK | decaps | 0.051885 | 0.052854 | 90 |
| kem-14 | DTRU | DTRU-1024-PACK_PK | encaps | 0.026160 | 0.026750 | 90 |
| kem-14 | DTRU | DTRU-1024-PACK_PK | end_to_end | 0.118069 | 0.122104 | 90 |
| kem-14 | DTRU | DTRU-1024-PACK_PK | keygen | 0.040024 | 0.041521 | 90 |
| kem-14 | DTRU | DTRU-1536 | decaps | 0.072467 | 0.074416 | 90 |
| kem-14 | DTRU | DTRU-1536 | encaps | 0.031840 | 0.032709 | 90 |
| kem-14 | DTRU | DTRU-1536 | end_to_end | 0.154735 | 0.159938 | 90 |
| kem-14 | DTRU | DTRU-1536 | keygen | 0.050428 | 0.052709 | 90 |
| kem-14 | DTRU | DTRU-1536-PACK_PK | decaps | 0.081820 | 0.082188 | 90 |
| kem-14 | DTRU | DTRU-1536-PACK_PK | encaps | 0.039916 | 0.040250 | 90 |
| kem-14 | DTRU | DTRU-1536-PACK_PK | end_to_end | 0.175665 | 0.177396 | 90 |
| kem-14 | DTRU | DTRU-1536-PACK_PK | keygen | 0.053929 | 0.055021 | 90 |
| kem-14 | DTRU | DTRU-2048 | decaps | 0.085528 | 0.084396 | 90 |
| kem-14 | DTRU | DTRU-2048 | encaps | 0.037205 | 0.036563 | 90 |
| kem-14 | DTRU | DTRU-2048 | end_to_end | 0.193328 | 0.191812 | 90 |
| kem-14 | DTRU | DTRU-2048 | keygen | 0.070595 | 0.070333 | 90 |
| kem-14 | DTRU | DTRU-2048-PACK_PK | decaps | 0.112693 | 0.117730 | 90 |
| kem-14 | DTRU | DTRU-2048-PACK_PK | encaps | 0.054658 | 0.057520 | 90 |
| kem-14 | DTRU | DTRU-2048-PACK_PK | end_to_end | 0.254806 | 0.267209 | 90 |
| kem-14 | DTRU | DTRU-2048-PACK_PK | keygen | 0.087456 | 0.091521 | 90 |
| kem-14 | DTRU | DTRU-648 | decaps | 0.028053 | 0.028520 | 90 |
| kem-14 | DTRU | DTRU-648 | encaps | 0.012757 | 0.013000 | 90 |
| kem-14 | DTRU | DTRU-648 | end_to_end | 0.068293 | 0.069791 | 90 |
| kem-14 | DTRU | DTRU-648 | keygen | 0.027483 | 0.027667 | 90 |
| kem-14 | DTRU | DTRU-648-PACK_PK | decaps | 0.035684 | 0.036188 | 90 |
| kem-14 | DTRU | DTRU-648-PACK_PK | encaps | 0.018079 | 0.018292 | 90 |
| kem-14 | DTRU | DTRU-648-PACK_PK | end_to_end | 0.087086 | 0.089147 | 90 |
| kem-14 | DTRU | DTRU-648-PACK_PK | keygen | 0.033323 | 0.033959 | 90 |
| kem-14 | DTRU | DTRU-768 | decaps | 0.036860 | 0.036626 | 90 |
| kem-14 | DTRU | DTRU-768 | encaps | 0.017778 | 0.017875 | 90 |
| kem-14 | DTRU | DTRU-768 | end_to_end | 0.087619 | 0.087501 | 90 |
| kem-14 | DTRU | DTRU-768 | keygen | 0.032982 | 0.032563 | 90 |
| kem-14 | DTRU | DTRU-768-PACK_PK | decaps | 0.051849 | 0.050459 | 90 |
| kem-14 | DTRU | DTRU-768-PACK_PK | encaps | 0.026957 | 0.026292 | 90 |
| kem-14 | DTRU | DTRU-768-PACK_PK | end_to_end | 0.121986 | 0.119355 | 90 |
| kem-14 | DTRU | DTRU-768-PACK_PK | keygen | 0.043180 | 0.042291 | 90 |
| kem-14 | DTRU | DTRU-Light | decaps | 0.021757 | 0.021791 | 90 |
| kem-14 | DTRU | DTRU-Light | encaps | 0.010130 | 0.010104 | 90 |
| kem-14 | DTRU | DTRU-Light | end_to_end | 0.044890 | 0.044729 | 90 |
| kem-14 | DTRU | DTRU-Light | keygen | 0.013003 | 0.012875 | 90 |
| kem-14 | DTRU | DTRU-Prime | decaps | 0.047975 | 0.047563 | 90 |
| kem-14 | DTRU | DTRU-Prime | encaps | 0.021759 | 0.021687 | 90 |
| kem-14 | DTRU | DTRU-Prime | end_to_end | 1.912057 | 1.927521 | 90 |
| kem-14 | DTRU | DTRU-Prime | keygen | 1.842322 | 1.855250 | 90 |
| kem-15 | FLIT | FLIT128_REF | decaps | 0.012929 | 0.013084 | 30 |
| kem-15 | FLIT | FLIT128_REF | encaps | 0.012501 | 0.012292 | 30 |
| kem-15 | FLIT | FLIT128_REF | end_to_end | 0.040883 | 0.038896 | 30 |
| kem-15 | FLIT | FLIT128_REF | keygen | 0.015453 | 0.013480 | 30 |
| kem-15 | FLIT | FLIT256_REF | decaps | 0.021378 | 0.020855 | 30 |
| kem-15 | FLIT | FLIT256_REF | encaps | 0.020156 | 0.019270 | 30 |
| kem-15 | FLIT | FLIT256_REF | end_to_end | 0.071364 | 0.070125 | 30 |
| kem-15 | FLIT | FLIT256_REF | keygen | 0.029831 | 0.027228 | 30 |
| kem-15 | FLIT | FLIT512_REF | decaps | 0.074058 | 0.073313 | 30 |
| kem-15 | FLIT | FLIT512_REF | encaps | 0.069365 | 0.069083 | 30 |
| kem-15 | FLIT | FLIT512_REF | end_to_end | 0.244687 | 0.243480 | 30 |
| kem-15 | FLIT | FLIT512_REF | keygen | 0.101264 | 0.097708 | 30 |
| kem-16 | HARE | HARE-128-kr | decaps | 0.446068 | 0.448250 | 90 |
| kem-16 | HARE | HARE-128-kr | encaps | 0.253903 | 0.256563 | 90 |
| kem-16 | HARE | HARE-128-kr | end_to_end | 0.766656 | 0.765563 | 90 |
| kem-16 | HARE | HARE-128-kr | keygen | 0.066685 | 0.065229 | 90 |
| kem-16 | HARE | HARE-256-kr | decaps | 1.330397 | 1.328124 | 90 |
| kem-16 | HARE | HARE-256-kr | encaps | 0.689390 | 0.686979 | 90 |
| kem-16 | HARE | HARE-256-kr | end_to_end | 2.229633 | 2.221105 | 90 |
| kem-16 | HARE | HARE-256-kr | keygen | 0.209847 | 0.205584 | 90 |
| kem-16 | HARE | HARE-384-kr | decaps | 3.066202 | 3.062021 | 90 |
| kem-16 | HARE | HARE-384-kr | encaps | 1.700307 | 1.692249 | 90 |
| kem-16 | HARE | HARE-384-kr | end_to_end | 5.334274 | 5.313522 | 90 |
| kem-16 | HARE | HARE-384-kr | keygen | 0.567764 | 0.559958 | 90 |
| kem-16 | HARE | HARE-512-kr | decaps | 6.191682 | 6.149167 | 90 |
| kem-16 | HARE | HARE-512-kr | encaps | 3.622891 | 3.608416 | 90 |
| kem-16 | HARE | HARE-512-kr | end_to_end | 11.201683 | 11.114937 | 90 |
| kem-16 | HARE | HARE-512-kr | keygen | 1.387110 | 1.372562 | 90 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | decaps | 15.776014 | 15.802291 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | encaps | 1.882299 | 1.878917 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | end_to_end | 32.927911 | 32.529812 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | keygen | 15.269599 | 14.660708 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | decaps | 36.152594 | 35.481271 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | encaps | 5.816638 | 5.754979 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | end_to_end | 75.682089 | 74.656186 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | keygen | 33.712857 | 32.641875 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | decaps | 64.155738 | 62.982959 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | encaps | 11.983353 | 11.938584 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | end_to_end | 135.149168 | 133.458647 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | keygen | 59.010078 | 58.015729 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | decaps | 290.636846 | 288.111541 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | encaps | 81.356230 | 80.406563 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | end_to_end | 707.835914 | 703.958125 | 30 |
| kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | keygen | 335.842837 | 332.922770 | 30 |
| kem-18 | LoongKEM | Loong128 | decaps | 0.566646 | 0.561145 | 90 |
| kem-18 | LoongKEM | Loong128 | encaps | 0.554599 | 0.551188 | 90 |
| kem-18 | LoongKEM | Loong128 | end_to_end | 1.667856 | 1.656271 | 90 |
| kem-18 | LoongKEM | Loong128 | keygen | 0.546611 | 0.542917 | 90 |
| kem-18 | LoongKEM | Loong256 | decaps | 1.194603 | 1.187583 | 90 |
| kem-18 | LoongKEM | Loong256 | encaps | 1.163944 | 1.156167 | 90 |
| kem-18 | LoongKEM | Loong256 | end_to_end | 3.498481 | 3.486874 | 90 |
| kem-18 | LoongKEM | Loong256 | keygen | 1.139934 | 1.133667 | 90 |
| kem-18 | LoongKEM | Loong384 | decaps | 2.220342 | 2.202917 | 90 |
| kem-18 | LoongKEM | Loong384 | encaps | 2.164945 | 2.158562 | 90 |
| kem-18 | LoongKEM | Loong384 | end_to_end | 6.485204 | 6.455958 | 90 |
| kem-18 | LoongKEM | Loong384 | keygen | 2.099917 | 2.085396 | 90 |
| kem-18 | LoongKEM | Loong512 | decaps | 3.895385 | 3.889708 | 90 |
| kem-18 | LoongKEM | Loong512 | encaps | 3.775018 | 3.774563 | 90 |
| kem-18 | LoongKEM | Loong512 | end_to_end | 11.356106 | 11.353521 | 90 |
| kem-18 | LoongKEM | Loong512 | keygen | 3.685703 | 3.675458 | 90 |
| kem-19 | Lore | Lore-SHAKE-L1 | decaps | 0.021181 | 0.019959 | 30 |
| kem-19 | Lore | Lore-SHAKE-L1 | encaps | 0.016731 | 0.016333 | 30 |
| kem-19 | Lore | Lore-SHAKE-L1 | end_to_end | 0.046849 | 0.045124 | 30 |
| kem-19 | Lore | Lore-SHAKE-L1 | keygen | 0.008937 | 0.008729 | 30 |
| kem-19 | Lore | Lore-SHAKE-L2 | decaps | 0.065994 | 0.065272 | 30 |
| kem-19 | Lore | Lore-SHAKE-L2 | encaps | 0.049826 | 0.049167 | 30 |
| kem-19 | Lore | Lore-SHAKE-L2 | end_to_end | 0.148655 | 0.146980 | 30 |
| kem-19 | Lore | Lore-SHAKE-L2 | keygen | 0.032835 | 0.032438 | 30 |
| kem-19 | Lore | Lore-SHAKE-L3 | decaps | 0.115874 | 0.112958 | 30 |
| kem-19 | Lore | Lore-SHAKE-L3 | encaps | 0.097078 | 0.094730 | 30 |
| kem-19 | Lore | Lore-SHAKE-L3 | end_to_end | 0.284695 | 0.277480 | 30 |
| kem-19 | Lore | Lore-SHAKE-L3 | keygen | 0.071743 | 0.069812 | 30 |
| kem-19 | Lore | Lore-SHAKE-L4 | decaps | 0.226317 | 0.210958 | 30 |
| kem-19 | Lore | Lore-SHAKE-L4 | encaps | 0.182730 | 0.176729 | 30 |
| kem-19 | Lore | Lore-SHAKE-L4 | end_to_end | 0.537118 | 0.516813 | 30 |
| kem-19 | Lore | Lore-SHAKE-L4 | keygen | 0.128071 | 0.124833 | 30 |
| kem-19 | Lore | Lore-SM3-L1 | decaps | 0.045672 | 0.044687 | 30 |
| kem-19 | Lore | Lore-SM3-L1 | encaps | 0.044099 | 0.040729 | 30 |
| kem-19 | Lore | Lore-SM3-L1 | end_to_end | 0.116620 | 0.111168 | 30 |
| kem-19 | Lore | Lore-SM3-L1 | keygen | 0.026849 | 0.025417 | 30 |
| kem-19 | Lore | Lore-SM3-L2 | decaps | 0.129431 | 0.120896 | 30 |
| kem-19 | Lore | Lore-SM3-L2 | encaps | 0.112280 | 0.112145 | 30 |
| kem-19 | Lore | Lore-SM3-L2 | end_to_end | 0.330615 | 0.321854 | 30 |
| kem-19 | Lore | Lore-SM3-L2 | keygen | 0.088904 | 0.088313 | 30 |
| kem-19 | Lore | Lore-SM3-L3 | decaps | 0.153557 | 0.147375 | 30 |
| kem-19 | Lore | Lore-SM3-L3 | encaps | 0.133226 | 0.127417 | 30 |
| kem-19 | Lore | Lore-SM3-L3 | end_to_end | 0.388475 | 0.373313 | 30 |
| kem-19 | Lore | Lore-SM3-L3 | keygen | 0.101692 | 0.099520 | 30 |
| kem-19 | Lore | Lore-SM3-L4 | decaps | 0.266940 | 0.262416 | 30 |
| kem-19 | Lore | Lore-SM3-L4 | encaps | 0.229446 | 0.226813 | 30 |
| kem-19 | Lore | Lore-SM3-L4 | end_to_end | 0.670775 | 0.659499 | 30 |
| kem-19 | Lore | Lore-SM3-L4 | keygen | 0.174389 | 0.170063 | 30 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-128 | decaps | 0.383281 | 0.381021 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-128 | encaps | 0.323267 | 0.318188 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-128 | end_to_end | 0.946519 | 0.937667 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-128 | keygen | 0.239970 | 0.240563 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-192 | decaps | 0.810311 | 0.792854 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-192 | encaps | 0.713509 | 0.705333 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-192 | end_to_end | 2.110166 | 2.102916 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-192 | keygen | 0.586346 | 0.584271 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-256 | decaps | 1.549458 | 1.533791 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-256 | encaps | 1.394081 | 1.390625 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-256 | end_to_end | 4.210463 | 4.202501 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-256 | keygen | 1.266924 | 1.242001 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-384 | decaps | 3.922031 | 3.820167 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-384 | encaps | 3.576186 | 3.550125 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-384 | end_to_end | 9.987720 | 9.832896 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-384 | keygen | 2.489503 | 2.456501 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-512 | decaps | 8.553730 | 8.416853 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-512 | encaps | 8.030465 | 7.906645 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-512 | end_to_end | 21.147237 | 20.845875 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-512 | keygen | 4.563041 | 4.474896 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | decaps | 0.392756 | 0.387604 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | encaps | 0.337273 | 0.332646 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | end_to_end | 0.982512 | 0.972355 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | keygen | 0.252483 | 0.248895 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | decaps | 0.799403 | 0.792021 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | encaps | 0.714051 | 0.706792 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | end_to_end | 2.111714 | 2.099083 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | keygen | 0.598261 | 0.593729 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | decaps | 1.540907 | 1.522563 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | encaps | 1.393081 | 1.369792 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | end_to_end | 4.183352 | 4.143250 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | keygen | 1.249364 | 1.246292 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | decaps | 3.092172 | 3.079146 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | encaps | 2.904928 | 2.882791 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | end_to_end | 9.230914 | 9.181999 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | keygen | 3.233813 | 3.215583 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | decaps | 5.320262 | 5.318458 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | encaps | 5.119030 | 5.096292 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | end_to_end | 17.793218 | 17.714500 | 90 |
| kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | keygen | 7.353927 | 7.304292 | 90 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-128 | decaps | 0.027012 | 0.027083 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-128 | encaps | 0.025107 | 0.025479 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-128 | end_to_end | 0.066346 | 0.067583 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-128 | keygen | 0.014226 | 0.014209 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-192 | decaps | 0.079525 | 0.078729 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-192 | encaps | 0.074435 | 0.074708 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-192 | end_to_end | 0.202264 | 0.202165 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-192 | keygen | 0.048304 | 0.048312 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-256 | decaps | 0.110535 | 0.099708 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-256 | encaps | 0.106386 | 0.094250 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-256 | end_to_end | 0.292397 | 0.261667 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-256 | keygen | 0.075476 | 0.067938 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-384 | decaps | 0.236383 | 0.230750 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-384 | encaps | 0.233500 | 0.228146 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-384 | end_to_end | 0.661538 | 0.647438 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-384 | keygen | 0.191654 | 0.186500 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-512 | decaps | 0.343078 | 0.349583 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-512 | encaps | 0.339458 | 0.345104 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-512 | end_to_end | 0.970032 | 0.990187 | 30 |
| kem-21 | MAMBA-Viper | MAMBA-Viper-512 | keygen | 0.287496 | 0.293833 | 30 |
| kem-22 | Mithril | Mithril-128 | decaps | 0.019328 | 0.019229 | 30 |
| kem-22 | Mithril | Mithril-128 | encaps | 0.018290 | 0.018125 | 30 |
| kem-22 | Mithril | Mithril-128 | end_to_end | 0.055812 | 0.055353 | 30 |
| kem-22 | Mithril | Mithril-128 | keygen | 0.018194 | 0.017937 | 30 |
| kem-22 | Mithril | Mithril-256 | decaps | 0.046550 | 0.047230 | 30 |
| kem-22 | Mithril | Mithril-256 | encaps | 0.041876 | 0.042771 | 30 |
| kem-22 | Mithril | Mithril-256 | end_to_end | 0.126437 | 0.129667 | 30 |
| kem-22 | Mithril | Mithril-256 | keygen | 0.038011 | 0.038583 | 30 |
| kem-22 | Mithril | Mithril-512 | decaps | 0.135369 | 0.130833 | 30 |
| kem-22 | Mithril | Mithril-512 | encaps | 0.116268 | 0.112812 | 30 |
| kem-22 | Mithril | Mithril-512 | end_to_end | 0.355028 | 0.351084 | 30 |
| kem-22 | Mithril | Mithril-512 | keygen | 0.103390 | 0.105563 | 30 |
| kem-23 | Mito | Mito-1-128 | decaps | 0.313600 | 0.312666 | 30 |
| kem-23 | Mito | Mito-1-128 | encaps | 0.208286 | 0.206250 | 30 |
| kem-23 | Mito | Mito-1-128 | end_to_end | 0.653796 | 0.645687 | 30 |
| kem-23 | Mito | Mito-1-128 | keygen | 0.131910 | 0.130000 | 30 |
| kem-23 | Mito | Mito-1-256 | decaps | 0.721968 | 0.697750 | 30 |
| kem-23 | Mito | Mito-1-256 | encaps | 0.449914 | 0.441312 | 30 |
| kem-23 | Mito | Mito-1-256 | end_to_end | 1.442427 | 1.412604 | 30 |
| kem-23 | Mito | Mito-1-256 | keygen | 0.270545 | 0.267563 | 30 |
| kem-23 | Mito | Mito-1-512 | decaps | 2.626618 | 2.608500 | 30 |
| kem-23 | Mito | Mito-1-512 | encaps | 1.664630 | 1.662458 | 30 |
| kem-23 | Mito | Mito-1-512 | end_to_end | 5.294753 | 5.292624 | 30 |
| kem-23 | Mito | Mito-1-512 | keygen | 1.003504 | 1.002938 | 30 |
| kem-23 | Mito | Mito-1-E-128 | decaps | 0.307721 | 0.307063 | 30 |
| kem-23 | Mito | Mito-1-E-128 | encaps | 0.204935 | 0.203833 | 30 |
| kem-23 | Mito | Mito-1-E-128 | end_to_end | 0.644099 | 0.642958 | 30 |
| kem-23 | Mito | Mito-1-E-128 | keygen | 0.131443 | 0.129167 | 30 |
| kem-23 | Mito | Mito-1-E-256 | decaps | 0.675188 | 0.664104 | 30 |
| kem-23 | Mito | Mito-1-E-256 | encaps | 0.432051 | 0.427083 | 30 |
| kem-23 | Mito | Mito-1-E-256 | end_to_end | 1.372939 | 1.355292 | 30 |
| kem-23 | Mito | Mito-1-E-256 | keygen | 0.265700 | 0.258688 | 30 |
| kem-23 | Mito | Mito-1-E-512 | decaps | 2.372733 | 2.374750 | 30 |
| kem-23 | Mito | Mito-1-E-512 | encaps | 1.537743 | 1.533188 | 30 |
| kem-23 | Mito | Mito-1-E-512 | end_to_end | 4.848713 | 4.848167 | 30 |
| kem-23 | Mito | Mito-1-E-512 | keygen | 0.938236 | 0.936063 | 30 |
| kem-23 | Mito | Mito-2-E-128 | decaps | 0.334450 | 0.332125 | 30 |
| kem-23 | Mito | Mito-2-E-128 | encaps | 0.221461 | 0.219625 | 30 |
| kem-23 | Mito | Mito-2-E-128 | end_to_end | 0.718847 | 0.716771 | 30 |
| kem-23 | Mito | Mito-2-E-128 | keygen | 0.162936 | 0.161333 | 30 |
| kem-23 | Mito | Mito-2-E-256 | decaps | 0.733510 | 0.733500 | 30 |
| kem-23 | Mito | Mito-2-E-256 | encaps | 0.509822 | 0.507271 | 30 |
| kem-23 | Mito | Mito-2-E-256 | end_to_end | 1.556485 | 1.554271 | 30 |
| kem-23 | Mito | Mito-2-E-256 | keygen | 0.313153 | 0.313312 | 30 |
| kem-23 | Mito | Mito-2-E-512 | decaps | 2.516946 | 2.518229 | 30 |
| kem-23 | Mito | Mito-2-E-512 | encaps | 1.826854 | 1.832979 | 30 |
| kem-23 | Mito | Mito-2-E-512 | end_to_end | 5.498961 | 5.495292 | 30 |
| kem-23 | Mito | Mito-2-E-512 | keygen | 1.155161 | 1.154001 | 30 |
| kem-24 | MORNING-Scabbard | scabbard128 | decaps | 0.053057 | 0.052542 | 30 |
| kem-24 | MORNING-Scabbard | scabbard128 | encaps | 0.051893 | 0.047104 | 30 |
| kem-24 | MORNING-Scabbard | scabbard128 | end_to_end | 0.156282 | 0.146958 | 30 |
| kem-24 | MORNING-Scabbard | scabbard128 | keygen | 0.051332 | 0.046687 | 30 |
| kem-24 | MORNING-Scabbard | scabbard256 | decaps | 0.083117 | 0.082062 | 30 |
| kem-24 | MORNING-Scabbard | scabbard256 | encaps | 0.088613 | 0.086313 | 30 |
| kem-24 | MORNING-Scabbard | scabbard256 | end_to_end | 0.252674 | 0.248230 | 30 |
| kem-24 | MORNING-Scabbard | scabbard256 | keygen | 0.080944 | 0.079229 | 30 |
| kem-24 | MORNING-Scabbard | scabbard512 | decaps | 0.157879 | 0.154979 | 30 |
| kem-24 | MORNING-Scabbard | scabbard512 | encaps | 0.160239 | 0.159167 | 30 |
| kem-24 | MORNING-Scabbard | scabbard512 | end_to_end | 0.464154 | 0.458271 | 30 |
| kem-24 | MORNING-Scabbard | scabbard512 | keygen | 0.146036 | 0.142708 | 30 |
| kem-25 | NEV | NEV_1024_1409_ICCS | decaps | 0.011373 | 0.011292 | 90 |
| kem-25 | NEV | NEV_1024_1409_ICCS | encaps | 0.013306 | 0.012709 | 90 |
| kem-25 | NEV | NEV_1024_1409_ICCS | end_to_end | 0.039162 | 0.038146 | 90 |
| kem-25 | NEV | NEV_1024_1409_ICCS | keygen | 0.014484 | 0.014125 | 90 |
| kem-25 | NEV | NEV_1024_3329_ICCS | decaps | 0.013472 | 0.012916 | 90 |
| kem-25 | NEV | NEV_1024_3329_ICCS | encaps | 0.015775 | 0.015584 | 90 |
| kem-25 | NEV | NEV_1024_3329_ICCS | end_to_end | 0.045463 | 0.044624 | 90 |
| kem-25 | NEV | NEV_1024_3329_ICCS | keygen | 0.016216 | 0.016042 | 90 |
| kem-25 | NEV | NEV_1024_769_C_ICCS | decaps | 0.013799 | 0.013875 | 90 |
| kem-25 | NEV | NEV_1024_769_C_ICCS | encaps | 0.010908 | 0.010917 | 90 |
| kem-25 | NEV | NEV_1024_769_C_ICCS | end_to_end | 0.037020 | 0.037208 | 90 |
| kem-25 | NEV | NEV_1024_769_C_ICCS | keygen | 0.012313 | 0.012375 | 90 |
| kem-25 | NEV | NEV_1024_769_ICCS | decaps | 0.013564 | 0.013416 | 90 |
| kem-25 | NEV | NEV_1024_769_ICCS | encaps | 0.013698 | 0.013166 | 90 |
| kem-25 | NEV | NEV_1024_769_ICCS | end_to_end | 0.039666 | 0.038458 | 90 |
| kem-25 | NEV | NEV_1024_769_ICCS | keygen | 0.012404 | 0.011980 | 90 |
| kem-25 | NEV | NEV_2048_1409_ICCS | decaps | 0.029569 | 0.028813 | 90 |
| kem-25 | NEV | NEV_2048_1409_ICCS | encaps | 0.039593 | 0.038333 | 90 |
| kem-25 | NEV | NEV_2048_1409_ICCS | end_to_end | 0.116451 | 0.113083 | 90 |
| kem-25 | NEV | NEV_2048_1409_ICCS | keygen | 0.047289 | 0.045770 | 90 |
| kem-25 | NEV | NEV_2048_3329_ICCS | decaps | 0.027711 | 0.027291 | 90 |
| kem-25 | NEV | NEV_2048_3329_ICCS | encaps | 0.039837 | 0.039292 | 90 |
| kem-25 | NEV | NEV_2048_3329_ICCS | end_to_end | 0.111200 | 0.110084 | 90 |
| kem-25 | NEV | NEV_2048_3329_ICCS | keygen | 0.043652 | 0.043312 | 90 |
| kem-25 | NEV | NEV_2048_769_C_ICCS | decaps | 0.029073 | 0.028355 | 90 |
| kem-25 | NEV | NEV_2048_769_C_ICCS | encaps | 0.031207 | 0.029395 | 90 |
| kem-25 | NEV | NEV_2048_769_C_ICCS | end_to_end | 0.096652 | 0.093145 | 90 |
| kem-25 | NEV | NEV_2048_769_C_ICCS | keygen | 0.036372 | 0.035146 | 90 |
| kem-25 | NEV | NEV_2048_769_ICCS | decaps | 0.031103 | 0.028938 | 90 |
| kem-25 | NEV | NEV_2048_769_ICCS | encaps | 0.037602 | 0.035520 | 90 |
| kem-25 | NEV | NEV_2048_769_ICCS | end_to_end | 0.104939 | 0.099603 | 90 |
| kem-25 | NEV | NEV_2048_769_ICCS | keygen | 0.036234 | 0.034542 | 90 |
| kem-25 | NEV | NEV_512_1409_ICCS | decaps | 0.005593 | 0.005417 | 90 |
| kem-25 | NEV | NEV_512_1409_ICCS | encaps | 0.006686 | 0.006605 | 90 |
| kem-25 | NEV | NEV_512_1409_ICCS | end_to_end | 0.020150 | 0.019792 | 90 |
| kem-25 | NEV | NEV_512_1409_ICCS | keygen | 0.007870 | 0.007750 | 90 |
| kem-25 | NEV | NEV_512_3329_ICCS | decaps | 0.008333 | 0.008188 | 90 |
| kem-25 | NEV | NEV_512_3329_ICCS | encaps | 0.010796 | 0.010750 | 90 |
| kem-25 | NEV | NEV_512_3329_ICCS | end_to_end | 0.031718 | 0.031271 | 90 |
| kem-25 | NEV | NEV_512_3329_ICCS | keygen | 0.012589 | 0.012334 | 90 |
| kem-25 | NEV | NEV_512_769_C_ICCS | decaps | 0.009333 | 0.008854 | 90 |
| kem-25 | NEV | NEV_512_769_C_ICCS | encaps | 0.007907 | 0.007417 | 90 |
| kem-25 | NEV | NEV_512_769_C_ICCS | end_to_end | 0.029355 | 0.027460 | 90 |
| kem-25 | NEV | NEV_512_769_C_ICCS | keygen | 0.012114 | 0.011167 | 90 |
| kem-25 | NEV | NEV_512_769_ICCS | decaps | 0.005712 | 0.005583 | 90 |
| kem-25 | NEV | NEV_512_769_ICCS | encaps | 0.006341 | 0.006083 | 90 |
| kem-25 | NEV | NEV_512_769_ICCS | end_to_end | 0.019044 | 0.018500 | 90 |
| kem-25 | NEV | NEV_512_769_ICCS | keygen | 0.006991 | 0.006812 | 90 |
| kem-26 | NSS-HQC | HQC-128 | decaps | 0.095084 | 0.094792 | 3 |
| kem-26 | NSS-HQC | HQC-128 | encaps | 0.049514 | 0.048500 | 3 |
| kem-26 | NSS-HQC | HQC-128 | end_to_end | 0.161931 | 0.161376 | 3 |
| kem-26 | NSS-HQC | HQC-128 | keygen | 0.017333 | 0.017541 | 3 |
| kem-26 | NSS-HQC | HQC-256 | decaps | 0.202236 | 0.202500 | 3 |
| kem-26 | NSS-HQC | HQC-256 | encaps | 0.095417 | 0.095375 | 3 |
| kem-26 | NSS-HQC | HQC-256 | end_to_end | 0.331445 | 0.331668 | 3 |
| kem-26 | NSS-HQC | HQC-256 | keygen | 0.033792 | 0.033833 | 3 |
| kem-26 | NSS-HQC | HQC-384 | decaps | 0.505375 | 0.519125 | 3 |
| kem-26 | NSS-HQC | HQC-384 | encaps | 0.277541 | 0.241208 | 3 |
| kem-26 | NSS-HQC | HQC-384 | end_to_end | 0.872708 | 0.863208 | 3 |
| kem-26 | NSS-HQC | HQC-384 | keygen | 0.089792 | 0.087375 | 3 |
| kem-26 | NSS-HQC | HQC-512 | decaps | 0.947375 | 0.926625 | 3 |
| kem-26 | NSS-HQC | HQC-512 | encaps | 0.459042 | 0.445542 | 3 |
| kem-26 | NSS-HQC | HQC-512 | end_to_end | 1.584320 | 1.559125 | 3 |
| kem-26 | NSS-HQC | HQC-512 | keygen | 0.177903 | 0.174792 | 3 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | decaps | 0.008262 | 0.008063 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | encaps | 0.009945 | 0.009583 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | end_to_end | 0.038983 | 0.037750 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | keygen | 0.020776 | 0.019750 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | decaps | 0.013772 | 0.013292 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | encaps | 0.015210 | 0.014771 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | end_to_end | 0.059916 | 0.059813 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | keygen | 0.030934 | 0.030896 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | decaps | 0.026299 | 0.026167 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | encaps | 0.027912 | 0.027291 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | end_to_end | 0.110620 | 0.109667 | 90 |
| kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | keygen | 0.056410 | 0.055875 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | decaps | 0.016609 | 0.016334 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | encaps | 0.031890 | 0.031688 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | end_to_end | 0.119140 | 0.118605 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | keygen | 0.070642 | 0.070020 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | decaps | 0.045340 | 0.044437 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | encaps | 0.073242 | 0.072021 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | end_to_end | 0.291765 | 0.287083 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | keygen | 0.173183 | 0.170125 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-648 | decaps | 0.009222 | 0.009042 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-648 | encaps | 0.012410 | 0.012000 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-648 | end_to_end | 0.051191 | 0.049813 | 90 |
| kem-28 | OAEP-NTRU | OAEP-NTRU-648 | keygen | 0.029559 | 0.028500 | 90 |
| kem-29 | Polar-KEM | PolarKEM-128 | decaps | 0.079288 | 0.076417 | 90 |
| kem-29 | Polar-KEM | PolarKEM-128 | encaps | 0.041709 | 0.041188 | 90 |
| kem-29 | Polar-KEM | PolarKEM-128 | end_to_end | 0.132549 | 0.128875 | 90 |
| kem-29 | Polar-KEM | PolarKEM-128 | keygen | 0.011553 | 0.011229 | 90 |
| kem-29 | Polar-KEM | PolarKEM-256 | decaps | 0.109259 | 0.109124 | 90 |
| kem-29 | Polar-KEM | PolarKEM-256 | encaps | 0.058619 | 0.058937 | 90 |
| kem-29 | Polar-KEM | PolarKEM-256 | end_to_end | 0.190251 | 0.191188 | 90 |
| kem-29 | Polar-KEM | PolarKEM-256 | keygen | 0.022373 | 0.022605 | 90 |
| kem-29 | Polar-KEM | PolarKEM-512 | decaps | 0.211388 | 0.209521 | 90 |
| kem-29 | Polar-KEM | PolarKEM-512 | encaps | 0.112130 | 0.111354 | 90 |
| kem-29 | Polar-KEM | PolarKEM-512 | end_to_end | 0.366100 | 0.363707 | 90 |
| kem-29 | Polar-KEM | PolarKEM-512 | keygen | 0.042582 | 0.042395 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | decaps | 0.017627 | 0.017209 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | encaps | 0.012759 | 0.012333 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | end_to_end | 0.041047 | 0.040126 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | keygen | 0.010661 | 0.010521 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | decaps | 0.033006 | 0.032834 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | encaps | 0.023057 | 0.022458 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | end_to_end | 0.074492 | 0.073646 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | keygen | 0.018429 | 0.017959 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | decaps | 0.071837 | 0.070041 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | encaps | 0.051133 | 0.050021 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | end_to_end | 0.162492 | 0.160667 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | keygen | 0.039522 | 0.038958 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | decaps | 0.075641 | 0.076333 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | encaps | 0.055128 | 0.055167 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | end_to_end | 0.173976 | 0.175625 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | keygen | 0.043208 | 0.042730 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | decaps | 0.017168 | 0.016583 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | encaps | 0.012274 | 0.012000 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | end_to_end | 0.040243 | 0.039145 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | keygen | 0.010801 | 0.010521 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-1 | decaps | 24.700315 | 24.605750 | 30 |
| kem-31 | QIMEN-PIKE | NGCC-1 | encaps | 16.068243 | 16.025291 | 30 |
| kem-31 | QIMEN-PIKE | NGCC-1 | end_to_end | 90.728750 | 91.610896 | 30 |
| kem-31 | QIMEN-PIKE | NGCC-1 | keygen | 49.960192 | 50.431625 | 30 |
| kem-31 | QIMEN-PIKE | NGCC-2 | decaps | 101.597633 | 101.506917 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-2 | encaps | 65.400602 | 65.349042 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-2 | end_to_end | 368.968740 | 361.869250 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-2 | keygen | 201.970504 | 195.079667 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-3 | decaps | 817.572219 | 815.916083 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-3 | encaps | 532.801083 | 532.137292 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-3 | end_to_end | 2929.306047 | 2935.237979 | 90 |
| kem-31 | QIMEN-PIKE | NGCC-3 | keygen | 1578.932746 | 1573.661792 | 90 |
| kem-33 | QUBE | qube-128 | decaps | 0.124998 | 0.122271 | 90 |
| kem-33 | QUBE | qube-128 | encaps | 0.069028 | 0.067667 | 90 |
| kem-33 | QUBE | qube-128 | end_to_end | 0.254909 | 0.251896 | 90 |
| kem-33 | QUBE | qube-128 | keygen | 0.060883 | 0.059666 | 90 |
| kem-33 | QUBE | qube-192 | decaps | 0.283961 | 0.282062 | 90 |
| kem-33 | QUBE | qube-192 | encaps | 0.149214 | 0.148917 | 90 |
| kem-33 | QUBE | qube-192 | end_to_end | 0.567979 | 0.565416 | 90 |
| kem-33 | QUBE | qube-192 | keygen | 0.134804 | 0.133105 | 90 |
| kem-33 | QUBE | qube-256 | decaps | 0.560391 | 0.557646 | 90 |
| kem-33 | QUBE | qube-256 | encaps | 0.285493 | 0.286646 | 90 |
| kem-33 | QUBE | qube-256 | end_to_end | 1.114060 | 1.116438 | 90 |
| kem-33 | QUBE | qube-256 | keygen | 0.268175 | 0.270937 | 90 |
| kem-33 | QUBE | qube-384 | decaps | 1.373288 | 1.352146 | 90 |
| kem-33 | QUBE | qube-384 | encaps | 0.724861 | 0.720104 | 90 |
| kem-33 | QUBE | qube-384 | end_to_end | 2.769307 | 2.751375 | 90 |
| kem-33 | QUBE | qube-384 | keygen | 0.671158 | 0.671208 | 90 |
| kem-33 | QUBE | qube-512 | decaps | 2.555719 | 2.520291 | 90 |
| kem-33 | QUBE | qube-512 | encaps | 1.421762 | 1.415000 | 90 |
| kem-33 | QUBE | qube-512 | end_to_end | 5.358447 | 5.325375 | 90 |
| kem-33 | QUBE | qube-512 | keygen | 1.380967 | 1.385500 | 90 |
| kem-34 | Rudraksh2 | lwekem128 | decaps | 0.210966 | 0.209563 | 90 |
| kem-34 | Rudraksh2 | lwekem128 | encaps | 0.218615 | 0.217667 | 90 |
| kem-34 | Rudraksh2 | lwekem128 | end_to_end | 0.644343 | 0.640083 | 90 |
| kem-34 | Rudraksh2 | lwekem128 | keygen | 0.214762 | 0.212355 | 90 |
| kem-34 | Rudraksh2 | lwekem256 | decaps | 0.400048 | 0.404917 | 90 |
| kem-34 | Rudraksh2 | lwekem256 | encaps | 0.398181 | 0.402375 | 90 |
| kem-34 | Rudraksh2 | lwekem256 | end_to_end | 1.200116 | 1.220229 | 90 |
| kem-34 | Rudraksh2 | lwekem256 | keygen | 0.401887 | 0.409042 | 90 |
| kem-34 | Rudraksh2 | lwekem512 | decaps | 0.641102 | 0.634875 | 90 |
| kem-34 | Rudraksh2 | lwekem512 | encaps | 0.636902 | 0.630917 | 90 |
| kem-34 | Rudraksh2 | lwekem512 | end_to_end | 1.918403 | 1.897188 | 90 |
| kem-34 | Rudraksh2 | lwekem512 | keygen | 0.640399 | 0.617042 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | decaps | 0.091595 | 0.091979 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | encaps | 0.101989 | 0.103104 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | end_to_end | 0.326366 | 0.327666 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | keygen | 0.132782 | 0.134042 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | decaps | 0.273575 | 0.274375 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | encaps | 0.281890 | 0.280584 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | end_to_end | 0.911850 | 0.909916 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | keygen | 0.356385 | 0.354021 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | decaps | 1.110841 | 1.111479 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | encaps | 1.140625 | 1.138187 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | end_to_end | 3.400536 | 3.395979 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | keygen | 1.149070 | 1.148604 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | decaps | 0.250302 | 0.228167 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | encaps | 0.233475 | 0.210437 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | end_to_end | 0.732319 | 0.672250 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | keygen | 0.248542 | 0.232563 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | decaps | 0.556365 | 0.555458 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | encaps | 0.537365 | 0.537583 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | end_to_end | 1.711944 | 1.710604 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | keygen | 0.618214 | 0.614833 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | decaps | 2.108538 | 2.112062 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | encaps | 2.131989 | 2.139312 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | end_to_end | 6.357701 | 6.364229 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | keygen | 2.117174 | 2.128500 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | decaps | 0.449232 | 0.431167 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | encaps | 0.439375 | 0.423750 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | end_to_end | 1.386643 | 1.352438 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | keygen | 0.498035 | 0.477354 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | decaps | 1.075960 | 1.084729 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | encaps | 1.071876 | 1.079730 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | end_to_end | 3.375459 | 3.393521 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | keygen | 1.227622 | 1.228916 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | decaps | 4.228420 | 4.204938 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | encaps | 4.276462 | 4.265375 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | end_to_end | 12.839671 | 12.815479 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | keygen | 4.334789 | 4.332354 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | decaps | 0.973605 | 0.969395 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | encaps | 0.916263 | 0.907062 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | end_to_end | 2.800981 | 2.793020 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | keygen | 0.911112 | 0.903980 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | decaps | 2.296109 | 2.217208 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | encaps | 2.234928 | 2.212937 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | end_to_end | 6.880904 | 6.773813 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | keygen | 2.349866 | 2.328479 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | decaps | 8.214929 | 8.128395 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | encaps | 8.290292 | 8.239521 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | end_to_end | 24.620194 | 24.467208 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | keygen | 8.114972 | 8.092833 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | decaps | 1.937560 | 1.949500 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | encaps | 1.883409 | 1.887209 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | end_to_end | 5.680821 | 5.686626 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | keygen | 1.859851 | 1.858604 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | decaps | 4.433573 | 4.415083 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | encaps | 4.370647 | 4.364730 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | end_to_end | 13.549924 | 13.546042 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | keygen | 4.745704 | 4.740000 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | decaps | 17.323711 | 17.374958 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | encaps | 17.562713 | 17.578625 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | end_to_end | 51.514465 | 51.562188 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | keygen | 16.628041 | 16.554291 | 90 |
| kem-36 | TRIKE | TRIKE-2 | decaps | 0.701578 | 0.613042 | 30 |
| kem-36 | TRIKE | TRIKE-2 | encaps | 0.338828 | 0.307708 | 30 |
| kem-36 | TRIKE | TRIKE-2 | end_to_end | 2.460739 | 2.333563 | 30 |
| kem-36 | TRIKE | TRIKE-2 | keygen | 1.420333 | 1.399292 | 30 |
| kem-36 | TRIKE | TRIKE-5 | decaps | 1.790464 | 1.773375 | 30 |
| kem-36 | TRIKE | TRIKE-5 | encaps | 0.650299 | 0.648875 | 30 |
| kem-36 | TRIKE | TRIKE-5 | end_to_end | 5.450300 | 5.445896 | 30 |
| kem-36 | TRIKE | TRIKE-5 | keygen | 3.009537 | 2.980792 | 30 |
| kem-36 | TRIKE | TRIKE-7 | decaps | 4.592317 | 4.393583 | 30 |
| kem-36 | TRIKE | TRIKE-7 | encaps | 1.365042 | 1.312563 | 30 |
| kem-36 | TRIKE | TRIKE-7 | end_to_end | 14.123742 | 13.663916 | 30 |
| kem-36 | TRIKE | TRIKE-7 | keygen | 8.166383 | 7.956708 | 30 |
| kem-36 | TRIKE | TRIKE-9 | decaps | 9.159440 | 9.017979 | 30 |
| kem-36 | TRIKE | TRIKE-9 | encaps | 2.479690 | 2.470479 | 30 |
| kem-36 | TRIKE | TRIKE-9 | end_to_end | 27.895383 | 27.253979 | 30 |
| kem-36 | TRIKE | TRIKE-9 | keygen | 16.256253 | 15.705563 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | decaps | 0.136119 | 0.138313 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | encaps | 0.083226 | 0.084854 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | end_to_end | 0.273162 | 0.278292 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | keygen | 0.053817 | 0.054291 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | decaps | 0.806111 | 0.794521 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | encaps | 0.534508 | 0.524708 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | end_to_end | 1.617071 | 1.597625 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | keygen | 0.276451 | 0.269042 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | decaps | 1.466503 | 1.447646 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | encaps | 0.945603 | 0.928312 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | end_to_end | 2.909451 | 2.896083 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | keygen | 0.497346 | 0.489083 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | decaps | 3.318754 | 3.319062 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | encaps | 2.172779 | 2.175542 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | end_to_end | 6.593050 | 6.575958 | 30 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | keygen | 1.101517 | 1.083376 | 30 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | decaps | 71.266542 | 70.003708 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | encaps | 0.092175 | 0.090917 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | end_to_end | 104.361367 | 103.519959 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | keygen | 33.002650 | 32.986541 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | decaps | 708.522675 | 718.886500 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | encaps | 0.247308 | 0.245584 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | end_to_end | 1000.262492 | 970.491583 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | keygen | 291.492508 | 250.147000 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | decaps | 3106.286558 | 2920.904167 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | encaps | 2.507692 | 2.511958 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | end_to_end | 5104.683942 | 4929.932333 | 5 |
| kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | keygen | 1995.889692 | 1992.565792 | 5 |
| kem-39 | Weaver | WeaverKEM-128 | decaps | 0.060241 | 0.058687 | 90 |
| kem-39 | Weaver | WeaverKEM-128 | encaps | 0.056591 | 0.056021 | 90 |
| kem-39 | Weaver | WeaverKEM-128 | end_to_end | 0.169850 | 0.166563 | 90 |
| kem-39 | Weaver | WeaverKEM-128 | keygen | 0.053018 | 0.051812 | 90 |
| kem-39 | Weaver | WeaverKEM-256 | decaps | 0.091007 | 0.087854 | 90 |
| kem-39 | Weaver | WeaverKEM-256 | encaps | 0.084600 | 0.082395 | 90 |
| kem-39 | Weaver | WeaverKEM-256 | end_to_end | 0.247377 | 0.240687 | 90 |
| kem-39 | Weaver | WeaverKEM-256 | keygen | 0.071770 | 0.070166 | 90 |
| kem-39 | Weaver | WeaverKEM-512 | decaps | 0.191120 | 0.192062 | 90 |
| kem-39 | Weaver | WeaverKEM-512 | encaps | 0.188243 | 0.188042 | 90 |
| kem-39 | Weaver | WeaverKEM-512 | end_to_end | 0.524831 | 0.526604 | 90 |
| kem-39 | Weaver | WeaverKEM-512 | keygen | 0.145467 | 0.144833 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-1024 | decaps | 0.076524 | 0.076105 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-1024 | encaps | 0.054912 | 0.054709 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-1024 | end_to_end | 0.261143 | 0.259188 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-1024 | keygen | 0.129707 | 0.126938 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-2048 | decaps | 0.145038 | 0.146812 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-2048 | encaps | 0.098207 | 0.098563 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-2048 | end_to_end | 0.507682 | 0.500709 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-2048 | keygen | 0.264438 | 0.256917 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-512 | decaps | 0.042945 | 0.042791 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-512 | encaps | 0.032980 | 0.032855 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-512 | end_to_end | 0.142887 | 0.142270 | 90 |
| kem-40 | YuanYang.KEM | yuanyang-512 | keygen | 0.066962 | 0.064854 | 90 |
| kem-41 | ZEN | ZEN_128 | decaps | 0.010546 | 0.010334 | 90 |
| kem-41 | ZEN | ZEN_128 | encaps | 0.009489 | 0.009250 | 90 |
| kem-41 | ZEN | ZEN_128 | end_to_end | 0.028877 | 0.028208 | 90 |
| kem-41 | ZEN | ZEN_128 | keygen | 0.008842 | 0.008562 | 90 |
| kem-41 | ZEN | ZEN_256 | decaps | 0.017814 | 0.017313 | 90 |
| kem-41 | ZEN | ZEN_256 | encaps | 0.013720 | 0.012729 | 90 |
| kem-41 | ZEN | ZEN_256 | end_to_end | 0.048587 | 0.047417 | 90 |
| kem-41 | ZEN | ZEN_256 | keygen | 0.017052 | 0.016750 | 90 |
| kem-41 | ZEN | ZEN_512 | decaps | 0.046926 | 0.046417 | 90 |
| kem-41 | ZEN | ZEN_512 | encaps | 0.037112 | 0.035854 | 90 |
| kem-41 | ZEN | ZEN_512 | end_to_end | 0.136193 | 0.134103 | 90 |
| kem-41 | ZEN | ZEN_512 | keygen | 0.052155 | 0.050126 | 90 |

## kex

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | complete_protocol | 0.087284 | 0.087001 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | derive_a | 0.021450 | 0.021000 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | derive_b | 0.000489 | 0.000500 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | end_to_end | 0.087284 | 0.087001 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | init_a | 0.000221 | 0.000208 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | init_b | 0.010935 | 0.010750 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | pass_1 | 0.020127 | 0.019834 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | pass_2 | 0.030584 | 0.030125 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | complete_protocol | 0.231352 | 0.222688 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | derive_a | 0.050345 | 0.050459 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | derive_b | 0.000553 | 0.000500 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | end_to_end | 0.231352 | 0.222688 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | init_a | 0.000271 | 0.000209 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | init_b | 0.032940 | 0.031917 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | pass_1 | 0.063475 | 0.059250 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | pass_2 | 0.080108 | 0.077083 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | complete_protocol | 0.381628 | 0.384604 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | derive_a | 0.092210 | 0.091916 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | derive_b | 0.001119 | 0.001125 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | end_to_end | 0.381628 | 0.384604 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | init_a | 0.000239 | 0.000208 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | init_b | 0.048362 | 0.048501 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | pass_1 | 0.095400 | 0.095167 | 90 |
| kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | pass_2 | 0.140738 | 0.139604 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | complete_protocol | 0.291558 | 0.288250 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | derive_a | 0.000095 | 0.000083 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | derive_b | 0.000090 | 0.000042 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | end_to_end | 0.291558 | 0.288250 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | init_a | 0.051181 | 0.050291 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | init_b | 0.050336 | 0.049729 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | pass_1 | 0.030332 | 0.029708 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | pass_2 | 0.068039 | 0.067542 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | pass_3 | 0.062626 | 0.061020 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C128 | pass_4 | 0.024290 | 0.023333 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | complete_protocol | 0.639169 | 0.640354 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | derive_a | 0.000073 | 0.000083 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | derive_b | 0.000056 | 0.000042 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | end_to_end | 0.639169 | 0.640354 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | init_a | 0.120270 | 0.119000 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | init_b | 0.119616 | 0.118479 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | pass_1 | 0.063030 | 0.063209 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | pass_2 | 0.142472 | 0.143396 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | pass_3 | 0.134155 | 0.135021 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C256 | pass_4 | 0.054468 | 0.055209 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | complete_protocol | 1.230177 | 1.218750 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | derive_a | 0.000083 | 0.000083 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | derive_b | 0.000063 | 0.000042 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | end_to_end | 1.230177 | 1.218750 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | init_a | 0.229450 | 0.223812 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | init_b | 0.227046 | 0.218750 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | pass_1 | 0.120459 | 0.115604 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | pass_2 | 0.277219 | 0.273188 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | pass_3 | 0.264199 | 0.261396 | 90 |
| kex-02 | AFS-KEX | AFS_KEX_C512 | pass_4 | 0.106628 | 0.106041 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | complete_protocol | 0.159461 | 0.157688 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | derive_a | 0.047606 | 0.047063 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | derive_b | 0.000041 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | end_to_end | 0.159461 | 0.157688 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | init_a | 0.011829 | 0.011625 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | init_b | 0.011695 | 0.011500 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | pass_1 | 0.027368 | 0.026980 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | pass_2 | 0.057738 | 0.056792 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | complete_protocol | 0.328341 | 0.316917 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | derive_a | 0.101353 | 0.097062 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | derive_b | 0.000056 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | end_to_end | 0.328341 | 0.316917 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | init_a | 0.022765 | 0.021958 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | init_b | 0.022534 | 0.021875 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | pass_1 | 0.055214 | 0.053375 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | pass_2 | 0.122957 | 0.117855 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | complete_protocol | 0.689848 | 0.686791 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | derive_a | 0.233007 | 0.230375 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | derive_b | 0.000079 | 0.000083 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | end_to_end | 0.689848 | 0.686791 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | init_a | 0.047157 | 0.046458 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | init_b | 0.047115 | 0.046125 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | pass_1 | 0.113866 | 0.112834 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | pass_2 | 0.244453 | 0.243625 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | complete_protocol | 0.753773 | 0.751916 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | derive_a | 0.254635 | 0.255083 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | derive_b | 0.000112 | 0.000125 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | end_to_end | 0.753773 | 0.751916 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | init_a | 0.052651 | 0.051416 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | init_b | 0.051213 | 0.050875 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | pass_1 | 0.124117 | 0.123250 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | pass_2 | 0.266944 | 0.267666 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | complete_protocol | 0.134876 | 0.132542 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | derive_a | 0.039751 | 0.038687 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | derive_b | 0.000048 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | end_to_end | 0.134876 | 0.132542 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | init_a | 0.013977 | 0.013688 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | init_b | 0.013906 | 0.013666 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | pass_1 | 0.023518 | 0.023375 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | pass_2 | 0.040447 | 0.038583 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | complete_protocol | 0.221689 | 0.218812 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | derive_a | 0.072145 | 0.070458 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | derive_b | 0.000049 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | end_to_end | 0.221689 | 0.218812 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | init_a | 0.023095 | 0.022730 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | init_b | 0.022219 | 0.022021 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | pass_1 | 0.036169 | 0.035480 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | pass_2 | 0.064669 | 0.061917 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | complete_protocol | 0.539515 | 0.538895 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | derive_a | 0.170068 | 0.169375 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | derive_b | 0.000075 | 0.000083 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | end_to_end | 0.539515 | 0.538895 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | init_a | 0.060992 | 0.058875 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | init_b | 0.060482 | 0.057688 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | pass_1 | 0.086026 | 0.085437 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | pass_2 | 0.157713 | 0.160750 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | complete_protocol | 0.341645 | 0.316708 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | derive_a | 0.078008 | 0.075833 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | derive_b | 0.000052 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | end_to_end | 0.341645 | 0.316708 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | init_a | 0.011965 | 0.011709 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | init_b | 0.039570 | 0.038666 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | pass_1 | 0.011097 | 0.010916 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | pass_2 | 0.197261 | 0.174417 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | complete_protocol | 0.676607 | 0.674646 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | derive_a | 0.206344 | 0.203249 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | derive_b | 0.000065 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | end_to_end | 0.676607 | 0.674646 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | init_a | 0.022602 | 0.022083 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | init_b | 0.107247 | 0.105416 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | pass_1 | 0.021729 | 0.021250 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | pass_2 | 0.314706 | 0.302104 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | complete_protocol | 1.573083 | 1.431687 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | derive_a | 0.411657 | 0.403500 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | derive_b | 0.000090 | 0.000084 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | end_to_end | 1.573083 | 1.431687 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | init_a | 0.046778 | 0.046520 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | init_b | 0.203847 | 0.203104 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | pass_1 | 0.045958 | 0.045354 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | pass_2 | 0.859962 | 0.716958 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | complete_protocol | 0.339813 | 0.307812 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | derive_a | 0.067626 | 0.065396 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | derive_b | 0.000044 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | end_to_end | 0.339813 | 0.307812 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | init_a | 0.014341 | 0.013813 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | init_b | 0.038855 | 0.038395 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | pass_1 | 0.011249 | 0.011125 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | pass_2 | 0.204209 | 0.174458 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | complete_protocol | 0.694338 | 0.607146 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | derive_a | 0.203204 | 0.181479 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | derive_b | 0.000089 | 0.000063 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | end_to_end | 0.694338 | 0.607146 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | init_a | 0.028897 | 0.024979 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | init_b | 0.117397 | 0.108791 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | pass_1 | 0.032147 | 0.018980 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | pass_2 | 0.308407 | 0.250583 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | complete_protocol | 1.381015 | 1.264792 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | derive_a | 0.366563 | 0.361250 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | derive_b | 0.000092 | 0.000083 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | end_to_end | 1.381015 | 1.264792 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | init_a | 0.061910 | 0.059041 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | init_b | 0.200287 | 0.197646 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | pass_1 | 0.043376 | 0.039334 | 90 |
| kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | pass_2 | 0.703528 | 0.556646 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | complete_protocol | 0.338624 | 0.299084 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | derive_a | 0.026878 | 0.026312 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | derive_b | 0.000043 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | end_to_end | 0.338624 | 0.299084 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | init_a | 0.038782 | 0.038500 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | init_b | 0.011654 | 0.011542 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | pass_1 | 0.175626 | 0.135292 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | pass_2 | 0.082465 | 0.081042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | complete_protocol | 0.358876 | 0.307229 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | derive_a | 0.026346 | 0.025666 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | derive_b | 0.000044 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | end_to_end | 0.358876 | 0.307229 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | init_a | 0.039989 | 0.039000 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | init_b | 0.014082 | 0.013895 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | pass_1 | 0.205747 | 0.153562 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | pass_2 | 0.069068 | 0.067229 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | complete_protocol | 0.691518 | 0.668646 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | derive_a | 0.055512 | 0.053833 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | derive_b | 0.000054 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | end_to_end | 0.691518 | 0.668646 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | init_a | 0.107607 | 0.105480 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | init_b | 0.022490 | 0.022020 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | pass_1 | 0.286435 | 0.250688 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | pass_2 | 0.215769 | 0.211333 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | complete_protocol | 0.653421 | 0.626792 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | derive_a | 0.050851 | 0.049230 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | derive_b | 0.000064 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | end_to_end | 0.653421 | 0.626792 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | init_a | 0.108238 | 0.107041 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | init_b | 0.023262 | 0.022583 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | pass_1 | 0.289613 | 0.272562 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | pass_2 | 0.177868 | 0.172417 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | complete_protocol | 1.535743 | 1.419479 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | derive_a | 0.113014 | 0.111187 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | derive_b | 0.000084 | 0.000083 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | end_to_end | 1.535743 | 1.419479 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | init_a | 0.198832 | 0.195937 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | init_b | 0.047172 | 0.046146 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | pass_1 | 0.749560 | 0.629875 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | pass_2 | 0.422008 | 0.415313 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | complete_protocol | 1.443384 | 1.318417 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | derive_a | 0.112917 | 0.109479 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | derive_b | 0.000079 | 0.000083 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | end_to_end | 1.443384 | 1.318417 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | init_a | 0.198320 | 0.195980 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | init_b | 0.060055 | 0.057959 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | pass_1 | 0.720646 | 0.600166 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | pass_2 | 0.346203 | 0.342417 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | complete_protocol | 0.570259 | 0.527458 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | derive_a | 0.068483 | 0.066854 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | derive_b | 0.000048 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | end_to_end | 0.570259 | 0.527458 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | init_a | 0.039410 | 0.038792 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | init_b | 0.038641 | 0.038187 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | pass_1 | 0.193968 | 0.174397 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | pass_2 | 0.225792 | 0.188438 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | complete_protocol | 0.610410 | 0.591604 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | derive_a | 0.067880 | 0.067020 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | derive_b | 0.000046 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | end_to_end | 0.610410 | 0.591604 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | init_a | 0.039680 | 0.039146 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | init_b | 0.038754 | 0.038375 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | pass_1 | 0.223066 | 0.126333 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | pass_2 | 0.237424 | 0.179479 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | complete_protocol | 1.072081 | 1.037937 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | derive_a | 0.180425 | 0.178500 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | derive_b | 0.000057 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | end_to_end | 1.072081 | 1.037937 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | init_a | 0.106405 | 0.105167 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | init_b | 0.106269 | 0.104667 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | pass_1 | 0.276441 | 0.243605 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | pass_2 | 0.397548 | 0.376875 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | complete_protocol | 1.033601 | 1.017125 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | derive_a | 0.179701 | 0.177458 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | derive_b | 0.000069 | 0.000042 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | end_to_end | 1.033601 | 1.017125 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | init_a | 0.107443 | 0.106355 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | init_b | 0.106327 | 0.104938 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | pass_1 | 0.237624 | 0.213104 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | pass_2 | 0.397483 | 0.379667 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | complete_protocol | 2.304397 | 2.202104 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | derive_a | 0.350925 | 0.348646 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | derive_b | 0.000083 | 0.000083 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | end_to_end | 2.304397 | 2.202104 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | init_a | 0.198627 | 0.197000 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | init_b | 0.195876 | 0.195375 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | pass_1 | 0.662057 | 0.669479 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | pass_2 | 0.891093 | 0.840771 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | complete_protocol | 2.287509 | 2.238646 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | derive_a | 0.364281 | 0.366374 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | derive_b | 0.000124 | 0.000083 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | end_to_end | 2.287509 | 2.238646 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | init_a | 0.200246 | 0.198667 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | init_b | 0.198774 | 0.197750 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | pass_1 | 0.652517 | 0.556604 | 90 |
| kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | pass_2 | 0.865117 | 0.814105 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | complete_protocol | 0.335370 | 0.326854 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | derive_a | 0.000440 | 0.000417 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | derive_b | 0.030533 | 0.030416 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | end_to_end | 0.335370 | 0.326854 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | init_a | 0.031518 | 0.031438 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | init_b | 0.030972 | 0.030895 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | pass_1 | 0.009010 | 0.008792 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | pass_2 | 0.101905 | 0.088083 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | pass_3 | 0.127352 | 0.107208 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | complete_protocol | 0.822355 | 0.783417 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | derive_a | 0.000435 | 0.000417 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | derive_b | 0.086702 | 0.086375 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | end_to_end | 0.822355 | 0.783417 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | init_a | 0.090249 | 0.090146 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | init_b | 0.089637 | 0.089687 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | pass_1 | 0.025893 | 0.025687 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | pass_2 | 0.229728 | 0.208438 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | pass_3 | 0.295681 | 0.274917 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | complete_protocol | 0.837989 | 0.830812 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | derive_a | 0.000965 | 0.000958 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | derive_b | 0.087877 | 0.087458 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | end_to_end | 0.837989 | 0.830812 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | init_a | 0.090816 | 0.090750 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | init_b | 0.090170 | 0.089980 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | pass_1 | 0.045089 | 0.044770 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | pass_2 | 0.231757 | 0.203687 | 90 |
| kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | pass_3 | 0.287171 | 0.272146 | 90 |
| kex-05 | Loom | LoomKEX-128 | complete_protocol | 2.750656 | 2.555563 | 90 |
| kex-05 | Loom | LoomKEX-128 | derive_a | 0.125908 | 0.122438 | 90 |
| kex-05 | Loom | LoomKEX-128 | derive_b | 0.001605 | 0.001584 | 90 |
| kex-05 | Loom | LoomKEX-128 | end_to_end | 2.750656 | 2.555563 | 90 |
| kex-05 | Loom | LoomKEX-128 | init_a | 0.818394 | 0.566333 | 90 |
| kex-05 | Loom | LoomKEX-128 | init_b | 0.760135 | 0.561917 | 90 |
| kex-05 | Loom | LoomKEX-128 | pass_1 | 0.051043 | 0.050750 | 90 |
| kex-05 | Loom | LoomKEX-128 | pass_2 | 0.058686 | 0.058584 | 90 |
| kex-05 | Loom | LoomKEX-128 | pass_3 | 0.404298 | 0.401958 | 90 |
| kex-05 | Loom | LoomKEX-128 | pass_4 | 0.523915 | 0.517583 | 90 |
| kex-05 | Loom | LoomKEX-256 | complete_protocol | 3.658166 | 3.330791 | 90 |
| kex-05 | Loom | LoomKEX-256 | derive_a | 0.174057 | 0.169270 | 90 |
| kex-05 | Loom | LoomKEX-256 | derive_b | 0.002662 | 0.002625 | 90 |
| kex-05 | Loom | LoomKEX-256 | end_to_end | 3.658166 | 3.330791 | 90 |
| kex-05 | Loom | LoomKEX-256 | init_a | 0.797794 | 0.773501 | 90 |
| kex-05 | Loom | LoomKEX-256 | init_b | 1.105782 | 0.776396 | 90 |
| kex-05 | Loom | LoomKEX-256 | pass_1 | 0.068394 | 0.068083 | 90 |
| kex-05 | Loom | LoomKEX-256 | pass_2 | 0.081985 | 0.081792 | 90 |
| kex-05 | Loom | LoomKEX-256 | pass_3 | 0.629279 | 0.623771 | 90 |
| kex-05 | Loom | LoomKEX-256 | pass_4 | 0.790686 | 0.780417 | 90 |
| kex-05 | Loom | LoomKEX-512 | complete_protocol | 7.552578 | 7.385562 | 90 |
| kex-05 | Loom | LoomKEX-512 | derive_a | 0.319839 | 0.314333 | 90 |
| kex-05 | Loom | LoomKEX-512 | derive_b | 0.005545 | 0.005521 | 90 |
| kex-05 | Loom | LoomKEX-512 | end_to_end | 7.552578 | 7.385562 | 90 |
| kex-05 | Loom | LoomKEX-512 | init_a | 2.126707 | 1.443001 | 90 |
| kex-05 | Loom | LoomKEX-512 | init_b | 1.997354 | 1.433999 | 90 |
| kex-05 | Loom | LoomKEX-512 | pass_1 | 0.139640 | 0.139333 | 90 |
| kex-05 | Loom | LoomKEX-512 | pass_2 | 0.186893 | 0.186875 | 90 |
| kex-05 | Loom | LoomKEX-512 | pass_3 | 1.243785 | 1.235958 | 90 |
| kex-05 | Loom | LoomKEX-512 | pass_4 | 1.523671 | 1.511688 | 90 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | complete_protocol | 0.102921 | 0.100604 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | derive_a | 0.001006 | 0.001000 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | derive_b | 0.020094 | 0.019980 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | end_to_end | 0.102921 | 0.100604 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | init_a | 0.019794 | 0.019083 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | init_b | 0.018746 | 0.018833 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | pass_1 | 0.040686 | 0.039084 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | complete_protocol | 0.106553 | 0.104813 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | derive_a | 0.001050 | 0.001020 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | derive_b | 0.020474 | 0.020188 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | end_to_end | 0.106553 | 0.104813 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | init_a | 0.020758 | 0.020438 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | init_b | 0.020719 | 0.020084 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | pass_1 | 0.040993 | 0.040521 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | complete_protocol | 0.113196 | 0.111229 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | derive_a | 0.001001 | 0.001000 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | derive_b | 0.020174 | 0.019855 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | end_to_end | 0.113196 | 0.111229 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | init_a | 0.023122 | 0.022812 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | init_b | 0.022883 | 0.022521 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | pass_1 | 0.043599 | 0.042750 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | complete_protocol | 0.292389 | 0.290042 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | derive_a | 0.001912 | 0.001917 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | derive_b | 0.058929 | 0.059084 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | end_to_end | 0.292389 | 0.290042 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | init_a | 0.056321 | 0.056563 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | init_b | 0.055287 | 0.055396 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | pass_1 | 0.117022 | 0.114687 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | complete_protocol | 0.314728 | 0.303000 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | derive_a | 0.001878 | 0.001875 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | derive_b | 0.059921 | 0.059042 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | end_to_end | 0.314728 | 0.303000 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | init_a | 0.065628 | 0.060916 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | init_b | 0.060628 | 0.059771 | 30 |
| kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | pass_1 | 0.123737 | 0.119104 | 30 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | complete_protocol | 0.176379 | 0.175437 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | derive_a | 0.059866 | 0.057729 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | derive_b | 0.000026 | 0.000041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | end_to_end | 0.176379 | 0.175437 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | init_a | 0.011572 | 0.011000 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | init_b | 0.011125 | 0.010834 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | pass_1 | 0.018047 | 0.017625 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_1409 | pass_2 | 0.071719 | 0.070771 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | complete_protocol | 0.162091 | 0.157750 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | derive_a | 0.056638 | 0.054291 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | derive_b | 0.000036 | 0.000042 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | end_to_end | 0.162091 | 0.157750 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | init_a | 0.008834 | 0.008396 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | init_b | 0.008414 | 0.008250 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | pass_1 | 0.015696 | 0.015417 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769 | pass_2 | 0.068577 | 0.065937 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | complete_protocol | 0.135247 | 0.130396 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | derive_a | 0.047679 | 0.045479 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | derive_b | 0.000030 | 0.000041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | end_to_end | 0.135247 | 0.130396 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | init_a | 0.007881 | 0.007646 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | init_b | 0.007566 | 0.007354 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | pass_1 | 0.012301 | 0.011958 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_1024_769_C | pass_2 | 0.056873 | 0.055063 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | complete_protocol | 0.385636 | 0.376646 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | derive_a | 0.119520 | 0.115084 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | derive_b | 0.000035 | 0.000042 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | end_to_end | 0.385636 | 0.376646 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | init_a | 0.032028 | 0.031042 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | init_b | 0.031554 | 0.030645 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | pass_1 | 0.049021 | 0.047792 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_1409 | pass_2 | 0.149591 | 0.145687 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | complete_protocol | 0.335862 | 0.331854 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | derive_a | 0.112797 | 0.111104 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | derive_b | 0.000034 | 0.000041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | end_to_end | 0.335862 | 0.331854 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | init_a | 0.021839 | 0.020833 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | init_b | 0.020847 | 0.020458 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | pass_1 | 0.036588 | 0.036042 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769 | pass_2 | 0.138991 | 0.135687 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | complete_protocol | 0.291252 | 0.287562 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | derive_a | 0.097826 | 0.097500 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | derive_b | 0.000037 | 0.000041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | end_to_end | 0.291252 | 0.287562 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | init_a | 0.021496 | 0.020667 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | init_b | 0.020690 | 0.020375 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | pass_1 | 0.030435 | 0.030000 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_2048_769_C | pass_2 | 0.117281 | 0.115375 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | complete_protocol | 0.092739 | 0.090771 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | derive_a | 0.029066 | 0.027937 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | derive_b | 0.000036 | 0.000041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | end_to_end | 0.092739 | 0.090771 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | init_a | 0.006677 | 0.006542 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | init_b | 0.006454 | 0.006417 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | pass_1 | 0.010689 | 0.010542 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_1409 | pass_2 | 0.036680 | 0.035958 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | complete_protocol | 0.085466 | 0.084667 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | derive_a | 0.027337 | 0.026833 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | derive_b | 0.000032 | 0.000041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | end_to_end | 0.085466 | 0.084667 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | init_a | 0.005715 | 0.005667 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | init_b | 0.005606 | 0.005583 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | pass_1 | 0.009356 | 0.009333 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769 | pass_2 | 0.033835 | 0.033500 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | complete_protocol | 0.075357 | 0.074041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | derive_a | 0.023576 | 0.023395 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | derive_b | 0.000030 | 0.000041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | end_to_end | 0.075357 | 0.074041 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | init_a | 0.005774 | 0.005583 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | init_b | 0.005531 | 0.005459 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | pass_1 | 0.008062 | 0.007959 | 90 |
| kex-07 | NEV-AKE | NEV_AKE_512_769_C | pass_2 | 0.029251 | 0.028729 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | complete_protocol | 0.909219 | 0.912583 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | derive_a | 0.322609 | 0.322584 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | derive_b | 0.156249 | 0.154355 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | end_to_end | 0.909219 | 0.912583 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | init_a | 0.036465 | 0.036063 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | init_b | 0.036142 | 0.035896 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | pass_1 | 0.101464 | 0.101125 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | pass_2 | 0.253022 | 0.249312 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | complete_protocol | 4.970156 | 4.964291 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | derive_a | 1.470428 | 1.447083 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | derive_b | 0.480728 | 0.444896 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | end_to_end | 4.970156 | 4.964291 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | init_a | 0.247538 | 0.243105 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | init_b | 0.243492 | 0.240104 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | pass_1 | 0.740367 | 0.732146 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | pass_2 | 1.781425 | 1.780979 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | complete_protocol | 9.135165 | 9.098937 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | derive_a | 2.788221 | 2.758021 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | derive_b | 0.894579 | 0.872062 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | end_to_end | 9.135165 | 9.098937 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | init_a | 0.438974 | 0.432750 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | init_b | 0.441536 | 0.435146 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | pass_1 | 1.344667 | 1.339375 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | pass_2 | 3.220111 | 3.212729 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | complete_protocol | 21.221232 | 20.812875 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | derive_a | 6.211087 | 6.219417 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | derive_b | 1.496482 | 1.414667 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | end_to_end | 21.221232 | 20.812875 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | init_a | 1.084347 | 1.071333 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | init_b | 1.086860 | 1.071312 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | pass_1 | 3.306914 | 3.280542 | 30 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | pass_2 | 8.027725 | 7.808375 | 30 |

## sign

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| sign-01 | Aigis-Sig+ | Aigis-sig1 | end_to_end | 0.302455 | 0.265520 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | keygen | 0.063754 | 0.062542 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | sign | 0.185485 | 0.142854 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | verify | 0.053216 | 0.050876 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | end_to_end | 0.738827 | 0.690645 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | keygen | 0.197133 | 0.193604 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | sign | 0.356219 | 0.317416 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | verify | 0.185475 | 0.182854 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | end_to_end | 1.916790 | 1.829479 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | keygen | 0.511488 | 0.504229 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | sign | 0.895444 | 0.803750 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | verify | 0.509858 | 0.495646 | 90 |
| sign-02 | BiT | BiT-128 | end_to_end | 0.180704 | 0.167001 | 90 |
| sign-02 | BiT | BiT-128 | keygen | 0.036752 | 0.030145 | 90 |
| sign-02 | BiT | BiT-128 | sign | 0.123175 | 0.092980 | 90 |
| sign-02 | BiT | BiT-128 | verify | 0.020776 | 0.020125 | 90 |
| sign-02 | BiT | BiT-256 | end_to_end | 0.408376 | 0.415042 | 90 |
| sign-02 | BiT | BiT-256 | keygen | 0.077774 | 0.060521 | 90 |
| sign-02 | BiT | BiT-256 | sign | 0.282730 | 0.307229 | 90 |
| sign-02 | BiT | BiT-256 | verify | 0.047873 | 0.046791 | 90 |
| sign-02 | BiT | BiT-512 | end_to_end | 0.871335 | 0.754375 | 90 |
| sign-02 | BiT | BiT-512 | keygen | 0.208560 | 0.193250 | 90 |
| sign-02 | BiT | BiT-512 | sign | 0.528341 | 0.420396 | 90 |
| sign-02 | BiT | BiT-512 | verify | 0.134434 | 0.130771 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160f | end_to_end | 38.676600 | 38.674792 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160f | keygen | 0.909341 | 0.905583 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160f | sign | 35.667462 | 35.527958 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160f | verify | 2.099796 | 2.013270 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160s | end_to_end | 692.351500 | 685.048292 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160s | keygen | 40.477457 | 40.512667 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160s | sign | 649.089286 | 641.494688 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-160s | verify | 2.784757 | 2.723896 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256f | end_to_end | 93.295477 | 93.325208 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256f | keygen | 2.911616 | 2.886541 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256f | sign | 87.544883 | 87.474958 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256f | verify | 2.838979 | 2.743146 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256s | end_to_end | 1036.597186 | 1030.576396 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256s | keygen | 62.457112 | 62.342666 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256s | sign | 969.457794 | 963.441021 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-256s | verify | 4.682280 | 4.521354 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384f | end_to_end | 469.754059 | 468.546084 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384f | keygen | 18.143782 | 18.089416 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384f | sign | 441.210199 | 440.131229 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384f | verify | 10.400077 | 10.278896 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384s | end_to_end | 2516.009924 | 2483.356313 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384s | keygen | 135.279637 | 134.808000 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384s | sign | 2375.940613 | 2344.020771 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-384s | verify | 4.789674 | 4.724625 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512f | end_to_end | 1002.078808 | 978.835209 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512f | keygen | 52.106057 | 50.919729 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512f | sign | 936.577858 | 914.632792 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512f | verify | 13.394893 | 13.338604 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512s | end_to_end | 4107.895950 | 4110.707001 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512s | keygen | 228.773410 | 222.928604 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512s | sign | 3868.501368 | 3868.457562 | 90 |
| sign-03 | CEDRUS+C | CEDRUSC-512s | verify | 10.621172 | 10.516396 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | end_to_end | 42.931926 | 42.724730 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | keygen | 1.003893 | 1.003208 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | sign | 39.458465 | 39.200083 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | verify | 2.469568 | 2.341979 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | end_to_end | 564.178445 | 564.710625 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | keygen | 33.547531 | 33.524770 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | sign | 528.128394 | 528.743021 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | verify | 2.502521 | 2.463062 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | end_to_end | 104.395264 | 103.476271 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | keygen | 3.430624 | 3.427979 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | sign | 97.712864 | 96.906896 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | verify | 3.251775 | 3.130896 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | end_to_end | 902.077517 | 903.232250 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | keygen | 47.907092 | 48.109146 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | sign | 850.277487 | 851.350771 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | verify | 3.892938 | 3.795250 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | end_to_end | 623.056120 | 624.063708 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | keygen | 25.714961 | 25.733104 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | sign | 586.298814 | 587.069583 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | verify | 11.042344 | 11.001480 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | end_to_end | 2390.203050 | 2384.315605 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | keygen | 168.795976 | 168.223938 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | sign | 2214.987481 | 2209.739563 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | verify | 6.419592 | 6.175083 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | end_to_end | 933.830532 | 932.116376 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | keygen | 50.841798 | 50.500312 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | sign | 869.689978 | 868.395250 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | verify | 13.298756 | 13.097646 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | end_to_end | 3893.735608 | 3845.500459 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | keygen | 225.565543 | 221.773479 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | sign | 3657.503580 | 3614.348479 | 90 |
| sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | verify | 10.666485 | 10.455042 | 90 |
| sign-05 | Chinith | sm4th_d3_128f_loose | end_to_end | 1303.394172 | 1302.562292 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_loose | keygen | 0.021255 | 0.021291 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_loose | sign | 653.273755 | 652.950458 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_loose | verify | 650.099162 | 647.097625 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_tight | end_to_end | 15.260153 | 15.305875 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_tight | keygen | 0.020857 | 0.021000 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_tight | sign | 8.632194 | 8.637416 | 9 |
| sign-05 | Chinith | sm4th_d3_128f_tight | verify | 6.607102 | 6.623250 | 9 |
| sign-05 | Chinith | sm4th_d3_128s_loose | end_to_end | 9496.576238 | 9515.283375 | 90 |
| sign-05 | Chinith | sm4th_d3_128s_loose | keygen | 0.020911 | 0.020479 | 90 |
| sign-05 | Chinith | sm4th_d3_128s_loose | sign | 4753.874921 | 4759.650792 | 90 |
| sign-05 | Chinith | sm4th_d3_128s_loose | verify | 4742.680406 | 4752.416521 | 90 |
| sign-05 | Chinith | sm4th_d3_128s_tight | end_to_end | 88.102963 | 86.861042 | 9 |
| sign-05 | Chinith | sm4th_d3_128s_tight | keygen | 0.023231 | 0.021292 | 9 |
| sign-05 | Chinith | sm4th_d3_128s_tight | sign | 45.826056 | 44.691542 | 9 |
| sign-05 | Chinith | sm4th_d3_128s_tight | verify | 42.253676 | 42.148875 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128f_loose | end_to_end | 910.897700 | 920.605542 | 90 |
| sign-05 | Chinith | sm4th_em_d2_128f_loose | keygen | 0.020556 | 0.020417 | 90 |
| sign-05 | Chinith | sm4th_em_d2_128f_loose | sign | 458.011804 | 462.156313 | 90 |
| sign-05 | Chinith | sm4th_em_d2_128f_loose | verify | 452.865340 | 457.358687 | 90 |
| sign-05 | Chinith | sm4th_em_d2_128f_tight | end_to_end | 8.997699 | 8.975709 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128f_tight | keygen | 0.020157 | 0.020083 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128f_tight | sign | 4.519051 | 4.478459 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128f_tight | verify | 4.458491 | 4.499625 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_loose | end_to_end | 6767.311514 | 6766.032250 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_loose | keygen | 0.021509 | 0.021834 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_loose | sign | 3390.209468 | 3388.175250 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_loose | verify | 3377.080537 | 3366.235833 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_tight | end_to_end | 74.735921 | 71.806792 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_tight | keygen | 0.021176 | 0.020667 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_tight | sign | 38.879583 | 36.231542 | 9 |
| sign-05 | Chinith | sm4th_em_d2_128s_tight | verify | 35.835162 | 35.645208 | 9 |
| sign-05 | Chinith | ublockith_d3_256f | end_to_end | 34.757241 | 34.590333 | 9 |
| sign-05 | Chinith | ublockith_d3_256f | keygen | 0.004560 | 0.004625 | 9 |
| sign-05 | Chinith | ublockith_d3_256f | sign | 17.701537 | 17.628459 | 9 |
| sign-05 | Chinith | ublockith_d3_256f | verify | 17.051144 | 17.059667 | 9 |
| sign-05 | Chinith | ublockith_d3_256s | end_to_end | 275.912963 | 275.721417 | 9 |
| sign-05 | Chinith | ublockith_d3_256s | keygen | 0.005269 | 0.004958 | 9 |
| sign-05 | Chinith | ublockith_d3_256s | sign | 138.107361 | 138.121791 | 9 |
| sign-05 | Chinith | ublockith_d3_256s | verify | 137.800333 | 137.632250 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256f | end_to_end | 28.633806 | 28.650001 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256f | keygen | 0.004560 | 0.004542 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256f | sign | 14.526320 | 14.535167 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256f | verify | 14.102926 | 14.045084 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256s | end_to_end | 233.476218 | 232.914001 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256s | keygen | 0.004792 | 0.004750 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256s | sign | 117.887496 | 117.354292 | 9 |
| sign-05 | Chinith | ublockith_em_d3_256s | verify | 115.583931 | 115.393084 | 9 |
| sign-05 | Chinith | vistrutith_d3_512f | end_to_end | 10366.188195 | 10356.431666 | 9 |
| sign-05 | Chinith | vistrutith_d3_512f | keygen | 0.021139 | 0.019709 | 9 |
| sign-05 | Chinith | vistrutith_d3_512f | sign | 5201.718842 | 5195.695833 | 9 |
| sign-05 | Chinith | vistrutith_d3_512f | verify | 5164.448213 | 5159.953667 | 9 |
| sign-05 | Chinith | vistrutith_d3_512s | end_to_end | 93106.781445 | 93093.135625 | 9 |
| sign-05 | Chinith | vistrutith_d3_512s | keygen | 0.020537 | 0.020333 | 9 |
| sign-05 | Chinith | vistrutith_d3_512s | sign | 46592.735468 | 46560.773542 | 9 |
| sign-05 | Chinith | vistrutith_d3_512s | verify | 46514.025440 | 46524.565000 | 9 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | end_to_end | 0.201426 | 0.184625 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | keygen | 0.052793 | 0.052750 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | sign | 0.103506 | 0.093000 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | verify | 0.045127 | 0.045187 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | end_to_end | 0.591287 | 0.553980 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | keygen | 0.172507 | 0.169854 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | sign | 0.264778 | 0.230438 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | verify | 0.154002 | 0.153416 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | end_to_end | 0.892923 | 0.842979 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | keygen | 0.246783 | 0.238729 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | sign | 0.431233 | 0.392479 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | verify | 0.214907 | 0.208396 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | end_to_end | 1.355651 | 1.305667 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | keygen | 0.381863 | 0.382021 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | sign | 0.636716 | 0.592750 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | verify | 0.337072 | 0.335021 | 90 |
| sign-07 | CS | CS-128 | end_to_end | 0.562786 | 0.430729 | 90 |
| sign-07 | CS | CS-128 | keygen | 0.053426 | 0.053458 | 90 |
| sign-07 | CS | CS-128 | sign | 0.444198 | 0.300021 | 90 |
| sign-07 | CS | CS-128 | verify | 0.065162 | 0.062125 | 90 |
| sign-07 | CS | CS-256 | end_to_end | 1.519835 | 1.191312 | 90 |
| sign-07 | CS | CS-256 | keygen | 0.080534 | 0.079729 | 90 |
| sign-07 | CS | CS-256 | sign | 1.321090 | 0.972292 | 90 |
| sign-07 | CS | CS-256 | verify | 0.118211 | 0.118666 | 90 |
| sign-07 | CS | CS-512 | end_to_end | 4.774230 | 4.184874 | 90 |
| sign-07 | CS | CS-512 | keygen | 0.216042 | 0.210062 | 90 |
| sign-07 | CS | CS-512 | sign | 4.230904 | 3.662374 | 90 |
| sign-07 | CS | CS-512 | verify | 0.327283 | 0.323146 | 90 |
| sign-08 | DARTS | DARTS128 | end_to_end | 1.500614 | 1.062771 | 90 |
| sign-08 | DARTS | DARTS128 | keygen | 0.102053 | 0.084083 | 90 |
| sign-08 | DARTS | DARTS128 | sign | 1.346877 | 0.885354 | 90 |
| sign-08 | DARTS | DARTS128 | verify | 0.051684 | 0.051625 | 90 |
| sign-08 | DARTS | DARTS256 | end_to_end | 3.200211 | 2.345979 | 90 |
| sign-08 | DARTS | DARTS256 | keygen | 0.134887 | 0.115187 | 90 |
| sign-08 | DARTS | DARTS256 | sign | 2.971619 | 2.173874 | 90 |
| sign-08 | DARTS | DARTS256 | verify | 0.093705 | 0.093395 | 90 |
| sign-08 | DARTS | DARTS512 | end_to_end | 3.999961 | 2.389958 | 90 |
| sign-08 | DARTS | DARTS512 | keygen | 0.208207 | 0.154479 | 90 |
| sign-08 | DARTS | DARTS512 | sign | 3.652061 | 2.002938 | 90 |
| sign-08 | DARTS | DARTS512 | verify | 0.139693 | 0.140313 | 90 |
| sign-09 | DOVE | dove_classic_128 | end_to_end | 5.747762 | 5.800499 | 90 |
| sign-09 | DOVE | dove_classic_128 | keygen | 5.344611 | 5.391708 | 90 |
| sign-09 | DOVE | dove_classic_128 | sign | 0.213322 | 0.214750 | 90 |
| sign-09 | DOVE | dove_classic_128 | verify | 0.189828 | 0.191855 | 90 |
| sign-09 | DOVE | dove_classic_256 | end_to_end | 117.488320 | 117.372167 | 90 |
| sign-09 | DOVE | dove_classic_256 | keygen | 113.994561 | 113.922750 | 90 |
| sign-09 | DOVE | dove_classic_256 | sign | 2.124331 | 2.056541 | 90 |
| sign-09 | DOVE | dove_classic_256 | verify | 1.369428 | 1.368937 | 90 |
| sign-09 | DOVE | dove_classic_512 | end_to_end | 2562.398270 | 2556.538564 | 90 |
| sign-09 | DOVE | dove_classic_512 | keygen | 2524.253325 | 2518.574979 | 90 |
| sign-09 | DOVE | dove_classic_512 | sign | 22.299303 | 22.184396 | 90 |
| sign-09 | DOVE | dove_classic_512 | verify | 15.845642 | 15.788104 | 90 |
| sign-09 | DOVE | dove_pkc_skc_128 | end_to_end | 6.542915 | 6.534792 | 90 |
| sign-09 | DOVE | dove_pkc_skc_128 | keygen | 4.487051 | 4.484230 | 90 |
| sign-09 | DOVE | dove_pkc_skc_128 | sign | 1.464327 | 1.465854 | 90 |
| sign-09 | DOVE | dove_pkc_skc_128 | verify | 0.591537 | 0.588020 | 90 |
| sign-09 | DOVE | dove_pkc_skc_256 | end_to_end | 134.003808 | 133.179646 | 90 |
| sign-09 | DOVE | dove_pkc_skc_256 | keygen | 106.357989 | 106.262917 | 90 |
| sign-09 | DOVE | dove_pkc_skc_256 | sign | 22.020848 | 21.293167 | 90 |
| sign-09 | DOVE | dove_pkc_skc_256 | verify | 5.624971 | 5.608146 | 90 |
| sign-09 | DOVE | dove_pkc_skc_512 | end_to_end | 2793.357055 | 2807.343937 | 90 |
| sign-09 | DOVE | dove_pkc_skc_512 | keygen | 2417.102961 | 2428.038646 | 90 |
| sign-09 | DOVE | dove_pkc_skc_512 | sign | 314.056533 | 316.039396 | 90 |
| sign-09 | DOVE | dove_pkc_skc_512 | verify | 62.197561 | 62.680250 | 90 |
| sign-10 | Facto-DSA | Facto-DSA-128 | end_to_end | 0.598354 | 0.558063 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-128 | keygen | 0.244465 | 0.242458 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-128 | sign | 0.226296 | 0.175938 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-128 | verify | 0.127593 | 0.125812 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-256 | end_to_end | 5.143386 | 4.938979 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-256 | keygen | 2.834311 | 2.820562 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-256 | sign | 0.856235 | 0.640125 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-256 | verify | 1.452840 | 1.438521 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-512 | end_to_end | 65.966496 | 65.336270 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-512 | keygen | 42.836871 | 42.573313 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-512 | sign | 5.141379 | 4.647230 | 30 |
| sign-10 | Facto-DSA | Facto-DSA-512 | verify | 17.988246 | 17.819625 | 30 |
| sign-11 | FlexTree | Flextree-160f | end_to_end | 79.347883 | 79.059876 | 5 |
| sign-11 | FlexTree | Flextree-160f | keygen | 1.552567 | 1.554000 | 5 |
| sign-11 | FlexTree | Flextree-160f | sign | 76.072625 | 75.752417 | 5 |
| sign-11 | FlexTree | Flextree-160f | verify | 1.722692 | 1.725667 | 5 |
| sign-11 | FlexTree | Flextree-160s | end_to_end | 982.853758 | 982.385249 | 5 |
| sign-11 | FlexTree | Flextree-160s | keygen | 65.453741 | 64.872041 | 5 |
| sign-11 | FlexTree | Flextree-160s | sign | 915.056908 | 915.034625 | 5 |
| sign-11 | FlexTree | Flextree-160s | verify | 2.343108 | 2.339083 | 5 |
| sign-11 | FlexTree | Flextree-256f | end_to_end | 125.679026 | 110.603001 | 5 |
| sign-11 | FlexTree | Flextree-256f | keygen | 6.018375 | 4.937167 | 5 |
| sign-11 | FlexTree | Flextree-256f | sign | 116.730967 | 103.064917 | 5 |
| sign-11 | FlexTree | Flextree-256f | verify | 2.929684 | 2.655334 | 5 |
| sign-11 | FlexTree | Flextree-256s | end_to_end | 1043.436858 | 1037.411125 | 5 |
| sign-11 | FlexTree | Flextree-256s | keygen | 52.098908 | 51.953958 | 5 |
| sign-11 | FlexTree | Flextree-256s | sign | 987.210375 | 982.083250 | 5 |
| sign-11 | FlexTree | Flextree-256s | verify | 4.127575 | 4.128000 | 5 |
| sign-11 | FlexTree | Flextree-384f | end_to_end | 987.689783 | 984.767001 | 5 |
| sign-11 | FlexTree | Flextree-384f | keygen | 49.552734 | 49.085084 | 5 |
| sign-11 | FlexTree | Flextree-384f | sign | 928.623558 | 926.150000 | 5 |
| sign-11 | FlexTree | Flextree-384f | verify | 9.513492 | 9.515291 | 5 |
| sign-11 | FlexTree | Flextree-384s | end_to_end | 3628.160108 | 3616.614000 | 5 |
| sign-11 | FlexTree | Flextree-384s | keygen | 245.746458 | 244.421708 | 5 |
| sign-11 | FlexTree | Flextree-384s | sign | 3378.260725 | 3369.898625 | 5 |
| sign-11 | FlexTree | Flextree-384s | verify | 4.152925 | 4.147375 | 5 |
| sign-11 | FlexTree | Flextree-512f | end_to_end | 2120.425508 | 2122.326584 | 5 |
| sign-11 | FlexTree | Flextree-512f | keygen | 142.372292 | 137.630375 | 5 |
| sign-11 | FlexTree | Flextree-512f | sign | 1965.414250 | 1973.328042 | 5 |
| sign-11 | FlexTree | Flextree-512f | verify | 12.638967 | 12.394000 | 5 |
| sign-11 | FlexTree | Flextree-512s | end_to_end | 7383.922883 | 7350.018709 | 5 |
| sign-11 | FlexTree | Flextree-512s | keygen | 558.707033 | 551.503833 | 5 |
| sign-11 | FlexTree | Flextree-512s | sign | 6815.836492 | 6776.217917 | 5 |
| sign-11 | FlexTree | Flextree-512s | verify | 9.379358 | 9.332375 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160F | end_to_end | 59.717583 | 59.349000 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160F | keygen | 0.087892 | 0.083500 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160F | sign | 33.561675 | 33.360541 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160F | verify | 26.068017 | 25.888834 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160S | end_to_end | 212.191066 | 214.989457 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160S | keygen | 0.083725 | 0.083666 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160S | sign | 117.046967 | 117.632334 | 5 |
| sign-12 | Galas Signature Scheme | Galas-160S | verify | 95.060375 | 94.153083 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256F | end_to_end | 188.793108 | 180.985209 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256F | keygen | 0.153167 | 0.146417 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256F | sign | 114.065933 | 106.298250 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256F | verify | 74.574008 | 74.548917 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256S | end_to_end | 1280.481533 | 1267.944916 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256S | keygen | 0.145908 | 0.143000 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256S | sign | 653.200600 | 645.921458 | 5 |
| sign-12 | Galas Signature Scheme | Galas-256S | verify | 627.135025 | 621.876292 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384F | end_to_end | 595.087359 | 591.759126 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384F | keygen | 0.364358 | 0.347125 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384F | sign | 338.848942 | 339.822250 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384F | verify | 255.874058 | 255.926334 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384S | end_to_end | 2770.130108 | 2760.812667 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384S | keygen | 0.336600 | 0.332666 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384S | sign | 1420.118667 | 1419.958250 | 5 |
| sign-12 | Galas Signature Scheme | Galas-384S | verify | 1349.674842 | 1340.512167 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512F | end_to_end | 1119.696017 | 1111.185000 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512F | keygen | 0.586675 | 0.580458 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512F | sign | 649.795117 | 646.479583 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512F | verify | 469.314225 | 464.124959 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512S | end_to_end | 5488.355809 | 5494.037875 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512S | keygen | 1.202417 | 0.578500 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512S | sign | 2856.043567 | 2847.812917 | 5 |
| sign-12 | Galas Signature Scheme | Galas-512S | verify | 2631.109825 | 2623.919625 | 5 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128f | end_to_end | 11.809956 | 11.790500 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128f | keygen | 0.852151 | 0.733750 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128f | sign | 6.501338 | 6.473562 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128f | verify | 4.456468 | 4.458854 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128s | end_to_end | 45.583673 | 44.813042 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128s | keygen | 0.854166 | 0.734396 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128s | sign | 26.023818 | 24.932500 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall128s | verify | 18.705690 | 18.665896 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192f | end_to_end | 34.085453 | 33.342124 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192f | keygen | 2.134073 | 1.511104 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192f | sign | 19.771320 | 19.609771 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192f | verify | 12.180061 | 12.050978 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192s | end_to_end | 106.866850 | 106.441313 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192s | keygen | 2.136022 | 1.506917 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192s | sign | 56.397262 | 56.171020 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall192s | verify | 48.333565 | 48.037875 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256f | end_to_end | 80.691462 | 80.318583 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256f | keygen | 4.836246 | 4.391854 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256f | sign | 48.054108 | 47.973855 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256f | verify | 27.801108 | 27.717166 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256s | end_to_end | 182.794639 | 181.846813 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256s | keygen | 4.838617 | 4.365875 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256s | sign | 98.804477 | 98.334063 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall256s | verify | 79.151545 | 78.440125 | 90 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512f | end_to_end | 1107.072690 | 1105.756708 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512f | keygen | 5.601690 | 4.258583 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512f | sign | 670.160866 | 669.451209 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512f | verify | 431.310134 | 430.082750 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512s | end_to_end | 3987.932106 | 3997.727833 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512s | keygen | 5.572865 | 4.259791 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512s | sign | 2102.243120 | 2111.077625 | 9 |
| sign-13 | GreatWall Signature Algorithm | GreatWall512s | verify | 1880.116120 | 1882.350625 | 9 |
| sign-14 | Lynxer | Lynxer-160f | end_to_end | 102.910984 | 102.405228 | 90 |
| sign-14 | Lynxer | Lynxer-160f | keygen | 1.546443 | 1.544167 | 90 |
| sign-14 | Lynxer | Lynxer-160f | sign | 52.553996 | 52.289459 | 90 |
| sign-14 | Lynxer | Lynxer-160f | verify | 48.810546 | 48.410292 | 90 |
| sign-14 | Lynxer | Lynxer-160s | end_to_end | 774.619116 | 775.276249 | 5 |
| sign-14 | Lynxer | Lynxer-160s | keygen | 1.537008 | 1.526041 | 5 |
| sign-14 | Lynxer | Lynxer-160s | sign | 389.148125 | 389.131833 | 5 |
| sign-14 | Lynxer | Lynxer-160s | verify | 383.933983 | 384.637666 | 5 |
| sign-14 | Lynxer | Lynxer-256f | end_to_end | 258.234142 | 258.559000 | 5 |
| sign-14 | Lynxer | Lynxer-256f | keygen | 9.583800 | 9.571500 | 5 |
| sign-14 | Lynxer | Lynxer-256f | sign | 134.082375 | 133.912750 | 5 |
| sign-14 | Lynxer | Lynxer-256f | verify | 114.567967 | 114.606958 | 5 |
| sign-14 | Lynxer | Lynxer-256s | end_to_end | 2146.844858 | 2142.872000 | 5 |
| sign-14 | Lynxer | Lynxer-256s | keygen | 9.672200 | 9.609208 | 5 |
| sign-14 | Lynxer | Lynxer-256s | sign | 1082.343683 | 1080.687375 | 5 |
| sign-14 | Lynxer | Lynxer-256s | verify | 1054.828975 | 1053.371125 | 5 |
| sign-14 | Lynxer | Lynxer-384f | end_to_end | 750.065717 | 745.054000 | 5 |
| sign-14 | Lynxer | Lynxer-384f | keygen | 22.718592 | 21.842542 | 5 |
| sign-14 | Lynxer | Lynxer-384f | sign | 387.035075 | 383.569042 | 5 |
| sign-14 | Lynxer | Lynxer-384f | verify | 340.312050 | 336.203625 | 5 |
| sign-14 | Lynxer | Lynxer-384s | end_to_end | 6193.930950 | 6158.486334 | 5 |
| sign-14 | Lynxer | Lynxer-384s | keygen | 23.064217 | 22.989750 | 5 |
| sign-14 | Lynxer | Lynxer-384s | sign | 3110.721192 | 3096.637000 | 5 |
| sign-14 | Lynxer | Lynxer-384s | verify | 3060.145542 | 3055.332417 | 5 |
| sign-14 | Lynxer | Lynxer-512f | end_to_end | 393.721892 | 392.860335 | 5 |
| sign-14 | Lynxer | Lynxer-512f | keygen | 62.424308 | 62.373042 | 5 |
| sign-14 | Lynxer | Lynxer-512f | sign | 228.822967 | 227.444792 | 5 |
| sign-14 | Lynxer | Lynxer-512f | verify | 102.474617 | 102.561375 | 5 |
| sign-14 | Lynxer | Lynxer-512s | end_to_end | 950.749700 | 942.646792 | 5 |
| sign-14 | Lynxer | Lynxer-512s | keygen | 65.579417 | 63.605750 | 5 |
| sign-14 | Lynxer | Lynxer-512s | sign | 520.045350 | 499.681250 | 5 |
| sign-14 | Lynxer | Lynxer-512s | verify | 365.124933 | 360.165958 | 5 |
| sign-15 | MORNING-ATLAS | lwrdsa128 | end_to_end | 1.176644 | 1.033542 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa128 | keygen | 0.224108 | 0.229187 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa128 | sign | 0.716684 | 0.558791 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa128 | verify | 0.235851 | 0.240458 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa192 | end_to_end | 1.980114 | 1.739876 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa192 | keygen | 0.454320 | 0.446979 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa192 | sign | 1.060143 | 0.832125 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa192 | verify | 0.465652 | 0.460271 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa256 | end_to_end | 2.118939 | 1.732938 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa256 | keygen | 0.353861 | 0.348854 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa256 | sign | 1.400759 | 1.048750 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa256 | verify | 0.364319 | 0.358979 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa512 | end_to_end | 4.251257 | 3.903959 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa512 | keygen | 0.962886 | 0.954875 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa512 | sign | 2.253989 | 1.899979 | 90 |
| sign-15 | MORNING-ATLAS | lwrdsa512 | verify | 1.034383 | 1.030626 | 90 |
| sign-16 | Octarine | Octarine-128 | end_to_end | 0.240618 | 0.185063 | 90 |
| sign-16 | Octarine | Octarine-128 | keygen | 0.062145 | 0.038979 | 90 |
| sign-16 | Octarine | Octarine-128 | sign | 0.121625 | 0.101604 | 90 |
| sign-16 | Octarine | Octarine-128 | verify | 0.056847 | 0.047813 | 90 |
| sign-16 | Octarine | Octarine-256 | end_to_end | 0.897605 | 0.808145 | 90 |
| sign-16 | Octarine | Octarine-256 | keygen | 0.171687 | 0.170583 | 90 |
| sign-16 | Octarine | Octarine-256 | sign | 0.499780 | 0.362917 | 90 |
| sign-16 | Octarine | Octarine-256 | verify | 0.226138 | 0.224105 | 90 |
| sign-16 | Octarine | Octarine-512 | end_to_end | 2.394462 | 2.157291 | 90 |
| sign-16 | Octarine | Octarine-512 | keygen | 0.370634 | 0.365771 | 90 |
| sign-16 | Octarine | Octarine-512 | sign | 1.566798 | 1.327917 | 90 |
| sign-16 | Octarine | Octarine-512 | verify | 0.457030 | 0.452916 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | end_to_end | 0.382500 | 0.377896 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | keygen | 0.125190 | 0.124730 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | sign | 0.132093 | 0.127750 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | verify | 0.125218 | 0.123417 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | end_to_end | 0.587702 | 0.580979 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | keygen | 0.181827 | 0.182605 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | sign | 0.226967 | 0.204792 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | verify | 0.178908 | 0.181375 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | end_to_end | 1.041137 | 0.983688 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | keygen | 0.290710 | 0.291271 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | sign | 0.451630 | 0.366291 | 90 |
| sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | verify | 0.298796 | 0.300625 | 90 |
| sign-18 | Origami | Origami-128 | end_to_end | 5.082097 | 5.049376 | 30 |
| sign-18 | Origami | Origami-128 | keygen | 0.200303 | 0.199833 | 30 |
| sign-18 | Origami | Origami-128 | sign | 2.669488 | 2.631229 | 30 |
| sign-18 | Origami | Origami-128 | verify | 2.212307 | 2.217312 | 30 |
| sign-18 | Origami | Origami-256 | end_to_end | 761.478415 | 243.256876 | 30 |
| sign-18 | Origami | Origami-256 | keygen | 5.233644 | 5.149625 | 30 |
| sign-18 | Origami | Origami-256 | sign | 639.263853 | 119.158625 | 30 |
| sign-18 | Origami | Origami-256 | verify | 116.980918 | 115.038979 | 30 |
| sign-18 | Origami | Origami-384 | end_to_end | 855.610328 | 839.964875 | 30 |
| sign-18 | Origami | Origami-384 | keygen | 10.262857 | 10.059563 | 30 |
| sign-18 | Origami | Origami-384 | sign | 448.587954 | 432.760083 | 30 |
| sign-18 | Origami | Origami-384 | verify | 396.759517 | 396.379395 | 30 |
| sign-18 | Origami | Origami-512 | end_to_end | 2242.613182 | 1681.431479 | 30 |
| sign-18 | Origami | Origami-512 | keygen | 15.968839 | 15.678541 | 30 |
| sign-18 | Origami | Origami-512 | sign | 1458.074705 | 895.047021 | 30 |
| sign-18 | Origami | Origami-512 | verify | 768.569638 | 767.044313 | 30 |
| sign-19 | Phoenix | Phoenix-SHAKE-128f | end_to_end | 25.483794 | 25.372291 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128f | keygen | 1.270513 | 1.258146 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128f | sign | 23.569807 | 23.441895 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128f | verify | 0.643474 | 0.637146 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128s | end_to_end | 449.759601 | 441.077563 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128s | keygen | 38.754880 | 38.672792 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128s | sign | 409.462268 | 400.795958 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-128s | verify | 1.542453 | 1.533979 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192f | end_to_end | 37.547497 | 37.536104 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192f | keygen | 1.760955 | 1.753937 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192f | sign | 34.870229 | 34.863146 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192f | verify | 0.916313 | 0.912021 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192s | end_to_end | 741.682993 | 735.384209 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192s | keygen | 64.768378 | 64.713270 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192s | sign | 674.606704 | 667.776500 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-192s | verify | 2.307911 | 2.303937 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256f | end_to_end | 74.059870 | 73.787437 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256f | keygen | 3.544730 | 3.527251 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256f | sign | 68.723985 | 68.484042 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256f | verify | 1.791155 | 1.780312 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256s | end_to_end | 657.556421 | 651.974457 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256s | keygen | 45.729563 | 45.445146 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256s | sign | 607.865035 | 602.428542 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-256s | verify | 3.961823 | 3.948521 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384f | end_to_end | 259.046206 | 259.264563 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384f | keygen | 7.306452 | 7.291395 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384f | sign | 247.705367 | 247.812458 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384f | verify | 4.034387 | 4.018187 | 90 |
| sign-19 | Phoenix | Phoenix-SHAKE-384s | end_to_end | 1575.273900 | 1573.558584 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-384s | keygen | 104.925383 | 104.644959 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-384s | sign | 1460.992275 | 1457.688709 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-384s | verify | 9.356242 | 9.302292 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512f | end_to_end | 877.032050 | 872.410542 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512f | keygen | 35.850850 | 35.993625 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512f | sign | 821.905183 | 817.533750 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512f | verify | 19.276017 | 19.486041 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512s | end_to_end | 3834.878550 | 3794.847501 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512s | keygen | 373.536775 | 372.724083 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512s | sign | 3455.159508 | 3411.400834 | 5 |
| sign-19 | Phoenix | Phoenix-SHAKE-512s | verify | 6.182267 | 6.185500 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-128f | end_to_end | 29.911466 | 29.437188 | 90 |
| sign-19 | Phoenix | Phoenix-SM3-128f | keygen | 1.411491 | 1.374166 | 90 |
| sign-19 | Phoenix | Phoenix-SM3-128f | sign | 27.725709 | 27.266938 | 90 |
| sign-19 | Phoenix | Phoenix-SM3-128f | verify | 0.774265 | 0.757875 | 90 |
| sign-19 | Phoenix | Phoenix-SM3-128s | end_to_end | 578.857100 | 540.964792 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-128s | keygen | 44.218333 | 44.234458 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-128s | sign | 532.853658 | 495.597875 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-128s | verify | 1.785108 | 1.818125 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192f | end_to_end | 79.341258 | 77.054125 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192f | keygen | 3.570275 | 3.510958 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192f | sign | 73.798850 | 71.605084 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192f | verify | 1.972133 | 1.913125 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192s | end_to_end | 1613.512508 | 1603.847333 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192s | keygen | 142.140225 | 138.720167 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192s | sign | 1466.296625 | 1462.291541 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-192s | verify | 5.075658 | 4.996375 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256f | end_to_end | 151.024334 | 150.579876 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256f | keygen | 7.204775 | 7.176917 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256f | sign | 140.075750 | 139.453875 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256f | verify | 3.743809 | 3.771292 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256s | end_to_end | 1382.706350 | 1377.819708 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256s | keygen | 96.459417 | 96.134750 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256s | sign | 1277.609800 | 1273.308625 | 5 |
| sign-19 | Phoenix | Phoenix-SM3-256s | verify | 8.637133 | 8.431500 | 5 |
| sign-20 | Qing Luan | QingLuan-128 | end_to_end | 2.374077 | 2.343500 | 90 |
| sign-20 | Qing Luan | QingLuan-128 | keygen | 0.018798 | 0.018312 | 90 |
| sign-20 | Qing Luan | QingLuan-128 | sign | 1.616690 | 1.593813 | 90 |
| sign-20 | Qing Luan | QingLuan-128 | verify | 0.738589 | 0.731396 | 90 |
| sign-20 | Qing Luan | QingLuan-256 | end_to_end | 10.740334 | 10.728333 | 90 |
| sign-20 | Qing Luan | QingLuan-256 | keygen | 0.061940 | 0.061500 | 90 |
| sign-20 | Qing Luan | QingLuan-256 | sign | 7.149338 | 7.139854 | 90 |
| sign-20 | Qing Luan | QingLuan-256 | verify | 3.529055 | 3.542791 | 90 |
| sign-20 | Qing Luan | QingLuan-384 | end_to_end | 22.999188 | 22.988063 | 90 |
| sign-20 | Qing Luan | QingLuan-384 | keygen | 0.123442 | 0.122104 | 90 |
| sign-20 | Qing Luan | QingLuan-384 | sign | 15.310873 | 15.311687 | 90 |
| sign-20 | Qing Luan | QingLuan-384 | verify | 7.564873 | 7.554229 | 90 |
| sign-20 | Qing Luan | QingLuan-512 | end_to_end | 40.472206 | 40.208624 | 90 |
| sign-20 | Qing Luan | QingLuan-512 | keygen | 0.209773 | 0.202583 | 90 |
| sign-20 | Qing Luan | QingLuan-512 | sign | 26.977986 | 26.830854 | 90 |
| sign-20 | Qing Luan | QingLuan-512 | verify | 13.284447 | 13.221042 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | end_to_end | 12.278447 | 12.234250 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | keygen | 0.809119 | 0.800834 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | sign | 6.376792 | 6.346792 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | verify | 5.092537 | 5.083771 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | end_to_end | 48.660028 | 47.819021 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | keygen | 0.910823 | 0.902563 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | sign | 26.193203 | 25.291666 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | verify | 21.556001 | 21.413479 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | end_to_end | 28.641582 | 28.624438 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | keygen | 2.130417 | 2.127646 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | sign | 14.732241 | 14.702792 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | verify | 11.778924 | 11.780209 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | end_to_end | 108.795794 | 107.812750 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | keygen | 2.300072 | 2.297084 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | sign | 58.115903 | 57.003312 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | verify | 48.379819 | 48.346542 | 90 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | end_to_end | 833.482025 | 833.592375 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | keygen | 8.050075 | 8.059750 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | sign | 420.822400 | 421.108542 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | verify | 404.609550 | 404.767292 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | end_to_end | 7548.570458 | 7545.431292 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | keygen | 8.368542 | 8.340500 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | sign | 3793.505692 | 3790.464541 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | verify | 3746.696225 | 3746.381084 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | end_to_end | 192.981925 | 192.519541 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | keygen | 8.982092 | 8.993833 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | sign | 98.112975 | 98.807625 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | verify | 85.886858 | 84.718083 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | end_to_end | 912.690475 | 904.234042 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | keygen | 8.730784 | 8.721333 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | sign | 478.744942 | 460.831792 | 5 |
| sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | verify | 425.214750 | 423.872750 | 5 |
| sign-22 | Rhyme | Rhyme-SHAKE-128 | end_to_end | 19.792954 | 10.760687 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-128 | keygen | 19.468074 | 10.483854 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-128 | sign | 0.267215 | 0.148271 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-128 | verify | 0.057665 | 0.064500 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-256 | end_to_end | 82.795471 | 33.305417 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-256 | keygen | 82.104855 | 32.705729 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-256 | sign | 0.587493 | 0.455937 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-256 | verify | 0.103122 | 0.102230 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-384 | end_to_end | 363.278427 | 203.279833 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-384 | keygen | 362.163363 | 202.530750 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-384 | sign | 0.984790 | 0.875062 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-384 | verify | 0.130274 | 0.138708 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-512 | end_to_end | 346.922082 | 151.131146 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-512 | keygen | 345.494172 | 149.846125 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-512 | sign | 1.254092 | 1.142792 | 30 |
| sign-22 | Rhyme | Rhyme-SHAKE-512 | verify | 0.173818 | 0.174125 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-128 | end_to_end | 18.591972 | 11.258417 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-128 | keygen | 17.132287 | 9.767396 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-128 | sign | 1.384488 | 0.999542 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-128 | verify | 0.075197 | 0.077729 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-256 | end_to_end | 83.435663 | 41.419666 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-256 | keygen | 78.851368 | 39.092500 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-256 | sign | 4.439732 | 2.088667 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-256 | verify | 0.144563 | 0.143937 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-384 | end_to_end | 323.829048 | 104.412897 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-384 | keygen | 320.940790 | 101.684062 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-384 | sign | 2.645650 | 2.899979 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-384 | verify | 0.242608 | 0.241833 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-512 | end_to_end | 389.548133 | 185.059729 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-512 | keygen | 382.450168 | 171.644791 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-512 | sign | 6.778404 | 4.210229 | 30 |
| sign-22 | Rhyme | Rhyme-SM3-512 | verify | 0.319561 | 0.318771 | 30 |
| sign-23 | Shuttle | SHUTTLE-128 | end_to_end | 1.362265 | 1.100729 | 90 |
| sign-23 | Shuttle | SHUTTLE-128 | keygen | 0.846569 | 0.596896 | 90 |
| sign-23 | Shuttle | SHUTTLE-128 | sign | 0.400228 | 0.398521 | 90 |
| sign-23 | Shuttle | SHUTTLE-128 | verify | 0.115468 | 0.114354 | 90 |
| sign-23 | Shuttle | SHUTTLE-256 | end_to_end | 1.608298 | 1.502104 | 90 |
| sign-23 | Shuttle | SHUTTLE-256 | keygen | 0.843963 | 0.773479 | 90 |
| sign-23 | Shuttle | SHUTTLE-256 | sign | 0.606011 | 0.592792 | 90 |
| sign-23 | Shuttle | SHUTTLE-256 | verify | 0.158323 | 0.154021 | 90 |
| sign-23 | Shuttle | SHUTTLE-512 | end_to_end | 3.620156 | 3.012562 | 90 |
| sign-23 | Shuttle | SHUTTLE-512 | keygen | 2.139777 | 1.512312 | 90 |
| sign-23 | Shuttle | SHUTTLE-512 | sign | 1.202278 | 1.196271 | 90 |
| sign-23 | Shuttle | SHUTTLE-512 | verify | 0.278102 | 0.275271 | 90 |
| sign-24 | Sigurd | Sigurd-128 | end_to_end | 10.817809 | 10.741334 | 90 |
| sign-24 | Sigurd | Sigurd-128 | keygen | 3.403838 | 3.390521 | 90 |
| sign-24 | Sigurd | Sigurd-128 | sign | 5.621908 | 5.569562 | 90 |
| sign-24 | Sigurd | Sigurd-128 | verify | 1.792062 | 1.760709 | 90 |
| sign-24 | Sigurd | Sigurd-256 | end_to_end | 69.804109 | 68.900833 | 90 |
| sign-24 | Sigurd | Sigurd-256 | keygen | 15.431317 | 15.347062 | 90 |
| sign-24 | Sigurd | Sigurd-256 | sign | 43.816835 | 42.834875 | 90 |
| sign-24 | Sigurd | Sigurd-256 | verify | 10.555958 | 10.462896 | 90 |
| sign-24 | Sigurd | Sigurd-512 | end_to_end | 530.060195 | 528.800146 | 90 |
| sign-24 | Sigurd | Sigurd-512 | keygen | 71.587528 | 70.921146 | 90 |
| sign-24 | Sigurd | Sigurd-512 | sign | 373.337550 | 370.512167 | 90 |
| sign-24 | Sigurd | Sigurd-512 | verify | 85.135118 | 84.747667 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | end_to_end | 25.406255 | 25.104312 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | keygen | 5.091494 | 5.013791 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | sign | 16.944942 | 16.698125 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | verify | 3.369819 | 3.346646 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | end_to_end | 21.921552 | 21.524854 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | keygen | 2.901945 | 2.810520 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | sign | 15.994207 | 15.616188 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | verify | 3.025400 | 3.005396 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | end_to_end | 36.987377 | 36.863438 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | keygen | 7.425025 | 7.405500 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | sign | 24.629942 | 24.594146 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | verify | 4.932410 | 4.914042 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | end_to_end | 31.724057 | 31.343041 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | keygen | 3.975392 | 3.908916 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | sign | 23.431741 | 23.030438 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | verify | 4.316924 | 4.297750 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | end_to_end | 45.492394 | 44.563041 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | keygen | 8.759034 | 8.535334 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | sign | 30.168807 | 29.128478 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | verify | 6.564552 | 6.459125 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | end_to_end | 40.239384 | 39.353292 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | keygen | 4.713194 | 4.421271 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | sign | 29.540758 | 28.925791 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | verify | 5.985432 | 5.926250 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | end_to_end | 59.318880 | 58.279958 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | keygen | 12.053690 | 11.823751 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | sign | 39.169580 | 38.295458 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | verify | 8.095610 | 7.981250 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | end_to_end | 49.082351 | 48.196062 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | keygen | 6.559743 | 6.342020 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | sign | 35.360734 | 34.576709 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | verify | 7.161875 | 7.006645 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | end_to_end | 152.981526 | 152.327750 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | keygen | 29.719715 | 28.929833 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | sign | 101.145250 | 99.767437 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | verify | 22.116560 | 21.800438 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | end_to_end | 129.071952 | 127.691334 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | keygen | 16.205242 | 15.367688 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | sign | 93.317110 | 92.004812 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | verify | 19.549600 | 19.160166 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | end_to_end | 185.933286 | 185.530855 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | keygen | 37.951469 | 36.579937 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | sign | 122.685953 | 121.472000 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | verify | 25.295864 | 25.108958 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | end_to_end | 156.699700 | 156.215479 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | keygen | 20.530659 | 19.449542 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | sign | 113.594973 | 112.144020 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | verify | 22.574068 | 22.322271 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | end_to_end | 1355.367935 | 1342.941896 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | keygen | 271.806198 | 262.979271 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | sign | 894.590557 | 887.374188 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | verify | 188.971180 | 186.604437 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | end_to_end | 1139.666722 | 1129.032895 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | keygen | 145.949445 | 136.645250 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | sign | 828.238950 | 817.842854 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | verify | 165.478326 | 165.182563 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | end_to_end | 1596.821419 | 1590.492854 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | keygen | 324.162725 | 322.886188 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | sign | 1050.464481 | 1044.651229 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | verify | 222.194214 | 220.920521 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | end_to_end | 1364.672432 | 1342.733896 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | keygen | 171.080579 | 170.622417 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | sign | 992.654732 | 974.943042 | 90 |
| sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | verify | 200.937121 | 200.627396 | 90 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | end_to_end | 57.985809 | 58.220042 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | keygen | 19.780950 | 19.756000 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | sign | 33.933817 | 34.260917 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | verify | 4.271042 | 4.240417 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | end_to_end | 141.092958 | 136.154792 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | keygen | 52.328458 | 52.256125 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | sign | 77.902842 | 76.049250 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | verify | 10.861658 | 10.772708 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | end_to_end | 405.548317 | 391.511000 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | keygen | 134.491100 | 120.849750 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | sign | 244.126375 | 227.720209 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | verify | 26.930842 | 26.754750 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | end_to_end | 3024.170992 | 3059.370875 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | keygen | 1162.104842 | 1102.624834 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | sign | 1658.357267 | 1741.747959 | 5 |
| sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | verify | 203.708883 | 201.052375 | 5 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | end_to_end | 64.388108 | 63.202208 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | keygen | 21.366550 | 19.293937 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | sign | 39.453169 | 37.964020 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | verify | 3.568390 | 3.349229 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | end_to_end | 104.197012 | 101.457834 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | keygen | 29.964120 | 27.240833 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | sign | 68.201513 | 64.016563 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | verify | 6.031380 | 5.514687 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | end_to_end | 321.739008 | 325.877709 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | keygen | 97.106974 | 86.808562 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | sign | 205.195276 | 186.542229 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | verify | 19.436757 | 16.899729 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | end_to_end | 2569.993463 | 2469.316834 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | keygen | 776.958445 | 652.528166 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | sign | 1686.677454 | 1470.750188 | 90 |
| sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | verify | 106.357563 | 97.746625 | 90 |
| sign-28 | SYDO | sydo_160f | end_to_end | 89.264469 | 87.648062 | 90 |
| sign-28 | SYDO | sydo_160f | keygen | 0.185644 | 0.173708 | 90 |
| sign-28 | SYDO | sydo_160f | sign | 47.242346 | 46.602917 | 90 |
| sign-28 | SYDO | sydo_160f | verify | 41.836480 | 40.908958 | 90 |
| sign-28 | SYDO | sydo_160s | end_to_end | 246.464708 | 245.914271 | 90 |
| sign-28 | SYDO | sydo_160s | keygen | 0.154018 | 0.150000 | 90 |
| sign-28 | SYDO | sydo_160s | sign | 126.858128 | 126.367708 | 90 |
| sign-28 | SYDO | sydo_160s | verify | 119.452561 | 118.991021 | 90 |
| sign-28 | SYDO | sydo_256f | end_to_end | 183.632483 | 182.899521 | 90 |
| sign-28 | SYDO | sydo_256f | keygen | 0.262044 | 0.254375 | 90 |
| sign-28 | SYDO | sydo_256f | sign | 96.402087 | 96.218375 | 90 |
| sign-28 | SYDO | sydo_256f | verify | 86.968352 | 86.498688 | 90 |
| sign-28 | SYDO | sydo_256s | end_to_end | 476.158162 | 475.264229 | 90 |
| sign-28 | SYDO | sydo_256s | keygen | 0.259027 | 0.254625 | 90 |
| sign-28 | SYDO | sydo_256s | sign | 243.518816 | 242.484771 | 90 |
| sign-28 | SYDO | sydo_256s | verify | 232.380319 | 232.129938 | 90 |
| sign-28 | SYDO | sydo_512f | end_to_end | 486.556869 | 486.086687 | 90 |
| sign-28 | SYDO | sydo_512f | keygen | 0.078403 | 0.076980 | 90 |
| sign-28 | SYDO | sydo_512f | sign | 259.188321 | 258.779104 | 90 |
| sign-28 | SYDO | sydo_512f | verify | 227.290145 | 227.034146 | 90 |
| sign-28 | SYDO | sydo_512s | end_to_end | 828.915392 | 823.169062 | 90 |
| sign-28 | SYDO | sydo_512s | keygen | 0.078732 | 0.076000 | 90 |
| sign-28 | SYDO | sydo_512s | sign | 437.078914 | 432.218667 | 90 |
| sign-28 | SYDO | sydo_512s | verify | 391.757746 | 389.813959 | 90 |
| sign-29 | Tins | Tins128 | end_to_end | 287.699170 | 283.832146 | 90 |
| sign-29 | Tins | Tins128 | keygen | 0.103422 | 0.097709 | 90 |
| sign-29 | Tins | Tins128 | sign | 150.969339 | 147.919459 | 90 |
| sign-29 | Tins | Tins128 | verify | 136.626408 | 136.194729 | 90 |
| sign-29 | Tins | Tins256 | end_to_end | 1194.328883 | 1190.491916 | 5 |
| sign-29 | Tins | Tins256 | keygen | 0.386042 | 0.385792 | 5 |
| sign-29 | Tins | Tins256 | sign | 603.779341 | 605.926041 | 5 |
| sign-29 | Tins | Tins256 | verify | 590.163500 | 596.403125 | 5 |
| sign-29 | Tins | Tins512 | end_to_end | 5050.275933 | 5035.956208 | 5 |
| sign-29 | Tins | Tins512 | keygen | 2.265558 | 2.290541 | 5 |
| sign-29 | Tins | Tins512 | sign | 2531.485225 | 2516.803792 | 5 |
| sign-29 | Tins | Tins512 | verify | 2516.525150 | 2496.512084 | 5 |
| sign-30 | TRINE | TRINE-128-Balanced | end_to_end | 6038.362435 | 5903.194500 | 9 |
| sign-30 | TRINE | TRINE-128-Balanced | keygen | 0.910051 | 0.907250 | 9 |
| sign-30 | TRINE | TRINE-128-Balanced | sign | 3641.196319 | 3623.379083 | 9 |
| sign-30 | TRINE | TRINE-128-Balanced | verify | 2396.256065 | 2339.844917 | 9 |
| sign-30 | TRINE | TRINE-128-ShortSig | end_to_end | 2217.219398 | 2141.043625 | 9 |
| sign-30 | TRINE | TRINE-128-ShortSig | keygen | 2.367907 | 2.366042 | 9 |
| sign-30 | TRINE | TRINE-128-ShortSig | sign | 1567.624704 | 1636.551292 | 9 |
| sign-30 | TRINE | TRINE-128-ShortSig | verify | 647.226787 | 670.338667 | 9 |
| sign-30 | TRINE | TRINE-256-Balanced | end_to_end | 36768.683509 | 34958.359917 | 9 |
| sign-30 | TRINE | TRINE-256-Balanced | keygen | 3.689866 | 3.670750 | 9 |
| sign-30 | TRINE | TRINE-256-Balanced | sign | 22067.494268 | 21416.357583 | 9 |
| sign-30 | TRINE | TRINE-256-Balanced | verify | 14697.499375 | 13959.814709 | 9 |
| sign-30 | TRINE | TRINE-256-ShortSig | end_to_end | 13393.060315 | 13146.249751 | 9 |
| sign-30 | TRINE | TRINE-256-ShortSig | keygen | 11.642926 | 11.653125 | 9 |
| sign-30 | TRINE | TRINE-256-ShortSig | sign | 9460.422972 | 8994.365625 | 9 |
| sign-30 | TRINE | TRINE-256-ShortSig | verify | 3920.994417 | 4140.422709 | 9 |
| sign-30 | TRINE | TRINE-512-Balanced | end_to_end | 720164.425604 | 724384.796375 | 6 |
| sign-30 | TRINE | TRINE-512-Balanced | keygen | 41.448007 | 41.544979 | 6 |
| sign-30 | TRINE | TRINE-512-Balanced | sign | 435773.753736 | 439662.391937 | 6 |
| sign-30 | TRINE | TRINE-512-Balanced | verify | 284349.223861 | 284681.180459 | 6 |
| sign-30 | TRINE | TRINE-512-ShortSig | end_to_end | 260973.510153 | 256951.689333 | 9 |
| sign-30 | TRINE | TRINE-512-ShortSig | keygen | 122.061856 | 122.084791 | 9 |
| sign-30 | TRINE | TRINE-512-ShortSig | sign | 181306.584630 | 177760.184292 | 9 |
| sign-30 | TRINE | TRINE-512-ShortSig | verify | 79544.863667 | 79076.088792 | 9 |
| sign-31 | TSUOV | TSUOV_128 | end_to_end | 4.911134 | 4.843791 | 90 |
| sign-31 | TSUOV | TSUOV_128 | keygen | 1.413513 | 1.391792 | 90 |
| sign-31 | TSUOV | TSUOV_128 | sign | 1.933294 | 1.909687 | 90 |
| sign-31 | TSUOV | TSUOV_128 | verify | 1.564326 | 1.540292 | 90 |
| sign-31 | TSUOV | TSUOV_256 | end_to_end | 33.172207 | 32.858480 | 90 |
| sign-31 | TSUOV | TSUOV_256 | keygen | 9.466186 | 9.272875 | 90 |
| sign-31 | TSUOV | TSUOV_256 | sign | 12.941545 | 12.839647 | 90 |
| sign-31 | TSUOV | TSUOV_256 | verify | 10.764476 | 10.585333 | 90 |
| sign-31 | TSUOV | TSUOV_512 | end_to_end | 330.690929 | 328.329687 | 90 |
| sign-31 | TSUOV | TSUOV_512 | keygen | 110.595587 | 108.827313 | 90 |
| sign-31 | TSUOV | TSUOV_512 | sign | 111.762881 | 110.314812 | 90 |
| sign-31 | TSUOV | TSUOV_512 | verify | 108.332461 | 106.806500 | 90 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | end_to_end | 38.846850 | 35.868708 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | keygen | 27.279225 | 27.129958 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | sign | 11.537583 | 8.251250 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | verify | 0.030042 | 0.027625 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | end_to_end | 497.326567 | 496.140293 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | keygen | 491.901900 | 492.053209 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | sign | 4.940767 | 3.625750 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | verify | 0.483900 | 0.482667 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | end_to_end | 2171.780467 | 2124.359250 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | keygen | 2150.368166 | 2111.808666 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | sign | 20.565858 | 16.379292 | 5 |
| sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | verify | 0.846442 | 0.847708 | 5 |
| sign-34 | YuanYang.DSA | yuanyang-1024 | end_to_end | 4.817875 | 4.786209 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-1024 | keygen | 3.587710 | 3.554041 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-1024 | sign | 1.185265 | 1.157229 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-1024 | verify | 0.044900 | 0.045562 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-2048 | end_to_end | 15.926722 | 15.821709 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-2048 | keygen | 12.616896 | 12.271334 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-2048 | sign | 3.214961 | 2.487813 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-2048 | verify | 0.094865 | 0.090438 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-512 | end_to_end | 3.219018 | 2.979957 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-512 | keygen | 2.531726 | 2.356354 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-512 | sign | 0.664561 | 0.588020 | 30 |
| sign-34 | YuanYang.DSA | yuanyang-512 | verify | 0.022731 | 0.022708 | 30 |
