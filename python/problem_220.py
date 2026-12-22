"""Problem 220: Find the cursor position after 10^12 steps of the Heighway dragon D_50.
Approach: Precompute for each order the step count, net displacement and net turn of the a- and b-expansions; then walk the expansion recursively, applying whole blocks whose steps fit in the remaining budget.
Answer: 139776,963904
"""
def compose(t1, t2):
    s1, x1, y1, r1 = t1
    s2, x2, y2, r2 = t2
    for _ in range(r1 % 4):
        x2, y2 = y2, -x2
    return (s1 + s2, x1 + x2, y1 + y2, (r1 + r2) % 4)

def solve():
    forward = (1, 0, 1, 0)
    left = (0, 0, 0, 3)
    right = (0, 0, 0, 1)
    identity = (0, 0, 0, 0)
    a_trans = [identity]
    b_trans = [identity]
    for _ in range(50):
        a, b = a_trans[-1], b_trans[-1]
        a_trans.append(compose(compose(compose(compose(a, right), b), forward), right))
        b_trans.append(compose(compose(compose(compose(left, forward), a), left), b))

    def apply(state, trans):
        x, y, heading = state
        _, dx, dy, turn = trans
        for _ in range(heading):
            dx, dy = dy, -dx
        return (x + dx, y + dy, (heading + turn) % 4)

    def walk(node, n, budget, state):
        if budget <= 0:
            return state, 0
        if node == "F":
            return apply(state, forward), 1
        if node == "L":
            return apply(state, left), 0
        if node == "R":
            return apply(state, right), 0
        trans = a_trans[n] if node == "A" else b_trans[n] if node == "B" else compose(forward, a_trans[n])
        if budget >= trans[0]:
            return apply(state, trans), trans[0]
        if node == "D":
            seq = [("F", 0), ("A", n)]
        elif node == "A":
            seq = [("A", n - 1), ("R", 0), ("B", n - 1), ("F", 0), ("R", 0)]
        else:
            seq = [("L", 0), ("F", 0), ("A", n - 1), ("L", 0), ("B", n - 1)]
        used = 0
        for child, child_n in seq:
            state, u = walk(child, child_n, budget - used, state)
            used += u
        return state, used

    x, y, _ = walk("D", 50, 10 ** 12, (0, 0, 0))[0]
    return f"{x},{y}"
if __name__ == "__main__":
    print(solve())
