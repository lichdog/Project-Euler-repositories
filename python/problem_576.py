"""Problem 576: Maximise the total irrational jump length over the gap position.
https://projecteuler.net/problem=576
Approach: For a prime p the landing points are frac(k/sqrt(p)); the first
landing in a gap (d, d+g) is the smallest k whose interval (frac(k/sqrt(p))-g,
frac(k/sqrt(p))) contains d. Sweeping d through all interval endpoints while
maintaining, for every prime, the smallest active k (with a lazy heap) gives
the total jump length on every interval between consecutive endpoints, hence
its maximum. Only k up to a covering bound are needed: once the landing
points have circular gaps at most g, every gap of length g contains one.
A compiled helper runs the sweep in long double precision.
"""
import os
import subprocess
import tempfile

CPP_CODE = r'''
#include <bits/stdc++.h>
using namespace std;

struct Event {
    long double x;
    int pi;
    int k;
    int type;  // +1: interval starts, -1: interval ends
};

int main(int argc, char** argv) {
    int n = atoi(argv[1]);
    long double g = strtold(argv[2], nullptr);

    vector<int> primes;
    vector<bool> is_prime(n + 1, true);
    if (n >= 0) is_prime[0] = false;
    if (n >= 1) is_prime[1] = false;
    for (int i = 2; i * i <= n; i++)
        if (is_prime[i])
            for (int j = i * i; j <= n; j += i) is_prime[j] = false;
    for (int i = 2; i <= n; i++)
        if (is_prime[i]) primes.push_back(i);
    int P = (int)primes.size();

    vector<Event> events;
    events.reserve(9000000);
    vector<vector<char>> active(P);
    vector<priority_queue<int, vector<int>, greater<int>>> heap(P);
    vector<int> current_k(P, INT_MAX);
    long double domain_hi = 1.0L - g;

    for (int pi = 0; pi < P; pi++) {
        long double step = 1.0L / sqrtl((long double)primes[pi]);
        // Double K until the first K landing points cover the circle with
        // gaps at most g; then some k <= K lands in every gap.
        int K = (int)(2.0L / g) + 10;
        vector<long double> points;
        while (true) {
            points.assign(K, 0);
            for (int k = 1; k <= K; k++) {
                long double v = k * step;
                points[k - 1] = v - floorl(v);
            }
            vector<long double> sorted = points;
            sort(sorted.begin(), sorted.end());
            long double max_gap = 0;
            for (int i = 0; i < K; i++) {
                long double nxt = (i + 1 < K) ? sorted[i + 1] : sorted[0] + 1;
                max_gap = max(max_gap, nxt - sorted[i]);
            }
            if (max_gap <= g) break;
            K *= 2;
        }
        active[pi].assign(K + 1, 0);
        for (int k = 1; k <= K; k++) {
            long double start = points[k - 1] - g;
            long double end = points[k - 1];
            if (end <= 0 || start >= domain_hi) continue;
            if (start < 0) {
                active[pi][k] = 1;
                heap[pi].push(k);
            } else {
                events.push_back({start, pi, k, +1});
            }
            if (end <= domain_hi) events.push_back({end, pi, k, -1});
        }
    }

    sort(events.begin(), events.end(),
         [](const Event& a, const Event& b) { return a.x < b.x; });

    auto refresh = [&](int pi) {
        while (!heap[pi].empty() && !active[pi][heap[pi].top()])
            heap[pi].pop();
        current_k[pi] = heap[pi].empty() ? INT_MAX : heap[pi].top();
    };

    long double total = 0;
    for (int pi = 0; pi < P; pi++) {
        refresh(pi);
        total += current_k[pi] / sqrtl((long double)primes[pi]);
    }
    long double best = total;

    vector<int> affected;
    size_t i = 0;
    while (i < events.size()) {
        long double x = events[i].x;
        size_t j = i;
        affected.clear();
        while (j < events.size() && events[j].x == x) {
            if (find(affected.begin(), affected.end(), events[j].pi) ==
                affected.end())
                affected.push_back(events[j].pi);
            j++;
        }
        for (int pi : affected)
            total -= current_k[pi] / sqrtl((long double)primes[pi]);
        for (size_t t = i; t < j; t++) {
            const Event& e = events[t];
            if (e.type == +1) {
                active[e.pi][e.k] = 1;
                heap[e.pi].push(e.k);
            } else {
                active[e.pi][e.k] = 0;
            }
        }
        for (int pi : affected) {
            refresh(pi);
            total += current_k[pi] / sqrtl((long double)primes[pi]);
        }
        if (total > best) best = total;
        i = j;
    }

    printf("%.10Lf\n", best);
    return 0;
}
'''


def maximum_total(n=100, gap=0.00002):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "irrational_jumps.cpp")
        binary = os.path.join(tmp, "irrational_jumps")
        with open(source, "w") as f:
            f.write(CPP_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output(
            [binary, str(n), repr(gap)], text=True
        )
    return float(output)


def solve():
    return f"{maximum_total():.4f}"


if __name__ == "__main__":
    print(solve())
