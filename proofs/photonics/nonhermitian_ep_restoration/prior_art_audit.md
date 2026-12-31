# Prior-Art Audit — Non-Hermitian Dissipatively Coupled Nonlinear Cavities EP Restoration

- **Primary Reference:** Takahiro Uemura, Kota Yagi, Kenta Takata, and Masaya Notomi (08 Dec 2026), *Restoration of Exceptional-Point Response in Dissipatively Coupled Nonlinear Cavities*, `arXiv:2612.12342v1` (`[physics.optics]`).
  - Derives the two-cavity nonlinear coupled-mode model with gain saturation and predicts exact EP restoration at $(\kappa_{\text{EP}}, g_{\text{EP}}) \approx (1.012465, 1.804387)$ for $\Delta\omega = -1$, $\theta = 0.05\pi$, $\Delta g = 0$, $\beta_1 = 1.5\times 10^{-3}$, $\beta_2 = 1.0\times 10^{-3}$ using uncertified floating-point numerical continuation.
- **Prior Computer-Assisted / Interval / Lean 4 Proofs:**
  - Searched arXiv, Google Scholar, GitHub, and validated-numerics literature (INTLAB, RadiiPolynomial.jl, IntervalArithmetic.jl, CAPD, Lean 4) for `2612.12342` and nonlinear coupled-cavity EP restoration.
  - **Result:** Zero prior CAP, interval-arithmetic, or Lean 4 formalizations exist.
