"""
Project Euler 766: Sliding Block Puzzle
https://projecteuler.net/problem=766

Count the configurations reachable by sliding the pieces of the
given 5 by 6 puzzle, where pieces of the same shape and colour are
indistinguishable but the red and green L-trominoes differ.

Approach: exhaustive breadth-first search over canonical states.
The board, with rows and columns numbered from the top left, starts
with two empty cells at (0, 0) and (1, 0) and otherwise:

    . R R G R R
    . R G G R Y
    P P B B Y Y
    P P B B Y G
    P P C C G G

where R and G are the two orientations of L-tromino, Y a vertical
domino, P a single square, B a 2 by 2 square and C a horizontal
domino; repeated letters are indistinguishable pieces.  A state is
stored as the sorted anchor positions of each piece family, packed
into one integer by combinadic ranking of the repeated families.
Moves slide one piece step by step in a cardinal direction until
blocked, recording every intermediate position.  The same search on
the smaller example in the statement gives 208 configurations.
The search itself is done by an embedded C helper for speed.

The count for the layout above was reproduced by an independent
single-step BFS with a different state encoding.  The layout itself
comes only from the statement image (0766_SlidingBlock2.jpg), which
could not be re-fetched in this session (HTTP 403), so the layout
reconstruction remains unverified.

Answer: 2613742 (unverified: layout)
"""

import subprocess
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

typedef struct {
    uint8_t red[2];
    uint8_t green[2];
    uint8_t vert[2];
    uint8_t single[6];
    uint8_t square;
    uint8_t horiz;
} State;

/* Piece families: shape offsets, anchor grid dimensions. */
static const int shape_cells[6][4][2] = {
    {{0,0},{0,1},{1,0},{-1,-1}},   /* red L */
    {{0,1},{1,0},{1,1},{-1,-1}},   /* green L */
    {{0,0},{1,0},{-1,-1},{-1,-1}}, /* vertical domino */
    {{0,0},{-1,-1},{-1,-1},{-1,-1}},/* single */
    {{0,0},{0,1},{1,0},{1,1}},     /* 2x2 square */
    {{0,0},{0,1},{-1,-1},{-1,-1}}  /* horizontal domino */
};
static const int shape_size[6] = {3, 3, 2, 1, 4, 2};
static const int anchor_rows[6] = {4, 4, 4, 5, 4, 5};
static const int anchor_cols[6] = {5, 5, 6, 6, 5, 5};
static const int family_count[6] = {2, 2, 2, 6, 1, 1};

static uint32_t masks[6][30];
static int binom_small[31][8];

static int anchor_index(int fam, int r, int c) {
    return r * anchor_cols[fam] + c;
}

static void build_masks(void) {
    for (int fam = 0; fam < 6; fam++) {
        for (int r = 0; r < anchor_rows[fam]; r++) {
            for (int c = 0; c < anchor_cols[fam]; c++) {
                uint32_t mask = 0;
                for (int i = 0; i < shape_size[fam]; i++) {
                    int rr = r + shape_cells[fam][i][0];
                    int cc = c + shape_cells[fam][i][1];
                    mask |= 1u << (rr * 6 + cc);
                }
                masks[fam][anchor_index(fam, r, c)] = mask;
            }
        }
    }
    for (int n = 0; n <= 30; n++) {
        binom_small[n][0] = 1;
        for (int k = 1; k < 8; k++)
            binom_small[n][k] = (k > n) ? 0
                : binom_small[n-1][k-1] + binom_small[n-1][k];
    }
}

static uint8_t *family_anchors(State *s, int fam) {
    switch (fam) {
        case 0: return s->red;
        case 1: return s->green;
        case 2: return s->vert;
        case 3: return s->single;
        case 4: return &s->square;
        default: return &s->horiz;
    }
}

static void canonicalise(State *s) {
    for (int fam = 0; fam < 4; fam++) {
        uint8_t *a = family_anchors(s, fam);
        int n = family_count[fam];
        for (int i = 1; i < n; i++) {
            uint8_t v = a[i];
            int j = i - 1;
            while (j >= 0 && a[j] > v) { a[j+1] = a[j]; j--; }
            a[j+1] = v;
        }
    }
}

static uint64_t rank_combination(const uint8_t *a, int n) {
    uint64_t rank = 0;
    for (int i = 0; i < n; i++) rank += (uint64_t)binom_small[a[i]][i+1];
    return rank;
}

static uint64_t encode(const State *s) {
    uint64_t key = rank_combination(s->red, 2);
    key = key * 190 + rank_combination(s->green, 2);
    key = key * 276 + rank_combination(s->vert, 2);
    key = key * 593775 + rank_combination(s->single, 6);
    key = key * 20 + s->square;
    key = key * 25 + s->horiz;
    return key;
}

/* Open-addressing hash set of uint64 keys (key + 1 stored, 0 = empty). */
static uint64_t *table;
static size_t table_size;
static size_t table_used;

static int table_insert(uint64_t key) {
    uint64_t stored = key + 1;
    size_t h = (size_t)(key * 0x9E3779B97F4A7C15ULL >> 32) & (table_size - 1);
    while (table[h] != 0) {
        if (table[h] == stored) return 0;
        h = (h + 1) & (table_size - 1);
    }
    table[h] = stored;
    table_used++;
    return 1;
}

int main(void) {
    build_masks();
    table_size = 1u << 23;
    table = calloc(table_size, sizeof(uint64_t));

    size_t capacity = 1u << 22;
    State *queue = malloc(capacity * sizeof(State));
    size_t head = 0, tail = 0;

    State start;
    start.red[0] = anchor_index(0, 0, 1);
    start.red[1] = anchor_index(0, 0, 4);
    start.green[0] = anchor_index(1, 0, 2);
    start.green[1] = anchor_index(1, 3, 4);
    start.vert[0] = anchor_index(2, 1, 5);
    start.vert[1] = anchor_index(2, 2, 4);
    start.single[0] = anchor_index(3, 2, 0);
    start.single[1] = anchor_index(3, 2, 1);
    start.single[2] = anchor_index(3, 3, 0);
    start.single[3] = anchor_index(3, 3, 1);
    start.single[4] = anchor_index(3, 4, 0);
    start.single[5] = anchor_index(3, 4, 1);
    start.square = anchor_index(4, 2, 2);
    start.horiz = anchor_index(5, 4, 2);
    canonicalise(&start);
    table_insert(encode(&start));
    queue[tail++] = start;

    static const int dr[4] = {-1, 1, 0, 0};
    static const int dc[4] = {0, 0, -1, 1};

    while (head < tail) {
        State cur = queue[head++];
        uint32_t occ = 0;
        for (int fam = 0; fam < 6; fam++) {
            uint8_t *a = family_anchors(&cur, fam);
            for (int i = 0; i < family_count[fam]; i++)
                occ |= masks[fam][a[i]];
        }
        for (int fam = 0; fam < 6; fam++) {
            for (int i = 0; i < family_count[fam]; i++) {
                int base = family_anchors(&cur, fam)[i];
                uint32_t others = occ ^ masks[fam][base];
                int r0 = base / anchor_cols[fam];
                int c0 = base % anchor_cols[fam];
                for (int d = 0; d < 4; d++) {
                    int r = r0, c = c0;
                    for (;;) {
                        r += dr[d];
                        c += dc[d];
                        if (r < 0 || r >= anchor_rows[fam] ||
                            c < 0 || c >= anchor_cols[fam]) break;
                        int idx = anchor_index(fam, r, c);
                        if (masks[fam][idx] & others) break;
                        State ns = cur;
                        family_anchors(&ns, fam)[i] = (uint8_t)idx;
                        canonicalise(&ns);
                        if (table_insert(encode(&ns))) {
                            if (tail == capacity) {
                                capacity *= 2;
                                queue = realloc(queue, capacity * sizeof(State));
                            }
                            queue[tail++] = ns;
                        }
                    }
                }
            }
        }
    }
    printf("%zu\n", table_used);
    return 0;
}
"""


def solve() -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", str(binary), str(source)], check=True)
        output = subprocess.run(
            [str(binary)], check=True, capture_output=True, text=True
        ).stdout.strip()
    answer = int(output)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
