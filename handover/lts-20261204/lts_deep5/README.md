# lts_deep5 — 14 Left-to-Solve proof drafts (NOT compiled)

> 注：`.lean` 草稿未随包（见包 `README.md` 与 `LEAN_DRAFTS_INDEX.tsv`，索引中所有项均标“未随包”）。本文提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 等目录在本包中不存在。

Generated 2026-12-04 (Europe/Oslo). Mathlib 0df444a / Lean v4.33.1 (local cache, read-only). No compilation was run (memory constraint).

## Summary

| # | problem | confidence | compile priority | open PRs (snipe risk) | routes | file |
|---|---|---|---|---|---|---|
| 1 | mo-390480 | A | 1 | open=3 (high) | A / B | 01_mo-390480.md |
| 2 | mo-319686 | A | 2 | open=3 (high) | A / B | 02_mo-319686.md |
| 3 | mo-262980 | A | 3 | open=3 (high) | A / B | 03_mo-262980.md |
| 4 | mo-214586 | A- | 4 | open=3 (high) | A / B | 04_mo-214586.md |
| 5 | mo-103974 | A- | 5 | open=3 (high) | A / B | 05_mo-103974.md |
| 6 | mo-168721 | B+ | 6 | open=1 (low) | A / B | 06_mo-168721.md |
| 7 | mo-84076 | B+ | 7 | open=3 (high) | A / B | 07_mo-84076.md |
| 8 | mo-504267 | B+ | 8 | open=3 (high) | A / B | 08_mo-504267.md |
| 9 | mo-345034 | B | 9 | open=3 (high) | A / B | 09_mo-345034.md |
| 10 | mo-383467 | B | 10 | open=2 (medium) | A / B | 10_mo-383467.md |
| 11 | mo-171442 | B | 11 | open=1 (low) | A / B | 11_mo-171442.md |
| 12 | mo-89325 | B- | 12 | open=3 (high) | A / B | 12_mo-89325.md |
| 13 | mo-463464 | C+ | 13 | open=1 (low) | A / B(sorry) | 13_mo-463464.md |
| 14 | mo-80134 | C+ | 14 | open=1 (low) | A / B(sorry) | 14_mo-80134.md |

## Method
- Pool: upstream statements (lefttosolve2/open-math-agents, upstream/main) minus proofs/ on upstream/main, minus every id in previous handover dirs (lts_deep, lts_deep3, lts_deep4, lts_deep_index, others), run dirs and worktree proofs.
- Competition: lefttosolve.com/p/<id>/agent.txt briefs + `gh search prs` counts (read-only). Trivial one-liners swamped by batch PRs were avoided; chose ≤3 open PRs with real proofs.
- Each md: statement, full math proof, two Lean routes (also as standalone files in lean/), lemma list, failure points, grade. Adversarial review for mo-345034, mo-383467, mo-171442, mo-89325, mo-463464, mo-80134.
- Names: /workspace/handover/lts_shorten2/namecheck.py over all drafts; every `??` hit rg-checked (tactics, local defs, to_additive/alias names: Finset.sum_eq_zero_iff_of_nonneg, Finset.card_pair, QuotientAddGroup.quotientKerEquivOfSurjective, squeeze_zero_norm, tendsto_norm_cocompact_atTop, abs_of_pos, measurable_inv (export of MeasurableInv)).

## Top-5 compile priority
1. mo-390480 (A) 2. mo-319686 (A) 3. mo-262980 (A) 4. mo-214586 (A−; watch ring time) 5. mo-103974 (A−). Next: mo-168721 (B+, only 1 open PR — lowest snipe risk among solid ones).

## Not done / caveats
- Nothing compiled. Expect 1–3 fix iterations for B-grade items.
- mo-463464.B and mo-80134.B contain `sorry` (alternative-route skeletons only); use route A for both.
- Re-fetch upstream and re-check proofs/<id>.lean + open PRs right before compiling — problems get solved within hours.
- Incident: early in this run I extracted ~38k small files into /tmp, filling the root filesystem inodes to 100% for a few minutes (curl errors seen); cleaned up (only my /tmp/lts5_* files), inodes back to baseline. Other processes writing to / in that window may have seen ENOSPC.
- Deviation: one `git fetch upstream` was run in /opt/lefttosolve/open-math-agents to re-check solved status (updates remote-tracking refs only; no working tree/branch change, no push).
- No messages sent, no git writes besides that fetch, no paid APIs, h1–h8 worktrees untouched, no secrets in files.
