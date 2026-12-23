"""Problem 1023: Number of commuting tuples (s_1,...,s_8) with s_i^i = id on 10^6 points, modulo 10^9+7.
Approach: The tuple is an action of G = C_1 x ... x C_8.  Orbits correspond
to subgroups H of G; an orbit of size d can be formed on a labelled set in
(d-1)! * h_d ways, where h_d is the number of subgroups of index d.  Hence
the exponential generating function is exp(sum_d h_d x^d/d), giving
n f_n = sum_d h_d f_{n-d} for f_n = T_n/n!.  Subgroup counts factor over
the Sylow subgroups C_2xC_4xC_2xC_8, C_3xC_3, C_5 and C_7, enumerated by
closure under adding generators.  The recurrence to n=10^6 (96 divisors d)
is evaluated in embedded C.  It gives I(8,2)=16.
Answer: 953974477
Link: https://projecteuler.net/problem=1023
"""
import itertools
import pathlib
import subprocess
import tempfile
from collections import Counter, deque

MOD = 10**9 + 7

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
static const long long MOD = 1000000007LL;
int main(void) {
    int N;
    if (scanf("%d", &N) != 1) return 1;
    int ds[128];
    long long hs[128];
    int nd = 0, d;
    long long hv;
    while (scanf("%d %lld", &d, &hv) == 2) {
        ds[nd] = d;
        hs[nd] = hv;
        nd++;
    }
    long long *f = malloc((N + 1) * sizeof(long long));
    long long *inv = malloc((N + 2) * sizeof(long long));
    f[0] = 1;
    inv[1] = 1;
    for (int i = 2; i <= N; i++) inv[i] = MOD - (MOD / i) * inv[MOD % i] % MOD;
    for (int n = 1; n <= N; n++) {
        long long s = 0;
        for (int i = 0; i < nd && ds[i] <= n; i++) {
            s += hs[i] * f[n - ds[i]];
            if (s > (1LL << 62)) s %= MOD;
        }
        f[n] = (s % MOD) * inv[n] % MOD;
    }
    long long fact = 1;
    for (int i = 2; i <= N; i++) fact = fact * i % MOD;
    printf("%lld\n", fact * f[N] % MOD);
    return 0;
}
"""


def subgroup_counts(moduli):
    """Counter of subgroup orders of the abelian group prod Z/moduli."""
    elems = list(itertools.product(*[range(m) for m in moduli]))
    index = {e: i for i, e in enumerate(elems)}
    add = [
        [
            index[tuple((a[k] + b[k]) % moduli[k] for k in range(len(moduli)))]
            for b in elems
        ]
        for a in elems
    ]
    start = 1 << index[tuple([0] * len(moduli))]
    seen = {start}
    queue = deque([start])
    while queue:
        H = queue.popleft()
        members = [i for i in range(len(elems)) if H >> i & 1]
        for g in range(len(elems)):
            if H >> g & 1:
                continue
            new = H
            cur = members
            while True:
                nxt = [add[g][i] for i in cur]
                nxt_mask = 0
                for i in nxt:
                    nxt_mask |= 1 << i
                if nxt_mask & ~new == 0:
                    break
                new |= nxt_mask
                cur = nxt
            if new not in seen:
                seen.add(new)
                queue.append(new)
    return Counter(bin(H).count("1") for H in seen)


def orbit_weights():
    cnt2 = subgroup_counts((2, 4, 2, 8))   # 2-part, order 128
    cnt3 = subgroup_counts((3, 3))          # 3-part, order 9
    # C_5 and C_7 each have exactly one subgroup of each possible order.
    h = {}
    for a in range(8):
        for b in range(3):
            for c in range(2):
                for e in range(2):
                    d = (2**a) * (3**b) * (5**c) * (7**e)
                    h[d] = cnt2[128 // 2**a] * cnt3[9 // 3**b]
    return h


def count_actions(n, h):
    f = [0] * (n + 1)
    f[0] = 1
    for i in range(1, n + 1):
        f[i] = (
            sum(h[d] * f[i - d] for d in sorted(h) if d <= i)
            * pow(i, MOD - 2, MOD)
            % MOD
        )
    fact = 1
    for i in range(2, n + 1):
        fact = fact * i % MOD
    return fact * f[n] % MOD


def solve():
    h = orbit_weights()
    assert count_actions(2, h) == 16
    inp = "1000000\n" + "\n".join(f"{d} {h[d]}" for d in sorted(h)) + "\n"
    with tempfile.TemporaryDirectory() as td:
        src = pathlib.Path(td) / "sol.c"
        exe = pathlib.Path(td) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["cc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.check_output([str(exe)], input=inp.encode())
    return int(out)


if __name__ == "__main__":
    print(solve())
