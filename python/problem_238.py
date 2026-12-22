"""Problem 238: Sum, over k up to 2*10^15, the earliest starting position of a substring with digit sum k in a generated infinite digit string.
Approach: The generator s -> s^2 mod 20300713 is purely periodic, so the digit string repeats with a fixed digit sum S per period. A substring starting at a given position can achieve exactly those residues mod S obtained by shifting the set of period prefix-sum residues; sweep starting positions with bitsets, assigning each newly covered residue its earliest start, then weight residues by how many k up to the limit they represent.
Answer: 9922545104535661
"""
import numpy as np

def solve(limit=2_000_000_000_000_000):
    start = 14025256
    modulus = 20300713
    table = bytes.maketrans(b"0123456789", bytes(range(10)))
    digits = bytearray()
    s = start
    while True:
        digits += str(s).encode().translate(table)
        s = s * s % modulus
        if s == start:
            break
    prefix = np.cumsum(np.frombuffer(digits, dtype=np.uint8), dtype=np.int64)
    period_sum = int(prefix[-1])
    residues = np.zeros(period_sum, dtype=bool)
    residues[prefix % period_sum] = True
    residue_bits = int.from_bytes(
        np.packbits(residues, bitorder="little").tobytes(), "little")
    doubled = residue_bits | (residue_bits << period_sum)
    mask = (1 << period_sum) - 1
    uncovered = mask
    quotient, remainder = divmod(limit, period_sum)
    remainder_mask = (1 << (remainder + 1)) - 2 if remainder else 0
    total = 0
    position = 1
    while uncovered:
        offset = 0 if position == 1 else int(prefix[position - 2]) % period_sum
        covered = (doubled >> offset) & mask
        newly = uncovered & covered
        if newly:
            total += position * (
                quotient * newly.bit_count()
                + (newly & remainder_mask).bit_count())
            uncovered &= ~covered
        position += 1
    return total

if __name__ == "__main__":
    print(solve())
