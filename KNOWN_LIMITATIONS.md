# Known Limitations & Verification Policy

This file records the explicit trust boundaries and editorial rules governing all proof bundles in `l4rp7/verified-science-proofs`.

## 1. Trusted Computing Base (TCB) Boundaries
- **Lean 4 (`Stage 3`)**: Only the Lean 4 stage (`0 sorry`, `0` custom axioms) is checked by a small, widely audited formal proof kernel.
- **Rust (`Stage 1`, `vexil-kernel-1.2`) & Python (`Stage 2`, `mpmath.iv`)**: Both numerical interval stages use outward-rounded interval/ball arithmetic (mathematically rigorous real enclosures, not unverified float64 approximations), and cross-check each other independently—but neither the Rust verifier nor `mpmath.iv` is itself formally verified in Lean 4.
- **Independent Solo-Authored Status**: This repository is an independent, solo-authored effort and has **not** yet undergone formal journal peer review or an external third-party code audit. Independent reproduction via [`REPRODUCE.md`](REPRODUCE.md) is explicitly encouraged.

## 2. Proof-Pipeline Policy (All Current & Future Runs)
1. **Lean-first symbolic push**: Move as much of every proof as feasible into Lean 4 (exact symbolic polynomial identities, integer-scaled conservation laws, Sylvester PSD minor inequalities, and exact rational bounds where tractable) to minimize reliance on the numerical TCB.
2. **Strict claim accuracy**: Never inflate completion percentages, uniqueness scopes, or global-optimality claims beyond what all three verification stages actually certify. Any local certification (e.g., local Bautin wedge, local equilibrium box) must be labeled local.
3. **No hidden retractions**: If an earlier claim is narrowed or withdrawn, document the change explicitly here rather than silently editing results.
