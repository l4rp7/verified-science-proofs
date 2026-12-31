# Computer-Assisted Proof of a Non-Degenerate Codimension-2 Bautin (Generalized Hopf) Bifurcation in the Class 3 Minimal Zero-One Mass-Action Chemical Reaction Network

**Author:** Shlok Bendkule (ORCID: 0009-0004-8376-4387)  
**Target Reference:** Kaizhang Wang & Bican Xia (Dec 2026), *Classification of minimal zero-one reaction networks admitting nondegenerate Hopf bifurcations*, `arXiv:2612.45461`.

## 1. Model & Exact Algebraic Reduction
We study the **Class 3** minimal zero-one mass-action network on 4 species ($X_1, X_2, X_3, X_4$) and 5 reactions ($\mathrm{rank}(N) = 4$, $\ker(N) = \mathrm{span}\{(1,1,1,1,1)^\top\}$):
- $R_1: X_1 + X_2 + X_3 + X_4 \xrightarrow{k_1} 0$
- $R_2: X_1 + X_2 + X_4 \xrightarrow{k_2} X_4$
- $R_3: X_1 \xrightarrow{k_3} X_1 + X_2$
- $R_4: X_2 \xrightarrow{k_4} X_1 + X_2 + X_4$
- $R_5: 0 \xrightarrow{k_5} X_1 + X_2 + X_3$

Under the positive steady-state parameterization $k_1 = h_1 h_2 h_3 h_4$, $k_2 = h_1 h_2 h_4$, $k_3 = h_1$, $k_4 = h_2$, $k_5 = 1$ ($h \in \mathbb{R}_{>0}^4$), the unique positive steady state is $x^* = (1/h_1, 1/h_2, 1/h_3, 1/h_4)$, and the characteristic polynomial $\det(\lambda I - J(x^*)) = \lambda^4 + a_1 \lambda^3 + a_2 \lambda^2 + a_3 \lambda + a_4$ has coefficients:
$$a_1 = 2h_1 + 2h_2 + h_3 + h_4, \quad a_2 = 3h_1 h_2 + h_1 h_3 + h_2 h_3 + 2h_2 h_4, \quad a_3 = h_2(h_1 h_3 + h_1 h_4 + h_3 h_4), \quad a_4 = h_1 h_2 h_3 h_4.$$

Setting $h_3 = h_4 = 1$, the third Hurwitz determinant satisfies the exact polynomial identity (formally proved in Lean 4 `v4.33.1`, theorem `class3_hurwitz_H3_identity`):
$$H_3(h_1, h_2, 1, 1) = a_1 a_2 a_3 - a_3^2 - a_1^2 a_4 = h_2\Big((12 h_1^2 + 14 h_1 + 6) h_2^2 + (12 h_1^3 + 22 h_1^2 + 14 h_1 + 5) h_2 - 2 h_1^2 - 2 h_1\Big).$$
For every $h_1 > 0$, Descartes' rule of signs guarantees a unique positive root $h_2 = h_2(h_1) > 0$ of $H_3(h_1, h_2, 1, 1) = 0$, defining a smooth Hopf curve along which $J(x^*)$ has a simple purely imaginary pair $\pm i\omega_0$ ($\omega_0 = \sqrt{a_3/a_1} > 0$) and two strictly negative real eigenvalues $\lambda_3, \lambda_4 < 0$.

## 2. Main Theorem (Triple-Oracle Certified)
**Theorem (Codimension-2 Supercritical Order-2 Bautin Bifurcation in Class 3 CRN).**  
Fix $h_3 = h_4 = 1$ (so $k_1 = k_2 = h_1 h_2$, $k_3 = h_1$, $k_4 = h_2$, $k_5 = 1$). Then there exists a unique Bautin (generalized Hopf) bifurcation point $(h_1^*, h_2^*)$ inside the certified 60-digit interval box:
- $h_1^* \in [1.2263064224760247051422220809124,\; 1.2263064224760247051422222809124]$ (width $2 \times 10^{-25}$),
- $h_2^* \in [0.068092715269747022609909082798816,\; 0.068092715269747022609909700112515]$,
- $\omega_0^* \in [0.2263470214986709232048927985,\; 0.2263470214986709232048937990]$,

at which all codimension-2 Bautin non-degeneracy conditions hold rigorously:
1. **Simple purely imaginary pair & hyperbolic non-center stability:** $\lambda_{1,2} = \pm i\omega_0^*$ and $\lambda_3 \in [-0.38798675, -0.38798674] < 0$, $\lambda_4 \in [-4.20081153, -4.20081152] < 0$. Additionally, Stage 1 & Stage 3 certify $P \succ 0$ via exact integer Sylvester principal minors for three Lyapunov matrices, and Stage 2 certifies $Q = -(C^\top P + PC) \succ 0$ on the non-center 2D companion block in 60-digit `mpmath.iv`.
2. **Simple zero of first Lyapunov coefficient $l_1$:** $l_1(h_1^-) \le -7.71335 \times 10^{-28} < 0 < +7.71373 \times 10^{-28} \le l_1(h_1^+)$, with $\frac{dl_1}{dh_1}(I_{h_1}) \subset [0.0077135423082535235,\; 0.0077135423082535253] > 0$ (uniqueness in $I_{h_1}$).
3. **Non-degenerate negative second Lyapunov coefficient $l_2$:** Under $\|q\|_2 = 1$ normalization,
   $$l_2(I_{h_1}) \subset [-0.0001954375679295680,\; -0.0001954375679293014] < 0.$$
4. **Full 2-parameter transversality in physical rate constants $(k_3, k_4)$:** Holding $k_1^* = k_2^* = h_1^* h_2^*$ and $k_5 = 1$ fixed, 60-digit interval forward-mode dual-number automatic differentiation proves:
   $$\det \frac{\partial(\mathrm{Re}\,\nu_+, l_1)}{\partial(k_3, k_4)}\Big|_{I_{h_1}} \subset [0.0060373155146226526,\; 0.0060373155146226547] > 0.$$

**Corollary (Local Coexistence of Two Positive Limit Cycles).**  
By Kuznetsov's Bautin normal-form theorem (Theorem 8.2 / §8.3), for $(k_3, k_4)$ in a sufficiently small open wedge in the $l_1 > 0$, $\mathrm{Re}\,\nu_+ < 0$ quadrant adjacent to $(k_3^*, k_4^*)$, the Class 3 mass-action ODE admits at least **two concentric positive periodic orbits** surrounding $x^*$: an **orbitally asymptotically stable outer limit cycle** and an **unstable inner limit cycle** (which collide and annihilate along a fold-of-limit-cycles curve).

## 3. Verification Boundaries & Honest Calibration
- **Scope:** Certifies **local coexistence** of two positive limit cycles in an open neighborhood of $(k_3^*, k_4^*)$; global uniqueness or maximum number of limit cycles across all $\mathbb{R}_{>0}^5$ is **not** claimed.
- **Stage 1 (Vexil `v4.2.0`, `vexil-kernel-1.2`):** Certifies 13 witness steps (`4 ExactLinearConservation`, `6 KrawczykRootWitness`, `3 ExactIntegerSylvesterPSD` for $P \succ 0$). Raw source SHA-256: `639779afc6b60226ba8e3a2c0e37c21e355d1367adda72e5b91c5848fdc6af33`; Vexil AST `module_sha256`: `150dcce57c61010c2c0b005040c9adcf1b3ca7c217d2f18b2cfd3d47dbfa619c`; `witness_sha256`: `3157f4fbb7b13266eda8db82ef0ed0ff674561ae337de740cec4191bcc688a4f`.
- **Stage 2 (`independent_verify.py`):** 60-digit `mpmath.iv` interval arithmetic + interval forward-mode dual-number AD (zero `float64`, zero finite differences). Independently certifies all 13 Stage 1 steps, $Q = -(C^\top P + P C) \succ 0$, IVT sign change of $l_1$, $l_1' > 0$, $l_2 < 0$, $\det J_{\text{transv}} > 0$, and $\lambda_{3,4} < 0$.
- **Stage 3 (`crnt_class3_bautin.lean`, Lean 4 `v4.33.1`):** Formally proves the 4 exact stoichiometric flux-balance identities (0 axioms), the 6 exact integer Sylvester minor inequalities for $P \succ 0$ (0 axioms), and the exact symbolic $H_3(h_1, h_2, 1, 1)$ polynomial identity (standard Lean 4 core axioms only, 0 custom axioms, 0 `sorry`).

---
## 4. Vexil-Science Cryptographic Verification Appendix
# Verified Scientific Proof Appendix: Class 3 Minimal Zero-One Mass-Action CRN: Codimension-2 Bautin Bifurcation (arXiv:2612.45461v1)

- **Source Module**: `crnt_class3_bautin.vxl` (`module_sha256`: `150dcce57c61010c2c0b005040c9adcf1b3ca7c217d2f18b2cfd3d47dbfa619c`)
- **Proof Witness**: `crnt_class3_bautin.witness.v1.json` (`witness_sha256`: `3157f4fbb7b13266eda8db82ef0ed0ff674561ae337de740cec4191bcc688a4f`)
- **Independent Checker**: `vexil-kernel-1.2` (zero-dependency De Bruijn kernel)

## 1. Formal Model & Contracts

- **Declared SI/Scientific Units**: `Conc`, `Flux`
- **Conservation Laws**: `law flux_balance_x1`
- **Runtime-Guarded C-ABI Kernels**: `hurwitz_h3`, `steady_state_res_norm`, `main`

## 2. Kernel-Checked Proof Derivation

| Step | Tier | Rule | Kernel-Verified Claim & Residual |
| --- | --- | --- | --- |
| `flux_balance_X1` | Kernel-Proved (Exact `i128`) | `ExactLinearConservation` | Exact i128 identity `flux_balance_X1` verified: sum(c_i * q_i) = 0 (5 terms) |
| `flux_balance_X2` | Kernel-Proved (Exact `i128`) | `ExactLinearConservation` | Exact i128 identity `flux_balance_X2` verified: sum(c_i * q_i) = 0 (5 terms) |
| `flux_balance_X3` | Kernel-Proved (Exact `i128`) | `ExactLinearConservation` | Exact i128 identity `flux_balance_X3` verified: sum(c_i * q_i) = 0 (5 terms) |
| `flux_balance_X4` | Kernel-Proved (Exact `i128`) | `ExactLinearConservation` | Exact i128 identity `flux_balance_X4` verified: sum(c_i * q_i) = 0 (5 terms) |
| `bautin_star_ss4d_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.1137e-6 < 1); unique nonlinear root x* in X certified |
| `bautin_star_h3_root_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 5.5511e-8 < 1); unique nonlinear root x* in X certified |
| `bautin_star_noncenter_lyapunov_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `bautin_star_noncenter_lyapunov_P_x10000` (2x2, 0 float axioms): d1=33886, d2=81504951 > 0 |
| `hopf_h1_1_supercritical_ss4d_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 5.1648e-6 < 1); unique nonlinear root x* in X certified |
| `hopf_h1_1_supercritical_h3_root_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 4.8572e-8 < 1); unique nonlinear root x* in X certified |
| `hopf_h1_1_supercritical_noncenter_lyapunov_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `hopf_h1_1_supercritical_noncenter_lyapunov_P_x10000` (2x2, 0 float axioms): d1=35746, d2=96278970 > 0 |
| `hopf_h1_2_subcritical_ss4d_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=4: K(X) strictly subset int(X) (max contraction ratio 6.5087e-6 < 1); unique nonlinear root x* in X certified |
| `hopf_h1_2_subcritical_h3_root_krawczyk` | Certified-Nonlinear-Root (Outward Krawczyk) | `KrawczykRootWitness` | n=1: K(X) strictly subset int(X) (max contraction ratio 2.7756e-8 < 1); unique nonlinear root x* in X certified |
| `hopf_h1_2_subcritical_noncenter_lyapunov_psd` | Kernel-Proved (Exact `i128`, 0 float axioms) | `ExactIntegerSylvesterPSD` | Exact i128 Sylvester PSD `hopf_h1_2_subcritical_noncenter_lyapunov_P_x10000` (2x2, 0 float axioms): d1=30637, d2=53926910 > 0 |

## 3. Trust Boundary (`#print axioms` Equivalent)

| Axiom / Assumption | Classification |
| --- | --- |
| `ieee754_round_nearest_even` | Certified-Inner-Regime Mathematical Axiom |
| `taylor_remainder_bound` | Certified-Inner-Regime Mathematical Axiom |

## 4. Independent Replay Command

```bash
vexil kernel-check crnt_class3_bautin.witness.v1.json --source crnt_class3_bautin.vxl
```
