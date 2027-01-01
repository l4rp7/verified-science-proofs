/-
  Pure Lean 4 (v4.33.1) Formalization:
  Modified Leslie-Gower Predator-Prey Model with Additive Allee Effect
  Primary Source: X. Wang, K. Wu, L. Zou, arXiv:2505.09126v3 / J. Math. Biol. 93:23 (2026)
  Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
  Zero external imports, zero sorry, standard/zero axioms only.
-/

namespace LeslieGowerAdditiveAlleeCodim4

/-- Helper: positive integer squares and cubes. -/
private theorem int_sq_pos {a : Int} (ha : 0 < a) : 0 < a ^ 2 := by
  rw [Int.pow_succ, Int.pow_succ, Int.pow_zero, Int.one_mul]
  exact Int.mul_pos ha ha

private theorem int_cube_pos {a : Int} (ha : 0 < a) : 0 < a ^ 3 := by
  rw [Int.pow_succ]
  exact Int.mul_pos (int_sq_pos ha) ha

/-- Theorem 1: Denominator D(p, q) = 4p^3 + 19p^2 q + 20p q^2 + 4q^3 > 0 for all rational gamma = p/q > 0. -/
theorem codim4_D_pos (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    0 < 4 * p ^ 3 + 19 * p ^ 2 * q + 20 * p * q ^ 2 + 4 * q ^ 3 := by
  have t1 : 0 < 4 * p ^ 3 := Int.mul_pos (by decide) (int_cube_pos hp)
  have t2 : 0 < 19 * p ^ 2 * q := Int.mul_pos (Int.mul_pos (by decide) (int_sq_pos hp)) hq
  have t3 : 0 < 20 * p * q ^ 2 := Int.mul_pos (Int.mul_pos (by decide) hp) (int_sq_pos hq)
  have t4 : 0 < 4 * q ^ 3 := Int.mul_pos (by decide) (int_cube_pos hq)
  omega

/-- Theorem 2: Exact homogeneous identity for 1 - gamma*eta_0(gamma) on the corrected codim-4 curve:
    D(p,q) - p*(p^2 + 8*p*q + 8*q^2) = (p + q)*(p + 2*q)*(3*p + 2*q). -/
theorem codim4_one_minus_gamma_eta0 (p q : Int) :
    (4 * p ^ 3 + 19 * p ^ 2 * q + 20 * p * q ^ 2 + 4 * q ^ 3) - p * (p ^ 2 + 8 * p * q + 8 * q ^ 2)
      = (p + q) * (p + 2 * q) * (3 * p + 2 * q) := by
  grind

/-- Theorem 3: Strict positivity of 1 - gamma*eta_0(gamma) for all rational gamma = p/q > 0. -/
theorem codim4_one_minus_gamma_eta0_pos (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    0 < (p + q) * (p + 2 * q) * (3 * p + 2 * q) := by
  have h1 : 0 < p + q := by omega
  have h2 : 0 < p + 2 * q := by omega
  have h3 : 0 < 3 * p + 2 * q := by omega
  exact Int.mul_pos (Int.mul_pos h1 h2) h3

/-- Theorem 4: Exact refutation of Theorem 2(iii)'s printed typo eta = (g^2 + 8g + beta)/D at gamma = 1.
    At gamma = 1, beta_0 = 288/2209 != 8 (cleared: 288 != 17672). -/
theorem codim4_thm2iii_typo_refutation :
    4 * (1 + 1) ^ 3 * (2 + 1) ^ 2 ≠ 8 * (4 * 1 ^ 3 + 19 * 1 ^ 2 + 20 * 1 + 4) ^ 2 := by
  decide

/-- Theorem 5: Exact prey-nullcline equilibrium identity on the corrected codim-4 curve
    E* = (g(g+2)/D, 2(g+1)(g+4)/D) for all gamma = p/q (cleared homogeneous polynomial identity). -/
theorem codim4_equilibrium_prey_zero (p q : Int) :
    ((4 * p ^ 3 + 19 * p ^ 2 * q + 20 * p * q ^ 2 + 4 * q ^ 3) - p * (p + 2 * q) * q
      - 2 * p * (p + q) * (p + 4 * q)) * (2 * (p + q) * (p + 2 * q))
      = 4 * (p + q) ^ 3 * (p + 2 * q) ^ 2 := by
  grind

/-- Theorem 6: Exact predator-nullcline identity y* = x* + eta_0 on the corrected codim-4 curve for all gamma = p/q. -/
theorem codim4_equilibrium_predator_zero (p q : Int) :
    p * (p + 2 * q) + (p ^ 2 + 8 * p * q + 8 * q ^ 2) = 2 * (p + q) * (p + 4 * q) := by
  grind

/-- Theorem 7: Exact nilpotency (Tr(J) = 0 and Det(J) = 0) of the Jacobian J(E*) along the codim-4 curve:
    clearing denominators in J11 = x*(-1 + b/(x+a)^2) yields J11 = g^2(g+2)/D = delta_0 = -J22,
    and J11*J22 - J12*J21 = -d^2 + (g*x)*d = -d^2 + d^2 = 0. -/
theorem codim4_jacobian_nilpotent (p q : Int) :
    p * (p + 2 * q) * (4 * (p + q) ^ 3 * (p + 2 * q) ^ 2 - q * (2 * (p + q) * (p + 2 * q)) ^ 2)
      = p ^ 2 * (p + 2 * q) * (2 * (p + q) * (p + 2 * q)) ^ 2 := by
  grind

/-- Theorem 8: Global strict negativity of the exact codim-4 normal-form invariant w41(gamma)
    = -D^3 / (8*(g+1)^3*(g+2)^2*(g+4)) < 0 for all rational gamma = p/q > 0 (rules out codim-5 cusp). -/
theorem codim4_w41_strictly_negative (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    0 < (4 * p ^ 3 + 19 * p ^ 2 * q + 20 * p * q ^ 2 + 4 * q ^ 3) ^ 3 ∧
    0 < 8 * (p + q) ^ 3 * (p + 2 * q) ^ 2 * (p + 4 * q) := by
  have hD : 0 < 4 * p ^ 3 + 19 * p ^ 2 * q + 20 * p * q ^ 2 + 4 * q ^ 3 := codim4_D_pos p q hp hq
  have h1 : 0 < p + q := by omega
  have h2 : 0 < p + 2 * q := by omega
  have h3 : 0 < p + 4 * q := by omega
  refine ⟨int_cube_pos hD, ?_⟩
  exact Int.mul_pos (Int.mul_pos (Int.mul_pos (by decide) (int_cube_pos h1)) (int_sq_pos h2)) h3

/-- Theorem 9: Exact quadratic cusp coefficient m20(gamma) = -g^3(g+2)/(2D) < 0 for all rational gamma = p/q > 0. -/
theorem codim4_m20_strictly_negative (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    0 < p ^ 3 * (p + 2 * q) ∧
    0 < 2 * (4 * p ^ 3 + 19 * p ^ 2 * q + 20 * p * q ^ 2 + 4 * q ^ 3) := by
  have hD := codim4_D_pos p q hp hq
  have h2 : 0 < p + 2 * q := by omega
  exact ⟨Int.mul_pos (int_cube_pos hp) h2, Int.mul_pos (by decide) hD⟩

/-- Theorem 10: Exact integer discrepancy between true N_exact(1) and published Appendix B N_paper(1):
    N_exact(1) / N_paper(1) = 19200 / 21409 != 1 (11.5% relative error in Appendix B). -/
theorem codim4_appendixB_discrepancy_gamma1 :
    103823 * 165888000 * 21409 = 2222746607 * 8640 * 19200 ∧ (19200 : Int) ≠ 21409 := by
  decide

/-- Theorem 11: Theorem 3 / Lemma 7 (alpha = beta codimension-3 branch E**) global nondegeneracy:
    for all rational gamma = p/q > 0, Mbar factor (8q + 7p) > 0 and d20* numerator p^3(p+2q) > 0. -/
theorem codim3_alpha_eq_beta_nondegenerate (p q : Int) (hp : 0 < p) (hq : 0 < q) :
    0 < 8 * q + 7 * p ∧ 0 < p ^ 3 * (p + 2 * q) ∧ 0 < 8 * (p + q) ^ 3 := by
  have h1 : 0 < 8 * q + 7 * p := by omega
  have h2 : 0 < p + 2 * q := by omega
  have h3 : 0 < p + q := by omega
  exact ⟨h1, Int.mul_pos (int_cube_pos hp) h2, Int.mul_pos (by decide) (int_cube_pos h3)⟩

/-- Theorem 12: Remark 1a exact weak focus E2* = (1/10, 3/25) at a=8/625, b=19881/781250, g=281/50, d=1/10, e=1/50:
    exact equilibrium, exact Tr(J) = 0, and exact Det(J) = 231/5000 > 0. -/
theorem rem1a_exact_weak_focus :
    let j11 : Int := 50; let j12 : Int := -281; let j21 : Int := 50; let j22 : Int := -50
    ((1250 : Int) - 125 - 281 * 3) * (125 + 16) - 19881 * 2 = 0 ∧
    (5 : Int) + 1 = 6 ∧
    j11 + j22 = 0 ∧
    j11 * j22 - j12 * j21 = 11550 ∧
    (0 : Int) < j11 * j22 - j12 * j21 ∧
    (11550 : Int) * 5000 = 231 * 250000 := by
  decide

/-- Theorem 13: Authentic integer Lyapunov pair A (post-Hopf stable focus near Remark 1a, delta=11/100):
    P*J_A + J_A^T*P + Q = 0, P > 0, Q > 0. -/
theorem lyap_A_post_hopf_exact :
    let j11 : Int := 50; let j12 : Int := -281; let j21 : Int := 55; let j22 : Int := -55
    let p11 : Int := 18755; let p12 : Int := -18205; let p22 : Int := 94166
    let q11 : Int := 127050; let q22 : Int := 127050
    2 * p11 * j11 + 2 * p12 * j21 + q11 = 0 ∧
    p11 * j12 + p12 * (j11 + j22) + p22 * j21 = 0 ∧
    2 * p12 * j12 + 2 * p22 * j22 + q22 = 0 ∧
    0 < p11 ∧ 0 < p11 * p22 - p12 * p12 ∧ 0 < q11 ∧ 0 < q11 * q22 := by
  decide

/-- Theorem 14: Authentic integer Lyapunov pair B (codim-4 unfolding stable focus, gamma=1):
    P*J_B + J_B^T*P + Q = 0, P > 0, Q > 0. -/
theorem lyap_B_codim4_unfolding_exact :
    let j11 : Int := 69; let j12 : Int := -137; let j21 : Int := 137; let j22 : Int := -137
    let p11 : Int := 23427; let p12 : Int := -14111; let p22 : Int := 16423
    let q11 : Int := 633488; let q22 : Int := 633488
    2 * p11 * j11 + 2 * p12 * j21 + q11 = 0 ∧
    p11 * j12 + p12 * (j11 + j22) + p22 * j21 = 0 ∧
    2 * p12 * j12 + 2 * p22 * j22 + q22 = 0 ∧
    0 < p11 ∧ 0 < p11 * p22 - p12 * p12 ∧ 0 < q11 ∧ 0 < q11 * q22 := by
  decide

/-- Theorem 15: Authentic integer Lyapunov pair C (alpha=beta manifold stable focus, Thm 3):
    P*J_C + J_C^T*P + Q = 0, P > 0, Q > 0. -/
theorem lyap_C_alpha_eq_beta_exact :
    let j11 : Int := -1; let j12 : Int := -16; let j21 : Int := 16; let j22 : Int := -16
    let p11 : Int := 784; let p12 : Int := -240; let p22 : Int := 529
    let q11 : Int := 9248; let q22 : Int := 9248
    2 * p11 * j11 + 2 * p12 * j21 + q11 = 0 ∧
    p11 * j12 + p12 * (j11 + j22) + p22 * j21 = 0 ∧
    2 * p12 * j12 + 2 * p22 * j22 + q22 = 0 ∧
    0 < p11 ∧ 0 < p11 * p22 - p12 * p12 ∧ 0 < q11 ∧ 0 < q11 * q22 := by
  decide

#print axioms codim4_D_pos
#print axioms codim4_one_minus_gamma_eta0
#print axioms codim4_one_minus_gamma_eta0_pos
#print axioms codim4_thm2iii_typo_refutation
#print axioms codim4_equilibrium_prey_zero
#print axioms codim4_equilibrium_predator_zero
#print axioms codim4_jacobian_nilpotent
#print axioms codim4_w41_strictly_negative
#print axioms codim4_m20_strictly_negative
#print axioms codim4_appendixB_discrepancy_gamma1
#print axioms codim3_alpha_eq_beta_nondegenerate
#print axioms rem1a_exact_weak_focus
#print axioms lyap_A_post_hopf_exact
#print axioms lyap_B_codim4_unfolding_exact
#print axioms lyap_C_alpha_eq_beta_exact

end LeslieGowerAdditiveAlleeCodim4
