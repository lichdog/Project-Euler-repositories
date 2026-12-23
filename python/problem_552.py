"""Problem 552: Sum of primes up to 300000 that ever divide a Chinese-remainder sequence term.
https://projecteuler.net/problem=552
Approach: Build the CRT solution one prime at a time while maintaining its residue modulo every larger prime; a prime is recorded the first time its residue is zero.  The quadratic residue update is compiled at runtime.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

static int64_t modpow(int64_t a, int64_t e, int64_t mod) {
    int64_t r = 1 % mod;
    a %= mod;
    while (e) {
        if (e & 1) r = (r * a) % mod;
        a = (a * a) % mod;
        e >>= 1;
    }
    return r;
}

int64_t chinese_leftovers(const int32_t *primes, int64_t count) {
    int64_t *a_res = (int64_t *)malloc((size_t)count * sizeof(int64_t));
    int64_t *m_res = (int64_t *)malloc((size_t)count * sizeof(int64_t));
    char *seen = (char *)calloc((size_t)count, 1);
    for (int64_t i = 0; i < count; i++) {
        a_res[i] = 1 % primes[i];
        m_res[i] = 2 % primes[i];
    }
    /* Start with A_1 = 1, M_1 = 2.  At step n (one-based) the next
       prime is primes[n] and A_{n+1} = A_n + M_n*t is chosen to satisfy
       A_{n+1} = n+1 modulo that prime.  Only larger primes are tracked:
       a prime cannot divide any term from the point where its own
       congruence is imposed, since its residue is then its index. */
    for (int64_t n = 1; n < count; n++) {
        int64_t p_next = primes[n];
        int64_t diff = (n + 1 - a_res[n]) % p_next;
        if (diff < 0) diff += p_next;
        int64_t t = diff * modpow(m_res[n], p_next - 2, p_next) % p_next;
        for (int64_t i = n + 1; i < count; i++) {
            int64_t q = primes[i];
            if (t) {
                a_res[i] = (a_res[i] + m_res[i] * t) % q;
                if (a_res[i] == 0) seen[i] = 1;
            }
            m_res[i] = (m_res[i] * p_next) % q;
        }
    }
    int64_t total = 0;
    for (int64_t i = 0; i < count; i++) if (seen[i]) total += primes[i];
    free(a_res);
    free(m_res);
    free(seen);
    return total;
}
"""


def primes_upto(limit):
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(limit**0.5) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * ((limit - i * i) // i + 1)
    return [i for i, is_p in enumerate(sieve) if is_p]


def solve(limit=300_000):
    primes = primes_upto(limit)
    tmp = tempfile.mkdtemp(prefix="pe552_")
    source = Path(tmp) / "chinese_leftovers.c"
    library = Path(tmp) / "chinese_leftovers.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.chinese_leftovers.argtypes = [ctypes.POINTER(ctypes.c_int32), ctypes.c_int64]
    lib.chinese_leftovers.restype = ctypes.c_int64
    array = (ctypes.c_int32 * len(primes))(*primes)
    return lib.chinese_leftovers(array, len(primes))


if __name__ == "__main__":
    print(solve())
