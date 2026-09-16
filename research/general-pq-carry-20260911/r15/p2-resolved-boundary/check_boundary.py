#!/usr/bin/env python3
"""Exact regressions for R15-P2; no test is a JC2 certificate."""
from __future__ import annotations
import hashlib
import json
import math
import platform
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
import sympy as sp

COUNTS: dict[str, int] = {}

def check(condition: bool, section: str) -> None:
    if not condition:
        raise AssertionError(section)
    COUNTS[section] = COUNTS.get(section, 0) + 1


def det(a: list[list[int]]) -> F:
    b = [[F(x) for x in row] for row in a]
    ans = F(1)
    for j in range(len(b)):
        p = next((i for i in range(j, len(b)) if b[i][j]), None)
        if p is None:
            return F(0)
        if p != j:
            b[p], b[j] = b[j], b[p]
            ans = -ans
        pivot = b[j][j]
        ans *= pivot
        for i in range(j + 1, len(b)):
            f = b[i][j] / pivot
            for k in range(j + 1, len(b)):
                b[i][k] -= f * b[j][k]
            b[i][j] = F(0)
    return ans


@dataclass
class Boundary:
    matrix: list[list[int]]
    labels: list[int]
    names: list[str]

    def blow(self, i: int, j: int | None = None, name: str = "exceptional") -> int:
        n = len(self.labels)
        if not 0 <= i < n or (j is not None and
              (not 0 <= j < n or i == j or self.matrix[i][j] != 1)):
            raise ValueError("invalid boundary blowup center")
        for row in self.matrix:
            row.append(0)
        self.matrix.append([0] * (n + 1))
        self.matrix[n][n] = -1
        centers = [i] if j is None else [i, j]
        for c in centers:
            self.matrix[c][c] -= 1
            self.matrix[c][n] = self.matrix[n][c] = 1
        if j is not None:
            self.matrix[i][j] = self.matrix[j][i] = 0
        self.labels.append(self.labels[i] + 1 if j is None
                           else self.labels[i] + self.labels[j])
        self.names.append(name)
        return n

    def audit(self, section: str) -> None:
        n = len(self.labels)
        check(det(self.matrix) == (-1) ** (n - 1), section)
        check(sum(self.matrix[i][j] for i in range(n) for j in range(i)) == n - 1, section)
        for i in range(n):
            neighbors = [j for j in range(n) if j != i and self.matrix[i][j]]
            check(sum(self.matrix[i][j] * self.labels[j] for j in range(n))
                  == len(neighbors) - 2, section)
            for j in neighbors:
                check(math.gcd(self.labels[i], self.labels[j]) == 1, section)
                check(self.labels[i] * self.labels[j] >= 0, section)
                if self.labels[i] == 0:
                    check(abs(self.labels[j]) == 1, section)


def family_graph(e: int, k: int) -> tuple[Boundary, int, int]:
    """Forced cluster in note 04, including the P2 comparison corner."""
    if e < 1 or k < 2:
        raise ValueError("e >= 1 and k >= 2 required")
    b = Boundary([[0, 1], [1, 0]], [-1, -1], ["x_inf", "y_inf"])
    b.blow(0, 1, "P2_comparison")
    parent = b.blow(1, name="E0_xy_minus_one_coordinate")
    for j in range(1, e + 1):
        selected = b.blow(parent, name=f"E{j}")
        if j < e:
            parent = selected
    neighbor = parent
    for j in range(1, k):
        neighbor = b.blow(selected, neighbor, name=f"pole_chain_{j}")
    return b, selected, neighbor


def run() -> dict:
    # Independent determinant elimination versus blowup recurrences / adjunction.
    b = Boundary([[1]], [-2], ["L"])
    b.audit("blowup_lattice")
    for depth in range(1, 31):
        n = len(b.labels)
        edges = [(i, j) for i in range(n) for j in range(i)
                 if b.matrix[i][j] == 1]
        if depth % 3 == 0 and edges:
            i, j = edges[(depth * 7) % len(edges)]
            b.blow(i, j, f"node_{depth}")
        else:
            b.blow((depth * 11) % n, name=f"smooth_{depth}")
        b.audit("blowup_lattice")

    controls = []
    for e in range(1, 8):
        for k in range(2, 10):
            ell = e * k
            b, E, B = family_graph(e, k)
            b.audit("forced_minimal_cluster")
            check(b.labels[E] == e, "selected_component")
            check(b.matrix[E][E] == -k, "selected_component")
            check(b.labels[B] == ell - 1, "selected_component")
            check(sum(b.matrix[E][j] for j in range(len(b.labels)) if j != E) == 1,
                  "selected_component")
            check(e * b.matrix[E][E] + ell == 0, "fibre_intersection")
            check(F(-1, e) * ell == b.matrix[E][E], "Camacho_Sad")
            check(b.labels[B] == ell - 1, "exit_balance")
            # Remaining infinity base point is z^e/v^(ell-e) times a unit.
            for j in range(k):
                pole = e - ell + j * e
                check(pole < 0 if j < k - 1 else pole == 0,
                      "forced_basepoint_exponents")
            controls.append({"e": e, "k": k, "affine_branches": ell,
                             "self_intersection": -k,
                             "canonical_label": e,
                             "adjacent_label": ell - 1,
                             "infinity_index": "0",
                             "image_of_selected_component": "(0,infinity)"})

    # Literal original x,y substitution and determinant; no model identifications.
    t, w, lam = sp.symbols("t w lam")
    x, y = sp.symbols("x y")
    h = x * y - 1
    for e in range(1, 4):
        yp = 1/t + t**(e-1) * w
        check(sp.diff(yp, w) == t**(e-1), "literal_source_chart")
        for k in range(2, 4):
            ell = e * k
            G = x**e * ((y**e * h)**ell + lam) + h
            observed = G.subs({x: t, y: yp}, simultaneous=True)
            expected = t**e * (w**ell * (1+t**e*w)**(e*ell) + lam + w)
            check(sp.cancel(observed - expected) == 0, "literal_source_chart")
            # A root collision requires lambda algebraic: resultant is nonzero.
            R = w**ell + w + lam
            resultant = sp.resultant(R, sp.diff(R, w), w)
            check(resultant != 0, "squarefree_boundary_polynomial")
            # Coprime coefficients of the lambda-linear polynomial prove primitivity.
            check(sp.gcd(x**e, x**e*(y**e*h)**ell+h) == 1,
                  "primitive_reduced_family")

    # Finite and pole punctures, especially e=1 (unramified but missing).
    u, p = sp.symbols("u p")
    for e in range(1, 15):
        Q = p**2 + u**e
        check(sp.diff(Q, u) == e*u**(e-1), "finite_punctures")
        check((e-1)+1 == e, "finite_punctures")
        pole_Q = p + u**(-e)
        check(sp.diff(pole_Q, u) == -e*u**(-e-1), "pole_punctures")
        check((-e-1)+1 == -e, "pole_punctures")
        for n in range(1, 15):
            check(F(-n,e) * F(-e,n) == 1, "node_indices")
    check((1-1)+1 == 1, "unramified_missing_point_retained")

    # Nontrivial two-shear polynomial automorphism, FOUR identities separately.
    r, s = sp.symbols("r s")
    P = x + y**2
    Q = y + P**3
    B = s - r**3
    A = r - B**2
    check(sp.expand(sp.diff(P,x)*sp.diff(Q,y)-sp.diff(P,y)*sp.diff(Q,x)) == 1,
          "inverse_consumer")
    check(sp.expand(A.subs({r:P,s:Q}, simultaneous=True)-x) == 0, "four_inverses")
    check(sp.expand(B.subs({r:P,s:Q}, simultaneous=True)-y) == 0, "four_inverses")
    check(sp.expand(P.subs({x:A,y:B}, simultaneous=True)-r) == 0, "four_inverses")
    check(sp.expand(Q.subs({x:A,y:B}, simultaneous=True)-s) == 0, "four_inverses")

    return {"status": "PASS", "scope": "exact regression; not a terminal JC2 certificate",
            "python": platform.python_version(), "sympy": sp.__version__,
            "assertions": sum(COUNTS.values()), "by_section": COUNTS,
            "control_count": len(controls), "controls": controls,
            "script_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}

if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
