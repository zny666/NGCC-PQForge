# RVA23 优化完整性能表

[完整 CSV](comparison.csv) · [环境与验证说明](README.md)

当前采用实现共 1 个候选、10 个参数、40 行操作统计。耗时单位 ms；N 为该操作的实测样本数。各行后端、接口及其余统计量见 CSV。

## kem

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | decaps | 4.266928 | 4.269251 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | encaps | 4.245655 | 4.243562 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | end_to_end | 12.027806 | 12.019792 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | keygen | 3.515224 | 3.510792 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | decaps | 5.991782 | 5.940146 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | encaps | 6.100532 | 6.052874 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | end_to_end | 17.424811 | 17.270896 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | keygen | 5.332497 | 5.286062 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | decaps | 9.188909 | 9.219709 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | encaps | 8.645574 | 8.620812 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | end_to_end | 24.638769 | 24.611062 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | keygen | 6.804285 | 6.784063 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | decaps | 13.871080 | 13.940875 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | encaps | 13.620662 | 13.678083 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | end_to_end | 39.148209 | 39.408708 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | keygen | 11.656467 | 11.733063 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | decaps | 18.222573 | 18.244876 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | encaps | 17.690579 | 17.618188 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | end_to_end | 49.889304 | 49.855063 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | keygen | 13.976152 | 13.959583 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | decaps | 25.653912 | 25.834187 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | encaps | 25.510625 | 25.677063 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | end_to_end | 72.698678 | 73.201438 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | keygen | 21.534141 | 21.678730 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | decaps | 39.240393 | 39.240021 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | encaps | 38.100757 | 38.098084 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | end_to_end | 105.291295 | 105.304563 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | keygen | 27.950146 | 27.950749 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | decaps | 56.669839 | 56.623125 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | encaps | 56.440472 | 56.445334 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | end_to_end | 158.207950 | 158.207458 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | keygen | 45.097638 | 45.107520 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | decaps | 79.806238 | 79.792000 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | encaps | 78.760318 | 78.751958 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | end_to_end | 222.683788 | 222.715167 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | keygen | 64.117232 | 64.150834 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | decaps | 112.257386 | 112.880188 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | encaps | 112.369145 | 112.956541 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | end_to_end | 321.264129 | 322.982188 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | keygen | 96.637597 | 97.072500 | 90 |
