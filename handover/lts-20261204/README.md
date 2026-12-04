# LTS 同步包（目标：fork thejaytang/open-math-agents 的新分支 `handover/lts-20261204`）

本目录是**交接文档包**，不是提交包：

- **不含任何 `.lean` 文件**（Gatekeeper 终验决定：全部草稿删除）。包里只有 md / json / tsv / 脚本 / 索引。各 md 报告里内嵌的 Lean 代码块只是文档文字，不是可提交的证明文件。
- 总览与各目录 README 里提到的 `lean/`、`cand/`、`cand_revised/`、`revised/`、`stmt/`、`lean_batch/` 目录在本包中不存在；相关 md 顶部已加“lean 草稿未随包”一行（说明见 `LEAN_DRAFTS_INDEX.NOTE.md`）。
- `LEAN_DRAFTS_INDEX.tsv` 保留，列出曾经存在的 143 个草稿文件名，**每一项都标“未随包”**。
- **没有任何名为 `proofs/` 或 `statements/` 的目录**。
- 已编译/待提交的证明（`lts_compiled_*`、`lts_ready/_work/ext`、`lts_ready/precheck/*/proof.lean`）一律不在本包。
- 排除：他人证明副本（`main/`、`ext/`）、`_tools`、`lean_batch`、大数据文件（>5MB 或 >120KB 的数据表）、`venv`/`.lake`/`build`/`__pycache__`。
- 已剥离投资/持仓/券商/密钥/额度/调度类内容的两份总览：`HANDOVER_20261204_final.md`、`HANDOVER_quant_and_lts.md`。
- 涉及他人证明或署名争议的题（mo-209033、mo-459972 的 w2、oeis-a117351 的 mariebks 拷贝）只在文档里被**说明**，没有任何对应文件放入本包。
- 目标：fork `thejaytang/open-math-agents` 的新分支 `handover/lts-20261204`，整包放在该分支的子目录 `handover/lts-20261204/` 下；只推分支，不碰 fork 的 main。

## 目录
| 路径 | 内容 |
|---|---|
| `HANDOVER_20261204_final.md`, `HANDOVER_quant_and_lts.md` | 总览（已剥离） |
| `LTS_pr_audit.md` | 我方 PR 与本地 ACCEPTED 的核查 |
| `lts_deep_index.md` | 新题草稿的编译优先级总表 |
| `lts_ready/` | 提交就绪清单（`README.md`、`ready.tsv`），`_work/` 只含小脚本与小清单 |
| `lts_deep/ lts_deep3/ lts_deep4/ lts_deep5/ lts_deep6/` | 各批深度草稿（md） |
| `lts_scout/ lts_scout2/` | 侦察 |
| `lts_shorten/ lts_shorten2/` | 更短证明候选（说明文档与脚本） |
| `lts_namecheck/` | 引理名静态核对报告（不含 `_tools`、不含修订的 .lean 草稿） |
| `lts_reexport/` | 一行重新导出候选（说明与脚本；不含 `lean_batch`、`_work` 大文件） |
