# Rule #1395 | HELD for blind manuscript review

**Local review copy only. No push, deposit or submission.** The gate applies to this exact manuscript and verification package. Prior reviews of source worktrees do not clear this PDF.

**A volume-uniform strong-coupling mass gap for SU(k) lattice Yang-Mills theory in Lean 4**  
Lluís Eriksson · 15 A4 pages · fixed lattice spacing · positive-sign normalized Wilson weight

| Artifact | SHA-256 |
| --- | --- |
| `paper/main.pdf` | `14ad59f0e77dbbdadcda1c05006cc7d3fa044b0d364bbd8c46431f803af2015d` |
| `paper/main.tex` | `b967ec9b7677c7d7b12aba29739027712256ae1aec39fd2f0955aaac2005a84f` |
| `verify/verify_zero_float.py` | `6ea5f03432d1ff0319932ceebd5f1030cc26e4f16817aa81c9d033fd6d5fe298` |
| `verify/tests/test_verify.py` | `2af5a45414651f8e1a271b5c6d6034d3091cad28542d72faa483910f2e3b6266` |

## Four layers

1. **Formal proof.** The four existing worktrees are read-only inputs. The pinned proof commits below identify the Lean declarations. The paper does not assume that the separate Peter-Weyl branch was merged into the graph proof.
2. **Mathematical exposition.** [The manuscript](paper/main.pdf) and [TeX source](paper/main.tex) give the proof of the uniform estimate, its fixed-volume prerequisites and the two reconstruction statements. Theorem 1 is proved on page 9.
3. **Exact controls.** [The independent verifier](verify/verify_zero_float.py) and [regression tests](verify/tests/test_verify.py) check finite combinatorics, rational inequalities and normalization. They do not prove the compact-group or infinite-volume theorems.
4. **Review evidence.** The tables below link every numbered statement to one primary declaration. [Retained axiom readouts](verify/oracles), [Lean replay](verify/replay_lean.sh), [cross-checks](verify/check_package.py) and [checksums](SHA256SUMS) allow the reviewer to check the linkage.

## Source and oracle keys

Each key identifies one proof commit, one global oracle source and one focused output. All paths are relative to the worktree named in the row. The default parent is `/srv/work/pc-main/eriksson-prog-spine`. The scripts accept `SPINE_ROOT` to change it.

| Key | Worktree | Proof commit | Focus starts at oracle line | Readouts | Replayed modules |
| --- | --- | --- | ---: | ---: | ---: |
| r4 | `spine-m3b-r4-cube` | `e5fa08ad0a13b0ac2d250f2fd14798e315828554` | 3227 | 125 | 13 |
| os | `spine-m3-4d-os-synthesis` | `9af92b2737c32c204223e2a440806cbbcd9238c6` | 3380 | 38 | 20 |
| limit | `spine-m3-thermo-limit` | `da662155eef269b7b2a4bbc3df1fb9a1edff0518` | 3420 | 24 | 14 |
| pw | `spine-m1-r2-equivariant` | `aa71a5d72b1374be2b629ceeb04faed4e1ddc557` | 3250 | 65 | 5 |

The first digest in each row hashes the full committed `oracle_check.lean`. The second hashes fresh stdout from the focused block beginning at the listed line and extending to EOF, prefixed with `import YangMillsCore` and a newline. File names refer to the unmodified stdout, including line wrapping and final newlines.

| Key | Full oracle source SHA-256 | Focused oracle stdout SHA-256 |
| --- | --- | --- |
| [r4](verify/oracles/r4.txt) | `ef0f65ed4e658831f038b8f049f2e5674812eb0680c426b158542ae7a00cac0c` | `9c3b96b0b9d2afa8a279428d05b8f94570347ef18dd091020bd11be0006dfbca` |
| [os](verify/oracles/os.txt) | `29a9fb2e312f76fb1437f76284d59b4460418bd344e8a03afb66925b35186129` | `54a4af4d2c4404b10baf0effef393a9a1087aa3794ed9bf61f7660dcef2b7eab` |
| [limit](verify/oracles/limit.txt) | `602940abcfbc81bf7b815c32bd1fa2dc175020dc0b49e9c8794f924aa66727d8` | `d8db6c9d1e5fed4fefbe964c4d1cade00e6edefe9d1f8d71f557be78648eba7b` |
| [pw](verify/oracles/pw.txt) | `c04e5d988f18148ae16901516c631d9766f0b17c24257735b21169751b70d414` | `ab364abda1ad69bfb69e0adaf4e686202c7b0380a0faaed626080f3172e40785` |

### PDF to Lean correspondence

The PDF page is where the statement begins. The key supplies the exact commit and oracle hashes above. The final column is a one-based physical line number in `verify/oracles/<key>.txt`, including continuation lines. The map uses the original fully qualified names, even where the paper states just the relevant fields of a larger Lean package.

| Statement | Page | Key | Source and line | Lean declaration | Output line |
| --- | ---: | --- | --- | --- | ---: |
| Theorem 1 | 1 | r4 | `YangMills/OS/WilsonSpatialTorus.lean:131` | `YangMills.OS.SpatialGraph.sun_3d_uniform_gap` | 125 |
| Lemma 2 | 3 | r4 | `YangMills/OS/WilsonGraphTransfer.lean:50` | `YangMills.OS.SpatialGraph.strict_positive` | 43 |
| Proposition 3 | 4 | r4 | `YangMills/OS/WilsonGraphTransfer.lean:79` | `YangMills.OS.SpatialGraph.sun_graph_gap` | 46 |
| Theorem 4 | 4 | r4 | `YangMills/OS/WilsonGraphTransfer.lean:163` | `YangMills.OS.SpatialGraph.projected_pos_iff` | 53 |
| Proposition 5 | 5 | r4 | `YangMills/OS/WilsonGraphPath.lean:172` | `YangMills.OS.SpatialGraph.sun_graph_gibbs_pair` | 66 |
| Lemma 6 | 6 | r4 | `YangMills/OS/WilsonClusterSwap.lean:155` | `YangMills.OS.SpatialGraph.disconnected_cancel` | 109 |
| Lemma 7 | 7 | r4 | `YangMills/OS/TemporalClusters.lean:107` | `YangMills.OS.TemporalClusters.connection_bound` | 86 |
| Proposition 8 | 8 | r4 | `YangMills/OS/WilsonUniformGap.lean:23` | `YangMills.OS.SpatialGraph.sun_graph_cluster_bound` | 110 |
| Lemma 9 | 8 | r4 | `YangMills/OS/TemporalGap.lean:82` | `YangMills.OS.VacuumTransfer.gap_of_total_even` | 35 |
| Theorem 10 | 8 | r4 | `YangMills/OS/WilsonUniformGap.lean:45` | `YangMills.OS.SpatialGraph.sun_graph_strong_gap` | 112 |
| Lemma 11 | 9 | r4 | `YangMills/OS/WilsonSpatialTorus.lean:98` | `YangMills.OS.SpatialGraph.torus_load` | 123 |
| Theorem 12 | 10 | os | `YangMills/OS/WilsonTorusOS.lean:114` | `YangMills.OS.SpatialGraph.sun_3d_spatial_os` | 38 |
| Theorem 13 | 11 | limit | `YangMills/OS/WilsonThermoLimit.lean:155` | `YangMills.OS.SpatialGraph.sun_3d_thermo_limit` | 24 |
| Theorem 14 | 13 | pw | `YangMills/ClayCore/PeterWeylEquivariant.lean:312` | `YangMills.ClayCore.sunPeterWeylDecomposition_equivariant` | 97 |
| Proposition 15 | 14 | pw | `YangMills/ClayCore/PeterWeylWilson.lean:118` | `YangMills.ClayCore.sunHaarProb_plancherel_normalizedWilsonClassWeight` | 114 |

### Reading the statements

- **Theorem 1.** At r4, `YangMills.OS.TransferGap` in `YangMills/OS/TemporalGap.lean:117` packages the normalized vacuum, self-adjointness, positivity, bound, strict upper rate, powers including time zero, real spectrum and fixed line. The second conjunct gives the qualitative strict lower bound. The hypothesis uses `window 49`. At os, `YangMills.OS.SpatialGraph.window_49` proves its literal logarithmic value. The inequality for the finite mass defined by the negative log follows by monotonicity. The endpoint arithmetic saturates the rate estimate, without implying saturation of the operator bound.
- **Sections 2 to 4.** At r4 the eigenfunction is built by `YangMills.OS.Slice.Bounds.perron`. The strict form estimate uses `YangMills.OS.Slice.strict_of_gram`. The fixed-graph comparison uses `YangMills.OS.Slice.Ground.gap`. These earlier dependencies are read through the pinned imports. For the path law see `YangMills.OS.SpatialGraph.wilson_frame`, `YangMills.OS.SpatialGraph.graph_partition`, `YangMills.OS.SpatialGraph.endpointCov_eq` and `YangMills.OS.SpatialGraph.observable_dense`.
- **Sections 5 to 8.** At r4 use `YangMills.OS.Slice.Ground.doubled_pair`, `YangMills.OS.SpatialGraph.double_weight`, `YangMills.OS.TemporalClusters.peel`, `YangMills.OS.TemporalClusters.charge_step`, `YangMills.OS.SpatialGraph.degree_bound` and `YangMills.OS.realDecay.bound`. The common-window route uses `YangMills.OS.SpatialGraph.sun_uniform_strong_gap` and `YangMills.OS.SpatialGraph.sun_torus_strong_gap`. The paper specializes the local rate directly. The conditional axis-limit bridge is unnecessary. The torus identification uses `YangMills.OS.SpatialGraph.torus_holonomy` and `YangMills.OS.SpatialGraph.torus_action`. The counted side-two load 17 is a finite control. The formal bound used is 49.
- **Theorem 12.** At os the fields of `YangMills.OS.SpatialMassGap` include the time package, self-adjointness and unboundedness. See `YangMills.OS.SpatialGraph.Torus.physical_nat`, `YangMills.OS.SpatialGraph.Torus.gibbs` and `YangMills.OS.SpatialGraph.Torus.hamiltonian_gap`. The Gibbs identity is for integer times. Continuous time here is interpolation in finite spatial volume.
- **Theorem 13.** At limit the fields of `YangMills.OS.SpatialGraph.Thermo.Limit`, including `massive.bounds`, and `YangMills.OS.SpatialGraph.Thermo.SpatialTransfer` supply the conclusions. See `YangMills.OS.SpatialGraph.Thermo.limit_of_tendsto`, `YangMills.OS.SpatialGraph.Thermo.volume_variance` and `YangMills.OS.TwoSided.Massive.reconstruct`. The limit gives a discrete real transfer with projected norm at most one half. Positive variance at time zero does not establish injectivity, a positive projected norm, uniqueness of the law, or a full-space logarithmic Hamiltonian.
- **Section 11.** At pw, `YangMills.ClayCore.sunHaarProb_isHilbertSum`, `YangMills.ClayCore.sunPeterWeylDecomposition_apply`, `YangMills.ClayCore.sun_characterSpan_closure` and `YangMills.ClayCore.sunHaarProb_hasSum_convolution` support the surrounding discussion. The single-weight reconstruction is in Haar L². The kinetic proof in Lemma 2 uses real Gram coordinates.

### Source reports and review status

The following report commits are distinct from the proof commits where documentation followed the code.

| Key | Report | Report revision |
| --- | --- | --- |
| r4 | `SPINE_M3B_R4_REPORT.md` | `7548fcf893e7126daa0741624748bae3a762ce92` |
| os | `SPINE_M3_4D_OS_SYNTHESIS_REPORT.md` | `35e861735c595a45ead3291d5b34c4a515d38fff` |
| limit | `SPINE_M3_THERMO_LIMIT_REPORT.md` | `da662155eef269b7b2a4bbc3df1fb9a1edff0518` |
| pw | `SPINE_M1_R2_REPORT.md` | `6eb802c0b6953167c1b8fc170a6d4425a1666ae2` |

The supplied review history described double passes. The local untracked evidence available during preparation was incomplete. The r4 Gemini JSON records `PASS_MERGE_READY`, but `audits/FABLE_REDTEAM_M3B_R4.md` still contains `ORACLE_PLACEHOLDER` and `VERDICT_PLACEHOLDER`. For os and pw both local verdicts record `PASS_MERGE_READY`. At limit the Fable report records that verdict and no completed blind Gemini result was found. These observations refer only to the named source worktrees. No approval of this manuscript is asserted.

## Checks performed

- The final pdfLaTeX pass on TeX Live 2023 produced 15 A4 pages with zero warnings, zero overfull or underfull boxes, and no missing glyph reports. Source and PDF text contain no em or en dashes. Two separate builds produced the same PDF digest.
- Python 3.12.3 with pytest 9.2.0 passed 29 tests under `-W error`. The verifier returned `AST=(0,0,0)` for inexact numeric literals, true divisions and inexact conversions. Counts use integers and rational values use `Fraction`. The checks include nine tori, the open ladder and cube, 764 cyclic and 341 acyclic graphs, 112 activity corners, the replica sum and an independently derived two-state covariance.
- Lean 4.29.0-rc6, commit `00659f8e6071d7e46131ed643bf8003b99b044e9`, with Mathlib `07642720480157414db592fa85b626dafb71355b`. The four worktree manifests share SHA-256 `1c72b465ab37a0418de6f82573c18bb0e79f9e0165e901fd9da0ddabecdb2611`. The proof sources, manifest, toolchain and oracle checker were compared with the pinned commits.
- The repository oracle checker accepted all 252 focused readouts in order. Of these, 249 list exactly `[propext, Classical.choice, Quot.sound]` and three list `[propext, Quot.sound]`. No nonstandard dependency occurred. The os, limit and pw focused digests match their reports. The r4 focused digest was measured here. No full global oracle run is claimed for this package.
- Lean's `leanchecker` replayed the declarations of all 52 changed modules under `YangMills/` against their imported environments. The [combined replay list](verify/oracles/kernel-replay.txt) contains the successful batches and matches the four commit diffs. The replay used existing compiled imports. It does not constitute a clean-clone source rebuild, independent kernel implementation or check of every upstream module.

## Local reproduction

From the package root, `make check` runs the rational verifier, pytest, PDF and map checks and file hashes. It uses Python, pytest, Poppler, GNU Make and coreutils. `make pdf` rebuilds from source in a temporary directory with pdfLaTeX and rejects final-pass diagnostics. Fonts and TeX versions can affect the digest. The supplied PDF is the review target.

With the four original worktrees present, `make sources` checks the saved readouts against the pinned oracle blocks and verifies the source line references. For fresh focused readouts and module replay against already built imports, use the commands below. Set `LEAN_429_ROOT` to the Lean toolchain root if it is outside the standard Elan layout.

```sh
make check
make sources
bash verify/replay_lean.sh axioms
bash verify/replay_lean.sh kernel
```

The latter checks use no Lake build and write their temporary files outside the source worktrees. A clean rebuild would require separate disposable checkouts of each proof commit and the pinned dependencies. The source reports describe their own build procedures.

**Scope for review.** Osterwalder and Seiler (1978) receive explicit credit on page 1. The physical strong-coupling phenomenon is classical. Neither the finite-volume nor the subsequential result takes a continuum limit. Weak coupling, continuum scaling and the Clay Millennium Problem remain open. No external delivery has been performed.
