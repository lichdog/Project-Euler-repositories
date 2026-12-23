"""Problem 688: Piles of Plates.
https://projecteuler.net/problem=688
Approach: The smallest pile in a partition of n into k distinct parts is at
least m exactly when k*m + k(k-1)/2 <= n. Swapping the order of summation,
S(N) = sum_{k,m>=1} max(0, N+1 - k*m - k(k-1)/2). For fixed k the inner sum
over m is an arithmetic series with M = floor((N - k(k-1)/2) / k) terms;
k runs to about sqrt(2N) ~ 1.4e8, so the loop runs in a compiled helper
with 128-bit intermediate arithmetic modulo 1,000,000,007.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
typedef long long ll;
const ll MOD = 1000000007LL;
int main(int argc, char **argv){
    ll N = atoll(argv[1]);
    __int128 total = 0;
    for(ll k = 1;; k++){
        __int128 tri = (__int128)k * (k - 1) / 2;
        if(tri + k > N) break;
        ll M = (ll)((N - tri) / k);
        /* sum_{m=1..M} (N+1 - tri - k*m) */
        __int128 inner = (__int128)M * (N + 1 - tri)
                       - (__int128)k * M * (M + 1) / 2;
        total += inner % MOD;
        if(total >= (__int128)1 << 120) total %= MOD;
    }
    printf("%lld\n", (ll)(total % MOD));
    return 0;
}
"""


def solve(n=10**16):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "piles.c")
        binary = os.path.join(tmp, "piles")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(n)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())
