"""Problem 655: Palindromes below 10^32 divisible by 10,000,019.
https://projecteuler.net/problem=655
Approach: For each length, a palindrome is determined by its first half of
digits, each contributing a known coefficient modulo the prime.  Splitting
the half into two parts and counting each part's residues by enumeration
(meet in the middle) gives the number of pairs summing to zero modulo the
prime from the two frequency arrays.  A compiled helper enumerates all
lengths in parallel.
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <bits/stdc++.h>
using namespace std;
typedef long long ll;

static void enumerate_rec(const vector<int> &coeff, int pos, int sum,
                          int first_lo, int prime, vector<uint32_t> &freq){
    int cnt = (int)coeff.size();
    int c = coeff[pos];
    int lo = (pos == 0 ? first_lo : 0);
    int val = (int)((sum + (ll)lo * c) % prime);
    if(pos == cnt - 1){
        for(int d = lo; d <= 9; d++){
            freq[val]++;
            val += c;
            if(val >= prime) val -= prime;
        }
        return;
    }
    for(int d = lo; d <= 9; d++){
        enumerate_rec(coeff, pos + 1, val, first_lo, prime, freq);
        val += c;
        if(val >= prime) val -= prime;
    }
}

static ll count_length(int length, int prime){
    int half = (length + 1) / 2;
    vector<ll> pow10(length);
    pow10[0] = 1;
    for(int i = 1; i < length; i++) pow10[i] = pow10[i-1] * 10 % prime;
    vector<int> coeff(half);
    for(int i = 0; i < half; i++){
        if(length % 2 == 1 && i == half - 1) coeff[i] = (int)pow10[i];
        else coeff[i] = (int)((pow10[length - 1 - i] + pow10[i]) % prime);
    }
    int first = half / 2;
    vector<int> coeff_a(coeff.begin(), coeff.begin() + first);
    vector<int> coeff_b(coeff.begin() + first, coeff.end());
    vector<uint32_t> freq_a(prime, 0), freq_b(prime, 0);
    if(first == 0) freq_a[0] = 1;
    else enumerate_rec(coeff_a, 0, 0, 1, prime, freq_a);
    enumerate_rec(coeff_b, 0, 0, first == 0 ? 1 : 0, prime, freq_b);
    __int128 total = 0;
    for(int a = 0; a < prime; a++){
        if(!freq_a[a]) continue;
        int need = a == 0 ? 0 : prime - a;
        total += (__int128)freq_a[a] * freq_b[need];
    }
    return (ll)total;
}

int main(int argc, char **argv){
    int max_length = atoi(argv[1]);
    int prime = atoi(argv[2]);
    ll total = 0;
    #pragma omp parallel for reduction(+:total) schedule(dynamic)
    for(int length = 1; length <= max_length; length++)
        total += count_length(length, prime);
    printf("%lld\n", total);
    return 0;
}
"""


def solve(max_length=32, prime=10_000_019):
    with tempfile.TemporaryDirectory() as tmp:
        source = os.path.join(tmp, "palindromes.cpp")
        binary = os.path.join(tmp, "palindromes")
        with open(source, "w") as handle:
            handle.write(C_CODE)
        subprocess.run(
            ["g++", "-O3", "-march=native", "-fopenmp", "-o", binary, source],
            check=True,
        )
        output = subprocess.check_output(
            [binary, str(max_length), str(prime)], text=True
        )
    return int(output)


if __name__ == "__main__":
    print(solve())
