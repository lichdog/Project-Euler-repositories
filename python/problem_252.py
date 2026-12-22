"""Problem 252: Find the largest convex hole among the first 500 generated points.
Approach: Fix the lowest vertex of the hole and sort the other points by polar
angle around it.  A fan triangle is empty exactly when an angle at its first
vertex is a new minimum; dynamic programming over empty fan triangles with
left-turn transitions gives the best hole for that lowest vertex.
Answer: 104924.0
"""
import math

import numpy as np


def generated_points(count):
    state = 290797
    points = []
    for _ in range(count):
        coords = []
        for _ in range(2):
            state = state * state % 50515093
            coords.append(state % 2000 - 1000)
        points.append(tuple(coords))
    return points


def largest_hole(count):
    points = sorted(generated_points(count), key=lambda p: (p[1], p[0]))
    best = 0
    for index, p in enumerate(points):
        qs = points[index + 1:]
        if len(qs) < 2:
            continue
        qs.sort(key=lambda q: (math.atan2(q[1] - p[1], q[0] - p[0]),
                               (q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2))
        m = len(qs)
        q_array = np.array(qs, dtype=np.int64)
        p_array = np.array(p, dtype=np.int64)
        phi = np.full((m, m), np.inf)
        for j in range(m):
            v = q_array - q_array[j]
            u = p_array - q_array[j]
            cross = u[0] * v[:, 1] - u[1] * v[:, 0]
            dot = u[0] * v[:, 0] + u[1] * v[:, 1]
            phi[j, j + 1:] = np.arctan2(-cross[j + 1:], dot[j + 1:])
        previous = np.full((m, m), np.inf)
        if m > 1:
            previous[:, 1:] = np.minimum.accumulate(phi[:, :-1], axis=1)
        rel = q_array - p_array
        cross_p = (rel[:, 0][:, None] * rel[:, 1][None, :]
                   - rel[:, 1][:, None] * rel[:, 0][None, :])
        empty = (cross_p > 0) & (phi <= previous + 1e-12)
        outgoing = [[] for _ in range(m)]
        incoming = [[] for _ in range(m)]
        js, ks = np.nonzero(empty)
        for j, k in zip(js.tolist(), ks.tolist()):
            outgoing[j].append(k)
            incoming[k].append(j)
        dp = [[0] * m for _ in range(m)]
        for j in range(m):
            for k in outgoing[j]:
                dp[j][k] = int(cross_p[j, k])
        for j in range(m):
            qj = qs[j]
            for k in outgoing[j]:
                qk = qs[k]
                best_previous = 0
                for i in incoming[j]:
                    qi = qs[i]
                    turn = ((qj[0] - qi[0]) * (qk[1] - qi[1])
                            - (qj[1] - qi[1]) * (qk[0] - qi[0]))
                    if turn >= 0 and dp[i][j] > best_previous:
                        best_previous = dp[i][j]
                dp[j][k] += best_previous
        best = max(best, max(max(row) for row in dp))
    return best / 2


def solve():
    return f"{largest_hole(500):.1f}"


if __name__ == "__main__":
    print(solve())
