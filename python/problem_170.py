"""Problem 170: Find the largest 0-to-9 pandigital concatenated product whose input numbers are also 0-to-9 pandigital.
Approach: Length counting restricts the multiplier to one or two digits; depth-first search over the other factors, pruning by used product digits and by the best prefix found.
Answer: 9857164023
"""
def solve():
    best = 0
    def digit_mask(n):
        mask = 0
        while n:
            digit = n % 10
            if mask >> digit & 1:
                return None
            mask |= 1 << digit
            n //= 10
        return mask
    def search(multiplier, remaining, two_digit):
        def rec(rem_mask, prod_mask, prod_str, factors, extra_used):
            nonlocal best
            if rem_mask == 0:
                if factors >= 2 and prod_mask == (1 << 10) - 1:
                    best = max(best, int(prod_str))
                return
            if two_digit and factors == 2:
                return
            if prod_str and prod_str < str(best)[:len(prod_str)]:
                return
            def gen_factor(rem, value, length):
                if length and (factors or rem):
                    product = multiplier * value
                    mask = digit_mask(product)
                    if mask is not None and not mask & prod_mask:
                        product_str = str(product)
                        extra = len(product_str) - length
                        if two_digit:
                            valid = extra == 1
                            new_extra = True
                        else:
                            valid = (extra in (0, 1) and not (extra and extra_used)
                                     and (rem or extra_used or extra))
                            new_extra = extra_used or bool(extra)
                        if valid:
                            rec(rem, prod_mask | mask, prod_str + product_str,
                                factors + 1, new_extra)
                if rem == 0:
                    return
                for digit in range(9, -1, -1):
                    if rem >> digit & 1 and not (length == 0 and digit == 0):
                        gen_factor(rem ^ (1 << digit), value * 10 + digit, length + 1)
            gen_factor(rem_mask, 0, 0)
        rec(remaining, 0, "", 0, False)
    full = (1 << 10) - 1
    for multiplier in range(10, 50):
        if multiplier // 10 != multiplier % 10:
            search(multiplier, full ^ (1 << (multiplier // 10)) ^ (1 << (multiplier % 10)), True)
    for multiplier in range(9, 1, -1):
        search(multiplier, full ^ (1 << multiplier), False)
    return best
if __name__ == "__main__":
    print(solve())
