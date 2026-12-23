"""Problem 928: Hands whose hand score equals their cribbage score.
Approach: Split the ranks into 1-6 and 7-13 and enumerate the count vector
(c_r in 0..4) of each half, weighted by prod C(4,c_r).  For each half record
A = hand score - pair score - internal run score (excluding the run segment
touching the split), that boundary segment, and the subset-sum counts needed
for fifteens.  Fifteens crossing the split only need the first half's subset
counts at sums 0,1,5,6,7,8,15, since the second half's cards have values
7,8,9,10.  An embedded C helper checks all pairs of half-configurations
against A1+A2 = boundary run score + 2*(number of fifteens).
Answer: 81108001093
Link: https://projecteuler.net/problem=928
"""
import os
import subprocess
import tempfile

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef struct { int A, l, p; int poly[7]; long long w; } First;
typedef struct { int A, l, p, c7, c8, c9, tot10; long long w; } Second;
int comb4[5] = {1, 4, 6, 4, 1};
int main(void) {
    First *first = malloc(20000 * sizeof(First));
    int nf = 0;
    for (int code = 0; code < 15625; code++) {
        int counts[6], tmp = code;
        for (int i = 0; i < 6; i++) { counts[i] = tmp % 5; tmp /= 5; }
        int H = 0, pairs = 0;
        long long w = 1;
        for (int i = 0; i < 6; i++) {
            H += (i + 1) * counts[i];
            pairs += counts[i] * (counts[i] - 1);
            w *= comb4[counts[i]];
        }
        int runs = 0, suffix_len = 0, suffix_prod = 1;
        for (int i = 0; i < 6; ) {
            if (!counts[i]) { i++; continue; }
            int j = i, prod = 1;
            while (j < 6 && counts[j]) { prod *= counts[j]; j++; }
            int len = j - i;
            if (j == 6) { suffix_len = len; suffix_prod = prod; }
            else if (len >= 3) runs += len * prod;
            i = j;
        }
        int poly[16] = {0};
        poly[0] = 1;
        for (int i = 0; i < 6; i++) {
            int v = i + 1, c = counts[i];
            int npoly[16];
            memcpy(npoly, poly, sizeof(poly));
            for (int k = 1; k <= c; k++) {
                int coeff = 1;
                for (int t = 1; t <= k; t++) coeff = coeff * (c - t + 1) / t;
                for (int s = 0; s + k * v < 16; s++)
                    npoly[s + k * v] += poly[s] * coeff;
            }
            memcpy(poly, npoly, sizeof(poly));
        }
        int A = H - pairs - runs;
        if (A < -172) continue;  /* A2 <= 172 and A1+A2 >= 0 is necessary */
        first[nf].A = A;
        first[nf].l = suffix_len;
        first[nf].p = suffix_prod;
        first[nf].w = w;
        int idx[7] = {0, 1, 5, 6, 7, 8, 15};
        for (int i = 0; i < 7; i++) first[nf].poly[i] = poly[idx[i]];
        nf++;
    }
    Second *second = malloc(100000 * sizeof(Second));
    int ns = 0;
    int vals[7] = {7, 8, 9, 10, 10, 10, 10};
    for (int code = 0; code < 78125; code++) {
        int counts[7], tmp = code;
        for (int i = 0; i < 7; i++) { counts[i] = tmp % 5; tmp /= 5; }
        int H = 0, pairs = 0;
        long long w = 1;
        for (int i = 0; i < 7; i++) {
            H += vals[i] * counts[i];
            pairs += counts[i] * (counts[i] - 1);
            w *= comb4[counts[i]];
        }
        int runs = 0, prefix_len = 0, prefix_prod = 1;
        for (int i = 0; i < 7; ) {
            if (!counts[i]) { i++; continue; }
            int j = i, prod = 1;
            while (j < 7 && counts[j]) { prod *= counts[j]; j++; }
            int len = j - i;
            if (i == 0) { prefix_len = len; prefix_prod = prod; }
            else if (len >= 3) runs += len * prod;
            i = j;
        }
        int A = H - pairs - runs;
        if (A < -34) continue;  /* A1 <= 34 and A1+A2 >= 0 is necessary */
        second[ns].A = A;
        second[ns].l = prefix_len;
        second[ns].p = prefix_prod;
        second[ns].c7 = counts[0];
        second[ns].c8 = counts[1];
        second[ns].c9 = counts[2];
        second[ns].tot10 = counts[3] + counts[4] + counts[5] + counts[6];
        second[ns].w = w;
        ns++;
    }
    long long total = 0;
    for (int i = 0; i < nf; i++) {
        for (int j = 0; j < ns; j++) {
            int sumA = first[i].A + second[j].A;
            if (sumA < 0) continue;
            int run_cross = 0;
            if (first[i].l > 0 && second[j].l > 0) {
                int len = first[i].l + second[j].l;
                if (len >= 3) run_cross = len * first[i].p * second[j].p;
            } else if (first[i].l >= 3) run_cross = first[i].l * first[i].p;
            else if (second[j].l >= 3) run_cross = second[j].l * second[j].p;
            if (run_cross > sumA) continue;
            int c7 = second[j].c7, c8 = second[j].c8;
            long long fifteens = first[i].poly[6]
                + (long long)first[i].poly[5] * c7
                + (long long)first[i].poly[4] * c8
                + (long long)first[i].poly[3] * second[j].c9
                + (long long)first[i].poly[2] * second[j].tot10
                + (long long)first[i].poly[1] * (c7 * (c7 - 1) / 2)
                + (long long)first[i].poly[0] * c7 * c8;
            if (sumA - run_cross - 2 * fifteens == 0)
                total += first[i].w * second[j].w;
        }
    }
    printf("%lld\n", total - 1);  /* exclude the empty hand */
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as tmp:
        src = os.path.join(tmp, "sol.c")
        exe = os.path.join(tmp, "sol")
        with open(src, "w") as f:
            f.write(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", exe, src], check=True)
        out = subprocess.run([exe], check=True, capture_output=True, text=True)
    return out.stdout.strip()


if __name__ == "__main__":
    print(solve())
