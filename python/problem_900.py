"""Sum of minimal losing offsets t(n) for n up to 2^10000, modulo a prime.

https://projecteuler.net/problem=900

Approach: first, the outcome of a position depends only on the
number of piles p, the minimum pile m and the total T.  A move
takes m stones, giving total T-m and some new minimum m'; the
achievable m' are exactly 1 <= m' <= m with p*m' <= T-m (reduce
a minimum pile to m' and distribute the remaining m' takes among
the other piles, keeping them >= m', which is possible iff
T-m >= p*m').  Claim: the position is losing iff
    T = m - delta  (mod 2q),
where q is the largest power of 2 <= m and delta = 1 if p is
even, else 0.  Proof by induction on T: put s = T-m+delta.
By the claim at total T-m, a losing move m' must satisfy
m' = s (mod 2q'), q' the largest power of 2 <= m'; such m' in
[2^j, 2^(j+1)) exists iff bit j of s is set, and then
m' = s mod 2^(j+1); in particular the smallest candidate is
2^{v2(s)}.  If T = m-delta (mod 2q) then s = 0 (mod 2q), so
every candidate m' exceeds m and there is no losing move.
Otherwise v2(s) <= log2(q), and one checks 2^{v2(s)} is an
achievable m' (using T >= p*m; the borderline case
2^{v2(s)} = q needs the parity of p, i.e. delta), giving a
losing move.  The no-move case T < p+m forces m=1, T=p, which
also fits the claim.

For t(n) we have p=n+1, m=n, T=n(n+1)+k.  Writing n=q+r with
q the largest power of 2 <= n (q >= 2), the claim gives
k = (-r^2 - (r mod 2)) mod 2q, so t(n) is that residue.
Hence, with B(q) the sum of t over the block n in [q, 2q),
the answer is sum_{s<10000} B(2^s) (t(2^10000)=0).  The block
sum evaluates to B(1)=0, B(2)=2 and, for s >= 2,
    B(2^s) = 4^s + (2^{floor(s/2)-1} - 1) * 2^{s+1},
by induction on s (splitting r by parity and counting square
residues modulo a power of two; the formula is also asserted
below against direct summation for s <= 12, and the total for
N=10 reproduces the stated S(10)=361522).  Summing the formula
modulo 900497239 for s < 10000 gives the answer.

Answer: 646900900
"""

MOD = 900497239


def t(n):
    if n == 1:
        return 0
    q = 1 << (n.bit_length() - 1)
    r = n - q
    return (-r * r - (r & 1)) % (2 * q)


def block_sum(s):
    if s == 0:
        return 0
    if s == 1:
        return 2
    q = 1 << s
    return q * q + ((1 << (s // 2 - 1)) - 1) * (1 << (s + 1))


def S(N):
    return sum(block_sum(s) for s in range(N))


def solve():
    assert t(1) == t(2) == 0 and t(3) == 2
    for s in range(13):
        q = 1 << s
        assert block_sum(s) == sum(t(n) for n in range(q, 2 * q))
    assert S(10) == 361522
    total = 0
    pow4 = 1
    for s in range(10000):
        if s == 1:
            b = 2
        elif s >= 2:
            b = pow4 + (pow(2, s // 2 - 1, MOD) - 1) * pow(2, s + 1, MOD)
        else:
            b = 0
        total = (total + b) % MOD
        pow4 = pow4 * 4 % MOD
    return total


if __name__ == "__main__":
    print(solve())
