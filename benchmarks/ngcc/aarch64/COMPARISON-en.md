# Reference implementation performance for all candidates

[中文](COMPARISON.md)

**Final results for all 119 candidates and 589 reference parameter entries.** 580 entries have successful samples, 5 are excluded by scope, and 4 are officially restricted.

The main table consistently uses Reference_Implementation / reference; see the [performance index](../../README-en.md).

Timing cells show **mean / median in ms**. The CSV retains mean, median, P95, standard deviation, maximum/minimum, and sample counts for all operations, in µs.

Environment: Apple M4 Pro/macOS, 1 worker threads, not pinned. Experimental parameters are marked separately; parameter names are not direct claims of security level.

[Complete CSV](comparison.csv) · [Samples and evidence](../../data/aarch64/performance.json) · [Data quality](../../data/aarch64/data-quality-en.md) · [Candidate names and source index](../../../vendor/CANDIDATES-en.md)

The cycle columns estimate mean / median cycles from frequency: corresponding µs × assumed 4.5 GHz × 1000, using µs rounded to 6 decimal places and rounding the result to an integer. CSV columns are mean_cycles_estimated and median_cycles_estimated. Original measurements did not pin cores or record actual operating frequency; estimates are not hardware counter measurements. See the [configuration](../../overview-frequencies.json) for frequencies and their basis.

## KEM (189 entries)

| Candidate | Parameter | Backend / API | Status | N | Key generation | Encapsulation | Decapsulation | Key generation cycles (estimated) | Encapsulation cycles (estimated) | Decapsulation cycles (estimated) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| kem-01 Aigis-Enc+ | Aigis-enc1 | Reference_Implementation / reference | pass | 30 | 0.037889 / 0.037396 | 0.0473348 / 0.0460625 | 0.0527291 / 0.05275 | 170500 / 168282 | 213006 / 207281 | 237281 / 237375 |  |
| kem-01 Aigis-Enc+ | Aigis-enc2 | Reference_Implementation / reference | pass | 30 | 0.0605654 / 0.060042 | 0.0820431 / 0.082 | 0.0966181 / 0.0973335 | 272544 / 270189 | 369194 / 369000 | 434781 / 438001 |  |
| kem-01 Aigis-Enc+ | Aigis-enc3 | Reference_Implementation / reference | pass | 30 | 0.130517 / 0.131813 | 0.176551 / 0.179437 | 0.215206 / 0.216729 | 587325 / 593159 | 794481 / 807469 | 968425 / 975281 |  |
| kem-02 Amoeba | Amoeba128 | Reference_Implementation / reference | pass | 30 | 0.0464973 / 0.0466255 | 0.0630707 / 0.063 | 0.0696681 / 0.070146 | 209238 / 209815 | 283818 / 283500 | 313506 / 315657 |  |
| kem-02 Amoeba | Amoeba192 | Reference_Implementation / reference | pass | 30 | 0.0689543 / 0.0638545 | 0.0895458 / 0.087625 | 0.0994763 / 0.0965415 | 310294 / 287345 | 402956 / 394313 | 447643 / 434437 |  |
| kem-02 Amoeba | Amoeba256 | Reference_Implementation / reference | pass | 30 | 0.0775986 / 0.0767085 | 0.102389 / 0.100688 | 0.113188 / 0.114042 | 349194 / 345188 | 460750 / 453096 | 509344 / 513189 |  |
| kem-02 Amoeba | Amoeba384 | Reference_Implementation / reference | pass | 30 | 0.113351 / 0.112687 | 0.151185 / 0.150312 | 0.169068 / 0.16723 | 510081 / 507092 | 680331 / 676406 | 760806 / 752533 |  |
| kem-02 Amoeba | Amoeba512 | Reference_Implementation / reference | pass | 30 | 0.149054 / 0.149105 | 0.19895 / 0.198708 | 0.22495 / 0.226042 | 670744 / 670970 | 895275 / 894186 | 1012275 / 1017187 |  |
| kem-03 BAG-Loong | BAG-Loong-128 | Reference_Implementation / reference | pass | 30 | 7.04891 / 6.9435 | 7.19951 / 7.11919 | 13.2736 / 13.2479 | 31720094 / 31245750 | 32397787 / 32036342 | 59731225 / 59615719 |  |
| kem-03 BAG-Loong | BAG-Loong-256 | Reference_Implementation / reference | pass | 30 | 23.3892 / 22.9234 | 17.0277 / 16.7661 | 35.3075 / 35.2126 | 105251382 / 103155469 | 76624475 / 75447563 | 158883944 / 158456531 |  |
| kem-03 BAG-Loong | BAG-Loong-384 | Reference_Implementation / reference | pass | 30 | 51.7499 / 51.618 | 34.4573 / 34.2267 | 70.4116 / 70.1093 | 232874393 / 232281092 | 155057700 / 154020094 | 316852000 / 315491906 |  |
| kem-03 BAG-Loong | BAG-Loong-512 | Reference_Implementation / reference | pass | 30 | 88.673 / 88.7807 | 51.6318 / 51.3629 | 102.902 / 102.553 | 399028337 / 399513002 | 232343200 / 231133032 | 463057200 / 461489623 |  |
| kem-04 BAG-Piglet | bag_piglet_128 | Reference_Implementation / reference | pass | 30 | 0.25149 / 0.252229 | 0.602032 / 0.609292 | 2.07792 / 2.06979 | 1131706 / 1135033 | 2709144 / 2741814 | 9350650 / 9314062 |  |
| kem-04 BAG-Piglet | bag_piglet_256 | Reference_Implementation / reference | pass | 30 | 1.58777 / 1.56702 | 5.67154 / 5.66298 | 17.6129 / 17.5409 | 7144950 / 7051595 | 25521919 / 25483406 | 79258069 / 78933845 |  |
| kem-04 BAG-Piglet | bag_piglet_384 | Reference_Implementation / reference | pass | 30 | 4.35323 / 4.36358 | 13.9078 / 13.8031 | 43.1704 / 42.972 | 19589538 / 19636124 | 62585019 / 62114065 | 194266982 / 193373813 |  |
| kem-04 BAG-Piglet | bag_piglet_512 | Reference_Implementation / reference | pass | 30 | 14.2288 / 14.0082 | 33.4935 / 33.1096 | 107.65 / 107.801 | 64029406 / 63036752 | 150720606 / 148993405 | 484424907 / 485105812 |  |
| kem-05 BIKE-MLThre | BIKE_128 | Reference_Implementation / reference | pass | 30 | 260.91 / 260.483 | 2.41793 / 2.48594 | 10.2612 / 10.5138 | 1174093376 / 1172175377 | 10880700 / 11186719 | 46175601 / 47312156 |  |
| kem-05 BIKE-MLThre | BIKE_256 | Reference_Implementation / reference | pass | 5 | 3112.14 / 3160.84 | 16.4657 / 16.3433 | 54.7472 / 54.6272 | 14004643725 / 14223771378 | 74095576 / 73545003 | 246362326 / 245822441 |  |
| kem-05 BIKE-MLThre | BIKE_512 | Reference_Implementation / reference | pass | 3 | 42356.3 / 42344.9 | 136.398 / 135.798 | 414.545 / 413.228 | 190603285998 / 190552055063 | 613792251 / 611089124 | 1865454499 / 1859526936 |  |
| kem-06 BRA | BRA-128 | Reference_Implementation / reference | pass | 30 | 0.419467 / 0.419021 | 0.898301 / 0.898542 | 10.4203 / 10.4405 | 1887600 / 1885592 | 4042356 / 4043439 | 46891382 / 46982063 |  |
| kem-06 BRA | BRA-256 | Reference_Implementation / reference | pass | 30 | 0.930894 / 0.913792 | 1.95691 / 1.93523 | 21.823 / 21.7901 | 4189025 / 4112062 | 8806100 / 8708533 | 98203394 / 98055563 |  |
| kem-06 BRA | BRA-512 | Reference_Implementation / reference | pass | 30 | 1.87594 / 1.85156 | 3.98433 / 3.95988 | 58.6687 / 58.5413 | 8441731 / 8332031 | 17929469 / 17819440 | 264009081 / 263436001 |  |
| kem-07 BRQC | BRQC-128 | Reference_Implementation / reference | pass | 30 | 0.649535 / 0.645292 | 1.41283 / 1.40719 | 20.8891 / 20.8993 | 2922906 / 2903814 | 6357749 / 6332344 | 94000963 / 94047001 |  |
| kem-07 BRQC | BRQC-256 | Reference_Implementation / reference | pass | 30 | 1.67863 / 1.6581 | 3.50471 / 3.49569 | 52.5975 / 52.5284 | 7553825 / 7461470 | 15771200 / 15730594 | 236688856 / 236377969 |  |
| kem-07 BRQC | BRQC-512 | Reference_Implementation / reference | pass | 30 | 3.4956 / 3.42233 | 7.21392 / 7.15546 | 138.271 / 138.136 | 15730200 / 15400501 | 32462637 / 32199563 | 622218500 / 621613501 |  |
| kem-08 BW-KEM | BW_KEM_C128 | Reference_Implementation / reference | pass | 30 | 0.0343653 / 0.034104 | 0.0385679 / 0.038479 | 0.0459556 / 0.0458125 | 154644 / 153468 | 173556 / 173156 | 206800 / 206156 |  |
| kem-08 BW-KEM | BW_KEM_C256 | Reference_Implementation / reference | pass | 30 | 0.0860236 / 0.085188 | 0.0888265 / 0.088125 | 0.102947 / 0.101062 | 387106 / 383346 | 399719 / 396563 | 463263 / 454781 |  |
| kem-08 BW-KEM | BW_KEM_C512 | Reference_Implementation / reference | pass | 30 | 0.281483 / 0.279209 | 0.285435 / 0.282292 | 0.325874 / 0.323146 | 1266675 / 1256438 | 1284456 / 1270314 | 1466431 / 1454157 |  |
| kem-09 CheetahKEM | Cheetah128 | Reference_Implementation / reference | pass | 30 | 0.0341597 / 0.0337295 | 0.0452237 / 0.044396 | 0.0497723 / 0.0490625 | 153719 / 151783 | 203507 / 199782 | 223975 / 220781 |  |
| kem-09 CheetahKEM | Cheetah256 | Reference_Implementation / reference | pass | 30 | 0.0899 / 0.08825 | 0.103218 / 0.102291 | 0.113769 / 0.111979 | 404550 / 397125 | 464481 / 460312 | 511962 / 503908 |  |
| kem-09 CheetahKEM | Cheetah384 | Reference_Implementation / reference | pass | 30 | 0.274553 / 0.276313 | 0.298046 / 0.297896 | 0.321283 / 0.320146 | 1235487 / 1243406 | 1341206 / 1340532 | 1445775 / 1440655 |  |
| kem-09 CheetahKEM | Cheetah512 | Reference_Implementation / reference | pass | 30 | 0.452347 / 0.452854 | 0.4794 / 0.473666 | 0.501588 / 0.500104 | 2035563 / 2037845 | 2157300 / 2131499 | 2257144 / 2250468 |  |
| kem-10 C-Multi-UR-AG | CMultiURAG-128 | Reference_Implementation / reference | pass | 30 | 2.70896 / 2.64419 | 4.86029 / 4.77346 | 26.7291 / 26.5068 | 12190319 / 11898844 | 21871319 / 21480566 | 120281006 / 119280375 |  |
| kem-10 C-Multi-UR-AG | CMultiURAG-256 | Reference_Implementation / reference | pass | 30 | 9.22767 / 8.7334 | 12.1764 / 12.0511 | 75.3656 / 75.2846 | 41524519 / 39300282 | 54794025 / 54229968 | 339145144 / 338780624 |  |
| kem-10 C-Multi-UR-AG | CMultiURAG-512 | Reference_Implementation / reference | pass | 30 | 34.8699 / 34.7505 | 51.1164 / 50.8595 | 292.13 / 292.352 | 156914531 / 156377437 | 230024013 / 228867845 | 1314583750 / 1315582031 |  |
| kem-11 COMPASS-KEM | COMPASS-KEM-128 | Reference_Implementation / reference | pass | 30 | 0.208822 / 0.205146 | 0.214132 / 0.208229 | 0.224758 / 0.215479 | 939700 / 923155 | 963594 / 937031 | 1011412 / 969656 |  |
| kem-11 COMPASS-KEM | COMPASS-KEM-256 | Reference_Implementation / reference | pass | 30 | 0.822798 / 0.794479 | 0.900276 / 0.796562 | 0.912243 / 0.810063 | 3702593 / 3575156 | 4051243 / 3584529 | 4105094 / 3645281 |  |
| kem-11 COMPASS-KEM | COMPASS-KEM-384 | Reference_Implementation / reference | pass | 30 | 0.490607 / 0.479083 | 0.509879 / 0.501688 | 0.529778 / 0.520958 | 2207731 / 2155874 | 2294456 / 2257596 | 2384000 / 2344313 |  |
| kem-11 COMPASS-KEM | COMPASS-KEM-512 | Reference_Implementation / reference | pass | 30 | 0.828518 / 0.819083 | 0.869125 / 0.853292 | 0.882017 / 0.868646 | 3728331 / 3685876 | 3911063 / 3839814 | 3969075 / 3908907 |  |
| kem-12 CTL Algorithm | CTL-257-512 | Reference_Implementation / reference | pass | 30 | 2.75084 / 2.65873 | 0.00759857 / 0.0070415 | 0.0308237 / 0.0298125 | 12378787 / 11964281 | 34194 / 31687 | 138707 / 134156 |  |
| kem-12 CTL Algorithm | CTL-3329-2048 | Reference_Implementation / reference | pass | 90 | 598.946 / 336.272 | 2.3343 / 2.32252 | 18.1061 / 18.0878 | 2695256948 / 1513225406 | 10504346 / 10451345 | 81477323 / 81395249 |  |
| kem-12 CTL Algorithm | CTL-769-1024 | Reference_Implementation / reference | pass | 30 | 12.8978 / 10.8833 | 0.00976953 / 0.009458 | 0.0509945 / 0.0503955 | 58040043 / 48974717 | 43963 / 42561 | 229475 / 226780 |  |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-128 | Reference_Implementation / reference | pass | 30 | 0.0287139 / 0.028688 | 0.0345208 / 0.032604 | 0.0397972 / 0.0375 | 129212 / 129096 | 155344 / 146718 | 179087 / 168750 |  |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-256 | Reference_Implementation / reference | pass | 30 | 0.0861625 / 0.082688 | 0.0989221 / 0.0847295 | 0.0951112 / 0.093625 | 387731 / 372096 | 445149 / 381283 | 428000 / 421313 |  |
| kem-13 DKEM (Ding Key Encapsulation) | DKEM-512 | Reference_Implementation / reference | pass | 30 | 0.274604 / 0.273062 | 0.283785 / 0.281417 | 0.306794 / 0.305625 | 1235719 / 1228781 | 1277031 / 1266377 | 1380575 / 1375313 |  |
| kem-14 DTRU | DTRU-1024 | Reference_Implementation / reference | pass | 30 | 0.0396111 / 0.0394375 | 0.0260596 / 0.025854 | 0.0511529 / 0.0510415 | 178250 / 177469 | 117268 / 116343 | 230188 / 229687 |  |
| kem-14 DTRU | DTRU-1024-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.0411071 / 0.040646 | 0.0301529 / 0.0296465 | 0.0549096 / 0.0546045 | 184982 / 182907 | 135688 / 133409 | 247093 / 245720 |  |
| kem-14 DTRU | DTRU-1536 | Reference_Implementation / reference | pass | 30 | 0.0538347 / 0.0538125 | 0.0437277 / 0.043646 | 0.0832708 / 0.0835415 | 242256 / 242156 | 196775 / 196407 | 374719 / 375937 |  |
| kem-14 DTRU | DTRU-1536-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.055875 / 0.055229 | 0.0502971 / 0.050229 | 0.0917181 / 0.0900205 | 251437 / 248531 | 226337 / 226031 | 412731 / 405092 |  |
| kem-14 DTRU | DTRU-2048 | Reference_Implementation / reference | pass | 30 | 0.0858957 / 0.0841455 | 0.0597597 / 0.0598955 | 0.115642 / 0.115229 | 386531 / 378655 | 268919 / 269530 | 520387 / 518533 |  |
| kem-14 DTRU | DTRU-2048-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.0880321 / 0.0861465 | 0.0679582 / 0.067854 | 0.129593 / 0.123854 | 396144 / 387659 | 305812 / 305343 | 583169 / 557343 |  |
| kem-14 DTRU | DTRU-648 | Reference_Implementation / reference | pass | 30 | 0.0368668 / 0.0347505 | 0.0202541 / 0.018771 | 0.0381611 / 0.036333 | 165901 / 156377 | 91144 / 84470 | 171725 / 163499 |  |
| kem-14 DTRU | DTRU-648-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.0351443 / 0.034875 | 0.0210542 / 0.020542 | 0.0403764 / 0.0383955 | 158149 / 156938 | 94744 / 92439 | 181694 / 172780 |  |
| kem-14 DTRU | DTRU-768 | Reference_Implementation / reference | pass | 30 | 0.052511 / 0.035958 | 0.0395723 / 0.023604 | 0.0583194 / 0.0434795 | 236300 / 161811 | 178075 / 106218 | 262437 / 195658 |  |
| kem-14 DTRU | DTRU-768-PACK_PK | Reference_Implementation / reference | pass | 30 | 0.0377056 / 0.0366455 | 0.0258013 / 0.025562 | 0.0449848 / 0.0450625 | 169675 / 164905 | 116106 / 115029 | 202431 / 202781 |  |
| kem-14 DTRU | DTRU-Light | Reference_Implementation / reference | pass | 30 | 0.01475 / 0.0145835 | 0.0136917 / 0.0124585 | 0.0248555 / 0.024375 | 66375 / 65626 | 61613 / 56063 | 111850 / 109688 |  |
| kem-14 DTRU | DTRU-Prime | Reference_Implementation / reference | pass | 30 | 1.95519 / 1.96296 | 0.0324041 / 0.0329995 | 0.0657195 / 0.06625 | 8798344 / 8833311 | 145819 / 148498 | 295738 / 298125 |  |
| kem-15 FLIT | FLIT128_REF | Reference_Implementation / reference | pass | 30 | 0.020025 / 0.0192085 | 0.0170763 / 0.016313 | 0.0227765 / 0.0225625 | 90113 / 86438 | 76843 / 73409 | 102494 / 101531 |  |
| kem-15 FLIT | FLIT256_REF | Reference_Implementation / reference | pass | 30 | 0.0499084 / 0.046521 | 0.0344486 / 0.034021 | 0.0508084 / 0.050125 | 224588 / 209345 | 155019 / 153095 | 228638 / 225563 |  |
| kem-15 FLIT | FLIT512_REF | Reference_Implementation / reference | pass | 30 | 0.184971 / 0.176021 | 0.116861 / 0.117334 | 0.153143 / 0.154333 | 832369 / 792095 | 525875 / 528001 | 689144 / 694499 |  |
| kem-16 HARE | HARE-128-kr | Reference_Implementation / reference | pass | 30 | 0.770261 / 0.766479 | 1.63927 / 1.63206 | 2.51 / 2.4904 | 3466175 / 3449156 | 7376737 / 7344284 | 11294994 / 11206782 |  |
| kem-16 HARE | HARE-256-kr | Reference_Implementation / reference | pass | 30 | 3.11549 / 3.10785 | 6.47784 / 6.45785 | 10.0367 / 9.99638 | 14019706 / 13985345 | 29150287 / 29060343 | 45165344 / 44983688 |  |
| kem-16 HARE | HARE-384-kr | Reference_Implementation / reference | pass | 30 | 9.42 / 9.15606 | 19.4179 / 19.0579 | 29.4634 / 28.9265 | 42390019 / 41202281 | 87380744 / 85760440 | 132585238 / 130169345 |  |
| kem-16 HARE | HARE-512-kr | Reference_Implementation / reference | pass | 30 | 22.5996 / 21.1049 | 45.063 / 42.927 | 67.8294 / 65.8992 | 101698143 / 94971938 | 202783600 / 193171689 | 305232387 / 296546625 |  |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-1 | Reference_Implementation / reference | pass | 30 | 36.6824 / 36.4975 | 1.99143 / 1.95825 | 30.5294 / 30.4557 | 165070869 / 164238563 | 8961450 / 8812125 | 137382494 / 137050781 |  |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-3 | Reference_Implementation / reference | pass | 30 | 82.525 / 81.9916 | 5.9758 / 5.87429 | 63.7016 / 62.836 | 371362288 / 368962031 | 26891100 / 26434314 | 286657037 / 282761906 |  |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-5 | Reference_Implementation / reference | pass | 30 | 156.159 / 153.733 | 12.2846 / 12.1769 | 108.104 / 107.191 | 702716257 / 691798127 | 55280774 / 54796217 | 486467650 / 482357342 |  |
| kem-17 Hybrid Equivalent Punctured and Quasi-Cyclic | hep-qc-7 | Reference_Implementation / reference | pass | 11 | 844.167 / 837.282 | 81.7913 / 80.5008 | 442.78 / 433.679 | 3798751295 / 3767767313 | 368060932 / 362253753 | 1992511330 / 1951554564 |  |
| kem-18 LoongKEM | Loong128 | Reference_Implementation / reference | pass | 30 | 0.878378 / 0.858521 | 0.88544 / 0.865124 | 0.895343 / 0.873395 | 3952700 / 3863345 | 3984481 / 3893060 | 4029043 / 3930280 |  |
| kem-18 LoongKEM | Loong256 | Reference_Implementation / reference | pass | 30 | 2.0283 / 1.99444 | 2.02075 / 2.00496 | 2.06268 / 2.03723 | 9127356 / 8974969 | 9093394 / 9022311 | 9282063 / 9167528 |  |
| kem-18 LoongKEM | Loong384 | Reference_Implementation / reference | pass | 30 | 6.09617 / 5.9371 | 6.08155 / 5.96975 | 6.07346 / 6.01044 | 27432756 / 26716968 | 27366957 / 26863877 | 27330550 / 27046969 |  |
| kem-18 LoongKEM | Loong512 | Reference_Implementation / reference | pass | 30 | 9.94941 / 9.65492 | 10.0219 / 9.825 | 10.0239 / 9.83502 | 44772363 / 43447127 | 45098388 / 44212500 | 45107638 / 44257592 |  |
| kem-19 Lore | Lore-SHAKE-L1 | Reference_Implementation / reference | pass | 30 | 0.0137457 / 0.0135625 | 0.0259222 / 0.025354 | 0.0328986 / 0.032625 | 61856 / 61031 | 116650 / 114093 | 148044 / 146813 |  |
| kem-19 Lore | Lore-SHAKE-L2 | Reference_Implementation / reference | pass | 30 | 0.0385374 / 0.0385 | 0.0591084 / 0.059209 | 0.0769861 / 0.0767085 | 173418 / 173250 | 265988 / 266441 | 346437 / 345188 |  |
| kem-19 Lore | Lore-SHAKE-L3 | Reference_Implementation / reference | pass | 30 | 0.079768 / 0.079313 | 0.108343 / 0.108063 | 0.130179 / 0.12975 | 358956 / 356909 | 487544 / 486281 | 585806 / 583875 |  |
| kem-19 Lore | Lore-SHAKE-L4 | Reference_Implementation / reference | pass | 30 | 0.139883 / 0.139708 | 0.195199 / 0.194208 | 0.234064 / 0.232875 | 629475 / 628688 | 878394 / 873938 | 1053287 / 1047938 |  |
| kem-19 Lore | Lore-SM3-L1 | Reference_Implementation / reference | pass | 30 | 0.0440071 / 0.043 | 0.0719278 / 0.069417 | 0.0837319 / 0.0791455 | 198032 / 193500 | 323675 / 312377 | 376794 / 356155 |  |
| kem-19 Lore | Lore-SM3-L2 | Reference_Implementation / reference | pass | 30 | 0.147513 / 0.144083 | 0.179253 / 0.178437 | 0.19019 / 0.189833 | 663806 / 648376 | 806637 / 802969 | 855856 / 854249 |  |
| kem-19 Lore | Lore-SM3-L3 | Reference_Implementation / reference | pass | 30 | 0.235131 / 0.232125 | 0.271946 / 0.264875 | 0.290074 / 0.287125 | 1058088 / 1044563 | 1223756 / 1191938 | 1305331 / 1292063 |  |
| kem-19 Lore | Lore-SM3-L4 | Reference_Implementation / reference | pass | 30 | 0.528801 / 0.522021 | 0.592179 / 0.582187 | 0.630025 / 0.62273 | 2379607 / 2349095 | 2664806 / 2619844 | 2835112 / 2802283 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-128 | Reference_Implementation / reference | pass | 30 | 2.84109 / 2.62192 | 3.71206 / 3.70148 | 3.86995 / 3.76654 | 12784906 / 11798624 | 16704281 / 16656656 | 17414756 / 16949437 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-192 | Reference_Implementation / reference | pass | 30 | 7.63284 / 7.61879 | 8.34514 / 8.2905 | 8.39819 / 8.35683 | 34347769 / 34284562 | 37553138 / 37307250 | 37791875 / 37605751 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-256 | Reference_Implementation / reference | pass | 30 | 16.2855 / 16.2105 | 18.6142 / 18.5445 | 18.735 / 18.5993 | 73284844 / 72947342 | 83764013 / 83450158 | 84307631 / 83697001 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-384 | Reference_Implementation / reference | pass | 30 | 36.8597 / 36.294 | 50.6932 / 50.2852 | 50.4132 / 50.434 | 165868669 / 163322813 | 228119212 / 226283436 | 226859200 / 226953189 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-512 | Reference_Implementation / reference | pass | 30 | 66.007 / 65.4556 | 66.2269 / 66.0837 | 66.7661 / 66.7185 | 297031587 / 294550218 | 298020894 / 297376499 | 300447600 / 300233158 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-128 | Reference_Implementation / reference | pass | 30 | 2.67003 / 2.66377 | 3.7342 / 3.73304 | 3.83711 / 3.78156 | 12015126 / 11986970 | 16803906 / 16798689 | 17267006 / 17017031 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-192 | Reference_Implementation / reference | pass | 30 | 7.64714 / 7.64646 | 8.37215 / 8.36648 | 8.4189 / 8.40383 | 34412137 / 34409061 | 37674663 / 37649156 | 37885057 / 37817251 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-256 | Reference_Implementation / reference | pass | 30 | 16.4904 / 16.4608 | 18.8031 / 18.7561 | 18.9847 / 18.9573 | 74206650 / 74073656 | 84613875 / 84402657 | 85431350 / 85307812 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-384 | Reference_Implementation / reference | pass | 30 | 37.4265 / 37.2631 | 45.7201 / 45.5522 | 46.3647 / 45.5812 | 168419432 / 167684063 | 205740262 / 204985031 | 208640938 / 205115346 |  |
| kem-20 MAMBA-Frost | MAMBA-Frost-CC-512 | Reference_Implementation / reference | pass | 30 | 71.9813 / 68.9988 | 65.1634 / 64.1286 | 70.4321 / 66.8405 | 323916019 / 310494470 | 293235100 / 288578624 | 316944544 / 300782437 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-128 | Reference_Implementation / reference | pass | 30 | 0.0215694 / 0.021375 | 0.0355041 / 0.035146 | 0.0408153 / 0.0404375 | 97062 / 96188 | 159768 / 158157 | 183669 / 181969 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-192 | Reference_Implementation / reference | pass | 30 | 0.043625 / 0.0434585 | 0.0624277 / 0.0621455 | 0.0686986 / 0.0684795 | 196313 / 195563 | 280925 / 279655 | 309144 / 308158 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-256 | Reference_Implementation / reference | pass | 30 | 0.0733277 / 0.072042 | 0.0973167 / 0.0940625 | 0.102401 / 0.10175 | 329975 / 324189 | 437925 / 423281 | 460806 / 457875 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-384 | Reference_Implementation / reference | pass | 30 | 0.196092 / 0.197542 | 0.267318 / 0.268875 | 0.242137 / 0.241063 | 882413 / 888937 | 1202931 / 1209938 | 1089619 / 1084784 |  |
| kem-21 MAMBA-Viper | MAMBA-Viper-512 | Reference_Implementation / reference | pass | 30 | 0.323379 / 0.324792 | 0.368994 / 0.368917 | 0.380204 / 0.376104 | 1455207 / 1461562 | 1660475 / 1660127 | 1710918 / 1692468 |  |
| kem-22 Mithril | Mithril-128 | Reference_Implementation / reference | pass | 30 | 0.0472278 / 0.04675 | 0.0514528 / 0.051042 | 0.0566222 / 0.056125 | 212525 / 210375 | 231537 / 229689 | 254800 / 252563 |  |
| kem-22 Mithril | Mithril-256 | Reference_Implementation / reference | pass | 30 | 0.115658 / 0.115459 | 0.132976 / 0.133375 | 0.156442 / 0.155522 | 520463 / 519563 | 598394 / 600185 | 703988 / 699847 |  |
| kem-22 Mithril | Mithril-512 | Reference_Implementation / reference | pass | 30 | 0.363179 / 0.366584 | 0.433186 / 0.438188 | 0.516858 / 0.515083 | 1634306 / 1649626 | 1949337 / 1971844 | 2325862 / 2317874 |  |
| kem-23 Mito | Mito-1-128 | Reference_Implementation / reference | pass | 30 | 1.49598 / 1.49519 | 2.48567 / 2.4811 | 3.47873 / 3.47675 | 6731919 / 6728344 | 11185494 / 11164970 | 15654294 / 15645375 |  |
| kem-23 Mito | Mito-1-256 | Reference_Implementation / reference | pass | 30 | 5.56706 / 5.17979 | 8.70869 / 8.61144 | 12.3679 / 12.0951 | 25051781 / 23309064 | 39189100 / 38751469 | 55655656 / 54427876 |  |
| kem-23 Mito | Mito-1-512 | Reference_Implementation / reference | pass | 30 | 27.5324 / 27.3474 | 46.407 / 45.9861 | 64.1421 / 64.0813 | 123895938 / 123063190 | 208831281 / 206937468 | 288639562 / 288365814 |  |
| kem-23 Mito | Mito-1-E-128 | Reference_Implementation / reference | pass | 30 | 1.37482 / 1.36919 | 2.2778 / 2.27167 | 3.20809 / 3.20642 | 6186681 / 6161346 | 10250119 / 10222502 | 14436406 / 14428874 |  |
| kem-23 Mito | Mito-1-E-256 | Reference_Implementation / reference | pass | 30 | 4.64073 / 4.63 | 7.77405 / 7.71546 | 10.8421 / 10.8248 | 20883306 / 20835002 | 34983206 / 34719563 | 48789269 / 48711659 |  |
| kem-23 Mito | Mito-1-E-512 | Reference_Implementation / reference | pass | 30 | 26.188 / 25.9977 | 43.5875 / 43.3615 | 60.893 / 60.7244 | 117846137 / 116989875 | 196143619 / 195126752 | 274018588 / 273259784 |  |
| kem-23 Mito | Mito-2-E-128 | Reference_Implementation / reference | pass | 30 | 2.28093 / 2.2821 | 3.27281 / 3.26873 | 4.32198 / 4.3154 | 10264206 / 10269468 | 14727656 / 14709281 | 19448919 / 19419282 |  |
| kem-23 Mito | Mito-2-E-256 | Reference_Implementation / reference | pass | 30 | 6.8759 / 6.86921 | 9.8834 / 9.87144 | 12.9933 / 12.9873 | 30941556 / 30911438 | 44475319 / 44421467 | 58470075 / 58442717 |  |
| kem-23 Mito | Mito-2-E-512 | Reference_Implementation / reference | pass | 30 | 40.5312 / 40.4182 | 61.4689 / 58.4551 | 76.9214 / 76.7338 | 182390219 / 181881936 | 276609850 / 263047781 | 346146506 / 345302156 |  |
| kem-24 MORNING-Scabbard | scabbard128 | Reference_Implementation / reference | pass | 30 | 0.0837736 / 0.0816035 | 0.0861667 / 0.0842295 | 0.094575 / 0.093208 | 376981 / 367216 | 387750 / 379033 | 425588 / 419436 |  |
| kem-24 MORNING-Scabbard | scabbard256 | Reference_Implementation / reference | pass | 30 | 0.158079 / 0.155479 | 0.188776 / 0.188167 | 0.160946 / 0.161438 | 711356 / 699658 | 849493 / 846749 | 724257 / 726471 |  |
| kem-24 MORNING-Scabbard | scabbard512 | Reference_Implementation / reference | pass | 30 | 0.41239 / 0.411417 | 0.446746 / 0.445396 | 0.44174 / 0.442437 | 1855756 / 1851377 | 2010357 / 2004282 | 1987831 / 1990969 |  |
| kem-25 NEV | NEV_1024_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.023368 / 0.0226665 | 0.0192348 / 0.0194165 | 0.0190626 / 0.01925 | 105156 / 101999 | 86556 / 87374 | 85782 / 86625 |  |
| kem-25 NEV | NEV_1024_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.0253374 / 0.0245415 | 0.0241528 / 0.0237705 | 0.0238139 / 0.022896 | 114018 / 110437 | 108688 / 106967 | 107163 / 103032 |  |
| kem-25 NEV | NEV_1024_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.0178347 / 0.0172705 | 0.0154805 / 0.01525 | 0.0206417 / 0.0202915 | 80256 / 77717 | 69662 / 68625 | 92888 / 91312 |  |
| kem-25 NEV | NEV_1024_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.0167707 / 0.0167495 | 0.0171584 / 0.017208 | 0.0183707 / 0.018354 | 75468 / 75373 | 77213 / 77436 | 82668 / 82593 |  |
| kem-25 NEV | NEV_2048_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.0553056 / 0.054583 | 0.0522098 / 0.051542 | 0.0473472 / 0.0467915 | 248875 / 245624 | 234944 / 231939 | 213063 / 210562 |  |
| kem-25 NEV | NEV_2048_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.0697598 / 0.0688125 | 0.0636903 / 0.063146 | 0.0545361 / 0.054208 | 313919 / 309656 | 286606 / 284157 | 245412 / 243936 |  |
| kem-25 NEV | NEV_2048_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.0554638 / 0.0551455 | 0.0387834 / 0.0385205 | 0.0498125 / 0.0489375 | 249587 / 248155 | 174525 / 173342 | 224156 / 220219 |  |
| kem-25 NEV | NEV_2048_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.0550278 / 0.0545835 | 0.0447361 / 0.044187 | 0.0423264 / 0.0419165 | 247625 / 245626 | 201313 / 198842 | 190469 / 188624 |  |
| kem-25 NEV | NEV_512_1409_ICCS | Reference_Implementation / reference | pass | 30 | 0.012518 / 0.012208 | 0.0104638 / 0.010229 | 0.00983613 / 0.009792 | 56331 / 54936 | 47087 / 46031 | 44263 / 44064 |  |
| kem-25 NEV | NEV_512_3329_ICCS | Reference_Implementation / reference | pass | 30 | 0.01875 / 0.0182295 | 0.0166639 / 0.0163125 | 0.0152972 / 0.0150205 | 84375 / 82033 | 74988 / 73406 | 68838 / 67592 |  |
| kem-25 NEV | NEV_512_769_C_ICCS | Reference_Implementation / reference | pass | 30 | 0.0105416 / 0.01025 | 0.00701943 / 0.006917 | 0.009043 / 0.009063 | 47437 / 46125 | 31587 / 31127 | 40694 / 40784 |  |
| kem-25 NEV | NEV_512_769_ICCS | Reference_Implementation / reference | pass | 30 | 0.00972917 / 0.0095835 | 0.00825133 / 0.007979 | 0.00832227 / 0.0082085 | 43781 / 43126 | 37131 / 35906 | 37450 / 36938 |  |
| kem-26 NSS-HQC | HQC-128 | Reference_Implementation / reference | pass | 30 | 6.60378 / 6.79769 | 12.6991 / 12.1959 | 31.0006 / 30.9644 | 29717025 / 30589592 | 57145844 / 54881624 | 139502656 / 139339595 |  |
| kem-26 NSS-HQC | HQC-256 | Reference_Implementation / reference | pass | 30 | 20.2743 / 20.1781 | 37.286 / 36.7922 | 74.4392 / 73.517 | 91234400 / 90801563 | 167786900 / 165564749 | 334976375 / 330826406 |  |
| kem-26 NSS-HQC | HQC-384 | Reference_Implementation / reference | pass | 30 | 69.071 / 68.6864 | 125.141 / 123.546 | 219.623 / 217.35 | 310819512 / 309088591 | 563132450 / 555957657 | 988303856 / 978075279 |  |
| kem-26 NSS-HQC | HQC-512 | Reference_Implementation / reference | pass | 16 | 164.624 / 162.395 | 298.121 / 294.341 | 498.284 / 493.744 | 740808457 / 730777124 | 1341545883 / 1324532624 | 2242276593 / 2221849406 |  |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-128 | Reference_Implementation / reference | pass | 30 | 0.0192666 / 0.0192915 | 0.0117903 / 0.011958 | 0.0105806 / 0.010625 | 86700 / 86812 | 53056 / 53811 | 47613 / 47813 |  |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-256 | Reference_Implementation / reference | pass | 30 | 0.0310417 / 0.0306255 | 0.0202735 / 0.0198125 | 0.0187945 / 0.0186875 | 139688 / 137815 | 91231 / 89156 | 84575 / 84094 |  |
| kem-27 NTRE Key Encapsulation Mechanism | NTRE-512 | Reference_Implementation / reference | pass | 30 | 0.0589819 / 0.0583545 | 0.0444792 / 0.0433125 | 0.0429111 / 0.042417 | 265418 / 262595 | 200156 / 194906 | 193100 / 190877 |  |
| kem-28 OAEP-NTRU | OAEP-NTRU-1296 | Reference_Implementation / reference | pass | 30 | 0.0662681 / 0.066375 | 0.0428944 / 0.0419165 | 0.0292791 / 0.028792 | 298207 / 298688 | 193025 / 188624 | 131756 / 129564 |  |
| kem-28 OAEP-NTRU | OAEP-NTRU-2592 | Reference_Implementation / reference | pass | 30 | 0.157278 / 0.156875 | 0.117651 / 0.11723 | 0.0924292 / 0.0938955 | 707750 / 705938 | 529431 / 527533 | 415932 / 422530 |  |
| kem-28 OAEP-NTRU | OAEP-NTRU-648 | Reference_Implementation / reference | pass | 30 | 0.028793 / 0.028562 | 0.0152556 / 0.015 | 0.0120541 / 0.011833 | 129569 / 128529 | 68650 / 67500 | 54244 / 53249 |  |
| kem-29 Polar-KEM | PolarKEM-128 | Reference_Implementation / reference | pass | 30 | 0.0215376 / 0.021417 | 0.0665777 / 0.065771 | 0.131863 / 0.130979 | 96919 / 96377 | 299600 / 295970 | 593381 / 589408 |  |
| kem-29 Polar-KEM | PolarKEM-256 | Reference_Implementation / reference | pass | 30 | 0.0424791 / 0.0413745 | 0.0852736 / 0.0823955 | 0.168635 / 0.166146 | 191156 / 186185 | 383731 / 370780 | 758856 / 747657 |  |
| kem-29 Polar-KEM | PolarKEM-512 | Reference_Implementation / reference | pass | 30 | 0.0812251 / 0.0804375 | 0.159462 / 0.158958 | 0.318497 / 0.322354 | 365513 / 361969 | 717581 / 715313 | 1433238 / 1450595 |  |
| kem-30 PolarLAC | POLARLAC-128 | Reference_Implementation / reference | pass | 30 | 0.0197514 / 0.019229 | 0.0247972 / 0.0242295 | 0.0305598 / 0.029979 | 88881 / 86531 | 111588 / 109033 | 137519 / 134906 |  |
| kem-30 PolarLAC | POLARLAC-256 | Reference_Implementation / reference | pass | 30 | 0.0364679 / 0.0363545 | 0.0498402 / 0.0500205 | 0.0620459 / 0.0624795 | 164106 / 163595 | 224281 / 225092 | 279207 / 281158 |  |
| kem-30 PolarLAC | POLARLAC-512 | Reference_Implementation / reference | pass | 30 | 0.121689 / 0.111479 | 0.152011 / 0.149562 | 0.184475 / 0.181375 | 547600 / 501658 | 684049 / 673031 | 830137 / 816185 |  |
| kem-30 PolarLAC | POLARLAC-512-Star | Reference_Implementation / reference | pass | 30 | 0.112825 / 0.111062 | 0.150075 / 0.148688 | 0.180197 / 0.181146 | 507712 / 499781 | 675338 / 669094 | 810887 / 815157 |  |
| kem-30 PolarLAC | POLARLAC-Light | Reference_Implementation / reference | pass | 30 | 0.0181 / 0.01775 | 0.0225262 / 0.021875 | 0.0284723 / 0.0272085 | 81450 / 79875 | 101368 / 98438 | 128125 / 122438 |  |
| kem-31 QIMEN-PIKE | NGCC-1 | Reference_Implementation / reference | pass | 30 | 50.8119 / 49.3676 | 16.7647 / 16.728 | 25.7614 / 25.6662 | 228653663 / 222154218 | 75441300 / 75276002 | 115926125 / 115497938 |  |
| kem-31 QIMEN-PIKE | NGCC-2 | Reference_Implementation / reference | pass | 30 | 197.445 / 190.505 | 63.457 / 63.2722 | 98.8444 / 98.4291 | 888500888 / 857272217 | 285556600 / 284725125 | 444799606 / 442930874 |  |
| kem-31 QIMEN-PIKE | NGCC-3 | Reference_Implementation / reference | pass | 6 | 1523.2 / 1576.56 | 531.395 / 528.874 | 811.93 / 811.408 | 6854399625 / 7094537249 | 2391275782 / 2379932627 | 3653684312 / 3651334218 |  |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM128 | Reference_Implementation / reference | pass | 3 | 6547.91 / 5759.1 | 2.89532 / 2.69196 | 792.023 / 789.132 | 29465588061 / 25915945685 | 13028937 / 12113811 | 3564105562 / 3551093622 |  |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM256 | Reference_Implementation / reference | pass | 3 | 29687.4 / 24975.7 | 7.04642 / 6.91425 | 4588.78 / 4373.39 | 133593240500 / 112390537122 | 31708873 / 31114125 | 20649491064 / 19680264941 |  |
| kem-32 Quasi-Cyclic Twisted McEliece Key Encapsulation Mechanism | QCTM512 | Reference_Implementation / reference | pass | 3 | 187077 / 141667 | 33.2111 / 32.2583 | 31189.8 / 31717.4 | 841844425438 / 637503504750 | 149449937 / 145162310 | 140353964187 / 142728269063 |  |
| kem-33 QUBE | qube-128 | Reference_Implementation / reference | pass | 30 | 0.0807348 / 0.0793125 | 0.0874014 / 0.0858955 | 0.141105 / 0.139771 | 363306 / 356906 | 393306 / 386530 | 634975 / 628970 |  |
| kem-33 QUBE | qube-192 | Reference_Implementation / reference | pass | 30 | 0.173571 / 0.173708 | 0.190448 / 0.186937 | 0.321857 / 0.321188 | 781069 / 781688 | 857018 / 841217 | 1448357 / 1445344 |  |
| kem-33 QUBE | qube-256 | Reference_Implementation / reference | pass | 30 | 0.366078 / 0.362479 | 0.372242 / 0.37125 | 0.645664 / 0.646 | 1647350 / 1631158 | 1675087 / 1670625 | 2905487 / 2907000 |  |
| kem-33 QUBE | qube-384 | Reference_Implementation / reference | pass | 30 | 0.860185 / 0.858271 | 0.880815 / 0.869395 | 1.52523 / 1.51329 | 3870831 / 3862222 | 3963669 / 3912280 | 6863531 / 6809812 |  |
| kem-33 QUBE | qube-512 | Reference_Implementation / reference | pass | 30 | 2.28404 / 2.26148 | 2.29857 / 2.26365 | 3.43833 / 3.39592 | 10278200 / 10176658 | 10343544 / 10186407 | 15472506 / 15281624 |  |
| kem-34 Rudraksh2 | lwekem128 | Reference_Implementation / reference | pass | 30 | 0.412432 / 0.395271 | 0.408456 / 0.394937 | 0.413596 / 0.397312 | 1855943 / 1778717 | 1838050 / 1777219 | 1861181 / 1787904 |  |
| kem-34 Rudraksh2 | lwekem256 | Reference_Implementation / reference | pass | 30 | 0.788811 / 0.771583 | 0.785161 / 0.768208 | 0.79735 / 0.780541 | 3549650 / 3472124 | 3533225 / 3456936 | 3588075 / 3512437 |  |
| kem-34 Rudraksh2 | lwekem512 | Reference_Implementation / reference | pass | 30 | 2.50822 / 2.48835 | 2.52249 / 2.49446 | 2.50605 / 2.49269 | 11286982 / 11197595 | 11351205 / 11225061 | 11277244 / 11217094 |  |
| kem-35 Scloud+ | Scloudplus-128-AES-packed10 | Reference_Implementation / reference | pass | 30 | 1.83322 / 1.82031 | 1.85802 / 1.84554 | 1.8614 / 1.84377 | 8249499 / 8191406 | 8361088 / 8304937 | 8376287 / 8296967 |  |
| kem-35 Scloud+ | Scloudplus-128-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 0.666512 / 0.667021 | 0.693576 / 0.69348 | 0.68096 / 0.679021 | 2999306 / 3001595 | 3121094 / 3120658 | 3064319 / 3055595 |  |
| kem-35 Scloud+ | Scloudplus-128-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 2.95914 / 2.90458 | 2.99246 / 2.93198 | 2.94683 / 2.90806 | 13316112 / 13070626 | 13466087 / 13193906 | 13260744 / 13086281 |  |
| kem-35 Scloud+ | Scloudplus-192-AES-packed10 | Reference_Implementation / reference | pass | 30 | 3.37236 / 3.3626 | 3.44988 / 3.43838 | 3.49474 / 3.45442 | 15175631 / 15131718 | 15524438 / 15472688 | 15726331 / 15544877 |  |
| kem-35 Scloud+ | Scloudplus-192-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 1.19094 / 1.18612 | 1.27072 / 1.26594 | 1.27854 / 1.27673 | 5359231 / 5337560 | 5718256 / 5696719 | 5753425 / 5745283 |  |
| kem-35 Scloud+ | Scloudplus-192-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 5.69656 / 5.43075 | 5.78146 / 5.55692 | 5.77487 / 5.58802 | 25634507 / 24438375 | 26016556 / 25006124 | 25986925 / 25146095 |  |
| kem-35 Scloud+ | Scloudplus-256-AES-packed10 | Reference_Implementation / reference | pass | 30 | 7.20212 / 7.20542 | 7.34673 / 7.36777 | 7.30353 / 7.27825 | 32409544 / 32424374 | 33060293 / 33154970 | 32865863 / 32752125 |  |
| kem-35 Scloud+ | Scloudplus-256-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 2.51956 / 2.50429 | 2.62522 / 2.6216 | 2.63298 / 2.6125 | 11338006 / 11269314 | 11813506 / 11797218 | 11848419 / 11756248 |  |
| kem-35 Scloud+ | Scloudplus-256-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 11.6981 / 11.4085 | 11.8195 / 11.5742 | 11.5972 / 11.5124 | 52641244 / 51338439 | 53187844 / 52083752 | 52187350 / 51805688 |  |
| kem-35 Scloud+ | Scloudplus-384-AES-packed10 | Reference_Implementation / reference | pass | 30 | 14.1235 / 14.1037 | 14.2484 / 14.2299 | 14.3663 / 14.3293 | 63555844 / 63466594 | 64117575 / 64034532 | 64648237 / 64482001 |  |
| kem-35 Scloud+ | Scloudplus-384-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 4.87303 / 4.87035 | 5.31419 / 5.24752 | 5.32967 / 5.31727 | 21928657 / 21916593 | 23913869 / 23613845 | 23983531 / 23927720 |  |
| kem-35 Scloud+ | Scloudplus-384-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 22.0969 / 21.9579 | 22.621 / 22.301 | 22.3871 / 22.1922 | 99436037 / 98810719 | 101794306 / 100354595 | 100741738 / 99864844 |  |
| kem-35 Scloud+ | Scloudplus-512-AES-packed10 | Reference_Implementation / reference | pass | 30 | 29.7292 / 29.6526 | 30.0978 / 30.0942 | 30.3084 / 30.2448 | 133781481 / 133436626 | 135440087 / 135424125 | 136387813 / 136101377 |  |
| kem-35 Scloud+ | Scloudplus-512-SHAKE-packed10 | Reference_Implementation / reference | pass | 30 | 10.4088 / 10.3528 | 10.8916 / 10.8421 | 10.9553 / 10.9418 | 46839500 / 46587656 | 49012000 / 48789657 | 49298681 / 49238156 |  |
| kem-35 Scloud+ | Scloudplus-512-SM3-packed10 | Reference_Implementation / reference | pass | 30 | 50.4215 / 50.4667 | 52.3098 / 52.1773 | 51.56 / 51.7464 | 226896919 / 227100281 | 235394313 / 234797999 | 232020207 / 232858874 |  |
| kem-36 TRIKE | TRIKE-2 | Reference_Implementation / reference | pass | 30 | 9.57404 / 9.45588 | 0.96801 / 0.966146 | 7.63955 / 7.58692 | 43083181 / 42551438 | 4356044 / 4347657 | 34377993 / 34141124 |  |
| kem-36 TRIKE | TRIKE-5 | Reference_Implementation / reference | pass | 30 | 73.4402 / 71.81 | 6.67178 / 6.62744 | 34.7543 / 34.1953 | 330480782 / 323145095 | 30023006 / 29823469 | 156394131 / 153879001 |  |
| kem-36 TRIKE | TRIKE-7 | Reference_Implementation / reference | pass | 30 | 80.0836 / 80.0789 | 7.09606 / 7.08596 | 93.8165 / 93.5819 | 360376350 / 360354935 | 31932256 / 31886813 | 422174187 / 421118622 |  |
| kem-36 TRIKE | TRIKE-9 | Reference_Implementation / reference | pass | 30 | 230.358 / 226.762 | 20.073 / 19.956 | 214.309 / 213.278 | 1036612531 / 1020426842 | 90328431 / 89802092 | 964390225 / 959751844 |  |
| kem-37 TriQ-KEM | TriQ-KEM-128 | Reference_Implementation / reference | pass | 30 | 0.545503 / 0.543188 | 1.03073 / 1.02887 | 1.53018 / 1.5345 | 2454763 / 2444344 | 4638288 / 4629938 | 6885812 / 6905250 |  |
| kem-37 TriQ-KEM | TriQ-KEM-256 | Reference_Implementation / reference | pass | 30 | 2.49647 / 2.49744 | 4.8929 / 4.90108 | 7.34551 / 7.32948 | 11234124 / 11238469 | 22018044 / 22054876 | 33054806 / 32982658 |  |
| kem-37 TriQ-KEM | TriQ-KEM-384 | Reference_Implementation / reference | pass | 30 | 5.91586 / 5.87998 | 11.6847 / 11.654 | 17.4899 / 17.4434 | 26621381 / 26459906 | 52581144 / 52443095 | 78704719 / 78495374 |  |
| kem-37 TriQ-KEM | TriQ-KEM-512 | Reference_Implementation / reference | pass | 30 | 12.8052 / 12.5973 | 24.8575 / 24.7847 | 37.1295 / 36.9335 | 57623575 / 56688001 | 111858756 / 111531094 | 167082569 / 166200750 |  |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-128 | Reference_Implementation / reference | pass | 30 | 169.836 / 169.954 | 0.100919 / 0.098667 | 316.919 / 315.79 | 764262875 / 764794031 | 454138 / 444002 | 1426135262 / 1421054249 |  |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-256 | Reference_Implementation / reference | pass | 4 | 1867.39 / 1526.47 | 0.29225 / 0.259292 | 2469.1 / 2454.49 | 8403268124 / 6869103842 | 1315125 / 1166812 | 11110937484 / 11045218406 |  |
| kem-38 UVW Key Encapsulation Mechanism | UVW-KEM-512 | Reference_Implementation / reference | pass | 3 | 10322.4 / 10245.6 | 2.50647 / 2.4925 | 15311.1 / 15371.2 | 46450991935 / 46105152935 | 11279125 / 11216250 | 68899733625 / 69170621252 |  |
| kem-39 Weaver | WeaverKEM-128 | Reference_Implementation / reference | pass | 30 | 0.112153 / 0.082417 | 0.12131 / 0.091166 | 0.140747 / 0.0957295 | 504687 / 370877 | 545894 / 410247 | 633362 / 430783 |  |
| kem-39 Weaver | WeaverKEM-256 | Reference_Implementation / reference | pass | 30 | 0.0968487 / 0.094979 | 0.110678 / 0.108771 | 0.116754 / 0.1165 | 435819 / 427406 | 498050 / 489470 | 525393 / 524250 |  |
| kem-39 Weaver | WeaverKEM-512 | Reference_Implementation / reference | pass | 30 | 0.326701 / 0.320646 | 0.383207 / 0.377959 | 0.399615 / 0.38975 | 1470156 / 1442907 | 1724431 / 1700813 | 1798269 / 1753875 |  |
| kem-40 YuanYang.KEM | yuanyang-1024 | Reference_Implementation / reference | pass | 30 | 0.131089 / 0.128188 | 0.0569013 / 0.056229 | 0.0845626 / 0.0842505 | 589900 / 576844 | 256056 / 253031 | 380532 / 379127 |  |
| kem-40 YuanYang.KEM | yuanyang-2048 | Reference_Implementation / reference | pass | 30 | 0.27338 / 0.264062 | 0.104779 / 0.104188 | 0.167345 / 0.165396 | 1230212 / 1188281 | 471506 / 468844 | 753050 / 744282 |  |
| kem-40 YuanYang.KEM | yuanyang-512 | Reference_Implementation / reference | pass | 30 | 0.0682973 / 0.066333 | 0.032328 / 0.032167 | 0.0453055 / 0.04525 | 307338 / 298499 | 145476 / 144752 | 203875 / 203625 |  |
| kem-41 ZEN | ZEN_128 | Reference_Implementation / reference | pass | 30 | 0.0152569 / 0.014875 | 0.016593 / 0.0159165 | 0.017918 / 0.0176875 | 68656 / 66938 | 74669 / 71624 | 80631 / 79594 |  |
| kem-41 ZEN | ZEN_256 | Reference_Implementation / reference | pass | 30 | 0.0304251 / 0.030021 | 0.0180362 / 0.018146 | 0.0244722 / 0.0241875 | 136913 / 135095 | 81163 / 81657 | 110125 / 108844 |  |
| kem-41 ZEN | ZEN_512 | Reference_Implementation / reference | pass | 30 | 0.0934583 / 0.0886255 | 0.0525236 / 0.051604 | 0.0710014 / 0.0703545 | 420562 / 398815 | 236356 / 232218 | 319506 / 316595 |  |

## Signatures (202 entries)

| Candidate | Parameter | Backend / API | Status | N | Key generation | Signing | Verification | Key generation cycles (estimated) | Signing cycles (estimated) | Verification cycles (estimated) | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|
| sign-01 Aigis-Sig+ | Aigis-sig1 | Reference_Implementation / reference | pass | 30 | 0.0800737 / 0.0797915 | 0.370297 / 0.276562 | 0.0685819 / 0.0662705 | 360332 / 359062 | 1666337 / 1244531 | 308618 / 298217 |  |
| sign-01 Aigis-Sig+ | Aigis-sig2 | Reference_Implementation / reference | pass | 30 | 0.242269 / 0.247292 | 0.618077 / 0.581354 | 0.235439 / 0.235708 | 1090212 / 1112814 | 2781344 / 2616095 | 1059475 / 1060688 |  |
| sign-01 Aigis-Sig+ | Aigis-sig3 | Reference_Implementation / reference | pass | 30 | 0.772776 / 0.759667 | 2.396 / 1.8379 | 0.786749 / 0.787104 | 3477494 / 3418499 | 10782006 / 8270530 | 3540369 / 3541970 |  |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-128 | Reference_Implementation / reference | pass | 30 | 0.0404903 / 0.0327085 | 0.126782 / 0.095125 | 0.0265111 / 0.025667 | 182206 / 147188 | 570519 / 428063 | 119300 / 115502 |  |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-256 | Reference_Implementation / reference | pass | 30 | 0.0802971 / 0.0676875 | 0.284617 / 0.295063 | 0.0566597 / 0.0583545 | 361337 / 304594 | 1280775 / 1327781 | 254969 / 262595 |  |
| sign-02 BIT: Bimodal Triangular distribution based lattice signatures | BiT-512 | Reference_Implementation / reference | pass | 30 | 0.208978 / 0.193125 | 0.532411 / 0.423375 | 0.15586 / 0.157104 | 940400 / 869063 | 2395850 / 1905188 | 701369 / 706968 |  |
| sign-03 CEDRUS+C | CEDRUSC-160f | Reference_Implementation / reference | pass | 30 | 1.73057 / 1.69252 | 63.7208 / 63.0729 | 1.90832 / 1.87823 | 7787581 / 7616345 | 286743432 / 283827940 | 8587444 / 8452031 |  |
| sign-03 CEDRUS+C | CEDRUSC-160s | Reference_Implementation / reference | pass | 14 | 73.8522 / 72.1341 | 1062.32 / 1058.63 | 2.63412 / 2.57879 | 332334710 / 324603468 | 4780439732 / 4763832750 | 11853535 / 11604564 |  |
| sign-03 CEDRUS+C | CEDRUSC-256f | Reference_Implementation / reference | pass | 30 | 5.74998 / 5.54306 | 153.19 / 151.786 | 2.56382 / 2.56138 | 25874925 / 24943779 | 689356981 / 683037844 | 11537207 / 11526190 |  |
| sign-03 CEDRUS+C | CEDRUSC-256s | Reference_Implementation / reference | pass | 9 | 116.385 / 116.225 | 1562.6 / 1557.51 | 4.27756 / 4.22142 | 523731542 / 523010628 | 7031677918 / 7008773252 | 19249042 / 18996372 |  |
| sign-03 CEDRUS+C | CEDRUSC-384f | Reference_Implementation / reference | pass | 9 | 84.451 / 82.6962 | 1581.15 / 1565.97 | 16.2711 / 15.9949 | 380029604 / 372132941 | 7115177876 / 7046876624 | 73220126 / 71976938 |  |
| sign-03 CEDRUS+C | CEDRUSC-384s | Reference_Implementation / reference | pass | 3 | 420.755 / 420.128 | 5807.37 / 5748.66 | 7.04103 / 6.74679 | 1893397625 / 1890575438 | 26133177437 / 25868978811 | 31684625 / 30360560 |  |
| sign-03 CEDRUS+C | CEDRUSC-512f | Reference_Implementation / reference | pass | 5 | 224.851 / 223.334 | 3118.34 / 3107.6 | 20.3057 / 20.1173 | 1011827550 / 1005003752 | 14032528724 / 13984179750 | 91375500 / 90527814 |  |
| sign-03 CEDRUS+C | CEDRUSC-512s | Reference_Implementation / reference | pass | 3 | 895.478 / 895.521 | 11010.1 / 11089.4 | 14.5707 / 14.4535 | 4029649061 / 4029845247 | 49545600499 / 49902419061 | 65568124 / 65040750 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-160f | Reference_Implementation / reference | pass | 30 | 1.95436 / 1.91225 | 72.937 / 71.4793 | 2.21125 / 2.17456 | 8794637 / 8605125 | 328216425 / 321656717 | 9950638 / 9785529 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-160s | Reference_Implementation / reference | pass | 15 | 64.6857 / 63.8798 | 951.485 / 949.259 | 2.39161 / 2.34762 | 291085850 / 287458875 | 4281680400 / 4271666252 | 10762250 / 10564313 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-256f | Reference_Implementation / reference | pass | 30 | 6.22686 / 6.19058 | 162.311 / 161.479 | 2.89636 / 2.9001 | 28020869 / 27857624 | 730398519 / 726656249 | 13033600 / 13050468 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-256s | Reference_Implementation / reference | pass | 10 | 94.5678 / 94.4654 | 1453.2 / 1451.85 | 3.61025 / 3.53473 | 425555064 / 425094282 | 6539417400 / 6533305499 | 16246106 / 15906281 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-384f | Reference_Implementation / reference | pass | 9 | 81.3795 / 80.0745 | 1569.37 / 1568.47 | 15.8758 / 15.5599 | 366207875 / 360335061 | 7062175959 / 7058128316 | 71440895 / 70019622 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-384s | Reference_Implementation / reference | pass | 3 | 511.294 / 511.692 | 5569.94 / 5572.4 | 8.52194 / 8.45513 | 2300822501 / 2302615499 | 25064713000 / 25075787625 | 38348749 / 38048063 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-512f | Reference_Implementation / reference | pass | 6 | 199.87 / 197.663 | 2627.72 / 2627.15 | 18.5012 / 18.2546 | 899415188 / 889484814 | 11824761124 / 11822185782 | 83255376 / 82145718 |  |
| sign-04 CEDRUSɑ | CEDRUSALPHA-512s | Reference_Implementation / reference | pass | 3 | 959.707 / 957.851 | 11105.2 / 11110.5 | 15.9986 / 16.1103 | 4318680750 / 4310331750 | 49973342876 / 49997151189 | 71993751 / 72496314 |  |
| sign-05 Chinith | sm4th_d3_128f_loose | Reference_Implementation / reference | pass | 8 | 0.0211664 / 0.0208955 | 708.412 / 707.797 | 690.052 / 690.366 | 95249 / 94030 | 3187852617 / 3185088656 | 3105236015 / 3106646532 |  |
| sign-05 Chinith | sm4th_d3_128f_tight | Reference_Implementation / reference | pass | 30 | 0.0219738 / 0.0212295 | 37.2815 / 37.3612 | 22.1438 / 22.134 | 98882 / 95533 | 167766649 / 168125436 | 99647194 / 99603000 |  |
| sign-05 Chinith | sm4th_d3_128s_loose | Reference_Implementation / reference | pass | 3 | 0.0221387 / 0.020875 | 5088.67 / 5103.63 | 5050.3 / 5032.01 | 99624 / 93938 | 22899022439 / 22966324502 | 22726330563 / 22644063752 |  |
| sign-05 Chinith | sm4th_d3_128s_tight | Reference_Implementation / reference | pass | 30 | 0.0233291 / 0.023104 | 72.8486 / 71.9454 | 55.6327 / 55.1942 | 104981 / 103968 | 327818706 / 323754469 | 250347162 / 248374125 |  |
| sign-05 Chinith | sm4th_em_d2_128f_loose | Reference_Implementation / reference | pass | 11 | 0.0204886 / 0.020416 | 487.253 / 486.78 | 479.972 / 479.636 | 92199 / 91872 | 2192638638 / 2190509627 | 2159873660 / 2158363688 |  |
| sign-05 Chinith | sm4th_em_d2_128f_tight | Reference_Implementation / reference | pass | 30 | 0.0220501 / 0.02075 | 5.55683 / 5.26746 | 5.1947 / 5.0876 | 99225 / 93375 | 25005756 / 23703561 | 23376156 / 22894218 |  |
| sign-05 Chinith | sm4th_em_d2_128s_loose | Reference_Implementation / reference | pass | 3 | 0.0227087 / 0.02275 | 3640.02 / 3666.58 | 3571.97 / 3574.22 | 102189 / 102375 | 16380086936 / 16499629310 | 16073886563 / 16084007627 |  |
| sign-05 Chinith | sm4th_em_d2_128s_tight | Reference_Implementation / reference | pass | 30 | 0.0216903 / 0.021 | 35.4603 / 34.952 | 34.2365 / 34.1393 | 97606 / 94500 | 159571406 / 157284000 | 154064287 / 153626999 |  |
| sign-05 Chinith | ublockith_d3_256f | Reference_Implementation / reference | pass | 30 | 0.00469583 / 0.0044585 | 26.0616 / 26.0058 | 27.9777 / 27.9373 | 21131 / 20063 | 117277056 / 117026156 | 125899782 / 125718001 |  |
| sign-05 Chinith | ublockith_d3_256s | Reference_Implementation / reference | pass | 30 | 0.00466533 / 0.0044165 | 140.892 / 139.487 | 141.217 / 141.067 | 20994 / 19874 | 634013688 / 627690470 | 635476837 / 634799718 |  |
| sign-05 Chinith | ublockith_em_d3_256f | Reference_Implementation / reference | pass | 30 | 0.00389167 / 0.003729 | 20.4697 / 20.4865 | 21.937 / 21.9614 | 17513 / 16781 | 92113538 / 92189158 | 98716532 / 98826469 |  |
| sign-05 Chinith | ublockith_em_d3_256s | Reference_Implementation / reference | pass | 30 | 0.0042791 / 0.0041665 | 117.466 / 117.33 | 116.88 / 116.704 | 19256 / 18749 | 528597744 / 527986782 | 525958294 / 525169314 |  |
| sign-05 Chinith | vistrutith_d3_512f | Reference_Implementation / reference | pass | 3 | 0.0177777 / 0.018 | 4886.84 / 4892.11 | 4842.84 / 4815.93 | 80000 / 81000 | 21990800438 / 22014504752 | 21792786938 / 21671689689 |  |
| sign-05 Chinith | vistrutith_d3_512s | Reference_Implementation / reference | pass | 3 | 0.0180417 / 0.01725 | 43437 / 42861 | 43849.7 / 43468.3 | 81188 / 77625 | 195466483002 / 192874335566 | 197323555001 / 195607316061 |  |
| sign-06 COMPASS-SIG | COMPASS-SIG-128 | Reference_Implementation / reference | pass | 30 | 0.191714 / 0.190083 | 0.379521 / 0.3315 | 0.183629 / 0.181667 | 862713 / 855376 | 1707844 / 1491752 | 826332 / 817499 |  |
| sign-06 COMPASS-SIG | COMPASS-SIG-256 | Reference_Implementation / reference | pass | 30 | 0.677583 / 0.667959 | 1.0059 / 0.889771 | 0.663764 / 0.663042 | 3049125 / 3005813 | 4526550 / 4003970 | 2986937 / 2983687 |  |
| sign-06 COMPASS-SIG | COMPASS-SIG-384 | Reference_Implementation / reference | pass | 30 | 0.50394 / 0.503562 | 0.996972 / 0.91748 | 0.461631 / 0.463584 | 2267731 / 2266029 | 4486375 / 4128658 | 2077338 / 2086126 |  |
| sign-06 COMPASS-SIG | COMPASS-SIG-512 | Reference_Implementation / reference | pass | 30 | 0.815265 / 0.798937 | 1.45862 / 1.32321 | 0.783464 / 0.765146 | 3668694 / 3595219 | 6563788 / 5954436 | 3525588 / 3443157 |  |
| sign-07 CS | CS-128 | Reference_Implementation / reference | pass | 30 | 0.0708722 / 0.0675835 | 0.647742 / 0.444291 | 0.0820708 / 0.080417 | 318925 / 304126 | 2914837 / 1999310 | 369318 / 361877 |  |
| sign-07 CS | CS-256 | Reference_Implementation / reference | pass | 30 | 0.106975 / 0.106479 | 1.77979 / 1.17687 | 0.152229 / 0.150625 | 481388 / 479156 | 8009069 / 5295938 | 685031 / 677810 |  |
| sign-07 CS | CS-512 | Reference_Implementation / reference | pass | 30 | 0.335097 / 0.327333 | 8.10653 / 6.66098 | 0.470138 / 0.463958 | 1507937 / 1473001 | 36479406 / 29974406 | 2115619 / 2087813 |  |
| sign-08 DARTS | DARTS128 | Reference_Implementation / reference | pass | 30 | 0.135082 / 0.111187 | 3.68028 / 2.37017 | 0.070939 / 0.0688335 | 607869 / 500344 | 16561256 / 10665749 | 319225 / 309751 |  |
| sign-08 DARTS | DARTS256 | Reference_Implementation / reference | pass | 30 | 0.218989 / 0.186417 | 8.46608 / 6.09713 | 0.152654 / 0.150688 | 985450 / 838874 | 38097381 / 27437063 | 686944 / 678094 |  |
| sign-08 DARTS | DARTS512 | Reference_Implementation / reference | pass | 30 | 0.364414 / 0.302354 | 10.4948 / 5.70017 | 0.254654 / 0.249729 | 1639862 / 1360593 | 47226588 / 25650749 | 1145944 / 1123783 |  |
| sign-09 DOVE | dove_classic_128 | Reference_Implementation / reference | pass | 30 | 7.16982 / 6.503 | 0.231153 / 0.215896 | 0.195875 / 0.188812 | 32264206 / 29263502 | 1040188 / 971532 | 881438 / 849656 |  |
| sign-09 DOVE | dove_classic_256 | Reference_Implementation / reference | pass | 30 | 130.656 / 129.973 | 2.18654 / 2.08044 | 1.41433 / 1.38992 | 587952606 / 584876342 | 9839431 / 9361969 | 6364475 / 6254624 |  |
| sign-09 DOVE | dove_classic_512 | Reference_Implementation / reference | pass | 6 | 2726.02 / 2721.31 | 22.5907 / 22.5552 | 16.1966 / 16.0929 | 12267068375 / 12245879063 | 101658031 / 101498533 | 72884563 / 72418032 |  |
| sign-09 DOVE | dove_pkc_skc_128 | Reference_Implementation / reference | pass | 30 | 4.9871 / 4.98706 | 1.93195 / 1.91967 | 1.0468 / 1.0296 | 22441938 / 22441784 | 8693794 / 8638502 | 4710594 / 4633220 |  |
| sign-09 DOVE | dove_pkc_skc_256 | Reference_Implementation / reference | pass | 30 | 113.239 / 113.017 | 27.4509 / 26.5214 | 10.4733 / 10.3953 | 509574632 / 508578658 | 123529037 / 119346282 | 47129857 / 46778814 |  |
| sign-09 DOVE | dove_pkc_skc_512 | Reference_Implementation / reference | pass | 5 | 2540.38 / 2539.04 | 379.404 / 377.14 | 117.695 / 117.216 | 11431726200 / 11425696313 | 1707316200 / 1697130563 | 529628925 / 527470502 |  |
| sign-10 Facto-DSA | Facto-DSA-128 | Reference_Implementation / reference | pass | 30 | 0.781767 / 0.786354 | 0.297753 / 0.209625 | 0.125933 / 0.124229 | 3517950 / 3538593 | 1339887 / 943310 | 566700 / 559031 |  |
| sign-10 Facto-DSA | Facto-DSA-256 | Reference_Implementation / reference | pass | 30 | 10.7033 / 10.6813 | 1.01104 / 0.778021 | 1.44786 / 1.40254 | 48164669 / 48065909 | 4549700 / 3501095 | 6515387 / 6311439 |  |
| sign-10 Facto-DSA | Facto-DSA-512 | Reference_Implementation / reference | pass | 30 | 238.26 / 237.014 | 6.14382 / 4.2281 | 17.6925 / 17.6603 | 1072170156 / 1066560842 | 27647169 / 19026470 | 79616231 / 79471406 |  |
| sign-11 FlexTree | Flextree-160f | Reference_Implementation / reference | pass | 30 | 1.84343 / 1.79629 | 77.5526 / 74.4104 | 1.98812 / 1.9609 | 8295413 / 8083314 | 348986637 / 334846688 | 8946531 / 8824030 |  |
| sign-11 FlexTree | Flextree-160s | Reference_Implementation / reference | pass | 14 | 75.9768 / 75.5853 | 1051.76 / 1050.96 | 2.7477 / 2.69481 | 341895669 / 340133906 | 4732912821 / 4729307814 | 12364647 / 12126654 |  |
| sign-11 FlexTree | Flextree-256f | Reference_Implementation / reference | pass | 30 | 5.88145 / 5.6991 | 122.356 / 122.217 | 3.3601 / 3.13577 | 26466519 / 25645968 | 550601356 / 549976687 | 15120437 / 14110970 |  |
| sign-11 FlexTree | Flextree-256s | Reference_Implementation / reference | pass | 13 | 61.1454 / 60.6091 | 1138.08 / 1136.63 | 4.87204 / 4.82467 | 275154245 / 272740874 | 5121343096 / 5114826752 | 21924173 / 21710997 |  |
| sign-11 FlexTree | Flextree-384f | Reference_Implementation / reference | pass | 9 | 84.6936 / 83.2658 | 1586.3 / 1589.97 | 16.4109 / 15.9751 | 381121354 / 374696249 | 7138335854 / 7154843625 | 73849167 / 71888063 |  |
| sign-11 FlexTree | Flextree-384s | Reference_Implementation / reference | pass | 3 | 412.71 / 413.22 | 5681.56 / 5702.79 | 6.94425 / 6.89683 | 1857193812 / 1859491499 | 25567038312 / 25662551436 | 31249125 / 31035749 |  |
| sign-11 FlexTree | Flextree-512f | Reference_Implementation / reference | pass | 5 | 224.145 / 221.704 | 3147.81 / 3149.25 | 20.4022 / 20.0164 | 1008650439 / 997668563 | 14165148864 / 14171639625 | 91810124 / 90073688 |  |
| sign-11 FlexTree | Flextree-512s | Reference_Implementation / reference | pass | 3 | 892.696 / 892.963 | 10863.3 / 10822.8 | 14.7361 / 14.7099 | 4017130811 / 4018332749 | 48884943438 / 48702420000 | 66312251 / 66194627 |  |
| sign-12 Galas Signature Scheme | Galas-160F | Reference_Implementation / reference | pass | 22 | 3.60172 / 3.59621 | 310.015 / 309.835 | 195.766 / 195.754 | 16207747 / 16182938 | 1395068736 / 1394255718 | 880947417 / 880891407 |  |
| sign-12 Galas Signature Scheme | Galas-160S | Reference_Implementation / reference | pass | 17 | 3.58568 / 3.56983 | 391.741 / 385.047 | 267.669 / 266.738 | 16135576 / 16064249 | 1762835063 / 1732711878 | 1204508437 / 1200319124 |  |
| sign-12 Galas Signature Scheme | Galas-256F | Reference_Implementation / reference | pass | 6 | 9.29773 / 9.321 | 1276.64 / 1270.61 | 804.574 / 801.419 | 41839782 / 41944500 | 5744902218 / 5717767311 | 3620581469 / 3606386252 |  |
| sign-12 Galas Signature Scheme | Galas-256S | Reference_Implementation / reference | pass | 4 | 9.21411 / 9.18567 | 1851.86 / 1841.73 | 1372.88 / 1374.26 | 41463516 / 41335502 | 8333355844 / 8287775906 | 6177948938 / 6184173564 |  |
| sign-12 Galas Signature Scheme | Galas-384F | Reference_Implementation / reference | pass | 3 | 21.9932 / 21.9916 | 4634.96 / 4636.53 | 2927.86 / 2909.23 | 98969373 / 98962124 | 20857321124 / 20864368872 | 13175391750 / 13091534622 |  |
| sign-12 Galas Signature Scheme | Galas-384S | Reference_Implementation / reference | pass | 3 | 21.8787 / 21.9197 | 5833.56 / 5833.46 | 4137.81 / 4111.76 | 98454063 / 98638686 | 26251011062 / 26250580125 | 18620141126 / 18502941938 |  |
| sign-12 Galas Signature Scheme | Galas-512F | Reference_Implementation / reference | pass | 3 | 40.458 / 40.4315 | 11804.5 / 11789.1 | 7175.6 / 7178.03 | 182060937 / 181941561 | 53120114376 / 53050745628 | 32290210000 / 32301130316 |  |
| sign-12 Galas Signature Scheme | Galas-512S | Reference_Implementation / reference | pass | 3 | 42.1251 / 42.3177 | 14754.9 / 14593.8 | 9934.09 / 9954 | 189562811 / 190429686 | 66397081688 / 65672241377 | 44703400062 / 44792991563 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall128f | Reference_Implementation / reference | pass | 30 | 0.821354 / 0.713187 | 10.9692 / 10.9334 | 8.81012 / 8.82508 | 3696094 / 3209342 | 49361506 / 49200188 | 39645550 / 39712876 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall128s | Reference_Implementation / reference | pass | 30 | 0.824419 / 0.703104 | 58.6027 / 57.3343 | 51.7916 / 51.4261 | 3709887 / 3163968 | 263711925 / 258004217 | 233062381 / 231417281 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall192f | Reference_Implementation / reference | pass | 30 | 2.22666 / 1.57248 | 34.4736 / 33.7983 | 26.2973 / 26.0732 | 10019987 / 7076156 | 155131319 / 152092220 | 118337656 / 117329436 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall192s | Reference_Implementation / reference | pass | 27 | 1.80878 / 1.48792 | 194.629 / 191.894 | 184.337 / 183.387 | 8139520 / 6695627 | 875828416 / 863524877 | 829517507 / 825240938 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall256f | Reference_Implementation / reference | pass | 30 | 4.7504 / 4.23567 | 76.9249 / 77.0096 | 56.7211 / 56.6776 | 21376794 / 19060499 | 346162063 / 346543315 | 255245119 / 255049405 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall256s | Reference_Implementation / reference | pass | 16 | 4.38183 / 3.61269 | 342.153 / 341.952 | 321.51 / 321.216 | 19718214 / 16257094 | 1539689883 / 1538785874 | 1446796863 / 1445470310 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall512f | Reference_Implementation / reference | pass | 10 | 16.049 / 11.2548 | 688.078 / 686.358 | 456.06 / 457.364 | 72220312 / 50646467 | 3096351450 / 3088609405 | 2052268237 / 2058139780 |  |
| sign-13 GreatWall Signature Algorithm | GreatWall512s | Reference_Implementation / reference | pass | 3 | 5.58749 / 4.20362 | 2411.31 / 2412.69 | 2202.23 / 2209.73 | 25143688 / 18916313 | 10850899563 / 10857093003 | 9910036000 / 9943798689 |  |
| sign-14 Lynxer | Lynxer-160f | Reference_Implementation / reference | pass | 30 | 3.25522 / 3.15344 | 59.6638 / 57.1809 | 50.9516 / 50.1184 | 14648475 / 14190469 | 268487075 / 257314032 | 229282275 / 225532780 |  |
| sign-14 Lynxer | Lynxer-160s | Reference_Implementation / reference | pass | 13 | 3.2129 / 3.19979 | 417.25 / 415.528 | 406.842 / 403.96 | 14458054 / 14399064 | 1877623457 / 1869875438 | 1830788971 / 1817820752 |  |
| sign-14 Lynxer | Lynxer-256f | Reference_Implementation / reference | pass | 30 | 22.3156 / 22.2202 | 179.415 / 178.902 | 133.743 / 133.079 | 100420069 / 99990844 | 807369593 / 805060874 | 601842493 / 598853252 |  |
| sign-14 Lynxer | Lynxer-256s | Reference_Implementation / reference | pass | 5 | 22.0559 / 22.2355 | 1186.41 / 1187.96 | 1153.71 / 1136.54 | 99251588 / 100059561 | 5338846238 / 5345802752 | 5191689488 / 5114444999 |  |
| sign-14 Lynxer | Lynxer-384f | Reference_Implementation / reference | pass | 10 | 93.6017 / 93.3349 | 620.538 / 617.024 | 426.117 / 425.612 | 421207743 / 420007124 | 2792422951 / 2776609782 | 1917524962 / 1915253813 |  |
| sign-14 Lynxer | Lynxer-384s | Reference_Implementation / reference | pass | 3 | 91.3098 / 91.1169 | 3390.78 / 3365.69 | 3184.95 / 3189.42 | 410894124 / 410025938 | 15258497814 / 15145599753 | 14332259188 / 14352373877 |  |
| sign-14 Lynxer | Lynxer-512f | Reference_Implementation / reference | pass | 9 | 270.306 / 266.516 | 848.752 / 847.566 | 323.182 / 319.857 | 1216376792 / 1199321627 | 3819385166 / 3814047000 | 1454319937 / 1439357436 |  |
| sign-14 Lynxer | Lynxer-512s | Reference_Implementation / reference | pass | 6 | 271.03 / 271.221 | 1281.4 / 1263.08 | 681.547 / 681.851 | 1219635532 / 1220496566 | 5766308469 / 5683858688 | 3066961281 / 3068330623 |  |
| sign-15 MORNING-ATLAS | lwrdsa128 | Reference_Implementation / reference | pass | 30 | 0.333665 / 0.333729 | 0.961735 / 0.72377 | 0.352789 / 0.346 | 1501494 / 1501781 | 4327806 / 3256967 | 1587550 / 1557000 |  |
| sign-15 MORNING-ATLAS | lwrdsa192 | Reference_Implementation / reference | pass | 30 | 0.808742 / 0.795166 | 1.69149 / 1.33342 | 0.850563 / 0.830208 | 3639337 / 3578249 | 7611725 / 6000374 | 3827531 / 3735938 |  |
| sign-15 MORNING-ATLAS | lwrdsa256 | Reference_Implementation / reference | pass | 30 | 0.496067 / 0.495188 | 1.38642 / 1.08619 | 0.516314 / 0.508521 | 2232300 / 2228344 | 6238875 / 4887842 | 2323413 / 2288345 |  |
| sign-15 MORNING-ATLAS | lwrdsa512 | Reference_Implementation / reference | pass | 30 | 1.40045 / 1.36481 | 3.12924 / 2.67902 | 1.46598 / 1.43406 | 6302006 / 6141656 | 14081575 / 12055592 | 6596900 / 6453281 |  |
| sign-16 Octarine | Octarine-128 | Reference_Implementation / reference | pass | 30 | 0.116883 / 0.115687 | 0.321008 / 0.223479 | 0.137314 / 0.138208 | 525975 / 520594 | 1444537 / 1005656 | 617913 / 621936 |  |
| sign-16 Octarine | Octarine-256 | Reference_Implementation / reference | pass | 30 | 0.210517 / 0.208063 | 0.611025 / 0.414229 | 0.263035 / 0.262458 | 947325 / 936281 | 2749612 / 1864033 | 1183656 / 1181061 |  |
| sign-16 Octarine | Octarine-512 | Reference_Implementation / reference | pass | 30 | 0.565517 / 0.566 | 2.57934 / 2.16138 | 0.683387 / 0.674208 | 2544825 / 2547000 | 11607025 / 9726188 | 3075244 / 3033938 |  |
| sign-17 OPS Digital Signature Algorithm | OPSsig-128 | Reference_Implementation / reference | pass | 30 | 0.315424 / 0.310333 | 0.360418 / 0.3415 | 0.30079 / 0.296374 | 1419406 / 1396499 | 1621881 / 1536750 | 1353556 / 1333685 |  |
| sign-17 OPS Digital Signature Algorithm | OPSsig-256 | Reference_Implementation / reference | pass | 30 | 0.503276 / 0.505229 | 0.639353 / 0.54548 | 0.48572 / 0.479166 | 2264743 / 2273533 | 2877088 / 2454658 | 2185738 / 2156249 |  |
| sign-17 OPS Digital Signature Algorithm | OPSsig-512 | Reference_Implementation / reference | pass | 30 | 1.0059 / 0.998854 | 1.47205 / 1.22477 | 0.976189 / 0.96227 | 4526556 / 4494841 | 6624231 / 5511470 | 4392850 / 4330217 |  |
| sign-18 Origami | Origami-128 | Reference_Implementation / reference | pass | 30 | 0.33831 / 0.328646 | 4.24682 / 3.84019 | 3.62971 / 3.54637 | 1522394 / 1478905 | 19110675 / 17280844 | 16333675 / 15958688 |  |
| sign-18 Origami | Origami-256 | Reference_Implementation / reference | pass | 90 | 11.2027 / 11.0287 | 927.484 / 202.14 | 195.109 / 193.903 | 50412021 / 49629094 | 4173676852 / 909628220 | 877988996 / 872564436 |  |
| sign-18 Origami | Origami-384 | Reference_Implementation / reference | pass | 6 | 38.7132 / 38.6493 | 980.67 / 969.007 | 920.843 / 921.239 | 174209376 / 173921720 | 4413015188 / 4360531500 | 4143792344 / 4145577469 |  |
| sign-18 Origami | Origami-512 | Reference_Implementation / reference | pass | 3 | 65.9636 / 64.6438 | 1817.92 / 1764.4 | 1722.98 / 1718.72 | 296836001 / 290897253 | 8180631375 / 7939810688 | 7753387563 / 7734222936 |  |
| sign-19 Phoenix | Phoenix-SHAKE-128f | Reference_Implementation / reference | pass | 30 | 1.45631 / 1.44985 | 28.1096 / 28.0082 | 0.798313 / 0.786438 | 6553413 / 6524343 | 126493331 / 126036938 | 3592406 / 3538969 |  |
| sign-19 Phoenix | Phoenix-SHAKE-128s | Reference_Implementation / reference | pass | 27 | 48.1135 / 48.0066 | 505.977 / 496.207 | 1.93478 / 1.90046 | 216510548 / 216029813 | 2276895000 / 2232930186 | 8706521 / 8552066 |  |
| sign-19 Phoenix | Phoenix-SHAKE-192f | Reference_Implementation / reference | pass | 30 | 2.242 / 2.19004 | 43.7568 / 43.2091 | 1.2231 / 1.18227 | 10089019 / 9855187 | 196905775 / 194440781 | 5503931 / 5320220 |  |
| sign-19 Phoenix | Phoenix-SHAKE-192s | Reference_Implementation / reference | pass | 16 | 81.7836 / 81.8723 | 855.678 / 846.93 | 2.95393 / 2.9295 | 368025985 / 368425406 | 3850548984 / 3811184345 | 13292672 / 13182750 |  |
| sign-19 Phoenix | Phoenix-SHAKE-256f | Reference_Implementation / reference | pass | 30 | 4.56559 / 4.55235 | 89.0444 / 88.5018 | 2.40884 / 2.39804 | 20545150 / 20485593 | 400699713 / 398257875 | 10839782 / 10791187 |  |
| sign-19 Phoenix | Phoenix-SHAKE-256s | Reference_Implementation / reference | pass | 18 | 60.3854 / 60.0324 | 804.271 / 792.64 | 5.26873 / 5.2234 | 271734313 / 270145969 | 3619217875 / 3566878502 | 23709291 / 23505282 |  |
| sign-19 Phoenix | Phoenix-SHAKE-384f | Reference_Implementation / reference | pass | 30 | 10.9119 / 10.867 | 340.221 / 340.198 | 6.0314 / 6.03862 | 49103431 / 48901687 | 1530993137 / 1530889405 | 27141300 / 27173813 |  |
| sign-19 Phoenix | Phoenix-SHAKE-384s | Reference_Implementation / reference | pass | 10 | 107.131 / 107.198 | 1490.8 / 1487.95 | 9.46839 / 9.46623 | 482090887 / 482390435 | 6708604126 / 6695784187 | 42607744 / 42598033 |  |
| sign-19 Phoenix | Phoenix-SHAKE-512f | Reference_Implementation / reference | pass | 17 | 36.8592 / 36.8418 | 844.338 / 837.973 | 19.8194 / 19.8101 | 165866438 / 165788253 | 3799518817 / 3770878874 | 89187109 / 89145563 |  |
| sign-19 Phoenix | Phoenix-SHAKE-512s | Reference_Implementation / reference | pass | 4 | 383.959 / 382.391 | 3553.12 / 3508.39 | 6.27385 / 6.27842 | 1727814844 / 1720758938 | 15989056733 / 15787755000 | 28232344 / 28252877 |  |
| sign-19 Phoenix | Phoenix-SM3-128f | Reference_Implementation / reference | pass | 30 | 1.47826 / 1.45294 | 30.0955 / 29.8259 | 0.839743 / 0.820604 | 6652150 / 6538219 | 135429582 / 134216627 | 3778843 / 3692718 |  |
| sign-19 Phoenix | Phoenix-SM3-128s | Reference_Implementation / reference | pass | 25 | 48.0156 / 47.463 | 559.116 / 550.931 | 1.93636 / 1.89771 | 216070215 / 213583316 | 2516020965 / 2479190252 | 8713605 / 8539686 |  |
| sign-19 Phoenix | Phoenix-SM3-192f | Reference_Implementation / reference | pass | 30 | 3.88722 / 3.87669 | 76.9297 / 77.0748 | 2.04317 / 2.00731 | 17492506 / 17445094 | 346183800 / 346836470 | 9194263 / 9032906 |  |
| sign-19 Phoenix | Phoenix-SM3-192s | Reference_Implementation / reference | pass | 10 | 143.924 / 143.879 | 1496.05 / 1491.96 | 5.051 / 5.05977 | 647659143 / 647454375 | 6732235256 / 6713830877 | 22729482 / 22768972 |  |
| sign-19 Phoenix | Phoenix-SM3-256f | Reference_Implementation / reference | pass | 30 | 7.83219 / 7.74502 | 152.433 / 152.027 | 4.03398 / 3.95896 | 35244850 / 34852592 | 685948450 / 684119342 | 18152932 / 17815313 |  |
| sign-19 Phoenix | Phoenix-SM3-256s | Reference_Implementation / reference | pass | 11 | 103.377 / 103.142 | 1354.83 / 1335.39 | 8.97458 / 8.91408 | 465195750 / 464141066 | 6096749864 / 6009256310 | 40385608 / 40113374 |  |
| sign-19 Phoenix | Phoenix-SM3-384f | Reference_Implementation / reference | restricted | 0 | — | — | — | — | — | — | Official parameters restricted |
| sign-19 Phoenix | Phoenix-SM3-384f(experimental) | Reference_Implementation / reference | pass | 13 | 42.6731 / 42.5931 | 1173.61 / 1174.68 | 22.8605 / 22.5385 | 192029062 / 191668878 | 5281223323 / 5286062813 | 102872149 / 101423439 | Experimental parameters |
| sign-19 Phoenix | Phoenix-SM3-384s | Reference_Implementation / reference | restricted | 0 | — | — | — | — | — | — | Official parameters restricted |
| sign-19 Phoenix | Phoenix-SM3-384s(experimental) | Reference_Implementation / reference | pass | 3 | 422.971 / 425.283 | 5544.1 / 5554.91 | 36.017 / 36.0718 | 1903368124 / 1913773127 | 24948436938 / 24997083377 | 162076374 / 162323249 | Experimental parameters |
| sign-19 Phoenix | Phoenix-SM3-512f | Reference_Implementation / reference | restricted | 0 | — | — | — | — | — | — | Official parameters restricted |
| sign-19 Phoenix | Phoenix-SM3-512f(experimental) | Reference_Implementation / reference | pass | 8 | 85.2712 / 85.016 | 1935.38 / 1907.68 | 46.1857 / 45.662 | 383720578 / 382571998 | 8709201539 / 8584542470 | 207835500 / 205479095 | Experimental parameters |
| sign-19 Phoenix | Phoenix-SM3-512s | Reference_Implementation / reference | restricted | 0 | — | — | — | — | — | — | Official parameters restricted |
| sign-19 Phoenix | Phoenix-SM3-512s(experimental) | Reference_Implementation / reference | pass | 3 | 879.86 / 884.25 | 8004.98 / 7943.48 | 14.2622 / 14.2928 | 3959368187 / 3979125000 | 36022390500 / 35745668627 | 64179750 / 64317749 | Experimental parameters |
| sign-20 Qing Luan | QingLuan-128 | Reference_Implementation / reference | pass | 30 | 0.0406819 / 0.0401665 | 2.46349 / 2.4684 | 1.09161 / 1.09606 | 183069 / 180749 | 11085725 / 11107780 | 4912263 / 4932281 |  |
| sign-20 Qing Luan | QingLuan-256 | Reference_Implementation / reference | pass | 30 | 0.222347 / 0.217771 | 14.6224 / 14.5411 | 6.38377 / 6.31187 | 1000562 / 979967 | 65800925 / 65434781 | 28726975 / 28403438 |  |
| sign-20 Qing Luan | QingLuan-384 | Reference_Implementation / reference | pass | 30 | 0.489729 / 0.477334 | 36.373 / 36.3599 | 16.0761 / 15.9618 | 2203782 / 2148003 | 163678456 / 163619343 | 72342394 / 71827875 |  |
| sign-20 Qing Luan | QingLuan-512 | Reference_Implementation / reference | pass | 30 | 1.17183 / 1.15315 | 85.2758 / 85.3254 | 37.1958 / 37.0763 | 5273244 / 5189155 | 383740937 / 383964095 | 167381219 / 166843409 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-160f | Reference_Implementation / reference | pass | 30 | 1.76704 / 1.75848 | 70.1205 / 67.7889 | 64.3666 / 63.9635 | 7951675 / 7913156 | 315542306 / 305050219 | 289649774 / 287835937 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-160s | Reference_Implementation / reference | pass | 10 | 1.80972 / 1.77552 | 504.819 / 503.499 | 496.286 / 495.869 | 8143762 / 7989842 | 2271686081 / 2265746252 | 2233285801 / 2231411627 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-256f | Reference_Implementation / reference | pass | 30 | 4.15558 / 4.10148 | 157.171 / 156.572 | 149.473 / 149.042 | 18700094 / 18456656 | 707271000 / 704574000 | 672628606 / 670690028 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-256s | Reference_Implementation / reference | pass | 4 | 4.09137 / 4.0874 | 1428.8 / 1429.11 | 1420.25 / 1419.64 | 18411186 / 18393280 | 6429580031 / 6430993502 | 6391102593 / 6388358344 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-384f | Reference_Implementation / reference | pass | 12 | 10.3626 / 10.1488 | 439.985 / 439.844 | 420.046 / 419.06 | 46631656 / 45669470 | 1979930751 / 1979298563 | 1890205390 / 1885771406 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-384s | Reference_Implementation / reference | pass | 3 | 10.2025 / 10.0702 | 3842.53 / 3811.5 | 3789.26 / 3786.22 | 45911062 / 45316125 | 17291382750 / 17151760125 | 17051680562 / 17038008185 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-512f | Reference_Implementation / reference | pass | 30 | 18.128 / 17.8438 | 126.721 / 126.532 | 107.26 / 104.049 | 81575950 / 80297159 | 570243981 / 569392594 | 482671981 / 468219375 |  |
| sign-21 ReSolveD-ɑ | ReSolveD-alpha-512s | Reference_Implementation / reference | pass | 9 | 18.247 / 18.157 | 600.642 / 580.8 | 529.155 / 526.708 | 82111625 / 81706500 | 2702888896 / 2613602061 | 2381195271 / 2370187872 |  |
| sign-22 Rhyme | Rhyme-SHAKE-128 | Reference_Implementation / reference | pass | 30 | 104.886 / 99.5494 | 0.332568 / 0.237063 | 0.0688916 / 0.0683335 | 471989013 / 447972377 | 1496556 / 1066781 | 310012 / 307501 |  |
| sign-22 Rhyme | Rhyme-SHAKE-256 | Reference_Implementation / reference | pass | 30 | 341.345 / 126.282 | 0.600379 / 0.466417 | 0.123465 / 0.107666 | 1536052694 / 568268343 | 2701707 / 2098874 | 555593 / 484499 |  |
| sign-22 Rhyme | Rhyme-SHAKE-384 | Reference_Implementation / reference | pass | 16 | 983.776 / 650.875 | 1.01852 / 0.890417 | 0.14487 / 0.142417 | 4426990395 / 2928939095 | 4583332 / 4006877 | 651914 / 640874 |  |
| sign-22 Rhyme | Rhyme-SHAKE-512 | Reference_Implementation / reference | pass | 15 | 1147.9 / 442.982 | 1.27023 / 1.33638 | 0.182581 / 0.176208 | 5165563299 / 1993417128 | 5716050 / 6013688 | 821613 / 792936 |  |
| sign-22 Rhyme | Rhyme-SM3-128 | Reference_Implementation / reference | pass | 30 | 68.3146 / 39.3374 | 1.53704 / 1.12006 | 0.0921097 / 0.0885 | 307415706 / 177018282 | 6916694 / 5040281 | 414494 / 398250 |  |
| sign-22 Rhyme | Rhyme-SM3-256 | Reference_Implementation / reference | pass | 30 | 283.597 / 124.568 | 3.26425 / 2.00325 | 0.170235 / 0.166313 | 1276188250 / 560556189 | 14689137 / 9014627 | 766057 / 748406 |  |
| sign-22 Rhyme | Rhyme-SM3-384 | Reference_Implementation / reference | pass | 20 | 776.141 / 270.852 | 4.20095 / 2.85721 | 0.255387 / 0.248958 | 3492635400 / 1218832967 | 18904257 / 12857438 | 1149243 / 1120311 |  |
| sign-22 Rhyme | Rhyme-SM3-512 | Reference_Implementation / reference | pass | 14 | 1084.71 / 389.237 | 6.07098 / 4.10423 | 0.312753 / 0.312604 | 4881210991 / 1751567155 | 27319393 / 18469031 | 1407388 / 1406718 |  |
| sign-23 Shuttle | SHUTTLE-128 | Reference_Implementation / reference | pass | 30 | 1.17942 / 0.790145 | 0.535647 / 0.530396 | 0.145146 / 0.142771 | 5307375 / 3555655 | 2410413 / 2386780 | 653156 / 642472 |  |
| sign-23 Shuttle | SHUTTLE-256 | Reference_Implementation / reference | pass | 30 | 1.14656 / 1.09027 | 0.838864 / 0.82625 | 0.194908 / 0.193958 | 5159507 / 4906217 | 3774888 / 3718125 | 877087 / 872811 |  |
| sign-23 Shuttle | SHUTTLE-512 | Reference_Implementation / reference | pass | 30 | 3.10987 / 2.15498 | 1.65859 / 1.62779 | 0.360153 / 0.354229 | 13994394 / 9697408 | 7463675 / 7325062 | 1620687 / 1594031 |  |
| sign-24 Sigurd | Sigurd-128 | Reference_Implementation / reference | pass | 30 | 3.61372 / 3.61277 | 5.79702 / 5.77963 | 2.00975 / 1.98625 | 16261757 / 16257472 | 26086600 / 26008313 | 9043856 / 8938125 |  |
| sign-24 Sigurd | Sigurd-256 | Reference_Implementation / reference | pass | 30 | 18.881 / 18.9384 | 46.8854 / 45.0423 | 13.5514 / 13.2654 | 84964394 / 85222877 | 210984462 / 202690220 | 60981256 / 59694282 |  |
| sign-24 Sigurd | Sigurd-512 | Reference_Implementation / reference | pass | 23 | 93.7063 / 93.1348 | 383.608 / 381.839 | 108.971 / 107.485 | 421678215 / 419106564 | 1726234631 / 1718276625 | 490371465 / 483683247 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-eff_compressed | Reference_Implementation / reference | pass | 30 | 5.08897 / 4.98552 | 17.0404 / 16.7608 | 3.41606 / 3.40408 | 22900375 / 22434845 | 76681588 / 75423375 | 15372280 / 15318374 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-eff_uncompressed | Reference_Implementation / reference | pass | 30 | 2.93431 / 2.83415 | 15.8941 / 15.8788 | 3.02412 / 2.99063 | 13204400 / 12753655 | 71523606 / 71454564 | 13608556 / 13457813 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-sec_compressed | Reference_Implementation / reference | pass | 30 | 7.47705 / 7.46685 | 24.7295 / 24.7631 | 5.01786 / 4.99835 | 33646718 / 33600843 | 111282919 / 111433784 | 22580356 / 22492593 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level1-sec_uncompressed | Reference_Implementation / reference | pass | 30 | 4.09828 / 3.87017 | 23.9764 / 23.3843 | 4.34684 / 4.30558 | 18442263 / 17415749 | 107893593 / 105229314 | 19560788 / 19375128 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-eff_compressed | Reference_Implementation / reference | pass | 30 | 8.71022 / 8.39646 | 29.8818 / 29.1886 | 6.57598 / 6.45731 | 39195982 / 37784063 | 134468069 / 131348813 | 29591925 / 29057906 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-eff_uncompressed | Reference_Implementation / reference | pass | 30 | 4.65133 / 4.36975 | 28.8368 / 28.3002 | 5.7608 / 5.65835 | 20931006 / 19663877 | 129765519 / 127350844 | 25923619 / 25462591 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-sec_compressed | Reference_Implementation / reference | pass | 30 | 12.0181 / 11.6652 | 38.9021 / 38.5994 | 8.21583 / 8.10431 | 54081456 / 52493531 | 175059381 / 173697188 | 36971213 / 36469406 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level2-sec_uncompressed | Reference_Implementation / reference | pass | 30 | 6.57038 / 6.31767 | 35.1865 / 34.3721 | 7.05804 / 7.04656 | 29566700 / 28429499 | 158339113 / 154674376 | 31761168 / 31709531 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-eff_compressed | Reference_Implementation / reference | pass | 30 | 29.8574 / 29.1169 | 100.808 / 99.1923 | 21.9824 / 21.7762 | 134358351 / 131026127 | 453634406 / 446365312 | 98920813 / 97992846 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-eff_uncompressed | Reference_Implementation / reference | pass | 30 | 15.8783 / 15.1161 | 91.5845 / 90.6062 | 19.3728 / 19.3537 | 71452525 / 68022659 | 412130169 / 407727749 | 87177381 / 87091688 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-sec_compressed | Reference_Implementation / reference | pass | 30 | 37.4373 / 36.033 | 120.716 / 119.713 | 25.3096 / 25.095 | 168467862 / 162148595 | 543224137 / 538709436 | 113893250 / 112927406 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level3-sec_uncompressed | Reference_Implementation / reference | pass | 30 | 19.8808 / 18.9454 | 111.049 / 109.538 | 22.0554 / 22.0793 | 89463662 / 85254188 | 499720601 / 492920813 | 99249394 / 99356627 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-eff_compressed | Reference_Implementation / reference | pass | 10 | 270.617 / 262.3 | 892.809 / 882.959 | 193.19 / 190.056 | 1217777643 / 1180347750 | 4017642075 / 3973316999 | 869355300 / 855251062 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-eff_uncompressed | Reference_Implementation / reference | pass | 12 | 143.23 / 137.127 | 813.534 / 808.671 | 168.442 / 168.234 | 644534797 / 617070938 | 3660902406 / 3639018749 | 757988735 / 757054969 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-sec_compressed | Reference_Implementation / reference | pass | 8 | 328.835 / 330.741 | 1084.99 / 1086.83 | 230.973 / 230.052 | 1479755437 / 1488335063 | 4882438406 / 4890721030 | 1039376530 / 1035233062 |  |
| sign-25 SQIsign2D2 | SQISign2Dsquare-Level5-sec_uncompressed | Reference_Implementation / reference | pass | 10 | 174.988 / 175.402 | 994.279 / 988.451 | 202.045 / 202.1 | 787445700 / 789307407 | 4474253588 / 4448030252 | 909204375 / 909449627 |  |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl1 | Reference_Implementation / reference | pass | 30 | 22.3487 / 20.954 | 37.4521 / 34.2 | 4.39008 / 4.33475 | 100569168 / 94293092 | 168534588 / 153900187 | 19755381 / 19506375 |  |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl2 | Reference_Implementation / reference | pass | 90 | 55.4534 / 53.8927 | 246.65 / 84.0614 | 11.4416 / 11.4545 | 249540359 / 242517188 | 1109925335 / 378276282 | 51487354 / 51545347 |  |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl3 | Reference_Implementation / reference | pass | 30 | 136.962 / 127.905 | 208.451 / 190.775 | 25.693 / 25.4348 | 616329675 / 575570813 | 938029712 / 858488906 | 115618518 / 114456375 |  |
| sign-26 SQIsign2D-push1/2 | SQIsign2D-lvl4 | Reference_Implementation / reference | pass | 5 | 1156.28 / 1110.19 | 1662.53 / 1752.75 | 202.786 / 201.485 | 5203243913 / 4995848813 | 7481378025 / 7887355875 | 912538500 / 906682689 |  |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl1 | Reference_Implementation / reference | pass | 30 | 21.3527 / 19.5661 | 39.7766 / 37.961 | 4.36218 / 3.52831 | 96086981 / 88047563 | 178994563 / 170824406 | 19629793 / 15877404 |  |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl2 | Reference_Implementation / reference | pass | 30 | 30.1388 / 27.2566 | 71.5265 / 67.8351 | 9.41137 / 6.51315 | 135624694 / 122654534 | 321869193 / 305258157 | 42351162 / 29309155 |  |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl5 | Reference_Implementation / reference | pass | 30 | 96.3824 / 85.9925 | 214.725 / 194.457 | 38.2459 / 22.534 | 433720650 / 386966063 | 966264218 / 875057528 | 172106525 / 101403000 |  |
| sign-27 SQIsignTriangle | SQIsignTriangle_lvl6 | Reference_Implementation / reference | pass | 5 | 1210.69 / 979.545 | 1453.18 / 1364.92 | 189.644 / 191.14 | 5448111489 / 4407950628 | 6539326799 / 6142146561 | 853399125 / 860129438 |  |
| sign-28 SYDO | sydo_160f | Reference_Implementation / reference | pass | 30 | 0.157657 / 0.15 | 47.8687 / 47.7444 | 42.9632 / 42.8634 | 709456 / 675000 | 215409112 / 214849688 | 193334469 / 192885374 |  |
| sign-28 SYDO | sydo_160s | Reference_Implementation / reference | pass | 30 | 0.155457 / 0.1495 | 131.444 / 130.916 | 123.366 / 123.072 | 699556 / 672750 | 591498443 / 589121813 | 555147737 / 553823624 |  |
| sign-28 SYDO | sydo_256f | Reference_Implementation / reference | pass | 30 | 0.263601 / 0.253958 | 99.4488 / 99.295 | 89.4508 / 89.3203 | 1186206 / 1142811 | 447519794 / 446827500 | 402528800 / 401941314 |  |
| sign-28 SYDO | sydo_256s | Reference_Implementation / reference | pass | 20 | 0.31384 / 0.323854 | 266.395 / 266.724 | 262.111 / 255.976 | 1412278 / 1457345 | 1198775381 / 1200256781 | 1179499828 / 1151893406 |  |
| sign-28 SYDO | sydo_512f | Reference_Implementation / reference | pass | 18 | 0.0994004 / 0.0989165 | 299.318 / 300.755 | 266.124 / 266.186 | 447302 / 445124 | 1346932876 / 1353398436 | 1197559740 / 1197838501 |  |
| sign-28 SYDO | sydo_512s | Reference_Implementation / reference | pass | 10 | 0.0830996 / 0.083062 | 549.237 / 546.182 | 504.437 / 503.962 | 373948 / 373779 | 2471567981 / 2457817409 | 2269968581 / 2267830222 |  |
| sign-29 Tins | Tins128 | Reference_Implementation / reference | pass | 30 | 0.200881 / 0.190042 | 178.951 / 173.91 | 164.742 / 163.968 | 903962 / 855187 | 805277850 / 782593499 | 741340413 / 737854124 |  |
| sign-29 Tins | Tins256 | Reference_Implementation / reference | pass | 8 | 1.16816 / 1.15379 | 646.21 / 642.781 | 627.966 / 621.959 | 5256726 / 5192060 | 2907945470 / 2892513283 | 2825845126 / 2798814283 |  |
| sign-29 Tins | Tins512 | Reference_Implementation / reference | pass | 3 | 7.62435 / 7.62904 | 2711.68 / 2705.52 | 2695.96 / 2700.87 | 34309563 / 34330689 | 12202560188 / 12174857249 | 12131838189 / 12153898877 |  |
| sign-30 TRINE | TRINE-128-Balanced | Reference_Implementation / reference | pass | 3 | 1.34226 / 1.31958 | 5221.78 / 5262.01 | 3401.33 / 3289.98 | 6040187 / 5938124 | 23498004186 / 23679066560 | 15305991814 / 14804901000 |  |
| sign-30 TRINE | TRINE-128-ShortSig | Reference_Implementation / reference | pass | 4 | 3.22658 / 3.2359 | 2440.17 / 2369.2 | 1021.51 / 1086.77 | 14519626 / 14561532 | 10980752250 / 10661419033 | 4596803342 / 4890454310 |  |
| sign-30 TRINE | TRINE-256-Balanced | Reference_Implementation / reference | pass | 3 | 7.67797 / 7.68517 | 44834 / 43380.8 | 29635.7 / 28075.7 | 34550874 / 34583247 | 201753154563 / 195213765938 | 133360580687 / 126340805997 |  |
| sign-30 TRINE | TRINE-256-ShortSig | Reference_Implementation / reference | pass | 3 | 21.4788 / 21.5072 | 19056 / 18229.7 | 7738.1 / 8206 | 96654563 / 96782441 | 85751863062 / 82033734375 | 34821450876 / 36927002061 |  |
| sign-30 TRINE | TRINE-512-Balanced | Reference_Implementation / reference | excluded | 0 | — | — | — | — | — | — | Performance not collected |
| sign-30 TRINE | TRINE-512-ShortSig | Reference_Implementation / reference | excluded | 0 | — | — | — | — | — | — | Performance not collected |
| sign-31 TSUOV | TSUOV_128 | Reference_Implementation / reference | pass | 30 | 1.51095 / 1.5209 | 2.12324 / 2.10354 | 1.72875 / 1.69802 | 6799275 / 6844030 | 9554563 / 9465937 | 7779387 / 7641092 |  |
| sign-31 TSUOV | TSUOV_256 | Reference_Implementation / reference | pass | 30 | 9.66256 / 9.5684 | 14.4974 / 14.4725 | 12.1486 / 12.0582 | 43481506 / 43057780 | 65238350 / 65126345 | 54668863 / 54261936 |  |
| sign-31 TSUOV | TSUOV_512 | Reference_Implementation / reference | pass | 30 | 126.78 / 126.126 | 125.613 / 124.858 | 122.977 / 121.561 | 570508837 / 567567374 | 565256869 / 561861000 | 553396250 / 547025155 |  |
| sign-32 UVW signature | UVW-128 | Reference_Implementation / reference | excluded | 0 | — | — | — | — | — | — | Source and functional integration only |
| sign-32 UVW signature | UVW-256 | Reference_Implementation / reference | excluded | 0 | — | — | — | — | — | — | Source and functional integration only |
| sign-32 UVW signature | UVW-512 | Reference_Implementation / reference | excluded | 0 | — | — | — | — | — | — | Source and functional integration only |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_128 | Reference_Implementation / reference | pass | 30 | 94.3321 / 94.2905 | 27.1027 / 18.0249 | 0.145753 / 0.14525 | 424494281 / 424307342 | 121961943 / 81112124 | 655888 / 653625 |  |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_256 | Reference_Implementation / reference | pass | 3 | 5387.42 / 5386.92 | 47.1731 / 38.1902 | 0.505416 / 0.499166 | 24243368563 / 24241117689 | 212278938 / 171856125 | 2274373 / 2246247 |  |
| sign-33 VDOO: Vinegar-Diagonal-Oil-Oil | vdoo_512 | Reference_Implementation / reference | pass | 3 | 43072.1 / 43080 | 560.667 / 521.552 | 1.12614 / 1.11637 | 193824317187 / 193859908502 | 2523003251 / 2346983627 | 5067626 / 5023688 |  |
| sign-34 YuanYang.DSA | yuanyang-1024 | Reference_Implementation / reference | pass | 30 | 3.92469 / 3.96623 | 1.88 / 1.6786 | 0.0697765 / 0.069917 | 17661088 / 17848033 | 8460006 / 7553718 | 313994 / 314627 |  |
| sign-34 YuanYang.DSA | yuanyang-2048 | Reference_Implementation / reference | pass | 30 | 15.2897 / 13.5111 | 4.62604 / 3.60215 | 0.148138 / 0.147937 | 68803862 / 60799968 | 20817163 / 16209655 | 666619 / 665719 |  |
| sign-34 YuanYang.DSA | yuanyang-512 | Reference_Implementation / reference | pass | 30 | 2.51775 / 2.16219 | 1.00423 / 0.801791 | 0.0315862 / 0.0316455 | 11329893 / 9729844 | 4519013 / 3608062 | 142138 / 142405 |  |

## Key exchange (57 entries)

| Candidate | Parameter | Backend / API | Status | N | Complete protocol | Complete protocol cycles (estimated) | Notes |
|---|---|---|---|---|---|---|---|
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-128 | Reference_Implementation / reference | pass | 30 | 0.208776 / 0.20623 | 939494 / 928033 |  |
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-256 | Reference_Implementation / reference | pass | 30 | 0.559172 / 0.549896 | 2516275 / 2474532 |  |
| kex-01 ADKEX (Authenticated Ding Key Exchange) | ADKEX-512 | Reference_Implementation / reference | pass | 30 | 1.84434 / 1.82985 | 8299538 / 8234345 |  |
| kex-02 AFS-KEX | AFS_KEX_C128 | Reference_Implementation / reference | pass | 30 | 0.378686 / 0.371459 | 1704088 / 1671563 |  |
| kex-02 AFS-KEX | AFS_KEX_C256 | Reference_Implementation / reference | pass | 30 | 0.88264 / 0.88025 | 3971881 / 3961125 |  |
| kex-02 AFS-KEX | AFS_KEX_C512 | Reference_Implementation / reference | pass | 30 | 2.85541 / 2.82942 | 12849363 / 12732374 |  |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC128 | Reference_Implementation / reference | pass | 30 | 0.234907 / 0.232354 | 1057081 / 1045593 |  |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC256 | Reference_Implementation / reference | pass | 30 | 0.481251 / 0.475187 | 2165631 / 2138344 |  |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC512 | Reference_Implementation / reference | pass | 30 | 1.59245 / 1.58352 | 7166012 / 7125845 |  |
| kex-03 CreTAKE | CreTAKE-K2K-PLAC512Star | Reference_Implementation / reference | pass | 30 | 1.66057 / 1.64304 | 7472557 / 7393689 |  |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN128 | Reference_Implementation / reference | pass | 30 | 0.177689 / 0.175687 | 799600 / 790594 |  |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN256 | Reference_Implementation / reference | pass | 30 | 0.315799 / 0.311979 | 1421094 / 1403908 |  |
| kex-03 CreTAKE | CreTAKE-K2K-ZEN512 | Reference_Implementation / reference | pass | 30 | 0.957874 / 0.942084 | 4310432 / 4239378 |  |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC128-BiT128 | Reference_Implementation / reference | pass | 30 | 0.474 / 0.436396 | 2133000 / 1963782 |  |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC256-BiT256 | Reference_Implementation / reference | pass | 30 | 0.994331 / 0.98625 | 4474488 / 4438125 |  |
| kex-03 CreTAKE | CreTAKE-K2S-PLAC512-BiT512 | Reference_Implementation / reference | pass | 30 | 3.50728 / 3.11385 | 15782744 / 14012343 |  |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN128-BiT128 | Reference_Implementation / reference | pass | 30 | 0.493646 / 0.428374 | 2221406 / 1927685 |  |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN256-BiT256 | Reference_Implementation / reference | pass | 30 | 0.858008 / 0.833958 | 3861038 / 3752813 |  |
| kex-03 CreTAKE | CreTAKE-K2S-ZEN512-BiT512 | Reference_Implementation / reference | pass | 30 | 2.87959 / 2.6614 | 12958144 / 11976282 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT128-PLAC128 | Reference_Implementation / reference | pass | 30 | 0.484233 / 0.438041 | 2179050 / 1971187 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT128-ZEN128 | Reference_Implementation / reference | pass | 30 | 0.485301 / 0.435416 | 2183855 / 1959374 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT256-PLAC256 | Reference_Implementation / reference | pass | 30 | 1.03041 / 1.0121 | 4636850 / 4554468 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT256-ZEN256 | Reference_Implementation / reference | pass | 30 | 0.91764 / 0.887813 | 4129381 / 3995156 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT512-PLAC512 | Reference_Implementation / reference | pass | 30 | 3.55506 / 3.2995 | 15997763 / 14847752 |  |
| kex-03 CreTAKE | CreTAKE-S2K-BiT512-ZEN512 | Reference_Implementation / reference | pass | 30 | 3.01226 / 2.76769 | 13555181 / 12454594 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT128-ePLAC128 | Reference_Implementation / reference | pass | 30 | 0.800749 / 0.739563 | 3603369 / 3328034 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT128-eZEN128 | Reference_Implementation / reference | pass | 30 | 0.863271 / 0.807792 | 3884718 / 3635064 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT256-ePLAC256 | Reference_Implementation / reference | pass | 30 | 1.54279 / 1.49644 | 6942538 / 6733969 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT256-eZEN256 | Reference_Implementation / reference | pass | 30 | 1.48554 / 1.49965 | 6684937 / 6748407 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT512-ePLAC512 | Reference_Implementation / reference | pass | 30 | 5.03878 / 4.86552 | 22674519 / 21894845 |  |
| kex-03 CreTAKE | CreTAKE-S2S-BiT512-eZEN512 | Reference_Implementation / reference | pass | 30 | 4.81773 / 4.72752 | 21679775 / 21273845 |  |
| kex-04 DKEX (Ding Key Exchange) | DKEX-128 | Reference_Implementation / reference | pass | 30 | 0.592805 / 0.56602 | 2667624 / 2547092 |  |
| kex-04 DKEX (Ding Key Exchange) | DKEX-256 | Reference_Implementation / reference | pass | 30 | 1.46483 / 1.35102 | 6591738 / 6079595 |  |
| kex-04 DKEX (Ding Key Exchange) | DKEX-512 | Reference_Implementation / reference | pass | 30 | 1.74892 / 1.72317 | 7870138 / 7754252 |  |
| kex-05 Loom | LoomKEX-128 | Reference_Implementation / reference | pass | 30 | 3.8304 / 3.55631 | 17236788 / 16003406 |  |
| kex-05 Loom | LoomKEX-256 | Reference_Implementation / reference | pass | 30 | 5.0961 / 4.62985 | 22932437 / 20834343 |  |
| kex-05 Loom | LoomKEX-512 | Reference_Implementation / reference | pass | 30 | 10.8956 / 10.8941 | 49030138 / 49023376 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-128 | Reference_Implementation / reference | pass | 30 | 1.59566 / 1.60635 | 7180475 / 7228593 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-192 | Reference_Implementation / reference | pass | 30 | 1.60823 / 1.60594 | 7237038 / 7226719 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-256 | Reference_Implementation / reference | pass | 30 | 1.60433 / 1.60919 | 7219487 / 7241344 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-384 | Reference_Implementation / reference | pass | 30 | 3.25319 / 3.25669 | 14639356 / 14655094 |  |
| kex-06 MAMBA-NIKE | MAMBA-NIKE-512 | Reference_Implementation / reference | pass | 30 | 3.25954 / 3.24873 | 14667919 / 14619281 |  |
| kex-07 NEV-AKE | NEV_AKE_1024_1409 | Reference_Implementation / reference | pass | 30 | 0.211809 / 0.209625 | 953138 / 943315 |  |
| kex-07 NEV-AKE | NEV_AKE_1024_769 | Reference_Implementation / reference | pass | 30 | 0.192714 / 0.195687 | 867212 / 880594 |  |
| kex-07 NEV-AKE | NEV_AKE_1024_769_C | Reference_Implementation / reference | pass | 30 | 0.181875 / 0.17748 | 818438 / 798658 |  |
| kex-07 NEV-AKE | NEV_AKE_2048_1409 | Reference_Implementation / reference | pass | 30 | 0.641111 / 0.639 | 2885000 / 2875498 |  |
| kex-07 NEV-AKE | NEV_AKE_2048_769 | Reference_Implementation / reference | pass | 30 | 0.578876 / 0.571708 | 2604944 / 2572686 |  |
| kex-07 NEV-AKE | NEV_AKE_2048_769_C | Reference_Implementation / reference | pass | 30 | 0.531021 / 0.527646 | 2389594 / 2374407 |  |
| kex-07 NEV-AKE | NEV_AKE_512_1409 | Reference_Implementation / reference | pass | 30 | 0.118122 / 0.116876 | 531550 / 525940 |  |
| kex-07 NEV-AKE | NEV_AKE_512_769 | Reference_Implementation / reference | pass | 30 | 0.097932 / 0.0982085 | 440694 / 441938 |  |
| kex-07 NEV-AKE | NEV_AKE_512_769_C | Reference_Implementation / reference | pass | 30 | 0.0937374 / 0.093958 | 421818 / 422811 |  |
| kex-08 NIIKE | NIIKE-lv128 | Reference_Implementation / reference | pass | 3 | 8729.13 / 8705.32 | 39281084063 / 39173947686 |  |
| kex-08 NIIKE | NIIKE-lv256 | Reference_Implementation / reference | pass | 3 | 143562 / 142983 | 646028727751 / 643424730377 |  |
| kex-09 TriQ-KEX | TriQ-KEX-128 | Reference_Implementation / reference | pass | 30 | 8.10123 / 8.18346 | 36455550 / 36825563 |  |
| kex-09 TriQ-KEX | TriQ-KEX-256 | Reference_Implementation / reference | pass | 30 | 39.1439 / 39.2096 | 176147544 / 176443407 |  |
| kex-09 TriQ-KEX | TriQ-KEX-384 | Reference_Implementation / reference | pass | 30 | 98.4225 / 94.7911 | 442901169 / 426560157 |  |
| kex-09 TriQ-KEX | TriQ-KEX-512 | Reference_Implementation / reference | pass | 30 | 198.619 / 198.337 | 893783419 / 892518561 |  |

## Hashes (141 entries)

| Candidate | Parameter | Backend / API | Status | N | Hash | Hash cycles (estimated) | Notes |
|---|---|---|---|---|---|---|---|
| hash-01 AFS-TrEDM | AFS-TrEDM-1024 | Reference_Implementation / reference | pass | 30 | 0.0071722 / 0.007083 | 32275 / 31874 |  |
| hash-01 AFS-TrEDM | AFS-TrEDM-512 | Reference_Implementation / reference | pass | 30 | 0.00210277 / 0.0019795 | 9462 / 8908 |  |
| hash-01 AFS-TrEDM | AFS-TrEDM-768 | Reference_Implementation / reference | pass | 30 | 0.00310143 / 0.003042 | 13956 / 13689 |  |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-1024 | Reference_Implementation / reference | pass | 30 | 0.0197902 / 0.0182915 | 89056 / 82312 |  |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-512 | Reference_Implementation / reference | pass | 30 | 0.010575 / 0.0105205 | 47588 / 47342 |  |
| hash-02 AXIS: Advanced eXpandable Iterative Stream-based Hash | AXIS-768 | Reference_Implementation / reference | pass | 30 | 0.0139806 / 0.013312 | 62913 / 59904 |  |
| hash-03 C Hash | CHash_1024 | Reference_Implementation / reference | pass | 30 | 0.0380528 / 0.0386245 | 171238 / 173810 |  |
| hash-03 C Hash | CHash_512 | Reference_Implementation / reference | pass | 30 | 0.0383568 / 0.0387915 | 172606 / 174562 |  |
| hash-04 CHAMP | CHAMP-1024 | Reference_Implementation / reference | pass | 30 | 0.0575126 / 0.0586665 | 258807 / 263999 |  |
| hash-04 CHAMP | CHAMP-512 | Reference_Implementation / reference | pass | 30 | 0.0106208 / 0.0107085 | 47793 / 48188 |  |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-1024 | Reference_Implementation / reference | pass | 30 | 0.0414417 / 0.040625 | 186488 / 182813 |  |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-512 | Reference_Implementation / reference | pass | 30 | 0.0109376 / 0.010667 | 49219 / 48002 |  |
| hash-05 Cryptographic Hash Algorithm uHash | uHash-768 | Reference_Implementation / reference | pass | 30 | 0.0165582 / 0.0158125 | 74512 / 71156 |  |
| hash-06 Cuishen | Cuishen-1024 | Reference_Implementation / reference | pass | 30 | 0.0006319 / 0.000584 | 2844 / 2628 |  |
| hash-06 Cuishen | Cuishen-512 | Reference_Implementation / reference | pass | 30 | 0.0005652 / 0.0005 | 2543 / 2250 |  |
| hash-06 Cuishen | Cuishen-768 | Reference_Implementation / reference | pass | 30 | 0.0007069 / 0.0006455 | 3181 / 2905 |  |
| hash-07 Dragon Hash Family | Dragon-1024 | Reference_Implementation / reference | pass | 30 | 0.000637467 / 0.0005 | 2869 / 2250 |  |
| hash-07 Dragon Hash Family | Dragon-512 | Reference_Implementation / reference | pass | 30 | 0.000429167 / 0.000417 | 1931 / 1877 |  |
| hash-07 Dragon Hash Family | Dragon-768 | Reference_Implementation / reference | pass | 30 | 0.000341667 / 0.000333 | 1538 / 1499 |  |
| hash-07 Dragon Hash Family | Dragon-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.00242363 / 0.002062 | 10906 / 9279 |  |
| hash-07 Dragon Hash Family | Dragon-XOF-384 | Reference_Implementation / reference | pass | 30 | 0.00219453 / 0.0018955 | 9875 / 8530 |  |
| hash-07 Dragon Hash Family | Dragon-XOF-512 | Reference_Implementation / reference | pass | 30 | 0.00196123 / 0.001667 | 8826 / 7502 |  |
| hash-08 Duet | Duet-1024 | Reference_Implementation / reference | pass | 30 | 0.00389577 / 0.003583 | 17531 / 16124 |  |
| hash-08 Duet | Duet-512 | Reference_Implementation / reference | pass | 30 | 0.00145287 / 0.001417 | 6538 / 6377 |  |
| hash-08 Duet | Duet-768 | Reference_Implementation / reference | pass | 30 | 0.00391663 / 0.003583 | 17625 / 16124 |  |
| hash-09 Eijen Hash Function | Eijen-1024 | Reference_Implementation / reference | pass | 30 | 0.0003986 / 0.0003545 | 1794 / 1595 |  |
| hash-09 Eijen Hash Function | Eijen-256 | Reference_Implementation / reference | pass | 30 | 0.0003708 / 0.0003335 | 1669 / 1501 |  |
| hash-09 Eijen Hash Function | Eijen-384 | Reference_Implementation / reference | pass | 30 | 0.0004903 / 0.0003955 | 2206 / 1780 |  |
| hash-09 Eijen Hash Function | Eijen-512 | Reference_Implementation / reference | pass | 30 | 0.0004305 / 0.0003545 | 1937 / 1595 |  |
| hash-09 Eijen Hash Function | Eijen-768 | Reference_Implementation / reference | pass | 30 | 0.000369467 / 0.000375 | 1663 / 1688 |  |
| hash-10 FEILIAN | FEILIAN1024 | Reference_Implementation / reference | pass | 30 | 0.000456867 / 0.0003955 | 2056 / 1780 |  |
| hash-10 FEILIAN | FEILIAN512 | Reference_Implementation / reference | pass | 30 | 0.000429133 / 0.000375 | 1931 / 1688 |  |
| hash-10 FEILIAN | FEILIAN768 | Reference_Implementation / reference | pass | 30 | 0.000424933 / 0.000416 | 1912 / 1872 |  |
| hash-11 Garnet | Garnet_1024 | Reference_Implementation / reference | pass | 30 | 0.00287083 / 0.002771 | 12919 / 12470 |  |
| hash-11 Garnet | Garnet_1024_DM4x4 | Reference_Implementation / reference | pass | 30 | 0.00289167 / 0.002709 | 13013 / 12191 |  |
| hash-11 Garnet | Garnet_512_Cap1024 | Reference_Implementation / reference | pass | 30 | 0.00244037 / 0.002375 | 10982 / 10688 |  |
| hash-11 Garnet | Garnet_512_Cap512 | Reference_Implementation / reference | pass | 30 | 0.00237223 / 0.002375 | 10675 / 10688 |  |
| hash-11 Garnet | Garnet_512_Cap640 | Reference_Implementation / reference | pass | 30 | 0.00246253 / 0.002417 | 11081 / 10877 |  |
| hash-11 Garnet | Garnet_512_Cap768 | Reference_Implementation / reference | pass | 30 | 0.00260837 / 0.002437 | 11738 / 10967 |  |
| hash-11 Garnet | Garnet_512_Cap896 | Reference_Implementation / reference | pass | 30 | 0.0025764 / 0.002375 | 11594 / 10688 |  |
| hash-11 Garnet | Garnet_768 | Reference_Implementation / reference | pass | 30 | 0.0025416 / 0.002542 | 11437 / 11439 |  |
| hash-12 Iphe | Iphe-1024 | Reference_Implementation / reference | pass | 30 | 0.003289 / 0.002958 | 14801 / 13311 |  |
| hash-12 Iphe | Iphe-512 | Reference_Implementation / reference | pass | 30 | 0.00350157 / 0.003167 | 15757 / 14252 |  |
| hash-12 Iphe | Iphe-768 | Reference_Implementation / reference | pass | 30 | 0.0033152 / 0.003 | 14918 / 13500 |  |
| hash-13 JuziHash | JuziHash-1024 | Reference_Implementation / reference | pass | 30 | 0.0134875 / 0.0126455 | 60694 / 56905 |  |
| hash-13 JuziHash | JuziHash-512 | Reference_Implementation / reference | pass | 30 | 0.0122736 / 0.012437 | 55231 / 55967 |  |
| hash-14 Laurus | Laurus-1024 | Reference_Implementation / reference | pass | 30 | 0.000709733 / 0.0006045 | 3194 / 2720 |  |
| hash-14 Laurus | Laurus-512 | Reference_Implementation / reference | pass | 30 | 0.0006418 / 0.000584 | 2888 / 2628 |  |
| hash-14 Laurus | Laurus-768 | Reference_Implementation / reference | pass | 30 | 0.000694567 / 0.000584 | 3126 / 2628 |  |
| hash-14 Laurus | Laurus-XOF | Reference_Implementation / reference | pass | 30 | 0.00112637 / 0.001042 | 5069 / 4689 |  |
| hash-15 Litchi | litchi_1024 | Reference_Implementation / reference | pass | 30 | 0.000679033 / 0.0005835 | 3056 / 2626 |  |
| hash-15 Litchi | litchi_512 | Reference_Implementation / reference | pass | 30 | 0.000620833 / 0.000583 | 2794 / 2624 |  |
| hash-15 Litchi | litchi_768 | Reference_Implementation / reference | pass | 30 | 0.000602733 / 0.000583 | 2712 / 2624 |  |
| hash-15 Litchi | litchi_xof | Reference_Implementation / reference | pass | 30 | 0.000638833 / 0.000625 | 2875 / 2813 |  |
| hash-16 LLH | LLH-1024 | Reference_Implementation / reference | pass | 30 | 0.0020846 / 0.002083 | 9381 / 9374 |  |
| hash-16 LLH | LLH-256 | Reference_Implementation / reference | pass | 30 | 0.000569367 / 0.0005 | 2562 / 2250 |  |
| hash-16 LLH | LLH-512 | Reference_Implementation / reference | pass | 30 | 0.000527767 / 0.0004795 | 2375 / 2158 |  |
| hash-16 LLH | LLH-768 | Reference_Implementation / reference | pass | 30 | 0.00156387 / 0.0015 | 7037 / 6750 |  |
| hash-17 MasterCube | MasterCube-1024 | Reference_Implementation / reference | pass | 30 | 0.0076569 / 0.007667 | 34456 / 34502 |  |
| hash-17 MasterCube | MasterCube-512 | Reference_Implementation / reference | pass | 30 | 0.00324017 / 0.003208 | 14581 / 14436 |  |
| hash-17 MasterCube | MasterCube-768 | Reference_Implementation / reference | pass | 30 | 0.00470007 / 0.0047085 | 21150 / 21188 |  |
| hash-18 Megascon Hash Function | MEGASCON-1024 | Reference_Implementation / reference | pass | 30 | 0.000822233 / 0.00075 | 3700 / 3375 |  |
| hash-18 Megascon Hash Function | MEGASCON-384 | Reference_Implementation / reference | pass | 30 | 0.00114587 / 0.000709 | 5156 / 3191 |  |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.000938867 / 0.000792 | 4225 / 3564 |  |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.00132507 / 0.00125 | 5963 / 5625 |  |
| hash-18 Megascon Hash Function | MEGASCON-384-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0008958 / 0.00075 | 4031 / 3375 |  |
| hash-18 Megascon Hash Function | MEGASCON-512 | Reference_Implementation / reference | pass | 30 | 0.000701433 / 0.000708 | 3156 / 3186 |  |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.000834867 / 0.000792 | 3757 / 3564 |  |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.00131527 / 0.00125 | 5919 / 5625 |  |
| hash-18 Megascon Hash Function | MEGASCON-512-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.000784733 / 0.00075 | 3531 / 3375 |  |
| hash-18 Megascon Hash Function | MEGASCON-768 | Reference_Implementation / reference | pass | 30 | 0.00102233 / 0.0008125 | 4600 / 3656 |  |
| hash-19 MoFang Hash Function | MoFang-1024 | Reference_Implementation / reference | pass | 30 | 0.000591567 / 0.0005 | 2662 / 2250 |  |
| hash-19 MoFang Hash Function | MoFang-256 | Reference_Implementation / reference | pass | 30 | 0.000374967 / 0.0003335 | 1687 / 1501 |  |
| hash-19 MoFang Hash Function | MoFang-256-XOF | Reference_Implementation / reference | pass | 30 | 0.0005014 / 0.000334 | 2256 / 1503 |  |
| hash-19 MoFang Hash Function | MoFang-512 | Reference_Implementation / reference | pass | 30 | 0.000543067 / 0.0004585 | 2444 / 2063 |  |
| hash-19 MoFang Hash Function | MoFang-768 | Reference_Implementation / reference | pass | 30 | 0.000701367 / 0.0005205 | 3156 / 2342 |  |
| hash-19 MoFang Hash Function | MoFang-768-XOF | Reference_Implementation / reference | pass | 30 | 0.000761133 / 0.000708 | 3425 / 3186 |  |
| hash-20 Mozi Hash Function | MOZI-1024 | Reference_Implementation / reference | pass | 30 | 0.000944367 / 0.000917 | 4250 / 4127 |  |
| hash-20 Mozi Hash Function | MOZI-384 | Reference_Implementation / reference | pass | 30 | 0.0008458 / 0.00075 | 3806 / 3375 |  |
| hash-20 Mozi Hash Function | MOZI-384-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.000926367 / 0.000791 | 4169 / 3560 |  |
| hash-20 Mozi Hash Function | MOZI-384-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.00171383 / 0.0014375 | 7712 / 6469 |  |
| hash-20 Mozi Hash Function | MOZI-384-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0011111 / 0.00075 | 5000 / 3375 |  |
| hash-20 Mozi Hash Function | MOZI-512 | Reference_Implementation / reference | pass | 30 | 0.000769367 / 0.000708 | 3462 / 3186 |  |
| hash-20 Mozi Hash Function | MOZI-512-XOF-1024 | Reference_Implementation / reference | pass | 30 | 0.000747233 / 0.0007085 | 3363 / 3188 |  |
| hash-20 Mozi Hash Function | MOZI-512-XOF-2048 | Reference_Implementation / reference | pass | 30 | 0.0012055 / 0.001208 | 5425 / 5436 |  |
| hash-20 Mozi Hash Function | MOZI-512-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.000773733 / 0.0007295 | 3482 / 3283 |  |
| hash-20 Mozi Hash Function | MOZI-768 | Reference_Implementation / reference | pass | 30 | 0.000911133 / 0.000792 | 4100 / 3564 |  |
| hash-21 Neulaser | Neulaser-1024 | Reference_Implementation / reference | pass | 30 | 0.00320273 / 0.003167 | 14412 / 14252 |  |
| hash-21 Neulaser | Neulaser-512 | Reference_Implementation / reference | pass | 30 | 0.00215133 / 0.002125 | 9681 / 9563 |  |
| hash-21 Neulaser | Neulaser-768 | Reference_Implementation / reference | pass | 30 | 0.0026667 / 0.002646 | 12000 / 11907 |  |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-1024 | Reference_Implementation / reference | pass | 30 | 0.00868747 / 0.0085 | 39094 / 38250 |  |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-512 | Reference_Implementation / reference | pass | 30 | 0.00476667 / 0.0045835 | 21450 / 20626 |  |
| hash-22 Pavelor: A Highly Secure Hash Algorithm for Software Implementation | Pavelor-768 | Reference_Implementation / reference | pass | 30 | 0.00459447 / 0.0045 | 20675 / 20250 |  |
| hash-23 QILIN | QILIN-1024 | Reference_Implementation / reference | pass | 30 | 0.00285553 / 0.0028545 | 12850 / 12845 |  |
| hash-23 QILIN | QILIN-512 | Reference_Implementation / reference | pass | 30 | 0.0022222 / 0.002209 | 10000 / 9941 |  |
| hash-23 QILIN | QILIN-768 | Reference_Implementation / reference | pass | 30 | 0.0025847 / 0.0025625 | 11631 / 11531 |  |
| hash-24 QuantaSylva Hash | QSH-1024 | Reference_Implementation / reference | pass | 30 | 0.0164321 / 0.0162295 | 73944 / 73033 |  |
| hash-24 QuantaSylva Hash | QSH-512 | Reference_Implementation / reference | pass | 30 | 0.00850413 / 0.0084375 | 38269 / 37969 |  |
| hash-24 QuantaSylva Hash | QSH-768 | Reference_Implementation / reference | pass | 30 | 0.0167666 / 0.0165 | 75450 / 74250 |  |
| hash-25 TaiChi | TaiChi-1024 | Reference_Implementation / reference | pass | 30 | 0.00561947 / 0.005625 | 25288 / 25313 |  |
| hash-25 TaiChi | TaiChi-512 | Reference_Implementation / reference | pass | 30 | 0.0037265 / 0.003 | 16769 / 13500 |  |
| hash-25 TaiChi | TaiChi-768 | Reference_Implementation / reference | pass | 30 | 0.00317773 / 0.0030835 | 14300 / 13876 |  |
| hash-26 The Hash Function CHIME | CHIME-1024 | Reference_Implementation / reference | pass | 30 | 0.000723667 / 0.000708 | 3257 / 3186 |  |
| hash-26 The Hash Function CHIME | CHIME-512 | Reference_Implementation / reference | pass | 30 | 0.0004264 / 0.0003955 | 1919 / 1780 |  |
| hash-27 The Vedak Hash Function Family | Vedak-1024 | Reference_Implementation / reference | pass | 30 | 0.00623743 / 0.0061455 | 28068 / 27655 |  |
| hash-27 The Vedak Hash Function Family | Vedak-512 | Reference_Implementation / reference | pass | 30 | 0.00375143 / 0.0035835 | 16881 / 16126 |  |
| hash-27 The Vedak Hash Function Family | Vedak-768 | Reference_Implementation / reference | pass | 30 | 0.00390967 / 0.0035205 | 17594 / 15842 |  |
| hash-28 The XRH-1 Hash Function | XRH-1-1024 | Reference_Implementation / reference | pass | 30 | 0.0023026 / 0.002209 | 10362 / 9941 |  |
| hash-28 The XRH-1 Hash Function | XRH-1-512 | Reference_Implementation / reference | pass | 30 | 0.0006486 / 0.0005625 | 2919 / 2531 |  |
| hash-28 The XRH-1 Hash Function | XRH-1-768 | Reference_Implementation / reference | pass | 30 | 0.0010238 / 0.000959 | 4607 / 4316 |  |
| hash-29 The XRH-2 Hash Function | XRH-2-1024 | Reference_Implementation / reference | pass | 30 | 0.0022278 / 0.002208 | 10025 / 9936 |  |
| hash-29 The XRH-2 Hash Function | XRH-2-512 | Reference_Implementation / reference | pass | 30 | 0.000608333 / 0.000542 | 2737 / 2439 |  |
| hash-29 The XRH-2 Hash Function | XRH-2-768 | Reference_Implementation / reference | pass | 30 | 0.00110137 / 0.0009795 | 4956 / 4408 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00102073 / 0.0009795 | 4593 / 4408 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-512 | Reference_Implementation / reference | pass | 30 | 0.000388967 / 0.000375 | 1750 / 1688 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1280-768 | Reference_Implementation / reference | pass | 30 | 0.000655533 / 0.000625 | 2950 / 2813 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.000756867 / 0.000708 | 3406 / 3186 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-512 | Reference_Implementation / reference | pass | 30 | 0.000479133 / 0.000458 | 2156 / 2061 |  |
| hash-30 The ZC-DM Hash Function | ZC-DM-1536-768 | Reference_Implementation / reference | pass | 30 | 0.000498667 / 0.000459 | 2244 / 2066 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00189023 / 0.001875 | 8506 / 8438 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-512 | Reference_Implementation / reference | pass | 30 | 0.0010056 / 0.0009585 | 4525 / 4313 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1280-768 | Reference_Implementation / reference | pass | 30 | 0.00158193 / 0.0015205 | 7119 / 6842 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.00192507 / 0.001875 | 8663 / 8438 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-512 | Reference_Implementation / reference | pass | 30 | 0.00111117 / 0.001083 | 5000 / 4874 |  |
| hash-31 The ZC-DMC Hash Function | ZC-DMC-1536-768 | Reference_Implementation / reference | pass | 30 | 0.0015041 / 0.001417 | 6768 / 6377 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-1024 | Reference_Implementation / reference | pass | 30 | 0.00107087 / 0.001 | 4819 / 4500 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-512 | Reference_Implementation / reference | pass | 30 | 0.000531967 / 0.000521 | 2394 / 2345 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1280-768 | Reference_Implementation / reference | pass | 30 | 0.000627833 / 0.000625 | 2825 / 2813 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-1024 | Reference_Implementation / reference | pass | 30 | 0.00156937 / 0.0011455 | 7062 / 5155 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-512 | Reference_Implementation / reference | pass | 30 | 0.000856933 / 0.00075 | 3856 / 3375 |  |
| hash-32 The ZC-EDMC Hash Function | ZC-EDMC-1536-768 | Reference_Implementation / reference | pass | 30 | 0.000609633 / 0.0006045 | 2743 / 2720 |  |
| hash-33 Thunder Hash Family | Thunder-1024 | Reference_Implementation / reference | pass | 30 | 0.000541633 / 0.0005 | 2437 / 2250 |  |
| hash-33 Thunder Hash Family | Thunder-512 | Reference_Implementation / reference | pass | 30 | 0.000513833 / 0.0005 | 2312 / 2250 |  |
| hash-33 Thunder Hash Family | Thunder-768 | Reference_Implementation / reference | pass | 30 | 0.000794467 / 0.000667 | 3575 / 3002 |  |
| hash-33 Thunder Hash Family | Thunder-XOF-256 | Reference_Implementation / reference | pass | 30 | 0.0029347 / 0.0022085 | 13206 / 9938 |  |
| hash-33 Thunder Hash Family | Thunder-XOF-384 | Reference_Implementation / reference | pass | 30 | 0.00222087 / 0.001917 | 9994 / 8627 |  |
| hash-33 Thunder Hash Family | Thunder-XOF-512 | Reference_Implementation / reference | pass | 30 | 0.00259443 / 0.0018125 | 11675 / 8156 |  |
| hash-34 WChain Hash Function | WChain-1024 | Reference_Implementation / reference | pass | 30 | 0.00111817 / 0.001125 | 5032 / 5063 |  |
| hash-34 WChain Hash Function | WChain-512 | Reference_Implementation / reference | pass | 30 | 0.000487433 / 0.000459 | 2193 / 2066 |  |
| hash-35 Wish Hash Function | Wish1024 | Reference_Implementation / reference | pass | 30 | 0.0890624 / 0.0872495 | 400781 / 392623 |  |
| hash-35 Wish Hash Function | Wish512 | Reference_Implementation / reference | pass | 30 | 0.0347402 / 0.0315 | 156331 / 141750 |  |

Timings for unmeasured and restricted entries are blank. The CSV retains each KEX round and derivation step; very short steps are limited by clock resolution.

For some NGCC parameters, 90 measurements repeat 30 input cases rather than using 90 independent random inputs.
