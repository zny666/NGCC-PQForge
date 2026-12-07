# 三平台性能 Overview

[完整 CSV](overview.csv) · [各平台数据入口](README.md)

覆盖 119 个候选、589 个参数、2295 行操作；共 16 列（7 列标识 + 三平台各 3 列）。

耗时采用均值，单位 µs。优化倍数 = 同平台 baseline_us / best_us。

`best_us` 使用当前优化主表中最终采用实现的均值，表示当前发布的优化结果；单次样本的最小耗时另见各平台 CSV 的 min_us。倍数小于 1 表示最终采用实现比该平台参考基线慢。

前 7 列沿用参考表标识，backend 为 Reference_Implementation；算法名称使用参考表名称。按 candidate_id、parameter、api、operation 对齐，各平台优化后端分别是 AArch64_Assembly、RVA23_Assembly、X86_64_Assembly。

BIKE 与 WChain 的参数展示名沿用参考表；通过原始参考数据中的 instance 与均值核对其版本标签省略关系，合并同一参数的优化结果。

缺少实测、被排除或受限的数值留空；baseline 或 best 缺失、best 为 0 时倍数留空。x86_64 当前尚无已发布的参考及优化性能数据，三列均留空。未发布优化的参数只展示已有 baseline，不填充推测的优化结果。

end_to_end 的参考均值：KEM 为 keygen + encaps + decaps，签名为 keygen + sign + verify，密钥交换取 complete_protocol，哈希取 hash；任一必要操作缺失或未测量时留空。优化主表存在 end_to_end 时直接使用原值，缺失时才按上述规则汇总。

正式算法采集未记录硬件 cycle 数（cycles 为 null）。CPU 时间和墙钟耗时均不等于 cycle 数。各平台采用自己的参考基线；表内比值比较的是历史参考表与当前采用表，采样轮次和条件可能不同，配对改动收益见各算法 evidence。

| 平台 | 实测环境 | baseline 数值行 | 优化数值行 | 可计算倍数行 |
|---|---|---:|---:|---:|
| ARM / AArch64 | Apple M4 Pro / macOS | 2278 | 2228 | 2220 |
| RVA23 | SpacemiT K3 / RVA23U64 子集 / VLEN=256 | 2278 | 472 | 472 |
| x86_64 | 待实测 | 0 | 0 | 0 |

数据源：
- ARM / AArch64：[参考 CSV](ngcc/aarch64/comparison.csv)
- ARM / AArch64：[采用优化 CSV](ngcc-opt-aarch64/comparison.csv)
- RVA23：[参考 CSV](ngcc/rva23/comparison.csv)
- RVA23：[采用优化 CSV](ngcc-opt-rva23/comparison.csv)

生成命令：`python3 tools/generate_benchmark_overview.py`。`python3 tools/generate_optimized_comparison.py` 同步更新本表。

## kem

| category | candidate_id | algorithm | parameter | backend | api | operation | aarch64_baseline_us | aarch64_best_us | aarch64_speedup | rva23_baseline_us | rva23_best_us | rva23_speedup | x86_64_baseline_us | x86_64_best_us | x86_64_speedup |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc1 | Reference_Implementation | reference | keygen | 37.888967 | 28.298622 | 1.338898 | 199.154100 | 65.749056 | 3.029003 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc1 | Reference_Implementation | reference | encaps | 47.334767 | 30.693511 | 1.542175 | 254.008267 | 86.551478 | 2.934765 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc1 | Reference_Implementation | reference | decaps | 52.729067 | 33.372711 | 1.580005 | 286.566667 | 108.209778 | 2.648251 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc1 | Reference_Implementation | reference | end_to_end | 137.952800 | 92.364844 | 1.493564 | 739.729033 | 260.510311 | 2.839538 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc2 | Reference_Implementation | reference | keygen | 60.565367 | 37.994878 | 1.594040 | 328.075000 | 118.928667 | 2.758586 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc2 | Reference_Implementation | reference | encaps | 82.043067 | 43.825911 | 1.872022 | 450.534767 | 178.393033 | 2.525518 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc2 | Reference_Implementation | reference | decaps | 96.618067 | 50.489822 | 1.913615 | 534.991667 | 229.495389 | 2.331165 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc2 | Reference_Implementation | reference | end_to_end | 239.226500 | 132.310611 | 1.808067 | 1313.601433 | 526.817089 | 2.493468 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc3 | Reference_Implementation | reference | keygen | 130.516667 | 80.338033 | 1.624594 | 736.794467 | 262.607456 | 2.805688 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc3 | Reference_Implementation | reference | encaps | 176.551367 | 92.086089 | 1.917243 | 1005.006933 | 392.375956 | 2.561337 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc3 | Reference_Implementation | reference | decaps | 215.205567 | 99.381444 | 2.165450 | 1221.067967 | 520.339278 | 2.346677 |  |  |  |
| kem | kem-01 | Aigis-Enc+ | Aigis-enc3 | Reference_Implementation | reference | end_to_end | 522.273600 | 271.805567 | 1.921497 | 2962.869367 | 1175.322689 | 2.520899 |  |  |  |
| kem | kem-02 | Amoeba | Amoeba128 | Reference_Implementation | reference | keygen | 46.497333 | 20.503256 | 2.267802 | 258.993200 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba128 | Reference_Implementation | reference | encaps | 63.070700 | 29.240756 | 2.156945 | 362.267933 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba128 | Reference_Implementation | reference | decaps | 69.668067 | 31.879222 | 2.185375 | 397.538833 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba128 | Reference_Implementation | reference | end_to_end | 179.236100 | 81.623233 | 2.195896 | 1018.799967 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba192 | Reference_Implementation | reference | keygen | 68.954300 | 28.110167 | 2.453002 | 359.501400 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba192 | Reference_Implementation | reference | encaps | 89.545800 | 39.805967 | 2.249557 | 507.162633 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba192 | Reference_Implementation | reference | decaps | 99.476267 | 45.254600 | 2.198147 | 566.154133 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba192 | Reference_Implementation | reference | end_to_end | 257.976367 | 113.170733 | 2.279533 | 1432.818167 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba256 | Reference_Implementation | reference | keygen | 77.598600 | 33.656556 | 2.305601 | 427.823600 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba256 | Reference_Implementation | reference | encaps | 102.388867 | 46.692078 | 2.192853 | 587.280467 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba256 | Reference_Implementation | reference | decaps | 113.187567 | 54.231922 | 2.087102 | 673.854200 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba256 | Reference_Implementation | reference | end_to_end | 293.175033 | 134.580556 | 2.178435 | 1688.958267 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba384 | Reference_Implementation | reference | keygen | 113.351333 | 49.914867 | 2.270893 | 660.668100 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba384 | Reference_Implementation | reference | encaps | 151.184700 | 69.754600 | 2.167380 | 916.316633 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba384 | Reference_Implementation | reference | decaps | 169.068100 | 79.791633 | 2.118870 | 1062.209800 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba384 | Reference_Implementation | reference | end_to_end | 433.604133 | 199.461100 | 2.173878 | 2639.194533 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba512 | Reference_Implementation | reference | keygen | 149.054200 | 68.624022 | 2.172041 | 914.265267 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba512 | Reference_Implementation | reference | encaps | 198.950033 | 96.775922 | 2.055780 | 1319.201367 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba512 | Reference_Implementation | reference | decaps | 224.950033 | 110.371789 | 2.038112 | 1578.663900 |  |  |  |  |  |
| kem | kem-02 | Amoeba | Amoeba512 | Reference_Implementation | reference | end_to_end | 572.954267 | 275.771733 | 2.077640 | 3812.130533 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-128 | Reference_Implementation | reference | keygen | 7048.909867 | 4021.581878 | 1.752770 | 36895.902800 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-128 | Reference_Implementation | reference | encaps | 7199.508300 | 3574.002822 | 2.014410 | 38912.848633 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-128 | Reference_Implementation | reference | decaps | 13273.605533 | 7469.331922 | 1.777081 | 66048.015433 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-128 | Reference_Implementation | reference | end_to_end | 27522.023700 | 15064.916622 | 1.826895 | 141856.766867 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-256 | Reference_Implementation | reference | keygen | 23389.195933 | 15239.857422 | 1.534739 | 101771.775233 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-256 | Reference_Implementation | reference | encaps | 17027.661100 | 8968.513422 | 1.898605 | 89151.326433 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-256 | Reference_Implementation | reference | decaps | 35307.543000 | 20942.346756 | 1.685940 | 165153.998733 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-256 | Reference_Implementation | reference | end_to_end | 75724.400033 | 45150.717600 | 1.677147 | 356077.100400 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-384 | Reference_Implementation | reference | keygen | 51749.865167 | 36154.028744 | 1.431372 | 224591.745952 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-384 | Reference_Implementation | reference | encaps | 34457.266733 | 19628.769944 | 1.755447 | 182339.492190 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-384 | Reference_Implementation | reference | decaps | 70411.555500 | 43093.591656 | 1.633922 | 340687.035810 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-384 | Reference_Implementation | reference | end_to_end | 156618.687400 | 98876.390344 | 1.583985 | 747618.273952 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-512 | Reference_Implementation | reference | keygen | 88672.963800 | 65224.293978 | 1.359508 | 342373.775200 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-512 | Reference_Implementation | reference | encaps | 51631.822267 | 28596.458311 | 1.805532 | 256816.419533 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-512 | Reference_Implementation | reference | decaps | 102901.600033 | 59567.071311 | 1.727491 | 471379.550267 |  |  |  |  |  |
| kem | kem-03 | BAG-Loong | BAG-Loong-512 | Reference_Implementation | reference | end_to_end | 243206.386100 | 153387.823600 | 1.585565 | 1070569.745000 |  |  |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_128 | Reference_Implementation | reference | keygen | 251.490300 | 115.425533 | 2.178810 | 1285.780533 | 423.177856 | 3.038393 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_128 | Reference_Implementation | reference | encaps | 602.031933 | 200.047244 | 3.009449 | 3033.497133 | 984.136556 | 3.082395 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_128 | Reference_Implementation | reference | decaps | 2077.922200 | 766.711611 | 2.710174 | 9341.950000 | 3435.584667 | 2.719173 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_128 | Reference_Implementation | reference | end_to_end | 2931.444433 | 1082.184389 | 2.708822 | 13661.227667 | 4842.899078 | 2.820878 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_256 | Reference_Implementation | reference | keygen | 1587.766733 | 373.281078 | 4.253542 | 5761.527700 | 1876.265722 | 3.070742 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_256 | Reference_Implementation | reference | encaps | 5671.537467 | 781.493522 | 7.257306 | 18444.443167 | 5545.110144 | 3.326254 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_256 | Reference_Implementation | reference | decaps | 17612.904133 | 3023.934256 | 5.824500 | 62064.869500 | 18889.081933 | 3.285754 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_256 | Reference_Implementation | reference | end_to_end | 24872.208333 | 4178.708856 | 5.952128 | 86270.840367 | 26310.457800 | 3.278956 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_384 | Reference_Implementation | reference | keygen | 4353.230567 | 1054.955078 | 4.126461 | 14735.901333 | 4659.478756 | 3.162564 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_384 | Reference_Implementation | reference | encaps | 13907.781967 | 1901.835678 | 7.312820 | 41095.352700 | 12462.655133 | 3.297480 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_384 | Reference_Implementation | reference | decaps | 43170.440367 | 7420.287056 | 5.817894 | 139117.986200 | 43686.570756 | 3.184457 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_384 | Reference_Implementation | reference | end_to_end | 61431.452900 | 10377.077811 | 5.919918 | 194949.240233 | 60808.704644 | 3.205943 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_512 | Reference_Implementation | reference | keygen | 14228.756933 | 2695.838000 | 5.278046 | 67768.122810 | 16364.906478 | 4.141064 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_512 | Reference_Implementation | reference | encaps | 33493.468000 | 4396.095844 | 7.618912 | 145706.335286 | 35372.261978 | 4.119226 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_512 | Reference_Implementation | reference | decaps | 107649.979233 | 16289.962967 | 6.608362 | 504462.329714 | 125267.065300 | 4.027095 |  |  |  |
| kem | kem-04 | BAG-Piglet | bag_piglet_512 | Reference_Implementation | reference | end_to_end | 155372.204167 | 23381.896811 | 6.644979 | 717936.787810 | 177004.233756 | 4.056043 |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_128 | Reference_Implementation | reference | keygen | 260909.639000 | 2403.218956 | 108.566736 | 528702.465038 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_128 | Reference_Implementation | reference | encaps | 2417.933267 | 46.711111 | 51.763557 | 4717.596154 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_128 | Reference_Implementation | reference | decaps | 10261.244567 | 7672.493989 | 1.337407 | 47049.224269 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_128 | Reference_Implementation | reference | end_to_end | 273588.816833 | 10122.424056 | 27.027994 | 580469.285462 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_256 | Reference_Implementation | reference | keygen | 3112143.050000 | 26159.793533 | 118.966652 | 7039745.503333 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_256 | Reference_Implementation | reference | encaps | 16465.683600 | 177.477811 | 92.776012 | 32569.958000 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_256 | Reference_Implementation | reference | decaps | 54747.183600 | 35988.871244 | 1.521225 | 214926.444667 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_256 | Reference_Implementation | reference | end_to_end | 3183355.917200 | 62326.142589 | 51.075773 | 7287241.906000 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_512 | Reference_Implementation | reference | keygen | 42356285.777333 | 367750.588922 | 115.176663 | 93307360.211333 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_512 | Reference_Implementation | reference | encaps | 136398.278000 | 1064.285189 | 128.159519 | 247334.208333 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_512 | Reference_Implementation | reference | decaps | 414545.444333 | 274728.302367 | 1.508929 | 1808148.292333 |  |  |  |  |  |
| kem | kem-05 | BIKE-MLThre | BIKE_512 | Reference_Implementation | reference | end_to_end | 42907229.499667 | 643543.176478 | 66.673428 | 95362842.712000 |  |  |  |  |  |
| kem | kem-06 | BRA | BRA-128 | Reference_Implementation | reference | keygen | 419.466667 | 104.115300 | 4.028867 | 6745.120867 | 528.942578 | 12.752085 |  |  |  |
| kem | kem-06 | BRA | BRA-128 | Reference_Implementation | reference | encaps | 898.301433 | 164.301367 | 5.467401 | 15678.029100 | 965.258333 | 16.242314 |  |  |  |
| kem | kem-06 | BRA | BRA-128 | Reference_Implementation | reference | decaps | 10420.307000 | 620.379300 | 16.796671 | 208824.954133 | 5416.409700 | 38.554128 |  |  |  |
| kem | kem-06 | BRA | BRA-128 | Reference_Implementation | reference | end_to_end | 11738.075100 | 888.795967 | 13.206715 | 231248.104100 | 6910.610611 | 33.462760 |  |  |  |
| kem | kem-06 | BRA | BRA-256 | Reference_Implementation | reference | keygen | 930.894433 | 174.669500 | 5.329462 | 16111.064000 | 917.404644 | 17.561568 |  |  |  |
| kem | kem-06 | BRA | BRA-256 | Reference_Implementation | reference | encaps | 1956.911100 | 280.540433 | 6.975505 | 35847.654100 | 1673.595844 | 21.419541 |  |  |  |
| kem | kem-06 | BRA | BRA-256 | Reference_Implementation | reference | decaps | 21822.976367 | 1014.451367 | 21.512097 | 450323.857167 | 9183.747667 | 49.034868 |  |  |  |
| kem | kem-06 | BRA | BRA-256 | Reference_Implementation | reference | end_to_end | 24710.781900 | 1469.661300 | 16.813930 | 502282.575267 | 11774.748156 | 42.657607 |  |  |  |
| kem | kem-06 | BRA | BRA-512 | Reference_Implementation | reference | keygen | 1875.940267 | 299.901367 | 6.255191 | 34251.958000 | 1473.227811 | 23.249600 |  |  |  |
| kem | kem-06 | BRA | BRA-512 | Reference_Implementation | reference | encaps | 3984.326467 | 458.684633 | 8.686418 | 78611.159091 | 2725.557867 | 28.842227 |  |  |  |
| kem | kem-06 | BRA | BRA-512 | Reference_Implementation | reference | decaps | 58668.684767 | 1812.417867 | 32.370396 | 1260002.974364 | 17975.794433 | 70.094425 |  |  |  |
| kem | kem-06 | BRA | BRA-512 | Reference_Implementation | reference | end_to_end | 64528.951500 | 2571.003867 | 25.098738 | 1372866.091455 | 22174.580111 | 61.911706 |  |  |  |
| kem | kem-07 | BRQC | BRQC-128 | Reference_Implementation | reference | keygen | 649.534733 | 102.833200 | 6.316391 | 12118.987500 | 575.385667 | 21.062373 |  |  |  |
| kem | kem-07 | BRQC | BRQC-128 | Reference_Implementation | reference | encaps | 1412.833133 | 178.099933 | 7.932811 | 27085.491833 | 1099.416756 | 24.636237 |  |  |  |
| kem | kem-07 | BRQC | BRQC-128 | Reference_Implementation | reference | decaps | 20889.102867 | 507.425067 | 41.166872 | 449371.250100 | 4916.688878 | 91.397130 |  |  |  |
| kem | kem-07 | BRQC | BRQC-128 | Reference_Implementation | reference | end_to_end | 22951.470733 | 788.358200 | 29.112998 | 488575.729433 | 6591.491300 | 74.122184 |  |  |  |
| kem | kem-07 | BRQC | BRQC-256 | Reference_Implementation | reference | keygen | 1678.627867 | 193.497100 | 8.675209 | 14472.220733 | 1945.082444 | 7.440415 |  |  |  |
| kem | kem-07 | BRQC | BRQC-256 | Reference_Implementation | reference | encaps | 3504.711133 | 334.722200 | 10.470507 | 30735.670767 | 3267.557400 | 9.406314 |  |  |  |
| kem | kem-07 | BRQC | BRQC-256 | Reference_Implementation | reference | decaps | 52597.523633 | 1079.254300 | 48.735061 | 448306.439167 | 15433.712489 | 29.047220 |  |  |  |
| kem | kem-07 | BRQC | BRQC-256 | Reference_Implementation | reference | end_to_end | 57780.862633 | 1607.473600 | 35.945139 | 493514.330667 | 20646.352333 | 23.903221 |  |  |  |
| kem | kem-07 | BRQC | BRQC-512 | Reference_Implementation | reference | keygen | 3495.600033 | 545.219300 | 6.411365 | 67684.642000 | 4657.159244 | 14.533461 |  |  |  |
| kem | kem-07 | BRQC | BRQC-512 | Reference_Implementation | reference | encaps | 7213.919433 | 916.051467 | 7.875015 | 145367.933400 | 7496.682422 | 19.390969 |  |  |  |
| kem | kem-07 | BRQC | BRQC-512 | Reference_Implementation | reference | decaps | 138270.777667 | 4167.601400 | 33.177544 | 2920978.501400 | 43449.487478 | 67.226996 |  |  |  |
| kem | kem-07 | BRQC | BRQC-512 | Reference_Implementation | reference | end_to_end | 148980.297133 | 5628.872167 | 26.467167 | 3134031.076800 | 55603.329144 | 56.364091 |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C128 | Reference_Implementation | reference | keygen | 34.365300 | 23.105100 | 1.487347 | 213.438900 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C128 | Reference_Implementation | reference | encaps | 38.567933 | 23.011578 | 1.676023 | 251.515400 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C128 | Reference_Implementation | reference | decaps | 45.955567 | 27.470856 | 1.672884 | 290.891667 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C128 | Reference_Implementation | reference | end_to_end | 118.888800 | 73.587533 | 1.615611 | 755.845967 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C256 | Reference_Implementation | reference | keygen | 86.023567 | 76.335711 | 1.126911 | 451.736133 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C256 | Reference_Implementation | reference | encaps | 88.826467 | 79.942600 | 1.111128 | 490.561100 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C256 | Reference_Implementation | reference | decaps | 102.947233 | 99.649944 | 1.033089 | 569.931967 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C256 | Reference_Implementation | reference | end_to_end | 277.797267 | 255.928256 | 1.085450 | 1512.229200 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C512 | Reference_Implementation | reference | keygen | 281.483300 | 126.853267 | 2.218968 | 1519.101300 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C512 | Reference_Implementation | reference | encaps | 285.434733 | 130.813911 | 2.181991 | 1611.063867 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C512 | Reference_Implementation | reference | decaps | 325.873600 | 163.740267 | 1.990186 | 1853.129167 |  |  |  |  |  |
| kem | kem-08 | BW-KEM | BW_KEM_C512 | Reference_Implementation | reference | end_to_end | 892.791633 | 421.407444 | 2.118595 | 4983.294333 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah128 | Reference_Implementation | reference | keygen | 34.159733 | 23.127756 | 1.477002 | 218.070767 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah128 | Reference_Implementation | reference | encaps | 45.223700 | 30.655600 | 1.475218 | 294.974933 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah128 | Reference_Implementation | reference | decaps | 49.772300 | 34.959722 | 1.423704 | 338.261100 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah128 | Reference_Implementation | reference | end_to_end | 129.155733 | 88.743078 | 1.455389 | 851.306800 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah256 | Reference_Implementation | reference | keygen | 89.900000 | 82.714378 | 1.086873 | 584.180500 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah256 | Reference_Implementation | reference | encaps | 103.218067 | 99.219011 | 1.040305 | 696.697433 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah256 | Reference_Implementation | reference | decaps | 113.769400 | 112.771322 | 1.008850 | 783.384733 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah256 | Reference_Implementation | reference | end_to_end | 306.887467 | 294.704711 | 1.041339 | 2064.262667 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah384 | Reference_Implementation | reference | keygen | 274.552733 | 157.011067 | 1.748620 | 1695.645800 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah384 | Reference_Implementation | reference | encaps | 298.045867 | 179.781456 | 1.657823 | 1851.020833 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah384 | Reference_Implementation | reference | decaps | 321.283333 | 200.375889 | 1.603403 | 2027.600033 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah384 | Reference_Implementation | reference | end_to_end | 893.881933 | 537.168411 | 1.664063 | 5574.266667 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah512 | Reference_Implementation | reference | keygen | 452.347233 | 215.457422 | 2.099474 | 2748.573533 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah512 | Reference_Implementation | reference | encaps | 479.399967 | 238.654644 | 2.008760 | 2933.781933 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah512 | Reference_Implementation | reference | decaps | 501.587533 | 262.932411 | 1.907667 | 3176.134567 |  |  |  |  |  |
| kem | kem-09 | CheetahKEM | Cheetah512 | Reference_Implementation | reference | end_to_end | 1433.334733 | 717.044478 | 1.998948 | 8858.490033 |  |  |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-128 | Reference_Implementation | reference | keygen | 2708.959700 | 264.187567 | 10.253926 | 45911.619522 | 1893.609644 | 24.245556 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-128 | Reference_Implementation | reference | encaps | 4860.293167 | 418.529200 | 11.612793 | 89726.434826 | 3322.471733 | 27.005929 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-128 | Reference_Implementation | reference | decaps | 26729.112500 | 1098.719400 | 24.327515 | 543305.243043 | 12419.898611 | 43.744741 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-128 | Reference_Implementation | reference | end_to_end | 34298.365367 | 1781.436167 | 19.253210 | 678943.297391 | 17635.979989 | 38.497622 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-256 | Reference_Implementation | reference | keygen | 9227.670833 | 476.973567 | 19.346294 | 161359.651125 | 4379.694000 | 36.842677 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-256 | Reference_Implementation | reference | encaps | 12176.449933 | 734.500000 | 16.577876 | 236249.020750 | 6587.038478 | 35.865742 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-256 | Reference_Implementation | reference | decaps | 75365.587467 | 1975.192933 | 38.156064 | 1612598.131250 | 25298.298122 | 63.743344 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-256 | Reference_Implementation | reference | end_to_end | 96769.708233 | 3186.666500 | 30.367065 | 2010206.803125 | 36265.030600 | 55.430997 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-512 | Reference_Implementation | reference | keygen | 34869.895867 | 1447.080667 | 24.096719 | 290737.466800 | 20190.107011 | 14.399996 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-512 | Reference_Implementation | reference | encaps | 51116.447233 | 2216.350033 | 23.063346 | 423248.091800 | 28423.058356 | 14.891012 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-512 | Reference_Implementation | reference | decaps | 292129.722200 | 6566.579233 | 44.487352 | 2599446.751200 | 107927.121400 | 24.085204 |  |  |  |
| kem | kem-10 | C-Multi-UR-AG | CMultiURAG-512 | Reference_Implementation | reference | end_to_end | 378116.065300 | 10230.009933 | 36.961456 | 3313432.309800 | 156540.286767 | 21.166643 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-128 | Reference_Implementation | reference | keygen | 208.822167 | 16.142200 | 12.936413 | 1207.834800 | 355.437578 | 3.398163 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-128 | Reference_Implementation | reference | encaps | 214.131967 | 15.437467 | 13.870926 | 1209.177667 | 379.500433 | 3.186235 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-128 | Reference_Implementation | reference | decaps | 224.758300 | 15.210189 | 14.776825 | 1231.720800 | 403.011978 | 3.056288 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-128 | Reference_Implementation | reference | end_to_end | 647.712433 | 46.789856 | 13.843010 | 3648.733267 | 1137.949989 | 3.206409 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-256 | Reference_Implementation | reference | keygen | 822.798500 | 42.021733 | 19.580309 | 4617.115300 | 1352.326889 | 3.414201 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-256 | Reference_Implementation | reference | encaps | 900.276300 | 38.722700 | 23.249316 | 4631.818033 | 1391.400444 | 3.328889 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-256 | Reference_Implementation | reference | decaps | 912.243167 | 39.088456 | 23.337918 | 4679.604133 | 1431.870356 | 3.268176 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-256 | Reference_Implementation | reference | end_to_end | 2635.317967 | 119.832889 | 21.991608 | 13928.537467 | 4175.597689 | 3.335699 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-384 | Reference_Implementation | reference | keygen | 490.606867 | 51.255589 | 9.571773 | 2825.065267 | 943.675011 | 2.993685 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-384 | Reference_Implementation | reference | encaps | 509.879200 | 53.226400 | 9.579442 | 2938.120833 | 1060.212033 | 2.771258 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-384 | Reference_Implementation | reference | decaps | 529.777700 | 57.383844 | 9.232175 | 3081.818100 | 1187.238489 | 2.595787 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-384 | Reference_Implementation | reference | end_to_end | 1530.263767 | 161.865833 | 9.453902 | 8845.004200 | 3191.125533 | 2.771751 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-512 | Reference_Implementation | reference | keygen | 828.518033 | 80.539400 | 10.287115 | 4890.050067 | 1569.881011 | 3.114918 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-512 | Reference_Implementation | reference | encaps | 869.125067 | 76.919422 | 11.299163 | 5044.099967 | 1720.041689 | 2.932545 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-512 | Reference_Implementation | reference | decaps | 882.016733 | 83.276811 | 10.591385 | 5221.701500 | 1887.254189 | 2.766825 |  |  |  |
| kem | kem-11 | COMPASS-KEM | COMPASS-KEM-512 | Reference_Implementation | reference | end_to_end | 2579.659833 | 240.735633 | 10.715737 | 15155.851533 | 5177.176889 | 2.927436 |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-257-512 | Reference_Implementation | reference | keygen | 2750.841600 | 2431.598633 | 1.131289 | 13050.612467 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-257-512 | Reference_Implementation | reference | encaps | 7.598567 | 5.998622 | 1.266719 | 55.070767 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-257-512 | Reference_Implementation | reference | decaps | 30.823733 | 27.257433 | 1.130838 | 302.068033 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-257-512 | Reference_Implementation | reference | end_to_end | 2789.263900 | 2464.854689 | 1.131614 | 13407.751267 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-3329-2048 | Reference_Implementation | reference | keygen | 598945.988389 | 391343.194367 | 1.530488 | 5499029.072667 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-3329-2048 | Reference_Implementation | reference | encaps | 2334.299056 | 439.604067 | 5.310003 | 15684.652667 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-3329-2048 | Reference_Implementation | reference | decaps | 18106.071722 | 1290.777800 | 14.027257 | 101973.597333 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-3329-2048 | Reference_Implementation | reference | end_to_end | 619386.359167 | 393073.576233 | 1.575752 | 5616687.322667 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-769-1024 | Reference_Implementation | reference | keygen | 12897.787433 | 11999.999111 | 1.074816 | 53220.187533 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-769-1024 | Reference_Implementation | reference | encaps | 9.769533 | 9.299967 | 1.050491 | 93.107067 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-769-1024 | Reference_Implementation | reference | decaps | 50.994467 | 46.896789 | 1.087377 | 602.115300 |  |  |  |  |  |
| kem | kem-12 | CTL Algorithm | CTL-769-1024 | Reference_Implementation | reference | end_to_end | 12958.551433 | 12056.195867 | 1.074846 | 53915.409900 |  |  |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | Reference_Implementation | reference | keygen | 28.713867 | 10.875022 | 2.640350 | 141.583367 | 62.274044 | 2.273553 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | Reference_Implementation | reference | encaps | 34.520800 | 10.261089 | 3.364243 | 171.762467 | 76.839278 | 2.235347 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | Reference_Implementation | reference | decaps | 39.797167 | 10.352733 | 3.844122 | 196.208333 | 94.369967 | 2.079140 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-128 | Reference_Implementation | reference | end_to_end | 103.031833 | 31.488844 | 3.272011 | 509.554167 | 233.483289 | 2.182401 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | Reference_Implementation | reference | keygen | 86.162500 | 29.290822 | 2.941621 | 415.741867 | 178.331500 | 2.331287 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | Reference_Implementation | reference | encaps | 98.922100 | 26.126356 | 3.786295 | 456.897167 | 196.874078 | 2.320758 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | Reference_Implementation | reference | decaps | 95.111167 | 26.257889 | 3.622194 | 490.790367 | 227.100033 | 2.161120 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-256 | Reference_Implementation | reference | end_to_end | 280.195767 | 81.675067 | 3.430616 | 1363.429400 | 602.305611 | 2.263684 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | Reference_Implementation | reference | keygen | 274.604200 | 47.398167 | 5.793562 | 1506.347133 | 484.861656 | 3.106757 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | Reference_Implementation | reference | encaps | 283.784733 | 48.870833 | 5.806832 | 1596.687500 | 520.219889 | 3.069255 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | Reference_Implementation | reference | decaps | 306.794467 | 52.453244 | 5.848913 | 1703.774967 | 595.323100 | 2.861933 |  |  |  |
| kem | kem-13 | DKEM (Ding Key Encapsulation) | DKEM-512 | Reference_Implementation | reference | end_to_end | 865.183400 | 148.722244 | 5.817444 | 4806.809600 | 1600.404644 | 3.003496 |  |  |  |
| kem | kem-14 | DTRU | DTRU-1024 | Reference_Implementation | reference | keygen | 39.611133 | 33.864289 | 1.169702 | 206.968067 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1024 | Reference_Implementation | reference | encaps | 26.059600 | 18.392100 | 1.416891 | 149.279133 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1024 | Reference_Implementation | reference | decaps | 51.152867 | 40.512933 | 1.262631 | 286.373600 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1024 | Reference_Implementation | reference | end_to_end | 116.823600 | 92.769322 | 1.259291 | 642.620800 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1024-PACK_PK | Reference_Implementation | reference | keygen | 41.107100 | 40.024044 | 1.027060 | 213.361067 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1024-PACK_PK | Reference_Implementation | reference | encaps | 30.152900 | 26.160144 | 1.152627 | 174.187533 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1024-PACK_PK | Reference_Implementation | reference | decaps | 54.909633 | 51.885133 | 1.058292 | 312.955633 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1024-PACK_PK | Reference_Implementation | reference | end_to_end | 126.169633 | 118.069322 | 1.068606 | 700.504233 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1536 | Reference_Implementation | reference | keygen | 53.834733 | 50.428222 | 1.067552 | 281.765333 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1536 | Reference_Implementation | reference | encaps | 43.727733 | 31.839789 | 1.373368 | 254.579133 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1536 | Reference_Implementation | reference | decaps | 83.270800 | 72.466656 | 1.149091 | 478.187533 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1536 | Reference_Implementation | reference | end_to_end | 180.833267 | 154.734667 | 1.168667 | 1014.532000 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1536-PACK_PK | Reference_Implementation | reference | keygen | 55.874967 | 53.928656 | 1.036090 | 283.998600 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1536-PACK_PK | Reference_Implementation | reference | encaps | 50.297067 | 39.915756 | 1.260081 | 285.780700 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1536-PACK_PK | Reference_Implementation | reference | decaps | 91.718100 | 81.820356 | 1.120969 | 504.000100 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-1536-PACK_PK | Reference_Implementation | reference | end_to_end | 197.890133 | 175.664767 | 1.126521 | 1073.779400 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-2048 | Reference_Implementation | reference | keygen | 85.895733 | 70.595344 | 1.216734 | 504.501233 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-2048 | Reference_Implementation | reference | encaps | 59.759700 | 37.205056 | 1.606225 | 357.295867 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-2048 | Reference_Implementation | reference | decaps | 115.641633 | 85.527800 | 1.352094 | 684.944367 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-2048 | Reference_Implementation | reference | end_to_end | 261.297067 | 193.328200 | 1.351572 | 1546.741467 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-2048-PACK_PK | Reference_Implementation | reference | keygen | 88.032067 | 87.455578 | 1.006592 | 503.030700 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-2048-PACK_PK | Reference_Implementation | reference | encaps | 67.958233 | 54.657867 | 1.243339 | 390.897200 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-2048-PACK_PK | Reference_Implementation | reference | decaps | 129.593033 | 112.692600 | 1.149969 | 702.942967 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-2048-PACK_PK | Reference_Implementation | reference | end_to_end | 285.583333 | 254.806044 | 1.120787 | 1596.870867 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-648 | Reference_Implementation | reference | keygen | 36.866800 | 27.482844 | 1.341448 | 192.238967 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-648 | Reference_Implementation | reference | encaps | 20.254133 | 12.756933 | 1.587696 | 107.663900 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-648 | Reference_Implementation | reference | decaps | 38.161100 | 28.052822 | 1.360330 | 208.151267 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-648 | Reference_Implementation | reference | end_to_end | 95.282033 | 68.292600 | 1.395203 | 508.054133 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-648-PACK_PK | Reference_Implementation | reference | keygen | 35.144300 | 33.323133 | 1.054652 | 196.480500 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-648-PACK_PK | Reference_Implementation | reference | encaps | 21.054233 | 18.078667 | 1.164590 | 121.395800 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-648-PACK_PK | Reference_Implementation | reference | decaps | 40.376367 | 35.684267 | 1.131489 | 227.197133 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-648-PACK_PK | Reference_Implementation | reference | end_to_end | 96.574900 | 87.086067 | 1.108959 | 545.073433 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-768 | Reference_Implementation | reference | keygen | 52.511000 | 32.981922 | 1.592115 | 170.986167 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-768 | Reference_Implementation | reference | encaps | 39.572267 | 17.777767 | 2.225941 | 127.198600 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-768 | Reference_Implementation | reference | decaps | 58.319433 | 36.859711 | 1.582200 | 237.279067 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-768 | Reference_Implementation | reference | end_to_end | 150.402700 | 87.619400 | 1.716546 | 535.463833 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-768-PACK_PK | Reference_Implementation | reference | keygen | 37.705567 | 43.179578 | 0.873227 | 176.295867 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-768-PACK_PK | Reference_Implementation | reference | encaps | 25.801333 | 26.956989 | 0.957130 | 144.238800 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-768-PACK_PK | Reference_Implementation | reference | decaps | 44.984767 | 51.849100 | 0.867609 | 256.909633 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-768-PACK_PK | Reference_Implementation | reference | end_to_end | 108.491667 | 121.985667 | 0.889380 | 577.444300 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-Light | Reference_Implementation | reference | keygen | 14.750000 | 13.002800 | 1.134371 | 81.005533 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-Light | Reference_Implementation | reference | encaps | 13.691667 | 10.130078 | 1.351586 | 67.006900 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-Light | Reference_Implementation | reference | decaps | 24.855467 | 21.756922 | 1.142416 | 133.005567 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-Light | Reference_Implementation | reference | end_to_end | 53.297133 | 44.889800 | 1.187288 | 281.018000 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-Prime | Reference_Implementation | reference | keygen | 1955.187533 | 1842.322256 | 1.061263 | 123942.308400 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-Prime | Reference_Implementation | reference | encaps | 32.404133 | 21.759300 | 1.489208 | 283.676300 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-Prime | Reference_Implementation | reference | decaps | 65.719500 | 47.975489 | 1.369856 | 575.895833 |  |  |  |  |  |
| kem | kem-14 | DTRU | DTRU-Prime | Reference_Implementation | reference | end_to_end | 2053.311167 | 1912.057044 | 1.073875 | 124801.880533 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT128_REF | Reference_Implementation | reference | keygen | 20.025000 | 15.452800 | 1.295882 | 97.518033 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT128_REF | Reference_Implementation | reference | encaps | 17.076333 | 12.501300 | 1.365965 | 91.936133 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT128_REF | Reference_Implementation | reference | decaps | 22.776467 | 12.929200 | 1.761630 | 124.668133 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT128_REF | Reference_Implementation | reference | end_to_end | 59.877800 | 40.883300 | 1.464603 | 314.122300 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT256_REF | Reference_Implementation | reference | keygen | 49.908367 | 29.830533 | 1.673063 | 278.327867 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT256_REF | Reference_Implementation | reference | encaps | 34.448567 | 20.155533 | 1.709137 | 215.792933 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT256_REF | Reference_Implementation | reference | decaps | 50.808367 | 21.377800 | 2.376688 | 322.593100 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT256_REF | Reference_Implementation | reference | end_to_end | 135.165300 | 71.363867 | 1.894030 | 816.713900 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT512_REF | Reference_Implementation | reference | keygen | 184.970933 | 101.263867 | 1.826623 | 1242.693167 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT512_REF | Reference_Implementation | reference | encaps | 116.861033 | 69.365267 | 1.684720 | 782.755467 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT512_REF | Reference_Implementation | reference | decaps | 153.143067 | 74.058267 | 2.067873 | 1120.426333 |  |  |  |  |  |
| kem | kem-15 | FLIT | FLIT512_REF | Reference_Implementation | reference | end_to_end | 454.975033 | 244.687400 | 1.859413 | 3145.874967 |  |  |  |  |  |
| kem | kem-16 | HARE | HARE-128-kr | Reference_Implementation | reference | keygen | 770.261033 | 66.684667 | 11.550797 | 3265.740367 | 564.057344 | 5.789731 |  |  |  |
| kem | kem-16 | HARE | HARE-128-kr | Reference_Implementation | reference | encaps | 1639.274967 | 253.903256 | 6.456298 | 7316.144367 | 1925.852344 | 3.798912 |  |  |  |
| kem | kem-16 | HARE | HARE-128-kr | Reference_Implementation | reference | decaps | 2509.998667 | 446.068000 | 5.626942 | 12241.590400 | 4098.934289 | 2.986530 |  |  |  |
| kem | kem-16 | HARE | HARE-128-kr | Reference_Implementation | reference | end_to_end | 4919.534667 | 766.655922 | 6.416874 | 22823.475133 | 6588.843978 | 3.463957 |  |  |  |
| kem | kem-16 | HARE | HARE-256-kr | Reference_Implementation | reference | keygen | 3115.490233 | 209.846800 | 14.846499 | 15145.277833 | 2202.599078 | 6.876094 |  |  |  |
| kem | kem-16 | HARE | HARE-256-kr | Reference_Implementation | reference | encaps | 6477.841600 | 689.389822 | 9.396486 | 32648.465233 | 6698.644522 | 4.873891 |  |  |  |
| kem | kem-16 | HARE | HARE-256-kr | Reference_Implementation | reference | decaps | 10036.743067 | 1330.396756 | 7.544173 | 58929.791667 | 20020.956033 | 2.943405 |  |  |  |
| kem | kem-16 | HARE | HARE-256-kr | Reference_Implementation | reference | end_to_end | 19630.074900 | 2229.633378 | 8.804172 | 106723.534733 | 28922.199633 | 3.690021 |  |  |  |
| kem | kem-16 | HARE | HARE-384-kr | Reference_Implementation | reference | keygen | 9420.004133 | 567.764344 | 16.591398 | 48373.220933 | 6472.770900 | 7.473341 |  |  |  |
| kem | kem-16 | HARE | HARE-384-kr | Reference_Implementation | reference | encaps | 19417.943167 | 1700.307433 | 11.420254 | 100856.505700 | 17110.825922 | 5.894310 |  |  |  |
| kem | kem-16 | HARE | HARE-384-kr | Reference_Implementation | reference | decaps | 29463.386133 | 3066.202322 | 9.609081 | 160130.984833 | 34586.022833 | 4.629933 |  |  |  |
| kem | kem-16 | HARE | HARE-384-kr | Reference_Implementation | reference | end_to_end | 58301.333433 | 5334.274100 | 10.929572 | 309360.711467 | 58169.619656 | 5.318252 |  |  |  |
| kem | kem-16 | HARE | HARE-512-kr | Reference_Implementation | reference | keygen | 22599.587433 | 1387.110211 | 16.292568 | 103704.293348 | 14533.710133 | 7.135432 |  |  |  |
| kem | kem-16 | HARE | HARE-512-kr | Reference_Implementation | reference | encaps | 45063.022233 | 3622.890678 | 12.438416 | 214203.502000 | 35891.813933 | 5.968032 |  |  |  |
| kem | kem-16 | HARE | HARE-512-kr | Reference_Implementation | reference | decaps | 67829.419400 | 6191.681911 | 10.954926 | 352829.387739 | 84791.735256 | 4.161129 |  |  |  |
| kem | kem-16 | HARE | HARE-512-kr | Reference_Implementation | reference | end_to_end | 135492.029067 | 11201.682800 | 12.095685 | 670737.183087 | 135217.259322 | 4.960441 |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | Reference_Implementation | reference | keygen | 36682.415400 | 15269.598567 | 2.402317 | 179018.202767 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | Reference_Implementation | reference | encaps | 1991.433400 | 1882.298600 | 1.057980 | 9869.180533 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | Reference_Implementation | reference | decaps | 30529.443133 | 15776.013767 | 1.935181 | 164752.433433 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | Reference_Implementation | reference | end_to_end | 69203.291933 | 32927.910933 | 2.101661 | 353639.816733 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | Reference_Implementation | reference | keygen | 82524.952867 | 33712.856767 | 2.447878 | 392106.210700 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | Reference_Implementation | reference | encaps | 5975.800033 | 5816.637533 | 1.027363 | 29267.043700 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | Reference_Implementation | reference | decaps | 63701.563800 | 36152.594367 | 1.762019 | 350862.194000 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | Reference_Implementation | reference | end_to_end | 152202.316700 | 75682.088667 | 2.011074 | 772235.448400 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | Reference_Implementation | reference | keygen | 156159.168200 | 59010.077733 | 2.646314 | 697967.809333 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | Reference_Implementation | reference | encaps | 12284.616467 | 11983.352767 | 1.025140 | 62742.479250 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | Reference_Implementation | reference | decaps | 108103.922200 | 64155.737567 | 1.685023 | 594808.632250 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | Reference_Implementation | reference | end_to_end | 276547.706867 | 135149.168067 | 2.046241 | 1355518.920833 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | Reference_Implementation | reference | keygen | 844166.954455 | 335842.837333 | 2.513577 | 7009573.114667 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | Reference_Implementation | reference | encaps | 81791.318182 | 81356.230467 | 1.005348 | 446668.431000 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | Reference_Implementation | reference | decaps | 442780.295455 | 290636.845833 | 1.523483 | 2557237.515333 |  |  |  |  |  |
| kem | kem-17 | Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | Reference_Implementation | reference | end_to_end | 1368738.568091 | 707835.913633 | 1.933695 | 10013479.061000 |  |  |  |  |  |
| kem | kem-18 | LoongKEM | Loong128 | Reference_Implementation | reference | keygen | 878.377767 | 546.611200 | 1.606952 | 5013.975000 | 1814.452300 | 2.763355 |  |  |  |
| kem | kem-18 | LoongKEM | Loong128 | Reference_Implementation | reference | encaps | 885.440200 | 554.599100 | 1.596541 | 5146.405567 | 1941.550433 | 2.650668 |  |  |  |
| kem | kem-18 | LoongKEM | Loong128 | Reference_Implementation | reference | decaps | 895.342900 | 566.645878 | 1.580075 | 5354.255567 | 2108.518533 | 2.539345 |  |  |  |
| kem | kem-18 | LoongKEM | Loong128 | Reference_Implementation | reference | end_to_end | 2659.160867 | 1667.856178 | 1.594359 | 15514.636133 | 5864.521267 | 2.645508 |  |  |  |
| kem | kem-18 | LoongKEM | Loong256 | Reference_Implementation | reference | keygen | 2028.301400 | 1139.934200 | 1.779314 | 11066.282000 | 4171.767156 | 2.652661 |  |  |  |
| kem | kem-18 | LoongKEM | Loong256 | Reference_Implementation | reference | encaps | 2020.754200 | 1163.944400 | 1.736126 | 11296.231900 | 4441.878711 | 2.543120 |  |  |  |
| kem | kem-18 | LoongKEM | Loong256 | Reference_Implementation | reference | decaps | 2062.680567 | 1194.602778 | 1.726666 | 11661.740367 | 4792.009289 | 2.433581 |  |  |  |
| kem | kem-18 | LoongKEM | Loong256 | Reference_Implementation | reference | end_to_end | 6111.736167 | 3498.481378 | 1.746968 | 34024.254267 | 13405.655156 | 2.538052 |  |  |  |
| kem | kem-18 | LoongKEM | Loong384 | Reference_Implementation | reference | keygen | 6096.168033 | 2099.917078 | 2.903052 | 34999.584633 | 11329.461067 | 3.089254 |  |  |  |
| kem | kem-18 | LoongKEM | Loong384 | Reference_Implementation | reference | encaps | 6081.545900 | 2164.945256 | 2.809099 | 35510.147200 | 11793.230567 | 3.011062 |  |  |  |
| kem | kem-18 | LoongKEM | Loong384 | Reference_Implementation | reference | decaps | 6073.455467 | 2220.341722 | 2.735370 | 36240.219567 | 12447.324978 | 2.911487 |  |  |  |
| kem | kem-18 | LoongKEM | Loong384 | Reference_Implementation | reference | end_to_end | 18251.169400 | 6485.204056 | 2.814278 | 106749.951400 | 35570.016611 | 3.001122 |  |  |  |
| kem | kem-18 | LoongKEM | Loong512 | Reference_Implementation | reference | keygen | 9949.413933 | 3685.703267 | 2.699461 | 58033.854100 | 19530.172144 | 2.971497 |  |  |  |
| kem | kem-18 | LoongKEM | Loong512 | Reference_Implementation | reference | encaps | 10021.864000 | 3775.018033 | 2.654786 | 58616.190333 | 20641.466589 | 2.839730 |  |  |  |
| kem | kem-18 | LoongKEM | Loong512 | Reference_Implementation | reference | decaps | 10023.919500 | 3895.384711 | 2.573281 | 59902.668100 | 21781.999989 | 2.750100 |  |  |  |
| kem | kem-18 | LoongKEM | Loong512 | Reference_Implementation | reference | end_to_end | 29995.197433 | 11356.106011 | 2.641328 | 176552.712533 | 61953.638722 | 2.849755 |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L1 | Reference_Implementation | reference | keygen | 13.745733 | 8.937467 | 1.537990 | 216.101433 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L1 | Reference_Implementation | reference | encaps | 25.922233 | 16.730567 | 1.549394 | 422.836133 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L1 | Reference_Implementation | reference | decaps | 32.898633 | 21.180567 | 1.553246 | 477.198700 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L1 | Reference_Implementation | reference | end_to_end | 72.566600 | 46.848600 | 1.548960 | 1116.136267 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L2 | Reference_Implementation | reference | keygen | 38.537433 | 32.834667 | 1.173681 | 1088.473633 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L2 | Reference_Implementation | reference | encaps | 59.108433 | 49.826433 | 1.186287 | 1589.438733 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L2 | Reference_Implementation | reference | decaps | 76.986100 | 65.994400 | 1.166555 | 1933.590267 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L2 | Reference_Implementation | reference | end_to_end | 174.631967 | 148.655500 | 1.174743 | 4611.502633 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L3 | Reference_Implementation | reference | keygen | 79.768033 | 71.743067 | 1.111857 | 2352.822100 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L3 | Reference_Implementation | reference | encaps | 108.343033 | 97.077867 | 1.116043 | 3059.825033 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L3 | Reference_Implementation | reference | decaps | 130.179167 | 115.873700 | 1.123457 | 3560.215233 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L3 | Reference_Implementation | reference | end_to_end | 318.290233 | 284.694633 | 1.118006 | 8972.862367 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L4 | Reference_Implementation | reference | keygen | 139.883367 | 128.070833 | 1.092234 | 4545.376367 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L4 | Reference_Implementation | reference | encaps | 195.198567 | 182.730433 | 1.068232 | 5992.738933 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L4 | Reference_Implementation | reference | decaps | 234.063867 | 226.316733 | 1.034231 | 7126.230400 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SHAKE-L4 | Reference_Implementation | reference | end_to_end | 569.145800 | 537.118000 | 1.059629 | 17664.345700 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L1 | Reference_Implementation | reference | keygen | 44.007067 | 26.848633 | 1.639080 | 237.209767 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L1 | Reference_Implementation | reference | encaps | 71.927800 | 44.098667 | 1.631065 | 376.845867 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L1 | Reference_Implementation | reference | decaps | 83.731933 | 45.672233 | 1.833323 | 428.007100 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L1 | Reference_Implementation | reference | end_to_end | 199.666800 | 116.619533 | 1.712121 | 1042.062733 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L2 | Reference_Implementation | reference | keygen | 147.512533 | 88.904200 | 1.659230 | 1283.609767 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L2 | Reference_Implementation | reference | encaps | 179.252733 | 112.280433 | 1.596473 | 1704.576400 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L2 | Reference_Implementation | reference | decaps | 190.190200 | 129.430567 | 1.469438 | 2025.941633 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L2 | Reference_Implementation | reference | end_to_end | 516.955467 | 330.615200 | 1.563617 | 5014.127800 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L3 | Reference_Implementation | reference | keygen | 235.130600 | 101.691667 | 2.312191 | 2467.165267 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L3 | Reference_Implementation | reference | encaps | 271.945733 | 133.226300 | 2.041232 | 3016.980533 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L3 | Reference_Implementation | reference | decaps | 290.073533 | 153.556900 | 1.889030 | 3529.313933 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L3 | Reference_Implementation | reference | end_to_end | 797.149867 | 388.474867 | 2.051999 | 9013.459733 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L4 | Reference_Implementation | reference | keygen | 528.801467 | 174.388900 | 3.032311 | 5748.972200 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L4 | Reference_Implementation | reference | encaps | 592.179200 | 229.445933 | 2.580910 | 6949.233267 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L4 | Reference_Implementation | reference | decaps | 630.024833 | 266.940233 | 2.360172 | 8111.397300 |  |  |  |  |  |
| kem | kem-19 | Lore | Lore-SM3-L4 | Reference_Implementation | reference | end_to_end | 1751.005500 | 670.775067 | 2.610421 | 20809.602767 |  |  |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-128 | Reference_Implementation | reference | keygen | 2841.090300 | 239.970378 | 11.839338 | 24721.152767 | 1476.956044 | 16.737907 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-128 | Reference_Implementation | reference | encaps | 3712.062367 | 323.267056 | 11.482959 | 37172.768033 | 1794.302811 | 20.717110 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-128 | Reference_Implementation | reference | decaps | 3869.945833 | 383.281400 | 10.096879 | 37399.433300 | 2095.962044 | 17.843564 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-128 | Reference_Implementation | reference | end_to_end | 10423.098500 | 946.518833 | 11.012035 | 99293.354100 | 5367.220900 | 18.499957 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-192 | Reference_Implementation | reference | keygen | 7632.837500 | 586.345867 | 13.017637 | 75258.423600 | 4141.067056 | 18.173679 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-192 | Reference_Implementation | reference | encaps | 8345.141733 | 713.509233 | 11.695913 | 81769.373600 | 3987.860200 | 20.504574 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-192 | Reference_Implementation | reference | decaps | 8398.194400 | 810.310700 | 10.364166 | 83080.663967 | 4384.793067 | 18.947454 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-192 | Reference_Implementation | reference | end_to_end | 24376.173633 | 2110.165800 | 11.551781 | 240108.461167 | 12513.720322 | 19.187616 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-256 | Reference_Implementation | reference | keygen | 16285.520800 | 1266.924133 | 12.854377 | 147143.459633 | 7570.211167 | 19.437167 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-256 | Reference_Implementation | reference | encaps | 18614.225167 | 1394.081456 | 13.352322 | 184563.643067 | 8690.349444 | 21.237770 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-256 | Reference_Implementation | reference | decaps | 18735.029167 | 1549.457789 | 12.091345 | 184911.041667 | 9138.252767 | 20.234836 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-256 | Reference_Implementation | reference | end_to_end | 53634.775133 | 4210.463378 | 12.738450 | 516618.144367 | 25398.813378 | 20.340247 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-384 | Reference_Implementation | reference | keygen | 36859.704133 | 2489.502744 | 14.806051 | 344315.014333 | 15288.212089 | 22.521601 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-384 | Reference_Implementation | reference | encaps | 50693.158300 | 3576.186056 | 14.175202 | 672873.666889 | 22922.437944 | 29.354367 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-384 | Reference_Implementation | reference | decaps | 50413.155600 | 3922.031489 | 12.853838 | 672981.551333 | 24367.659767 | 27.617816 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-384 | Reference_Implementation | reference | end_to_end | 137966.018033 | 9987.720289 | 13.813564 | 1690170.232556 | 62578.309800 | 27.008883 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-512 | Reference_Implementation | reference | keygen | 66007.019300 | 4563.041167 | 14.465576 | 618390.380250 | 27465.636889 | 22.515057 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-512 | Reference_Implementation | reference | encaps | 66226.865300 | 8030.465267 | 8.246952 | 630489.562750 | 41264.090356 | 15.279376 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-512 | Reference_Implementation | reference | decaps | 66766.133333 | 8553.730133 | 7.805499 | 638409.682750 | 44106.851422 | 14.474161 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-512 | Reference_Implementation | reference | end_to_end | 199000.017933 | 21147.236567 | 9.410214 | 1887289.625750 | 112836.578667 | 16.725867 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | Reference_Implementation | reference | keygen | 2670.027933 | 252.483244 | 10.575070 | 24437.198567 | 1725.712556 | 14.160643 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | Reference_Implementation | reference | encaps | 3734.201400 | 337.272678 | 11.071758 | 36950.922267 | 1819.051833 | 20.313287 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | Reference_Implementation | reference | decaps | 3837.112533 | 392.756056 | 9.769709 | 37048.941767 | 2135.534189 | 17.348794 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-128 | Reference_Implementation | reference | end_to_end | 10241.341867 | 982.511978 | 10.423631 | 98437.062600 | 5680.298578 | 17.329558 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | Reference_Implementation | reference | keygen | 7647.141567 | 598.260656 | 12.782291 | 75710.440333 | 4855.348633 | 15.593204 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | Reference_Implementation | reference | encaps | 8372.147233 | 714.050922 | 11.724860 | 82078.488900 | 4030.759744 | 20.363032 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | Reference_Implementation | reference | decaps | 8418.901467 | 799.402767 | 10.531489 | 82158.983400 | 4461.512489 | 18.415052 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-192 | Reference_Implementation | reference | end_to_end | 24438.190267 | 2111.714344 | 11.572678 | 239947.912633 | 13347.620867 | 17.976830 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | Reference_Implementation | reference | keygen | 16490.366567 | 1249.363856 | 13.199010 | 146089.073767 | 9137.091622 | 15.988575 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | Reference_Implementation | reference | encaps | 18803.083267 | 1393.081011 | 13.497480 | 183374.469467 | 8736.622189 | 20.989172 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | Reference_Implementation | reference | decaps | 18984.744367 | 1540.907422 | 12.320496 | 183898.016933 | 9161.651878 | 20.072583 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-256 | Reference_Implementation | reference | end_to_end | 54278.194200 | 4183.352289 | 12.974808 | 513361.560167 | 27035.365689 | 18.988519 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | Reference_Implementation | reference | keygen | 37426.540400 | 3233.813467 | 11.573500 | 360950.112500 | 22327.531511 | 16.166145 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | Reference_Implementation | reference | encaps | 45720.058333 | 2904.928289 | 15.738791 | 571092.200300 | 18512.031467 | 30.849786 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | Reference_Implementation | reference | decaps | 46364.652833 | 3092.171800 | 14.994203 | 574089.175200 | 19428.155111 | 29.549341 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-384 | Reference_Implementation | reference | end_to_end | 129511.251567 | 9230.913556 | 14.030166 | 1506131.488000 | 60267.718089 | 24.990684 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | Reference_Implementation | reference | keygen | 71981.337533 | 7353.926867 | 9.788150 | 623989.829000 | 48434.456511 | 12.883180 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | Reference_Implementation | reference | encaps | 65163.355500 | 5119.030044 | 12.729629 | 610295.268889 | 27167.226411 | 22.464394 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | Reference_Implementation | reference | decaps | 70432.120900 | 5320.261589 | 13.238470 | 610775.398556 | 28088.437956 | 21.744726 |  |  |  |
| kem | kem-20 | MAMBA-Frost | MAMBA-Frost-CC-512 | Reference_Implementation | reference | end_to_end | 207576.813933 | 17793.218500 | 11.666063 | 1845060.496444 | 103690.120878 | 17.793985 |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-128 | Reference_Implementation | reference | keygen | 21.569400 | 14.226267 | 1.516167 | 243.897300 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-128 | Reference_Implementation | reference | encaps | 35.504100 | 25.106833 | 1.414121 | 373.352833 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-128 | Reference_Implementation | reference | decaps | 40.815300 | 27.012467 | 1.510980 | 469.833333 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-128 | Reference_Implementation | reference | end_to_end | 97.888800 | 66.345567 | 1.475438 | 1087.083467 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-192 | Reference_Implementation | reference | keygen | 43.625033 | 48.304033 | 0.903134 | 569.356867 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-192 | Reference_Implementation | reference | encaps | 62.427733 | 74.434667 | 0.838692 | 750.800100 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-192 | Reference_Implementation | reference | decaps | 68.698600 | 79.525067 | 0.863861 | 887.159733 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-192 | Reference_Implementation | reference | end_to_end | 174.751367 | 202.263767 | 0.863978 | 2207.316700 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-256 | Reference_Implementation | reference | keygen | 73.327733 | 75.476433 | 0.971532 | 959.266700 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-256 | Reference_Implementation | reference | encaps | 97.316667 | 106.386200 | 0.914749 | 1188.144400 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-256 | Reference_Implementation | reference | decaps | 102.401400 | 110.534633 | 0.926419 | 1362.955633 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-256 | Reference_Implementation | reference | end_to_end | 273.045800 | 292.397267 | 0.933818 | 3510.366733 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-384 | Reference_Implementation | reference | keygen | 196.091733 | 191.654167 | 1.023154 | 2799.093000 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-384 | Reference_Implementation | reference | encaps | 267.318100 | 233.500033 | 1.144831 | 3188.176333 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-384 | Reference_Implementation | reference | decaps | 242.137500 | 236.383333 | 1.024343 | 3476.704067 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-384 | Reference_Implementation | reference | end_to_end | 705.547333 | 661.537533 | 1.066527 | 9463.973400 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-512 | Reference_Implementation | reference | keygen | 323.379267 | 287.495867 | 1.124814 | 4517.215400 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-512 | Reference_Implementation | reference | encaps | 368.994467 | 339.458400 | 1.087009 | 5013.327833 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-512 | Reference_Implementation | reference | decaps | 380.204100 | 343.077767 | 1.108216 | 5378.758300 |  |  |  |  |  |
| kem | kem-21 | MAMBA-Viper | MAMBA-Viper-512 | Reference_Implementation | reference | end_to_end | 1072.577833 | 970.032033 | 1.105714 | 14909.301533 |  |  |  |  |  |
| kem | kem-22 | Mithril | Mithril-128 | Reference_Implementation | reference | keygen | 47.227800 | 18.194367 | 2.595737 | 322.865267 | 103.993022 | 3.104682 |  |  |  |
| kem | kem-22 | Mithril | Mithril-128 | Reference_Implementation | reference | encaps | 51.452767 | 18.290333 | 2.813113 | 344.255533 | 109.389800 | 3.147053 |  |  |  |
| kem | kem-22 | Mithril | Mithril-128 | Reference_Implementation | reference | decaps | 56.622200 | 19.327767 | 2.929578 | 390.833200 | 130.040744 | 3.005467 |  |  |  |
| kem | kem-22 | Mithril | Mithril-128 | Reference_Implementation | reference | end_to_end | 155.302767 | 55.812467 | 2.782582 | 1057.954000 | 343.423567 | 3.080610 |  |  |  |
| kem | kem-22 | Mithril | Mithril-256 | Reference_Implementation | reference | keygen | 115.658400 | 38.011033 | 3.042759 | 868.937433 | 268.700489 | 3.233851 |  |  |  |
| kem | kem-22 | Mithril | Mithril-256 | Reference_Implementation | reference | encaps | 132.976367 | 41.876400 | 3.175449 | 1006.498667 | 309.544456 | 3.251548 |  |  |  |
| kem | kem-22 | Mithril | Mithril-256 | Reference_Implementation | reference | decaps | 156.441667 | 46.549967 | 3.360726 | 1155.862400 | 377.968489 | 3.058092 |  |  |  |
| kem | kem-22 | Mithril | Mithril-256 | Reference_Implementation | reference | end_to_end | 405.076433 | 126.437400 | 3.203771 | 3031.298500 | 956.213433 | 3.170107 |  |  |  |
| kem | kem-22 | Mithril | Mithril-512 | Reference_Implementation | reference | keygen | 363.179133 | 103.390433 | 3.512696 | 2676.130467 | 844.258267 | 3.169801 |  |  |  |
| kem | kem-22 | Mithril | Mithril-512 | Reference_Implementation | reference | encaps | 433.186067 | 116.268000 | 3.725755 | 3181.088833 | 1034.768511 | 3.074203 |  |  |  |
| kem | kem-22 | Mithril | Mithril-512 | Reference_Implementation | reference | decaps | 516.858233 | 135.369433 | 3.818131 | 3719.884700 | 1215.134744 | 3.061294 |  |  |  |
| kem | kem-22 | Mithril | Mithril-512 | Reference_Implementation | reference | end_to_end | 1313.223433 | 355.027867 | 3.698931 | 9577.104000 | 3094.161522 | 3.095218 |  |  |  |
| kem | kem-23 | Mito | Mito-1-128 | Reference_Implementation | reference | keygen | 1495.981900 | 131.909667 | 11.340957 | 7418.327733 | 1434.049078 | 5.172994 |  |  |  |
| kem | kem-23 | Mito | Mito-1-128 | Reference_Implementation | reference | encaps | 2485.665267 | 208.286067 | 11.933901 | 12224.945933 | 2328.640733 | 5.249821 |  |  |  |
| kem | kem-23 | Mito | Mito-1-128 | Reference_Implementation | reference | decaps | 3478.731967 | 313.599833 | 11.092901 | 17915.548600 | 4006.710189 | 4.471386 |  |  |  |
| kem | kem-23 | Mito | Mito-1-128 | Reference_Implementation | reference | end_to_end | 7460.379133 | 653.795567 | 11.410874 | 37558.822267 | 7769.400000 | 4.834199 |  |  |  |
| kem | kem-23 | Mito | Mito-1-256 | Reference_Implementation | reference | keygen | 5567.062500 | 270.544567 | 20.577247 | 23695.397233 | 3519.377722 | 6.732837 |  |  |  |
| kem | kem-23 | Mito | Mito-1-256 | Reference_Implementation | reference | encaps | 8708.688867 | 449.913967 | 19.356343 | 39659.102767 | 6092.321289 | 6.509687 |  |  |  |
| kem | kem-23 | Mito | Mito-1-256 | Reference_Implementation | reference | decaps | 12367.923533 | 721.968033 | 17.130846 | 58557.107000 | 11629.580589 | 5.035186 |  |  |  |
| kem | kem-23 | Mito | Mito-1-256 | Reference_Implementation | reference | end_to_end | 26643.674900 | 1442.426567 | 18.471426 | 121911.607000 | 21241.279600 | 5.739372 |  |  |  |
| kem | kem-23 | Mito | Mito-1-512 | Reference_Implementation | reference | keygen | 27532.430567 | 1003.504200 | 27.436288 | 144734.154857 | 15816.870367 | 9.150619 |  |  |  |
| kem | kem-23 | Mito | Mito-1-512 | Reference_Implementation | reference | encaps | 46406.951400 | 1664.630500 | 27.878230 | 242251.408810 | 27523.042122 | 8.801767 |  |  |  |
| kem | kem-23 | Mito | Mito-1-512 | Reference_Implementation | reference | decaps | 64142.124967 | 2626.618133 | 24.420042 | 348674.281952 | 47978.253244 | 7.267340 |  |  |  |
| kem | kem-23 | Mito | Mito-1-512 | Reference_Implementation | reference | end_to_end | 138081.506933 | 5294.752833 | 26.078933 | 735659.845619 | 91318.165733 | 8.056008 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-128 | Reference_Implementation | reference | keygen | 1374.818100 | 131.443167 | 10.459411 | 6933.877867 | 1369.564789 | 5.062833 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-128 | Reference_Implementation | reference | encaps | 2277.804200 | 204.934867 | 11.114771 | 11409.949867 | 2235.285611 | 5.104471 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-128 | Reference_Implementation | reference | decaps | 3208.090233 | 307.720867 | 10.425326 | 16687.836133 | 3779.609700 | 4.415227 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-128 | Reference_Implementation | reference | end_to_end | 6860.712533 | 644.098900 | 10.651645 | 35031.663867 | 7384.460100 | 4.743971 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-256 | Reference_Implementation | reference | keygen | 4640.734700 | 265.700033 | 17.466067 | 24511.005433 | 3276.041700 | 7.481897 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-256 | Reference_Implementation | reference | encaps | 7774.045833 | 432.051367 | 17.993337 | 41031.026467 | 5703.693433 | 7.193764 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-256 | Reference_Implementation | reference | decaps | 10842.059767 | 675.187533 | 16.057849 | 60108.516767 | 10671.956511 | 5.632380 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-256 | Reference_Implementation | reference | end_to_end | 23256.840300 | 1372.938933 | 16.939457 | 125650.548667 | 19651.691644 | 6.393880 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-512 | Reference_Implementation | reference | keygen | 26188.030533 | 938.236200 | 27.911981 | 128099.931217 | 15209.033778 | 8.422621 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-512 | Reference_Implementation | reference | encaps | 43587.470900 | 1537.743033 | 28.345094 | 215432.280957 | 26389.054644 | 8.163698 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-512 | Reference_Implementation | reference | decaps | 60893.019467 | 2372.733300 | 25.663659 | 308917.030957 | 45511.630600 | 6.787650 |  |  |  |
| kem | kem-23 | Mito | Mito-1-E-512 | Reference_Implementation | reference | end_to_end | 130668.520900 | 4848.712533 | 26.949117 | 652449.243130 | 87109.719022 | 7.489971 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-128 | Reference_Implementation | reference | keygen | 2280.934633 | 162.936200 | 13.998943 | 10224.913867 | 1762.433289 | 5.801589 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-128 | Reference_Implementation | reference | encaps | 3272.812500 | 221.461100 | 14.778273 | 14678.609733 | 2525.540367 | 5.812067 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-128 | Reference_Implementation | reference | decaps | 4321.982067 | 334.449900 | 12.922659 | 20072.690267 | 4212.637489 | 4.764875 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-128 | Reference_Implementation | reference | end_to_end | 9875.729200 | 718.847200 | 13.738287 | 44976.213867 | 8500.611144 | 5.290939 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-256 | Reference_Implementation | reference | keygen | 6875.901333 | 313.152800 | 21.957017 | 34093.612633 | 4399.681878 | 7.749109 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-256 | Reference_Implementation | reference | encaps | 9883.404200 | 509.822167 | 19.385984 | 49486.323667 | 6624.306422 | 7.470416 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-256 | Reference_Implementation | reference | decaps | 12993.349967 | 733.509733 | 17.713943 | 67701.873500 | 11680.601922 | 5.796095 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-256 | Reference_Implementation | reference | end_to_end | 29752.655500 | 1556.484700 | 19.115289 | 151281.809800 | 22704.590222 | 6.663050 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-512 | Reference_Implementation | reference | keygen | 40531.159767 | 1155.161133 | 35.087018 | 196291.597222 | 20393.169878 | 9.625360 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-512 | Reference_Implementation | reference | encaps | 61468.855500 | 1826.854233 | 33.647378 | 284865.208556 | 31000.196822 | 9.189142 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-512 | Reference_Implementation | reference | decaps | 76921.445833 | 2516.945833 | 30.561423 | 383260.599667 | 51329.400500 | 7.466688 |  |  |  |
| kem | kem-23 | Mito | Mito-2-E-512 | Reference_Implementation | reference | end_to_end | 178921.461100 | 5498.961200 | 32.537320 | 864417.405444 | 102722.767200 | 8.415052 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard128 | Reference_Implementation | reference | keygen | 83.773600 | 51.331900 | 1.631999 | 806.240300 | 247.247722 | 3.260860 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard128 | Reference_Implementation | reference | encaps | 86.166667 | 51.893000 | 1.660468 | 859.409500 | 260.174500 | 3.303204 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard128 | Reference_Implementation | reference | decaps | 94.575000 | 53.056967 | 1.782518 | 891.680567 | 275.058289 | 3.241788 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard128 | Reference_Implementation | reference | end_to_end | 264.515267 | 156.281867 | 1.692553 | 2557.330367 | 782.480511 | 3.268235 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard256 | Reference_Implementation | reference | keygen | 158.079133 | 80.944400 | 1.952935 | 2353.330500 | 472.104622 | 4.984765 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard256 | Reference_Implementation | reference | encaps | 188.776300 | 88.612567 | 2.130356 | 2559.983400 | 504.621367 | 5.073078 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard256 | Reference_Implementation | reference | decaps | 160.945967 | 83.116833 | 1.936382 | 2719.283300 | 534.422189 | 5.088268 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard256 | Reference_Implementation | reference | end_to_end | 507.801400 | 252.673800 | 2.009711 | 7632.597200 | 1511.148178 | 5.050860 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard512 | Reference_Implementation | reference | keygen | 412.390167 | 146.036100 | 2.823892 | 7108.320700 | 860.487978 | 8.260802 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard512 | Reference_Implementation | reference | encaps | 446.745900 | 160.238933 | 2.787998 | 7859.815300 | 930.913900 | 8.443117 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard512 | Reference_Implementation | reference | decaps | 441.740233 | 157.879133 | 2.797965 | 8428.148467 | 982.538411 | 8.577933 |  |  |  |
| kem | kem-24 | MORNING-Scabbard | scabbard512 | Reference_Implementation | reference | end_to_end | 1300.876300 | 464.154167 | 2.802682 | 23396.284467 | 2773.940289 | 8.434314 |  |  |  |
| kem | kem-25 | NEV | NEV_1024_1409_ICCS | Reference_Implementation | reference | keygen | 23.368033 | 14.483811 | 1.613390 | 175.281933 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_1409_ICCS | Reference_Implementation | reference | encaps | 19.234767 | 13.305600 | 1.445614 | 115.540267 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_1409_ICCS | Reference_Implementation | reference | decaps | 19.062567 | 11.372678 | 1.676172 | 139.227900 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_1409_ICCS | Reference_Implementation | reference | end_to_end | 61.665367 | 39.162089 | 1.574619 | 430.050100 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_3329_ICCS | Reference_Implementation | reference | keygen | 25.337433 | 16.216211 | 1.562476 | 190.004167 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_3329_ICCS | Reference_Implementation | reference | encaps | 24.152800 | 15.775033 | 1.531078 | 153.072333 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_3329_ICCS | Reference_Implementation | reference | decaps | 23.813933 | 13.471667 | 1.767705 | 164.245867 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_3329_ICCS | Reference_Implementation | reference | end_to_end | 73.304167 | 45.462911 | 1.612395 | 507.322367 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_769_C_ICCS | Reference_Implementation | reference | keygen | 17.834733 | 12.313378 | 1.448403 | 139.420767 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_769_C_ICCS | Reference_Implementation | reference | encaps | 15.480533 | 10.907856 | 1.419210 | 101.387433 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_769_C_ICCS | Reference_Implementation | reference | decaps | 20.641700 | 13.798556 | 1.495932 | 150.775000 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_769_C_ICCS | Reference_Implementation | reference | end_to_end | 53.956967 | 37.019789 | 1.457517 | 391.583200 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_769_ICCS | Reference_Implementation | reference | keygen | 16.770700 | 12.403789 | 1.352063 | 138.475033 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_769_ICCS | Reference_Implementation | reference | encaps | 17.158433 | 13.698122 | 1.252612 | 109.011067 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_769_ICCS | Reference_Implementation | reference | decaps | 18.370733 | 13.564344 | 1.354340 | 137.057000 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_1024_769_ICCS | Reference_Implementation | reference | end_to_end | 52.299867 | 39.666256 | 1.318498 | 384.543100 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_1409_ICCS | Reference_Implementation | reference | keygen | 55.305600 | 47.288944 | 1.169525 | 473.919333 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_1409_ICCS | Reference_Implementation | reference | encaps | 52.209767 | 39.593056 | 1.318660 | 330.561133 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_1409_ICCS | Reference_Implementation | reference | decaps | 47.347233 | 29.568989 | 1.601246 | 351.067933 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_1409_ICCS | Reference_Implementation | reference | end_to_end | 154.862600 | 116.450989 | 1.329852 | 1155.548400 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_3329_ICCS | Reference_Implementation | reference | keygen | 69.759767 | 43.652300 | 1.598078 | 509.776500 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_3329_ICCS | Reference_Implementation | reference | encaps | 63.690333 | 39.837067 | 1.598771 | 393.544567 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_3329_ICCS | Reference_Implementation | reference | decaps | 54.536067 | 27.711100 | 1.968022 | 387.505667 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_3329_ICCS | Reference_Implementation | reference | end_to_end | 187.986167 | 111.200467 | 1.690516 | 1290.826733 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_769_C_ICCS | Reference_Implementation | reference | keygen | 55.463800 | 36.371744 | 1.524915 | 432.897133 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_769_C_ICCS | Reference_Implementation | reference | encaps | 38.783367 | 31.206967 | 1.242779 | 262.233333 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_769_C_ICCS | Reference_Implementation | reference | decaps | 49.812467 | 29.073144 | 1.713350 | 361.551567 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_769_C_ICCS | Reference_Implementation | reference | end_to_end | 144.059633 | 96.651856 | 1.490500 | 1056.682033 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_769_ICCS | Reference_Implementation | reference | keygen | 55.027800 | 36.233844 | 1.518685 | 425.594400 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_769_ICCS | Reference_Implementation | reference | encaps | 44.736133 | 37.602278 | 1.189719 | 285.515233 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_769_ICCS | Reference_Implementation | reference | decaps | 42.326367 | 31.103200 | 1.360836 | 314.495800 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_2048_769_ICCS | Reference_Implementation | reference | end_to_end | 142.090300 | 104.939322 | 1.354023 | 1025.605433 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_1409_ICCS | Reference_Implementation | reference | keygen | 12.518033 | 7.870356 | 1.590529 | 87.162467 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_1409_ICCS | Reference_Implementation | reference | encaps | 10.463833 | 6.686089 | 1.565016 | 63.623600 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_1409_ICCS | Reference_Implementation | reference | decaps | 9.836133 | 5.593078 | 1.758626 | 70.136167 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_1409_ICCS | Reference_Implementation | reference | end_to_end | 32.818000 | 20.149522 | 1.628724 | 220.922233 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_3329_ICCS | Reference_Implementation | reference | keygen | 18.750000 | 12.588944 | 1.489402 | 114.859633 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_3329_ICCS | Reference_Implementation | reference | encaps | 16.663900 | 10.795811 | 1.543552 | 101.195867 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_3329_ICCS | Reference_Implementation | reference | decaps | 15.297233 | 8.333344 | 1.835666 | 103.019400 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_3329_ICCS | Reference_Implementation | reference | end_to_end | 50.711133 | 31.718100 | 1.598807 | 319.074900 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_769_C_ICCS | Reference_Implementation | reference | keygen | 10.541633 | 12.113933 | 0.870207 | 69.991700 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_769_C_ICCS | Reference_Implementation | reference | encaps | 7.019433 | 7.907489 | 0.887694 | 48.369533 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_769_C_ICCS | Reference_Implementation | reference | decaps | 9.043000 | 9.333333 | 0.968893 | 71.132067 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_769_C_ICCS | Reference_Implementation | reference | end_to_end | 26.604067 | 29.354756 | 0.906295 | 189.493300 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_769_ICCS | Reference_Implementation | reference | keygen | 9.729167 | 6.991244 | 1.391622 | 65.197367 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_769_ICCS | Reference_Implementation | reference | encaps | 8.251333 | 6.341244 | 1.301217 | 53.801367 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_769_ICCS | Reference_Implementation | reference | decaps | 8.322267 | 5.711600 | 1.457081 | 68.673667 |  |  |  |  |  |
| kem | kem-25 | NEV | NEV_512_769_ICCS | Reference_Implementation | reference | end_to_end | 26.302767 | 19.044089 | 1.381151 | 187.672400 |  |  |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-128 | Reference_Implementation | reference | keygen | 6603.783333 | 17.333333 | 380.987507 | 13165.152733 | 686.717122 | 19.171144 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-128 | Reference_Implementation | reference | encaps | 12699.076467 | 49.513667 | 256.476186 | 24294.893133 | 1743.707889 | 13.932892 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-128 | Reference_Implementation | reference | decaps | 31000.590233 | 95.083667 | 326.034862 | 83959.140333 | 3077.204622 | 27.284224 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-128 | Reference_Implementation | reference | end_to_end | 50303.450033 | 161.930667 | 310.648075 | 121419.186200 | 5507.629633 | 22.045634 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-256 | Reference_Implementation | reference | keygen | 20274.311000 | 33.791667 | 599.979604 | 36836.616767 | 1000.739789 | 36.809386 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-256 | Reference_Implementation | reference | encaps | 37285.977833 | 95.416667 | 390.770072 | 67877.412533 | 3040.156011 | 22.326950 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-256 | Reference_Implementation | reference | decaps | 74439.194467 | 202.236333 | 368.080223 | 175736.150167 | 5239.808333 | 33.538660 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-256 | Reference_Implementation | reference | end_to_end | 131999.483300 | 331.444667 | 398.254962 | 280450.179467 | 9280.704133 | 30.218632 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-384 | Reference_Implementation | reference | keygen | 69071.002700 | 89.791667 | 769.236222 | 127876.008737 | 1975.737522 | 64.723177 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-384 | Reference_Implementation | reference | encaps | 125140.544500 | 277.541333 | 450.889758 | 235095.809263 | 6293.821756 | 37.353427 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-384 | Reference_Implementation | reference | decaps | 219623.079133 | 505.375000 | 434.574483 | 464923.776526 | 10456.990322 | 44.460573 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-384 | Reference_Implementation | reference | end_to_end | 413834.626333 | 872.708000 | 474.195981 | 827895.594526 | 18726.549600 | 44.209724 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-512 | Reference_Implementation | reference | keygen | 164624.101562 | 177.902667 | 925.360504 | 318328.239750 | 3633.857856 | 87.600631 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-512 | Reference_Implementation | reference | encaps | 298121.307250 | 459.042000 | 649.442333 | 587119.865000 | 11167.040756 | 52.576137 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-512 | Reference_Implementation | reference | decaps | 498283.687438 | 947.375333 | 525.962277 | 1037147.036750 | 18268.546222 | 56.772281 |  |  |  |
| kem | kem-26 | NSS-HQC | HQC-512 | Reference_Implementation | reference | end_to_end | 961029.096250 | 1584.320000 | 606.587745 | 1942595.141500 | 33069.444833 | 58.742902 |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | Reference_Implementation | reference | keygen | 19.266633 | 20.775922 | 0.927354 | 103.681900 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | Reference_Implementation | reference | encaps | 11.790300 | 9.945444 | 1.185498 | 75.104167 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | Reference_Implementation | reference | decaps | 10.580600 | 8.261567 | 1.280701 | 76.415300 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-128 | Reference_Implementation | reference | end_to_end | 41.637533 | 38.982933 | 1.068096 | 255.201367 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | Reference_Implementation | reference | keygen | 31.041667 | 30.933767 | 1.003488 | 204.126400 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | Reference_Implementation | reference | encaps | 20.273533 | 15.209678 | 1.332936 | 169.466733 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | Reference_Implementation | reference | decaps | 18.794500 | 13.772244 | 1.364665 | 190.077800 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-256 | Reference_Implementation | reference | end_to_end | 70.109700 | 59.915689 | 1.170139 | 563.670933 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | Reference_Implementation | reference | keygen | 58.981867 | 56.409722 | 1.045598 | 345.665200 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | Reference_Implementation | reference | encaps | 44.479167 | 27.911989 | 1.593551 | 318.827833 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | Reference_Implementation | reference | decaps | 42.911133 | 26.298622 | 1.631688 | 342.544500 |  |  |  |  |  |
| kem | kem-27 | NTRE Key Encapsulation Mechanism | NTRE-512 | Reference_Implementation | reference | end_to_end | 146.372167 | 110.620333 | 1.323194 | 1007.037533 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | Reference_Implementation | reference | keygen | 66.268133 | 70.641611 | 0.938089 | 337.105567 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | Reference_Implementation | reference | encaps | 42.894400 | 31.889800 | 1.345082 | 301.475000 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | Reference_Implementation | reference | decaps | 29.279133 | 16.608822 | 1.762866 | 243.161167 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-1296 | Reference_Implementation | reference | end_to_end | 138.441667 | 119.140233 | 1.162006 | 881.741733 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | Reference_Implementation | reference | keygen | 157.277733 | 173.183411 | 0.908157 | 659.109700 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | Reference_Implementation | reference | encaps | 117.651400 | 73.242111 | 1.606335 | 751.551300 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | Reference_Implementation | reference | decaps | 92.429233 | 45.339844 | 2.038587 | 625.393067 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-2592 | Reference_Implementation | reference | end_to_end | 367.358367 | 291.765367 | 1.259088 | 2036.054067 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-648 | Reference_Implementation | reference | keygen | 28.793000 | 29.559189 | 0.974079 | 118.117933 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-648 | Reference_Implementation | reference | encaps | 15.255567 | 12.409678 | 1.229328 | 92.152833 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-648 | Reference_Implementation | reference | decaps | 12.054133 | 9.221789 | 1.307136 | 85.734700 |  |  |  |  |  |
| kem | kem-28 | OAEP-NTRU | OAEP-NTRU-648 | Reference_Implementation | reference | end_to_end | 56.102700 | 51.190656 | 1.095956 | 296.005467 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-128 | Reference_Implementation | reference | keygen | 21.537633 | 11.552756 | 1.864285 | 121.511100 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-128 | Reference_Implementation | reference | encaps | 66.577667 | 41.708789 | 1.596250 | 378.826467 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-128 | Reference_Implementation | reference | decaps | 131.862500 | 79.287922 | 1.663084 | 748.015333 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-128 | Reference_Implementation | reference | end_to_end | 219.977800 | 132.549467 | 1.659590 | 1248.352900 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-256 | Reference_Implementation | reference | keygen | 42.479067 | 22.372789 | 1.898693 | 235.658467 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-256 | Reference_Implementation | reference | encaps | 85.273633 | 58.618511 | 1.454722 | 469.304067 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-256 | Reference_Implementation | reference | decaps | 168.634667 | 109.259244 | 1.543436 | 947.569500 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-256 | Reference_Implementation | reference | end_to_end | 296.387367 | 190.250544 | 1.557879 | 1652.532033 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-512 | Reference_Implementation | reference | keygen | 81.225133 | 42.582389 | 1.907482 | 463.588933 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-512 | Reference_Implementation | reference | encaps | 159.462433 | 112.129644 | 1.422126 | 928.032033 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-512 | Reference_Implementation | reference | decaps | 318.497300 | 211.388456 | 1.506692 | 1881.270833 |  |  |  |  |  |
| kem | kem-29 | Polar-KEM | PolarKEM-512 | Reference_Implementation | reference | end_to_end | 559.184867 | 366.100489 | 1.527408 | 3272.891800 |  |  |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-128 | Reference_Implementation | reference | keygen | 19.751400 | 10.660678 | 1.852734 | 128.575067 | 57.537456 | 2.234632 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-128 | Reference_Implementation | reference | encaps | 24.797233 | 12.758767 | 1.943545 | 160.463933 | 67.163878 | 2.389140 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-128 | Reference_Implementation | reference | decaps | 30.559800 | 17.627400 | 1.733653 | 199.891767 | 92.739300 | 2.155416 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-128 | Reference_Implementation | reference | end_to_end | 75.108433 | 41.046844 | 1.829822 | 488.930767 | 217.440633 | 2.248571 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-256 | Reference_Implementation | reference | keygen | 36.467933 | 18.429133 | 1.978820 | 235.112533 | 113.307422 | 2.074997 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-256 | Reference_Implementation | reference | encaps | 49.840233 | 23.056533 | 2.161653 | 312.787633 | 136.355978 | 2.293905 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-256 | Reference_Implementation | reference | decaps | 62.045933 | 33.006433 | 1.879813 | 392.852700 | 186.448156 | 2.107035 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-256 | Reference_Implementation | reference | end_to_end | 148.354100 | 74.492100 | 1.991541 | 940.752867 | 436.111556 | 2.157138 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-512 | Reference_Implementation | reference | keygen | 121.688833 | 39.522222 | 3.078998 | 723.216800 | 267.740256 | 2.701188 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-512 | Reference_Implementation | reference | encaps | 152.010967 | 51.133367 | 2.972833 | 965.043100 | 334.712078 | 2.883204 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-512 | Reference_Implementation | reference | decaps | 184.474967 | 71.836511 | 2.567983 | 1181.391600 | 443.603656 | 2.663169 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-512 | Reference_Implementation | reference | end_to_end | 458.174767 | 162.492100 | 2.819674 | 2869.651500 | 1046.055989 | 2.743306 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-512-Star | Reference_Implementation | reference | keygen | 112.824933 | 43.207867 | 2.611213 | 786.347233 | 313.649056 | 2.507093 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-512-Star | Reference_Implementation | reference | encaps | 150.075000 | 55.127800 | 2.722311 | 1014.233333 | 375.602300 | 2.700285 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-512-Star | Reference_Implementation | reference | decaps | 180.197133 | 75.640778 | 2.382275 | 1227.766600 | 477.826433 | 2.569482 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-512-Star | Reference_Implementation | reference | end_to_end | 443.097067 | 173.976444 | 2.546880 | 3028.347167 | 1167.077789 | 2.594812 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-Light | Reference_Implementation | reference | keygen | 18.100033 | 10.801422 | 1.675708 | 120.674933 | 56.349111 | 2.141559 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-Light | Reference_Implementation | reference | encaps | 22.526200 | 12.274456 | 1.835210 | 150.465267 | 65.109744 | 2.310949 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-Light | Reference_Implementation | reference | decaps | 28.472300 | 17.167600 | 1.658490 | 187.556867 | 89.928222 | 2.085629 |  |  |  |
| kem | kem-30 | PolarLAC | POLARLAC-Light | Reference_Implementation | reference | end_to_end | 69.098533 | 40.243478 | 1.717012 | 458.697067 | 211.387078 | 2.169939 |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-1 | Reference_Implementation | reference | keygen | 50811.925000 | 49960.191833 | 1.017048 | 360911.488727 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-1 | Reference_Implementation | reference | encaps | 16764.733367 | 16068.242933 | 1.043346 | 126348.462136 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-1 | Reference_Implementation | reference | decaps | 25761.361200 | 24700.315233 | 1.042957 | 195061.369500 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-1 | Reference_Implementation | reference | end_to_end | 93338.019567 | 90728.750000 | 1.028759 | 682321.320364 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-2 | Reference_Implementation | reference | keygen | 197444.641667 | 201970.504178 | 0.977591 | 1364281.862000 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-2 | Reference_Implementation | reference | encaps | 63457.022167 | 65400.602289 | 0.970282 | 474198.375000 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-2 | Reference_Implementation | reference | decaps | 98844.356967 | 101597.633322 | 0.972900 | 739835.840833 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-2 | Reference_Implementation | reference | end_to_end | 359746.020800 | 368968.739789 | 0.975004 | 2578316.077833 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-3 | Reference_Implementation | reference | keygen | 1523199.916667 | 1578932.745856 | 0.964702 | 14176349.590000 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-3 | Reference_Implementation | reference | encaps | 531394.618333 | 532801.082911 | 0.997360 | 5212233.683000 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-3 | Reference_Implementation | reference | decaps | 811929.847167 | 817572.218556 | 0.993099 | 7978505.434000 |  |  |  |  |  |
| kem | kem-31 | QIMEN-PIKE | NGCC-3 | Reference_Implementation | reference | end_to_end | 2866524.382167 | 2929306.047322 | 0.978568 | 27367088.707000 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM128 | Reference_Implementation | reference | keygen | 6547908.458000 |  |  | 28837280.361000 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM128 | Reference_Implementation | reference | encaps | 2895.319333 |  |  | 11107.888667 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM128 | Reference_Implementation | reference | decaps | 792023.458333 |  |  | 5001321.474667 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM128 | Reference_Implementation | reference | end_to_end | 7342827.235667 |  |  | 33849709.724333 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM256 | Reference_Implementation | reference | keygen | 29687386.777667 |  |  | 189232931.826333 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM256 | Reference_Implementation | reference | encaps | 7046.416333 |  |  | 17699.556000 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM256 | Reference_Implementation | reference | decaps | 4588775.792000 |  |  | 27918862.957333 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM256 | Reference_Implementation | reference | end_to_end | 34283208.986000 |  |  | 217169494.339667 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM512 | Reference_Implementation | reference | keygen | 187076538.986333 |  |  | 1015296588.636667 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM512 | Reference_Implementation | reference | encaps | 33211.097000 |  |  | 98883.528333 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM512 | Reference_Implementation | reference | decaps | 31189769.819333 |  |  | 161987607.299667 |  |  |  |  |  |
| kem | kem-32 | Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM512 | Reference_Implementation | reference | end_to_end | 218299519.902667 |  |  | 1177383079.464667 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-128 | Reference_Implementation | reference | keygen | 80.734767 | 60.882878 | 1.326067 | 476.726233 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-128 | Reference_Implementation | reference | encaps | 87.401433 | 69.027833 | 1.266177 | 547.731933 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-128 | Reference_Implementation | reference | decaps | 141.105467 | 124.998222 | 1.128860 | 1334.448600 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-128 | Reference_Implementation | reference | end_to_end | 309.241667 | 254.908933 | 1.213146 | 2358.906767 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-192 | Reference_Implementation | reference | keygen | 173.570833 | 134.803756 | 1.287582 | 1138.411233 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-192 | Reference_Implementation | reference | encaps | 190.448500 | 149.214322 | 1.276342 | 1351.147233 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-192 | Reference_Implementation | reference | decaps | 321.857033 | 283.960611 | 1.133457 | 3860.336233 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-192 | Reference_Implementation | reference | end_to_end | 685.876367 | 567.978689 | 1.207574 | 6349.894700 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-256 | Reference_Implementation | reference | keygen | 366.077800 | 268.175411 | 1.365068 | 2242.943033 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-256 | Reference_Implementation | reference | encaps | 372.241567 | 285.493089 | 1.303855 | 2714.165367 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-256 | Reference_Implementation | reference | decaps | 645.663733 | 560.391233 | 1.152166 | 9136.248467 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-256 | Reference_Implementation | reference | end_to_end | 1383.983100 | 1114.059733 | 1.242288 | 14093.356867 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-384 | Reference_Implementation | reference | keygen | 860.184733 | 671.158378 | 1.281642 | 5264.259633 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-384 | Reference_Implementation | reference | encaps | 880.815300 | 724.861089 | 1.215150 | 5962.240233 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-384 | Reference_Implementation | reference | decaps | 1525.229200 | 1373.287522 | 1.110641 | 15175.227733 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-384 | Reference_Implementation | reference | end_to_end | 3266.229233 | 2769.306989 | 1.179439 | 26401.727600 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-512 | Reference_Implementation | reference | keygen | 2284.044467 | 1380.966644 | 1.653946 | 15399.662433 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-512 | Reference_Implementation | reference | encaps | 2298.565267 | 1421.762011 | 1.616702 | 15720.052800 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-512 | Reference_Implementation | reference | decaps | 3438.334700 | 2555.718567 | 1.345350 | 29838.493100 |  |  |  |  |  |
| kem | kem-33 | QUBE | qube-512 | Reference_Implementation | reference | end_to_end | 8020.944433 | 5358.447222 | 1.496878 | 60958.208333 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem128 | Reference_Implementation | reference | keygen | 412.431867 | 214.761556 | 1.920418 | 2227.718000 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem128 | Reference_Implementation | reference | encaps | 408.455533 | 218.614844 | 1.868380 | 2234.565333 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem128 | Reference_Implementation | reference | decaps | 413.595667 | 210.966233 | 1.960483 | 2255.463867 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem128 | Reference_Implementation | reference | end_to_end | 1234.483067 | 644.342633 | 1.915880 | 6717.747200 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem256 | Reference_Implementation | reference | keygen | 788.811067 | 401.886578 | 1.962770 | 4567.662467 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem256 | Reference_Implementation | reference | encaps | 785.161100 | 398.181478 | 1.971867 | 4579.619367 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem256 | Reference_Implementation | reference | decaps | 797.350067 | 400.048233 | 1.993135 | 4661.743067 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem256 | Reference_Implementation | reference | end_to_end | 2371.322233 | 1200.116289 | 1.975910 | 13809.024900 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem512 | Reference_Implementation | reference | keygen | 2508.218167 | 640.398578 | 3.916652 | 14296.443200 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem512 | Reference_Implementation | reference | encaps | 2522.490033 | 636.901856 | 3.960563 | 14234.280633 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem512 | Reference_Implementation | reference | decaps | 2506.054200 | 641.102289 | 3.908977 | 14372.004200 |  |  |  |  |  |
| kem | kem-34 | Rudraksh2 | lwekem512 | Reference_Implementation | reference | end_to_end | 7536.762400 | 1918.402722 | 3.928665 | 42902.728033 |  |  |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | Reference_Implementation | reference | keygen | 1833.222100 | 132.781944 | 13.806260 | 16802.201367 | 816.245811 | 20.584732 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | Reference_Implementation | reference | encaps | 1858.019500 | 101.988856 | 18.217868 | 17301.830600 | 1544.034778 | 11.205596 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | Reference_Implementation | reference | decaps | 1861.397033 | 91.595356 | 20.321959 | 17539.193100 | 1573.956956 | 11.143375 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-AES-packed10 | Reference_Implementation | reference | end_to_end | 5552.638633 | 326.366156 | 17.013525 | 51643.225067 | 3934.237544 | 13.126616 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | Reference_Implementation | reference | keygen | 666.512467 | 356.384667 | 1.870205 | 3609.173667 | 2332.583300 | 1.547286 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | Reference_Implementation | reference | encaps | 693.576400 | 281.890267 | 2.460448 | 3877.180600 | 3050.004556 | 1.271205 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | Reference_Implementation | reference | decaps | 680.959667 | 273.575022 | 2.489115 | 3955.151333 | 3071.951911 | 1.287504 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-SHAKE-packed10 | Reference_Implementation | reference | end_to_end | 2041.048533 | 911.849956 | 2.238360 | 11441.505600 | 8454.539767 | 1.353297 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | Reference_Implementation | reference | keygen | 2959.136100 | 1149.070000 | 2.575244 | 17161.227800 | 5327.828700 | 3.221055 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | Reference_Implementation | reference | encaps | 2992.463767 | 1140.624933 | 2.623530 | 17599.797200 | 6097.044022 | 2.886611 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | Reference_Implementation | reference | decaps | 2946.832033 | 1110.841178 | 2.652793 | 17419.577833 | 6004.714811 | 2.900983 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-128-SM3-packed10 | Reference_Implementation | reference | end_to_end | 8898.431900 | 3400.536111 | 2.616773 | 52180.602833 | 17429.587533 | 2.993794 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | Reference_Implementation | reference | keygen | 3372.362433 | 248.541667 | 13.568600 | 30916.718033 | 1826.730078 | 16.924623 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | Reference_Implementation | reference | encaps | 3449.875000 | 233.474589 | 14.776233 | 32123.629133 | 3680.456044 | 8.728165 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | Reference_Implementation | reference | decaps | 3494.740333 | 250.302333 | 13.962077 | 32798.497300 | 4242.317589 | 7.731269 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-AES-packed10 | Reference_Implementation | reference | end_to_end | 10316.977767 | 732.318589 | 14.088100 | 95838.844467 | 9749.503711 | 9.830125 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | Reference_Implementation | reference | keygen | 1190.940133 | 618.213911 | 1.926421 | 6409.287467 | 4626.703211 | 1.385282 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | Reference_Implementation | reference | encaps | 1270.723467 | 537.365256 | 2.364729 | 7507.887533 | 6488.544378 | 1.157099 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | Reference_Implementation | reference | decaps | 1278.538967 | 556.364811 | 2.298023 | 8196.459633 | 6978.048144 | 1.174606 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-SHAKE-packed10 | Reference_Implementation | reference | end_to_end | 3740.202567 | 1711.943978 | 2.184769 | 22113.634633 | 18093.295733 | 1.222200 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | Reference_Implementation | reference | keygen | 5696.557000 | 2117.173578 | 2.690642 | 32950.284767 | 11745.103189 | 2.805449 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | Reference_Implementation | reference | encaps | 5781.456933 | 2131.988856 | 2.711767 | 34053.718100 | 13698.281467 | 2.485985 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | Reference_Implementation | reference | decaps | 5774.872233 | 2108.538444 | 2.738803 | 34527.626333 | 13956.023089 | 2.474030 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-192-SM3-packed10 | Reference_Implementation | reference | end_to_end | 17252.886167 | 6357.700878 | 2.713699 | 101531.629200 | 39399.407744 | 2.576984 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | Reference_Implementation | reference | keygen | 7202.120833 | 498.035144 | 14.461070 | 62201.575033 | 3769.747689 | 16.500196 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | Reference_Implementation | reference | encaps | 7346.731867 | 439.375411 | 16.720853 | 63958.952800 | 7509.215300 | 8.517395 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | Reference_Implementation | reference | decaps | 7303.525033 | 449.231944 | 16.257804 | 64625.237433 | 7986.485200 | 8.091825 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-AES-packed10 | Reference_Implementation | reference | end_to_end | 21852.377733 | 1386.642500 | 15.759201 | 190785.765267 | 19265.448189 | 9.903002 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | Reference_Implementation | reference | keygen | 2519.556967 | 1227.622178 | 2.052388 | 11853.361100 | 9013.672700 | 1.315042 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | Reference_Implementation | reference | encaps | 2625.223533 | 1071.876378 | 2.449185 | 13744.701333 | 12713.357456 | 1.081123 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | Reference_Implementation | reference | decaps | 2632.981900 | 1075.960167 | 2.447100 | 14312.465333 | 13168.459744 | 1.086875 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-SHAKE-packed10 | Reference_Implementation | reference | end_to_end | 7777.762400 | 3375.458722 | 2.304209 | 39910.527767 | 34895.489900 | 1.143716 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | Reference_Implementation | reference | keygen | 11698.054233 | 4334.789322 | 2.698644 | 66661.040300 | 21534.836178 | 3.095498 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | Reference_Implementation | reference | encaps | 11819.520800 | 4276.462456 | 2.763855 | 68668.843067 | 25568.502333 | 2.685681 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | Reference_Implementation | reference | decaps | 11597.188867 | 4228.419511 | 2.742677 | 69047.301333 | 25618.678300 | 2.695194 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-256-SM3-packed10 | Reference_Implementation | reference | end_to_end | 35114.763900 | 12839.671289 | 2.734865 | 204377.184700 | 72722.016811 | 2.810389 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | Reference_Implementation | reference | keygen | 14123.520800 | 911.112044 | 15.501409 | 123705.477867 | 7589.683456 | 16.299162 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | Reference_Implementation | reference | encaps | 14248.350000 | 916.263444 | 15.550495 | 127643.681933 | 18135.554178 | 7.038312 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | Reference_Implementation | reference | decaps | 14366.274900 | 973.605156 | 14.755751 | 129330.147400 | 19229.376389 | 6.725655 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-AES-packed10 | Reference_Implementation | reference | end_to_end | 42738.145700 | 2800.980644 | 15.258280 | 380679.307200 | 44954.614022 | 8.468081 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | Reference_Implementation | reference | keygen | 4873.034833 | 2349.866144 | 2.073750 | 24178.423600 | 17974.264289 | 1.345169 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | Reference_Implementation | reference | encaps | 5314.193067 | 2234.928278 | 2.377791 | 28490.551367 | 28602.140300 | 0.996099 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | Reference_Implementation | reference | decaps | 5329.673633 | 2296.109267 | 2.321176 | 30310.600133 | 29590.394989 | 1.024339 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-SHAKE-packed10 | Reference_Implementation | reference | end_to_end | 15516.901533 | 6880.903689 | 2.255067 | 82979.575100 | 76166.799578 | 1.089445 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | Reference_Implementation | reference | keygen | 22096.897167 | 8114.972233 | 2.722979 | 130567.152800 | 44362.525844 | 2.943186 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | Reference_Implementation | reference | encaps | 22620.956967 | 8290.292144 | 2.728608 | 136528.191833 | 55788.548600 | 2.447244 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | Reference_Implementation | reference | decaps | 22387.052867 | 8214.929122 | 2.725167 | 136901.136100 | 55923.128300 | 2.448024 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-384-SM3-packed10 | Reference_Implementation | reference | end_to_end | 67104.907000 | 24620.193500 | 2.725604 | 403996.480733 | 156074.202744 | 2.588490 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | Reference_Implementation | reference | keygen | 29729.218033 | 1859.851422 | 15.984727 | 260222.298368 | 21793.290267 | 11.940478 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | Reference_Implementation | reference | encaps | 30097.797200 | 1883.409222 | 15.980487 | 268143.191053 | 36848.712078 | 7.276867 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | Reference_Implementation | reference | decaps | 30308.402833 | 1937.560211 | 15.642561 | 271117.122895 | 38022.519056 | 7.130436 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-AES-packed10 | Reference_Implementation | reference | end_to_end | 90135.418067 | 5680.820856 | 15.866619 | 799482.612316 | 96664.521400 | 8.270693 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | Reference_Implementation | reference | keygen | 10408.777767 | 4745.703733 | 2.193305 | 50356.224933 | 43870.541756 | 1.147837 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | Reference_Implementation | reference | encaps | 10891.555533 | 4370.647289 | 2.491978 | 60042.590200 | 57732.643589 | 1.040011 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | Reference_Implementation | reference | decaps | 10955.262533 | 4433.572644 | 2.470978 | 61847.363967 | 58848.782000 | 1.050954 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-SHAKE-packed10 | Reference_Implementation | reference | end_to_end | 32255.595833 | 13549.923667 | 2.380500 | 172246.179100 | 160451.967344 | 1.073506 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | Reference_Implementation | reference | keygen | 50421.537467 | 16628.040778 | 3.032320 | 275732.782556 | 96117.209289 | 2.868714 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | Reference_Implementation | reference | encaps | 52309.847233 | 17562.713011 | 2.978461 | 286727.238556 | 111640.961622 | 2.568298 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | Reference_Implementation | reference | decaps | 51560.045900 | 17323.711467 | 2.976270 | 285907.530222 | 111622.327778 | 2.561383 |  |  |  |
| kem | kem-35 | Scloud+ | Scloudplus-512-SM3-packed10 | Reference_Implementation | reference | end_to_end | 154291.430600 | 51514.465256 | 2.995109 | 848367.551333 | 319380.498689 | 2.656291 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-2 | Reference_Implementation | reference | keygen | 9574.040267 | 1420.333367 | 6.740699 | 55298.111133 | 5543.002756 | 9.976201 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-2 | Reference_Implementation | reference | encaps | 968.009800 | 338.827700 | 2.856938 | 5620.332000 | 1650.452278 | 3.405328 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-2 | Reference_Implementation | reference | decaps | 7639.554067 | 701.577833 | 10.889104 | 106093.426467 | 98531.980156 | 1.076741 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-2 | Reference_Implementation | reference | end_to_end | 18181.604133 | 2460.738900 | 7.388677 | 167011.869600 | 105725.435189 | 1.579675 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-5 | Reference_Implementation | reference | keygen | 73440.173700 | 3009.537400 | 24.402479 | 435860.351000 | 26356.601911 | 16.537046 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-5 | Reference_Implementation | reference | encaps | 6671.779100 | 650.298633 | 10.259562 | 40767.401421 | 5138.485189 | 7.933739 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-5 | Reference_Implementation | reference | decaps | 34754.251367 | 1790.463900 | 19.410752 | 316357.837737 | 238800.800111 | 1.324777 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-5 | Reference_Implementation | reference | end_to_end | 114866.204167 | 5450.299933 | 21.075208 | 792985.590158 | 270295.887211 | 2.933769 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-7 | Reference_Implementation | reference | keygen | 80083.633333 | 8166.383333 | 9.806499 | 444181.245900 | 34678.835167 | 12.808425 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-7 | Reference_Implementation | reference | encaps | 7096.056833 | 1365.041600 | 5.198418 | 41018.495800 | 8329.029667 | 4.924763 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-7 | Reference_Implementation | reference | decaps | 93816.485933 | 4592.316600 | 20.429011 | 1123229.496300 | 1179379.407500 | 0.952390 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-7 | Reference_Implementation | reference | end_to_end | 180996.176100 | 14123.741533 | 12.815030 | 1608429.238000 | 1222387.272333 | 1.315810 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-9 | Reference_Implementation | reference | keygen | 230358.340300 | 16256.252667 | 14.170445 | 1365067.053000 | 84373.506500 | 16.178859 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-9 | Reference_Implementation | reference | encaps | 20072.984767 | 2479.690333 | 8.094956 | 122084.885250 | 15930.870467 | 7.663416 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-9 | Reference_Implementation | reference | decaps | 214308.938933 | 9159.440167 | 23.397602 | 2681591.855750 | 2046809.768989 | 1.310132 |  |  |  |
| kem | kem-36 | TRIKE | TRIKE-9 | Reference_Implementation | reference | end_to_end | 464740.264000 | 27895.383167 | 16.660114 | 4168743.794000 | 2147114.145956 | 1.941557 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-128 | Reference_Implementation | reference | keygen | 545.502833 | 53.816533 | 10.136343 | 2600.129200 | 631.545767 | 4.117088 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-128 | Reference_Implementation | reference | encaps | 1030.730700 | 83.226300 | 12.384675 | 4925.086100 | 1001.128233 | 4.919536 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-128 | Reference_Implementation | reference | decaps | 1530.180467 | 136.119467 | 11.241452 | 8028.734633 | 2149.230611 | 3.735632 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-128 | Reference_Implementation | reference | end_to_end | 3106.414000 | 273.162300 | 11.372045 | 15553.949933 | 3781.904611 | 4.112729 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-256 | Reference_Implementation | reference | keygen | 2496.472033 | 276.451367 | 9.030420 | 13336.105533 | 2237.410200 | 5.960510 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-256 | Reference_Implementation | reference | encaps | 4892.898600 | 534.508400 | 9.154016 | 26409.476300 | 4272.758756 | 6.180896 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-256 | Reference_Implementation | reference | decaps | 7345.512533 | 806.111000 | 9.112284 | 40463.861167 | 7267.649111 | 5.567669 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-256 | Reference_Implementation | reference | end_to_end | 14734.883167 | 1617.070767 | 9.112083 | 80209.443000 | 13777.818067 | 5.821636 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-384 | Reference_Implementation | reference | keygen | 5915.862467 | 497.345800 | 11.894868 | 37695.290233 | 5789.297100 | 6.511203 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-384 | Reference_Implementation | reference | encaps | 11684.698667 | 945.602733 | 12.356879 | 75007.064033 | 11203.213878 | 6.695138 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-384 | Reference_Implementation | reference | decaps | 17489.937600 | 1466.502600 | 11.926292 | 115588.007000 | 19816.081067 | 5.833041 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-384 | Reference_Implementation | reference | end_to_end | 35090.498733 | 2909.451133 | 12.060865 | 228290.361267 | 36808.592044 | 6.202094 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-512 | Reference_Implementation | reference | keygen | 12805.238933 | 1101.516700 | 11.625097 | 80241.957033 | 13007.383811 | 6.168954 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-512 | Reference_Implementation | reference | encaps | 24857.501433 | 2172.779100 | 11.440418 | 168337.979233 | 24769.619944 | 6.796147 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-512 | Reference_Implementation | reference | decaps | 37129.459700 | 3318.754100 | 11.187771 | 259262.163967 | 40236.222744 | 6.443502 |  |  |  |
| kem | kem-37 | TriQ-KEM | TriQ-KEM-512 | Reference_Implementation | reference | end_to_end | 74792.200067 | 6593.049900 | 11.344097 | 507842.100233 | 78013.226500 | 6.509692 |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | Reference_Implementation | reference | keygen | 169836.194533 | 33002.649800 | 5.146138 | 799030.078000 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | Reference_Implementation | reference | encaps | 100.919467 | 92.175200 | 1.094866 | 506.922429 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | Reference_Implementation | reference | decaps | 316918.947133 | 71266.541800 | 4.446953 | 1637003.566286 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-128 | Reference_Implementation | reference | end_to_end | 486856.061133 | 104361.366800 | 4.665099 | 2436540.566714 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | Reference_Implementation | reference | keygen | 1867392.916500 | 291492.508400 | 6.406315 | 7344040.726000 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | Reference_Implementation | reference | encaps | 292.250000 | 247.308400 | 1.181723 | 1361.499667 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | Reference_Implementation | reference | decaps | 2469097.218750 | 708522.675200 | 3.484853 | 10144452.143667 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-256 | Reference_Implementation | reference | end_to_end | 4336782.385250 | 1000262.492000 | 4.335644 | 17489854.369333 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | Reference_Implementation | reference | keygen | 10322442.652333 | 1995889.691800 | 5.171850 | 49472125.787000 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | Reference_Implementation | reference | encaps | 2506.472333 | 2507.691800 | 0.999514 | 13832.388667 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | Reference_Implementation | reference | decaps | 15311051.916667 | 3106286.558200 | 4.929053 | 78218166.454000 |  |  |  |  |  |
| kem | kem-38 | UVW Key Encapsulation Mechanism | UVW-KEM-512 | Reference_Implementation | reference | end_to_end | 25636001.041333 | 5104683.941800 | 5.022055 | 127704124.629667 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-128 | Reference_Implementation | reference | keygen | 112.152667 | 53.017656 | 2.115383 | 408.373700 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-128 | Reference_Implementation | reference | encaps | 121.309800 | 56.591256 | 2.143614 | 451.122133 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-128 | Reference_Implementation | reference | decaps | 140.747133 | 60.240667 | 2.336414 | 471.081900 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-128 | Reference_Implementation | reference | end_to_end | 374.209600 | 169.849578 | 2.203182 | 1330.577733 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-256 | Reference_Implementation | reference | keygen | 96.848667 | 71.769833 | 1.349434 | 530.400000 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-256 | Reference_Implementation | reference | encaps | 110.677833 | 84.599533 | 1.308256 | 604.965200 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-256 | Reference_Implementation | reference | decaps | 116.753967 | 91.007378 | 1.282907 | 647.007000 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-256 | Reference_Implementation | reference | end_to_end | 324.280467 | 247.376744 | 1.310877 | 1782.372200 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-512 | Reference_Implementation | reference | keygen | 326.701300 | 145.467156 | 2.245877 | 1774.822267 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-512 | Reference_Implementation | reference | encaps | 383.206967 | 188.243011 | 2.035704 | 2065.733167 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-512 | Reference_Implementation | reference | decaps | 399.615233 | 191.120378 | 2.090909 | 2199.399900 |  |  |  |  |  |
| kem | kem-39 | Weaver | WeaverKEM-512 | Reference_Implementation | reference | end_to_end | 1109.523500 | 524.830544 | 2.114060 | 6039.955333 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-1024 | Reference_Implementation | reference | keygen | 131.088900 | 129.706533 | 1.010658 | 1260.304233 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-1024 | Reference_Implementation | reference | encaps | 56.901333 | 54.912478 | 1.036219 | 420.975033 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-1024 | Reference_Implementation | reference | decaps | 84.562633 | 76.523611 | 1.105053 | 769.497333 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-1024 | Reference_Implementation | reference | end_to_end | 272.552867 | 261.142622 | 1.043694 | 2450.776600 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-2048 | Reference_Implementation | reference | keygen | 273.380433 | 264.437889 | 1.033817 | 2345.224967 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-2048 | Reference_Implementation | reference | encaps | 104.779133 | 98.206900 | 1.066922 | 880.667933 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-2048 | Reference_Implementation | reference | decaps | 167.344533 | 145.037522 | 1.153802 | 1636.659800 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-2048 | Reference_Implementation | reference | end_to_end | 545.504100 | 507.682311 | 1.074499 | 4862.552700 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-512 | Reference_Implementation | reference | keygen | 68.297267 | 66.961556 | 1.019947 | 551.968133 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-512 | Reference_Implementation | reference | encaps | 32.327967 | 32.979578 | 0.980242 | 248.973500 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-512 | Reference_Implementation | reference | decaps | 45.305500 | 42.945389 | 1.054956 | 404.113900 |  |  |  |  |  |
| kem | kem-40 | YuanYang.KEM | yuanyang-512 | Reference_Implementation | reference | end_to_end | 145.930733 | 142.886522 | 1.021305 | 1205.055533 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_128 | Reference_Implementation | reference | keygen | 15.256933 | 8.841578 | 1.725589 | 106.179233 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_128 | Reference_Implementation | reference | encaps | 16.593033 | 9.489389 | 1.748588 | 100.381933 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_128 | Reference_Implementation | reference | decaps | 17.917967 | 10.546333 | 1.698976 | 123.838867 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_128 | Reference_Implementation | reference | end_to_end | 49.767933 | 28.877300 | 1.723428 | 330.400033 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_256 | Reference_Implementation | reference | keygen | 30.425067 | 17.051889 | 1.784264 | 232.533267 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_256 | Reference_Implementation | reference | encaps | 18.036233 | 13.720300 | 1.314566 | 130.547233 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_256 | Reference_Implementation | reference | decaps | 24.472200 | 17.814422 | 1.373730 | 191.243167 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_256 | Reference_Implementation | reference | end_to_end | 72.933500 | 48.586611 | 1.501103 | 554.323667 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_512 | Reference_Implementation | reference | keygen | 93.458300 | 52.155033 | 1.791933 | 630.211167 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_512 | Reference_Implementation | reference | encaps | 52.523600 | 37.111944 | 1.415275 | 382.407000 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_512 | Reference_Implementation | reference | decaps | 71.001400 | 46.926333 | 1.513040 | 567.963867 |  |  |  |  |  |
| kem | kem-41 | ZEN | ZEN_512 | Reference_Implementation | reference | end_to_end | 216.983300 | 136.193311 | 1.593201 | 1580.582033 |  |  |  |  |  |

## sign

| category | candidate_id | algorithm | parameter | backend | api | operation | aarch64_baseline_us | aarch64_best_us | aarch64_speedup | rva23_baseline_us | rva23_best_us | rva23_speedup | x86_64_baseline_us | x86_64_best_us | x86_64_speedup |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig1 | Reference_Implementation | reference | keygen | 80.073700 | 63.754089 | 1.255977 | 440.251333 | 155.921322 | 2.823548 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig1 | Reference_Implementation | reference | sign | 370.297133 | 185.485167 | 1.996371 | 1984.586033 | 775.387556 | 2.559476 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig1 | Reference_Implementation | reference | verify | 68.581867 | 53.215733 | 1.288752 | 395.555633 | 145.884344 | 2.711433 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig1 | Reference_Implementation | reference | end_to_end | 518.952700 | 302.454989 | 1.715801 | 2820.393000 | 1077.193222 | 2.618280 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig2 | Reference_Implementation | reference | keygen | 242.269400 | 197.133378 | 1.228962 | 1402.845733 | 449.466578 | 3.121135 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig2 | Reference_Implementation | reference | sign | 618.076500 | 356.219044 | 1.735102 | 3359.930700 | 1258.481889 | 2.669828 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig2 | Reference_Implementation | reference | verify | 235.438900 | 185.475011 | 1.269383 | 1343.268167 | 453.033322 | 2.965054 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig2 | Reference_Implementation | reference | end_to_end | 1095.784800 | 738.827433 | 1.483140 | 6106.044600 | 2160.981789 | 2.825588 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig3 | Reference_Implementation | reference | keygen | 772.776400 | 511.488411 | 1.510839 | 4690.302700 | 1429.816200 | 3.280354 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig3 | Reference_Implementation | reference | sign | 2396.001333 | 895.444078 | 2.675769 | 12852.902867 | 4289.330033 | 2.996483 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig3 | Reference_Implementation | reference | verify | 786.748700 | 509.857922 | 1.543074 | 4655.927833 | 1535.475878 | 3.032238 |  |  |  |
| sign | sign-01 | Aigis-Sig+ | Aigis-sig3 | Reference_Implementation | reference | end_to_end | 3955.526433 | 1916.790411 | 2.063620 | 22199.133400 | 7254.622111 | 3.059999 |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-128 | Reference_Implementation | reference | keygen | 40.490267 | 36.752311 | 1.101707 | 309.620767 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-128 | Reference_Implementation | reference | sign | 126.781933 | 123.175089 | 1.029282 | 875.116633 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-128 | Reference_Implementation | reference | verify | 26.511067 | 20.776467 | 1.276014 | 197.815267 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-128 | Reference_Implementation | reference | end_to_end | 193.783267 | 180.703867 | 1.072380 | 1382.552667 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-256 | Reference_Implementation | reference | keygen | 80.297067 | 77.773600 | 1.032446 | 642.133433 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-256 | Reference_Implementation | reference | sign | 284.616600 | 282.730133 | 1.006672 | 2029.652667 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-256 | Reference_Implementation | reference | verify | 56.659700 | 47.872689 | 1.183550 | 432.684767 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-256 | Reference_Implementation | reference | end_to_end | 421.573367 | 408.376422 | 1.032316 | 3104.470867 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-512 | Reference_Implementation | reference | keygen | 208.977733 | 208.560189 | 1.002002 | 1524.318100 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-512 | Reference_Implementation | reference | sign | 532.411167 | 528.340711 | 1.007704 | 3440.147267 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-512 | Reference_Implementation | reference | verify | 155.859667 | 134.434289 | 1.159374 | 844.472367 |  |  |  |  |  |
| sign | sign-02 | BIT: Bimodal Triangular distribution based lattice signatures | BiT-512 | Reference_Implementation | reference | end_to_end | 897.248567 | 871.335189 | 1.029740 | 5808.937733 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-160f | Reference_Implementation | reference | keygen | 1730.573567 | 909.341189 | 1.903107 | 10521.411200 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-160f | Reference_Implementation | reference | sign | 63720.762567 | 35667.462433 | 1.786524 | 371594.380767 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-160f | Reference_Implementation | reference | verify | 1908.320800 | 2099.796278 | 0.908812 | 11239.181900 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-160f | Reference_Implementation | reference | end_to_end | 67359.656933 | 38676.599900 | 1.741613 | 393354.973867 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-160s | Reference_Implementation | reference | keygen | 73852.157714 | 40477.456944 | 1.824526 | 419157.930667 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-160s | Reference_Implementation | reference | sign | 1062319.940500 | 649089.286144 | 1.636631 | 6007889.850000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-160s | Reference_Implementation | reference | verify | 2634.118929 | 2784.756533 | 0.945906 | 15082.611000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-160s | Reference_Implementation | reference | end_to_end | 1138806.217143 | 692351.499622 | 1.644838 | 6442130.391667 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-256f | Reference_Implementation | reference | keygen | 5749.983300 | 2911.615722 | 1.974843 | 33876.252688 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-256f | Reference_Implementation | reference | sign | 153190.440267 | 87544.882878 | 1.749850 | 913981.906688 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-256f | Reference_Implementation | reference | verify | 2563.823733 | 2838.978778 | 0.903080 | 15538.872438 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-256f | Reference_Implementation | reference | end_to_end | 161504.247300 | 93295.477378 | 1.731105 | 963397.031812 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-256s | Reference_Implementation | reference | keygen | 116384.787000 | 62457.112489 | 1.863435 | 705736.195000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-256s | Reference_Implementation | reference | sign | 1562595.092778 | 969457.793522 | 1.611824 | 9338025.004333 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-256s | Reference_Implementation | reference | verify | 4277.564778 | 4682.280133 | 0.913564 | 25659.180667 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-256s | Reference_Implementation | reference | end_to_end | 1683257.444556 | 1036597.186144 | 1.623830 | 10069420.380000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-384f | Reference_Implementation | reference | keygen | 84451.023111 | 18143.782389 | 4.654543 | 481095.292000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-384f | Reference_Implementation | reference | sign | 1581150.639000 | 441210.199044 | 3.583667 | 8993162.018667 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-384f | Reference_Implementation | reference | verify | 16271.139000 | 10400.077333 | 1.564521 | 92291.139000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-384f | Reference_Implementation | reference | end_to_end | 1681872.801111 | 469754.058767 | 3.580326 | 9566548.449667 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-384s | Reference_Implementation | reference | keygen | 420755.027667 | 135279.636633 | 3.110261 | 2411587.792667 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-384s | Reference_Implementation | reference | sign | 5807372.763667 | 2375940.613000 | 2.444242 | 33744431.863333 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-384s | Reference_Implementation | reference | verify | 7041.027667 | 4789.674044 | 1.470043 | 39421.513667 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-384s | Reference_Implementation | reference | end_to_end | 6235168.819000 | 2516009.923678 | 2.478197 | 36195441.169667 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-512f | Reference_Implementation | reference | keygen | 224850.566600 | 52106.057378 | 4.315248 | 1273377.612000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-512f | Reference_Implementation | reference | sign | 3118339.716400 | 936577.857889 | 3.329504 | 17901169.772000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-512f | Reference_Implementation | reference | verify | 20305.666600 | 13394.893111 | 1.515926 | 113515.347000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-512f | Reference_Implementation | reference | end_to_end | 3363495.949600 | 1002078.808378 | 3.356518 | 19288062.731000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-512s | Reference_Implementation | reference | keygen | 895477.569000 | 228773.410111 | 3.914255 | 5078422.989000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-512s | Reference_Implementation | reference | sign | 11010133.444333 | 3868501.367522 | 2.846098 | 62728848.544000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-512s | Reference_Implementation | reference | verify | 14570.694333 | 10621.172167 | 1.371854 | 83655.028000 |  |  |  |  |  |
| sign | sign-03 | CEDRUS+C | CEDRUSC-512s | Reference_Implementation | reference | end_to_end | 11920181.707667 | 4107895.949800 | 2.901773 | 67890926.561000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | Reference_Implementation | reference | keygen | 1954.363833 | 1003.893489 | 1.946784 | 11777.116600 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | Reference_Implementation | reference | sign | 72936.983333 | 39458.465289 | 1.848450 | 417253.887633 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | Reference_Implementation | reference | verify | 2211.252800 | 2469.567644 | 0.895401 | 13037.469433 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-160f | Reference_Implementation | reference | end_to_end | 77102.599967 | 42931.926422 | 1.795927 | 442068.473667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | Reference_Implementation | reference | keygen | 64685.744533 | 33547.530633 | 1.928182 | 382515.584000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | Reference_Implementation | reference | sign | 951484.533400 | 528128.393522 | 1.801616 | 5683630.863667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | Reference_Implementation | reference | verify | 2391.611067 | 2502.521289 | 0.955681 | 14076.458333 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-160s | Reference_Implementation | reference | end_to_end | 1018561.889000 | 564178.445444 | 1.805390 | 6080222.906000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | Reference_Implementation | reference | keygen | 6226.859767 | 3430.624500 | 1.815081 | 38886.735143 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | Reference_Implementation | reference | sign | 162310.781933 | 97712.864311 | 1.661099 | 1001802.780286 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | Reference_Implementation | reference | verify | 2896.355567 | 3251.775467 | 0.890700 | 17965.416857 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-256f | Reference_Implementation | reference | end_to_end | 171433.997267 | 104395.264278 | 1.642163 | 1058654.932286 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | Reference_Implementation | reference | keygen | 94567.791900 | 47907.091667 | 1.973983 | 579868.583667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | Reference_Implementation | reference | sign | 1453203.866600 | 850277.486589 | 1.709094 | 8811811.712667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | Reference_Implementation | reference | verify | 3610.245700 | 3892.938344 | 0.927383 | 21482.888667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-256s | Reference_Implementation | reference | end_to_end | 1551381.904200 | 902077.516600 | 1.719788 | 9413163.185000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | Reference_Implementation | reference | keygen | 81379.527778 | 25714.961056 | 3.164676 | 473277.194667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | Reference_Implementation | reference | sign | 1569372.435333 | 586298.814333 | 2.676745 | 9230078.059667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | Reference_Implementation | reference | verify | 15875.754444 | 11042.344433 | 1.437716 | 92221.750000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-384f | Reference_Implementation | reference | end_to_end | 1666627.717556 | 623056.119822 | 2.674924 | 9795577.004333 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | Reference_Implementation | reference | keygen | 511293.889000 | 168795.976456 | 3.029064 | 3002805.446000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | Reference_Implementation | reference | sign | 5569936.222333 | 2214987.481444 | 2.514658 | 32471186.515333 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | Reference_Implementation | reference | verify | 8521.944333 | 6419.592178 | 1.327490 | 50422.736333 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-384s | Reference_Implementation | reference | end_to_end | 6089752.055667 | 2390203.050078 | 2.547797 | 35524414.697667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | Reference_Implementation | reference | keygen | 199870.041667 | 50841.798144 | 3.931215 | 1181209.292000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | Reference_Implementation | reference | sign | 2627724.694333 | 869689.978256 | 3.021450 | 15515944.465333 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | Reference_Implementation | reference | verify | 18501.194667 | 13298.756022 | 1.391197 | 107890.750333 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-512f | Reference_Implementation | reference | end_to_end | 2846095.930667 | 933830.532422 | 3.047765 | 16805044.507667 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | Reference_Implementation | reference | keygen | 959706.833333 | 225565.542556 | 4.254669 | 5646821.114000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | Reference_Implementation | reference | sign | 11105187.305667 | 3657503.580478 | 3.036275 | 65001738.600333 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | Reference_Implementation | reference | verify | 15998.611333 | 10666.485200 | 1.499895 | 94850.653000 |  |  |  |  |  |
| sign | sign-04 | CEDRUSɑ | CEDRUSALPHA-512s | Reference_Implementation | reference | end_to_end | 12080892.750333 | 3893735.608233 | 3.102648 | 70743410.367333 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128f_loose | Reference_Implementation | reference | keygen | 21.166375 | 21.254667 | 0.995846 | 72.930333 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128f_loose | Reference_Implementation | reference | sign | 708411.692750 | 653273.754778 | 1.084402 | 2369040.695333 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128f_loose | Reference_Implementation | reference | verify | 690052.447875 | 650099.162111 | 1.061457 | 2309247.237333 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128f_loose | Reference_Implementation | reference | end_to_end | 1398485.307000 | 1303394.171556 | 1.072957 | 4678360.863000 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128f_tight | Reference_Implementation | reference | keygen | 21.973833 | 20.856556 | 1.053570 | 73.190571 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128f_tight | Reference_Implementation | reference | sign | 37281.477633 | 8632.194444 | 4.318888 | 1090124.036429 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128f_tight | Reference_Implementation | reference | verify | 22143.820900 | 6607.102111 | 3.351518 | 600149.268000 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128f_tight | Reference_Implementation | reference | end_to_end | 59447.272367 | 15260.153111 | 3.895588 | 1690346.495000 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128s_loose | Reference_Implementation | reference | keygen | 22.138667 | 20.910644 | 1.058727 | 74.430667 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128s_loose | Reference_Implementation | reference | sign | 5088671.653000 | 4753874.921289 | 1.070426 | 16879045.841667 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128s_loose | Reference_Implementation | reference | verify | 5050295.680667 | 4742680.406022 | 1.064861 | 16792235.716333 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128s_loose | Reference_Implementation | reference | end_to_end | 10138989.472333 | 9496576.237956 | 1.067647 | 33671355.988667 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128s_tight | Reference_Implementation | reference | keygen | 23.329100 | 23.231333 | 1.004208 | 73.361167 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128s_tight | Reference_Implementation | reference | sign | 72848.601367 | 45826.055667 | 1.589676 | 1214303.000500 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128s_tight | Reference_Implementation | reference | verify | 55632.702700 | 42253.676000 | 1.316636 | 716153.604333 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_d3_128s_tight | Reference_Implementation | reference | end_to_end | 128504.633167 | 88102.963000 | 1.458573 | 1930529.966000 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128f_loose | Reference_Implementation | reference | keygen | 20.488636 | 20.556011 | 0.996722 | 73.135500 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128f_loose | Reference_Implementation | reference | sign | 487253.030727 | 458011.803778 | 1.063844 | 1633551.813250 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128f_loose | Reference_Implementation | reference | verify | 479971.924455 | 452865.339833 | 1.059856 | 1615962.386250 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128f_loose | Reference_Implementation | reference | end_to_end | 967245.443818 | 910897.699622 | 1.061860 | 3249587.335000 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128f_tight | Reference_Implementation | reference | keygen | 22.050067 | 20.157333 | 1.093898 | 72.099967 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128f_tight | Reference_Implementation | reference | sign | 5556.834700 | 4519.051000 | 1.229646 | 51582.643133 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128f_tight | Reference_Implementation | reference | verify | 5194.701433 | 4458.490778 | 1.165126 | 47487.663900 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128f_tight | Reference_Implementation | reference | end_to_end | 10773.586200 | 8997.699111 | 1.197371 | 99142.407000 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128s_loose | Reference_Implementation | reference | keygen | 22.708667 | 21.509333 | 1.055759 | 74.125000 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128s_loose | Reference_Implementation | reference | sign | 3640019.319000 | 3390209.467556 | 1.073686 | 11957548.672667 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128s_loose | Reference_Implementation | reference | verify | 3571974.791667 | 3377080.536778 | 1.057711 | 11944392.325333 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128s_loose | Reference_Implementation | reference | end_to_end | 7212016.819333 | 6767311.513667 | 1.065714 | 23902015.123000 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128s_tight | Reference_Implementation | reference | keygen | 21.690333 | 21.176000 | 1.024289 | 72.949933 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128s_tight | Reference_Implementation | reference | sign | 35460.312467 | 38879.583333 | 0.912055 | 161662.201367 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128s_tight | Reference_Implementation | reference | verify | 34236.508300 | 35835.161778 | 0.955389 | 150283.369467 |  |  |  |  |  |
| sign | sign-05 | Chinith | sm4th_em_d2_128s_tight | Reference_Implementation | reference | end_to_end | 69718.511100 | 74735.921111 | 0.932865 | 312018.520767 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_d3_256f | Reference_Implementation | reference | keygen | 4.695833 | 4.560111 | 1.029763 | 23.302733 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_d3_256f | Reference_Implementation | reference | sign | 26061.568067 | 17701.537111 | 1.472277 | 156206.255700 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_d3_256f | Reference_Implementation | reference | verify | 27977.729233 | 17051.143667 | 1.640812 | 174221.162567 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_d3_256f | Reference_Implementation | reference | end_to_end | 54043.993133 | 34757.240889 | 1.554899 | 330450.721000 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_d3_256s | Reference_Implementation | reference | keygen | 4.665333 | 5.268667 | 0.885486 | 21.583500 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_d3_256s | Reference_Implementation | reference | sign | 140891.930600 | 138107.361000 | 1.020162 | 540834.162500 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_d3_256s | Reference_Implementation | reference | verify | 141217.074967 | 137800.333333 | 1.024795 | 561990.925400 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_d3_256s | Reference_Implementation | reference | end_to_end | 282113.670900 | 275912.963000 | 1.022473 | 1102846.671400 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_em_d3_256f | Reference_Implementation | reference | keygen | 3.891667 | 4.560000 | 0.853436 | 19.713967 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_em_d3_256f | Reference_Implementation | reference | sign | 20469.675067 | 14526.319667 | 1.409144 | 118606.361133 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_em_d3_256f | Reference_Implementation | reference | verify | 21937.007033 | 14102.926000 | 1.555493 | 132758.955500 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_em_d3_256f | Reference_Implementation | reference | end_to_end | 42410.573767 | 28633.805667 | 1.481136 | 251385.030600 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_em_d3_256s | Reference_Implementation | reference | keygen | 4.279100 | 4.791889 | 0.892988 | 21.590250 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_em_d3_256s | Reference_Implementation | reference | sign | 117466.165333 | 117887.495667 | 0.996426 | 449328.889167 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_em_d3_256s | Reference_Implementation | reference | verify | 116879.620867 | 115583.930667 | 1.011210 | 452035.486417 |  |  |  |  |  |
| sign | sign-05 | Chinith | ublockith_em_d3_256s | Reference_Implementation | reference | end_to_end | 234350.065300 | 233476.218222 | 1.003743 | 901385.965833 |  |  |  |  |  |
| sign | sign-05 | Chinith | vistrutith_d3_512f | Reference_Implementation | reference | keygen | 17.777667 | 21.139000 | 0.840989 | 82.111000 |  |  |  |  |  |
| sign | sign-05 | Chinith | vistrutith_d3_512f | Reference_Implementation | reference | sign | 4886844.541667 | 5201718.842444 | 0.939467 | 24942510.609333 |  |  |  |  |  |
| sign | sign-05 | Chinith | vistrutith_d3_512f | Reference_Implementation | reference | verify | 4842841.541667 | 5164448.213111 | 0.937727 | 23940378.594667 |  |  |  |  |  |
| sign | sign-05 | Chinith | vistrutith_d3_512f | Reference_Implementation | reference | end_to_end | 9729703.861000 | 10366188.194556 | 0.938600 | 48882971.315000 |  |  |  |  |  |
| sign | sign-05 | Chinith | vistrutith_d3_512s | Reference_Implementation | reference | keygen | 18.041667 | 20.537000 | 0.878496 | 83.319000 |  |  |  |  |  |
| sign | sign-05 | Chinith | vistrutith_d3_512s | Reference_Implementation | reference | sign | 43436996.222667 | 46592735.467778 | 0.932270 | 195208434.412667 |  |  |  |  |  |
| sign | sign-05 | Chinith | vistrutith_d3_512s | Reference_Implementation | reference | verify | 43849678.889000 | 46514025.439889 | 0.942720 | 194518878.009667 |  |  |  |  |  |
| sign | sign-05 | Chinith | vistrutith_d3_512s | Reference_Implementation | reference | end_to_end | 87286693.153333 | 93106781.444667 | 0.937490 | 389727395.741333 |  |  |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-128 | Reference_Implementation | reference | keygen | 191.713900 | 52.793011 | 3.631426 | 1058.130700 | 345.721222 | 3.060647 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-128 | Reference_Implementation | reference | sign | 379.520833 | 103.505944 | 3.666657 | 2073.511200 | 797.623222 | 2.599612 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-128 | Reference_Implementation | reference | verify | 183.629233 | 45.127378 | 4.069131 | 1038.337433 | 349.356567 | 2.972142 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-128 | Reference_Implementation | reference | end_to_end | 754.863967 | 201.426333 | 3.747593 | 4169.979333 | 1492.701011 | 2.793580 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-256 | Reference_Implementation | reference | keygen | 677.583433 | 172.506978 | 3.927861 | 3845.680633 | 1237.886567 | 3.106650 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-256 | Reference_Implementation | reference | sign | 1005.900033 | 264.777822 | 3.799034 | 5613.836000 | 2086.670356 | 2.690332 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-256 | Reference_Implementation | reference | verify | 663.763867 | 154.002267 | 4.310092 | 3794.973733 | 1229.038989 | 3.087757 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-256 | Reference_Implementation | reference | end_to_end | 2347.247333 | 591.287067 | 3.969725 | 13254.490367 | 4553.595911 | 2.910774 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-384 | Reference_Implementation | reference | keygen | 503.940167 | 246.782822 | 2.042039 | 2848.352800 | 1001.007378 | 2.845486 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-384 | Reference_Implementation | reference | sign | 996.972233 | 431.232900 | 2.311911 | 5311.611133 | 2472.479178 | 2.148294 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-384 | Reference_Implementation | reference | verify | 461.630567 | 214.907433 | 2.148044 | 2629.502767 | 970.209244 | 2.710243 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-384 | Reference_Implementation | reference | end_to_end | 1962.542967 | 892.923156 | 2.197886 | 10789.466700 | 4443.695800 | 2.428039 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-512 | Reference_Implementation | reference | keygen | 815.265267 | 381.862967 | 2.134968 | 4515.779367 | 1573.143500 | 2.870545 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-512 | Reference_Implementation | reference | sign | 1458.619467 | 636.715722 | 2.290849 | 7598.490300 | 3507.666256 | 2.166252 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-512 | Reference_Implementation | reference | verify | 783.463933 | 337.072278 | 2.324320 | 4211.827800 | 1534.769867 | 2.744273 |  |  |  |
| sign | sign-06 | COMPASS-SIG | COMPASS-SIG-512 | Reference_Implementation | reference | end_to_end | 3057.348667 | 1355.650967 | 2.255262 | 16326.097467 | 6615.579622 | 2.467826 |  |  |  |
| sign | sign-07 | CS | CS-128 | Reference_Implementation | reference | keygen | 70.872200 | 53.425922 | 1.326551 | 402.834600 |  |  |  |  |  |
| sign | sign-07 | CS | CS-128 | Reference_Implementation | reference | sign | 647.741600 | 444.197700 | 1.458228 | 3334.948600 |  |  |  |  |  |
| sign | sign-07 | CS | CS-128 | Reference_Implementation | reference | verify | 82.070767 | 65.162022 | 1.259488 | 436.284733 |  |  |  |  |  |
| sign | sign-07 | CS | CS-128 | Reference_Implementation | reference | end_to_end | 800.684567 | 562.785644 | 1.422717 | 4174.067933 |  |  |  |  |  |
| sign | sign-07 | CS | CS-256 | Reference_Implementation | reference | keygen | 106.975067 | 80.533689 | 1.328327 | 665.312633 |  |  |  |  |  |
| sign | sign-07 | CS | CS-256 | Reference_Implementation | reference | sign | 1779.793067 | 1321.090311 | 1.347215 | 8818.457000 |  |  |  |  |  |
| sign | sign-07 | CS | CS-256 | Reference_Implementation | reference | verify | 152.229067 | 118.211133 | 1.287773 | 819.522133 |  |  |  |  |  |
| sign | sign-07 | CS | CS-256 | Reference_Implementation | reference | end_to_end | 2038.997200 | 1519.835133 | 1.341591 | 10303.291767 |  |  |  |  |  |
| sign | sign-07 | CS | CS-512 | Reference_Implementation | reference | keygen | 335.097167 | 216.042100 | 1.551073 | 2128.952833 |  |  |  |  |  |
| sign | sign-07 | CS | CS-512 | Reference_Implementation | reference | sign | 8106.534767 | 4230.904167 | 1.916029 | 42400.902800 |  |  |  |  |  |
| sign | sign-07 | CS | CS-512 | Reference_Implementation | reference | verify | 470.137567 | 327.283311 | 1.436485 | 2582.837533 |  |  |  |  |  |
| sign | sign-07 | CS | CS-512 | Reference_Implementation | reference | end_to_end | 8911.769500 | 4774.229578 | 1.866640 | 47112.693167 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS128 | Reference_Implementation | reference | keygen | 135.081900 | 102.052756 | 1.323648 | 755.868067 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS128 | Reference_Implementation | reference | sign | 3680.279033 | 1346.877278 | 2.732453 | 21061.226467 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS128 | Reference_Implementation | reference | verify | 70.938967 | 51.683856 | 1.372556 | 329.101367 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS128 | Reference_Implementation | reference | end_to_end | 3886.299900 | 1500.613889 | 2.589807 | 22146.195900 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS256 | Reference_Implementation | reference | keygen | 218.988967 | 134.887444 | 1.623494 | 1317.190300 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS256 | Reference_Implementation | reference | sign | 8466.084700 | 2971.618511 | 2.848981 | 50059.043200 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS256 | Reference_Implementation | reference | verify | 152.654167 | 93.704622 | 1.629100 | 767.737533 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS256 | Reference_Implementation | reference | end_to_end | 8837.727833 | 3200.210578 | 2.761608 | 52143.971033 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS512 | Reference_Implementation | reference | keygen | 364.413767 | 208.206900 | 1.750248 | 1995.420733 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS512 | Reference_Implementation | reference | sign | 10494.797300 | 3652.061100 | 2.873664 | 60874.873633 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS512 | Reference_Implementation | reference | verify | 254.654167 | 139.693033 | 1.822955 | 1339.820700 |  |  |  |  |  |
| sign | sign-08 | DARTS | DARTS512 | Reference_Implementation | reference | end_to_end | 11113.865233 | 3999.961033 | 2.778493 | 64210.115067 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_128 | Reference_Implementation | reference | keygen | 7169.823600 | 5344.611033 | 1.341505 | 107501.911133 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_128 | Reference_Implementation | reference | sign | 231.152833 | 213.322244 | 1.083585 | 2670.344367 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_128 | Reference_Implementation | reference | verify | 195.875033 | 189.828233 | 1.031854 | 993.069500 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_128 | Reference_Implementation | reference | end_to_end | 7596.851467 | 5747.761511 | 1.321706 | 111165.325000 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_256 | Reference_Implementation | reference | keygen | 130656.134733 | 113994.560633 | 1.146161 | 2254097.959429 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_256 | Reference_Implementation | reference | sign | 2186.540133 | 2124.331378 | 1.029284 | 27219.910714 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_256 | Reference_Implementation | reference | verify | 1414.327867 | 1369.427678 | 1.032788 | 6110.351286 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_256 | Reference_Implementation | reference | end_to_end | 134257.002733 | 117488.319689 | 1.142726 | 2287428.221429 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_512 | Reference_Implementation | reference | keygen | 2726015.194500 | 2524253.325011 | 1.079929 | 53237925.719667 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_512 | Reference_Implementation | reference | sign | 22590.673500 | 22299.303233 | 1.013066 | 285326.819667 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_512 | Reference_Implementation | reference | verify | 16196.569500 | 15845.642111 | 1.022147 | 53884.069333 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_classic_512 | Reference_Implementation | reference | end_to_end | 2764802.437500 | 2562398.270356 | 1.078990 | 53577136.608667 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_128 | Reference_Implementation | reference | keygen | 4987.097267 | 4487.051000 | 1.111442 | 99151.168167 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_128 | Reference_Implementation | reference | sign | 1931.954200 | 1464.326900 | 1.319346 | 26221.481967 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_128 | Reference_Implementation | reference | verify | 1046.798567 | 591.537056 | 1.769625 | 5839.280567 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_128 | Reference_Implementation | reference | end_to_end | 7965.850033 | 6542.914956 | 1.217477 | 131211.930700 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_256 | Reference_Implementation | reference | keygen | 113238.807100 | 106357.989333 | 1.064695 | 2153176.758000 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_256 | Reference_Implementation | reference | sign | 27450.897133 | 22020.847678 | 1.246587 | 392569.750333 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_256 | Reference_Implementation | reference | verify | 10473.301467 | 5624.970822 | 1.861930 | 60017.590000 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_256 | Reference_Implementation | reference | end_to_end | 151163.005700 | 134003.807833 | 1.128050 | 2605764.098333 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_512 | Reference_Implementation | reference | keygen | 2540383.600000 | 2417102.960633 | 1.051003 | 51936443.830000 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_512 | Reference_Implementation | reference | sign | 379403.600000 | 314056.533333 | 1.208074 | 6212783.989000 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_512 | Reference_Implementation | reference | verify | 117695.316600 | 62197.560667 | 1.892282 | 653263.917000 |  |  |  |  |  |
| sign | sign-09 | DOVE | dove_pkc_skc_512 | Reference_Implementation | reference | end_to_end | 3037482.516600 | 2793357.054633 | 1.087395 | 58802491.736000 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-128 | Reference_Implementation | reference | keygen | 781.766733 | 244.465333 | 3.197863 | 10601.536067 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-128 | Reference_Implementation | reference | sign | 297.752767 | 226.295967 | 1.315767 | 2833.079133 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-128 | Reference_Implementation | reference | verify | 125.933233 | 127.593067 | 0.986991 | 807.909733 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-128 | Reference_Implementation | reference | end_to_end | 1205.452733 | 598.354367 | 2.014613 | 14242.524933 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-256 | Reference_Implementation | reference | keygen | 10703.259667 | 2834.311067 | 3.776318 | 156961.509733 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-256 | Reference_Implementation | reference | sign | 1011.044400 | 856.234733 | 1.180803 | 9890.275000 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-256 | Reference_Implementation | reference | verify | 1447.863867 | 1452.840300 | 0.996575 | 8924.190333 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-256 | Reference_Implementation | reference | end_to_end | 13162.167933 | 5143.386100 | 2.559047 | 175775.975067 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-512 | Reference_Implementation | reference | keygen | 238260.034733 | 42836.870767 | 5.562032 | 3120560.468400 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-512 | Reference_Implementation | reference | sign | 6143.815367 | 5141.379100 | 1.194974 | 95809.625400 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-512 | Reference_Implementation | reference | verify | 17692.495733 | 17988.245733 | 0.983559 | 112111.633000 |  |  |  |  |  |
| sign | sign-10 | Facto-DSA | Facto-DSA-512 | Reference_Implementation | reference | end_to_end | 262096.345833 | 65966.495600 | 3.973174 | 3328481.726800 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-160f | Reference_Implementation | reference | keygen | 1843.425067 | 1552.566600 | 1.187340 | 10696.812567 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-160f | Reference_Implementation | reference | sign | 77552.586033 | 76072.625000 | 1.019455 | 417777.328000 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-160f | Reference_Implementation | reference | verify | 1988.118100 | 1722.691800 | 1.154076 | 11390.512533 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-160f | Reference_Implementation | reference | end_to_end | 81384.129200 | 79347.883400 | 1.025662 | 439864.653100 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-160s | Reference_Implementation | reference | keygen | 75976.815429 | 65453.741400 | 1.160771 | 436555.361667 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-160s | Reference_Implementation | reference | sign | 1051758.404714 | 915056.908200 | 1.149391 | 6063335.419333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-160s | Reference_Implementation | reference | verify | 2747.699429 | 2343.108000 | 1.172673 | 15748.069667 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-160s | Reference_Implementation | reference | end_to_end | 1130482.919571 | 982853.757600 | 1.150205 | 6515638.850667 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-256f | Reference_Implementation | reference | keygen | 5881.448667 | 6018.375000 | 0.977249 | 34245.164500 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-256f | Reference_Implementation | reference | sign | 122355.856933 | 116730.967000 | 1.048187 | 710206.444150 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-256f | Reference_Implementation | reference | verify | 3360.097167 | 2929.683600 | 1.146915 | 18663.762500 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-256f | Reference_Implementation | reference | end_to_end | 131597.402767 | 125679.025600 | 1.047091 | 763115.371150 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-256s | Reference_Implementation | reference | keygen | 61145.387846 | 52098.908000 | 1.173640 | 357365.194333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-256s | Reference_Implementation | reference | sign | 1138076.243615 | 987210.375200 | 1.152820 | 6770762.045000 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-256s | Reference_Implementation | reference | verify | 4872.038385 | 4127.575000 | 1.180363 | 28867.236333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-256s | Reference_Implementation | reference | end_to_end | 1204093.669846 | 1043436.858200 | 1.153969 | 7156994.475667 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-384f | Reference_Implementation | reference | keygen | 84693.634222 | 49552.733600 | 1.709162 | 479687.000667 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-384f | Reference_Implementation | reference | sign | 1586296.856444 | 928623.558200 | 1.708224 | 9106230.337667 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-384f | Reference_Implementation | reference | verify | 16410.926000 | 9513.491600 | 1.725016 | 92435.125000 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-384f | Reference_Implementation | reference | end_to_end | 1687401.416667 | 987689.783400 | 1.708433 | 9678352.463333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-384s | Reference_Implementation | reference | keygen | 412709.736000 | 245746.458200 | 1.679413 | 2410711.695333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-384s | Reference_Implementation | reference | sign | 5681564.069333 | 3378260.725200 | 1.681802 | 32785074.348667 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-384s | Reference_Implementation | reference | verify | 6944.250000 | 4152.925000 | 1.672135 | 39865.694333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-384s | Reference_Implementation | reference | end_to_end | 6101218.055333 | 3628160.108400 | 1.681629 | 35235651.738333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-512f | Reference_Implementation | reference | keygen | 224144.542000 | 142372.291600 | 1.574355 | 1289595.681333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-512f | Reference_Implementation | reference | sign | 3147810.858600 | 1965414.250200 | 1.601602 | 18116727.078000 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-512f | Reference_Implementation | reference | verify | 20402.249800 | 12638.966600 | 1.614234 | 115967.389000 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-512f | Reference_Implementation | reference | end_to_end | 3392357.650400 | 2120425.508400 | 1.599848 | 19522290.148333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-512s | Reference_Implementation | reference | keygen | 892695.735667 | 558707.033400 | 1.597789 | 5190926.280333 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-512s | Reference_Implementation | reference | sign | 10863320.764000 | 6815836.491800 | 1.593835 | 62761528.210000 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-512s | Reference_Implementation | reference | verify | 14736.055667 | 9379.358200 | 1.571116 | 86567.208667 |  |  |  |  |  |
| sign | sign-11 | FlexTree | Flextree-512s | Reference_Implementation | reference | end_to_end | 11770752.555333 | 7383922.883400 | 1.594106 | 68039021.699000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-160F | Reference_Implementation | reference | keygen | 3601.721636 | 87.891600 | 40.979134 | 9878.981714 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-160F | Reference_Implementation | reference | sign | 310015.274636 | 33561.675000 | 9.237181 | 980266.042286 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-160F | Reference_Implementation | reference | verify | 195766.092591 | 26068.016800 | 7.509819 | 581492.738429 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-160F | Reference_Implementation | reference | end_to_end | 509383.088864 | 59717.583400 | 8.529868 | 1571637.762429 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-160S | Reference_Implementation | reference | keygen | 3585.683647 | 83.724800 | 42.827020 | 9875.249800 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-160S | Reference_Implementation | reference | sign | 391741.125118 | 117046.966600 | 3.346871 | 1429274.659000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-160S | Reference_Implementation | reference | verify | 267668.541647 | 95060.375000 | 2.815774 | 959139.983800 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-160S | Reference_Implementation | reference | end_to_end | 662995.350412 | 212191.066400 | 3.124521 | 2398289.892600 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-256F | Reference_Implementation | reference | keygen | 9297.729333 | 153.166600 | 60.703374 | 25512.931000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-256F | Reference_Implementation | reference | sign | 1276644.937333 | 114065.933200 | 11.192167 | 4100319.474333 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-256F | Reference_Implementation | reference | verify | 804573.659667 | 74574.008400 | 10.788929 | 2317158.376333 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-256F | Reference_Implementation | reference | end_to_end | 2090516.326333 | 188793.108200 | 11.073054 | 6442990.781667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-256S | Reference_Implementation | reference | keygen | 9214.114750 | 145.908200 | 63.150082 | 25507.639000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-256S | Reference_Implementation | reference | sign | 1851856.854250 | 653200.600000 | 2.835051 | 7141389.572667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-256S | Reference_Implementation | reference | verify | 1372877.541750 | 627135.025200 | 2.189126 | 5444072.072000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-256S | Reference_Implementation | reference | end_to_end | 3233948.510750 | 1280481.533400 | 2.525572 | 12610969.283667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-384F | Reference_Implementation | reference | keygen | 21993.194000 | 364.358400 | 60.361430 | 60625.388667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-384F | Reference_Implementation | reference | sign | 4634960.249667 | 338848.941800 | 13.678544 | 14705540.229333 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-384F | Reference_Implementation | reference | verify | 2927864.833333 | 255874.058400 | 11.442601 | 8504038.684333 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-384F | Reference_Implementation | reference | end_to_end | 7584818.277000 | 595087.358600 | 12.745722 | 23270204.302333 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-384S | Reference_Implementation | reference | keygen | 21878.680667 | 336.599800 | 64.999090 | 60782.153000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-384S | Reference_Implementation | reference | sign | 5833558.013667 | 1420118.666600 | 4.107796 | 21262725.677000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-384S | Reference_Implementation | reference | verify | 4137809.139000 | 1349674.841800 | 3.065782 | 15002339.062667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-384S | Reference_Implementation | reference | end_to_end | 9993245.833333 | 2770130.108200 | 3.607501 | 36325846.892667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-512F | Reference_Implementation | reference | keygen | 40457.986000 | 586.674800 | 68.961520 | 113940.069667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-512F | Reference_Implementation | reference | sign | 11804469.861333 | 649795.116800 | 18.166449 | 37804377.240000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-512F | Reference_Implementation | reference | verify | 7175602.222333 | 469314.225000 | 15.289548 | 21313231.496333 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-512F | Reference_Implementation | reference | end_to_end | 19020530.069667 | 1119696.016600 | 16.987227 | 59231548.806000 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-512S | Reference_Implementation | reference | keygen | 42125.069000 | 1202.416800 | 35.033666 | 113989.208667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-512S | Reference_Implementation | reference | sign | 14754907.041667 | 2856043.567000 | 5.166205 | 50533799.385333 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-512S | Reference_Implementation | reference | verify | 9934088.902667 | 2631109.825000 | 3.775627 | 33891099.363667 |  |  |  |  |  |
| sign | sign-12 | Galas Signature Scheme | Galas-512S | Reference_Implementation | reference | end_to_end | 24731121.013333 | 5488355.808800 | 4.506107 | 84538887.957667 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall128f | Reference_Implementation | reference | keygen | 821.354133 | 852.150511 | 0.963860 | 2251.629167 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall128f | Reference_Implementation | reference | sign | 10969.223533 | 6501.337967 | 1.687226 | 122935.847367 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall128f | Reference_Implementation | reference | verify | 8810.122233 | 4456.467567 | 1.976930 | 106325.266633 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall128f | Reference_Implementation | reference | end_to_end | 20600.699900 | 11809.956044 | 1.744350 | 231512.743167 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall128s | Reference_Implementation | reference | keygen | 824.419433 | 854.165767 | 0.965175 | 1884.031375 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall128s | Reference_Implementation | reference | sign | 58602.650033 | 26023.817511 | 2.251885 | 726297.849250 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall128s | Reference_Implementation | reference | verify | 51791.640300 | 18705.689767 | 2.768764 | 686122.088750 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall128s | Reference_Implementation | reference | end_to_end | 111218.709767 | 45583.673044 | 2.439880 | 1414303.969375 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall192f | Reference_Implementation | reference | keygen | 2226.663800 | 2134.072656 | 1.043387 | 4640.097267 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall192f | Reference_Implementation | reference | sign | 34473.626367 | 19771.319900 | 1.743618 | 393316.447333 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall192f | Reference_Implementation | reference | verify | 26297.256967 | 12180.060644 | 2.159042 | 329345.105733 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall192f | Reference_Implementation | reference | end_to_end | 62997.547133 | 34085.453200 | 1.848224 | 727301.650333 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall192s | Reference_Implementation | reference | keygen | 1808.782296 | 2136.022222 | 0.846799 | 9548.389000 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall192s | Reference_Implementation | reference | sign | 194628.536926 | 56397.262444 | 3.451028 | 2699821.168333 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall192s | Reference_Implementation | reference | verify | 184337.223815 | 48333.564833 | 3.813855 | 2627233.196000 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall192s | Reference_Implementation | reference | end_to_end | 380774.543037 | 106866.849500 | 3.563074 | 5336602.753333 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall256f | Reference_Implementation | reference | keygen | 4750.398600 | 4836.245800 | 0.982249 | 7587.125143 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall256f | Reference_Implementation | reference | sign | 76924.902833 | 48054.107900 | 1.600798 | 881972.744714 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall256f | Reference_Implementation | reference | verify | 56721.137533 | 27801.108367 | 2.040247 | 720313.589571 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall256f | Reference_Implementation | reference | end_to_end | 138396.438967 | 80691.462067 | 1.715131 | 1609873.459429 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall256s | Reference_Implementation | reference | keygen | 4381.825438 | 4838.616678 | 0.905595 | 7501.958333 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall256s | Reference_Implementation | reference | sign | 342153.307375 | 98804.477322 | 3.462933 | 5099792.489333 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall256s | Reference_Implementation | reference | verify | 321510.413938 | 79151.544989 | 4.061960 | 4941648.210333 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall256s | Reference_Implementation | reference | end_to_end | 668045.546750 | 182794.638989 | 3.654623 | 10048942.658000 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall512f | Reference_Implementation | reference | keygen | 16048.958300 | 5601.689778 | 2.865021 | 19638.264000 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall512f | Reference_Implementation | reference | sign | 688078.100000 | 670160.865667 | 1.026736 | 4982189.877000 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall512f | Reference_Implementation | reference | verify | 456059.608300 | 431310.134333 | 1.057382 | 3113500.376667 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall512f | Reference_Implementation | reference | end_to_end | 1160186.666600 | 1107072.689778 | 1.047977 | 8115328.517667 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall512s | Reference_Implementation | reference | keygen | 5587.486333 | 5572.865444 | 1.002624 | 19592.986000 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall512s | Reference_Implementation | reference | sign | 2411311.014000 | 2102243.120111 | 1.147018 | 14295516.090333 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall512s | Reference_Implementation | reference | verify | 2202230.222333 | 1880116.120333 | 1.171327 | 12392741.227667 |  |  |  |  |  |
| sign | sign-13 | GreatWall Signature Algorithm | GreatWall512s | Reference_Implementation | reference | end_to_end | 4619128.722667 | 3987932.105889 | 1.158277 | 26707850.304000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-160f | Reference_Implementation | reference | keygen | 3255.216567 | 1546.442656 | 2.104971 | 19177.833214 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-160f | Reference_Implementation | reference | sign | 59663.794400 | 52553.995856 | 1.135286 | 402376.788786 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-160f | Reference_Implementation | reference | verify | 50951.616667 | 48810.545878 | 1.043865 | 359458.372143 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-160f | Reference_Implementation | reference | end_to_end | 113870.627633 | 102910.984389 | 1.106496 | 781012.994143 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-160s | Reference_Implementation | reference | keygen | 3212.900846 | 1537.008200 | 2.090360 | 19150.555333 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-160s | Reference_Implementation | reference | sign | 417249.657154 | 389148.125000 | 1.072213 | 2993080.876667 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-160s | Reference_Implementation | reference | verify | 406841.993538 | 383933.983200 | 1.059667 | 2939200.473667 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-160s | Reference_Implementation | reference | end_to_end | 827304.551538 | 774619.116400 | 1.068015 | 5951431.905667 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-256f | Reference_Implementation | reference | keygen | 22315.570867 | 9583.800000 | 2.328468 | 125601.925400 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-256f | Reference_Implementation | reference | sign | 179415.465200 | 134082.375000 | 1.338099 | 1183451.775400 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-256f | Reference_Implementation | reference | verify | 133742.776300 | 114567.966600 | 1.167366 | 920766.925600 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-256f | Reference_Implementation | reference | end_to_end | 335473.812367 | 258234.141600 | 1.299107 | 2229820.626400 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-256s | Reference_Implementation | reference | keygen | 22055.908400 | 9672.200000 | 2.280340 | 126174.528000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-256s | Reference_Implementation | reference | sign | 1186410.275200 | 1082343.683200 | 1.096149 | 8491446.462333 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-256s | Reference_Implementation | reference | verify | 1153708.775200 | 1054828.975000 | 1.093740 | 8206261.795667 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-256s | Reference_Implementation | reference | end_to_end | 2362174.958800 | 2146844.858200 | 1.100301 | 16823882.786000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-384f | Reference_Implementation | reference | keygen | 93601.720700 | 22718.592000 | 4.120049 | 536643.014000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-384f | Reference_Implementation | reference | sign | 620538.433500 | 387035.075200 | 1.603313 | 4102555.530000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-384f | Reference_Implementation | reference | verify | 426116.658300 | 340312.050000 | 1.252135 | 3006384.307000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-384f | Reference_Implementation | reference | end_to_end | 1140256.812500 | 750065.717200 | 1.520209 | 7645582.851000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-384s | Reference_Implementation | reference | keygen | 91309.805333 | 23064.216600 | 3.958938 | 536588.486000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-384s | Reference_Implementation | reference | sign | 3390777.292000 | 3110721.191600 | 1.090029 | 25435082.706667 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-384s | Reference_Implementation | reference | verify | 3184946.486333 | 3060145.541600 | 1.040783 | 24146329.733667 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-384s | Reference_Implementation | reference | end_to_end | 6667033.583667 | 6193930.949800 | 1.076382 | 50118000.926333 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-512f | Reference_Implementation | reference | keygen | 270305.953778 | 62424.308400 | 4.330139 | 1553348.820333 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-512f | Reference_Implementation | reference | sign | 848752.259222 | 228822.966800 | 3.709209 | 4897960.724667 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-512f | Reference_Implementation | reference | verify | 323182.208222 | 102474.617000 | 3.153778 | 1785774.154000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-512f | Reference_Implementation | reference | end_to_end | 1442240.421222 | 393721.892200 | 3.663094 | 8237083.699000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-512s | Reference_Implementation | reference | keygen | 271030.118333 | 65579.416600 | 4.132853 | 1552001.570667 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-512s | Reference_Implementation | reference | sign | 1281401.882000 | 520045.350200 | 2.464019 | 6940401.725000 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-512s | Reference_Implementation | reference | verify | 681546.951333 | 365124.933200 | 1.866613 | 3577779.154333 |  |  |  |  |  |
| sign | sign-14 | Lynxer | Lynxer-512s | Reference_Implementation | reference | end_to_end | 2233978.951667 | 950749.700000 | 2.349703 | 12070182.450000 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa128 | Reference_Implementation | reference | keygen | 333.665233 | 224.108333 | 1.488857 | 2044.261300 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa128 | Reference_Implementation | reference | sign | 961.734667 | 716.684211 | 1.341922 | 5860.457033 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa128 | Reference_Implementation | reference | verify | 352.788900 | 235.850978 | 1.495813 | 2121.405533 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa128 | Reference_Implementation | reference | end_to_end | 1648.188800 | 1176.643522 | 1.400755 | 10026.123867 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa192 | Reference_Implementation | reference | keygen | 808.741533 | 454.319956 | 1.780114 | 4862.401367 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa192 | Reference_Implementation | reference | sign | 1691.494500 | 1060.142600 | 1.595535 | 10627.029233 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa192 | Reference_Implementation | reference | verify | 850.562533 | 465.651833 | 1.826606 | 5057.959667 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa192 | Reference_Implementation | reference | end_to_end | 3350.798567 | 1980.114389 | 1.692225 | 20547.390267 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa256 | Reference_Implementation | reference | keygen | 496.066733 | 353.861122 | 1.401868 | 3287.770733 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa256 | Reference_Implementation | reference | sign | 1386.416700 | 1400.759278 | 0.989761 | 10074.829267 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa256 | Reference_Implementation | reference | verify | 516.313933 | 364.318522 | 1.417205 | 3488.790200 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa256 | Reference_Implementation | reference | end_to_end | 2398.797367 | 2118.938922 | 1.132075 | 16851.390200 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa512 | Reference_Implementation | reference | keygen | 1400.445833 | 962.885633 | 1.454426 | 9507.600033 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa512 | Reference_Implementation | reference | sign | 3129.238900 | 2253.988844 | 1.388312 | 21926.594367 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa512 | Reference_Implementation | reference | verify | 1465.977733 | 1034.382956 | 1.417249 | 10105.049900 |  |  |  |  |  |
| sign | sign-15 | MORNING-ATLAS | lwrdsa512 | Reference_Implementation | reference | end_to_end | 5995.662467 | 4251.257433 | 1.410327 | 41539.244300 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-128 | Reference_Implementation | reference | keygen | 116.883300 | 62.145344 | 1.880805 | 576.681900 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-128 | Reference_Implementation | reference | sign | 321.008267 | 121.625489 | 2.639317 | 1515.788867 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-128 | Reference_Implementation | reference | verify | 137.313967 | 56.847178 | 2.415493 | 653.400000 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-128 | Reference_Implementation | reference | end_to_end | 575.205533 | 240.618011 | 2.390534 | 2745.870767 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-256 | Reference_Implementation | reference | keygen | 210.516600 | 171.687456 | 1.226162 | 1100.604267 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-256 | Reference_Implementation | reference | sign | 611.024967 | 499.779644 | 1.222589 | 3010.406900 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-256 | Reference_Implementation | reference | verify | 263.034700 | 226.137978 | 1.163160 | 1275.259667 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-256 | Reference_Implementation | reference | end_to_end | 1084.576267 | 897.605078 | 1.208300 | 5386.270833 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-512 | Reference_Implementation | reference | keygen | 565.516600 | 370.633822 | 1.525809 | 2843.516600 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-512 | Reference_Implementation | reference | sign | 2579.338900 | 1566.798211 | 1.646248 | 12444.041700 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-512 | Reference_Implementation | reference | verify | 683.387467 | 457.030100 | 1.495279 | 3231.623600 |  |  |  |  |  |
| sign | sign-16 | Octarine | Octarine-512 | Reference_Implementation | reference | end_to_end | 3828.242967 | 2394.462133 | 1.598790 | 18519.181900 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | Reference_Implementation | reference | keygen | 315.423633 | 125.189833 | 2.519563 | 1685.911200 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | Reference_Implementation | reference | sign | 360.418100 | 132.092611 | 2.728526 | 2211.863933 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | Reference_Implementation | reference | verify | 300.790133 | 125.217622 | 2.402139 | 1593.127800 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-128 | Reference_Implementation | reference | end_to_end | 976.631867 | 382.500067 | 2.553285 | 5490.902933 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | Reference_Implementation | reference | keygen | 503.276333 | 181.826867 | 2.767888 | 2861.908400 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | Reference_Implementation | reference | sign | 639.352833 | 226.966700 | 2.816946 | 3595.165233 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | Reference_Implementation | reference | verify | 485.719533 | 178.908322 | 2.714907 | 2699.927800 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-256 | Reference_Implementation | reference | end_to_end | 1628.348700 | 587.701889 | 2.770705 | 9157.001433 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | Reference_Implementation | reference | keygen | 1005.901233 | 290.710222 | 3.460151 | 5685.044567 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | Reference_Implementation | reference | sign | 1472.051400 | 451.630044 | 3.259419 | 8295.977900 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | Reference_Implementation | reference | verify | 976.188833 | 298.796267 | 3.267072 | 5496.734767 |  |  |  |  |  |
| sign | sign-17 | OPS Digital Signature Algorithm | OPSsig-512 | Reference_Implementation | reference | end_to_end | 3454.141467 | 1041.136533 | 3.317664 | 19477.757233 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-128 | Reference_Implementation | reference | keygen | 338.309667 | 200.302767 | 1.688991 | 1979.486067 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-128 | Reference_Implementation | reference | sign | 4246.816733 | 2669.487500 | 1.590873 | 23070.651567 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-128 | Reference_Implementation | reference | verify | 3629.705500 | 2212.307033 | 1.640688 | 19684.793000 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-128 | Reference_Implementation | reference | end_to_end | 8214.831900 | 5082.097300 | 1.616426 | 44734.930633 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-256 | Reference_Implementation | reference | keygen | 11202.671267 | 5233.644433 | 2.140511 | 64287.014000 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-256 | Reference_Implementation | reference | sign | 927483.744967 | 639263.852833 | 1.450862 | 16578664.007667 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-256 | Reference_Implementation | reference | verify | 195108.665722 | 116980.918100 | 1.667867 | 988715.640000 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-256 | Reference_Implementation | reference | end_to_end | 1133795.081956 | 761478.415367 | 1.488939 | 17631666.661667 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-384 | Reference_Implementation | reference | keygen | 38713.194667 | 10262.856900 | 3.772165 | 218577.916333 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-384 | Reference_Implementation | reference | sign | 980670.041667 | 448587.954067 | 2.186127 | 5260258.752333 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-384 | Reference_Implementation | reference | verify | 920842.743000 | 396759.516700 | 2.320909 | 4677261.641667 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-384 | Reference_Implementation | reference | end_to_end | 1940225.979333 | 855610.327667 | 2.267651 | 10156098.310333 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-512 | Reference_Implementation | reference | keygen | 65963.555667 | 15968.838933 | 4.130767 | 363919.222667 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-512 | Reference_Implementation | reference | sign | 1817918.083333 | 1458074.705500 | 1.246794 | 9667763.588000 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-512 | Reference_Implementation | reference | verify | 1722975.014000 | 768569.637567 | 2.241794 | 8765303.976000 |  |  |  |  |  |
| sign | sign-18 | Origami | Origami-512 | Reference_Implementation | reference | end_to_end | 3606856.653000 | 2242613.182000 | 1.608328 | 18796986.786667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-128f | Reference_Implementation | reference | keygen | 1456.313967 | 1270.512911 | 1.146241 | 5273.033333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-128f | Reference_Implementation | reference | sign | 28109.629133 | 23569.807400 | 1.192612 | 101407.714000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-128f | Reference_Implementation | reference | verify | 798.312533 | 643.474100 | 1.240629 | 2679.972133 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-128f | Reference_Implementation | reference | end_to_end | 30364.255633 | 25483.794411 | 1.191512 | 109360.719467 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-128s | Reference_Implementation | reference | keygen | 48113.455148 | 38754.879622 | 1.241481 | 163980.494625 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-128s | Reference_Implementation | reference | sign | 505976.666704 | 409462.268478 | 1.235710 | 1704285.454000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-128s | Reference_Implementation | reference | verify | 1934.782407 | 1542.453289 | 1.254354 | 6532.005000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-128s | Reference_Implementation | reference | end_to_end | 556024.904259 | 449759.601389 | 1.236271 | 1874797.953625 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-192f | Reference_Implementation | reference | keygen | 2242.004167 | 1760.955078 | 1.273175 | 7848.529233 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-192f | Reference_Implementation | reference | sign | 43756.838867 | 34870.228744 | 1.254848 | 157603.402833 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-192f | Reference_Implementation | reference | verify | 1223.095833 | 916.313400 | 1.334801 | 4044.955600 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-192f | Reference_Implementation | reference | end_to_end | 47221.938867 | 37547.497222 | 1.257659 | 169496.887667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-192s | Reference_Implementation | reference | keygen | 81783.552188 | 64768.377789 | 1.262708 | 285173.675200 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-192s | Reference_Implementation | reference | sign | 855677.552062 | 674606.704156 | 1.268409 | 2994550.684600 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-192s | Reference_Implementation | reference | verify | 2953.927000 | 2307.911167 | 1.279914 | 10204.750000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-192s | Reference_Implementation | reference | end_to_end | 940415.031250 | 741682.993111 | 1.267947 | 3289929.109800 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-256f | Reference_Implementation | reference | keygen | 4565.588933 | 3544.729700 | 1.287994 | 15854.681900 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-256f | Reference_Implementation | reference | sign | 89044.380633 | 68723.985200 | 1.295681 | 315078.386100 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-256f | Reference_Implementation | reference | verify | 2408.840467 | 1791.155167 | 1.344853 | 8040.415300 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-256f | Reference_Implementation | reference | end_to_end | 96018.810033 | 74059.870067 | 1.296503 | 338973.483300 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-256s | Reference_Implementation | reference | keygen | 60385.402778 | 45729.563367 | 1.320489 | 205763.258600 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-256s | Reference_Implementation | reference | sign | 804270.638889 | 607865.035222 | 1.323107 | 2791006.909800 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-256s | Reference_Implementation | reference | verify | 5268.731389 | 3961.822711 | 1.329876 | 18033.241600 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-256s | Reference_Implementation | reference | end_to_end | 869924.773056 | 657556.421300 | 1.322966 | 3014803.410000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-384f | Reference_Implementation | reference | keygen | 10911.873633 | 7306.451867 | 1.493457 | 35845.394154 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-384f | Reference_Implementation | reference | sign | 340220.697200 | 247705.367178 | 1.373489 | 1142154.058154 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-384f | Reference_Implementation | reference | verify | 6031.400000 | 4034.387000 | 1.494998 | 19441.282000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-384f | Reference_Implementation | reference | end_to_end | 357163.970833 | 259046.206044 | 1.378765 | 1197440.734308 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-384s | Reference_Implementation | reference | keygen | 107131.308300 | 104925.383400 | 1.021024 | 348600.458667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-384s | Reference_Implementation | reference | sign | 1490800.916800 | 1460992.275200 | 1.020403 | 4963969.433000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-384s | Reference_Implementation | reference | verify | 9468.387600 | 9356.241800 | 1.011986 | 30676.305333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-384s | Reference_Implementation | reference | end_to_end | 1607400.612700 | 1575273.900400 | 1.020394 | 5343246.197000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-512f | Reference_Implementation | reference | keygen | 36859.208412 | 35850.850000 | 1.028126 | 121832.900400 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-512f | Reference_Implementation | reference | sign | 844337.514824 | 821905.183400 | 1.027293 | 2865517.301200 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-512f | Reference_Implementation | reference | verify | 19819.357647 | 19276.016600 | 1.028187 | 65403.391600 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-512f | Reference_Implementation | reference | end_to_end | 901016.080882 | 877032.050000 | 1.027347 | 3052753.593200 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-512s | Reference_Implementation | reference | keygen | 383958.854250 | 373536.775000 | 1.027901 | 1270200.236667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-512s | Reference_Implementation | reference | sign | 3553123.718500 | 3455159.508400 | 1.028353 | 12065204.936333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-512s | Reference_Implementation | reference | verify | 6273.854250 | 6182.266600 | 1.014815 | 20708.944667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SHAKE-512s | Reference_Implementation | reference | end_to_end | 3943356.427000 | 3834878.550000 | 1.028287 | 13356114.117667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-128f | Reference_Implementation | reference | keygen | 1478.255467 | 1411.491167 | 1.047301 | 7773.554200 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-128f | Reference_Implementation | reference | sign | 30095.462700 | 27725.709222 | 1.085471 | 153822.186167 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-128f | Reference_Implementation | reference | verify | 839.742933 | 774.265289 | 1.084567 | 4342.064033 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-128f | Reference_Implementation | reference | end_to_end | 32413.461100 | 29911.465678 | 1.083647 | 165937.804400 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-128s | Reference_Implementation | reference | keygen | 48015.603360 | 44218.333400 | 1.085875 | 244361.108400 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-128s | Reference_Implementation | reference | sign | 559115.770080 | 532853.658200 | 1.049286 | 2904861.826400 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-128s | Reference_Implementation | reference | verify | 1936.356560 | 1785.108400 | 1.084728 | 9918.300000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-128s | Reference_Implementation | reference | end_to_end | 609067.730000 | 578857.100000 | 1.052190 | 3159141.234800 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-192f | Reference_Implementation | reference | keygen | 3887.223567 | 3570.274800 | 1.088774 | 20146.825033 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-192f | Reference_Implementation | reference | sign | 76929.733367 | 73798.850200 | 1.042425 | 396406.105733 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-192f | Reference_Implementation | reference | verify | 2043.169600 | 1972.133400 | 1.036020 | 10615.487567 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-192f | Reference_Implementation | reference | end_to_end | 82860.126533 | 79341.258400 | 1.044351 | 427168.418333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-192s | Reference_Implementation | reference | keygen | 143924.254100 | 142140.225400 | 1.012551 | 752652.583667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-192s | Reference_Implementation | reference | sign | 1496052.279200 | 1466296.624800 | 1.020293 | 7720392.573333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-192s | Reference_Implementation | reference | verify | 5050.996100 | 5075.658200 | 0.995141 | 26838.541667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-192s | Reference_Implementation | reference | end_to_end | 1645027.529400 | 1613512.508400 | 1.019532 | 8499883.698667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-256f | Reference_Implementation | reference | keygen | 7832.188867 | 7204.775200 | 1.087083 | 40593.467211 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-256f | Reference_Implementation | reference | sign | 152432.988833 | 140075.749800 | 1.088218 | 762800.083632 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-256f | Reference_Implementation | reference | verify | 4033.984800 | 3743.808800 | 1.077508 | 20650.958421 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-256f | Reference_Implementation | reference | end_to_end | 164299.162500 | 151024.333800 | 1.087899 | 824044.509263 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-256s | Reference_Implementation | reference | keygen | 103376.833364 | 96459.416600 | 1.071713 | 535492.055667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-256s | Reference_Implementation | reference | sign | 1354833.303091 | 1277609.800000 | 1.060444 | 6859990.003667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-256s | Reference_Implementation | reference | verify | 8974.579636 | 8637.133400 | 1.039069 | 46614.333000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-256s | Reference_Implementation | reference | end_to_end | 1467184.716091 | 1382706.350000 | 1.061096 | 7442096.392333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384f | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384f（实验） | Reference_Implementation | reference | keygen | 42673.124923 |  |  | 212771.264000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384f（实验） | Reference_Implementation | reference | sign | 1173605.182846 |  |  | 5791131.461000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384f（实验） | Reference_Implementation | reference | verify | 22860.477538 |  |  | 113605.514000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384f（实验） | Reference_Implementation | reference | end_to_end | 1239138.785308 |  |  | 6117508.239000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384s | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384s（实验） | Reference_Implementation | reference | keygen | 422970.694333 |  |  | 2097948.542333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384s（实验） | Reference_Implementation | reference | sign | 5544097.097333 |  |  | 27716051.249333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384s（实验） | Reference_Implementation | reference | verify | 36016.972000 |  |  | 182213.833667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-384s（实验） | Reference_Implementation | reference | end_to_end | 6003084.763667 |  |  | 29996213.625333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512f | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512f（实验） | Reference_Implementation | reference | keygen | 85271.239500 |  |  | 425219.055667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512f（实验） | Reference_Implementation | reference | sign | 1935378.119875 |  |  | 9657832.907333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512f（实验） | Reference_Implementation | reference | verify | 46185.666750 |  |  | 227370.972333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512f（实验） | Reference_Implementation | reference | end_to_end | 2066835.026125 |  |  | 10310422.935333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512s | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512s（实验） | Reference_Implementation | reference | keygen | 879859.597000 |  |  | 4458141.543667 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512s（实验） | Reference_Implementation | reference | sign | 8004975.666667 |  |  | 40599935.199333 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512s（实验） | Reference_Implementation | reference | verify | 14262.166667 |  |  | 72717.625000 |  |  |  |  |  |
| sign | sign-19 | Phoenix | Phoenix-SM3-512s（实验） | Reference_Implementation | reference | end_to_end | 8899097.430333 |  |  | 45130794.368000 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-128 | Reference_Implementation | reference | keygen | 40.681900 | 18.798233 | 2.164134 | 266.130533 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-128 | Reference_Implementation | reference | sign | 2463.494433 | 1616.689800 | 1.523789 | 15394.415300 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-128 | Reference_Implementation | reference | verify | 1091.613900 | 738.589311 | 1.477971 | 6866.069500 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-128 | Reference_Implementation | reference | end_to_end | 3595.790233 | 2374.077344 | 1.514605 | 22526.615333 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-256 | Reference_Implementation | reference | keygen | 222.347167 | 61.940244 | 3.589704 | 1496.397300 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-256 | Reference_Implementation | reference | sign | 14622.427667 | 7149.338389 | 2.045284 | 86978.386233 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-256 | Reference_Implementation | reference | verify | 6383.772267 | 3529.055044 | 1.808918 | 39124.336167 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-256 | Reference_Implementation | reference | end_to_end | 21228.547100 | 10740.333678 | 1.976526 | 127599.119700 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-384 | Reference_Implementation | reference | keygen | 489.729233 | 123.442156 | 3.967277 | 3166.122200 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-384 | Reference_Implementation | reference | sign | 36372.990133 | 15310.873089 | 2.375631 | 208430.423733 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-384 | Reference_Implementation | reference | verify | 16076.087533 | 7564.873178 | 2.125097 | 96692.454233 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-384 | Reference_Implementation | reference | end_to_end | 52938.806900 | 22999.188422 | 2.301768 | 308289.000167 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-512 | Reference_Implementation | reference | keygen | 1171.831900 | 209.772656 | 5.586199 | 7303.722824 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-512 | Reference_Implementation | reference | sign | 85275.763833 | 26977.986044 | 3.160939 | 473316.537059 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-512 | Reference_Implementation | reference | verify | 37195.826467 | 13284.447167 | 2.799953 | 218267.137294 |  |  |  |  |  |
| sign | sign-20 | Qing Luan | QingLuan-512 | Reference_Implementation | reference | end_to_end | 123643.422200 | 40472.205867 | 3.055021 | 698887.397176 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | Reference_Implementation | reference | keygen | 1767.038967 | 809.118644 | 2.183906 | 10289.890364 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | Reference_Implementation | reference | sign | 70120.512467 | 6376.791656 | 10.996206 | 475487.394455 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | Reference_Implementation | reference | verify | 64366.616500 | 5092.536544 | 12.639402 | 450795.970182 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160f | Reference_Implementation | reference | end_to_end | 136254.167933 | 12278.446844 | 11.097020 | 936573.255000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | Reference_Implementation | reference | keygen | 1809.724900 | 910.823144 | 1.986911 | 10121.166667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | Reference_Implementation | reference | sign | 504819.129200 | 26193.203156 | 19.272906 | 3639606.932000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | Reference_Implementation | reference | verify | 496285.733600 | 21556.001333 | 23.023089 | 3606273.376667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-160s | Reference_Implementation | reference | end_to_end | 1002914.587700 | 48660.027633 | 20.610646 | 7256001.475333 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | Reference_Implementation | reference | keygen | 4155.576367 | 2130.417100 | 1.950593 | 23287.342000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | Reference_Implementation | reference | sign | 157171.333333 | 14732.240800 | 10.668529 | 1082018.317000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | Reference_Implementation | reference | verify | 149473.023533 | 11778.924022 | 12.689871 | 1036796.725600 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256f | Reference_Implementation | reference | end_to_end | 310799.933233 | 28641.581922 | 10.851354 | 2142102.384600 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | Reference_Implementation | reference | keygen | 4091.374750 | 2300.071789 | 1.778803 | 23065.027667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | Reference_Implementation | reference | sign | 1428795.562500 | 58115.902722 | 24.585277 | 10333602.477000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | Reference_Implementation | reference | verify | 1420245.020750 | 48379.819433 | 29.356146 | 10267114.894000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-256s | Reference_Implementation | reference | end_to_end | 2853131.958000 | 108795.793944 | 26.224653 | 20623782.398667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | Reference_Implementation | reference | keygen | 10362.590333 | 8050.074600 | 1.287266 | 59666.833333 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | Reference_Implementation | reference | sign | 439984.611250 | 420822.400200 | 1.045535 | 3181989.196000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | Reference_Implementation | reference | verify | 420045.642333 | 404609.550200 | 1.038151 | 3073664.209667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384f | Reference_Implementation | reference | end_to_end | 870392.843917 | 833482.025000 | 1.044285 | 6315320.239000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | Reference_Implementation | reference | keygen | 10202.458333 | 8368.541600 | 1.219144 | 58519.069667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | Reference_Implementation | reference | sign | 3842529.500000 | 3793505.691600 | 1.012923 | 28739915.499667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | Reference_Implementation | reference | verify | 3789262.347000 | 3746696.225200 | 1.011361 | 28479833.874667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-384s | Reference_Implementation | reference | end_to_end | 7641994.305333 | 7548570.458400 | 1.012376 | 57278268.444000 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | Reference_Implementation | reference | keygen | 18127.988900 | 8982.091600 | 2.018237 | 92253.691800 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | Reference_Implementation | reference | sign | 126720.884667 | 98112.975000 | 1.291581 | 544506.746100 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | Reference_Implementation | reference | verify | 107260.440233 | 85886.858200 | 1.248857 | 431559.462800 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512f | Reference_Implementation | reference | end_to_end | 252109.313800 | 192981.924800 | 1.306388 | 1068319.900700 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | Reference_Implementation | reference | keygen | 18247.027778 | 8730.783600 | 2.089964 | 90038.138667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | Reference_Implementation | reference | sign | 600641.976778 | 478744.941800 | 1.254618 | 3093439.779667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | Reference_Implementation | reference | verify | 529154.504556 | 425214.749800 | 1.244441 | 2535342.653667 |  |  |  |  |  |
| sign | sign-21 | ReSolveD-ɑ | ReSolveD-alpha-512s | Reference_Implementation | reference | end_to_end | 1148043.509111 | 912690.475200 | 1.257867 | 5718820.572000 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-128 | Reference_Implementation | reference | keygen | 104886.447233 | 19468.073667 | 5.387613 | 491366.555833 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-128 | Reference_Implementation | reference | sign | 332.568033 | 267.215333 | 1.244569 | 3046.170867 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-128 | Reference_Implementation | reference | verify | 68.891600 | 57.665267 | 1.194681 | 198.230467 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-128 | Reference_Implementation | reference | end_to_end | 105287.906867 | 19792.954267 | 5.319464 | 494610.957167 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-256 | Reference_Implementation | reference | keygen | 341345.043100 | 82104.855500 | 4.157428 | 1285565.768083 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-256 | Reference_Implementation | reference | sign | 600.379233 | 587.493000 | 1.021934 | 5394.031167 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-256 | Reference_Implementation | reference | verify | 123.465200 | 103.122367 | 1.197269 | 466.791417 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-256 | Reference_Implementation | reference | end_to_end | 342068.887533 | 82795.470867 | 4.131493 | 1291426.590667 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-384 | Reference_Implementation | reference | keygen | 983775.643438 | 362163.362600 | 2.716386 | 5961755.127667 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-384 | Reference_Implementation | reference | sign | 1018.518250 | 984.790367 | 1.034249 | 10336.042000 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-384 | Reference_Implementation | reference | verify | 144.869688 | 130.273667 | 1.112041 | 741.319667 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-384 | Reference_Implementation | reference | end_to_end | 984939.031375 | 363278.426633 | 2.711251 | 5972832.489333 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-512 | Reference_Implementation | reference | keygen | 1147902.955400 | 345494.172267 | 3.322496 | 6744587.780667 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-512 | Reference_Implementation | reference | sign | 1270.233400 | 1254.091667 | 1.012871 | 15599.069000 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-512 | Reference_Implementation | reference | verify | 182.580667 | 173.817967 | 1.050413 | 1100.972333 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SHAKE-512 | Reference_Implementation | reference | end_to_end | 1149355.769467 | 346922.081900 | 3.313008 | 6761287.822000 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-128 | Reference_Implementation | reference | keygen | 68314.601333 | 17132.287367 | 3.987477 | 314188.161233 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-128 | Reference_Implementation | reference | sign | 1537.043067 | 1384.487667 | 1.110189 | 9620.552900 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-128 | Reference_Implementation | reference | verify | 92.109667 | 75.197167 | 1.224909 | 310.401367 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-128 | Reference_Implementation | reference | end_to_end | 69943.754067 | 18591.972200 | 3.762041 | 324119.115500 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-256 | Reference_Implementation | reference | keygen | 283597.388800 | 78851.368100 | 3.596607 | 1446559.372462 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-256 | Reference_Implementation | reference | sign | 3264.252733 | 4439.731967 | 0.735236 | 23038.400692 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-256 | Reference_Implementation | reference | verify | 170.234800 | 144.562500 | 1.177586 | 823.330308 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-256 | Reference_Implementation | reference | end_to_end | 287031.876333 | 83435.662567 | 3.440158 | 1470421.103462 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-384 | Reference_Implementation | reference | keygen | 776141.200050 | 320940.790333 | 2.418331 | 3746510.245167 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-384 | Reference_Implementation | reference | sign | 4200.946000 | 2645.649867 | 1.587869 | 18981.041833 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-384 | Reference_Implementation | reference | verify | 255.387300 | 242.608300 | 1.052673 | 1346.784833 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-384 | Reference_Implementation | reference | end_to_end | 780597.533350 | 323829.048500 | 2.410524 | 3766838.071833 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-512 | Reference_Implementation | reference | keygen | 1084713.553571 | 382450.168000 | 2.836222 | 10237716.533000 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-512 | Reference_Implementation | reference | sign | 6070.976143 | 6778.404267 | 0.895635 | 49649.194333 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-512 | Reference_Implementation | reference | verify | 312.752929 | 319.561200 | 0.978695 | 1891.777667 |  |  |  |  |  |
| sign | sign-22 | Rhyme | Rhyme-SM3-512 | Reference_Implementation | reference | end_to_end | 1091097.282643 | 389548.133467 | 2.800931 | 10289257.505000 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-128 | Reference_Implementation | reference | keygen | 1179.416700 | 846.569422 | 1.393172 | 7001.361033 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-128 | Reference_Implementation | reference | sign | 535.647233 | 400.228211 | 1.338355 | 3529.587467 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-128 | Reference_Implementation | reference | verify | 145.145867 | 115.467589 | 1.257027 | 1074.188967 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-128 | Reference_Implementation | reference | end_to_end | 1860.209800 | 1362.265222 | 1.365527 | 11605.137467 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-256 | Reference_Implementation | reference | keygen | 1146.557000 | 843.963333 | 1.358539 | 6900.756900 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-256 | Reference_Implementation | reference | sign | 838.864000 | 606.011111 | 1.384239 | 5511.726433 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-256 | Reference_Implementation | reference | verify | 194.908300 | 158.323100 | 1.231079 | 1446.886067 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-256 | Reference_Implementation | reference | end_to_end | 2180.329300 | 1608.297544 | 1.355675 | 13859.369400 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-512 | Reference_Implementation | reference | keygen | 3109.865267 | 2139.776844 | 1.453360 | 19156.286033 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-512 | Reference_Implementation | reference | sign | 1658.594433 | 1202.277711 | 1.379544 | 11302.327800 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-512 | Reference_Implementation | reference | verify | 360.152767 | 278.101800 | 1.295039 | 2907.749933 |  |  |  |  |  |
| sign | sign-23 | Shuttle | SHUTTLE-512 | Reference_Implementation | reference | end_to_end | 5128.612467 | 3620.156356 | 1.416683 | 33366.363767 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-128 | Reference_Implementation | reference | keygen | 3613.723767 | 3403.837978 | 1.061662 | 10024.765267 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-128 | Reference_Implementation | reference | sign | 5797.022133 | 5621.908411 | 1.031148 | 33207.887467 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-128 | Reference_Implementation | reference | verify | 2009.745833 | 1792.062500 | 1.121471 | 22204.961167 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-128 | Reference_Implementation | reference | end_to_end | 11420.491733 | 10817.808889 | 1.055712 | 65437.613900 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-256 | Reference_Implementation | reference | keygen | 18880.976467 | 15431.316622 | 1.223549 | 57877.650179 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-256 | Reference_Implementation | reference | sign | 46885.436067 | 43816.834733 | 1.070032 | 267497.949536 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-256 | Reference_Implementation | reference | verify | 13551.390233 | 10555.957922 | 1.283767 | 131768.382536 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-256 | Reference_Implementation | reference | end_to_end | 79317.802767 | 69804.109278 | 1.136291 | 457143.982250 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-512 | Reference_Implementation | reference | keygen | 93706.269913 | 71587.527822 | 1.308975 | 319090.510750 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-512 | Reference_Implementation | reference | sign | 383607.695739 | 373337.549522 | 1.027509 | 2419043.980500 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-512 | Reference_Implementation | reference | verify | 108971.436565 | 85135.117556 | 1.279982 | 1040008.656750 |  |  |  |  |  |
| sign | sign-24 | Sigurd | Sigurd-512 | Reference_Implementation | reference | end_to_end | 586285.402217 | 530060.194900 | 1.106073 | 3778143.148000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | Reference_Implementation | reference | keygen | 5088.972233 | 5091.494422 | 0.999505 | 41903.740367 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | Reference_Implementation | reference | sign | 17040.352800 | 16944.942033 | 1.005631 | 141496.847233 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | Reference_Implementation | reference | verify | 3416.062333 | 3369.819011 | 1.013723 | 30378.397133 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | Reference_Implementation | reference | end_to_end | 25545.387367 | 25406.255467 | 1.005476 | 213778.984733 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | Reference_Implementation | reference | keygen | 2934.311033 | 2901.945367 | 1.011153 | 22853.723567 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | Reference_Implementation | reference | sign | 15894.134767 | 15994.207411 | 0.993743 | 128300.311167 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | Reference_Implementation | reference | verify | 3024.123600 | 3025.399533 | 0.999578 | 26888.419400 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | Reference_Implementation | reference | end_to_end | 21852.569400 | 21921.552311 | 0.996853 | 178042.454133 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | Reference_Implementation | reference | keygen | 7477.048500 | 7425.025000 | 1.007007 | 61595.379200 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | Reference_Implementation | reference | sign | 24729.537500 | 24629.942189 | 1.004044 | 205010.477867 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | Reference_Implementation | reference | verify | 5017.856900 | 4932.410156 | 1.017324 | 43782.607033 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | Reference_Implementation | reference | end_to_end | 37224.442900 | 36987.377344 | 1.006409 | 310388.464100 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | Reference_Implementation | reference | keygen | 4098.280600 | 3975.392100 | 1.030912 | 32367.632000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | Reference_Implementation | reference | sign | 23976.354100 | 23431.740778 | 1.023243 | 183606.332000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | Reference_Implementation | reference | verify | 4346.841667 | 4316.924067 | 1.006930 | 38303.161100 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | Reference_Implementation | reference | end_to_end | 32421.476367 | 31724.056944 | 1.021984 | 254277.125100 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | Reference_Implementation | reference | keygen | 8710.218133 | 8759.034244 | 0.994427 | 44516.901367 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | Reference_Implementation | reference | sign | 29881.793000 | 30168.806967 | 0.990486 | 156743.068300 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | Reference_Implementation | reference | verify | 6575.983300 | 6564.552356 | 1.001741 | 33836.180500 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | Reference_Implementation | reference | end_to_end | 45167.994433 | 45492.393567 | 0.992869 | 235096.150167 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | Reference_Implementation | reference | keygen | 4651.334767 | 4713.193511 | 0.986875 | 24096.634867 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | Reference_Implementation | reference | sign | 28836.782000 | 29540.758333 | 0.976169 | 146621.059767 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | Reference_Implementation | reference | verify | 5760.804167 | 5985.431844 | 0.962471 | 30002.129133 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | Reference_Implementation | reference | end_to_end | 39248.920933 | 40239.383689 | 0.975386 | 200719.823767 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | Reference_Implementation | reference | keygen | 12018.101367 | 12053.690256 | 0.997047 | 92453.886586 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | Reference_Implementation | reference | sign | 38902.084667 | 39169.579589 | 0.993171 | 302687.199862 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | Reference_Implementation | reference | verify | 8215.825033 | 8095.609678 | 1.014849 | 66399.892207 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | Reference_Implementation | reference | end_to_end | 59136.011067 | 59318.879522 | 0.996917 | 461540.978655 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | Reference_Implementation | reference | keygen | 6570.377833 | 6559.742633 | 1.001621 | 49523.520800 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | Reference_Implementation | reference | sign | 35186.469467 | 35360.733756 | 0.995072 | 272044.736233 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | Reference_Implementation | reference | verify | 7058.037433 | 7161.875022 | 0.985501 | 57948.936100 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | Reference_Implementation | reference | end_to_end | 48814.884733 | 49082.351411 | 0.994551 | 379517.193133 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | Reference_Implementation | reference | keygen | 29857.411267 | 29719.715311 | 1.004633 | 217014.593833 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | Reference_Implementation | reference | sign | 100807.645867 | 101145.250411 | 0.996662 | 743922.243500 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | Reference_Implementation | reference | verify | 21982.402800 | 22116.560167 | 0.993934 | 163951.638917 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | Reference_Implementation | reference | end_to_end | 152647.459933 | 152981.525889 | 0.997816 | 1124888.476250 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | Reference_Implementation | reference | keygen | 15878.338900 | 16205.242111 | 0.979827 | 119900.943571 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | Reference_Implementation | reference | sign | 91584.482033 | 93317.109667 | 0.981433 | 678524.729571 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | Reference_Implementation | reference | verify | 19372.751367 | 19549.600422 | 0.990954 | 144520.461286 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | Reference_Implementation | reference | end_to_end | 126835.572300 | 129071.952200 | 0.982673 | 942946.134429 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | Reference_Implementation | reference | keygen | 37437.302733 | 37951.469444 | 0.986452 | 271878.450000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | Reference_Implementation | reference | sign | 120716.474900 | 122685.952744 | 0.983947 | 892020.571200 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | Reference_Implementation | reference | verify | 25309.611067 | 25295.863878 | 1.000543 | 185958.162600 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | Reference_Implementation | reference | end_to_end | 183463.388700 | 185933.286067 | 0.986716 | 1349857.183800 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | Reference_Implementation | reference | keygen | 19880.813767 | 20530.659322 | 0.968348 | 150599.892083 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | Reference_Implementation | reference | sign | 111049.022400 | 113594.973111 | 0.977587 | 799427.820000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | Reference_Implementation | reference | verify | 22055.420800 | 22574.068056 | 0.977025 | 163685.024250 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | Reference_Implementation | reference | end_to_end | 152985.256967 | 156699.700489 | 0.976296 | 1113712.736333 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | Reference_Implementation | reference | keygen | 270617.253900 | 271806.197689 | 0.995626 | 1866352.486667 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | Reference_Implementation | reference | sign | 892809.350000 | 894590.557044 | 0.998009 | 6011064.739000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | Reference_Implementation | reference | verify | 193190.066700 | 188971.180056 | 1.022326 | 1285380.250667 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | Reference_Implementation | reference | end_to_end | 1356616.670600 | 1355367.934789 | 1.000921 | 9162797.476333 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | Reference_Implementation | reference | keygen | 143229.954917 | 145949.445389 | 0.981367 | 1016556.181000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | Reference_Implementation | reference | sign | 813533.868083 | 828238.950444 | 0.982245 | 5429297.030000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | Reference_Implementation | reference | verify | 168441.941000 | 165478.326356 | 1.017909 | 1148055.209333 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | Reference_Implementation | reference | end_to_end | 1125205.764000 | 1139666.722189 | 0.987311 | 7593908.420333 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | Reference_Implementation | reference | keygen | 328834.541500 | 324162.724556 | 1.014412 | 2110737.348000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | Reference_Implementation | reference | sign | 1084986.312500 | 1050464.481000 | 1.032863 | 7216719.836667 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | Reference_Implementation | reference | verify | 230972.562250 | 222194.213878 | 1.039508 | 1517919.765000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | Reference_Implementation | reference | end_to_end | 1644793.416250 | 1596821.419433 | 1.030042 | 10845376.949667 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | Reference_Implementation | reference | keygen | 174987.933400 | 171080.578667 | 1.022839 | 1111095.681000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | Reference_Implementation | reference | sign | 994278.575200 | 992654.732333 | 1.001636 | 6310020.058333 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | Reference_Implementation | reference | verify | 202045.416600 | 200937.120833 | 1.005516 | 1323201.917000 |  |  |  |  |  |
| sign | sign-25 | SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | Reference_Implementation | reference | end_to_end | 1371311.925200 | 1364672.431833 | 1.004865 | 8744317.656333 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | Reference_Implementation | reference | keygen | 22348.704033 | 19780.950200 | 1.129809 | 387684.161333 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | Reference_Implementation | reference | sign | 37452.130567 | 33933.816800 | 1.103682 | 452716.953000 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | Reference_Implementation | reference | verify | 4390.084600 | 4271.041600 | 1.027872 | 90584.788867 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl1 | Reference_Implementation | reference | end_to_end | 64190.919200 | 57985.808600 | 1.107011 | 930985.903200 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | Reference_Implementation | reference | keygen | 55453.413000 | 52328.458400 | 1.059718 | 1251136.750400 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | Reference_Implementation | reference | sign | 246650.074478 | 77902.841800 | 3.166124 | 1302172.767600 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | Reference_Implementation | reference | verify | 11441.634300 | 10861.658200 | 1.053397 | 292438.466800 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl2 | Reference_Implementation | reference | end_to_end | 313545.121778 | 141092.958400 | 2.222259 | 2845747.984800 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | Reference_Implementation | reference | keygen | 136962.149900 | 134491.100000 | 1.018373 | 2822385.029333 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | Reference_Implementation | reference | sign | 208451.047167 | 244126.375200 | 0.853865 | 3359796.946333 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | Reference_Implementation | reference | verify | 25693.004100 | 26930.841800 | 0.954036 | 669958.292000 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl3 | Reference_Implementation | reference | end_to_end | 371106.201167 | 405548.317000 | 0.915073 | 6852140.267667 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | Reference_Implementation | reference | keygen | 1156276.425000 | 1162104.842000 | 0.994985 | 31457484.932000 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | Reference_Implementation | reference | sign | 1662528.450000 | 1658357.266800 | 1.002515 | 31689807.404000 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | Reference_Implementation | reference | verify | 202786.333400 | 203708.883200 | 0.995471 | 7083684.059000 |  |  |  |  |  |
| sign | sign-26 | SQIsign2D-push1/2 | SQIsign2D-lvl4 | Reference_Implementation | reference | end_to_end | 3021591.208400 | 3024170.992000 | 0.999147 | 70230976.395000 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | Reference_Implementation | reference | keygen | 21352.662400 | 21366.549567 | 0.999350 | 124403.099967 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | Reference_Implementation | reference | sign | 39776.569500 | 39453.168544 | 1.008197 | 227538.977867 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | Reference_Implementation | reference | verify | 4362.176333 | 3568.390211 | 1.222449 | 26012.079233 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl1 | Reference_Implementation | reference | end_to_end | 65491.408233 | 64388.108322 | 1.017135 | 377954.157067 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | Reference_Implementation | reference | keygen | 30138.820867 | 29964.119911 | 1.005830 | 179061.329545 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | Reference_Implementation | reference | sign | 71526.487433 | 68201.512567 | 1.048752 | 434318.308909 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | Reference_Implementation | reference | verify | 9411.369300 | 6031.379678 | 1.560401 | 51116.988682 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl2 | Reference_Implementation | reference | end_to_end | 111076.677600 | 104197.012156 | 1.066026 | 664496.627136 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | Reference_Implementation | reference | keygen | 96382.366633 | 97106.974478 | 0.992538 | 600591.804143 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | Reference_Implementation | reference | sign | 214725.381867 | 205195.276367 | 1.046444 | 1268359.571857 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | Reference_Implementation | reference | verify | 38245.894433 | 19436.757422 | 1.967710 | 257854.654714 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl5 | Reference_Implementation | reference | end_to_end | 349353.642933 | 321739.008267 | 1.085829 | 2126806.030714 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | Reference_Implementation | reference | keygen | 1210691.442000 | 776958.445422 | 1.558245 | 10794020.477000 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | Reference_Implementation | reference | sign | 1453183.733000 | 1686677.453744 | 0.861566 | 8220159.462333 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | Reference_Implementation | reference | verify | 189644.250000 | 106357.563500 | 1.783082 | 1345389.404000 |  |  |  |  |  |
| sign | sign-27 | SQIsignTriangle | SQIsignTriangle_lvl6 | Reference_Implementation | reference | end_to_end | 2853519.425000 | 2569993.462667 | 1.110322 | 20359569.343333 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_160f | Reference_Implementation | reference | keygen | 157.656933 | 185.643544 | 0.849245 | 1252.052083 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_160f | Reference_Implementation | reference | sign | 47868.691633 | 47242.345856 | 1.013258 | 463601.708667 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_160f | Reference_Implementation | reference | verify | 42963.215367 | 41836.480067 | 1.026932 | 443858.448083 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_160f | Reference_Implementation | reference | end_to_end | 90989.563933 | 89264.469467 | 1.019326 | 908712.208833 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_160s | Reference_Implementation | reference | keygen | 155.456900 | 154.018478 | 1.009339 | 1236.975000 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_160s | Reference_Implementation | reference | sign | 131444.098500 | 126858.127744 | 1.036150 | 1227317.675600 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_160s | Reference_Implementation | reference | verify | 123366.163833 | 119452.561489 | 1.032763 | 1199353.592000 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_160s | Reference_Implementation | reference | end_to_end | 254965.719233 | 246464.707711 | 1.034492 | 2427908.242600 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_256f | Reference_Implementation | reference | keygen | 263.601400 | 262.044444 | 1.005942 | 2128.361000 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_256f | Reference_Implementation | reference | sign | 99448.843067 | 96402.086556 | 1.031605 | 851542.035333 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_256f | Reference_Implementation | reference | verify | 89450.844400 | 86968.352322 | 1.028545 | 824646.299000 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_256f | Reference_Implementation | reference | end_to_end | 189163.288867 | 183632.483322 | 1.030119 | 1678316.695333 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_256s | Reference_Implementation | reference | keygen | 313.839600 | 259.026811 | 1.211610 | 2111.375000 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_256s | Reference_Implementation | reference | sign | 266394.529150 | 243518.816211 | 1.093938 | 2126003.209667 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_256s | Reference_Implementation | reference | verify | 262111.072800 | 232380.318922 | 1.127940 | 2097922.778667 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_256s | Reference_Implementation | reference | end_to_end | 528819.441550 | 476158.161944 | 1.110596 | 4226037.363333 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_512f | Reference_Implementation | reference | keygen | 99.400444 | 78.402811 | 1.267817 | 573.896000 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_512f | Reference_Implementation | reference | sign | 299318.416889 | 259188.321300 | 1.154830 | 1535858.708750 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_512f | Reference_Implementation | reference | verify | 266124.386667 | 227290.145322 | 1.170858 | 1474807.730250 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_512f | Reference_Implementation | reference | end_to_end | 565542.204000 | 486556.869433 | 1.162335 | 3011240.335000 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_512s | Reference_Implementation | reference | keygen | 83.099600 | 78.732378 | 1.055469 | 566.250000 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_512s | Reference_Implementation | reference | sign | 549237.329200 | 437078.914278 | 1.256609 | 3168818.348667 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_512s | Reference_Implementation | reference | verify | 504437.462400 | 391757.745789 | 1.287626 | 3076130.223667 |  |  |  |  |  |
| sign | sign-28 | SYDO | sydo_512s | Reference_Implementation | reference | end_to_end | 1053757.891200 | 828915.392444 | 1.271249 | 6245514.822333 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins128 | Reference_Implementation | reference | keygen | 200.880500 | 103.421867 | 1.942341 | 1494.137000 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins128 | Reference_Implementation | reference | sign | 178950.633300 | 150969.339367 | 1.185344 | 859123.881143 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins128 | Reference_Implementation | reference | verify | 164742.313900 | 136626.408378 | 1.205787 | 801400.333714 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins128 | Reference_Implementation | reference | end_to_end | 343893.827700 | 287699.169611 | 1.195324 | 1662018.351857 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins256 | Reference_Implementation | reference | keygen | 1168.161375 | 386.041600 | 3.025999 | 8068.971667 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins256 | Reference_Implementation | reference | sign | 646210.104375 | 603779.341400 | 1.070275 | 3219749.154667 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins256 | Reference_Implementation | reference | verify | 627965.583500 | 590163.500200 | 1.064054 | 3014862.945667 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins256 | Reference_Implementation | reference | end_to_end | 1275343.849250 | 1194328.883200 | 1.067833 | 6242681.072000 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins512 | Reference_Implementation | reference | keygen | 7624.347333 | 2265.558000 | 3.365329 | 52567.139000 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins512 | Reference_Implementation | reference | sign | 2711680.041667 | 2531485.225200 | 1.071181 | 13738528.451000 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins512 | Reference_Implementation | reference | verify | 2695964.042000 | 2516525.150000 | 1.071304 | 13586233.520667 |  |  |  |  |  |
| sign | sign-29 | Tins | Tins512 | Reference_Implementation | reference | end_to_end | 5415268.431000 | 5050275.933200 | 1.072272 | 27377329.110667 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-128-Balanced | Reference_Implementation | reference | keygen | 1342.263667 | 910.051111 | 1.474932 | 9884.736000 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-128-Balanced | Reference_Implementation | reference | sign | 5221778.708000 | 3641196.319444 | 1.434083 | 75094635.091333 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-128-Balanced | Reference_Implementation | reference | verify | 3401331.514333 | 2396256.064889 | 1.419436 | 49160477.231333 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-128-Balanced | Reference_Implementation | reference | end_to_end | 8624452.486000 | 6038362.435444 | 1.428277 | 124264997.058667 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-128-ShortSig | Reference_Implementation | reference | keygen | 3226.583500 | 2367.907444 | 1.362631 | 25370.041667 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-128-ShortSig | Reference_Implementation | reference | sign | 2440167.166750 | 1567624.703667 | 1.556602 | 32445334.390667 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-128-ShortSig | Reference_Implementation | reference | verify | 1021511.853750 | 647226.787111 | 1.578290 | 13238704.034000 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-128-ShortSig | Reference_Implementation | reference | end_to_end | 3464905.604000 | 2217219.398222 | 1.562726 | 45709408.466333 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-256-Balanced | Reference_Implementation | reference | keygen | 7677.972000 | 3689.865667 | 2.080827 | 76310.694333 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-256-Balanced | Reference_Implementation | reference | sign | 44834034.347333 | 22067494.268444 | 2.031678 | 879514732.169333 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-256-Balanced | Reference_Implementation | reference | verify | 29635684.597000 | 14697499.375000 | 2.016376 | 579721156.151667 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-256-Balanced | Reference_Implementation | reference | end_to_end | 74477396.916333 | 36768683.509111 | 2.025566 | 1459312199.015333 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-256-ShortSig | Reference_Implementation | reference | keygen | 21478.791667 | 11642.925889 | 1.844793 | 249908.181000 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-256-ShortSig | Reference_Implementation | reference | sign | 19055969.569333 | 9460422.972111 | 2.014283 | 377592410.458000 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-256-ShortSig | Reference_Implementation | reference | verify | 7738100.194667 | 3920994.416778 | 1.973505 | 151924961.502667 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-256-ShortSig | Reference_Implementation | reference | end_to_end | 26815548.555667 | 13393060.314778 | 2.002197 | 529767280.141667 |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-Balanced | Reference_Implementation | reference | keygen |  | 41448.007000 |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-Balanced | Reference_Implementation | reference | sign |  | 435773753.736167 |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-Balanced | Reference_Implementation | reference | verify |  | 284349223.861167 |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-Balanced | Reference_Implementation | reference | end_to_end |  | 720164425.604333 |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-Balanced | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-ShortSig | Reference_Implementation | reference | keygen |  | 122061.856333 |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-ShortSig | Reference_Implementation | reference | sign |  | 181306584.629778 |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-ShortSig | Reference_Implementation | reference | verify |  | 79544863.666778 |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-ShortSig | Reference_Implementation | reference | end_to_end |  | 260973510.152889 |  |  |  |  |  |  |  |
| sign | sign-30 | TRINE | TRINE-512-ShortSig | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_128 | Reference_Implementation | reference | keygen | 1510.950000 | 1413.513389 | 1.068932 | 8864.294433 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_128 | Reference_Implementation | reference | sign | 2123.236133 | 1933.293956 | 1.098248 | 13940.894367 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_128 | Reference_Implementation | reference | verify | 1728.752700 | 1564.326422 | 1.105110 | 11655.415267 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_128 | Reference_Implementation | reference | end_to_end | 5362.938833 | 4911.133767 | 1.091996 | 34460.604067 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_256 | Reference_Implementation | reference | keygen | 9662.556933 | 9466.185600 | 1.020745 | 62910.531867 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_256 | Reference_Implementation | reference | sign | 14497.411133 | 12941.544911 | 1.120223 | 117732.973633 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_256 | Reference_Implementation | reference | verify | 12148.636133 | 10764.476411 | 1.128586 | 102730.786200 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_256 | Reference_Implementation | reference | end_to_end | 36308.604200 | 33172.206922 | 1.094549 | 283374.291700 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_512 | Reference_Implementation | reference | keygen | 126779.741533 | 110595.587000 | 1.146336 | 837115.633800 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_512 | Reference_Implementation | reference | sign | 125612.637467 | 111762.880567 | 1.123921 | 812571.275200 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_512 | Reference_Implementation | reference | verify | 122976.944400 | 108332.461078 | 1.135181 | 796784.634000 |  |  |  |  |  |
| sign | sign-31 | TSUOV | TSUOV_512 | Reference_Implementation | reference | end_to_end | 375369.323400 | 330690.928644 | 1.135106 | 2446471.543000 |  |  |  |  |  |
| sign | sign-32 | UVW signature | UVW-128 | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-32 | UVW signature | UVW-256 | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-32 | UVW signature | UVW-512 | Reference_Implementation | reference | not_measured |  |  |  |  |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | Reference_Implementation | reference | keygen | 94332.062533 | 27279.224800 | 3.458018 | 472535.265792 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | Reference_Implementation | reference | sign | 27102.654100 | 11537.583400 | 2.349075 | 151834.654625 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | Reference_Implementation | reference | verify | 145.752800 | 30.041800 | 4.851667 | 7630.385500 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | Reference_Implementation | reference | end_to_end | 121580.469433 | 38846.850000 | 3.129738 | 632000.305917 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | Reference_Implementation | reference | keygen | 5387415.236333 | 491901.900000 | 10.952215 | 13757797.742667 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | Reference_Implementation | reference | sign | 47173.097333 | 4940.766800 | 9.547728 | 234551.083333 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | Reference_Implementation | reference | verify | 505.416333 | 483.900000 | 1.044464 | 4702.792000 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | Reference_Implementation | reference | end_to_end | 5435093.750000 | 497326.566800 | 10.928621 | 13997051.618000 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | Reference_Implementation | reference | keygen | 43072070.486000 | 2150368.166400 | 20.030091 | 102211920.729000 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | Reference_Implementation | reference | sign | 560667.389000 | 20565.858400 | 27.262047 | 3693577.807000 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | Reference_Implementation | reference | verify | 1126.139000 | 846.441800 | 1.330439 | 24042.028000 |  |  |  |  |  |
| sign | sign-33 | VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | Reference_Implementation | reference | end_to_end | 43633864.014000 | 2171780.466600 | 20.091287 | 105929540.564000 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-1024 | Reference_Implementation | reference | keygen | 3924.686133 | 3587.709600 | 1.093925 | 24049.411167 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-1024 | Reference_Implementation | reference | sign | 1880.001333 | 1185.265333 | 1.586144 | 14745.149900 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-1024 | Reference_Implementation | reference | verify | 69.776500 | 44.900000 | 1.554042 | 379.815267 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-1024 | Reference_Implementation | reference | end_to_end | 5874.463967 | 4817.874933 | 1.219306 | 39174.376333 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-2048 | Reference_Implementation | reference | keygen | 15289.747200 | 12616.895733 | 1.211847 | 97949.543033 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-2048 | Reference_Implementation | reference | sign | 4626.036133 | 3214.961267 | 1.438909 | 37938.196033 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-2048 | Reference_Implementation | reference | verify | 148.137567 | 94.865367 | 1.561556 | 795.554233 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-2048 | Reference_Implementation | reference | end_to_end | 20063.920900 | 15926.722367 | 1.259765 | 136683.293300 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-512 | Reference_Implementation | reference | keygen | 2517.754067 | 2531.726300 | 0.994481 | 17872.386133 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-512 | Reference_Implementation | reference | sign | 1004.225033 | 664.561033 | 1.511110 | 8095.265333 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-512 | Reference_Implementation | reference | verify | 31.586200 | 22.730600 | 1.389589 | 184.016733 |  |  |  |  |  |
| sign | sign-34 | YuanYang.DSA | yuanyang-512 | Reference_Implementation | reference | end_to_end | 3553.565300 | 3219.017933 | 1.103928 | 26151.668200 |  |  |  |  |  |

## kex

| category | candidate_id | algorithm | parameter | backend | api | operation | aarch64_baseline_us | aarch64_best_us | aarch64_speedup | rva23_baseline_us | rva23_best_us | rva23_speedup | x86_64_baseline_us | x86_64_best_us | x86_64_speedup |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation | reference | init_a | 0.123767 | 0.221322 | 0.559215 | 0.537433 | 0.440756 | 1.219346 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation | reference | init_b | 27.252667 | 10.935133 | 2.492212 | 140.795800 | 63.504600 | 2.217096 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation | reference | pass_1 | 58.399900 | 20.126878 | 2.901588 | 312.752867 | 138.194978 | 2.263128 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation | reference | pass_2 | 76.541900 | 30.583722 | 2.502701 | 412.693033 | 181.539833 | 2.273292 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation | reference | derive_a | 45.961100 | 21.449544 | 2.142754 | 244.911100 | 103.504167 | 2.366196 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation | reference | derive_b | 0.390200 | 0.489367 | 0.797357 | 2.300067 | 0.745822 | 3.083934 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation | reference | complete_protocol | 208.776433 | 87.283822 | 2.391926 | 1114.879233 | 498.614844 | 2.235953 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation | reference | end_to_end | 208.776433 | 87.283822 | 2.391926 | 1114.879233 | 986.545000 | 1.130085 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation | reference | init_a | 0.105633 | 0.271311 | 0.389344 | 0.473633 | 0.424533 | 1.115656 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation | reference | init_b | 83.698667 | 32.940300 | 2.540920 | 419.101500 | 179.536089 | 2.334358 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation | reference | pass_1 | 169.259767 | 63.474578 | 2.666576 | 873.344467 | 373.681567 | 2.337136 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation | reference | pass_2 | 194.940233 | 80.108378 | 2.433456 | 1046.930400 | 440.387100 | 2.377296 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation | reference | derive_a | 110.659633 | 50.344511 | 2.198048 | 594.488833 | 244.065756 | 2.435773 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation | reference | derive_b | 0.404200 | 0.553289 | 0.730540 | 2.316667 | 0.759278 | 3.051145 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation | reference | complete_protocol | 559.172233 | 231.351822 | 2.416978 | 2937.579133 | 1250.261500 | 2.349572 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation | reference | end_to_end | 559.172233 | 231.351822 | 2.416978 | 2937.579133 | 2489.115822 | 1.180170 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation | reference | init_a | 0.170733 | 0.238967 | 0.714464 | 0.486200 | 0.458300 | 1.060877 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation | reference | init_b | 266.636100 | 48.361544 | 5.513391 | 1480.579200 | 481.749033 | 3.073341 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation | reference | pass_1 | 547.307033 | 95.400478 | 5.736942 | 3054.033367 | 1003.225922 | 3.044213 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation | reference | pass_2 | 652.759733 | 140.738456 | 4.638105 | 3634.416600 | 1186.348656 | 3.063532 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation | reference | derive_a | 375.763900 | 92.210189 | 4.075080 | 2068.094367 | 665.616244 | 3.107037 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation | reference | derive_b | 1.595833 | 1.119456 | 1.425544 | 8.306967 | 2.109700 | 3.937511 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation | reference | complete_protocol | 1844.341667 | 381.628256 | 4.832823 | 10246.879167 | 3352.693944 | 3.056312 |  |  |  |
| kex | kex-01 | ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation | reference | end_to_end | 1844.341667 | 381.628256 | 4.832823 | 10246.879167 | 6692.201800 | 1.531167 |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | init_a | 69.918067 | 51.180989 | 1.366094 | 435.241600 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | init_b | 68.622133 | 50.336100 | 1.363279 | 429.259700 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | pass_1 | 39.775067 | 30.331900 | 1.311328 | 250.815333 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | pass_2 | 87.198633 | 68.038844 | 1.281601 | 536.365367 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | pass_3 | 79.922167 | 62.626389 | 1.276174 | 499.611067 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | pass_4 | 33.007033 | 24.289822 | 1.358883 | 211.445767 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | derive_a | 0.081933 | 0.095389 | 0.858939 | 0.420900 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | derive_b | 0.029167 | 0.090278 | 0.323076 | 0.244433 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | complete_protocol | 378.686167 | 291.557844 | 1.298837 | 2364.512500 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C128 | Reference_Implementation | reference | end_to_end | 378.686167 | 291.557844 | 1.298837 | 2364.512500 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | init_a | 169.072233 | 120.269967 | 1.405773 | 900.020933 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | init_b | 168.322367 | 119.616156 | 1.407188 | 894.908300 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | pass_1 | 88.022267 | 63.029678 | 1.396521 | 488.391667 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | pass_2 | 192.120733 | 142.471744 | 1.348483 | 1059.098633 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | pass_3 | 185.419467 | 134.154644 | 1.382132 | 1010.715300 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | pass_4 | 79.491633 | 54.468089 | 1.459417 | 439.889000 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | derive_a | 0.037467 | 0.073100 | 0.512540 | 0.404200 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | derive_b | 0.032000 | 0.056022 | 0.571204 | 0.225000 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | complete_protocol | 882.640300 | 639.168967 | 1.380919 | 4794.762433 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C256 | Reference_Implementation | reference | end_to_end | 882.640300 | 639.168967 | 1.380919 | 4794.762433 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | init_a | 546.366567 | 229.449933 | 2.381202 | 3051.575033 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | init_b | 542.926467 | 227.046311 | 2.391259 | 3049.992900 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | pass_1 | 279.972267 | 120.459333 | 2.324206 | 1615.580600 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | pass_2 | 618.636133 | 277.218556 | 2.231583 | 3490.945900 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | pass_3 | 600.715200 | 264.199067 | 2.273722 | 3386.990267 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | pass_4 | 266.488933 | 106.628278 | 2.499233 | 1504.835967 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | derive_a | 0.119300 | 0.083400 | 1.430456 | 0.437567 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | derive_b | 0.045867 | 0.063411 | 0.723324 | 0.254167 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | complete_protocol | 2855.413900 | 1230.176844 | 2.321141 | 16101.787533 |  |  |  |  |  |
| kex | kex-02 | AFS-KEX | AFS_KEX_C512 | Reference_Implementation | reference | end_to_end | 2855.413900 | 1230.176844 | 2.321141 | 16101.787533 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation | reference | init_a | 20.722267 | 11.828711 | 1.751862 | 128.436033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation | reference | init_b | 19.138900 | 11.694911 | 1.636515 | 124.781833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation | reference | pass_1 | 45.105567 | 27.368489 | 1.648084 | 298.294467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation | reference | pass_2 | 85.465300 | 57.737533 | 1.480238 | 554.541700 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation | reference | derive_a | 64.318033 | 47.606489 | 1.351035 | 420.764000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation | reference | derive_b | 0.047133 | 0.041244 | 1.142792 | 0.319400 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation | reference | complete_protocol | 234.906900 | 159.461133 | 1.473130 | 1527.901300 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation | reference | end_to_end | 234.906900 | 159.461133 | 1.473130 | 1527.901300 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation | reference | init_a | 34.879267 | 22.764811 | 1.532157 | 238.019567 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation | reference | init_b | 34.381800 | 22.534322 | 1.525753 | 233.186067 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation | reference | pass_1 | 83.961267 | 55.214367 | 1.520642 | 558.130633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation | reference | pass_2 | 184.351233 | 122.957322 | 1.499311 | 1190.219333 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation | reference | derive_a | 143.530600 | 101.352789 | 1.416148 | 928.691867 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation | reference | derive_b | 0.047200 | 0.055989 | 0.843023 | 0.420867 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation | reference | complete_protocol | 481.251333 | 328.341189 | 1.465705 | 3149.613900 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation | reference | end_to_end | 481.251333 | 328.341189 | 1.465705 | 3149.613900 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation | reference | init_a | 105.876300 | 47.157444 | 2.245166 | 729.333333 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation | reference | init_b | 106.936167 | 47.114844 | 2.269692 | 730.252700 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation | reference | pass_1 | 259.061067 | 113.865744 | 2.275145 | 1712.998533 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation | reference | pass_2 | 577.002667 | 244.452811 | 2.360385 | 3677.670967 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation | reference | derive_a | 543.404167 | 233.006978 | 2.332137 | 3479.694500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation | reference | derive_b | 0.065267 | 0.079178 | 0.824303 | 0.547200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation | reference | complete_protocol | 1592.447200 | 689.847678 | 2.308404 | 10331.397200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation | reference | end_to_end | 1592.447200 | 689.847678 | 2.308404 | 10331.397200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation | reference | init_a | 109.773600 | 52.651356 | 2.084915 | 798.175067 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation | reference | init_b | 108.455567 | 51.213422 | 2.117718 | 789.100033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation | reference | pass_1 | 265.999800 | 124.117144 | 2.143135 | 1860.362367 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation | reference | pass_2 | 607.057100 | 266.943544 | 2.274103 | 3974.986167 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation | reference | derive_a | 569.076500 | 254.634733 | 2.234874 | 3758.469400 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation | reference | derive_b | 0.084667 | 0.112000 | 0.755952 | 0.498600 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation | reference | complete_protocol | 1660.568167 | 753.773156 | 2.203008 | 11182.537500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation | reference | end_to_end | 1660.568167 | 753.773156 | 2.203008 | 11182.537500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation | reference | init_a | 18.880433 | 13.977356 | 1.350787 | 144.234733 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation | reference | init_b | 18.076467 | 13.906456 | 1.299861 | 141.465200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation | reference | pass_1 | 34.313967 | 23.517611 | 1.459075 | 242.445767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation | reference | pass_2 | 56.918100 | 40.447122 | 1.407222 | 377.170867 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation | reference | derive_a | 49.358267 | 39.751422 | 1.241673 | 359.312500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation | reference | derive_b | 0.036133 | 0.047644 | 0.758403 | 0.341667 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation | reference | complete_protocol | 177.688933 | 134.875867 | 1.317426 | 1265.723667 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation | reference | end_to_end | 177.688933 | 134.875867 | 1.317426 | 1265.723667 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation | reference | init_a | 34.590300 | 23.094944 | 1.497743 | 244.149933 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation | reference | init_b | 32.074933 | 22.219444 | 1.443552 | 232.547267 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation | reference | pass_1 | 52.098600 | 36.169400 | 1.440405 | 380.083267 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation | reference | pass_2 | 92.533333 | 64.668578 | 1.430886 | 667.104267 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation | reference | derive_a | 104.355433 | 72.145344 | 1.446461 | 742.270767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation | reference | derive_b | 0.044400 | 0.049478 | 0.897369 | 0.412433 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation | reference | complete_protocol | 315.798633 | 221.688922 | 1.424512 | 2267.393033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation | reference | end_to_end | 315.798633 | 221.688922 | 1.424512 | 2267.393033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation | reference | init_a | 93.544467 | 60.992122 | 1.533714 | 734.880500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation | reference | init_b | 91.943200 | 60.481533 | 1.520186 | 721.891733 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation | reference | pass_1 | 128.290233 | 86.025889 | 1.491298 | 1038.348700 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation | reference | pass_2 | 311.690367 | 157.713011 | 1.976314 | 2153.086167 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation | reference | derive_a | 332.223700 | 170.068489 | 1.953470 | 2333.619500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation | reference | derive_b | 0.069400 | 0.074533 | 0.931131 | 0.512600 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation | reference | complete_protocol | 957.873700 | 539.515278 | 1.775434 | 6983.183367 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation | reference | end_to_end | 957.873700 | 539.515278 | 1.775434 | 6983.183367 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation | reference | init_a | 19.600100 | 11.965267 | 1.638083 | 130.163733 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation | reference | init_b | 57.445833 | 39.570389 | 1.451738 | 339.808333 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation | reference | pass_1 | 18.413933 | 11.097278 | 1.659320 | 124.024967 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation | reference | pass_2 | 276.562333 | 197.260622 | 1.402015 | 1815.998467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation | reference | derive_a | 101.820833 | 78.008356 | 1.305255 | 661.500000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation | reference | derive_b | 0.036133 | 0.052289 | 0.691031 | 0.463833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation | reference | complete_protocol | 474.000100 | 341.645278 | 1.387404 | 3072.923633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation | reference | end_to_end | 474.000100 | 341.645278 | 1.387404 | 3072.923633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation | reference | init_a | 35.069467 | 22.602322 | 1.551587 | 237.987400 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation | reference | init_b | 165.531900 | 107.246744 | 1.543468 | 932.831933 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation | reference | pass_1 | 33.815300 | 21.729189 | 1.556215 | 231.238967 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation | reference | pass_2 | 466.775067 | 314.706089 | 1.483210 | 2776.902767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation | reference | derive_a | 292.979200 | 206.343989 | 1.419858 | 1773.429133 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation | reference | derive_b | 0.056867 | 0.065200 | 0.872188 | 0.493167 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation | reference | complete_protocol | 994.330633 | 676.607356 | 1.469583 | 5954.023600 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation | reference | end_to_end | 994.330633 | 676.607356 | 1.469583 | 5954.023600 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation | reference | init_a | 110.786200 | 46.777778 | 2.368351 | 733.686200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation | reference | init_b | 469.426467 | 203.847100 | 2.302836 | 2697.338867 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation | reference | pass_1 | 109.355533 | 45.957878 | 2.379473 | 727.018000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation | reference | pass_2 | 1948.299967 | 859.962067 | 2.265565 | 10998.916767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation | reference | derive_a | 869.194467 | 411.656544 | 2.111455 | 5159.833233 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation | reference | derive_b | 0.112633 | 0.090378 | 1.246247 | 0.513833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation | reference | complete_protocol | 3507.276500 | 1573.082900 | 2.229556 | 20318.218000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation | reference | end_to_end | 3507.276500 | 1573.082900 | 2.229556 | 20318.218000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation | reference | init_a | 20.702967 | 14.341256 | 1.443595 | 145.217967 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation | reference | init_b | 59.372200 | 38.855033 | 1.528044 | 336.895900 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation | reference | pass_1 | 15.786100 | 11.249078 | 1.403324 | 126.391500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation | reference | pass_2 | 305.643100 | 204.208767 | 1.496719 | 1864.674900 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation | reference | derive_a | 91.803967 | 67.625922 | 1.357526 | 583.080567 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation | reference | derive_b | 0.225033 | 0.044022 | 5.111838 | 0.350033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation | reference | complete_protocol | 493.645767 | 339.812933 | 1.452699 | 3057.458467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation | reference | end_to_end | 493.645767 | 339.812933 | 1.452699 | 3057.458467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation | reference | init_a | 35.487567 | 28.896756 | 1.228081 | 245.062400 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation | reference | init_b | 161.254167 | 117.396833 | 1.373582 | 911.020833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation | reference | pass_1 | 31.640300 | 32.147211 | 0.984232 | 230.741633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation | reference | pass_2 | 378.257000 | 308.407333 | 1.226485 | 2248.512533 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation | reference | derive_a | 251.204133 | 203.203722 | 1.236218 | 1561.686100 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation | reference | derive_b | 0.052833 | 0.088811 | 0.594896 | 0.457100 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation | reference | complete_protocol | 858.008367 | 694.337567 | 1.235722 | 5198.443200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation | reference | end_to_end | 858.008367 | 694.337567 | 1.235722 | 5198.443200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation | reference | init_a | 99.258267 | 61.909756 | 1.603273 | 735.869500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation | reference | init_b | 473.922167 | 200.287489 | 2.366210 | 2682.237467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation | reference | pass_1 | 75.673700 | 43.375978 | 1.744599 | 632.390200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation | reference | pass_2 | 1473.304100 | 703.528233 | 2.094165 | 8763.975033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation | reference | derive_a | 757.151400 | 366.563467 | 2.065540 | 4602.308333 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation | reference | derive_b | 0.151400 | 0.092122 | 1.643473 | 0.570767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation | reference | complete_protocol | 2879.587600 | 1381.014889 | 2.085124 | 17418.231900 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation | reference | end_to_end | 2879.587600 | 1381.014889 | 2.085124 | 17418.231900 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation | reference | init_a | 59.041600 | 38.782422 | 1.522380 | 342.313900 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation | reference | init_b | 19.049900 | 11.653722 | 1.634662 | 129.002767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation | reference | pass_1 | 257.232000 | 175.625911 | 1.464659 | 1676.508233 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation | reference | pass_2 | 115.145867 | 82.464856 | 1.396302 | 757.672100 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation | reference | derive_a | 33.613833 | 26.878200 | 1.250598 | 214.850133 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation | reference | derive_b | 0.041700 | 0.042522 | 0.980669 | 0.331967 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation | reference | complete_protocol | 484.233300 | 338.623589 | 1.430005 | 3121.495833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation | reference | end_to_end | 484.233300 | 338.623589 | 1.430005 | 3121.495833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation | reference | init_a | 58.229167 | 39.989311 | 1.456118 | 339.195867 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation | reference | init_b | 18.447133 | 14.081533 | 1.310023 | 142.227733 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation | reference | pass_1 | 283.422200 | 205.746756 | 1.377529 | 1900.940267 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation | reference | pass_2 | 95.219600 | 69.067533 | 1.378645 | 628.652800 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation | reference | derive_a | 29.844367 | 26.345811 | 1.132794 | 223.587367 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation | reference | derive_b | 0.038800 | 0.044478 | 0.872341 | 0.358400 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation | reference | complete_protocol | 485.301200 | 358.876400 | 1.352280 | 3235.773633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation | reference | end_to_end | 485.301200 | 358.876400 | 1.352280 | 3235.773633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation | reference | init_a | 163.725000 | 107.607344 | 1.521504 | 936.561067 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation | reference | init_b | 34.554267 | 22.489833 | 1.536439 | 237.482000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation | reference | pass_1 | 429.776267 | 286.434644 | 1.500434 | 2513.775067 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation | reference | pass_2 | 317.777733 | 215.769422 | 1.472765 | 1934.005467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation | reference | derive_a | 84.427833 | 55.511589 | 1.520905 | 519.501400 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation | reference | derive_b | 0.050067 | 0.054133 | 0.924883 | 0.372033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation | reference | complete_protocol | 1030.411100 | 691.517533 | 1.490072 | 6142.565267 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation | reference | end_to_end | 1030.411100 | 691.517533 | 1.490072 | 6142.565267 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation | reference | init_a | 163.605467 | 108.237956 | 1.511535 | 926.216667 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation | reference | init_b | 32.501300 | 23.261600 | 1.397208 | 232.830667 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation | reference | pass_1 | 399.475000 | 289.613478 | 1.379338 | 2463.244300 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation | reference | pass_2 | 246.165367 | 177.868056 | 1.383977 | 1564.144500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation | reference | derive_a | 75.762500 | 50.850878 | 1.489896 | 520.690267 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation | reference | derive_b | 0.043067 | 0.063900 | 0.673970 | 0.427833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation | reference | complete_protocol | 917.640300 | 653.420833 | 1.404363 | 5708.457000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation | reference | end_to_end | 917.640300 | 653.420833 | 1.404363 | 5708.457000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation | reference | init_a | 479.250067 | 198.832378 | 2.410322 | 2703.030567 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation | reference | init_b | 114.786100 | 47.172189 | 2.433343 | 730.980467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation | reference | pass_1 | 1679.630467 | 749.560133 | 2.240822 | 9728.301400 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation | reference | pass_2 | 981.806933 | 422.007878 | 2.326513 | 5761.065367 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation | reference | derive_a | 299.383267 | 113.014333 | 2.649073 | 1756.105600 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation | reference | derive_b | 0.080567 | 0.083789 | 0.961542 | 0.547200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation | reference | complete_protocol | 3555.058400 | 1535.743467 | 2.314878 | 20680.894500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation | reference | end_to_end | 3555.058400 | 1535.743467 | 2.314878 | 20680.894500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation | reference | init_a | 463.829167 | 198.319867 | 2.338793 | 2695.075167 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation | reference | init_b | 94.565300 | 60.055100 | 1.574642 | 726.637433 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation | reference | pass_1 | 1473.370900 | 720.645822 | 2.044515 | 9050.994467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation | reference | pass_2 | 727.454133 | 346.203222 | 2.101234 | 4617.655600 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation | reference | derive_a | 252.820933 | 112.916700 | 2.239004 | 1719.289000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation | reference | derive_b | 0.105467 | 0.078756 | 1.339157 | 0.538867 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation | reference | complete_protocol | 3012.262533 | 1443.383811 | 2.086945 | 18811.105500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation | reference | end_to_end | 3012.262533 | 1443.383811 | 2.086945 | 18811.105500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation | reference | init_a | 57.272267 | 39.410222 | 1.453234 | 339.495767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation | reference | init_b | 57.377867 | 38.641111 | 1.484892 | 338.313733 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation | reference | pass_1 | 277.345900 | 193.968089 | 1.429853 | 1811.025033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation | reference | pass_2 | 316.686067 | 225.791678 | 1.402559 | 2046.670800 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation | reference | derive_a | 91.919433 | 68.483289 | 1.342217 | 577.518000 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation | reference | derive_b | 0.050100 | 0.047678 | 1.050799 | 0.348800 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation | reference | complete_protocol | 800.748700 | 570.258778 | 1.404185 | 5114.254133 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation | reference | end_to_end | 800.748700 | 570.258778 | 1.404185 | 5114.254133 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation | reference | init_a | 61.552767 | 39.679656 | 1.551242 | 332.677867 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation | reference | init_b | 60.606967 | 38.753744 | 1.563900 | 330.983367 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation | reference | pass_1 | 317.118033 | 223.065667 | 1.421635 | 2015.398600 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation | reference | pass_2 | 333.152800 | 237.423611 | 1.403200 | 2088.519467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation | reference | derive_a | 90.652800 | 67.879589 | 1.335494 | 577.634800 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation | reference | derive_b | 0.062467 | 0.045867 | 1.361909 | 0.372233 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation | reference | complete_protocol | 863.270767 | 610.410156 | 1.414247 | 5346.426367 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation | reference | end_to_end | 863.270767 | 610.410156 | 1.414247 | 5346.426367 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation | reference | init_a | 156.581800 | 106.405111 | 1.471563 | 924.931967 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation | reference | init_b | 157.358433 | 106.268578 | 1.480762 | 921.172300 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation | reference | pass_1 | 399.755467 | 276.440767 | 1.446080 | 2393.765167 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation | reference | pass_2 | 570.540433 | 397.548178 | 1.435148 | 3475.444533 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation | reference | derive_a | 258.406867 | 180.425433 | 1.432209 | 1596.631967 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation | reference | derive_b | 0.050067 | 0.056967 | 0.878871 | 0.490200 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation | reference | complete_protocol | 1542.786133 | 1072.080533 | 1.439058 | 9313.288933 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation | reference | end_to_end | 1542.786133 | 1072.080533 | 1.439058 | 9313.288933 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation | reference | init_a | 161.731967 | 107.443078 | 1.505280 | 933.876500 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation | reference | init_b | 163.379133 | 106.327322 | 1.536568 | 930.819467 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation | reference | pass_1 | 339.461100 | 237.623611 | 1.428566 | 2038.183433 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation | reference | pass_2 | 569.988967 | 397.482911 | 1.433996 | 3415.497133 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation | reference | derive_a | 250.827733 | 179.700967 | 1.395806 | 1585.166733 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation | reference | derive_b | 0.061067 | 0.068956 | 0.885589 | 0.488800 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation | reference | complete_protocol | 1485.541633 | 1033.600878 | 1.437249 | 8905.027700 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation | reference | end_to_end | 1485.541633 | 1033.600878 | 1.437249 | 8905.027700 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation | reference | init_a | 454.023600 | 198.626889 | 2.285811 | 2711.033300 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation | reference | init_b | 464.652700 | 195.876378 | 2.372173 | 2675.152767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation | reference | pass_1 | 1440.712500 | 662.057389 | 2.176114 | 8576.945767 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation | reference | pass_2 | 1903.869333 | 891.092622 | 2.136556 | 11551.437600 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation | reference | derive_a | 775.283400 | 350.925056 | 2.209256 | 4676.440333 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation | reference | derive_b | 0.116733 | 0.083322 | 1.400991 | 0.536033 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation | reference | complete_protocol | 5038.781933 | 2304.397222 | 2.186594 | 30192.509567 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation | reference | end_to_end | 5038.781933 | 2304.397222 | 2.186594 | 30192.509567 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation | reference | init_a | 451.177733 | 200.246311 | 2.253114 | 2713.344433 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation | reference | init_b | 456.897200 | 198.773611 | 2.298581 | 2683.416633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation | reference | pass_1 | 1369.850067 | 652.517133 | 2.099332 | 8366.406967 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation | reference | pass_2 | 1807.658300 | 865.117167 | 2.089495 | 11031.713833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation | reference | derive_a | 731.975067 | 364.280989 | 2.009369 | 4634.305633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation | reference | derive_b | 0.072200 | 0.124078 | 0.581892 | 0.552833 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation | reference | complete_protocol | 4817.727867 | 2287.508778 | 2.106102 | 29430.734633 |  |  |  |  |  |
| kex | kex-03 | CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation | reference | end_to_end | 4817.727867 | 2287.508778 | 2.106102 | 29430.734633 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | init_a | 37.529167 | 31.518067 | 1.190719 | 184.884633 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | init_b | 35.837533 | 30.971744 | 1.157104 | 183.894433 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | pass_1 | 27.434733 | 9.010133 | 3.044876 | 139.922200 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | pass_2 | 213.350067 | 101.905067 | 2.093616 | 1004.575033 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | pass_3 | 236.940300 | 127.351822 | 1.860518 | 1113.556900 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | derive_a | 0.412433 | 0.440289 | 0.936733 | 2.649933 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | derive_b | 41.204033 | 30.532844 | 1.349499 | 204.263900 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | complete_protocol | 592.805400 | 335.370300 | 1.767614 | 2834.711233 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation | reference | end_to_end | 592.805400 | 335.370300 | 1.767614 | 2834.711233 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | init_a | 99.808300 | 90.249489 | 1.105915 | 506.387533 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | init_b | 98.144467 | 89.637056 | 1.094910 | 503.047067 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | pass_1 | 80.083333 | 25.892622 | 3.092902 | 416.289033 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | pass_2 | 522.439000 | 229.728222 | 2.274161 | 2370.598533 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | pass_3 | 556.947267 | 295.680511 | 1.883612 | 2501.408200 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | derive_a | 0.411167 | 0.435189 | 0.944800 | 2.622133 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | derive_b | 106.874933 | 86.702300 | 1.232665 | 538.168000 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | complete_protocol | 1464.830567 | 822.355111 | 1.781263 | 6839.494500 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation | reference | end_to_end | 1464.830567 | 822.355111 | 1.781263 | 6839.494500 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | init_a | 98.549967 | 90.816178 | 1.085159 | 482.227833 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | init_b | 97.898467 | 90.170389 | 1.085705 | 473.970800 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | pass_1 | 263.365200 | 45.089344 | 5.840963 | 1466.055600 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | pass_2 | 653.998600 | 231.756967 | 2.821916 | 3298.462600 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | pass_3 | 526.691567 | 287.171300 | 1.834068 | 2451.688833 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | derive_a | 1.554100 | 0.964778 | 1.610837 | 6.936133 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | derive_b | 106.733400 | 87.877289 | 1.214573 | 513.123600 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | complete_protocol | 1748.919567 | 837.988911 | 2.087044 | 8693.434700 |  |  |  |  |  |
| kex | kex-04 | DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation | reference | end_to_end | 1748.919567 | 837.988911 | 2.087044 | 8693.434700 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | init_a | 1175.484700 | 818.394444 | 1.436330 | 7076.766700 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | init_b | 1077.247200 | 760.135144 | 1.417179 | 6562.643033 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | pass_1 | 75.941700 | 51.042544 | 1.487812 | 409.401467 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | pass_2 | 84.558300 | 58.685622 | 1.440869 | 464.323467 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | pass_3 | 551.168000 | 404.297700 | 1.363273 | 3649.294533 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | pass_4 | 707.470867 | 523.915344 | 1.350353 | 4745.741600 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | derive_a | 156.522233 | 125.908256 | 1.243145 | 1134.341667 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | derive_b | 1.845833 | 1.604678 | 1.150283 | 6.623533 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | complete_protocol | 3830.397267 | 2750.656444 | 1.392539 | 24050.477767 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-128 | Reference_Implementation | reference | end_to_end | 3830.397267 | 2750.656444 | 1.392539 | 24050.477767 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | init_a | 1144.322200 | 797.793933 | 1.434358 | 6912.794500 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | init_b | 1578.174967 | 1105.782433 | 1.427202 | 9546.702733 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | pass_1 | 105.529100 | 68.394433 | 1.542949 | 590.465300 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | pass_2 | 119.851367 | 81.985211 | 1.461866 | 668.427733 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | pass_3 | 870.248667 | 629.279178 | 1.382929 | 5637.176367 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | pass_4 | 1061.716667 | 790.685611 | 1.342780 | 7056.625067 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | derive_a | 213.259733 | 174.056967 | 1.225230 | 1535.495833 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | derive_b | 2.833300 | 2.661622 | 1.064501 | 10.459600 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | complete_protocol | 5096.097100 | 3658.165667 | 1.393074 | 31959.295867 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-256 | Reference_Implementation | reference | end_to_end | 5096.097100 | 3658.165667 | 1.393074 | 31959.295867 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | init_a | 3088.765267 | 2126.706967 | 1.452370 | 18990.758333 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | init_b | 2870.954000 | 1997.353722 | 1.437379 | 17689.283433 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | pass_1 | 330.168067 | 139.639833 | 2.364426 | 1879.031900 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | pass_2 | 407.319467 | 186.893467 | 2.179421 | 2251.919400 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | pass_3 | 1738.257067 | 1243.785233 | 1.397554 | 11581.622167 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | pass_4 | 2059.709733 | 1523.671300 | 1.351807 | 14335.816700 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | derive_a | 394.537400 | 319.839367 | 1.233549 | 3087.415433 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | derive_b | 5.722233 | 5.545422 | 1.031884 | 11.777800 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | complete_protocol | 10895.586167 | 7552.577789 | 1.442631 | 69828.932000 |  |  |  |  |  |
| kex | kex-05 | Loom | LoomKEX-512 | Reference_Implementation | reference | end_to_end | 10895.586167 | 7552.577789 | 1.442631 | 69828.932000 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation | reference | init_a | 326.904267 | 19.794400 | 16.514987 | 1062.373433 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation | reference | init_b | 315.973633 | 18.745700 | 16.855793 | 1059.583500 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation | reference | pass_1 | 633.433300 | 40.686167 | 15.568763 | 2103.630500 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation | reference | derive_a | 0.995900 | 1.005533 | 0.990420 | 3.912400 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation | reference | derive_b | 318.230433 | 20.094367 | 15.836798 | 1066.552800 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation | reference | complete_protocol | 1595.661000 | 102.920733 | 15.503786 | 5296.898600 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation | reference | end_to_end | 1595.661000 | 102.920733 | 15.503786 | 5296.898600 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation | reference | init_a | 319.168133 | 20.758400 | 15.375373 | 1327.929133 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation | reference | init_b | 319.077733 | 20.719467 | 15.399901 | 1319.348567 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation | reference | pass_1 | 645.213933 | 40.993100 | 15.739574 | 2654.947167 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation | reference | derive_a | 0.971033 | 1.049933 | 0.924853 | 3.830633 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation | reference | derive_b | 323.711100 | 20.473633 | 15.811122 | 1322.976400 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation | reference | complete_protocol | 1608.230600 | 106.552767 | 15.093279 | 6629.827700 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation | reference | end_to_end | 1608.230600 | 106.552767 | 15.093279 | 6629.827700 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation | reference | init_a | 318.509667 | 23.122200 | 13.775059 | 1267.581833 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation | reference | init_b | 319.591633 | 22.883233 | 13.966192 | 1263.204333 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation | reference | pass_1 | 642.877867 | 43.598600 | 14.745379 | 2510.552700 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation | reference | derive_a | 0.966667 | 1.001400 | 0.965315 | 3.816733 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation | reference | derive_b | 322.309733 | 20.173633 | 15.976782 | 1230.291733 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation | reference | complete_protocol | 1604.330433 | 113.195733 | 14.173065 | 6276.220867 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation | reference | end_to_end | 1604.330433 | 113.195733 | 14.173065 | 6276.220867 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation | reference | init_a | 638.658333 | 56.320900 | 11.339633 | 2437.432000 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation | reference | init_b | 651.362467 | 55.287400 | 11.781391 | 2451.976300 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation | reference | pass_1 | 1311.950000 | 117.022200 | 11.211121 | 4922.826333 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation | reference | derive_a | 1.759833 | 1.912367 | 0.920238 | 7.141567 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation | reference | derive_b | 649.366667 | 58.929200 | 11.019438 | 2467.888933 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation | reference | complete_protocol | 3253.190300 | 292.388833 | 11.126247 | 12288.063767 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation | reference | end_to_end | 3253.190300 | 292.388833 | 11.126247 | 12288.063767 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation | reference | init_a | 637.576367 | 65.627767 | 9.715040 | 2911.126433 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation | reference | init_b | 650.483367 | 60.627733 | 10.729139 | 2905.172200 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation | reference | pass_1 | 1311.551300 | 123.737467 | 10.599468 | 5751.879267 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation | reference | derive_a | 1.770867 | 1.877833 | 0.943037 | 7.526333 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation | reference | derive_b | 658.068000 | 59.920867 | 10.982284 | 2851.026400 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation | reference | complete_protocol | 3259.537467 | 314.727700 | 10.356691 | 14427.518133 |  |  |  |  |  |
| kex | kex-06 | MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation | reference | end_to_end | 3259.537467 | 314.727700 | 10.356691 | 14427.518133 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation | reference | init_a | 18.644533 | 11.572233 | 1.611144 | 158.402833 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation | reference | init_b | 17.981867 | 11.125033 | 1.616343 | 154.830567 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation | reference | pass_1 | 29.130567 | 18.047211 | 1.614131 | 241.726300 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation | reference | pass_2 | 83.490233 | 71.719389 | 1.164124 | 530.549933 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation | reference | derive_a | 62.420800 | 59.865756 | 1.042680 | 394.862500 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation | reference | derive_b | 0.030533 | 0.026422 | 1.155603 | 0.291767 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation | reference | complete_protocol | 211.808500 | 176.379211 | 1.200870 | 1481.516633 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation | reference | end_to_end | 211.808500 | 176.379211 | 1.200870 | 1481.516633 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation | reference | init_a | 13.747267 | 8.833744 | 1.556222 | 119.659633 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation | reference | init_b | 13.027733 | 8.414344 | 1.548277 | 117.948667 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation | reference | pass_1 | 24.323567 | 15.696278 | 1.549639 | 196.348600 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation | reference | pass_2 | 80.229133 | 68.577267 | 1.169909 | 496.613833 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation | reference | derive_a | 61.249900 | 56.638400 | 1.081420 | 380.154200 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation | reference | derive_b | 0.027867 | 0.035622 | 0.782288 | 0.275000 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation | reference | complete_protocol | 192.713833 | 162.090722 | 1.188926 | 1311.800067 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation | reference | end_to_end | 192.713833 | 162.090722 | 1.188926 | 1311.800067 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation | reference | init_a | 14.027733 | 7.880578 | 1.780039 | 120.137467 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation | reference | init_b | 13.169367 | 7.565767 | 1.740652 | 116.469500 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation | reference | pass_1 | 22.648567 | 12.300944 | 1.841206 | 187.286167 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation | reference | pass_2 | 74.482000 | 56.873167 | 1.309616 | 470.620900 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation | reference | derive_a | 57.391500 | 47.679233 | 1.203700 | 362.837467 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation | reference | derive_b | 0.047267 | 0.029622 | 1.595661 | 0.273633 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation | reference | complete_protocol | 181.875067 | 135.247244 | 1.344760 | 1258.386133 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation | reference | end_to_end | 181.875067 | 135.247244 | 1.344760 | 1258.386133 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation | reference | init_a | 44.112467 | 32.028189 | 1.377301 | 392.758433 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation | reference | init_b | 41.505567 | 31.554167 | 1.315375 | 388.984733 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation | reference | pass_1 | 72.520900 | 49.020856 | 1.479389 | 603.159800 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation | reference | pass_2 | 268.709667 | 149.590689 | 1.796299 | 1660.412567 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation | reference | derive_a | 214.026333 | 119.519878 | 1.790717 | 1319.489067 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation | reference | derive_b | 0.119533 | 0.035233 | 3.392653 | 0.282000 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation | reference | complete_protocol | 641.111167 | 385.636133 | 1.662477 | 4365.979100 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation | reference | end_to_end | 641.111167 | 385.636133 | 1.662477 | 4365.979100 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation | reference | init_a | 44.197233 | 21.838833 | 2.023791 | 349.755667 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation | reference | init_b | 40.209667 | 20.846767 | 1.928820 | 345.311100 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation | reference | pass_1 | 64.445900 | 36.588422 | 1.761374 | 522.045900 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation | reference | pass_2 | 234.197300 | 138.990711 | 1.684985 | 1467.316567 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation | reference | derive_a | 195.692933 | 112.797178 | 1.734910 | 1216.205533 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation | reference | derive_b | 0.037500 | 0.033744 | 1.111309 | 0.327833 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation | reference | complete_protocol | 578.876433 | 335.861989 | 1.723554 | 3901.791567 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation | reference | end_to_end | 578.876433 | 335.861989 | 1.723554 | 3901.791567 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation | reference | init_a | 40.397133 | 21.495867 | 1.879298 | 352.006733 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation | reference | init_b | 39.481967 | 20.690333 | 1.908233 | 346.216700 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation | reference | pass_1 | 58.043167 | 30.435189 | 1.907107 | 500.179233 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation | reference | pass_2 | 214.458367 | 117.280578 | 1.828592 | 1370.072200 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation | reference | derive_a | 178.513833 | 97.826356 | 1.824803 | 1139.158233 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation | reference | derive_b | 0.032033 | 0.037478 | 0.854724 | 0.301367 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation | reference | complete_protocol | 531.020967 | 291.252300 | 1.823234 | 3708.756900 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation | reference | end_to_end | 531.020967 | 291.252300 | 1.823234 | 3708.756900 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation | reference | init_a | 10.644500 | 6.677344 | 1.594122 | 79.765233 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation | reference | init_b | 10.047267 | 6.453733 | 1.556815 | 77.280633 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation | reference | pass_1 | 17.683333 | 10.688889 | 1.654366 | 127.818033 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation | reference | pass_2 | 47.091533 | 36.680478 | 1.283831 | 286.715267 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation | reference | derive_a | 32.523500 | 29.066200 | 1.118946 | 200.173633 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation | reference | derive_b | 0.031967 | 0.035611 | 0.897663 | 0.265333 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation | reference | complete_protocol | 118.122300 | 92.738822 | 1.273709 | 772.763867 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation | reference | end_to_end | 118.122300 | 92.738822 | 1.273709 | 772.763867 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769 | Reference_Implementation | reference | init_a | 8.255633 | 5.715289 | 1.444482 | 57.606833 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769 | Reference_Implementation | reference | init_b | 7.820700 | 5.606033 | 1.395051 | 55.420767 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769 | Reference_Implementation | reference | pass_1 | 13.333333 | 9.355578 | 1.425175 | 96.333267 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769 | Reference_Implementation | reference | pass_2 | 39.076367 | 33.835178 | 1.154904 | 256.986233 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769 | Reference_Implementation | reference | derive_a | 29.306900 | 27.336667 | 1.072073 | 190.315200 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769 | Reference_Implementation | reference | derive_b | 0.025033 | 0.032389 | 0.772896 | 0.274900 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769 | Reference_Implementation | reference | complete_protocol | 97.931967 | 85.465789 | 1.145862 | 657.719467 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769 | Reference_Implementation | reference | end_to_end | 97.931967 | 85.465789 | 1.145862 | 657.719467 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation | reference | init_a | 8.372333 | 5.774022 | 1.450000 | 57.929200 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation | reference | init_b | 7.944433 | 5.531056 | 1.436332 | 55.708300 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation | reference | pass_1 | 12.587567 | 8.061544 | 1.561434 | 91.347200 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation | reference | pass_2 | 36.731833 | 29.250889 | 1.255751 | 238.276367 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation | reference | derive_a | 27.961100 | 23.576444 | 1.185976 | 179.555633 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation | reference | derive_b | 0.026333 | 0.029533 | 0.891658 | 0.298600 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation | reference | complete_protocol | 93.737400 | 75.357422 | 1.243904 | 623.879133 |  |  |  |  |  |
| kex | kex-07 | NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation | reference | end_to_end | 93.737400 | 75.357422 | 1.243904 | 623.879133 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | init_a | 2378914.305333 |  |  | 16414099.147000 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | init_b | 2365705.097000 |  |  | 16410677.674333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | pass_1 | 0.305333 |  |  | 2.139000 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | pass_2 | 0.055667 |  |  | 0.333333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | pass_3 | 0.000000 |  |  | 0.208333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | derive_a | 1967897.791667 |  |  | 13648959.312333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | derive_b | 2016612.041667 |  |  | 13658115.381333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | complete_protocol | 8729129.791667 |  |  | 60131856.556333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv128 | Reference_Implementation | reference | end_to_end | 8729129.791667 |  |  | 60131856.556333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | init_a | 37622936.166667 |  |  | 273503527.797333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | init_b | 37606668.028000 |  |  | 273489247.505333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | pass_1 | 0.347000 |  |  | 2.041667 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | pass_2 | 0.083333 |  |  | 0.305667 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | pass_3 | 0.028000 |  |  | 0.319333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | derive_a | 34355007.208333 |  |  | 248646321.604667 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | derive_b | 33977327.528000 |  |  | 248643266.313333 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | complete_protocol | 143561939.500333 |  |  | 1044282368.345000 |  |  |  |  |  |
| kex | kex-08 | NIIKE | NIIKE-lv256 | Reference_Implementation | reference | end_to_end | 143561939.500333 |  |  | 1044282368.345000 |  |  |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-128 | Reference_Implementation | reference | init_a | 473.766733 | 36.465333 | 12.992250 | 2305.281933 | 409.644456 | 5.627519 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-128 | Reference_Implementation | reference | init_b | 490.245767 | 36.141667 | 13.564559 | 2277.984633 | 406.810211 | 5.599625 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-128 | Reference_Implementation | reference | pass_1 | 1472.080533 | 101.463967 | 14.508407 | 6832.087600 | 1234.325967 | 5.535076 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-128 | Reference_Implementation | reference | pass_2 | 3417.491600 | 253.022367 | 13.506678 | 16760.463900 | 3701.337478 | 4.528218 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-128 | Reference_Implementation | reference | derive_a | 2097.284767 | 322.608533 | 6.501021 | 11461.286100 | 3995.511989 | 2.868540 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-128 | Reference_Implementation | reference | derive_b | 150.248600 | 156.248700 | 0.961599 | 822.972100 | 828.987078 | 0.992744 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-128 | Reference_Implementation | reference | complete_protocol | 8101.233267 | 909.219467 | 8.910097 | 40461.150067 | 10591.399056 | 3.820189 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-128 | Reference_Implementation | reference | end_to_end | 8101.233267 | 909.219467 | 8.910097 | 40461.150067 | 21168.016233 | 1.911429 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-256 | Reference_Implementation | reference | init_a | 2385.188967 | 247.537667 | 9.635661 | 13002.082033 | 1913.882422 | 6.793564 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-256 | Reference_Implementation | reference | init_b | 2430.879167 | 243.491800 | 9.983413 | 12992.527733 | 1895.903711 | 6.852947 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-256 | Reference_Implementation | reference | pass_1 | 7217.383233 | 740.366733 | 9.748389 | 39014.755600 | 5733.820767 | 6.804321 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-256 | Reference_Implementation | reference | pass_2 | 16686.638867 | 1781.425100 | 9.367017 | 92251.976433 | 14595.719356 | 6.320482 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-256 | Reference_Implementation | reference | derive_a | 9968.549967 | 1470.427900 | 6.779353 | 56809.352900 | 12424.101933 | 4.572512 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-256 | Reference_Implementation | reference | derive_b | 455.150033 | 480.727667 | 0.946794 | 2561.112400 | 2594.046700 | 0.987304 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-256 | Reference_Implementation | reference | complete_protocol | 39143.898733 | 4970.155533 | 7.875789 | 216632.844433 | 39174.236189 | 5.529983 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-256 | Reference_Implementation | reference | end_to_end | 39143.898733 | 4970.155533 | 7.875789 | 216632.844433 | 78331.711078 | 2.765583 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-384 | Reference_Implementation | reference | init_a | 5692.161200 | 438.973533 | 12.966980 | 31513.071393 | 5233.279622 | 6.021668 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-384 | Reference_Implementation | reference | init_b | 5760.901300 | 441.536000 | 13.047410 | 31427.623536 | 5172.140700 | 6.076328 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-384 | Reference_Implementation | reference | pass_1 | 17221.668133 | 1344.666633 | 12.807389 | 94629.290286 | 15783.618956 | 5.995411 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-384 | Reference_Implementation | reference | pass_2 | 42110.918100 | 3220.111133 | 13.077474 | 224486.122214 | 40478.025011 | 5.545876 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-384 | Reference_Implementation | reference | derive_a | 25899.252833 | 2788.220867 | 9.288810 | 142748.678643 | 37796.178200 | 3.776802 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-384 | Reference_Implementation | reference | derive_b | 1737.468067 | 894.579267 | 1.942218 | 9996.032750 | 10112.804511 | 0.988453 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-384 | Reference_Implementation | reference | complete_protocol | 98422.481967 | 9135.165300 | 10.774023 | 534802.100000 | 114594.283378 | 4.666918 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-384 | Reference_Implementation | reference | end_to_end | 98422.481967 | 9135.165300 | 10.774023 | 534802.100000 | 229170.330378 | 2.333645 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-512 | Reference_Implementation | reference | init_a | 12176.050067 | 1084.347300 | 11.228921 | 85278.341000 | 11606.699600 | 7.347338 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-512 | Reference_Implementation | reference | init_b | 12146.706900 | 1086.859733 | 11.175966 | 81258.428000 | 11483.222767 | 7.076274 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-512 | Reference_Implementation | reference | pass_1 | 36247.622333 | 3306.913733 | 10.961164 | 251656.326273 | 34513.803700 | 7.291469 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-512 | Reference_Implementation | reference | pass_2 | 84421.597200 | 8027.725000 | 10.516254 | 593645.129182 | 83945.932889 | 7.071756 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-512 | Reference_Implementation | reference | derive_a | 50833.695767 | 6211.087333 | 8.184347 | 359777.386273 | 69596.600956 | 5.169468 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-512 | Reference_Implementation | reference | derive_b | 2792.740267 | 1496.482000 | 1.866204 | 16396.450636 | 16124.885611 | 1.016841 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-512 | Reference_Implementation | reference | complete_protocol | 198618.537533 | 21221.232033 | 9.359425 | 1388013.648455 | 227288.919078 | 6.106825 |  |  |  |
| kex | kex-09 | TriQ-KEX | TriQ-KEX-512 | Reference_Implementation | reference | end_to_end | 198618.537533 | 21221.232033 | 9.359425 | 1388013.648455 | 454560.064600 | 3.053532 |  |  |  |

## hash

| category | candidate_id | algorithm | parameter | backend | api | operation | aarch64_baseline_us | aarch64_best_us | aarch64_speedup | rva23_baseline_us | rva23_best_us | rva23_speedup | x86_64_baseline_us | x86_64_best_us | x86_64_speedup |
| --- | --- | --- | --- | --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| hash | hash-01 | AFS-TrEDM | AFS-TrEDM-1024 | Reference_Implementation | reference | hash | 7.172200 | 2.098533 | 3.417721 | 124.685967 |  |  |  |  |  |
| hash | hash-01 | AFS-TrEDM | AFS-TrEDM-1024 | Reference_Implementation | reference | end_to_end | 7.172200 | 2.098533 | 3.417721 | 124.685967 |  |  |  |  |  |
| hash | hash-01 | AFS-TrEDM | AFS-TrEDM-512 | Reference_Implementation | reference | hash | 2.102767 | 0.969444 | 2.169044 | 31.447333 |  |  |  |  |  |
| hash | hash-01 | AFS-TrEDM | AFS-TrEDM-512 | Reference_Implementation | reference | end_to_end | 2.102767 | 0.969444 | 2.169044 | 31.447333 |  |  |  |  |  |
| hash | hash-01 | AFS-TrEDM | AFS-TrEDM-768 | Reference_Implementation | reference | hash | 3.101433 | 1.026400 | 3.021661 | 51.736167 |  |  |  |  |  |
| hash | hash-01 | AFS-TrEDM | AFS-TrEDM-768 | Reference_Implementation | reference | end_to_end | 3.101433 | 1.026400 | 3.021661 | 51.736167 |  |  |  |  |  |
| hash | hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | Reference_Implementation | reference | hash | 19.790233 | 6.034189 | 3.279684 | 65.218067 |  |  |  |  |  |
| hash | hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | Reference_Implementation | reference | end_to_end | 19.790233 | 6.034189 | 3.279684 | 65.218067 |  |  |  |  |  |
| hash | hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | Reference_Implementation | reference | hash | 10.575033 | 3.049522 | 3.467768 | 37.574967 |  |  |  |  |  |
| hash | hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | Reference_Implementation | reference | end_to_end | 10.575033 | 3.049522 | 3.467768 | 37.574967 |  |  |  |  |  |
| hash | hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | Reference_Implementation | reference | hash | 13.980567 | 4.296711 | 3.253783 | 49.898567 |  |  |  |  |  |
| hash | hash-02 | AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | Reference_Implementation | reference | end_to_end | 13.980567 | 4.296711 | 3.253783 | 49.898567 |  |  |  |  |  |
| hash | hash-03 | C Hash | CHash_1024 | Reference_Implementation | reference | hash | 38.052833 | 1.186964 | 32.058962 | 208.198600 | 38.071300 | 5.468650 |  |  |  |
| hash | hash-03 | C Hash | CHash_1024 | Reference_Implementation | reference | end_to_end | 38.052833 | 1.186964 | 32.058962 | 208.198600 | 38.071300 | 5.468650 |  |  |  |
| hash | hash-03 | C Hash | CHash_512 | Reference_Implementation | reference | hash | 38.356833 | 1.204510 | 31.844346 | 208.873533 | 38.080178 | 5.485099 |  |  |  |
| hash | hash-03 | C Hash | CHash_512 | Reference_Implementation | reference | end_to_end | 38.356833 | 1.204510 | 31.844346 | 208.873533 | 38.080178 | 5.485099 |  |  |  |
| hash | hash-04 | CHAMP | CHAMP-1024 | Reference_Implementation | reference | hash | 57.512600 | 8.823400 | 6.518190 | 318.618033 | 87.686544 | 3.633602 |  |  |  |
| hash | hash-04 | CHAMP | CHAMP-1024 | Reference_Implementation | reference | end_to_end | 57.512600 | 8.823400 | 6.518190 | 318.618033 | 87.686544 | 3.633602 |  |  |  |
| hash | hash-04 | CHAMP | CHAMP-512 | Reference_Implementation | reference | hash | 10.620767 | 2.134368 | 4.976071 | 65.131933 | 21.616222 | 3.013104 |  |  |  |
| hash | hash-04 | CHAMP | CHAMP-512 | Reference_Implementation | reference | end_to_end | 10.620767 | 2.134368 | 4.976071 | 65.131933 | 21.616222 | 3.013104 |  |  |  |
| hash | hash-05 | Cryptographic Hash Algorithm uHash | uHash-1024 | Reference_Implementation | reference | hash | 41.441667 | 6.157400 | 6.730384 | 243.620900 | 48.275444 | 5.046477 |  |  |  |
| hash | hash-05 | Cryptographic Hash Algorithm uHash | uHash-1024 | Reference_Implementation | reference | end_to_end | 41.441667 | 6.157400 | 6.730384 | 243.620900 | 48.275444 | 5.046477 |  |  |  |
| hash | hash-05 | Cryptographic Hash Algorithm uHash | uHash-512 | Reference_Implementation | reference | hash | 10.937567 | 1.806000 | 6.056238 | 60.165367 | 12.858856 | 4.678905 |  |  |  |
| hash | hash-05 | Cryptographic Hash Algorithm uHash | uHash-512 | Reference_Implementation | reference | end_to_end | 10.937567 | 1.806000 | 6.056238 | 60.165367 | 12.858856 | 4.678905 |  |  |  |
| hash | hash-05 | Cryptographic Hash Algorithm uHash | uHash-768 | Reference_Implementation | reference | hash | 16.558200 | 2.467100 | 6.711605 | 89.747167 | 19.759244 | 4.542034 |  |  |  |
| hash | hash-05 | Cryptographic Hash Algorithm uHash | uHash-768 | Reference_Implementation | reference | end_to_end | 16.558200 | 2.467100 | 6.711605 | 89.747167 | 19.759244 | 4.542034 |  |  |  |
| hash | hash-06 | Cuishen | Cuishen-1024 | Reference_Implementation | reference | hash | 0.631900 | 0.191677 | 3.296692 | 3.425100 |  |  |  |  |  |
| hash | hash-06 | Cuishen | Cuishen-1024 | Reference_Implementation | reference | end_to_end | 0.631900 | 0.191677 | 3.296692 | 3.425100 |  |  |  |  |  |
| hash | hash-06 | Cuishen | Cuishen-512 | Reference_Implementation | reference | hash | 0.565200 | 0.157796 | 3.581840 | 2.544400 |  |  |  |  |  |
| hash | hash-06 | Cuishen | Cuishen-512 | Reference_Implementation | reference | end_to_end | 0.565200 | 0.157796 | 3.581840 | 2.544400 |  |  |  |  |  |
| hash | hash-06 | Cuishen | Cuishen-768 | Reference_Implementation | reference | hash | 0.706900 | 0.180662 | 3.912832 | 3.287467 |  |  |  |  |  |
| hash | hash-06 | Cuishen | Cuishen-768 | Reference_Implementation | reference | end_to_end | 0.706900 | 0.180662 | 3.912832 | 3.287467 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-1024 | Reference_Implementation | reference | hash | 0.637467 | 0.141149 | 4.516268 | 3.799967 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-1024 | Reference_Implementation | reference | end_to_end | 0.637467 | 0.141149 | 4.516268 | 3.799967 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-512 | Reference_Implementation | reference | hash | 0.429167 | 0.134438 | 3.192302 | 3.459667 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-512 | Reference_Implementation | reference | end_to_end | 0.429167 | 0.134438 | 3.192302 | 3.459667 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-768 | Reference_Implementation | reference | hash | 0.341667 | 0.147868 | 2.310619 | 3.930533 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-768 | Reference_Implementation | reference | end_to_end | 0.341667 | 0.147868 | 2.310619 | 3.930533 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-XOF-256 | Reference_Implementation | reference | hash | 2.423633 | 0.149615 | 16.199133 | 11.419400 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-XOF-256 | Reference_Implementation | reference | end_to_end | 2.423633 | 0.149615 | 16.199133 | 11.419400 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-XOF-384 | Reference_Implementation | reference | hash | 2.194533 | 0.150841 | 14.548653 | 10.494433 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-XOF-384 | Reference_Implementation | reference | end_to_end | 2.194533 | 0.150841 | 14.548653 | 10.494433 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-XOF-512 | Reference_Implementation | reference | hash | 1.961233 | 0.138620 | 14.148271 | 9.647200 |  |  |  |  |  |
| hash | hash-07 | Dragon Hash Family | Dragon-XOF-512 | Reference_Implementation | reference | end_to_end | 1.961233 | 0.138620 | 14.148271 | 9.647200 |  |  |  |  |  |
| hash | hash-08 | Duet | Duet-1024 | Reference_Implementation | reference | hash | 3.895767 | 0.889189 | 4.381258 | 42.255533 |  |  |  |  |  |
| hash | hash-08 | Duet | Duet-1024 | Reference_Implementation | reference | end_to_end | 3.895767 | 0.889189 | 4.381258 | 42.255533 |  |  |  |  |  |
| hash | hash-08 | Duet | Duet-512 | Reference_Implementation | reference | hash | 1.452867 | 0.686583 | 2.116083 | 19.194433 |  |  |  |  |  |
| hash | hash-08 | Duet | Duet-512 | Reference_Implementation | reference | end_to_end | 1.452867 | 0.686583 | 2.116083 | 19.194433 |  |  |  |  |  |
| hash | hash-08 | Duet | Duet-768 | Reference_Implementation | reference | hash | 3.916633 | 0.902065 | 4.341853 | 41.926333 |  |  |  |  |  |
| hash | hash-08 | Duet | Duet-768 | Reference_Implementation | reference | end_to_end | 3.916633 | 0.902065 | 4.341853 | 41.926333 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-1024 | Reference_Implementation | reference | hash | 0.398600 | 0.140082 | 2.845476 | 3.784733 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-1024 | Reference_Implementation | reference | end_to_end | 0.398600 | 0.140082 | 2.845476 | 3.784733 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-256 | Reference_Implementation | reference | hash | 0.370800 | 0.139574 | 2.656655 | 3.691700 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-256 | Reference_Implementation | reference | end_to_end | 0.370800 | 0.139574 | 2.656655 | 3.691700 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-384 | Reference_Implementation | reference | hash | 0.490300 | 0.138884 | 3.530284 | 3.797233 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-384 | Reference_Implementation | reference | end_to_end | 0.490300 | 0.138884 | 3.530284 | 3.797233 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-512 | Reference_Implementation | reference | hash | 0.430500 | 0.139900 | 3.077198 | 3.759667 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-512 | Reference_Implementation | reference | end_to_end | 0.430500 | 0.139900 | 3.077198 | 3.759667 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-768 | Reference_Implementation | reference | hash | 0.369467 | 0.143583 | 2.573192 | 3.769500 |  |  |  |  |  |
| hash | hash-09 | Eijen Hash Function | Eijen-768 | Reference_Implementation | reference | end_to_end | 0.369467 | 0.143583 | 2.573192 | 3.769500 |  |  |  |  |  |
| hash | hash-10 | FEILIAN | FEILIAN1024 | Reference_Implementation | reference | hash | 0.456867 | 0.438889 | 1.040962 | 7.815300 |  |  |  |  |  |
| hash | hash-10 | FEILIAN | FEILIAN1024 | Reference_Implementation | reference | end_to_end | 0.456867 | 0.438889 | 1.040962 | 7.815300 |  |  |  |  |  |
| hash | hash-10 | FEILIAN | FEILIAN512 | Reference_Implementation | reference | hash | 0.429133 | 0.182145 | 2.355998 | 8.876467 |  |  |  |  |  |
| hash | hash-10 | FEILIAN | FEILIAN512 | Reference_Implementation | reference | end_to_end | 0.429133 | 0.182145 | 2.355998 | 8.876467 |  |  |  |  |  |
| hash | hash-10 | FEILIAN | FEILIAN768 | Reference_Implementation | reference | hash | 0.424933 | 0.189715 | 2.239851 | 7.786133 |  |  |  |  |  |
| hash | hash-10 | FEILIAN | FEILIAN768 | Reference_Implementation | reference | end_to_end | 0.424933 | 0.189715 | 2.239851 | 7.786133 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_1024 | Reference_Implementation | reference | hash | 2.870833 | 1.004633 | 2.857594 | 122.784700 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_1024 | Reference_Implementation | reference | end_to_end | 2.870833 | 1.004633 | 2.857594 | 122.784700 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_1024_DM4x4 | Reference_Implementation | reference | hash | 2.891667 | 1.068089 | 2.707327 | 121.679100 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_1024_DM4x4 | Reference_Implementation | reference | end_to_end | 2.891667 | 1.068089 | 2.707327 | 121.679100 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap1024 | Reference_Implementation | reference | hash | 2.440367 | 0.907367 | 2.689503 | 15.598533 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap1024 | Reference_Implementation | reference | end_to_end | 2.440367 | 0.907367 | 2.689503 | 15.598533 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap512 | Reference_Implementation | reference | hash | 2.372233 | 0.901367 | 2.631817 | 19.469400 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap512 | Reference_Implementation | reference | end_to_end | 2.372233 | 0.901367 | 2.631817 | 19.469400 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap640 | Reference_Implementation | reference | hash | 2.462533 | 1.072222 | 2.296664 | 19.273533 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap640 | Reference_Implementation | reference | end_to_end | 2.462533 | 1.072222 | 2.296664 | 19.273533 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap768 | Reference_Implementation | reference | hash | 2.608367 | 0.910211 | 2.865673 | 19.356967 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap768 | Reference_Implementation | reference | end_to_end | 2.608367 | 0.910211 | 2.865673 | 19.356967 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap896 | Reference_Implementation | reference | hash | 2.576400 | 0.933844 | 2.758919 | 19.254167 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_512_Cap896 | Reference_Implementation | reference | end_to_end | 2.576400 | 0.933844 | 2.758919 | 19.254167 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_768 | Reference_Implementation | reference | hash | 2.541600 | 0.964811 | 2.634298 | 16.636033 |  |  |  |  |  |
| hash | hash-11 | Garnet | Garnet_768 | Reference_Implementation | reference | end_to_end | 2.541600 | 0.964811 | 2.634298 | 16.636033 |  |  |  |  |  |
| hash | hash-12 | Iphe | Iphe-1024 | Reference_Implementation | reference | hash | 3.289000 | 0.274772 | 11.969924 | 13.301300 |  |  |  |  |  |
| hash | hash-12 | Iphe | Iphe-1024 | Reference_Implementation | reference | end_to_end | 3.289000 | 0.274772 | 11.969924 | 13.301300 |  |  |  |  |  |
| hash | hash-12 | Iphe | Iphe-512 | Reference_Implementation | reference | hash | 3.501567 | 0.269649 | 12.985647 | 14.034533 |  |  |  |  |  |
| hash | hash-12 | Iphe | Iphe-512 | Reference_Implementation | reference | end_to_end | 3.501567 | 0.269649 | 12.985647 | 14.034533 |  |  |  |  |  |
| hash | hash-12 | Iphe | Iphe-768 | Reference_Implementation | reference | hash | 3.315200 | 0.271041 | 12.231360 | 12.775067 |  |  |  |  |  |
| hash | hash-12 | Iphe | Iphe-768 | Reference_Implementation | reference | end_to_end | 3.315200 | 0.271041 | 12.231360 | 12.775067 |  |  |  |  |  |
| hash | hash-13 | JuziHash | JuziHash-1024 | Reference_Implementation | reference | hash | 13.487533 | 1.624956 | 8.300245 | 100.656900 |  |  |  |  |  |
| hash | hash-13 | JuziHash | JuziHash-1024 | Reference_Implementation | reference | end_to_end | 13.487533 | 1.624956 | 8.300245 | 100.656900 |  |  |  |  |  |
| hash | hash-13 | JuziHash | JuziHash-512 | Reference_Implementation | reference | hash | 12.273600 | 1.652289 | 7.428240 | 100.654200 |  |  |  |  |  |
| hash | hash-13 | JuziHash | JuziHash-512 | Reference_Implementation | reference | end_to_end | 12.273600 | 1.652289 | 7.428240 | 100.654200 |  |  |  |  |  |
| hash | hash-14 | Laurus | Laurus-1024 | Reference_Implementation | reference | hash | 0.709733 | 0.235489 | 3.013870 | 14.038833 |  |  |  |  |  |
| hash | hash-14 | Laurus | Laurus-1024 | Reference_Implementation | reference | end_to_end | 0.709733 | 0.235489 | 3.013870 | 14.038833 |  |  |  |  |  |
| hash | hash-14 | Laurus | Laurus-512 | Reference_Implementation | reference | hash | 0.641800 | 0.232937 | 2.755251 | 13.781933 |  |  |  |  |  |
| hash | hash-14 | Laurus | Laurus-512 | Reference_Implementation | reference | end_to_end | 0.641800 | 0.232937 | 2.755251 | 13.781933 |  |  |  |  |  |
| hash | hash-14 | Laurus | Laurus-768 | Reference_Implementation | reference | hash | 0.694567 | 0.233561 | 2.973813 | 13.906900 |  |  |  |  |  |
| hash | hash-14 | Laurus | Laurus-768 | Reference_Implementation | reference | end_to_end | 0.694567 | 0.233561 | 2.973813 | 13.906900 |  |  |  |  |  |
| hash | hash-14 | Laurus | Laurus-XOF | Reference_Implementation | reference | hash | 1.126367 | 0.445794 | 2.526653 | 26.463800 |  |  |  |  |  |
| hash | hash-14 | Laurus | Laurus-XOF | Reference_Implementation | reference | end_to_end | 1.126367 | 0.445794 | 2.526653 | 26.463800 |  |  |  |  |  |
| hash | hash-15 | Litchi | litchi_1024 | Reference_Implementation | reference | hash | 0.679033 | 0.217001 | 3.129171 | 14.391700 |  |  |  |  |  |
| hash | hash-15 | Litchi | litchi_1024 | Reference_Implementation | reference | end_to_end | 0.679033 | 0.217001 | 3.129171 | 14.391700 |  |  |  |  |  |
| hash | hash-15 | Litchi | litchi_512 | Reference_Implementation | reference | hash | 0.620833 | 0.226212 | 2.744476 | 13.695800 |  |  |  |  |  |
| hash | hash-15 | Litchi | litchi_512 | Reference_Implementation | reference | end_to_end | 0.620833 | 0.226212 | 2.744476 | 13.695800 |  |  |  |  |  |
| hash | hash-15 | Litchi | litchi_768 | Reference_Implementation | reference | hash | 0.602733 | 0.218721 | 2.755718 | 13.850000 |  |  |  |  |  |
| hash | hash-15 | Litchi | litchi_768 | Reference_Implementation | reference | end_to_end | 0.602733 | 0.218721 | 2.755718 | 13.850000 |  |  |  |  |  |
| hash | hash-15 | Litchi | litchi_xof | Reference_Implementation | reference | hash | 0.638833 | 0.217585 | 2.936017 | 14.234600 |  |  |  |  |  |
| hash | hash-15 | Litchi | litchi_xof | Reference_Implementation | reference | end_to_end | 0.638833 | 0.217585 | 2.936017 | 14.234600 |  |  |  |  |  |
| hash | hash-16 | LLH | LLH-1024 | Reference_Implementation | reference | hash | 2.084600 | 1.194146 | 1.745683 | 12.115300 |  |  |  |  |  |
| hash | hash-16 | LLH | LLH-1024 | Reference_Implementation | reference | end_to_end | 2.084600 | 1.194146 | 1.745683 | 12.115300 |  |  |  |  |  |
| hash | hash-16 | LLH | LLH-256 | Reference_Implementation | reference | hash | 0.569367 | 0.259579 | 2.193423 | 2.737533 |  |  |  |  |  |
| hash | hash-16 | LLH | LLH-256 | Reference_Implementation | reference | end_to_end | 0.569367 | 0.259579 | 2.193423 | 2.737533 |  |  |  |  |  |
| hash | hash-16 | LLH | LLH-512 | Reference_Implementation | reference | hash | 0.527767 | 0.255049 | 2.069276 | 2.718133 |  |  |  |  |  |
| hash | hash-16 | LLH | LLH-512 | Reference_Implementation | reference | end_to_end | 0.527767 | 0.255049 | 2.069276 | 2.718133 |  |  |  |  |  |
| hash | hash-16 | LLH | LLH-768 | Reference_Implementation | reference | hash | 1.563867 | 0.988728 | 1.581696 | 13.229133 |  |  |  |  |  |
| hash | hash-16 | LLH | LLH-768 | Reference_Implementation | reference | end_to_end | 1.563867 | 0.988728 | 1.581696 | 13.229133 |  |  |  |  |  |
| hash | hash-17 | MasterCube | MasterCube-1024 | Reference_Implementation | reference | hash | 7.656900 | 1.568784 | 4.880787 | 160.848533 |  |  |  |  |  |
| hash | hash-17 | MasterCube | MasterCube-1024 | Reference_Implementation | reference | end_to_end | 7.656900 | 1.568784 | 4.880787 | 160.848533 |  |  |  |  |  |
| hash | hash-17 | MasterCube | MasterCube-512 | Reference_Implementation | reference | hash | 3.240167 | 0.432264 | 7.495805 | 65.297267 |  |  |  |  |  |
| hash | hash-17 | MasterCube | MasterCube-512 | Reference_Implementation | reference | end_to_end | 3.240167 | 0.432264 | 7.495805 | 65.297267 |  |  |  |  |  |
| hash | hash-17 | MasterCube | MasterCube-768 | Reference_Implementation | reference | hash | 4.700067 | 0.821409 | 5.721957 | 97.859767 |  |  |  |  |  |
| hash | hash-17 | MasterCube | MasterCube-768 | Reference_Implementation | reference | end_to_end | 4.700067 | 0.821409 | 5.721957 | 97.859767 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-1024 | Reference_Implementation | reference | hash | 0.822233 | 0.149629 | 5.495147 | 6.026400 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-1024 | Reference_Implementation | reference | end_to_end | 0.822233 | 0.149629 | 5.495147 | 6.026400 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-384 | Reference_Implementation | reference | hash | 1.145867 | 0.137697 | 8.321653 | 5.450033 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-384 | Reference_Implementation | reference | end_to_end | 1.145867 | 0.137697 | 8.321653 | 5.450033 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-384-XOF-1024 | Reference_Implementation | reference | hash | 0.938867 | 0.139581 | 6.726321 | 5.716667 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-384-XOF-1024 | Reference_Implementation | reference | end_to_end | 0.938867 | 0.139581 | 6.726321 | 5.716667 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-384-XOF-2048 | Reference_Implementation | reference | hash | 1.325067 | 0.257154 | 5.152814 | 10.379200 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-384-XOF-2048 | Reference_Implementation | reference | end_to_end | 1.325067 | 0.257154 | 5.152814 | 10.379200 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-384-XOF-256 | Reference_Implementation | reference | hash | 0.895800 | 0.137386 | 6.520315 | 5.459733 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-384-XOF-256 | Reference_Implementation | reference | end_to_end | 0.895800 | 0.137386 | 6.520315 | 5.459733 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-512 | Reference_Implementation | reference | hash | 0.701433 | 0.140674 | 4.986233 | 5.430667 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-512 | Reference_Implementation | reference | end_to_end | 0.701433 | 0.140674 | 4.986233 | 5.430667 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-512-XOF-1024 | Reference_Implementation | reference | hash | 0.834867 | 0.141629 | 5.894744 | 5.725033 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-512-XOF-1024 | Reference_Implementation | reference | end_to_end | 0.834867 | 0.141629 | 5.894744 | 5.725033 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-512-XOF-2048 | Reference_Implementation | reference | hash | 1.315267 | 0.258847 | 5.081251 | 10.338867 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-512-XOF-2048 | Reference_Implementation | reference | end_to_end | 1.315267 | 0.258847 | 5.081251 | 10.338867 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-512-XOF-256 | Reference_Implementation | reference | hash | 0.784733 | 0.137413 | 5.710765 | 5.476400 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-512-XOF-256 | Reference_Implementation | reference | end_to_end | 0.784733 | 0.137413 | 5.710765 | 5.476400 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-768 | Reference_Implementation | reference | hash | 1.022333 | 0.151411 | 6.752041 | 5.863933 |  |  |  |  |  |
| hash | hash-18 | Megascon Hash Function | MEGASCON-768 | Reference_Implementation | reference | end_to_end | 1.022333 | 0.151411 | 6.752041 | 5.863933 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-1024 | Reference_Implementation | reference | hash | 0.591567 | 0.135630 | 4.361621 | 16.205467 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-1024 | Reference_Implementation | reference | end_to_end | 0.591567 | 0.135630 | 4.361621 | 16.205467 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-256 | Reference_Implementation | reference | hash | 0.374967 | 0.074309 | 5.046046 | 9.188767 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-256 | Reference_Implementation | reference | end_to_end | 0.374967 | 0.074309 | 5.046046 | 9.188767 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-256-XOF | Reference_Implementation | reference | hash | 0.501400 | 0.088585 | 5.660100 | 8.941600 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-256-XOF | Reference_Implementation | reference | end_to_end | 0.501400 | 0.088585 | 5.660100 | 8.941600 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-512 | Reference_Implementation | reference | hash | 0.543067 | 0.083554 | 6.499589 | 9.243100 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-512 | Reference_Implementation | reference | end_to_end | 0.543067 | 0.083554 | 6.499589 | 9.243100 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-768 | Reference_Implementation | reference | hash | 0.701367 | 0.132207 | 5.305065 | 16.709733 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-768 | Reference_Implementation | reference | end_to_end | 0.701367 | 0.132207 | 5.305065 | 16.709733 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-768-XOF | Reference_Implementation | reference | hash | 0.761133 | 0.239529 | 3.177625 | 17.340233 |  |  |  |  |  |
| hash | hash-19 | MoFang Hash Function | MoFang-768-XOF | Reference_Implementation | reference | end_to_end | 0.761133 | 0.239529 | 3.177625 | 17.340233 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-1024 | Reference_Implementation | reference | hash | 0.944367 | 0.211806 | 4.458640 | 7.420733 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-1024 | Reference_Implementation | reference | end_to_end | 0.944367 | 0.211806 | 4.458640 | 7.420733 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-384 | Reference_Implementation | reference | hash | 0.845800 | 0.183257 | 4.615376 | 6.073600 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-384 | Reference_Implementation | reference | end_to_end | 0.845800 | 0.183257 | 4.615376 | 6.073600 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-384-XOF-1024 | Reference_Implementation | reference | hash | 0.926367 | 0.200951 | 4.609913 | 6.009767 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-384-XOF-1024 | Reference_Implementation | reference | end_to_end | 0.926367 | 0.200951 | 4.609913 | 6.009767 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-384-XOF-2048 | Reference_Implementation | reference | hash | 1.713833 | 0.363480 | 4.715069 | 10.741633 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-384-XOF-2048 | Reference_Implementation | reference | end_to_end | 1.713833 | 0.363480 | 4.715069 | 10.741633 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-384-XOF-256 | Reference_Implementation | reference | hash | 1.111100 | 0.188357 | 5.898905 | 5.815167 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-384-XOF-256 | Reference_Implementation | reference | end_to_end | 1.111100 | 0.188357 | 5.898905 | 5.815167 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-512 | Reference_Implementation | reference | hash | 0.769367 | 0.174965 | 4.397260 | 6.016667 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-512 | Reference_Implementation | reference | end_to_end | 0.769367 | 0.174965 | 4.397260 | 6.016667 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-512-XOF-1024 | Reference_Implementation | reference | hash | 0.747233 | 0.199787 | 3.740150 | 5.958333 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-512-XOF-1024 | Reference_Implementation | reference | end_to_end | 0.747233 | 0.199787 | 3.740150 | 5.958333 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-512-XOF-2048 | Reference_Implementation | reference | hash | 1.205500 | 0.354689 | 3.398752 | 10.937433 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-512-XOF-2048 | Reference_Implementation | reference | end_to_end | 1.205500 | 0.354689 | 3.398752 | 10.937433 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-512-XOF-256 | Reference_Implementation | reference | hash | 0.773733 | 0.186920 | 4.139382 | 6.745700 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-512-XOF-256 | Reference_Implementation | reference | end_to_end | 0.773733 | 0.186920 | 4.139382 | 6.745700 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-768 | Reference_Implementation | reference | hash | 0.911133 | 0.215842 | 4.221298 | 7.159667 |  |  |  |  |  |
| hash | hash-20 | Mozi Hash Function | MOZI-768 | Reference_Implementation | reference | end_to_end | 0.911133 | 0.215842 | 4.221298 | 7.159667 |  |  |  |  |  |
| hash | hash-21 | Neulaser | Neulaser-1024 | Reference_Implementation | reference | hash | 3.202733 | 1.402449 | 2.283672 | 19.780467 |  |  |  |  |  |
| hash | hash-21 | Neulaser | Neulaser-1024 | Reference_Implementation | reference | end_to_end | 3.202733 | 1.402449 | 2.283672 | 19.780467 |  |  |  |  |  |
| hash | hash-21 | Neulaser | Neulaser-512 | Reference_Implementation | reference | hash | 2.151333 | 0.975893 | 2.204477 | 11.358300 |  |  |  |  |  |
| hash | hash-21 | Neulaser | Neulaser-512 | Reference_Implementation | reference | end_to_end | 2.151333 | 0.975893 | 2.204477 | 11.358300 |  |  |  |  |  |
| hash | hash-21 | Neulaser | Neulaser-768 | Reference_Implementation | reference | hash | 2.666700 | 1.136735 | 2.345929 | 17.884667 |  |  |  |  |  |
| hash | hash-21 | Neulaser | Neulaser-768 | Reference_Implementation | reference | end_to_end | 2.666700 | 1.136735 | 2.345929 | 17.884667 |  |  |  |  |  |
| hash | hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | Reference_Implementation | reference | hash | 8.687467 | 1.411122 | 6.156425 | 93.226267 | 7.923589 | 11.765662 |  |  |  |
| hash | hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | Reference_Implementation | reference | end_to_end | 8.687467 | 1.411122 | 6.156425 | 93.226267 | 7.923589 | 11.765662 |  |  |  |
| hash | hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | Reference_Implementation | reference | hash | 4.766667 | 1.056056 | 4.513650 | 48.933233 | 5.046278 | 9.696897 |  |  |  |
| hash | hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | Reference_Implementation | reference | end_to_end | 4.766667 | 1.056056 | 4.513650 | 48.933233 | 5.046278 | 9.696897 |  |  |  |
| hash | hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | Reference_Implementation | reference | hash | 4.594467 | 0.892678 | 5.146835 | 48.839033 | 5.105078 | 9.566756 |  |  |  |
| hash | hash-22 | Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | Reference_Implementation | reference | end_to_end | 4.594467 | 0.892678 | 5.146835 | 48.839033 | 5.105078 | 9.566756 |  |  |  |
| hash | hash-23 | QILIN | QILIN-1024 | Reference_Implementation | reference | hash | 2.855533 | 0.430711 | 6.629813 | 12.833433 |  |  |  |  |  |
| hash | hash-23 | QILIN | QILIN-1024 | Reference_Implementation | reference | end_to_end | 2.855533 | 0.430711 | 6.629813 | 12.833433 |  |  |  |  |  |
| hash | hash-23 | QILIN | QILIN-512 | Reference_Implementation | reference | hash | 2.222200 | 0.323551 | 6.868160 | 9.947200 |  |  |  |  |  |
| hash | hash-23 | QILIN | QILIN-512 | Reference_Implementation | reference | end_to_end | 2.222200 | 0.323551 | 6.868160 | 9.947200 |  |  |  |  |  |
| hash | hash-23 | QILIN | QILIN-768 | Reference_Implementation | reference | hash | 2.584700 | 0.377045 | 6.855150 | 11.779200 |  |  |  |  |  |
| hash | hash-23 | QILIN | QILIN-768 | Reference_Implementation | reference | end_to_end | 2.584700 | 0.377045 | 6.855150 | 11.779200 |  |  |  |  |  |
| hash | hash-24 | QuantaSylva Hash | QSH-1024 | Reference_Implementation | reference | hash | 16.432067 | 1.761871 | 9.326487 | 115.429133 | 44.630578 | 2.586324 |  |  |  |
| hash | hash-24 | QuantaSylva Hash | QSH-1024 | Reference_Implementation | reference | end_to_end | 16.432067 | 1.761871 | 9.326487 | 115.429133 | 44.630578 | 2.586324 |  |  |  |
| hash | hash-24 | QuantaSylva Hash | QSH-512 | Reference_Implementation | reference | hash | 8.504133 | 1.439222 | 5.908841 | 59.994567 | 28.250878 | 2.123635 |  |  |  |
| hash | hash-24 | QuantaSylva Hash | QSH-512 | Reference_Implementation | reference | end_to_end | 8.504133 | 1.439222 | 5.908841 | 59.994567 | 28.250878 | 2.123635 |  |  |  |
| hash | hash-24 | QuantaSylva Hash | QSH-768 | Reference_Implementation | reference | hash | 16.766567 | 1.768058 | 9.483041 | 118.052700 | 45.475000 | 2.595991 |  |  |  |
| hash | hash-24 | QuantaSylva Hash | QSH-768 | Reference_Implementation | reference | end_to_end | 16.766567 | 1.768058 | 9.483041 | 118.052700 | 45.475000 | 2.595991 |  |  |  |
| hash | hash-25 | TaiChi | TaiChi-1024 | Reference_Implementation | reference | hash | 5.619467 | 1.332011 | 4.218784 | 35.293133 |  |  |  |  |  |
| hash | hash-25 | TaiChi | TaiChi-1024 | Reference_Implementation | reference | end_to_end | 5.619467 | 1.332011 | 4.218784 | 35.293133 |  |  |  |  |  |
| hash | hash-25 | TaiChi | TaiChi-512 | Reference_Implementation | reference | hash | 3.726500 | 0.788889 | 4.723732 | 19.658400 |  |  |  |  |  |
| hash | hash-25 | TaiChi | TaiChi-512 | Reference_Implementation | reference | end_to_end | 3.726500 | 0.788889 | 4.723732 | 19.658400 |  |  |  |  |  |
| hash | hash-25 | TaiChi | TaiChi-768 | Reference_Implementation | reference | hash | 3.177733 | 0.747244 | 4.252605 | 19.434633 |  |  |  |  |  |
| hash | hash-25 | TaiChi | TaiChi-768 | Reference_Implementation | reference | end_to_end | 3.177733 | 0.747244 | 4.252605 | 19.434633 |  |  |  |  |  |
| hash | hash-26 | The Hash Function CHIME | CHIME-1024 | Reference_Implementation | reference | hash | 0.723667 | 0.230825 | 3.135131 | 9.822267 |  |  |  |  |  |
| hash | hash-26 | The Hash Function CHIME | CHIME-1024 | Reference_Implementation | reference | end_to_end | 0.723667 | 0.230825 | 3.135131 | 9.822267 |  |  |  |  |  |
| hash | hash-26 | The Hash Function CHIME | CHIME-512 | Reference_Implementation | reference | hash | 0.426400 | 0.088276 | 4.830305 | 4.413900 |  |  |  |  |  |
| hash | hash-26 | The Hash Function CHIME | CHIME-512 | Reference_Implementation | reference | end_to_end | 0.426400 | 0.088276 | 4.830305 | 4.413900 |  |  |  |  |  |
| hash | hash-27 | The Vedak Hash Function Family | Vedak-1024 | Reference_Implementation | reference | hash | 6.237433 | 2.528628 | 2.466726 | 76.763833 | 26.426889 | 2.904762 |  |  |  |
| hash | hash-27 | The Vedak Hash Function Family | Vedak-1024 | Reference_Implementation | reference | end_to_end | 6.237433 | 2.528628 | 2.466726 | 76.763833 | 26.426889 | 2.904762 |  |  |  |
| hash | hash-27 | The Vedak Hash Function Family | Vedak-512 | Reference_Implementation | reference | hash | 3.751433 | 1.324421 | 2.832508 | 39.541633 | 13.666611 | 2.893302 |  |  |  |
| hash | hash-27 | The Vedak Hash Function Family | Vedak-512 | Reference_Implementation | reference | end_to_end | 3.751433 | 1.324421 | 2.832508 | 39.541633 | 13.666611 | 2.893302 |  |  |  |
| hash | hash-27 | The Vedak Hash Function Family | Vedak-768 | Reference_Implementation | reference | hash | 3.909667 | 1.269945 | 3.078611 | 40.816633 | 13.621278 | 2.996535 |  |  |  |
| hash | hash-27 | The Vedak Hash Function Family | Vedak-768 | Reference_Implementation | reference | end_to_end | 3.909667 | 1.269945 | 3.078611 | 40.816633 | 13.621278 | 2.996535 |  |  |  |
| hash | hash-28 | The XRH-1 Hash Function | XRH-1-1024 | Reference_Implementation | reference | hash | 2.302600 |  |  | 10.165200 |  |  |  |  |  |
| hash | hash-28 | The XRH-1 Hash Function | XRH-1-1024 | Reference_Implementation | reference | end_to_end | 2.302600 |  |  | 10.165200 |  |  |  |  |  |
| hash | hash-28 | The XRH-1 Hash Function | XRH-1-512 | Reference_Implementation | reference | hash | 0.648600 |  |  | 2.149833 |  |  |  |  |  |
| hash | hash-28 | The XRH-1 Hash Function | XRH-1-512 | Reference_Implementation | reference | end_to_end | 0.648600 |  |  | 2.149833 |  |  |  |  |  |
| hash | hash-28 | The XRH-1 Hash Function | XRH-1-768 | Reference_Implementation | reference | hash | 1.023800 |  |  | 4.502700 |  |  |  |  |  |
| hash | hash-28 | The XRH-1 Hash Function | XRH-1-768 | Reference_Implementation | reference | end_to_end | 1.023800 |  |  | 4.502700 |  |  |  |  |  |
| hash | hash-29 | The XRH-2 Hash Function | XRH-2-1024 | Reference_Implementation | reference | hash | 2.227800 |  |  | 10.122167 |  |  |  |  |  |
| hash | hash-29 | The XRH-2 Hash Function | XRH-2-1024 | Reference_Implementation | reference | end_to_end | 2.227800 |  |  | 10.122167 |  |  |  |  |  |
| hash | hash-29 | The XRH-2 Hash Function | XRH-2-512 | Reference_Implementation | reference | hash | 0.608333 |  |  | 2.101400 |  |  |  |  |  |
| hash | hash-29 | The XRH-2 Hash Function | XRH-2-512 | Reference_Implementation | reference | end_to_end | 0.608333 |  |  | 2.101400 |  |  |  |  |  |
| hash | hash-29 | The XRH-2 Hash Function | XRH-2-768 | Reference_Implementation | reference | hash | 1.101367 |  |  | 4.423700 |  |  |  |  |  |
| hash | hash-29 | The XRH-2 Hash Function | XRH-2-768 | Reference_Implementation | reference | end_to_end | 1.101367 |  |  | 4.423700 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1280-1024 | Reference_Implementation | reference | hash | 1.020733 | 0.599139 | 1.703667 | 3.925033 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1280-1024 | Reference_Implementation | reference | end_to_end | 1.020733 | 0.599139 | 1.703667 | 3.925033 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1280-512 | Reference_Implementation | reference | hash | 0.388967 | 0.160391 | 2.425115 | 1.276400 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1280-512 | Reference_Implementation | reference | end_to_end | 0.388967 | 0.160391 | 2.425115 | 1.276400 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1280-768 | Reference_Implementation | reference | hash | 0.655533 | 0.339574 | 1.930458 | 1.962633 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1280-768 | Reference_Implementation | reference | end_to_end | 0.655533 | 0.339574 | 1.930458 | 1.962633 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1536-1024 | Reference_Implementation | reference | hash | 0.756867 | 0.417983 | 1.810759 | 12.588900 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1536-1024 | Reference_Implementation | reference | end_to_end | 0.756867 | 0.417983 | 1.810759 | 12.588900 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1536-512 | Reference_Implementation | reference | hash | 0.479133 | 0.234717 | 2.041324 | 3.781967 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1536-512 | Reference_Implementation | reference | end_to_end | 0.479133 | 0.234717 | 2.041324 | 3.781967 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1536-768 | Reference_Implementation | reference | hash | 0.498667 | 0.238417 | 2.091573 | 6.862500 |  |  |  |  |  |
| hash | hash-30 | The ZC-DM Hash Function | ZC-DM-1536-768 | Reference_Implementation | reference | end_to_end | 0.498667 | 0.238417 | 2.091573 | 6.862500 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-1024 | Reference_Implementation | reference | hash | 1.890233 | 1.181628 | 1.599686 | 7.370967 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-1024 | Reference_Implementation | reference | end_to_end | 1.890233 | 1.181628 | 1.599686 | 7.370967 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-512 | Reference_Implementation | reference | hash | 1.005600 | 0.603487 | 1.666316 | 3.845867 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-512 | Reference_Implementation | reference | end_to_end | 1.005600 | 0.603487 | 1.666316 | 3.845867 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-768 | Reference_Implementation | reference | hash | 1.581933 | 0.978471 | 1.616740 | 5.654233 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1280-768 | Reference_Implementation | reference | end_to_end | 1.581933 | 0.978471 | 1.616740 | 5.654233 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-1024 | Reference_Implementation | reference | hash | 1.925067 | 1.287379 | 1.495338 | 50.898633 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-1024 | Reference_Implementation | reference | end_to_end | 1.925067 | 1.287379 | 1.495338 | 50.898633 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-512 | Reference_Implementation | reference | hash | 1.111167 | 0.710355 | 1.564241 | 24.209833 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-512 | Reference_Implementation | reference | end_to_end | 1.111167 | 0.710355 | 1.564241 | 24.209833 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-768 | Reference_Implementation | reference | hash | 1.504100 | 0.909125 | 1.654448 | 35.834667 |  |  |  |  |  |
| hash | hash-31 | The ZC-DMC Hash Function | ZC-DMC-1536-768 | Reference_Implementation | reference | end_to_end | 1.504100 | 0.909125 | 1.654448 | 35.834667 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | Reference_Implementation | reference | hash | 1.070867 | 0.595041 | 1.799652 | 3.891667 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | Reference_Implementation | reference | end_to_end | 1.070867 | 0.595041 | 1.799652 | 3.891667 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-512 | Reference_Implementation | reference | hash | 0.531967 | 0.172085 | 3.091302 | 1.269500 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-512 | Reference_Implementation | reference | end_to_end | 0.531967 | 0.172085 | 3.091302 | 1.269500 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | Reference_Implementation | reference | hash | 0.627833 | 0.354914 | 1.768973 | 2.054267 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | Reference_Implementation | reference | end_to_end | 0.627833 | 0.354914 | 1.768973 | 2.054267 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | Reference_Implementation | reference | hash | 1.569367 | 0.439336 | 3.572133 | 12.744467 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | Reference_Implementation | reference | end_to_end | 1.569367 | 0.439336 | 3.572133 | 12.744467 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | Reference_Implementation | reference | hash | 0.856933 | 0.245994 | 3.483554 | 3.843033 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | Reference_Implementation | reference | end_to_end | 0.856933 | 0.245994 | 3.483554 | 3.843033 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | Reference_Implementation | reference | hash | 0.609633 | 0.245181 | 2.486462 | 6.798733 |  |  |  |  |  |
| hash | hash-32 | The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | Reference_Implementation | reference | end_to_end | 0.609633 | 0.245181 | 2.486462 | 6.798733 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-1024 | Reference_Implementation | reference | hash | 0.541633 | 0.286788 | 1.888619 | 7.136267 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-1024 | Reference_Implementation | reference | end_to_end | 0.541633 | 0.286788 | 1.888619 | 7.136267 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-512 | Reference_Implementation | reference | hash | 0.513833 | 0.281760 | 1.823656 | 6.974967 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-512 | Reference_Implementation | reference | end_to_end | 0.513833 | 0.281760 | 1.823656 | 6.974967 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-768 | Reference_Implementation | reference | hash | 0.794467 | 0.278848 | 2.849103 | 7.325000 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-768 | Reference_Implementation | reference | end_to_end | 0.794467 | 0.278848 | 2.849103 | 7.325000 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-XOF-256 | Reference_Implementation | reference | hash | 2.934700 | 0.291459 | 10.068998 | 15.001467 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-XOF-256 | Reference_Implementation | reference | end_to_end | 2.934700 | 0.291459 | 10.068998 | 15.001467 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-XOF-384 | Reference_Implementation | reference | hash | 2.220867 | 0.289893 | 7.660988 | 14.130567 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-XOF-384 | Reference_Implementation | reference | end_to_end | 2.220867 | 0.289893 | 7.660988 | 14.130567 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-XOF-512 | Reference_Implementation | reference | hash | 2.594433 | 0.292492 | 8.870100 | 13.031900 |  |  |  |  |  |
| hash | hash-33 | Thunder Hash Family | Thunder-XOF-512 | Reference_Implementation | reference | end_to_end | 2.594433 | 0.292492 | 8.870100 | 13.031900 |  |  |  |  |  |
| hash | hash-34 | WChain Hash Function | WChain-1024 | Reference_Implementation | reference | hash | 1.118167 | 0.886451 | 1.261397 | 7.394500 |  |  |  |  |  |
| hash | hash-34 | WChain Hash Function | WChain-1024 | Reference_Implementation | reference | end_to_end | 1.118167 | 0.886451 | 1.261397 | 7.394500 |  |  |  |  |  |
| hash | hash-34 | WChain Hash Function | WChain-512 | Reference_Implementation | reference | hash | 0.487433 | 0.249903 | 1.950490 | 2.325000 |  |  |  |  |  |
| hash | hash-34 | WChain Hash Function | WChain-512 | Reference_Implementation | reference | end_to_end | 0.487433 | 0.249903 | 1.950490 | 2.325000 |  |  |  |  |  |
| hash | hash-35 | Wish Hash Function | Wish1024 | Reference_Implementation | reference | hash | 89.062400 | 1.235211 | 72.102985 | 570.569400 | 3.273633 | 174.292397 |  |  |  |
| hash | hash-35 | Wish Hash Function | Wish1024 | Reference_Implementation | reference | end_to_end | 89.062400 | 1.235211 | 72.102985 | 570.569400 | 3.273633 | 174.292397 |  |  |  |
| hash | hash-35 | Wish Hash Function | Wish512 | Reference_Implementation | reference | hash | 34.740233 | 0.800422 | 43.402397 | 209.131900 | 2.480122 | 84.323223 |  |  |  |
| hash | hash-35 | Wish Hash Function | Wish512 | Reference_Implementation | reference | end_to_end | 34.740233 | 0.800422 | 43.402397 | 209.131900 | 2.480122 | 84.323223 |  |  |  |
