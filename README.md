# Project Euler Solutions

Solutions to [Project Euler](https://projecteuler.net) problems 1–100, organized by language.

## Languages

- **Python** — complete, problems 1–100 in [`python/`](python/). Each `problem_NNN.py` is self-contained, prints the answer, and carries a short summary and approach in its docstring. Data files live in `python/data/`.
- Other languages can be added in parallel folders (e.g. `cpp/`, `rust/`) with the same problem numbering.

All 100 answers were verified by running each script and checking the output against the accepted answer.

| # | Title | Answer | Technique | Runtime (s) |
|---|-------|--------|-----------|-------------|
| [1](python/problem_001.py) | Multiples of 3 or 5 | 233168 | inclusion-exclusion with arithmetic series | 0.04 |
| [2](python/problem_002.py) | Even Fibonacci Numbers | 4613732 | iterative Fibonacci generation | 0.03 |
| [3](python/problem_003.py) | Largest Prime Factor | 6857 | trial division with shrinking remainder | 0.06 |
| [4](python/problem_004.py) | Largest Palindrome Product | 906609 | descending search with pruning | 0.03 |
| [5](python/problem_005.py) | Smallest Multiple | 232792560 | least common multiple fold | 0.06 |
| [6](python/problem_006.py) | Sum Square Difference | 25164150 | closed-form summation formulas | 0.03 |
| [7](python/problem_007.py) | 10001st Prime | 104743 | sieve of Eratosthenes with prime-number bound | 0.03 |
| [8](python/problem_008.py) | Largest Product in a Series | 23514624000 | sliding-window digit products | 0.07 |
| [9](python/problem_009.py) | Special Pythagorean Triplet | 31875000 | bounded search over two sides | 0.08 |
| [10](python/problem_010.py) | Summation of Primes | 142913828922 | sieve of Eratosthenes | 0.16 |
| [11](python/problem_011.py) | Largest Product in a Grid | 70600674 | four-direction grid scan | 0.07 |
| [12](python/problem_012.py) | Highly Divisible Triangular Number | 76576500 | divisor counts via prime factorisation of coprime halves | 0.12 |
| [13](python/problem_013.py) | Large Sum | 5537376230 | arbitrary-precision integer addition | 0.07 |
| [14](python/problem_014.py) | Longest Collatz Sequence | 837799 | memoised Collatz chain lengths | 1.11 |
| [15](python/problem_015.py) | Lattice Paths | 137846528820 | binomial coefficient | 0.06 |
| [16](python/problem_016.py) | Power Digit Sum | 1366 | exact power and digit sum | 0.03 |
| [17](python/problem_017.py) | Number Letter Counts | 21124 | constructing English number words | 0.03 |
| [18](python/problem_018.py) | Maximum Path Sum I | 1074 | bottom-up dynamic programming | 0.07 |
| [19](python/problem_019.py) | Counting Sundays | 171 | month-by-month weekday arithmetic | 0.03 |
| [20](python/problem_020.py) | Factorial Digit Sum | 648 | exact factorial and digit sum | 0.05 |
| [21](python/problem_021.py) | Amicable Numbers | 31626 | sieve of proper-divisor sums | 0.04 |
| [22](python/problem_022.py) | Names Scores | 871198282 | sorting and rank-weighted letter values | 0.08 |
| [23](python/problem_023.py) | Non-Abundant Sums | 4179871 | abundant-number sieve and pairwise-sum marking | 1.26 |
| [24](python/problem_024.py) | Lexicographic Permutations | 2783915460 | factorial number system | 0.03 |
| [25](python/problem_025.py) | 1000-Digit Fibonacci Number | 4782 | iterative Fibonacci generation | 0.03 |
| [26](python/problem_026.py) | Reciprocal Cycles | 983 | long-division remainder cycle detection | 0.04 |
| [27](python/problem_027.py) | Quadratic Primes | -59231 | prime b restriction and trial-division prime runs | 0.36 |
| [28](python/problem_028.py) | Number Spiral Diagonals | 669171001 | closed-form corner sum per layer | 0.03 |
| [29](python/problem_029.py) | Distinct Powers | 9183 | exact integer power set | 0.04 |
| [30](python/problem_030.py) | Digit Fifth Powers | 443839 | bounded search with precomputed digit powers | 0.22 |
| [31](python/problem_031.py) | Coin Sums | 73682 | coin-change dynamic programming | 0.03 |
| [32](python/problem_032.py) | Pandigital Products | 45228 | restricted factor-pair enumeration | 0.06 |
| [33](python/problem_033.py) | Digit Cancelling Fractions | 100 | enumeration with exact Fraction product | 0.04 |
| [34](python/problem_034.py) | Digit Factorials | 40730 | bounded search with precomputed digit factorials | 1.68 |
| [35](python/problem_035.py) | Circular Primes | 55 | sieve plus digit rotations | 0.17 |
| [36](python/problem_036.py) | Double-base Palindromes | 872187 | generated decimal palindromes, binary check | 0.03 |
| [37](python/problem_037.py) | Truncatable Primes | 748317 | sieve plus left/right truncation checks | 0.14 |
| [38](python/problem_038.py) | Pandigital Multiples | 932718654 | concatenated-product enumeration | 0.04 |
| [39](python/problem_039.py) | Integer Right Triangles | 840 | leg enumeration and perimeter tally | 0.05 |
| [40](python/problem_040.py) | Champernowne's Constant | 210 | constructed digit string, power-of-ten positions | 0.07 |
| [41](python/problem_041.py) | Pandigital Prime | 7652413 | descending 7-digit permutations with primality test | 0.03 |
| [42](python/problem_042.py) | Coded Triangle Numbers | 162 | word scoring against triangle-number set | 0.05 |
| [43](python/problem_043.py) | Sub-string Divisibility | 16695334890 | backtracking with divisibility pruning | 0.05 |
| [44](python/problem_044.py) | Pentagon Numbers | 5482660 | pentagonal pair scan with difference pruning | 0.58 |
| [45](python/problem_045.py) | Triangular, Pentagonal, and Hexagonal | 1533776805 | hexagonal scan with inverse pentagonal test | 0.04 |
| [46](python/problem_046.py) | Goldbach's Other Conjecture | 5777 | sieve plus prime-plus-twice-square test | 0.03 |
| [47](python/problem_047.py) | Distinct Primes Factors | 134043 | sieve counting distinct prime factors | 0.08 |
| [48](python/problem_048.py) | Self Powers | 9110846700 | modular exponentiation modulo 10^10 | 0.03 |
| [49](python/problem_049.py) | Prime Permutations | 296962999629 | primes grouped by sorted digits, arithmetic triples | 0.04 |
| [50](python/problem_050.py) | Consecutive Prime Sum | 997651 | sieve, prefix sums, longest prime run | 0.09 |
| [51](python/problem_051.py) | Prime Digit Replacements | 121313 | prime sieve with digit-mask replacement families | 0.50 |
| [52](python/problem_052.py) | Permuted Multiples | 142857 | upward scan comparing sorted digits of multiples | 0.23 |
| [53](python/problem_053.py) | Combinatoric Selections | 4075 | exact binomial coefficients via math.comb | 0.03 |
| [54](python/problem_054.py) | Poker Hands | 376 | hand scoring by category and tie-break ranks | 0.07 |
| [55](python/problem_055.py) | Lychrel Numbers | 249 | reverse-and-add simulation with big integers | 0.05 |
| [56](python/problem_056.py) | Powerful Digit Sum | 972 | exact powers and digit sums | 0.13 |
| [57](python/problem_057.py) | Square Root Convergents | 153 | exact convergent recurrence for sqrt(2) | 0.06 |
| [58](python/problem_058.py) | Spiral Primes | 26241 | spiral corners with deterministic Miller-Rabin | 0.20 |
| [59](python/problem_059.py) | XOR Decryption | 129448 | per-position key recovery by English letter weighting | 0.08 |
| [60](python/problem_060.py) | Prime Pair Sets | 26033 | compatibility graph minimum-sum 5-clique branch and bound | 2.64 |
| [61](python/problem_061.py) | Cyclical Figurate Numbers | 28684 | prefix-indexed depth-first cycle search over polygonal types | 0.03 |
| [62](python/problem_062.py) | Cubic Permutations | 127035954683 | grouping cubes by sorted-digit signature per digit length | 0.07 |
| [63](python/problem_063.py) | Powerful Digit Counts | 49 | digit-length check of nth powers | 0.06 |
| [64](python/problem_064.py) | Odd Period Square Roots | 1322 | continued-fraction period recurrence | 0.13 |
| [65](python/problem_065.py) | Convergents of e | 272 | partial quotients of e and convergent recurrence | 0.07 |
| [66](python/problem_066.py) | Diophantine Equation | 661 | Pell equation via continued-fraction convergents | 0.03 |
| [67](python/problem_067.py) | Maximum Path Sum II | 7273 | bottom-up dynamic programming on the triangle | 0.10 |
| [68](python/problem_068.py) | Magic 5-gon Ring | 6531031914842725 | permutation search with 10 fixed on the outside | 1.99 |
| [69](python/problem_069.py) | Totient Maximum | 510510 | largest primorial within the limit | 0.04 |
| [70](python/problem_070.py) | Totient Permutation | 8319823 | semiprime search with ratio bound proving exhaustiveness | 0.34 |
| [71](python/problem_071.py) | Ordered Fractions | 428570 | best numerator per denominator, cross-multiplication comparison | 0.23 |
| [72](python/problem_072.py) | Counting Fractions | 303963552391 | summatory totient via linear sieve | 0.63 |
| [73](python/problem_073.py) | Counting Fractions in a Range | 7295372 | Mobius inversion over a closed-form floor-sum pair count | 0.07 |
| [74](python/problem_074.py) | Digit Factorial Chains | 402 | memoised chain lengths with explicit cycle resolution | 1.81 |
| [75](python/problem_075.py) | Singular Integer Right Triangles | 161667 | Euclid primitive triples and perimeter multiple tally | 0.28 |
| [76](python/problem_076.py) | Counting Summations | 190569291 | coin-change DP over parts 1..99 | 0.06 |
| [77](python/problem_077.py) | Prime Summations | 71 | sieve plus coin-change DP over prime parts | 0.03 |
| [78](python/problem_078.py) | Coin Partitions | 55374 | pentagonal-number partition recurrence modulo 10^6 | 2.04 |
| [79](python/problem_079.py) | Passcode Derivation | 73162890 | precedence graph topological sort | 0.08 |
| [80](python/problem_080.py) | Square Root Digital Expansion | 40886 | exact scaled integer square roots | 0.07 |
| [81](python/problem_081.py) | Path Sum: Two Ways | 427337 | dynamic programming right/down | 0.06 |
| [82](python/problem_082.py) | Path Sum: Three Ways | 260324 | Dijkstra from first column | 0.08 |
| [83](python/problem_083.py) | Path Sum: Four Ways | 425185 | Dijkstra over grid cells | 0.09 |
| [84](python/problem_084.py) | Monopoly Odds | 101524 | Markov chain over square and doubles count | 0.51 |
| [85](python/problem_085.py) | Counting Rectangles | 2772 | triangular-number factorisation scan | 0.06 |
| [86](python/problem_086.py) | Cuboid Route | 1818 | Pythagorean hypotenuse counting by longest side | 1.23 |
| [87](python/problem_087.py) | Prime Power Triples | 1097343 | sieve plus bounded power-sum set | 0.61 |
| [88](python/problem_088.py) | Product-Sum Numbers | 7587457 | DFS over nondecreasing factor sets | 0.21 |
| [89](python/problem_089.py) | Roman Numerals | 743 | parse and regenerate canonical minimal form | 0.07 |
| [90](python/problem_090.py) | Cube Digit Pairs | 1217 | cube face-set enumeration with 6/9 equivalence | 0.04 |
| [91](python/problem_091.py) | Right Triangles with Integer Coordinates | 14234 | point-pair enumeration with dot-product tests | 1.20 |
| [92](python/problem_092.py) | Square Digit Chains | 8581146 | digit DP by squared-digit sum | 0.06 |
| [93](python/problem_093.py) | Arithmetic Expressions | 1258 | recursive subset combination with exact fractions | 0.82 |
| [94](python/problem_094.py) | Almost Equilateral Triangles | 518408346 | Pell equation solution generation | 0.06 |
| [95](python/problem_095.py) | Amicable Chains | 14316 | proper-divisor sieve plus chain/cycle following | 1.62 |
| [96](python/problem_096.py) | Su Doku | 24702 | bitmask backtracking, most-constrained cell | 0.16 |
| [97](python/problem_097.py) | Large Non-Mersenne Prime | 8739992577 | modular exponentiation modulo 10^10 | 0.03 |
| [98](python/problem_098.py) | Anagramic Squares | 18769 | anagram groups matched to square digit patterns | 0.11 |
| [99](python/problem_099.py) | Largest Exponential | 709 | exponent times log(base) comparison | 0.04 |
| [100](python/problem_100.py) | Arranged Probability | 756872327473 | Pell equation solution iteration | 0.03 |
