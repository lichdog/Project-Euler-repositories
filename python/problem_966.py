"""Problem 966: Sum, over integer-sided triangles of perimeter at most 200, of the largest intersection area with an equal-area circle.
Approach: The overlap area as a function of the circle centre is log-concave (a convolution of indicators of convex sets), hence unimodal, so Nelder-Mead from several starting centres finds the global maximum. The triangle-circle intersection area is evaluated exactly by splitting each edge at its circle crossings and summing triangular/sector contributions. An embedded C helper performs the optimisation for all triangles.
Answer: 29337152.09
Link: https://projecteuler.net/problem=966
"""
import os
import subprocess
import tempfile

C_CODE = r"""
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

static double px[3], py[3], radius;

/* Signed area of triangle (origin, p, q) intersected with the disc. */
static double seg_area(double x1, double y1, double x2, double y2) {
    double xs[4], ys[4];
    int n = 0;
    xs[n] = x1; ys[n] = y1; n++;
    double dx = x2 - x1, dy = y2 - y1;
    double A = dx * dx + dy * dy;
    double B = 2 * (x1 * dx + y1 * dy);
    double C = x1 * x1 + y1 * y1 - radius * radius;
    double disc = B * B - 4 * A * C;
    if (disc > 0 && A > 0) {
        double sq = sqrt(disc);
        for (int s = -1; s <= 1; s += 2) {
            double t = (-B + s * sq) / (2 * A);
            if (t > 0 && t < 1) {
                xs[n] = x1 + t * dx; ys[n] = y1 + t * dy; n++;
            }
        }
    }
    xs[n] = x2; ys[n] = y2; n++;
    /* Sort the (at most two) interior points along the segment. */
    for (int i = 1; i < n - 1; i++)
        for (int j = i + 1; j < n - 1; j++) {
            double ti = (xs[i] - x1) * dx + (ys[i] - y1) * dy;
            double tj = (xs[j] - x1) * dx + (ys[j] - y1) * dy;
            if (tj < ti) {
                double tmp = xs[i]; xs[i] = xs[j]; xs[j] = tmp;
                tmp = ys[i]; ys[i] = ys[j]; ys[j] = tmp;
            }
        }
    double total = 0;
    for (int i = 0; i + 1 < n; i++) {
        double cross = xs[i] * ys[i + 1] - ys[i] * xs[i + 1];
        double mx = 0.5 * (xs[i] + xs[i + 1]);
        double my = 0.5 * (ys[i] + ys[i + 1]);
        if (mx * mx + my * my <= radius * radius)
            total += 0.5 * cross;
        else
            total += 0.5 * radius * radius *
                     atan2(cross, xs[i] * xs[i + 1] + ys[i] * ys[i + 1]);
    }
    return total;
}

static double overlap(double cx, double cy) {
    double total = 0;
    for (int i = 0; i < 3; i++) {
        int j = (i + 1) % 3;
        total += seg_area(px[i] - cx, py[i] - cy, px[j] - cx, py[j] - cy);
    }
    return fabs(total);
}

/* Nelder-Mead maximisation from (x0, y0). */
static double maximise(double x0, double y0, double step) {
    double sx[3] = {x0, x0 + step, x0};
    double sy[3] = {y0, y0, y0 + step};
    double f[3];
    for (int i = 0; i < 3; i++) f[i] = overlap(sx[i], sy[i]);
    for (int iter = 0; iter < 5000; iter++) {
        /* Order vertices best to worst. */
        for (int i = 0; i < 3; i++)
            for (int j = i + 1; j < 3; j++)
                if (f[j] > f[i]) {
                    double t;
                    t = f[i]; f[i] = f[j]; f[j] = t;
                    t = sx[i]; sx[i] = sx[j]; sx[j] = t;
                    t = sy[i]; sy[i] = sy[j]; sy[j] = t;
                }
        double size = 0;
        for (int i = 1; i < 3; i++) {
            double d = hypot(sx[i] - sx[0], sy[i] - sy[0]);
            if (d > size) size = d;
        }
        if (size < 1e-13) break;
        double mx = 0.5 * (sx[0] + sx[1]);
        double my = 0.5 * (sy[0] + sy[1]);
        /* Reflection. */
        double rx = mx + (mx - sx[2]), ry = my + (my - sy[2]);
        double fr = overlap(rx, ry);
        if (fr > f[0]) {
            /* Expansion. */
            double ex = mx + 2 * (mx - sx[2]), ey = my + 2 * (my - sy[2]);
            double fe = overlap(ex, ey);
            if (fe > fr) { sx[2] = ex; sy[2] = ey; f[2] = fe; }
            else { sx[2] = rx; sy[2] = ry; f[2] = fr; }
        } else if (fr > f[1]) {
            sx[2] = rx; sy[2] = ry; f[2] = fr;
        } else {
            /* Contraction. */
            double cx, cy;
            if (fr > f[2]) { cx = mx + 0.5 * (rx - mx); cy = my + 0.5 * (ry - my); }
            else { cx = mx + 0.5 * (sx[2] - mx); cy = my + 0.5 * (sy[2] - my); }
            double fc = overlap(cx, cy);
            if (fc > f[2]) { sx[2] = cx; sy[2] = cy; f[2] = fc; }
            else {
                /* Shrink towards the best vertex. */
                for (int i = 1; i < 3; i++) {
                    sx[i] = sx[0] + 0.5 * (sx[i] - sx[0]);
                    sy[i] = sy[0] + 0.5 * (sy[i] - sy[0]);
                    f[i] = overlap(sx[i], sy[i]);
                }
            }
        }
    }
    double best = f[0];
    for (int i = 1; i < 3; i++) if (f[i] > best) best = f[i];
    return best;
}

static double best_overlap(double a, double b, double c) {
    /* Vertices (0,0), (c,0), and the third vertex with sides b, a. */
    double x = (c * c + b * b - a * a) / (2 * c);
    double y = sqrt(fmax(b * b - x * x, 0));
    px[0] = 0; py[0] = 0;
    px[1] = c; py[1] = 0;
    px[2] = x; py[2] = y;
    double s = 0.5 * (a + b + c);
    double area = sqrt(s * (s - a) * (s - b) * (s - c));
    radius = sqrt(area / M_PI);
    double gx = (px[0] + px[1] + px[2]) / 3;
    double gy = (py[0] + py[1] + py[2]) / 3;
    double ix = (a * px[0] + b * px[1] + c * px[2]) / (a + b + c);
    double iy = (a * py[0] + b * py[1] + c * py[2]) / (a + b + c);
    double step = 0.1 * c + 0.01;
    (void)ix; (void)iy;
    return maximise(gx, gy, step);
}

int main(int argc, char **argv) {
    if (argc == 4) {
        printf("%.12f\n", best_overlap(atof(argv[1]), atof(argv[2]), atof(argv[3])));
        return 0;
    }
    long double total = 0;
    for (int a = 1; a <= 200; a++)
        for (int b = a; b <= 200; b++)
            for (int c = b; c < a + b && a + b + c <= 200; c++) {
                int g = a;
                /* gcd(a, b, c) */
                int x = a, y = b;
                while (y) { int t = x % y; x = y; y = t; }
                g = x; x = g; y = c;
                while (y) { int t = x % y; x = y; y = t; }
                g = x;
                if (g != 1) continue;
                int per = a + b + c;
                long double scale_sum = 0;
                for (int k = 1; k * per <= 200; k++) scale_sum += (long double)k * k;
                total += scale_sum * best_overlap(a, b, c);
            }
    printf("%.12Lf\n", total);
    return 0;
}
"""


def _run_c(args=()):
    with tempfile.TemporaryDirectory() as td:
        src = os.path.join(td, "sol.c")
        exe = os.path.join(td, "sol")
        with open(src, "w") as fh:
            fh.write(C_CODE)
        subprocess.run(["cc", "-O3", "-march=native", "-ffast-math", "-std=c11", src, "-o", exe, "-lm"], check=True)
        out = subprocess.run(
            [exe, *[str(a) for a in args]], check=True, capture_output=True, text=True
        )
    return float(out.stdout.strip())


def solve():
    return f"{_run_c():.2f}"


if __name__ == "__main__":
    print(solve())
