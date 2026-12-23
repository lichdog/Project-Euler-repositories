"""Problem 938: Probability that black cards are the colour remaining from a deck process.
Approach: Ignoring black-black draws, which change nothing, red decreases by two with weight
r-1 and black decreases by one with weight 2b.  This gives a convex-combination recurrence
for P(r,b), evaluated row by row in long double arithmetic in an embedded C helper.
Answer: 0.2928967987
Link: https://projecteuler.net/problem=938
"""
import subprocess
import tempfile
import os

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv) {
    int R = atoi(argv[1]);
    int B = atoi(argv[2]);
    long double *prev = malloc((B + 1) * sizeof(long double));
    long double *cur = malloc((B + 1) * sizeof(long double));
    prev[0] = 0.0L;
    for (int b = 1; b <= B; b++) prev[b] = 1.0L; /* r = 0 */
    for (int r = 2; r <= R; r += 2) {
        cur[0] = 0.0L;
        long double wr = (long double)(r - 1);
        for (int b = 1; b <= B; b++) {
            long double wb = 2.0L * b;
            cur[b] = (wr * prev[b] + wb * cur[b - 1]) / (wr + wb);
        }
        long double *tmp = prev; prev = cur; cur = tmp;
    }
    printf("%.10Lf\n", prev[B]);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, "24690", "12345"], check=True,
                             capture_output=True, text=True)
    return out.stdout.strip()


if __name__ == "__main__":
    print(solve())
