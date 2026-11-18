"""Replay with sage -python check.py and msolve on PATH."""

import subprocess
import tempfile
from pathlib import Path

from sage.all import GF, PolynomialRing


def chart_equations(first, field, sigma):
    degree = 17
    names = [f"x{i}" for i in range(first + 1, 8)]
    ring = PolynomialRing(field, names, len(names)) if names else field
    series = PolynomialRing(ring, "z")
    z = series.gen()
    b = 1 + z**first
    if names:
        b += sum(x*z**i for i, x in enumerate(ring.gens(), first + 1))

    e = (1 - sigma/3) * b**2
    p, q = series.one(), series(sigma/3)
    for j in range(1, degree + 1):
        weight = 2*degree + 2 - j
        known = 3*(q*q)[j] - weight*(p*p)[j]
        if j < degree:
            coefficient = (known - 2*sigma*e[j]) / (2*(weight - sigma))
        else:
            coefficient = known / (2*degree + 2 - sigma)
        p += coefficient*z**j
        q += (coefficient - e[j])*z**j

    a = p[degree]
    assert q == p - e and q[degree] == a
    residual = 3*q**2 - (2*degree + 2)*p**2 + z*(p**2).derivative()
    residual += a*z**degree*(2*p - 3*q) - 3*a**2*z**(2*degree - 1)
    assert all(residual[j] == 0 for j in range(degree + 1))
    return names, [residual[j] for j in range(degree + 1, 2*degree - 1)]


def reduced_basis(names, equations, prime, directory):
    problem = directory / "chart.ms"
    answer = directory / "chart.out"
    answer.unlink(missing_ok=True)
    problem.write_text(",".join(names) + f"\n{prime}\n"
                       + ",\n".join(str(f).replace(" ", "") for f in equations) + "\n")
    subprocess.run(["msolve", "-g", "2", "-l", "2", "-t", "2", "-f", problem,
                    "-o", answer], check=True, stdout=subprocess.DEVNULL)
    return [line.strip() for line in answer.read_text().splitlines()
            if line.strip() and not line.startswith("#")]


def main():
    prime = 59
    field, sigma = GF(prime), GF(prime)(7)
    assert sigma**2 == 108
    with tempfile.TemporaryDirectory() as tmp:
        for first in range(7, 0, -1):
            names, equations = chart_equations(first, field, sigma)
            if names:
                assert reduced_basis(names, equations, prime, Path(tmp)) == ["[1]:"]
                if first == 6:
                    point = field(2)
                    planted = [f - f(point) for f in equations]
                    assert any(f(point) != 0 for f in equations)
                    assert reduced_basis(names, planted, prime, Path(tmp)) != ["[1]:"]
            else:
                assert any(equations)
            print(f"chart {first}: unit ideal", flush=True)
    print("All seven degree-eight charts are empty in characteristic 59")


if __name__ == "__main__":
    main()
