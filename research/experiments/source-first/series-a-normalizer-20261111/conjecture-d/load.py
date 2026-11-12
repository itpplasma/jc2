"""Load the computed solutions of (III); shared by the scripts in this folder."""
import os
import numpy as np

SOLDIR = os.environ.get(
    "SOLDIR",
    "/var/tmp/ert-claude/claude-1000/-home-ert-proj-jc2/"
    "17d64f8f-1676-4cb5-a2d1-5a03da97701c/scratchpad/consumer")
FILES = {3: "sols_d3.txt", 4: "sols_d4.txt", 5: "sols_d5.txt", 6: "sols_d6.txt",
         7: "sols_d7.txt", 8: "sols_d8_s1.txt", 9: "sols_d9.txt",
         10: "sols_d10.txt", 11: "sols_d11.txt", 12: "sols_d12.txt",
         13: "sols_d13.txt"}
H1 = np.sqrt(3.0) / 2


def degrees():
    return [d for d, f in sorted(FILES.items())
            if os.path.exists(os.path.join(SOLDIR, f))]


def load(d):
    """Return arrays u (m x d), k (m x d) of coefficients u_1..u_d, k_1..k_d."""
    rows = []
    with open(os.path.join(SOLDIR, FILES[d])) as fh:
        for line in fh:
            x = [float(t.replace("D", "E")) for t in line.split()]
            if len(x) < 4 * d:
                continue
            z = np.array(x[0:4 * d:2]) + 1j * np.array(x[1:4 * d:2])
            rows.append(z)
    a = np.array(rows)
    return a[:, :d], a[:, d:]


def sign_class(u, k):
    """+1 or -1: sign of k_d/u_d (real up to rounding)."""
    return np.sign((k[:, -1] / u[:, -1]).real).astype(int)


def g1(u, k):
    return u[:, 0] - k[:, 0]


def zeros_U(urow):
    """Zeros of U = 1 + sum u_j r^j, sorted by modulus (numpy, balanced)."""
    c = np.concatenate(([1.0 + 0j], urow))
    z = np.roots(c[::-1])
    # polish by Newton on U (coefficients span many decades)
    for _ in range(3):
        p = np.polyval(c[::-1], z)
        dp = np.polyval(np.polyder(c[::-1]), z)
        z = z - p / dp
    return np.array(sorted(z, key=abs))


def is_real(urow, kk=None, tol=1e-7):
    v = np.concatenate((urow, kk)) if kk is not None else urow
    return np.all(np.abs(v.imag) <= tol * np.maximum(np.abs(v.real), 1e-300))
