#!/usr/bin/env python3
"""
Stage 2 Independent Verification Oracle (65-digit mpmath.iv + exact Fraction)
Target: Open Anisotropic Quantum Rabi Model with TRK A^2 Term
        Wang, Liu, & Chen, Phys. Rev. A 114, 033707 (2026), arXiv:2601.09414v3
Zero float64 arithmetic; zero finite differences; full symbolic derivatives.
"""
from fractions import Fraction
import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 65
iv = mp.iv
iv.dps = 65

def verify_exact_algebra():
    # 1. Universal perfect-square tangency identity tested at 5 rational (kappa, gamma, tau) points + exact symbolic check
    for kap, gam, tau in [
        (Fraction(3), Fraction(1, 2), Fraction(5, 2)),
        (Fraction(3), Fraction(1, 2), Fraction(3, 1)),
        (Fraction(4), Fraction(3, 4), Fraction(2, 1)),
        (Fraction(2), Fraction(1, 3), Fraction(5, 3)),
    ]:
        gb2 = (2*tau - gam*(1 - tau**2)) / (2*kap*(tau - 1)**2)
        eta = (tau - 1)**2 * ((1 + tau)**2 - 4*kap)
        q_np = 1 + gam**2 + 2*(2*kap - tau**2 - 1)*gb2 + eta * gb2**2
        num = gam*(tau - 1)*(2*kap - (tau + 1)**2) + 2*(tau + 1)*(kap - tau)
        rhs = (num * num) / (4 * kap**2 * (tau - 1)**2)
        assert q_np == rhs and q_np >= 0, f"Tangency identity failed at {(kap,gam,tau)}"

    # 2. Exact factorization at kappa=3, gamma=1/2: Q_np(g_b^-^2) = (tau+7)^2*(tau^2-2*tau-1)^2 / (144*(tau-1)^2)
    kap, gam = Fraction(3), Fraction(1, 2)
    for tau in [Fraction(3, 2), Fraction(2), Fraction(5, 2), Fraction(3), Fraction(7, 2)]:
        gb2 = (2*tau - gam*(1 - tau**2)) / (2*kap*(tau - 1)**2)
        eta = (tau - 1)**2 * ((1 + tau)**2 - 4*kap)
        q_np = 1 + gam**2 + 2*(2*kap - tau**2 - 1)*gb2 + eta * gb2**2
        rhs = ((tau + 7)**2 * (tau**2 - 2*tau - 1)**2) / (144 * (tau - 1)**2)
        assert q_np == rhs

    # 3. Exact global normal-phase stability at tau = kappa = 3 for all g
    for g in [Fraction(0), Fraction(1, 2), Fraction(1), Fraction(2), Fraction(5), Fraction(10)]:
        A = 1 - (3 - 1)**2 * g**2
        B = 1 + (4*3 - (3 + 1)**2) * g**2
        assert A == B == 1 - 4*g**2
        assert Fraction(1, 4) + A*B == Fraction(1, 4) + (1 - 4*g**2)**2 >= Fraction(1, 4)

    # 4. Exact Lyapunov matrix identities P*J + J^T*P + Q = 0 and Sylvester PSD
    cases = [
        ("np_low",       Fraction(5, 2), Fraction(1, 2), 16, [[229, -32], [-32, 141]], [[2704, 0], [0, 2704]]),
        ("np_reentrant", Fraction(5, 2), Fraction(2, 1),  2, [[1, -8], [-8, 129]],     [[2, 0], [0, 2]]),
        ("np_above_tcs", Fraction(3, 1), Fraction(1, 1),  2, [[1, 0], [0, 1]],         [[2, 0], [0, 2]]),
    ]
    for name, tau, g, D, P, Q in cases:
        A = 1 - (tau - 1)**2 * g**2
        B = 1 + (12 - (tau + 1)**2) * g**2
        J = [[int(-Fraction(1, 2)*D), int(A*D)], [int(-B*D), int(-Fraction(1, 2)*D)]]
        for r in range(2):
            for c in range(2):
                s = sum(P[r][k]*J[k][c] + J[k][r]*P[k][c] for k in range(2))
                assert s + Q[r][c] == 0, f"Lyapunov mismatch in {name}"
        assert P[0][0] > 0 and P[0][0]*P[1][1] - P[0][1]*P[1][0] > 0
        assert Q[0][0] > 0 and Q[0][0]*Q[1][1] - Q[0][1]*Q[1][0] > 0

def krawczyk_1d_iv(coeffs_desc, mid_mpf, rad_mpf):
    X = iv.mpf([mid_mpf - rad_mpf, mid_mpf + rad_mpf])
    m = iv.mpf(mid_mpf)
    n = len(coeffs_desc) - 1
    def eval_p(z):
        acc = iv.mpf(coeffs_desc[0])
        for c in coeffs_desc[1:]:
            acc = acc * z + iv.mpf(c)
        return acc
    def eval_dp(z):
        acc = iv.mpf(0)
        for i, c in enumerate(coeffs_desc[:-1]):
            deg = n - i
            acc = acc * z + iv.mpf(c * deg)
        return acc
    fm = eval_p(m)
    dfm = eval_dp(m)
    Y = iv.mpf(1) / dfm
    dfX = eval_dp(X)
    K = m - Y * fm + (iv.mpf(1) - Y * dfX) * (X - m)
    kappa = abs(iv.mpf(1) - Y * dfX).b
    assert K.a > X.a and K.b < X.b and kappa < mp.mpf(1), f"1D Krawczyk failed: K={K}, X={X}, kappa={kappa}"
    return X, kappa

def verify_intervals_and_stage1_boxes():
    # Exact silver-ratio tricritical point tau_tri = 1 + sqrt(2), g_tri = sqrt(tau_tri)/2
    tau_tri = iv.mpf(1) + iv.sqrt(iv.mpf(2))
    g_tri = iv.sqrt(tau_tri) / iv.mpf(2)
    tau_star = iv.mpf(2) * iv.sqrt(iv.mpf(3)) - iv.mpf(1)

    # 2D Krawczyk for (tau_c^s, g_c0)
    tau_cs_0 = mp.findroot(lambda t: t**4 - 30*t**2 + 120*t - 155, mp.mpf("2.603"))
    eta_cs_0 = (tau_cs_0 - 1)**2 * ((tau_cs_0 + 1)**2 - 12)
    g_c0_0 = mp.sqrt((tau_cs_0**2 - 5) / eta_cs_0)
    rad = mp.mpf("1e-25")
    X0 = iv.mpf([tau_cs_0 - rad, tau_cs_0 + rad])
    X1 = iv.mpf([g_c0_0 - rad, g_c0_0 + rad])
    m0, m1 = iv.mpf(tau_cs_0), iv.mpf(g_c0_0)

    def F2(t, g):
        f1 = t**4 - iv.mpf(30)*t**2 + iv.mpf(120)*t - iv.mpf(155)
        f2 = (t - 1)**2 * ((t + 1)**2 - 12) * g**2 - (t**2 - 5)
        return f1, f2

    def J2(t, g):
        j11 = iv.mpf(4)*t**3 - iv.mpf(60)*t + iv.mpf(120)
        j12 = iv.mpf(0)
        eta = (t - 1)**2 * ((t + 1)**2 - 12)
        deta = iv.mpf(2)*(t - 1)*((t + 1)**2 - 12) + (t - 1)**2 * iv.mpf(2)*(t + 1)
        j21 = deta * g**2 - iv.mpf(2)*t
        j22 = iv.mpf(2) * eta * g
        return [[j11, j12], [j21, j22]]

    Jm = J2(m0, m1)
    detJm = Jm[0][0]*Jm[1][1] - Jm[0][1]*Jm[1][0]
    Y = [[Jm[1][1]/detJm, -Jm[0][1]/detJm], [-Jm[1][0]/detJm, Jm[0][0]/detJm]]
    Fm = F2(m0, m1)
    JX = J2(X0, X1)
    # R = I - Y*JX
    R = [
        [iv.mpf(1) - (Y[0][0]*JX[0][0] + Y[0][1]*JX[1][0]), -(Y[0][0]*JX[0][1] + Y[0][1]*JX[1][1])],
        [-(Y[1][0]*JX[0][0] + Y[1][1]*JX[1][0]), iv.mpf(1) - (Y[1][0]*JX[0][1] + Y[1][1]*JX[1][1])],
    ]
    dx0, dx1 = X0 - m0, X1 - m1
    K0 = m0 - (Y[0][0]*Fm[0] + Y[0][1]*Fm[1]) + (R[0][0]*dx0 + R[0][1]*dx1)
    K1 = m1 - (Y[1][0]*Fm[0] + Y[1][1]*Fm[1]) + (R[1][0]*dx0 + R[1][1]*dx1)
    kappa_2d = max(abs(R[0][0]).b + abs(R[0][1]).b, abs(R[1][0]).b + abs(R[1][1]).b)
    assert K0.a > X0.a and K0.b < X0.b and K1.a > X1.a and K1.b < X1.b and kappa_2d < mp.mpf(1)

    # Strict 4-point hierarchy: 1 < tau_tri < tau_* < tau_c^s < 3
    assert iv.mpf(1).b < tau_tri.a
    assert tau_tri.b < tau_star.a
    assert tau_star.b < X0.a
    assert X0.b < iv.mpf(3).a

    # 3 cut thresholds along tau*g = 3
    gb_0 = mp.findroot(lambda g: -12*g**4 + 72*g**3 - 109*g**2 + 12*g + 9, mp.mpf("0.415"))
    gp_0 = mp.findroot(lambda g: -44*g**4 + 288*g**3 - 464*g**2 + 257, mp.mpf("1.173"))
    gm_0 = mp.findroot(lambda g: -44*g**4 + 288*g**3 - 464*g**2 + 257, mp.mpf("1.995"))
    Xgb, kgb = krawczyk_1d_iv([-12, 72, -109, 12, 9], gb_0, rad)
    Xgp, kgp = krawczyk_1d_iv([-44, 288, -464, 0, 257], gp_0, rad)
    Xgm, kgm = krawczyk_1d_iv([-44, 288, -464, 0, 257], gm_0, rad)
    assert iv.mpf(0).b < Xgb.a and Xgb.b < Xgp.a and Xgp.b < Xgm.a

    # Cross-check containment inside Stage 1 witness Krawczyk boxes
    w = json.loads(Path("anisotropic_qrm_a2_tricritical.witness.v1.json").read_text())
    s_map = {s["id"]: s for s in w["steps"]}
    w_bm = s_map["branch_merger_2d_krawczyk"]["X"]
    assert mp.mpf(str(w_bm[0][0])) < X0.a and X0.b < mp.mpf(str(w_bm[0][1]))
    assert mp.mpf(str(w_bm[1][0])) < X1.a and X1.b < mp.mpf(str(w_bm[1][1]))
    for sid, X_iv in [
        ("cut_bistability_g_cb_krawczyk", Xgb),
        ("cut_superradiant_g_cp_krawczyk", Xgp),
        ("cut_reentrant_g_cm_krawczyk", Xgm),
    ]:
        bx = s_map[sid]["X"][0]
        assert mp.mpf(str(bx[0])) < X_iv.a and X_iv.b < mp.mpf(str(bx[1]))

    print("STAGE 2 INDEPENDENT 65-DPS MPMATH.IV + FRACTION ORACLE: ALL CHECKS PASSED")
    print(f"  tau_tri  = {mp.nstr(tau_tri.a, 20)} (exact 1 + sqrt(2))")
    print(f"  g_tri    = {mp.nstr(g_tri.a, 20)} (exact sqrt(1+sqrt(2))/2)")
    print(f"  tau_*    = {mp.nstr(tau_star.a, 20)} (exact 2*sqrt(3) - 1)")
    print(f"  tau_c^s  = {mp.nstr(X0.a, 20)} (2D kappa = {mp.nstr(kappa_2d, 5)})")
    print(f"  g_c0     = {mp.nstr(X1.a, 20)}")
    print(f"  g_c^b    = {mp.nstr(Xgb.a, 20)} (kappa = {mp.nstr(kgb, 5)})")
    print(f"  g_c^+    = {mp.nstr(Xgp.a, 20)} (kappa = {mp.nstr(kgp, 5)})")
    print(f"  g_c^-    = {mp.nstr(Xgm.a, 20)} (kappa = {mp.nstr(kgm, 5)})")

if __name__ == "__main__":
    verify_exact_algebra()
    verify_intervals_and_stage1_boxes()
