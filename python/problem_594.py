"""Problem 594: Count rhombus tilings of the octagon with alternating sides 4 and 2.
https://projecteuler.net/problem=594
Approach: A tiling is encoded by the four families of strips running across
the octagon, with a, b, a, b strips in the four directions. Strips from
different families cross exactly once (in one tile) and strips from the same
family never cross, so sweeping across the octagon turns the initial grouped
order of the strips into the reverse grouped order by adjacent swaps. Two
sweep orders give the same tiling exactly when they differ by commuting
disjoint swaps; equivalently a tiling is determined by, at each stage, which
of the currently adjacent crossings are minimal in the crossing poset.
Minimal crossings are pairwise disjoint. The DP state is the current strip
order together with the set of minimal crossings; it always performs the
leftmost minimal crossing, and the at most two newly adjacent crossings may
independently become minimal or stay blocked, subject to disjointness.
A compiled helper runs the memoised DP (packing assumes at most 12 strips,
which covers the target and the statement examples).
"""
import os
import subprocess
import tempfile

CPP_CODE = r'''
#include <bits/stdc++.h>
using namespace std;

static int N;
static vector<int> fam, rankv, endstate;
static unordered_map<unsigned long long, long long> memo;

static bool needs_crossing(const array<unsigned char, 12>& s, int i) {
    int x = s[i], y = s[i + 1];
    return fam[x] != fam[y] && rankv[x] > rankv[y];
}

// Count completions from strip order s whose set of minimal crossings is
// given by the bitmask `minimal` over adjacent positions.
static long long dp(array<unsigned char, 12> s, int minimal) {
    bool is_end = true;
    for (int i = 0; i < N; i++)
        if (s[i] != endstate[i]) { is_end = false; break; }
    if (is_end) return minimal == 0 ? 1 : 0;
    if (minimal == 0) return 0;

    unsigned long long key = (unsigned long long)minimal;
    for (int i = 0; i < N; i++)
        key |= (unsigned long long)s[i] << (11 + 4 * i);
    auto it = memo.find(key);
    if (it != memo.end()) return it->second;

    // Perform the leftmost minimal crossing (canonical sweep order).
    int pos = __builtin_ctz((unsigned)minimal);
    array<unsigned char, 12> ns = s;
    swap(ns[pos], ns[pos + 1]);
    int persistent = minimal & ~(1 << pos);

    // The only crossings that can newly become minimal are the newly
    // adjacent pairs next to the swapped strips.
    int newly[2], nn = 0;
    for (int q : {pos - 1, pos + 1})
        if (q >= 0 && q < N - 1 && needs_crossing(ns, q)) newly[nn++] = q;

    long long total = 0;
    for (int mask = 0; mask < (1 << nn); mask++) {
        int cand = persistent;
        bool ok = true;
        for (int idx = 0; idx < nn; idx++) {
            if (!(mask >> idx & 1)) continue;
            int q = newly[idx];
            // Minimal crossings must be pairwise disjoint, i.e. their
            // positions may not be adjacent.
            if ((q > 0 && (cand >> (q - 1) & 1)) || (cand >> (q + 1) & 1)) {
                ok = false;
                break;
            }
            cand |= 1 << q;
        }
        if (ok) total += dp(ns, cand);
    }
    memo[key] = total;
    return total;
}

int main(int argc, char** argv) {
    int a = atoi(argv[1]), b = atoi(argv[2]);
    int counts[4] = {a, b, a, b};
    vector<int> lines;
    for (int f = 0; f < 4; f++)
        for (int i = 0; i < counts[f]; i++) {
            fam.push_back(f);
            lines.push_back((int)lines.size());
        }
    N = (int)lines.size();
    for (int f = 3; f >= 0; f--) {
        int start = 0;
        for (int g = 0; g < f; g++) start += counts[g];
        for (int i = 0; i < counts[f]; i++) endstate.push_back(start + i);
    }
    rankv.assign(N, 0);
    for (int i = 0; i < N; i++) rankv[endstate[i]] = i;

    array<unsigned char, 12> s{};
    s.fill(0);
    for (int i = 0; i < N; i++) s[i] = (unsigned char)lines[i];

    vector<int> initial;
    for (int i = 0; i < N - 1; i++)
        if (needs_crossing(s, i)) initial.push_back(i);

    long long total = 0;
    for (int mask = 1; mask < (1 << (int)initial.size()); mask++) {
        int cand = 0;
        bool ok = true;
        for (size_t idx = 0; idx < initial.size(); idx++) {
            if (!(mask >> idx & 1)) continue;
            int q = initial[idx];
            if ((q > 0 && (cand >> (q - 1) & 1)) || (cand >> (q + 1) & 1)) {
                ok = false;
                break;
            }
            cand |= 1 << q;
        }
        if (ok) total += dp(s, cand);
    }
    printf("%lld\n", total);
    return 0;
}
'''


def tiling_count(a=4, b=2):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "rhombus_tilings.cpp")
        binary = os.path.join(tmp, "rhombus_tilings")
        with open(source, "w") as f:
            f.write(CPP_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output([binary, str(a), str(b)], text=True)
    return int(output)


def solve():
    return tiling_count(4, 2)


if __name__ == "__main__":
    print(solve())
