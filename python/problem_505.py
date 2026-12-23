"""Problem 505: Bidirectional recurrence A(10^12).
https://projecteuler.net/problem=505
Approach: Complementing y_n at odd depth turns the recursion into a min/max
game on the binary tree: even-depth nodes minimise, odd-depth nodes maximise,
and a leaf at depth d pays x(k) if d is even and 2^60-1-x(k) if d is odd.
The game is solved by alpha-beta search with aspiration windows around a
greedy-rollout guess.  Move ordering uses the midpoint of an interval bound
for the leaf payoff: over the remaining steps the unreduced leaf value is a
positive linear form in the current pair (x(k), x(parent)), whose minimum and
maximum over all continuations are obtained by always taking the smaller,
respectively larger, child; if that interval does not wrap modulo 2^60 it
bounds the payoff and prunes the node.  The search is in a small compiled
helper.
"""
import os
import re
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
typedef long long i64;
typedef unsigned __int128 u128;
static const u64 M = (1ULL << 60) - 1;
static const u64 MOD = 1ULL << 60;
static u64 n;
static int nb;
static u128 Pmin[45], Qmin[45], Pmax[45], Qmax[45];

static void init_coeff(void) {
    Pmin[0] = 1; Qmin[0] = 0; Pmax[0] = 1; Qmax[0] = 0;
    for (int s = 1; s < 45; s++) {
        u128 pb = (s == 1 ? (u128)0 : Pmin[s - 2]);
        u128 qb = (s == 1 ? (u128)1 : Qmin[s - 2]);
        Pmin[s] = 2 * Pmin[s - 1] + 3 * pb;
        Qmin[s] = 2 * Qmin[s - 1] + 3 * qb;
        pb = (s == 1 ? (u128)0 : Pmax[s - 2]);
        qb = (s == 1 ? (u128)1 : Qmax[s - 2]);
        Pmax[s] = 3 * Pmax[s - 1] + 2 * pb;
        Qmax[s] = 3 * Qmax[s - 1] + 2 * qb;
    }
}

/* Remaining steps to a leaf from k (< n): t, and possibly t-1. */
static int remaining_steps(u64 k) {
    int t = nb - (64 - __builtin_clzll(k));
    if (t < 0) t = 0;
    if ((k << t) < n) t++;
    else if (t > 0 && (k << (t - 1)) >= n) t--;
    return t;
}

static int payoff_bounds(u64 k, int depth, u64 a, u64 b,
                         u64 *lower, u64 *upper) {
    int t = remaining_steps(k);
    *lower = M;
    *upper = 0;
    for (int idx = 0; idx < 2; idx++) {
        int s;
        if (idx == 0) {
            if (!(t >= 2 && (((k + 1) << (t - 1)) > n))) continue;
            s = t - 1;
        } else {
            s = t;
        }
        u128 L, U;
        if (s == 0) {
            L = a; U = a;
        } else if (a >= b) {
            L = Pmin[s] * a + Qmin[s] * b;
            U = Pmax[s] * a + Qmax[s] * b;
        } else {
            L = Pmin[s - 1] * (3 * (u128)a + 2 * (u128)b) + Qmin[s - 1] * a;
            U = Pmax[s - 1] * (2 * (u128)a + 3 * (u128)b) + Qmax[s - 1] * a;
        }
        if (U - L >= MOD) return 0;
        if (L / MOD != U / MOD) return 0;
        u64 l = (u64)(L % MOD), u = (u64)(U % MOD), lo, hi;
        if (((depth + s) & 1) == 0) { lo = l; hi = u; }
        else { lo = M - u; hi = M - l; }
        if (lo < *lower) *lower = lo;
        if (hi > *upper) *upper = hi;
    }
    return 1;
}

static u64 score_child(u64 kk, int depth, u64 xx) {
    if (kk >= n) return ((depth + 1) & 1) ? (M - xx) : xx;
    int t = remaining_steps(kk);
    return ((depth + 1 + t) & 1) ? (M - xx) : xx;
}

static u64 eval_child(u64 kk, int depth, u64 xx, u64 parent_x) {
    u64 sc = score_child(kk, depth, xx);
    if (kk >= n) return sc;
    u64 lower, upper;
    if (!payoff_bounds(kk, depth + 1, xx, parent_x, &lower, &upper))
        return sc;
    return (lower + upper) / 2;
}

static i64 search_rec(u64 k, int depth, u64 xk, u64 xp, i64 alpha, i64 beta) {
    if (k >= n) return (i64)((depth & 1) ? (M - xk) : xk);
    u64 lower, upper;
    if (payoff_bounds(k, depth, xk, xp, &lower, &upper)) {
        if ((depth & 1) == 0 && (i64)lower >= beta) return (i64)lower;
        if ((depth & 1) == 1 && (i64)upper <= alpha) return (i64)upper;
    }
    u64 x0 = (3 * xk + 2 * xp) & M;
    u64 x1 = (2 * xk + 3 * xp) & M;
    u64 score0 = eval_child(2 * k, depth, x0, xk);
    u64 score1 = eval_child(2 * k + 1, depth, x1, xk);
    int first_left = ((depth & 1) == 0) ? (score0 < score1) : (score0 > score1);
    if ((depth & 1) == 0) {
        i64 value;
        if (first_left) {
            value = search_rec(2 * k, depth + 1, x0, xk, alpha, beta);
            if (value < beta) beta = value;
            if (beta > alpha) {
                i64 v = search_rec(2 * k + 1, depth + 1, x1, xk, alpha, beta);
                if (v < value) value = v;
            }
        } else {
            value = search_rec(2 * k + 1, depth + 1, x1, xk, alpha, beta);
            if (value < beta) beta = value;
            if (beta > alpha) {
                i64 v = search_rec(2 * k, depth + 1, x0, xk, alpha, beta);
                if (v < value) value = v;
            }
        }
        return value;
    } else {
        i64 value;
        if (first_left) {
            value = search_rec(2 * k, depth + 1, x0, xk, alpha, beta);
            if (value > alpha) alpha = value;
            if (alpha < beta) {
                i64 v = search_rec(2 * k + 1, depth + 1, x1, xk, alpha, beta);
                if (v > value) value = v;
            }
        } else {
            value = search_rec(2 * k + 1, depth + 1, x1, xk, alpha, beta);
            if (value > alpha) alpha = value;
            if (alpha < beta) {
                i64 v = search_rec(2 * k, depth + 1, x0, xk, alpha, beta);
                if (v > value) value = v;
            }
        }
        return value;
    }
}

static u64 greedy_guess(void) {
    u64 k = 1, xk = 1, xp = 0;
    int depth = 0;
    while (k < n) {
        u64 x0 = (3 * xk + 2 * xp) & M;
        u64 x1 = (2 * xk + 3 * xp) & M;
        u64 s0 = score_child(2 * k, depth, x0);
        u64 s1 = score_child(2 * k + 1, depth, x1);
        int first_left = ((depth & 1) == 0) ? (s0 < s1) : (s0 > s1);
        if (first_left) { k = 2 * k; xp = xk; xk = x0; }
        else { k = 2 * k + 1; xp = xk; xk = x1; }
        depth++;
    }
    return (depth & 1) ? (M - xk) : xk;
}

int main(int argc, char **argv) {
    init_coeff();
    n = strtoull(argv[1], NULL, 10);
    nb = 64 - __builtin_clzll(n);
    i64 guess = (i64)greedy_guess();
    i64 width = 10000000000000000LL;
    i64 alpha = guess;
    i64 beta = guess + width;
    if (beta > (i64)M + 1) beta = (i64)M + 1;
    for (int iter = 0; iter < 100; iter++) {
        i64 result = search_rec(1, 0, 1, 0, alpha, beta);
        if (result > alpha && result < beta) {
            printf("answer=%lld\n", result);
            return 0;
        }
        if (result >= beta) {
            if (beta == (i64)M + 1) {
                printf("answer=%lld\n", result);
                return 0;
            }
            alpha = result;
            width *= 4;
            beta = alpha + width;
            if (beta > (i64)M + 1) beta = (i64)M + 1;
        } else {
            /* result <= alpha: result is an upper bound */
            if (alpha == -1) {
                printf("answer=%lld\n", result);
                return 0;
            }
            beta = result;
            width *= 4;
            alpha = beta - width;
            if (alpha < -1) alpha = -1;
        }
    }
    return 1;
}
"""


def solve(n=10**12):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "bidirectional.c")
        binary = os.path.join(tmp, "bidirectional")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-o", binary, source],
            check=True,
        )
        output = subprocess.check_output([binary, str(n)], text=True)
    return int(re.search(r"answer=(\d+)", output).group(1))


if __name__ == "__main__":
    print(solve())
