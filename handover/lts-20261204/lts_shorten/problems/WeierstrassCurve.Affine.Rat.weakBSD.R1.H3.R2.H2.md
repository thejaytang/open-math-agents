# WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2

- 类别：A 现成可用（我方 ACCEPTED 证明已比 main 短）
- 我方 PR：#171598（open，GitHub check success）
- main 上的证明作者：Jakeybakeypants #122372（step）
- main 长度（prooflen 口径）：**106434**；替换门槛：新长度 ≤ **101112**
- 我方 ACCEPTED 文件：`/opt/lefttosolve/runs/h11/20261201T171928-WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2/proof.lean`，长度 68650
- 结论：满足 5%/20 字符规则，比 main 短 37784 字符（35.5%）

## 依据与删减说明

- PR 分支上的文件长 68650，main 上的长 106434，我方短 35.5%。reduction 文件与检查器缓存一致，没有变化。
- 证明改编自 Alex Naka 的 two-descent 开发（commit c4b5e57cf7），文件头已注明。main 上的文件另有 @carterleffen 和 @Jakeybakeypants 的 Credit，替换时建议保留他们的署名注释。

## 风险

- 文件很大，检查耗内存多，建议放在内存空闲时跑。

## 给 Codex 的验证步骤（只建议，未执行）

1. 把 `/opt/lefttosolve/runs/h11/20261201T171928-WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2/proof.lean` 放到某个 worker 的 `proofs/WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2.lean`（基于最新的 upstream/main）。
2. 运行 `python3 tools/prooflen.py <main 上的文件> proofs/WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2.lean`，应输出 `shorter`。
3. 用 `oma-check` 做官方检查（要拿锁，约 7.6GiB 内存）。只有 ACCEPTED 且公理只含 propext、Classical.choice、Quot.sound 才继续。
4. 过 Gatekeeper 清关并取得用户批准后，用当前客户端运行 `tools/oma.sh submit WeierstrassCurve.Affine.Rat.weakBSD.R1.H3.R2.H2`；已有 PR 的会更新原 PR。
