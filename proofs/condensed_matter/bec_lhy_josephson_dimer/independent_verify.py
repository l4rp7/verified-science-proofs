#!/usr/bin/env python3
"""
Independent 65-dps Interval-Arithmetic (mpmath.iv) + Exact Rational (Fraction) Oracle
for 2D Bose-Einstein Condensate LHY Josephson Dimer Bifurcations & Stability.

Primary Source:
  S. R. Otajonov & F. Kh. Abdullaev,
  "Josephson Dynamics of 2D Bose-Einstein Condensates in Dual-Core Trap:
   Homogeneous, Droplet-Droplet, and Vortex-Vortex Regimes",
  arXiv:2602.05001v2 (2026), Sec. III (Eqs. 4-5, 12-14).

Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
"""

import json
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 65
iv = mp.iv
iv.dps = 65


class IDual:
    """First-order forward-mode AD over mpmath.iv intervals (supports +, -, *, sqrt)."""
    def __init__(self, val, der):
        self.val = val if isinstance(val, iv.mpf) else iv.mpf(val)
        self.der = [d if isinstance(d, iv.mpf) else iv.mpf(d) for d in der]

    def __add__(self, o):
        if not isinstance(o, IDual):
            o = IDual(o, [iv.mpf(0)] * len(self.der))
        return IDual(self.val + o.val, [a + b for a, b in zip(self.der, o.der)])

    __radd__ = __add__

    def __sub__(self, o):
        if not isinstance(o, IDual):
            o = IDual(o, [iv.mpf(0)] * len(self.der))
        return IDual(self.val - o.val, [a - b for a, b in zip(self.der, o.der)])

    def __rsub__(self, o):
        o = IDual(o, [iv.mpf(0)] * len(self.der))
        return o - self

    def __mul__(self, o):
        if not isinstance(o, IDual):
            o = IDual(o, [iv.mpf(0)] * len(self.der))
        return IDual(
            self.val * o.val,
            [self.val * b + a * o.val for a, b in zip(self.der, o.der)],
        )

    __rmul__ = __mul__

    def __neg__(self):
        return IDual(-self.val, [-a for a in self.der])

    def sqrt(self):
        s = iv.sqrt(self.val)
        inv2s = iv.mpf(1) / (iv.mpf(2) * s)
        return IDual(s, [d * inv2s for d in self.der])


def eval_cubic_idual(x, kappa, sigma):
    x2 = x * x
    x3 = x2 * x
    return x3 * iv.mpf(3) - x2 * iv.mpf(2) + (iv.mpf(2) * kappa * sigma)


def eval_eq4_sn_idual(x, z, kappa):
    opz = z + iv.mpf(1)
    omz = (-z) + iv.mpf(1)
    s1 = opz.sqrt()
    s2 = omz.sqrt()
    sq = s1 * s2
    sq3 = sq * sq * sq
    x2 = x * x
    x3 = x2 * x
    f1 = z * (iv.mpf(-2) * kappa) + sq * (x2 * z * iv.mpf(2) - x3 * (s1 * opz - s2 * omz))
    f2 = sq3 * (x2 * iv.mpf(2) - x3 * (s1 + s2) * iv.mpf("1.5")) + (iv.mpf(-2) * kappa)
    return f1, f2


def eval_eq4_1d_idual(z, x_iv, kappa, sigma):
    opz = z + iv.mpf(1)
    omz = (-z) + iv.mpf(1)
    s1 = opz.sqrt()
    s2 = omz.sqrt()
    sq = s1 * s2
    x2 = x_iv * x_iv
    x3 = x2 * x_iv
    return z * (iv.mpf(-2) * kappa * sigma) + sq * (z * (iv.mpf(2) * x2) - (s1 * opz - s2 * omz) * x3)


def verify_krawczyk_1d(name, eval_fn, X_box, m_val, y_val):
    m = iv.mpf(str(m_val))
    X = iv.mpf([str(X_box[0]), str(X_box[1])])
    Y = iv.mpf(str(y_val))
    fm = eval_fn(IDual(m, [iv.mpf(1)])).val
    dfx = eval_fn(IDual(X, [iv.mpf(1)])).der[0]
    M = iv.mpf(1) - Y * dfx
    K = m - Y * fm + M * (X - m)
    assert K.a > X.a and K.b < X.b, f"{name}: Krawczyk failed containment"
    norm = max(abs(M.a), abs(M.b))
    assert norm < 1, f"{name}: ||M|| = {norm} >= 1"
    return float(norm), X


def verify_krawczyk_2d_sn(step, kappa):
    X = [iv.mpf([str(step["X"][0][0]), str(step["X"][0][1])]),
         iv.mpf([str(step["X"][1][0]), str(step["X"][1][1])])]
    m = [iv.mpf(str(step["m"][0])), iv.mpf(str(step["m"][1]))]
    Y = [[iv.mpf(str(step["Y"][i][j])) for j in range(2)] for i in range(2)]

    f1m, f2m = eval_eq4_sn_idual(IDual(m[0], [iv.mpf(1), iv.mpf(0)]),
                                 IDual(m[1], [iv.mpf(0), iv.mpf(1)]), kappa)
    fm = [f1m.val, f2m.val]

    f1x, f2x = eval_eq4_sn_idual(IDual(X[0], [iv.mpf(1), iv.mpf(0)]),
                                 IDual(X[1], [iv.mpf(0), iv.mpf(1)]), kappa)
    J = [[f1x.der[0], f1x.der[1]], [f2x.der[0], f2x.der[1]]]

    M = [[iv.mpf(0), iv.mpf(0)], [iv.mpf(0), iv.mpf(0)]]
    for i in range(2):
        for j in range(2):
            M[i][j] = (iv.mpf(1) if i == j else iv.mpf(0)) - (Y[i][0] * J[0][j] + Y[i][1] * J[1][j])

    K = []
    for i in range(2):
        ym = Y[i][0] * fm[0] + Y[i][1] * fm[1]
        mx = M[i][0] * (X[0] - m[0]) + M[i][1] * (X[1] - m[1])
        K.append(m[i] - ym + mx)

    for i in range(2):
        assert K[i].a > X[i].a and K[i].b < X[i].b, f"SN K[{i}] failed containment"
    norm = max(
        max(abs(M[i][0].a), abs(M[i][0].b)) + max(abs(M[i][1].a), abs(M[i][1].b))
        for i in range(2)
    )
    assert norm < 1, f"SN ||M|| = {norm} >= 1"
    return float(norm), X


def main():
    wit = json.load(open("bec_lhy_josephson_dimer.witness.v1.json"))
    steps = {s["id"]: s for s in wit["steps"]}

    print("=== STAGE 2: INDEPENDENT 65-DPS MPMATH.IV + EXACT FRACTION ORACLE ===")

    # 1. Exact rational verification of Fold-of-Pitchfork & Codimension-2 Tricritical boundaries
    x_fold = Fraction(4, 9)
    k_max = Fraction(16, 243)
    assert 3 * x_fold**3 - 2 * x_fold**2 + 2 * k_max == 0
    assert 9 * x_fold**2 - 4 * x_fold == 0

    x_tc = Fraction(8, 13)
    k_tc = Fraction(64, 2197)
    assert 3 * x_tc**3 - 2 * x_tc**2 + 2 * k_tc == 0
    assert Fraction(1, 8) * x_tc**3 - k_tc == 0
    gamma_tc = Fraction(3, 128) * x_tc**3 - Fraction(3, 4) * k_tc
    assert gamma_tc == Fraction(-36, 2197) < 0
    print(f"[PASS] Exact boundaries: kappa_max=16/243 ({float(k_max):.10f}), kappa_TC=64/2197 ({float(k_tc):.10f}), gamma_TC=-36/2197 < 0")

    # 2. 1D Krawczyk for all 3 pitchfork roots at (q=1, g=1, kappa=0.01)
    k_iv = iv.mpf("0.01")
    for sid, sig, label in [
        ("krawczyk_nb1_zero_phase_1d", iv.mpf(1), "N_{b,1} (sigma=+1)"),
        ("krawczyk_nb2_zero_phase_1d", iv.mpf(1), "N_{b,2} (sigma=+1)"),
        ("krawczyk_nb_pi_phase_1d", iv.mpf(-1), "N_b (sigma=-1)"),
    ]:
        s = steps[sid]
        norm, X = verify_krawczyk_1d(sid, lambda x: eval_cubic_idual(x, k_iv, sig), s["X"][0], s["m"][0], s["Y"][0][0])
        N_iv = iv.mpf(2) * X * X
        beta_iv = X**3 / iv.mpf(8) - k_iv * sig
        print(f"[PASS] {label}: N in [{mp.nstr(N_iv.a, 12)}, {mp.nstr(N_iv.b, 12)}], beta in [{mp.nstr(beta_iv.a, 6)}, {mp.nstr(beta_iv.b, 6)}], ||M||={norm:.2e}")

    # 3. 2D Krawczyk for saddle-node fold (x_s, Z_s) and correction of published N_s ~ 0.876157
    norm_sn, X_sn = verify_krawczyk_2d_sn(steps["krawczyk_saddle_node_2d"], k_iv)
    Ns_iv = iv.mpf(2) * X_sn[0] * X_sn[0]
    Zs_iv = X_sn[1]
    assert Ns_iv.a > iv.mpf("0.8762016") and Ns_iv.b < iv.mpf("0.8762017")
    print(f"[PASS] Saddle-node 2D Krawczyk ||M||={norm_sn:.2e}: N_s in [{mp.nstr(Ns_iv.a, 14)}, {mp.nstr(Ns_iv.b, 14)}], Z_s in [{mp.nstr(Zs_iv.a, 12)}, {mp.nstr(Zs_iv.b, 12)}]")

    # 4. Hysteresis equilibria at N = 0.86 (sigma=+1) & pi-phase broken center at N = 1.0 (sigma=-1)
    #    with uniform interval Hamiltonian Hessian certification
    for sid, N_str, sig, expect_center in [
        ("krawczyk_hyst_outer_center_1d", "0.86", iv.mpf(1), True),
        ("krawczyk_hyst_inner_saddle_1d", "0.86", iv.mpf(1), False),
        ("krawczyk_pi_broken_center_1d", "1.0", iv.mpf(-1), True),
    ]:
        s = steps[sid]
        x_iv = iv.sqrt(iv.mpf(N_str) / iv.mpf(2))
        norm, Z_iv = verify_krawczyk_1d(sid, lambda z: eval_eq4_1d_idual(z, x_iv, k_iv, sig), s["X"][0], s["m"][0], s["Y"][0][0])
        # Compute physical dF/dZ on Z_iv
        s1 = iv.sqrt(iv.mpf(1) + Z_iv)
        s2 = iv.sqrt(iv.mpf(1) - Z_iv)
        sq = s1 * s2
        dFdZ = iv.mpf(-2) * k_iv * sig / (sq**3) + iv.mpf(2) * x_iv**2 - iv.mpf("1.5") * x_iv**3 * (s1 + s2)
        h_th = iv.mpf(2) * k_iv * sq  # d^2(-H)/dtheta^2 for sig=+1, d^2(H)/dtheta^2 for sig=-1
        h_z = -dFdZ if sig == iv.mpf(1) else dFdZ
        if expect_center:
            assert h_z.a > 0 and h_th.a > 0, f"{sid}: expected center PD Hessian"
            print(f"[PASS] {sid}: Z in [{mp.nstr(Z_iv.a, 10)}, {mp.nstr(Z_iv.b, 10)}], uniform Hessian PD (h_z >= {mp.nstr(h_z.a, 6)}, h_th >= {mp.nstr(h_th.a, 6)})")
        else:
            assert h_z.b < 0 and h_th.a > 0, f"{sid}: expected saddle indefinite Hessian"
            print(f"[PASS] {sid}: Z in [{mp.nstr(Z_iv.a, 10)}, {mp.nstr(Z_iv.b, 10)}], uniform saddle (h_z <= {mp.nstr(h_z.b, 6)} < 0, h_th >= {mp.nstr(h_th.a, 6)} > 0)")

    # 5. Exact rational verification of the 3 exact integer Hamiltonian Hessians in the witness
    exact_hess_specs = [
        ("hessian_negH_zero_pre_exact", Fraction(1, 10), 1, 1000),
        ("hessian_negH_zero_post_exact", Fraction(2, 3), 1, 50),
        ("hessian_posH_pi_pre_exact", Fraction(1, 2), -1, 200),
    ]
    k_fr = Fraction(1, 100)
    for sid, x_fr, sig_int, scale in exact_hess_specs:
        # alpha = -3*x^3 + 2*x^2 - 2*k*sig
        alpha_fr = -3 * x_fr**3 + 2 * x_fr**2 - 2 * k_fr * sig_int
        h_z = -alpha_fr if sig_int == 1 else alpha_fr
        h_th = 2 * k_fr
        M_exp = [[int(h_z * scale), 0], [0, int(h_th * scale)]]
        M_wit = [[int(v) for v in row] for row in steps[sid]["M"]]
        assert M_wit == M_exp, f"{sid}: mismatch {M_wit} vs {M_exp}"
        assert M_exp[0][0] > 0 and M_exp[1][1] > 0
        print(f"[PASS] {sid}: exact integer Hessian {M_exp} verified (scale={scale})")

    print("ALL STAGE-2 65-DPS MPMATH.IV & EXACT RATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
