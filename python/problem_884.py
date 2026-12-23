"""Sum of greedy cube-subtraction step counts below 10^17.

https://projecteuler.net/problem=884

Approach: let F(N) = sum_{n<N} D(n), so the answer is F(10^17).
For n in the block [t^3, (t+1)^3) with t >= 1, D(n) = 1 + D(n-t^3),
hence with q(t) = (t+1)^3 - t^3,
    F((t+1)^3) = F(t^3) + q(t) + F(q(t)).
Also, writing N = T^3 + r with T = floor((N-1)^(1/3)),
    F(N) = F(T^3) + r + F(r).
So we tabulate F(t^3) for t up to (10^17)^(1/3) ~ 464158 in
increasing order; each step needs F(q(t)), which the second
identity reduces to an already-tabulated cube value plus F of a
much smaller remainder, evaluated recursively with memoisation
(the remainders shrink doubly-exponentially in scale, so the
total number of distinct arguments is only about a million).
Check: F(100) = 512 as stated.

Answer: 1105985795684653500
"""
import sys

sys.setrecursionlimit(10000)


def icbrt(x):
    r = int(round(x ** (1.0 / 3.0))) if x > 0 else 0
    while (r + 1) ** 3 <= x:
        r += 1
    while r ** 3 > x:
        r -= 1
    return r


def F(N):
    T = icbrt(N - 1)
    fcube = [0] * (T + 1)
    memo = {0: 0, 1: 0}

    def f_of(x):
        v = memo.get(x)
        if v is not None:
            return v
        t = icbrt(x - 1)
        r = x - t ** 3
        v = fcube[t] + r + f_of(r)
        memo[x] = v
        return v

    u = 0
    for t in range(T):
        if t == 0:
            fcube[1] = 0
            continue
        q = 3 * t * t + 3 * t + 1
        while (u + 1) ** 3 <= q - 1:
            u += 1
        r = q - u ** 3
        f_q = fcube[u] + r + f_of(r)
        fcube[t + 1] = fcube[t] + q + f_q
    r = N - T ** 3
    return fcube[T] + r + f_of(r)


def solve():
    assert F(100) == 512
    return F(10**17)


if __name__ == "__main__":
    print(solve())
