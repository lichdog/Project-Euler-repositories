"""Problem 288: Exponent of 61 in the factorial of a huge number given in base 61 by a pseudorandom digit stream, modulo 61^10.
Approach: Legendre's formula turns the exponent into a digit-weighted sum of repunits; modulo 61^10 the repunit factor is constant from the tenth digit on, so one pass over the generator suffices.
Answer: 605857431263981935
"""

def solve():
    p, q, e = 61, 10 ** 7, 10
    mod = p ** e
    repunit = sum(p ** i for i in range(e)) % mod
    state = 290797
    total = 0
    tail = 0
    rep = 0
    power = 1
    for n in range(q + 1):
        digit = state % p
        if n < e:
            total = (total + digit * rep) % mod
            rep = (rep + power) % mod
            power *= p
        else:
            tail += digit
        state = state * state % 50515093
    return (total + tail * repunit) % mod

if __name__ == "__main__":
    print(solve())
