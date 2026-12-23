"""Problem 547: Sum, over distinct hollow square laminae of size 40, of the expected distance between two random points in the lamina.
https://projecteuler.net/problem=547
Approach: A lamina is an outer square minus an inner rectangle, so by inclusion its distance integral is I(O,O)-2I(O,I)+I(I,I).  For two rectangles, passing to difference variables makes the weight a product of piecewise-linear overlap lengths; the resulting integrals of sqrt(u^2+v^2) times 1, u, v and uv are evaluated with closed-form antiderivatives, vectorised over all shapes up to rotation/reflection.
"""
import numpy as np


def _antiderivatives(U, V):
    """Double antiderivatives of sqrt(U^2+V^2) times 1, U, V and U*V."""
    R = np.sqrt(U * U + V * V)
    safe_u = np.where(U == 0, 1.0, U)
    safe_v = np.where(V == 0, 1.0, V)
    asinh_v_u = np.arcsinh(V / np.abs(safe_u))
    asinh_u_v = np.arcsinh(U / np.abs(safe_v))
    f0 = (
        U * V * R / 3
        + np.where(U == 0, 0, U**3 * asinh_v_u / 6)
        + np.where(V == 0, 0, V**3 * asinh_u_v / 6)
    )
    fu = (
        V * R**3 / 4
        + 3 * U * U * V * R / 8
        + np.where(U == 0, 0, 3 * U**4 * asinh_v_u / 8)
    ) / 3
    fv = (
        U * R**3 / 4
        + 3 * V * V * U * R / 8
        + np.where(V == 0, 0, 3 * V**4 * asinh_u_v / 8)
    ) / 3
    fuv = R**5 / 15
    return f0, fu, fv, fuv


def _rectangle_pair_integral(A, B):
    """Integral of |p-q| over p in A, q in B, for arrays of rectangles.

    A and B are tuples (x1, x2, y1, y2) of equal-length arrays.
    """
    x1, x2, y1, y2 = [np.asarray(v, dtype=float) for v in A]
    x3, x4, y3, y4 = [np.asarray(v, dtype=float) for v in B]
    # Breakpoints of the overlap-length weights in difference variables.
    ub = np.sort(np.stack([x1 - x4, x1 - x3, x2 - x4, x2 - x3], axis=1), axis=1)
    vb = np.sort(np.stack([y1 - y4, y1 - y3, y2 - y4, y2 - y3], axis=1), axis=1)
    wx = np.maximum(
        0, np.minimum(x2[:, None], x4[:, None] + ub) - np.maximum(x1[:, None], x3[:, None] + ub)
    )
    wy = np.maximum(
        0, np.minimum(y2[:, None], y4[:, None] + vb) - np.maximum(y1[:, None], y3[:, None] + vb)
    )
    U = np.broadcast_to(ub[:, :, None], (len(x1), 4, 4))
    V = np.broadcast_to(vb[:, None, :], (len(x1), 4, 4))
    deltas = [
        F[:, 1:, 1:] - F[:, :-1, 1:] - F[:, 1:, :-1] + F[:, :-1, :-1]
        for F in _antiderivatives(U, V)
    ]

    def alpha_beta(breaks, w):
        denom = breaks[:, 1:] - breaks[:, :-1]
        beta = np.where(
            denom > 0, (w[:, 1:] - w[:, :-1]) / np.where(denom > 0, denom, 1), 0
        )
        alpha = w[:, :-1] - beta * breaks[:, :-1]
        return alpha, beta

    alpha, beta = alpha_beta(ub, wx)
    gamma, delta = alpha_beta(vb, wy)
    return (
        np.einsum("ni,nj,nij->n", alpha, gamma, deltas[0])
        + np.einsum("ni,nj,nij->n", beta, gamma, deltas[1])
        + np.einsum("ni,nj,nij->n", alpha, delta, deltas[2])
        + np.einsum("ni,nj,nij->n", beta, delta, deltas[3])
    )


def _shapes(n):
    """Margin tuples (left, top, right, bottom), distinct up to symmetry."""
    result = set()
    for left in range(1, n):
        for right in range(1, n - left):
            if n - left - right < 1:
                continue
            for top in range(1, n):
                for bottom in range(1, n - top):
                    if n - top - bottom < 1:
                        continue
                    margins = (left, top, right, bottom)
                    transforms = []
                    for k in range(4):
                        rotation = margins[k:] + margins[:k]
                        transforms.append(rotation)
                        transforms.append(rotation[::-1])
                    result.add(min(transforms))
    return sorted(result)


def solve(n=40):
    shapes = _shapes(n)
    left = np.array([s[0] for s in shapes], dtype=float)
    top = np.array([s[1] for s in shapes], dtype=float)
    right = np.array([s[2] for s in shapes], dtype=float)
    bottom = np.array([s[3] for s in shapes], dtype=float)
    inner_w = n - left - right
    inner_h = n - top - bottom
    outer = (np.zeros_like(left), np.full_like(left, n),
             np.zeros_like(left), np.full_like(left, n))
    inner = (left, left + inner_w, top, top + inner_h)
    integral = (
        _rectangle_pair_integral(outer, outer)
        - 2 * _rectangle_pair_integral(outer, inner)
        + _rectangle_pair_integral(inner, inner)
    )
    area = n * n - inner_w * inner_h
    return float(np.sum(integral / area**2))


if __name__ == "__main__":
    print(f"{solve():.4f}")
