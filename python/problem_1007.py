"""Problem 1007: A(10^7) modulo 10^9+9, where A(n) is the sum over all
bracketings of F_0 - F_1 - ... - F_n (F Fibonacci, F_0=0, F_1=1).
Approach: For geometric leaves 1, r, r^2, ... the bracketing generating
function is 2/(2+sqrt(1-4z)-sqrt(1-4rz)); taking r to be the two roots
of x^2=x+1 and using F_t=(u^t-v^t)/(u-v) gives a closed form for
A(z)=sum A(n)z^n in the degree-8 extension F_p(z)(s,w,t) with
s^2=1-4z, w^2=1-4z-16z^2, t^2=2-4z+2w (p=10^9+9), namely
A(z) = -8z / (t*(5-4z+w+4s-(2+s)t)).
Hence A satisfies a linear ODE with polynomial coefficients.  An
order-8, degree-14 ODE is fitted from the first series coefficients
(computed by an O(n^2) convolution recurrence, matching A(3)=-6,
A(10)=-177666 and A(100) mod p = 71792794), and then verified exactly
by symbolic arithmetic in F_p(z)(s,w,t), so it is a theorem, not a
guess.  Extracting coefficients gives a recurrence expressing A(m)
through A(m-1),...,A(m-15) with polynomial-in-m coefficients, whose
leading coefficient is a nonzero multiple of (m+1)m(m-1)...(m-6);
it is iterated to m=10^7 in embedded C using finite differences.
Answer: 420800483
Link: https://projecteuler.net/problem=1007
"""
import pathlib
import subprocess
import tempfile

MOD = 10**9 + 9

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef long long ll;
static const ll P = 1000000009LL;

static ll modpow(ll a, ll e) {
    ll r = 1;
    while (e) {
        if (e & 1) r = r * a % P;
        a = a * a % P;
        e >>= 1;
    }
    return r;
}

/* Read an R x C matrix over F_P and print a null vector. */
static int fit(void) {
    int R, C;
    if (scanf("%d %d", &R, &C) != 2) return 1;
    ll *a = malloc((size_t)R * C * sizeof(ll));
    for (int i = 0; i < R; i++)
        for (int j = 0; j < C; j++)
            if (scanf("%lld", &a[i * C + j]) != 1) return 1;
    int *pivotcol = malloc(R * sizeof(int));
    int r = 0;
    for (int c = 0; c < C && r < R; c++) {
        int sel = -1;
        for (int i = r; i < R; i++)
            if (a[i * C + c]) { sel = i; break; }
        if (sel < 0) continue;
        for (int j = 0; j < C; j++) {
            ll t = a[r * C + j]; a[r * C + j] = a[sel * C + j];
            a[sel * C + j] = t;
        }
        ll inv = modpow(a[r * C + c], P - 2);
        for (int j = c; j < C; j++) a[r * C + j] = a[r * C + j] * inv % P;
        for (int i = 0; i < R; i++) {
            if (i != r && a[i * C + c]) {
                ll f = a[i * C + c];
                for (int j = c; j < C; j++) {
                    a[i * C + j] = (a[i * C + j] - f * a[r * C + j]) % P;
                    if (a[i * C + j] < 0) a[i * C + j] += P;
                }
            }
        }
        pivotcol[r++] = c;
    }
    int *ispivot = calloc(C, sizeof(int));
    for (int i = 0; i < r; i++) ispivot[pivotcol[i]] = 1;
    int free_col = -1, nfree = 0;
    for (int c = 0; c < C; c++)
        if (!ispivot[c]) { free_col = c; nfree++; }
    if (nfree != 1) return 2;
    ll *x = calloc(C, sizeof(ll));
    x[free_col] = 1;
    for (int i = 0; i < r; i++)
        x[pivotcol[i]] = (P - a[i * C + free_col]) % P;
    for (int j = 0; j < C; j++) printf("%lld%c", x[j], j + 1 == C ? '\n' : ' ');
    return 0;
}

/* Iterate sum_{s=0}^{15} C_s(m) A(m-s) = 0 up to m = N.
   Input: the 16x9 coefficients of C_s, then A(0..14), then N.
   Output: A(100) and A(N).  Polynomial values C_s(m) are maintained
   by finite differences; the leading coefficient is a multiple of
   (m+1)m(m-1)...(m-6), so its inverse updates by a factor (m-6)/(m+2). */
static int iterate(void) {
    ll coeff[16][9];
    for (int s = 0; s < 16; s++)
        for (int j = 0; j < 9; j++)
            if (scanf("%lld", &coeff[s][j]) != 1) return 1;
    ll buf[16] = {0};
    for (int i = 0; i < 15; i++)
        if (scanf("%lld", &buf[i]) != 1) return 1;
    int N;
    if (scanf("%d", &N) != 1) return 1;
    int *inv = malloc((N + 3) * sizeof(int));
    inv[1] = 1;
    for (int i = 2; i <= N + 2; i++)
        inv[i] = (int)(P - (P / i) * inv[P % i] % P);
    ll diff[16][9];
    for (int s = 1; s < 16; s++) {
        ll vals[9];
        for (int t = 0; t < 9; t++) {
            ll m = 15 + t, poly = 0;
            for (int j = 8; j >= 0; j--) poly = (poly * m + coeff[s][j]) % P;
            vals[t] = poly;
        }
        for (int j = 0; j < 9; j++) {
            diff[s][j] = vals[0];
            for (int t = 0; t < 8 - j; t++) {
                vals[t] = vals[t + 1] - vals[t];
                if (vals[t] < 0) vals[t] += P;
            }
        }
    }
    ll lead = 0;
    for (int j = 8; j >= 0; j--) lead = (lead * 15 + coeff[0][j]) % P;
    ll invlead = modpow(lead, P - 2);
    ll at100 = 0, answer = 0;
    for (int m = 15; m <= N; m++) {
        ll sum = 0;
        for (int s = 1; s < 16; s++) {
            sum = (sum + diff[s][0] * buf[(m - s) & 15]) % P;
            for (int j = 0; j < 8; j++) {
                diff[s][j] += diff[s][j + 1];
                if (diff[s][j] >= P) diff[s][j] -= P;
            }
        }
        ll value = (P - sum) % P * invlead % P;
        buf[m & 15] = value;
        if (m == 100) at100 = value;
        answer = value;
        invlead = invlead * (m - 6) % P * inv[m + 2] % P;
    }
    printf("%lld\n%lld\n", at100, answer);
    return 0;
}

int main(int argc, char **argv) {
    if (argc > 1 && strcmp(argv[1], "fit") == 0) return fit();
    if (argc > 1 && strcmp(argv[1], "iterate") == 0) return iterate();
    return 1;
}
"""


def run_c(mode, payload):
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / "sol.c"
        exe = pathlib.Path(tmp) / "sol"
        src.write_text(C_CODE)
        subprocess.run(["gcc", "-O2", "-o", str(exe), str(src)], check=True)
        out = subprocess.run(
            [str(exe), mode], input=payload, check=True,
            capture_output=True, text=True,
        )
    return out.stdout


def series_terms(n):
    """A(0..n) modulo MOD by the convolution recurrence.

    With B(m) the bracketing sum of F_1-...-F_{m+1}, splitting at the
    last operation and using F_{s+t} = F_{s-1}F_t + F_s F_{t+1} gives
    recurrences for A and B involving Catalan numbers.
    """
    fib = [0] * (n + 3)
    fib[1] = 1
    for i in range(2, n + 3):
        fib[i] = (fib[i - 1] + fib[i - 2]) % MOD
    catalan = [0] * (n + 1)
    catalan[0] = 1
    for i in range(1, n + 1):
        catalan[i] = sum(catalan[j] * catalan[i - 1 - j] for j in range(i)) % MOD
    A = [0] * (n + 1)
    B = [0] * (n + 1)
    B[0] = 1
    for m in range(1, n + 1):
        a = b = 0
        for k in range(m):
            rest = m - k - 1
            a += A[k] * catalan[rest] - catalan[k] * (
                fib[k] * A[rest] + fib[k + 1] * B[rest]
            )
            b += B[k] * catalan[rest] - catalan[k] * (
                fib[k + 1] * A[rest] + fib[k + 2] * B[rest]
            )
        A[m] = a % MOD
        B[m] = b % MOD
    return A


def fit_ode(A):
    """Fit sum_{i=0}^8 q_i(z) A^{(i)}(z) = 0 with deg q_i <= 14."""
    factorial = [1]
    for i in range(1, 600):
        factorial.append(factorial[-1] * i % MOD)
    inv_factorial = [0] * 600
    inv_factorial[599] = pow(factorial[599], MOD - 2, MOD)
    for i in range(598, -1, -1):
        inv_factorial[i] = inv_factorial[i + 1] * (i + 1) % MOD

    def row(n):
        entries = []
        for i in range(9):
            for d in range(15):
                m = n - d
                if m < 0:
                    entries.append(0)
                else:
                    entries.append(
                        factorial[m + i] * inv_factorial[m] % MOD * A[m + i] % MOD
                    )
        return entries

    rows = [row(n) for n in range(301)]
    payload = f"{len(rows)} {len(rows[0])}\n" + "\n".join(
        " ".join(map(str, r)) for r in rows
    )
    vector = list(map(int, run_c("fit", payload).split()))
    assert len(vector) == 135
    # The fit must also predict coefficients it was not fitted on.
    for n in range(301, 401):
        assert sum(x * y for x, y in zip(row(n), vector)) % MOD == 0
    return [vector[i * 15:(i + 1) * 15] for i in range(9)]


# --- Symbolic arithmetic in F_p(z)(s,w,t), s^2=1-4z, w^2=1-4z-16z^2,
# --- t^2=2-4z+2w.  Polynomials in z are coefficient lists modulo MOD;
# --- rational functions are (numerator, denominator) pairs; field
# --- elements are lists of 8 rational functions for s^i w^j t^k.

def _trim(a):
    a = [x % MOD for x in a]
    while a and a[-1] == 0:
        a.pop()
    return a


def _padd(a, b):
    n = max(len(a), len(b))
    return _trim([
        (a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)
        for i in range(n)
    ])


def _psub(a, b):
    n = max(len(a), len(b))
    return _trim([
        (a[i] if i < len(a) else 0) - (b[i] if i < len(b) else 0)
        for i in range(n)
    ])


def _pmul(a, b):
    if not a or not b:
        return []
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                result[i + j] = (result[i + j] + x * y) % MOD
    return _trim(result)


def _pdivmod(a, b):
    a = _trim(a[:])
    quotient = [0] * max(0, len(a) - len(b) + 1)
    inv_lead = pow(b[-1], MOD - 2, MOD)
    while a and len(a) >= len(b):
        coeff = a[-1] * inv_lead % MOD
        pos = len(a) - len(b)
        quotient[pos] = coeff
        for j in range(len(b)):
            a[pos + j] = (a[pos + j] - coeff * b[j]) % MOD
        a = _trim(a)
    return _trim(quotient), a


def _pgcd(a, b):
    while b:
        _, remainder = _pdivmod(a, b)
        a, b = b, remainder
    if a:
        inv = pow(a[-1], MOD - 2, MOD)
        a = [x * inv % MOD for x in a]
    return a


def _rnorm(num, den):
    num, den = _trim(num), _trim(den)
    if not num:
        return ([], [1])
    gcd = _pgcd(num, den)
    if len(gcd) > 1 or (gcd and gcd[0] != 1):
        num, _ = _pdivmod(num, gcd)
        den, _ = _pdivmod(den, gcd)
    inv = pow(den[-1], MOD - 2, MOD)
    return ([x * inv % MOD for x in num], [x * inv % MOD for x in den])


def _radd(x, y):
    return _rnorm(_padd(_pmul(x[0], y[1]), _pmul(y[0], x[1])), _pmul(x[1], y[1]))


def _rmul(x, y):
    return _rnorm(_pmul(x[0], y[0]), _pmul(x[1], y[1]))


def _rneg(x):
    return ([(-c) % MOD for c in x[0]], x[1])


def _rderiv(x):
    num_deriv = _trim([i * x[0][i] % MOD for i in range(1, len(x[0]))])
    den_deriv = _trim([i * x[1][i] % MOD for i in range(1, len(x[1]))])
    return _rnorm(
        _psub(_pmul(num_deriv, x[1]), _pmul(x[0], den_deriv)),
        _pmul(x[1], x[1]),
    )


_ZERO = ([], [1])
_ONE = ([1], [1])


def _ezero():
    return [_ZERO] * 8


def _econst(poly):
    element = _ezero()
    element[0] = _rnorm(poly, [1])
    return element


def _emonomial(i, j, k):
    element = _ezero()
    element[i + 2 * j + 4 * k] = _ONE
    return element


def _eadd(x, y):
    return [_radd(x[i], y[i]) for i in range(8)]


def _escale(x, rational):
    return [_rmul(x[i], rational) for i in range(8)]


def _basis_product(m1, m2):
    terms = {
        (
            (m1 & 1) + (m2 & 1),
            ((m1 >> 1) & 1) + ((m2 >> 1) & 1),
            ((m1 >> 2) & 1) + ((m2 >> 2) & 1),
        ): [1]
    }
    while True:
        new_terms = {}
        changed = False
        for (i, j, k), coeff in terms.items():
            if i >= 2:
                changed = True
                key = (i - 2, j, k)
                new_terms[key] = _padd(
                    new_terms.get(key, []), _pmul(coeff, [1, MOD - 4])
                )
            elif j >= 2:
                changed = True
                key = (i, j - 2, k)
                new_terms[key] = _padd(
                    new_terms.get(key, []), _pmul(coeff, [1, MOD - 4, MOD - 16])
                )
            elif k >= 2:
                changed = True
                key = (i, j, k - 2)
                new_terms[key] = _padd(
                    new_terms.get(key, []), _pmul(coeff, [2, MOD - 4])
                )
                key2 = (i, j + 1, k - 2)
                new_terms[key2] = _padd(
                    new_terms.get(key2, []), _pmul(coeff, [2])
                )
            else:
                new_terms[(i, j, k)] = _padd(new_terms.get((i, j, k), []), coeff)
        terms = new_terms
        if not changed:
            break
    return [
        (i + 2 * j + 4 * k, coeff)
        for (i, j, k), coeff in terms.items() if coeff
    ]


_BASIS = [[_basis_product(a, b) for b in range(8)] for a in range(8)]


def _emul(x, y):
    result = _ezero()
    for a in range(8):
        if not x[a][0]:
            continue
        for b in range(8):
            if not y[b][0]:
                continue
            product = _rmul(x[a], y[b])
            for index, coeff in _BASIS[a][b]:
                result[index] = _radd(
                    result[index], _rmul(product, _rnorm(coeff, [1]))
                )
    return result


def _einv(x):
    """Inverse in the field, by solving an 8x8 system over F_p(z)."""
    columns = [
        _emul(x, _emonomial(m & 1, (m >> 1) & 1, (m >> 2) & 1))
        for m in range(8)
    ]
    matrix = [
        [columns[c][r] for c in range(8)] + [_ONE if r == 0 else _ZERO]
        for r in range(8)
    ]
    for c in range(8):
        pivot = next(r for r in range(c, 8) if matrix[r][c][0])
        matrix[c], matrix[pivot] = matrix[pivot], matrix[c]
        piv = matrix[c][c]
        piv_inv = _rnorm(piv[1], piv[0])
        matrix[c] = [_rmul(value, piv_inv) for value in matrix[c]]
        for r in range(8):
            if r != c and matrix[r][c][0]:
                factor = matrix[r][c]
                matrix[r] = [
                    _radd(matrix[r][j], _rneg(_rmul(factor, matrix[c][j])))
                    for j in range(9)
                ]
    return [matrix[i][8] for i in range(8)]


def verify_ode(q):
    """Check sum_i q_i(z) A^{(i)}(z) = 0 symbolically in F_p(z)(s,w,t)."""
    s_el = _emonomial(1, 0, 0)
    w_el = _emonomial(0, 1, 0)
    t_el = _emonomial(0, 0, 1)
    s_deriv = _escale(_einv(s_el), _rnorm([MOD - 2], [1]))
    w_deriv = _escale(_einv(w_el), _rnorm([MOD - 2, MOD - 16], [1]))
    t_deriv = _emul(
        _eadd(_econst([MOD - 2]), w_deriv), _einv(t_el)
    )

    def derivative(element):
        result = _ezero()
        for m in range(8):
            if not element[m][0]:
                continue
            i, j, k = m & 1, (m >> 1) & 1, (m >> 2) & 1
            result = _eadd(
                result,
                _escale(_emonomial(i, j, k), _rderiv(element[m])),
            )
            if i:
                result = _eadd(result, _emul(
                    _escale(_emonomial(0, j, k), element[m]), s_deriv
                ))
            if j:
                result = _eadd(result, _emul(
                    _escale(_emonomial(i, 0, k), element[m]), w_deriv
                ))
            if k:
                result = _eadd(result, _emul(
                    _escale(_emonomial(i, j, 0), element[m]), t_deriv
                ))
        return result

    inner = _econst([5, MOD - 4])
    inner = _eadd(inner, w_el)
    inner = _eadd(inner, _escale(s_el, _rnorm([4], [1])))
    inner = _eadd(inner, _escale(
        _emul(_eadd(_econst([2]), s_el), t_el), _rnorm([MOD - 1], [1])
    ))
    a_element = _escale(_einv(_emul(t_el, inner)), _rnorm([0, MOD - 8], [1]))

    total = _ezero()
    deriv = a_element
    for i in range(9):
        total = _eadd(total, _escale(deriv, _rnorm(_trim(q[i]), [1])))
        deriv = derivative(deriv)
    assert all(not coeff[0] for coeff in total)


def recurrence_polynomials(q):
    """Polynomials C_s(m), s=0..15, with sum_s C_s(m) A(m-s) = 0.

    This is the coefficient of z^(m-7) in the ODE: the term from
    q_i[d] z^d A^{(i)} contributes q_i[d] * (m-s)(m-s-1)...(m-s-i+1)
    times A(m-s), where s = 7 + d - i.
    """
    polys = [[0] for _ in range(16)]
    for i in range(9):
        for d in range(15):
            if q[i][d] == 0:
                continue
            s = 7 + d - i
            assert s >= 0  # the only s<0 coefficient, q_8[0], is zero
            poly = [1]
            for t in range(i):
                new_poly = [0] * (len(poly) + 1)
                for index, coeff in enumerate(poly):
                    new_poly[index] = (
                        new_poly[index] + coeff * ((-s - t) % MOD)
                    ) % MOD
                    new_poly[index + 1] = (new_poly[index + 1] + coeff) % MOD
                poly = new_poly
            poly = [coeff * q[i][d] % MOD for coeff in poly]
            merged = [0] * max(len(polys[s]), len(poly))
            for index in range(len(merged)):
                merged[index] = (
                    (polys[s][index] if index < len(polys[s]) else 0)
                    + (poly[index] if index < len(poly) else 0)
                ) % MOD
            polys[s] = merged
    for s in range(16):
        polys[s] += [0] * (9 - len(polys[s]))
    # Leading coefficient factorisation used by the C iterator.
    lead = [1]
    for root in [MOD - 1, 0, 1, 2, 3, 4, 5, 6]:  # (m+1)m(m-1)...(m-6)
        new_lead = [0] * (len(lead) + 1)
        for index, coeff in enumerate(lead):
            new_lead[index] = (new_lead[index] - coeff * root) % MOD
            new_lead[index + 1] = (new_lead[index + 1] + coeff) % MOD
        lead = new_lead
    scale = polys[0][8]
    assert polys[0] == [coeff * scale % MOD for coeff in lead]
    return polys


def solve():
    A = series_terms(500)
    q = fit_ode(A)
    verify_ode(q)
    polys = recurrence_polynomials(q)
    payload = "\n".join(" ".join(map(str, row)) for row in polys)
    payload += "\n" + " ".join(map(str, A[:15])) + "\n10000000\n"
    at100, answer = map(int, run_c("iterate", payload).split())
    assert at100 == A[100] == 71792794
    return answer


if __name__ == "__main__":
    terms = series_terms(100)
    assert terms[3] == MOD - 6
    assert terms[10] == MOD - 177666
    assert terms[100] == 71792794
    print(solve())
