# Verified Scientific Proof Appendix: 5-Bus Lossy Heterogeneous K5 PV Power-Flow: >=10 Certified Real-Torus Equilibria & Uniform Lyapunov Stability

- **Source Module**: `lossy_5bus_pv_powerflow.vxl` (`module_sha256`: `1cdd805f1d4bc219ab5943e2b70d271cf17e48305c0befe453a78a09248e3d9e`)
- **Proof Witness**: `lossy_5bus_pv_powerflow.witness.v1.json` (`witness_sha256`: `cb8f69cec12d3f8b565006f5c6cd6b2b38761514e9723ee0846c31ddbdbdefa4`)
- **Independent Checker**: `vexil-kernel-1.2` (zero-dependency De Bruijn kernel)

## 1. Formal Model & Contracts

- **Declared SI/Scientific Units**: `Hz`, `N`, `J`, `W`
- **Conservation Laws**: `law net_injection_balance`
- **Runtime-Guarded C-ABI Kernels**: `line_flow`, `mismatch_1`, `mismatch_2`, `mismatch_3`, `mismatch_4`, `residual_linf`, `total_active_loss`, `main`

## 2. Kernel-Checked Proof Derivation

| Step | Tier | Rule | Kernel-Verified Claim & Residual |
| --- | --- | --- | --- |
| `net_injection_balance_x100` | Kernel-Proved (Exact `i128`) | `ExactLinearConservation` | Exact i128 identity `active_power_injection_balance_x100` verified: sum(c_i * q_i) = 0 (5 terms) |
| `eq_00_morse0_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.8369e-6 < 1); unique nonlinear root x* in X certified |
| `eq_01_morse1_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 1.8763e-6 < 1); unique nonlinear root x* in X certified |
| `eq_02_morse1_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.4808e-6 < 1); unique nonlinear root x* in X certified |
| `eq_03_morse1_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.5503e-6 < 1); unique nonlinear root x* in X certified |
| `eq_04_morse1_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.5553e-6 < 1); unique nonlinear root x* in X certified |
| `eq_05_morse1_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 2.4988e-6 < 1); unique nonlinear root x* in X certified |
| `eq_06_morse2_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 4.5253e-6 < 1); unique nonlinear root x* in X certified |
| `eq_07_morse2_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.6466e-6 < 1); unique nonlinear root x* in X certified |
| `eq_08_morse2_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.4362e-6 < 1); unique nonlinear root x* in X certified |
| `eq_09_morse2_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 4.4309e-6 < 1); unique nonlinear root x* in X certified |
| `stable_eq00_uniform_sylvester_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `lossy_5bus_eq00_uniform_lyapunov_psd_x10000` (4x4, 0 float axioms): d1=38486, d2=1389779156, d3=43686088410014, d4=990066448013009307 > 0 |

## 3. Trust Boundary (`#print axioms` Equivalent)

| Axiom / Assumption | Classification |
| --- | --- |
| `ieee754_round_nearest_even` | Certified-Inner-Regime Mathematical Axiom |
| `taylor_remainder_bound` | Certified-Inner-Regime Mathematical Axiom |

## 4. Independent Replay Command

```bash
vexil kernel-check lossy_5bus_pv_powerflow.witness.v1.json --source lossy_5bus_pv_powerflow.vxl
```
