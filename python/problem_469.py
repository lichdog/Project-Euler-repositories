"""Problem 469: Expected fraction of empty chairs for a table with 10^18 seats under the random greedy seating process, to fourteen decimal places.
https://projecteuler.net/problem=469
Approach: Give each seat an independent uniform arrival time; a seat is taken exactly when it arrives before both neighbours' effective blocking times.  The cavity equation for a neighbour subtree gives blocking probability e^(-t) at arrival time t, so the occupied density is the integral of e^(-2t) over [0,1], namely (1-e^(-2))/2, and the empty fraction is (1+e^(-2))/2.  Finite-size corrections are O(1/N), far below the requested precision at N=10^18.
Answer: {ans}
"""
from decimal import Decimal, getcontext

def solve():
    getcontext().prec = 50
    value = (1 + Decimal(-2).exp()) / 2
    return f"{value:.14f}"

if __name__ == "__main__":
    print(solve())
