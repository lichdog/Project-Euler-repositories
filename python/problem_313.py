"""Problem 313: Count grids whose sliding-game optimum is the square of a prime below 10^6. https://projecteuler.net/problem=313
Approach: With a = m-1 down moves and b = n-1 right moves for the red counter, the optimum is 6(a+b)-5-2T where T is the maximum number of turns in the move sequence: a turn costs 3 moves and continuing straight costs 5, after an initial a+b moves.  Counting pairs (a,b) giving each prime square is then a short interval count per prime.
Answer: 2057774861813004
"""
def _primes(limit):
    sieve = bytearray(b"\x01") * limit
    sieve[:2] = b"\x00\x00"
    for p in range(2, int(limit ** 0.5) + 1):
        if sieve[p]:
            sieve[p * p::p] = b"\x00" * len(sieve[p * p::p])
    return [i for i in range(2, limit) if sieve[i]]

def solve():
    total = 0
    for p in _primes(10 ** 6):
        if p == 2:
            continue  # the optimum is always odd
        square = p * p
        # Balanced case |a-b| <= 1: optimum 4(a+b)-3.
        d = (square + 3) // 4
        total += 1 if d % 2 == 0 else 2
        # Unbalanced case, a = t < u = b or vice versa:
        # 6u + 2t - 5 = square, i.e. 3u + t = (square+5)/2, u >= t+2, t >= 1.
        k = (square + 5) // 2
        u_min = (k + 5) // 4  # ceil((k+2)/4)
        u_max = (k - 1) // 3
        if u_max >= u_min:
            total += 2 * (u_max - u_min + 1)
    return total

if __name__ == "__main__":
    print(solve())
