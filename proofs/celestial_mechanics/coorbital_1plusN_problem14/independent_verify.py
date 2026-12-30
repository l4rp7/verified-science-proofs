#!/usr/bin/env python3
"""
Independent 60-digit interval arithmetic verifier (mpmath.iv, ZERO float64 proof leaks)
for Albouy-Cabral-Santos (2012) Problem 14:
  Certified 1+6, 1+7, 1+8 Reflection-Symmetric Equal-Mass Coorbital Central Configurations.

Independently verifies from coorbital_1plusN_problem14.witness.v1.json without using Vexil:
  1. Cryptographic SHA-256 binding (witness_sha256 & source_sha256).
  2. All 11 Krawczyk contractions K(X) subset int(X) in 60-digit mpmath.iv.
  3. Pairwise O(2) non-equivalence (disjoint cyclic gap signatures mod rotation & reflection)
     within N=6 (3 classes), N=7 (5 classes), and N=8 (3 classes) using outward mpmath.iv.
  4. Uniform negative-definiteness -H_red(alpha) >= (1/10000)*M > 0 across each Krawczyk
     box X* for all 7 Lean-4-certified configurations via direct mpmath Gershgorin margin
     + exact arbitrary-precision integer Sylvester minors.
  5. 100% RIGOROUS full (N-1)x(N-1) tangent-space Hessian inertia (n_neg, n_pos) across
     each entire Krawczyk box X* via 60-digit mpmath.iv symmetric LDL^T factorization
     on the exact integer basis Q = [e_1 - e_N, ..., e_{N-1} - e_N] of 1^perp
     (Sylvester's Law of Inertia; ZERO float64 eigenvalue calls).
"""
import hashlib
import json
from pathlib import Path
import mpmath as mp

mp.mp.dps = 60
mp.iv.dps = 60

PI_IV = mp.iv.pi
TWO_PI_IV = mp.iv.mpf("2") * PI_IV


def iv_lo(x):
    return mp.mpf(x._mpi_[0])


def iv_hi(x):
    return mp.mpf(x._mpi_[1])


def f_iv(u):
    hu = mp.iv.mpf("0.5") * u
    s = mp.iv.sin(hu)
    c = mp.iv.cos(hu)
    return c / (mp.iv.mpf("4") * s * s) - mp.iv.sin(u)


def df_iv(u):
    hu = mp.iv.mpf("0.5") * u
    s = mp.iv.sin(hu)
    c = mp.iv.cos(hu)
    return -(mp.iv.mpf("1") + c * c) / (mp.iv.mpf("8") * s * s * s) - mp.iv.cos(u)


def sector_spec(sector):
    if sector == "6A":
        return 6, 3, False, False
    elif sector == "6B":
        return 6, 2, True, True
    elif sector == "7A":
        return 7, 3, True, False
    elif sector == "8A":
        return 8, 4, False, False
    raise ValueError(sector)


def reduced_F_J_iv(sector, alpha_iv):
    N, k, has0, has_pi = sector_spec(sector)
    Fr = [mp.iv.mpf("0") for _ in range(k)]
    Jr = [[mp.iv.mpf("0") for _ in range(k)] for _ in range(k)]
    for i in range(k):
        val = mp.iv.mpf("0")
        diag = mp.iv.mpf("0")
        if has0:
            val = val - f_iv(alpha_iv[i])
            diag = diag - df_iv(alpha_iv[i])
        if has_pi:
            u_pi = PI_IV - alpha_iv[i]
            val = val + f_iv(u_pi)
            diag = diag - df_iv(u_pi)
        for j in range(k):
            if j == i:
                u_self = alpha_iv[i] + alpha_iv[i]
                val = val - f_iv(u_self)
                diag = diag - mp.iv.mpf("2") * df_iv(u_self)
            else:
                if j > i:
                    u_same = alpha_iv[j] - alpha_iv[i]
                    val = val + f_iv(u_same)
                else:
                    u_same = alpha_iv[i] - alpha_iv[j]
                    val = val - f_iv(u_same)
                fp_same = df_iv(u_same)
                diag = diag - fp_same
                u_mir = alpha_iv[i] + alpha_iv[j]
                val = val - f_iv(u_mir)
                fp_mir = df_iv(u_mir)
                diag = diag - fp_mir
                Jr[i][j] = fp_same - fp_mir
        Fr[i] = val
        Jr[i][i] = diag
    return Fr, Jr


def full_angles_iv(sector, alpha_iv):
    N, k, has0, has_pi = sector_spec(sector)
    out = []
    if has0:
        out.append(mp.iv.mpf("0"))
    out.extend(alpha_iv)
    if has_pi:
        out.append(PI_IV)
    for a in reversed(alpha_iv):
        out.append(TWO_PI_IV - a)
    assert len(out) == N
    return out


def full_hessian_iv(thetas_iv):
    # H_ij = -dF_i/dtheta_j where F_i = sum_{j!=i} f((theta_j - theta_i) mod 2pi)
    # Using strict ordering 0 <= theta_0 < theta_1 < ... < theta_{N-1} < 2pi:
    #   for j > i: d = theta_j - theta_i in (0, 2pi), f'(d) = df_iv(d)
    #   for j < i: d = 2pi - (theta_i - theta_j) in (0, 2pi), and f'(2pi - u) = f'(u) (even!)
    N = len(thetas_iv)
    H = [[mp.iv.mpf("0") for _ in range(N)] for _ in range(N)]
    for i in range(N):
        diag = mp.iv.mpf("0")
        for j in range(N):
            if j == i:
                continue
            u = (thetas_iv[j] - thetas_iv[i]) if j > i else (thetas_iv[i] - thetas_iv[j])
            fp = df_iv(u)
            H[i][j] = -fp
            diag = diag + fp
        H[i][i] = diag
    return H


def interval_ldlt_inertia(A_in):
    """
    Rigorous symmetric interval LDL^T with diagonal pivoting.
    Returns (n_neg, n_pos, min_abs_pivot_mpf). Fails closed if any pivot encloses 0.
    """
    n = len(A_in)
    A = [[A_in[i][j] for j in range(n)] for i in range(n)]
    n_neg = 0
    n_pos = 0
    min_abs_piv = None
    for k in range(n):
        # Pick pivot index p >= k maximizing lower bound on |A[p][p]|
        best_p = k
        best_mag = mp.mpf("-1")
        for p in range(k, n):
            lo, hi = iv_lo(A[p][p]), iv_hi(A[p][p])
            if hi < 0:
                mag = -hi
            elif lo > 0:
                mag = lo
            else:
                mag = mp.mpf("0")
            if mag > best_mag:
                best_mag = mag
                best_p = p
        assert best_mag > 0, f"Interval LDL^T pivot encloses 0 at step {k}: [{iv_lo(A[best_p][best_p])}, {iv_hi(A[best_p][best_p])}]"
        if best_p != k:
            A[k], A[best_p] = A[best_p], A[k]
            for r in range(n):
                A[r][k], A[r][best_p] = A[r][best_p], A[r][k]
        piv = A[k][k]
        if iv_hi(piv) < 0:
            n_neg += 1
        elif iv_lo(piv) > 0:
            n_pos += 1
        else:
            raise AssertionError("Pivot encloses 0")
        if min_abs_piv is None or best_mag < min_abs_piv:
            min_abs_piv = best_mag
        # Schur complement update on trailing submatrix
        for i in range(k + 1, n):
            lik = A[i][k] / piv
            for j in range(i, n):
                val = A[i][j] - lik * A[j][k]
                A[i][j] = val
                A[j][i] = val
    return n_neg, n_pos, min_abs_piv


def exact_det_int(mat):
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    total = 0
    for c in range(n):
        sub = [[mat[r][k] for k in range(n) if k != c] for r in range(1, n)]
        total += (1 if c % 2 == 0 else -1) * mat[0][c] * exact_det_int(sub)
    return total


def cyclic_gaps_iv(thetas_iv):
    N = len(thetas_iv)
    gaps = []
    for i in range(N - 1):
        gaps.append(thetas_iv[i + 1] - thetas_iv[i])
    gaps.append(TWO_PI_IV - thetas_iv[-1] + thetas_iv[0])
    # Ensure every gap is strictly positive
    for g in gaps:
        assert iv_lo(g) > 0, f"Non-positive gap: [{iv_lo(g)}, {iv_hi(g)}]"
    return gaps


def o2_interval_gap(gaps_a, gaps_b):
    """
    Rigorous lower bound on the O(2) L_inf distance between two cyclic gap vectors
    over all 2*N dihedral symmetries (N rotations x 2 reflections).
    """
    N = len(gaps_a)
    min_dihedral_dist = None
    for shift in range(N):
        rot = gaps_b[shift:] + gaps_b[:shift]
        for cand in (rot, list(reversed(rot))):
            # L_inf distance lower bound = max_i dist_interval(gaps_a[i], cand[i])
            max_coord = mp.mpf("0")
            for ga, gb in zip(gaps_a, cand):
                if iv_hi(ga) < iv_lo(gb):
                    d = iv_lo(gb - ga)
                elif iv_hi(gb) < iv_lo(ga):
                    d = iv_lo(ga - gb)
                else:
                    d = mp.mpf("0")
                if d > max_coord:
                    max_coord = d
            if min_dihedral_dist is None or max_coord < min_dihedral_dist:
                min_dihedral_dist = max_coord
    return min_dihedral_dist


def main():
    base = Path(__file__).resolve().parent
    vxl_path = base / "coorbital_1plusN_problem14.vxl"
    wit_path = base / "coorbital_1plusN_problem14.witness.v1.json"
    raw_wit = wit_path.read_text().strip()

    # 1. Verify SHA-256 hashes
    key = ',"witness_sha256":"'
    idx = raw_wit.rfind(key)
    assert idx != -1
    claimed_w = raw_wit[idx + len(key) : -2]
    actual_w = hashlib.sha256((raw_wit[:idx] + "}").encode("utf-8")).hexdigest()
    assert claimed_w == actual_w
    wit = json.loads(raw_wit)
    actual_src = hashlib.sha256(vxl_path.read_bytes()).hexdigest()
    assert wit["source_sha256"] == actual_src

    krawczyk_steps = [s for s in wit["steps"] if s["rule"] == "KrawczykRootWitness"]
    sylvester_steps = {s["id"]: s for s in wit["steps"] if s["rule"] == "ExactIntegerSylvesterPSD"}
    assert len(krawczyk_steps) == 11
    assert len(sylvester_steps) == 7

    by_N = {6: [], 7: [], 8: []}
    results = []
    max_contraction = mp.mpf("0")
    min_gershgorin_margin = None

    for step in krawczyk_steps:
        sid = step["id"]
        name = sid.replace("_krawczyk", "")
        sector = name.split("_")[-1]
        N, k, _, _ = sector_spec(sector)
        assert step["n"] == k

        m_iv = [mp.iv.mpf(repr(v)) for v in step["m"]]
        X_iv = [mp.iv.mpf([repr(lo), repr(hi)]) for lo, hi in step["X"]]
        Y_iv = [[mp.iv.mpf(repr(v)) for v in row] for row in step["Y"]]

        # 2. Krawczyk contraction in 60-digit mpmath.iv
        fm, _ = reduced_F_J_iv(sector, m_iv)
        _, JX = reduced_F_J_iv(sector, X_iv)
        step_max_ratio = mp.mpf("0")
        for i in range(k):
            y_fm = mp.iv.mpf("0")
            for c in range(k):
                y_fm = y_fm + Y_iv[i][c] * fm[c]
            rem = mp.iv.mpf("0")
            for j in range(k):
                yj = mp.iv.mpf("0")
                for c in range(k):
                    yj = yj + Y_iv[i][c] * JX[c][j]
                iyj = (mp.iv.mpf("1") - yj) if i == j else (-yj)
                rem = rem + iyj * (X_iv[j] - m_iv[j])
            Ki = m_iv[i] - y_fm + rem
            assert iv_lo(Ki) > iv_lo(X_iv[i]) and iv_hi(Ki) < iv_hi(X_iv[i]), f"Krawczyk failed for {name} dim {i}"
            ratio = (iv_hi(Ki) - iv_lo(Ki)) / (iv_hi(X_iv[i]) - iv_lo(X_iv[i]))
            if ratio > step_max_ratio:
                step_max_ratio = ratio
            if ratio > max_contraction:
                max_contraction = ratio

        # 3. Collect cyclic gaps for O(2) distinctness check
        thetas_iv = full_angles_iv(sector, X_iv)
        gaps = cyclic_gaps_iv(thetas_iv)
        by_N[N].append((name, gaps))

        # 4. If Sylvester PSD witness exists for this config, verify uniform Gershgorin + exact integer minors
        syl_id = f"{name}_neg_hess_sylvester_psd"
        syl_verified = False
        syl_margin = None
        if syl_id in sylvester_steps:
            M_int = [[int(v) for v in row] for row in sylvester_steps[syl_id]["M"]]
            assert len(M_int) == k
            for i in range(k):
                for j in range(k):
                    assert M_int[i][j] == M_int[j][i]
            minors = [exact_det_int([[M_int[r][c] for c in range(m_sz)] for r in range(m_sz)]) for m_sz in range(1, k + 1)]
            assert all(d > 0 for d in minors), f"Sylvester minor <= 0 for {name}: {minors}"
            # -H_red(X) = 2 * JX (symmetrized)
            SCALE = mp.iv.mpf("10000")
            row_min = None
            for i in range(k):
                S_ii = mp.iv.mpf("2") * JX[i][i]
                diag_diff = S_ii - mp.iv.mpf(str(M_int[i][i])) / SCALE
                off_sum = mp.iv.mpf("0")
                for j in range(k):
                    if j == i:
                        continue
                    S_ij = JX[i][j] + JX[j][i]  # 0.5 * (2*JX_ij + 2*JX_ji)
                    off_sum = off_sum + abs(S_ij - mp.iv.mpf(str(M_int[i][j])) / SCALE)
                margin_mp = iv_lo(diag_diff - off_sum)
                assert margin_mp > 0, f"Uniform PSD Gershgorin margin failed for {name} row {i}: {margin_mp}"
                if row_min is None or margin_mp < row_min:
                    row_min = margin_mp
            syl_verified = True
            syl_margin = float(row_min)
            if min_gershgorin_margin is None or row_min < min_gershgorin_margin:
                min_gershgorin_margin = row_min

        # 5. Rigorous full (N-1)x(N-1) tangent-space Hessian inertia via interval LDL^T
        H_full = full_hessian_iv(thetas_iv)
        # Basis Q for 1^perp: columns e_r - e_{N-1} for r = 0..N-2
        # (Q^T H Q)_{r, c} = H[r][c] - H[r][N-1] - H[N-1][c] + H[N-1][N-1]
        H_tan = [
            [
                H_full[r][c] - H_full[r][N - 1] - H_full[N - 1][c] + H_full[N - 1][N - 1]
                for c in range(N - 1)
            ]
            for r in range(N - 1)
        ]
        n_neg, n_pos, min_piv = interval_ldlt_inertia(H_tan)
        assert n_neg + n_pos == N - 1

        results.append({
            "name": name,
            "N": N,
            "sector": sector,
            "k": k,
            "krawczyk_ratio": float(step_max_ratio),
            "full_tangent_inertia_certified": [n_neg, n_pos],
            "ldlt_min_abs_pivot": float(min_piv),
            "reduced_neg_hess_sylvester_lean4": syl_verified,
            "uniform_psd_gershgorin_margin": syl_margin,
        })

    # Verify pairwise O(2) distinctness within each N
    o2_min_gaps = {}
    for N, items in by_N.items():
        min_g = None
        for a in range(len(items)):
            for b in range(a + 1, len(items)):
                d = o2_interval_gap(items[a][1], items[b][1])
                assert d > 0, f"O(2) overlap for N={N}: {items[a][0]} vs {items[b][0]}"
                if min_g is None or d < min_g:
                    min_g = d
        o2_min_gaps[str(N)] = float(min_g)

    receipt = {
        "oracle": "mpmath.iv (dps=60) + exact Python int + rigorous interval LDL^T inertia (ZERO float64 proof leaks)",
        "valid": True,
        "source_sha256": actual_src,
        "witness_sha256": actual_w,
        "certified_classes_by_N": {"6": len(by_N[6]), "7": len(by_N[7]), "8": len(by_N[8])},
        "total_equilibria_certified": len(results),
        "sylvester_psd_uniform_certified": len(sylvester_steps),
        "max_krawczyk_contraction_ratio": float(max_contraction),
        "min_o2_dihedral_gap_rad_by_N": o2_min_gaps,
        "min_uniform_psd_gershgorin_margin": float(min_gershgorin_margin),
        "configurations": results,
    }
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
