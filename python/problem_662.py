"""Problem 662: Fibonacci paths across a 10000-by-10000 grid.
https://projecteuler.net/problem=662
Approach: Steps are the nonnegative integer vectors whose length is a
Fibonacci number.  Dynamic programming row by row: contributions from
earlier rows are accumulated by streaming each step over the row, then the
horizontal Fibonacci steps are applied by a one-dimensional recurrence
along the row.  A compiled helper stores the grid and does the streaming.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
const int MOD = 1000000007;
int main(int argc, char **argv){
    int W = atoi(argv[1]);
    int H = atoi(argv[2]);
    vector<int> fibs = {1, 2};
    while(fibs.back() <= 20000) fibs.push_back(fibs.back() + fibs[fibs.size() - 2]);
    struct Step{ int dx, dy; };
    vector<Step> steps;
    for(int f : fibs){
        for(int dx = 0; dx <= min(f, W); dx++){
            int dy2 = f * f - dx * dx;
            int dy = (int)sqrt((double)dy2);
            while((dy + 1) * (dy + 1) <= dy2) dy++;
            while(dy * dy > dy2) dy--;
            if(dy * dy == dy2 && dy > 0 && dy <= H) steps.push_back({dx, dy});
        }
    }
    vector<int> horizontal;
    for(int f : fibs) if(f <= W) horizontal.push_back(f);
    vector<int> dp((size_t)(H + 1) * (W + 1), 0);
    vector<unsigned long long> acc(W + 1);
    for(int y = 0; y <= H; y++){
        fill(acc.begin(), acc.end(), 0ULL);
        for(auto step : steps){
            if(step.dy > y) continue;
            const int *src = &dp[(size_t)(y - step.dy) * (W + 1)];
            unsigned long long *dst = acc.data();
            for(int x = step.dx; x <= W; x++) dst[x] += (unsigned)src[x - step.dx];
        }
        int *row = &dp[(size_t)y * (W + 1)];
        for(int x = 0; x <= W; x++){
            unsigned long long total = acc[x] + (x == 0 && y == 0 ? 1 : 0);
            for(int f : horizontal){
                if(f > x) break;
                total += (unsigned)row[x - f];
            }
            row[x] = (int)(total % MOD);
        }
    }
    printf("%d\n", dp[(size_t)H * (W + 1) + W]);
    return 0;
}
"""


def solve(width=10_000, height=10_000):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "paths.cpp")
        binary = os.path.join(tmp, "paths")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-o", binary, source], check=True
        )
        output = subprocess.check_output(
            [binary, str(width), str(height)], text=True
        )
    return int(output)


if __name__ == "__main__":
    print(solve())
