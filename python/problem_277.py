"""Problem 277: Find the smallest starting value above 10^15 whose modified Collatz steps begin with a given word.
Approach: Lift a residue class modulo successive powers of three, tracking the current term and the product of step multipliers so each next letter determines the next ternary digit.
Answer: 1125977393124310
"""

def _letters(a, count):
    out = []
    for _ in range(count):
        if a == 1:
            break
        if a % 3 == 0:
            out.append("D"); a //= 3
        elif a % 3 == 1:
            out.append("U"); a = (4 * a + 2) // 3
        else:
            out.append("d"); a = (2 * a - 1) // 3
    return "".join(out)

def solve():
    word = "UDDDUdddDDUDDddDdDddDDUDDdUUDd"
    bound = 10 ** 15
    residue = 0      # starting value modulo 3^k
    modulus = 1
    current = 0      # term after k steps, starting from residue
    multiplier = 1   # raising residue by t*3^k raises current by t*multiplier
    for ch in word:
        want = {"D": 0, "U": 1, "d": 2}[ch]
        for t in range(3):
            if (current + t * multiplier) % 3 == want:
                break
        residue += t * modulus
        term = current + t * multiplier
        if want == 0:
            current, factor = term // 3, 1
        elif want == 1:
            current, factor = (4 * term + 2) // 3, 4
        else:
            current, factor = (2 * term - 1) // 3, 2
        multiplier *= factor
        modulus *= 3
    ans = residue
    if ans <= bound:
        ans += ((bound - ans) // modulus + 1) * modulus
    while _letters(ans, len(word)) != word:
        ans += modulus
    return ans

if __name__ == "__main__":
    print(solve())
