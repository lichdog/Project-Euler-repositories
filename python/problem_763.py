"""
Project Euler 763: Amoebas in a 3D Grid
https://projecteuler.net/problem=763

Last nine digits of the number of distinct arrangements after
10000 divisions in a three-dimensional grid.

Derivation
----------
Let I be the set of positions at which a division occurs and F the
final occupied set.  Removing the last division and inducting on the
number of divisions shows that no position divides twice: in the
arrangement before the last division, the dividing position p is
final and its three successors are empty; if p had already divided
before, p would be a forced point of its antidiagonal profile (see
below), and then one of its successors would still be final occupied,
a contradiction.  Hence, writing i(p) for the indicator of I and
f(p) for the indicator of F, counting arrivals at p gives

    i(p) + f(p) = i(p-e_x) + i(p-e_y) + i(p-e_z)      (p != origin),
    i(origin) + f(origin) = 1,

and the total number of divisions is |I|.

Group I by antidiagonals s = x+y+z and write S_s for the dividing
positions on diagonal s, represented by their (x, y) coordinates.
The predecessor count of a point q on diagonal s+1 is
[q in S_s] + [q-(1,0) in S_s] + [q-(0,1) in S_s].  Induction on the
number of divisions, using the last-division argument above, shows
that every non-empty S_s is a monotone path: its points can be
ordered p_0, ..., p_{m-1} (m = |S_s|) so that consecutive points
differ by (1,0) or (0,1), after permuting the coordinates.  Thus
S_s is encoded by a word of length m-1 over {E, N}.

For such a path the forced points of S_{s+1} (predecessor count 2,
hence in both I and F) are exactly p_1, ..., p_{m-1}; all other
candidates have predecessor count at most 1 and are optional.
An optional choice other than at the two ends of the path, choosing
both end appends, or choosing both start options creates a triangle
in S_{s+1} whose forced set on the next diagonal contains an
L-tromino {(a,b+1), (a+1,b), (a+1,b+1)}; the corner of that tromino
then has three dividing predecessors, which the last-division
argument rules out in a completed arrangement.  The same applies to
the "protrusion" start option (choosing the optional point beside
p_0 on the other side) unless the word is constant, in which case
the resulting profile is again a monotone path, with last run 1;
for a non-constant word the protrusion defect propagates along the
first run and meets the first turn, again forcing an L-tromino.
Hence the only choices that can occur in a completed arrangement
are, independently at the start and at the end of the word:

  start: drop p_0, or keep p_0 (and, for a constant word, the
         protrusion, which is then an extra way to reach last
         run 1);
  end:   append nothing, append the same letter as the last letter
         of the word, or append the other letter.

Consequently the future evolution depends only on m = |S_s| and
r = length of the last run of the word (1 <= r <= m-1; r = m-1
means the word is constant), together with the singleton state
(m, r) = (1, 0), from which the process may terminate.  The
transitions, with cost equal to the size of the next profile, are

  from (1, 0):  to (1, 0) with multiplicity 3, cost 1;
                to (2, 1) with multiplicity 3, cost 2;
  from (m, r), m >= 2:
    drop, no append:        to (m-1, r)   [r < m-1]  cost m-1
                            to (m-1, m-2) [r = m-1]  cost m-1
                            to (1, 0)     [m = 2]    cost 1
    drop, append same:      to (m, min(r+1, m-1))    cost m
    drop, append different: to (m, 1)                cost m
    keep, no append:        to (m, r)                cost m
    keep, append same:      to (m+1, r+1)            cost m+1
    keep, append different: to (m+1, 1)              cost m+1
    constant word only, protrusion, no append:
                            to (m, 1)                cost m
    constant word only, protrusion, append same:
                            to (m+1, 1)              cost m+1

The initial profile is the singleton at cost 1, and D(N) is the
number of walks whose total cost is N and which end in the
singleton state (D(0) = 1).  A profile of size m can first be
reached at cost m(m+1)/2 and needs a further m(m-1)/2 to shrink
back to a singleton, so m <= sqrt(N) = 100 for N = 10000.

The DP below evaluates this recurrence directly.  Writing V_u[c, r]
for the number of walks of total cost u ending in state (c, r),
all transitions into size c have cost c, so V_u[c, :] is computed
from the rows of sizes c-1, c, c+1 at time u-c; these rows for all
c are gathered and updated simultaneously with numpy.  The
singleton count s_u satisfies s_1 = 1 and
s_u = 3*s_{u-1} + V_{u-1}[2, 1] for u > 1.

Validation: this gives D(20) = 9204559704 and the last nine digits
of D(100) as 780166455, matching the problem statement; both are
asserted below from the computed table.

Answer: 798443574
"""

import numpy as np

MOD = 1_000_000_000


def count_arrangements(n: int) -> np.ndarray:
    """Return D[0..n] modulo MOD, using the (m, r) profile DP."""
    if n == 0:
        return np.array([1], dtype=np.int64)
    max_size = int(n ** 0.5) + 2
    buffer_len = 256  # > max transition cost max_size + 1
    # history[time % buffer_len, c, r] = V_time[c, r]
    history = np.zeros((buffer_len, max_size + 3, max_size + 3),
                       dtype=np.int64)
    singleton_hist = np.zeros(buffer_len, dtype=np.int64)
    sizes = np.arange(2, max_size + 1)
    rows = np.arange(len(sizes))

    answer = np.zeros(n + 1, dtype=np.int64)
    answer[0] = 1
    prev_singleton = 0
    prev_v21 = 0
    for used in range(1, n + 1):
        singleton = 1 if used == 1 else (3 * prev_singleton + prev_v21) % MOD
        answer[used] = singleton

        # Source rows at time used-c, for target sizes c = sizes:
        # down = row c+1 (drop transition), same = row c,
        # up = row c-1 (keep-and-append transition).
        times = (used - sizes) % buffer_len
        down = history[times, sizes + 1, :]
        same = history[times, sizes, :]
        up = history[times, sizes - 1, :]

        down_const = down[rows, sizes].copy()  # constant word, size c+1
        const_same = same[rows, sizes - 1]
        const_up = up[rows, sizes - 2]

        nxt = down
        nxt += same                       # drop-no-append and keep-no-append
        nxt[:, 2:] += same[:, 1:-1]       # drop, append same (r -> r+1)
        nxt[:, 2:] += up[:, 1:-1]         # keep, append same (r -> r+1)
        # Append different (reset r to 1), plus the extra protrusion
        # transition for constant words, from both same and up rows.
        nxt[:, 1] += (same.sum(axis=1) + const_same
                      + up.sum(axis=1) + const_up)
        # Constant-word caps: drop from a constant word of size c+1
        # and drop-append-same from a constant word of size c both
        # land at r = c-1.
        nxt[rows, sizes - 1] += down_const + const_same
        nxt[rows, sizes] = 0              # r = c is not a valid state
        if used >= 3:
            # Singleton -> (2, 1), multiplicity 3, cost 2.
            nxt[0, 1] += 3 * int(singleton_hist[(used - 2) % buffer_len])
        nxt %= MOD

        history[used % buffer_len, sizes, :] = nxt
        singleton_hist[used % buffer_len] = singleton
        prev_singleton = singleton
        prev_v21 = int(nxt[0, 1])
    return answer


def solve() -> int:
    table = count_arrangements(10000)
    # Checks against the values given in the problem statement:
    # D(20) = 9204559704 and D(100) ends in 780166455.
    assert table[20] == 9204559704 % MOD
    assert table[100] == 780166455
    answer = int(table[10000])
    print(f"{answer:09d}")
    return answer


if __name__ == "__main__":
    solve()
