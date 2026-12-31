# Exact Algebraic, Interpolation, Spectral, and Lyapunov Certificates for the Continuous-Time Carrasco Conjecture Counterexample

**Author:** Shlok Bendkule (ORCID: [0009-0004-8376-4387](https://orcid.org/0009-0004-8376-4387))  
**Primary Literature Target:** Juho Bae and Navid Azizan (Massachusetts Institute of Technology), *A Negative Answer to the Carrasco Conjecture in Continuous Time*, arXiv:2612.40107v1 (24 December 2026), DOI: `10.48550/arXiv.2612.40107`  
**Domain:** Nonlinear Control — Absolute Stability & Lur'e Systems  

## Abstract

This bundle provides independent, fail-closed, three-stage formal and interval-arithmetic verification of the exact finite-dimensional algebraic, frequency-domain interpolation, harmonic-duality, coprimality, Routh–Hurwitz, spectral, and Lyapunov pillars of Table I and Theorem 1 in Bae and Azizan (2026), which disproves the continuous-time Carrasco–Turner–Heath conjecture on the necessity of O'Shea–Zames–Falb (OZF) multipliers below the Nyquist limit.

All exact certificates are checked independently across three oracles: (1) `vexil-kernel-1.2` (`vexil 4.4.2`, 15 authentic rules), (2) an independent 65-digit `mpmath.iv` and exact `fractions.Fraction` verifier (zero `float64`, zero finite differences), and (3) a self-contained Pure Lean 4 (`v4.33.1`) file with zero Mathlib dependencies, zero `sorry`, and zero custom axioms.

## Exact Plant Specification (Table I, $r = 10^{-6}$)

For parameter $r = 10^{-6}$ and $\varepsilon = 144r / (72 - r^2) = 144000000 / 71999999999999$, the cleared integer plant $P(s) = B(s)/A(s)$ is:

| Power $j$ | Numerator $b_j$ | Denominator $a_j$ |
| --- | ---: | ---: |
| 4 | $0$ | $71999999999999$ |
| 3 | $35999970$ | $36000012$ |
| 2 | $252000000$ | $719999892000008$ |
| 1 | $179999970$ | $180000012$ |
| 0 | $-756000000$ | $648000324000009$ |

The closed-loop characteristic polynomial under negative feedback $1 + k P(s) = 0$ is $C_k(s) = A(s) + k B(s)$.

## Certified Results

1. **Exact Scale & Table I Consistency:** $(72 \cdot 10^{12} - 1) = a_4 = 71999999999999$ and $144 \cdot 10^6 = 144000000$, verified in Lean 4 (`table1_scale_exact`) and `vexil-kernel-1.2`.
2. **Exact $\mathbb{Z}[\mathrm{i}]$ Interpolation:** $P(\mathrm{i}) = -2 + \mathrm{i}$, $P(3\mathrm{i}) = -2 - \mathrm{i}$, and for $G(s) = 1 + P(s)$, $G(\mathrm{i}) = -1 + \mathrm{i}$ and $G(3\mathrm{i}) = -1 - \mathrm{i}$, verified without division by cross-multiplication in Lean 4 (`interpolation_Pi_exact`, `interpolation_P3i_exact`, `interpolation_Gi_and_G3i_exact`).
3. **Exact Harmonic Duality Identity (Eq. 23):** The algebraic identity
   $$3(c + s)(c^2 + s^2) + (c^3 - 3cs^2) - (3c^2s - s^3) = 4(c^3 + s^3)$$
   is proved identically for all $c, s \in \mathbb{Z}$ in Lean 4 (`eq23_trig_identity_exact`), establishing the key step for $3\operatorname{Re}\{M(1)G(\mathrm{i})\} + \operatorname{Re}\{M(3)G(3\mathrm{i})\} \le 0$ on the unit circle $c^2 + s^2 = 1$.
4. **Exact Nyquist Limit:** The constant term vanishes at $k_N = 72000036000001 / 84000000 \approx 857143.2857 > 2$ (`nyquist_limit_exact`).
5. **Exact Routh–Hurwitz Stability:** All five Routh–Hurwitz quantities $(c_4, h_1, h_2, h_3, c_0)$ are strictly positive at $k = 0$, $k = 1$, $\bar{k} = 1 + 10^{-5}$, and $k = 2$ (`routh_hurwitz_k0_pos`, `routh_hurwitz_k1_pos`, `routh_hurwitz_kbar_pos`, `routh_hurwitz_k2_pos`).
6. **Exact Coprimality ($7 \times 7$ Sylvester Resultant):** Using fraction-free Bareiss elimination in Pure Lean 4,
   $$\operatorname{Res}(A, B) = 3611020200074572761533561350378381975239295257747211421797908480000000000000000 \neq 0,$$
   proving $P(s)$ is irreducible with no pole–zero cancellations (`sylvester_res_AB_exact`, `sylvester_res_AB_nonzero`).
7. **Certified Closed-Loop Poles (Strict LHP):** All 6 upper-half-plane complex-conjugate poles at $k \in \{0, 1, 1 + 10^{-5}\}$ are enclosed via strict 2D Krawczyk contraction in both `vexil-kernel-1.2` and 65-digit `mpmath.iv`, each strictly inside the open left half-plane ($\operatorname{Re}(s) < -1.24 \times 10^{-7}$).
8. **Authentic Exact Integer $4 \times 4$ Lyapunov Pairs:** For $k = 0$, $k = 1$, and $\bar{k} = 1 + 10^{-5}$, exact symmetric integer matrices $(P_{\mathrm{int}}, Q_{\mathrm{int}})$ satisfy the exact Lyapunov equation
   $$P_{\mathrm{int}} A_{\mathrm{int}} + A_{\mathrm{int}}^\top P_{\mathrm{int}} + Q_{\mathrm{int}} = 0$$
   with all four leading principal minors strictly positive for both $P_{\mathrm{int}}$ (115–119 bits, verified in both `vexil-kernel-1.2` and Lean 4) and $Q_{\mathrm{int}}$ (211–265 bits, verified in exact arbitrary-precision Lean 4 `Int` and Python `Fraction`).

## Scope & Known Limitations

- **Certified:** All exact finite-dimensional algebraic, interpolation, harmonic-duality, coprimality, Nyquist-limit, Routh–Hurwitz, spectral-enclosure, and integer Lyapunov certificates derived from Table I of Bae and Azizan (2026).
- **Not Certified Here:** The infinite-dimensional $L^2$ operator-norm and integral-quadratic-constraint absolute stability proof for $k \in [1, 1.00001]$ across all slope-restricted nonlinearities (Sections IV–VI of Bae and Azizan, 2026), and the general continuous parameter interval $0 < r \le 10^{-6}$ (certified here at the published Table I instance $r = 10^{-6}$).
- **Arbitrary-Precision Sylvester Verification:** Using `vexil 4.4.2` (`vexil-kernel-1.2` with arbitrary-precision integer arithmetic), all six authentic $4\times 4$ integer Lyapunov matrices—both $P_{\mathrm{int}}$ (115–119 bits) and $Q_{\mathrm{int}}$ (211–265 bits)—are certified directly in Stage 1 as well as in Pure Lean 4 (`v4.33.1`) and Python `Fraction`.
