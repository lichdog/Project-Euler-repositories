"""36th divisible range of length 36.

https://projecteuler.net/problem=896

Approach: a range [s, s+35] is divisible iff positions
1..36 can be matched to distinct offsets 0..35 with
n | s+offset.  This depends only on s modulo
L = lcm(1..36).  Write L = M*T with
M = 32*27*25*7*11*13*17 and T = 19*23*29*31.
First enumerate residues r modulo M that can occur: build r
up through the prime-power factors of M in the order
32,27,25,7,11,13,17, pruning a partial residue class modulo
M' whenever the bipartite graph with edges
offset allowed for position n if (r+offset) % gcd(n,M') == 0
has no matching covering all positions.  This graph contains
every edge of the exact graph for any lift of the class, so
pruning is safe; only 152 residue classes modulo M survive.
For each surviving class, s = r + M*t with 0<=t<T.  A value
in the interval coprime to all primes <= 31 can only be
assigned position 1, so at most one such value can occur.
The offsets coprime to the primes <= 17 are known from r
(there are five of them for every surviving class), and a
sieve over t modulo 19,23,29,31 marks which of those offsets
are divisible by a large prime; t for which at most one
offset remains uncovered are the only candidates.  Each
candidate is tested by exact bipartite matching.  This finds
18240 valid residue classes modulo L; the 36th positive
representative is the answer.  Checks: for length 4 the first
divisible ranges start at 1,2,3,6, and for length 36 the
first five start at 1,2,3,4,5.

Answer: 274229635640
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long i64;
typedef unsigned long long u64;
static int factors[] = {32,27,25,7,11,13,17};
static i64 base_res[10000];
static int nbase = 0;
static u64 adjmask[36];
static int match_to_pos[36];
static int seen_off[36] = {0};
static int seen_token = 1;
static int igcd(int a, i64 b){ while(b){ i64 t=a%b; a=b; b=t; } return a; }
static int try_k(int u){
    u64 avail = adjmask[u];
    while(avail){
        int off = __builtin_ctzll(avail); avail &= avail-1;
        if(seen_off[off] == seen_token) continue;
        seen_off[off] = seen_token;
        if(match_to_pos[off] < 0 || try_k(match_to_pos[off])){
            match_to_pos[off] = u; return 1;
        }
    }
    return 0;
}
static int matching_possible(i64 r, i64 M){
    int order[36], deg[36];
    for(int n=1;n<=36;n++){
        int g = igcd(n,M); u64 mask = 0;
        int start = (g - (int)(r % g)) % g;
        for(int off=start; off<36; off+=g) mask |= 1ULL<<off;
        adjmask[n-1] = mask; deg[n-1] = __builtin_popcountll(mask);
        order[n-1] = n-1;
    }
    for(int i=1;i<36;i++){
        int u=order[i], j=i-1;
        while(j>=0 && deg[order[j]] > deg[u]){ order[j+1]=order[j]; j--; }
        order[j+1]=u;
    }
    for(int i=0;i<36;i++) match_to_pos[i] = -1;
    for(int i=0;i<36;i++){ seen_token++; if(!try_k(order[i])) return 0; }
    return 1;
}
static void dfs(int depth, i64 r, i64 M){
    if(depth == 7){ base_res[nbase++] = r; return; }
    int q = factors[depth];
    for(int k=0;k<q;k++){
        i64 r2 = r + (i64)k*M;
        if(matching_possible(r2, M*q)) dfs(depth+1, r2, M*q);
    }
}
static int valid_exact(i64 s){
    int order[36], deg[36];
    for(int n=1;n<=36;n++){
        u64 mask = 0;
        int start = (n - (int)(s % n)) % n;
        for(int off=start; off<36; off+=n) mask |= 1ULL<<off;
        adjmask[n-1] = mask; deg[n-1] = __builtin_popcountll(mask);
        order[n-1] = n-1;
    }
    for(int i=1;i<36;i++){
        int u=order[i], j=i-1;
        while(j>=0 && deg[order[j]] > deg[u]){ order[j+1]=order[j]; j--; }
        order[j+1]=u;
    }
    for(int i=0;i<36;i++) match_to_pos[i] = -1;
    for(int i=0;i<36;i++){ seen_token++; if(!try_k(order[i])) return 0; }
    return 1;
}
static int cmp_i64(const void *a, const void *b){
    i64 x=*(i64*)a, y=*(i64*)b;
    return (x>y)-(x<y);
}
int main(void){
    dfs(0,0,1);
    i64 M = 1;
    for(int i=0;i<7;i++) M *= factors[i];
    int large_primes[] = {19,23,29,31};
    int small_primes[] = {2,3,5,7,11,13,17};
    i64 T = 19LL*23*29*31;
    unsigned char *covered = malloc(T);
    i64 *valid_res = NULL;
    size_t valid_cap = 0;
    i64 total_valid = 0;
    for(int bi=0; bi<nbase; bi++){
        i64 r = base_res[bi];
        int rough_off[36], nr = 0;
        for(int off=0; off<36; off++){
            int rough = 1;
            for(int pi=0; pi<7; pi++)
                if((r+off) % small_primes[pi] == 0){ rough = 0; break; }
            if(rough) rough_off[nr++] = off;
        }
        memset(covered, 0, T);
        for(int pi=0; pi<4; pi++){
            int p = large_primes[pi];
            unsigned char mask_p[31] = {0};
            i64 Mmod = M % p;
            int inv = 1;
            while((Mmod*inv) % p != 1) inv++;
            for(int i=0;i<nr;i++){
                int need = (p - (int)((r+rough_off[i]) % p)) % p;
                int tres = (need*inv) % p;
                mask_p[tres] |= 1<<i;
            }
            for(i64 t=0;t<T;t++) covered[t] |= mask_p[t%p];
        }
        for(i64 t=0;t<T;t++){
            if(nr - __builtin_popcount(covered[t]) <= 1){
                i64 s = r + M*t;
                if(valid_exact(s)){
                    if(total_valid >= (i64)valid_cap){
                        valid_cap = valid_cap ? valid_cap*2 : 1024;
                        valid_res = realloc(valid_res, valid_cap*sizeof(i64));
                    }
                    valid_res[total_valid++] = s;
                }
            }
        }
    }
    qsort(valid_res, total_valid, sizeof(i64), cmp_i64);
    printf("%lld %lld %lld\n", (i64)nbase, total_valid, valid_res[36]);
    return 0;
}
"""


def _valid_small(s, n):
    match = [-1] * n

    def try_k(u, seen):
        for off in range(n):
            if (s + off) % (u + 1) == 0 and not seen[off]:
                seen[off] = True
                if match[off] < 0 or try_k(match[off], seen):
                    match[off] = u
                    return True
        return False

    return all(try_k(u, [False] * n) for u in range(n - 1, -1, -1))


def solve():
    assert [s for s in range(1, 10) if _valid_small(s, 4)][:4] == [1, 2, 3, 6]
    assert [s for s in range(1, 10) if _valid_small(s, 36)] == [1, 2, 3, 4, 5]
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "helper.c")
        exe = os.path.join(td, "helper")
        with open(src, "w") as f:
            f.write(C_CODE)
        subprocess.run(["gcc", "-O3", "-o", exe, src],
                       check=True, capture_output=True, timeout=300)
        out = subprocess.run([exe], check=True, capture_output=True,
                             text=True, timeout=3600)
        nbase, total_valid, answer = map(int, out.stdout.split())
        assert nbase == 152
        assert total_valid == 18240
        return answer


if __name__ == "__main__":
    print(solve())
