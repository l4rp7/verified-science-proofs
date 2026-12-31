#!/usr/bin/env python3
"""
Independent Stage 2 Interval-Arithmetic Oracle (65-digit mpmath.iv, ZERO float64, ZERO finite differences)
Target: Marco Polo Garcia-Rivera, Martha Alvarez-Ramirez & Hildeberto Jardon-Kojakhmetov (2026),
        "Hopf-Bautin and homoclinic bifurcations in a Saltzman-Maasch model with cubic feedback",
        arXiv:2508.15206v2 / IJBC 36(15) 2630034 (DOI: 10.1142/S021812742630034X)
Author: Shlok Bendkule (ORCID: 0009-0004-8376-4387)
"""
import hashlib
import json
import mpmath as mp

mp.mp.dps = 65
mp.iv.dps = 65
iv = mp.iv


def iv_add_c(a, b):
    return (a[0] + b[0], a[1] + b[1])


def iv_sub_c(a, b):
    return (a[0] - b[0], a[1] - b[1])


def iv_mul_c(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def iv_conj_c(a):
    return (a[0], -a[1])


def iv_div_c(a, b):
    denom = b[0] * b[0] + b[1] * b[1]
    assert denom.a > 0, f"Division by interval containing zero: {denom}"
    return ((a[0] * b[0] + a[1] * b[1]) / denom, (a[1] * b[0] - a[0] * b[1]) / denom)


def iv_solve_real_system(A_iv, b_iv):
    """
    Rigorous interval enclosure of A * x = b using Hansen-Sengupta / Krawczyk preconditioned
    enclosure: given approximate inverse R = mid(A)^{-1} computed at 65-digit mpmath precision,
    if ||I - R * A_iv||_inf < 1, then x in x0 + [-d, d] where d = ||R*(b - A*x0)||_inf / (1 - alpha).
    Zero float64, zero finite differences.
    """
    n = len(b_iv)
    A_mid = mp.matrix([[mp.mpf(A_iv[i][j].mid) for j in range(n)] for i in range(n)])
    b_mid = mp.matrix([mp.mpf(b_iv[i].mid) for i in range(n)])
    x0_mp = mp.lu_solve(A_mid, b_mid)
    R_mp = A_mid ** -1

    # Convert R and x0 to point intervals
    R_iv = [[iv.mpf(R_mp[i, j]) for j in range(n)] for i in range(n)]
    x0_iv = [iv.mpf(x0_mp[i]) for i in range(n)]

    # Compute M = I - R_iv * A_iv and its infinity norm upper bound
    alpha = mp.mpf(0)
    for i in range(n):
        row_sum = mp.mpf(0)
        for j in range(n):
            s = iv.mpf(0)
            for k in range(n):
                s += R_iv[i][k] * A_iv[k][j]
            mij = (iv.mpf(1) - s) if i == j else (-s)
            row_sum += max(abs(mp.mpf(mij.a)), abs(mp.mpf(mij.b)))
        if row_sum > alpha:
            alpha = row_sum
    assert alpha < mp.mpf('0.5'), f"Interval linear enclosure contraction failed: alpha={alpha}"

    # Residual r = b_iv - A_iv * x0_iv, preconditioned z = R_iv * r
    res_iv = []
    for i in range(n):
        s = iv.mpf(0)
        for j in range(n):
            s += A_iv[i][j] * x0_iv[j]
        res_iv.append(b_iv[i] - s)

    z_iv = []
    z_norm = mp.mpf(0)
    for i in range(n):
        s = iv.mpf(0)
        for j in range(n):
            s += R_iv[i][j] * res_iv[j]
        z_iv.append(s)
        zi_max = max(abs(mp.mpf(s.a)), abs(mp.mpf(s.b)))
        if zi_max > z_norm:
            z_norm = zi_max

    # Tight componentwise enclosure: x_i in x0_i + z_i + [-rad, rad], rad = alpha * z_norm / (1 - alpha)
    rad = (alpha * z_norm) / (mp.mpf(1) - alpha)
    rad_iv = iv.mpf([-rad, rad])
    return [x0_iv[i] + z_iv[i] + rad_iv for i in range(n)]


def iv_solve_complex_system(A_c, b_c):
    """Solve n x n complex interval linear system via 2n x 2n real interval system."""
    n = len(b_c)
    A_r = [[iv.mpf(0) for _ in range(2 * n)] for _ in range(2 * n)]
    b_r = [iv.mpf(0) for _ in range(2 * n)]
    for i in range(n):
        b_r[i] = b_c[i][0]
        b_r[n + i] = b_c[i][1]
        for j in range(n):
            A_r[i][j] = A_c[i][j][0]
            A_r[i][n + j] = -A_c[i][j][1]
            A_r[n + i][j] = A_c[i][j][1]
            A_r[n + i][n + j] = A_c[i][j][0]
    x_r = iv_solve_real_system(A_r, b_r)
    return [(x_r[i], x_r[n + i]) for i in range(n)]


def iv_bautin_poly(q_int, u_iv):
    """
    Exact 3D Bautin polynomial N(q, u) - s^2 * D(q, u) at s = 1 (u = omega^2),
    evaluated directly from the unreduced exact rational formulas derived from
    Kuznetsov's 3D center-manifold projection of Eq. (2) of arXiv:2508.15206v2.
    """
    q = iv.mpf(q_int)
    u = u_iv
    N = iv.mpf(3) * u * (q**2 + iv.mpf(2)*u + iv.mpf(1)) * (q**2 + q + u + iv.mpf(1)) * (
        q**4 + iv.mpf(2)*q**3 + iv.mpf(6)*q**2*u + iv.mpf(3)*q**2 + iv.mpf(10)*q*u + iv.mpf(2)*q + u**2 + iv.mpf(6)*u + iv.mpf(1)
    )
    D = iv.mpf(2) * (q + iv.mpf(1)) * (
        q**7 + iv.mpf(2)*q**6 + iv.mpf(8)*q**5*u + iv.mpf(4)*q**5
        + iv.mpf(2)*q**4*u**2 + iv.mpf(16)*q**4*u + iv.mpf(4)*q**4
        + iv.mpf(11)*q**3*u**2 + iv.mpf(16)*q**3*u + iv.mpf(4)*q**3
        + iv.mpf(8)*q**2*u**3 + iv.mpf(30)*q**2*u**2 + iv.mpf(16)*q**2*u + iv.mpf(2)*q**2
        + iv.mpf(11)*q*u**2 + iv.mpf(8)*q*u + q
        + iv.mpf(6)*u**4 + iv.mpf(8)*u**3 + iv.mpf(2)*u**2
    )
    return N - D, N, D


def iv_kuznetsov_3d_l1_l2(q_int, u_iv, s_iv):
    """
    Full 3D Kuznetsov (1999) center-manifold projection in 65-digit complex interval arithmetic
    for Eq. (2) of arXiv:2508.15206v2:
      x' = -x - y
      y' = r*y - p*z - s*y^2 - y^3
      z' = -q*(x + z)
    at the exact 3D Hopf manifold r = (q - u)/(q + 1), p = (q^2 + u)*(u + 1)/(q*(q + 1)), u = w^2.
    """
    q = iv.mpf(q_int)
    w = iv.sqrt(u_iv)
    r = (q - u_iv) / (q + iv.mpf(1))
    p = (q * q + u_iv) * (u_iv + iv.mpf(1)) / (q * (q + iv.mpf(1)))
    lam3 = -(q - r + iv.mpf(1))

    z0 = (iv.mpf(0), iv.mpf(0))
    c1 = (iv.mpf(1), iv.mpf(0))
    iw = (iv.mpf(0), w)

    # Jacobian J (real entries embedded as complex intervals)
    J = [
        [(iv.mpf(-1), iv.mpf(0)), (iv.mpf(-1), iv.mpf(0)), z0],
        [z0, (r, iv.mpf(0)), (-p, iv.mpf(0))],
        [(-q, iv.mpf(0)), z0, (-q, iv.mpf(0))],
    ]

    # Right eigenvector v: J*v = i*w*v
    v = [
        c1,
        (iv.mpf(-1), -w),
        iv_div_c((-q, iv.mpf(0)), (q, w)),
    ]
    vb = [iv_conj_c(x) for x in v]

    # Adjoint eigenvector u_adj: J^T * u_adj = -i*w*u_adj, <u_adj, v> = conj(u_adj)^T v = 1
    u_raw = [
        iv_div_c((q * p, iv.mpf(0)), iv_mul_c((iv.mpf(1), -w), (q, -w))),
        c1,
        iv_div_c((-p, iv.mpf(0)), (q, -w)),
    ]
    dot_uv = z0
    for i in range(3):
        dot_uv = iv_add_c(dot_uv, iv_mul_c(iv_conj_c(u_raw[i]), v[i]))
    u_adj = [iv_div_c(u_raw[i], iv_conj_c(dot_uv)) for i in range(3)]

    def ip(a, b):
        acc = z0
        for i in range(3):
            acc = iv_add_c(acc, iv_mul_c(iv_conj_c(a[i]), b[i]))
        return acc

    def B(a, b):
        prod = iv_mul_c(a[1], b[1])
        return [z0, (-iv.mpf(2) * s_iv * prod[0], -iv.mpf(2) * s_iv * prod[1]), z0]

    def C(a, b, c):
        prod = iv_mul_c(iv_mul_c(a[1], b[1]), c[1])
        return [z0, (-iv.mpf(6) * prod[0], -iv.mpf(6) * prod[1]), z0]

    def vec_add(a, b):
        return [iv_add_c(a[i], b[i]) for i in range(3)]

    def vec_scale_r(sc, a):
        return [(sc * a[i][0], sc * a[i][1]) for i in range(3)]

    def vec_scale_c(sc, a):
        return [iv_mul_c(sc, a[i]) for i in range(3)]

    def shift_I_minus_J(k_imag):
        M = [[iv_sub_c(z0, J[i][j]) for j in range(3)] for i in range(3)]
        for i in range(3):
            M[i][i] = iv_add_c(M[i][i], (iv.mpf(0), k_imag))
        return M

    def solve_bordered(rhs):
        A = shift_I_minus_J(w)
        M = [[z0 for _ in range(4)] for _ in range(4)]
        for i in range(3):
            for j in range(3):
                M[i][j] = A[i][j]
            M[i][3] = v[i]
            M[3][i] = iv_conj_c(u_adj[i])
        sol = iv_solve_complex_system(M, [rhs[0], rhs[1], rhs[2], z0])
        return sol[:3]

    # Quadratic terms h20, h11, h02
    h20 = iv_solve_complex_system(shift_I_minus_J(iv.mpf(2) * w), B(v, v))
    h11 = iv_solve_complex_system(shift_I_minus_J(iv.mpf(0)), B(v, vb))
    h02 = [iv_conj_c(x) for x in h20]

    # Cubic terms G21, l1, h30, h21, h12
    G21_vec = vec_add(vec_add(C(v, v, vb), B(vb, h20)), vec_scale_r(iv.mpf(2), B(v, h11)))
    G21 = ip(u_adj, G21_vec)
    l1 = G21[0] / (iv.mpf(2) * w)

    rhs30 = vec_add(C(v, v, v), vec_scale_r(iv.mpf(3), B(v, h20)))
    h30 = iv_solve_complex_system(shift_I_minus_J(iv.mpf(3) * w), rhs30)
    rhs21 = [iv_sub_c(G21_vec[i], iv_mul_c(G21, v[i])) for i in range(3)]
    h21 = solve_bordered(rhs21)
    h12 = [iv_conj_c(x) for x in h21]

    # Quartic terms h31, h22
    rhs31 = vec_add(
        vec_add(vec_scale_r(iv.mpf(3), C(v, v, h11)), vec_scale_r(iv.mpf(3), C(v, vb, h20))),
        vec_add(
            vec_add(vec_scale_r(iv.mpf(3), B(h20, h11)), B(vb, h30)),
            vec_add(vec_scale_r(iv.mpf(3), B(v, h21)), vec_scale_c((-iv.mpf(3)*G21[0], -iv.mpf(3)*G21[1]), h20))
        )
    )
    h31 = iv_solve_complex_system(shift_I_minus_J(iv.mpf(2) * w), rhs31)

    two_re_G21 = iv.mpf(2) * (iv.mpf(2) * G21[0])  # 2*(G21 + conj(G21)) = 4*Re(G21)
    rhs22 = vec_add(
        vec_add(C(vb, vb, h20), vec_scale_r(iv.mpf(4), C(v, vb, h11))),
        vec_add(
            vec_add(C(v, v, h02), vec_scale_r(iv.mpf(2), B(h11, h11))),
            vec_add(
                vec_add(B(h20, h02), vec_scale_r(iv.mpf(2), B(v, h12))),
                vec_add(vec_scale_r(iv.mpf(2), B(vb, h21)), vec_scale_r(-two_re_G21, h11))
            )
        )
    )
    h22 = iv_solve_complex_system(shift_I_minus_J(iv.mpf(0)), rhs22)

    # Quintic term G32 -> l2 = Re(G32) / (12 * w)
    terms_G32 = [
        vec_scale_r(iv.mpf(3), B(v, h22)),
        vec_scale_r(iv.mpf(2), B(vb, h31)),
        vec_scale_r(iv.mpf(3), B(h20, h12)),
        vec_scale_r(iv.mpf(6), B(h11, h21)),
        B(h02, h30),
        vec_scale_r(iv.mpf(3), C(v, v, h12)),
        vec_scale_r(iv.mpf(6), C(v, vb, h21)),
        C(vb, vb, h30),
        vec_scale_r(iv.mpf(3), C(v, h20, h02)),
        vec_scale_r(iv.mpf(6), C(v, h11, h11)),
        vec_scale_r(iv.mpf(6), C(vb, h20, h11)),
    ]
    G32_vec = [z0, z0, z0]
    for t in terms_G32:
        G32_vec = vec_add(G32_vec, t)
    G32 = ip(u_adj, G32_vec)
    l2 = G32[0] / (iv.mpf(12) * w)

    # Exact Hopf transversality d(Re lam)/dr |_H = Re(<u_adj, (dJ/dr) v>) = Re(conj(u_adj[1]) * v[1])
    dlam_dr_c = iv_mul_c(iv_conj_c(u_adj[1]), v[1])
    hopf_speed = dlam_dr_c[0]

    return {
        "w": w, "r": r, "p": p, "lam3": lam3,
        "l1": l1, "l2": l2, "hopf_speed": hopf_speed,
    }


def exact_sylvester_psd(M_str):
    """Exact arbitrary-precision integer Sylvester leading principal minors."""
    M = [[int(x) for x in row] for row in M_str]
    n = len(M)
    def det_int(A):
        k = len(A)
        if k == 1:
            return A[0][0]
        if k == 2:
            return A[0][0]*A[1][1] - A[0][1]*A[1][0]
        if k == 3:
            return (
                A[0][0]*(A[1][1]*A[2][2] - A[1][2]*A[2][1])
                - A[0][1]*(A[1][0]*A[2][2] - A[1][2]*A[2][0])
                + A[0][2]*(A[1][0]*A[2][1] - A[1][1]*A[2][0])
            )
        raise ValueError(f"Unsupported dim {k}")
    minors = []
    for k in range(1, n + 1):
        sub = [row[:k] for row in M[:k]]
        d = det_int(sub)
        assert d > 0, f"Sylvester minor {k} not positive: {d}"
        minors.append(d)
    return minors


def fmt_iv(x, digs=26):
    return [mp.nstr(mp.mpf(x.a), digs), mp.nstr(mp.mpf(x.b), digs)]


def main():
    vxl_path = "saltzman_maasch_3d_bautin.vxl"
    wit_path = "saltzman_maasch_3d_bautin.witness.v1.json"
    src_sha = hashlib.sha256(open(vxl_path, "rb").read()).hexdigest()
    wit = json.load(open(wit_path))
    assert wit["source_sha256"] == src_sha, "source_sha256 mismatch"

    q_list = [1, 2, 5, 10, 50]
    branch_results = {}
    u_intervals = {}

    for qv in q_list:
        # 1) High-precision root of P_q(u) = 0 in (0, 2/3)
        def p_pt(u_val, qi=qv):
            u_iv_pt = iv.mpf(u_val)
            return mp.mpf(iv_bautin_poly(qi, u_iv_pt)[0].mid)

        u_approx = mp.findroot(p_pt, mp.mpf('0.5'))
        # Rigorous sign-change bracket at +-1e-35
        eps = mp.mpf('1e-35')
        u_lo = iv.mpf(u_approx - eps)
        u_hi = iv.mpf(u_approx + eps)
        val_lo = iv_bautin_poly(qv, u_lo)[0]
        val_hi = iv_bautin_poly(qv, u_hi)[0]
        assert val_lo.b < 0 and val_hi.a > 0, f"Sign change failed at q={qv}: {val_lo}, {val_hi}"
        u_iv = iv.mpf([u_approx - eps, u_approx + eps])
        u_intervals[qv] = u_iv

        # 2) Full 3D Kuznetsov projection at u_iv, s = 1
        res = iv_kuznetsov_3d_l1_l2(qv, u_iv, iv.mpf(1))
        assert res["l1"].a <= 0 <= res["l1"].b, f"l1 does not enclose 0 at q={qv}: {res['l1']}"
        assert res["l2"].b < 0, f"l2 not strictly negative at q={qv}: {res['l2']}"
        assert res["lam3"].b < -qv, f"lam3 not strictly stable at q={qv}: {res['lam3']}"
        assert res["hopf_speed"].a > 0, f"Hopf transversality failed at q={qv}: {res['hopf_speed']}"

        # 3) Rigorous l1 sign-change across u_B (subcritical for u < u_B, supercritical for u > u_B)
        delta_u = mp.mpf('1e-20')
        l1_minus = iv_kuznetsov_3d_l1_l2(qv, iv.mpf(u_approx - delta_u), iv.mpf(1))["l1"]
        l1_plus = iv_kuznetsov_3d_l1_l2(qv, iv.mpf(u_approx + delta_u), iv.mpf(1))["l1"]
        assert l1_minus.a > 0 and l1_plus.b < 0, f"Bautin l1 sign flip failed at q={qv}: {l1_minus}, {l1_plus}"

        branch_results[f"q_{qv}"] = {
            "u_B": fmt_iv(u_iv, 24),
            "omega_B": fmt_iv(res["w"], 24),
            "r_B": fmt_iv(res["r"], 24),
            "p_B": fmt_iv(res["p"], 24),
            "lambda_3": fmt_iv(res["lam3"], 20),
            "l1_encloses_zero": True,
            "l1_subcritical_below_uB_supercritical_above": True,
            "l2_kuznetsov_3d": fmt_iv(res["l2"], 20),
            "l2_strictly_negative": True,
            "hopf_transversality_dRelam_dr": fmt_iv(res["hopf_speed"], 18),
        }

    # Strict monotonicity across finite q -> singular limit u_inf = 2/3
    u_inf = iv.mpf(2) / iv.mpf(3)
    assert u_intervals[1].b < u_intervals[2].a
    assert u_intervals[2].b < u_intervals[5].a
    assert u_intervals[5].b < u_intervals[10].a
    assert u_intervals[10].b < u_intervals[50].a
    assert u_intervals[50].b < u_inf.a

    # Singular-limit reference l2_inf = -125 / (2*sqrt(6)) = (64/25) * (-5*(3+2)^4 / (128*sqrt(6)))
    l2_inf_kuz = -iv.mpf(125) / (iv.mpf(2) * iv.sqrt(iv.mpf(6)))
    l2_inf_paper = -iv.mpf(5) * (iv.mpf(5) ** 4) / (iv.mpf(128) * iv.sqrt(iv.mpf(6)))
    scale_check = l2_inf_kuz / l2_inf_paper
    assert scale_check.a <= mp.mpf(64) / mp.mpf(25) <= scale_check.b

    # Re-verify Stage 1 witness steps & cross-check Stage 1 Krawczyk boxes
    cons_count = 0
    kraw_count = 0
    syl_count = 0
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
            sid = st["id"]
            qv = int(sid.split("_q")[1])
            u_iv = u_intervals[qv]
            r_iv = (iv.mpf(qv) - u_iv) / iv.mpf(qv + 1)
            p_iv = (iv.mpf(qv * qv) + u_iv) * (u_iv + iv.mpf(1)) / iv.mpf(qv * (qv + 1))
            for idx, val_iv in enumerate([u_iv, r_iv, p_iv]):
                lo, hi = mp.mpf(str(st["X"][idx][0])), mp.mpf(str(st["X"][idx][1]))
                assert lo < mp.mpf(val_iv.a) and mp.mpf(val_iv.b) < hi, f"Box mismatch in {sid}[{idx}]"
            kraw_count += 1

    receipt = {
        "schema": "vexil.stage2_receipt.v1",
        "target": "Full 3D Cubic Saltzman-Maasch Glacial/Carbon-Cycle Hopf-Bautin Surface (Garcia-Rivera et al., arXiv:2508.15206v2)",
        "precision_dps": 65,
        "float64_used": False,
        "finite_differences_used": False,
        "source_sha256": src_sha,
        "witness_sha256": wit["witness_sha256"],
        "stage1_steps_verified": {
            "ExactLinearConservation": cons_count,
            "KrawczykRootWitness": kraw_count,
            "ExactIntegerSylvesterPSD": syl_count,
            "krawczyk_box_crosscheck_passed": True,
            "sylvester_leading_minors": syl_minors,
        },
        "certified_finite_q_bautin_branch_s1": branch_results,
        "strict_monotonicity_u1_to_u50_lt_2_3": True,
        "singular_limit_l2_kuznetsov_s1": fmt_iv(l2_inf_kuz, 20),
        "singular_limit_l2_paper_prop6_s1": fmt_iv(l2_inf_paper, 20),
        "exact_eigenvector_normalization_ratio": "64/25",
        "status": "PASS",
    }
    open("verification_receipt.json", "w").write(json.dumps(receipt, indent=2) + "\n")
    print("STAGE2_PASS")
    print(json.dumps({k: v for k, v in receipt.items() if k != "certified_finite_q_bautin_branch_s1"}, indent=2))


if __name__ == "__main__":
    main()
