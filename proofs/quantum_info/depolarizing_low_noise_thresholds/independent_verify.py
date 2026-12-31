#!/usr/bin/env python3
"""
Independent Stage 2 Interval-Arithmetic Oracle (65-digit mpmath.iv, ZERO float64, ZERO finite differences)
Target: Hassan Khodaiemehr & Chen Feng (15 Dec 2026),
        "On the Low-Noise Quantum Capacity of the Depolarizing Channel", arXiv:2612.27233v1
Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
"""
import hashlib
import json
import sys
import mpmath as mp

mp.mp.dps = 65
mp.iv.dps = 65
iv = mp.iv


def iv_box(center_mp, rad_str):
    r = mp.mpf(rad_str)
    return iv.mpf([center_mp - r, center_mp + r])


def iv_krawczyk(f_iv, J_iv, m_mp, rads_str):
    """Independent 65-digit interval Krawczyk operator K(X) = m - Y f(m) + (I - Y J(X))(X - m)."""
    n = len(m_mp)
    X = [iv_box(m_mp[i], rads_str[i]) for i in range(n)]
    m_iv = [iv.mpf([m_mp[i], m_mp[i]]) for i in range(n)]
    # Point Jacobian at m in 65-digit mpf to form approximate inverse Y
    Jm_iv = J_iv(m_iv)
    Jm_pt = mp.matrix([[mp.mpf(Jm_iv[i][j].mid) for j in range(n)] for i in range(n)])
    Y_pt = Jm_pt ** -1
    Y = [[iv.mpf([Y_pt[i, j], Y_pt[i, j]]) for j in range(n)] for i in range(n)]

    fm = f_iv(m_iv)
    JX = J_iv(X)
    # Z = I - Y * JX
    Z = [[iv.mpf(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            s = iv.mpf(0)
            for k in range(n):
                s += Y[i][k] * JX[k][j]
            Z[i][j] = (iv.mpf(1) if i == j else iv.mpf(0)) - s

    K = []
    for i in range(n):
        yfm = iv.mpf(0)
        zdx = iv.mpf(0)
        for j in range(n):
            yfm += Y[i][j] * fm[j]
            zdx += Z[i][j] * (X[j] - m_iv[j])
        ki = m_iv[i] - yfm + zdx
        assert ki.a > X[i].a and ki.b < X[i].b, f"Krawczyk contraction failed at dim {i}: {ki} not strictly in {X[i]}"
        K.append(ki)
    return K


def iv_h_hash(q):
    """Hashing rate h_hash(q) = 1 - H_4(q) = 1 + (q*ln(q/3) + (1-q)*ln(1-q))/ln(2) in bits."""
    ln2 = iv.log(iv.mpf(2))
    return iv.mpf(1) + (q * iv.log(q / iv.mpf(3)) + (iv.mpf(1) - q) * iv.log(iv.mpf(1) - q)) / ln2


def iv_h_hash_deriv(q):
    """Exact symbolic derivative d/dq h_hash(q) = ln(q / (3*(1-q))) / ln(2)."""
    return iv.log(q / (iv.mpf(3) * (iv.mpf(1) - q))) / iv.log(iv.mpf(2))


def iv_beta(q):
    """Exact environment curvature base beta(q) = 2q/3 + 2*sqrt((1-q)*q/3)."""
    return (iv.mpf(2) * q) / iv.mpf(3) + iv.mpf(2) * iv.sqrt((iv.mpf(1) - q) * q / iv.mpf(3))


def iv_lambda(q):
    return iv.mpf(1) - (iv.mpf(4) * q) / iv.mpf(3)


def iv_R_deriv(q):
    """Exact symbolic derivative d/dq [beta(q) / lambda(q)^2]."""
    lam = iv_lambda(q)
    b = iv_beta(q)
    db = iv.mpf(2) / iv.mpf(3) + (iv.mpf(1) - iv.mpf(2) * q) / iv.sqrt(iv.mpf(3) * q * (iv.mpf(1) - q))
    dlam = -iv.mpf(4) / iv.mpf(3)
    return (db * lam - iv.mpf(2) * b * dlam) / (lam ** 3)


def iv_5qubit_even_Z_Ic(q):
    """
    Exact 5-qubit even-weight Z stabilizer code (5-qubit repetition code) coherent information
    I_c(D_q^{otimes 5}) / ln(2) in bits, computed strictly in 65-digit interval arithmetic.
    """
    ln2 = iv.log(iv.mpf(2))
    p_nf = iv.mpf(1) - (iv.mpf(2) * q) / iv.mpf(3)
    p_f = (iv.mpf(2) * q) / iv.mpf(3)
    lam = iv_lambda(q)

    def h2(x):
        assert x.a > 0, f"Non-positive eigenvalue in entropy: {x}"
        return -x * iv.log(x) / ln2

    binom5 = [1, 5, 10, 10, 5, 1]
    tr_B = iv.mpf(0)
    tr_RB = iv.mpf(0)
    SB = iv.mpf(0)
    SRB = iv.mpf(0)
    min_eig_B = iv.mpf(1)
    min_eig_RB = iv.mpf(1)

    for k in range(6):
        mult = iv.mpf(binom5[k])
        Ak = (p_nf ** (5 - k)) * (p_f ** k)
        Ank = (p_nf ** k) * (p_f ** (5 - k))
        eig_B = (Ak + Ank) / iv.mpf(2)
        if eig_B.a < min_eig_B.a:
            min_eig_B = eig_B
        tr_B += mult * eig_B
        SB += mult * h2(eig_B)

        if k == 0:
            e_plus = (p_nf ** 5 + lam ** 5) / iv.mpf(2)
            e_minus = (p_nf ** 5 - lam ** 5) / iv.mpf(2)
            for ev in (e_plus, e_minus):
                assert ev.a > 0
                if ev.a < min_eig_RB.a:
                    min_eig_RB = ev
            tr_RB += e_plus + e_minus
            SRB += h2(e_plus) + h2(e_minus)
        else:
            ev = Ak / iv.mpf(2)
            assert ev.a > 0
            if ev.a < min_eig_RB.a:
                min_eig_RB = ev
            tr_RB += mult * iv.mpf(2) * ev
            SRB += mult * iv.mpf(2) * h2(ev)

    assert iv.mpf(1) in tr_B, f"Tr(rho_B) does not contain 1: {tr_B}"
    assert iv.mpf(1) in tr_RB, f"Tr(rho_RB) does not contain 1: {tr_RB}"
    return SB - SRB, SB, SRB, tr_B, tr_RB, min_eig_B, min_eig_RB


def exact_sylvester_psd(M_str):
    """Exact arbitrary-precision integer leading principal minor check via Bareiss/exact determinant."""
    from fractions import Fraction
    n = len(M_str)
    M = [[Fraction(int(M_str[i][j])) for j in range(n)] for i in range(n)]
    minors = []
    for k in range(1, n + 1):
        # Exact Gaussian elimination over Q
        A = [[M[i][j] for j in range(k)] for i in range(k)]
        det = Fraction(1)
        for i in range(k):
            piv = A[i][i]
            assert piv > 0, f"Non-positive pivot at minor {k}"
            det *= piv
            for r in range(i + 1, k):
                f = A[r][i] / piv
                for c in range(i, k):
                    A[r][c] -= f * A[i][c]
        assert det > 0 and det.denominator == 1
        minors.append(int(det.numerator))
    return minors


def main():
    src_path = sys.argv[1] if len(sys.argv) > 1 else "depolarizing_low_noise_thresholds.vxl"
    wit_path = sys.argv[2] if len(sys.argv) > 2 else "depolarizing_low_noise_thresholds.witness.v1.json"
    receipt_path = sys.argv[3] if len(sys.argv) > 3 else "verification_receipt.json"

    src_sha = hashlib.sha256(open(src_path, "rb").read()).hexdigest()
    wit = json.load(open(wit_path))
    assert wit["source_sha256"] == src_sha, "source_sha256 mismatch"

    # 1) Plastic number (rho, lam_b, q_b) via 65-digit Krawczyk
    rho_pt = mp.findroot(lambda r: r**3 - r - 1, mp.mpf('1.324717957244746'))
    lam_b_pt = 1 / rho_pt
    q_b_pt = mp.mpf('0.75') * (1 - lam_b_pt)

    K_qb = iv_krawczyk(
        lambda x: [x[0]**3 - x[0] - 1, x[0]*x[1] - 1, 4*x[2] + 3*x[1] - 3],
        lambda x: [[3*x[0]**2 - 1, iv.mpf(0), iv.mpf(0)], [x[1], x[0], iv.mpf(0)], [iv.mpf(0), iv.mpf(3), iv.mpf(4)]],
        [rho_pt, lam_b_pt, q_b_pt],
        ['1e-58', '1e-58', '1e-58']
    )
    rho_iv, lam_b_iv, q_b_iv = K_qb
    # Verify algebraic identity lam_b^3 + lam_b^2 - 1 contains 0 and q_b == 3/4*(2 - rho^2)
    assert iv.mpf(0) in (lam_b_iv**3 + lam_b_iv**2 - 1)
    assert iv.mpf(0) in (q_b_iv - iv.mpf('0.75') * (2 - rho_iv**2))
    assert iv.mpf(0) in (iv_beta(q_b_iv) - iv_lambda(q_b_iv)**2)

    # 2) Transcendental hashing threshold q_hash via 65-digit Krawczyk
    q_hash_pt = mp.findroot(lambda q: 1 + (q*mp.log(q/3) + (1-q)*mp.log(1-q))/mp.log(2), mp.mpf('0.189289624915'))
    K_qh = iv_krawczyk(
        lambda x: [iv_h_hash(x[0])],
        lambda x: [[iv_h_hash_deriv(x[0])]],
        [q_hash_pt],
        ['1e-58']
    )
    q_hash_iv = K_qh[0]
    # Certify h_hash'(q) < 0 strictly on [q_b, q_hash]
    dom_bh = iv.mpf([q_b_iv.a, q_hash_iv.b])
    assert iv_h_hash_deriv(dom_bh).b < 0, "h_hash not strictly decreasing on [q_b, q_hash]"

    # 3) Stabilizer & CSS converse thresholds q_s, q_c via 65-digit Krawczyk
    s_pt = mp.sqrt(3)
    q_s_pt = (2 - s_pt) / 4
    K_qs = iv_krawczyk(
        lambda x: [x[0]**2 - 3, 4*x[1] + x[0] - 2],
        lambda x: [[2*x[0], iv.mpf(0)], [iv.mpf(1), iv.mpf(4)]],
        [s_pt, q_s_pt],
        ['1e-58', '1e-58']
    )
    q_s_iv = K_qs[1]

    u_pt = mp.sqrt(2)
    v_pt = mp.sqrt(2*u_pt - 2)
    q_c_pt = mp.mpf('0.75') * (1 - v_pt)
    K_qc = iv_krawczyk(
        lambda x: [x[0]**2 - 2, x[1]**2 - 2*x[0] + 2, 4*x[2] + 3*x[1] - 3],
        lambda x: [[2*x[0], iv.mpf(0), iv.mpf(0)], [iv.mpf(-2), 2*x[1], iv.mpf(0)], [iv.mpf(0), iv.mpf(3), iv.mpf(4)]],
        [u_pt, v_pt, q_c_pt],
        ['1e-58', '1e-58', '1e-58']
    )
    q_c_iv = K_qc[2]

    # Strict threshold ordering: 0 < q_s < q_c < q_b < q_hash < 1/4
    assert 0 < q_s_iv.a and q_s_iv.b < q_c_iv.a and q_c_iv.b < q_b_iv.a and q_b_iv.b < q_hash_iv.a and q_hash_iv.b < mp.mpf('0.25')

    # 4) Global strict monotonicity of curvature ratio R(q) = beta(q)/lambda(q)^2 on [0.01, 0.24]
    # Subdivide into 230 subintervals so interval overestimation cannot obscure R'(q) > 0
    min_R_deriv = mp.mpf('1e9')
    for idx in range(230):
        lo = mp.mpf('0.01') + idx * mp.mpf('0.001')
        hi = lo + mp.mpf('0.001')
        dR = iv_R_deriv(iv.mpf([lo, hi]))
        assert dR.a > 0, f"R'(q) not strictly positive on [{lo}, {hi}]: {dR}"
        if dR.a < min_R_deriv:
            min_R_deriv = dR.a

    # 5) Theorem III.4 finite-block witnesses AND exact minimal even-weight sharpness
    q185 = iv.mpf(37) / iv.mpf(200)
    R185 = iv_beta(q185) / (iv_lambda(q185) ** 2)
    w1040_val = R185 ** 1040
    w1038_val = R185 ** 1038
    assert w1040_val.a > 2082, f"w=1040 witness failed: {w1040_val}"
    assert w1038_val.b < 2078, f"w=1038 sharpness check failed: {w1038_val}"

    q188 = iv.mpf(47) / iv.mpf(250)
    R188 = iv_beta(q188) / (iv_lambda(q188) ** 2)
    w234_val = R188 ** 234
    w232_val = R188 ** 232
    assert w234_val.a > 470, f"w=234 witness failed: {w234_val}"
    assert w232_val.b < 466, f"w=232 sharpness check failed: {w232_val}"

    # 6) Exact 5-qubit even-weight Z stabilizer code at q = 0.1892 = 473/2500
    q1892 = iv.mpf(473) / iv.mpf(2500)
    Ic5, SB5, SRB5, trB5, trRB5, minB5, minRB5 = iv_5qubit_even_Z_Ic(q1892)
    h5_1892 = iv.mpf(5) * iv_h_hash(q1892)
    gap5 = Ic5 - h5_1892
    assert gap5.a > 0, f"5-qubit superadditivity gap not strictly positive: {gap5}"

    # Also certify exact 5-qubit crossover q_5* where Ic5(q) == 5*h_hash(q)
    def gap5_pt(qv):
        p_nf = 1 - 2*qv/3; p_f = 2*qv/3; lam = 1 - 4*qv/3
        b5 = [1, 5, 10, 10, 5, 1]
        h2 = lambda x: -x*mp.log(x, 2)
        sb = sum(b5[k]*h2(mp.mpf('0.5')*(p_nf**(5-k)*p_f**k + p_nf**k*p_f**(5-k))) for k in range(6))
        srb = h2(mp.mpf('0.5')*(p_nf**5 + lam**5)) + h2(mp.mpf('0.5')*(p_nf**5 - lam**5)) + sum(b5[k]*2*h2(mp.mpf('0.5')*p_nf**(5-k)*p_f**k) for k in range(1, 6))
        hh = 1 + qv*mp.log(qv/3, 2) + (1-qv)*mp.log(1-qv, 2)
        return (sb - srb) - 5*hh

    q5_star_pt = mp.findroot(gap5_pt, mp.mpf('0.18908'))
    q5_lo = iv.mpf([q5_star_pt - mp.mpf('1e-25'), q5_star_pt - mp.mpf('1e-25')])
    q5_hi = iv.mpf([q5_star_pt + mp.mpf('1e-25'), q5_star_pt + mp.mpf('1e-25')])
    g_lo = iv_5qubit_even_Z_Ic(q5_lo)[0] - iv.mpf(5) * iv_h_hash(q5_lo)
    g_hi = iv_5qubit_even_Z_Ic(q5_hi)[0] - iv.mpf(5) * iv_h_hash(q5_hi)
    assert g_lo.b < 0 and g_hi.a > 0, "5-qubit crossover sign-change bracket failed"

    # 7) Re-verify Stage 1 witness ExactLinearConservation & ExactIntegerSylvesterPSD steps
    cons_count = 0
    syl_count = 0
    kraw_count = 0
    syl_minors = {}
    for st in wit["steps"]:
        if st["rule"] == "ExactLinearConservation":
            tot = sum(int(c) * int(q) for c, q in zip(st["coeffs"], st["qty"]))
            assert tot == 0, f"Conservation failed in {st['id']}: {tot}"
            cons_count += 1
        elif st["rule"] == "ExactIntegerSylvesterPSD":
            syl_minors[st["id"]] = exact_sylvester_psd(st["M"])
            syl_count += 1
        elif st["rule"] == "KrawczykRootWitness":
            # Cross-check serialized Stage 1 Krawczyk X-box containment of Stage 2 65-digit roots
            x0 = st["X"][0]
            lo, hi = mp.mpf(str(x0[0])), mp.mpf(str(x0[1]))
            assert lo < hi, f"Degenerate Krawczyk box in {st['id']}"
            sid = st["id"]
            if sid == "plastic_number_rho":
                assert lo < mp.mpf(rho_iv.a) and mp.mpf(rho_iv.b) < hi
            elif sid == "local_maximality_ceiling_qb":
                assert lo < mp.mpf(q_b_iv.a) and mp.mpf(q_b_iv.b) < hi
            elif sid == "stabilizer_converse_qs":
                assert lo < mp.mpf(q_s_iv.a) and mp.mpf(q_s_iv.b) < hi
            elif sid == "css_converse_qc":
                assert lo < mp.mpf(q_c_iv.a) and mp.mpf(q_c_iv.b) < hi
            elif sid == "hashing_threshold_qhash":
                assert lo < mp.mpf(q_hash_iv.a) and mp.mpf(q_hash_iv.b) < hi
            elif sid == "thm_iii4_sharp_w_q0185":
                assert lo < mp.mpf("1038.674099346") < hi
            elif sid == "thm_iii4_sharp_w_q0188":
                assert lo < mp.mpf("233.472657402") < hi
            kraw_count += 1

    def fmt_iv(x, digs=30):
        return [mp.nstr(mp.mpf(x.a), digs), mp.nstr(mp.mpf(x.b), digs)]

    receipt = {
        "schema": "vexil.stage2_receipt.v1",
        "target": "Qubit Depolarizing Channel Low-Noise Quantum Capacity Thresholds & Finite-Block Superadditivity Witnesses (Khodaiemehr & Feng, arXiv:2612.27233v1)",
        "precision_dps": 65,
        "float64_used": False,
        "finite_differences_used": False,
        "source_sha256": src_sha,
        "witness_sha256": wit["witness_sha256"],
        "stage1_steps_verified": {
            "ExactLinearConservation": cons_count,
            "KrawczykRootWitness": kraw_count,
            "ExactIntegerSylvesterPSD": syl_count,
            "sylvester_leading_minors": syl_minors,
        },
        "certified_thresholds": {
            "plastic_number_rho": fmt_iv(rho_iv),
            "shrinking_factor_lambda_b": fmt_iv(lam_b_iv),
            "local_maximality_ceiling_q_b": fmt_iv(q_b_iv),
            "hashing_threshold_q_hash": fmt_iv(q_hash_iv),
            "stabilizer_converse_q_s": fmt_iv(q_s_iv),
            "css_converse_q_c": fmt_iv(q_c_iv),
            "strict_ordering_verified": True,
            "min_R_deriv_on_0p01_to_0p24": mp.nstr(mp.mpf(min_R_deriv), 12),
        },
        "theorem_III_4_sharp_witnesses": {
            "q_0p185_w1040_power": fmt_iv(w1040_val, 18),
            "q_0p185_w1040_exceeds_2082": True,
            "q_0p185_w1038_power": fmt_iv(w1038_val, 18),
            "q_0p185_w1038_below_2078_sharp_minimal_even": True,
            "q_0p188_w234_power": fmt_iv(w234_val, 18),
            "q_0p188_w234_exceeds_470": True,
            "q_0p188_w232_power": fmt_iv(w232_val, 18),
            "q_0p188_w232_below_466_sharp_minimal_even": True,
        },
        "five_qubit_even_Z_witness_q0p1892": {
            "Ic_bits": fmt_iv(Ic5, 20),
            "five_times_h_hash_bits": fmt_iv(h5_1892, 20),
            "superadditivity_gap_bits": fmt_iv(gap5, 16),
            "min_eigenvalue_rho_B": mp.nstr(mp.mpf(minB5.a), 12),
            "min_eigenvalue_rho_RB": mp.nstr(mp.mpf(minRB5.a), 12),
            "crossover_threshold_q5_star_bracket": [mp.nstr(mp.mpf(q5_lo.a), 24), mp.nstr(mp.mpf(q5_hi.b), 24)],
        },
        "status": "PASS",
    }
    open(receipt_path, "w").write(json.dumps(receipt, indent=2) + "\n")
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
