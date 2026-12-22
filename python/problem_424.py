"""Problem 424: Sum of answers to 200 cryptic Kakuro puzzles.
https://projecteuler.net/problem=424
Approach: Letters A-J and white cells are variables with digit-domain
bitmasks.  Propagation enforces letters being all different, prefilled
cells matching their letter, and each run having distinct digits summing
to a value consistent with its letter expression (enumerating run
completions to restrict cell and letter domains); search branches on the
smallest remaining domain.  Puzzles are split over worker processes.
"""
import os
from multiprocessing import Pool

def _parse(line):
    tokens = []
    depth = 0
    cur = ''
    for ch in line.strip():
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
        if ch == ',' and depth == 0:
            tokens.append(cur)
            cur = ''
        else:
            cur += ch
    tokens.append(cur)
    size = int(tokens[0])
    cells = tokens[1:]
    assert len(cells) == size * size
    white_id = {}
    prefilled = {}  # white id -> letter index
    for i, tok in enumerate(cells):
        if tok == 'O' or (len(tok) == 1 and 'A' <= tok <= 'J'):
            white_id[i] = len(white_id)
            if tok != 'O':
                prefilled[white_id[i]] = ord(tok) - 65
    runs = []
    for i, tok in enumerate(cells):
        if not tok.startswith('('):
            continue
        r, c = divmod(i, size)
        for part in tok[1:-1].split(','):
            direction, letters = part[0], [ord(ch) - 65 for ch in part[1:]]
            run_cells = []
            rr, cc = r, c
            while True:
                if direction == 'h':
                    cc += 1
                else:
                    rr += 1
                if rr >= size or cc >= size:
                    break
                j = rr * size + cc
                if j not in white_id:
                    break
                run_cells.append(white_id[j])
            runs.append((run_cells, letters))
    return len(white_id), prefilled, runs

def _run_completions(cell_doms, cache):
    """Dict sum -> tuple of per-cell digit support masks."""
    if cell_doms in cache:
        return cache[cell_doms]
    length = len(cell_doms)
    min_total = length * (length + 1) // 2
    max_total = length * (19 - length) // 2
    order = sorted(range(length), key=lambda i: bin(cell_doms[i]).count('1'))
    result = {}
    chosen = [0] * length
    def rec(pos, used, total):
        if pos == length:
            if min_total <= total <= max_total:
                supports = result.get(total)
                if supports is None:
                    supports = [0] * length
                    result[total] = supports
                for i in range(length):
                    supports[i] |= 1 << chosen[i]
            return
        remaining = length - pos
        avail = [d for d in range(1, 10) if not (used >> d) & 1]
        if total + sum(avail[:remaining]) > max_total:
            return
        if total + sum(avail[-remaining:]) < min_total:
            return
        i = order[pos]
        dom = cell_doms[i] & ~used
        for d in range(1, 10):
            if (dom >> d) & 1:
                chosen[i] = d
                rec(pos + 1, used | (1 << d), total + d)
    rec(0, 0, 0)
    result = {s: tuple(sup) for s, sup in result.items()}
    cache[cell_doms] = result
    return result

def _expression_options(letters, letter_dom):
    """Dict sum -> {letter: digit support mask} for a sum expression."""
    distinct = list(dict.fromkeys(letters))
    result = {}
    assign = {}
    def rec(pos, used):
        if pos == len(distinct):
            digits = [assign[l] for l in letters]
            value = digits[0] if len(digits) == 1 else 10 * digits[0] + digits[1]
            supports = result.setdefault(value, {l: 0 for l in distinct})
            for l in distinct:
                supports[l] |= 1 << assign[l]
            return
        letter = distinct[pos]
        dom = letter_dom[letter] & ~used
        if len(letters) == 2 and letter == letters[0]:
            dom &= ~1  # tens digit cannot be zero
        for d in range(10):
            if (dom >> d) & 1:
                assign[letter] = d
                rec(pos + 1, used | (1 << d))
        assign.pop(letter, None)
    rec(0, 0)
    return result

def _propagate(letter_dom, cell_dom, prefilled, runs, cache):
    while True:
        changed = False
        if any(d == 0 for d in letter_dom) or any(d == 0 for d in cell_dom):
            return False
        # Letters all different: assigned letters and hidden singles.
        assigned = 0
        for dom in letter_dom:
            if dom & (dom - 1) == 0:
                if assigned & dom:
                    return False
                assigned |= dom
        for i in range(10):
            if letter_dom[i] & (letter_dom[i] - 1) != 0:
                new = letter_dom[i] & ~assigned
                if new != letter_dom[i]:
                    letter_dom[i] = new
                    changed = True
        for d in range(10):
            places = [i for i in range(10) if (letter_dom[i] >> d) & 1]
            if not places:
                return False
            if len(places) == 1 and letter_dom[places[0]] != (1 << d):
                letter_dom[places[0]] = 1 << d
                changed = True
        # Prefilled cells match their letter.
        for cell, letter in prefilled.items():
            new_cell = cell_dom[cell] & letter_dom[letter]
            new_letter = letter_dom[letter] & cell_dom[cell]
            if new_cell != cell_dom[cell]:
                cell_dom[cell] = new_cell
                changed = True
            if new_letter != letter_dom[letter]:
                letter_dom[letter] = new_letter
                changed = True
        if any(d == 0 for d in letter_dom) or any(d == 0 for d in cell_dom):
            return False
        # Runs.
        for run_cells, letters in runs:
            completions = _run_completions(
                tuple(cell_dom[c] for c in run_cells), cache)
            options = _expression_options(letters, letter_dom)
            feasible = [s for s in completions if s in options]
            if not feasible:
                return False
            for pos, cell in enumerate(run_cells):
                support = 0
                for s in feasible:
                    support |= completions[s][pos]
                new = cell_dom[cell] & support
                if new != cell_dom[cell]:
                    cell_dom[cell] = new
                    changed = True
            for letter in dict.fromkeys(letters):
                support = 0
                for s in feasible:
                    support |= options[s][letter]
                new = letter_dom[letter] & support
                if new != letter_dom[letter]:
                    letter_dom[letter] = new
                    changed = True
        if any(d == 0 for d in letter_dom) or any(d == 0 for d in cell_dom):
            return False
        if not changed:
            return True

def _search(letter_dom, cell_dom, prefilled, runs, cache):
    letter_dom = letter_dom[:]
    cell_dom = cell_dom[:]
    if not _propagate(letter_dom, cell_dom, prefilled, runs, cache):
        return None
    # Branch on smallest domain > 1, letters first on ties.
    best = None
    for kind, doms in (('letter', letter_dom), ('cell', cell_dom)):
        for i, dom in enumerate(doms):
            size = bin(dom).count('1')
            if size > 1 and (best is None or size < best[0]):
                best = (size, kind, i)
    if best is None:
        # Validate the complete assignment (domain supports alone do
        # not rule out repeated digits within a run).
        letters = [dom.bit_length() - 1 for dom in letter_dom]
        cells = [dom.bit_length() - 1 for dom in cell_dom]
        if sorted(letters) != list(range(10)):
            return None
        for cell, letter in prefilled.items():
            if cells[cell] != letters[letter]:
                return None
        for run_cells, expr in runs:
            digits = [cells[c] for c in run_cells]
            if len(set(digits)) != len(digits):
                return None
            value = (letters[expr[0]] if len(expr) == 1
                     else 10 * letters[expr[0]] + letters[expr[1]])
            if sum(digits) != value:
                return None
        return letter_dom, cell_dom
    _, kind, i = best
    dom = letter_dom[i] if kind == 'letter' else cell_dom[i]
    for d in range(10):
        if (dom >> d) & 1:
            new_letter = letter_dom[:]
            new_cell = cell_dom[:]
            if kind == 'letter':
                new_letter[i] = 1 << d
            else:
                new_cell[i] = 1 << d
            result = _search(new_letter, new_cell, prefilled, runs, cache)
            if result is not None:
                return result
    return None

def solve_puzzle(line):
    n_white, prefilled, runs = _parse(line)
    letter_dom = [(1 << 10) - 1] * 10
    cell_dom = [sum(1 << d for d in range(1, 10))] * n_white
    result = _search(letter_dom, cell_dom, prefilled, runs, {})
    if result is None:
        raise ValueError('no solution')
    letter_dom, _ = result
    answer = ''.join(str(dom.bit_length() - 1) for dom in letter_dom)
    return int(answer)

def solve():
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                        'data', '0424_kakuro200.txt')
    with open(path) as f:
        lines = [line.strip() for line in f if line.strip()]
    workers = min(4, os.cpu_count() or 1)
    if workers == 1:
        return sum(solve_puzzle(line) for line in lines)
    with Pool(workers) as pool:
        return sum(pool.map(solve_puzzle, lines, chunksize=5))

if __name__ == "__main__":
    print(solve())
