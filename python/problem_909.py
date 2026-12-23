"""Problem 909: Last nine digits of a nested S/Z/A combinator expression applied to successor and zero.
Approach: Church numerals C_m satisfy C_m(g)=g^m. Writing phi_e(m) for the numeral obtained from e(C_m), S(S) has phi(m)=m(m+1), and the whole expression reduces to iterating the resulting explicit integer functions, evaluated exactly with big integers.
Answer: 399885292
Link: https://projecteuler.net/problem=909
"""


def solve():
    # F = S(S), phi_F(m) = m(m+1).
    # Phi0(m) = phi_{F(F)}(m) = f(f(m*f(m))) with f(m)=m(m+1), since
    # F(F) applied to C_m gives, with k=m^2(m+1), the numeral C_{k(k+1)};
    # equivalently Phi0(m) = f^{∘2}(m f(m)).
    def f(m):
        return m * (m + 1)

    def phi0(m):
        return f(f(m * f(m)))

    # The expression is (F(F))(F)(C_1)(A)(0); its value is
    # Phi1(1) where Phi1(m) = Phi0(m * Phi0(m)).
    value = phi0(phi0(1))
    return f"{value % 10**9:09d}"


if __name__ == "__main__":
    print(solve())
