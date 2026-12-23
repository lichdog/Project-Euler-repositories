"""Problem 681: Sum of perimeters of integer-sided quadrilaterals whose maximal area is a positive integer up to 10^6.
https://projecteuler.net/problem=681
Approach: The maximal area is attained by a cyclic quadrilateral, so by
Brahmagupta's formula, with p <= q <= r <= t the four numbers s-a, s-b, s-c,
s-d in increasing order (s the semiperimeter), the maximal area squared is
p*q*r*t, the perimeter is p+q+r+t, and the conditions are that p*q*r*t is a
perfect square, t < p+q+r, and p+q+r+t is even.  Fix p <= q and write
p*q = U*v^2 with U squarefree, r = s*w^2 with s squarefree and t = U'*z^2
where U' is the squarefree kernel of p*q*r.  Writing g = gcd(U, s),
U = g*U1 and s = g*s1 gives r = g*s1*w^2, t = U1*s1*z^2, so
t - r = s1*(U1*z^2 - g*w^2) < p+q.  Apart from the case t = r (which needs
U = 1 and is summed as an arithmetic series), enumerating the divisor g of
U, then w and the few possible z, then s1 in its short allowed interval,
counts every quadruple once.  The enumeration is about 10^8 iterations, so
it is done by an embedded C++ helper.
"""
import os
import subprocess
import tempfile

CPP_SOURCE = r"""
#include <bits/stdc++.h>
using namespace std;

int main(int argc, char **argv) {
    long long n = atoll(argv[1]);
    long long N = n * n;

    long long pmax = sqrt((long double)n) + 2;
    long long qmax = cbrt((long double)N) + 2;
    int LIM = (int)(pmax + qmax + 20000);

    /* Smallest prime factors, squarefree kernels sf[x] (product of the
       primes occurring to an odd power in x), and squarefree flags. */
    vector<int> spf(LIM + 1, 0), sf(LIM + 1, 0);
    for (int i = 2; i <= LIM; i++) {
        if (!spf[i]) {
            spf[i] = i;
            if ((long long)i * i <= LIM)
                for (long long j = 1LL * i * i; j <= LIM; j += i)
                    if (!spf[j]) spf[j] = i;
        }
    }
    sf[1] = 1;
    for (int i = 2; i <= LIM; i++) {
        int p = spf[i] ? spf[i] : i;
        int m = i / p;
        /* The exponent of p in i and in m/p have the same parity. */
        sf[i] = (m % p == 0) ? sf[m / p] : sf[m] * p;
    }
    vector<char> squarefree(LIM + 1, 1);
    squarefree[0] = 0;
    for (int i = 2; 1LL * i * i <= LIM; i++)
        for (int j = i * i; j <= LIM; j += i * i) squarefree[j] = 0;

    /* Distinct prime factors of every integer up to qmax. */
    vector<vector<int>> distinct(qmax + 1);
    for (long long x = 2; x <= qmax; x++) {
        long long y = x;
        while (y > 1) {
            int p = spf[y] ? spf[y] : (int)y;
            distinct[x].push_back(p);
            while (y % p == 0) y /= p;
        }
    }

    __int128 total = 0;
    int primes[16];
    int divisors[512];

    for (long long p = 1; p * p * p * p <= N; p++) {
        for (long long q = p; p * q * q * q <= N; q++) {
            long long pq = p * q;
            int sfp = sf[p], sfq = sf[q];
            int g0 = std::gcd(sfp, sfq);
            long long U = (long long)sfp * sfq / (g0 * g0);  /* p*q = U*v^2 */
            long long v = llround(sqrt((double)(pq / U)));
            while ((v + 1) * (v + 1) <= pq / U) v++;
            while (v * v > pq / U) v--;

            long long rmax = sqrt((double)N / pq);
            while (pq * (rmax + 1) * (rmax + 1) <= N) rmax++;
            while (pq * rmax * rmax > N) rmax--;
            if (rmax < q) continue;

            if (U == 1 && ((p + q) % 2 == 0)) {
                /* t = r for any r in [q, rmax]. */
                __int128 c = rmax - q + 1;
                __int128 sumr = (__int128)(q + rmax) * c / 2;
                total += c * (p + q) + 2 * sumr;
            }

            /* Prime factors of U: symmetric difference of those of sfp, sfq. */
            const vector<int> &pa = distinct[sfp], &pb = distinct[sfq];
            size_t i = 0, j = 0;
            int nprimes = 0;
            while (i < pa.size() || j < pb.size()) {
                if (j == pb.size() || (i < pa.size() && pa[i] < pb[j]))
                    primes[nprimes++] = pa[i++];
                else if (i == pa.size() || pb[j] < pa[i])
                    primes[nprimes++] = pb[j++];
                else { i++; j++; }
            }
            divisors[0] = 1;
            int ndiv = 1;
            for (int k = 0; k < nprimes; k++) {
                for (int t = 0; t < ndiv; t++)
                    divisors[ndiv + t] = divisors[t] * primes[k];
                ndiv *= 2;
            }

            for (int di = 0; di < ndiv; di++) {
                long long g = divisors[di];
                long long U1 = U / g;
                long long wmax = sqrt((double)rmax / g);
                while (g * (wmax + 1) * (wmax + 1) <= rmax) wmax++;
                while (g * wmax * wmax > rmax) wmax--;
                for (long long w = 1; w <= wmax; w++) {
                    long long gw2 = g * w * w;
                    /* First z with D = U1*z^2 - g*w^2 > 0. */
                    long long z = sqrt((double)gw2 / U1);
                    while (U1 * (z + 1) * (z + 1) <= gw2) z++;
                    while (U1 * z * z > gw2) z--;
                    z++;
                    for (;; z++) {
                        long long D = U1 * z * z - gw2;
                        if (D >= p + q) break;  /* need s1*D < p+q, s1 >= 1 */
                        long long s_hi = (p + q - 1) / D;
                        s_hi = min(s_hi, rmax / gw2);
                        /* p*q*r*t <= N is s1 <= n / (U*v*w*z). */
                        s_hi = min(s_hi, n / (U * v * w * z));
                        long long s_lo = (q + gw2 - 1) / gw2;
                        if (s_lo < 1) s_lo = 1;
                        if (s_lo > s_hi) continue;
                        long long coeff = gw2 + U1 * z * z;  /* r+t = s1*coeff */
                        long long s_start = s_lo;
                        int step = 1;
                        if (coeff & 1LL) {
                            step = 2;
                            if (((p + q + s_start) & 1LL) != 0) s_start++;
                        } else if ((p + q) & 1LL) {
                            continue;  /* perimeter would be odd */
                        }
                        for (long long s1 = s_start; s1 <= s_hi; s1 += step) {
                            if (!squarefree[s1]) continue;
                            if (std::gcd(s1, U) != 1) continue;
                            long long r = gw2 * s1;
                            long long t = U1 * z * z * s1;
                            total += p + q + r + t;
                        }
                    }
                }
            }
        }
    }

    string out;
    if (total == 0) out = "0";
    while (total > 0) {
        out.push_back('0' + (int)(total % 10));
        total /= 10;
    }
    reverse(out.begin(), out.end());
    cout << out << "\n";
    return 0;
}
"""


def solve(n=10 ** 6):
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "helper.cpp")
        exe = os.path.join(tmp, "helper")
        with open(src, "w") as fh:
            fh.write(CPP_SOURCE)
        subprocess.run(["g++", "-O3", "-march=native", "-o", exe, src],
                       check=True)
        out = subprocess.run([exe, str(n)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())
