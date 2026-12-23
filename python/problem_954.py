"""Problem 954: Count heptaphobic numbers below 10^13.
Approach: Group digit positions by their weight w = 10^e mod 7 (six classes). For a
number with value V mod 7, swapping digits a (weight w) and b (weight u) gives a
multiple of 7 iff a - b = V/(w-u) mod 7, so for fixed V the condition depends only
on the set of digit residues present in each class (plus a leading-zero exemption
for swaps moving 0 into the leading position). For each length and each V != 0, DP
over the six classes with state (residue-set masks of processed classes, digit-sum
mod 7) counts assignments whose total value is V and with no forbidden swap; an
embedded C++ helper runs the DP.
Answer: 736463823
Link: https://projecteuler.net/problem=954
"""
import os
import subprocess
import tempfile

CPP_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
struct U64Hash {
    size_t operator()(unsigned long long x) const {
        x += 0x9e3779b97f4a7c15ULL;
        x = (x ^ (x >> 30)) * 0xbf58476d1ce4e5b9ULL;
        x = (x ^ (x >> 27)) * 0x94d049bb133111ebULL;
        return (size_t)(x ^ (x >> 31));
    }
};
int main(int argc, char** argv) {
    int Lmax = argc > 1 ? atoi(argv[1]) : 13;
    // bad[delta][D1][D2]: some a in D1, b in D2 with a - b = delta (mod 7).
    static bool bad[7][128][128];
    for (int delta = 0; delta < 7; delta++)
        for (int D1 = 0; D1 < 128; D1++)
            for (int a = 0; a < 7; a++) if (D1 >> a & 1) {
                int b = (a - delta + 7) % 7;
                for (int D2 = 0; D2 < 128; D2++)
                    if (D2 >> b & 1) bad[delta][D1][D2] = true;
            }
    const int inv7[7] = {0, 1, 4, 5, 2, 3, 6};
    long long grand = 0;
    for (int L = 1; L <= Lmax; L++) {
        map<int, vector<int>> classes;
        for (int e = 0; e < L; e++) {
            int w = 1;
            for (int i = 0; i < e; i++) w = w * 10 % 7;
            classes[w].push_back(e);
        }
        int lead_e = L - 1, lead_w = 1;
        for (int i = 0; i < lead_e; i++) lead_w = lead_w * 10 % 7;
        // Leading class first (so the zero-exemption can be checked and then
        // forgotten), then the rest by increasing size.
        vector<int> ordered = {lead_w};
        vector<int> rest;
        for (auto& kv : classes) if (kv.first != lead_w) rest.push_back(kv.first);
        sort(rest.begin(), rest.end(),
             [&](int a, int b) { return classes[a].size() < classes[b].size(); });
        ordered.insert(ordered.end(), rest.begin(), rest.end());
        struct Opt { int D, Dnon, lead_res, zero_only, s; long long cnt; };
        vector<vector<Opt>> class_opts;
        for (int ci = 0; ci < (int)ordered.size(); ci++) {
            int w = ordered[ci];
            auto es = classes[w];
            map<tuple<int,int,int,int,int>, long long> mp;
            int total = 1;
            for (size_t i = 0; i < es.size(); i++) total *= 10;
            for (int code = 0; code < total; code++) {
                int tmp = code;
                vector<int> digits(es.size());
                for (size_t i = 0; i < es.size(); i++) {
                    digits[i] = tmp % 10; tmp /= 10;
                }
                bool ok = true, has0 = false, has7 = false;
                int D = 0, Dnon = 0, s = 0, lead_res = -1;
                for (size_t i = 0; i < es.size(); i++) {
                    int e = es[i], d = digits[i];
                    if (e == lead_e && d == 0) ok = false;
                    int r = d % 7;
                    D |= 1 << r; s = (s + r) % 7;
                    if (e == lead_e) lead_res = r; else Dnon |= 1 << r;
                    has0 |= d == 0; has7 |= d == 7;
                }
                if (!ok) continue;
                if (ci == 0) mp[{D, Dnon, lead_res, 0, s}]++;
                else mp[{D, 0, -1, (has0 && !has7) ? 1 : 0, s}]++;
            }
            vector<Opt> opts;
            for (auto& kv : mp) {
                auto [D, Dnon, lr, zo, s] = kv.first;
                opts.push_back({D, Dnon, lr, zo, s, kv.second});
            }
            class_opts.push_back(opts);
        }
        long long totalL = 0;
        for (int V = 1; V < 7; V++) {
            // State key: sum mod 7 (3 bits), leading class D (7), Dnon (7),
            // lead_res (3), then a 7-bit mask per further class.
            unordered_map<unsigned long long, long long, U64Hash> states, nxt;
            states[0] = 1;
            for (int ci = 0; ci < (int)ordered.size(); ci++) {
                nxt.clear();
                nxt.reserve(states.size() * 4 + 1024);
                int w = ordered[ci];
                vector<int> deltas;
                for (int pi = 0; pi < ci; pi++)
                    deltas.push_back(V * inv7[(w - ordered[pi] + 7) % 7] % 7);
                for (auto& st : states) {
                    unsigned long long key = st.first;
                    long long cnt = st.second;
                    int summ = ci == 0 ? 0 : (int)(key & 7);
                    int leadDnon = 0, lead_res = 0, masks[6] = {0};
                    if (ci > 0) {
                        unsigned long long k = key >> 3;
                        masks[0] = (int)(k & 127); k >>= 7;
                        leadDnon = (int)(k & 127); k >>= 7;
                        lead_res = (int)(k & 7); k >>= 3;
                        for (int pi = 1; pi < ci; pi++) {
                            masks[pi] = (int)(k & 127); k >>= 7;
                        }
                    }
                    for (auto& op : class_opts[ci]) {
                        bool ok = true;
                        for (int pi = 0; pi < ci; pi++) {
                            int delta = deltas[pi];
                            if (!bad[delta][op.D][masks[pi]]) continue;
                            if (pi == 0) {
                                // Exempt only if every offending pair is the
                                // leading digit swapped with a lone 0.
                                bool all_exempt = true;
                                for (int a = 0; a < 7; a++) if (op.D >> a & 1) {
                                    int b = (a - delta + 7) % 7;
                                    if (masks[0] >> b & 1) {
                                        if (!(a == 0 && b == lead_res &&
                                              op.zero_only &&
                                              !(leadDnon >> lead_res & 1)))
                                            all_exempt = false;
                                    }
                                }
                                if (all_exempt) continue;
                            }
                            ok = false; break;
                        }
                        if (!ok) continue;
                        int nsumm = (summ + op.s * w) % 7;
                        unsigned long long nkey;
                        if (ci == 0) {
                            nkey = (unsigned long long)nsumm
                                 | ((unsigned long long)op.D << 3)
                                 | ((unsigned long long)op.Dnon << 10)
                                 | ((unsigned long long)op.lead_res << 17);
                        } else {
                            nkey = (key & ~7ULL) | (unsigned long long)nsumm
                                 | ((unsigned long long)op.D << (20 + 7 * (ci - 1)));
                        }
                        nxt[nkey] += cnt * op.cnt;
                    }
                }
                states.swap(nxt);
            }
            for (auto& st : states)
                if ((st.first & 7) == (unsigned long long)V) totalL += st.second;
        }
        grand += totalL;
    }
    printf("%lld\n", grand);
    return 0;
}
"""


def solve():
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "p954.cpp")
        exe = os.path.join(td, "p954")
        with open(src, "w") as fh:
            fh.write(CPP_CODE)
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", exe, src], check=True)
        out = subprocess.run([exe, "13"], check=True,
                             capture_output=True, text=True)
    return int(out.stdout.strip())


if __name__ == "__main__":
    print(solve())
