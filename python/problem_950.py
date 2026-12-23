"""Problem 950: Pirate treasure division with bloodthirstiness, summed over crew sizes.
Approach: Backward induction. With s pirates in the surviving subgame and a larger crew m,
the m-1-s pirates who would die after a rejection vote for free; the proposer must bribe
d = s - floor(m/2) further pirates. The cheapest survivors received 0 in the subgame, so
each costs floor((m-s)/sqrt(C0)) + 1 coins where p = 1/sqrt(C0). Crews up to 2C+2 survive
consecutively bribing zero-getters for 1 coin; afterwards the next surviving crew size is
found by maximising the feasible d (checking d <= sqrt(C) directly and small bribe prices
separately), and death phases between survivals are summed as arithmetic series.
Answer: 429162542
Link: https://projecteuler.net/problem=950
"""
import math


def _floor_div_sqrt(k, c0):
    """floor(k / sqrt(c0)) for k >= 0, exactly."""
    if k <= 0:
        return 0
    r = math.isqrt(k * k // c0)
    while (r + 1) * (r + 1) * c0 <= k * k:
        r += 1
    while r * r * c0 > k * k:
        r -= 1
    return r


def T(N, C, C0):
    """Sum_{n=1}^N (c(n,C,p) + w(n,C,p)) with p = 1/sqrt(C0), assuming C0 > 1."""
    s0 = 2 * C + 2
    up = min(N, s0)
    # Crew m <= s0: proposer bribes floor((m-1)/2) zero-getters for 1 coin each.
    # Sum of floor(t/2) for t = 0..up-1:
    t = up - 1
    need_sum = (t // 2) * ((t + 1) // 2)
    total = up * C - need_sum
    if N <= s0:
        return total
    s = s0
    c_s = 0  # proposer of the s0 game keeps C - C = 0
    while s < N:
        # Next surviving crew m = 2s - 2d (d >= 1) or m = 2s (d = 0), where
        # d = s - floor(m/2) pirates must be bribed at price
        # q = floor((s - 2d)/sqrt(C0)) + 1 each; feasible iff d*q <= C.
        # Maximise feasible d. If d > sqrt(C) then q < sqrt(C), so it suffices
        # to check small d directly and, for each small q, the largest d that
        # could have that price.
        best_d = 0
        best_cost = 0

        def check(d):
            nonlocal best_d, best_cost
            if d <= 0 or 2 * d >= s or d <= best_d:
                return
            q = _floor_div_sqrt(s - 2 * d, C0) + 1
            if d * q <= C:
                best_d = d
                best_cost = d * q

        lim = math.isqrt(C) + 3
        for d in range(1, lim + 1):
            check(d)
        for q in range(1, lim + 1):
            # q = floor(gap/sqrt(C0)) + 1 with gap = s - 2d implies
            # d <= (s - (q-1)*sqrt(C0)) / 2; also d <= C // q.
            approx = (s - (q - 1) * math.sqrt(C0)) / 2
            cand = min(C // q, int(approx) + 3)
            for d in range(cand - 6, cand + 1):
                check(d)
        if best_d > 0:
            m_next = 2 * s - 2 * best_d
            cost_next = best_cost
        else:
            m_next = 2 * s
            cost_next = 0
        if m_next > N:
            cnt = N - s
            total += cnt * c_s + cnt * (cnt + 1) // 2
            break
        cnt = m_next - 1 - s  # death-phase crews s+1 .. m_next-1
        if cnt > 0:
            total += cnt * c_s + cnt * (cnt + 1) // 2
        c_s = C - cost_next
        total += c_s
        s = m_next
    return total


def solve():
    assert T(30, 3, 3) == 190
    assert T(50, 3, 31) == 385
    assert T(1000, 101, 101) == 142427
    total = sum(T(10**16, 10**k + 1, 10**k + 1) for k in range(1, 7))
    return f"{total % 10**9:09d}"


if __name__ == "__main__":
    print(solve())
