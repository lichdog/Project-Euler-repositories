"""Problem 939: Count partisan Nim settings with at most 5000 stones where A wins whoever starts.
Approach: A pile of size x is an all-small component of atomic weight x-1 (negated on B's side).
The sum is positive exactly when the total atomic weight is at least 2, or equals 1 with an
odd number of piles.  By symmetry between the sides, counting settings with weight at least 2
reduces to the total number of settings, those of weight 0, and those of weight 1 with an even
number of piles; the latter two are counted by excess over one stone per pile using partition
tables, and the total is a two-colour partition count.  All counting is done modulo
1234567891 in an embedded C helper.
Answer: 246776732
Link: https://projecteuler.net/problem=939
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const long long MOD = 1234567891LL;
static long long modnorm(long long x) { x %= MOD; if (x < 0) x += MOD; return x; }

int main(int argc, char **argv) {
    int N = atoi(argv[1]);
    int Pmax = N / 2 + 1;
    /* p_exact[k][P]: partitions of P into exactly k positive parts */
    long long *pe = calloc((size_t)(Pmax + 1) * (Pmax + 1), sizeof(long long));
    #define PE(k,P) pe[(size_t)(k) * (Pmax + 1) + (P)]
    PE(0,0) = 1;
    for (int k = 1; k <= Pmax; k++) {
        for (int P = 1; P <= Pmax; P++) {
            long long v = PE(k-1, P-1);
            if (P - k >= 0) v += PE(k, P-k);
            PE(k,P) = v % MOD;
        }
    }
    /* For excess P and pile count a:
       T_P[a] = sum_{k<=min(a,P)} PE(k,P)
       S_P[a] = sum_{k<=min(a,P)} PE(k,P) (-1)^(a-k)   (even-minus-odd ones) */
    long long *Tval = malloc((N + 2) * sizeof(long long));
    long long *Sval = malloc((N + 2) * sizeof(long long));
    long long *Tpref = malloc((N + 2) * sizeof(long long));
    long long *Spref = malloc((N + 2) * sizeof(long long));
    long long *Tval2 = malloc((N + 2) * sizeof(long long));
    long long *Sval2 = malloc((N + 2) * sizeof(long long));
    long long *Tpref2 = malloc((N + 2) * sizeof(long long));
    long long *Spref2 = malloc((N + 2) * sizeof(long long));

    /* fill arrays for excess P, a=0..L */
    #define FILL(P,L,Tv,Sv,Tp,Sp) do { \
        long long cumT = 0; \
        long long alt = 0; /* sum_{k<=a} PE(k,P)(-1)^k */ \
        for (int a = 0; a <= (L); a++) { \
            if (a <= (P)) { \
                cumT = (cumT + PE(a,P)) % MOD; \
                alt = modnorm(alt + ((a & 1) ? -PE(a,P) : PE(a,P))); \
            } \
            Tv[a] = cumT; \
            Sv[a] = (a & 1) ? modnorm(-alt) : alt; \
            Tp[a] = (Tv[a] + (a ? Tp[a-1] : 0)) % MOD; \
            Sp[a] = modnorm(Sv[a] + (a ? Sp[a-1] : 0)); \
        } \
    } while (0)

    /* C0: weight 0, i.e. equal excess P on both sides, a+b <= N-2P */
    long long C0 = 0;
    for (int P = 0; 2 * P <= N; P++) {
        int L = N - 2 * P;
        FILL(P, L, Tval, Sval, Tpref, Spref);
        __int128 acc = 0;
        for (int a = 0; a <= L; a++)
            acc += (__int128)Tval[a] * Tpref[L - a];
        C0 = (C0 + (long long)(acc % MOD)) % MOD;
    }
    /* C1_even: weight 1 (excess P vs P-1) and even total pile count a+b.
       E = (total - C0)/2 - C1_even. */
    long long C1even = 0;
    long long inv2 = (MOD + 1) / 2;
    for (int P = 1; 2 * P - 1 <= N; P++) {
        int L = N + 1 - 2 * P;
        FILL(P, L, Tval, Sval, Tpref, Spref);
        FILL(P - 1, L, Tval2, Sval2, Tpref2, Spref2);
        /* parity prefix sums of Tval2: Spref2 reused as even-parity prefix,
           and Sval2 array reused below via a second pass */
        long long run_even = 0, run_odd = 0;
        for (int b = 0; b <= L; b++) {
            if (b & 1) run_odd = (run_odd + Tval2[b]) % MOD;
            else run_even = (run_even + Tval2[b]) % MOD;
            Spref2[b] = run_even;
            Sval2[b] = run_odd;
        }
        __int128 acc = 0;
        for (int a = 0; a <= L; a++) {
            long long pref = (a & 1) ? Sval2[L - a] : Spref2[L - a];
            acc += (__int128)Tval[a] * pref;
        }
        C1even = (C1even + (long long)(acc % MOD)) % MOD;
    }
    /* total settings: two-colour partitions of s<=N */
    long long *f = calloc(N + 1, sizeof(long long));
    f[0] = 1;
    for (int i = 1; i <= N; i++) {
        for (int colour = 0; colour < 2; colour++) {
            for (int s = i; s <= N; s++) {
                f[s] += f[s - i];
                if (f[s] >= (1LL << 62)) f[s] %= MOD;
            }
        }
        for (int s = 0; s <= N; s++) f[s] %= MOD;
    }
    long long total = 0;
    for (int s = 0; s <= N; s++) total = (total + f[s]) % MOD;
    long long ans = modnorm((total - C0) * inv2 % MOD - C1even);
    printf("%lld\n", ans);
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
        out = subprocess.run([exe, "5000"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())
