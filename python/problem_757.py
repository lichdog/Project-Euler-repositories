"""
Project Euler 757: Stealthy Numbers
https://projecteuler.net/problem=757

Count stealthy numbers up to 10^14.

Approach: a stealthy number can be written as x(x+1)y(y+1) with
x, y >= 1.  Indeed, if ab = cd and a + b = c + d + 1, the two
factorisations come from the roots of a common quadratic, which
forces this form; conversely x(x+1)y(y+1) has the factorisations
(x(y+1))((x+1)y) and (xy)((x+1)(y+1)) whose factor sums differ by 1.
Taking x <= y gives x <= 3162, and for each x the values
x(x+1)y(y+1) increase with y.  A k-way heap merge over these 3162
sorted sequences counts the distinct products up to 10^14 (about
76 million pairs) in an embedded C helper.  The same code gives
2851 for the limit 10^6 from the statement.

Answer: 75737353
"""

import subprocess
import sys
import tempfile
from pathlib import Path

C_SOURCE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>

typedef struct {
    uint64_t value;
    int x;
    int y;
} Node;

static Node heap[4000];
static int heap_size;

static void heap_push(Node node) {
    int i = heap_size++;
    heap[i] = node;
    while (i > 0) {
        int parent = (i - 1) / 2;
        if (heap[parent].value <= heap[i].value) break;
        Node tmp = heap[parent]; heap[parent] = heap[i]; heap[i] = tmp;
        i = parent;
    }
}

static Node heap_pop(void) {
    Node top = heap[0];
    heap[0] = heap[--heap_size];
    int i = 0;
    for (;;) {
        int left = 2 * i + 1, right = left + 1, smallest = i;
        if (left < heap_size && heap[left].value < heap[smallest].value)
            smallest = left;
        if (right < heap_size && heap[right].value < heap[smallest].value)
            smallest = right;
        if (smallest == i) break;
        Node tmp = heap[smallest]; heap[smallest] = heap[i]; heap[i] = tmp;
        i = smallest;
    }
    return top;
}

int main(int argc, char **argv) {
    uint64_t limit = argc > 1 ? strtoull(argv[1], NULL, 10)
                               : 100000000000000ULL;
    for (int x = 1;; x++) {
        uint64_t px = (uint64_t)x * (x + 1);
        if (px * px > limit) break;
        Node node = {px * px, x, x};
        heap_push(node);
    }
    uint64_t previous = 0;
    uint64_t count = 0;
    while (heap_size > 0) {
        Node node = heap_pop();
        if (node.value != previous) {
            count++;
            previous = node.value;
        }
        int y = node.y + 1;
        uint64_t px = (uint64_t)node.x * (node.x + 1);
        uint64_t py = (uint64_t)y * (y + 1);
        if (py <= limit / px) {
            Node next = {px * py, node.x, y};
            heap_push(next);
        }
    }
    printf("%llu\n", (unsigned long long)count);
    return 0;
}
"""


def count_stealthy(limit: int) -> int:
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "helper.c"
        binary = Path(tmp) / "helper"
        source.write_text(C_SOURCE)
        subprocess.run(["cc", "-O2", "-o", str(binary), str(source)], check=True)
        output = subprocess.run(
            [str(binary), str(limit)], check=True, capture_output=True, text=True
        ).stdout.strip()
    return int(output)


def solve() -> int:
    answer = count_stealthy(10**14)
    print(answer)
    return answer


if __name__ == "__main__":
    solve()
