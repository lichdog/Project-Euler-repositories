"""
A bold proposition: concatenate the initial letters of the bolded words.
https://projecteuler.net/problem=836

Approach: the statement asks for the concatenation of the first letters of
each bolded word, in order.  The bolded words are: affine, plane,
radically, integral, local, field, open, oriented, line, section,
jacobian, orthogonal, kernel, embedding.

Answer: aprilfoolsjoke
"""

BOLD_WORDS = [
    "affine", "plane", "radically", "integral", "local", "field",
    "open", "oriented", "line", "section", "jacobian",
    "orthogonal", "kernel", "embedding",
]


def solve() -> str:
    ans = "".join(word[0] for word in BOLD_WORDS)
    print(ans)
    return ans


if __name__ == "__main__":
    solve()
