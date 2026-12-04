# Left to Solve 第三批深度证明草稿（lts_deep3）

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

时间：2026-12-04（Europe/Oslo）。状态：**完成**。全部**未编译**。只写本目录；未改 `/opt/lefttosolve`；未 push；未 `git config`；未 `pkill`；未跑 `lake`/`lean`/`oma-check`。

## 本批做了什么

1. **新题 10 道**（避开 `lts_deep` 已有 01–20 与 scout 21 题；本地 h1 无对应 `proofs/<id>.lean`；desk agent.txt 显示 0 或极低 submit）。
2. **对抗自审 5 题**：`mo-472150, mo-424136, mo-413429, mo-238012, mo-84207`（修订策略 + 脆弱步；`mo-413429` 的 lean-pool 仅风险评估、**不复用代码**）。
3. **Codex 验证队列**（见下）。

## 新题总表

| # | id | 信心 | 预估 | desk live submit | 文件 |
|---|----|------|------|------------------|------|
| 1 | mo-137664 | **A** | ~90–150 | 0 | 01_mo-137664.md |
| 2 | mo-202645 | **A−** | ~400–800 | 0 | 02_mo-202645.md |
| 3 | mo-382643 | **B** | ~700–1400 | 0 | 03_mo-382643.md |
| 4 | mo-412548 | **A−** | ~120–350 | 0 | 04_mo-412548.md |
| 5 | arxiv-1904.13284 | **B** | ~800–1600 | 0 | 05_arxiv-1904.13284.md |
| 6 | arxiv-2307.06069 | **B+** | ~350–900 | 0 | 06_arxiv-2307.06069.md |
| 7 | arxiv-2312.15845 | **B** | ~500–1100 | 0 | 07_arxiv-2312.15845.md |
| 8 | arxiv-2205.07144 | **A−** | ~200–500 | 0 | 08_arxiv-2205.07144.md |
| 9 | arxiv-2610.15234 | **B** | ~700–1500 | 0 | 09_arxiv-2610.15234.md |
| 10 | mse-2148523 | **C+** | ~1500–3500 | 0（多人 too_hard） | 10_mse-2148523.md |

说明：agent.txt 的 live 不是完备竞争信息；可能仍有不可见 batch PR。GitHub 搜索因 429 风险保持少量/未展开。

## 对抗自审修订表

| 题 | 最脆弱步 | 修订后信心 | 文件 |
|----|----------|------------|------|
| mo-472150 | 素数幂望远镜/`divisors_prime_pow` 形状 | **B−** | R01_mo-472150.md |
| mo-424136 | 偶 n 时 parts 单点 vs 两点分类 | **C+** | R02_mo-424136.md |
| mo-413429 | `card_noncyclic_ge_four` + 类方程；lean-pool 不复用 | **C+** | R03_mo-413429.md |
| mo-238012 | 全空间 `decide` 成本；改见证表+C(6,3) | **B−/C+** | R04_mo-238012.md |
| mo-84207 | `ordCompl` 与 `exists_eq_two_pow_mul_odd` 一致性 | **B**（竞争仍高） | R05_mo-84207.md |

## Codex 编译验证建议队列（成功概率 × 竞争）

### 前 5（先做）

1. **mo-137664**（A，一行 `fib_gcd`，desk 0 submit）
2. **mo-412548**（A−，Heine–Borel 现成引理）
3. **arxiv-2205.07144**（A−，化简后非负性/`linarith`）
4. **mo-202645**（A−，padic 范数；0 submit）
5. **arxiv-2307.06069**（B+，矩阵计算归纳）

### 其次

6. arxiv-2312.15845（加权和上界）  
7. mo-382643（zeta HasSum，换序工程）  
8. arxiv-1904.13284（TrivSqZeroExt 同构）  
9. arxiv-2610.15234（Ring.choose 分母）  
10. mse-2148523（长数论，烧额度）

### 结合前两批（若仍未提交）

继续优先：`mo-76136, mo-440451, mo-370427, mo-288505`（见 `lts_deep/README.md`）。

### 不优先

- `mo-84207`（×5 open）  
- `mo-413429` / `mo-472150` / `mo-424136`（长）  
- `mo-238012`（穷举工程）

## 方法与约束

- 题库：`/opt/lefttosolve/worktrees/h1/statements`（只读）
- 已排除：`lts_deep`/`lts_scout` 已覆盖 id；`solved.json` 已解 id
- 引理：本地 Mathlib `0df444a` 下 `rg`；✓本地 / 需确认
- 每题：完整数学、主+备路线、逐步 tactic 提示、对抗反驳；中文推理篇幅 ≥3000 字

## 文件清单

```
/workspace/handover/lts_deep3/README.md
01_mo-137664.md
02_mo-202645.md
03_mo-382643.md
04_mo-412548.md
05_arxiv-1904.13284.md
06_arxiv-2307.06069.md
07_arxiv-2312.15845.md
08_arxiv-2205.07144.md
09_arxiv-2610.15234.md
10_mse-2148523.md
R01_mo-472150.md
R02_mo-424136.md
R03_mo-413429.md
R04_mo-238012.md
R05_mo-84207.md
```

`.scratch/` 仅为中间缓存（API JSON 等），可忽略。

## 明确未做

- 未运行 Lean / lake / oma-check
- 未修改任何 git 仓库；未 push；未 git config
- 未大量 GitHub API；未 pkill；无密钥
- 未复用 lean-pool 的 5/8 证明代码
