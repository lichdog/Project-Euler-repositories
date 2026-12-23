"""Problem 926: Total roundness of 10,000,000! over all bases.
Approach: Roundness in base b is the exponent of b dividing n, so summing
over bases counts, for each e>=1, the integers b>=2 with b^e dividing n.
For n=N! with prime exponents E_p, the count for a given e is
prod_p (floor(E_p/e)+1), minus 1 for b=1.  An embedded C helper sieves the
primes up to N, forms the E_p, and evaluates these products for all e;
the e=1 term is tau(N!)-1.
Answer: 40410219
Link: https://projecteuler.net/problem=926
"""
import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
const ll MOD = 1000000007LL;
int main(void) {
    const int N = 10000000;
    char *composite = calloc(N + 1, 1);
    int *primes = malloc((N / 10) * sizeof(int));
    int *exponents = malloc((N / 10) * sizeof(int));
    int nprimes = 0;
    for (int i = 2; i <= N; i++) {
        if (!composite[i]) {
            primes[nprimes++] = i;
            if ((ll)i * i <= N)
                for (ll j = 1LL * i * i; j <= N; j += i) composite[j] = 1;
        }
    }
    ll tau = 1;
    int emax = 0;
    for (int i = 0; i < nprimes; i++) {
        int p = primes[i];
        ll e = 0;
        for (ll pw = p; pw <= N; pw *= p) {
            e += N / pw;
            if (pw > N / p) break;
        }
        exponents[i] = (int)e;
        if (e > emax) emax = (int)e;
        tau = tau * ((e + 1) % MOD) % MOD;
    }
    ll answer = (tau - 1 + MOD) % MOD;
    for (int e = 2; e <= emax; e++) {
        ll prod = 1;
        for (int i = 0; i < nprimes; i++) {
            int ep = exponents[i];
            if (ep < e) break;  /* exponents decrease with p */
            prod = prod * (ep / e + 1) % MOD;
        }
        answer = (answer + prod - 1 + MOD) % MOD;
    }
    printf("%lld\n", answer);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return out.stdout.strip()


if __name__ == "__main__":
    print(solve())
