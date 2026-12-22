"""Problem 213: Find the expected number of unoccupied squares after 50 rings in a 30x30 flea circus, to six decimal places.
Approach: Track all 900 fleas' position distributions simultaneously as a numpy array, stepping each by its neighbours weighted by source degree; a square is empty with probability the product over fleas of one minus the chance that flea is there, and expectations add over squares.
Answer: 330.721154
"""
import numpy as np

def solve():
    prob = np.zeros((900, 30, 30))
    idx = np.arange(900)
    prob[idx, idx // 30, idx % 30] = 1.0
    degree = np.full((30, 30), 4.0)
    degree[0, :] -= 1
    degree[-1, :] -= 1
    degree[:, 0] -= 1
    degree[:, -1] -= 1
    for _ in range(50):
        q = prob / degree
        new = np.zeros_like(prob)
        new[:, 1:, :] += q[:, :-1, :]
        new[:, :-1, :] += q[:, 1:, :]
        new[:, :, 1:] += q[:, :, :-1]
        new[:, :, :-1] += q[:, :, 1:]
        prob = new
    return f"{np.prod(1 - prob, axis=0).sum():.6f}"
if __name__ == "__main__":
    print(solve())
