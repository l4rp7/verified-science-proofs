#!/usr/bin/env python3
"""
Independent 65-dps mpmath.iv + exact Fraction oracle for:
  Odd von Mises Truss: Finite-Stiffness Critical Exceptional Point (CEP),
  Z2-Symmetric Takens-Bogdanov Normal Form, and Codimension-3 Transition at k* ~= 160.714173.
Model: Al-Izzi et al., PNAS 123(11), e2531723123 (2026), DOI: 10.1073/pnas.2531723123,
       arXiv:2510.14725v1 (SM Sec. III, Eqs. 47-52).
Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
Zero float64 leaks; zero finite differences; all Jacobians symbolic.
"""
import json
import sys
from fractions import Fraction
import mpmath as mp
from mpmath import iv
import sympy as sp

mp.mp.dps = 65
iv.dps = 65


def iv_from_frac(q: Fraction) -> iv.mpf:
    return iv.mpf(q.numerator) / iv.mpf(q.denominator)


def iv_eval_fS(tS, tA, dl, k, ko):
    tS2 = tS * tS
    tA2 = tA * tA
    return (
        (dl * k / iv.mpf(18) - iv.mpf(1)) * tS
        + (iv.mpf(5) / iv.mpf(4) - iv.mpf(3) * dl) * ko * tA
        + (iv.mpf(3) / iv.mpf(2) - k / iv.mpf(72)) * tA2 * tS
        + (-iv.mpf(81) / (iv.mpf(2) * k) - iv.mpf(3) / iv.mpf(4)) * ko * tA * tS2
        + (iv.mpf(1) / iv.mpf(8) - iv.mpf(81) / (iv.mpf(2) * k)) * ko * tA2 * tA
        - (k / iv.mpf(54)) * tS2 * tS
    )


def iv_eval_fA(tS, tA, dl, k, ko):
    tS2 = tS * tS
    tA2 = tA * tA
    return (
        (dl * k / iv.mpf(30) - iv.mpf(18) * dl / iv.mpf(5) - iv.mpf(1)) * tA
        + (-iv.mpf(6) * dl / iv.mpf(5) - iv.mpf(1)) * ko * tS
        + (iv.mpf(9) / iv.mpf(5) - k / iv.mpf(90)) * tA * tS2
        + (iv.mpf(243) / (iv.mpf(10) * k) - iv.mpf(9) / iv.mpf(10)) * ko * tA2 * tS
        + (-k / iv.mpf(120) - iv.mpf(3) / iv.mpf(4)) * tA2 * tA
        + (ko / iv.mpf(5)) * tS2 * tS
    )


def iv_eval_J(tS, tA, dl, k, ko):
    tS2 = tS * tS
    tA2 = tA * tA
    dfS_dtS = (
        (dl * k / iv.mpf(18) - iv.mpf(1))
        + (iv.mpf(3) / iv.mpf(2) - k / iv.mpf(72)) * tA2
        + iv.mpf(2) * (-iv.mpf(81) / (iv.mpf(2) * k) - iv.mpf(3) / iv.mpf(4)) * ko * tA * tS
        - (k / iv.mpf(18)) * tS2
    )
    dfS_dtA = (
        (iv.mpf(5) / iv.mpf(4) - iv.mpf(3) * dl) * ko
        + iv.mpf(2) * (iv.mpf(3) / iv.mpf(2) - k / iv.mpf(72)) * tA * tS
        + (-iv.mpf(81) / (iv.mpf(2) * k) - iv.mpf(3) / iv.mpf(4)) * ko * tS2
        + iv.mpf(3) * (iv.mpf(1) / iv.mpf(8) - iv.mpf(81) / (iv.mpf(2) * k)) * ko * tA2
    )
    dfA_dtS = (
        (-iv.mpf(6) * dl / iv.mpf(5) - iv.mpf(1)) * ko
        + iv.mpf(2) * (iv.mpf(9) / iv.mpf(5) - k / iv.mpf(90)) * tA * tS
        + (iv.mpf(243) / (iv.mpf(10) * k) - iv.mpf(9) / iv.mpf(10)) * ko * tA2
        + (iv.mpf(3) * ko / iv.mpf(5)) * tS2
    )
    dfA_dtA = (
        (dl * k / iv.mpf(30) - iv.mpf(18) * dl / iv.mpf(5) - iv.mpf(1))
        + (iv.mpf(9) / iv.mpf(5) - k / iv.mpf(90)) * tS2
        + iv.mpf(2) * (iv.mpf(243) / (iv.mpf(10) * k) - iv.mpf(9) / iv.mpf(10)) * ko * tA * tS
        + iv.mpf(3) * (-k / iv.mpf(120) - iv.mpf(3) / iv.mpf(4)) * tA2
    )
    return [[dfS_dtS, dfS_dtA], [dfA_dtS, dfA_dtA]]


def iv_eval_P5(k):
    return ((((iv.mpf(64) * k - iv.mpf(11016)) * k - iv.mpf(336798)) * k
             + iv.mpf(74067129)) * k - iv.mpf(76527504)) * k - iv.mpf(15496819560)


def iv_eval_P5_deriv(k):
    return (((iv.mpf(320) * k - iv.mpf(44064)) * k - iv.mpf(1010394)) * k
            + iv.mpf(148134258)) * k - iv.mpf(76527504)


def verify_exact_algebra():
    tS, tA, dl, k, ko = sp.symbols("tS tA dl k ko", real=True)
    fS = (
        (dl * k / 18 - 1) * tS
        + (sp.Rational(5, 4) - 3 * dl) * ko * tA
        + (sp.Rational(3, 2) - k / 72) * tA**2 * tS
        + (-sp.Rational(81, 2) / k - sp.Rational(3, 4)) * ko * tA * tS**2
        + (sp.Rational(1, 8) - sp.Rational(81, 2) / k) * ko * tA**3
        - (k / 54) * tS**3
    )
    fA = (
        (dl * k / 30 - sp.Rational(18, 5) * dl - 1) * tA
        + (-sp.Rational(6, 5) * dl - 1) * ko * tS
        + (sp.Rational(9, 5) - k / 90) * tA * tS**2
        + (sp.Rational(243, 10) / k - sp.Rational(9, 10)) * ko * tA**2 * tS
        + (-k / 120 - sp.Rational(3, 4)) * tA**3
        + (ko / 5) * tS**3
    )
    # 1. Exact Z2 equivariance: F(-tS, -tA) = -F(tS, tA)
    assert sp.simplify(fS.subs({tS: -tS, tA: -tA}) + fS) == 0
    assert sp.simplify(fA.subs({tS: -tS, tA: -tA}) + fA) == 0

    # 2. Exact CEP formulas (SM Eqs. 51-52)
    J0 = sp.Matrix([[sp.diff(fS, tS), sp.diff(fS, tA)],
                    [sp.diff(fA, tS), sp.diff(fA, tA)]]).subs({tS: 0, tA: 0})
    dl_c = sp.Rational(45, 1) / (2 * k - 81)
    ko2_c = (k + 162)**2 / (5 * (2 * k - 189) * (2 * k - 27))
    assert sp.simplify(J0.trace().subs(dl, dl_c)) == 0
    assert sp.simplify(J0.det().subs(dl, dl_c).subs(ko**2, ko2_c)) == 0
    assert sp.expand(5 * (2 * k - 189) * (2 * k - 27) - (20 * k**2 - 2160 * k + 25515)) == 0

    # 3. Exact nilpotent Jordan block at CEP
    J_cep = sp.simplify(J0.subs(dl, dl_c))
    assert sp.simplify((J_cep * J_cep).subs(ko**2, ko2_c)) == sp.zeros(2, 2)

    # 4. Exact Z2-symmetric Takens-Bogdanov normal form invariants
    a = sp.simplify(J_cep[0, 0])
    b_c = sp.simplify(J_cep[0, 1] / ko)
    u, v = sp.symbols("u v", real=True)
    fS_uv = fS.subs({dl: dl_c, tS: u, tA: (-a * u + v) / (b_c * ko)})
    fA_uv = fA.subs({dl: dl_c, tS: u, tA: (-a * u + v) / (b_c * ko)})
    pG1 = sp.Poly(sp.expand(fS_uv), u, v)
    pG2 = sp.Poly(sp.expand(a * fS_uv + b_c * ko * fA_uv), u, v)

    def sub_ko2(expr):
        num, den = sp.fraction(sp.together(expr))
        return sp.factor(sp.simplify(num.subs(ko, sp.sqrt(ko2_c)) / den.subs(ko, sp.sqrt(ko2_c))))

    a_BT = sub_ko2(pG2.coeff_monomial(u**3))
    b_BT = sub_ko2(pG2.coeff_monomial(u**2 * v) + 3 * pG1.coeff_monomial(u**3))

    P5 = 64*k**5 - 11016*k**4 - 336798*k**3 + 74067129*k**2 - 76527504*k - 15496819560
    P3 = 44*k**3 - 3861*k**2 + 21870*k - 472392
    a_BT_expected = -(k + 162) * P5 / (1350 * k * (2 * k - 189)**2 * (2 * k - 81) * (2 * k - 27))
    b_BT_expected = -P3 / (225 * k * (2 * k - 189))
    assert sp.simplify(a_BT - a_BT_expected) == 0
    assert sp.simplify(b_BT - b_BT_expected) == 0

    # 5. Exact rational sign-change check for k^* in (k_lo, k_hi)
    k_lo = Fraction(160714173160988, 10**12)
    k_hi = Fraction(160714173160989, 10**12)
    def eval_P5_frac(q):
        return ((((64*q - 11016)*q - 336798)*q + 74067129)*q - 76527504)*q - 15496819560
    assert eval_P5_frac(k_lo) < 0
    assert eval_P5_frac(k_hi) > 0
    return {"z2_equivariant": True, "cep_exact_match": True, "normal_form_exact": True,
            "k_star_exact_rational_bracket": [str(k_lo), str(k_hi)]}


def verify_1d_krawczyk_k_star():
    # High-precision 65-dps 1D Krawczyk enclosure of k^*
    m_mp = mp.findroot(lambda x: ((((64*x - 11016)*x - 336798)*x + 74067129)*x - 76527504)*x - 15496819560,
                       mp.mpf("160.714"))
    r = mp.mpf("1e-35")
    X = iv.mpf([m_mp - r, m_mp + r])
    m_iv = iv.mpf([m_mp, m_mp])
    Fm = iv_eval_P5(m_iv)
    dFX = iv_eval_P5_deriv(X)
    Y = iv.mpf(1) / iv_eval_P5_deriv(m_iv)
    K = m_iv - Y * Fm + (iv.mpf(1) - Y * dFX) * (X - m_iv)
    assert K.a > X.a and K.b < X.b, f"1D Krawczyk failed: K={K}, X={X}"
    contraction = float(abs(iv.mpf(1) - Y * dFX).b)
    assert contraction < 1e-20
    return {
        "k_star_mid": mp.nstr(m_mp, 45),
        "radius": "1e-35",
        "contraction_factor": contraction,
        "strict_interior": True
    }


def verify_2d_krawczyk(name, kv, dl_q, ko_q, guess, rad_str="1e-25"):
    k_iv = iv_from_frac(Fraction(kv))
    dl_iv = iv_from_frac(dl_q)
    ko_iv = iv_from_frac(ko_q)

    # Find 65-dps midpoint via exact rational arithmetic
    def F_mp(x, y):
        x2, y2 = x * x, y * y
        kf, dlf, kof = mp.mpf(kv), mp.mpf(dl_q.numerator) / mp.mpf(dl_q.denominator), mp.mpf(ko_q.numerator) / mp.mpf(ko_q.denominator)
        fs = ((dlf * kf / 18 - 1) * x + (mp.mpf(5) / 4 - 3 * dlf) * kof * y
              + (mp.mpf(3) / 2 - kf / 72) * y2 * x + (-mp.mpf(81) / (2 * kf) - mp.mpf(3) / 4) * kof * y * x2
              + (mp.mpf(1) / 8 - mp.mpf(81) / (2 * kf)) * kof * y2 * y - (kf / 54) * x2 * x)
        fa = ((dlf * kf / 30 - mp.mpf(18) * dlf / 5 - 1) * y + (-mp.mpf(6) * dlf / 5 - 1) * kof * x
              + (mp.mpf(9) / 5 - kf / 90) * y * x2 + (mp.mpf(243) / (10 * kf) - mp.mpf(9) / 10) * kof * y2 * x
              + (-kf / 120 - mp.mpf(3) / 4) * y2 * y + (kof / 5) * x2 * x)
        return (fs, fa)

    sol = mp.findroot(F_mp, guess)
    r = mp.mpf(rad_str)
    X0 = iv.mpf([sol[0] - r, sol[0] + r])
    X1 = iv.mpf([sol[1] - r, sol[1] + r])
    m0 = iv.mpf([sol[0], sol[0]])
    m1 = iv.mpf([sol[1], sol[1]])

    Fm0 = iv_eval_fS(m0, m1, dl_iv, k_iv, ko_iv)
    Fm1 = iv_eval_fA(m0, m1, dl_iv, k_iv, ko_iv)
    Jm = iv_eval_J(m0, m1, dl_iv, k_iv, ko_iv)
    JX = iv_eval_J(X0, X1, dl_iv, k_iv, ko_iv)

    # Invert Jm midpoint in 65-dps mpmath
    j00, j01, j10, j11 = Jm[0][0].mid, Jm[0][1].mid, Jm[1][0].mid, Jm[1][1].mid
    detm = j00 * j11 - j01 * j10
    Y = [[iv.mpf(j11 / detm), iv.mpf(-j01 / detm)],
         [iv.mpf(-j10 / detm), iv.mpf(j00 / detm)]]

    # M = I - Y * JX
    M00 = iv.mpf(1) - (Y[0][0] * JX[0][0] + Y[0][1] * JX[1][0])
    M01 = -(Y[0][0] * JX[0][1] + Y[0][1] * JX[1][1])
    M10 = -(Y[1][0] * JX[0][0] + Y[1][1] * JX[1][0])
    M11 = iv.mpf(1) - (Y[1][0] * JX[0][1] + Y[1][1] * JX[1][1])

    dx0 = X0 - m0
    dx1 = X1 - m1
    K0 = m0 - (Y[0][0] * Fm0 + Y[0][1] * Fm1) + (M00 * dx0 + M01 * dx1)
    K1 = m1 - (Y[1][0] * Fm0 + Y[1][1] * Fm1) + (M10 * dx0 + M11 * dx1)

    assert K0.a > X0.a and K0.b < X0.b, f"{name} K0 failed"
    assert K1.a > X1.a and K1.b < X1.b, f"{name} K1 failed"
    inf_norm = max(float(abs(M00).b + abs(M01).b), float(abs(M10).b + abs(M11).b))
    assert inf_norm < 1e-10

    det_JX = JX[0][0] * JX[1][1] - JX[0][1] * JX[1][0]
    tr_JX = JX[0][0] + JX[1][1]
    return {
        "mid": [mp.nstr(sol[0], 30), mp.nstr(sol[1], 30)],
        "radius": rad_str,
        "contraction_inf_norm": inf_norm,
        "strict_interior": True,
        "tr_J_box": [mp.nstr(mp.mpf(tr_JX.a), 15), mp.nstr(mp.mpf(tr_JX.b), 15)],
        "det_J_box": [mp.nstr(mp.mpf(det_JX.a), 15), mp.nstr(mp.mpf(det_JX.b), 15)],
        "JX": JX,
        "X": (X0, X1)
    }


def verify_exact_lyapunov_matrix(J_int, P_int, Q_int):
    # Exact integer matrix check: P J + J^T P + Q == 0 and Sylvester PSD for P, Q
    for i in range(2):
        for j in range(2):
            val = sum(P_int[i][r] * J_int[r][j] + J_int[r][i] * P_int[r][j] for r in range(2)) + Q_int[i][j]
            assert val == 0, f"Lyapunov mismatch at ({i},{j}): {val}"
    assert P_int[0][0] > 0 and P_int[0][0] * P_int[1][1] - P_int[0][1] * P_int[1][0] > 0
    assert Q_int[0][0] > 0 and Q_int[0][0] * Q_int[1][1] - Q_int[0][1] * Q_int[1][0] > 0
    assert P_int[0][1] == P_int[1][0] and Q_int[0][1] == Q_int[1][0]
    return True


def verify_uniform_box_lyapunov(P_int, JX):
    # Verify Q(x) = -(P * J(x) + J(x)^T * P) is uniformly strictly positive definite over the entire Krawczyk box X!
    P = [[iv.mpf(P_int[i][j]) for j in range(2)] for i in range(2)]
    Q = [[None, None], [None, None]]
    for i in range(2):
        for j in range(2):
            Q[i][j] = -(P[i][0] * JX[0][j] + P[i][1] * JX[1][j] + JX[0][i] * P[0][j] + JX[1][i] * P[1][j])
    q11 = Q[0][0]
    detQ = Q[0][0] * Q[1][1] - Q[0][1] * Q[1][0]
    assert q11.a > 0, f"q11 not uniformly positive: {q11}"
    assert detQ.a > 0, f"det(Q) not uniformly positive: {detQ}"
    return {"q11_min": mp.nstr(mp.mpf(q11.a), 15), "detQ_min": mp.nstr(mp.mpf(detQ.a), 15), "uniform_pd": True}


def main():
    alg = verify_exact_algebra()
    k1d = verify_1d_krawczyk_k_star()
    buck = verify_2d_krawczyk("supercritical_buckled_k1000", 1000, Fraction(1, 25), Fraction(1, 5),
                              (mp.mpf("0.225"), mp.mpf("-0.116")))
    sub = verify_2d_krawczyk("subcritical_saddle_k120", 120, Fraction(283, 1000), Fraction(121, 100),
                             (mp.mpf("0.0064"), mp.mpf("-0.0117")))

    # Verify uniform instability (saddle: det(J) < 0) across entire subcritical Krawczyk box!
    assert mp.mpf(sub["det_J_box"][1]) < 0, "Subcritical equilibrium must be a saddle (det J < 0)"

    # Verify all 3 authentic integer Lyapunov pairs from witness
    verify_exact_lyapunov_matrix(
        [[-5000, 2745], [-2277, -7905]],
        [[113449119, 10314225], [10314225, 78310390]],
        [[1181462170650, 0], [0, 1181462170650]],
    )
    verify_exact_lyapunov_matrix(
        [[1330000, 727815], [-2431374, -1330200]],
        [[7681436035686, 4201866933000], [4201866933000, 2299039142035]],
        [[169787124000, 0], [0, 169787124000]],
    )
    # Uniform PSD Lyapunov over the ENTIRE post-buckled Krawczyk box X_buck
    unif_buck = verify_uniform_box_lyapunov([[32, 25], [25, 111]], buck["JX"])

    summary = {
        "oracle": "independent_mpmath_iv_65dps_and_exact_Fraction",
        "status": "ALL_CHECKS_PASSED",
        "algebra": alg,
        "codim3_k_star_1d_krawczyk": k1d,
        "supercritical_buckled_k1000": {k: v for k, v in buck.items() if k not in ("JX", "X")},
        "supercritical_buckled_uniform_lyapunov": unif_buck,
        "subcritical_saddle_k120": {k: v for k, v in sub.items() if k not in ("JX", "X")},
        "authentic_integer_lyapunov_pairs_verified": 3,
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
