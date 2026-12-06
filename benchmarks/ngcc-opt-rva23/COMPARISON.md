# RVA23 优化完整性能表

[完整 CSV](comparison.csv) · [环境与验证说明](README.md)

当前采用实现共 2 个候选、18 个参数、72 行操作统计。耗时单位 ms；N 为该操作的实测样本数。各行后端、接口及其余统计量见 CSV。

## kem

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| kem-01 | Aigis-Enc+ | Aigis-enc1 | decaps | 0.108210 | 0.107230 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | encaps | 0.086551 | 0.086125 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | end_to_end | 0.260510 | 0.258793 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc1 | keygen | 0.065749 | 0.065667 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | decaps | 0.229495 | 0.228584 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | encaps | 0.178393 | 0.177125 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | end_to_end | 0.526817 | 0.525646 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc2 | keygen | 0.118929 | 0.119167 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | decaps | 0.520339 | 0.518667 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | encaps | 0.392376 | 0.388917 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | end_to_end | 1.175323 | 1.171563 | 90 |
| kem-01 | Aigis-Enc+ | Aigis-enc3 | keygen | 0.262607 | 0.261625 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | decaps | 4.266624 | 4.269896 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | encaps | 4.230265 | 4.230521 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | end_to_end | 12.011536 | 12.010397 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | keygen | 3.514647 | 3.513021 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | decaps | 3.939592 | 3.936980 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | encaps | 3.846187 | 3.843854 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | end_to_end | 11.405131 | 11.399771 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | keygen | 3.619352 | 3.616833 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | decaps | 6.004715 | 5.954813 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | encaps | 6.097044 | 6.052751 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | end_to_end | 17.429588 | 17.286376 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | keygen | 5.327829 | 5.281146 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | decaps | 9.145361 | 9.129958 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | encaps | 8.694204 | 8.709667 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | end_to_end | 24.614707 | 24.606312 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | keygen | 6.775143 | 6.772021 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | decaps | 8.420489 | 8.415625 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | encaps | 7.758147 | 7.751292 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | end_to_end | 22.589024 | 22.580147 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | keygen | 6.410387 | 6.416333 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | decaps | 13.956023 | 13.956062 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | encaps | 13.698281 | 13.694688 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | end_to_end | 39.399408 | 39.394979 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | keygen | 11.745103 | 11.739791 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | decaps | 18.108240 | 18.084938 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | encaps | 17.690244 | 17.671271 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | end_to_end | 49.781326 | 49.737396 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | keygen | 13.982842 | 13.973709 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | decaps | 14.383199 | 14.369229 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | encaps | 13.750148 | 13.765375 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | end_to_end | 39.897746 | 39.901730 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | keygen | 11.764399 | 11.766584 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | decaps | 25.618678 | 25.799834 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | encaps | 25.568502 | 25.674916 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | end_to_end | 72.722017 | 73.208375 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | keygen | 21.534836 | 21.694646 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | decaps | 39.276150 | 39.222604 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | encaps | 38.118144 | 38.133083 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | end_to_end | 105.379770 | 105.269271 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | keygen | 27.985476 | 27.950271 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | decaps | 30.425544 | 30.384250 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | encaps | 28.828354 | 28.732896 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | end_to_end | 83.530109 | 83.421562 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | keygen | 24.276212 | 24.198938 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | decaps | 55.923128 | 55.661020 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | encaps | 55.788549 | 55.475146 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | end_to_end | 156.074203 | 155.056416 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | keygen | 44.362526 | 44.052396 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | decaps | 80.313519 | 80.024917 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | encaps | 78.849056 | 78.765583 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | end_to_end | 223.617103 | 223.276270 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | keygen | 64.454527 | 64.411125 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | decaps | 61.740992 | 61.771313 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | encaps | 60.170179 | 60.102458 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | end_to_end | 172.490645 | 172.404916 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | keygen | 50.579474 | 50.501646 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | decaps | 111.622328 | 110.988541 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | encaps | 111.640962 | 110.982104 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | end_to_end | 319.380499 | 317.400187 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | keygen | 96.117209 | 95.579459 | 90 |
