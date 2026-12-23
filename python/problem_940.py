"""Problem 940: Sum a two-dimensional recurrence at Fibonacci indices, modulo 1123581313.
Approach: The defining relations imply every row satisfies x[n+2]=x[n+1]+3x[n], while the first
two entries of successive rows satisfy a fixed 2x2 matrix recurrence.  Writing A(m,n) as a
bilinear form in the m- and n-sequences separates the double sum over Fibonacci indices; each
sequence term at a Fibonacci index is evaluated by binary exponentiation of its 2x2 matrix.
Answer: 969134784
Link: https://projecteuler.net/problem=940
"""

MOD = 1123581313


def mat_mul(A, B):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % MOD,
         (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % MOD),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % MOD,
         (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % MOD),
    )


def mat_pow(A, e):
    result = ((1, 0), (0, 1))
    while e:
        if e & 1:
            result = mat_mul(result, A)
        A = mat_mul(A, A)
        e >>= 1
    return result


def solve():
    fib = [0, 1]
    for _ in range(2, 51):
        fib.append(fib[-1] + fib[-2])

    # Row starts: [A(m,0), A(m,1)]^T = M^m [0,1]^T with M=[[1,1],[3,2]].
    # Hence a_m = (M^m)[0][1], b_m = (M^m)[1][1].
    # In n: A(m,n) = A(m,0)*u_n + A(m,1)*v_n where u,v satisfy
    # x[n+2]=x[n+1]+3x[n], (u_0,u_1)=(1,0), (v_0,v_1)=(0,1).
    # With R=[[0,1],[3,1]], [x_n,x_{n+1}]^T = R^n [x_0,x_1]^T, so
    # u_n=(R^n)[0][0] and v_n=(R^n)[0][1].
    M = ((1, 1), (3, 2))
    R = ((0, 1), (3, 1))
    sum_a = sum_b = sum_u = sum_v = 0
    for i in range(2, 51):
        f = fib[i]
        mp = mat_pow(M, f)
        rp = mat_pow(R, f)
        sum_a = (sum_a + mp[0][1]) % MOD
        sum_b = (sum_b + mp[1][1]) % MOD
        sum_u = (sum_u + rp[0][0]) % MOD
        sum_v = (sum_v + rp[0][1]) % MOD
    return (sum_a * sum_u + sum_b * sum_v) % MOD


if __name__ == "__main__":
    print(solve())
