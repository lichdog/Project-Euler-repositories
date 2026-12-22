"""Problem 84: Find the three most visited Monopoly squares using two four-sided dice.
Approach: Markov chain over square and consecutive-doubles count, with card draws as probabilities, iterated to convergence.
Answer: 101524
"""
def destinations(pos):
    if pos == 30:
        yield 10, 1.0
    elif pos in (2, 17, 33):
        yield 0, 1 / 16
        yield 10, 1 / 16
        yield pos, 14 / 16
    elif pos in (7, 22, 36):
        railways = (5, 15, 25, 35)
        next_r = next((r for r in railways if r > pos), railways[0])
        next_u = 12 if pos < 12 or pos >= 28 else 28
        for target in (0, 10, 11, 24, 39, 5, next_r, next_r, next_u):
            yield target, 1 / 16
        back = (pos - 3) % 40
        if back in (2, 17, 33):
            yield 0, 1 / 256
            yield 10, 1 / 256
            yield back, 14 / 256
        else:
            yield back, 1 / 16
        yield pos, 6 / 16
    else:
        yield pos, 1.0
def solve():
    dist = {(0, 0): 1.0}
    for _ in range(1000):
        new = {}
        for (pos, doubles), prob in dist.items():
            for d1 in range(1, 5):
                for d2 in range(1, 5):
                    p = prob / 16
                    if d1 == d2 and doubles == 2:
                        new[(10, 0)] = new.get((10, 0), 0.0) + p
                        continue
                    nd = doubles + 1 if d1 == d2 else 0
                    landing = (pos + d1 + d2) % 40
                    for target, q in destinations(landing):
                        key = (target, 0 if target == 10 and landing != 10 else nd)
                        new[key] = new.get(key, 0.0) + p * q
        delta = max(abs(new.get(k, 0.0) - dist.get(k, 0.0)) for k in set(new) | set(dist))
        dist = new
        if delta < 1e-15:
            break
    square_prob = [0.0] * 40
    for (pos, _), prob in dist.items():
        square_prob[pos] += prob
    top = sorted(range(40), key=lambda s: -square_prob[s])[:3]
    return "".join(f"{s:02d}" for s in top)
if __name__ == "__main__":
    print(solve())
