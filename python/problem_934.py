"""Problem 934: Sum of unlucky primes u(n) for n up to 10^17.
Approach: u(n)>=K exactly when n mod p is a multiple of 7 for every prime p<K.  For K<=47
these residue conditions are counted by enumerating CRT combinations of the allowed residues.
The same enumeration for K=47 lists the roughly seven million candidates with u(n)>=47
explicitly, and their exact u values are then tested directly.  The sum is assembled from
the counts A(K)=#{n:u(n)>=K} using the gaps between successive primes.
Answer: 292137809490441370
Link: https://projecteuler.net/problem=934
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static long long Nglob;
static int primes[10000];
static int nprimes;
static long long A_of_K[10000]; /* indexed by prime value for small primes */
static long long dist_u[10000]; /* counts by exact u value, for u>=47 candidates */

/* DFS over primes < K, maintaining residue r modulo M (product of primes so far).
   At a leaf, either count numbers <=N in the residue class (mode 0) or
   enumerate them and compute exact u (mode 1, used for K=47). */
static int Kglob;
static int mode_glob;
static long long leaf_count;

static int compute_u(long long n) {
    for (int i = 0; i < nprimes; i++) {
        int p = primes[i];
        if (p < 47) continue;
        if ((n % p) % 7 != 0) return p;
    }
    return -1;
}

static void dfs(int idx, long long r, long long M) {
    int p = primes[idx];
    if (p >= Kglob) {
        if (mode_glob == 0) {
            if (r == 0) leaf_count += Nglob / M;
            else if (r <= Nglob) leaf_count += (Nglob - r) / M + 1;
        } else {
            long long start = (r == 0 ? M : r);
            for (long long n = start; n <= Nglob; n += M) {
                int u = compute_u(n);
                if (u < 0 || u >= 10000) { fprintf(stderr, "u out of range\n"); exit(1); }
                dist_u[u]++;
                leaf_count++;
            }
        }
        return;
    }
    /* residues s mod p that are multiples of 7 */
    long long Minv_mod_p = 0;
    {
        long long a = ((M % p) + p) % p;
        for (long long t = 1; t < p; t++) if (a * t % p == 1) { Minv_mod_p = t; break; }
    }
    for (int s = 0; s < p; s += 7) {
        long long t = ((s - r) % p + p) % p;
        t = t * Minv_mod_p % p;
        __int128 nr = (__int128)r + (__int128)M * t;
        __int128 nM = (__int128)M * p;
        dfs(idx + 1, (long long)nr, (long long)nM);
    }
}

int main(int argc, char **argv) {
    Nglob = atoll(argv[1]);
    /* sieve primes up to 10000 */
    static char comp[10001];
    for (int i = 2; i <= 10000; i++) if (!comp[i]) {
        primes[nprimes++] = i;
        if ((long long)i * i <= 10000)
            for (int j = i * i; j <= 10000; j += i) comp[j] = 1;
    }
    /* A(K) for prime K <= 47 */
    for (int i = 0; i < nprimes && primes[i] <= 47; i++) {
        int K = primes[i];
        if (K == 2) { A_of_K[K] = Nglob; continue; }
        Kglob = K; mode_glob = 0; leaf_count = 0;
        dfs(0, 0, 1);
        A_of_K[K] = leaf_count;
    }
    /* candidates with u >= 47 */
    Kglob = 47; mode_glob = 1; leaf_count = 0;
    dfs(0, 0, 1);
    /* A(p) for p > 47 from distribution */
    long long suffix = 0;
    /* suffix counts by prime value: iterate u descending */
    static long long A_big[10000];
    for (int u = 9999; u >= 0; u--) {
        suffix += dist_u[u];
        A_big[u] = suffix;
    }
    __int128 total = (__int128)2 * Nglob;
    int prev = 2;
    for (int i = 0; i < nprimes; i++) {
        int p = primes[i];
        if (p <= 2) continue;
        long long A = (p <= 47) ? A_of_K[p] : A_big[p];
        if (A == 0 && p > 47) {
            /* further primes also have A=0 once p exceeds max u;
               but check: A_big is nonincreasing, so break */
            break;
        }
        total += (__int128)(p - prev) * A;
        prev = p;
    }
    /* print __int128 */
    char buf[64]; int pos = 63; buf[pos] = 0;
    if (total == 0) buf[--pos] = '0';
    while (total > 0) { buf[--pos] = '0' + (int)(total % 10); total /= 10; }
    printf("%s\n", buf + pos);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, "100000000000000000"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())
