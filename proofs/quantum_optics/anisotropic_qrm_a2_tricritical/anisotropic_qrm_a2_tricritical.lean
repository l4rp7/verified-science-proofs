/-
  Open Anisotropic Quantum Rabi Model with the TRK A^2 Term
  Primary target: Jun-Ling Wang, Yi-Bo Liu, & Qing-Hu Chen,
    Phys. Rev. A 114, 033707 (2026), DOI: 10.1103/qscb-5mtc, arXiv:2601.09414v3
  Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
  Pure Lean 4 (v4.33.1): ZERO Mathlib, ZERO sorry, ZERO custom axioms.
-/

theorem int_sq_nonneg (x : Int) : 0 ≤ x * x := by
  rcases Int.le_total 0 x with h | h
  · exact Int.mul_nonneg h h
  · have h' : 0 ≤ -x := by omega
    have hmul : 0 ≤ (-x) * (-x) := Int.mul_nonneg h' h'
    have heq : (-x) * (-x) = x * x := by grind
    omega

theorem universal_perfect_square_tangency (kap gam tau : Int) :
    (1 + gam * gam) * (4 * kap * kap * (tau - 1) * (tau - 1))
      + 2 * (2 * kap - tau * tau - 1) * (2 * tau - gam * (1 - tau * tau)) * (2 * kap)
      + ((1 + tau) * (1 + tau) - 4 * kap) * (2 * tau - gam * (1 - tau * tau)) * (2 * tau - gam * (1 - tau * tau))
    = (gam * (tau - 1) * (2 * kap - (tau + 1) * (tau + 1)) + 2 * (tau + 1) * (kap - tau))
      * (gam * (tau - 1) * (2 * kap - (tau + 1) * (tau + 1)) + 2 * (tau + 1) * (kap - tau)) := by
  grind

theorem tricritical_silver_ratio_factorization (tau : Int) :
    (tau - 1) * (6 - (tau + 1) * (tau + 1)) + 4 * (tau + 1) * (3 - tau)
    = -(tau + 7) * (tau * tau - 2 * tau - 1) := by
  grind

theorem det_jnp_equals_qnp (kap gam tau g2 : Int) :
    let a_val := 1 - (tau - 1) * (tau - 1) * g2
    let b_val := 1 + (4 * kap - (tau + 1) * (tau + 1)) * g2
    let det_j := (-gam) * (-gam) - a_val * (-b_val)
    let q_np  := 1 + gam * gam + 2 * (2 * kap - tau * tau - 1) * g2
                 + (tau - 1) * (tau - 1) * ((1 + tau) * (1 + tau) - 4 * kap) * g2 * g2
    det_j = q_np := by
  grind

theorem global_np_stability_at_tau3 (g2 : Int) :
    1 + 4 * (1 - 4 * g2) * (1 - 4 * g2) > 0 := by
  have hsq : 0 ≤ (1 - 4 * g2) * (1 - 4 * g2) := int_sq_nonneg (1 - 4 * g2)
  have h4 : 0 ≤ 4 * ((1 - 4 * g2) * (1 - 4 * g2)) := by omega
  have hassoc : 4 * (1 - 4 * g2) * (1 - 4 * g2) = 4 * ((1 - 4 * g2) * (1 - 4 * g2)) := by grind
  omega

theorem strict_four_point_anisotropy_hierarchy :
    let pm (n : Int) := n^4 - 30 * n^2 * 1000^2 + 120 * n * 1000^3 - 155 * 1000^4
    (((2414 : Int) - 1000) * (2414 - 1000) < 2 * 1000 * 1000) ∧
    (((2415 : Int) - 1000) * (2415 - 1000) > 2 * 1000 * 1000) ∧
    (((2464 : Int) + 1000) * (2464 + 1000) < 12 * 1000 * 1000) ∧
    (((2465 : Int) + 1000) * (2465 + 1000) > 12 * 1000 * 1000) ∧
    (pm 2602 < 0 ∧ pm 2604 > 0) ∧
    ((3 : Int)^4 - 30 * 3^2 + 120 * 3 - 155 = 16) := by
  decide

theorem cut_tau_g_eq_3_brackets :
    let pb (n : Int) := -12 * n^4 + 72 * n^3 * 1000 - 109 * n^2 * 1000^2 + 12 * n * 1000^3 + 9 * 1000^4
    let pq (n : Int) := -44 * n^4 + 288 * n^3 * 1000 - 464 * n^2 * 1000^2 + 257 * 1000^4
    (pb 414 > 0 ∧ pb 416 < 0) ∧
    (pq 1173 > 0 ∧ pq 1174 < 0) ∧
    (pq 1994 < 0 ∧ pq 1995 > 0) := by
  decide

abbrev lyap2_check (p00 p01 p11 j00 j01 j10 j11 q00 q01 q11 : Int) : Prop :=
  (2 * p00 * j00 + 2 * p01 * j10 + q00 = 0) ∧
  (p00 * j01 + p01 * (j00 + j11) + p11 * j10 + q01 = 0) ∧
  (2 * p01 * j01 + 2 * p11 * j11 + q11 = 0) ∧
  (p00 > 0 ∧ p00 * p11 - p01 * p01 > 0) ∧
  (q00 > 0 ∧ q00 * q11 - q01 * q01 > 0)

theorem lyapunov_np_low_exact :
    lyap2_check 229 (-32) 141 (-8) 7 (-15) (-8) 2704 0 2704 := by
  decide

theorem lyapunov_np_reentrant_exact :
    lyap2_check 1 (-8) 129 (-1) (-16) 0 (-1) 2 0 2 := by
  decide

theorem lyapunov_np_above_tcs_exact :
    lyap2_check 1 0 1 (-1) (-6) 6 (-1) 2 0 2 := by
  decide

#print axioms universal_perfect_square_tangency
#print axioms tricritical_silver_ratio_factorization
#print axioms det_jnp_equals_qnp
#print axioms global_np_stability_at_tau3
#print axioms strict_four_point_anisotropy_hierarchy
#print axioms cut_tau_g_eq_3_brackets
#print axioms lyapunov_np_low_exact
#print axioms lyapunov_np_reentrant_exact
#print axioms lyapunov_np_above_tcs_exact
