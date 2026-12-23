"""Problem 646: Bounded divisors of 70!.
https://projecteuler.net/problem=646
Approach: Meet in the middle over the prime factorisation of 70!.  The
19 primes are split into two groups with about 1.9 million divisors each;
every divisor carries its log10, its weight lambda(d) d modulo 10^9+7,
and a mixed-radix code of its exponents.  Sorting one list by log10 and
prefix-summing weights lets each divisor of the other list contribute the
weights of all partners landing the product in [10^20, 10^60] by binary
search.  Candidates within a tiny log margin of either boundary are
rechecked exactly with big integers decoded from their codes,
so floating-point error cannot affect the result.
"""
import os
import subprocess
import tempfile

CPP_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
static const long long MOD = 1000000007LL;

/* Minimal big integer (base 10^9) for exact boundary comparisons. */
struct BigInt {
    vector<unsigned int> limb; /* little-endian */
    BigInt(unsigned int v = 1) { limb.push_back(v); }
    void mul_small(unsigned int m) {
        unsigned long long carry = 0;
        for (size_t i = 0; i < limb.size(); i++) {
            unsigned long long cur = (unsigned long long)limb[i] * m + carry;
            limb[i] = (unsigned int)(cur % 1000000000ULL);
            carry = cur / 1000000000ULL;
        }
        while (carry) {
            limb.push_back((unsigned int)(carry % 1000000000ULL));
            carry /= 1000000000ULL;
        }
    }
    int cmp(const BigInt &other) const {
        if (limb.size() != other.limb.size())
            return limb.size() < other.limb.size() ? -1 : 1;
        for (int i = (int)limb.size() - 1; i >= 0; i--) {
            if (limb[i] != other.limb[i])
                return limb[i] < other.limb[i] ? -1 : 1;
        }
        return 0;
    }
};
static BigInt operator*(BigInt a, const BigInt &b) {
    BigInt r(0);
    r.limb.assign(a.limb.size() + b.limb.size(), 0);
    for (size_t i = 0; i < a.limb.size(); i++) {
        unsigned long long carry = 0;
        for (size_t j = 0; j < b.limb.size(); j++) {
            unsigned long long cur = r.limb[i + j] +
                (unsigned long long)a.limb[i] * b.limb[j] + carry;
            r.limb[i + j] = (unsigned int)(cur % 1000000000ULL);
            carry = cur / 1000000000ULL;
        }
        size_t k = i + b.limb.size();
        while (carry) {
            unsigned long long cur = r.limb[k] + carry;
            r.limb[k] = (unsigned int)(cur % 1000000000ULL);
            carry = cur / 1000000000ULL;
            k++;
        }
    }
    while (r.limb.size() > 1 && r.limb.back() == 0) r.limb.pop_back();
    return r;
}

struct PrimeInfo { int p; int e; };
struct Divisor {
    long double log10d;
    int weight;              /* lambda(d) d mod MOD, in [0, MOD) */
    unsigned long long code; /* mixed-radix exponents */
};

static vector<Divisor> gen_group(const vector<PrimeInfo> &group,
                                 const vector<unsigned long long> &mult) {
    size_t total = 1;
    for (auto &pr : group) total *= (size_t)(pr.e + 1);
    vector<Divisor> divs;
    divs.reserve(total);
    divs.push_back({0.0L, 1, 0});
    for (size_t gi = 0; gi < group.size(); gi++) {
        int p = group[gi].p, e = group[gi].e;
        size_t cur = divs.size();
        long double logp = log10l((long double)p);
        long long pmod = 1;
        for (int exp = 1; exp <= e; exp++) {
            pmod = pmod * p % MOD;
            long long wmul = (exp & 1) ? (MOD - pmod) : pmod;
            for (size_t i = 0; i < cur; i++) {
                Divisor d = divs[i];
                d.log10d += exp * logp;
                d.weight = (int)(d.weight * wmul % MOD);
                d.code += (unsigned long long)exp * mult[gi];
                divs.push_back(d);
            }
        }
    }
    return divs;
}

static BigInt decode_value(unsigned long long code,
                            const vector<PrimeInfo> &group,
                            const vector<unsigned long long> &mult) {
    BigInt value(1);
    for (size_t gi = 0; gi < group.size(); gi++) {
        int exp = (int)((code / mult[gi]) % (unsigned long long)(group[gi].e + 1));
        for (int i = 0; i < exp; i++) value.mul_small(group[gi].p);
    }
    return value;
}

int main(int argc, char **argv) {
    int fact_n = atoi(argv[1]);
    long long lo_exp = atoll(argv[2]);   /* L = 10^lo_exp */
    long long hi_exp = atoll(argv[3]);   /* H = 10^hi_exp */
    /* Prime exponents in fact_n! */
    vector<PrimeInfo> primes;
    vector<bool> comp(fact_n + 1, false);
    for (int p = 2; p <= fact_n; p++) {
        if (comp[p]) continue;
        if (1LL * p * p <= fact_n)
            for (int j = p * p; j <= fact_n; j += p) comp[j] = true;
        int e = 0;
        for (int t = fact_n / p; t; t /= p) e += t;
        primes.push_back({p, e});
    }
    /* Split into two groups balancing divisor counts. */
    sort(primes.begin(), primes.end(), [](const PrimeInfo &a, const PrimeInfo &b) {
        return log((double)a.e + 1) > log((double)b.e + 1);
    });
    vector<PrimeInfo> groupA, groupB;
    double logA = 0, logB = 0;
    for (auto &pr : primes) {
        if (logA <= logB) { groupA.push_back(pr); logA += log((double)pr.e + 1); }
        else { groupB.push_back(pr); logB += log((double)pr.e + 1); }
    }
    auto multipliers = [](const vector<PrimeInfo> &g) {
        vector<unsigned long long> mult(g.size());
        unsigned long long m = 1;
        for (size_t i = 0; i < g.size(); i++) {
            mult[i] = m;
            m *= (unsigned long long)(g[i].e + 1);
        }
        return mult;
    };
    auto multA = multipliers(groupA);
    auto multB = multipliers(groupB);
    vector<Divisor> divsA = gen_group(groupA, multA);
    vector<Divisor> divsB = gen_group(groupB, multB);
    sort(divsB.begin(), divsB.end(),
         [](const Divisor &a, const Divisor &b) { return a.log10d < b.log10d; });
    vector<int> prefix(divsB.size() + 1, 0);
    for (size_t i = 0; i < divsB.size(); i++) {
        long long v = (long long)prefix[i] + divsB[i].weight;
        prefix[i + 1] = (int)(v >= MOD ? v - MOD : v);
    }
    vector<long double> logsB(divsB.size());
    for (size_t i = 0; i < divsB.size(); i++) logsB[i] = divsB[i].log10d;
    BigInt pow10lo(1);
    for (long long i = 0; i < lo_exp; i++) pow10lo.mul_small(10);
    BigInt pow10hi(1);
    for (long long i = 0; i < hi_exp; i++) pow10hi.mul_small(10);
    const long double EPS = 1e-12L;
    long long answer = 0;
    for (auto &a : divsA) {
        long double need_lo = (long double)lo_exp - a.log10d;
        long double need_hi = (long double)hi_exp - a.log10d;
        size_t lo = lower_bound(logsB.begin(), logsB.end(), need_lo - EPS) - logsB.begin();
        size_t hi = upper_bound(logsB.begin(), logsB.end(), need_hi + EPS) - logsB.begin();
        if (lo >= hi) continue;
        long long range_sum = (long long)prefix[hi] - prefix[lo];
        if (range_sum < 0) range_sum += MOD;
        answer = (answer + (long long)a.weight * range_sum) % MOD;
        /* Exact recheck of boundary candidates: those whose log sum is
           within EPS of a boundary might actually lie outside. */
        auto recheck = [&](size_t idx) {
            BigInt prod = decode_value(a.code, groupA, multA) *
                          decode_value(divsB[idx].code, groupB, multB);
            if (prod.cmp(pow10lo) < 0 || prod.cmp(pow10hi) > 0) {
                answer = (answer - (long long)a.weight * divsB[idx].weight) % MOD;
            }
        };
        size_t i = lo;
        while (i < hi && a.log10d + divsB[i].log10d < (long double)lo_exp + EPS) {
            recheck(i);
            i++;
        }
        size_t j = hi;
        while (j > i && a.log10d + divsB[j - 1].log10d > (long double)hi_exp - EPS) {
            j--;
            recheck(j);
        }
    }
    answer %= MOD;
    if (answer < 0) answer += MOD;
    printf("%lld\n", answer);
    return 0;
}
"""


def s_value(fact_n, lo_exp, hi_exp):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.cpp")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as fh:
            fh.write(CPP_CODE)
        subprocess.run(
            ["g++", "-O2", "-std=c++17", "-o", exe, src], check=True
        )
        out = subprocess.run(
            [exe, str(fact_n), str(lo_exp), str(hi_exp)],
            capture_output=True,
            text=True,
            check=True,
        )
    return int(out.stdout.strip())


def solve():
    return s_value(70, 20, 60)


if __name__ == "__main__":
    print(solve())
