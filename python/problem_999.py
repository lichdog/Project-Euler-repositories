"""Problem 999: Find a huge term of an alternating Somos-type recurrence modulo a prime.
Approach: Rescale to an elliptic divisibility sequence W with W0..W4 = 0,1,2,-4,-32; a_n is, up to sign, W_n divided by 2^floor(n^2/4).  A window of W values is doubled repeatedly with the EDS addition identity, giving an O(log^2 n) computation modulo the prime.
Answer: 801096743
Link: https://projecteuler.net/problem=999
"""

MOD = 1234567891

def _w_small(limit):
    """Exact W[0..limit] from W_{n+2}W_{n-2}=4W_{n+1}W_{n-1}+4W_n^2."""
    w = [0] * (limit + 1)
    if limit >= 1:
        w[1] = 1
    if limit >= 2:
        w[2] = 2
    if limit >= 3:
        w[3] = -4
    if limit >= 4:
        w[4] = -32
    for n in range(3, limit - 1):
        # solve for W_{n+2}; division is exact
        w[n + 2] = (4 * w[n + 1] * w[n - 1] + 4 * w[n] * w[n]) // w[n - 2]
    return w

def _w_mod(n):
    """W_n modulo MOD by repeated window doubling."""
    if n <= 4:
        return [0, 1, 2, -4, -32][n] % MOD
    # levels: targets obtained by halving n
    levels = []
    t = n
    while t > 130:
        levels.append(t)
        t //= 2
    levels.reverse()
    halvings = len(levels)
    radius = 2 * halvings + 4
    small = _w_small(t + radius + 2)
    # window[i] = W_{t-radius+i}
    window = [small[t - radius + i] % MOD for i in range(2 * radius + 1)]
    centre = t
    # small W values modulo MOD for divisions, with W_{-k}=-W_k
    wsmall = [x % MOD for x in _w_small(radius + 2)]
    def w_at(k):
        # W_k for small |k|
        if k >= 0:
            return wsmall[k]
        return (-wsmall[-k]) % MOD
    for target in levels:
        # target is 2*centre or 2*centre+1; shrink radius by 2
        new_radius = radius - 2
        new_window = [0] * (2 * new_radius + 1)
        # helper to read old window at offset o from centre
        def old(o):
            return window[o + radius]
        wm = old(0)
        wm1 = old(1)
        wmm1 = old(-1)
        if target == 2 * centre:
            for k in range(-new_radius, new_radius + 1):
                if k == 0:
                    # doubling formula, W_2=2
                    val = wm * (old(2) * wmm1 % MOD * wmm1 - old(-2) * wm1 % MOD * wm1) % MOD
                    val = val * pow(2, MOD - 2, MOD) % MOD
                else:
                    rhs = (old(k + 1) * old(k - 1) % MOD * wm % MOD * wm
                           - wm1 * wmm1 % MOD * old(k) % MOD * old(k)) % MOD
                    val = rhs * pow(w_at(k), MOD - 2, MOD) % MOD
                new_window[k + new_radius] = val
        else:  # target == 2*centre+1
            wm2 = old(2)
            for k in range(-new_radius, new_radius + 1):
                if k == 1:
                    # W_{2(centre+1)} by doubling at centre+1
                    c1 = wm1
                    val = c1 * (old(3) * wm % MOD * wm - old(-1) * wm2 % MOD * wm2) % MOD
                    val = val * pow(2, MOD - 2, MOD) % MOD
                else:
                    rhs = (wm2 * wm % MOD * old(k) % MOD * old(k)
                           - old(k + 1) * old(k - 1) % MOD * wm1 % MOD * wm1) % MOD
                    val = rhs * pow(w_at(1 - k), MOD - 2, MOD) % MOD
                new_window[k + new_radius] = val
        window = new_window
        radius = new_radius
        centre = target
    return window[radius]

def a_mod(n):
    sign = -1 if ((n - 1) // 2) % 2 else 1
    val = _w_mod(n) * pow(pow(2, (n * n) // 4, MOD), MOD - 2, MOD) % MOD
    return sign * val % MOD

def solve():
    return a_mod(10**18 + 3)

if __name__ == "__main__":
    print(solve())
