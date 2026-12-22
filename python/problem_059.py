"""Sum of the plaintext bytes of a message XOR-encrypted with a repeating
three-letter lowercase key.

Approach: each key position is independent, so choose the key byte for each
of the three residue classes that gives the most English-like letters
(spaces and common letters weighted highest), then decrypt and sum.
Answer: 129448
"""
from pathlib import Path

WEIGHTS = {" ": 13.0, "e": 12.0, "t": 9.0, "a": 8.0, "o": 7.5, "i": 7.0,
           "n": 7.0, "s": 6.5, "h": 6.0, "r": 6.0, "d": 4.5, "l": 4.0,
           "u": 3.0}


def solve():
    path = Path(__file__).resolve().parent / "data" / "0059_cipher.txt"
    cipher = [int(x) for x in path.read_text().replace("\n", ",").split(",")
              if x.strip()]
    key = []
    for pos in range(3):
        column = cipher[pos::3]
        best = max(
            range(ord("a"), ord("z") + 1),
            key=lambda k: sum(WEIGHTS.get(chr(c ^ k).lower(), -5.0)
                              if 32 <= (c ^ k) < 127 else -50.0
                              for c in column))
        key.append(best)
    return sum(c ^ key[i % 3] for i, c in enumerate(cipher))


if __name__ == "__main__":
    print(solve())
