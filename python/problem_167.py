"""Problem 167: Sum the 10^11-th terms of the Ulam sequences U(2, 2n+1) for n from 2 to 10.
Approach: After the second even term, odd membership follows an XOR recurrence; detect its period from the return of the initial state and skip whole periods.
Answer: 3916160068885
"""
def solve():
    def kth_term(b, k):
        lag = b + 1
        terms = [2, b]
        in_sequence = {2, b}
        for x in range(b + 1, 2 * lag + 1):
            representations = 0
            for u in terms:
                if 2 * u >= x:
                    break
                if x - u in in_sequence:
                    representations += 1
                    if representations > 1:
                        break
            if representations == 1:
                terms.append(x)
                in_sequence.add(x)
        state = sum((1 << m) for m in range(lag) if 2 * m + 1 in in_sequence)
        initial_state = state
        bits = bytearray()
        ones = 0
        while True:
            bit = ((state >> (lag - 1)) & 1) ^ (state & 1)
            bits.append(bit)
            ones += bit
            state = (state >> 1) | (bit << (lag - 1))
            if state == initial_state:
                break
        skip, offset = divmod(k - len(terms) - 1, ones)
        seen = -1
        for index, bit in enumerate(bits):
            if bit:
                seen += 1
                if seen == offset:
                    break
        m = lag + skip * len(bits) + index
        return 2 * m + 1
    return sum(kth_term(2 * n + 1, 10 ** 11) for n in range(2, 11))
if __name__ == "__main__":
    print(solve())
