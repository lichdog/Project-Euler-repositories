# Project Euler Solutions

Solutions to [Project Euler](https://projecteuler.net) problems 1–200, organized by language.

## Languages

- **Python** — complete, problems 1–200 in [`python/`](python/). Each `problem_NNN.py` is self-contained, prints the answer, and carries a short summary and approach in its docstring. Data files live in `python/data/`.
- Other languages can be added in parallel folders (e.g. `cpp/`, `rust/`) with the same problem numbering.

All 200 answers were verified by running each script and checking the output against the accepted answer.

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
