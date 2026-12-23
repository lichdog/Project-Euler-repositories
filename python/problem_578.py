"""Problem 578: Count integers up to 10^13 whose prime exponents are nonincreasing.
https://projecteuler.net/problem=578
Approach: A memoised recursion chooses the next prime in the support and its
exponent (at most the previous exponent); completions taking no prime up to
sqrt(B) are counted with prime counts pi(B), supplied for all quotients
floor(N/i) by a Min_25 sieve. Squarefree tails with B <= 10^6 are answered
from a precomputed DP table. A compiled helper runs the recursion.
"""
import os
import subprocess
import tempfile

CPP_CODE = r'''

#include <bits/stdc++.h>
using namespace std;
using int64 = long long;
static int64 N;
static int LIM;
static vector<int> primes;
static vector<int> pi_small;
static vector<int64> vals;
static vector<int64> pi_vals;
static inline int64 pi_query(int64 x) {
    if (x < (int64)pi_small.size()) return pi_small[(size_t)x];
    return pi_vals[vals.size() - (size_t)(N / x)];
}
struct Key {
    int idx; int emax; int64 B;
    bool operator==(const Key& o) const { return idx == o.idx && emax == o.emax && B == o.B; }
};
struct KeyHash {
    size_t operator()(Key const& k) const noexcept {
        size_t h = std::hash<int64>{}(k.B * 1000003LL + k.idx);
        h ^= std::hash<int>{}(k.emax + 0x9e3779b9 + (h << 6) + (h >> 2));
        return h;
    }
};
static unordered_map<Key, int64, KeyHash> memo;
static int T;
static int IDX_T;
static vector<uint32_t> table1;
static inline uint32_t F1_table(int idx, int B) {
    return table1[(size_t)idx * (T + 1) + B];
}
// Count completions using primes from idx onward, first taken exponent at
// most emax, product at most B (empty completion included).
static int64 F(int idx, int emax, int64 B) {
    if (B <= 1) return 1;
    if (emax == 1 && B <= T && idx <= IDX_T) return F1_table(idx, (int)B);
    int maxe = 63 - __builtin_clzll((unsigned long long)B);
    if (emax > maxe) emax = maxe;
    int64 low0 = idx > 0 ? primes[idx - 1] : 1;
    if (low0 * low0 >= B) return 1 + max<int64>(0, pi_query(B) - pi_query(low0));
    if (idx >= (int)primes.size())
        return 1 + max<int64>(0, pi_query(B) - pi_query(primes.back()));
    Key key{idx, emax, B};
    auto it = memo.find(key);
    if (it != memo.end()) return it->second;
    int64 result = 0;
    int i = idx;
    while (i < (int)primes.size()) {
        int64 q = primes[i];
        if (q * q > B) break;
        int64 val = B;
        for (int e = 1; e <= emax; e++) {
            if (val < q) break;
            val /= q;
            result += F(i + 1, e, val);
        }
        i++;
    }
    int64 sqrtB = sqrtl((long double)B);
    while ((sqrtB + 1) * (sqrtB + 1) <= B) sqrtB++;
    while (sqrtB * sqrtB > B) sqrtB--;
    int64 threshold = max(sqrtB, low0);
    result += 1 + max<int64>(0, pi_query(B) - pi_query(threshold));
    memo[key] = result;
    return result;
}
int main(int argc, char** argv) {
    N = atoll(argv[1]);
    LIM = (int)sqrtl((long double)N) + 1;
    int sieve_lim = max(LIM, 1000000);
    vector<bool> comp(sieve_lim + 1);
    vector<int> all_primes;
    for (int i = 2; i <= sieve_lim; i++) if (!comp[i]) {
        all_primes.push_back(i);
        if ((int64)i * i <= sieve_lim)
            for (int j = i * i; j <= sieve_lim; j += i) comp[j] = true;
    }
    for (int p : all_primes) if (p <= LIM) primes.push_back(p);
    pi_small.assign(sieve_lim + 1, 0);
    for (int i = 1; i <= sieve_lim; i++)
        pi_small[i] = pi_small[i - 1] + (i >= 2 && !comp[i]);
    // Min_25 sieve: pi at every distinct value floor(N / i).
    for (int64 i = 1; i <= N; ) {
        int64 q = N / i;
        vals.push_back(q);
        i = N / q + 1;
    }
    sort(vals.begin(), vals.end());
    vals.erase(unique(vals.begin(), vals.end()), vals.end());
    pi_vals.resize(vals.size());
    for (size_t i = 0; i < vals.size(); i++) pi_vals[i] = vals[i] - 1;
    int64 sq = sqrtl((long double)N);
    auto val_idx = [&](int64 v) -> size_t {
        if (v <= sq) return (size_t)(v - 1);
        return vals.size() - (size_t)(N / v);
    };
    for (int p : primes) {
        if ((int64)p * p > N) break;
        int64 sp = pi_small[p - 1];
        for (int i = (int)vals.size() - 1; i >= 0; i--) {
            int64 v = vals[i];
            if (v < (int64)p * p) break;
            pi_vals[i] -= pi_vals[val_idx(v / p)] - sp;
        }
    }
    // Table of squarefree rough counts F(idx, 1, B) for B <= T.
    T = (int)min<int64>(1000000, N);
    IDX_T = 0;
    while (IDX_T < (int)primes.size() &&
           (int64)primes[IDX_T] * primes[IDX_T] <= T) IDX_T++;
    table1.assign((size_t)(IDX_T + 1) * (T + 1), 0);
    for (int B = 0; B <= T; B++)
        table1[(size_t)IDX_T * (T + 1) + B] =
            (uint32_t)(1 + max(0, pi_small[B] - IDX_T));
    for (int idx = IDX_T - 1; idx >= 0; idx--) {
        int p = primes[idx];
        uint32_t* row = &table1[(size_t)idx * (T + 1)];
        uint32_t* next = &table1[(size_t)(idx + 1) * (T + 1)];
        for (int B = 0; B <= T; B++) {
            uint32_t v = next[B];
            if (B >= p) v += next[B / p];
            row[B] = v;
        }
    }
    memo.reserve(4000000);
    printf("%lld\n", (long long)F(0, 60, N));
    return 0;
}
'''


def solve(limit=10**13):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "decreasing.cpp")
        binary = os.path.join(tmp, "decreasing")
        with open(source, "w") as f:
            f.write(CPP_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(limit)], text=True)
    return int(output)


if __name__ == "__main__":
    print(solve())
