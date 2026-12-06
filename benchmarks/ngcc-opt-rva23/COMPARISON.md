# RVA23 优化完整性能表

[完整 CSV](comparison.csv) · [环境与验证说明](README.md)

当前采用实现共 14 个候选、61 个参数、256 行操作统计。耗时单位 ms；N 为该操作的实测样本数。各行后端、接口及其余统计量见 CSV。

## hash

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| hash-35 | Wish Hash Function | Wish1024 | end_to_end | 0.003274 | 0.003291 | 90 |
| hash-35 | Wish Hash Function | Wish1024 | hash | 0.003274 | 0.003291 | 90 |
| hash-35 | Wish Hash Function | Wish512 | end_to_end | 0.002480 | 0.002459 | 90 |
| hash-35 | Wish Hash Function | Wish512 | hash | 0.002480 | 0.002459 | 90 |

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
| kem-06 | BRA | BRA-128 | decaps | 5.416410 | 5.408854 | 90 |
| kem-06 | BRA | BRA-128 | encaps | 0.965258 | 0.962896 | 90 |
| kem-06 | BRA | BRA-128 | end_to_end | 6.910611 | 6.905645 | 90 |
| kem-06 | BRA | BRA-128 | keygen | 0.528943 | 0.525396 | 90 |
| kem-06 | BRA | BRA-256 | decaps | 9.183748 | 9.155603 | 90 |
| kem-06 | BRA | BRA-256 | encaps | 1.673596 | 1.670583 | 90 |
| kem-06 | BRA | BRA-256 | end_to_end | 11.774748 | 11.746604 | 90 |
| kem-06 | BRA | BRA-256 | keygen | 0.917405 | 0.913542 | 90 |
| kem-06 | BRA | BRA-512 | decaps | 17.975794 | 17.966583 | 90 |
| kem-06 | BRA | BRA-512 | encaps | 2.725558 | 2.724875 | 90 |
| kem-06 | BRA | BRA-512 | end_to_end | 22.174580 | 22.164520 | 90 |
| kem-06 | BRA | BRA-512 | keygen | 1.473228 | 1.469459 | 90 |
| kem-07 | BRQC | BRQC-128 | decaps | 4.916689 | 4.903666 | 90 |
| kem-07 | BRQC | BRQC-128 | encaps | 1.099417 | 1.096708 | 90 |
| kem-07 | BRQC | BRQC-128 | end_to_end | 6.591491 | 6.578979 | 90 |
| kem-07 | BRQC | BRQC-128 | keygen | 0.575386 | 0.571729 | 90 |
| kem-07 | BRQC | BRQC-256 | decaps | 15.433712 | 15.210354 | 90 |
| kem-07 | BRQC | BRQC-256 | encaps | 3.267557 | 3.157501 | 90 |
| kem-07 | BRQC | BRQC-256 | end_to_end | 20.646352 | 20.204730 | 90 |
| kem-07 | BRQC | BRQC-256 | keygen | 1.945082 | 1.833542 | 90 |
| kem-07 | BRQC | BRQC-512 | decaps | 43.449487 | 42.303584 | 90 |
| kem-07 | BRQC | BRQC-512 | encaps | 7.496682 | 6.919354 | 90 |
| kem-07 | BRQC | BRQC-512 | end_to_end | 55.603329 | 53.304188 | 90 |
| kem-07 | BRQC | BRQC-512 | keygen | 4.657159 | 4.075208 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | decaps | 12.419899 | 12.383584 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | encaps | 3.322472 | 3.307605 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | end_to_end | 17.635980 | 17.608021 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-128 | keygen | 1.893610 | 1.881938 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | decaps | 25.298298 | 25.263437 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | encaps | 6.587038 | 6.591895 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | end_to_end | 36.265031 | 36.236105 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-256 | keygen | 4.379694 | 4.391625 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | decaps | 107.927121 | 107.866270 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | encaps | 28.423058 | 28.407271 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | end_to_end | 156.540287 | 156.482270 | 90 |
| kem-10 | C-Multi-UR-AG | CMultiURAG-512 | keygen | 20.190107 | 20.176792 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | decaps | 0.403012 | 0.407896 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | encaps | 0.379500 | 0.383917 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | end_to_end | 1.137950 | 1.156937 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-128 | keygen | 0.355438 | 0.362104 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | decaps | 1.431870 | 1.440438 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | encaps | 1.391400 | 1.402000 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | end_to_end | 4.175598 | 4.214000 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-256 | keygen | 1.352327 | 1.359624 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | decaps | 1.187238 | 1.206500 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | encaps | 1.060212 | 1.077937 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | end_to_end | 3.191126 | 3.251042 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-384 | keygen | 0.943675 | 0.959417 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | decaps | 1.887254 | 1.906688 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | encaps | 1.720042 | 1.737729 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | end_to_end | 5.177177 | 5.247917 | 90 |
| kem-11 | COMPASS-KEM | COMPASS-KEM-512 | keygen | 1.569881 | 1.589771 | 90 |
| kem-16 | HARE | HARE-128-kr | decaps | 4.098934 | 4.097500 | 90 |
| kem-16 | HARE | HARE-128-kr | encaps | 1.925852 | 1.920896 | 90 |
| kem-16 | HARE | HARE-128-kr | end_to_end | 6.588844 | 6.584292 | 90 |
| kem-16 | HARE | HARE-128-kr | keygen | 0.564057 | 0.558791 | 90 |
| kem-16 | HARE | HARE-256-kr | decaps | 20.020956 | 20.003000 | 90 |
| kem-16 | HARE | HARE-256-kr | encaps | 6.698645 | 6.697750 | 90 |
| kem-16 | HARE | HARE-256-kr | end_to_end | 28.922200 | 28.905729 | 90 |
| kem-16 | HARE | HARE-256-kr | keygen | 2.202599 | 2.208083 | 90 |
| kem-16 | HARE | HARE-384-kr | decaps | 34.586023 | 34.566563 | 90 |
| kem-16 | HARE | HARE-384-kr | encaps | 17.110826 | 17.108521 | 90 |
| kem-16 | HARE | HARE-384-kr | end_to_end | 58.169620 | 58.163187 | 90 |
| kem-16 | HARE | HARE-384-kr | keygen | 6.472771 | 6.496208 | 90 |
| kem-16 | HARE | HARE-512-kr | decaps | 84.791735 | 84.750209 | 90 |
| kem-16 | HARE | HARE-512-kr | encaps | 35.891814 | 35.892542 | 90 |
| kem-16 | HARE | HARE-512-kr | end_to_end | 135.217259 | 135.023104 | 90 |
| kem-16 | HARE | HARE-512-kr | keygen | 14.533710 | 14.401938 | 90 |
| kem-26 | NSS-HQC | HQC-128 | decaps | 3.077205 | 3.075042 | 90 |
| kem-26 | NSS-HQC | HQC-128 | encaps | 1.743708 | 1.743646 | 90 |
| kem-26 | NSS-HQC | HQC-128 | end_to_end | 5.507630 | 5.509146 | 90 |
| kem-26 | NSS-HQC | HQC-128 | keygen | 0.686717 | 0.686688 | 90 |
| kem-26 | NSS-HQC | HQC-256 | decaps | 5.239808 | 5.239312 | 90 |
| kem-26 | NSS-HQC | HQC-256 | encaps | 3.040156 | 3.040167 | 90 |
| kem-26 | NSS-HQC | HQC-256 | end_to_end | 9.280704 | 9.285500 | 90 |
| kem-26 | NSS-HQC | HQC-256 | keygen | 1.000740 | 0.998667 | 90 |
| kem-26 | NSS-HQC | HQC-384 | decaps | 10.456990 | 10.459334 | 90 |
| kem-26 | NSS-HQC | HQC-384 | encaps | 6.293822 | 6.293374 | 90 |
| kem-26 | NSS-HQC | HQC-384 | end_to_end | 18.726550 | 18.727583 | 90 |
| kem-26 | NSS-HQC | HQC-384 | keygen | 1.975738 | 1.973292 | 90 |
| kem-26 | NSS-HQC | HQC-512 | decaps | 18.268546 | 18.260355 | 90 |
| kem-26 | NSS-HQC | HQC-512 | encaps | 11.167041 | 11.158666 | 90 |
| kem-26 | NSS-HQC | HQC-512 | end_to_end | 33.069445 | 33.066042 | 90 |
| kem-26 | NSS-HQC | HQC-512 | keygen | 3.633858 | 3.632020 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | decaps | 0.092739 | 0.091938 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | encaps | 0.067164 | 0.066417 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | end_to_end | 0.217441 | 0.215562 | 90 |
| kem-30 | PolarLAC | POLARLAC-128 | keygen | 0.057537 | 0.057250 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | decaps | 0.186448 | 0.184958 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | encaps | 0.136356 | 0.134437 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | end_to_end | 0.436112 | 0.431166 | 90 |
| kem-30 | PolarLAC | POLARLAC-256 | keygen | 0.113307 | 0.111584 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | decaps | 0.443604 | 0.433479 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | encaps | 0.334712 | 0.327021 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | end_to_end | 1.046056 | 1.029187 | 90 |
| kem-30 | PolarLAC | POLARLAC-512 | keygen | 0.267740 | 0.266270 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | decaps | 0.477826 | 0.475667 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | encaps | 0.375602 | 0.372146 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | end_to_end | 1.167078 | 1.159646 | 90 |
| kem-30 | PolarLAC | POLARLAC-512-Star | keygen | 0.313649 | 0.311188 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | decaps | 0.089928 | 0.089813 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | encaps | 0.065110 | 0.064791 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | end_to_end | 0.211387 | 0.210499 | 90 |
| kem-30 | PolarLAC | POLARLAC-Light | keygen | 0.056349 | 0.055750 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | decaps | 1.573957 | 1.579813 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | encaps | 1.544035 | 1.544375 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | end_to_end | 3.934238 | 3.944021 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | keygen | 0.816246 | 0.811583 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | decaps | 3.071952 | 3.070063 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | encaps | 3.050005 | 3.045854 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | end_to_end | 8.454540 | 8.449417 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | keygen | 2.332583 | 2.330167 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | decaps | 6.004715 | 5.954813 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | encaps | 6.097044 | 6.052751 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | end_to_end | 17.429588 | 17.286376 | 90 |
| kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | keygen | 5.327829 | 5.281146 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | decaps | 4.242318 | 4.180084 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | encaps | 3.680456 | 3.674292 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | end_to_end | 9.749504 | 9.686438 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | keygen | 1.826730 | 1.820041 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | decaps | 6.978048 | 6.960479 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | encaps | 6.488544 | 6.471375 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | end_to_end | 18.093296 | 18.037562 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | keygen | 4.626703 | 4.610771 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | decaps | 13.956023 | 13.956062 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | encaps | 13.698281 | 13.694688 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | end_to_end | 39.399408 | 39.394979 | 90 |
| kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | keygen | 11.745103 | 11.739791 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | decaps | 7.986485 | 7.983209 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | encaps | 7.509215 | 7.507250 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | end_to_end | 19.265448 | 19.259397 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | keygen | 3.769748 | 3.763833 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | decaps | 13.168460 | 13.111354 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | encaps | 12.713357 | 12.668812 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | end_to_end | 34.895490 | 34.747917 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | keygen | 9.013673 | 8.968084 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | decaps | 25.618678 | 25.799834 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | encaps | 25.568502 | 25.674916 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | end_to_end | 72.722017 | 73.208375 | 90 |
| kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | keygen | 21.534836 | 21.694646 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | decaps | 19.229376 | 19.238458 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | encaps | 18.135554 | 18.103146 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | end_to_end | 44.954614 | 44.946604 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | keygen | 7.589683 | 7.585438 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | decaps | 29.590395 | 29.618416 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | encaps | 28.602140 | 28.593645 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | end_to_end | 76.166800 | 75.956709 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | keygen | 17.974264 | 17.900792 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | decaps | 55.923128 | 55.661020 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | encaps | 55.788549 | 55.475146 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | end_to_end | 156.074203 | 155.056416 | 90 |
| kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | keygen | 44.362526 | 44.052396 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | decaps | 38.022519 | 38.005458 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | encaps | 36.848712 | 36.768062 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | end_to_end | 96.664521 | 96.683917 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | keygen | 21.793290 | 21.899124 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | decaps | 58.848782 | 58.846812 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | encaps | 57.732644 | 57.727479 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | end_to_end | 160.451967 | 160.519916 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | keygen | 43.870542 | 43.869167 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | decaps | 111.622328 | 110.988541 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | encaps | 111.640962 | 110.982104 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | end_to_end | 319.380499 | 317.400187 | 90 |
| kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | keygen | 96.117209 | 95.579459 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | decaps | 2.149231 | 2.148042 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | encaps | 1.001128 | 1.001125 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | end_to_end | 3.781905 | 3.779146 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-128 | keygen | 0.631546 | 0.629187 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | decaps | 7.267649 | 7.265271 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | encaps | 4.272759 | 4.271562 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | end_to_end | 13.777818 | 13.765896 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-256 | keygen | 2.237410 | 2.226750 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | decaps | 19.816081 | 19.805937 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | encaps | 11.203214 | 11.195979 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | end_to_end | 36.808592 | 36.794249 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-384 | keygen | 5.789297 | 5.785042 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | decaps | 40.236223 | 40.354292 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | encaps | 24.769620 | 24.858584 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | end_to_end | 78.013227 | 78.337875 | 90 |
| kem-37 | TriQ-KEM | TriQ-KEM-512 | keygen | 13.007384 | 13.102417 | 90 |

## kex

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| kex-09 | TriQ-KEX | TriQ-KEX-128 | complete_protocol | 10.591399 | 10.588833 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | derive_a | 3.995512 | 3.988750 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | derive_b | 0.828987 | 0.826250 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | end_to_end | 21.168016 | 21.163751 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | init_a | 0.409644 | 0.402625 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | init_b | 0.406810 | 0.399417 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | pass_1 | 1.234326 | 1.228813 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-128 | pass_2 | 3.701337 | 3.694604 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | complete_protocol | 39.174236 | 39.118729 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | derive_a | 12.424102 | 12.408146 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | derive_b | 2.594047 | 2.601438 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | end_to_end | 78.331711 | 78.218479 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | init_a | 1.913882 | 1.913917 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | init_b | 1.895904 | 1.892874 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | pass_1 | 5.733821 | 5.720124 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-256 | pass_2 | 14.595719 | 14.550542 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | complete_protocol | 114.594283 | 114.373937 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | derive_a | 37.796178 | 37.659104 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | derive_b | 10.112805 | 10.039250 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | end_to_end | 229.170330 | 228.730229 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | init_a | 5.233280 | 5.252645 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | init_b | 5.172141 | 5.202979 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | pass_1 | 15.783619 | 15.787562 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-384 | pass_2 | 40.478025 | 40.465834 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | complete_protocol | 227.288919 | 227.862104 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | derive_a | 69.596601 | 69.793437 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | derive_b | 16.124886 | 16.116563 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | end_to_end | 454.560065 | 455.707458 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | init_a | 11.606700 | 11.559104 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | init_b | 11.483223 | 11.490875 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | pass_1 | 34.513804 | 34.407876 | 90 |
| kex-09 | TriQ-KEX | TriQ-KEX-512 | pass_2 | 83.945933 | 84.321979 | 90 |

## sign

| 候选 | 算法 | 参数 | 操作 | 均值 ms | 中位数 ms | N |
|---|---|---|---|---:|---:|---:|
| sign-01 | Aigis-Sig+ | Aigis-sig1 | end_to_end | 1.077193 | 0.891104 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | keygen | 0.155921 | 0.156542 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | sign | 0.775388 | 0.591188 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig1 | verify | 0.145884 | 0.146625 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | end_to_end | 2.160982 | 2.076978 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | keygen | 0.449467 | 0.447145 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | sign | 1.258482 | 1.181021 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig2 | verify | 0.453033 | 0.451728 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | end_to_end | 7.254622 | 6.386584 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | keygen | 1.429816 | 1.415895 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | sign | 4.289330 | 3.363187 | 90 |
| sign-01 | Aigis-Sig+ | Aigis-sig3 | verify | 1.535476 | 1.526875 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | end_to_end | 1.492701 | 1.402521 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | keygen | 0.345721 | 0.347291 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | sign | 0.797623 | 0.695063 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-128 | verify | 0.349357 | 0.349708 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | end_to_end | 4.553596 | 4.318771 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | keygen | 1.237887 | 1.252375 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | sign | 2.086670 | 1.865646 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-256 | verify | 1.229039 | 1.243583 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | end_to_end | 4.443696 | 4.236396 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | keygen | 1.001007 | 0.982729 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | sign | 2.472479 | 2.310771 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-384 | verify | 0.970209 | 0.955396 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | end_to_end | 6.615580 | 6.258979 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | keygen | 1.573143 | 1.596479 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | sign | 3.507666 | 3.196000 | 90 |
| sign-06 | COMPASS-SIG | COMPASS-SIG-512 | verify | 1.534770 | 1.560917 | 90 |
