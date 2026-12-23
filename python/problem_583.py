"""Problem 583: Sum of perimeters of Heron envelopes with perimeter at most 10^7.
https://projecteuler.net/problem=583
Approach: For rectangle width X, height H, flap side s and flap height h, the
integrality conditions say X is a common leg of three Pythagorean triples,
with other legs H, 2h and 2H+2h. Those legs come from factor pairs of X^2.
Only even X can occur; a compiled helper enumerates factor pairs for each X
and combines a flap leg u=2h with a diagonal leg V=2H+u, recovering
H=(V-u)/2 and checking it is also a leg.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char **argv){
    long long P = atoll(argv[1]);
    int Xmax = (int)(P / 2);
    int *spf = malloc((Xmax + 1) * sizeof(int));
    for(int i = 0; i <= Xmax; i++) spf[i] = i;
    for(int i = 2; (long long)i * i <= Xmax; i++) if(spf[i] == i)
        for(int j = i * i; j <= Xmax; j += i) if(spf[j] == j) spf[j] = i;
    long long total = 0;
    #pragma omp parallel reduction(+:total)
    {
        int *mark = calloc(Xmax + 1, sizeof(int));
        int stamp = 0;
        #pragma omp for schedule(dynamic, 1024)
        for(int X = 2; X <= Xmax; X += 2){
            int x = X, primes[8], exps[8], nf = 0;
            while(x > 1){
                int p = spf[x], e = 0;
                while(x % p == 0){ x /= p; e++; }
                primes[nf] = p; exps[nf] = 2 * e; nf++;
            }
            static _Thread_local long long divs[20000];
            int nd = 1; divs[0] = 1;
            for(int i = 0; i < nf; i++){
                int cur = nd; long long mult = 1;
                for(int k = 1; k <= exps[i]; k++){
                    mult *= primes[i];
                    for(int j = 0; j < cur; j++) divs[nd++] = divs[j] * mult;
                }
            }
            long long X2 = (long long)X * X;
            long long flap_s[10000], flap_u[10000];
            int nflap = 0;
            stamp++;
            long long Hmax = P / 2 - X;  /* perimeter exceeds 2X + 2H */
            for(int i = 0; i < nd; i++){
                long long A = divs[i];
                if(A >= X) continue;
                long long B = X2 / A;
                if((A + B) % 4 == 0){
                    long long s = (A + B) / 4, u = (B - A) / 2;
                    if(X + 2 * s < P){ flap_s[nflap] = s; flap_u[nflap] = u; nflap++; }
                }
                if((A + B) % 2 == 0){
                    long long H = (B - A) / 2;
                    if(H > 0 && H < Hmax) mark[H] = stamp;
                }
            }
            for(int i = 0; i < nflap; i++){
                long long u = flap_u[i], s = flap_s[i];
                for(int j = 0; j < nflap; j++){
                    long long V = flap_u[j];
                    if(V <= 2 * u || ((V - u) & 1)) continue;
                    long long H = (V - u) / 2;
                    if(H >= Hmax || mark[H] != stamp) continue;
                    long long per = X + 2 * H + 2 * s;
                    if(per <= P) total += per;
                }
            }
        }
        free(mark);
    }
    printf("%lld\n", total);
    return 0;
}
"""


def solve(limit=10**7):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "envelopes.c")
        binary = os.path.join(tmp, "envelopes")
        with open(source, "w") as f:
            f.write(C_CODE)
        subprocess.run(
            ["gcc", "-O3", "-march=native", "-fopenmp", "-o", binary, source],
            check=True,
        )
        env = dict(os.environ, OMP_NUM_THREADS=str(os.cpu_count() or 1))
        output = subprocess.check_output([binary, str(limit)], text=True, env=env)
    return int(output)


if __name__ == "__main__":
    print(solve())
