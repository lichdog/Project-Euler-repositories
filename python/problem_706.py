"""Count digit strings whose number of substrings divisible by 3 is a multiple of 3.

https://projecteuler.net/problem=706

A substring is divisible by 3 exactly when the prefix digit sums at its
two ends agree modulo 3.  If c_r counts prefixes (including the empty
prefix) with sum r mod 3, the substring count is sum_r C(c_r, 2), which
modulo 3 equals the number of r with c_r = 2 mod 3.  So only the c_r
modulo 3 and the current prefix sum matter: 27 states.  The transition
for appending a digit is exponentiated as a 27x27 matrix modulo
1,000,000,007; the first digit is nonzero, so its residues are equally
likely (three digits each), while later digits have residue counts
4, 3, 3.

Answer: 884837055
"""

MOD = 1_000_000_007


def transition_matrix():
    # State index: (c0 mod 3, c1 mod 3, current prefix sum mod 3);
    # c2 mod 3 is recovered from the total number of prefixes, but the
    # transition only needs to know which counter increments, and the
    # accepting test is applied with the known digit length.
    size = 27
    mat = [[0] * size for _ in range(size)]
    digit_counts = (4, 3, 3)  # residues 0, 1, 2 among digits 0..9
    for c0 in range(3):
        for c1 in range(3):
            for cur in range(3):
                src = (c0 * 3 + c1) * 3 + cur
                for residue, ways in enumerate(digit_counts):
                    nxt = (cur + residue) % 3
                    nc0, nc1 = c0, c1
                    if nxt == 0:
                        nc0 = (c0 + 1) % 3
                    elif nxt == 1:
                        nc1 = (c1 + 1) % 3
                    dst = (nc0 * 3 + nc1) * 3 + nxt
                    mat[dst][src] = (mat[dst][src] + ways) % MOD
    return mat


def mat_mul(a, b):
    size = len(a)
    out = [[0] * size for _ in range(size)]
    for i in range(size):
        ai = a[i]
        oi = out[i]
        for k in range(size):
            aik = ai[k]
            if aik:
                bk = b[k]
                for j in range(size):
                    oi[j] = (oi[j] + aik * bk[j]) % MOD
    return out


def mat_vec_mul(a, v):
    return [sum(row[j] * v[j] for j in range(len(v))) % MOD for row in a]


def F(d):
    # Initial state before any digit: c0 = 1, c1 = c2 = 0, current = 0.
    # First digit (nonzero): residues 0, 1, 2 with three digits each.
    vec = [0] * 27
    for residue in range(3):
        c0 = (1 + (1 if residue == 0 else 0)) % 3
        c1 = 1 if residue == 1 else 0
        vec[(c0 * 3 + c1) * 3 + residue] += 3
    if d > 1:
        mat = transition_matrix()
        exp = d - 1
        while exp:
            if exp & 1:
                vec = mat_vec_mul(mat, vec)
            exp >>= 1
            if exp:
                mat = mat_mul(mat, mat)
    total_prefixes = d + 1
    answer = 0
    for c0 in range(3):
        for c1 in range(3):
            c2 = (total_prefixes - c0 - c1) % 3
            # C(c, 2) mod 3 is 1 exactly when c = 2 mod 3.
            bad = sum(1 for c in (c0, c1, c2) if c == 2)
            if bad % 3 == 0:
                for cur in range(3):
                    answer = (answer + vec[(c0 * 3 + c1) * 3 + cur]) % MOD
    return answer


def solve():
    assert F(2) == 30
    assert F(6) == 290898
    return F(10**5)


if __name__ == "__main__":
    print(solve())
