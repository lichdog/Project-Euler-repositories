"""Problem 1012: Rock Paper Scissors; find S(10^5) to ten decimal places.
Approach: For a candidate equilibrium whose support is an interval
[L,U] of odd length 2k+1 ending at U=n or U=n-1, write f_i for the
expected payoff of pure choice i against the mixed strategy p.
Splitting f_i into prefix/suffix parity masses and weighted sums
(sum of (2j-1)p_j by parity) shows p_i is an affine function of the
four parity totals (T0,T1,W0,W1); iterating i=L..U builds p as a
linear function of those totals in O(k) time, and consistency of the
totals plus sum p=1 gives a 4x4 linear system.  A candidate is only
accepted after direct verification that p>=0, f_i=0 on the support,
and f_i<=0 off it (for i<L, f_i is increasing in i within each parity
class, so checking L-1 and L-2 suffices; above U there is at most
i=n).  By the stated uniqueness of the equilibrium, an accepted
candidate gives P(n)=p_n (or 0 when U=n-1).  k is searched near the
previous n's value, with a full search as fallback.  The embedded C++
checks P(3), P(4), P(10), S(10) and S(100) against the statement.
Answer: 75.0073936754
Link: https://projecteuler.net/problem=1012
"""
import pathlib
import subprocess
import tempfile

CPP_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
typedef long double ld;

// Try support [U-2k, U]; on success set Pn and return true.
static bool candidate(int n, int k, int U, ld &Pn) {
    int L = U - 2 * k;
    if (L < 1 || k < 1) return false;
    int m = 2 * k + 1;
    vector<array<ld, 4>> P(m);
    ld pm[2][4] = {};
    ld pw[2][4] = {};
    for (int t = 0; t < m; t++) {
        int i = L + t;
        int s = i & 1, o = 1 - s;
        array<ld, 4> vec;
        for (int c = 0; c < 4; c++)
            vec[c] = -(pm[s][c] - pm[o][c]) + (pw[o][c] - pw[s][c]) / (2 * i - 1);
        vec[o] -= 1.0L;
        vec[2 + s] += 1.0L / (2 * i - 1);
        P[t] = vec;
        for (int c = 0; c < 4; c++) {
            pm[s][c] += vec[c];
            pw[s][c] += (2 * i - 1) * vec[c];
        }
    }
    // Equations: mass0=T0, mass1=T1, W0 consistent, sum p = 1.
    ld A[4][5] = {};
    for (int c = 0; c < 4; c++) {
        A[0][c] = pm[0][c];
        A[1][c] = pm[1][c];
        A[2][c] = pw[0][c];
        A[3][c] = pm[0][c] + pm[1][c];
    }
    A[0][0] -= 1; A[1][1] -= 1; A[2][2] -= 1;
    A[3][4] = 1.0L;
    for (int col = 0, row = 0; col < 4; col++, row++) {
        int piv = row;
        for (int r = row; r < 4; r++)
            if (fabsl(A[r][col]) > fabsl(A[piv][col])) piv = r;
        if (fabsl(A[piv][col]) < 1e-30L) return false;
        if (piv != row)
            for (int c = 0; c < 5; c++) swap(A[piv][c], A[row][c]);
        for (int r = 0; r < 4; r++) {
            if (r == row) continue;
            ld f = A[r][col] / A[row][col];
            for (int c = col; c < 5; c++) A[r][c] -= f * A[row][c];
        }
    }
    ld x[4];
    for (int i = 0; i < 4; i++) x[i] = A[i][4] / A[i][i];
    vector<ld> p(m);
    for (int t = 0; t < m; t++) {
        p[t] = 0;
        for (int c = 0; c < 4; c++) p[t] += P[t][c] * x[c];
        if (p[t] < -1e-12L) return false;
    }
    // Totals from p itself.
    ld T[2] = {}, W[2] = {};
    for (int t = 0; t < m; t++) {
        int i = L + t;
        T[i & 1] += p[t];
        W[i & 1] += (2 * i - 1) * p[t];
    }
    if (fabsl(T[0] + T[1] - 1) > 1e-12L) return false;
    if (fabsl(T[0] - x[0]) > 1e-9L || fabsl(T[1] - x[1]) > 1e-9L) return false;
    if (fabsl(W[0] - x[2]) > 1e-7L || fabsl(W[1] - x[3]) > 1e-7L) return false;
    // f_i = 0 on support, via prefix aggregates.
    ld preM[2] = {}, preW[2] = {};
    for (int t = 0; t < m; t++) {
        int i = L + t;
        int s = i & 1, o = 1 - s;
        ld fi = (2 * i - 1) * (preM[s] + (T[o] - preM[o]))
              - (preW[o] + (W[s] - preW[s] - (2 * i - 1) * p[t]));
        if (fabsl(fi) > 1e-7L) return false;
        preM[s] += p[t];
        preW[s] += (2 * i - 1) * p[t];
    }
    // f_i <= 0 below support (largest i of each parity suffices).
    for (int i = max(1, L - 2); i < L; i++) {
        int s = i & 1, o = 1 - s;
        ld fi = (2 * i - 1) * T[o] - W[s];
        if (fi > 1e-9L) return false;
    }
    // f_i <= 0 above support (at most i=n when U=n-1).
    for (int i = U + 1; i <= n; i++) {
        int s = i & 1, o = 1 - s;
        ld fi = (2 * i - 1) * T[s] - W[o];
        if (fi > 1e-9L) return false;
    }
    Pn = (U == n) ? p[m - 1] : 0.0L;
    if (Pn < 0 && Pn > -1e-12L) Pn = 0;
    return true;
}

int main() {
    const int N = 100000;
    ld S = 0;
    int kprev = 1;
    long long fallbacks = 0;
    for (int n = 3; n <= N; n++) {
        ld Pn = 0;
        bool found = false;
        int kfound = kprev;
        for (int dk = -1; dk <= 2 && !found; dk++) {
            int k = kprev + dk;
            if (k < 1) continue;
            for (int U : {n, n - 1}) {
                if (candidate(n, k, U, Pn)) { found = true; kfound = k; break; }
            }
        }
        if (!found) {
            fallbacks++;
            for (int k = 1; 2 * k + 1 <= n && !found; k++) {
                for (int U : {n, n - 1}) {
                    if (candidate(n, k, U, Pn)) { found = true; kfound = k; break; }
                }
            }
        }
        if (!found) { fprintf(stderr, "no candidate n=%d\n", n); return 2; }
        kprev = kfound;
        S += Pn;
        if (n == 3 && fabsl(Pn - 1.0L / 9) > 1e-12L) return 3;
        if (n == 4 && fabsl(Pn - 0.2L) > 1e-12L) return 4;
        if (n == 10) {
            if (fabsl(Pn - 0.0479638009L) > 1e-9L) return 5;
            if (fabsl(S - 1.1546112276L) > 1e-9L) return 6;
        }
        if (n == 100 && fabsl(S - 4.8779925686L) > 1e-9L) return 7;
    }
    fprintf(stderr, "fallbacks=%lld final_k=%d S=%.15Lf\n", fallbacks, kprev, S);
    printf("%.10Lf\n", S);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = pathlib.Path(td) / "sol.cpp"
        exe = pathlib.Path(td) / "sol"
        src.write_text(CPP_CODE)
        subprocess.run(["g++", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.check_output([str(exe)])
    return out.decode().strip()


if __name__ == "__main__":
    print(solve())
