"""Problem 237: Find the last eight digits of the number of tours on a 4 by 10^12 board between the corners of one short side.
Approach: Plug dynamic programming across rows of width 4. Frontier plugs are labelled by whether their partial path leads to the start corner, the end corner, or is paired with another dangling end; joining paired mates (a premature cycle) is rejected. Only a handful of states survive an interior row, so exponentiate that row-transition matrix.
Answer: 15836928
"""
from collections import defaultdict
from functools import lru_cache

def _canonical(plugs, left):
    mapping = {}
    next_label = 3
    out = []
    for label in list(plugs) + [left]:
        if label >= 3:
            if label not in mapping:
                mapping[label] = next_label
                next_label += 1
            out.append(mapping[label])
        else:
            out.append(label)
    return tuple(out[:4]), out[4]

def _cell_transitions(state, col, row_kind):
    plugs, left = state
    up = plugs[col]
    is_start = row_kind == "first" and col == 0
    is_end = row_kind == "first" and col == 3
    required = 1 if is_start or is_end else 2
    results = []
    for right in ([False, True] if col < 3 else [False]):
        for down in ([False] if row_kind == "last" else [False, True]):
            incoming = [x for x in (up, left) if x]
            outgoing = right + down
            if len(incoming) + outgoing != required:
                continue
            new_plugs = list(plugs)
            new_plugs[col] = 0
            out_labels = []
            ok = True
            if is_start:
                out_labels = [1] * outgoing
            elif is_end:
                if incoming:
                    label = incoming[0]
                    if label == 1:
                        ok = False
                    elif label >= 3:
                        new_plugs = [2 if x == label else x for x in new_plugs]
                else:
                    out_labels = [2] * outgoing
            elif not incoming:
                new_label = max(list(plugs) + [left, 2]) + 1
                out_labels = [new_label] * outgoing
            elif len(incoming) == 1:
                out_labels = [incoming[0]] * outgoing
            else:
                a, b = incoming
                if a == b:
                    ok = False  # would close a separate cycle
                elif {a, b} == {1, 2}:
                    if not (row_kind == "last" and col == 3):
                        ok = False
                elif a in (1, 2) or b in (1, 2):
                    endpoint = a if a in (1, 2) else b
                    paired = b if a in (1, 2) else a
                    new_plugs = [endpoint if x == paired else x
                                 for x in new_plugs]
                else:
                    new_plugs = [a if x == b else x for x in new_plugs]
            if not ok:
                continue
            new_left = 0
            index = 0
            if right:
                new_left = out_labels[index]
                index += 1
            if down:
                new_plugs[col] = out_labels[index]
            results.append(_canonical(new_plugs, new_left))
    return results

@lru_cache(maxsize=None)
def _row_transition(plugs, row_kind):
    states = {(plugs, 0): 1}
    for col in range(4):
        nxt = defaultdict(int)
        for state, count in states.items():
            for new_state in _cell_transitions(state, col, row_kind):
                nxt[new_state] += count
        states = nxt
    return tuple(sorted(
        (plugs_out, count) for (plugs_out, left), count in states.items()
        if left == 0))

def _tours(rows, mod):
    states = dict(_row_transition((0, 0, 0, 0), "first"))
    # Discover every state reachable through interior rows.
    seen = set(states)
    frontier = list(states)
    while frontier:
        state = frontier.pop()
        for new_state, _ in _row_transition(state, "middle"):
            if new_state not in seen:
                seen.add(new_state)
                frontier.append(new_state)
    ordered = sorted(seen)
    index = {state: i for i, state in enumerate(ordered)}
    size = len(ordered)
    matrix = [[0] * size for _ in range(size)]
    for state in ordered:
        for new_state, count in _row_transition(state, "middle"):
            matrix[index[state]][index[new_state]] = count % mod
    vector = [states.get(state, 0) % mod for state in ordered]

    def multiply_vector(vec, mat):
        return [sum(vec[i] * mat[i][j] for i in range(size)) % mod
                for j in range(size)]

    def multiply_matrix(left, right):
        return [[sum(left[i][k] * right[k][j] for k in range(size)) % mod
                 for j in range(size)] for i in range(size)]

    exponent = rows - 2
    while exponent:
        if exponent & 1:
            vector = multiply_vector(vector, matrix)
        matrix = multiply_matrix(matrix, matrix)
        exponent >>= 1
    total = 0
    for state, count in zip(ordered, vector):
        for new_state, ways in _row_transition(state, "last"):
            if new_state == (0, 0, 0, 0):
                total += count * ways
    return total % mod

def solve():
    return f"{_tours(10 ** 12, 10 ** 8):08d}"

if __name__ == "__main__":
    print(solve())
