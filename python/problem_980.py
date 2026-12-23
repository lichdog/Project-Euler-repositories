"""Problem 980: Ordered pairs of generated length-50 blocks whose
concatenation is neutral under the insert-pair / expand / swap operations.
Approach: Reading x,y,z as quaternion units i,j,k, insertion and swapping
flip the product's sign while expansion preserves it; tracking length and
step parity gives the invariant product = (-1)^(steps+length). Hence a
length-100 concatenation is neutral only if its quaternion product is 1,
and conversely any such string reduces to the empty string (sort by swaps,
delete equal pairs, contract a remaining xyz) in an even number of steps,
whose reversal is a valid even-step construction. So blocks are tallied
by their quaternion value (8 states) in an embedded C helper and paired
with inverse values.
Answer: 124999683766
Link: https://projecteuler.net/problem=980
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
/* state = sign*4 + axis, axis 0=1,1=x,2=y,3=z; letter axis = b+1 */
static const int AXIS[4][4] = {{0,1,2,3},{1,0,3,2},{2,3,0,1},{3,2,1,0}};
static const int SIGN[4][4] = {{0,0,0,0},{0,1,0,1},{0,1,1,0},{0,0,1,1}};
int main(int argc, char **argv) {
    long long n = atoll(argv[1]);
    long long cnt[8] = {0};
    long long a = 88888888LL;
    for (long long i = 0; i < n; i++) {
        int state = 0;
        for (int j = 0; j < 50; j++) {
            int letter = (int)(a % 3) + 1;
            int axis = state % 4, sign = state / 4;
            state = (sign ^ SIGN[axis][letter]) * 4 + AXIS[axis][letter];
            a = (8888LL * a) % 888888883LL;
        }
        cnt[state]++;
    }
    long long total = 0;
    for (int s = 0; s < 8; s++) {
        int inv = (s % 4 == 0) ? s : (s ^ 4);
        total += cnt[s] * cnt[inv];
    }
    printf("%lld\n", total);
    return 0;
}
"""


def count_pairs(n):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O2", "-std=c11", src, "-o", exe], check=True)
        out = subprocess.run([exe, str(n)], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


def solve():
    assert count_pairs(10) == 13
    assert count_pairs(100) == 1224
    return count_pairs(10 ** 6)


if __name__ == "__main__":
    print(solve())
