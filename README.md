# Project Euler Solutions

Solutions to [Project Euler](https://projecteuler.net) problems 1–1024, organized by language.

## Languages

- **Python** — problems 1–1024 in [`python/`](python/). Each `problem_NNN.py` is self-contained, prints the answer, and carries a short summary and approach in its docstring. Data files live in `python/data/`.
- Other languages can be added in parallel folders (e.g. `cpp/`, `rust/`) with the same problem numbering.

Answers were verified by running each script and checking against statement examples and/or independent cross-checks, except problems marked (unverified), (conflict) or UNSOLVED in the table. Site submission is in progress separately.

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
| [101](python/problem_101.py) | Optimum Polynomial | 37076114526 | for each k from 1 to 10, interpolate the first k values exactly with Lagrange… | 0.04 |
| [102](python/problem_102.py) | Triangle Containment | 228 | the origin is inside exactly when the three edge cross products against the origin all… | 0.07 |
| [103](python/problem_103.py) | Special Subset Sums: Optimum | 20313839404245 | depth-first search over increasing sets with sum at most 255, pruning on colliding… | 0.79 |
| [104](python/problem_104.py) | Pandigital Fibonacci Ends | 329468 | iterate the tail modulo 10^9, filter candidates by the logarithmic leading digits, and… | 0.31 |
| [105](python/problem_105.py) | Special Subset Sums: Testing | 73702 | a set is special when all subset sums are distinct and the smallest m+1 elements… | 0.06 |
| [106](python/problem_106.py) | Special Subset Sums: Meta-testing | 21384 | assign each element to the first subset, the second, or neither | 0.11 |
| [107](python/problem_107.py) | Minimal Network | 259679 | kruskal's algorithm gives the minimum spanning tree | 0.06 |
| [108](python/problem_108.py) | Diophantine Reciprocals I | 180180 | the solution count is (d(n^2)+1)/2, so minimise n over nonincreasing prime-exponent… | 0.03 |
| [109](python/problem_109.py) | Darts | 38182 | enumerate one to three darts with the last a double, treating the order of the earlier… | 0.04 |
| [110](python/problem_110.py) | Diophantine Reciprocals II | 9350130049860600 | the solution count is (d(n^2)+1)/2, so minimise n over nonincreasing prime-exponent… | 0.13 |
| [111](python/problem_111.py) | Primes with Runs | 612407567715 | try repetition counts from ten downwards, generate the placements of the other digits,… | 0.05 |
| [112](python/problem_112.py) | Bouncy Numbers | 1587000 | scan upwards, classifying each number by whether its digits ever rise and ever fall,… | 0.66 |
| [113](python/problem_113.py) | Non-bouncy Numbers | 51161058134250 | digit DP over one hundred positions tracking the last digit and whether the number can… | 0.04 |
| [114](python/problem_114.py) | Counting Block Combinations I | 16475640049 | dynamic programming on row length: start with a grey square, or with a red block… | 0.03 |
| [115](python/problem_115.py) | Counting Block Combinations II | 168 | extend the same length DP used for separated blocks until the count first exceeds one… | 0.03 |
| [116](python/problem_116.py) | Red, Green or Blue Tiles | 20492570929 | for each tile length, DP over the row with grey squares and that tile, then subtract… | 0.03 |
| [117](python/problem_117.py) | Red, Green, and Blue Tiles | 100808458960497 | dP over the row length, appending a grey square or a tile of length two, three, or four | 0.03 |
| [118](python/problem_118.py) | Pandigital Prime Sets | 44680 | count primes for every digit mask by permuting its digits, then DP over masks, always… | 0.59 |
| [119](python/problem_119.py) | Digit Power Sum | 248155780267521 | generate powers a^n below 10^18 for every possible digit sum a and keep those whose… | 0.03 |
| [120](python/problem_120.py) | Square Remainders | 333082500 | the remainder is 2an for odd n (and 2 for even n), so the maximum is a(a-1) for odd a… | 0.03 |
| [121](python/problem_121.py) | Disc Game Prize Fund | 2269 | dP for the polynomial whose coefficients weight each number of blue discs | 0.03 |
| [122](python/problem_122.py) | Efficient Exponentiation | 1582 | for each k, iterative-deepening search over addition chains between the doubling lower… | 0.34 |
| [123](python/problem_123.py) | Prime Square Remainders | 21035 | sieve primes in doubling ranges and evaluate the remainder directly with modular… | 0.30 |
| [124](python/problem_124.py) | Ordered Radicals | 21417 | sieve the radicals by multiplying each prime into its multiples, then sort | 0.12 |
| [125](python/problem_125.py) | Palindromic Sums | 2906969179 | for each starting square, accumulate further squares until the limit, collecting… | 0.12 |
| [126](python/problem_126.py) | Cuboid Layers | 18522 | for sides x<=y<=z the layer sizes are quadratic in the layer number | 0.71 |
| [127](python/problem_127.py) | abc-hits | 18407904 | sieve radicals, then for each c only try a in increasing radical order while rad(a)… | 1.28 |
| [128](python/problem_128.py) | Hexagonal Tile Differences | 14516824220 | only the first and last tile of each ring can qualify | 0.05 |
| [129](python/problem_129.py) | Repunit Divisibility | 1000023 | writing n=3^a*m with 3 not dividing m, the length is lcm(3^a, order of 10 modulo m),… | 0.03 |
| [130](python/problem_130.py) | Composites with Prime Repunit Property | 149253 | sieve smallest prime factors, compute each repunit length as lcm(3^a, order of 10… | 0.08 |
| [131](python/problem_131.py) | Prime Cube Partnership | 173 | the cube condition forces p to be a difference of consecutive cubes, 3k^2+3k+1 | 0.04 |
| [132](python/problem_132.py) | Large Repunit Factors | 843296 | a prime other than 3 divides that repunit exactly when 10^(10^9) = 1 modulo p, and 3… | 0.06 |
| [133](python/problem_133.py) | Repunit Nonfactors | 453647705 | such a prime divides one exactly when the order of 10 modulo p has no prime factors… | 0.10 |
| [134](python/problem_134.py) | Prime Pair Connection | 18613426663617118 | for each pair solve the congruence for the multiplier using a modular inverse modulo… | 0.19 |
| [135](python/problem_135.py) | Same Differences | 4989 | with middle term u and v=4d-u the value factors as n=uv with v<3u and u+v divisible by 4 | 0.49 |
| [136](python/problem_136.py) | Singleton Difference | 2544559 | factorising as in the previous problem, a divisor count shows the unique cases are… | 0.26 |
| [137](python/problem_137.py) | Fibonacci Golden Nuggets | 1120149658760 | rationality forces the input to be a ratio of consecutive Fibonacci numbers, and the… | 0.03 |
| [138](python/problem_138.py) | Special Isosceles Triangles | 1118049290473932 | completing the square gives X^2-5Y^2=-4 with Y twice the equal side | 0.03 |
| [139](python/problem_139.py) | Pythagorean Tiles | 10057761 | primitive examples have legs differing by 1 and come from the Pell equation u^2-2r^2=-1 | 0.03 |
| [140](python/problem_140.py) | Modified Fibonacci Golden Nuggets | 5673835352990 | the discriminant condition becomes u^2-5m^2=44 with u=5n+7 | 0.03 |
| [141](python/problem_141.py) | Square Progressive Numbers | 878454337159 | writing the geometric ratio as p/q in lowest terms forces n=p^3*q*s^2+q^2*s | 1.85 |
| [142](python/problem_142.py) | Perfect Square Collection | 1006193 | pairs a>b of equal parity give x=(a^2+b^2)/2 and a candidate for y or z | 1.07 |
| [143](python/problem_143.py) | Torricelli Triangles | 30758397 | pair distances p,q are compatible when p^2+pq+q^2 is a square, generated by (m^2-n^2,… | 0.57 |
| [144](python/problem_144.py) | Laser Beam Reflections | 354 | reflect the direction vector in the ellipse normal at each hit and solve the quadratic… | 0.03 |
| [145](python/problem_145.py) | Reversible Numbers | 608720 | for each length, enumerate the digit-pair sums and simulate the addition carries from… | 0.19 |
| [146](python/problem_146.py) | Investigating a Prime Pattern | 676333270 | n must be a multiple of 10 | 0.42 |
| [147](python/problem_147.py) | Rectangles in Cross-hatched Grids | 846910284 | upright rectangles choose two grid lines each way | 0.04 |
| [148](python/problem_148.py) | Exploring Pascal's Triangle | 2129970655314432 | by Lucas's theorem a row count is the product of base-7 digits plus one | 0.03 |
| [149](python/problem_149.py) | Maximum-sum Subsequence | 52852124 | generate the lagged-Fibonacci entries, then use prefix sums minus their running… | 3.25 |
| [150](python/problem_150.py) | Sub-triangle Sums | -271248680 | generate entries with the linear congruential generator, pad rows with a huge value,… | 1.84 |
| [151](python/problem_151.py) | A Preference for A5 | 0.464399 | exact dynamic programming over the counts of A2-A5 sheets, weighting each possible… | 0.05 |
| [152](python/problem_152.py) | Sums of Square Reciprocals | 301 | eliminate denominators using p-adic constraints on the highest prime-power level, then… | 0.27 |
| [153](python/problem_153.py) | Investigating Gaussian Integers | 17971254122360635 | group divisors by primitive direction | 1.40 |
| [154](python/problem_154.py) | Exploring Pascal's Pyramid | 479742450 | convert divisibility to base-2 and base-5 digit-sum thresholds | 11.39 |
| [155](python/problem_155.py) | Counting Capacitor Circuits | 3857447 | store only capacitances at most 1 (reciprocals supply the rest), encoded as small… | 8.17 |
| [156](python/problem_156.py) | Counting Digits | 21295121502550 | evaluate digit counts by place value and recursively split decimal blocks whose… | 0.50 |
| [157](python/problem_157.py) | Base-10 Diophantine Reciprocal | 53490 | write a and b with their gcd removed | 0.03 |
| [158](python/problem_158.py) | Lexicographical Neighbours | 409511334375 | choose the letters, then use the Eulerian count 2^n - n - 1 for permutations of n… | 0.03 |
| [159](python/problem_159.py) | Digital Root Sums of Factorisations | 14489159 | sieve-like dynamic programming in increasing order, splitting off a factor no larger… | 0.90 |
| [160](python/problem_160.py) | Factorial Trailing Digits | 16576 | remove factors 2 and 5 recursively using periodicity modulo 100000, then multiply back… | 0.05 |
| [161](python/problem_161.py) | Triominoes | 20574308184277971 | profile dynamic programming cell by cell, with a bitmask of upcoming occupied cells… | 0.64 |
| [162](python/problem_162.py) | Hexadecimal Numbers | 3D58725572C62302 | digit dynamic programming over length and a three-bit mask recording which required… | 0.03 |
| [163](python/problem_163.py) | Cross-hatched Triangles | 343047 | enumerate triples of drawn lines from the six direction families, keeping those whose… | 1.81 |
| [164](python/problem_164.py) | Three Consecutive Digital Sum Limit | 378158756814587 | digit dynamic programming with the previous two digits as state | 0.04 |
| [165](python/problem_165.py) | Intersections | 2868868 | test segment pairs in order of increasing minimum x with exact integer orientation… | 8.11 |
| [166](python/problem_166.py) | Criss Cross | 7130034 | meet in the middle on the top two rows, aggregating by row sum, column sums and… | 4.11 |
| [167](python/problem_167.py) | Investigating Ulam Sequences | 3916160068885 | after the second even term, odd membership follows an XOR recurrence | 1.35 |
| [168](python/problem_168.py) | Number Rotations | 59206 | for each digit length, rotation ratio and last digit, solve the resulting linear… | 0.04 |
| [169](python/problem_169.py) | Sums of Powers of Two | 178653872807 | memoised recurrence splitting on whether the lowest power is used, halving the number… | 0.03 |
| [170](python/problem_170.py) | Pandigital Concatenating Products | 9857164023 | length counting restricts the multiplier to one or two digits | 12.62 |
| [171](python/problem_171.py) | Square Sum of the Digital Squares | 142989277 | digit dynamic programming over 20 positions tracking count and sum modulo 10^9 for… | 0.08 |
| [172](python/problem_172.py) | Few Repeated Digits | 227485267000992000 | count digit strings by choosing how many positions each digit occupies, then subtract… | 0.03 |
| [173](python/problem_173.py) | Hollow Square Laminae I | 1572729 | parametrise by thickness and hole side | 0.03 |
| [174](python/problem_174.py) | Hollow Square Laminae II | 209566 | lamina tile counts are four times a product of two unequal factors | 0.14 |
| [175](python/problem_175.py) | Fractions and Sum of Powers of Two | 1,13717420,8 | consecutive values of f follow the Calkin-Wilf recurrence, so the Euclidean algorithm… | 0.03 |
| [176](python/problem_176.py) | Common Cathetus Right-angled Triangles | 96818198400000 | for even leg 2m the triangle count is (d(m^2)-1)/2, so d(m^2) must be 95095 | 0.03 |
| [177](python/problem_177.py) | Integer Angled Quadrilaterals | 129325 | fix the angle between the diagonals and three corner angles | 2.73 |
| [178](python/problem_178.py) | Step Numbers | 126461847755 | dynamic programming over length, last digit and the set of digits used so far, summing… | 0.05 |
| [179](python/problem_179.py) | Consecutive Positive Divisors | 986262 | with numpy, count for every n its divisors up to sqrt(n) by adding 1 to multiples of i… | 0.37 |
| [180](python/problem_180.py) | Golden Triplets | 285196020571078987 | the defining expression factors with (x^n+y^n-z^n) as a factor, and Fermat's Last… | 0.16 |
| [181](python/problem_181.py) | Grouping Two Different Coloured Objects | 83735848679360680 | unbounded knapsack over group types (i black, j white): for each type, extend existing… | 0.17 |
| [182](python/problem_182.py) | RSA Encryption | 399788195976 | the unconcealed count for exponent e is (1+gcd(e-1,p-1))(1+gcd(e-1,q-1)) | 0.95 |
| [183](python/problem_183.py) | Maximum Product of Parts | 48861552 | the optimal number of parts is the integer nearest N/e | 0.05 |
| [184](python/problem_184.py) | Triangles Containing the Origin | 1725323624056 | group points by primitive direction and sweep angles to count, for each point, the… | 0.11 |
| [185](python/problem_185.py) | Number Mind | 4640261571849533 | constraint propagation on digit domains stored as bitmasks: a guess whose forced hits… | 1.65 |
| [186](python/problem_186.py) | Connectedness of a Network | 2325629 | generate the lagged-Fibonacci caller sequence and maintain connectivity with… | 2.81 |
| [187](python/problem_187.py) | Semiprimes | 17427258 | sieve the primes up to 5*10^7 (odd entries only), then for each prime p up to 10^4… | 1.66 |
| [188](python/problem_188.py) | Hyperexponentiation | 95962097 | reduce the exponent modulo Euler's totient at each level, adding the totient back… | 0.03 |
| [189](python/problem_189.py) | Tri-colouring a Triangular Grid | 10834893628237824 | dynamic programming row by row keeping only the colours of the upward triangles,… | 0.91 |
| [190](python/problem_190.py) | Maximising a Weighted Product | 371048281 | lagrange multipliers give x_i proportional to i, namely x_i = 2i/(m+1) under the sum… | 0.03 |
| [191](python/problem_191.py) | Prize Strings | 1918080160 | dynamic programming over days, whether a late has been used, and the current run of… | 0.03 |
| [192](python/problem_192.py) | Best Approximations | 57060635927998347 | generate continued-fraction convergents of sqrt(n) until the denominator would exceed… | 0.90 |
| [193](python/problem_193.py) | Squarefree Numbers | 684465067343069 | use the Mobius summatory identity sum_i mu(i) * floor(2^50 / i^2) | 1.88 |
| [194](python/problem_194.py) | Coloured Configurations | 61190912 | units glued along a vertical edge pass on only an ordered pair of distinct colours, so… | 0.06 |
| [195](python/problem_195.py) | $60$-degree Triangle Inscribed Circles | 75085391 | primitive triangles are parametrised by coprime p<q with inradius sqrt(3)*p*q/2, or a… | 1.24 |
| [196](python/problem_196.py) | Prime Triplets | 322303240771079935 | a prime belongs to a triplet exactly when it has two prime neighbours among its eight,… | 1.86 |
| [197](python/problem_197.py) | A Recursively Defined Sequence | 1.710637717 | iterate the recurrence from u_0 = -1 until it settles into its two-cycle, then pick… | 0.03 |
| [198](python/problem_198.py) | Ambiguous Numbers | 52374425 | ambiguous numbers are exactly midpoints of Farey neighbours a/b < c/d, with reduced… | 0.39 |
| [199](python/problem_199.py) | Iterative Circle Packing | 0.00396087 | descartes' circle theorem gives the curvature of the circle inscribed in each… | 0.06 |
| [200](python/problem_200.py) | Prime-proof Squbes | 229161792008 | generate squbes p^2*q^3 below a bound that is doubled until 200 qualifying values are… | 0.21 |
| [201](python/problem_201.py) | Subsets with a Unique Sum | 115039000 | dynamic programming over subset size with two bitsets per size, recording sums seen… | 0.27 |
| [202](python/problem_202.py) | Laserbeam | 1209002624 | unfolding the reflections turns a path into a straight line in the triangular lattice | 0.04 |
| [203](python/problem_203.py) | Squarefree Binomial Coefficients | 34029210557338 | collect the distinct binomial coefficients with math | 0.11 |
| [204](python/problem_204.py) | Generalised Hamming Numbers | 2944730 | depth-first generation over the primes up to 100 in nondecreasing order, pruning… | 1.37 |
| [205](python/problem_205.py) | Dice Game | 0.5731441 | convolve the two dice-total distributions exactly with integer counts and divide the… | 0.04 |
| [206](python/problem_206.py) | Concealed Square | 1389019170 | the root is a multiple of 10 ending in 30 or 70 | 1.08 |
| [207](python/problem_207.py) | Integer Partition Equations | 44043947822 | writing x = 2^t, the equations are k = x(x - 1) for integers x >= 2, perfect exactly… | 0.03 |
| [208](python/problem_208.py) | Robot Walks | 331951449665644800 | dynamic programming over heading and position written in the basis 1, z, z^2, z^3 of… | 8.08 |
| [209](python/problem_209.py) | Circular Logic | 15964587728784 | the condition forbids ones at both ends of each edge of the functional graph on 64… | 0.03 |
| [210](python/problem_210.py) | Obtuse Angled Triangles | 1598174770174689458 | obtuseness at O, at C, and at B gives three disjoint regions: x + y < 0, x + y > r/2,… | 13.37 |
| [211](python/problem_211.py) | Divisor Square Sum | 1922364685 | sieve smallest prime factors, then compute sigma_2 for all n in doubling blocks from n… | 12.10 |
| [212](python/problem_212.py) | Combined Volume of Cuboids | 328968937309 | sweep x through the cuboid start and end planes, maintaining a 2D grid of overlap… | 11.53 |
| [213](python/problem_213.py) | Flea Circus | 330.721154 | track all 900 fleas' position distributions simultaneously as a numpy array, stepping… | 0.76 |
| [214](python/problem_214.py) | Totient Chains | 1677366278943 | sieve smallest prime factors and compute phi for all values in doubling blocks from n… | 6.60 |
| [215](python/problem_215.py) | Crack-free Walls | 806844323190414 | enumerate the row patterns as crack-position bitmasks | 0.48 |
| [216](python/problem_216.py) | The Primality of $2n^2 - 1$ | 5437849 | a prime divisor p of 2n^2 - 1 must be 1 or 7 modulo 8, and then n lies in one of two… | 12.43 |
| [217](python/problem_217.py) | Balanced Numbers | 6273134 | for each length, digit DP over the difference between the first-half and last-half… | 0.89 |
| [218](python/problem_218.py) | Perfect Right-angled Triangles | 0 | a primitive triple has legs m^2 - n^2 and 2mn with m^2 + n^2 a perfect square, so (m,… | 0.08 |
| [219](python/problem_219.py) | Skew-cost Coding | 64564225042 | grow the code by repeatedly expanding a cheapest leaf into children costing 1 and 4 more | 0.11 |
| [220](python/problem_220.py) | Heighway Dragon | 139776,963904 | precompute for each order the step count, net displacement and net turn of the a- and… | 0.10 |
| [221](python/problem_221.py) | Alexandrian Integers | 1884161251122450 | writing the signed triple as (a, -b, -c) with a, b, c positive gives (b - a)(c - a) =… | 4.37 |
| [222](python/problem_222.py) | Sphere Packing | 1590933 | adjacent balls minimise axial separation when their centres sit on opposite sides of… | 16.24 |
| [223](python/problem_223.py) | Almost Right-angled Triangles I | 61614848 | apart from a = 1, b = c, write d = c - b and e = c + b, so de = a^2 - 1, the perimeter… | 20.09 |
| [224](python/problem_224.py) | Almost Right-angled Triangles II | 4137330 | write d = c - b and e = c + b, so de = a^2 + 1, the perimeter is a + e, and b >= a… | 12.12 |
| [225](python/problem_225.py) | Tribonacci Non-divisors | 2009 | for each odd m, run the sequence modulo m until a term is 0 or the state (1, 1, 1)… | 2.17 |
| [226](python/problem_226.py) | A Scoop of Blancmange | 0.11316017 | subdivide dyadic intervals | 0.08 |
| [227](python/problem_227.py) | The Chase | 3780.618622 | only the circular separation of the dice matters | 0.10 |
| [228](python/problem_228.py) | Minkowski Sums | 86226 | sides of a Minkowski sum correspond to distinct outward normal directions of the summands | 0.08 |
| [229](python/problem_229.py) | Four Representations Using Squares | 11325263 | with zero allowed, the four representation conditions together say that in n = a*b^2… | 3.62 |
| [230](python/problem_230.py) | Fibonacci Words | 850481152593119296 | build the word lengths, then locate each requested position by descending the… | 0.08 |
| [231](python/problem_231.py) | Prime Factorisation of Binomial Coefficients | 7526965179680 | sieve the primes up to 20000000 and get each exponent in the binomial coefficient from… | 1.26 |
| [232](python/problem_232.py) | The Race | 0.83648556 | dynamic programming over both scores | 0.15 |
| [233](python/problem_233.py) | Lattice Points on a Circle | 271204031455541309 | substituting X=2x-N, Y=2y-N gives X^2+Y^2=2N^2, so the lattice point count is 4 times… | 1.11 |
| [234](python/problem_234.py) | Semidivisible Numbers | 1259187438574927161 | between consecutive prime squares p^2 and q^2, a number is semidivisible when exactly… | 0.30 |
| [235](python/problem_235.py) | An Arithmetic Geometric Sequence | 1.002322108633 | the sum is decreasing in r near the root, so bisect on [1, 1 | 0.27 |
| [236](python/problem_236.py) | Luxury Hampers | 123/59 | write m=p/q in lowest terms | 0.41 |
| [237](python/problem_237.py) | Tours on a $4 \times N$ Playing Board | 15836928 | plug dynamic programming across rows of width 4 | 0.09 |
| [238](python/problem_238.py) | Infinite String Tour | 9922545104535661 | the generator s -> s^2 mod 20300713 is purely periodic, so the digit string repeats… | 8.43 |
| [239](python/problem_239.py) | Twenty-two Foolish Primes | 0.001887854841 | exactly 22 displaced primes means exactly 3 primes are fixed | 0.17 |
| [240](python/problem_240.py) | Top Dice | 7448717393364181966 | process face values from high to low, tracking dice used, dice taken into the top ten,… | 0.15 |
| [241](python/problem_241.py) | Perfection Quotients | 482316491800641154 | write 2*sigma(n)=m*n with m odd | 1.68 |
| [242](python/problem_242.py) | Odd Triplets | 997104142249036713 | writing n=4t+1 and k=4s+1, the count f(n,k) is odd exactly when C(t,s) is odd, and no… | 0.03 |
| [243](python/problem_243.py) | Resilience | 892371480 | a minimal such d uses an initial segment of the primes, since replacing a prime factor… | 0.06 |
| [244](python/problem_244.py) | Sliders | 96356848 | encode a state as a 16-bit mask of red tiles plus the hole position | 0.24 |
| [245](python/problem_245.py) | Coresilience | 288084712410001 | writing the coresilience as 1/k forces n odd and squarefree, k even, and k below the… | 8.03 |
| [246](python/problem_246.py) | Tangents to an Ellipse | 810834388 | translate to the ellipse centre with semi-axes a and b | 0.13 |
| [247](python/problem_247.py) | Squares Under a Hyperbola | 782252 | a square at corner (x,y) has side solving (x+s)(y+s)=1 and spawns right and top… | 0.80 |
| [248](python/problem_248.py) | Euler's Totient Function Equals 13! | 23507044290 | every prime divisor p of n satisfies p-1 dividing 13!, giving a short candidate list | 2.11 |
| [249](python/problem_249.py) | Prime Subset Sums | 9275262564250418 | knapsack dynamic programming over subset sums with NumPy, reducing modulo 10^16 every… | 6.36 |
| [250](python/problem_250.py) | $250250$ | 1425480602091519 | dynamic programming over residues mod 250 with NumPy, reducing modulo 10^16 every ten… | 17.20 |
| [251](python/problem_251.py) | Cardano Triplets | 18946051 | cubing gives a=3m-1 and b^2*c=m^2*(8m-3) | 14.92 |
| [252](python/problem_252.py) | Convex Holes | 104924.0 | fix the lowest vertex of the hole and sort the other points by polar | 5.77 |
| [253](python/problem_253.py) | Tidying Up A | 11.492847 | dynamic programming over the multiset of empty gaps between placed | 47.65 |
| [254](python/problem_254.py) | Sums of Digit Factorials | 8184523820510 | search over m=f(n) | 4.62 |
| [255](python/problem_255.py) | Rounded Square Roots | 4.4474011180 | process whole intervals of n sharing the current guess, splitting | 8.35 |
| [256](python/problem_256.py) | Tatami-Free Rooms | 85765680 | a room a by b (a<=b) is tatami-free exactly when b lies in one of | 26.21 |
| [257](python/problem_257.py) | Angular Bisectors | 139012411 | with sides a<=b<=c the ratio is (a+b)(a+c)/(bc), so it is 2, 3 or 4 | 2.91 |
| [258](python/problem_258.py) | A Lagged Fibonacci Sequence | 12747994 | binary exponentiation of polynomials modulo x^2000-x-1 gives the | 0.61 |
| [259](python/problem_259.py) | Reachable Numbers | 20101196798 | interval dynamic programming over digit substrings, storing every | 17.10 |
| [260](python/problem_260.py) | Stone Game | 167542057 | process configurations by their largest pile | 1.80 |
| [261](python/problem_261.py) | Pivotal Square Sums | 238890850232021 | the defining equation reduces to k=m(s+1)+sqrt(m(m+1)s(s+1)) with | 1.95 |
| [262](python/problem_262.py) | Mountain Range | 2531.205 | the bottleneck elevation is the maximum height on the west boundary | 0.71 |
| [263](python/problem_263.py) | An Engineers' Dream Come True | 2039506520 | a segmented odd-only sieve finds blocks where n-9, n-3, n+3 and n+9 | 3.46 |
| [264](python/problem_264.py) | Triangle Centres | 2816417.1055 | distinguish one vertex a | 1.18 |
| [265](python/problem_265.py) | Binary Circles | 209110240768 | depth-first construction of the 32-bit circle starting with five | 0.22 |
| [266](python/problem_266.py) | Pseudo Square Root | 1096883702440585 | meet in the middle over the 42 primes: enumerate subset products of | 4.44 |
| [267](python/problem_267.py) | Billionaire | 0.000000000059 | with h heads the best fixed betting fraction gives capital | 0.04 |
| [268](python/problem_268.py) | At Least Four Distinct Prime Factors Less Than 100 | 785478606870985 | inclusion-exclusion over subsets of the 25 primes below 100, using | 0.48 |
| [269](python/problem_269.py) | Polynomials with at Least One Integer Root | 1311109198529286 | a root can only be 0 or -t for t=1 | 0.88 |
| [270](python/problem_270.py) | Cutting Squares | 39811424 | maximal cut sets are triangulations of the convex 4N-gon avoiding | 0.03 |
| [271](python/problem_271.py) | Modular Cubes, Part 1 | 4617456485273129588 | factor the modulus, find cube roots of 1 modulo each prime factor, | 0.03 |
| [272](python/problem_272.py) | Modular Cubes, Part 2 | 8495585919506151122 | the total number of cube roots is 3^s, where s counts distinct prime | 7.73 |
| [273](python/problem_273.py) | Sum of Squares | 2032447591196869022 | for each prime p=1 mod 4 below 150 write p as a Gaussian integer | 1.00 |
| [274](python/problem_274.py) | Divisibility Multipliers | 1601912348822 | the multiplier for p must satisfy 10*m=1 modulo p, so it is the | 0.72 |
| [275](python/problem_275.py) | Balanced Sculptures | 15030564 | after shifting down, count connected 18-cell polyominoes in the | 127.45 |
| [276](python/problem_276.py) | Primitive Triangles | 5777137137739632912 | alcuin's formula summed in closed form counts all triangles up to a perimeter | 0.35 |
| [277](python/problem_277.py) | A Modified Collatz Sequence | 1125977393124310 | lift a residue class modulo successive powers of three, tracking the current term and… | 0.03 |
| [278](python/problem_278.py) | Linear Combinations of Semiprimes | 1228215747273908452 | for primes p<q<r the Frobenius number of pq, pr, qr is 2pqr-pq-pr-qr | 0.06 |
| [279](python/problem_279.py) | Triangles with Integral Sides and an Integral Angle | 416577688 | by Niven's theorem such an angle is 60, 90 or 120 degrees | 3.57 |
| [280](python/problem_280.py) | Ant and Seeds | 430.088247 | a phase is fixed by which bottom seeds remain and which top squares are filled | 0.27 |
| [281](python/problem_281.py) | Pizza Toppings | 1485776387445623 | burnside's lemma over rotations gives a divisor sum involving Euler's totient and… | 0.06 |
| [282](python/problem_282.py) | The Ackermann Function | 1098988351 | a(4,4)+3 is a power tower of 2s of height seven, and A(5,5), A(6,6) are towers of… | 0.03 |
| [283](python/problem_283.py) | Integer Sided Triangles with Integral Area/perimeter Ratio | 28038042525570324 | with inradius r = 2k and tangent lengths x <= y <= z, the condition is xyz = r^2(x+y+z) | 35.62 |
| [284](python/problem_284.py) | Steady Squares | 5a411d7b | steady squares are idempotents modulo 14^n | 0.18 |
| [285](python/problem_285.py) | Pythagorean Odds | 157055.80999 | each round's score probability is the area of an annulus clipped to a square, divided by k | 0.21 |
| [286](python/problem_286.py) | Scoring Probabilities | 52.6494571953 | a knapsack-style dynamic program gives the score distribution for any q | 0.06 |
| [287](python/problem_287.py) | Quadtree Encoding (a Simple Compression Algorithm) | 313135496 | the bit count is 7I+2 where I is the number of mixed blocks | 4.12 |
| [288](python/problem_288.py) | An Enormous Factorial | 605857431263981935 | legendre's formula turns the exponent into a digit-weighted sum of repunits | 1.93 |
| [289](python/problem_289.py) | Eulerian Cycles | 6567944538 | at each lattice point the incident arcs must be paired non-crossingly | 0.66 |
| [290](python/problem_290.py) | Digital Signature | 20444710234716473 | digit dynamic programming from the least significant digit, tracking the… | 0.33 |
| [291](python/problem_291.py) | Panaitopol Primes | 4037525 | such a prime must be n^2+(n+1)^2, so the values 2n^2+2n+1 are sieved directly: a prime… | 5.78 |
| [292](python/problem_292.py) | Pythagorean Polygons | 3600060866 | edge directions split into an upper and a lower chain with equal vector sum | 0.51 |
| [293](python/problem_293.py) | Pseudo-Fortunate Numbers | 2209 | admissible numbers are generated by extending prime exponents in order | 0.20 |
| [294](python/problem_294.py) | Sum of Digits - Experience #23 | 789184709 | segment tables indexed by digit sum and residue are combined by convolution, packed… | 0.62 |
| [295](python/problem_295.py) | Lenticular Holes | 4884650818 | a hole's chord joins lattice points differing by odd coprime (a, b) | 2.58 |
| [296](python/problem_296.py) | Angular Bisector and Tangent | 1137208419 | the segment length is ac/(a+b) | 2.00 |
| [297](python/problem_297.py) | Zeckendorf Representation | 2252639041804718029 | precompute the summatory function at Fibonacci numbers by splitting at the largest… | 0.03 |
| [298](python/problem_298.py) | Selective Amnesia | 1.76882294 | dynamic programming over canonical states of the two ordered memories, relabelling… | 0.78 |
| [299](python/problem_299.py) | Three Similar Triangles | 549936643 | similarity forces one of two families, an incentre family built from Pythagorean… | 3.46 |
| [300](python/problem_300.py) | Protein Folding | 8.0540771484375 | enumerate self-avoiding walks up to symmetry, keep the maximal contact maps, and score… | 2.23 |
| [301](python/problem_301.py) | Nim | 2178309 | binary digit DP, no adjacent ones | 0.18 |
| [302](python/problem_302.py) | Strong Achilles Numbers | 1170060 | DFS over small prime factors, candidate largest prime by bad-prime set | 70.81 |
| [303](python/problem_303.py) | Multiples with Small Digits | 1111981904675169 | BFS over remainders, multiprocessing | 24.10 |
| [304](python/problem_304.py) | Primonacci | 283988410192 | segmented sieve, fast doubling, prime-gap addition formula | 18.09 |
| [305](python/problem_305.py) | Reflexive Position | 18174995535140 | direct search below 10^6, digit DP counting occurrences, binary search | 11.40 |
| [306](python/problem_306.py) | Paper-strip Game | 852938 | Dawson's Kayles Grundy numbers, period 34 from n=53 | 3.70 |
| [307](python/problem_307.py) | Chip Defects | 0.7311720251 | occupancy sum by number of double-defect chips, Decimal recurrence | 0.81 |
| [308](python/problem_308.py) | An Amazing Prime-generating Automaton | 1539669807660924 | closed-form cost of each divisor test in the Fractran machine | 5.19 |
| [309](python/problem_309.py) | Integer Ladders | 210139 | Pythagorean triples grouped by street width | 98.92 |
| [310](python/problem_310.py) | Nim Square | 2586528661783 | Grundy numbers and frequency counting of xor-zero triples | 7.39 |
| [311](python/problem_311.py) | Biclinic Integral Quadrilaterals | 2466018557 | sum of C(r(N),3) over sum-of-two-squares representations, core/multiplier enumeration | 8.99 |
| [312](python/problem_312.py) | Cyclic Paths on Sierpiński Graphs | 324681947 | closed form from path-count recurrences, nested Euler reduction | 0.23 |
| [313](python/problem_313.py) | Sliding Game | 2057774861813004 | turn-count formula for optimum, interval count per prime | 1.07 |
| [314](python/problem_314.py) | The Mouse on the Moon | 132.52756426 | corner-chain shortest path (Dijkstra) with Dinkelbach iteration | 10.58 |
| [315](python/problem_315.py) | Digital Root Clocks | 13625242 | seven-segment transition costs vectorised over primes | 6.12 |
| [316](python/problem_316.py) | Numbers in Decimal Expansions | 542934735751917735 | border-length expected waiting time, NumPy border counts | 8.57 |
| [317](python/problem_317.py) | Firecracker | 1856532.8455 | paraboloid of safety volume integral | 0.14 |
| [318](python/problem_318.py) | 2011 Nines | 709313889 | conjugate beta, ceil(2011/(-log10 beta)) summed over admissible pairs | 0.19 |
| [319](python/problem_319.py) | Bounded Sequences | 268457129 | breakpoint counting, Mobius inversion, Mertens grouping recursion | 13.78 |
| [320](python/problem_320.py) | Factorials Divisible by a Huge Integer | 278157919195482643 | Legendre formula, binding prime minimises base-p digit sum, NumPy over all i | 24.68 |
| [321](python/problem_321.py) | Swapping Counters | 2470433131948040 | M(n)=n^2+2n, Pell equation two-orbit recurrence | 0.14 |
| [322](python/problem_322.py) | Binomial Coefficients Divisible by 10 | 999998760323313995 | Lucas theorem, digit DPs, carry-free intersection counted with NumPy | 3.96 |
| [323](python/problem_323.py) | Bitwise-OR Operations on Random Integers | 6.3551758451 | tail-sum of waiting-time distribution in Decimal | 0.32 |
| [324](python/problem_324.py) | Building a Tower | 96972774 | profile transfer matrix, Berlekamp-Massey recurrence, companion-matrix exponentiation | 12.70 |
| [325](python/problem_325.py) | Stone Game II | 54672965 | golden-ratio losing condition, lattice-point reciprocity power sums | 0.48 |
| [326](python/problem_326.py) | Modulo Summations | 1966655166212200700 | period-six block formula, prefix-residue counting | 4.19 |
| [327](python/problem_327.py) | Rooms of Doom | 34315549139516 | backward door-transfer recurrence | 0.18 |
| [328](python/problem_328.py) | Lowest-cost Search | 260511850222 | interval alpha/beta/threshold DP, pointer search over right length | 43.53 |
| [329](python/problem_329.py) | Prime Frog | 199740353/29386561536000 | exact rational DP over squares | 0.71 |
| [330](python/problem_330.py) | Euler’s Number | 15955822 | periodicity modulo prime factors, Lucas block computation, CRT | 2.99 |
| [331](python/problem_331.py) | Cross Flips | 467178235146843549 | forced flip pattern from row parities, annulus counting (compiled loop) | 79.88 |
| [332](python/problem_332.py) | Spherical Triangles | 2717.751525 | integer points on sphere, Gram-determinant minimisation | 25.01 |
| [333](python/problem_333.py) | Special Partitions | 3053105 | antichain DP over powers of two and three | 20.40 |
| [334](python/problem_334.py) | Spilling the Beans | 150320021261690835 | final interval with one hole, second-moment count | 0.20 |
| [335](python/problem_335.py) | Gathering the Beans | 5032316 | closed form 4^k-3^k+2^(k+1), geometric series modulo 7^9 | 0.22 |
| [336](python/problem_336.py) | Maximix Arrangements | CAGBIHEFJDK | reverse generation through suffix-reversal stages | 5.57 |
| [337](python/problem_337.py) | Totient Stairstep Sequences | 85068035 | DP with Fenwick tree over totients (compiled loop) | 35.62 |
| [338](python/problem_338.py) | Cutting Rectangular Grid Paper | 15614292 | consecutive-ratio characterisation, divisor summatory functions | 30.38 |
| [339](python/problem_339.py) | Peredur Fab Efrawg | 19823.542204 | optimal removal threshold, binomial-ratio recurrence | 0.29 |
| [340](python/problem_340.py) | Crazy Function | 291504964 | block formula and arithmetic-series summation | 0.21 |
| [341](python/problem_341.py) | Golomb’s Self-describing Sequence | 56098610614277014 | run generation, prefix-sum identity, inversion at cubes | 5.51 |
| [342](python/problem_342.py) | The Totient of a Square Is a Cube | 5943040885644 | decreasing prime-factor DFS with modulo-3 contributions | 0.41 |
| [343](python/problem_343.py) | Fractional Sequences | 269533451410884183 | largest prime factor formula, sieving quadratic factor | 4.97 |
| [344](python/problem_344.py) | Silver Dollar Game | 65579304332 | xor losing condition, binary digit DP for gap compositions | 0.70 |
| [345](python/problem_345.py) | Matrix Sum | 13938 | Hungarian assignment algorithm | 0.11 |
| [346](python/problem_346.py) | Strong Repunits | 336108797689259276 | generate repunits of length at least three, deduplicate | 1.30 |
| [347](python/problem_347.py) | Largest Integer Divisible by Two Primes | 11109800204052 | prime-pair maximisation, vectorised large partners | 1.13 |
| [348](python/problem_348.py) | Sum of a Square and a Cube | 1004195061 | palindrome generation, cube subtraction square test | 3.77 |
| [349](python/problem_349.py) | Langton’s Ant | 115384615384614952 | simulate to period-104 highway, extrapolate | 0.40 |
| [350](python/problem_350.py) | Constraining the Least Greatest and the Greatest Least | 84664213 | multiplicative gcd/lcm count, sieve over ratio M | 3.79 |
| [351](python/problem_351.py) | Hexagonal Orchards | 11762187201804552 | Mobius inversion with Mertens recursion | 3.90 |
| [352](python/problem_352.py) | Blood Tests | 378563.260589 | Pooled-testing DP vectorised over infection rates | 16.18 |
| [353](python/problem_353.py) | Risky Moon | 1.2759860331 | Integer sphere points, nearest-neighbour graph, Dijkstra | 176.10 |
| [354](python/problem_354.py) | Distances in a Bee's Honeycomb | 58065134 | Eisenstein-integer representation counts | 7.83 |
| [355](python/problem_355.py) | Maximal Coprime Subset | 1726545007 | Prime-power baseline plus Hungarian assignment | 6.27 |
| [356](python/problem_356.py) | Largest Roots of Cubic Polynomials | 28010159 | Root power-sum recurrence, matrix exponentiation | 0.33 |
| [357](python/problem_357.py) | Prime Generating Integers | 1739023853137 | Squarefree candidates, SPF sieve, divisor checks | 25.30 |
| [358](python/problem_358.py) | Cyclic Numbers | 3284144505 | Full-reptend prime from prefix/suffix constraints | 0.30 |
| [359](python/problem_359.py) | Hilbert's New Hotel | 40632119 | Closed-form floor/room formula over factor pairs | 8.20 |
| [360](python/problem_360.py) | Scary Sphere | 878825614395267072 | Recursive generation of sphere points by factor 5 | 41.37 |
| [361](python/problem_361.py) | Subsequence of Thue-Morse Sequence | 178476944 | Right-special factor branching and rank selection | 4.71 |
| [362](python/problem_362.py) | Squarefree Factors | 457895958010 | Smallest-prime-factor recursion with exponent patterns, Min_25 prime counts | 99.49 |
| [363](python/problem_363.py) | Bézier Curves | 0.0000372091 | Exact area polynomial, high-precision arc length | 0.80 |
| [364](python/problem_364.py) | Comfortable Distance | 44855254 | Independent-set gap counting | 6.90 |
| [365](python/problem_365.py) | A Huge Binomial Coefficient | 162619462356610313 | Lucas theorem and vectorised triple CRT | 4.41 |
| [366](python/problem_366.py) | Stone Game III | 88351299 | Fibonacci interval segment formula | 0.21 |
| [367](python/problem_367.py) | Bozo Sort | 48271207 | Cycle-type Markov chain linear system | 3.57 |
| [368](python/problem_368.py) | A Kempner-like Series | 253.6135092068 | Prefix/suffix automaton moments, series expansion | 5.21 |
| [369](python/problem_369.py) | Badugi | 862400558448 | Rank DP over matchable suit subsets | 0.62 |
| [370](python/problem_370.py) | Geometric Triangles | 41791929448408 | Mobius-transformed lattice counts plus enumerated tail | 45.78 |
| [371](python/problem_371.py) | Licence Plates | 40.66368097 | Complementary-pair Markov recurrence | 0.14 |
| [372](python/problem_372.py) | Pencils of Rays | 301450080321323737 | Summatory floor of square roots by reciprocity | 12.18 |
| [373](python/problem_373.py) | Circumscribed Circles | 727227472448913 | Gaussian-integer exponent patterns grouped by sieve | 20.71 |
| [374](python/problem_374.py) | Maximum Integer Partition Product | 334420941 | Near-consecutive optimal blocks, modular factorial/harmonic sums | 13.51 |
| [375](python/problem_375.py) | Minimum of Subsequences | 635477215316940129344 | Periodic sequence, monotonic-stack contributions | 67.26 |
| [376](python/problem_376.py) | Nontransitive Sets of Dice | 973059630185670 | Sparse DP over face values with capped win counts | 1.50 |
| [377](python/problem_377.py) | Sum of Digits - Experience #13 | 732385277 | Coupled count/sum recurrences, 18x18 matrix exponentiation mod 1e9 | 0.48 |
| [378](python/problem_378.py) | Triangle Triples | 147534623725724718 | Divisor-count sieve, code compression, hierarchical L_j*R_j triple count | 87.05 |
| [379](python/problem_379.py) | Least Common Multiple Count | 132314136838185 | Multiplicative summatory via Min_25 sieve | 85.18 |
| [380](python/problem_380.py) | Amazing Mazes! | 6.3202e25093 | Kirchhoff spanning-tree product over grid Laplacian eigenvalues in log10 | 1.77 |
| [381](python/problem_381.py) | prime-k Factorial | 139602943319822 | Wilson theorem reduction to -3/8 mod p, NumPy prime sieve | 3.40 |
| [382](python/problem_382.py) | Generating Polygons | 697003956 | Subset-sum counts A_m, order-8 recurrence, companion matrix mod 1e9 | 0.10 |
| [383](python/problem_383.py) | Divisibility Comparison Between Factorials | 22173624649806 | Legendre base-5 digit-sum transformation and digit DP | 0.10 |
| [384](python/problem_384.py) | Rudin-Shapiro Sequence | 3354706415856332783 | Dyadic block counts of summatory sequence, occurrence search | 0.13 |
| [385](python/problem_385.py) | Ellipses Inside Triangles | 3776957309612153700 | Gaussian-integer focal condition, orbit generation from bounded seeds | 0.10 |
| [386](python/problem_386.py) | Maximum Length of an Antichain | 528755790 | Sperner rank sizes by exponent multiset, segmented SPF encoding | 30.08 |
| [387](python/problem_387.py) | Harshad Numbers | 696067597313468 | BFS right-truncatable Harshad generation, Miller-Rabin | 0.18 |
| [388](python/problem_388.py) | Distinct Lines | 831907372805129931 | Mobius inversion over primitive vectors, Mertens via Du Jiao sieve | 4.35 |
| [389](python/problem_389.py) | Platonic Dice | 2406376.3623 | Exact rational compound-variance recurrence | 0.14 |
| [390](python/problem_390.py) | Triangles with Non Rational Sides and Integral Area | 2919133642971 | Area equation reduced to Pell-type chains | 0.35 |
| [391](python/problem_391.py) | Hopping Game | 61029882288 | Backward losing-position block recursion tabulated over delta, constancy stopping criterion | 6.00 |
| [392](python/problem_392.py) | Enmeshed Unit Circle | 3.1486734435 | Symmetric grid stationarity recurrence, mpmath bisection | 2.62 |
| [393](python/problem_393.py) | Migrating Ants | 112398351350823112 | Plug DP over row pairings for cycle covers weighted by 2^cycles | 2.25 |
| [394](python/problem_394.py) | Eating Pie | 3.2370342194 | Expectation integral equation reduced to ODE with closed form | 0.03 |
| [395](python/problem_395.py) | Pythagorean Tree | 28.2453753155 | Support functions of child-square transformations by branch and bound | 0.16 |
| [396](python/problem_396.py) | Weak Goodstein Sequence | 173214653 | Base-tracking Next operators, totient-chain exponent reduction mod 1e9 | 0.12 |
| [397](python/problem_397.py) | Triangle on Parabola | 141630459461893728 | Factored 45-degree conditions, divisor-pair sums, partial divisor sum swap, overlap parametrisation | 6.79 |
| [398](python/problem_398.py) | Cutting Rope | 2010.59096 | Tail-sum expectation with composition counting | 1.31 |
| [399](python/problem_399.py) | Squarefree Fibonacci Numbers | 1508395636674243,6.5e27330467 | Forbidden divisors p*z(p) sieve under Wall assumption, Pollard rho for large ranks | 4.59 |
| [400](python/problem_400.py) | Fibonacci Tree Game | 438505383468410633 | Component Grundy recurrence and move-count vectors mod 1e18 | 3.29 |
| [401](python/problem_401.py) | Sum of Squares of Divisors | 281632621 | divisor-sum swap, quotient grouping | 13.58 |
| [402](python/problem_402.py) | Integer-valued Polynomials | 356019862 | period-24 quasi-polynomial, Fibonacci matrix powering | 1.29 |
| [403](python/problem_403.py) | Lattice Points Enclosed by Parabola and Line | 18224771 | discriminant parametrisation, polynomial prefix sums | 12.20 |
| [404](python/problem_404.py) | Crisscross Ellipses | 1199215615081353 | rational parametrisation of x^2+y^2=5, multiprocessing | 22.62 |
| [405](python/problem_405.py) | A Rectangular Tiling | 237696125 | closed form for f(n), modular exponent reduction | 0.27 |
| [406](python/problem_406.py) | Guessing Game | 36813.12757207 | candidate-value counting with binomial multiplicities | 3.60 |
| [407](python/problem_407.py) | Idempotents | 39782849136421 | CRT over unitary divisors, SPF sieve, multiprocessing | 140.30 |
| [408](python/problem_408.py) | Admissible Paths Through a Grid | 464682917 | inclusion-exclusion DP over inadmissible points | 52.23 |
| [409](python/problem_409.py) | Nim Extreme | 253223948 | character sums over F_2^n, Lucas theorem | 2.19 |
| [410](python/problem_410.py) | Circle and Tangent Line | 799999783589946560 | Moebius reduction to 2^{omega_odd(h)} sum, blocked NumPy | 20.60 |
| [411](python/problem_411.py) | Uphill Paths | 9936352 | eventual periodicity, patience sorting LIS | 128.62 |
| [412](python/problem_412.py) | Gnomon Numbering | 38788800 | hook-length formula, prime exponents | 29.00 |
| [413](python/problem_413.py) | One-child Numbers | 3079418648040719 | prefix-residue subset DP and small-state DP | 172.50 |
| [414](python/problem_414.py) | Kaprekar Constant | 552506775824935461 | (A,B) state reduction, binary lifting, multiprocessing | 123.73 |
| [415](python/problem_415.py) | Titanic Sets | 62109742 | Sylvester-Gallai, Moebius transform, Du Jiao summatory moments | 200.33 |
| [416](python/problem_416.py) | A Frog's Trip | 688101819 | age-count state matrix, block exponentiation | 32.09 |
| [417](python/problem_417.py) | Reciprocal Cycles II | 446572970925740 | prime orders via SPF, blocked lcm accumulation | 175.31 |
| [418](python/problem_418.py) | Factorisation Triples | 1177163565297340320 | meet-in-the-middle over exponent assignments, grid hashing | 539.48 |
| [419](python/problem_419.py) | Look and Say Sequence | 998567458,1046245404,43363922 | 92-block substitution, matrix exponentiation mod 2^30 | 10.01 |
| [420](python/problem_420.py) | $2 \times 2$ Positive Integer Matrix | 145159332 | trace parametrisation of double square roots, divisor weights | 11.30 |
| [421](python/problem_421.py) | Prime Factors of $n^{15}+1$ | 2304215802083466198 | swap sum over primes, roots of x^15=-1 mod p | 31.09 |
| [422](python/problem_422.py) | Sequence of Points on a Hyperbola | 92060460 | u=3x+4y substitution, exponent recurrence mod MOD-1 | 0.37 |
| [423](python/problem_423.py) | Consecutive Die Throws | 948352221 | recurrence summation, blocked prefix products for factorials | 114.42 |
| [424](python/problem_424.py) | Kakuro | 1059760019628 | domain propagation and MRV search, multiprocessing | 17.10 |
| [425](python/problem_425.py) | Prime Connection | 46479497324 | incremental DSU over prime connection graph | 17.50 |
| [426](python/problem_426.py) | Box-Ball System | 31591886008 | bucket-queue run merging | 122.59 |
| [427](python/problem_427.py) | n-sequences | 97138867 | generating-function double sum, vectorised | 67.70 |
| [428](python/problem_428.py) | Necklace of Circles | 747215561862 | Steiner-chain reduction, Min_25 character sum | 19.33 |
| [429](python/problem_429.py) | Sum of Squares of Unitary Divisors | 98792821 | unitary-divisor product over primes, Legendre exponents | 31.90 |
| [430](python/problem_430.py) | Range Flips | 5000624921.38 | linearity over disks, end-effect summation | 10.99 |
| [431](python/problem_431.py) | Square Space Silo | 23.386029052 | polar volume integral, bisection | 3.00 |
| [432](python/problem_432.py) | Totient Sum | 754862080 | Du Jiao recursion for weighted Mertens prefix | 67.12 |
| [433](python/problem_433.py) | Steps in Euclid's Algorithm | 326624372659664 | incidence quadruple count, Mobius grouping, floor sums (compiled loops) | 74.32 |
| [434](python/problem_434.py) | Rigid Graphs | 863253606 | connected labelled bipartite graphs, 2D convolution | 5.49 |
| [435](python/problem_435.py) | Polynomials of Fibonacci Numbers | 252541322550 | Fibonacci block doubling | 0.37 |
| [436](python/problem_436.py) | Unfair Wager | 0.5276662759 | renewal density, closed-form inner integral, high-precision quadrature | 1.52 |
| [437](python/problem_437.py) | Fibonacci Primitive Roots | 74204709657207 | vectorised Tonelli-Shanks, primitive-root tests | 199.49 |
| [438](python/problem_438.py) | Integer Part of Polynomial Equation's Solutions | 2046409616809 | v_k lattice points, light-variable DP table, derivative filter for boundary points (compiled loops) | 8.02 |
| [439](python/problem_439.py) | Sum of Sum of Divisors | 796685102 | sigma convolution identity, weighted Mertens Du Jiao recursion | 104.58 |
| [440](python/problem_440.py) | GCD and Tiling | 970746056 | Lucas-sequence gcd identity, Mobius coprime counting | 23.21 |
| [441](python/problem_441.py) | The Inverse Summation of Coprime Couples | 5000088.8395 | summation swap, Mobius inversion, harmonic sums in long double | 52.99 |
| [442](python/problem_442.py) | Eleven-free Integers | 1295552661530920149 | Aho-Corasick automaton, digit DP construction | 0.51 |
| [443](python/problem_443.py) | GCD Sequence | 2744233049300770 | jump process, Miller-Rabin and Pollard rho | 0.72 |
| [444](python/problem_444.py) | The Roundtable Lottery | 1.200856722e263 | E(p)=H_p, exact rational iterated-sum coefficients, high precision | 1.16 |
| [445](python/problem_445.py) | Retractions A | 659104042 | R(n)=h(n)-n, walking binomial prime exponents with SPF sieve | 130.20 |
| [446](python/problem_446.py) | Retractions B | 907803852 | factor n^4+4, sieve prime factors of m^2+1 via sqrt(-1) roots | 73.63 |
| [447](python/problem_447.py) | Retractions C | 530553372 | Dirichlet convolution for h(n), segmented sieve, hyperbola grouping | 69.37 |
| [448](python/problem_448.py) | Average Least Common Multiple | 830362109 | divisor-sum reduction, weighted Mertens Du Jiao recursion | 134.43 |
| [449](python/problem_449.py) | Chocolate Covered Candy | 103.37870096 | Steiner parallel-body formula, high-precision integrals | 2.00 |
| [450](python/problem_450.py) | Hypocycloid and Lattice Points | 583333163984220940 | rational circle points, closed-form axis sum, small-p triple enumeration | 4.22 |
| [451](python/problem_451.py) | Modular Inverses | 153651073760956 | unitary divisors, vectorised sign-choice roots | 101.59 |
| [452](python/problem_452.py) | Long Products | 345558983 | sparse transition over distinct quotients, split int64 matvec | 65.88 |
| [453](python/problem_453.py) | Lattice Quadrilaterals | 104354107 | Pick's theorem, collinear-triple and area sums over displacements | 55.03 |
| [454](python/problem_454.py) | Diophantine Reciprocals III | 5435004633092 | coprime parametrisation, squarefree grouping, precomputed H table | 109.59 |
| [455](python/problem_455.py) | Powers with Trailing Digits | 450186511399999 | residue mod 100, digit-by-digit lifting | 122.90 |
| [456](python/problem_456.py) | Triangles Containing the Origin II | 333333208685971546 | direction grouping, two-pointer semicircle counts | 218.57 |
| [457](python/problem_457.py) | A Polynomial Modulo the Square of a Prime | 2647787126797397063 | vectorised Tonelli-Shanks for sqrt(13), Hensel lift | 10.11 |
| [458](python/problem_458.py) | Permutations of Project | 423341841 | set-partition pattern transition matrix exponentiation | 14.28 |
| [459](python/problem_459.py) | Flipping Game | 3996390106631 | tartan theorem, nimber product, blocked mex sequences | 251.50 |
| [460](python/problem_460.py) | An Ant on the Move | 18.420738199 | DP over columns in a band around the geodesic arc, initial/final vertical climb | 7.40 |
| [461](python/problem_461.py) | Almost Pi | 159820276 | pair-sum meet in the middle, high-precision candidate check | 380.30 |
| [462](python/problem_462.py) | Permutation of 3-smooth Numbers | 5.5350769703e1512 | Ferrers diagram, hook-length formula | 0.43 |
| [463](python/problem_463.py) | A Weird Recurrence Relation | 808981553 | memoised summatory recurrence splitting by residue mod 4 | 0.28 |
| [464](python/problem_464.py) | Möbius Function and Intervals | 198775297232878 | Mertens/squarefree prefix points, inversion counting | 85.95 |
| [465](python/problem_465.py) | Polar Polygons | 585965659 | primitive-ray product formula, grouped phi sums | 9.76 |
| [466](python/problem_466.py) | Distinct Terms in a Multiplication Table | 258381958195474745 | least-factor grouping, inclusion-exclusion over minimal divisors | 12.70 |
| [467](python/problem_467.py) | Superinteger | 775181359 | greedy lexicographically smallest shortest common supersequence | 0.28 |
| [468](python/problem_468.py) | Smooth Divisors of Binomial Coefficients | 852950321 | Kummer prime-power range multiplications, sqrt decomposition | 1170.61 |
| [469](python/problem_469.py) | Empty Chairs | 0.56766764161831 | random arrival times, cavity equation, closed-form limit | 0.06 |
| [470](python/problem_470.py) | Super Ramvok | 147668794 | optimal stopping over subsets, birth-death visit counts | 20.14 |
| [471](python/problem_471.py) | Triangle Inscribed in Ellipse | 1.895093981e31 | closed-form incircle radius, harmonic difference via Euler-Maclaurin | 0.07 |
| [472](python/problem_472.py) | Comfortable Distance II | 73811586 | segment occupancy offsets from powers of two, pair counting | 0.07 |
| [473](python/problem_473.py) | Phigital Number Base | 35856681704365 | palindromic phigital digit search with Fibonacci weights | 0.13 |
| [474](python/problem_474.py) | Last Digits of Divisors | 9690646731515010 | unit group mod 12500 discrete-log DP over prime exponents | 47.13 |
| [475](python/problem_475.py) | Music Festival | 75780067 | inclusion-exclusion over quartet pairs, component knapsack | 1.49 |
| [476](python/problem_476.py) | Circle Packing II | 110242.87794 | incircle plus corner-gap circles, NumPy summation | 103.90 |
| [477](python/problem_477.py) | Number Sequence Game | 25044905874565165 | tail/cycle interval DP with periodic extrapolation | 59.50 |
| [478](python/problem_478.py) | Mixtures | 59510340 | angular sweep over lines through centroid, totient/Mobius sieves | 23.80 |
| [479](python/problem_479.py) | Roots on the Rise | 191541795 | cubic root identity, geometric series modulo 1e9+7 | 18.10 |
| [480](python/problem_480.py) | The Last Question | turnthestarson | multinomial completion counting, rank/unrank | 1.90 |
| [481](python/problem_481.py) | Chef Showdown | 729.12106947 | subset DP over alive chefs and turn | 20.50 |
| [482](python/problem_482.py) | The Incenter of a Triangle | 1400824879147 | tangent lengths, Pythagorean triples grouped by inradius | 55.70 |
| [483](python/problem_483.py) | Repeated Permutation | 4.993401567e22 | tail-profile DP over small-prime exponents, large-prime cycle groups | 79.70 |
| [484](python/problem_484.py) | Arithmetic Derivative | 3125626748888995869 | Dirichlet convolution, powerful-number enumeration u^2 v^3 | 19.20 |
| [485](python/problem_485.py) | Maximum Number of Divisors | 51281274340 | segmented prime-power divisor sieve, block sliding maximum | 40.90 |
| [486](python/problem_486.py) | Palindrome-containing Strings | 11408450515 | palindrome-avoidance automaton, periodic congruence | 4.20 |
| [487](python/problem_487.py) | Sums of Power Sums | 106650212746 | polynomial Lagrange interpolation modulo each prime | 99.10 |
| [488](python/problem_488.py) | Unbalanced Nim | 216737278 | XOR characterisation of losing positions, bit DP | 0.20 |
| [489](python/problem_489.py) | Common Factors Between Two Sequences | 1791954757162 | resultant bound, Hensel lifting, CRT | 3.40 |
| [490](python/problem_490.py) | Jumping Frog | 777577686 | plug-DP recurrence, Berlekamp-Massey and CRT for cubed counts | 7.00 |
| [491](python/problem_491.py) | Double Pandigital Number Divisible by 11 | 194505988824000 | digit-position DP with multinomial weights | 0.10 |
| [492](python/problem_492.py) | Exploding Sequence | 242586962923928 | norm-one element in F_p[sqrt(13)], segmented sieve | 18.70 |
| [493](python/problem_493.py) | Under the Rainbow | 6.818741802 | linearity of expectation, exact fraction rounding | 0.21 |
| [494](python/problem_494.py) | Collatz Prefix Families | 2880067194446832666 | Fibonacci limiting patterns plus reverse-tree flip enumeration with rigorous prune | 1104.30 |
| [495](python/problem_495.py) | Writing n as the Product of k Distinct Positive Integers | 789107601 | inclusion-exclusion over equal factors, partition generating functions | 25.70 |
| [496](python/problem_496.py) | Incenter and Circumcenter of Triangle | 2042473533769142717 | parametrisation a=guv, quotient intervals and inclusion-exclusion | 8.70 |
| [497](python/problem_497.py) | Drunken Tower of Hanoi | 684901360 | random-walk hitting times, Hanoi recursion, linear recurrence via Berlekamp-Massey/CRT | 3.70 |
| [498](python/problem_498.py) | Remainder of Polynomial Division | 472294837 | binomial coefficient simplification, Lucas theorem | 0.12 |
| [499](python/problem_499.py) | St. Petersburg Lottery | 0.8660312 | exponential martingale root, high-precision bisection | 13.30 |
| [500](python/problem_500.py) | Problem 500!!! | 35407281 | greedy prime-power multipliers with a heap | 6.40 |
| [501](python/problem_501.py) | Eight Divisors | 197912312715 | divisor-form decomposition, Min_25 prime counting | 19.80 |
| [502](python/problem_502.py) | Counting Castles | 12546083 | column-height profile DP, transfer-matrix exponentiation, interpolation | 535.40 |
| [503](python/problem_503.py) | Compromise or Persist | 3.8694550145 | backward optimal-stopping scan by rank threshold, long double | 80.20 |
| [504](python/problem_504.py) | Square on the Inside | 694687 | Pick's theorem, NumPy broadcasting over quadruples | 22.80 |
| [505](python/problem_505.py) | Bidirectional Recurrence | 714591308667615832 | min/max game transformation, alpha-beta aspiration search with interval bound pruning, compiled helper | 665.30 |
| [506](python/problem_506.py) | Clock Sequence | 18934502 | period-15 affine blocks, geometric-series summation | 0.70 |
| [507](python/problem_507.py) | Shortest Lattice Vector | 316558047002627270 | Gauss lattice reduction, coefficient search in [-2,2], compiled helper | 110.30 |
| [508](python/problem_508.py) | Integers in Base i-1 | 891874596 | two-step division recursion over rectangles with memoisation | 0.80 |
| [509](python/problem_509.py) | Divisor Nim | 151725678 | Grundy number v2(m), Walsh-Hadamard transform over Grundy buckets | 0.80 |
| [510](python/problem_510.py) | Tangent Circles | 315306518862563689 | Descartes parametrisation by coprime a<=b, closed-form sum over scale | 0.90 |
| [511](python/problem_511.py) | Sequences with Nice Divisibility Properties | 935247012 | cyclic group-ring exponentiation, exact convolution via three NTT primes and CRT | 10.60 |
| [512](python/problem_512.py) | Sums of Totients of Powers | 50660591862310323 | parity simplification to odd totient sum, Du Jiao sieve | 27.40 |
| [513](python/problem_513.py) | Integral Median | 2925619196 | median equation transformed to coprime tuple counting, prefix counts and inclusion-exclusion, compiled helper | 44.70 |
| [514](python/problem_514.py) | Geoboard Shapes | 8986.86698 | shoelace expectation over directed boundary edges, primitive-direction grouping | 175.80 |
| [515](python/problem_515.py) | Dissonant Numbers | 2422639000800 | closed form 1/(k-1) modulo p, segmented sieve | 0.50 |
| [516](python/problem_516.py) | 5-smooth Totients | 939087315 | enumeration of smooth part and candidate prime subsets with pruning | 3.80 |
| [517](python/problem_517.py) | A Real Recursion | 581468882 | binomial-sum formula, factorial sweep modulo 1000000007 | 7.60 |
| [518](python/problem_518.py) | Prime Triples and Geometric Sequences | 100315739184392 | squarefree parametrisation B^2=AC, prime sieve to 10^8 | 26.90 |
| [519](python/problem_519.py) | Tricoloured Coin Fountains | 804739330 | column-height encoding, DP over coins and height with colouring count | 8.60 |
| [520](python/problem_520.py) | Simbers | 238413705 | exponential generating functions, Laurent expansion in e^x, geometric sums | 1.70 |
| [521](python/problem_521.py) | Smallest Prime Factor | 892846337 | Min_25 sieve for rough-number counts and prime sums | 15.00 |
| [522](python/problem_522.py) | Hilbert's Blackout | 96772715 | functional-digraph rewiring count, closed-form O(n) modular sum | 47.10 |
| [523](python/problem_523.py) | First Sort I | 37125450.44 | insertion-cost expectation summed exactly with fractions | 0.20 |
| [524](python/problem_524.py) | First Sort II | 2432925835413407847 | reduction R(2k)=R(k), local search plus subset-sum optimality certificate | 610.40 |
| [525](python/problem_525.py) | Rolling Ellipse | 44.69921807 | centre-curve integral, trapezoidal rule on smooth periodic integrand | 1.30 |
| [526](python/problem_526.py) | Largest Prime Factors of Consecutive Numbers | 49601160286750947 | cofactor-pattern residue bound, segmented sieve over prime quotients in two pattern classes, multiprocessing | 188.00 |
| [527](python/problem_527.py) | Randomized Binary Search | 11.92412011 | closed-form expected randomized search depth, Euler-Maclaurin harmonic number in Decimal | 0.70 |
| [528](python/problem_528.py) | Constrained Sums | 779027989 | inclusion-exclusion over upper bounds, polynomial binomial evaluation modulo 1e9+7 | 0.20 |
| [529](python/problem_529.py) | 10-substrings | 23624465 | digit automaton with suffix-sum/uncovered-suffix state, DFA minimisation, Berlekamp-Massey, linear-recurrence exponentiation | 18.00 |
| [530](python/problem_530.py) | GCD of Divisors | 207366437157977206 | identity F(N)=sum phi(t) D(N/t^2), segmented totient, divisor summatory | 13.70 |
| [531](python/problem_531.py) | Chinese Leftovers | 4515432351156203105 | totient sieve plus non-coprime CRT over all pairs | 13.40 |
| [532](python/problem_532.py) | Nanobots on Geodesics | 827306.56 | symmetry reduction to one-dimensional integral, Gauss-Legendre quadrature | 0.10 |
| [533](python/problem_533.py) | Minimum Values of the Carmichael Function | 789453601 | maximal k for each Carmichael bound by prime-power construction, NumPy log sieve, exact comparison of top candidates | 8.70 |
| [534](python/problem_534.py) | Weak Queens | 11726115562784664 | NumPy DP over last w columns with reflection symmetry, summed over weakness factors | 75.00 |
| [535](python/problem_535.py) | Fractal Sequence | 611778217 | block structure recursion reducing n to about (3n/2)^(2/3), precomputed base sequence | 4.40 |
| [536](python/problem_536.py) | Modulo Power Identity | 2926113478714069 | squarefree characterisation p-1 | m+2, DFS over prime factors with lcm/residue-class pruning | 90.00 |
| [537](python/problem_537.py) | Counting Tuples | 779429131 | prime-gap generating function, formal power-series log/exp with NTT | 4.20 |
| [538](python/problem_538.py) | Maximum Quadrilaterals | 22472871503401097 | incremental Brahmagupta area search with AM-GM bound pruning candidate prefixes | 7.70 |
| [539](python/problem_539.py) | Odd Elimination | 426334056 | coupled survivor-offset recurrences and prefix sums | 0.10 |
| [540](python/problem_540.py) | Counting Primitive Pythagorean Triples | 500000000002845 | Mobius inversion over odd d, segmented Mobius sieve, opposite-parity lattice count | 21.80 |
| [541](python/problem_541.py) | Divisibility of Harmonic Number Denominators | 4580726482872451 | p-adic harmonic tree search with block-sum expansions in powers of p | 0.30 |
| [542](python/problem_542.py) | Geometric Progression with Maximum Sum | 697586734240314852 | candidate envelope q*Delta(a,p) at thresholds q*a^p, reference-ratio pruning of non-record candidates | 5.90 |
| [543](python/problem_543.py) | Prime-Sum Numbers | 199007746081234640 | Goldbach reduction by number of primes, Lehmer prime counting | 0.20 |
| [544](python/problem_544.py) | Chromatic Conundrum | 605697246 | plug DP over frontier partitions counting independent-set partitions, falling-factorial colour sum | 6.60 |
| [545](python/problem_545.py) | Faulhaber's Formulas | 921107572 | von Staudt-Clausen denominator characterisation, sieve over multiples of 308 | 7.70 |
| [546](python/problem_546.py) | The Floor's Revenge | 215656873 | moment recursion M_p(n) via Faulhaber polynomials, grouping by floor(i/k) | 1.00 |
| [547](python/problem_547.py) | Distance of Random Points Within Hollow Square Laminae | 1548471.7462 | inclusion-exclusion rectangle distance integrals with closed-form antiderivatives, vectorised over shapes | 6.10 |
| [548](python/problem_548.py) | Gozinta Chains | 12144044603581280 | exponent-pattern enumeration, chain-count inclusion-exclusion, Miller-Rabin/Pollard Rho factorisation | 3.00 |
| [549](python/problem_549.py) | Divisibility of Factorials | 476001479068717 | segmented NumPy factorisation, prime-power factorial valuation maxima | 9.80 |
| [550](python/problem_550.py) | Divisor Game | 26827181 | Grundy numbers by total prime factor count, segmented Omega sieve, Walsh-Hadamard xor counting | 1.10 |
| [551](python/problem_551.py) | Sum of Digits Sequence | 73597483551591773 | memoised decimal-block exit transitions | 0.13 |
| [552](python/problem_552.py) | Chinese Leftovers II | 326227335 | iterative CRT extension maintaining residues modulo larger primes, embedded C | 3.08 |
| [553](python/problem_553.py) | Power Sets of Power Sets | 57717170 | exponential generating functions, component series log, NumPy split dot products modulo 1,000,000,007 | 4.84 |
| [554](python/problem_554.py) | Centaurs on a Chess Board | 89539872 | closed form 8*binom(2n,n)-3n^2-2n-7, Lucas theorem, segmented factorial products | 1.87 |
| [555](python/problem_555.py) | McCarthy 91 Function | 208517717451208352 | fixed-point intervals collapsed to a divisor sum | 0.27 |
| [556](python/problem_556.py) | Squarefree Gaussian Integers | 52126939292957 | Mobius inversion over Gaussian integers with lattice-point counts | 6.70 |
| [557](python/problem_557.py) | Cutting Triangles | 2699929328 | reciprocal-sum denominator pairs bucketed by reduced numerator, embedded C | 9.10 |
| [558](python/problem_558.py) | Irrational Base | 226754889 | greedy representation in 160-bit fixed point, mpmath powers, embedded C | 4.91 |
| [559](python/problem_559.py) | Permuted Matrices | 684724920 | inclusion-exclusion over block-boundary ascents, DP over block multiples, embedded C | 3.37 |
| [560](python/problem_560.py) | Coprime Nim | 994345168 | Grundy numbers from smallest prime factor, Walsh-Hadamard transform | 4.01 |
| [561](python/problem_561.py) | Divisor Pairs | 452480999988235494 | LTE valuation of divisor-pair counts, summatory v2 | 0.04 |
| [562](python/problem_562.py) | Maximal Perimeter | 51208732914368 | empty lattice triangle, near-antipodal boundary endpoint search by deficit | 1.01 |
| [563](python/problem_563.py) | Robot Welders | 27186308211734760 | 23-smooth exponent-vector enumeration, meet-in-the-middle divisor variant counting, pruning | 27.42 |
| [564](python/problem_564.py) | Maximal Polygons | 12363.698850 | side-length partition types with multinomial weights, cyclic polygon circumradius, embedded C | 2.95 |
| [565](python/problem_565.py) | Divisibility of Sum of Divisors | 2992480851924313898 | prime-power order condition modulo 2017, segmented marking in embedded C | 5.88 |
| [566](python/problem_566.py) | Cake Icing Puzzle | 329569369413585 | interval-exchange component decomposition with Rauzy induction and orbit-parity periods; finite permutation cycles with KMP/CRT for square c, embedded C | 4.56 |
| [567](python/problem_567.py) | Reciprocal Games I | 75.44817535 | closed form with harmonic numbers and Euler-Maclaurin | 0.15 |
| [568](python/problem_568.py) | Reciprocal Games II | 4228020 | exact difference H_n/2^n, high-precision logarithm for leading digits | 0.14 |
| [569](python/problem_569.py) | Prime Mountain Range | 21025060 | record-minimum slopes scanning backwards with exact early-stop bound, embedded C | 3.89 |
| [570](python/problem_570.py) | Snowflakes | 271197444 | closed forms for layer counts, gcd reduction to gcd(A,6(7n+3)), embedded C | 5.43 |
| [571](python/problem_571.py) | Super Pandigital Numbers | 56603825085986 | increasing base-12 permutation search, base-11 mask table, embedded C | 5.28 |
| [572](python/problem_572.py) | Idempotent Matrices | 19737656 | rank-one idempotents uv^T with u.v=1, rank-two complements, coordinate-type counting | 0.18 |
| [573](python/problem_573.py) | Unfair Race | 1252.9809 | ballot-formula binomial probabilities summed by log-ratio recurrence with NumPy | 0.41 |
| [574](python/problem_574.py) | Verifying Primes | 5780447552057000454 | smallest prime q with q^2>p, prime-side partition into linear congruences, embedded C | 0.92 |
| [575](python/problem_575.py) | Wandering Robots | 0.000989640561 | stationary distributions proportional to degree+1 and degree, exact Fraction/Decimal | 0.06 |
| [576](python/problem_576.py) | Irrational Jumps | 344457.5871 | sweep gap position over landing-interval endpoints, lazy heaps per prime (embedded C++) | 158.80 |
| [577](python/problem_577.py) | Counting Hexagons | 265695031399260211 | closed-form hexagon count summed as a binomial identity | 0.98 |
| [578](python/problem_578.py) | Integers with Decreasing Prime Powers | 9219696799346 | memoised prime/exponent recursion, Min_25 prime counts, squarefree-tail DP (embedded C++) | 626.30 |
| [579](python/problem_579.py) | Lattice Points in Lattice Cubes | 497202516 | primitive-quaternion rotation frames with orbit weights, modular summation | 16.58 |
| [580](python/problem_580.py) | Squarefree Hilbert Numbers | 2327213148095366 | squarefree-kernel characterisation and Moebius inversion (embedded C) | 30.29 |
| [581](python/problem_581.py) | 47-smooth Triangular Numbers | 2227616372734 | generate 47-smooth numbers to 10^15, radix sort, scan consecutive pairs (embedded C) | 130.82 |
| [582](python/problem_582.py) | Nearly Isosceles 120 Degree Triangles | 19903 | Pell-type equation X^2-3Y^2=d^2, seed enumeration and unit-orbit walks | 0.32 |
| [583](python/problem_583.py) | Heron Envelopes | 1174137929000 | common-leg Pythagorean triples via factor pairs of X^2 (embedded C) | 38.67 |
| [584](python/problem_584.py) | Birthday Problem Revisited | 32.83822408 | occupancy-profile DP for survival probabilities, OpenMP (embedded C) | 16.14 |
| [585](python/problem_585.py) | Nested Square Roots | 17714439395932 | denesting classification by squarefree kernels, totient sums and collision inclusion-exclusion (embedded C) | 37.09 |
| [586](python/problem_586.py) | Binary Quadratic Form | 82490213 | representation formula via split/inert primes, exponent-pattern enumeration | 78.88 |
| [587](python/problem_587.py) | Concave Triangle | 2240 | closed-form circular-segment area and binary search | 0.19 |
| [588](python/problem_588.py) | Quintinomial Coefficients | 11651930052 | mod-2 carry-parity DP over binary expansion of k | 0.23 |
| [589](python/problem_589.py) | Poohsticks Marathon | 131776959.25 | Markov states for emergence gaps, Gaussian elimination with OpenMP (embedded C) | 19.39 |
| [590](python/problem_590.py) | Sets with a Given Least Common Multiple | 834171904 | inclusion-exclusion over prime-exponent categories, CRT modulo 512 and 5^9 (embedded C) | 12.82 |
| [591](python/problem_591.py) | Best Approximations by Quadratic Integers | 526007984625966 | exact integer Gauss lattice reduction plus dual-basis candidate enumeration, Decimal scoring | 0.61 |
| [592](python/problem_592.py) | Factorial Trailing Digits 2 | 13415DF2BE9C | odd part of factorial modulo 2^48 via block prefix products/inverses (NumPy) | 13.27 |
| [593](python/problem_593.py) | Fleeting Medians | 96632320042.0 | sieve first 10^7 primes, vectorised modular powers, sliding-window median frequencies (embedded C) | 92.02 |
| [594](python/problem_594.py) | Rhombus Tilings | 47067598 | strip-crossing poset DP over current strip order and minimal-crossing set (embedded C++) | 70.75 |
| [595](python/problem_595.py) | Incremental Random Sort | 54.17529329 | bundle-count Markov chain, inclusion-exclusion merge distribution, exact Fractions | 3.05 |
| [596](python/problem_596.py) | Number of Lattice Points in a Hyperball | 734582049 | Jacobi four-square theorem reduced to divisor summatory with quotient grouping (NumPy) | 155.22 |
| [597](python/problem_597.py) | Torpids | 0.5001817828 | recursion on minimum-slowness boat as barrier, expected permutation sign | 0.41 |
| [598](python/problem_598.py) | Split Divisibilities | 543194779059 | divisor-count ratio DP over small prime exponents matched against large-exponent halves | 5.81 |
| [599](python/problem_599.py) | Distinct Colourings of a Rubik's Cube | 12395526079546335 | Burnside over corner permutations/twists, roots-of-unity filter, Stirling numbers of first kind | 0.79 |
| [600](python/problem_600.py) | Integer Sided Equiangular Hexagons | 2668608479740672 | closure equations for side lengths plus Burnside for dihedral group D6 | 1.21 |
| [601](python/problem_601.py) | Divisibility Streaks | 1617243 | lcm multiples counting streaks | 0.43 |
| [602](python/problem_602.py) | Product of Head Counts | 269496760 | finite alternating binomial sum from (1-p)^(n+1) sum t^n p^t (embedded C) | 8.28 |
| [603](python/problem_603.py) | Substring Sums of Prime Concatenations | 879476477 | digit-position contribution aggregates and geometric sums over repeats (embedded C) | 9.01 |
| [604](python/problem_604.py) | Convex Path in Square | 1398582231101 | primitive step vectors taken by increasing a+b, phi sieve for level counts | 7.20 |
| [605](python/problem_605.py) | Pairwise Coin-Tossing Game | 59992576 | round-winner probabilities summed as geometric series, reduction by prime valuations | 0.70 |
| [606](python/problem_606.py) | Gozinta Chains II | 158452775 | exponent pattern (3,3) only, Min_25 prime cube sums (embedded C) | 29.18 |
| [607](python/problem_607.py) | Marsh Crossing | 13.1265108586 | Snell's law across parallel strips, Decimal bisection | 0.41 |
| [608](python/problem_608.py) | Divisor Sums | 439689828 | multiplicative summatory recursion on smallest prime factor with Min_25 prime counts (embedded C, OpenMP) | 38.50 |
| [609](python/problem_609.py) | π Sequences | 172023848 | grouping starts by pi(u0), vectorised pi-chain prefixes with numpy | 54.82 |
| [610](python/problem_610.py) | Roman Numerals II | 319.30207833 | exact fraction DP on Roman numeral trie plus geometric M stage | 0.89 |
| [611](python/problem_611.py) | Hallway of Square Steps | 49283233900 | sum-of-two-squares parity characterisation, Min_25 prime counts 1 mod 4 (embedded C) | 33.18 |
| [612](python/problem_612.py) | Friend Numbers | 819963842 | digit-mask DP and disjoint-mask pair subtraction | 1.61 |
| [613](python/problem_613.py) | Pythagorean Ant | 0.3916721504 | average subtended angle, analytic inner integral plus mpmath quadrature | 2.50 |
| [614](python/problem_614.py) | Special Partitions 2 | 130694090 | theta-series identity giving square-offset recurrence, OpenMP by residue class (embedded C) | 125.71 |
| [615](python/problem_615.py) | The Millionth Number with at Least One Million Prime Factors | 108424772 | ratio-to-2^K counting by prime-factor multiplicity, exact candidate enumeration in a bracket | 8.51 |
| [616](python/problem_616.py) | Creative Numbers | 310884668312456458 | perfect powers excluding p^q (p,q prime) and 16, direct enumeration | 7.89 |
| [617](python/problem_617.py) | Mirror Power Sequence | 1001133757 | one-mirror cycles n=x+x^E plus seed predecessor trees | 27.67 |
| [618](python/problem_618.py) | Numbers with a Given Prime Factor Sum | 634212216 | generating function product over primes, knapsack DP modulo 10^9 (embedded C) | 3.11 |
| [619](python/problem_619.py) | Square Subsets | 857810883 | GF(2) kernel via unique-prime peeling and sparse minimum-degree Gaussian elimination | 28.51 |
| [620](python/problem_620.py) | Planetary Gears | 1470337306 | meshing phase condition reduced to integer angle expression, floor sum over triples (embedded C) | 3.08 |
| [621](python/problem_621.py) | Expressing an Integer as the Sum of Triangular Numbers | 11429712 | Gauss/Hurwitz class number formula, reduced forms by segmented factoring (embedded C) | 2.73 |
| [622](python/problem_622.py) | Riffle Shuffles | 3010983666182123972 | multiplicative order of 2 modulo n-1, divisors of 2^60-1 via Pollard rho | 0.17 |
| [623](python/problem_623.py) | Lambda Count | 3679796 | de Bruijn DP over available binders with application convolution (embedded C) | 3.72 |
| [624](python/problem_624.py) | Two Heads Are Better Than One | 984524441 | Fibonacci waiting-time probabilities, Binet geometric series in quadratic extension | 0.30 |
| [625](python/problem_625.py) | Gcd Sum | 551614306 | Du Jiao summatory totient with grouped gcd sum (embedded C) | 21.41 |
| [626](python/problem_626.py) | Counting Binary Matrices | 695577663 | Burnside's lemma over row/column cycle types with flip-parity counting | 4.22 |
| [627](python/problem_627.py) | Counting Products | 220196142 | Ehrhart polynomial interpolation from exponent-vector DP values | 13.47 |
| [628](python/problem_628.py) | Open Chess Positions | 210286684 | Reachable-frontier analysis giving a closed factorial sum | 6.78 |
| [629](python/problem_629.py) | Scatterstone Nim | 626616617 | Grundy numbers by split size and xor partition DP | 1.71 |
| [630](python/problem_630.py) | Crossed Lines | 9669182880384 | Line deduplication by normalised direction and parallel classes | 37.72 |
| [631](python/problem_631.py) | Constrained Permutations | 869588692 | Direct-sum block decomposition and insert-minimum DP for indecomposable blocks | 8.62 |
| [632](python/problem_632.py) | Square Prime Factors | 728378714 | Inclusion-exclusion over squarefree m via DFS enumeration | 6.91 |
| [633](python/problem_633.py) | Square Prime Factors II | 1.0012e-10 | Elementary symmetric sums of 1/p^2 via Newton identities | 21.69 |
| [634](python/problem_634.py) | Numbers of the Form a^2b^3 | 4019680944 | Powerful numbers minus square/cube exceptional families | 2.69 |
| [635](python/problem_635.py) | Subset Sums | 689294705 | Roots-of-unity filter and factorial pass over primes | 18.32 |
| [636](python/problem_636.py) | Restricted Factorisations | 888316 | Partition-lattice inclusion-exclusion and coin-change DP | 11.62 |
| [637](python/problem_637.py) | Flexible Digit Sum | 49000634845039 | Digit-grouping classification with bitset DP and exact fallback | 25.18 |
| [638](python/problem_638.py) | Weighted Lattice Paths | 18423394 | Gaussian binomial product formula | 1.87 |
| [639](python/problem_639.py) | Summing a Multiplicative Function | 797866893 | Min_25 sieve carrying all 50 power sums as a vector | 372.05 |
| [640](python/problem_640.py) | Shut the Box | 50.317928 | Value iteration plus exact policy iteration for the toggle MDP | 85.00 |
| [641](python/problem_641.py) | A Long Row of Dice | 793525366 | Exponent-mod-3 characterisation, Mobius/Mertens summatory W | 5.99 |
| [642](python/problem_642.py) | Sum of Largest Prime Factors | 631499044 | Largest-prime-factor decomposition with Min_25 prime sums and smooth-count DP | 39.31 |
| [643](python/problem_643.py) | 2-Friendly | 968274154 | Mobius inversion over odd common divisors with Du Jiao summatory | 3.00 |
| [644](python/problem_644.py) | Squares on the Line | 20.11208767 | Grundy run event sweep and piecewise-linear I(s) maximisation | 4.51 |
| [645](python/problem_645.py) | Every Day Is a Holiday | 48894.2174 | Exponential-clock embedding and transfer-matrix integral | 0.23 |
| [646](python/problem_646.py) | Bounded Divisors | 845218467 | Meet-in-the-middle over divisors of 70! with exact boundary checks | 43.00 |
| [647](python/problem_647.py) | Linear Transformations of Polygonal Numbers | 563132994232918611 | Parametrisation A=(1+2sv)^2, B=v(1+sv)(s-2)^2/2 and polynomial sums | 0.99 |
| [648](python/problem_648.py) | Skipping Squares | 301483197 | Backward power-series recurrence for expected skipped squares | 3.49 |
| [649](python/problem_649.py) | Low-Prime Chessboard Nim | 924668016 | Periodic subtraction-game Grundy numbers and xor DP | 0.31 |
| [650](python/problem_650.py) | Divisors of Binomial Product | 538319652 | Prime exponents in binomial product via Legendre-type formula | 14.70 |
| [651](python/problem_651.py) | Patterned Cylinders | 448233151 | Burnside over translations/reversals in both directions, binomial inversion for exactly m colours | 37.28 |
| [652](python/problem_652.py) | Distinct Values of a Proto-logarithmic Function | 983924497 | primitive-pair counting with Mobius inversion, same-base rational classes subtracted | 0.21 |
| [653](python/problem_653.py) | Frictionless Tube | 1130658687 | shrunken coordinates and order statistic of wall-crossing distances | 4.60 |
| [654](python/problem_654.py) | Neighbourly Constraints | 815868280 | linear recurrence via Berlekamp-Massey and Bostan-Mori with NTT polynomial multiplication (embedded C++) | 34.11 |
| [655](python/problem_655.py) | Divisible Palindromes | 2000008332 | meet-in-the-middle residue frequencies per length (embedded C++, OpenMP) | 40.48 |
| [656](python/problem_656.py) | Palindromic Sequences | 888873503555187 | continued-fraction blocks of palindromic prefix lengths, arithmetic-series sums | 1.19 |
| [657](python/problem_657.py) | Incomplete Words | 219493139 | inclusion-exclusion over alphabet subsets with geometric sums (embedded C/OpenMP) | 10.72 |
| [658](python/problem_658.py) | Incomplete Words II | 958280177 | swapped summation with recurrence for alphabet-size coefficients (embedded C/OpenMP) | 10.57 |
| [659](python/problem_659.py) | Largest Prime | 238518915714422000 | sieve over primes 1 mod 4 dividing out of 4k^2+1 in both root residue classes (embedded C) | 6.11 |
| [660](python/problem_660.py) | Pandigital Triangles | 474766783 | 120-degree triangle parametrisation, ratio-bounded search and digit masks (embedded C++) | 54.41 |
| [661](python/problem_661.py) | A Long Chess Match | 646231.2177 | closed-form resolvent of the score-difference random walk, Decimal arithmetic | 0.31 |
| [662](python/problem_662.py) | Fibonacci Paths | 860873428 | row-by-row DP streaming Fibonacci-length steps (embedded C++) | 37.60 |
| [663](python/problem_663.py) | Sums of Subarrays | 1884138010064752 | direct first 10^7 updates, then 16-ary segment tree for remaining updates (embedded C++) | 18.79 |
| [664](python/problem_664.py) | An Infinite Game | 35295862 | golden-ratio potential weight, log-sum-exp evaluation of ceil(log_phi W) | 0.43 |
| [665](python/problem_665.py) | Proportionate Nim | 11541685709674 | greedy losing-pair construction with rotated-bitset candidate search (embedded C++, AVX-512 with scalar fallback) | 151.77 |
| [666](python/problem_666.py) | Polymorphic Bacteria | 0.48023168 | fixed-point iteration of extinction generating functions in Decimal arithmetic | 3.58 |
| [667](python/problem_667.py) | Moving Pentagon | 1.5276527928 | symmetric equilateral pentagon, width vs inner-corner critical constraints solved at 50-digit precision | 13.71 |
| [668](python/problem_668.py) | Square Root Smooth Numbers | 2811077773 | complement counting of pm pairs with Min_25 prime sieve (embedded C) | 3.42 |
| [669](python/problem_669.py) | The King's Banquet | 56342087360542122 | Fibonacci seating recursion with block-length descent to the target chair | 7.88 |
| [670](python/problem_670.py) | Colouring a Strip | 551055065 | transfer matrix over colour-symmetry states, matrix powering | 0.48 |
| [671](python/problem_671.py) | Colouring a Loop | 946106780 | fixed-seam transfer matrices with Burnside over rotations | 3.92 |
| [672](python/problem_672.py) | One More One | 91627537 | periodic coefficient sums for the ceil(x/7) process | 0.39 |
| [673](python/problem_673.py) | Beds and Desks | 700325380 | alternating path/cycle components of two involutions, type factorials and internal symmetries | 0.20 |
| [674](python/problem_674.py) | Solving I-equations | 416678753 | hash-consed DAG, first-order unification with union-find and occurs check (embedded C++) | 26.31 |
| [675](python/problem_675.py) | 2^omega(n) | 416146418 | multiplicative update over prime exponents of factorials (embedded C) | 20.08 |
| [676](python/problem_676.py) | Matching Digits | 3562668074339584 | tight binary DP over digit-sum difference between bases | 0.19 |
| [677](python/problem_677.py) | Coloured Graphs | 984183023 | rooted coloured-tree DP with multiset equations and Otter dissimilarity correction, embedded C | 2.71 |
| [678](python/problem_678.py) | Fermat-like Equations | 1986065 | sum-of-two-squares formula for e=2, divisor enumeration for e=3, power-pair enumeration for e>=4, embedded C | 14.61 |
| [679](python/problem_679.py) | Freefarea | 644997092988678 | Aho-Corasick automaton with keyword mask DP | 0.29 |
| [680](python/problem_680.py) | Yarra Gnisrever | 563917241 | implicit treap of arithmetic-progression segments with lazy reversal, embedded C++ | 66.60 |
| [681](python/problem_681.py) | Maximal Area | 2611227421428 | Brahmagupta parametrisation with squarefree-kernel enumeration | 39.14 |
| [682](python/problem_682.py) | 5-Smooth Pairs | 290872710 | order-32 linear recurrence from diagonal extraction, Kitamasa exponentiation | 3.42 |
| [683](python/problem_683.py) | The Chase II | 2.38955315e11 | spectral hitting-time moments for the dice-difference walk on a cycle | 0.68 |
| [684](python/problem_684.py) | Inverse Digit Sum | 922058210 | closed form for S(k) summed over Fibonacci numbers | 0.23 |
| [685](python/problem_685.py) | Inverse Digit Sum II | 662878999 | digit-deficit unranking with zero-run skipping | 5.28 |
| [686](python/problem_686.py) | Powers of Two | 193060223 | fixed-point scan of fractional parts of j*log10(2) with certified margins, embedded C | 5.23 |
| [687](python/problem_687.py) | Shuffling Cards | 0.3285320869 | binomial moments via inclusion-exclusion over rank bonds, exact fractions | 0.67 |
| [688](python/problem_688.py) | Piles of Plates | 110941813 | summation swap over (k,m) with arithmetic-series inner sum, embedded C | 15.31 |
| [689](python/problem_689.py) | Binary Series | 0.56565454 | characteristic-function (Gil-Pelaez) integral, Simpson rule in embedded C | 14.90 |
| [690](python/problem_690.py) | Tom and Jerry | 415157690 | forest of lobsters counted by core path, Euler transform | 3.58 |
| [691](python/problem_691.py) | Long Substring with Many Repetitions | 11570761 | suffix automaton occurrence counts, embedded C | 4.22 |
| [692](python/problem_692.py) | Siegbert and Jo | 842043391019219959 | Zeckendorf smallest term with Fibonacci prefix-sum recursion | 0.20 |
| [693](python/problem_693.py) | Finite Sequence Generator | 699161 | alive-set simulation with plateau binary search on latest termination index, embedded C | 121.48 |
| [694](python/problem_694.py) | Cube-full Divisors | 1339784153569958487 | summation swap over cube-full d=x^3*y with y cube-free supported on x, embedded C | 3.23 |
| [695](python/problem_695.py) | Random Rectangles | 0.1017786859 | closed-form double integral after ordering points by coordinates | 0.27 |
| [696](python/problem_696.py) | Mahjong | 436944244 | subset-construction suit DP, polynomial interpolation in n, series log/exp | 10.79 |
| [697](python/problem_697.py) | Randomly Decaying Sequence | 4343871.06 | Gamma quantile for sum of exponentials | 7.43 |
| [698](python/problem_698.py) | 123 Numbers | 57808202 | multinomial counting by admissible digit counts and lexicographic unranking | 0.58 |
| [699](python/problem_699.py) | Triffle Numbers | 37010438774467572 | generation of sigma-supported prime factors with Pollard-Rho, embedded C | 3.81 |
| [700](python/problem_700.py) | Eulercoin | 1517926517777556 | record lows as semiconvergents of the continued fraction of C/M | 0.52 |
| [701](python/problem_701.py) | Expected largest black connected area in a random 7x7 grid | 13.51099836 | see docstring | — |
| [702](python/problem_702.py) | Sum of minimum jumping-flea times over upward triangles in a hexagon | 622305608172525546 | see docstring | — |
| [703](python/problem_703.py) | Count Boolean functions avoiding simultaneous truth on a shift-register orbit | 843437991 | see docstring | — |
| [704](python/problem_704.py) | Sum of the largest power-of-two exponents occurring in binomial rows | 501985601490518144 | see docstring | — |
| [705](python/problem_705.py) | Total inversion count over all divided sequences of the prime-digit string | 480440153 | see docstring | — |
| [706](python/problem_706.py) | Count digit strings whose number of substrings divisible by 3 is a multiple of 3 | 884837055 | see docstring | — |
| [707](python/problem_707.py) | Sum of numbers of solvable Lights Out states over Fibonacci heights | 652907799 | see docstring | — |
| [708](python/problem_708.py) | Sum of 2^(number of prime factors with multiplicity) up to 10^14 | 28874142998632109 | see docstring | — |
| [709](python/problem_709.py) | Number of even-bag packings, via Entringer numbers | 773479144 | see docstring | — |
| [710](python/problem_710.py) | First n > 42 for which the number of palindromic compositions of n containing a 2 is a multiple of a million | 1275000 | see docstring | — |
| [711](python/problem_711.py) | Sum of starting values for which the second player wins the binary blackboard game | 541510990 | see docstring | — |
| [712](python/problem_712.py) | Sum over pairs of total prime-exponent differences, modulo 1,000,000,007 | 413876461 | see docstring | — |
| [713](python/problem_713.py) | Sum over m of the fewest fuse-pair tests guaranteeing a working pair | 788626351539895 | see docstring | — |
| [714](python/problem_714.py) | Sum of smallest duodigit multiples up to 50000, in scientific notation | 2.452767775565e20 | see docstring | — |
| [715](python/problem_715.py) | Sextuplet norms: a summatory multiplicative function at 10^12 | 883188017 | see docstring | — |
| [716](python/problem_716.py) | Sum over all row/column orientations of the number of strongly connected components of a grid graph | 238948623 | see docstring | — |
| [717](python/problem_717.py) | Sum over odd primes of a doubly exponential modular expression | 1603036763131 | see docstring | — |
| [718](python/problem_718.py) | Sum of unreachable numbers for a three-generator semigroup, modulo 1,000,000,007 | 228579116 | see docstring | — |
| [719](python/problem_719.py) | Sum of S-numbers up to 10^12 | 128088830547982 | see docstring | — |
| [720](python/problem_720.py) | Rank of the first unpredictable permutation of size 2^25 | 688081048 | see docstring | — |
| [721](python/problem_721.py) | Sum of floors of high powers of ceil(sqrt(a)) + sqrt(a), modulo 999,999,937 | 700792959 | see docstring | — |
| [722](python/problem_722.py) | Evaluate a slowly converging divisor-sum series near q = 1 | 3.376792776502e132 | see docstring | — |
| [723](python/problem_723.py) | Sum over divisors of counts of Pythagorean lattice quadrilaterals | 1395793419248 | see docstring | — |
| [724](python/problem_724.py) | Expected package distance for randomly instructed drones | 18128250110 | see docstring | — |
| [725](python/problem_725.py) | Sum of digit-sum numbers with up to 2020 digits, modulo 10^16 | 4598797036650685 | see docstring | — |
| [726](python/problem_726.py) | Falling Bottles | 578040951 | label bottles by (x,y), x,y>=0, x+y<n | — |
| [727](python/problem_727.py) | Project Euler 727: Triangle of Circular Arcs | 3.64039141 | place the three centres in coordinates from their pairwise distances, locate the tangency points, and solve two-by-two linear systems for... | — |
| [728](python/problem_728.py) | Circle of Coins | 709874991 | F(n,k) = 2^rank of the circulant interval matrix over GF(2), and the rank is n - deg gcd(1+x+...+x^(k-1), x^n+1) | — |
| [729](python/problem_729.py) | Range of Periodic Sequence | 308896374.2502 | a cycle of exact period d is determined by the sign pattern of its points, an aperiodic binary necklace; there are 2^d-2 periodic points ... | — |
| [730](python/problem_730.py) | Shifted Pythagorean Triples | 1315965924 | for k=0 use Euclid's parametrisation | — |
| [731](python/problem_731.py) | Project Euler 731: A Stoneham Number | 6086371427 | only terms with 3^i below the digit position can matter | — |
| [732](python/problem_732.py) | Standing on the Shoulders of Trolls | 45609 | if trolls escape in some order, troll i can escape exactly when the total height of those who escaped before it is at most H(1-1/sqrt(2))... | — |
| [733](python/problem_733.py) | Ascending Subsequences | 574368578 | coordinate-compress the values and maintain Fenwick trees over value rank holding, for subsequence lengths 1..3, the count and the sum of... | — |
| [734](python/problem_734.py) | A Bit of Prime | 557988060 | with 20-bit masks, let f(m) be the number of primes up to n that are submasks of m (subset zeta transform of the prime indicator) | — |
| [735](python/problem_735.py) | Divisors of 2n^2 | 174848216767932 | swap the summation over divisors d | — |
| [736](python/problem_736.py) | Paths to Equality | 25332747903959376 | with R r-steps and S s-steps, writing alpha_b for the number of r-steps taken when b s-steps have already occurred gives closed forms for... | — |
| [737](python/problem_737.py) | Project Euler 737: Coin Loops | 757794899 | build the stack from the top down | — |
| [738](python/problem_738.py) | Counting Ordered Factorisations | 143091030 | strip the factors equal to 1 | — |
| [739](python/problem_739.py) | Summation of Summations | 711399016 | with r=n-1, the final value is sum_{t=1}^r T_t L_{t+1}, where L is the Lucas sequence and T_t = (t/r) C(2r-t-1, r-1) | — |
| [740](python/problem_740.py) | Secret Santa | 0.0189581208 | by symmetry the state is (c0,c1,c2), the numbers of remaining people with 0, 1 or 2 copies of their own name still in the hat; the number... | — |
| [741](python/problem_741.py) | Binary Grid Colouring | 602756858 | Burnside's lemma, g(n) = (I + T + 2R + 2V + 2D)/8, for the fixed-point counts of the identity, half-turn, quarter-turn, side reflection a... | — |
| [742](python/problem_742.py) | Minimum Area of a Convex Grid Polygon | 18397727 | in one quadrant the chain from the top edge to the side edge consists of edge vectors (p_i,-q_i) with p_i,q_i>0, distinct slopes q_i/p_i ... | — |
| [743](python/problem_743.py) | Window into a Matrix | 259158998 | column sums must be k-periodic with period sum k | — |
| [744](python/problem_744.py) | Project Euler 744: What? Where? When? | 0.0001999600 | if T is the number of questions needed for one side to reach n points and the red card sits in a uniform position, the game ends normally... | — |
| [745](python/problem_745.py) | Sum of Squares II | 94586478 | writing n = s d^2 with s squarefree, the largest square divisor is d^2 | — |
| [746](python/problem_746.py) | A Messy Dinner | 867150922 | inclusion-exclusion over the set of families forced to sit in a block of four consecutive seats | — |
| [747](python/problem_747.py) | Triangular Pizza | 681813395 | a sector between consecutive cuts is a triangle either when its endpoints lie on one side, or when it spans a vertex and the two endpoint... | — |
| [748](python/problem_748.py) | Upside Down Diophantine Equation | 276402862 | primitive solutions are x=qr, y=pr, z=pq where p^2+q^2=13r^2 with gcd(p,q)=1 | — |
| [749](python/problem_749.py) | Near Power Sums | 13459471903176422 | enumerate digit-count vectors (c_0,...,c_9) with total length at most 16 (about 7.7 million) | — |
| [750](python/problem_750.py) | Optimal Card Stacking | 160640 | let P(k) be the initial position of label k | — |
| [751](python/problem_751.py) | Project Euler 751: Concatenation Coincidence | 2.223561019313554106173177 | iterate the concatenation map in high-precision Decimal arithmetic | — |
| [752](python/problem_752.py) | Project Euler 752: Powers of 1 + sqrt(7) | 5610899769745488 | the norm of 1 + sqrt(7) is -6, so if gcd(x, 6) != 1 the required congruence is impossible and g(x) = 0 | — |
| [753](python/problem_753.py) | Project Euler 753: Fermat Equation | 4714126766770661630 | if p is congruent to 2 modulo 3, cubing is a bijection on the non-zero residues, so a solution exists exactly when a != -b, giving F(p) =... | — |
| [754](python/problem_754.py) | Project Euler 754: Product of Gauss Factorials | 785845900 | use Mobius inversion for the coprimality condition | — |
| [755](python/problem_755.py) | Project Euler 755: Not Zeckendorf | 2877071595975576960 | the required sum is exactly the number of subsets of the Fibonacci numbers (1, 2, 3, 5, ...) whose sum does not exceed the limit | — |
| [756](python/problem_756.py) | Project Euler 756: Approximating a Sum | 607238.610661 | for a fixed k, let c_k be the expected coefficient of f(k) in the approximating sum | — |
| [757](python/problem_757.py) | Project Euler 757: Stealthy Numbers | 75737353 | a stealthy number can be written as x(x+1)y(y+1) with x, y >= 1 | — |
| [758](python/problem_758.py) | Project Euler 758: Buckets of Water | 331196954 | for capacities a < b with gcd(a, b) = 1, write u = a^{-1} mod b and v = (ua - 1)/b | — |
| [759](python/problem_759.py) | Project Euler 759: A Squared Recurrence | 282771304 | induction on the recurrence shows f(n) = n * s_2(n), where s_2(n) is the binary digit sum (popcount) of n | — |
| [760](python/problem_760.py) | Project Euler 760: Sum over Bitwise Operators | 172747503 | bit by bit, the three operators contribute 0 for bits (0,0) and 2 for the other three combinations, so the summand is 2 * (k or (n-k)) | — |
| [761](python/problem_761.py) | Project Euler 761: Runner and Swimmer | 5.05505046 | by symmetry the extremal play is described by a single angle alpha, with critical speed V = sec(alpha): the swimmer first moves out to th... | — |
| [762](python/problem_762.py) | Project Euler 762: Amoebas in a 2D Grid | 285528863 | reverse the process column by column | — |
| [763](python/problem_763.py) | Project Euler 763: Amoebas in a 3D Grid | 798443574 | see docstring | — |
| [764](python/problem_764.py) | Project Euler 764: Asymmetric Diophantine Equation | 255228881 | writing the equation as (z - 4x)(z + 4x) = y^4 and using coprimality gives three parametrisations | — |
| [765](python/problem_765.py) | Project Euler 765: Trillionaire | 0.2429251641 | change to the risk-neutral measure Q under which each round is won with probability 1/2 | — |
| [766](python/problem_766.py) | Project Euler 766: Sliding Block Puzzle | 2613742 (unverified: board layout from statement image unconfirmed) | exhaustive breadth-first search over canonical states | — |
| [767](python/problem_767.py) | Project Euler 767: Window into a Matrix II | 783976175 | write n = qk | — |
| [768](python/problem_768.py) | Project Euler 768: Chandelier | 14655308696436060 | grouping the 360 positions by their residue modulo 12 splits them into 12 groups of 30 positions, each group being a scaled copy of the 3... | — |
| [769](python/problem_769.py) | Project Euler 769: Binary Quadratic Form | 14246712611506 | completing the square, with alpha = ((2x + 5y) + y sqrt(13)) / 2, the equation says Norm(alpha) = z^2 in Q(sqrt(13)) | — |
| [770](python/problem_770.py) | Project Euler 770: Delphi Flip | 127311223 | let v(t, g) be the guaranteed final multiplier with t takes and g gives remaining | — |
| [771](python/problem_771.py) | Project Euler 771: Pseudo-Geometric Sequences | 398803409 | every such sequence lies in a maximal chain obtained by extending it in both directions while the condition holds | — |
| [772](python/problem_772.py) | Project Euler 772: Balancing the Partition | 83985379 | the threshold is f(k) = 2 * lcm(1, ..., k) | — |
| [773](python/problem_773.py) | Project Euler 773: Roulette | 556206950 | write P for the product of the first k primes ending in 7 | — |
| [774](python/problem_774.py) | Project Euler 774: Conjunctive Sequences | 459155763 | let D(l, b, L, R) count such sequences of length l with terms at most b and boundary conditions L, R on the first and last terms, where a... | — |
| [775](python/problem_775.py) | Project Euler 775: Saving Paper | 946791106 | the saving for n cubes is 6n - S(n), where S(n) is the minimum surface area of a polycube of n cubes | — |
| [776](python/problem_776.py) | Digit-sum division sum | 9.627509725002e33 | digit DP over the decimal digits of N grouping numbers by digit sum s, accumulating exact count and exact sum of the numbers in each group | — |
| [777](python/problem_777.py) | Sum over Lissajous curve self-crossings | 2.533018434e23 | for coprime a, b the crossing sum is d(a, b) = 2ab - 3(a+b)/2 if 10 does not divide ab, d(a, b) = (2ab - 3a - 3b + 4)/4 if 10 divides ab ... | — |
| [778](python/problem_778.py) | Freshman's product sum over digitwise products | 146133880 | decimal positions are independent | — |
| [779](python/problem_779.py) | Average of a smallest-prime-factor exponent function | 0.547326103833 | the density of integers whose smallest prime factor is p and in which p occurs with exponent a is D(p) * (1/p^a - 1/p^(a+1)), where D(p) ... | — |
| [780](python/problem_780.py) | Tilings of rectangular tori by unit equilateral triangles | 613979935 | write n = 2m (odd n is impossible, by area/determinant considerations below) and h = sqrt(3)/2 | — |
| [781](python/problem_781.py) | Counting Feynman diagrams | 162450870 | label the n degree-3 vertices and add a special element s for the two degree-1 vertices | — |
| [782](python/problem_782.py) | Distinct rows and columns: minimum complexity by number of ones | 318313204 | complexity 1 occurs only for k = 0 and k = n^2 | — |
| [783](python/problem_783.py) | Expected sum of squared black-ball removals from an urn | 136666597 | track the first two moments of X_t, the number of black balls in the urn just before the removal on turn t | — |
| [784](python/problem_784.py) | Sum over reciprocal pairs | 5833303012576429231 | if r is the common inverse residue, write d = p - r | — |
| [785](python/problem_785.py) | Primitive solutions of a symmetric Diophantine equation | 29526986315080920 | with a = y-x, b = z-y, s = x+y+z the equation becomes 64(a^2+ab+b^2) = 19 s^2, so s = 8t and (a/t, b/t) is a rational point on A^2+AB+B^2... | — |
| [786](python/problem_786.py) | Billiard traces in a quadrilateral returning to a corner | 45594532839912702 | place the quadrilateral at A=(0,0), B=(1,0), C=(1,sqrt(3)), D=(-1/2,sqrt(3)/2), and use coordinates in the basis e1=(1,0), e2=(1/2,sqrt(3... | — |
| [787](python/problem_787.py) | Bézout's game: counting winning positions | 202642367520564145 | a move from (a, b) goes to a Farey neighbour (a', b') with /b a' - a b'/ = 1, a' <= a, b' <= b (or wins at once if a = 1 or b = 1) | — |
| [788](python/problem_788.py) | Counting dominating numbers | 471745499 | count by number of digits L and by the dominating digit d, which occurs m > L/2 times (so d is unique) | — |
| [789](python/problem_789.py) | Minimal pairing modulo a prime | 13431419535872807040 | compare an arbitrary pairing M with the inverse pairing I (pairs {a, a^{-1}}, plus the special pair {1, -1}) | — |
| [790](python/problem_790.py) | Clock grid after many rectangular hour increments | 16585056588495119 | sweep a vertical line over the rectangle x-boundaries | — |
| [791](python/problem_791.py) | Sum over quadruples whose average is twice their variance | 404890862 | for a <= b <= c <= d with sum s, average = 2 * variance is s^2 + 2s = 4(a^2 + b^2 + c^2 + d^2) | — |
| [792](python/problem_792.py) | 2-adic valuation of a central-binomial partial sum | 2500500025183626 | put b_k = (-2)^k * C(2k, k), so 3*S(n) + 4 = 1 + 3*sum_{k<=n} b_k | — |
| [793](python/problem_793.py) | Median of pairwise products of a pseudorandom sequence | 475808650131120 | generate and sort the sequence | — |
| [794](python/problem_794.py) | Seventeen points in successively refined intervals | 8.146681749623 | at step n each of x_1..x_n lies in a distinct bin [k/n, (k+1)/n) | — |
| [795](python/problem_795.py) | Alternating gcd sum | 955892601606483 | write gcd(n, i^2) = sum_{d / n, d / i^2} phi(d) | — |
| [796](python/problem_796.py) | Expected draws to see every suit, rank and deck design | 43.20649061 | E[T] = sum_{t>=0} P(T > t), and inclusion-exclusion over the sets of missing suits (a of 4), ranks (b of 13) and deck designs (c of 10) | — |
| [797](python/problem_797.py) | Sum of cyclogenic polynomials evaluated at 2 | 47722272 | a monic divisor of x^n - 1 is a product of distinct cyclotomic factors Phi_d(x) for d / n, and it is n-cyclogenic iff the lcm of the indi... | — |
| [798](python/problem_798.py) | Card stacking game: counting losing initial positions | 132996198 | the suits are independent piles, so we need the Grundy number of one suit | — |
| [799](python/problem_799.py) | Pentagonal number with over 100 representations as a sum of two | 1096910149053902 | with x = 6N-1, u = 6a-1, v = 6b-1, the equation P_N = P_a + P_b becomes u^2 + v^2 = x^2 + 1 with u, v = 5 (mod 6) | — |
| [800](python/problem_800.py) | Counting hybrid integers p^q q^p | 1412403576 | p^q q^p <= N iff q ln p + p ln q <= ln N | — |
| [801](python/problem_801.py) | Project Euler 801: sum over a prime interval of counts of x^y = y^x (mod p) | 638129754 | pairs both divisible by p contribute (p-1)^2 | — |
| [802](python/problem_802.py) | Project Euler 802: sum of x-coordinates of periodic points of a quadratic map | 973873727 | for z -> z^2 - z + i*pi, the roots of f^(n)(z) = z sum to 2 (n = 1) and 2^(n-1) (n >= 2) | — |
| [803](python/problem_803.py) | Project Euler 803: first occurrence of a word in a Rand48 letter stream | 9300900470636 | recover the unique 48-bit state producing each nine-letter word | — |
| [804](python/problem_804.py) | Project Euler 804: lattice points under a binary quadratic form | 4921370551019052 | T(N) counts nonzero (x, y) with x^2 + xy + 41y^2 <= N | — |
| [805](python/problem_805.py) | Project Euler 805: smallest integers whose digit rotation is a cube ratio | 119719335 | for r = (u/v)^3 write a = u^3, b = v^3, D = 10b - a | — |
| [806](python/problem_806.py) | Project Euler 806: Nim-losing positions along the optimal Hanoi path | 94394343 | by time-reversal symmetry f(n) = k(2^n - 1)/2 where k counts positions whose peg counts (a, b, c) satisfy a xor b xor c = 0 | — |
| [807](python/problem_807.py) | Project Euler 807: probability that two random rope loops separate | 0.1091523673 | track the relative angular offset r in [0, 1] of the two loops and an integer linking count s | — |
| [808](python/problem_808.py) | Project Euler 808: sum of the first fifty reversible prime squares | 3807504276997394 | sieve primes up to 5*10^7 with NumPy, square them, reverse the decimal digits vectorially, and keep squares whose reverse is again the sq... | — |
| [809](python/problem_809.py) | Project Euler 809: a rational recurrence that produces a power tower | 75353432948733 | writing L_k(m) = f(m + 1/k), the recurrence gives L_k(m) = L_{k-1}(L_k(m - 1)) for k > 2, with L_2(m) = m + 2 | — |
| [810](python/problem_810.py) | Project Euler 810: the five-millionth XOR-prime | 124136381 | XOR-primes are irreducible polynomials over GF(2) written in binary | — |
| [811](python/problem_811.py) | Project Euler 811: a bitwise recursion evaluated at a huge sparse index | 327287526 | A(n) depends only on the zero gaps between the 1-bits of n, read from the top: if the gaps (including trailing zeros last) are g_1, g_2, ... | — |
| [812](python/problem_812.py) | Project Euler 812: counting dynamical polynomials by degree | 986262698 | roots are 2cos(2*pi*k/m), grouped into irreducible factors of degree phi(m)/2 (degree 1 for m = 1, 2) | — |
| [813](python/problem_813.py) | Project Euler 813: a huge XOR-power modulo a prime | 14063639 | 11 is x^3 + x + 1 over GF(2) and the exponent is 8^12 * 12^8 = 2^52 * 3^8 | — |
| [814](python/problem_814.py) | Project Euler 814: looking directions with exactly half the people screaming | 307159326 | pair opposite people into 2n columns of two rows; the wrap between the last and first column is twisted | — |
| [815](python/problem_815.py) | Project Euler 815: expected maximum number of open piles in a card process | 54.12691621 | E[max] = sum_{k>=1} Prob(max >= k) | — |
| [816](python/problem_816.py) | Project Euler 816: shortest distance among two million pseudorandom points | 20.880613018 | sort the points by x | — |
| [817](python/problem_817.py) | Project Euler 817: smallest square whose base-p expansion contains a digit | 93158936107011 | for digit a = p - d with p = 10^9 + 7, if a is a quadratic residue mod p (p = 3 mod 4, so the root is a^((p+1)/4)) the least root gives t... | — |
| [818](python/problem_818.py) | Project Euler 818: fourth moment of the number of SETs in a 12-card hand | 11871909492066000 | cards are points of F_3^4 and SETs are its 1080 affine lines | — |
| [819](python/problem_819.py) | Project Euler 819: expected absorption time of iterative sampling | 1995.975556 | run the process backwards: with k distinct ancestors, the next ancestor count is the number of distinct labels in k uniform draws from n ... | — |
| [820](python/problem_820.py) | Project Euler 820: sum of the n-th decimal digits of reciprocals | 44967734 | the n-th digit of 1/k is floor(10 * (10^(n-1) mod k) / k) | — |
| [821](python/problem_821.py) | Project Euler 821: largest covered part of [1, n] by a 123-separable set | 9219661511328178 | split integers by their part coprime to 6; in each component {m 2^a 3^b} choosing a base covers the tromino {(a,b), (a+1,b), (a,b+1)} and... | — |
| [822](python/problem_822.py) | Project Euler 822: repeatedly squaring the smallest list entry | 950591530 | entries are b^(2^t); track them by log-value in a heap and simulate until the smallest entry's square reaches the current maximum | — |
| [823](python/problem_823.py) | Project Euler 823: factor shuffle after an enormous number of rounds | 865849519 | each number is a pile of prime factors in increasing order; a round removes the first factor of every pile, sorts the removed factors and... | — |
| [824](python/problem_824.py) | Project Euler 824: non-attacking sliders on a cylindrical board | 26532152736197 | Lagrange inversion on the independence polynomial of a cycle gives L(N, K) = sum_j (-1)^(Nj) C(N, j) c(N(N-2j), K-Nj), where c(m, k) = (m... | — |
| [825](python/problem_825.py) | Project Euler 825: chasing game on a circular track, summed to 10^14 | 32.34481054 | eliminating the distance states of the game shows S(n) = a_n / b_n where a_n = 3a_{n-1} + 3a_{n-2} - a_{n-3} and b_n = 8b_{n-1} - 18b_{n-... | — |
| [826](python/problem_826.py) | Birds on a wire: average expected painted length over odd primes below 10^6 | 0.3889014797 | order the birds and look at the n+1 spacings (including the two end spacings), which are exchangeable with a Dirichlet(1,...,1) law | — |
| [827](python/problem_827.py) | Smallest integer occurring in exactly a given number of Pythagorean triples | 397289979 | see docstring | — |
| [828](python/problem_828.py) | Numbers challenge: cheapest subset reaching each target | 148693670 | see docstring | — |
| [829](python/problem_829.py) | Smallest integer with the same factor-tree shape as n!!, summed | 41768797657018024 | see docstring (unverified: script OOM-killed on rerun 2026-12-23; answer from prototype runs) | — |
| [830](python/problem_830.py) | A binomial-weighted power sum at a huge index, modulo prime cubes | 254179446930484376 | see docstring | — |
| [831](python/problem_831.py) | Leading base-7 digits of a triple binomial sum | 5226432553 | see docstring | — |
| [832](python/problem_832.py) | Sum of the numbers written by a greedy xor mex process | 552839586 | see docstring | — |
| [833](python/problem_833.py) | Products of two triangular numbers that are perfect squares | 43884302 | see docstring | — |
| [834](python/problem_834.py) | Divisibility indices in an add-and-divide sequence, summed over n | 1254404167198752370 | see docstring | — |
| [835](python/problem_835.py) | Perimeters of Pythagorean triangles with two consecutive sides | 1050923942 | see docstring | — |
| [836](python/problem_836.py) | A bold proposition: concatenate the initial letters of the bolded words | aprilfoolsjoke | the statement asks for the concatenation of the first letters of each bolded word, in order | — |
| [837](python/problem_837.py) | Amidakuji arrangements returning three objects to their start | 428074856 | see docstring | — |
| [838](python/problem_838.py) | Smallest integer sharing a factor with every number up to 10^6 ending in 3 | 250591.442792 | see docstring | — |
| [839](python/problem_839.py) | Steps to sort beans into nondecreasing bowls by moving one bean right | 150893234438294408 | see docstring | — |
| [840](python/problem_840.py) | Partition weights from the arithmetic derivative | 194396971 | see docstring | — |
| [841](python/problem_841.py) | Shaded area of regular star polygons with Fibonacci parameters | 381.7860132854 | see docstring | — |
| [842](python/problem_842.py) | Self-intersections summed over all star polygons on n points | 885226002 | see docstring | — |
| [843](python/problem_843.py) | Possible eventual periods of the neighbour-difference circle map | 2816775424692 | see docstring | — |
| [844](python/problem_844.py) | Distinct k-Markov numbers summed over an enormous range of k | 101805206 | see docstring | — |
| [845](python/problem_845.py) | Prime digit sum: find the 10^16-th positive integer with prime digit sum | 45009328011709400 | digit DP | — |
| [846](python/problem_846.py) | Magic bracelets: cycles in a graph defined by x^2 + 1 products | 9851175623 | see docstring | — |
| [847](python/problem_847.py) | Worst-case questions to find a magic bean on three plates | 381868244 | see docstring | — |
| [848](python/problem_848.py) | Optimal guessing race between two secret numbers | 188.45503259 | see docstring | — |
| [849](python/problem_849.py) | Possible final score multisets in a double round-robin tournament | 936203459 | see docstring | — |
| [850](python/problem_850.py) | Fractional parts of powers, summed over odd exponents | 878255725 | see docstring | — |
| [851](python/problem_851.py) | Project Euler 851: SOP and POS | 726358482 | for one coordinate the generating function is 2*sum sigma_1(m)q^m, so R_n is a coefficient of its n-th power, a quasimodular form | — |
| [852](python/problem_852.py) | Project Euler 852: Coins in a Box | 130.313496 | with f fair and u unfair coins left, the value splits into an optimal-stopping value U(f/(f+u)) for the current coin plus the expected va... | — |
| [853](python/problem_853.py) | Project Euler 853: Pisano Periods 1 | 44511058204 | pi(n) divides 120 iff F_120=0 and F_121=1 modulo n, i.e | — |
| [854](python/problem_854.py) | Project Euler 854: Pisano Periods 2 | 29894398 | pi(n)/p iff n/G_p=gcd(F_p,F_(p+1)-1), so the largest n with pi(n)=p is G_p when pi(G_p)=p and 1 otherwise | — |
| [855](python/problem_855.py) | Project Euler 855: Delphi Paper | 6.8827571976e-57 | for one dimension with remaining counts r_i, optimal play gives prod(r_i!)/(sum r_i)!: Alex equalises x_i*V(r-e_i), and the factorial rat... | — |
| [856](python/problem_856.py) | Project Euler 856: Waiting for a Pair | 17.09661501 | by symmetry the state is the numbers of ranks with 0..4 cards left plus the remaining count of the previous rank | — |
| [857](python/problem_857.py) | Project Euler 857: Beautiful Graphs | 966332096 | green/brown edges must form disjoint cliques (a neutral path plus a red/blue edge would make a cycle with only one of red/blue), blocks h... | — |
| [858](python/problem_858.py) | Project Euler 858: LCM | 973077199 | split each integer into its 23-smooth part and at most one prime factor above 23 (two such primes, or a square, would exceed 800) | — |
| [859](python/problem_859.py) | Project Euler 859: Cookie Game | 1527162658488196 | a pile is a partizan component with Odd as Left | — |
| [860](python/problem_860.py) | Project Euler 860: Gold and Silver Coin Game | 958666903 | a stack is a partizan component | — |
| [861](python/problem_861.py) | Project Euler 861: Products of Bi-Unitary Divisors | 672623540591 | for n=prod p^e, a divisor is bi-unitary iff no exponent equals e/2 for even e | — |
| [862](python/problem_862.py) | Project Euler 862: Larger Digit Permutation | 6111397420935766740 | for a fixed digit multiset with M valid permutations, the values of T over those permutations are 0,1,...,M-1 in some order, contributing... | — |
| [863](python/problem_863.py) | Project Euler 863: Different Dice | 3862.871397 | with r leftover outcomes, rolling a d-sided die (d=5 or 6) stops with probability 1-(dr mod k)/(dr) and otherwise continues from remainde... | — |
| [864](python/problem_864.py) | Project Euler 864: Square + 1 = Squarefree | 110572936177 | inclusion-exclusion gives sum_d mu(d) #{x: d^2 / x^2+1} | — |
| [865](python/problem_865.py) | Project Euler 865: Triplicate Numbers | 761181918 | deleting three equal adjacent digits is the word problem in the free product of ten copies of Z/3 | — |
| [866](python/problem_866.py) | Project Euler 866: Tidying Up B | 492401720 | condition on the last piece placed in an interval of length n | — |
| [867](python/problem_867.py) | Project Euler 867: Tiling Dodecagon | 870557257 | only triangles, squares, hexagons and dodecagons can occur | — |
| [868](python/problem_868.py) | Project Euler 868: Belfry Maths | 3832914911887589 | Steinhaus-Johnson-Trotter recursion: remove the largest letter, rank the rest recursively to get the block index, and within the block th... | — |
| [869](python/problem_869.py) | Project Euler 869: Prime Guessing | 14.97696693 | feedback reveals each bit, so at depth i the player knows the lower i bits and that the prime is at least 2^i; guessing the majority next... | — |
| [870](python/problem_870.py) | Project Euler 870: Stone Game IV | 229.9129353234 | the losing pile sizes for ratio r are generated by H_1=1, H_(j+1)=H_j+H_l where l is the smallest index with r*H_l>=H_j (verified against... | — |
| [871](python/problem_871.py) | Project Euler 871: Drifting Subsets | 2848790 | A is drifting iff f is injective on A and A is disjoint from f(A) | — |
| [872](python/problem_872.py) | Project Euler 872: Recursive Tree | 2903144925319290239 | induction on the construction shows the parent of k in T_n is k plus the largest power of two not exceeding n-k: at birth node t adopts e... | — |
| [873](python/problem_873.py) | Project Euler 873: Words with Gaps | 735131856 | choose the A/B run structure (s A-runs, t B-runs, /s-t/<=1) in binom(p-1,s-1)binom(q-1,t-1) ways, then distribute the C's into the p+q+1 ... | — |
| [874](python/problem_874.py) | Project Euler 874: Maximal Prime Score | 4992775389 | start from all entries equal to k-1 and reduce entries by a total of D, where D must be congruent to -n modulo k | — |
| [875](python/problem_875.py) | Project Euler 875: Quadruple Congruence | 79645946 | q(n) is multiplicative by the Chinese remainder theorem | — |
| [876](python/problem_876.py) | Sum over k of triplet-trick distances F(6^k, 10^k) | 457019806569269 | the quantity Q = a^2+b^2+c^2-2ab-2bc-2ca is invariant under the three operations (replacing a by 2(b+c)-a preserves (a-b-c)^2-4bc, etc.) | — |
| [877](python/problem_877.py) | XOR-product quadratic equation; XOR of the larger roots up to 10^18 | 336785000760344621 | work in GF(2)[x], where the XOR-product is polynomial multiplication | — |
| [878](python/problem_878.py) | Count XOR-product equation solutions with k <= 10^6, b <= 10^17 | 23707109 | in GF(2)[x] the equation is a^2 + xab + b^2 = k | — |
| [879](python/problem_879.py) | Count touch-screen passwords on a 4x4 grid of spots | 4350069824940 | a password is exactly a sequence of distinct spots in which every intermediate spot lying on the segment between two consecutive spots ha... | — |
| [880](python/problem_880.py) | Sum of /x/+/y/ over nested radical pairs with /y/ <= 10^15 | 522095328 | write alpha = A+B+C with A,B,C the real cube roots of integers a,b,c, so alpha^2 is the sum of the two cube roots | — |
| [881](python/problem_881.py) | Smallest n whose divisor graph has a level of size at least 10^4 | 205702861096933200 | if n = prod p_i^{e_i}, divisors at distance d from n are those obtained by removing prime factors with total exponent d, so the level siz... | — |
| [882](python/problem_882.py) | Passes needed in the binary-deletion game up to 10^5 | 15800662276 | a pile is a binary string (leading zeros stripped) | — |
| [883](python/problem_883.py) | Count remarkable triangles with inradius at most 10^6 | 14854003484704 | use Eisenstein integers for the triangular lattice, zeta = exp(i*pi/3) | — |
| [884](python/problem_884.py) | Sum of greedy cube-subtraction step counts below 10^17 | 1105985795684653500 | let F(N) = sum_{n<N} D(n), so the answer is F(10^17) | — |
| [885](python/problem_885.py) | Sum of digit-sorted values over all numbers with at most 18 digits | 827850196 | group numbers by the multiset of their non-zero digits, with counts c_1..c_9 and m = sum c_i | — |
| [886](python/problem_886.py) | Count coprime permutations of 2..34 modulo 83456729 | 5570163 | there are 17 even and 16 odd numbers, and no two evens can be adjacent (they share the factor 2), so evens and odds must alternate, start... | — |
| [887](python/problem_887.py) | Sum of depth-constrained searching costs | 39896187138661622 | let F_d(h) be the largest range size that can be searched in h questions when the target x may be queried only at depth at most x+d | — |
| [888](python/problem_888.py) | Losing positions in a pile-splitting game | 227429102 | let g(n) be the Grundy value of a pile of n stones; g(n) is the mex of g(n-1), g(n-2), g(n-4), g(n-9) and all g(a) xor g(n-a) for 1<=a<n | — |
| [889](python/problem_889.py) | Blancmange-function values at rational points, modulo a prime | 424315113 | let D = 2^k+1 and A = (2^t+1)^r, so the point is x = A/D | — |
| [890](python/problem_890.py) | Binary partitions of 7^777 modulo 10^9+7 | 820442179 | let p(n) be the number of partitions of n into powers of two, and let S_k be its k-fold prefix sum (S_0=p, S_{k+1}(m)=sum_{j<=m} S_k(j)) | — |
| [891](python/problem_891.py) | Count ambiguous moments of a clock with identical hands | 1541414 | measure time by u = t/12 in [0,1), t in hours | — |
| [892](python/problem_892.py) | Sum of black/white face imbalances over non-crossing chord cuttings | 469137427 | fix a boundary arc and colour its face black | — |
| [893](python/problem_893.py) | Sum of minimum matchstick costs M(n) for n = 1..10^6 | 26688208 | digit costs are 6,2,5,5,4,5,6,3,7,6 for 0..9 and each operator costs 2 | — |
| [894](python/problem_894.py) | Total area of the curvilinear triangular gaps in a spiral of circles | 0.7718678168 | write the similarity taking C_k to C_{k+1} as multiplication by s*e^{i*theta} with 0<s<1 | — |
| [895](python/problem_895.py) | Fair and balanced three-stack coin arrangements | 670785433 | a stack is a Blue-Red Hackenbush stalk | — |
| [896](python/problem_896.py) | 36th divisible range of length 36 | 274229635640 | a range [s, s+35] is divisible iff positions 1..36 can be matched to distinct offsets 0..35 with n / s+offset | — |
| [897](python/problem_897.py) | Largest area of a 101-gon inside x^4 <= y <= 1, to 9 decimals | 1.599827123 | the region is convex with a flat top edge and lower boundary y=x^4 | — |
| [898](python/problem_898.py) | Optimal guessing probability with 51 students of known lie rates | 0.9861343531 | by Bayes, the optimal guess is determined by the sign of the log-likelihood ratio sum | — |
| [899](python/problem_899.py) | Count losing two-pile positions with piles up to 7^17 | 10784223938983273 | with piles a <= b, a move takes a stones in total and cannot empty a pile; writing y for the number taken from the b-pile (1 <= y <= a, y... | — |
| [900](python/problem_900.py) | Sum of minimal losing offsets t(n) for n up to 2^10000, modulo a prime | 646900900 | first, the outcome of a position depends only on the number of piles p, the minimum pile m and the total T | — |
| [901](python/problem_901.py) | Minimal expected time to find exponentially distributed groundwater by repeated drilling | 2.364497769 | For depths d_i with gaps g_i, expected cost is sum d_i exp(-d_{i-1}); stationarity gives d_{i+1}=exp(g_i) | — |
| [902](python/problem_902.py) | Sum of lexicographic ranks of powers of a specific permutation with cycle lengths 1..m, for m=100 | 343557869 | Rank-1 is a weighted inversion count over position pairs | — |
| [903](python/problem_903.py) | Sum over all permutations and all their powers of the lexicographic rank | 128553191 | Write rank-1 as a weighted inversion count | — |
| [904](python/problem_904.py) | Sum over cube-root angles of perimeters of integer right triangles whose median angle is closest to the tar... | 880652522278760 | The median angle theta satisfies tan(theta)=3ab/(2c^2), so for a target angle the leg ratio is determined; with Euclid parameters p/q thi... | — |
| [905](python/problem_905.py) | Turns until an epistemologist knows their hat number when one number is the sum of the other two | 70228218 | Let D(T) be the death round of a triple | — |
| [906](python/problem_906.py) | Probability that three random preference orders have a Condorcet winner among n options | 0.0195868911 | By symmetry and representing preferences by independent uniform scores, integrating out one score reduces the probability to a two-dimens... | — |
| [907](python/problem_907.py) | Number of towers using all n cups with nesting, base-to-base and rim-to-rim stacking, for n=10^7 | 196808901 | A tower is a directed Hamiltonian path on cups 1..n where adjacent cups differ by 1 (nesting, same orientation, direction forced) or 2 (b... | — |
| [908](python/problem_908.py) | Number of clock sequences with period at most 10^4, modulo 1111211113 | 451822602 | A periodic sequence with period-block sum A and prefix-sum set P modulo A is a clock sequence iff P contains every triangular-number resi... | — |
| [909](python/problem_909.py) | Last nine digits of a nested S/Z/A combinator expression applied to successor and zero | 399885292 | Church numerals C_m satisfy C_m(g)=g^m | — |
| [910](python/problem_910.py) | Last nine digits of F(12,345678,9012345,678,90) for nested S/Z/A combinator expressions | 547480666 | D_i = S^i(S) has numeral-transform phi_i(m)=m^i(m+1) | — |
| [911](python/problem_911.py) | Geometric mean of the Khinchin-type limits for scaled Fredholm-type numbers rho_n, n=0..50 | 5679.934966 | Writing 2^(m-1) <= n < 2^m and e = 2^m-n, the continued-fraction partial quotients of rho_n take only the values 1, 2^e-2, 2^e-1, 2^e and... | — |
| [912](python/problem_912.py) | Sum of squares of indices n up to 10^16 whose n-th integer without three consecutive binary ones is odd | 674045136 | Find the bound B=s_N by binary search with an automaton count, then dynamic-program over the bits of B maintaining count, sum of ranks an... | — |
| [913](python/problem_913.py) | Sum of minimal swap counts transforming row-major to column-major matrices of sizes n^4 by m^4, 2<=n<=m<=100 | 2101925115560555020 | The transpose permutation acts as multiplication by n modulo nm-1 (plus a fixed point), so its cycle count is 1 + sum_{d/nm-1} phi(d)/ord... | — |
| [914](python/problem_914.py) | Largest inradius of a primitive Pythagorean triangle fitting strictly inside a circle of radius 10^18 | 414213562371805310 | With Euclid parameters p>q, the inradius is q(p-q) and the hypotenuse is p^2+q^2<2R | — |
| [915](python/problem_915.py) | Sum over a,b<=10^8 of gcd(s(s(a)),s(s(b))) for s(1)=1, s(n+1)=(s(n)-1)^3+2, modulo 123456789 | 55601924 | Since s(m+k) is congruent to s(k) modulo s(m), gcd(s(m),s(n))=s(gcd(m,n)), so the summand depends only on d=gcd(a,b) through V_d=s(s(d)) | — |
| [916](python/problem_916.py) | Permutations of 2n elements with longest increasing subsequence at most n+1 and longest decreasing subseque... | 877789135 | By Robinson-Schensted, the shape has at most two rows and first row at most n+1, so only shapes (n,n) and (n+1,n-1) occur; the count is t... | — |
| [917](python/problem_917.py) | Minimum right/down path sum in a 10^7 by 10^7 additive matrix | 9986212680734636 | With M(i,j)=a(i)+b(j), restrict path turns to candidate rows and columns, namely indices where a (resp | — |
| [918](python/problem_918.py) | Sum of a recursively defined sequence up to 10^12 | -6999033352333308 | The even/odd recurrences give S(2n)=4-a_n and S(2n+1)=4-3a_{n+1}; compute the pair (a_n, a_{n+1}) by halving n recursively | — |
| [919](python/problem_919.py) | Sum of perimeters of fortunate triangles up to perimeter 10^7 | 134222859969633 | The orthocentre condition is equivalent to some angle having /cos/ = 1/4, i.e | — |
| [920](python/problem_920.py) | Sum of minimal tau numbers not exceeding 10^16 | 1154027691000533893 | For each k up to the maximum divisor count below 10^16, which is 41472 (found by searching nonincreasing exponent patterns), write k as a... | — |
| [921](python/problem_921.py) | Sum of p^5+q^5 over Fibonacci indices for a golden-ratio recurrence | 378401935 | Writing a_n = (p_n sqrt(5)+1)/q_n, one finds q_n + p_n sqrt(5) = (2+sqrt(5))^{5^n} | — |
| [922](python/problem_922.py) | Count ordered tuples of staircases won by Right in the any-length move game | 858945298 | A staircase (a,b,k) has combinatorial-game value (b-a) plus the nimber *(k-1) (verified against brute-force play for small parameters and... | — |
| [923](python/problem_923.py) | Count ordered tuples of staircases won by Right in the one-step move game | 740759929 | For a staircase, let alpha (resp | — |
| [924](python/problem_924.py) | Sum of next digit permutations of a doubly exponential sequence | 811141860 | Write B(a_n) = a_n + d_n | — |
| [925](python/problem_925.py) | Sum of next digit permutations of squares up to (10^16)^2 | 400034379 | Write B(n^2)=n^2+d(n) and split n=m*10^t with 10 not dividing m | — |
| [926](python/problem_926.py) | Total roundness of 10,000,000! over all bases | 40410219 | Roundness in base b is the exponent of b dividing n, so summing over bases counts, for each e>=1, the integers b>=2 with b^e dividing n | — |
| [927](python/problem_927.py) | Sum of integers dividing some term of every prime-ary tree count | 207282955 | Modulo m the count satisfies x -> 1+x^ell starting from 1, and m is good iff this hits 0 for every prime ell | — |
| [928](python/problem_928.py) | Hands whose hand score equals their cribbage score | 81108001093 | Split the ranks into 1-6 and 7-13 and enumerate the count vector (c_r in 0..4) of each half, weighted by prod C(4,c_r) | — |
| [929](python/problem_929.py) | Compositions of 10^5 in which every run has odd length | 57322484 | A run of value v has generating function R_v=x^v/(1-x^{2v}) | — |
| [930](python/problem_930.py) | Sum of expected gathering times for balls on a cycle of bowls | 1.345679959251e12 | Fourier expansion of the hitting-time equation on the labelled-ball state space gives F(n,m) as a sum over frequency vectors k in Z_n^m w... | — |
| [931](python/problem_931.py) | Sum over n<=10^12 of totient-graph weights of divisor lattices | 128856311 | If n has prime factorisation with exponents e_p, summing the edge weights over the divisor graph gives t(n) as a sum over p and 1<=e<=e_p... | — |
| [932](python/problem_932.py) | Sum of all concatenation numbers ab = (a+b)^2 with at most 16 digits | 72673459417881349 | If b has d digits and s = a+b, then b = s(10^d-s)/(10^d-1), so 10^d-1 divides s(s-1) | — |
| [933](python/problem_933.py) | Sum over rectangle sizes of the number of winning first paper cuts | 5707485980743099 | Grundy numbers G(w,h) stabilise in h for fixed w: writing a cut value through d_{a,b}(t)=G(a,t)^G(b,t) for a+b=w, the move set is {d(y)^d... | — |
| [934](python/problem_934.py) | Sum of unlucky primes u(n) for n up to 10^17 | 292137809490441370 | u(n)>=K exactly when n mod p is a multiple of 7 for every prime p<K | — |
| [935](python/problem_935.py) | Rolling Square | 759908921637225 | Put L = 1/b and look at the square when it is flush with a wall | — |
| [936](python/problem_936.py) | Count unlabelled peerless trees (no edge joining equal degrees) up to 50 vertices | 12144907797522336 | Count parent-rooted trees by root degree and size | — |
| [937](python/problem_937.py) | Sum of factorials lying in one part of an equiproduct partition of Z[sqrt(-2)] | 792169346 | Writing s(z)=+1 on A and -1 on B, the pair condition gives, for the prime-factor exponent vector e of z, s(e)=(-1)^(number of odd coordin... | — |
| [938](python/problem_938.py) | Probability that black cards are the colour remaining from a deck process | 0.2928967987 | Ignoring black-black draws, which change nothing, red decreases by two with weight r-1 and black decreases by one with weight 2b | — |
| [939](python/problem_939.py) | Count partisan Nim settings with at most 5000 stones where A wins whoever starts | 246776732 | A pile of size x is an all-small component of atomic weight x-1 (negated on B's side) | — |
| [940](python/problem_940.py) | Sum a two-dimensional recurrence at Fibonacci indices, modulo 1123581313 | 969134784 | The defining relations imply every row satisfies x[n+2]=x[n+1]+3x[n], while the first two entries of successive rows satisfy a fixed 2x2 ... | — |
| [941](python/problem_941.py) | de Bruijn's Combination Lock | 1068765750 | C(10,12) is the FKM concatenation of the Lyndon words whose length divides 12, in lexicographic order | — |
| [942](python/problem_942.py) | Minimal square root of q=74207281 modulo the Mersenne prime 2^q-1 | 557539756 | Let s=2^((q+1)/2) mod p, a primitive q-th root of unity | — |
| [943](python/problem_943.py) | Self Describing Sequences | 1038733707 | Group the runs of the sequence hierarchically: a level-1 block is a group of s runs each of length v, with run values alternating from a ... | — |
| [944](python/problem_944.py) | Sum, over all subsets of [10^14], of the sum of element divisors, modulo 1234567891 | 1228599511 | x contributes to exactly those subsets containing x and another multiple of x, giving 2^(n-1)-2^(n-floor(n/x)) subsets | — |
| [945](python/problem_945.py) | Count pairs a<=b<=10^7 satisfying a carryless-product XOR equation | 83357132 | In GF(2)[x] the equation forces the carryless product a*b to have only odd-degree terms | — |
| [946](python/problem_946.py) | Sum of the first 10^8 continued-fraction coefficients of a Mobius transform of alpha | 585787007 | Gosper's algorithm maintains a 2x2 integer matrix for the transform while consuming alpha's coefficients (blocks of ones of prime length ... | — |
| [947](python/problem_947.py) | Sum up to 10^6 of squared Fibonacci-sequence periods modulo m, modulo 999999893 | 213731313 | The period of (a,b) modulo m is its orbit size under the Fibonacci matrix | — |
| [948](python/problem_948.py) | Count length-60 L/R words where the first player wins whichever side starts | 1033654680825334184 | Classify words by prefix/suffix balances: Left-dominant words are exactly those with every prefix having more L than R, Right-dominant wo... | — |
| [949](python/problem_949.py) | Count word tuples for which Right wins the Left-vs-Right game | 726010935 | For a word w define left/right stops (u,d) recursively: a single letter has u=d=+1 for L and -1 for R; for longer w let a be the maximum ... | — |
| [950](python/problem_950.py) | Pirate treasure division with bloodthirstiness, summed over crew sizes | 429162542 | Backward induction | — |
| [951](python/problem_951.py) | Count fair starting decks of 26 red and 26 black cards | 495568995495726 | In a maximal monochromatic run of length L, let X_L be the number of extra cards removed inside the run | — |
| [952](python/problem_952.py) | Multiplicative order of 10^9+7 modulo (10^7)!, modulo 10^9+7 | 794394453 | The order modulo n! is the lcm over prime powers q^e exactly dividing n! of the order modulo q^e | — |
| [953](python/problem_953.py) | Sum of losing Factorisation Nim positions up to 10^14, mod 10^9+7 | 176907658 | The Nim piles are the prime factors of n with multiplicity, so n is losing iff the xor of the primes occurring to an odd power is 0 | — |
| [954](python/problem_954.py) | Count heptaphobic numbers below 10^13 | 736463823 | Group digit positions by their weight w = 10^e mod 7 (six classes) | — |
| [955](python/problem_955.py) | Index of the 70th triangle number in a recurrence sequence | 6795261671274 | Between triangle numbers the differences increase by 1 each step, so from a triangle number T_m the sequence runs through T_m + T_k (k = ... | — |
| [956](python/problem_956.py) | Divisor sum of the superduperfactorial restricted by Omega(d) mod 1000 | 882086212 | In n-star, t appears with exponent (n-t+1)(n-t+2)/2, giving the prime exponents e_p | — |
| [957](python/problem_957.py) | Maximum blue points after 16 days from 3 red and 2 blue points | 234897386493229284 | Normalise the red triangle projectively | — |
| [958](python/problem_958.py) | Coprime m minimising subtraction-Euclid steps for n=10^12+39 | 367554579311 | d(n,m)+1 is the sum A of continued-fraction quotients of n/m, and n is the continuant of the quotient composition | — |
| [959](python/problem_959.py) | Limiting rate of new sites visited by a two-sided frog walk | 0.857162085 | The expected increment of the visited count at step k equals, by time reversal, the probability that the walk does not return to its star... | — |
| [960](python/problem_960.py) | Total score over all successful stone-removal sequences, n=100 | 243559751 | A successful sequence has n-1 turns; view turns as edges on the n labelled piles | — |
| [961](python/problem_961.py) | Count first-player wins in the digit-deletion game below 10^18 | 166666666689036288 | Only the zero/nonzero pattern of the decimal expansion matters | — |
| [962](python/problem_962.py) | Count integer triangles whose angle-bisector segment CE is integral | 7259046 | With standard sides a<=b<=c, coordinates give CE^2 = a^3 (a+b-c)(a+b+c) / (b (a+b)^2) | — |
| [963](python/problem_963.py) | Fair settings in the ternary digit-removal game, N=10^5 | 55129975871328418 | A number on the first player's paper is a partizan game component; the second player's numbers are its mirror images, so a setting is fai... | — |
| [964](python/problem_964.py) | Probability that random reseatings realise a one-step rotation | 4.7126135532e-29 | Each round's permutation distribution is conjugation-invariant, so it acts as a scalar on each irreducible representation of S_N, where N... | — |
| [965](python/problem_965.py) | Expected minimum fractional part of the first N multiples of a uniform random number, for N = 10^4 | 0.0003452201133 | Between consecutive Farey fractions a/b < c/d of order N the minimum is bx - a, giving a triangular contribution 1/(2*b*d^2) | — |
| [966](python/problem_966.py) | Sum, over integer-sided triangles of perimeter at most 200, of the largest intersection area with an equal-... | 29337152.09 | The overlap area as a function of the circle centre is log-concave (a convolution of indicators of convex sets), hence unimodal, so Nelde... | — |
| [967](python/problem_967.py) | Count of integers up to 10^18 whose distinct prime factors not exceeding 120 sum to a multiple of 3 | 357591131712034236 | A roots-of-unity filter reduces the count to a Dirichlet convolution over squarefree 120-smooth integers: with omega a primitive cube roo... | — |
| [968](python/problem_968.py) | Sum over 100 pseudorandom bound vectors of a weighted count of quintuples with pairwise-sum bounds | 885362394 | For fixed bounds X the sum is over integer points of a 5-dimensional polytope (v_i >= 0, v_i + v_j <= X_ij) weighted by 2^a 3^b 5^c 7^d 11^e | — |
| [969](python/problem_969.py) | Sum of the integer coefficients in the polynomial in alpha = H(1) giving the expected kangaroo hops H(n), s... | 412543690 | Writing H(n) as a sum of Irwin-Hall probabilities and summing over the number of hops gives H(n) = sum_j (-1)^j (n-j)^j / j! * alpha^(n-j) | — |
| [970](python/problem_970.py) | First eight non-six digits after the decimal point of the expected kangaroo hops H(10^6) | 44754029 | H(x) - 2x - 2/3 is a sum of exponentials e^(lambda x)/lambda over the nonzero roots of lambda = 1 - e^(-lambda) | — |
| [971](python/problem_971.py) | Sum over primes p = 1 mod 5 up to 10^8 of the number of periodic points of x -> x^k + x mod p, where p = 5k... | 33626723890930 | Since k - 1 = (p - 1)/5, for x != 0 the map is x -> x(1 + omega) where omega = x^((p-1)/5) is a fifth root of unity determined by the cla... | — |
| [972](python/problem_972.py) | Ordered triples of distinct rational points in the unit disc, with denominators at most 12, lying on a comm... | 3575508 | The Moebius map sending a point P to the origin sends geodesics through P to diameters, so two other points Q, R lie on a geodesic with P... | — |
| [973](python/problem_973.py) | Expected total XOR score in the pile-merging game with 10^4 cards, modulo 10^9+7 | 427278142 | The score splits by bits; let A_b(n) be the expected number of rounds whose XOR has bit b set | — |
| [974](python/problem_974.py) | The 10^16-th integer using only odd digits, each odd digit occurring an odd number of times, divisible by 105 | 13313751171933973557517973175 | Digit DP over remaining positions, parity mask of the five odd digits, and residues mod 7 and mod 3 (divisibility by 5 forces the last di... | — |
| [975](python/problem_975.py) | Sum of total height variation along the connecting path in the cube for prime pairs between 500 and 1000 | 88597366.47748 | The path lies in rectangles formed by consecutive critical points of the two height functions H_{a,b} and H_{c,d}; inside each rectangle ... | — |
| [976](python/problem_976.py) | Number of strip-length tuples (up to 10^7 strips, lengths up to 10^7) for which the first player wins the s... | 675608326 (unverified) | Classify strips by type: lengths 1 mod 4 are type A, lengths 3 mod 4 share one type, and each even length is its own type | — |
| [977](python/problem_977.py) | Functions f on {1..n} with f^(x)(y)=f^(y)(x) for all x,y | 537945304 | Putting a_i=f(i), the condition with x=1 gives a_{i+1}=a_{a_i}, and this condition is also sufficient | — |
| [978](python/problem_978.py) | Skewness of X_50 for X_0=0, X_1=1, X_t = X_{t-1} +/- /X_{t-2}/ with equal probability | 254.54470757 | E[X_t]=1 | — |
| [979](python/problem_979.py) | Number of 20-step walks on the heptagonal tiling returning to the starting tile | 189306828278449 | Tile centres are generated in the Poincare disc by breadth-first search: neighbours of a centre z with orientation theta are the Moebius ... | — |
| [980](python/problem_980.py) | Ordered pairs of generated length-50 blocks whose concatenation is neutral under the insert-pair / expand /... | 124999683766 | Reading x,y,z as quaternion units i,j,k, insertion and swapping flip the product's sign while expansion preserves it; tracking length and... | — |
| [981](python/problem_981.py) | Count neutral strings with given letter counts, summed over cube counts below 88, modulo 888888883 | 794963735 | The operations give a double cover of the Klein four group (letters anticommute up to a central sign); a string is neutral iff its counts... | — |
| [982](python/problem_982.py) | Expected payment at a Nash equilibrium of the three-dice reveal-and-choose game, to six decimal places | 4.381944 | Bob's decision depends only on the revealed pair (take the larger revealed die or the hidden one), so his optimal guarantee is a small li... | — |
| [983](python/problem_983.py) | Minimal radius R(500) for a perfect consonant set of at least 500 circles; find R(500)^2 | 6725 (unverified: minimality not fully proved) | Write S = R^2 (unverified) | — |
| [984](python/problem_984.py) | Count knight-connected, horse-disjoint subsets of an N x N board, f(10^18) mod 10^9+7 | 885722296 | Such a set is a lattice octagon: the cells of its bounding box cut by lower/upper bounds on r+c and r-c (the horse-blocking condition for... | — |
| [985](python/problem_985.py) | Smallest perimeter of an integer-sided triangle whose iterated inscribed reflection triangle exists for 20 ... | 1734334 | The inscribed triangle is the orthic triangle, existing exactly for acute triangles; its angles are pi-2A, pi-2B, pi-2C, so angle deviati... | — |
| [986](python/problem_986.py) | Sum of G(c,d) for 1 <= c,d <= 160, where G(c,d) is the maximum number of tokens that can be gathered into o... | 15418494040 | Reverse the move | — |
| [987](python/problem_987.py) | Number of ways to choose eight disjoint straights from a 52-card deck, order irrelevant | 11044580082199135512 | Rank-by-rank DP (embedded C++): active straights are tracked by their ending rank and whether they are still monochromatic, suits are ass... | — |
| [988](python/problem_988.py) | Sum of frog positions over all non-attacking configurations for jump lengths 19 and 53 | 2727531976556215755 | Gaps of the semigroup generated by a and b are parametrised as x = i*b - j*a with 1<=i<a and a*j<b*i; two frogs attack exactly when their... | — |
| [989](python/problem_989.py) | Sum_{n<=10^14} F_n G(n) modulo 10^9+9, where G(n) counts roots of x^2=x+1 modulo n | 697845151 | G(n) equals the number of primitive representations n=a^2-ab-b^2 with a>=2b>0 (norm form of Z[phi]; verified against brute-force root cou... | — |
| [990](python/problem_990.py) | Number of addition-equation strings of length at most 50, modulo 10^9+7 | 50322750 | Digit DP from least significant digit with carry: state is how many terms on each side are still open, the carry, and total length used | — |
| [991](python/problem_991.py) | Sum of a+b+c over positive integer triples satisfying a/(b+c)+b/(c+a)+c/(a+c)=4 with a+b+c<=10^7 | 23871972654940 | With s=a+b+c, x=b+c, y=a+c the equation becomes s/x + x/y = 5 | — |
| [992](python/problem_992.py) | Sum over s=0..4 of J(500,10^s), where J counts frog journeys with prescribed visit counts, modulo 987898789 | 568021234 | Visit counts determine the number of traversals of each edge in each direction once the finishing stone is fixed | — |
| [993](python/problem_993.py) | Final beaver position BB(10^18) in the banana game | 1661971830985915304 | With unlimited carried bananas, let F(t) be the beaver position at the first empty-pair event with at least t bananas on the line; then B... | — |
| [994](python/problem_994.py) | Number of triangles formed by all segments joining m points on one line to n points on a parallel line, for... | 350247268 | Triangles correspond to triples of segments pairwise intersecting and not concurrent; classifying by distinct endpoints gives a polynomia... | — |
| [995](python/problem_995.py) | Project Euler Problem 995: A Particular Pair of Polynomials | 2.21322e536280 | For odd p put N=p-1 | — |
| [996](python/problem_996.py) | Number F(123,4567891) of possible overtake-count tuples, modulo 1234567891 | 137726405 (unverified) | Dummy matches pad any shorter swap sequence, so count tuples c from closed adjacent-swap walks of even length <=k | — |
| [997](python/problem_997.py) | Count compatible arrangements of indistinguishable dice in a rectangular box | 5765993594880 | The opposite-face pair on one axis must be constant throughout the box; counting those pair patterns and the sign choices satisfying chir... | — |
| [998](python/problem_998.py) | Sum of perimeters of integer-sided triangles whose minimum bounding square has integer side at most 10^6 | 4439835458570 | For a square orientation theta, the needed side is max over the three edges e of L_e*cos(dist(theta,beta_e)), where beta_e is the edge di... | — |
| [999](python/problem_999.py) | Find a huge term of an alternating Somos-type recurrence modulo a prime | 801096743 | Rescale to an elliptic divisibility sequence W with W0..W4 = 0,1,2,-4,-32; a_n is, up to sign, W_n divided by 2^floor(n^2/4) | — |
| [1000](python/problem_1000.py) | Combine three subproblem values through a triple-product recurrence | 891213201 | I is obtained from the per-bit discrepancy lower bound, attained by a seeded local search; X by DP over directed edges in decreasing xor-... | — |
| [1001](python/problem_1001.py) | Count non-crossing subsets of the given 20000 chords modulo 1003443221 | 256899492 | For a chord c let inside[c] be the number of non-crossing subsets strictly inside c | — |
| [1002](python/problem_1002.py) | Maximise above connections in a bipartite-connectable array of 80000 pairs | 55047 | Two chords drawn on the same side intersect exactly when the chords cross, so a valid drawing is a proper 2-colouring of the crossing graph | — |
| [1003](python/problem_1003.py) | Sum of sad integers whose singletons lie below position 80 | 16561580535729 | Write a_i for the stones at position i, t_i = floor(a_i/2), s_i = a_i mod 2 and u_i = t_i - t_{i-1} (t_{-1}=0) | — |
| [1004](python/problem_1004.py) | Balanced Integer | 452448508 | RSK correspondence, hook-content/hook-length shape sums (Balanced Integer) | — |
| [1005](python/problem_1005.py) | Last nine digits of the product of the median prime list for 2026 | 826079755 | Lists are subsets of primes summing to the target, in lexicographic order | — |
| [1006](python/problem_1006.py) | Fibonacci Subwords | 62418970 | Fibonacci-word factor positions, interval block statistics (Fibonacci Subwords) | — |
| [1007](python/problem_1007.py) | Alternating Difference | 420800483 | algebraic generating function, symbolically verified ODE recurrence (Alternating Difference) | — |
| [1008](python/problem_1008.py) | UNSOLVED | UNSOLVED (candidate 282031486, unverified) | statement could not be retrieved; placeholder only | — |
| [1009](python/problem_1009.py) | A Change of Base | 1664711380364301731 | see docstring | — |
| [1010](python/problem_1010.py) | Project Euler 1010 | 892087998 | beta numbers, Gaussian-binomial subset counts (parameters 150,300) | — |
| [1011](python/problem_1011.py) | Modified Euclidean Algorithm; find E(3000000) | 6750031298491815420 | f is symmetric | — |
| [1012](python/problem_1012.py) | Rock Paper Scissors; find S(10^5) to ten decimal places | 75.0073936754 | For a candidate equilibrium whose support is an interval [L,U] of odd length 2k+1 ending at U=n or U=n-1, write f_i for the expected payo... | — |
| [1013](python/problem_1013.py) | Sum of numbers below 10^15 with 25 divisors whose divisor sum is divisible by 25 | 6991971159155793 | Exactly 25 divisors means the exponent pattern is 24 or 4+4, so n = p^24 or n = (pq)^4 with distinct primes p<q and pq < 10^(15/4) | — |
| [1014](python/problem_1014.py) | Find the block containing CGJLV in the Steiner system S(5,8,24) | CFGJLMVW | The weight-8 words of the extended binary Golay code (built from the cyclic generator polynomial x^11+x^9+x^7+x^6+x^5+x+1 plus a parity b... | — |
| [1015](python/problem_1015.py) | Last nine digits of f(1000), the number of fair Partisan Kayles arrangements | 706564640 (conflict resolved in favour: stable L=6,7,8; other team 713895400) | Let d = (#blue)-(#red) over all segments | — |
| [1016](python/problem_1016.py) | T(123456789) modulo 1234567891 for squareful matrices | 614306215 | Building a squareful matrix square by square, the endpoint of the path is always a corner, and each expansion adds an L-shaped border tra... | — |
| [1017](python/problem_1017.py) | XOR of b_n-1 over complementary sequences with b_n <= 10^18 | 548586956071686089 | Write b_n = 4n + d_n | — |
| [1018](python/problem_1018.py) | Project Euler Problem 1018: Hex | 838306569 | A game is determined by the winner's stone set W, the final stone x in W, the loser's stone set, and the orders in which the non-final st... | — |
| [1019](python/problem_1019.py) | Number of skeletons of the regular dodecahedron up to rotation | 2423212 | Burnside's lemma over the 60 rotations | — |
| [1020](python/problem_1020.py) | Sum of F_{k+s(k)} for k up to 10^18 modulo 10^9+7 | 84327162 | For a block of 2^m consecutive k with the same higher bits, only the two sums of F_{k+s(k)} and F_{k+s(k)+1} over the block are needed, b... | — |
| [1021](python/problem_1021.py) | Sum of distinct integer values of 40320*n/f(n) | 40883985436 | f is multiplicative; for a prime power p^e its local factor is p-2 if e=1 and p^(e-2)(p-1)^2 if e>=2 | — |
| [1022](python/problem_1022.py) | Count Silver tuples of lengths 2..25 | 674 | Separate the entries equal to 1 from the t entries x_i >= 2 | — |
| [1023](python/problem_1023.py) | Number of commuting tuples (s_1,...,s_8) with s_i^i = id on 10^6 points, modulo 10^9+7 | 953974477 | The tuple is an action of G = C_1 x  | — |
| [1024](python/problem_1024.py) | Tip the Scales | 198451389 | record stones, Stirling numbers of first kind via power sums (Tip the Scales) | — |
