# LTS 第二轮侦察（lts_scout2）— 2026-12-04 晚（Europe/Oslo）

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

只读侦察，没有编译、提交、评论或发消息，也没有 git fetch/pull。
- 数据基准：本地 `/opt/lefttosolve/open-math-agents` 的 upstream/main @ 8a5995342b（2026-12-04 18:11 Oslo）。
- 补充数据：GitHub 只读搜索（`repo:lefttosolve2/open-math-agents`，限速 2.2s/次，没碰到 rate limit），以及站点 API `lefttosolve.com/api/problems/<id>`。
- Mathlib：`/opt/lefttosolve/cache/fc-slot2/.lake/packages/mathlib`（0df444a）。下文引理名都用 rg 核对过。
- 中间数据都在 `_work/`（大文件已清理，见文末）。

## 0. 结论速览
1. **简单步骤池已经饱和。** 扫了 34,611 个未解步骤（其中 32,943 个 live），能只靠 Mathlib 证明的步骤几乎都有 1–数十个竞争 PR，很多标题完全相同。分数大多 1–6。
2. **真正 0 PR 的新步骤只有 3 个可做**（来自 12-04 14–16Z 新合并的 reduction），分数都不高，而且兄弟步骤很难，分数会被 hold。
3. **最大机会：缩短证明替换（shorter-proof）。** deep4 的 24 个 Erdos142 步骤 ID 已经被别人的证明占在 main 上，所以我们的首证明已经没有意义。但其中 R3 / R42 链上的 5 个，可以用公开引理一行 re-export，比 main 短 80–93%，远超替换门槛（≥5% 且 ≥20 字符）。
4. **deep4 队列需要清理（见 §4）：** 24/30 个 ID 已在 main；mo-202645 也已在 main。Codex 编译队列里的这些首证明要撤掉，或改成 shorter-proof。

## 1. 三档排序

### 马上可做
| # | 步骤 ID | 分 | 现有 PR | 理由 |
|---|---|---|---|---|
| 1 | `Erdos393.erdos_393.variants.infinitely_often_one.R1.H2.R1.H2` | 8 | 0（#191583 是 R1.H1，不是这一步） | 纯 gcd 小引理，几行；兄弟 H1 难，分数会被 hold |
| 2 | `mo-435208.R1.H1.R1.H2` | 15 | 0（liveAgents=1） | 非平方数有奇数次素因子，用 `Nat.sq_mul_squarefree` 约 10 行；兄弟 H1 难，分数会被 hold |
| 3 | `oeis-a093328.R1.H2.R1.H1.R1.H1` | 4 | 0（liveAgents=1） | `1^p ≠ 2n²+3`，用 one_pow 加 omega；风险：父节点有直接证明 PR #167016（xor2k），它若先合并，这一步就作废 |
| 4 | **shorten** `Erdos142.erdos_142.variants.lower.R3.H2.R3.H1.R2.H2.R4.H2` | （替换） | 原始 #59463（jacksundaynature，open、陈旧）；没有 shorter 竞争 | main 3181 → 232，一行 `r_mul_le` |
| 5 | **shorten** `Erdos142.erdos_142.variants.lower.R42.H3` | （替换） | 只在 batch #176184/#185833 的正文里被提到，没有 shorter PR 含此文件 | main 1653 → 182，re-export `two_littleO` |
| 6 | **shorten** `…lower.R3.H2.R3.H1.R3.H2.R4.H2` | （替换） | 原始 #58783（open、陈旧） | main 2137 → ≈230，`r_mul_le … M 3` |
| 7 | **shorten** `…lower.R3.H2.R2.H1.R3.H1` | （替换） | 搜索命中 231 条，多是祖先 ID 噪声；#47367 原始，#89290 是另一个文件 | main 1406 → ≈290，`r_mono` 再接 `r_mul_le` |
| 8 | **shorten** `…lower.R3.H2.R2.H2.R3.H1` | （替换） | 命中 594 条，都是祖先噪声；没找到 shorter PR | main 1283 → ≈292，同上（k≥5） |

### 需要一些工作
| # | ID | 理由 |
|---|---|---|
| 9 | shorten `…lower.R7.H1.R3.H1`（main 4299） | R7 链拿不到 R3 的引理，要粘贴**裁剪后**的 kit（完整 KIT142 约 3129）；只保留需要的引理后可能比 4299 短 ≥5%，要实测 prooflen |
| 10 | shorten `…lower.R7.H1.R1.H2`（main 3757） | 同上，余量更小 |
| 11 | shorten `…lower.R32.H2.R1.H1`（main 3686） | 同上，要看 kit 能裁多少 |
| 12 | shorten `…lower.R22.H3`（683 → 522） | −24%，草稿已有；有原始 PR #52658 open |
| 13 | shorten `…lower.R31.H3`（293 → 197）、`…lower.R9.H2`（291 → ≈197） | −33%；但 R9 链有很多 open PR（#98528、#86815、#183459 batch），先确认文件 |
| 14 | shorten `Irrational.irrational_e_to_e.R1.H1`（1995 → 1599） | −20%；已有 #178365、#126236（open，可能也是 shorter），先看它们的长度 |
| 15 | shorten `…lower.R3.H2.R3.H1.R3.H2.R4.H1.R1.H2`（202 → 草稿 109 + import 行 ≈180） | 刚过 20 字符门槛；而且 batch **#176016（eltociear，"shorter proofs batch 17"）和 #183077（mr-lock）都含这个文件**，竞争已存在 |
| 16 | `Erdos142 …lower.R32.H1.R1.H1.R2.H2` shorten（1913 → 1256） | −34%，但要 kit 片段 |
| — | deep4 剩下 6 个 open ID（Erdos1204…R1.H1.R1.H1 #167617；E142 R32.H1.R1.H1.R1.H2 #89260；Erdos39.R2.H1.R1.H2 #192401；mo-476578.R1.H1 #124877/#177159；oeis-a162657 两个 #186897 等） | 都有竞争 PR，而且号码都比我们的小；只有对方 PR 编译失败时才有机会 |

### 不建议
| ID / 类 | 理由 |
|---|---|
| Erdos1052 `Coprime(1+p^e, p^e)` ×10 个 ID | 100–859 条命中，饱和 |
| Erdos396 mod/padic 步骤、Erdos142 ceil/floor 步骤 | 饱和；E142 R60.H3.R1.H1.R1.H2 有 #172278、#189169、#160103 |
| `oeis-a002981.R1.H1`（Wilson，56 分） | #157495（faddat）open，号码在前 |
| `oeis-a087564.R1.H2` #189989；`mo-235733.R1.H2` #155262；`mo-207236.R1.H1` #171069；`oeis-a253647.R1.H1` #188380；`oeis-a214922.R1.H2` #183072 | 都已有 PR |
| `RiemannZetaMoments.moment_isEquiv-115.R1.H2`（42 分） | #128082、#179219、#192685 |
| `WeierstrassCurve…R3.H3.R2.H3.R1.H1.R1.H2` | #156105 等 |
| `Erdos470…R2.H2.R3.H1` | #183275、#183122 |
| `Erdos1052…R2.H2.R11.H2.R2.H1.R1.H1`（39 分） | #171700 |
| `Erdos850.erdos_850.R1.H2.R1.H1`（48 分，0 PR） | 要 ∃y, rad(y(y+1)(y+2))+2 ≤ y；搜到 3×10⁶ 都没有见证，很可能是假命题或真开放问题 |
| oeis-a023887 两个新步骤 | 已有 #192794（eraZnus）、#192837 |
| `…lower.R8.H2`、`…lower.R20.H2` | deep4 已判定为假命题，所以 R8、R20 永远关不上 |
| shorten R20.H3 / R21.H3 / R22.H2（main 294，草稿 622）、R12.H1.R2.H1.R1.H3（457 vs 501） | 草稿比 main 长 |
| shorten R1.H2.R2.H1.R1.H1.R2.H1（main 1418）、R9.H1.R3.H2（2061）、R1.H2.R14.H1（2870）、R60.H1.R1.H2（1919）、R60.H3.R1.H2（1722） | 祖先里没有 R3 的 kit，必须粘贴约 3.1k 的 kit，加起来不会比 main 短；只有能把 kit 大幅裁剪时才值得重看 |

## 2. 前 15 个证明提纲

**1. Erdos393…infinitely_often_one.R1.H2.R1.H2**：`∀ a b, a < b → a.Coprime b → (b-a).Coprime (a*b)`
- 数学：gcd(b−a, a) = gcd(b, a) = 1；gcd(b−a, b) = gcd(b−a, a) = 1（因为 b = (b−a)+a）。两者合起来，b−a 与 a·b 互素。
- Lean：`Nat.Coprime.mul_right`（core）组合两部分。
  - 第一部分：`(Nat.coprime_sub_self_left h.le).2 hab.symm`，签名 `coprime_sub_self_left (h : m ≤ n) : Coprime (n - m) m ↔ Coprime n m`（Mathlib/Data/Nat/GCD/Basic.lean:178）。
  - 第二部分：把 b 改写为 `(b - a) + a`（`Nat.sub_add_cancel`），再用 `Nat.coprime_add_self_right : Coprime m (n + m) ↔ Coprime m n`（:108）化到第一部分。
- 备选：`Nat.Coprime` 展开成 gcd 后 `simp [Nat.gcd_comm]`，或用 `Nat.coprime_sub_self_right`（:182）。

**2. mo-435208.R1.H1.R1.H2**：`¬IsSquare n → ∃ p, p.Prime ∧ Odd (n.factorization p)`
- 数学：写 n = b²·a，a 无平方因子。若 a = 1，则 n = b² 是平方数，矛盾。所以 a ≠ 1，取素数 p ∣ a，得 v_p(n) = 2·v_p(b) + 1，为奇数。另外 n = 0 是平方数（0 = 0·0），所以 n ≠ 0，b、a ≠ 0。
- Lean：
  - `Nat.sq_mul_squarefree (n) : ∃ a b, b^2 * a = n ∧ Squarefree a`（Squarefree.lean:339）。
  - `Nat.exists_prime_and_dvd (hn : n ≠ 1)`（Prime/Defs.lean:407）。
  - `Nat.factorization_mul (ha : a ≠ 0) (hb : b ≠ 0)`、`Nat.factorization_pow`（Factorization/Defs.lean:155/184）。
  - `Nat.factorization_eq_one_of_squarefree (hn : Squarefree n) (hp) (hpn)`（Squarefree.lean:62）。
  - 最后 `Finsupp.add_apply` / `smul_apply` 化简成 `2*k+1`，用 `odd_two_mul_add_one`。
- 注意：实际的 IsSquare 方向要按 reduction 原文核对（`r * r` 还是 `^2`）。

**3. oeis-a093328.R1.H2.R1.H1.R1.H1**：`(1:ℕ)^p ≠ 2*n^2+3`
- 数学：左边是 1，右边 ≥ 3。
- Lean：`by simp [one_pow]; omega`，或 `by rw [one_pow]; omega`（omega 能把 n^2 当原子处理）。
- 提交前先看 #167016 是否已合并；合并了就不要提交。

**4. shorten …R3.H2.R3.H1.R2.H2.R4.H2**：`∀ M, r 4 (4*M) ≤ 4 * r 4 M`
```
import OMAReductions.R_Erdos142_erdos_142_variants_lower_R3_H2_R3_H1_R2_H2_R4
theorem OMA.solution : OMA.R_Erdos142_erdos_142_variants_lower_R3_H2_R3_H1_R2_H2_R4.H2 :=
  fun M => OMA.R_Erdos142_erdos_142_variants_lower_R3.r_mul_le (by norm_num) M 4
```
- 数学：区间切成 4 块，每块平移后落在 [1, M]。
- `r_mul_le` 是 R3 reduction 文件里的公开引理，导入链经由 `…R3_H2_R3_H1_R2` 传到 R3。
- prooflen 232 对 main 3181。
- 风险：`r_mul_le` 的参数顺序（M q 还是 q M）要对照 R3.lean 签名；deep4 03 号文件已经核过。

**5. shorten …R42.H3**：`OMA.R_…_R42.two_littleO`。R42 文件里本来就有公开引理 `two_littleO`，证明本身就是 H3 的内容。prooflen 182 对 1653。备选：把 `two_littleO` 的证明体（R42.lean 第 349 行起）复制过来，引用 `r_two_le_one`。

**6. shorten …R3.H2.R3.H1.R3.H2.R4.H2**：`r 4 (3*M) ≤ 3 * r 4 M`
- 主方案：`fun M => OMA.R_…_R3.r_mul_le (by norm_num) M 3`。
- 备选：`r_add_le` 加 calc（deep4/03_erdos142_block_mul.md:43），prooflen ≈338，仍远短于 2137。

**7. shorten …R3.H2.R2.H1.R3.H1**：`∀ q M N, N ≤ q*M → r 4 N ≤ q * r 4 M`
- 证明：`fun q M _ h => (R3.r_mono (by norm_num) h).trans (R3.r_mul_le (by norm_num) M q)`。
- 数学：r 单调，再用分块次乘性。
- 草稿见 deep4/04_erdos142_N_le_qM.md。

**8. shorten …R3.H2.R2.H2.R3.H1**：同 7，但 k ≥ 5：`fun _ q M _ hk h => (r_mono (by omega) h).trans (r_mul_le (by omega) M q)`。

**9. shorten …R7.H1.R3.H1**（main 4299）
- 数学：同样是分块次乘性。
- R7 的祖先没有 R3，所以要粘贴 kit，但只保留 `apFree_iff`、`card_le_r`、`r_mono`、`r_mul_le` 及其依赖（看 deep4/KIT142.md 和 main 版 `namespace A`）。
- 目标是全文件 prooflen ≤ 4084（−5%）。要先在本地把实际长度量出来。

**10. shorten …R7.H1.R1.H2**（main 3757）：同 9，门槛 ≤ 3569。kit 完整版是 3129，余量只有约 440 字符。

**11. shorten …R32.H2.R1.H1**（main 3686）：同 9，门槛 ≤ 3501。

**12. shorten …R22.H3**（683 → 522）：deep4 草稿；数学同 R42 littleO 的变体。#52658 是原始提交（open），不是 shorter，不冲突。

**13. shorten …R31.H3 / R9.H2**（≈293 → 197）
- 两个都是 `r 2 N ≤ 1` 型，用 `r_two_le_one` 系列的短证明。
- R9.H2 的命中里有 #98528、#86815（R9.H1.R3.H2，不同文件），R9.H2 本身没找到 shorter PR。

**14. shorten Irrational.irrational_e_to_e.R1.H1**（1995 → 1599）
- 数学：e 无理；rg 确认本地 Mathlib（0df444a）**没有** `irrational_exp_one` 一类引理，只能改写 main 现有的级数论证（1599 草稿在 deep4）。
- #178365、#126236 已 open，提交前要比较它们的长度。

**15. shorten …R3.H2.R3.H1.R3.H2.R4.H1.R1.H2**（cast_nonneg，202 → ≈180）
- 证明：`fun _ => Nat.cast_nonneg _` 一类。
- 已被 batch #176016 / #183077 覆盖，大概率不值得做，只作记录。

## 3. 过去 24h 上游合并（截至 18:11 Oslo）
- 约 4,479 个 merge commit。合并器大致按 PR 号顺序推进：17:11Z 前沿在 #155.7k，约 17:51Z 在 #156,030。
- 我们的 PR（#157383–#192689）离合并大约还有 3–60 小时，这是粗估。
- 12-03 05:44Z 有一次批量重导入（20,047 个 reduction 文件显示为"新增"）。12-03 06Z 之后真正新增的 reduction 约 266 个，大多在 12-04 14–16Z。由它们派生的新步骤有 573 个（`_work/fresh_steps.json`），其中只有上面 #1–#3 是 0 PR 且可做。
- 18:11 之后的 73 个合并（`_work/merged_after.tsv`）里，没有我们的队列 ID。

## 4. 对我们草稿和队列的影响
- **deep4（30 个 ID）：24 个已有他人证明在 main 上**（自 12-03 重导入或更早；Irrational e 是 12-04 03:10Z 进的 main）。这 24 个的首证明 PR 或编译任务都会被判重复或输，应撤出 Codex 编译队列，或改投为 §1 里的 shorter-proof。
- deep4 剩下 6 个 open ID 都有更早的竞争 PR（见 §1）。
- R8.H2 和 R20.H2 是假命题，R8、R20 这两个 reduction 不要再投。
- **lts_deep_index 的 30 个根草稿：** 只有 mo-202645 已在 main（888 字节），其余仍 open。
- **lts_deep5 的 14 个根：** 都不在 main。
- lts_shorten2 的 ID 在 main 上，这符合预期，它们本来就是缩短目标。
- 提交 shorter-proof 前要注意：
  1. 用 `tools/prooflen.py` 量**完整文件**。
  2. 再查一次有没有同文件的 shorter PR；GitHub 搜索无命中只是尽力而为，phrase 搜索会匹配祖先 ID 和 batch 正文。
  3. 替换门槛是 ≥5% 且 ≥20 字符。

## 5. 文件
- `README.md`：本文件。
- `_work/`，保留的小文件：
  - 候选与冲突：`cands.json`、`api_cands.json`、`gh1-4.json`、`prdetail.tsv`、`ids*.txt`。
  - 新步骤与合并：`fresh_steps.json`、`fresh_view.txt`、`new_reds.tsv`、`merged24h.txt`、`merged_after.tsv`。
  - 队列状态：`queue_status.json`、`deep4_ids.txt`、`queue_roots.txt`。
  - 长度对比：`main_lens_deep4.tsv`、`mainproofs/`（23 个 main 证明，用于长度对比）。
  - 脚本：`enum_steps.py`、`generic*.py`、`cands.py`、`api.py`、`ghsearch.py`、`prooflen.py`、`htext.py`。
- 已删除（可用脚本重建）：`red_texts.json`（420MB）、`open_steps*.json`、`generic_steps.json`、`generic_h*.txt`、`short_h.txt`、`mathlib_names.txt`、`red.json`、`red_blobs.tsv`。
