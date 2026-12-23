"""Distinct rows and columns: minimum complexity by number of ones.

https://projecteuler.net/problem=782

Approach: complexity 1 occurs only for k = 0 and k = n^2.  Complexity 2
occurs exactly for k in {a^2, n^2-a^2, 2a(n-a), a^2+(n-a)^2}.  A matrix
of complexity at most 3 is described by a 3x3 binary type matrix T and
row/column type counts; analysing the possible types shows that, apart
from the complexity-2 values, complexity 3 is achievable exactly for k
of one of these forms (and complements n^2-k):
  * a product xy with 0 <= x, y <= n (outer product),
  * a quadratic form sum_{r,c} T_{rc} x_r x_c with T symmetric binary
    and x_1+x_2+x_3 = n (block constructions),
  * xy+yz+zx with x+y+z = n (cyclic block construction).
Every remaining k has complexity 4: a Ferrers diagram with x full rows
of length x or x+1 plus one partial row has at most 4 distinct row/column
strings and realises every k.  So with S2 the complexity-2 set and M the
number of k not reachable by the forms above,
    C(n) = 3(n^2+1) - |S2| - 2 + M.
The reachable set (size n^2+1 = 10^8) is marked by an embedded C helper:
products by a double loop, quadratic forms over all partitions x+y+z=n.

Answer: 318313204
"""

import itertools
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc, char **argv) {
    int n = atoi(argv[1]);
    int nforms = atoi(argv[2]);
    int forms[64][6];
    for (int i = 0; i < nforms; i++)
        for (int j = 0; j < 6; j++) if (scanf("%d", &forms[i][j]) != 1) return 1;
    long long n2 = (long long)n * n;
    unsigned char *reach = calloc(n2 + 1, 1);
    for (int x = 0; x <= n; x++) {
        for (int y = 0; y <= n; y++) {
            long long k = (long long)x * y;
            reach[k] = 1;
            reach[n2 - k] = 1;
        }
    }
    for (int x = 0; x <= n; x++) {
        for (int y = 0; y <= n - x; y++) {
            int z = n - x - y;
            long long mon[6] = {(long long)x*x, (long long)y*y, (long long)z*z,
                                (long long)x*y, (long long)y*z, (long long)z*x};
            for (int i = 0; i < nforms; i++) {
                long long q = 0;
                for (int j = 0; j < 6; j++) q += forms[i][j] * mon[j];
                reach[q] = 1;
                reach[n2 - q] = 1;
            }
        }
    }
    long long missing = 0;
    for (long long k = 0; k <= n2; k++) if (!reach[k]) missing++;
    printf("%lld\n", missing);
    return 0;
}
"""


def quadratic_forms():
    """Coefficient tuples (a,b,c,d,e,f) for a x^2+b y^2+c z^2+d xy+e yz+f zx,
    one per symmetric binary T up to permuting variables and complementing,
    plus the cyclic form xy+yz+zx."""
    forms = set()
    for mask in range(64):
        # symmetric T: diag bits and off-diagonal bits
        diag = [(mask >> i) & 1 for i in range(3)]
        off = [(mask >> (3 + i)) & 1 for i in range(3)]  # T01, T12, T20
        coeff = (diag[0], diag[1], diag[2], 2 * off[0], 2 * off[1], 2 * off[2])
        # canonical under permutations of (x, y, z)
        variants = []
        for perm in itertools.permutations(range(3)):
            # new variable i is old perm[i]; diag and edges follow
            d = [coeff[perm[i]] for i in range(3)]
            edges = {(0, 1): coeff[3], (1, 2): coeff[4], (2, 0): coeff[5]}
            e = []
            for a, b in [(0, 1), (1, 2), (2, 0)]:
                key = tuple(sorted((perm[a], perm[b])))
                # edge (2,0) is stored as (2,0) not (0,2)
                if key == (0, 2):
                    key = (2, 0)
                e.append(edges[key])
            variants.append(tuple(d + e))
        canon = min(variants)
        complement = tuple([1 - canon[i] for i in range(3)]
                           + [2 - canon[i] for i in range(3, 6)])
        # canonical form of complement
        comp_variants = []
        for perm in itertools.permutations(range(3)):
            d = [complement[perm[i]] for i in range(3)]
            edges = {(0, 1): complement[3], (1, 2): complement[4],
                     (2, 0): complement[5]}
            e = []
            for a, b in [(0, 1), (1, 2), (2, 0)]:
                key = tuple(sorted((perm[a], perm[b])))
                if key == (0, 2):
                    key = (2, 0)
                e.append(edges[key])
            comp_variants.append(tuple(d + e))
        comp_canon = min(comp_variants)
        forms.add(min(canon, comp_canon))
    forms.add((0, 0, 0, 1, 1, 1))  # xy+yz+zx
    # Drop forms already covered by products or their complements:
    # 0, 2zx, 2z(x+y), z^2 and z^2+2z(x+y) (complement is a square).
    redundant = {(0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 2),
                 (0, 0, 0, 0, 2, 2), (0, 0, 1, 0, 0, 0),
                 (0, 0, 1, 0, 2, 2)}
    return sorted(forms - redundant)


def missing_count(n: int) -> int:
    forms = quadratic_forms()
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "mark.c")
        exe = os.path.join(td, "mark")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O2", src, "-o", exe], check=True)
        data = " ".join(str(v) for form in forms for v in form)
        out = subprocess.run(
            [exe, str(n), str(len(forms))],
            input=data, capture_output=True, text=True, check=True,
        )
        return int(out.stdout.strip())


def C(n: int) -> int:
    s2 = set()
    for a in range(n + 1):
        s2.add(a * a)
        s2.add(n * n - a * a)
        s2.add(2 * a * (n - a))
        s2.add(a * a + (n - a) * (n - a))
    return 3 * (n * n + 1) - len(s2) - 2 + missing_count(n)


def solve() -> int:
    ans = C(10**4)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
