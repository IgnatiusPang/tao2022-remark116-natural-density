# Lean 4 Kernel Manifest (`tao2022-remark116-natural-density`)

Self-contained Mathlib-only (`leanprover/lean4:v4.36.0`, Mathlib `v4.36.0`) Lean 4 formalisation of the unconditional natural-density-one upgrade of Terence Tao (2022) Remark 1.16 (`tao2019` in [references.md](../references.md)), extracted and modularly pruned from `Tao2022` (`collatz-ccchallenge`).

All `75` `.lean` files (`74` library modules from `139` to `785` lines, plus `KernelVerification.lean` at `107` lines) stay strictly below `800` lines (hard cap `< 1,000` lines) with zero `sorryAx`, zero `Lean.ofReduceBool`, zero cross-file `private` clone stems, zero `maxHeartbeats` overrides, and standard Lean axioms `[propext, Classical.choice, Quot.sound]`.

## Audited Milestone Theorems (`KernelVerification.lean`)

1. `CollatzAnalytic.tao_lemma_2_2_tail` (`CollatzAnalytic/ChernoffExpTail.lean`)
2. `CollatzAnalytic.tao_lemma_2_2_pointwise` (`CollatzAnalytic/ChernoffLocalLimitMain.lean`)
3. `CollatzAnalytic.tao_proposition_1_17` (`CollatzAnalytic/Section7Proposition117Main.lean`)
4. `CollatzAnalytic.tao_twisted_proposition_1_17` (`CollatzAnalytic/TwistedProposition117.lean`)
5. `CollatzAnalytic.syracIterDist_fine_scale_osc_decay` (`CollatzAnalytic/Section6FineScaleDecay.lean`)
6. `CollatzSynthesis.syracuse_first_passage_stabilization` (`CollatzSynthesis/FirstPassageStabilizationMain.lean`)
7. `CollatzSynthesis.tao_almost_bounded_orbits` (`CollatzSynthesis/FirstPassageStabilizationMain.lean`)
8. `CollatzSynthesis.tao_theorem_1_3_harmonic` (`CollatzSynthesis/TaoTheorem13Harmonic.lean`)
9. `CollatzSynthesis.Tier3BClosure.syracIterDist_kl_regularity` (`CollatzSynthesis/TwistedZModKLCore.lean`)
10. `CollatzSynthesis.Tier3BClosure.unconditional_twisted_liftDiffC_l1_inv_sq_decay` (`CollatzSynthesis/TwistedSection6StepDecay.lean`)
11. `CollatzSynthesis.Tier3BClosure.unconditional_track_3_1_weighted_dft_collision_bound` (`CollatzSynthesis/TwistedMultiscaleDFT.lean`)
12. `CollatzSynthesis.Tier3BClosure.unconditional_modular_slice_orlicz_bound` (`CollatzSynthesis/ModularSliceOrliczBound.lean`)
13. `CollatzSynthesis.Tier3BClosure.drift_weight_sum_uniform_bound` (`CollatzSynthesis/PreExhaustionDriftWeight.lean`)
14. `CollatzSynthesis.Tier3BClosure.unconditional_green_uniform_integrability` (`CollatzSynthesis/PreExhaustionOrliczBridge.lean`)
15. `CollatzSynthesis.unconditional_collatz_exceptional_nat_density_zero` (`CollatzSynthesis/UnconditionalNaturalDensityOne.lean`)
16. `CollatzSynthesis.unconditional_collatz_natural_density_one` (`CollatzSynthesis/UnconditionalNaturalDensityOne.lean`)
17. `CollatzSynthesis.syrOrbitMin_eq_collatzMin` (`CollatzSynthesis/UnconditionalNaturalDensityOne.lean`)
18. `CollatzSynthesis.unconditional_syracuse_odd_natural_density_one` (`CollatzSynthesis/UnconditionalNaturalDensityOne.lean`)
19. `CollatzSynthesis.tao_remark_1_16_unconditional_natural_density_one` (`CollatzSynthesis/UnconditionalNaturalDensityOne.lean`)
20. `CollatzAnalytic.tao_twisted_proposition_1_17_double_exp` (`CollatzAnalytic/TwistedProposition117.lean`)
21. `CollatzSynthesis.Tier3BClosure.stationary_l2_poly_bound` (`CollatzSynthesis/StationaryL2PolyBound.lean`)
22. `CollatzSynthesis.Tier3BClosure.unconditional_critical_lp_full_dyadic_shell_transfer_bound` (`CollatzSynthesis/SharpCriticalLpTransfer.lean`)
23. `CollatzSynthesis.Tier3BClosure.unconditional_critical_lp_asymptotic_shell_density_bound` (`CollatzSynthesis/SharpCriticalLpTransfer.lean`)
24. `CollatzSynthesis.Tier3BClosure.unconditional_critical_l2_subpoly_asymptotic_shell_density_bound` (`CollatzSynthesis/CriticalL2SubpolyEndpoint.lean`)

<!-- APAF Bioinformatics | MANIFEST.md | Approved | 2026-12-10 -->
