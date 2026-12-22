"""Count letters used writing out 1 to 1000 in English words, ignoring spaces and hyphens.

Approach: Build each word from ones, teens and tens tables, adding 'hundred' and British 'and' where needed.
Answer: 21124
"""
ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
        "ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
        "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]

def words(n):
    if n == 1000:
        return "onethousand"
    parts = []
    hundreds, rest = divmod(n, 100)
    if hundreds:
        parts.append(ONES[hundreds] + "hundred")
        if rest:
            parts.append("and")
    if rest >= 20:
        parts.append(TENS[rest // 10] + ONES[rest % 10])
    elif rest:
        parts.append(ONES[rest])
    return "".join(parts)

def solve():
    return sum(len(words(n)) for n in range(1, 1001))


if __name__ == "__main__":
    print(solve())
