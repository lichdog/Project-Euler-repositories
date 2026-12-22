"""Problem 242: Count triplets n, k, f(n,k) all odd for n up to 10^12, where f counts k-subsets of {1..n} with odd sum.
Approach: Writing n=4t+1 and k=4s+1, the count f(n,k) is odd exactly when C(t,s) is odd, and no other n, k work. So the answer is the number of odd entries in the first rows of Pascal's triangle; row t has 2^(popcount t) of them, summed by splitting the row range at powers of two.
Answer: 997104142249036713
"""
def _odd_entries(rows):
    """Odd entries in Pascal rows 0 .. rows-1."""
    if rows == 0:
        return 0
    power = 1 << (rows.bit_length() - 1)
    if rows == power:
        return 3 ** (rows.bit_length() - 1)
    return _odd_entries(power) + 2 * _odd_entries(rows - power)

def solve(limit=10 ** 12):
    rows = (limit - 1) // 4 + 1
    return _odd_entries(rows)

if __name__ == "__main__":
    print(solve())
