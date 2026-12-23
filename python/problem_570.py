"""Problem 570: Sum of gcds of one-layer and three-layer triangle counts in snowflakes.
https://projecteuler.net/problem=570
Approach: The counts are A(n)=3*4^(n-1)-2*3^(n-1) and B(n)=(9n-69)4^(n-1)/2+(4n+26)3^(n-1); eliminating the exponentials shows gcd(A,B)=gcd(A,6(7n+3)), which is summed directly in compiled code.
"""
import ctypes
import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdint.h>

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

static int64_t gcd64(int64_t a, int64_t b) {
    while (b) {
        int64_t t = a % b;
        a = b;
        b = t;
    }
    return a;
}

int64_t snowflake_sum(int64_t limit) {
    int64_t total = 0;
    for (int64_t n = 3; n <= limit; n++) {
        int64_t mod = 42 * n + 18;
        int64_t a = (3 * modpow(4, n - 1, mod) - 2 * modpow(3, n - 1, mod)) % mod;
        if (a < 0) a += mod;
        total += gcd64(a, mod);
    }
    return total;
}
"""


def solve(limit=10_000_000):
    tmp = tempfile.mkdtemp(prefix="pe570_")
    source = Path(tmp) / "snowflakes.c"
    library = Path(tmp) / "snowflakes.so"
    source.write_text(C_SOURCE)
    subprocess.run(
        ["cc", "-O3", "-shared", "-fPIC", str(source), "-o", str(library)],
        check=True,
    )
    lib = ctypes.CDLL(str(library))
    lib.snowflake_sum.argtypes = [ctypes.c_int64]
    lib.snowflake_sum.restype = ctypes.c_int64
    return lib.snowflake_sum(limit)


if __name__ == "__main__":
    print(solve())
