"""Problem 224: Count barely obtuse triangles a <= b <= c with a^2 + b^2 = c^2 - 1 and perimeter at most 75,000,000.
Approach: Write d = c - b and e = c + b, so de = a^2 + 1, the perimeter is a + e, and b >= a bounds a between two functions of d; parity forces d odd and a even. For each d the admissible a form residue classes modulo d with a^2 = -1 (mod d), which exist only when every prime factor of d is 1 mod 4; the classes are built prime-power by prime-power with CRT (Hensel lifting the roots modulo p) vectorised over blocks of d in numpy.
Answer: 4137330
"""
import numpy as np

def isqrt_vec(x):
    r = np.sqrt(x.astype(np.float64)).astype(np.int64)
    for _ in range(3):
        too_big = r * r > x
        r[too_big] -= 1
        too_small = (r + 1) * (r + 1) <= x
        r[too_small] += 1
    return r

def modinv_vec(a, m):
    old_r, r = a % m, m.copy()
    old_s, s = np.ones_like(a), np.zeros_like(a)
    while np.any(r):
        mask = r != 0
        q = np.zeros_like(a)
        q[mask] = old_r[mask] // r[mask]
        new_r = np.where(mask, old_r - q * r, 0)
        new_s = np.where(mask, old_s - q * s, s)
        old_r = np.where(mask, r, old_r)
        r = new_r
        old_s = np.where(mask, s, old_s)
        s = new_s
    return old_s % m

def solve():
    perimeter = 75000000
    d_max = int(perimeter / 8.2) + 10
    spf = np.zeros(d_max + 1, dtype=np.int32)
    lim = int(d_max ** 0.5) + 1
    sieve = bytearray(b"\x01") * (d_max + 1)
    sieve[0:2] = b"\x00\x00"
    for i in range(2, int(d_max ** 0.5) + 1):
        if sieve[i]:
            sieve[i * i::i] = b"\x00" * len(sieve[i * i::i])
    for p in range(2, lim + 1):
        if sieve[p]:
            seg = spf[p * p::p]
            seg[seg == 0] = p
    sqrt_minus1 = np.zeros(d_max + 1, dtype=np.int64)
    primes_1mod4 = [p for p in range(5, d_max + 1, 4) if sieve[p]]
    for p in primes_1mod4:
        g = 2
        while pow(g, (p - 1) // 2, p) != p - 1:
            g += 1
        sqrt_minus1[p] = pow(g, (p - 1) // 4, p)
    total = 0
    for start in range(1, d_max + 1, 250000):
        d = np.arange(start, min(start + 250000, d_max + 1), dtype=np.int64)
        d = d[d % 2 == 1]
        s = isqrt_vec(2 * d * d - 1)
        s = np.where(s * s < 2 * d * d - 1, s + 1, s)
        a_min = d + s
        a_max = (isqrt_vec(d * d + 4 * (perimeter * d - 1)) - d) // 2
        for _ in range(3):
            too_big = a_max * a_max + d * a_max + 1 - perimeter * d > 0
            a_max[too_big] -= 1
            too_small = (a_max + 1) * (a_max + 1) + d * (a_max + 1) + 1 - perimeter * d <= 0
            a_max[too_small] += 1
        keep = a_min <= a_max
        d, a_min, a_max = d[keep], a_min[keep], a_max[keep]
        if len(d) == 0:
            continue
        x = d.copy()
        steps = []
        bad = np.zeros(len(d), dtype=bool)
        while np.any(x > 1):
            p = spf[x].astype(np.int64)
            p = np.where(p == 0, x, p)
            valid = x > 1
            q = np.ones_like(d)
            while True:
                mask = valid & (x % p == 0)
                if not mask.any():
                    break
                x[mask] //= p[mask]
                q[mask] *= p[mask]
            bad |= valid & (p % 4 == 3)
            steps.append((p, q, valid))
        keep = ~bad
        d, a_min, a_max = d[keep], a_min[keep], a_max[keep]
        steps = [(p[keep], q[keep], valid[keep]) for p, q, valid in steps]
        if len(d) == 0:
            continue
        root = np.zeros(len(d), dtype=np.int64)
        mod = np.ones(len(d), dtype=np.int64)
        didx = np.arange(len(d))
        mod_d = np.ones(len(d), dtype=np.int64)
        for p, q, valid in steps:
            rq = np.ones(len(d), dtype=np.int64)
            if valid.any():
                rq[valid] = sqrt_minus1[p[valid]]
                lift = valid & (q > p)
                if lift.any():
                    pp, qq = p[lift], q[lift]
                    rr = rq[lift].copy()
                    pk = pp.copy()
                    inv2r = modinv_vec((2 * rr) % pp, pp)
                    while np.any(pk < qq):
                        mask = pk < qq
                        tt = np.zeros_like(rr)
                        tt[mask] = (-(((rr[mask] * rr[mask] + 1) // pk[mask]) % pp[mask])
                                    * inv2r[mask]) % pp[mask]
                        rr = np.where(mask, rr + pk * tt, rr)
                        pk = np.where(mask, pk * pp, pk)
                    rq[lift] = rr
            qd, vd, rqd = q[didx], valid[didx], rq[didx]
            k = np.where(vd, 2, 1).astype(np.int64)
            total_exp = int(k.sum())
            starts = np.zeros(len(k), dtype=np.int64)
            starts[1:] = np.cumsum(k)[:-1]
            j = np.arange(total_exp) - np.repeat(starts, k)
            didx = np.repeat(didx, k)
            root = np.repeat(root, k)
            mod = np.repeat(mod, k)
            qd = np.repeat(qd, k)
            vd = np.repeat(vd, k)
            rqd = np.repeat(rqd, k)
            qroot = np.where(j == 0, rqd, qd - rqd)
            if vd.any():
                inv_d = np.ones(len(d), dtype=np.int64)
                need = valid & (mod_d > 1)
                if need.any():
                    inv_d[need] = modinv_vec(mod_d[need], q[need])
                tt = ((qroot - root) * inv_d[didx]) % qd
                root = np.where(vd, root + mod * tt, root)
                mod = np.where(vd, mod * qd, mod)
            mod_d = np.where(valid, mod_d * q, mod_d)
        dd = d[didx]
        first = root + ((a_min[didx] - root + dd - 1) // dd) * dd
        cnt = np.where(first <= a_max[didx], (a_max[didx] - first) // dd + 1, 0)
        cnt = np.where(first % 2 == 0, (cnt + 1) // 2, cnt // 2)
        total += int(cnt.sum())
    return total
if __name__ == "__main__":
    print(solve())
