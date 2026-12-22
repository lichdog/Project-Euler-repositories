"""Problem 460: Fastest lattice-point route from (0,1) to (10000,1) when speed at height y is y, to nine decimal places.
https://projecteuler.net/problem=460
Approach: A straight segment between lattice points has travel time equal to its hyperbolic length.  The optimal route stays within a few units of the hyperbolic geodesic arc (the semicircle through the endpoints), apart from an initial and final vertical climb.  Dynamic programming over every column x and the lattice points within eight units of the arc, with segment lengths up to 128 (and a few longer ones) and vertical moves within a column, finds the best such route; widening the band, the allowed offset change, or the segment lengths does not change the result.
Answer: {ans}
"""
import math

import numpy as np


def solve(d=10000):
    width = 8          # band half-width around the geodesic arc
    max_delta = 8      # allowed change of offset along one segment
    dx_all = min(128, d)
    dx_max = min(512, max(16, d))
    y_max = 200        # height of the initial/final vertical climb
    x_edge = min(100, d)

    dxs = list(range(1, dx_all + 1))
    step = dx_all
    while step < dx_max:
        step = min(dx_max, int(math.ceil(step * 1.25)))
        dxs.append(step)
    dxs = np.array(dxs, dtype=np.int64)

    radius = math.sqrt((d / 2) ** 2 + 1)
    xs = np.arange(d + 1)
    y_arc = np.sqrt(np.maximum(1.0, radius * radius - (xs - d / 2) ** 2))
    centre = np.round(y_arc).astype(np.int64)
    offsets = np.arange(-width, width + 1)
    y_node = centre[:, None] + offsets[None, :]
    valid = y_node >= 1
    y_clip = np.maximum(y_node, 1).astype(np.float64)
    log_y = np.log(y_clip)
    dist = np.full((d + 1, 2 * width + 1), np.inf)

    # Initial climb: vertically at x=0 to height Y, then one segment.
    heights = np.arange(1, y_max + 1, dtype=np.float64)
    log_heights = np.log(heights)
    for x in range(x_edge + 1):
        dy = y_clip[x][None, :] - heights[:, None]
        if x == 0:
            cost = np.abs(log_y[x][None, :] - log_heights[:, None])
        else:
            cost = np.where(
                dy == 0, x / heights[:, None],
                np.hypot(x, dy)
                * np.abs(log_y[x][None, :] - log_heights[:, None])
                / np.maximum(np.abs(dy), 1))
        cand = log_heights[:, None] + cost
        dist[x] = np.where(valid[x][None, :], cand, np.inf).min(axis=0)

    deltas = np.arange(-max_delta, max_delta + 1)
    for x in range(d + 1):
        if x > 0:
            use = dxs[dxs <= x]
            prev = dist[x - use]
            y_prev = y_clip[x - use]
            log_prev = log_y[x - use]
            idx = np.arange(2 * width + 1)[:, None] + deltas[None, :]
            valid_curr = (idx >= 0) & (idx < 2 * width + 1)
            idx_clip = np.clip(idx, 0, 2 * width)
            y_curr = y_clip[x, idx_clip]
            log_curr = log_y[x, idx_clip]
            dy = y_curr[None, :, :] - y_prev[:, :, None]
            dx_arr = use.astype(np.float64)[:, None, None]
            with np.errstate(divide="ignore", invalid="ignore"):
                cost = np.where(
                    dy == 0, dx_arr / y_prev[:, :, None],
                    np.sqrt(dx_arr * dx_arr + dy * dy)
                    * np.abs(log_curr[None, :, :] - log_prev[:, :, None])
                    / np.abs(dy))
            cand = prev[:, :, None] + cost
            cand = np.where(
                valid[x - use][:, :, None] & valid_curr[None, :, :]
                & valid[x, idx_clip][None, :, :], cand, np.inf)
            best = cand.min(axis=0)  # [previous offset, delta]
            row = np.full(2 * width + 1, np.inf)
            for di, delta in enumerate(deltas):
                j_lo = max(0, -delta)
                j_hi = min(2 * width + 1, 2 * width + 1 - delta)
                if j_hi > j_lo:
                    row[j_lo + delta:j_hi + delta] = np.minimum(
                        row[j_lo + delta:j_hi + delta], best[j_lo:j_hi, di])
            dist[x] = np.minimum(dist[x], row)
        # Vertical moves within this column.
        row = dist[x]
        y = y_node[x]
        for i in range(1, 2 * width + 1):
            if valid[x, i] and valid[x, i - 1]:
                c = abs(math.log(y[i] / y[i - 1]))
                if row[i - 1] + c < row[i]:
                    row[i] = row[i - 1] + c
        for i in range(2 * width - 1, -1, -1):
            if valid[x, i] and valid[x, i + 1]:
                c = abs(math.log(y[i + 1] / y[i]))
                if row[i + 1] + c < row[i]:
                    row[i] = row[i + 1] + c
        dist[x] = row

    answer = dist[d, width]
    # Final segment to (d, Y), then vertically down to (d, 1).
    for x in range(max(0, d - x_edge), d + 1):
        dx = d - x
        dy = heights[None, :] - y_clip[x][:, None]
        if dx == 0:
            cost = np.abs(log_heights[None, :] - log_y[x][:, None])
        else:
            cost = np.where(
                dy == 0, dx / y_clip[x][:, None],
                np.hypot(dx, dy)
                * np.abs(log_heights[None, :] - log_y[x][:, None])
                / np.maximum(np.abs(dy), 1))
        cand = dist[x][:, None] + cost + log_heights[None, :]
        cand = np.where(valid[x][:, None], cand, np.inf)
        answer = min(answer, float(cand.min()))
    return f"{answer:.9f}"


if __name__ == "__main__":
    print(solve())
