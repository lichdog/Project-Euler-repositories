"""Problem 670: Colouring a 2-by-n strip with tiles of lengths 1, 2 and 3.
https://projecteuler.net/problem=670
Approach: Transfer across columns.  The state at a cut records, for each
row, whether a horizontal tile crosses the cut and with how much length
remaining, and whether the two ending tiles are one vertical domino.
Colour symmetry reduces the state to ten types; transitions enumerate the
tile placed in the next column, enforcing different colours for edge-
adjacent tiles and forbidding four tile corners at the cut point (which
forces a vertical domino after a double boundary unless the previous
column was one).  The 10-by-10 matrix is raised to the required power.
"""

MOD = 1_000_004_321
STATES = [(st, sb, False) for st in range(3) for sb in range(3)] + [(0, 0, True)]
INDEX = {state: i for i, state in enumerate(STATES)}


def _options(k, st, sb, ct, cb):
    """Next-column choices: (next_st, next_sb, next_ct, next_cb)."""
    if st > 0 and sb > 0:
        yield st - 1, sb - 1, ct, cb
    elif st > 0:
        for length in (1, 2, 3):
            for col in range(k):
                if col != cb and col != ct:
                    yield st - 1, length - 1, ct, col
    elif sb > 0:
        for length in (1, 2, 3):
            for col in range(k):
                if col != ct and col != cb:
                    yield length - 1, sb - 1, col, cb
    else:
        for col in range(k):
            if col != ct and col != cb:
                yield 0, 0, col, col
        if ct == cb:  # previous column a vertical domino: no four corners
            for lt in (1, 2, 3):
                for lb in (1, 2, 3):
                    for colt in range(k):
                        if colt == ct:
                            continue
                        for colb in range(k):
                            if colb != cb and colb != colt:
                                yield lt - 1, lb - 1, colt, colb


def _type(nst, nsb, nct, ncb):
    if nst == 0 and nsb == 0 and nct == ncb:
        return (0, 0, True)
    return (nst, nsb, False)


def transition(k):
    size = len(STATES)
    matrix = [[0] * size for _ in range(size)]
    for st, sb, eq in STATES:
        ct, cb = (0, 0) if eq else (0, 1)
        for option in _options(k, st, sb, ct, cb):
            matrix[INDEX[(st, sb, eq)]][INDEX[_type(*option)]] += 1
    return matrix


def initial(k):
    vector = [0] * len(STATES)
    options = [(0, 0, col, col) for col in range(k)]
    for lt in (1, 2, 3):
        for lb in (1, 2, 3):
            for colt in range(k):
                for colb in range(k):
                    if colb != colt:
                        options.append((lt - 1, lb - 1, colt, colb))
    for option in options:
        vector[INDEX[_type(*option)]] += 1
    return vector


def _mat_mul(a, b):
    size = len(a)
    return [
        [sum(a[i][t] * b[t][j] for t in range(size)) % MOD for j in range(size)]
        for i in range(size)
    ]


def _mat_pow(matrix, power):
    size = len(matrix)
    result = [[int(i == j) for j in range(size)] for i in range(size)]
    while power:
        if power & 1:
            result = _mat_mul(result, matrix)
        matrix = _mat_mul(matrix, matrix)
        power >>= 1
    return result


def colourings(k, n):
    vector = initial(k)
    if n > 1:
        power = _mat_pow(transition(k), n - 1)
        vector = [
            sum(vector[t] * power[t][j] for t in range(len(STATES))) % MOD
            for j in range(len(STATES))
        ]
    return sum(
        vector[i] for i, state in enumerate(STATES) if state[0] == 0 and state[1] == 0
    ) % MOD


def solve():
    return colourings(4, 10**16)


if __name__ == "__main__":
    print(solve())
