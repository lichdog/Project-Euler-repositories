"""Problem 177: Count non-similar convex quadrilaterals whose eight diagonal corner angles are whole degrees.
Approach: Fix the angle between the diagonals and three corner angles; the sine rule in the four small triangles then determines the eighth angle through a tangent formula. Vectorise the search with numpy, keep integer solutions with all vertex angles below 180 degrees, and canonicalise each angle octuple under the dihedral symmetries.
Answer: 129325
"""
import numpy as np

def solve():
    sin = np.sin(np.deg2rad(np.arange(181)))
    chunks = []
    for p in range(2, 179):
        # a2 and c2 can reach 179 - p, leaving b1 = d1 = 1 degree
        a_vals = np.arange(1, 180 - p)
        b_vals = np.arange(1, p)
        if len(a_vals) == 0 or len(b_vals) == 0:
            continue
        # t = R/L in L*sin(p-d2) = R*sin(d2), separable in the three free angles
        u = sin[a_vals] / sin[180 - p - a_vals]
        v = sin[b_vals] / sin[p - b_vals]
        t = u[:, None, None] * v[None, :, None] * u[None, None, :]
        t += np.cos(np.deg2rad(p))
        np.arctan2(np.sin(np.deg2rad(p)), t, out=t)
        t *= 180.0 / np.pi
        rounded = np.round(t)
        mask = (np.abs(t - rounded) < 1e-9) & (rounded >= 1) & (rounded < p)
        idx = np.argwhere(mask)
        if len(idx) == 0:
            continue
        a2 = a_vals[idx[:, 0]]
        b2 = b_vals[idx[:, 1]]
        c2 = a_vals[idx[:, 2]]
        d2 = rounded[idx[:, 0], idx[:, 1], idx[:, 2]].astype(int)
        a1 = p - d2
        b1 = 180 - p - a2
        c1 = p - b2
        d1 = 180 - p - c2
        ok = (a1 + a2 < 180) & (b1 + b2 < 180) & (c1 + c2 < 180) & (d1 + d2 < 180)
        chunks.append(np.stack([a1, a2, b1, b2, c1, c2, d1, d2], axis=1)[ok])
    arr = np.concatenate(chunks)
    powers = 180 ** np.arange(7, -1, -1, dtype=np.int64)
    forms = []
    reflected = arr[:, [1, 0, 7, 6, 5, 4, 3, 2]]
    for seq in (arr, reflected):
        for shift in (0, 2, 4, 6):
            forms.append(np.roll(seq, -shift, axis=1).astype(np.int64) @ powers)
    return len(np.unique(np.min(np.stack(forms), axis=0)))
if __name__ == "__main__":
    print(solve())
