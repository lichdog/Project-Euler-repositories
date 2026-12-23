"""Count losing two-pile positions with piles up to 7^17.

https://projecteuler.net/problem=899

Approach: with piles a <= b, a move takes a stones in total and
cannot empty a pile; writing y for the number taken from the
b-pile (1 <= y <= a, y < b), the resulting piles are exactly
(y, b-y).  Claim: (a, b) with a <= b is losing iff b is odd and
a <= T(b) := 2^{v2(b+1)} - 1.  Indeed, if b is even, moving to
(1, b-1) reaches a losing position.  If b is odd and a <= T(b),
every move splits b into parts with smaller part d <= a; if the
larger part is even it is winning by the claim, and if it is odd
then d is even and v2(b+1-d) = v2(d) (as d < 2^{v2(b+1)}), so
d > T(b-d) and that split is winning too.  If b is odd and
a > T(b) = 2^k - 1, then b+1 = 2^k * m with m odd >= 3, and
splitting b as (2^k, b-2^k) is legal (2^k <= a) and losing,
since v2(b-2^k+1) >= k+1.  This proves the claim by induction
on a+b.  Counting ordered pairs by their maximum b: for odd
b = 2^k*m - 1 (m odd) there are 2*T(b) ordered pairs with
maximum b when m >= 3, and 2b-1 when m = 1 (i.e. b = 2^k - 1).
Summing over k gives L(n); checks L(7) = 21, L(49) = 221.

Answer: 10784223938983273
"""


def L(n):
    total = 0
    k = 1
    while (1 << k) - 1 <= n:
        max_m = (n + 1) // (1 << k)
        cnt_odd = (max_m + 1) // 2  # odd m with 2^k*m - 1 <= n
        if cnt_odd >= 1:
            t = (1 << k) - 1
            total += 2 * t - 1            # m = 1: b = t, all pairs
            total += (cnt_odd - 1) * 2 * t  # m >= 3
        k += 1
    return total


def solve():
    assert L(7) == 21
    assert L(49) == 221
    return L(7**17)


if __name__ == "__main__":
    print(solve())
