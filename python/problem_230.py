"""Problem 230: Sum selected digits from an infinite Fibonacci-like concatenation of two given 100-digit strings.
Approach: Build the word lengths, then locate each requested position by descending the recurrence F_n = F_{n-2} + F_{n-1} until reaching one of the two seed strings.
Answer: 850481152593119296
"""
A = "1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679"
B = "8214808651328230664709384460955058223172535940812848111745028410270193852110555964462294895493038196"

def digit(position):
    # lengths[i] is the length of F_{i+1}; F_1 = A, F_2 = B.
    lengths = [len(A), len(B)]
    while lengths[-1] < position:
        lengths.append(lengths[-2] + lengths[-1])
    index = len(lengths) - 1
    while index >= 2:
        if position <= lengths[index - 2]:
            index -= 2
        else:
            position -= lengths[index - 2]
            index -= 1
    return int((A if index == 0 else B)[position - 1])

def solve():
    return sum(10 ** n * digit((127 + 19 * n) * 7 ** n) for n in range(18))

if __name__ == "__main__":
    print(solve())
