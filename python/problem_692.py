"""Problem 692: Siegbert and Jo.
https://projecteuler.net/problem=692
Approach: In the Fibonacci take-away game the minimal winning first take
H(N) is the smallest term of the Zeckendorf representation of N (with
Fibonacci numbers 1, 2, 3, 5, ...). Writing A(m) for the sum of H(k) over
k <= G_m, splitting at G_{m-1} gives A(m) = A(m-1) + A(m-2) + G_{m-1}, and
for general N with G_m <= N < G_{m+1}, G(N) = A(m) + G(N - G_m). The target
is itself a Fibonacci number, so the recursion is immediate.
"""


def solve(n=23416728348467685):
    fibs = [1, 2]
    while fibs[-1] <= n:
        fibs.append(fibs[-1] + fibs[-2])
    # prefix[m] = sum_{k<=G_m} H(k), G_m = fibs[m-1], 1-indexed m.
    prefix = [0] * (len(fibs) + 1)
    prefix[1] = 1
    if len(fibs) >= 2:
        prefix[2] = 3
    for m in range(3, len(fibs) + 1):
        prefix[m] = prefix[m - 1] + prefix[m - 2] + fibs[m - 2]

    def total(value):
        if value <= 0:
            return 0
        idx = max(i for i, f in enumerate(fibs) if f <= value)
        return prefix[idx + 1] + total(value - fibs[idx])

    return total(n)


if __name__ == "__main__":
    print(solve())
