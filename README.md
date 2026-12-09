# Unconditional Natural-Density-One Upgrade of Tao (2022) Remark 1.16 in Lean 4

Minimal, self-contained, Mathlib-only (`leanprover/lean4:v4.36.0`, Mathlib `v4.36.0`) Lean 4 formalisation resolving the unconditional natural-density-`1` upgrade posed in Remark 1.16 of `tao2019` (cited in [references.md](references.md)), isolated from `collatz-ccchallenge` (`Tao2022`) and split modularly so every `.lean` file stays strictly below `800` lines.

> **Scope note:** This formalisation establishes an unconditional natural-density-`1` theorem (`\forall f(n) \to +\infty`, almost all orbits in asymptotic natural density descend below `f(n)`). It does **not** claim a proof of the full Collatz conjecture.

## Main Theorems

- `CollatzSynthesis.unconditional_collatz_natural_density_one`: for every diverging function $f : \mathbb{N} \to \mathbb{R}$ ($f(n) \to +\infty$), the set $\{n \in \mathbb{N} : \mathrm{Col}_{\min}(n) < f(n)\}$ has asymptotic natural density $1$.
- `CollatzSynthesis.unconditional_syracuse_odd_natural_density_one`: via `CollatzSynthesis.syrOrbitMin_eq_collatzMin`, odd-integer Syracuse orbit minima satisfy $\mathrm{Syr}_{\min}(n) < f(n)$ with relative natural density $1$ on $2\mathbb{N} + 1$.
- `CollatzSynthesis.tao_remark_1_16_unconditional_natural_density_one`: conjunction of both natural-density-`1` theorems.
- `CollatzSynthesis.Tier3BClosure.unconditional_critical_lp_asymptotic_shell_density_bound`: unconditional quantitative polynomial transfer $O_p(\delta^{1 - 1/p})$ across all subcritical $p \in (1, 2)$ in [`SharpCriticalLpTransfer.lean`](lean4/CollatzSynthesis/SharpCriticalLpTransfer.lean).
- `CollatzSynthesis.Tier3BClosure.unconditional_critical_l2_subpoly_asymptotic_shell_density_bound`: unconditional critical $p = 2$ sub-polynomial dyadic-shell transfer endpoint $C_0 \delta^{1/2} \exp(C_1 \log(2 + \delta^{-1}) / \log(2 + \log(2 + \delta^{-1}))) + \varepsilon$ in [`CriticalL2SubpolyEndpoint.lean`](lean4/CollatzSynthesis/CriticalL2SubpolyEndpoint.lean).

## How We Arrived at the Proof (Bypassing Full 2D Fine-Scale $\ell^1$ Mixing)

Rather than proving a sum-conditioned 2D analogue of Proposition 1.14 where joint $(A_n, R_n)$ fine-scale $\ell^1$ oscillation tends to `0` (the route suggested in Remark 1.16 of `tao2019` and explored in Jaan Allikvere's July 2026 preprint), we first tested and falsified seven plausible analytic dead ends numerically using loop-free Python probes and an exact $s = 1 \dots 14$ Rust dynamic programme (`post-tao-density-bridge/DEAD_ENDS_TIER3B.md` in `collatz-lean4-draft-manuscripts`, see [references.md](references.md)): unweighted $L^2$ renewal norms hitting `5/3` (`DE-0024`), blind-spot masking reaching `2.9989` (`DE-0025`), mod-`3` parity bias floors (`DE-0026`), post-exhaustion active dispersion circularity (`DE-0032`), worst-case $L^\infty$ clumping (`DE-0036`, `DE-0037`), and unweighted fixed-slice $L^2$ linear drift (`DE-0038`).

Those falsifications led to upgrading `tao_theorem_1_3_harmonic` directly to natural density `1` via three machine-checked steps:

1. **Uniform-in-$\theta$ Twisted Proposition 1.17 & Step-Difference Decay:** Factoring unit-modulus $e^{i\theta(a_1 + a_2)}$ out of constant-sum halving pairs in Section 7 yields [`TwistedProposition117.lean`](lean4/CollatzAnalytic/TwistedProposition117.lean), $O((j + 1)^{-2})$ complex step decay in [`TwistedSection6StepDecay.lean`](lean4/CollatzSynthesis/TwistedSection6StepDecay.lean), and uniform $3$-adic KL regularity in [`TwistedZModKLCore.lean`](lean4/CollatzSynthesis/TwistedZModKLCore.lean).
2. **Pointwise $\ell^2 / \pi_F(w) \le \ell^1$ Cancellation & Slice $L \log L$ Orlicz Bound:** Cancelling the slice marginal $\pi_F(w)^{-1}$ pointwise before summing over $\mathbb{Z}/3^s\mathbb{Z}$ on the canonical drift slice gives $O(1/\sqrt{s})$ weighted DFT collision decay in [`TwistedMultiscaleDFT.lean`](lean4/CollatzSynthesis/TwistedMultiscaleDFT.lean) and a uniform $O(1)$ slice $L \log L$ Orlicz bound in [`ModularSliceOrliczBound.lean`](lean4/CollatzSynthesis/ModularSliceOrliczBound.lean).
3. **Pre-Exhaustion Drift-Weight Ceiling & Green Uniform Integrability:** Combining an explicit pre-exhaustion dyadic-shell drift-weight ceiling (`≤ 30000`) in [`PreExhaustionDriftWeight.lean`](lean4/CollatzSynthesis/PreExhaustionDriftWeight.lean) with sub-convex $L \log L$ Orlicz scaling in [`PreExhaustionOrliczBridge.lean`](lean4/CollatzSynthesis/PreExhaustionOrliczBridge.lean) proves uniform integrability of the Green Radon-Nikodym density, upgrading logarithmic density `0` to natural density `0`.

## Proof Architecture

All `75` `.lean` files (`74` library modules from `139` to `785` lines plus `KernelVerification.lean` at `107` lines, see [lean4/MANIFEST.md](lean4/MANIFEST.md)) depend exclusively on Mathlib `v4.36.0`, use only `[propext, Classical.choice, Quot.sound]`, and contain zero `sorryAx`, zero `Lean.ofReduceBool`, and zero `maxHeartbeats` overrides:

1. **Chernoff Local Limit & Exponential Tails:** `CollatzAnalytic.tao_lemma_2_2_tail` and `CollatzAnalytic.tao_lemma_2_2_pointwise`.
2. **Untwisted & Twisted 3-Adic Renewal Decay:** `CollatzAnalytic.tao_proposition_1_17`, `CollatzAnalytic.tao_twisted_proposition_1_17`, `CollatzAnalytic.tao_twisted_proposition_1_17_double_exp`, and fine-scale oscillation decay `CollatzAnalytic.syracIterDist_fine_scale_osc_decay`.
3. **First-Passage Stabilisation & Logarithmic Density:** `CollatzSynthesis.syracuse_first_passage_stabilization`, `CollatzSynthesis.tao_almost_bounded_orbits`, and `CollatzSynthesis.tao_theorem_1_3_harmonic`.
4. **Twisted Multiscale DFT, KL Regularity & Orlicz-Tauberian Natural-Density Closure:** `syracIterDist_kl_regularity`, `unconditional_twisted_liftDiffC_l1_inv_sq_decay`, `unconditional_track_3_1_weighted_dft_collision_bound`, `unconditional_modular_slice_orlicz_bound`, `drift_weight_sum_uniform_bound`, `unconditional_green_uniform_integrability`, and `tao_remark_1_16_unconditional_natural_density_one`.
5. **Quantitative Critical-$L^p$ (`p \in (1, 2)`) & Critical $p = 2$ Sub-Polynomial Endpoint:** `stationary_l2_poly_bound`, `unconditional_critical_lp_full_dyadic_shell_transfer_bound`, `unconditional_critical_lp_asymptotic_shell_density_bound`, and `unconditional_critical_l2_subpoly_asymptotic_shell_density_bound` (total `24` principal declarations audited in [lean4/KernelVerification.lean](lean4/KernelVerification.lean) and logged in [lean4/AXIOM_AUDIT_LOG.txt](lean4/AXIOM_AUDIT_LOG.txt)).

## Quick Verification

```bash
cd lean4 && lake build
cd .. && python3 simulations/verify_lean4_kernel.py --rebuild
```

The kernel verifier [simulations/verify_lean4_kernel.py](simulations/verify_lean4_kernel.py) checks exact disk parity across all `75` `.lean` files, compiles the package, audits `24/24` milestone theorems via `#print axioms`, and rewrites `lean4/AXIOM_AUDIT_LOG.txt`.

## Citation

If you use this formalisation or verification suite, please cite [CITATION.cff](CITATION.cff) (Concept DOI `10.5281/zenodo.24926983`, `v1.0.0` Version DOI `10.5281/zenodo.24926984`, key `tao2022-remark116-natural-density` in [references.md](references.md)), acknowledging derivation from `collatz-ccchallenge` (`Tao2022`, Concept DOI `10.5281/zenodo.24682230`) and `collatz-lean4-verified` (DOI `10.5281/zenodo.24649155`).

## Licence & Attribution

Licensed under the **Apache License, Version 2.0** ([LICENSE](LICENSE)) (`SPDX-License-Identifier: Apache-2.0`). Any redistribution must retain the attribution notices in [NOTICE](NOTICE) and [CITATION.cff](CITATION.cff).

<!-- APAF Bioinformatics | README.md | Approved | 2026-12-10 -->
