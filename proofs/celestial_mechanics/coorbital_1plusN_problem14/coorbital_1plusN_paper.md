# Verified Scientific Proof Appendix: Albouy-Cabral-Santos Problem 14: Certified 1+6, 1+7, 1+8 Coorbital Central Configurations & Reduced Hessian Classification

- **Source Module**: `coorbital_1plusN_problem14.vxl` (`module_sha256`: `c5234a854269ecef97944c1f03fa83276788c89ea60baec382966bad7c58cc4e`)
- **Proof Witness**: `coorbital_1plusN_problem14.witness.v1.json` (`witness_sha256`: `9d676fea60c7e068215160a37a6eb39698fda12f14525d180c4b67bce211fac5`)
- **Independent Checker**: `vexil-kernel-1.2` (zero-dependency De Bruijn kernel)

## 1. Formal Model & Contracts

- **Declared SI/Scientific Units**: `Hz`, `N`, `J`
- **Conservation Laws**: `law coorbital_torque_balance`
- **Runtime-Guarded C-ABI Kernels**: `coorbital_kernel`, `pair_force`, `residual_n6_6A`, `residual_n7_7A`, `residual_n8_8A`, `main`

## 2. Kernel-Checked Proof Derivation

| Step | Tier | Rule | Kernel-Verified Claim & Residual |
| --- | --- | --- | --- |
| `coorbital_rotational_torque_conservation` | Kernel-Proved (Exact `i128`) | `ExactLinearConservation` | Exact i128 identity `pairwise_antisymmetric_torque_sum` verified: sum(c_i * q_i) = 0 (2 terms) |
| `n6_typeIa_nonreg_6A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.8311e-6 < 1); unique nonlinear root x* in X certified |
| `n6_typeIa_nonreg_6A_neg_hess_sylvester_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `n6_typeIa_nonreg_6A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=175227, d2=60883273181, d3=51528437479496881 > 0 |
| `n6_typeII_nonreg_6B_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=2: K(X) strictly subset int(X) (max contraction ratio 3.4084e-6 < 1); unique nonlinear root x* in X certified |
| `n6_typeII_nonreg_6B_neg_hess_sylvester_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `n6_typeII_nonreg_6B_neg_hess_psd_x10000` (2x2, 0 float axioms): d1=226906, d2=5511468881 > 0 |
| `n6_regular_6A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.3889e-5 < 1); unique nonlinear root x* in X certified |
| `n7_typeIa_nonreg_7A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 3.6304e-6 < 1); unique nonlinear root x* in X certified |
| `n7_typeIa_nonreg_7A_neg_hess_sylvester_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `n7_typeIa_nonreg_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=953692, d2=454687500191, d3=38511241402753400 > 0 |
| `n7_typeIb_nonreg_7A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 1.3993e-4 < 1); unique nonlinear root x* in X certified |
| `n7_typeIIIb_nonreg_7A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 2.2625e-4 < 1); unique nonlinear root x* in X certified |
| `n7_typeII_nonreg_7A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 8.5343e-5 < 1); unique nonlinear root x* in X certified |
| `n7_typeII_nonreg_7A_neg_hess_sylvester_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `n7_typeII_nonreg_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=66378, d2=3145098345, d3=121597794911245 > 0 |
| `n7_regular_7A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=3: K(X) strictly subset int(X) (max contraction ratio 3.1146e-4 < 1); unique nonlinear root x* in X certified |
| `n7_regular_7A_neg_hess_sylvester_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `n7_regular_7A_neg_hess_psd_x10000` (3x3, 0 float axioms): d1=113908, d2=4017074640, d3=10370242832208 > 0 |
| `n8_typeIb_nonreg_8A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.4788e-5 < 1); unique nonlinear root x* in X certified |
| `n8_typeIa_nonreg_8A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 9.3814e-6 < 1); unique nonlinear root x* in X certified |
| `n8_typeIa_nonreg_8A_neg_hess_sylvester_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `n8_typeIa_nonreg_8A_neg_hess_psd_x10000` (4x4, 0 float axioms): d1=165207, d2=58212457211, d3=28812603374603136, d4=35574375045996045386109 > 0 |
| `n8_regular_8A_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.9684e-5 < 1); unique nonlinear root x* in X certified |
| `n8_regular_8A_neg_hess_sylvester_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `n8_regular_8A_neg_hess_psd_x10000` (4x4, 0 float axioms): d1=273175, d2=37869726775, d3=2219589965547244, d4=162734628831398290920 > 0 |

## 3. Trust Boundary (`#print axioms` Equivalent)

| Axiom / Assumption | Classification |
| --- | --- |
| `ieee754_round_nearest_even` | Certified-Inner-Regime Mathematical Axiom |
| `taylor_remainder_bound` | Certified-Inner-Regime Mathematical Axiom |

## 4. Independent Replay Command

```bash
vexil kernel-check coorbital_1plusN_problem14.witness.v1.json --source coorbital_1plusN_problem14.vxl
```
