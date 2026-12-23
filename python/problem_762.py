"""
Project Euler 762: Amoebas in a 2D Grid
https://projecteuler.net/problem=762

Last nine digits of the number of distinct arrangements after
100000 divisions on a grid with 4 rows and infinitely many columns.

Approach: reverse the process column by column.  Let c_x in N^4 count,
for each row, how many amoebas in column x ever divided, and let
f_x in {0,1}^4 be the final occupancy of column x.  Counting
arrivals into column x gives
    f_x = c_{x-1} + shift(c_{x-1}) - c_x,
where shift rotates the rows by one.  A terminating arrangement
starts with c_0 = (1,0,0,0), ends with c_X = 0, and has
sum_x |f_x| = N + 1.  If sum(c_x) > 4 then the sum strictly
increases at every later column, so such a state can never
terminate; hence only finitely many carry states occur (49 non-zero
states, 153 transitions).  Counting paths through this finite
automaton by total weight |f_x|, with zero-weight transitions
closed in order of increasing sum(c), gives C(2) = 2,
C(10) = 1301, C(20) = 5895236 and the last nine digits of C(100)
as 125923036.  The dynamic program modulo 10^9 for N = 100000 runs
in an embedded C helper.

Answer: 285528863
"""

import subprocess
import tempfile
from collections import deque
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>

int main(int argc, char **argv) {
    int S, start, zero;
    if (scanf("%d %d %d", &S, &start, &zero) != 3) return 1;
    int *sums = malloc(S * sizeof(int));
    for (int i = 0; i < S; i++) {
        if (scanf("%d", &sums[i]) != 1) return 1;
    }
    int from[1000], to[1000], wt[1000], T = 0;
    while (scanf("%d %d %d", &from[T], &to[T], &wt[T]) == 3) T++;
    int N = atoi(argv[1]);
    int W = N + 1;
    const int MOD = 1000000000;
    int *dp = calloc((size_t)(W + 1) * S, sizeof(int));
    dp[start] = 1;
    int order[100];
    for (int i = 0; i < S; i++) order[i] = i;
    for (int i = 0; i < S; i++)
        for (int j = i + 1; j < S; j++)
            if (sums[order[j]] < sums[order[i]]) {
                int t = order[i]; order[i] = order[j]; order[j] = t;
            }
    for (int w = 0; w <= W; w++) {
        for (int oi = 0; oi < S; oi++) {
            int i = order[oi];
            int val = dp[(size_t)w * S + i];
            if (!val) continue;
            for (int t = 0; t < T; t++) {
                if (from[t] == i && wt[t] == 0) {
                    int *d = &dp[(size_t)w * S + to[t]];
                    *d = (*d + val) % MOD;
                }
            }
        }
        if (w == W) break;
        for (int t = 0; t < T; t++) {
            if (!wt[t] || w + wt[t] > W) continue;
            int val = dp[(size_t)w * S + from[t]];
            if (!val) continue;
            int *d = &dp[(size_t)(w + wt[t]) * S + to[t]];
            *d = (*d + val) % MOD;
        }
    }
    printf("%09d\n", dp[(size_t)W * S + zero]);
    return 0;
}
"""


def build_automaton():
    start = (1, 0, 0, 0)

    def transitions(c):
        shift = (c[3], c[0], c[1], c[2])
        base = tuple(c[i] + shift[i] for i in range(4))
        for mask in range(16):
            f = tuple((mask >> i) & 1 for i in range(4))
            nxt = tuple(base[i] - f[i] for i in range(4))
            if any(v < 0 for v in nxt) or sum(nxt) > 4:
                continue
            yield nxt, sum(f)

    states = {start}
    queue = deque([start])
    trans = {}
    while queue:
        c = queue.popleft()
        if c == (0, 0, 0, 0):
            trans[c] = []
            continue
        lst = list(transitions(c))
        trans[c] = lst
        for nxt, _ in lst:
            if nxt not in states:
                states.add(nxt)
                queue.append(nxt)
    ordered = sorted(states, key=lambda c: (sum(c), c))
    index = {c: i for i, c in enumerate(ordered)}
    lines = [f"{len(ordered)} {index[start]} {index[(0, 0, 0, 0)]}"]
    lines.extend(str(sum(c)) for c in ordered)
    for c in ordered:
        for nxt, weight in trans[c]:
            lines.append(f"{index[c]} {index[nxt]} {weight}")
    return "\n".join(lines) + "\n"


def compute(n: int) -> str:
    automaton = build_automaton()
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", str(binary), str(source)], check=True)
        output = subprocess.run(
            [str(binary), str(n)],
            input=automaton,
            check=True,
            capture_output=True,
            text=True,
        ).stdout.strip()
    return output


def solve() -> str:
    answer = compute(100000)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
