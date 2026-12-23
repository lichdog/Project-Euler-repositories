"""
Birds on a wire: average expected painted length over odd primes below 10^6.
https://projecteuler.net/problem=826

Approach: order the birds and look at the n+1 spacings (including the two
end spacings), which are exchangeable with a Dirichlet(1,...,1) law.  An
interior spacing between consecutive birds is unpainted exactly when it is
larger than both neighbouring spacings.  For three specified spacings the
Dirichlet integral gives E[G * 1(G > both neighbours)] = 11/(18(n+1)).
The painted length is the sum of the n-1 interior spacings minus the
unpainted interior spacings; there are n-3 of the latter that can be
unpainted (the two end interior spacings are always painted), and the
expected sum of the interior spacings is (n-1)/(n+1).  Hence
F(n) = (n-1)/(n+1) - 11(n-3)/(18(n+1)) = (7n+15)/(18(n+1)), which gives
F(3)=1/2 as stated.  Average this over odd primes below 10^6 with a sieve,
using high-precision decimal arithmetic.

Answer: 0.3889014797
"""
from decimal import Decimal, getcontext


def solve() -> str:
    limit = 10**6
    is_prime = bytearray(b"\x01") * limit
    is_prime[0:2] = b"\x00\x00"
    for p in range(2, int(limit**0.5) + 1):
        if is_prime[p]:
            step = p
            start = p * p
            is_prime[start:limit:step] = b"\x00" * ((limit - 1 - start) // step + 1)
    getcontext().prec = 30
    # F(p) = 7/18 + 4/(9(p+1)).
    recip = Decimal(0)
    count = 0
    for p in range(3, limit, 2):
        if is_prime[p]:
            recip += Decimal(1) / Decimal(p + 1)
            count += 1
    avg = Decimal(7) / Decimal(18) + Decimal(4) * recip / (Decimal(9) * count)
    ans = f"{avg:.10f}"
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
