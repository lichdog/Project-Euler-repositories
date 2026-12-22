"""Problem 284: Sum the base-14 digit sums of all steady squares with up to 10000 digits, answering in base 14.
Approach: Steady squares are idempotents modulo 14^n; apart from 0 and 1 there are two, complements of each other, obtained by Hensel lifting the solution 8 modulo 14 and reading off digit prefix sums.
Answer: 5a411d7b
"""

def solve():
    digits = 10000
    e, have = 8, 1
    while have < digits:
        have = min(have * 2, digits)
        mod = 14 ** have
        e = (e * e * (3 - 2 * e)) % mod
    digs = []
    x = e
    for _ in range(digits):
        x, r = divmod(x, 14)
        digs.append(r)
    total = 0
    pref = pref_comp = 0
    for n in range(1, digits + 1):
        d = digs[n - 1]
        pref += d
        comp_digit = 7 if n == 1 else 13 - d
        pref_comp += comp_digit
        if n == 1:
            total += 0 + 1 + pref + pref_comp
        else:
            if d:
                total += pref
            if comp_digit:
                total += pref_comp
    out = ""
    while total:
        total, r = divmod(total, 14)
        out = "0123456789abcd"[r] + out
    return out

if __name__ == "__main__":
    print(solve())
