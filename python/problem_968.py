"""Problem 968: Sum over 100 pseudorandom bound vectors of a weighted count of quintuples with pairwise-sum bounds.
Approach: For fixed bounds X the sum is over integer points of a 5-dimensional polytope (v_i >= 0, v_i + v_j <= X_ij) weighted by 2^a 3^b 5^c 7^d 11^e. By Brion's theorem this equals a sum over vertices of the polytope; perturbing every right-hand side by a tiny generic positive amount makes every vertex simple without changing the integer points, and each vertex then contributes an explicit term: a product of prime powers at the (possibly half-integral) vertex and its parallelepiped translates, divided by factors (1 - prime powers) from the primitive integer ray generators of the tangent cone. The 1548 possible active-constraint sets are precomputed once and tested for all instances with NumPy.
Answer: 885362394
Link: https://projecteuler.net/problem=968
"""
import random
from itertools import combinations, product

import numpy as np

MOD = 10**9 + 7
BASES = (2, 3, 5, 7, 11)
PAIRS = [(i, j) for i in range(5) for j in range(i + 1, 5)]


def _constraint_rows():
    rows = []
    for i in range(5):
        row = [0] * 5
        row[i] = -1
        rows.append(row)
    for i, j in PAIRS:
        row = [0] * 5
        row[i] = 1
        row[j] = 1
        rows.append(row)
    return rows


def _precompute_subsets():
    rows = _constraint_rows()
    rng = random.Random(20261222)
    eta = [rng.randint(1, 10**6) for _ in range(15)]
    subsets = []
    for sub in combinations(range(15), 5):
        a_mat = np.array([rows[i] for i in sub], dtype=float)
        try:
            inv = np.linalg.inv(a_mat)
        except np.linalg.LinAlgError:
            continue
        m_mat = np.rint(2 * inv).astype(int)
        # Verify exactly that M = 2 A^{-1} (entries are integers).
        a_int = np.array([rows[i] for i in sub], dtype=int)
        if not np.array_equal(a_int @ m_mat, 2 * np.eye(5, dtype=int)):
            continue
        # u = A^{-1} eta_sub = M eta_sub / 2; a tight constraint r not in
        # the active set excludes this vertex of the perturbed polytope
        # when row_r . u > eta_r.
        eta_sub = [eta[i] for i in sub]
        u2 = [sum(int(m_mat[i, j]) * eta_sub[j] for j in range(5)) for i in range(5)]
        viol = 0
        for r in range(15):
            if r in sub:
                continue
            lhs2 = sum(rows[r][i] * u2[i] for i in range(5))
            if lhs2 > 2 * eta[r]:
                viol |= 1 << r
            elif lhs2 == 2 * eta[r]:
                raise AssertionError("perturbation is not generic")
        # Ray k of the tangent cone is -A^{-1} e_k = -(M e_k)/2. Its
        # primitive integer multiple is s_k times that, s_k in {1, 2}.
        scales = []
        coeff = 1
        for k in range(5):
            s_k = 1 if all(m_mat[i, k] % 2 == 0 for i in range(5)) else 2
            scales.append(s_k)
            val = 1
            for i in range(5):
                val = val * pow(BASES[i], -s_k * int(m_mat[i, k]) // 2, MOD) % MOD
            coeff = coeff * pow(1 - val, MOD - 2, MOD) % MOD
        offsets = []
        for m_vec in product(*[range(s) for s in scales]):
            offsets.append(
                tuple(
                    -sum(int(m_mat[i, k]) * m_vec[k] for k in range(5))
                    for i in range(5)
                )
            )
        subsets.append((sub, m_mat, viol, coeff, offsets))
    return subsets


_SUBSETS = None


def polytope_sum(bounds):
    """Sum of 2^a 3^b 5^c 7^d 11^e over quintuples with pairwise sums
    bounded by `bounds` (10 values, in PAIRS order), modulo MOD."""
    global _SUBSETS
    if _SUBSETS is None:
        _SUBSETS = _precompute_subsets()
    subsets = _SUBSETS
    b_vec = np.array([0] * 5 + list(bounds), dtype=np.int64)
    m_array = np.array([s[1] for s in subsets], dtype=np.int64)
    sub_array = np.array([s[0] for s in subsets], dtype=int)
    # num = 2 * vertex coordinates for every candidate active set.
    num = np.einsum("sij,sj->si", m_array, b_vec[sub_array])
    feasible = np.all(num >= 0, axis=1)
    tight = np.zeros(len(subsets), dtype=np.int64)
    for i in range(5):
        tight |= (num[:, i] == 0).astype(np.int64) << i
    for t, (i, j) in enumerate(PAIRS):
        pair_sum = num[:, i] + num[:, j]
        feasible &= pair_sum <= 2 * bounds[t]
        tight |= (pair_sum == 2 * bounds[t]).astype(np.int64) << (5 + t)
    viol = np.array([s[2] for s in subsets], dtype=np.int64)
    selected = np.nonzero(feasible & ((tight & viol) == 0))[0]
    total = 0
    for idx in selected:
        _sub, _m, _viol, coeff, offsets = subsets[idx]
        vertex2 = num[idx]
        for off in offsets:
            e = [int(vertex2[i]) + off[i] for i in range(5)]
            if any(v & 1 for v in e):
                continue
            term = coeff
            for i in range(5):
                term = term * pow(BASES[i], e[i] // 2, MOD) % MOD
            total = (total + term) % MOD
    return total


def solve():
    sequence = [1, 7]
    while len(sequence) < 1000:
        sequence.append((7 * sequence[-1] + sequence[-2] ** 2) % MOD)
    total = 0
    for n in range(100):
        total = (total + polytope_sum(sequence[10 * n : 10 * n + 10])) % MOD
    return total


if __name__ == "__main__":
    print(solve())
