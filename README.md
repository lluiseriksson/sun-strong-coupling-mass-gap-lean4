# A Volume-Uniform Strong-Coupling Mass Gap for SU(k) Lattice Yang-Mills Theory in Lean 4

- **Author:** Lluis Eriksson (Independent Researcher, Östersund, Sweden · `editor@airr.science`)
- **Licenses:** Verification code & scripts under `MIT` (`LICENSE`); manuscript under `CC-BY-4.0`.

## Summary

Machine-checked Lean 4.29.0-rc6 proof of a volume-uniform operator mass gap for pure $\mathrm{SU}(k)$ ($k \ge 2$) Wilson lattice Yang-Mills theory on periodic 3D spatial tori $(\mathbb{Z}/N\mathbb{Z})^3$ ($N \ge 2$) at fixed lattice spacing in the strong-coupling window $0 < \beta \le \frac{1}{4}\log(393/392)$:
$$0 < \|T - P_\Omega\| \le \frac{1}{2}, \qquad \|T^n - P_\Omega\| \le 2^{-n}, \qquad \operatorname{spec}_{\mathbb{R}} T \subseteq \{1\} \cup [0, \tfrac{1}{2}].$$
Also includes the finite-graph cycle criterion for nontrivial fluctuations, finite-volume Osterwalder-Schrader Hamiltonian reconstruction, a discrete subsequential thermodynamic limit with a surviving plaquette variance lower bound, and equivariant Peter-Weyl harmonic analysis. All 252 audited Lean oracle declarations depend only on standard axioms (`[propext, Classical.choice, Quot.sound]` or `[propext, Quot.sound]`, zero `sorry`/`admit`/`axiom`), independently kernel-replayed with `leanchecker -v`.

**Honest scope:** Strong-coupling lattice mass gap is classical (Wilson 1974, Lüscher 1977, Osterwalder-Seiler 1978); all mass bounds are in lattice units at fixed spacing. Weak coupling, the continuum limit, and the Clay Millennium Problem on $\mathbb{R}^4$ remain open.

## Reproduce Exact Arithmetic & Test Suite

```bash
python3 -W error verify/verify_zero_float.py
python3 -W error -m pytest -q verify/tests
```
