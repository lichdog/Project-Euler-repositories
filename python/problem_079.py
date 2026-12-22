"""Problem 79: Recover the shortest passcode consistent with successful login triples.
Approach: Build precedence edges from each triple and topologically sort the digits.
Answer: 73162890
"""
from pathlib import Path
def solve():
    path = Path(__file__).resolve().parent / "data" / "0079_keylog.txt"
    entries = [line.strip() for line in path.read_text().splitlines() if line.strip()]
    digits = set("".join(entries))
    before = {d: set() for d in digits}
    for a, b, c in entries:
        before[b].add(a)
        before[c].update((a, b))
    result, remaining = [], set(digits)
    while remaining:
        ready = [d for d in remaining if not (before[d] & remaining)]
        if not ready:
            raise ValueError("cyclic constraints")
        chosen = min(ready)
        result.append(chosen)
        remaining.remove(chosen)
    return "".join(result)
if __name__ == "__main__":
    print(solve())
