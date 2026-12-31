/-
  Pure Lean 4 (v4.33.1) Formal Certificate
  Continuous-Time Carrasco Conjecture Counterexample
  Source: Juho Bae & Navid Azizan (MIT), arXiv:2612.40107v1 (24 Dec 2026)

  Verifies over exact arbitrary-precision Lean Int (zero Mathlib, zero sorry, zero custom axioms):
    1. Table I exact parameter scaling from r = 10^-6 (eps = 144000000 / 71999999999999).
    2. Exact Gaussian-integer interpolation: P(i) = -2 + i, P(3i) = -2 - i, G(i) = -1 + i, G(3i) = -1 - i.
    3. Exact Eq. (23) trigonometric polynomial identity in Z[c, s].
    4. Exact Nyquist limit: c_0(k_N) = 0 with k_N = 72000036000001 / 84000000 > 2.
    5. Exact Routh-Hurwitz positivity (c4, h1, h2, h3, c0 > 0) at k = 0, 1, 1 + 10^-5, 2.
    6. Exact 7x7 Sylvester resultant Res(A, B) != 0 (coprime numerator and denominator).
    7. Exact authentic 4x4 integer Lyapunov equations P_int A_int + A_int^T P_int + Q_int = 0
       and all 4 leading principal minors strictly positive for BOTH P_int and Q_int
       at k = 0, k = 1, and k_bar = 1 + 10^-5 (including Q_int minors of 211-265 bits).

  Authored by: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
-/

namespace CarrascoLure

-- Exact Table I plant coefficients (Bae & Azizan, arXiv:2612.40107v1, Table I, r = 10^-6)
def a4 : Int := 71999999999999
def a3 : Int := 36000012
def a2 : Int := 719999892000008
def a1 : Int := 180000012
def a0 : Int := 648000324000009

def b3 : Int := 35999970
def b2 : Int := 252000000
def b1 : Int := 179999970
def b0 : Int := -756000000

-- 1. Table I exact scale identity
theorem table1_scale_exact :
    let r_num : Int := 1
    let r_den : Int := 1000000
    (72 * r_den * r_den - r_num * r_num) = a4 ∧
    (144 * r_num * r_den) = 144000000 := by
  decide

-- 2. Exact Gaussian-integer interpolation P(i) = -2 + i, P(3i) = -2 - i
def evalA_re (w : Int) : Int := a4 * w^4 - a2 * w^2 + a0
def evalA_im (w : Int) : Int := a1 * w - a3 * w^3
def evalB_re (w : Int) : Int := -b2 * w^2 + b0
def evalB_im (w : Int) : Int := b1 * w - b3 * w^3

theorem interpolation_Pi_exact :
    evalB_re 1 = (-2) * evalA_re 1 - 1 * evalA_im 1 ∧
    evalB_im 1 = (-2) * evalA_im 1 + 1 * evalA_re 1 := by
  decide

theorem interpolation_P3i_exact :
    evalB_re 3 = (-2) * evalA_re 3 - (-1) * evalA_im 3 ∧
    evalB_im 3 = (-2) * evalA_im 3 + (-1) * evalA_re 3 := by
  decide

theorem interpolation_Gi_and_G3i_exact :
    (evalA_re 1 + evalB_re 1) = (-1) * evalA_re 1 - 1 * evalA_im 1 ∧
    (evalA_im 1 + evalB_im 1) = (-1) * evalA_im 1 + 1 * evalA_re 1 ∧
    (evalA_re 3 + evalB_re 3) = (-1) * evalA_re 3 - (-1) * evalA_im 3 ∧
    (evalA_im 3 + evalB_im 3) = (-1) * evalA_im 3 + (-1) * evalA_re 3 := by
  decide

-- 3. Exact Eq. (23) trigonometric polynomial identity in Z[c, s]
-- 3(c + s) + (c^3 - 3 c s^2) - (3 c^2 s - s^3) = 4(c^3 + s^3)
-- Note: holds identically when c^2 + s^2 = 1.
-- We prove the exact algebraic identity in Z[c, s]:
--   3(c+s)(c^2+s^2) + (c^3 - 3 c s^2) - (3 c^2 s - s^3) = 4(c^3 + s^3).
theorem eq23_trig_identity_exact (c s : Int) :
    3 * (c + s) * (c * c + s * s) + (c * c * c - 3 * c * s * s) - (3 * c * c * s - s * s * s)
    = 4 * (c * c * c + s * s * s) := by
  have h1 : 3 * (c + s) * (c * c + s * s) =
      3 * (c * c * c) + 3 * (c * s * s) + 3 * (c * c * s) + 3 * (s * s * s) := by
    rw [Int.mul_assoc]
    simp [Int.mul_add, Int.add_mul, Int.mul_comm, Int.mul_left_comm, Int.add_assoc, Int.add_comm, Int.add_left_comm]
  rw [h1]
  have h2 : 3 * (c * s * s) = 3 * c * s * s := by simp [Int.mul_assoc]
  have h3 : 3 * (c * c * s) = 3 * c * c * s := by simp [Int.mul_assoc]
  rw [h2, h3]
  omega

-- 4. Exact Nyquist limit: c_0(k_N) = 0 and k_N > 2
def kN_num : Int := 72000036000001
def kN_den : Int := 84000000

theorem nyquist_limit_exact :
    a0 * kN_den + kN_num * b0 = 0 ∧ kN_num > 2 * kN_den := by
  decide

-- 5. Exact Routh-Hurwitz positivity at k = 0, 1, 1 + 10^-5, 2
def rh_strictly_pos (kn kd : Int) : Bool :=
  let c4 := a4 * kd
  let c3 := a3 * kd + kn * b3
  let c2 := a2 * kd + kn * b2
  let c1 := a1 * kd + kn * b1
  let c0 := a0 * kd + kn * b0
  let h1 := c3
  let h2 := c3 * c2 - c4 * c1
  let h3 := c1 * h2 - c3 * c3 * c0
  (c4 > 0) && (h1 > 0) && (h2 > 0) && (h3 > 0) && (c0 > 0)

theorem routh_hurwitz_k0_pos   : rh_strictly_pos 0 1 = true := by decide
theorem routh_hurwitz_k1_pos   : rh_strictly_pos 1 1 = true := by decide
theorem routh_hurwitz_kbar_pos : rh_strictly_pos 100001 100000 = true := by decide
theorem routh_hurwitz_k2_pos   : rh_strictly_pos 2 1 = true := by decide

-- 6. Exact 4x4 matrix operations & Sylvester leading principal minors over Int
def getM (M : List (List Int)) (i j : Nat) : Int :=
  (M.getD i []).getD j 0

def det2 (M : List (List Int)) : Int :=
  getM M 0 0 * getM M 1 1 - getM M 0 1 * getM M 1 0

def det3 (M : List (List Int)) : Int :=
  getM M 0 0 * (getM M 1 1 * getM M 2 2 - getM M 1 2 * getM M 2 1) -
  getM M 0 1 * (getM M 1 0 * getM M 2 2 - getM M 1 2 * getM M 2 0) +
  getM M 0 2 * (getM M 1 0 * getM M 2 1 - getM M 1 1 * getM M 2 0)

def cofactor3 (M : List (List Int)) (r c : Nat) : Int :=
  let rows := [0, 1, 2, 3].filter (· != r)
  let cols := [0, 1, 2, 3].filter (· != c)
  let sub := rows.map (fun i => cols.map (fun j => getM M i j))
  det3 sub

def det4 (M : List (List Int)) : Int :=
  getM M 0 0 * cofactor3 M 0 0 -
  getM M 0 1 * cofactor3 M 0 1 +
  getM M 0 2 * cofactor3 M 0 2 -
  getM M 0 3 * cofactor3 M 0 3

def sylvester_pd4 (M : List (List Int)) : Bool :=
  (getM M 0 0 > 0) && (det2 M > 0) && (det3 M > 0) && (det4 M > 0)

def is_sym4 (M : List (List Int)) : Bool :=
  [0, 1, 2, 3].all (fun i => [0, 1, 2, 3].all (fun j => getM M i j == getM M j i))

def lyapunov_residual_zero (P A Q : List (List Int)) : Bool :=
  [0, 1, 2, 3].all (fun i =>
    [0, 1, 2, 3].all (fun j =>
      let s := [0, 1, 2, 3].foldl (fun acc t =>
        acc + getM P i t * getM A t j + getM A t i * getM P t j) 0
      s + getM Q i j == 0))

-- Exact companion numerator matrices A_int and authentic integer Lyapunov pairs (P_int, Q_int)
def A_k0 : List (List Int) := [
  [0, 71999999999999, 0, 0],
  [0, 0, 71999999999999, 0],
  [0, 0, 0, 71999999999999],
  [-648000324000009, -180000012, -719999892000008, -36000012]
]
def P_k0 : List (List Int) := [
  [3575003903, 943, 2675000939, 6],
  [943, 1297223038, 936, 397222457],
  [2675000939, 936, 2574998877, 99],
  [6, 397222457, 99, 297222178]
]
def Q_k0 : List (List Int) := [
  [7776003888000108, -179915701993912, 576031428001882, 35991238000613],
  [-179915701993912, 7208094053340854, -204000385995179, -23991174663438],
  [576031428001882, -204000385995179, 7775978616003456, 12013689999946],
  [35991238000613, -23991174663438, 12013689999946, 7144003949332470]
]

def A_k1 : List (List Int) := [
  [0, 71999999999999, 0, 0],
  [0, 0, 71999999999999, 0],
  [0, 0, 0, 71999999999999],
  [-647999568000009, -359999982, -720000144000008, -71999982]
]
def P_k1 : List (List Int) := [
  [1787496909, 943, 1337498882, 6],
  [943, 648610515, 936, 198610900],
  [1337498882, 936, 1287500257, 99],
  [6, 198610900, 99, 148611086]
]
def Q_k1 : List (List Int) := [
  [7775994816000108, -47903065005099, 575958096001882, 24013954998548],
  [-47903065005099, 7207840850009486, 16008814994815, -24030489994806],
  [575958096001882, 16008814994815, 7776028512003456, 16006186998063],
  [24013954998548, -24030489994806, 16006186998063, 7143991034001102]
]

def A_kbar : List (List Int) := [
  [0, 719999999999990000, 0, 0],
  [0, 0, 719999999999990000, 0],
  [0, 0, 0, 719999999999990000],
  [-6479995679924490000, -3600017819997, -7200001440025280000, -720003419997]
]
def P_kbar : List (List Int) := [
  [1787487960, 943, 1337492186, 6],
  [943, 648607268, 936, 198609906],
  [1337492186, 936, 1287493811, 99],
  [6, 198609906, 99, 148610342]
]
def Q_kbar : List (List Int) := [
  [77759948159093880000, 1670248520984459982, 5759580952685620000, 232118688017959982],
  [1670248520984459982, 72078401655877040564, 2323661761182399703, -240308998859280744],
  [5759580952685620000, 2323661761182399703, 77760285125024160000, 162735490821509703],
  [232118688017959982, -240308998859280744, 162735490821509703, 71439908973849597948]
]

theorem lyapunov_k0_verified :
    is_sym4 P_k0 = true ∧ is_sym4 Q_k0 = true ∧
    lyapunov_residual_zero P_k0 A_k0 Q_k0 = true ∧
    sylvester_pd4 P_k0 = true ∧ sylvester_pd4 Q_k0 = true := by
  decide

theorem lyapunov_k1_verified :
    is_sym4 P_k1 = true ∧ is_sym4 Q_k1 = true ∧
    lyapunov_residual_zero P_k1 A_k1 Q_k1 = true ∧
    sylvester_pd4 P_k1 = true ∧ sylvester_pd4 Q_k1 = true := by
  decide

theorem lyapunov_kbar_verified :
    is_sym4 P_kbar = true ∧ is_sym4 Q_kbar = true ∧
    lyapunov_residual_zero P_kbar A_kbar Q_kbar = true ∧
    sylvester_pd4 P_kbar = true ∧ sylvester_pd4 Q_kbar = true := by
  decide

-- 7. Exact 7x7 Sylvester resultant Res(A, B) != 0 via exact fraction-free Bareiss elimination
def bareiss_aux : Nat -> List (List Int) -> Nat -> Int -> Int
  | 0, _, _, prev_piv => prev_piv
  | fuel + 1, rows, k, prev_piv =>
    let n := rows.length
    let piv := (rows.getD k []).getD k 0
    if fuel == 0 then piv
    else
      let updated := (List.range n).map (fun i =>
        if i <= k then rows.getD i []
        else
          let row_i := rows.getD i []
          let row_k := rows.getD k []
          let mik := row_i.getD k 0
          (List.range n).map (fun j =>
            if j <= k then 0
            else (piv * row_i.getD j 0 - mik * row_k.getD j 0) / prev_piv))
      bareiss_aux fuel updated (k + 1) piv

def bareiss_step (rows : List (List Int)) (k : Nat) (prev_piv : Int) : Int :=
  bareiss_aux rows.length rows k prev_piv

def sylvester_AB : List (List Int) := [
  [a4, a3, a2, a1, a0,  0,  0],
  [ 0, a4, a3, a2, a1, a0,  0],
  [ 0,  0, a4, a3, a2, a1, a0],
  [b3, b2, b1, b0,  0,  0,  0],
  [ 0, b3, b2, b1, b0,  0,  0],
  [ 0,  0, b3, b2, b1, b0,  0],
  [ 0,  0,  0, b3, b2, b1, b0]
]

theorem sylvester_res_AB_exact :
    bareiss_step sylvester_AB 0 1 = 3611020200074572761533561350378381975239295257747211421797908480000000000000000 := by
  decide

theorem sylvester_res_AB_nonzero :
    bareiss_step sylvester_AB 0 1 ≠ 0 := by
  rw [sylvester_res_AB_exact]
  decide

end CarrascoLure
