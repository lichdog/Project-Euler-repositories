"""Problem 271: Sum the modular cube roots of 1 modulo a large squarefree number.
Approach: Factor the modulus, find cube roots of 1 modulo each prime factor,
and combine all choices with the Chinese remainder theorem.
Answer: 4617456485273129588
"""


def solve():
    n = 13082761331670030
    x = n
    factors = []
    d = 2
    while d * d <= x:
        if x % d == 0:
            factors.append(d)
            while x % d == 0:
                x //= d
        d += 1 if d == 2 else 2
    if x > 1:
        factors.append(x)
    residues = [(0, 1)]
    for p in factors:
        roots = [value for value in range(p) if pow(value, 3, p) == 1]
        new_residues = []
        for residue, modulus in residues:
            inverse = pow(modulus, -1, p)
            for root in roots:
                t = ((root - residue) * inverse) % p
                new_residues.append((residue + modulus * t, modulus * p))
        residues = new_residues
    return sum(residue for residue, _ in residues if residue > 1)


if __name__ == "__main__":
    print(solve())
