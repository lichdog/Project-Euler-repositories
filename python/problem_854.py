"""Project Euler 854: Pisano Periods 2.
https://projecteuler.net/problem=854

Summary: product, modulo 1234567891, of the largest n with Pisano period p,
over p<=10^6.
Approach: pi(n)|p iff n|G_p=gcd(F_p,F_(p+1)-1), so the largest n with
pi(n)=p is G_p when pi(G_p)=p and 1 otherwise.  For odd p, G_p divides 2,
giving only M(1)=1 and M(3)=2.  For p=2m, Fibonacci/Lucas identities give
G_p=L_m (m odd) and G_p=F_m (m even); a size argument using proper divisors
shows pi(G_p)=p except for p=2,4 where G_p=1.  The product is therefore
2 times the product over m=2..500000 of L_m or F_m by parity, computed by
iterating Fibonacci numbers modulo the given modulus.  This reproduces
P(10)=264.
Answer: 29894398
"""

MOD = 1_234_567_891


def solve():
    prod = 2  # M(3); all other odd p and p=2,4 contribute 1
    f_m, f_m1 = 1, 2  # F_2, F_3
    for m in range(2, 500_001):
        if m > 2:
            if m % 2 == 1:
                g = f_m1 + (f_m1 - f_m)  # L_m = F_(m+1) + F_(m-1)
            else:
                g = f_m
            prod = prod * (g % MOD) % MOD
        f_m, f_m1 = f_m1, (f_m + f_m1) % MOD
    print(prod)
    return prod


if __name__ == "__main__":
    solve()
