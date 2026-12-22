# Project Euler Solutions

Solutions to [Project Euler](https://projecteuler.net) problems 1–500, organized by language.

## Languages

- **Python** — complete, problems 1–500 in [`python/`](python/). Each `problem_NNN.py` is self-contained, prints the answer, and carries a short summary and approach in its docstring. Data files live in `python/data/`.
- Other languages can be added in parallel folders (e.g. `cpp/`, `rust/`) with the same problem numbering.

All answers were verified by running each script and checking the output against the accepted answer, except problems marked (unverified) in the table.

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
| [494](python/problem_494.py) | Collatz Prefix Families | 2880067194446832666 | Fibonacci limiting patterns plus reverse-tree enumeration of order flips (unverified) | 1104.30 |
| [495](python/problem_495.py) | Writing n as the Product of k Distinct Positive Integers | 789107601 | inclusion-exclusion over equal factors, partition generating functions | 25.70 |
| [496](python/problem_496.py) | Incenter and Circumcenter of Triangle | 2042473533769142717 | parametrisation a=guv, quotient intervals and inclusion-exclusion | 8.70 |
| [497](python/problem_497.py) | Drunken Tower of Hanoi | 684901360 | random-walk hitting times, Hanoi recursion, linear recurrence via Berlekamp-Massey/CRT | 3.70 |
| [498](python/problem_498.py) | Remainder of Polynomial Division | 472294837 | binomial coefficient simplification, Lucas theorem | 0.12 |
| [499](python/problem_499.py) | St. Petersburg Lottery | 0.8660312 | exponential martingale root, high-precision bisection | 13.30 |
| [500](python/problem_500.py) | Problem 500!!! | 35407281 | greedy prime-power multipliers with a heap | 6.40 |
