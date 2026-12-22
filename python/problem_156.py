"""Problem 156: For each digit 1-9, sum all n where the total count of that digit up to n equals n, then add the nine sums.
Approach: Evaluate digit counts by place value and recursively split decimal blocks whose possible difference range cannot contain zero; a place-value bound rules out n at least 10^13.
Answer: 21295121502550
"""
def solve():
    def digit_count(n, d):
        if n < 0:
            return 0
        total, place = 0, 1
        while place <= n:
            high, cur, low = n // (place * 10), (n // place) % 10, n % place
            if cur < d:
                total += high * place
            elif cur == d:
                total += high * place + low + 1
            else:
                total += (high + 1) * place
            place *= 10
        return total
    grand_total = 0
    for d in range(1, 10):
        stack = [(0, 10 ** 13)]
        while stack:
            lo, hi = stack.pop()
            if digit_count(lo - 1, d) - (hi - 1) > 0:
                continue
            if digit_count(hi - 1, d) - lo < 0:
                continue
            if hi - lo == 1:
                if digit_count(lo, d) == lo:
                    grand_total += lo
                continue
            step = (hi - lo) // 10
            for i in range(10):
                stack.append((lo + i * step, lo + (i + 1) * step))
    return grand_total
if __name__ == "__main__":
    print(solve())
