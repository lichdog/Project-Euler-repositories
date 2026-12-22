"""Problem 133: Sum primes below 100000 that never divide a repunit whose length is a power of ten.
Approach: Such a prime divides one exactly when the order of 10 modulo p has no prime factors other than 2 and 5; compute orders from factorisations of p-1.
Answer: 453647705
"""
def solve():
    limit = 100000
    smallest = [0] * limit
    primes = []
    for n in range(2, limit):
        if smallest[n] == 0:
            smallest[n] = n
            primes.append(n)
        for p in primes:
            if p > smallest[n] or n * p >= limit:
                break
            smallest[n * p] = p
    total = 2 + 5 + 3  # 2 and 5 never divide a repunit; 3 would need length divisible by 3
    for p in primes:
        if p <= 5:
            continue
        order = p - 1
        rest = order
        while rest > 1:
            q = smallest[rest]
            while rest % q == 0:
                rest //= q
            while order % q == 0 and pow(10, order // q, p) == 1:
                order //= q
        while order % 2 == 0:
            order //= 2
        while order % 5 == 0:
            order //= 5
        if order != 1:
            total += p
    return total
if __name__ == "__main__":
    print(solve())
