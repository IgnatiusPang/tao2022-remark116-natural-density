/-
Copyright (c) 2026 Ignatius Pang.
SPDX-License-Identifier: Apache-2.0
-/
import CollatzAnalytic.ChernoffExpTail
import CollatzAnalytic.ChernoffLocalLimitMain
import CollatzAnalytic.Section7Proposition117Main
import CollatzAnalytic.TwistedProposition117
import CollatzAnalytic.Section6FineScaleDecay
import CollatzSynthesis.FirstPassageStabilizationMain
import CollatzSynthesis.TaoTheorem13Harmonic
import CollatzSynthesis.TwistedZModKLCore
import CollatzSynthesis.TwistedSection6StepDecay
import CollatzSynthesis.TwistedMultiscaleDFT
import CollatzSynthesis.ModularSliceOrliczBound
import CollatzSynthesis.PreExhaustionDriftWeight
import CollatzSynthesis.PreExhaustionOrliczBridge
import CollatzSynthesis.UnconditionalNaturalDensityOne
import CollatzSynthesis.CriticalL2SubpolyEndpoint

/-!
# End-to-End Lean 4 Kernel Verification (`tao2022-remark116-natural-density/KernelVerification`)

Explicitly resolves, type-checks, and prints the kernel axiom footprint of the 24 principal
declarations culminating in the unconditional natural-density-one closure of Tao (2022) Remark 1.16
(`CollatzSynthesis.tao_remark_1_16_unconditional_natural_density_one`) and its quantitative
critical-`L^p` (`p ∈ (1, 2)`) and critical `p = 2` sub-polynomial endpoints.
-/

-- Layer 1 & 2: Multi-Dimensional Chernoff & Fourier Decay
#check @CollatzAnalytic.tao_lemma_2_2_tail
#print axioms CollatzAnalytic.tao_lemma_2_2_tail

#check @CollatzAnalytic.tao_lemma_2_2_pointwise
#print axioms CollatzAnalytic.tao_lemma_2_2_pointwise

#check @CollatzAnalytic.tao_proposition_1_17
#print axioms CollatzAnalytic.tao_proposition_1_17

#check @CollatzAnalytic.tao_twisted_proposition_1_17
#print axioms CollatzAnalytic.tao_twisted_proposition_1_17

-- Layer 3 & 4: Section 6 Fine-Scale Decay & Tao (2022) Theorem 1.3 (Logarithmic Density)
#check @CollatzAnalytic.syracIterDist_fine_scale_osc_decay
#print axioms CollatzAnalytic.syracIterDist_fine_scale_osc_decay

#check @CollatzSynthesis.syracuse_first_passage_stabilization
#print axioms CollatzSynthesis.syracuse_first_passage_stabilization

#check @CollatzSynthesis.tao_almost_bounded_orbits
#print axioms CollatzSynthesis.tao_almost_bounded_orbits

#check @CollatzSynthesis.tao_theorem_1_3_harmonic
#print axioms CollatzSynthesis.tao_theorem_1_3_harmonic

-- Layer 5: Twisted Section 6, Multiscale DFT, & Pre-Exhaustion L log L Orlicz Bridge
#check @CollatzSynthesis.Tier3BClosure.syracIterDist_kl_regularity
#print axioms CollatzSynthesis.Tier3BClosure.syracIterDist_kl_regularity

#check @CollatzSynthesis.Tier3BClosure.unconditional_twisted_liftDiffC_l1_inv_sq_decay
#print axioms CollatzSynthesis.Tier3BClosure.unconditional_twisted_liftDiffC_l1_inv_sq_decay

#check @CollatzSynthesis.Tier3BClosure.unconditional_track_3_1_weighted_dft_collision_bound
#print axioms CollatzSynthesis.Tier3BClosure.unconditional_track_3_1_weighted_dft_collision_bound

#check @CollatzSynthesis.Tier3BClosure.unconditional_modular_slice_orlicz_bound
#print axioms CollatzSynthesis.Tier3BClosure.unconditional_modular_slice_orlicz_bound

#check @CollatzSynthesis.Tier3BClosure.drift_weight_sum_uniform_bound
#print axioms CollatzSynthesis.Tier3BClosure.drift_weight_sum_uniform_bound

#check @CollatzSynthesis.Tier3BClosure.unconditional_green_uniform_integrability
#print axioms CollatzSynthesis.Tier3BClosure.unconditional_green_uniform_integrability

-- Final Unconditional Natural-Density-One Closure (Remark 1.16 of Tao 2022)
#check @CollatzSynthesis.unconditional_collatz_exceptional_nat_density_zero
#print axioms CollatzSynthesis.unconditional_collatz_exceptional_nat_density_zero

#check @CollatzSynthesis.unconditional_collatz_natural_density_one
#print axioms CollatzSynthesis.unconditional_collatz_natural_density_one

#check @CollatzSynthesis.syrOrbitMin_eq_collatzMin
#print axioms CollatzSynthesis.syrOrbitMin_eq_collatzMin

#check @CollatzSynthesis.unconditional_syracuse_odd_natural_density_one
#print axioms CollatzSynthesis.unconditional_syracuse_odd_natural_density_one

#check @CollatzSynthesis.tao_remark_1_16_unconditional_natural_density_one
#print axioms CollatzSynthesis.tao_remark_1_16_unconditional_natural_density_one

-- Quantitative Critical-L^p (p ∈ (1, 2)) & Critical p = 2 Sub-Polynomial Transfer
#check @CollatzAnalytic.tao_twisted_proposition_1_17_double_exp
#print axioms CollatzAnalytic.tao_twisted_proposition_1_17_double_exp

#check @CollatzSynthesis.Tier3BClosure.stationary_l2_poly_bound
#print axioms CollatzSynthesis.Tier3BClosure.stationary_l2_poly_bound

#check @CollatzSynthesis.Tier3BClosure.unconditional_critical_lp_full_dyadic_shell_transfer_bound
#print axioms CollatzSynthesis.Tier3BClosure.unconditional_critical_lp_full_dyadic_shell_transfer_bound

#check @CollatzSynthesis.Tier3BClosure.unconditional_critical_lp_asymptotic_shell_density_bound
#print axioms CollatzSynthesis.Tier3BClosure.unconditional_critical_lp_asymptotic_shell_density_bound

#check @CollatzSynthesis.Tier3BClosure.unconditional_critical_l2_subpoly_asymptotic_shell_density_bound
#print axioms CollatzSynthesis.Tier3BClosure.unconditional_critical_l2_subpoly_asymptotic_shell_density_bound

/- APAF Bioinformatics | KernelVerification.lean | Approved | 2026-12-10 -/
