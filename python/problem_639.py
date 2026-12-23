"""Problem 639: Summing a multiplicative function, k = 1..50, n = 10^12.
https://projecteuler.net/problem=639
Approach: f_k(i) = rad(i)^k, so the required sum is the summatory functions of the multiplicative f_k, with f_k(p^e) = p^k for
e >= 1, carried together as a vector over k.  A Min_25 sieve in a compiled helper first computes
sum_{p <= v} p^k for all quotient values v = floor(N/i) and k <= 50: the power
sums are carried together as a vector per quotient value, initialised by
Stirling-number formulae for prefix power sums and updated prime by
prime, in parallel over blocks of quotient values whose updates are
independent.  The standard Min_25 recursion over smallest prime factors
then assembles the summatory function modulo 10^9+7.
"""
import os
import subprocess
import tempfile

CPP_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
static const long long MOD = 1000000007LL;
static long long N;
static int Kglob;
static vector<long long> vals;
static long long SqrtN;
static int nv;
static vector<int> primes;
static vector<int> prime_power_sums; /* Sarr rows: sum_{p<=v} p^k */
static vector<vector<int>> prime_powers; /* p^k for primes up to sqrt(N) */

static inline int idx_of(long long x) {
    if (x <= SqrtN) return (int)(x - 1);
    return (int)(nv - N / x);
}

static void min25_rec(long long n, int j, long long *out) {
    for (int kk = 0; kk < Kglob; kk++) out[kk] = 0;
    if (j >= (int)primes.size()) {
        /* Next prime exceeds sqrt(N); only prime cofactors remain, and
           P_k(next_prime - 1) = P_k(sqrt(N)). */
        if (n <= SqrtN) return;
        int *row_n = &prime_power_sums[(size_t)idx_of(n) * Kglob];
        int *row_s = &prime_power_sums[(size_t)(SqrtN - 1) * Kglob];
        for (int kk = 0; kk < Kglob; kk++) {
            long long val = (long long)row_n[kk] - row_s[kk];
            if (val < 0) val += MOD;
            out[kk] = val;
        }
        return;
    }
    if (primes[j] > n) return;
    int *row_n = &prime_power_sums[(size_t)idx_of(n) * Kglob];
    for (int kk = 0; kk < Kglob; kk++) {
        long long val = row_n[kk];
        if (primes[j] > 2)
            val -= prime_power_sums[(size_t)(primes[j] - 2) * Kglob + kk];
        if (val < 0) val += MOD;
        out[kk] = val;
    }
    for (int t = j; t < (int)primes.size(); t++) {
        long long prime = primes[t];
        if (prime * prime > n) break;
        long long pe = prime;
        while (pe <= n / prime) {
            long long sub[50];
            min25_rec(n / pe, t + 1, sub);
            for (int kk = 0; kk < Kglob; kk++) {
                out[kk] = (out[kk] + (long long)prime_powers[t][kk] *
                           ((sub[kk] + 1) % MOD)) % MOD;
            }
            if (pe > n / prime) break;
            pe *= prime;
        }
    }
}

int main(int argc, char **argv) {
    N = atoll(argv[1]);
    int K = atoi(argv[2]);
    Kglob = K;
    SqrtN = sqrtl((long double)N);
    while ((__int128)(SqrtN + 1) * (SqrtN + 1) <= N) SqrtN++;
    while ((__int128)SqrtN * SqrtN > N) SqrtN--;
    /* Distinct quotient values, ascending. */
    for (long long i = 1; i <= N; ) {
        long long q = N / i;
        vals.push_back(q);
        i = N / q + 1;
    }
    reverse(vals.begin(), vals.end());
    nv = (int)vals.size();
    /* Sieve primes up to sqrt(N). */
    vector<bool> comp(SqrtN + 1, false);
    for (long long i = 2; i <= SqrtN; i++) {
        if (!comp[i]) {
            primes.push_back((int)i);
            if (i * i <= SqrtN)
                for (long long j = i * i; j <= SqrtN; j += i) comp[j] = true;
        }
    }
    /* Sarr[idx*K + kk] = sum of i^(kk+1) over i in [2, vals[idx]] with
       no prime factor smaller than the current sieve prime. */
    vector<int> Sarr((size_t)nv * K, 0);
    /* Small quotient values v = 1..sqrt(N): cumulative power sums. */
    {
        vector<long long> cur(K, 0);
        for (long long v = 1; v <= SqrtN; v++) {
            long long pw = v % MOD;
            int *row = &Sarr[(size_t)(v - 1) * K];
            for (int kk = 0; kk < K; kk++) {
                cur[kk] += pw;
                if (cur[kk] >= MOD) cur[kk] -= MOD;
                long long val = cur[kk] - 1;
                if (val < 0) val += MOD;
                row[kk] = (int)val;
                pw = pw * (v % MOD) % MOD;
            }
        }
    }
    /* Large quotient values: prefix power sums via Stirling numbers.
       sum_{t=1}^v t^k = sum_j S(k,j) (v+1)_{j+1} / (j+1). */
    {
        vector<vector<long long>> stir(K + 1, vector<long long>(K + 1, 0));
        stir[0][0] = 1;
        for (int k = 1; k <= K; k++)
            for (int j = 1; j <= k; j++)
                stir[k][j] = (j * stir[k - 1][j] + stir[k - 1][j - 1]) % MOD;
        vector<long long> inv(K + 2);
        inv[1] = 1;
        for (int i = 2; i <= K + 1; i++)
            inv[i] = MOD - MOD / i * inv[MOD % i] % MOD;
        #pragma omp parallel for schedule(static)
        for (int idx = (int)SqrtN; idx < nv; idx++) {
            long long v = vals[idx];
            long long fall = 1;
            long long F[64];
            for (int j = 0; j <= K; j++) {
                fall = fall * ((v + 1 - j) % MOD) % MOD;
                F[j] = fall * inv[j + 1] % MOD;
            }
            int *row = &Sarr[(size_t)idx * K];
            for (int kk = 0; kk < K; kk++) {
                int power = kk + 1;
                long long sum = 0;
                for (int j = 1; j <= power; j++)
                    sum = (sum + stir[power][j] * F[j]) % MOD;
                long long val = sum - 1;
                if (val < 0) val += MOD;
                row[kk] = (int)val;
            }
        }
    }
    /* Phase 1: sieve out composites prime by prime. */
    vector<long long> pk(K), sp(K);
    for (int pi_i = 0; pi_i < (int)primes.size(); pi_i++) {
        long long p = primes[pi_i];
        long long p2 = p * p;
        if (p2 > N) break;
        long long pw = p % MOD;
        for (int kk = 0; kk < K; kk++) {
            pk[kk] = pw;
            pw = pw * (p % MOD) % MOD;
        }
        if (p > 2) {
            int *row_sp = &Sarr[(size_t)(p - 2) * K];
            for (int kk = 0; kk < K; kk++) sp[kk] = row_sp[kk];
        } else {
            fill(sp.begin(), sp.end(), 0);
        }
        int idx_lo = lower_bound(vals.begin(), vals.end(), p2) - vals.begin();
        int idx = nv - 1;
        while (idx >= idx_lo) {
            long long vmax = vals[idx];
            long long vmin_excl = vmax / p;
            int block_lo = upper_bound(vals.begin() + idx_lo,
                                       vals.begin() + idx + 1,
                                       vmin_excl) - vals.begin();
            /* Updates in [block_lo, idx] read rows for w <= vmax/p,
               which lie below block_lo and are not updated in this
               block, so they are independent. */
            bool parallel = (idx - block_lo + 1 > 20000);
            #pragma omp parallel for schedule(static) if(parallel)
            for (int id = block_lo; id <= idx; id++) {
                long long w = vals[id] / p;
                int idxw = idx_of(w);
                int *row = &Sarr[(size_t)id * K];
                int *row_w = &Sarr[(size_t)idxw * K];
                for (int kk = 0; kk < K; kk++) {
                    long long diff = (long long)row_w[kk] - sp[kk];
                    if (diff < 0) diff += MOD;
                    long long sub = pk[kk] * diff % MOD;
                    long long val = (long long)row[kk] - sub;
                    if (val < 0) val += MOD;
                    row[kk] = (int)val;
                }
            }
            idx = block_lo - 1;
        }
    }
    /* Sarr now holds prime power sums sum_{p <= v} p^k per quotient. */
    prime_power_sums = std::move(Sarr);
    /* p^k for small primes, used in the recursion. */
    prime_powers.assign(primes.size(), vector<int>(K, 0));
    for (size_t t = 0; t < primes.size(); t++) {
        long long pw = primes[t] % MOD;
        for (int kk = 0; kk < K; kk++) {
            prime_powers[t][kk] = (int)pw;
            pw = pw * (primes[t] % MOD) % MOD;
        }
    }
    long long out[50];
    min25_rec(N, 0, out);
    long long answer = 0;
    for (int kk = 0; kk < K; kk++) answer = (answer + out[kk] + 1) % MOD;
    printf("%lld\n", answer);
    return 0;
}
"""


def sum_value(n, k):
    """Sum_{j=1}^k S_j(n) modulo 10^9+7."""
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.cpp")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(CPP_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-fopenmp", "-std=c++17",
             "-o", exe, src],
            check=True,
        )
        out = subprocess.run(
            [exe, str(n), str(k)], capture_output=True, text=True, check=True
        )
    return int(out.stdout.strip())


def solve():
    return sum_value(10**12, 50)


if __name__ == "__main__":
    print(solve())
