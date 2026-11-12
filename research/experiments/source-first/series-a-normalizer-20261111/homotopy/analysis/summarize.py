"""Summarise the solutions of (III) written by series_a_solve.

Input: one line per solution with the real and imaginary parts of
u_1..u_d, k_1..k_d (U = 1 + sum u_j r^j, K = 1 + sum k_j r^j), then the final
relative Newton correction. Per sign class of k_d/u_d (k_d^2/u_d^2 = 2(d+1)/3):
U'(0) = u_1, g'(0) = u_1 - k_1, the distance of U'(0) from -3, the number of
real solutions and the zeros of U. Also the largest relative residual of (III).

usage: python3 summarize.py d solutions.txt [--json out.json]
"""
import json
import sys

import numpy as np


def residual(u, k):
    uu = np.concatenate([[1.0], u])
    kk = np.concatenate([[1.0], k])
    lhs = 3 * (np.convolve(kk, kk) - np.concatenate([kk, np.zeros(len(kk) - 1)]))
    lhs[1] -= 3
    deriv = np.arange(1, len(uu) + 1) * uu          # coefficients of (rU)'
    deriv[0] -= 1                                    # (rU - r)'
    rhs = 2 * np.convolve(uu, deriv)
    scale = max(1.0, np.max(np.abs(rhs)), np.max(np.abs(lhs)))
    return np.max(np.abs(lhs - rhs)) / scale


def main():
    d = int(sys.argv[1])
    data = np.loadtxt(sys.argv[2], ndmin=2)
    z = data[:, 0:4 * d:2] + 1j * data[:, 1:4 * d:2]
    acc = data[:, 4 * d]
    u, k = z[:, :d], z[:, d:]
    res = max(residual(u[i], k[i]) for i in range(len(z)))
    # distinct solutions: every coordinate rounded to 7 significant digits
    rounded = {tuple(np.round(row / 10.0 ** np.floor(np.log10(np.maximum(np.abs(row), 1e-300))), 6)
                     .round(6).tolist()) + tuple(np.floor(np.log10(np.maximum(np.abs(row), 1e-300))).tolist())
               for row in np.concatenate([z.real, z.imag], axis=1)}
    ratio = (k[:, -1] / u[:, -1]) / np.sqrt(2 * (d + 1) / 3)
    out = {"d": d, "solutions": int(len(z)), "distinct": int(len(rounded)),
           "max_residual": float(res),
           "max_newton_correction": float(acc.max()),
           "ratio_abs_range": [float(np.abs(ratio).min()), float(np.abs(ratio).max())],
           "classes": {}}
    for sign, mask in (("+", ratio.real > 0), ("-", ratio.real <= 0)):
        idx = np.where(mask)[0]
        if len(idx) == 0:
            continue
        u1 = u[idx, 0]
        g1 = u[idx, 0] - k[idx, 0]
        rmin, ratio2 = [], []
        for i in idx:
            zeros = np.roots(np.concatenate([u[i][::-1], [1.0]]))
            a = np.sort(np.abs(zeros))
            rmin.append(a[0])
            ratio2.append(a[1] / a[0] if len(a) > 1 else np.inf)
        nreal = int(np.sum(np.max(np.abs(z[idx].imag), axis=1)
                           < 1e-8 * np.max(np.abs(z[idx]), axis=1)))
        out["classes"][sign] = {
            "solutions": int(len(idx)), "real": nreal,
            "re_u1": [float(u1.real.min()), float(u1.real.max())],
            "max_abs_im_u1": float(np.abs(u1.imag).max()),
            "min_dist_u1_to_minus3": float(np.abs(u1 + 3).min()),
            "re_g1": [float(g1.real.min()), float(g1.real.max())],
            "min_abs_g1": float(np.abs(g1).min()),
            "smallest_zero_modulus": [float(min(rmin)), float(max(rmin))],
            "min_second_to_first_zero": float(min(ratio2))}
    print(json.dumps(out, indent=1))
    if len(sys.argv) > 4 and sys.argv[3] == "--json":
        with open(sys.argv[4], "w") as fh:
            json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()
