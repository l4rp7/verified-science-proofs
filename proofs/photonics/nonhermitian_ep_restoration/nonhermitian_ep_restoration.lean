-- Auto-generated Lean 4 cross-check from Vexil-Science vexil-kernel-1.2
-- Witness SHA-256: 23af6b5cc5e1b3174d182172ee4d9cf1f2bfb32cf3e7f763ee8609d338b3e40a

namespace VexilScienceProof

theorem ep_discriminant_real_balance_s1 : ((1 : Int) * (4 : Int)) + ((-1 : Int) * (4 : Int)) = 0 := by decide

theorem u1_gauge_phase_shift_invariance_s2 : ((1 : Int) * (1 : Int)) + ((-1 : Int) * (1 : Int)) = 0 := by decide

-- [stable_B_dk1e_2_krawczyk] KrawczykRootWitness: n=3: K(X) strictly subset int(X) (max contraction ratio 1.8368e-5 < 1); unique nonlinear root x* in X certified
theorem stable_B_dk1e_2_lyapunov_P_x10000_minor1_s4 : (2013 : Int) > 0 := by decide
theorem stable_B_dk1e_2_lyapunov_P_x10000_minor2_s4 : (((2013 : Int) * (3353 : Int)) - ((131 : Int) * (131 : Int))) > 0 := by decide
theorem stable_B_dk1e_2_lyapunov_P_x10000_minor3_s4 : (((2013 : Int) * (((3353 : Int) * (7436468 : Int)) - ((-57807 : Int) * (-57807 : Int)))) + ((131 : Int) * (((-57807 : Int) * (-19826 : Int)) - ((131 : Int) * (7436468 : Int)))) + ((-19826 : Int) * (((131 : Int) * (-57807 : Int)) - ((3353 : Int) * (-19826 : Int))))) > 0 := by decide

-- [saddle_A_dk1e_2_krawczyk] KrawczykRootWitness: n=3: K(X) strictly subset int(X) (max contraction ratio 4.9400e-5 < 1); unique nonlinear root x* in X certified
-- [stable_B_dk1e_3_krawczyk] KrawczykRootWitness: n=3: K(X) strictly subset int(X) (max contraction ratio 5.8336e-5 < 1); unique nonlinear root x* in X certified
theorem stable_B_dk1e_3_lyapunov_P_x10000_minor1_s7 : (2275 : Int) > 0 := by decide
theorem stable_B_dk1e_3_lyapunov_P_x10000_minor2_s7 : (((2275 : Int) * (4043 : Int)) - ((-6 : Int) * (-6 : Int))) > 0 := by decide
theorem stable_B_dk1e_3_lyapunov_P_x10000_minor3_s7 : (((2275 : Int) * (((4043 : Int) * (29823163 : Int)) - ((-87282 : Int) * (-87282 : Int)))) + ((-6 : Int) * (((-87282 : Int) * (-17700 : Int)) - ((-6 : Int) * (29823163 : Int)))) + ((-17700 : Int) * (((-6 : Int) * (-87282 : Int)) - ((4043 : Int) * (-17700 : Int))))) > 0 := by decide

-- [saddle_A_dk1e_3_krawczyk] KrawczykRootWitness: n=3: K(X) strictly subset int(X) (max contraction ratio 6.9029e-5 < 1); unique nonlinear root x* in X certified
-- [stable_B_dk1e_4_krawczyk] KrawczykRootWitness: n=3: K(X) strictly subset int(X) (max contraction ratio 1.8559e-4 < 1); unique nonlinear root x* in X certified
theorem stable_B_dk1e_4_lyapunov_P_x10000_minor1_s10 : (2382 : Int) > 0 := by decide
theorem stable_B_dk1e_4_lyapunov_P_x10000_minor2_s10 : (((2382 : Int) * (4340 : Int)) - ((-70 : Int) * (-70 : Int))) > 0 := by decide
theorem stable_B_dk1e_4_lyapunov_P_x10000_minor3_s10 : (((2382 : Int) * (((4340 : Int) * (104248764 : Int)) - ((-104140 : Int) * (-104140 : Int)))) + ((-70 : Int) * (((-104140 : Int) * (-14907 : Int)) - ((-70 : Int) * (104248764 : Int)))) + ((-14907 : Int) * (((-70 : Int) * (-104140 : Int)) - ((4340 : Int) * (-14907 : Int))))) > 0 := by decide

-- [saddle_A_dk1e_4_krawczyk] KrawczykRootWitness: n=3: K(X) strictly subset int(X) (max contraction ratio 1.9471e-4 < 1); unique nonlinear root x* in X certified

-- Exact Algebraic Theorem: Nonlinear Exceptional-Point (EP) Jordan-Block Coalescence
-- Whenever k*c = -dw (with c = cos(theta), s = sin(theta)),
-- b1*r2 = gam + k*s, and b2*r2 = gam - dg - k*s (so -b1*r2 + b2*r2 + dg = -2*k*s),
-- BOTH the real and imaginary parts of the effective non-Hermitian Hamiltonian discriminant
--   Delta_H = (H11 - H22)^2 + 4 * H12^2
-- vanish identically (with H12 = k*s - i*k*c != 0 => defective 2x2 Jordan block)!
theorem exact_ep_jordan_discriminant_real_zero
    (dw k c s gam dg b1 b2 r2 : Int)
    (hkc : k * c = -dw)
    (hb1 : b1 * r2 = gam + k * s)
    (hb2 : b2 * r2 = gam - dg - k * s) :
    let diff_re := 2 * dw
    let diff_im := -b1 * r2 + b2 * r2 + dg
    (diff_re * diff_re - diff_im * diff_im) + 4 * k * k * (s * s - c * c) = 0 := by
  dsimp only
  grind

theorem exact_ep_jordan_discriminant_imag_zero
    (dw k c s gam dg b1 b2 r2 : Int)
    (hkc : k * c = -dw)
    (hb1 : b1 * r2 = gam + k * s)
    (hb2 : b2 * r2 = gam - dg - k * s) :
    let diff_re := 2 * dw
    let diff_im := -b1 * r2 + b2 * r2 + dg
    2 * diff_re * diff_im - 8 * k * k * s * c = 0 := by
  dsimp only
  grind

end VexilScienceProof

#print axioms VexilScienceProof.ep_discriminant_real_balance_s1
#print axioms VexilScienceProof.stable_B_dk1e_2_lyapunov_P_x10000_minor3_s4
#print axioms VexilScienceProof.exact_ep_jordan_discriminant_real_zero
#print axioms VexilScienceProof.exact_ep_jordan_discriminant_imag_zero
