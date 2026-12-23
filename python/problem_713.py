"""Sum over m of the fewest fuse-pair tests guaranteeing a working pair.

https://projecteuler.net/problem=713

Testing pairs of fuses is choosing edges of a graph on N vertices; the
tests guarantee success exactly when every m-set of vertices contains a
tested edge, i.e. the independence number is below m.  Minimising the
number of edges means maximising the edges of the complement, which by
Turan's theorem is the complete (m-1)-partite graph with parts as equal
as possible.  Hence, with r = m - 1 and q = floor(N / r),
    T(N, m) = sum over parts C(size, 2) = q*N - r*q*(q+1)/2.
L(N) sums this over r = 1..N-1; grouping r by the value of q turns the
sum into a few thousand arithmetic series.

Answer: 788626351539895
"""

def L(N):
    total = 0
    r = 1
    while r < N:
        q = N // r
        r_max = min(N - 1, N // q)
        # Sum_{r}^{r_max} (q*N - r*q*(q+1)/2)
        count = r_max - r + 1
        sum_r = (r + r_max) * count // 2
        total += count * q * N - sum_r * q * (q + 1) // 2
        r = r_max + 1
    return total


def solve():
    assert L(1000) == 3281346
    return L(10**7)


if __name__ == "__main__":
    print(solve())
