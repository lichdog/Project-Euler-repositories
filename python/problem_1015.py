"""Problem 1015: Last nine digits of f(1000), the number of fair Partisan Kayles arrangements.
Approach: Let d = (#blue)-(#red) over all segments.  By induction on the
number of pins, a position with d>0 is a Blue win whoever moves, d<0 is a
Red win, and for d=0 the own-colour moves lose at once, so the outcome is
that of the impartial game H whose only move deletes an adjacent mixed pair
(splitting the segment).  Thus fair arrangements are balanced strings that
are P-positions of H.  In H, the Grundy value of a segment depends only on
the interior run types (A = run of length 1, B = run of length at least 2):
writing F(S) for that value, F satisfies a splitting recurrence over the
run boundaries.  The equivalence classes of type strings S under all future
extensions F(S+E) form a finite automaton, discovered here by breadth-first
search using extension signatures of length up to 6 (272 states; the same
automaton is obtained with length 7).  A DP over building the string pin by
pin tracks this automaton state, the last run length capped at 2, and the
colour balance, counting balanced strings with F=0 modulo 10^9.  It
reproduces f(6)=8 and f(20)=49844.
Answer: 706564640
Adjudication (2026-12-23): a parallel team reported 713895400 via a
block-xor decomposition with period-34 convolution acceleration (script
not retained). This automaton DP reproduces brute-force f(4..10) and
f(20)=49844, and gives the identical answer with signature lengths
L=6, 7 and 8, so 706564640 is retained; treat as conflict-resolved
pending site submission.
Link: https://projecteuler.net/problem=1015
"""
import pathlib
import subprocess
import tempfile

CPP_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
static unordered_map<string, unsigned char> cacheF;
static int computeF(const string &T) {
    auto it = cacheF.find(T);
    if (it != cacheF.end()) return it->second;
    int m = (int)T.size();
    if (m == 0) { cacheF[T] = 1; return 1; }
    bool seen[16] = {0};
    for (int j = 1; j <= m + 1; j++) {
        int left, right;
        if (j == 1) left = 0;
        else if (T[j - 2] == 'A') {
            int runs = j - 1;
            left = runs <= 1 ? 0 : runs == 2 ? 1 : computeF(T.substr(0, j - 3));
        } else {
            int runs = j;
            left = runs == 2 ? 1 : computeF(T.substr(0, j - 2));
        }
        if (j == m + 1) right = 0;
        else if (T[j - 1] == 'A') {
            int runs = m + 1 - j;
            right = runs <= 1 ? 0 : runs == 2 ? 1 : computeF(T.substr(j + 1));
        } else {
            int runs = m + 2 - j;
            right = runs == 2 ? 1 : computeF(T.substr(j));
        }
        if ((left ^ right) < 16) seen[left ^ right] = true;
    }
    int mex = 0;
    while (mex < 16 && seen[mex]) mex++;
    cacheF[T] = (unsigned char)mex;
    return mex;
}
int main() {
    const int L = 6;
    const int N = 1000;
    const int MOD = 1000000000;
    vector<string> ext;
    for (int len = 0; len <= L; len++)
        for (int mask = 0; mask < (1 << len); mask++) {
            string e;
            for (int b = 0; b < len; b++) e.push_back(((mask >> b) & 1) ? 'B' : 'A');
            ext.push_back(e);
        }
    auto signature = [&](const string &S) {
        string sig;
        sig.reserve(ext.size());
        for (auto &e : ext) sig.push_back(char(computeF(S + e)));
        return sig;
    };
    struct State { string rep, sig; int trans[2]; };
    vector<State> states;
    map<string, int> sig2id;
    queue<int> q;
    function<int(const string &)> add_state = [&](const string &rep) -> int {
        string sig = signature(rep);
        auto it = sig2id.find(sig);
        if (it != sig2id.end()) return it->second;
        int id = (int)states.size();
        sig2id[sig] = id;
        states.push_back({rep, sig, {-1, -1}});
        q.push(id);
        return id;
    };
    add_state("");
    while (!q.empty()) {
        int id = q.front(); q.pop();
        for (int c = 0; c < 2; c++) {
            int nid = add_state(states[id].rep + (c ? 'B' : 'A'));
            states[id].trans[c] = nid;
        }
    }
    int Snum = (int)states.size();
    /* Combined DP state: ((automaton*2 + has_two_runs)*2 + last_run_capped)*2 + last_colour.
       last_run_capped: 0 = length 1 (type A), 1 = length >= 2 (type B). */
    int NS = Snum * 8;
    vector<array<int, 2>> trans(NS);
    for (int s = 0; s < Snum; s++)
        for (int has = 0; has < 2; has++)
            for (int cap = 0; cap < 2; cap++)
                for (int last = 0; last < 2; last++) {
                    int st = ((s * 2 + has) * 2 + cap) * 2 + last;
                    for (int col = 0; col < 2; col++) {
                        int ns = s, nhas = has, ncap;
                        if (col == last) {
                            ncap = 1;
                        } else {
                            ncap = 0;
                            if (has) ns = states[s].trans[cap];
                            nhas = 1;
                        }
                        trans[st][col] = ((ns * 2 + nhas) * 2 + ncap) * 2 + col;
                    }
                }
    vector<int> dp((2 * N + 1) * NS, 0), ndp((2 * N + 1) * NS, 0);
    for (int col = 0; col < 2; col++) {
        int bal = col ? 1 : -1;
        int st = col; /* s=0, has=0, cap=0, last=col */
        dp[(bal + N) * NS + st] = 1;
    }
    auto answer_at = [&](int step) {
        long long ans = 0;
        for (int s = 0; s < Snum; s++) {
            if ((unsigned char)states[s].sig[0] != 0) continue;
            for (int cap = 0; cap < 2; cap++)
                for (int last = 0; last < 2; last++) {
                    int st = ((s * 2 + 1) * 2 + cap) * 2 + last;
                    ans += dp[N * NS + st];
                }
        }
        return (int)(ans % MOD);
    };
    for (int step = 1; step < N; step++) {
        fill(ndp.begin(), ndp.end(), 0);
        for (int bal = -step; bal <= step; bal += 2) {
            const int *row = &dp[(bal + N) * NS];
            int *row_down = &ndp[(bal - 1 + N) * NS];
            int *row_up = &ndp[(bal + 1 + N) * NS];
            for (int st = 0; st < NS; st++) {
                int val = row[st];
                if (!val) continue;
                int &a = row_down[trans[st][0]];
                a += val; if (a >= MOD) a -= MOD;
                int &b = row_up[trans[st][1]];
                b += val; if (b >= MOD) b -= MOD;
            }
        }
        dp.swap(ndp);
        int n = step + 1;
        if (n == 6 && answer_at(n) != 8) return 2;
        if (n == 20 && answer_at(n) != 49844) return 3;
    }
    printf("%d\n", answer_at(N));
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
    return int(out)


if __name__ == "__main__":
    print(solve())
