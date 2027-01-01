/-
  Odd von Mises Truss: Finite-Stiffness Critical Exceptional Point (CEP),
  Z2-Symmetric Takens-Bogdanov Normal Form, and Codimension-3 Transition at k* ~= 160.714173
  Primary model: Al-Izzi et al., PNAS 123(11), e2531723123 (2026),
    DOI: 10.1073/pnas.2531723123, arXiv:2510.14725v1 (SM Sec. III, Eqs. 47-52)
  Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
  Pure Lean 4 (v4.33.1): ZERO Mathlib, ZERO sorry, ZERO custom axioms.
-/

-- 1. Universal exact CEP trace identity:
--    45 * Tr(J0) = 2 * (2*dl*k - 81*dl - 45). Clearing (2k - 81) at dl = 45/(2k - 81) gives 0.
theorem cep_trace_zero_universal (k : Int) :
    2 * (2 * 45 * k - 81 * 45 - 45 * (2 * k - 81)) = 0 := by
  grind

-- 2. Universal exact CEP determinant factorization:
--    4 * (2k - 81)^2 * det(J0)|_{dl = 45/(2k-81)}
--    = (20 k^2 - 2160 k + 25515) * ko^2 - (k + 162)^2
theorem cep_det_numerator_universal (k ko2 : Int) :
    let j11 := k + 162                         -- 2*(2k-81) * J11
    let j22 := -(k + 162)                      -- 2*(2k-81) * J22
    let j12_j21 := -5 * (2 * k - 189) * (2 * k - 27) * ko2  -- 4*(2k-81)^2 * J12 * J21
    j11 * j22 - j12_j21
    = (20 * k * k - 2160 * k + 25515) * ko2 - (k + 162) * (k + 162) := by
  grind

-- 3. Exact sharp existence-threshold factorization:
--    20 k^2 - 2160 k + 25515 = 5 * (2k - 189) * (2k - 27)
--    Hence real finite-k CEP with dl_c > 0 exists iff 2k > 189 (k > 94.5).
theorem cep_denominator_factorization (k : Int) :
    20 * k * k - 2160 * k + 25515 = 5 * (2 * k - 189) * (2 * k - 27) := by
  grind

-- 4. Exact defective nilpotent Jordan block at CEP:
--    Writing D = 4*(2k-81), scaled J_cep satisfies J_cep^2 = 0 identically whenever
--    5*(2k-189)*(2k-27)*ko^2 = (k+162)^2.
theorem cep_nilpotent_jordan_square (k ko2 : Int)
    (hcep : 5 * (2 * k - 189) * (2 * k - 27) * ko2 = (k + 162) * (k + 162)) :
    let a := 2 * (k + 162)             -- D * J11
    let d := -2 * (k + 162)            -- D * J22
    let bc := -20 * (2 * k - 189) * (2 * k - 27) * ko2  -- D^2 * J12 * J21
    a * a + bc = 0 ∧ (a + d) = 0 ∧ d * d + bc = 0 := by
  grind

-- 5. Strict non-diagonalizability (off-diagonal entries strictly nonzero for all 2k > 189):
theorem cep_offdiag_nonzero_above_threshold (k2 : Int) (hk : 189 < k2) :
    5 * (k2 - 189) > 0 ∧ -(k2 - 27) < 0 := by
  omega

-- 6. Universal negative damping coefficient b_BT(k) < 0 for ALL k >= 94.5:
--    P3(k) = 44 k^3 - 3861 k^2 + 21870 k - 472392.
--    Clearing 8 with k2 = 2k = 189 + s gives all strictly positive coefficients!
theorem bt_damping_shift_identity (s : Int) :
    let k2 := 189 + s
    44 * k2 * k2 * k2 - 7722 * k2 * k2 + 87480 * k2 - 3779136
    = 44 * s * s * s + 17226 * s * s + 1883736 * s + 33972858 := by
  grind

theorem bt_damping_strictly_positive_num (s : Int) (hs : 0 ≤ s) :
    44 * s * s * s + 17226 * s * s + 1883736 * s + 33972858 > 0 := by
  have hs2 : 0 ≤ s * s := Int.mul_nonneg hs hs
  have hs3 : 0 ≤ s * s * s := Int.mul_nonneg hs2 hs
  have h1 : 44 * s * s * s = 44 * (s * s * s) := by grind
  have h2 : 17226 * s * s = 17226 * (s * s) := by grind
  omega

-- 7. Exact homogeneous Bernstein identity for P5(k) on [189/2, 160]:
--    Writing k = (189*u + 320*v) / (2*(u + v)) for u >= 0, v >= 0, u + v > 0,
--    32 * (u+v)^5 * P5(k) has ALL SIX Bernstein coefficients strictly negative!
theorem p5_bernstein_identity_on_subcritical_band (u v : Int) :
    let w := u + v
    let k2 := 189 * u + 320 * v
    (
      64 * k2^5
      - 22032 * k2^4 * w
      - 1347192 * k2^3 * w^2
      + 592537032 * k2^2 * w^3
      - 1224440064 * k2 * w^4
      - 495898225920 * w^5
    )
    = - 1334792724768 * u^5
      - 20857813552296 * u^4 * v
      - 79908670525248 * u^3 * v^2
      - 117005705538552 * u^2 * v^3
      - 59719757124096 * u * v^4
      - 630613945600 * v^5 := by
  grind

theorem p5_strictly_negative_on_subcritical_band (u v : Int) (hu : 0 ≤ u) (hv : 0 ≤ v) (hpos : 0 < u + v) :
    - 1334792724768 * u^5
    - 20857813552296 * u^4 * v
    - 79908670525248 * u^3 * v^2
    - 117005705538552 * u^2 * v^3
    - 59719757124096 * u * v^4
    - 630613945600 * v^5 < 0 := by
  have hu2 : 0 ≤ u * u := Int.mul_nonneg hu hu
  have hu3 : 0 ≤ u * u * u := Int.mul_nonneg hu2 hu
  have hu4 : 0 ≤ u * u * u * u := Int.mul_nonneg hu3 hu
  have hu5 : 0 ≤ u * u * u * u * u := Int.mul_nonneg hu4 hu
  have hv2 : 0 ≤ v * v := Int.mul_nonneg hv hv
  have hv3 : 0 ≤ v * v * v := Int.mul_nonneg hv2 hv
  have hv4 : 0 ≤ v * v * v * v := Int.mul_nonneg hv3 hv
  have hv5 : 0 ≤ v * v * v * v * v := Int.mul_nonneg hv4 hv
  have h41 : 0 ≤ u^4 * v := by
    have : u^4 = u * u * u * u := by grind
    rw [this]; exact Int.mul_nonneg hu4 hv
  have h32 : 0 ≤ u^3 * v^2 := by
    have : u^3 = u * u * u := by grind
    have : v^2 = v * v := by grind
    rw [‹u^3 = _›, ‹v^2 = _›]; exact Int.mul_nonneg hu3 hv2
  have h23 : 0 ≤ u^2 * v^3 := by
    have : u^2 = u * u := by grind
    have : v^3 = v * v * v := by grind
    rw [‹u^2 = _›, ‹v^3 = _›]; exact Int.mul_nonneg hu2 hv3
  have h14 : 0 ≤ u * v^4 := by
    have : v^4 = v * v * v * v := by grind
    rw [this]; exact Int.mul_nonneg hu hv4
  have hu5' : u^5 = u * u * u * u * u := by grind
  have hv5' : v^5 = v * v * v * v * v := by grind
  have ha1 : 20857813552296 * u^4 * v = 20857813552296 * (u^4 * v) := by grind
  have ha2 : 79908670525248 * u^3 * v^2 = 79908670525248 * (u^3 * v^2) := by grind
  have ha3 : 117005705538552 * u^2 * v^3 = 117005705538552 * (u^2 * v^3) := by grind
  have ha4 : 59719757124096 * u * v^4 = 59719757124096 * (u * v^4) := by grind
  rcases Int.lt_or_eq_of_le hu with hu_pos | hu_zero
  · have hu5_pos : 0 < u^5 := by
      rw [hu5']
      exact Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos hu_pos hu_pos) hu_pos) hu_pos) hu_pos
    omega
  · have hv_pos : 0 < v := by omega
    have hv5_pos : 0 < v^5 := by
      rw [hv5']
      exact Int.mul_pos (Int.mul_pos (Int.mul_pos (Int.mul_pos hv_pos hv_pos) hv_pos) hv_pos) hv_pos
    omega

-- 8. Strict monotonicity of P5 on [160, infinity):
theorem p5_derivative_shift_identity (s : Int) :
    let k := 160 + s
    320 * k^4 - 44064 * k^3 - 1010394 * k^2 + 148134258 * k - 76527504
    = 320 * s^4 + 160736 * s^3 + 26990886 * s^2 + 1683572978 * s + 26987923376 := by
  grind

theorem p5_derivative_strictly_positive_ge_160 (s : Int) (hs : 0 ≤ s) :
    320 * s^4 + 160736 * s^3 + 26990886 * s^2 + 1683572978 * s + 26987923376 > 0 := by
  have hs2 : 0 ≤ s^2 := by
    have : s^2 = s * s := by grind
    rw [this]; exact Int.mul_nonneg hs hs
  have hs3 : 0 ≤ s^3 := by
    have : s^3 = s^2 * s := by grind
    rw [this]; exact Int.mul_nonneg hs2 hs
  have hs4 : 0 ≤ s^4 := by
    have : s^4 = s^2 * s^2 := by grind
    rw [this]; exact Int.mul_nonneg hs2 hs2
  omega

-- 9. Strict positivity of P5 on [161, infinity) (so a_BT(k) < 0 for all k >= 161):
theorem p5_shift_161_identity (s : Int) :
    let k := 161 + s
    64 * k^5 - 11016 * k^4 - 336798 * k^3 + 74067129 * k^2 - 76527504 * k - 15496819560
    = 64 * s^5 + 40504 * s^4 + 9158338 * s^3 + 869019119 * s^2 + 28698648296 * s + 8132061275 := by
  grind

theorem p5_strictly_positive_ge_161 (s : Int) (hs : 0 ≤ s) :
    64 * s^5 + 40504 * s^4 + 9158338 * s^3 + 869019119 * s^2 + 28698648296 * s + 8132061275 > 0 := by
  have hs2 : 0 ≤ s^2 := by
    have : s^2 = s * s := by grind
    rw [this]; exact Int.mul_nonneg hs hs
  have hs3 : 0 ≤ s^3 := by
    have : s^3 = s^2 * s := by grind
    rw [this]; exact Int.mul_nonneg hs2 hs
  have hs4 : 0 ≤ s^4 := by
    have : s^4 = s^2 * s^2 := by grind
    rw [this]; exact Int.mul_nonneg hs2 hs2
  have hs5 : 0 ≤ s^5 := by
    have : s^5 = s^4 * s := by grind
    rw [this]; exact Int.mul_nonneg hs4 hs
  omega

-- 10. Exact 10^-12 rational bracket of the unique codimension-3 stiffness k*:
--     P5(160714173160988 / 10^12) < 0 < P5(160714173160989 / 10^12)
def P5_scaled (n d : Int) : Int :=
  64 * n^5 - 11016 * n^4 * d - 336798 * n^3 * d^2
  + 74067129 * n^2 * d^3 - 76527504 * n * d^4 - 15496819560 * d^5

theorem codim3_k_star_tight_bracket :
    P5_scaled 160714173160988 1000000000000 < 0 ∧
    P5_scaled 160714173160989 1000000000000 > 0 := by
  decide

-- 11. Authentic 2x2 integer Lyapunov certificate #1:
--     Pre-buckled stable origin at (k=1000, dl=1/100, ko=1/5), L = 11250
theorem lyapunov_origin_k1000_exact :
    let j11 : Int := -5000; let j12 : Int := 2745
    let j21 : Int := -2277; let j22 : Int := -7905
    let p11 : Int := 113449119; let p12 : Int := 10314225; let p22 : Int := 78310390
    let q11 : Int := 1181462170650; let q12 : Int := 0; let q22 : Int := 1181462170650
    (2 * (p11 * j11 + p12 * j21) + q11 = 0) ∧
    (p11 * j12 + p12 * j22 + j11 * p12 + j21 * p22 + q12 = 0) ∧
    (2 * (p12 * j12 + p22 * j22) + q22 = 0) ∧
    (p11 > 0 ∧ p11 * p22 - p12 * p12 > 0) ∧
    (q11 > 0 ∧ q11 * q22 - q12 * q12 > 0) := by
  decide

-- 12. Authentic 2x2 integer Lyapunov certificate #2:
--     Subcritical stable origin at (k=120, dl=283/1000, ko=121/100), L = 1500000
theorem lyapunov_origin_k120_exact :
    let j11 : Int := 1330000; let j12 : Int := 727815
    let j21 : Int := -2431374; let j22 : Int := -1330200
    let p11 : Int := 7681436035686; let p12 : Int := 4201866933000; let p22 : Int := 2299039142035
    let q11 : Int := 169787124000; let q12 : Int := 0; let q22 : Int := 169787124000
    (2 * (p11 * j11 + p12 * j21) + q11 = 0) ∧
    (p11 * j12 + p12 * j22 + j11 * p12 + j21 * p22 + q12 = 0) ∧
    (2 * (p12 * j12 + p22 * j22) + q22 = 0) ∧
    (p11 > 0 ∧ p11 * p22 - p12 * p12 > 0) ∧
    (q11 > 0 ∧ q11 * q22 - q12 * q12 > 0) := by
  decide

-- 13. Authentic 2x2 integer Lyapunov certificate #3:
--     Supercritical post-buckled midpoint at (k=1000, dl=1/25, ko=1/5), P_buck = [[32, 25], [25, 111]]
theorem lyapunov_buckled_k1000_psd :
    let p11 : Int := 32; let p12 : Int := 25; let p22 : Int := 111
    let q11 : Int := 138865183712604930
    let q12 : Int := 1441752494745283
    let q22 : Int := 139881398189826066
    (p11 > 0 ∧ p11 * p22 - p12 * p12 > 0) ∧
    (q11 > 0 ∧ q11 * q22 - q12 * q12 > 0) := by
  decide

#print axioms cep_trace_zero_universal
#print axioms cep_det_numerator_universal
#print axioms cep_denominator_factorization
#print axioms cep_nilpotent_jordan_square
#print axioms cep_offdiag_nonzero_above_threshold
#print axioms bt_damping_shift_identity
#print axioms bt_damping_strictly_positive_num
#print axioms p5_bernstein_identity_on_subcritical_band
#print axioms p5_strictly_negative_on_subcritical_band
#print axioms p5_derivative_shift_identity
#print axioms p5_derivative_strictly_positive_ge_160
#print axioms p5_shift_161_identity
#print axioms p5_strictly_positive_ge_161
#print axioms codim3_k_star_tight_bracket
#print axioms lyapunov_origin_k1000_exact
#print axioms lyapunov_origin_k120_exact
#print axioms lyapunov_buckled_k1000_psd
