"""Problem 422: Sequence of points on a hyperbola, at index 11^14.
https://projecteuler.net/problem=422
Approach: With u=3x+4y and v=4x-3y the hyperbola is uv=625 and the
parallel-line condition becomes u_i = 25*u_{i-2}/u_{i-1}.  Writing
u_i=25*w_i gives w_i=w_{i-2}/w_{i-1} with w_1=4, w_2=-3/2, so
w_i = sign * 2^a 3^b where a,b satisfy a linear recurrence; for odd i
the sign is +, a>0 and b<0.  Coordinates are x=3w+4/w, y=4w-3/w, and
the exponents are evaluated modulo MOD-1 by matrix powering.
"""
MOD = 1_000_000_007

def _recurrence_value(n, first, second):
    """n-th term (1-indexed) of a_i = a_{i-2}-a_{i-1}, modulo MOD-1."""
    if n == 1:
        return first % (MOD - 1)
    if n == 2:
        return second % (MOD - 1)
    # Matrix [[0,1],[1,-1]]^(n-2) applied to [first, second].
    def mul(A, B):
        return [[(A[i][0] * B[0][j] + A[i][1] * B[1][j]) % (MOD - 1)
                 for j in range(2)] for i in range(2)]
    mat = [[0, 1], [1, MOD - 2]]
    vec = [first % (MOD - 1), second % (MOD - 1)]
    e = n - 2
    while e:
        if e & 1:
            vec = [(mat[i][0] * vec[0] + mat[i][1] * vec[1]) % (MOD - 1)
                   for i in range(2)]
        e >>= 1
        if e:
            mat = mul(mat, mat)
    return vec[1]

def solve(n=11 ** 14):
    # n is odd: w_n = 2^a / 3^c with a>0, c>0 (a = a_n, c = -b_n).
    a_exp = _recurrence_value(n, 2, -1)
    c_exp = (-_recurrence_value(n, 0, 1)) % (MOD - 1)
    A = pow(2, a_exp, MOD)   # numerator of w_n
    B = pow(3, c_exp, MOD)   # denominator of w_n
    # x = (3A^2+4B^2)/(12AB) after cancelling gcd 12;
    # y = (4A^2-3B^2)/(AB), already in lowest terms.
    x_num = (3 * A * A + 4 * B * B) * pow(12, MOD - 2, MOD) % MOD
    x_den = A * B % MOD * pow(12, MOD - 2, MOD) % MOD
    y_num = (4 * A * A - 3 * B * B) % MOD
    y_den = A * B % MOD
    return (x_num + x_den + y_num + y_den) % MOD

if __name__ == "__main__":
    print(solve())
