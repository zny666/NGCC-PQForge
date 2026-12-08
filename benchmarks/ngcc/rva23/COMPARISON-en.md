# Reference implementation performance for all candidates

[中文](COMPARISON.md)

**Final results for all 119 candidates and 589 reference parameter entries.** 580 entries have successful samples, 5 are excluded by scope, and 4 are officially restricted.

The main table consistently uses Reference_Implementation / reference; see the [performance index](../../README-en.md).

Timing cells show **mean / median in ms**. The CSV retains mean, median, P95, standard deviation, maximum/minimum, and sample counts for all operations, in µs.

Environment: SpacemiT K3 Pico ITX (k3-board1, k3-board2)/Linux-6.18.3-generic-riscv64-with-glibc2.43, 1 worker threads, single CPU, verified before exec. Experimental parameters are marked separately; parameter names are not direct claims of security level.

[Complete CSV](comparison.csv) · [Samples and evidence](../../data/rva23/performance.json) · [Data quality](../../data/rva23/data-quality-en.md) · [Candidate names and source index](../../../vendor/CANDIDATES-en.md)

## KEM (189 entries)

| Candidate | Parameter | Backend / API | Status | N | Key generation | Encapsulation | Decapsulation | Notes |
|---|---|---|---|---|---|---|---|---|
| kem-01 Aigis-Enc+ | Aigis-enc1 | Reference_Implementation / reference | pass | 30 | 0.199154 / 0.199375 | 0.254008 / 0.250687 | 0.286567 / 0.286021 |  |
| kem-01 Aigis-Enc+ | Aigis-enc2 | Reference_Implementation / reference | pass | 30 | 0.328075 / 0.326188 | 0.450535 / 0.450041 | 0.534992 / 0.533188 |  |
| kem-01 Aigis-Enc+ | Aigis-enc3 | Reference_Implementation / reference | pass | 30 | 0.736794 / 0.735333 | 1.00501 / 1.0011 | 1.22107 / 1.21519 |  |
| kem-02 Amoeba | Amoeba128 | Reference_Implementation / reference | pass | 30 | 0.258993 / 0.262479 | 0.362268 / 0.362562 | 0.397539 / 0.399417 |  |
| kem-02 Amoeba | Amoeba192 | Reference_Implementation / reference | pass | 30 | 0.359501 / 0.363063 | 0.507163 / 0.51025 | 0.566154 / 0.568395 |  |
| kem-02 Amoeba | Amoeba256 | Reference_Implementation / reference | pass | 30 | 0.427824 / 0.428979 | 0.58728 / 0.589896 | 0.673854 / 0.675646 |  |
| kem-02 Amoeba | Amoeba384 | Reference_Implementation / reference | pass | 30 | 0.660668 / 0.661813 | 0.916317 / 0.918167 | 1.06221 / 1.06306 |  |
| kem-02 Amoeba | Amoeba512 | Reference_Implementation / reference | pass | 30 | 0.914265 / 0.917625 | 1.3192 / 1.319 | 1.57866 / 1.57535 |  |
| kem-03 BAG-Loong | BAG-Loong-128 | Reference_Implementation / reference | pass | 30 | 36.8959 / 36.8241 | 38.9128 / 38.8206 | 66.048 / 65.7871 |  |
| kem-03 BAG-Loong | BAG-Loong-256 | Reference_Implementation / reference | pass | 30 | 101.772 / 101.418 | 89.1513 / 89.1621 | 165.154 / 165.252 |  |
| kem-03 BAG-Loong | BAG-Loong-384 | Reference_Implementation / reference | pass | 21 | 224.592 / 225.819 | 182.339 / 182.153 | 340.687 / 340.789 |  |
| kem-03 BAG-Loong | BAG-Loong-512 | Reference_Implementation / reference | pass | 15 | 342.374 / 341.908 | 256.816 / 256.725 | 471.38 / 471.381 |  |
| kem-04 BAG-Piglet | bag_piglet_128 | Reference_Implementation / reference | pass | 30 | 1.28578 / 1.2851 | 3.0335 / 3.01829 | 9.34195 / 9.33085 |  |
| kem-04 BAG-Piglet | bag_piglet_256 | Reference_Implementation / reference | pass | 30 | 5.76153 / 5.72733 | 18.4444 / 18.3133 | 62.0649 / 62.0832 |  |
| kem-04 BAG-Piglet | bag_piglet_384 | Reference_Implementation / reference | pass | 30 | 14.7359 / 14.6064 | 41.0954 / 41.0045 | 139.118 / 138.627 |  |
| kem-04 BAG-Piglet | bag_piglet_512 | Reference_Implementation / reference | pass | 21 | 67.7681 / 67.7265 | 145.706 / 145.254 | 504.462 / 503.338 |  |
| kem-05 BIKE-MLThre | BIKE_128 | Reference_Implementation / reference | pass | 26 | 528.702 / 529.014 | 4.7176 / 4.7391 | 47.0492 / 47.0518 |  |
| kem-05 BIKE-MLThre | BIKE_256 | Reference_Implementation / reference | pass | 3 | 7039.75 / 7039.13 | 32.57 / 31.3713 | 214.926 / 214.982 |  |
| kem-05 BIKE-MLThre | BIKE_512 | Reference_Implementation / reference | pass | 3 | 93307.4 / 93291.2 | 247.334 / 248.925 | 1808.15 / 1807.4 |  |
| kem-06 BRA | BRA-128 | Reference_Implementation / reference | pass | 30 | 6.74512 / 6.71783 | 15.678 / 15.6468 | 208.825 / 208.807 |  |
| kem-06 BRA | BRA-256 | Reference_Implementation / reference | pass | 30 | 16.1111 / 16.1048 | 35.8477 / 35.8362 | 450.324 / 450.283 |  |
| kem-06 BRA | BRA-512 | Reference_Implementation / reference | pass | 11 | 34.252 / 34.1676 | 78.6112 / 78.6095 | 1260 / 1258.29 |  |
| kem-07 BRQC | BRQC-128 | Reference_Implementation / reference | pass | 30 | 12.119 / 12.1136 | 27.0855 / 27.0853 | 449.371 / 449.371 |  |
| kem-07 BRQC | BRQC-256 | Reference_Implementation / reference | pass | 30 | 14.4722 / 14.3893 | 30.7357 / 30.653 | 448.306 / 448.098 |  |
| kem-07 BRQC | BRQC-512 | Reference_Implementation / reference | pass | 5 | 67.6846 / 67.2632 | 145.368 / 145.16 | 2920.98 / 2918.78 |  |
| kem-08 BW-KEM | BW_KEM_C128 | Reference_Implementation / reference | pass | 30 | 0.213439 / 0.213521 | 0.251515 / 0.248 | 0.290892 / 0.286937 |  |
| kem-08 BW-KEM | BW_KEM_C256 | Reference_Implementation / reference | pass | 30 | 0.451736 / 0.447813 | 0.490561 / 0.487229 | 0.569932 / 0.56698 |  |
| kem-08 BW-KEM | BW_KEM_C512 | Reference_Implementation / reference | pass | 30 | 1.5191 / 1.51296 | 1.61106 / 1.60585 | 1.85313 / 1.84794 |  |
| kem-09 CheetahKEM | Cheetah128 | Reference_Implementation / reference | pass | 30 | 0.218071 / 0.215875 | 0.294975 / 0.292666 | 0.338261 / 0.335855 |  |
| kem-09 CheetahKEM | Cheetah256 | Reference_Implementation / reference | pass | 30 | 0.584181 / 0.580792 | 0.696697 / 0.693813 | 0.783385 / 0.782271 |  |
| kem-09 CheetahKEM | Cheetah384 | Reference_Implementation / reference | pass | 30 | 1.69565 / 1.69152 | 1.85102 / 1.84565 | 2.0276 / 2.02827 |  |
| kem-09 CheetahKEM | Cheetah512 | Reference_Implementation / reference | pass | 30 | 2.74857 / 2.74494 | 2.93378 / 2.93158 | 3.17613 / 3.17573 |  |
| kem-10 C-Multi-UR-AG | CMultiURAG-128 | Reference_Implementation / reference | pass | 23 | 45.9116 / 45.9194 | 89.7264 / 89.7197 | 543.305 / 543.301 |  |
| kem-10 C-Multi-UR-AG | CMultiURAG-256 | Reference_Implementation / reference | pass | 8 | 161.36 / 161.371 | 236.249 / 236.225 | 1612.6 / 1612.5 |  |
| kem-10 C-Multi-UR-AG | CMultiURAG-512 | Reference_Implementation / reference | pass | 5 | 290.737 / 290.67 | 423.248 / 423.874 | 2599.45 / 2599.42 |  |
| kem-11 COMPASS-KEM | COMPASS-KEM-128 | Reference_Implementation / reference | pass | 30 | 1.20783 / 1.20396 | 1.20918 / 1.2081 | 1.23172 / 1.23121 |  |
| kem-11 COMPASS-KEM | COMPASS-KEM-256 | Reference_Implementation / reference | pass | 30 | 4.61712 / 4.61844 | 4.63182 / 4.62694 | 4.6796 / 4.67331 |  |
| kem-11 COMPASS-KEM | COMPASS-KEM-384 | Reference_Implementation / reference | pass | 30 | 2.82507 / 2.82398 | 2.93812 / 2.93742 | 3.08182 / 3.07615 |  |
| kem-11 COMPASS-KEM | COMPASS-KEM-512 | Reference_Implementation / reference | pass | 30 | 4.89005 / 4.88721 | 5.0441 / 5.04325 | 5.2217 / 5.22246 |  |
| kem-12 CTL Algorithm | CTL-257-512 | Reference_Implementation / reference | pass | 30 | 13.0506 / 12.3594 | 0.0550708 / 0.053667 | 0.302068 / 0.301291 |  |
| kem-12 CTL Algorithm | CTL-3329-2048 | Reference_Implementation / reference | pass | 3 | 5499.03 / 5228.65 | 15.6847 / 15.7197 | 101.974 / 102.429 |  |
| kem-12 CTL Algorithm | CTL-769-1024 | Reference_Implementation / reference | pass | 30 | 53.2202 / 45.2754 | 0.0931071 / 0.093208 | 0.602115 / 0.601146 |  |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-128 | Reference_Implementation / reference | pass | 30 | 0.141583 / 0.140937 | 0.171762 / 0.169917 | 0.196208 / 0.192979 |  |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-256 | Reference_Implementation / reference | pass | 30 | 0.415742 / 0.415729 | 0.456897 / 0.453834 | 0.49079 / 0.4905 |  |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-512 | Reference_Implementation / reference | pass | 30 | 1.50635 / 1.50144 | 1.59669 / 1.59125 | 1.70377 / 1.70069 |  |
| kem-14 DTRU | DTRU-1024 | Reference_Implementation / reference | pass | 30 | 0.206968 / 0.20677 | 0.149279 / 0.147208 | 0.286374 / 0.285729 |  |
| kem-14 DTRU | DTRU-1024-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.213361 / 0.21225 | 0.174188 / 0.171709 | 0.312956 / 0.310875 |  |
| kem-14 DTRU | DTRU-1536 | Reference_Implementation / reference | pass | 30 | 0.281765 / 0.280521 | 0.254579 / 0.251083 | 0.478188 / 0.476396 |  |
| kem-14 DTRU | DTRU-1536-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.283999 / 0.28225 | 0.285781 / 0.282562 | 0.504 / 0.504021 |  |
| kem-14 DTRU | DTRU-2048 | Reference_Implementation / reference | pass | 30 | 0.504501 / 0.503771 | 0.357296 / 0.356125 | 0.684944 / 0.6825 |  |
| kem-14 DTRU | DTRU-2048-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.503031 / 0.500729 | 0.390897 / 0.389 | 0.702943 / 0.700458 |  |
| kem-14 DTRU | DTRU-648 | Reference_Implementation / reference | pass | 30 | 0.192239 / 0.192292 | 0.107664 / 0.105479 | 0.208151 / 0.208167 |  |
| kem-14 DTRU | DTRU-648-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.196481 / 0.196313 | 0.121396 / 0.121458 | 0.227197 / 0.225042 |  |
| kem-14 DTRU | DTRU-768 | Reference_Implementation / reference | pass | 30 | 0.170986 / 0.17048 | 0.127199 / 0.126854 | 0.237279 / 0.236437 |  |
| kem-14 DTRU | DTRU-768-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.176296 / 0.176208 | 0.144239 / 0.144396 | 0.25691 / 0.252937 |  |
| kem-14 DTRU | DTRU-Light | Reference_Implementation / reference | pass | 30 | 0.0810055 / 0.08075 | 0.0670069 / 0.0670205 | 0.133006 / 0.131 |  |
| kem-14 DTRU | DTRU-Prime | Reference_Implementation / reference | pass | 30 | 123.942 / 124 | 0.283676 / 0.283209 | 0.575896 / 0.574625 |  |
| kem-15 FLIT | FLIT128_REF | Reference_Implementation / reference | pass | 30 | 0.097518 / 0.096688 | 0.0919361 / 0.091917 | 0.124668 / 0.124355 |  |
| kem-15 FLIT | FLIT256_REF | Reference_Implementation / reference | pass | 30 | 0.278328 / 0.276771 | 0.215793 / 0.214083 | 0.322593 / 0.321271 |  |
| kem-15 FLIT | FLIT512_REF | Reference_Implementation / reference | pass | 30 | 1.24269 / 1.19037 | 0.782755 / 0.780375 | 1.12043 / 1.11602 |  |
| kem-16 HARE | HARE-128-kr | Reference_Implementation / reference | pass | 30 | 3.26574 / 3.26175 | 7.31614 / 7.31398 | 12.2416 / 12.1987 |  |
| kem-16 HARE | HARE-256-kr | Reference_Implementation / reference | pass | 30 | 15.1453 / 15.1708 | 32.6485 / 32.6027 | 58.9298 / 58.9285 |  |
| kem-16 HARE | HARE-384-kr | Reference_Implementation / reference | pass | 30 | 48.3732 / 48.3795 | 100.857 / 100.845 | 160.131 / 160.121 |  |
| kem-16 HARE | HARE-512-kr | Reference_Implementation / reference | pass | 23 | 103.704 / 103.735 | 214.204 / 214.152 | 352.829 / 352.817 |  |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | Reference_Implementation / reference | pass | 30 | 179.018 / 177.771 | 9.86918 / 9.86642 | 164.752 / 163.447 |  |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | Reference_Implementation / reference | pass | 20 | 392.106 / 387.6 | 29.267 / 29.2513 | 350.862 / 347.169 |  |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | Reference_Implementation / reference | pass | 12 | 697.968 / 692.913 | 62.7425 / 62.7348 | 594.809 / 590.57 |  |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | Reference_Implementation / reference | pass | 3 | 7009.57 / 6970.98 | 446.668 / 444.723 | 2557.24 / 2521.37 |  |
| kem-18 LoongKEM | Loong128 | Reference_Implementation / reference | pass | 30 | 5.01398 / 5.00444 | 5.14641 / 5.13015 | 5.35426 / 5.32381 |  |
| kem-18 LoongKEM | Loong256 | Reference_Implementation / reference | pass | 30 | 11.0663 / 11.0553 | 11.2962 / 11.2915 | 11.6617 / 11.6569 |  |
| kem-18 LoongKEM | Loong384 | Reference_Implementation / reference | pass | 30 | 34.9996 / 34.9816 | 35.5101 / 35.4923 | 36.2402 / 36.2189 |  |
| kem-18 LoongKEM | Loong512 | Reference_Implementation / reference | pass | 30 | 58.0339 / 57.4456 | 58.6162 / 58.6166 | 59.9027 / 59.8884 |  |
| kem-19 Lore | Lore-SHAKE-L1 | Reference_Implementation / reference | pass | 30 | 0.216101 / 0.215583 | 0.422836 / 0.417125 | 0.477199 / 0.4745 |  |
| kem-19 Lore | Lore-SHAKE-L2 | Reference_Implementation / reference | pass | 30 | 1.08847 / 1.08527 | 1.58944 / 1.58727 | 1.93359 / 1.93085 |  |
| kem-19 Lore | Lore-SHAKE-L3 | Reference_Implementation / reference | pass | 30 | 2.35282 / 2.35029 | 3.05983 / 3.06167 | 3.56022 / 3.56185 |  |
| kem-19 Lore | Lore-SHAKE-L4 | Reference_Implementation / reference | pass | 30 | 4.54538 / 4.54192 | 5.99274 / 5.98127 | 7.12623 / 7.12715 |  |
| kem-19 Lore | Lore-SM3-L1 | Reference_Implementation / reference | pass | 30 | 0.23721 / 0.236979 | 0.376846 / 0.376126 | 0.428007 / 0.422916 |  |
| kem-19 Lore | Lore-SM3-L2 | Reference_Implementation / reference | pass | 30 | 1.28361 / 1.27885 | 1.70458 / 1.70075 | 2.02594 / 2.02315 |  |
| kem-19 Lore | Lore-SM3-L3 | Reference_Implementation / reference | pass | 30 | 2.46717 / 2.46794 | 3.01698 / 3.01752 | 3.52931 / 3.52744 |  |
| kem-19 Lore | Lore-SM3-L4 | Reference_Implementation / reference | pass | 30 | 5.74897 / 5.73875 | 6.94923 / 6.94421 | 8.1114 / 8.11425 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-128 | Reference_Implementation / reference | pass | 30 | 24.7212 / 24.755 | 37.1728 / 37.1764 | 37.3994 / 37.3538 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-192 | Reference_Implementation / reference | pass | 30 | 75.2584 / 75.1467 | 81.7694 / 81.738 | 83.0807 / 82.625 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-256 | Reference_Implementation / reference | pass | 30 | 147.143 / 147.135 | 184.564 / 184.51 | 184.911 / 185.241 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-384 | Reference_Implementation / reference | pass | 9 | 344.315 / 344.26 | 672.874 / 672.656 | 672.982 / 672.632 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-512 | Reference_Implementation / reference | pass | 8 | 618.39 / 618.663 | 630.49 / 630.7 | 638.41 / 636.068 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-128 | Reference_Implementation / reference | pass | 30 | 24.4372 / 24.4715 | 36.9509 / 36.9374 | 37.0489 / 37.1064 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-192 | Reference_Implementation / reference | pass | 30 | 75.7104 / 75.7731 | 82.0785 / 81.9825 | 82.159 / 82.1529 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-256 | Reference_Implementation / reference | pass | 30 | 146.089 / 146.006 | 183.374 / 183.247 | 183.898 / 183.87 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-384 | Reference_Implementation / reference | pass | 10 | 360.95 / 360.94 | 571.092 / 571.879 | 574.089 / 573.382 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-512 | Reference_Implementation / reference | pass | 9 | 623.99 / 622.267 | 610.295 / 609.968 | 610.775 / 610.306 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-128 | Reference_Implementation / reference | pass | 30 | 0.243897 / 0.243771 | 0.373353 / 0.370584 | 0.469833 / 0.466209 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-192 | Reference_Implementation / reference | pass | 30 | 0.569357 / 0.56598 | 0.7508 / 0.749084 | 0.88716 / 0.884895 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-256 | Reference_Implementation / reference | pass | 30 | 0.959267 / 0.955396 | 1.18814 / 1.18369 | 1.36296 / 1.35763 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-384 | Reference_Implementation / reference | pass | 30 | 2.79909 / 2.79408 | 3.18818 / 3.18777 | 3.4767 / 3.47735 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-512 | Reference_Implementation / reference | pass | 30 | 4.51722 / 4.51331 | 5.01333 / 5.009 | 5.37876 / 5.37523 |  |
| kem-22 Mithril | Mithril-128 | Reference_Implementation / reference | pass | 30 | 0.322865 / 0.322833 | 0.344256 / 0.341917 | 0.390833 / 0.389541 |  |
| kem-22 Mithril | Mithril-256 | Reference_Implementation / reference | pass | 30 | 0.868937 / 0.862917 | 1.0065 / 1.00148 | 1.15586 / 1.14881 |  |
| kem-22 Mithril | Mithril-512 | Reference_Implementation / reference | pass | 30 | 2.67613 / 2.67531 | 3.18109 / 3.18119 | 3.71988 / 3.7184 |  |
| kem-23 Mito | Mito-1-128 | Reference_Implementation / reference | pass | 30 | 7.41833 / 7.41627 | 12.2249 / 12.2076 | 17.9155 / 17.927 |  |
| kem-23 Mito | Mito-1-256 | Reference_Implementation / reference | pass | 30 | 23.6954 / 23.6922 | 39.6591 / 39.6541 | 58.5571 / 58.5595 |  |
| kem-23 Mito | Mito-1-512 | Reference_Implementation / reference | pass | 21 | 144.734 / 144.671 | 242.251 / 242.24 | 348.674 / 348.659 |  |
| kem-23 Mito | Mito-1-E-128 | Reference_Implementation / reference | pass | 30 | 6.93388 / 6.94262 | 11.4099 / 11.4258 | 16.6878 / 16.6925 |  |
| kem-23 Mito | Mito-1-E-256 | Reference_Implementation / reference | pass | 30 | 24.511 / 24.5116 | 41.031 / 41.0264 | 60.1085 / 60.1062 |  |
| kem-23 Mito | Mito-1-E-512 | Reference_Implementation / reference | pass | 23 | 128.1 / 127.975 | 215.432 / 214.619 | 308.917 / 308.827 |  |
| kem-23 Mito | Mito-2-E-128 | Reference_Implementation / reference | pass | 30 | 10.2249 / 10.3095 | 14.6786 / 14.7071 | 20.0727 / 20.1508 |  |
| kem-23 Mito | Mito-2-E-256 | Reference_Implementation / reference | pass | 30 | 34.0936 / 34.0913 | 49.4863 / 49.4797 | 67.7019 / 67.6979 |  |
| kem-23 Mito | Mito-2-E-512 | Reference_Implementation / reference | pass | 18 | 196.292 / 196.293 | 284.865 / 284.716 | 383.261 / 383.153 |  |
| kem-24 MORNING-Scabbard | scabbard128 | Reference_Implementation / reference | pass | 30 | 0.80624 / 0.802667 | 0.859409 / 0.856625 | 0.891681 / 0.888416 |  |
| kem-24 MORNING-Scabbard | scabbard256 | Reference_Implementation / reference | pass | 30 | 2.35333 / 2.35135 | 2.55998 / 2.55996 | 2.71928 / 2.72065 |  |
| kem-24 MORNING-Scabbard | scabbard512 | Reference_Implementation / reference | pass | 30 | 7.10832 / 7.10296 | 7.85982 / 7.85556 | 8.42815 / 8.42333 |  |
| kem-25 NEV | NEV_1024_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.175282 / 0.174416 | 0.11554 / 0.1155 | 0.139228 / 0.136771 |  |
| kem-25 NEV | NEV_1024_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.190004 / 0.189396 | 0.153072 / 0.150855 | 0.164246 / 0.164062 |  |
| kem-25 NEV | NEV_1024_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.139421 / 0.139521 | 0.101387 / 0.100646 | 0.150775 / 0.150708 |  |
| kem-25 NEV | NEV_1024_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.138475 / 0.135813 | 0.109011 / 0.109063 | 0.137057 / 0.136625 |  |
| kem-25 NEV | NEV_2048_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.473919 / 0.472813 | 0.330561 / 0.329062 | 0.351068 / 0.349916 |  |
| kem-25 NEV | NEV_2048_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.509776 / 0.506354 | 0.393545 / 0.391062 | 0.387506 / 0.386542 |  |
| kem-25 NEV | NEV_2048_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.432897 / 0.427291 | 0.262233 / 0.257395 | 0.361552 / 0.361042 |  |
| kem-25 NEV | NEV_2048_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.425594 / 0.425229 | 0.285515 / 0.284458 | 0.314496 / 0.313854 |  |
| kem-25 NEV | NEV_512_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.0871625 / 0.087146 | 0.0636236 / 0.0636455 | 0.0701362 / 0.068729 |  |
| kem-25 NEV | NEV_512_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.11486 / 0.11425 | 0.101196 / 0.100645 | 0.103019 / 0.103021 |  |
| kem-25 NEV | NEV_512_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.0699917 / 0.0676045 | 0.0483695 / 0.048333 | 0.0711321 / 0.070667 |  |
| kem-25 NEV | NEV_512_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.0651974 / 0.0649795 | 0.0538014 / 0.053791 | 0.0686737 / 0.065167 |  |
| kem-26 NSS-HQC | HQC-128 | Reference_Implementation / reference | pass | 30 | 13.1652 / 13.1633 | 24.2949 / 24.2987 | 83.9591 / 83.9419 |  |
| kem-26 NSS-HQC | HQC-256 | Reference_Implementation / reference | pass | 30 | 36.8366 / 36.8156 | 67.8774 / 67.8662 | 175.736 / 175.752 |  |
| kem-26 NSS-HQC | HQC-384 | Reference_Implementation / reference | pass | 19 | 127.876 / 127.86 | 235.096 / 235.056 | 464.924 / 464.59 |  |
| kem-26 NSS-HQC | HQC-512 | Reference_Implementation / reference | pass | 8 | 318.328 / 318.615 | 587.12 / 586.905 | 1037.15 / 1038.48 |  |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-128 | Reference_Implementation / reference | pass | 30 | 0.103682 / 0.102458 | 0.0751042 / 0.0747705 | 0.0764153 / 0.076375 |  |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-256 | Reference_Implementation / reference | pass | 30 | 0.204126 / 0.203666 | 0.169467 / 0.168583 | 0.190078 / 0.190042 |  |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-512 | Reference_Implementation / reference | pass | 30 | 0.345665 / 0.340896 | 0.318828 / 0.316375 | 0.342545 / 0.342209 |  |
| kem-28 OAEP-NTRU | OAEP-NTRU-1296 | Reference_Implementation / reference | pass | 30 | 0.337106 / 0.336625 | 0.301475 / 0.296229 | 0.243161 / 0.242875 |  |
| kem-28 OAEP-NTRU | OAEP-NTRU-2592 | Reference_Implementation / reference | pass | 30 | 0.65911 / 0.6565 | 0.751551 / 0.749667 | 0.625393 / 0.623042 |  |
| kem-28 OAEP-NTRU | OAEP-NTRU-648 | Reference_Implementation / reference | pass | 30 | 0.118118 / 0.116084 | 0.0921528 / 0.091833 | 0.0857347 / 0.085438 |  |
| kem-29 Polar-KEM | PolarKEM-128 | Reference_Implementation / reference | pass | 30 | 0.121511 / 0.120833 | 0.378826 / 0.373875 | 0.748015 / 0.744854 |  |
| kem-29 Polar-KEM | PolarKEM-256 | Reference_Implementation / reference | pass | 30 | 0.235658 / 0.234125 | 0.469304 / 0.467979 | 0.947569 / 0.94625 |  |
| kem-29 Polar-KEM | PolarKEM-512 | Reference_Implementation / reference | pass | 30 | 0.463589 / 0.462187 | 0.928032 / 0.923417 | 1.88127 / 1.87462 |  |
| kem-30 PolarLAC | POLARLAC-128 | Reference_Implementation / reference | pass | 30 | 0.128575 / 0.126938 | 0.160464 / 0.159042 | 0.199892 / 0.196896 |  |
| kem-30 PolarLAC | POLARLAC-256 | Reference_Implementation / reference | pass | 30 | 0.235113 / 0.233125 | 0.312788 / 0.309625 | 0.392853 / 0.389104 |  |
| kem-30 PolarLAC | POLARLAC-512 | Reference_Implementation / reference | pass | 30 | 0.723217 / 0.717938 | 0.965043 / 0.948395 | 1.18139 / 1.16475 |  |
| kem-30 PolarLAC | POLARLAC-512-Star | Reference_Implementation / reference | pass | 30 | 0.786347 / 0.778792 | 1.01423 / 1.00979 | 1.22777 / 1.22294 |  |
| kem-30 PolarLAC | POLARLAC-Light | Reference_Implementation / reference | pass | 30 | 0.120675 / 0.119563 | 0.150465 / 0.149813 | 0.187557 / 0.186792 |  |
| kem-31 QIMEN-PIKE | NGCC-1 | Reference_Implementation / reference | pass | 22 | 360.911 / 354.258 | 126.348 / 126.33 | 195.061 / 195.033 |  |
| kem-31 QIMEN-PIKE | NGCC-2 | Reference_Implementation / reference | pass | 6 | 1364.28 / 1398.58 | 474.198 / 473.956 | 739.836 / 739.537 |  |
| kem-31 QIMEN-PIKE | NGCC-3 | Reference_Implementation / reference | pass | 3 | 14176.3 / 14381.3 | 5212.23 / 5212.45 | 7978.51 / 7977.98 |  |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM128 | Reference_Implementation / reference | pass | 3 | 28837.3 / 23750.1 | 11.1079 / 9.30312 | 5001.32 / 5002.02 |  |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM256 | Reference_Implementation / reference | pass | 3 | 189233 / 163221 | 17.6996 / 16.3197 | 27918.9 / 27920 |  |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM512 | Reference_Implementation / reference | pass | 3 | 1.0153e+06 / 786789 | 98.8835 / 77.5946 | 161988 / 162802 |  |
| kem-33 QUBE | qube-128 | Reference_Implementation / reference | pass | 30 | 0.476726 / 0.46675 | 0.547732 / 0.546438 | 1.33445 / 1.328 |  |
| kem-33 QUBE | qube-192 | Reference_Implementation / reference | pass | 30 | 1.13841 / 1.13435 | 1.35115 / 1.34919 | 3.86034 / 3.85263 |  |
| kem-33 QUBE | qube-256 | Reference_Implementation / reference | pass | 30 | 2.24294 / 2.24373 | 2.71417 / 2.73129 | 9.13625 / 9.13571 |  |
| kem-33 QUBE | qube-384 | Reference_Implementation / reference | pass | 30 | 5.26426 / 5.26004 | 5.96224 / 5.9605 | 15.1752 / 15.1725 |  |
| kem-33 QUBE | qube-512 | Reference_Implementation / reference | pass | 30 | 15.3997 / 15.3763 | 15.7201 / 15.7082 | 29.8385 / 29.8479 |  |
| kem-34 Rudraksh2 | lwekem128 | Reference_Implementation / reference | pass | 30 | 2.22772 / 2.22325 | 2.23457 / 2.23206 | 2.25546 / 2.25394 |  |
| kem-34 Rudraksh2 | lwekem256 | Reference_Implementation / reference | pass | 30 | 4.56766 / 4.56712 | 4.57962 / 4.576 | 4.66174 / 4.6589 |  |
| kem-34 Rudraksh2 | lwekem512 | Reference_Implementation / reference | pass | 30 | 14.2964 / 14.2713 | 14.2343 / 14.2141 | 14.372 / 14.3531 |  |
| kem-35 Scloud+ | Scloudplus-128-AES-packed10 | Reference_Implementation / reference | pass | 30 | 16.8022 / 16.8147 | 17.3018 / 17.4082 | 17.5392 / 17.5885 |  |
| kem-35 Scloud+ | Scloudplus-128-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 3.60917 / 3.60548 | 3.87718 / 3.87171 | 3.95515 / 3.95371 |  |
| kem-35 Scloud+ | Scloudplus-128-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 17.1612 / 17.1312 | 17.5998 / 17.5956 | 17.4196 / 17.4168 |  |
| kem-35 Scloud+ | Scloudplus-192-AES-packed10 | Reference_Implementation / reference | pass | 30 | 30.9167 / 30.93 | 32.1236 / 32.1794 | 32.7985 / 32.8282 |  |
| kem-35 Scloud+ | Scloudplus-192-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 6.40929 / 6.40827 | 7.50789 / 7.50765 | 8.19646 / 8.19123 |  |
| kem-35 Scloud+ | Scloudplus-192-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 32.9503 / 32.9301 | 34.0537 / 34.0313 | 34.5276 / 34.5316 |  |
| kem-35 Scloud+ | Scloudplus-256-AES-packed10 | Reference_Implementation / reference | pass | 30 | 62.2016 / 62.216 | 63.959 / 63.9385 | 64.6252 / 64.6424 |  |
| kem-35 Scloud+ | Scloudplus-256-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 11.8534 / 11.852 | 13.7447 / 13.7376 | 14.3125 / 14.3103 |  |
| kem-35 Scloud+ | Scloudplus-256-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 66.661 / 66.6586 | 68.6688 / 68.685 | 69.0473 / 69.0661 |  |
| kem-35 Scloud+ | Scloudplus-384-AES-packed10 | Reference_Implementation / reference | pass | 30 | 123.705 / 123.128 | 127.644 / 127.668 | 129.33 / 129.352 |  |
| kem-35 Scloud+ | Scloudplus-384-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 24.1784 / 24.1813 | 28.4906 / 28.503 | 30.3106 / 30.3188 |  |
| kem-35 Scloud+ | Scloudplus-384-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 130.567 / 130.478 | 136.528 / 136.498 | 136.901 / 136.766 |  |
| kem-35 Scloud+ | Scloudplus-512-AES-packed10 | Reference_Implementation / reference | pass | 19 | 260.222 / 260.323 | 268.143 / 268.213 | 271.117 / 271.159 |  |
| kem-35 Scloud+ | Scloudplus-512-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 50.3562 / 50.3433 | 60.0426 / 60.046 | 61.8474 / 61.8504 |  |
| kem-35 Scloud+ | Scloudplus-512-SM3-packed10 | Reference_Implementation / reference | pass | 18 | 275.733 / 274.726 | 286.727 / 286.644 | 285.908 / 285.673 |  |
| kem-36 TRIKE | TRIKE-2 | Reference_Implementation / reference | pass | 30 | 55.2981 / 55.218 | 5.62033 / 5.60767 | 106.093 / 106.076 |  |
| kem-36 TRIKE | TRIKE-5 | Reference_Implementation / reference | pass | 19 | 435.86 / 435.739 | 40.7674 / 40.7531 | 316.358 / 316.323 |  |
| kem-36 TRIKE | TRIKE-7 | Reference_Implementation / reference | pass | 10 | 444.181 / 444.142 | 41.0185 / 41.0161 | 1123.23 / 1122.52 |  |
| kem-36 TRIKE | TRIKE-9 | Reference_Implementation / reference | pass | 4 | 1365.07 / 1364.55 | 122.085 / 122.044 | 2681.59 / 2681.9 |  |
| kem-37 TriQ-KEM | TriQ-KEM-128 | Reference_Implementation / reference | pass | 30 | 2.60013 / 2.60077 | 4.92509 / 4.93925 | 8.02873 / 8.04492 |  |
| kem-37 TriQ-KEM | TriQ-KEM-256 | Reference_Implementation / reference | pass | 30 | 13.3361 / 13.3226 | 26.4095 / 26.4107 | 40.4639 / 40.449 |  |
| kem-37 TriQ-KEM | TriQ-KEM-384 | Reference_Implementation / reference | pass | 30 | 37.6953 / 37.7496 | 75.0071 / 75.0136 | 115.588 / 115.611 |  |
| kem-37 TriQ-KEM | TriQ-KEM-512 | Reference_Implementation / reference | pass | 30 | 80.242 / 80.742 | 168.338 / 168.422 | 259.262 / 256.733 |  |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-128 | Reference_Implementation / reference | pass | 7 | 799.03 / 795.937 | 0.506922 / 0.507541 | 1637 / 1634.12 |  |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-256 | Reference_Implementation / reference | pass | 3 | 7344.04 / 5753.98 | 1.3615 / 1.36571 | 10144.5 / 9960.7 |  |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-512 | Reference_Implementation / reference | pass | 3 | 49472.1 / 49462.3 | 13.8324 / 13.8628 | 78218.2 / 78298.1 |  |
| kem-39 Weaver | WeaverKEM-128 | Reference_Implementation / reference | pass | 30 | 0.408374 / 0.404916 | 0.451122 / 0.448979 | 0.471082 / 0.46925 |  |
| kem-39 Weaver | WeaverKEM-256 | Reference_Implementation / reference | pass | 30 | 0.5304 / 0.527 | 0.604965 / 0.604895 | 0.647007 / 0.645521 |  |
| kem-39 Weaver | WeaverKEM-512 | Reference_Implementation / reference | pass | 30 | 1.77482 / 1.76719 | 2.06573 / 2.06415 | 2.1994 / 2.19671 |  |
| kem-40 YuanYang.KEM | yuanyang-1024 | Reference_Implementation / reference | pass | 30 | 1.2603 / 1.22135 | 0.420975 / 0.419959 | 0.769497 / 0.766375 |  |
| kem-40 YuanYang.KEM | yuanyang-2048 | Reference_Implementation / reference | pass | 30 | 2.34522 / 2.25179 | 0.880668 / 0.877563 | 1.63666 / 1.63242 |  |
| kem-40 YuanYang.KEM | yuanyang-512 | Reference_Implementation / reference | pass | 30 | 0.551968 / 0.537208 | 0.248974 / 0.248395 | 0.404114 / 0.402791 |  |
| kem-41 ZEN | ZEN_128 | Reference_Implementation / reference | pass | 30 | 0.106179 / 0.101938 | 0.100382 / 0.100042 | 0.123839 / 0.123833 |  |
| kem-41 ZEN | ZEN_256 | Reference_Implementation / reference | pass | 30 | 0.232533 / 0.230146 | 0.130547 / 0.130354 | 0.191243 / 0.191062 |  |
| kem-41 ZEN | ZEN_512 | Reference_Implementation / reference | pass | 30 | 0.630211 / 0.621396 | 0.382407 / 0.381478 | 0.567964 / 0.565312 |  |

## Signatures (202 entries)

| Candidate | Parameter | Backend / API | Status | N | Key generation | Signing | Verification | Notes |
|---|---|---|---|---|---|---|---|---|
| sign-01 Aigis-Sig+ | Aigis-sig1 | Reference_Implementation / reference | pass | 30 | 0.440251 / 0.437729 | 1.98459 / 1.5489 | 0.395556 / 0.394688 |  |
| sign-01 Aigis-Sig+ | Aigis-sig2 | Reference_Implementation / reference | pass | 30 | 1.40285 / 1.39781 | 3.35993 / 3.163 | 1.34327 / 1.34031 |  |
| sign-01 Aigis-Sig+ | Aigis-sig3 | Reference_Implementation / reference | pass | 30 | 4.6903 / 4.68802 | 12.8529 / 10.094 | 4.65593 / 4.64869 |  |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-128 | Reference_Implementation / reference | pass | 30 | 0.309621 / 0.240417 | 0.875117 / 0.609833 | 0.197815 / 0.195542 |  |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-256 | Reference_Implementation / reference | pass | 30 | 0.642133 / 0.515542 | 2.02965 / 2.26102 | 0.432685 / 0.429771 |  |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-512 | Reference_Implementation / reference | pass | 30 | 1.52432 / 1.3824 | 3.44015 / 2.69831 | 0.844472 / 0.843812 |  |
| sign-03 CEDRUS+C | CEDRUSC-160f | Reference_Implementation / reference | pass | 30 | 10.5214 / 10.5106 | 371.594 / 370.688 | 11.2392 / 11.2348 |  |
| sign-03 CEDRUS+C | CEDRUSC-160s | Reference_Implementation / reference | pass | 3 | 419.158 / 418.934 | 6007.89 / 5983.7 | 15.0826 / 15.0753 |  |
| sign-03 CEDRUS+C | CEDRUSC-256f | Reference_Implementation / reference | pass | 16 | 33.8763 / 33.8779 | 913.982 / 913.045 | 15.5389 / 15.5362 |  |
| sign-03 CEDRUS+C | CEDRUSC-256s | Reference_Implementation / reference | pass | 3 | 705.736 / 705.624 | 9338.03 / 9343.97 | 25.6592 / 25.6689 |  |
| sign-03 CEDRUS+C | CEDRUSC-384f | Reference_Implementation / reference | pass | 3 | 481.095 / 481.105 | 8993.16 / 8977.5 | 92.2911 / 92.3009 |  |
| sign-03 CEDRUS+C | CEDRUSC-384s | Reference_Implementation / reference | pass | 3 | 2411.59 / 2411.57 | 33744.4 / 33577.7 | 39.4215 / 39.4773 |  |
| sign-03 CEDRUS+C | CEDRUSC-512f | Reference_Implementation / reference | pass | 3 | 1273.38 / 1272.75 | 17901.2 / 17914.2 | 113.515 / 113.565 |  |
| sign-03 CEDRUS+C | CEDRUSC-512s | Reference_Implementation / reference | pass | 3 | 5078.42 / 5077.12 | 62728.8 / 63530.4 | 83.655 / 83.6655 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-160f | Reference_Implementation / reference | pass | 30 | 11.7771 / 11.7865 | 417.254 / 416.745 | 13.0375 / 13.0398 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-160s | Reference_Implementation / reference | pass | 3 | 382.516 / 382.592 | 5683.63 / 5684.52 | 14.0765 / 14.0672 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-256f | Reference_Implementation / reference | pass | 14 | 38.8867 / 38.9075 | 1001.8 / 1001.67 | 17.9654 / 17.9687 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-256s | Reference_Implementation / reference | pass | 3 | 579.869 / 579.572 | 8811.81 / 8813.18 | 21.4829 / 21.4885 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-384f | Reference_Implementation / reference | pass | 3 | 473.277 / 472.917 | 9230.08 / 9224.59 | 92.2218 / 92.2345 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-384s | Reference_Implementation / reference | pass | 3 | 3002.81 / 3002.48 | 32471.2 / 32476.8 | 50.4227 / 50.4203 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-512f | Reference_Implementation / reference | pass | 3 | 1181.21 / 1181.48 | 15515.9 / 15510.2 | 107.891 / 107.808 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-512s | Reference_Implementation / reference | pass | 3 | 5646.82 / 5640.32 | 65001.7 / 64997.5 | 94.8507 / 94.396 |  |
| sign-05 Chinith | sm4th_d3_128f_loose | Reference_Implementation / reference | pass | 3 | 0.0729303 / 0.070833 | 2369.04 / 2368.95 | 2309.25 / 2309.64 |  |
| sign-05 Chinith | sm4th_d3_128f_tight | Reference_Implementation / reference | pass | 7 | 0.0731906 / 0.07225 | 1090.12 / 1090.18 | 600.149 / 600.104 |  |
| sign-05 Chinith | sm4th_d3_128s_loose | Reference_Implementation / reference | pass | 3 | 0.0744307 / 0.072458 | 16879 / 16885.7 | 16792.2 / 16792.9 |  |
| sign-05 Chinith | sm4th_d3_128s_tight | Reference_Implementation / reference | pass | 6 | 0.0733612 / 0.072375 | 1214.3 / 1212.44 | 716.154 / 716.208 |  |
| sign-05 Chinith | sm4th_em_d2_128f_loose | Reference_Implementation / reference | pass | 4 | 0.0731355 / 0.0715 | 1633.55 / 1633.1 | 1615.96 / 1615.96 |  |
| sign-05 Chinith | sm4th_em_d2_128f_tight | Reference_Implementation / reference | pass | 30 | 0.0721 / 0.0700415 | 51.5826 / 51.3673 | 47.4877 / 47.5093 |  |
| sign-05 Chinith | sm4th_em_d2_128s_loose | Reference_Implementation / reference | pass | 3 | 0.074125 / 0.072167 | 11957.5 / 11956.7 | 11944.4 / 11938.6 |  |
| sign-05 Chinith | sm4th_em_d2_128s_tight | Reference_Implementation / reference | pass | 30 | 0.0729499 / 0.0716875 | 161.662 / 158.62 | 150.283 / 149.702 |  |
| sign-05 Chinith | ublockith_d3_256f | Reference_Implementation / reference | pass | 30 | 0.0233027 / 0.0210835 | 156.206 / 155.284 | 174.221 / 174.093 |  |
| sign-05 Chinith | ublockith_d3_256s | Reference_Implementation / reference | pass | 10 | 0.0215835 / 0.020625 | 540.834 / 540.975 | 561.991 / 561.451 |  |
| sign-05 Chinith | ublockith_em_d3_256f | Reference_Implementation / reference | pass | 30 | 0.019714 / 0.018646 | 118.606 / 118.549 | 132.759 / 132.742 |  |
| sign-05 Chinith | ublockith_em_d3_256s | Reference_Implementation / reference | pass | 12 | 0.0215903 / 0.0198125 | 449.329 / 446.704 | 452.035 / 452.071 |  |
| sign-05 Chinith | vistrutith_d3_512f | Reference_Implementation / reference | pass | 3 | 0.082111 / 0.079708 | 24942.5 / 24941.1 | 23940.4 / 23934.4 |  |
| sign-05 Chinith | vistrutith_d3_512s | Reference_Implementation / reference | pass | 3 | 0.083319 / 0.079958 | 195208 / 195211 | 194519 / 194522 |  |
| sign-06 COMPASS-SIG | COMPASS-SIG-128 | Reference_Implementation / reference | pass | 30 | 1.05813 / 1.05217 | 2.07351 / 1.78919 | 1.03834 / 1.03233 |  |
| sign-06 COMPASS-SIG | COMPASS-SIG-256 | Reference_Implementation / reference | pass | 30 | 3.84568 / 3.84394 | 5.61384 / 5.13002 | 3.79497 / 3.7956 |  |
| sign-06 COMPASS-SIG | COMPASS-SIG-384 | Reference_Implementation / reference | pass | 30 | 2.84835 / 2.8445 | 5.31161 / 5.09533 | 2.6295 / 2.62892 |  |
| sign-06 COMPASS-SIG | COMPASS-SIG-512 | Reference_Implementation / reference | pass | 30 | 4.51578 / 4.51225 | 7.59849 / 6.99942 | 4.21183 / 4.21075 |  |
| sign-07 CS | CS-128 | Reference_Implementation / reference | pass | 30 | 0.402835 / 0.401666 | 3.33495 / 1.96594 | 0.436285 / 0.435896 |  |
| sign-07 CS | CS-256 | Reference_Implementation / reference | pass | 30 | 0.665313 / 0.663312 | 8.81846 / 5.66204 | 0.819522 / 0.819063 |  |
| sign-07 CS | CS-512 | Reference_Implementation / reference | pass | 30 | 2.12895 / 2.12944 | 42.4009 / 34.204 | 2.58284 / 2.58113 |  |
| sign-08 DARTS | DARTS128 | Reference_Implementation / reference | pass | 30 | 0.755868 / 0.628 | 21.0612 / 13.7844 | 0.329101 / 0.328459 |  |
| sign-08 DARTS | DARTS256 | Reference_Implementation / reference | pass | 30 | 1.31719 / 1.16798 | 50.059 / 36.5919 | 0.767738 / 0.761083 |  |
| sign-08 DARTS | DARTS512 | Reference_Implementation / reference | pass | 30 | 1.99542 / 1.58112 | 60.8749 / 32.9186 | 1.33982 / 1.338 |  |
| sign-09 DOVE | dove_classic_128 | Reference_Implementation / reference | pass | 30 | 107.502 / 107.485 | 2.67034 / 2.66944 | 0.993069 / 0.99048 |  |
| sign-09 DOVE | dove_classic_256 | Reference_Implementation / reference | pass | 7 | 2254.1 / 2253.7 | 27.2199 / 27.2071 | 6.11035 / 6.10742 |  |
| sign-09 DOVE | dove_classic_512 | Reference_Implementation / reference | pass | 3 | 53237.9 / 53230.2 | 285.327 / 285.338 | 53.8841 / 53.8771 |  |
| sign-09 DOVE | dove_pkc_skc_128 | Reference_Implementation / reference | pass | 30 | 99.1512 / 98.7005 | 26.2215 / 25.9961 | 5.83928 / 5.83244 |  |
| sign-09 DOVE | dove_pkc_skc_256 | Reference_Implementation / reference | pass | 6 | 2153.18 / 2153.03 | 392.57 / 392.576 | 60.0176 / 60.0119 |  |
| sign-09 DOVE | dove_pkc_skc_512 | Reference_Implementation / reference | pass | 3 | 51936.4 / 51936.4 | 6212.78 / 6212.95 | 653.264 / 653.588 |  |
| sign-10 Facto-DSA | Facto-DSA-128 | Reference_Implementation / reference | pass | 30 | 10.6015 / 10.5998 | 2.83308 / 2.01777 | 0.80791 / 0.806187 |  |
| sign-10 Facto-DSA | Facto-DSA-256 | Reference_Implementation / reference | pass | 30 | 156.962 / 156.767 | 9.89027 / 7.67235 | 8.92419 / 8.92248 |  |
| sign-10 Facto-DSA | Facto-DSA-512 | Reference_Implementation / reference | pass | 5 | 3120.56 / 3118.95 | 95.8096 / 71.2017 | 112.112 / 112.07 |  |
| sign-11 FlexTree | Flextree-160f | Reference_Implementation / reference | pass | 30 | 10.6968 / 10.6938 | 417.777 / 407.087 | 11.3905 / 11.3931 |  |
| sign-11 FlexTree | Flextree-160s | Reference_Implementation / reference | pass | 3 | 436.555 / 436.516 | 6063.34 / 6066.72 | 15.7481 / 15.7442 |  |
| sign-11 FlexTree | Flextree-256f | Reference_Implementation / reference | pass | 20 | 34.2452 / 34.2348 | 710.206 / 709.775 | 18.6638 / 18.6515 |  |
| sign-11 FlexTree | Flextree-256s | Reference_Implementation / reference | pass | 3 | 357.365 / 357.186 | 6770.76 / 6750.78 | 28.8672 / 28.8985 |  |
| sign-11 FlexTree | Flextree-384f | Reference_Implementation / reference | pass | 3 | 479.687 / 479.685 | 9106.23 / 9117.52 | 92.4351 / 92.2716 |  |
| sign-11 FlexTree | Flextree-384s | Reference_Implementation / reference | pass | 3 | 2410.71 / 2410.69 | 32785.1 / 32760.7 | 39.8657 / 39.8473 |  |
| sign-11 FlexTree | Flextree-512f | Reference_Implementation / reference | pass | 3 | 1289.6 / 1289.19 | 18116.7 / 18139.5 | 115.967 / 115.96 |  |
| sign-11 FlexTree | Flextree-512s | Reference_Implementation / reference | pass | 3 | 5190.93 / 5193.39 | 62761.5 / 62466.9 | 86.5672 / 86.4023 |  |
| sign-12 Galas Signature Scheme | Galas-160F | Reference_Implementation / reference | pass | 7 | 9.87898 / 9.85742 | 980.266 / 978.395 | 581.493 / 581.418 |  |
| sign-12 Galas Signature Scheme | Galas-160S | Reference_Implementation / reference | pass | 5 | 9.87525 / 9.85129 | 1429.27 / 1409.03 | 959.14 / 959.1 |  |
| sign-12 Galas Signature Scheme | Galas-256F | Reference_Implementation / reference | pass | 3 | 25.5129 / 25.5272 | 4100.32 / 4117.69 | 2317.16 / 2317.08 |  |
| sign-12 Galas Signature Scheme | Galas-256S | Reference_Implementation / reference | pass | 3 | 25.5076 / 25.4809 | 7141.39 / 7126.49 | 5444.07 / 5443.74 |  |
| sign-12 Galas Signature Scheme | Galas-384F | Reference_Implementation / reference | pass | 3 | 60.6254 / 60.6293 | 14705.5 / 14706.1 | 8504.04 / 8503.3 |  |
| sign-12 Galas Signature Scheme | Galas-384S | Reference_Implementation / reference | pass | 3 | 60.7822 / 60.8143 | 21262.7 / 21269.9 | 15002.3 / 15000.2 |  |
| sign-12 Galas Signature Scheme | Galas-512F | Reference_Implementation / reference | pass | 3 | 113.94 / 113.902 | 37804.4 / 37813 | 21313.2 / 21316.1 |  |
| sign-12 Galas Signature Scheme | Galas-512S | Reference_Implementation / reference | pass | 3 | 113.989 / 113.911 | 50533.8 / 50527.5 | 33891.1 / 33898 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall128f | Reference_Implementation / reference | pass | 30 | 2.25163 / 1.96687 | 122.936 / 122.859 | 106.325 / 106.173 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall128s | Reference_Implementation / reference | pass | 8 | 1.88403 / 1.93456 | 726.298 / 718.953 | 686.122 / 686.115 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall192f | Reference_Implementation / reference | pass | 15 | 4.6401 / 4.41946 | 393.316 / 393.298 | 329.345 / 329.248 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall192s | Reference_Implementation / reference | pass | 3 | 9.54839 / 8.851 | 2699.82 / 2700.62 | 2627.23 / 2628.1 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall256f | Reference_Implementation / reference | pass | 7 | 7.58713 / 8.41163 | 881.973 / 882.028 | 720.314 / 720.16 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall256s | Reference_Implementation / reference | pass | 3 | 7.50196 / 8.50125 | 5099.79 / 5096.92 | 4941.65 / 4940.23 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall512f | Reference_Implementation / reference | pass | 3 | 19.6383 / 14.8531 | 4982.19 / 4982.36 | 3113.5 / 3112.14 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall512s | Reference_Implementation / reference | pass | 3 | 19.593 / 14.7776 | 14295.5 / 14293.3 | 12392.7 / 12390.9 |  |
| sign-14 Lynxer | Lynxer-160f | Reference_Implementation / reference | pass | 14 | 19.1778 / 19.1839 | 402.377 / 402.181 | 359.458 / 359.475 |  |
| sign-14 Lynxer | Lynxer-160s | Reference_Implementation / reference | pass | 3 | 19.1506 / 19.1636 | 2993.08 / 2995.79 | 2939.2 / 2938.95 |  |
| sign-14 Lynxer | Lynxer-256f | Reference_Implementation / reference | pass | 5 | 125.602 / 125.593 | 1183.45 / 1182.57 | 920.767 / 920.775 |  |
| sign-14 Lynxer | Lynxer-256s | Reference_Implementation / reference | pass | 3 | 126.175 / 126.121 | 8491.45 / 8469.05 | 8206.26 / 8210.3 |  |
| sign-14 Lynxer | Lynxer-384f | Reference_Implementation / reference | pass | 3 | 536.643 / 536.611 | 4102.56 / 4100.92 | 3006.38 / 3000.91 |  |
| sign-14 Lynxer | Lynxer-384s | Reference_Implementation / reference | pass | 3 | 536.588 / 536.602 | 25435.1 / 25356.1 | 24146.3 / 24141.5 |  |
| sign-14 Lynxer | Lynxer-512f | Reference_Implementation / reference | pass | 3 | 1553.35 / 1553.5 | 4897.96 / 4898.54 | 1785.77 / 1785.39 |  |
| sign-14 Lynxer | Lynxer-512s | Reference_Implementation / reference | pass | 3 | 1552 / 1551.91 | 6940.4 / 6789.23 | 3577.78 / 3577.86 |  |
| sign-15 MORNING-ATLAS | lwrdsa128 | Reference_Implementation / reference | pass | 30 | 2.04426 / 2.04217 | 5.86046 / 4.54769 | 2.12141 / 2.1185 |  |
| sign-15 MORNING-ATLAS | lwrdsa192 | Reference_Implementation / reference | pass | 30 | 4.8624 / 4.8614 | 10.627 / 8.55283 | 5.05796 / 5.05981 |  |
| sign-15 MORNING-ATLAS | lwrdsa256 | Reference_Implementation / reference | pass | 30 | 3.28777 / 3.28373 | 10.0748 / 7.97654 | 3.48879 / 3.48729 |  |
| sign-15 MORNING-ATLAS | lwrdsa512 | Reference_Implementation / reference | pass | 30 | 9.5076 / 9.49283 | 21.9266 / 18.3597 | 10.105 / 10.091 |  |
| sign-16 Octarine | Octarine-128 | Reference_Implementation / reference | pass | 30 | 0.576682 / 0.570438 | 1.51579 / 0.985542 | 0.6534 / 0.647958 |  |
| sign-16 Octarine | Octarine-256 | Reference_Implementation / reference | pass | 30 | 1.1006 / 1.09431 | 3.01041 / 1.94535 | 1.27526 / 1.26965 |  |
| sign-16 Octarine | Octarine-512 | Reference_Implementation / reference | pass | 30 | 2.84352 / 2.84167 | 12.444 / 10.4585 | 3.23162 / 3.23033 |  |
| sign-17 OPS Digital Signature Algorithm | OPSsig-128 | Reference_Implementation / reference | pass | 30 | 1.68591 / 1.69165 | 2.21186 / 1.8654 | 1.59313 / 1.59021 |  |
| sign-17 OPS Digital Signature Algorithm | OPSsig-256 | Reference_Implementation / reference | pass | 30 | 2.86191 / 2.87244 | 3.59517 / 3.08119 | 2.69993 / 2.69827 |  |
| sign-17 OPS Digital Signature Algorithm | OPSsig-512 | Reference_Implementation / reference | pass | 30 | 5.68504 / 5.67894 | 8.29598 / 6.44131 | 5.49673 / 5.4834 |  |
| sign-18 Origami | Origami-128 | Reference_Implementation / reference | pass | 30 | 1.97949 / 1.97487 | 23.0707 / 21.393 | 19.6848 / 19.6975 |  |
| sign-18 Origami | Origami-256 | Reference_Implementation / reference | pass | 3 | 64.287 / 64.2829 | 16578.7 / 24077.4 | 988.716 / 988.727 |  |
| sign-18 Origami | Origami-384 | Reference_Implementation / reference | pass | 3 | 218.578 / 218.568 | 5260.26 / 5202.12 | 4677.26 / 4672.73 |  |
| sign-18 Origami | Origami-512 | Reference_Implementation / reference | pass | 3 | 363.919 / 363.839 | 9667.76 / 9351.25 | 8765.3 / 8765.61 |  |
| sign-19 Phoenix | Phoenix-SHAKE-128f | Reference_Implementation / reference | pass | 30 | 5.27303 / 5.26962 | 101.408 / 100.771 | 2.67997 / 2.67738 |  |
| sign-19 Phoenix | Phoenix-SHAKE-128s | Reference_Implementation / reference | pass | 8 | 163.98 / 163.911 | 1704.29 / 1688.15 | 6.532 / 6.52942 |  |
| sign-19 Phoenix | Phoenix-SHAKE-192f | Reference_Implementation / reference | pass | 30 | 7.84853 / 7.84742 | 157.603 / 157.429 | 4.04496 / 4.04442 |  |
| sign-19 Phoenix | Phoenix-SHAKE-192s | Reference_Implementation / reference | pass | 5 | 285.174 / 284.779 | 2994.55 / 2971.01 | 10.2048 / 10.1952 |  |
| sign-19 Phoenix | Phoenix-SHAKE-256f | Reference_Implementation / reference | pass | 30 | 15.8547 / 15.8428 | 315.078 / 314.75 | 8.04042 / 8.04387 |  |
| sign-19 Phoenix | Phoenix-SHAKE-256s | Reference_Implementation / reference | pass | 5 | 205.763 / 205.817 | 2791.01 / 2783.92 | 18.0332 / 18.0177 |  |
| sign-19 Phoenix | Phoenix-SHAKE-384f | Reference_Implementation / reference | pass | 13 | 35.8454 / 35.814 | 1142.15 / 1142.14 | 19.4413 / 19.4368 |  |
| sign-19 Phoenix | Phoenix-SHAKE-384s | Reference_Implementation / reference | pass | 3 | 348.6 / 348.611 | 4963.97 / 4966.27 | 30.6763 / 30.6741 |  |
| sign-19 Phoenix | Phoenix-SHAKE-512f | Reference_Implementation / reference | pass | 5 | 121.833 / 121.854 | 2865.52 / 2843.39 | 65.4034 / 65.4721 |  |
| sign-19 Phoenix | Phoenix-SHAKE-512s | Reference_Implementation / reference | pass | 3 | 1270.2 / 1270.32 | 12065.2 / 11889.3 | 20.7089 / 20.7247 |  |
| sign-19 Phoenix | Phoenix-SM3-128f | Reference_Implementation / reference | pass | 30 | 7.77355 / 7.77287 | 153.822 / 152.821 | 4.34206 / 4.34173 |  |
| sign-19 Phoenix | Phoenix-SM3-128s | Reference_Implementation / reference | pass | 5 | 244.361 / 244.336 | 2904.86 / 2681.64 | 9.9183 / 9.91958 |  |
| sign-19 Phoenix | Phoenix-SM3-192f | Reference_Implementation / reference | pass | 30 | 20.1468 / 20.1341 | 396.406 / 395.807 | 10.6155 / 10.6114 |  |
| sign-19 Phoenix | Phoenix-SM3-192s | Reference_Implementation / reference | pass | 3 | 752.653 / 752.146 | 7720.39 / 7726.41 | 26.8385 / 26.8297 |  |
| sign-19 Phoenix | Phoenix-SM3-256f | Reference_Implementation / reference | pass | 19 | 40.5935 / 40.5889 | 762.8 / 759.825 | 20.651 / 20.6508 |  |
| sign-19 Phoenix | Phoenix-SM3-256s | Reference_Implementation / reference | pass | 3 | 535.492 / 535.405 | 6859.99 / 6840.26 | 46.6143 / 46.6258 |  |
| sign-19 Phoenix | Phoenix-SM3-384f | Reference_Implementation / reference | restricted | 0 | — | — | — | Official parameters restricted |
| sign-19 Phoenix | Phoenix-SM3-384f(experimental) | Reference_Implementation / reference | pass | 3 | 212.771 / 212.813 | 5791.13 / 5784.3 | 113.606 / 113.633 | Experimental parameters |
| sign-19 Phoenix | Phoenix-SM3-384s | Reference_Implementation / reference | restricted | 0 | — | — | — | Official parameters restricted |
| sign-19 Phoenix | Phoenix-SM3-384s(experimental) | Reference_Implementation / reference | pass | 3 | 2097.95 / 2097.89 | 27716.1 / 27504 | 182.214 / 182.249 | Experimental parameters |
| sign-19 Phoenix | Phoenix-SM3-512f | Reference_Implementation / reference | restricted | 0 | — | — | — | Official parameters restricted |
| sign-19 Phoenix | Phoenix-SM3-512f(experimental) | Reference_Implementation / reference | pass | 3 | 425.219 / 425.13 | 9657.83 / 9514.41 | 227.371 / 227.334 | Experimental parameters |
| sign-19 Phoenix | Phoenix-SM3-512s | Reference_Implementation / reference | restricted | 0 | — | — | — | Official parameters restricted |
| sign-19 Phoenix | Phoenix-SM3-512s(experimental) | Reference_Implementation / reference | pass | 3 | 4458.14 / 4458.66 | 40599.9 / 40335 | 72.7176 / 72.7438 | Experimental parameters |
| sign-20 Qing Luan | QingLuan-128 | Reference_Implementation / reference | pass | 30 | 0.266131 / 0.265729 | 15.3944 / 15.3861 | 6.86607 / 6.86465 |  |
| sign-20 Qing Luan | QingLuan-256 | Reference_Implementation / reference | pass | 30 | 1.4964 / 1.49508 | 86.9784 / 86.9677 | 39.1243 / 39.1285 |  |
| sign-20 Qing Luan | QingLuan-384 | Reference_Implementation / reference | pass | 30 | 3.16612 / 3.16746 | 208.43 / 208.331 | 96.6925 / 96.6424 |  |
| sign-20 Qing Luan | QingLuan-512 | Reference_Implementation / reference | pass | 17 | 7.30372 / 7.28692 | 473.317 / 473.249 | 218.267 / 218.226 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-160f | Reference_Implementation / reference | pass | 11 | 10.2899 / 10.2857 | 475.487 / 475.098 | 450.796 / 450.747 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-160s | Reference_Implementation / reference | pass | 3 | 10.1212 / 10.1116 | 3639.61 / 3629.92 | 3606.27 / 3605.17 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-256f | Reference_Implementation / reference | pass | 5 | 23.2873 / 23.3048 | 1082.02 / 1081.76 | 1036.8 / 1036.66 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-256s | Reference_Implementation / reference | pass | 3 | 23.065 / 23.0616 | 10333.6 / 10323.4 | 10267.1 / 10266 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-384f | Reference_Implementation / reference | pass | 3 | 59.6668 / 59.6635 | 3181.99 / 3184.44 | 3073.66 / 3073.74 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-384s | Reference_Implementation / reference | pass | 3 | 58.5191 / 58.574 | 28739.9 / 28670.1 | 28479.8 / 28479.4 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-512f | Reference_Implementation / reference | pass | 10 | 92.2537 / 92.2785 | 544.507 / 543.656 | 431.559 / 431.558 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-512s | Reference_Implementation / reference | pass | 3 | 90.0381 / 90.0482 | 3093.44 / 2921.26 | 2535.34 / 2535.19 |  |
| sign-22 Rhyme | Rhyme-SHAKE-128 | Reference_Implementation / reference | pass | 30 | 491.367 / 468.599 | 3.04617 / 2.38542 | 0.19823 / 0.190145 |  |
| sign-22 Rhyme | Rhyme-SHAKE-256 | Reference_Implementation / reference | pass | 12 | 1285.57 / 522.042 | 5.39403 / 4.01552 | 0.466791 / 0.452999 |  |
| sign-22 Rhyme | Rhyme-SHAKE-384 | Reference_Implementation / reference | pass | 3 | 5961.76 / 8281.67 | 10.336 / 8.18996 | 0.74132 / 0.735042 |  |
| sign-22 Rhyme | Rhyme-SHAKE-512 | Reference_Implementation / reference | pass | 3 | 6744.59 / 2711.26 | 15.5991 / 16.0179 | 1.10097 / 1.14758 |  |
| sign-22 Rhyme | Rhyme-SM3-128 | Reference_Implementation / reference | pass | 30 | 314.188 / 177.718 | 9.62055 / 6.61227 | 0.310401 / 0.305041 |  |
| sign-22 Rhyme | Rhyme-SM3-256 | Reference_Implementation / reference | pass | 13 | 1446.56 / 606.354 | 23.0384 / 13.2181 | 0.82333 / 0.806834 |  |
| sign-22 Rhyme | Rhyme-SM3-384 | Reference_Implementation / reference | pass | 6 | 3746.51 / 1489.6 | 18.981 / 20.1061 | 1.34678 / 1.32681 |  |
| sign-22 Rhyme | Rhyme-SM3-512 | Reference_Implementation / reference | pass | 3 | 10237.7 / 9936.15 | 49.6492 / 60.1829 | 1.89178 / 1.93871 |  |
| sign-23 Shuttle | SHUTTLE-128 | Reference_Implementation / reference | pass | 30 | 7.00136 / 4.91765 | 3.52959 / 3.54242 | 1.07419 / 1.06894 |  |
| sign-23 Shuttle | SHUTTLE-256 | Reference_Implementation / reference | pass | 30 | 6.90076 / 6.75894 | 5.51173 / 5.50842 | 1.44689 / 1.44265 |  |
| sign-23 Shuttle | SHUTTLE-512 | Reference_Implementation / reference | pass | 30 | 19.1563 / 13.0186 | 11.3023 / 11.3058 | 2.90775 / 2.90571 |  |
| sign-24 Sigurd | Sigurd-128 | Reference_Implementation / reference | pass | 30 | 10.0248 / 10.025 | 33.2079 / 33.1936 | 22.205 / 22.1928 |  |
| sign-24 Sigurd | Sigurd-256 | Reference_Implementation / reference | pass | 28 | 57.8777 / 57.8743 | 267.498 / 267.438 | 131.768 / 131.7 |  |
| sign-24 Sigurd | Sigurd-512 | Reference_Implementation / reference | pass | 4 | 319.091 / 318.549 | 2419.04 / 2416.99 | 1040.01 / 1039.82 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | Reference_Implementation / reference | pass | 30 | 41.9037 / 41.2381 | 141.497 / 139.964 | 30.3784 / 30.0757 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | Reference_Implementation / reference | pass | 30 | 22.8537 / 22.5784 | 128.3 / 127.609 | 26.8884 / 26.7946 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | Reference_Implementation / reference | pass | 30 | 61.5954 / 61.6493 | 205.01 / 204.817 | 43.7826 / 43.5277 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | Reference_Implementation / reference | pass | 30 | 32.3676 / 32.065 | 183.606 / 182.109 | 38.3032 / 38.3078 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | Reference_Implementation / reference | pass | 30 | 44.5169 / 43.176 | 156.743 / 152.006 | 33.8362 / 33.6426 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | Reference_Implementation / reference | pass | 30 | 24.0966 / 22.3842 | 146.621 / 144.045 | 30.0021 / 30.2381 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | Reference_Implementation / reference | pass | 29 | 92.4539 / 91.0607 | 302.687 / 298.854 | 66.3999 / 65.1968 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | Reference_Implementation / reference | pass | 30 | 49.5235 / 48.6042 | 272.045 / 268.503 | 57.9489 / 57.9567 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | Reference_Implementation / reference | pass | 12 | 217.015 / 211.954 | 743.922 / 745.954 | 163.952 / 163.27 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | Reference_Implementation / reference | pass | 14 | 119.901 / 114.147 | 678.525 / 680.082 | 144.52 / 143.172 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | Reference_Implementation / reference | pass | 10 | 271.878 / 260.448 | 892.021 / 898.407 | 185.958 / 184.342 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | Reference_Implementation / reference | pass | 12 | 150.6 / 141.19 | 799.428 / 780.044 | 163.685 / 163.582 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | Reference_Implementation / reference | pass | 3 | 1866.35 / 1923.44 | 6011.06 / 6052.54 | 1285.38 / 1270.11 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | Reference_Implementation / reference | pass | 3 | 1016.56 / 989.837 | 5429.3 / 5473.57 | 1148.06 / 1146.68 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | Reference_Implementation / reference | pass | 3 | 2110.74 / 2178.3 | 7216.72 / 7230.78 | 1517.92 / 1502.82 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | Reference_Implementation / reference | pass | 3 | 1111.1 / 1154.88 | 6310.02 / 6236.65 | 1323.2 / 1322.89 |  |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl1 | Reference_Implementation / reference | pass | 15 | 387.684 / 378.798 | 452.717 / 444.03 | 90.5848 / 89.415 |  |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl2 | Reference_Implementation / reference | pass | 5 | 1251.14 / 1247.26 | 1302.17 / 1314.49 | 292.438 / 290.239 |  |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl3 | Reference_Implementation / reference | pass | 3 | 2822.39 / 2828.55 | 3359.8 / 3173.06 | 669.958 / 636.852 |  |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl4 | Reference_Implementation / reference | pass | 3 | 31457.5 / 30978.1 | 31689.8 / 31673.2 | 7083.68 / 6913.66 |  |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl1 | Reference_Implementation / reference | pass | 30 | 124.403 / 113.182 | 227.539 / 215.989 | 26.0121 / 20.9955 |  |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl2 | Reference_Implementation / reference | pass | 22 | 179.061 / 164.661 | 434.318 / 406.891 | 51.117 / 39.8321 |  |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl5 | Reference_Implementation / reference | pass | 7 | 600.592 / 578.469 | 1268.36 / 1194.35 | 257.855 / 127.184 |  |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl6 | Reference_Implementation / reference | pass | 3 | 10794 / 7503.75 | 8220.16 / 8645.48 | 1345.39 / 1405.59 |  |
| sign-28 SYDO | sydo_160f | Reference_Implementation / reference | pass | 12 | 1.25205 / 1.25225 | 463.602 / 463.575 | 443.858 / 443.786 |  |
| sign-28 SYDO | sydo_160s | Reference_Implementation / reference | pass | 5 | 1.23697 / 1.25408 | 1227.32 / 1221.26 | 1199.35 / 1198.77 |  |
| sign-28 SYDO | sydo_256f | Reference_Implementation / reference | pass | 6 | 2.12836 / 2.12598 | 851.542 / 851.683 | 824.646 / 824.706 |  |
| sign-28 SYDO | sydo_256s | Reference_Implementation / reference | pass | 3 | 2.11137 / 2.11933 | 2126 / 2123.76 | 2097.92 / 2098.1 |  |
| sign-28 SYDO | sydo_512f | Reference_Implementation / reference | pass | 4 | 0.573896 / 0.574562 | 1535.86 / 1535.26 | 1474.81 / 1474.49 |  |
| sign-28 SYDO | sydo_512s | Reference_Implementation / reference | pass | 3 | 0.56625 / 0.554916 | 3168.82 / 3170.12 | 3076.13 / 3076.67 |  |
| sign-29 Tins | Tins128 | Reference_Implementation / reference | pass | 7 | 1.49414 / 1.48913 | 859.124 / 835.298 | 801.4 / 801.144 |  |
| sign-29 Tins | Tins256 | Reference_Implementation / reference | pass | 3 | 8.06897 / 8.08033 | 3219.75 / 3211.28 | 3014.86 / 3010.76 |  |
| sign-29 Tins | Tins512 | Reference_Implementation / reference | pass | 3 | 52.5671 / 52.5513 | 13738.5 / 13731.8 | 13586.2 / 13592.1 |  |
| sign-30 TRINE | TRINE-128-Balanced | Reference_Implementation / reference | pass | 3 | 9.88474 / 9.90033 | 75094.6 / 74867.4 | 49160.5 / 47803 |  |
| sign-30 TRINE | TRINE-128-ShortSig | Reference_Implementation / reference | pass | 3 | 25.37 / 25.3967 | 32445.3 / 33880.2 | 13238.7 / 13753.1 |  |
| sign-30 TRINE | TRINE-256-Balanced | Reference_Implementation / reference | pass | 3 | 76.3107 / 76.2995 | 879515 / 852615 | 579721 / 548279 |  |
| sign-30 TRINE | TRINE-256-ShortSig | Reference_Implementation / reference | pass | 3 | 249.908 / 249.783 | 377592 / 361066 | 151925 / 161117 |  |
| sign-30 TRINE | TRINE-512-Balanced | Reference_Implementation / reference | excluded | 0 | — | — | — | Performance not collected |
| sign-30 TRINE | TRINE-512-ShortSig | Reference_Implementation / reference | excluded | 0 | — | — | — | Performance not collected |
| sign-31 TSUOV | TSUOV_128 | Reference_Implementation / reference | pass | 30 | 8.86429 / 8.86083 | 13.9409 / 13.8704 | 11.6554 / 11.6554 |  |
| sign-31 TSUOV | TSUOV_256 | Reference_Implementation / reference | pass | 30 | 62.9105 / 62.8813 | 117.733 / 117.523 | 102.731 / 102.724 |  |
| sign-31 TSUOV | TSUOV_512 | Reference_Implementation / reference | pass | 5 | 837.116 / 836.448 | 812.571 / 812.46 | 796.785 / 796.659 |  |
| sign-32 UVW signature | UVW-128 | Reference_Implementation / reference | excluded | 0 | — | — | — | Source and functional integration only |
| sign-32 UVW signature | UVW-256 | Reference_Implementation / reference | excluded | 0 | — | — | — | Source and functional integration only |
| sign-32 UVW signature | UVW-512 | Reference_Implementation / reference | excluded | 0 | — | — | — | Source and functional integration only |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | Reference_Implementation / reference | pass | 24 | 472.535 / 472.424 | 151.835 / 125.447 | 7.63039 / 7.62925 |  |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | Reference_Implementation / reference | pass | 3 | 13757.8 / 13758.2 | 234.551 / 176.444 | 4.70279 / 4.69688 |  |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | Reference_Implementation / reference | pass | 3 | 102212 / 102215 | 3693.58 / 3414.24 | 24.042 / 24.0384 |  |
| sign-34 YuanYang.DSA | yuanyang-1024 | Reference_Implementation / reference | pass | 30 | 24.0494 / 23.4648 | 14.7451 / 13.7965 | 0.379815 / 0.378958 |  |
| sign-34 YuanYang.DSA | yuanyang-2048 | Reference_Implementation / reference | pass | 30 | 97.9495 / 85.8278 | 37.9382 / 29.899 | 0.795554 / 0.7935 |  |
| sign-34 YuanYang.DSA | yuanyang-512 | Reference_Implementation / reference | pass | 30 | 17.8724 / 15.3142 | 8.09527 / 6.59342 | 0.184017 / 0.183875 |  |

## Key exchange (57 entries)

| Candidate | Parameter | Backend / API | Status | N | Complete protocol | Notes |
|---|---|---|---|---|---|---|
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation / reference | pass | 30 | 1.11488 / 1.10713 |  |
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation / reference | pass | 30 | 2.93758 / 2.93417 |  |
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation / reference | pass | 30 | 10.2469 / 10.2381 |  |
| kex-02 AFS-KEX | AFS_KEX_C128 | Reference_Implementation / reference | pass | 30 | 2.36451 / 2.35708 |  |
| kex-02 AFS-KEX | AFS_KEX_C256 | Reference_Implementation / reference | pass | 30 | 4.79476 / 4.77473 |  |
| kex-02 AFS-KEX | AFS_KEX_C512 | Reference_Implementation / reference | pass | 30 | 16.1018 / 16.1029 |  |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation / reference | pass | 30 | 1.5279 / 1.52144 |  |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation / reference | pass | 30 | 3.14961 / 3.14035 |  |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation / reference | pass | 30 | 10.3314 / 10.2784 |  |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation / reference | pass | 30 | 11.1825 / 11.1511 |  |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation / reference | pass | 30 | 1.26572 / 1.26704 |  |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation / reference | pass | 30 | 2.26739 / 2.23404 |  |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation / reference | pass | 30 | 6.98318 / 6.88042 |  |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation / reference | pass | 30 | 3.07292 / 2.83513 |  |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation / reference | pass | 30 | 5.95402 / 5.83583 |  |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation / reference | pass | 30 | 20.3182 / 18.5886 |  |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation / reference | pass | 30 | 3.05746 / 2.75969 |  |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation / reference | pass | 30 | 5.19844 / 4.98704 |  |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation / reference | pass | 30 | 17.4182 / 15.5556 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation / reference | pass | 30 | 3.1215 / 2.75283 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation / reference | pass | 30 | 3.23577 / 2.7389 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation / reference | pass | 30 | 6.14257 / 5.79094 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation / reference | pass | 30 | 5.70846 / 5.57783 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation / reference | pass | 30 | 20.6809 / 19.1946 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation / reference | pass | 30 | 18.8111 / 17.1713 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation / reference | pass | 30 | 5.11425 / 4.64196 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation / reference | pass | 30 | 5.34643 / 5.11175 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation / reference | pass | 30 | 9.31329 / 8.92883 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation / reference | pass | 30 | 8.90503 / 8.66094 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation / reference | pass | 30 | 30.1925 / 28.4096 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation / reference | pass | 30 | 29.4307 / 29.0152 |  |
| kex-04 DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation / reference | pass | 30 | 2.83471 / 2.68317 |  |
| kex-04 DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation / reference | pass | 30 | 6.83949 / 6.43571 |  |
| kex-04 DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation / reference | pass | 30 | 8.69343 / 8.68235 |  |
| kex-05 Loom | LoomKEX-128 | Reference_Implementation / reference | pass | 30 | 24.0505 / 22.6894 |  |
| kex-05 Loom | LoomKEX-256 | Reference_Implementation / reference | pass | 30 | 31.9593 / 29.1001 |  |
| kex-05 Loom | LoomKEX-512 | Reference_Implementation / reference | pass | 30 | 69.8289 / 68.3666 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation / reference | pass | 30 | 5.2969 / 5.29988 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation / reference | pass | 30 | 6.62983 / 6.62623 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation / reference | pass | 30 | 6.27622 / 6.273 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation / reference | pass | 30 | 12.2881 / 12.305 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation / reference | pass | 30 | 14.4275 / 14.4209 |  |
| kex-07 NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation / reference | pass | 30 | 1.48152 / 1.47152 |  |
| kex-07 NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation / reference | pass | 30 | 1.3118 / 1.30581 |  |
| kex-07 NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation / reference | pass | 30 | 1.25839 / 1.25206 |  |
| kex-07 NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation / reference | pass | 30 | 4.36598 / 4.36494 |  |
| kex-07 NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation / reference | pass | 30 | 3.90179 / 3.9035 |  |
| kex-07 NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation / reference | pass | 30 | 3.70876 / 3.70887 |  |
| kex-07 NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation / reference | pass | 30 | 0.772764 / 0.769792 |  |
| kex-07 NEV-AKE | NEV_AKE_512_769 | Reference_Implementation / reference | pass | 30 | 0.657719 / 0.65325 |  |
| kex-07 NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation / reference | pass | 30 | 0.623879 / 0.622167 |  |
| kex-08 NIIKE | NIIKE-lv128 | Reference_Implementation / reference | pass | 3 | 60131.9 / 60127.3 |  |
| kex-08 NIIKE | NIIKE-lv256 | Reference_Implementation / reference | pass | 3 | 1.04428e+06 / 1.04429e+06 |  |
| kex-09 TriQ-KEX | TriQ-KEX-128 | Reference_Implementation / reference | pass | 30 | 40.4612 / 40.4411 |  |
| kex-09 TriQ-KEX | TriQ-KEX-256 | Reference_Implementation / reference | pass | 30 | 216.633 / 216.567 |  |
| kex-09 TriQ-KEX | TriQ-KEX-384 | Reference_Implementation / reference | pass | 28 | 534.802 / 534.645 |  |
| kex-09 TriQ-KEX | TriQ-KEX-512 | Reference_Implementation / reference | pass | 11 | 1388.01 / 1392.29 |  |

## Hashes (141 entries)

| Candidate | Parameter | Backend / API | Status | N | Hash | Notes |
|---|---|---|---|---|---|---|
| hash-01 AFS-TrEDM | AFS-TrEDM-1024 | Reference_Implementation / reference | pass | 30 | 0.124686 / 0.123853 |  |
| hash-01 AFS-TrEDM | AFS-TrEDM-512 | Reference_Implementation / reference | pass | 30 | 0.0314473 / 0.031334 |  |
| hash-01 AFS-TrEDM | AFS-TrEDM-768 | Reference_Implementation / reference | pass | 30 | 0.0517362 / 0.051229 |  |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | Reference_Implementation / reference | pass | 30 | 0.0652181 / 0.0645415 |  |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | Reference_Implementation / reference | pass | 30 | 0.037575 / 0.037666 |  |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | Reference_Implementation / reference | pass | 30 | 0.0498986 / 0.0499375 |  |
| hash-03 C Hash | CHash_1024 | Reference_Implementation / reference | pass | 30 | 0.208199 / 0.207583 |  |
| hash-03 C Hash | CHash_512 | Reference_Implementation / reference | pass | 30 | 0.208874 / 0.208125 |  |
| hash-04 CHAMP | CHAMP-1024 | Reference_Implementation / reference | pass | 30 | 0.318618 / 0.317396 |  |
| hash-04 CHAMP | CHAMP-512 | Reference_Implementation / reference | pass | 30 | 0.0651319 / 0.064917 |  |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-1024 | Reference_Implementation / reference | pass | 30 | 0.243621 / 0.242417 |  |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-512 | Reference_Implementation / reference | pass | 30 | 0.0601654 / 0.060167 |  |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-768 | Reference_Implementation / reference | pass | 30 | 0.0897472 / 0.0895415 |  |
| hash-06 Cuishen | Cuishen-1024 | Reference_Implementation / reference | pass | 30 | 0.0034251 / 0.003417 |  |
| hash-06 Cuishen | Cuishen-512 | Reference_Implementation / reference | pass | 30 | 0.0025444 / 0.002542 |  |
| hash-06 Cuishen | Cuishen-768 | Reference_Implementation / reference | pass | 30 | 0.00328747 / 0.003333 |  |
| hash-07 Dragon Hash Family | Dragon-1024 | Reference_Implementation / reference | pass | 30 | 0.00379997 / 0.003833 |  |
| hash-07 Dragon Hash Family | Dragon-512 | Reference_Implementation / reference | pass | 30 | 0.00345967 / 0.003479 |  |
| hash-07 Dragon Hash Family | Dragon-768 | Reference_Implementation / reference | pass | 30 | 0.00393053 / 0.0036045 |  |
| hash-07 Dragon Hash Family | Dragon-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0114194 / 0.0114165 |  |
| hash-07 Dragon Hash Family | Dragon-XOF-384 | Reference_Implementation / reference | pass | 30 | 0.0104944 / 0.0105205 |  |
| hash-07 Dragon Hash Family | Dragon-XOF-512 | Reference_Implementation / reference | pass | 30 | 0.0096472 / 0.0096665 |  |
| hash-08 Duet | Duet-1024 | Reference_Implementation / reference | pass | 30 | 0.0422555 / 0.0419165 |  |
| hash-08 Duet | Duet-512 | Reference_Implementation / reference | pass | 30 | 0.0191944 / 0.019209 |  |
| hash-08 Duet | Duet-768 | Reference_Implementation / reference | pass | 30 | 0.0419263 / 0.041958 |  |
| hash-09 Eijen Hash Function | Eijen-1024 | Reference_Implementation / reference | pass | 30 | 0.00378473 / 0.003792 |  |
| hash-09 Eijen Hash Function | Eijen-256 | Reference_Implementation / reference | pass | 30 | 0.0036917 / 0.003709 |  |
| hash-09 Eijen Hash Function | Eijen-384 | Reference_Implementation / reference | pass | 30 | 0.00379723 / 0.0038125 |  |
| hash-09 Eijen Hash Function | Eijen-512 | Reference_Implementation / reference | pass | 30 | 0.00375967 / 0.003792 |  |
| hash-09 Eijen Hash Function | Eijen-768 | Reference_Implementation / reference | pass | 30 | 0.0037695 / 0.003792 |  |
| hash-10 FEILIAN | FEILIAN1024 | Reference_Implementation / reference | pass | 30 | 0.0078153 / 0.007833 |  |
| hash-10 FEILIAN | FEILIAN512 | Reference_Implementation / reference | pass | 30 | 0.00887647 / 0.00775 |  |
| hash-10 FEILIAN | FEILIAN768 | Reference_Implementation / reference | pass | 30 | 0.00778613 / 0.007792 |  |
| hash-11 Garnet | Garnet_1024 | Reference_Implementation / reference | pass | 30 | 0.122785 / 0.122855 |  |
| hash-11 Garnet | Garnet_1024_DM4x4 | Reference_Implementation / reference | pass | 30 | 0.121679 / 0.121167 |  |
| hash-11 Garnet | Garnet_512_Cap1024 | Reference_Implementation / reference | pass | 30 | 0.0155985 / 0.015625 |  |
| hash-11 Garnet | Garnet_512_Cap512 | Reference_Implementation / reference | pass | 30 | 0.0194694 / 0.019208 |  |
| hash-11 Garnet | Garnet_512_Cap640 | Reference_Implementation / reference | pass | 30 | 0.0192735 / 0.019292 |  |
| hash-11 Garnet | Garnet_512_Cap768 | Reference_Implementation / reference | pass | 30 | 0.019357 / 0.019396 |  |
| hash-11 Garnet | Garnet_512_Cap896 | Reference_Implementation / reference | pass | 30 | 0.0192542 / 0.019291 |  |
| hash-11 Garnet | Garnet_768 | Reference_Implementation / reference | pass | 30 | 0.016636 / 0.0166665 |  |
| hash-12 Iphe | Iphe-1024 | Reference_Implementation / reference | pass | 30 | 0.0133013 / 0.013292 |  |
| hash-12 Iphe | Iphe-512 | Reference_Implementation / reference | pass | 30 | 0.0140345 / 0.0140415 |  |
| hash-12 Iphe | Iphe-768 | Reference_Implementation / reference | pass | 30 | 0.0127751 / 0.012792 |  |
| hash-13 JuziHash | JuziHash-1024 | Reference_Implementation / reference | pass | 30 | 0.100657 / 0.100708 |  |
| hash-13 JuziHash | JuziHash-512 | Reference_Implementation / reference | pass | 30 | 0.100654 / 0.09975 |  |
| hash-14 Laurus | Laurus-1024 | Reference_Implementation / reference | pass | 30 | 0.0140388 / 0.014042 |  |
| hash-14 Laurus | Laurus-512 | Reference_Implementation / reference | pass | 30 | 0.0137819 / 0.013792 |  |
| hash-14 Laurus | Laurus-768 | Reference_Implementation / reference | pass | 30 | 0.0139069 / 0.013958 |  |
| hash-14 Laurus | Laurus-XOF | Reference_Implementation / reference | pass | 30 | 0.0264638 / 0.026396 |  |
| hash-15 Litchi | litchi_1024 | Reference_Implementation / reference | pass | 30 | 0.0143917 / 0.01375 |  |
| hash-15 Litchi | litchi_512 | Reference_Implementation / reference | pass | 30 | 0.0136958 / 0.0137085 |  |
| hash-15 Litchi | litchi_768 | Reference_Implementation / reference | pass | 30 | 0.01385 / 0.013834 |  |
| hash-15 Litchi | litchi_xof | Reference_Implementation / reference | pass | 30 | 0.0142346 / 0.013917 |  |
| hash-16 LLH | LLH-1024 | Reference_Implementation / reference | pass | 30 | 0.0121153 / 0.012125 |  |
| hash-16 LLH | LLH-256 | Reference_Implementation / reference | pass | 30 | 0.00273753 / 0.00275 |  |
| hash-16 LLH | LLH-512 | Reference_Implementation / reference | pass | 30 | 0.00271813 / 0.00275 |  |
| hash-16 LLH | LLH-768 | Reference_Implementation / reference | pass | 30 | 0.0132291 / 0.011084 |  |
| hash-17 MasterCube | MasterCube-1024 | Reference_Implementation / reference | pass | 30 | 0.160849 / 0.160895 |  |
| hash-17 MasterCube | MasterCube-512 | Reference_Implementation / reference | pass | 30 | 0.0652973 / 0.0653545 |  |
| hash-17 MasterCube | MasterCube-768 | Reference_Implementation / reference | pass | 30 | 0.0978598 / 0.0976045 |  |
| hash-18 Megascon Hash Function | MEGASCON-1024 | Reference_Implementation / reference | pass | 30 | 0.0060264 / 0.006042 |  |
| hash-18 Megascon Hash Function | MEGASCON-384 | Reference_Implementation / reference | pass | 30 | 0.00545003 / 0.0054585 |  |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.00571667 / 0.00575 |  |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.0103792 / 0.0104165 |  |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.00545973 / 0.0055 |  |
| hash-18 Megascon Hash Function | MEGASCON-512 | Reference_Implementation / reference | pass | 30 | 0.00543067 / 0.005417 |  |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.00572503 / 0.00575 |  |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.0103389 / 0.010375 |  |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0054764 / 0.0055 |  |
| hash-18 Megascon Hash Function | MEGASCON-768 | Reference_Implementation / reference | pass | 30 | 0.00586393 / 0.005875 |  |
| hash-19 MoFang Hash Function | MoFang-1024 | Reference_Implementation / reference | pass | 30 | 0.0162055 / 0.01625 |  |
| hash-19 MoFang Hash Function | MoFang-256 | Reference_Implementation / reference | pass | 30 | 0.00918877 / 0.009208 |  |
| hash-19 MoFang Hash Function | MoFang-256-XOF | Reference_Implementation / reference | pass | 30 | 0.0089416 / 0.008958 |  |
| hash-19 MoFang Hash Function | MoFang-512 | Reference_Implementation / reference | pass | 30 | 0.0092431 / 0.00925 |  |
| hash-19 MoFang Hash Function | MoFang-768 | Reference_Implementation / reference | pass | 30 | 0.0167097 / 0.0164165 |  |
| hash-19 MoFang Hash Function | MoFang-768-XOF | Reference_Implementation / reference | pass | 30 | 0.0173402 / 0.017125 |  |
| hash-20 Mozi Hash Function | MOZI-1024 | Reference_Implementation / reference | pass | 30 | 0.00742073 / 0.0074375 |  |
| hash-20 Mozi Hash Function | MOZI-384 | Reference_Implementation / reference | pass | 30 | 0.0060736 / 0.0061045 |  |
| hash-20 Mozi Hash Function | MOZI-384-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.00600977 / 0.0060205 |  |
| hash-20 Mozi Hash Function | MOZI-384-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.0107416 / 0.01075 |  |
| hash-20 Mozi Hash Function | MOZI-384-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.00581517 / 0.0058125 |  |
| hash-20 Mozi Hash Function | MOZI-512 | Reference_Implementation / reference | pass | 30 | 0.00601667 / 0.006041 |  |
| hash-20 Mozi Hash Function | MOZI-512-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.00595833 / 0.006 |  |
| hash-20 Mozi Hash Function | MOZI-512-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.0109374 / 0.0109375 |  |
| hash-20 Mozi Hash Function | MOZI-512-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0067457 / 0.0058955 |  |
| hash-20 Mozi Hash Function | MOZI-768 | Reference_Implementation / reference | pass | 30 | 0.00715967 / 0.0071875 |  |
| hash-21 Neulaser | Neulaser-1024 | Reference_Implementation / reference | pass | 30 | 0.0197805 / 0.019792 |  |
| hash-21 Neulaser | Neulaser-512 | Reference_Implementation / reference | pass | 30 | 0.0113583 / 0.0113955 |  |
| hash-21 Neulaser | Neulaser-768 | Reference_Implementation / reference | pass | 30 | 0.0178847 / 0.014875 |  |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | Reference_Implementation / reference | pass | 30 | 0.0932263 / 0.09325 |  |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | Reference_Implementation / reference | pass | 30 | 0.0489332 / 0.048041 |  |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | Reference_Implementation / reference | pass | 30 | 0.048839 / 0.048396 |  |
| hash-23 QILIN | QILIN-1024 | Reference_Implementation / reference | pass | 30 | 0.0128334 / 0.012792 |  |
| hash-23 QILIN | QILIN-512 | Reference_Implementation / reference | pass | 30 | 0.0099472 / 0.009959 |  |
| hash-23 QILIN | QILIN-768 | Reference_Implementation / reference | pass | 30 | 0.0117792 / 0.0115 |  |
| hash-24 QuantaSylva Hash | QSH-1024 | Reference_Implementation / reference | pass | 30 | 0.115429 / 0.115104 |  |
| hash-24 QuantaSylva Hash | QSH-512 | Reference_Implementation / reference | pass | 30 | 0.0599946 / 0.06 |  |
| hash-24 QuantaSylva Hash | QSH-768 | Reference_Implementation / reference | pass | 30 | 0.118053 / 0.117188 |  |
| hash-25 TaiChi | TaiChi-1024 | Reference_Implementation / reference | pass | 30 | 0.0352931 / 0.035167 |  |
| hash-25 TaiChi | TaiChi-512 | Reference_Implementation / reference | pass | 30 | 0.0196584 / 0.0196455 |  |
| hash-25 TaiChi | TaiChi-768 | Reference_Implementation / reference | pass | 30 | 0.0194346 / 0.0193955 |  |
| hash-26 The Hash Function CHIME | CHIME-1024 | Reference_Implementation / reference | pass | 30 | 0.00982227 / 0.0098335 |  |
| hash-26 The Hash Function CHIME | CHIME-512 | Reference_Implementation / reference | pass | 30 | 0.0044139 / 0.004458 |  |
| hash-27 The Vedak Hash Function Family | Vedak-1024 | Reference_Implementation / reference | pass | 30 | 0.0767638 / 0.0765205 |  |
| hash-27 The Vedak Hash Function Family | Vedak-512 | Reference_Implementation / reference | pass | 30 | 0.0395416 / 0.0395415 |  |
| hash-27 The Vedak Hash Function Family | Vedak-768 | Reference_Implementation / reference | pass | 30 | 0.0408166 / 0.040625 |  |
| hash-28 The XRH-1 Hash Function | XRH-1-1024 | Reference_Implementation / reference | pass | 30 | 0.0101652 / 0.010208 |  |
| hash-28 The XRH-1 Hash Function | XRH-1-512 | Reference_Implementation / reference | pass | 30 | 0.00214983 / 0.002166 |  |
| hash-28 The XRH-1 Hash Function | XRH-1-768 | Reference_Implementation / reference | pass | 30 | 0.0045027 / 0.004541 |  |
| hash-29 The XRH-2 Hash Function | XRH-2-1024 | Reference_Implementation / reference | pass | 30 | 0.0101222 / 0.010125 |  |
| hash-29 The XRH-2 Hash Function | XRH-2-512 | Reference_Implementation / reference | pass | 30 | 0.0021014 / 0.002125 |  |
| hash-29 The XRH-2 Hash Function | XRH-2-768 | Reference_Implementation / reference | pass | 30 | 0.0044237 / 0.004417 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00392503 / 0.0039375 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-512 | Reference_Implementation / reference | pass | 30 | 0.0012764 / 0.001333 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-768 | Reference_Implementation / reference | pass | 30 | 0.00196263 / 0.002 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.0125889 / 0.012583 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-512 | Reference_Implementation / reference | pass | 30 | 0.00378197 / 0.003792 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-768 | Reference_Implementation / reference | pass | 30 | 0.0068625 / 0.006875 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00737097 / 0.007375 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-512 | Reference_Implementation / reference | pass | 30 | 0.00384587 / 0.003875 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-768 | Reference_Implementation / reference | pass | 30 | 0.00565423 / 0.005667 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.0508986 / 0.050916 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-512 | Reference_Implementation / reference | pass | 30 | 0.0242098 / 0.02425 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-768 | Reference_Implementation / reference | pass | 30 | 0.0358347 / 0.035875 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00389167 / 0.003916 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-512 | Reference_Implementation / reference | pass | 30 | 0.0012695 / 0.001292 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | Reference_Implementation / reference | pass | 30 | 0.00205427 / 0.0020835 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.0127445 / 0.01275 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | Reference_Implementation / reference | pass | 30 | 0.00384303 / 0.003875 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | Reference_Implementation / reference | pass | 30 | 0.00679873 / 0.006833 |  |
| hash-33 Thunder Hash Family | Thunder-1024 | Reference_Implementation / reference | pass | 30 | 0.00713627 / 0.007167 |  |
| hash-33 Thunder Hash Family | Thunder-512 | Reference_Implementation / reference | pass | 30 | 0.00697497 / 0.007 |  |
| hash-33 Thunder Hash Family | Thunder-768 | Reference_Implementation / reference | pass | 30 | 0.007325 / 0.0070625 |  |
| hash-33 Thunder Hash Family | Thunder-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0150015 / 0.015 |  |
| hash-33 Thunder Hash Family | Thunder-XOF-384 | Reference_Implementation / reference | pass | 30 | 0.0141306 / 0.014167 |  |
| hash-33 Thunder Hash Family | Thunder-XOF-512 | Reference_Implementation / reference | pass | 30 | 0.0130319 / 0.013083 |  |
| hash-34 WChain Hash Function | WChain-1024 | Reference_Implementation / reference | pass | 30 | 0.0073945 / 0.006917 |  |
| hash-34 WChain Hash Function | WChain-512 | Reference_Implementation / reference | pass | 30 | 0.002325 / 0.002354 |  |
| hash-35 Wish Hash Function | Wish1024 | Reference_Implementation / reference | pass | 30 | 0.570569 / 0.566312 |  |
| hash-35 Wish Hash Function | Wish512 | Reference_Implementation / reference | pass | 30 | 0.209132 / 0.208604 |  |

Timings for unmeasured and restricted entries are blank. The CSV retains each KEX round and derivation step; very short steps are limited by clock resolution.

For some NGCC parameters, 90 measurements repeat 30 input cases rather than using 90 independent random inputs.
