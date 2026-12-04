# 最长的 150 个已合并步骤证明（upstream/main @ 73aa1f8，2026-12-04 18:54 Oslo）

长度按 tools/prooflen.py 口径（去注释、去空白）。“可删重复”是证明里与导入链中公开引理逐字相同、可以直接删掉的声明总长。

结论：150 个里 **0 个** 能靠引用现成引理过 5% 门槛，最大可删比例只有 0.98%。它们几乎全是计算证书（大数表、SAT、枚举），长度来自数据本身，要缩短只能换算法或压缩数据，不属于本轮“现成引理替换”。

| # | main 长度 | 步骤 | 可删重复 | 比例 | 链上同结论引理 |
|---|---|---|---|---|---|
| 1 | 515221 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H2.R1.H3.R1.H4` | 0 | 0.00% |  |
| 2 | 514893 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H1.R1.H2.R1.H3` | 0 | 0.00% |  |
| 3 | 509142 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H1.R1.H2.R1.H2` | 0 | 0.00% |  |
| 4 | 504709 | `Erdos1182.erdos_1182.variants.small_values.R1.H1.R1.H1.R1.H4` | 0 | 0.00% |  |
| 5 | 504188 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H4.R1.H4` | 0 | 0.00% |  |
| 6 | 502379 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H2.R1.H3.R1.H3` | 0 | 0.00% |  |
| 7 | 501114 | `OeisA212496.conjecture_3.R1.H1` | 0 | 0.00% |  |
| 8 | 501085 | `Erdos982.erdos_982.R1.H1` | 0 | 0.00% |  |
| 9 | 499727 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H4.R1.H4` | 0 | 0.00% |  |
| 10 | 499176 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H2.R1.H1` | 0 | 0.00% |  |
| 11 | 497779 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H3.R1.H1.R1.H2` | 2336 | 0.47% |  |
| 12 | 497415 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H1.R1.H1` | 0 | 0.00% |  |
| 13 | 496973 | `Green14.W_3_13.R1.H3` | 0 | 0.00% |  |
| 14 | 494762 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H3.R1.H3` | 0 | 0.00% |  |
| 15 | 493526 | `Green14.W_3_12.R1.H1` | 0 | 0.00% |  |
| 16 | 493526 | `Green14.W_3_12.R2.H1` | 0 | 0.00% | 结论同型，假设不同，不可用 |
| 17 | 493276 | `Erdos982.erdos_982.R1.H2.R1.H1.R1.H3` | 0 | 0.00% |  |
| 18 | 493222 | `Green14.W_3_16.R2.H2` | 0 | 0.00% |  |
| 19 | 493016 | `oeis-a185046.R2.H1` | 0 | 0.00% |  |
| 20 | 492962 | `Erdos1182.erdos_1182.variants.small_values.R1.H2.R1.H1.R1.H2` | 0 | 0.00% |  |
| 21 | 492957 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H1.R1.H2` | 0 | 0.00% |  |
| 22 | 491981 | `Green14.W_3_15.R1.H2.R1.H1.R1.H4` | 0 | 0.00% |  |
| 23 | 491358 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H4.R1.H3` | 0 | 0.00% |  |
| 24 | 490390 | `OeisA231577.conjecture.R1.H1` | 0 | 0.00% |  |
| 25 | 490055 | `Arxiv.0805.3777.isGenericRank_of_le_critical.R1.H2.R1.H3.R1.H2.R1.H1.R1.H1` | 0 | 0.00% |  |
| 26 | 489514 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H3.R1.H2.R1.H2` | 2336 | 0.48% |  |
| 27 | 489258 | `Green14.W_3_15.R1.H1.R1.H1.R1.H2.R1.H2` | 0 | 0.00% |  |
| 28 | 488707 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H1.R1.H1.R1.H3` | 0 | 0.00% |  |
| 29 | 488509 | `Green14.W_3_15.R1.H1.R1.H1.R1.H2.R1.H3` | 0 | 0.00% |  |
| 30 | 488425 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H1.R1.H2.R1.H1` | 0 | 0.00% |  |
| 31 | 488384 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H3.R1.H3.R1.H2` | 0 | 0.00% |  |
| 32 | 487801 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H1.R1.H3` | 0 | 0.00% |  |
| 33 | 486860 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H2.R1.H2.R1.H1` | 0 | 0.00% |  |
| 34 | 482521 | `Erdos19.erdos_19.R1.H1.R1.H1.R1.H3.R1.H2.R1.H2.R1.H1` | 0 | 0.00% |  |
| 35 | 482007 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H4.R1.H4` | 0 | 0.00% |  |
| 36 | 482007 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H3.R1.H2` | 0 | 0.00% |  |
| 37 | 482007 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H3.R1.H1` | 0 | 0.00% |  |
| 38 | 482007 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H4.R1.H3` | 0 | 0.00% |  |
| 39 | 482007 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H4.R1.H2` | 0 | 0.00% |  |
| 40 | 482007 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H4.R1.H1` | 0 | 0.00% |  |
| 41 | 482007 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H3.R1.H4` | 0 | 0.00% |  |
| 42 | 482007 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H3.R1.H3` | 0 | 0.00% |  |
| 43 | 481816 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H2.R1.H2.R1.H4` | 0 | 0.00% |  |
| 44 | 480753 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H1.R1.H2.R1.H3` | 0 | 0.00% |  |
| 45 | 480218 | `Green14.W_3_15.R1.H1.R1.H1.R1.H2.R1.H4` | 0 | 0.00% |  |
| 46 | 479106 | `Erdos723.erdos_723.variants.leq_11.R1.H2.R2.H3.R1.H3.R1.H2` | 0 | 0.00% |  |
| 47 | 479106 | `Erdos723.erdos_723.variants.leq_11.R1.H2.R1.H3.R1.H3.R1.H2` | 0 | 0.00% |  |
| 48 | 478105 | `Green14.W_3_11.R1.H1` | 0 | 0.00% |  |
| 49 | 477421 | `oeis-a336344.R1.H1` | 128 | 0.03% |  |
| 50 | 476929 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H1.R1.H2.R1.H2` | 0 | 0.00% |  |
| 51 | 476125 | `Erdos1070.erdos_1070.parts.ii.R1.H1` | 0 | 0.00% |  |
| 52 | 476002 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H4.R1.H2.R1.H4.R1.H3` | 1076 | 0.23% |  |
| 53 | 475692 | `OeisA34693.exists_k_stronger.R1.H1` | 0 | 0.00% |  |
| 54 | 475071 | `Green14.W_3_17.R2.H2` | 0 | 0.00% |  |
| 55 | 474992 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H1.R1.H2.R1.H4` | 0 | 0.00% |  |
| 56 | 473724 | `oeis-a237612.R1.H1` | 0 | 0.00% |  |
| 57 | 473388 | `Green14.W_3_17.R2.H2.R1.H4` | 0 | 0.00% |  |
| 58 | 473388 | `Green14.W_3_17.R2.H2.R1.H3` | 0 | 0.00% |  |
| 59 | 473388 | `Green14.W_3_17.R2.H2.R1.H2` | 0 | 0.00% |  |
| 60 | 471748 | `Green14.W_3_10.R1.H1` | 0 | 0.00% |  |
| 61 | 471584 | `OeisA247824.conjecture_2.R2.H4.R1.H1.R1.H3` | 0 | 0.00% |  |
| 62 | 471298 | `Erdos982.erdos_982.R1.H1.R1.H2` | 0 | 0.00% |  |
| 63 | 471202 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H4` | 0 | 0.00% |  |
| 64 | 471202 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H3` | 0 | 0.00% |  |
| 65 | 471202 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H2` | 0 | 0.00% |  |
| 66 | 471202 | `Erdos982.erdos_982.R1.H1.R1.H2.R1.H1` | 0 | 0.00% |  |
| 67 | 471022 | `Green14.W_3_14.R1.H1.R1.H2.R2.H1` | 0 | 0.00% |  |
| 68 | 470622 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H2.R1.H4.R1.H1` | 1076 | 0.23% |  |
| 69 | 469371 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H2.R1.H4.R1.H2` | 1076 | 0.23% |  |
| 70 | 468905 | `Erdos1070.erdos_1070.variants.matolcsi_ruzsa_varga_zsamboki.R1.H1` | 0 | 0.00% |  |
| 71 | 468653 | `SierpinskiNumber.prime_sierpinski_problem.R1.H1.R1.H2.R1.H3` | 0 | 0.00% |  |
| 72 | 467779 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H4.R1.H1.R1.H2` | 1076 | 0.23% |  |
| 73 | 467684 | `AgohGiuga.agoh_giuga.variants.giuga.R3.H2.R1.H2.R1.H1` | 0 | 0.00% |  |
| 74 | 466434 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H4.R1.H1.R1.H1` | 1076 | 0.23% |  |
| 75 | 466236 | `Green14.W_3_12.R1.H3` | 0 | 0.00% |  |
| 76 | 466115 | `Erdos19.erdos_19.R1.H1.R1.H1.R1.H3.R1.H2.R1.H2.R1.H2` | 0 | 0.00% |  |
| 77 | 465591 | `OeisA210186.conjecture_1.R1.H1` | 0 | 0.00% |  |
| 78 | 465326 | `Green14.W_3_15.R1.H2.R1.H2.R2.H3` | 0 | 0.00% |  |
| 79 | 464988 | `Erdos723.erdos_723.variants.leq_11.R1.H2.R2.H3.R1.H3.R1.H2.R1.H2.R1.H2` | 0 | 0.00% |  |
| 80 | 464985 | `Erdos723.erdos_723.variants.leq_11.R1.H2.R2.H3.R1.H3.R1.H2.R1.H2.R1.H1` | 0 | 0.00% |  |
| 81 | 464976 | `Erdos723.erdos_723.variants.leq_11.R1.H2.R2.H2.R1.H2.R1.H2.R2.H2` | 0 | 0.00% |  |
| 82 | 464973 | `Erdos723.erdos_723.variants.leq_11.R1.H2.R2.H2.R1.H2.R1.H2.R2.H1` | 0 | 0.00% |  |
| 83 | 464046 | `Green14.W_3_15.R1.H2.R1.H2.R1.H4` | 0 | 0.00% |  |
| 84 | 463207 | `OeisA231577.conjecture.R1.H1.R1.H2` | 0 | 0.00% |  |
| 85 | 463156 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H4.R1.H3.R1.H2` | 0 | 0.00% | 结论同型，假设不同，不可用 |
| 86 | 463130 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H4.R1.H3.R1.H1` | 0 | 0.00% |  |
| 87 | 462819 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H4.R1.H1.R1.H3` | 1076 | 0.23% |  |
| 88 | 460902 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H2.R1.H2` | 0 | 0.00% |  |
| 89 | 460268 | `Green14.W_3_14.R1.H2.R1.H4.R1.H3` | 0 | 0.00% |  |
| 90 | 460244 | `Green14.W_3_14.R1.H3.R1.H3` | 0 | 0.00% |  |
| 91 | 459960 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H3.R1.H2.R1.H1` | 2336 | 0.51% |  |
| 92 | 459505 | `BusyBeaver.BB_4.R1.H2.R1.H2.R1.H3.R1.H2.R1.H2.R1.H3` | 0 | 0.00% | 结论同型，假设不同，不可用 |
| 93 | 459400 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H1.R1.H2.R2.H2` | 0 | 0.00% |  |
| 94 | 458675 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H1.R1.H2.R1.H2.R3.H3.R1.H4.R1.H4.R1.H2` | 0 | 0.00% |  |
| 95 | 458480 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H4.R1.H4` | 0 | 0.00% |  |
| 96 | 457263 | `OeisA189409.conjecture_2.R1.H1` | 0 | 0.00% |  |
| 97 | 456397 | `OeisA111291.colton_conjecture.R2.H1` | 2419 | 0.53% |  |
| 98 | 456262 | `OeisA111291.colton_conjecture.R1.H1` | 0 | 0.00% |  |
| 99 | 454004 | `UnionClosed.union_closed.variants.family_card.R1.H1` | 0 | 0.00% | 结论同型，假设不同，不可用 |
| 100 | 453871 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H1.R1.H2.R1.H1` | 0 | 0.00% |  |
| 101 | 452554 | `Green14.W_3_14.R1.H3.R1.H2.R1.H1` | 0 | 0.00% |  |
| 102 | 452462 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H1.R1.H2.R1.H3.R3.H1.R1.H1.R1.H4` | 0 | 0.00% |  |
| 103 | 451116 | `oeis-a392241.R1.H1` | 0 | 0.00% |  |
| 104 | 450426 | `Green14.W_3_14.R1.H2.R1.H4.R1.H2` | 0 | 0.00% |  |
| 105 | 450408 | `Green14.W_3_14.R1.H3.R1.H2` | 0 | 0.00% |  |
| 106 | 449947 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H3.R1.H2.R1.H3` | 0 | 0.00% |  |
| 107 | 449315 | `Green14.W_3_14.R1.H3.R1.H4` | 0 | 0.00% |  |
| 108 | 449102 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H1.R3.H3.R1.H4.R1.H3` | 0 | 0.00% | 结论同型，假设不同，不可用 |
| 109 | 447939 | `AgohGiuga.agoh_giuga.variants.giuga.R3.H2.R1.H2.R1.H1.R1.H1` | 0 | 0.00% |  |
| 110 | 447653 | `Green14.W_3_14.R1.H2.R1.H4.R1.H4` | 0 | 0.00% |  |
| 111 | 446611 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H2` | 0 | 0.00% |  |
| 112 | 445871 | `Erdos982.erdos_982.R1.H2.R1.H1.R1.H4.R1.H4` | 0 | 0.00% |  |
| 113 | 444740 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R3.H2.R1.H2.R1.H1` | 0 | 0.00% |  |
| 114 | 444734 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H4.R1.H2.R1.H3.R1.H1` | 1076 | 0.24% |  |
| 115 | 444688 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H2.R1.H4.R1.H2` | 1076 | 0.24% |  |
| 116 | 444341 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H1.R3.H2.R1.H1` | 0 | 0.00% |  |
| 117 | 443885 | `Green14.W_3_14.R1.H2.R1.H1` | 0 | 0.00% |  |
| 118 | 443232 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H4.R1.H1` | 0 | 0.00% |  |
| 119 | 442824 | `oeis-a380455.R1.H3` | 0 | 0.00% |  |
| 120 | 442756 | `Erdos889.erdos_889.variants.v1_eq_1_finite.R2.H1` | 549 | 0.12% |  |
| 121 | 442750 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H2.R1.H3.R1.H1` | 0 | 0.00% |  |
| 122 | 442292 | `BusyBeaver.BB_4.R1.H2.R1.H2.R1.H3.R1.H2.R1.H2.R1.H1` | 0 | 0.00% | 结论同型，假设不同，不可用 |
| 123 | 442103 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R3.H2.R1.H4.R1.H4.R1.H1.R1.H3` | 0 | 0.00% |  |
| 124 | 441510 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H4.R1.H2.R1.H4.R1.H2` | 1076 | 0.24% |  |
| 125 | 440814 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R3.H2.R1.H2.R1.H3.R1.H1` | 0 | 0.00% |  |
| 126 | 440694 | `Erdos889.erdos_889.variants.v1_eq_1_finite.R2.H3` | 549 | 0.12% |  |
| 127 | 440010 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R3.H2.R1.H4.R1.H2.R1.H1` | 0 | 0.00% |  |
| 128 | 439028 | `Erdos1052.erdos_1052.R1.H2.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H2.R1.H1.R1.H3.R1.H1` | 0 | 0.00% |  |
| 129 | 438516 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H3.R3.H2.R1.H2.R1.H3.R1.H2` | 0 | 0.00% |  |
| 130 | 437885 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H4.R1.H3.R1.H2` | 1076 | 0.25% |  |
| 131 | 437876 | `OeisA224.conjecture.R1.H2.R1.H2.R1.H1.R1.H1.R1.H1` | 0 | 0.00% |  |
| 132 | 437036 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H2.R1.H4.R1.H4` | 1076 | 0.25% |  |
| 133 | 436760 | `oeis-a373617.R1.H1` | 0 | 0.00% |  |
| 134 | 436064 | `BusyBeaver.BB_4.R1.H2.R1.H2.R1.H3.R1.H1.R1.H2.R1.H2` | 0 | 0.00% | 结论同型，假设不同，不可用 |
| 135 | 434765 | `Erdos1052.erdos_1052.R1.H2.R1.H2.R1.H1.R1.H1.R1.H2.R1.H1.R1.H2.R1.H1.R1.H3.R1.H2.R1.H3.R1.H1` | 0 | 0.00% |  |
| 136 | 432736 | `OeisA247824.conjecture_2.R1.H1.R1.H2.R1.H1` | 0 | 0.00% |  |
| 137 | 432544 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H3.R1.H3.R1.H3.R1.H4` | 0 | 0.00% |  |
| 138 | 431809 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H2.R1.H4.R1.H1` | 1076 | 0.25% |  |
| 139 | 431296 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H3.R1.H4.R1.H2.R1.H2.R1.H2` | 1076 | 0.25% |  |
| 140 | 431266 | `AlspachConjecture.alspach_conjecture.variants.even.R2.H3.R2.H1` | 4210 | 0.98% |  |
| 141 | 431217 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H1.R1.H2.R2.H1` | 0 | 0.00% |  |
| 142 | 431201 | `Erdos436.erdos_436.variants.three_three.R1.H1` | 0 | 0.00% |  |
| 143 | 431177 | `Erdos436.erdos_436.parts.ii.R1.H1` | 0 | 0.00% |  |
| 144 | 431116 | `Erdos1052.erdos_1052.R1.H2.R1.H1.R1.H2.R1.H4.R1.H4.R1.H2.R1.H3.R3.H2.R1.H1.R2.H1` | 655 | 0.15% |  |
| 145 | 431092 | `AlspachConjecture.alspach_conjecture.R1.H3.R1.H1` | 0 | 0.00% |  |
| 146 | 430937 | `Arxiv.0805.3777.isGenericRank_of_le_critical.R1.H2.R1.H3.R1.H2.R1.H2.R2.H1.R1.H1` | 0 | 0.00% |  |
| 147 | 430710 | `oeis-a306250.R1.H1` | 0 | 0.00% |  |
| 148 | 429941 | `RamseyNumbers.ramsey_number_four_five.R1.H1.R1.H2.R1.H2.R1.H3` | 0 | 0.00% |  |
| 149 | 429453 | `Erdos186.erdos_186.variants.pham_zakharov.R1.H1` | 0 | 0.00% |  |
| 150 | 428819 | `BusyBeaver.BB_4.R1.H2.R1.H2.R1.H3.R1.H2.R1.H1` | 0 | 0.00% | 结论同型，假设不同，不可用 |
