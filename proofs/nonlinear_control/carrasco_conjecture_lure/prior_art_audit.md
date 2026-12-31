# Prior Art & Literature Audit

**Bundle:** `nonlinear_control/carrasco_conjecture_lure`  
**Primary Source:** Juho Bae and Navid Azizan (Massachusetts Institute of Technology), *A Negative Answer to the Carrasco Conjecture in Continuous Time*, arXiv:2612.40107v1 (24 December 2026), `https://arxiv.org/abs/2612.40107`.

## Grounded Literature Index (12 Sources)

1. **Bae & Azizan (2026)** — *A Negative Answer to the Carrasco Conjecture in Continuous Time*, arXiv:2612.40107v1 (`https://arxiv.org/abs/2612.40107`). Primary source defining the fourth-order counterexample plant in Table I ($r = 10^{-6}$), Eq. (14), Eq. (23), and Theorem 1.
2. **Carrasco, Turner & Heath (2016)** — *Zames–Falb multipliers for absolute stability: From O'Shea's contribution to convex searches*, European Journal of Control 28, 1–19. States the continuous-time necessity conjecture (Sec. 8, Conjecture 1) addressed by Bae & Azizan.
3. **O'Shea (1967)** — *An improved frequency time domain stability criterion for autonomous continuous systems*, IEEE Transactions on Automatic Control 12(6), 725–731. Original operator multiplier class for monotone nonlinearities.
4. **Zames & Falb (1968)** — *Stability conditions for systems with monotone and slope-restricted nonlinearities*, SIAM Journal on Control 6(1), 89–108. Foundational sufficiency theorem for OZF multipliers in continuous time.
5. **Seiler, Carrasco, Turner & Heath (2019–2024)** — Convex/LMI searches and phase-limitation analyses for continuous-time Zames–Falb multipliers.
6. **Heath, Carrasco & de la Sen (2015)** — *Second-order counterexamples to the discrete-time Kalman conjecture*, Automatica 60, 140–144. Context on classical absolute stability conjecture counterexamples.
7. **Megretski & Rantzer (1997)** — *System analysis via integral quadratic constraints*, IEEE Transactions on Automatic Control 42(6), 819–830. IQC framework linking multiplier feasibility to $L^2$ stability.
8. **Willems (1971)** — *Analysis of Feedback Systems*, MIT Press. Classical stability theory for Lur'e feedback loops and passivity multipliers.
9. **Krawczyk (1969)** — *Newton-Algorithmen zur Bestimmung von Nullstellen mit Fehlerschranken*, Computing 4, 187–201. Interval Newton-type contraction test used here to enclose closed-loop poles strictly inside the open left half-plane.
10. **Bareiss (1968)** — *Sylvester's identity and multistep integer-preserving Gaussian elimination*, Mathematics of Computation 22(103), 565–578. Fraction-free elimination algorithm used in the Pure Lean 4 $7 \times 7$ resultant proof.
11. **Sylvester (1852)** — Leading principal minor criterion for positive definiteness of real symmetric matrices, applied here to exact integer Lyapunov pairs $(P_{\mathrm{int}}, Q_{\mathrm{int}})$.
12. **Routh (1877) & Hurwitz (1895)** — Exact algebraic criterion for all roots of a real polynomial lying in the open left half-plane, applied at $k \in \{0, 1, 1 + 10^{-5}, 2\}$.

## Repository Non-Duplication Check

No existing bundle in `l4rp7/verified-science-proofs` covers nonlinear control theory, Lur'e absolute stability, O'Shea–Zames–Falb multipliers, or the Carrasco conjecture. This bundle introduces the `nonlinear_control` domain.
