#!/usr/bin/env python3
"""
Independent 65-dps Interval-Arithmetic (mpmath.iv) + Exact Rational (Fraction) Oracle
for 6D Gauss-Bonnet-AdS Black Hole Thermodynamic Multicritical Point Annihilation.

Primary Source:
  B. Hazarika & P. J. Phukon,
  "Brouwer Degree of Thermodynamic Multicritical Points in Black Holes",
  arXiv:2607.11394v1 (2026), DOI 10.48550/arXiv.2607.11394, Sec. 5 (Eqs. 43-57).

Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
"""

import json
import math
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 65
iv = mp.iv
iv.dps = 65


class IDual:
    """First-order forward-mode automatic differentiation over mpmath.iv intervals."""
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


def eval_n1_n2_idual(u, p, q2, alpha):
    """Evaluate (N1, N2) and their exact interval Jacobian via IDual."""
    u2 = u * u
    u3 = u2 * u
    u4 = u2 * u2
    u5 = u4 * u
    a2 = alpha * alpha
    a3 = a2 * alpha

    n1 = (
        u * (iv.mpf(21) * q2)
        + (iv.mpf(180) * q2 * alpha)
        - u2 * (iv.mpf(432) * a2)
        + (p * u4) * (iv.mpf(2880) * alpha)
        + u3 * (iv.mpf(108) * alpha)
        + (p * u5) * iv.mpf(80)
        - u4 * iv.mpf(18)
    )
    inner = (
        u * (iv.mpf(234) * q2 * alpha)
        + (iv.mpf(1080) * q2 * a2)
        + u2 * (iv.mpf(14) * q2 - iv.mpf(864) * a3)
        - (p * u4) * (iv.mpf(5760) * a2)
        - u3 * (iv.mpf(216) * a2)
        + (p * u5) * (iv.mpf(160) * alpha)
        + u4 * (iv.mpf(72) * alpha)
        - u5 * iv.mpf(3)
    )
    n2 = inner * iv.mpf(-3)
    return n1, n2


def eval_p7_idual(x):
    coeffs = [49, 1792, -4848, -1039104, -43068672, -627720192, 8226385920, -10749542400]
    acc = IDual(iv.mpf(coeffs[0]), [iv.mpf(0)])
    for c in coeffs[1:]:
        acc = acc * x + iv.mpf(c)
    return acc


def verify_krawczyk_2d(name, alpha_str, q_str, X_box, m_vec, Y_mat):
    alpha = iv.mpf(alpha_str)
    q = iv.mpf(q_str)
    q2 = q * q
    S1 = iv.mpf("1e8")
    S2 = iv.mpf("1e9")

    # Point evaluation at m
    mu = IDual(iv.mpf(str(m_vec[0])), [iv.mpf(1), iv.mpf(0)])
    mp_ = IDual(iv.mpf(str(m_vec[1])), [iv.mpf(0), iv.mpf(1)])
    f1m, f2m = eval_n1_n2_idual(mu, mp_, q2, alpha)
    fm = [S1 * f1m.val, S2 * f2m.val]

    # Box Jacobian over X
    Xu = IDual(iv.mpf([str(X_box[0][0]), str(X_box[0][1])]), [iv.mpf(1), iv.mpf(0)])
    Xp = IDual(iv.mpf([str(X_box[1][0]), str(X_box[1][1])]), [iv.mpf(0), iv.mpf(1)])
    f1x, f2x = eval_n1_n2_idual(Xu, Xp, q2, alpha)
    J = [
        [S1 * f1x.der[0], S1 * f1x.der[1]],
        [S2 * f2x.der[0], S2 * f2x.der[1]],
    ]

    Y = [[iv.mpf(str(Y_mat[i][j])) for j in range(2)] for i in range(2)]
    m = [iv.mpf(str(m_vec[0])), iv.mpf(str(m_vec[1]))]
    X = [iv.mpf([str(X_box[0][0]), str(X_box[0][1])]), iv.mpf([str(X_box[1][0]), str(X_box[1][1])])]

    # Compute M = I - Y * J
    M = [[iv.mpf(0), iv.mpf(0)], [iv.mpf(0), iv.mpf(0)]]
    for i in range(2):
        for j in range(2):
            s = Y[i][0] * J[0][j] + Y[i][1] * J[1][j]
            M[i][j] = (iv.mpf(1) if i == j else iv.mpf(0)) - s

    # K = m - Y*f(m) + M*(X - m)
    K = []
    for i in range(2):
        ym = Y[i][0] * fm[0] + Y[i][1] * fm[1]
        mx = M[i][0] * (X[0] - m[0]) + M[i][1] * (X[1] - m[1])
        K.append(m[i] - ym + mx)

    # Strict interior containment K_i in int(X_i) and contraction norm ||M||_inf < 1
    for i in range(2):
        assert K[i].a > X[i].a and K[i].b < X[i].b, f"{name}: K[{i}] not strictly inside X[{i}]"
    norm_inf = max(
        max(abs(M[i][0].a), abs(M[i][0].b)) + max(abs(M[i][1].a), abs(M[i][1].b))
        for i in range(2)
    )
    assert norm_inf < 1, f"{name}: ||I - Y J||_inf = {norm_inf} >= 1"
    return float(norm_inf), [
        [float(X[0].a), float(X[0].b)],
        [float(X[1].a), float(X[1].b)],
    ]


def verify_krawczyk_1d_p7(X_box, m_val, y_val):
    S = iv.mpf("1e-9")
    m = iv.mpf(str(m_val))
    X = iv.mpf([str(X_box[0]), str(X_box[1])])
    Y = iv.mpf(str(y_val))

    fm = S * eval_p7_idual(IDual(m, [iv.mpf(1)])).val
    dfx = S * eval_p7_idual(IDual(X, [iv.mpf(1)])).der[0]
    M = iv.mpf(1) - Y * dfx
    K = m - Y * fm + M * (X - m)
    assert K.a > X.a and K.b < X.b, "P7 Krawczyk failed containment"
    norm_inf = max(abs(M.a), abs(M.b))
    assert norm_inf < 1, f"P7 ||M|| = {norm_inf} >= 1"
    return float(norm_inf), X


def physical_jacobian_on_box(u_box, alpha_iv):
    """Evaluate exact critical-locus physical Jacobian J_(r_+, P) on x = u / alpha."""
    x = u_box / alpha_iv
    pi_iv = iv.pi
    sqx = iv.sqrt(x)
    a32 = alpha_iv * iv.sqrt(alpha_iv)
    j11 = iv.mpf(0)
    j12 = pi_iv * iv.mpf(10) * x * (x + 36) * (7 * x + 180) / (iv.mpf(9) * alpha_iv * (x + 12) ** 3 * (3 * x + 8))
    j21 = iv.mpf(3) * (x - 12) * (7 * x - 40) / (alpha_iv ** 3 * x ** 2 * (x + 12) ** 2 * (3 * x + 8))
    j22 = -pi_iv * iv.mpf(10) * sqx * (7 * x + 180) * (x ** 2 + 48 * x - 144) / (iv.mpf(3) * a32 * (x + 12) ** 4 * (3 * x + 8))
    return j11, j12, j21, j22


def main():
    wit = json.load(open("bh_gb6d_multicritical_annihilation.witness.v1.json"))
    steps_by_id = {s["id"]: s for s in wit["steps"]}

    print("=== STAGE 2: INDEPENDENT 65-DPS MPMATH.IV + EXACT FRACTION ORACLE ===")

    # 1. Exact rational verification of universal annihilation law at x_c = 40/7
    x_c = Fraction(40, 7)
    phat_c_scaled = Fraction(27) * (7 * x_c**2 - 32 * x_c + 80) / (160 * x_c**2 * (7 * x_c + 180))
    Q_c_scaled = Fraction(3) * x_c**2 * (x_c - 12)**2 / (2 * (7 * x_c + 180))
    assert phat_c_scaled == Fraction(189, 64000)
    assert Q_c_scaled == Fraction(21120, 2401)

    # Verify N1 = N2 = 0 at (u_c, phat_c, Q_c) for alpha = 1
    n1_c = (180 * Q_c_scaled + 21 * Q_c_scaled * x_c - 432 * x_c**2
            + 2880 * phat_c_scaled * x_c**4 + 108 * x_c**3
            + 80 * phat_c_scaled * x_c**5 - 18 * x_c**4)
    n2_c = -3 * (1080 * Q_c_scaled + 234 * Q_c_scaled * x_c + 14 * Q_c_scaled * x_c**2
                 - 864 * x_c**2 - 5760 * phat_c_scaled * x_c**4 - 216 * x_c**3
                 + 160 * phat_c_scaled * x_c**5 + 72 * x_c**4 - 3 * x_c**5)
    assert n1_c == 0 and n2_c == 0

    # Verify Eq. (53) match at alpha = 0.00815 vs Table 1 alpha = 0.00805
    a815 = mp.mpf("0.00815")
    r_c_815 = 2 * mp.sqrt(mp.mpf(10) / 7 * a815)
    P_c_815 = mp.mpf(189) / (64000 * mp.pi * a815)
    q_c_815 = 8 * mp.sqrt(330) / 49 * a815**mp.mpf("1.5")
    assert abs(r_c_815 - mp.mpf("0.215804")) < mp.mpf("1e-6")
    assert abs(P_c_815 - mp.mpf("0.115339")) < mp.mpf("1e-6")
    assert abs(q_c_815 - mp.mpf("0.00218216")) < mp.mpf("1e-8")
    print(f"[PASS] Exact 3->1 annihilation law at x_c=40/7: r_c(0.00815)={mp.nstr(r_c_815, 12)}, P_c={mp.nstr(P_c_815, 12)}, q_c={mp.nstr(q_c_815, 12)}")

    # 2. Krawczyk 2D verification for CP1, CP2, CP3 (pre-collision) and CP3 (post-collision)
    boxes = {}
    for sid, q_str in [
        ("krawczyk_cp1_pre_2d", "0.00205"),
        ("krawczyk_cp2_pre_2d", "0.00205"),
        ("krawczyk_cp3_pre_2d", "0.00205"),
        ("krawczyk_cp3_post_2d", "0.0023"),
    ]:
        s = steps_by_id[sid]
        norm, box = verify_krawczyk_2d(sid, "0.00815", q_str, s["X"], s["m"], s["Y"])
        boxes[sid] = box
        print(f"[PASS] {sid}: ||I - YJ||_inf = {norm:.3e} < 1, u in [{box[0][0]:.12f}, {box[0][1]:.12f}]")

    # Verify strict pairwise disjointness of CP1 < CP2 < CP3
    assert boxes["krawczyk_cp1_pre_2d"][0][1] < boxes["krawczyk_cp2_pre_2d"][0][0]
    assert boxes["krawczyk_cp2_pre_2d"][0][1] < boxes["krawczyk_cp3_pre_2d"][0][0]
    print("[PASS] Strict pairwise disjointness: u(CP1) < u(CP2) < u(CP3)")

    # 3. Uniform interval classification of CP1, CP2, CP3 at alpha = 0.00815
    a815_iv = iv.mpf("0.00815")
    for sid, expected_w in [
        ("krawczyk_cp1_pre_2d", -1),
        ("krawczyk_cp2_pre_2d", +1),
        ("krawczyk_cp3_pre_2d", -1),
        ("krawczyk_cp3_post_2d", -1),
    ]:
        u_iv = iv.mpf([str(boxes[sid][0][0]), str(boxes[sid][0][1])])
        j11, j12, j21, j22 = physical_jacobian_on_box(u_iv, a815_iv)
        det_iv = j11 * j22 - j12 * j21
        tr_iv = j11 + j22
        disc_iv = tr_iv * tr_iv - 4 * det_iv
        if expected_w == -1:
            assert det_iv.b < 0, f"{sid}: det not strictly negative"
            print(f"[PASS] {sid}: uniform saddle det J in [{float(det_iv.a):.2f}, {float(det_iv.b):.2f}] < 0 (w = -1)")
        else:
            assert det_iv.a > 0 and tr_iv.b < 0 and disc_iv.a > 0, f"{sid}: not uniform stable node"
            # Also verify uniform Lyapunov PD on the full CP2 box with P2 = [[14, 1], [1, 3]]
            P2 = [[iv.mpf(14), iv.mpf(1)], [iv.mpf(1), iv.mpf(3)]]
            Q11 = -2 * P2[0][1] * j21
            Q12 = -(P2[0][0] * j12 + P2[0][1] * j22 + P2[1][1] * j21)
            Q22 = -2 * (P2[0][1] * j12 + P2[1][1] * j22)
            detQ = Q11 * Q22 - Q12 * Q12
            assert Q11.a > 0 and detQ.a > 0, "CP2 uniform box Lyapunov failed"
            print(f"[PASS] {sid}: uniform stable node (w=+1), Tr<0, det>0, disc>0, uniform box Lyapunov det(Q) >= {float(detQ.a):.2f} > 0")

    # 4. 1D Krawczyk for x_sp and sharp alpha_spiral enclosure
    sp = steps_by_id["krawczyk_spiral_threshold_1d"]
    norm_sp, x_sp_iv = verify_krawczyk_1d_p7(sp["X"][0], sp["m"][0], sp["Y"][0][0])
    pi_alpha_sp_iv = (-iv.mpf(6) * (x_sp_iv - 12) * (x_sp_iv + 12)**3 * (x_sp_iv + 36) * (7 * x_sp_iv - 40)) / (
        iv.mpf(5) * x_sp_iv**2 * (7 * x_sp_iv + 180) * (x_sp_iv**2 + 48 * x_sp_iv - 144)**2
    )
    alpha_sp_iv = pi_alpha_sp_iv / iv.pi
    assert alpha_sp_iv.b < iv.mpf("0.00805"), "alpha_spiral must be strictly below Table 1 alpha=0.00805"
    assert alpha_sp_iv.a > iv.mpf("0.0068359375"), "alpha_spiral must be strictly above 7/1024"
    print(f"[PASS] x_sp Krawczyk ||M||={norm_sp:.3e}, alpha_spiral in [{mp.nstr(alpha_sp_iv.a, 15)}, {mp.nstr(alpha_sp_iv.b, 15)}]")

    # 5. Exact rational verification of both Lyapunov (P, D*Q) pairs in the witness
    for label, a_frac, x_frac, r_frac, p_id, q_id, expect_spiral in [
        ("spiral_7_1024", Fraction(7, 1024), Fraction(7), Fraction(7, 32), "lyapunov_P_cp2_spiral_exact", "lyapunov_Q_cp2_spiral_exact", True),
        ("node_7_841", Fraction(7, 841), Fraction(7), Fraction(7, 29), "lyapunov_P_cp2_node_exact", "lyapunov_Q_cp2_node_exact", False),
    ]:
        assert r_frac**2 == a_frac * x_frac
        J12 = Fraction(10) * x_frac * (x_frac + 36) * (7 * x_frac + 180) / (9 * a_frac * (x_frac + 12)**3 * (3 * x_frac + 8))
        J21 = Fraction(3) * (x_frac - 12) * (7 * x_frac - 40) / (a_frac**3 * x_frac**2 * (x_frac + 12)**2 * (3 * x_frac + 8))
        J22 = -Fraction(10) * r_frac * (7 * x_frac + 180) * (x_frac**2 + 48 * x_frac - 144) / (3 * a_frac**2 * (x_frac + 12)**4 * (3 * x_frac + 8))
        P_mat = [[Fraction(int(v)) for v in row] for row in steps_by_id[p_id]["M"]]
        Q_mat = [[Fraction(int(v)) for v in row] for row in steps_by_id[q_id]["M"]]

        # Compute exact Q = -(P J + J^T P)
        Q11 = -2 * P_mat[0][1] * J21
        Q12 = -(P_mat[0][0] * J12 + P_mat[0][1] * J22 + P_mat[1][1] * J21)
        Q22 = -2 * (P_mat[0][1] * J12 + P_mat[1][1] * J22)
        D = math.lcm(Q11.denominator, Q12.denominator, Q22.denominator)
        assert Q_mat == [[Q11 * D, Q12 * D], [Q12 * D, Q22 * D]], f"{label}: exact D*Q mismatch"
        assert P_mat[0][0] > 0 and P_mat[0][0] * P_mat[1][1] - P_mat[0][1]**2 > 0
        assert Q_mat[0][0] > 0 and Q_mat[0][0] * Q_mat[1][1] - Q_mat[0][1]**2 > 0

        # Verify physical (r_+, P) discriminant sign
        j11_p, j12_p, j21_p, j22_p = physical_jacobian_on_box(iv.mpf(str(float(a_frac * x_frac))), iv.mpf(a_frac.numerator) / iv.mpf(a_frac.denominator))
        disc_p = j22_p * j22_p + 4 * j12_p * j21_p
        if expect_spiral:
            assert disc_p.b < 0, f"{label}: expected spiral disc < 0"
            print(f"[PASS] {label}: exact integer Lyapunov (P, D*Q) verified (D={D}), physical disc in [{float(disc_p.a):.2f}, {float(disc_p.b):.2f}] < 0 (STABLE SPIRAL)")
        else:
            assert disc_p.a > 0, f"{label}: expected node disc > 0"
            print(f"[PASS] {label}: exact integer Lyapunov (P, D*Q) verified (D={D}), physical disc in [{float(disc_p.a):.2f}, {float(disc_p.b):.2f}] > 0 (STABLE NODE)")

    print("ALL STAGE-2 65-DPS MPMATH.IV & EXACT RATIONAL CHECKS PASSED.")


if __name__ == "__main__":
    main()
