"""Problem 640: Shut the Box with 12 cards and two dice.
https://projecteuler.net/problem=640
Approach: The state is the set of cards still face up.  Each turn, with
dice showing x and y, one of the cards x, y, x+y is flipped, turning it
up if it was down and down if it was up.  This is a stochastic
shortest-path problem on 2^12 states, solved by value iteration followed by policy iteration: policy
evaluation solves the linear system (I - P) V = 1 with a sparse direct
solver, and policy improvement picks, for every state and dice outcome,
the flip leading to the cheapest next state.  The same code with 4 cards
and two coins reproduces Alice's example.
"""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu


def expected_turns(n_cards, outcomes):
    """Optimal expected turns; outcomes are (x, y) pairs, equally likely."""
    n_states = 1 << n_cards
    n_out = len(outcomes)
    cards = np.array(
        [[x, y, x + y] for x, y in outcomes], dtype=np.int64
    )  # (n_out, 3)
    valid_card = (cards >= 1) & (cards <= n_cards)
    bits = np.where(valid_card, 1 << np.maximum(cards - 1, 0), 0)
    states = np.arange(n_states, dtype=np.int64)
    # next_options[state, outcome, j]: state after flipping j-th option.
    next_options = states[:, None, None] ^ bits[None, :, :]
    valid = np.broadcast_to(valid_card[None, :, :], next_options.shape)
    next_options = np.where(valid, next_options, -1)
    # Value iteration first, to get a near-optimal policy cheaply.
    values = np.zeros(n_states)
    safe_next = np.maximum(next_options, 0)
    for _ in range(20000):
        option_values = np.where(valid, values[safe_next], np.inf)
        new_values = 1.0 + option_values.min(axis=2).mean(axis=1)
        new_values[0] = 0.0
        change = np.max(np.abs(new_values - values))
        values = new_values
        if change < 1e-10:
            break
    option_values = np.where(valid, values[safe_next], np.inf)
    best = option_values.argmin(axis=2)
    policy = np.take_along_axis(next_options, best[:, :, None], axis=2)[:, :, 0]
    rows_base = np.repeat(np.arange(n_states - 1), n_out)
    for _ in range(1000):
        cols = policy[1:].ravel() - 1
        keep = cols >= 0
        transition = sparse.csr_matrix(
            (
                np.full(int(keep.sum()), 1.0 / n_out),
                (rows_base[keep], cols[keep]),
            ),
            shape=(n_states - 1, n_states - 1),
        )
        system = sparse.eye(n_states - 1, format="csc") - transition.tocsc()
        values[0] = 0.0
        values[1:] = splu(system).solve(np.ones(n_states - 1))
        option_values = np.where(
            valid, values[np.maximum(next_options, 0)], np.inf
        )
        best = option_values.argmin(axis=2)
        new_policy = np.take_along_axis(
            next_options, best[:, :, None], axis=2
        )[:, :, 0]
        if np.array_equal(new_policy, policy):
            break
        policy = new_policy
    return values[n_states - 1]


def solve():
    outcomes = [(x, y) for x in range(1, 7) for y in range(1, 7)]
    return f"{expected_turns(12, outcomes):.6f}"


if __name__ == "__main__":
    print(solve())
