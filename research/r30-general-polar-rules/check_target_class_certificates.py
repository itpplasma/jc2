#!/usr/bin/env python3
"""Replay exact target-annihilator, minor-ratio and specialization controls."""
from __future__ import annotations
import hashlib
import json
import platform
from pathlib import Path
import time
import sympy as s
from target_class_certificates import target_certificate, determinantal_divisor, polynomial_image_matrix
from native_mate_pencil import x, y, z, build_pencil, solve_pencil, jac


def main():
    start = time.monotonic()
    counts = {"synthetic_cases": 0, "minor_ratios": 0, "native_sources": 0,
              "specializations": 0, "explicit_rejections": 0}
    examples = [
        (s.Matrix([[z, 1], [0, z], [0, 0]]), s.Matrix([0, 1, 0]), z**2),
        (s.Matrix([[z, 1], [0, z], [0, 0]]), s.Matrix([1, 0, 0]), z),
        (s.Matrix([[z, 1], [0, z], [0, 0]]), s.Matrix([1, z, 0]), 1),
        (s.Matrix([[z, 1], [0, z], [0, 0]]), s.Matrix([0, 0, 1]), 0),
        (s.Matrix([[z, 0], [1, z], [0, 1]]), s.Matrix([0, 0, 1]), 0),
        (s.Matrix([[1, z], [0, 1], [1, z]]), s.Matrix([1, 0, 1]), 1),
        (s.Matrix([[z**2, 0], [0, z+1]]), s.Matrix([1, 1]), z**2*(z+1)),
    ]
    for A, e, expected in examples:
        cert = target_certificate(A, e, z)
        assert s.expand(cert["annihilator"]-expected) == 0
        counts["synthetic_cases"] += 1
        if expected != 0:
            ratio = s.cancel(determinantal_divisor(A, A.cols, z)/
                             determinantal_divisor(A.row_join(e), A.cols, z))
            assert s.expand(ratio-expected) == 0
            counts["minor_ratios"] += 1
    # Real source targets, not arbitrary Smith factors or just rank dimensions.
    native = []
    for P, expected in [(x+y**2, 1), (x+x**2*y, z), (x+x**2*y**2, 0)]:
        pc = build_pencil(P)
        cert = target_certificate(pc.matrix, pc.target, z)
        assert s.expand(cert["annihilator"]-expected) == 0
        counts["native_sources"] += 1
        if expected != 0:
            q = sum(c*x**i*y**j for c, (i,j) in zip(cert["image_witness"], pc.columns))
            q = s.cancel(q.subs(z, pc.source).subs(x, x-pc.shear*y))
            assert s.cancel(jac(P, q)-expected.subs(z, P) if isinstance(expected, s.Basic)
                            else jac(P, q)-expected) == 0
        native.append({"source": str(P), "status": cert["status"],
                       "annihilator": str(cert["annihilator"]), "shape": list(pc.matrix.shape)})
    # Rank remains full at all these specializations; obstruction can disappear.
    t = s.symbols("t")
    families = [(s.Matrix([[1+t*z]]), s.Matrix([1]), {0: 1, 1: z+1, 2: z+s.Rational(1,2)}),
                (s.Matrix([[1],[t*z]]), s.Matrix([1,0]), {0:1, 1:0, 2:0}),
                (s.Matrix([[z,t],[0,z]]), s.Matrix([0,1]), {0:z, 1:z**2, 2:z**2})]
    for A, e, expected_values in families:
        H, b = polynomial_image_matrix(A, e, z)
        for value, expected in expected_values.items():
            Av = A.subs(t,value)
            cert = target_certificate(Av, e, z)
            assert s.expand(cert["annihilator"]-expected) == 0
            Hv = H.subs(t,value)
            assert Hv.rank() == Hv.cols
            assert (Hv.rank() == Hv.row_join(b).rank()) == (expected == 1)
            counts["specializations"] += 1
    for call in [lambda: target_certificate(s.Matrix([[0]]), s.Matrix([1]), z),
                 lambda: determinantal_divisor(s.eye(10), 5, z, max_minors=1),
                 lambda: polynomial_image_matrix(s.eye(10), s.ones(10,1), z, max_entries=1)]:
        try:
            call()
        except (ValueError, RuntimeError):
            counts["explicit_rejections"] += 1
        else:
            raise AssertionError("Expected a scope/resource rejection")
    names = ["target_class_certificates.py", "check_target_class_certificates.py", "native_mate_pencil.py"]
    print(json.dumps({"status": "PASS_EXACT_CONTROLS", "scope": "Not independent review or a uniform JC2 theorem",
        "python": platform.python_version(), "sympy": s.__version__, "counts": counts,
        "native_sources": native, "elapsed_seconds": round(time.monotonic()-start,3),
        "sha256": {p:hashlib.sha256(Path(__file__).with_name(p).read_bytes()).hexdigest() for p in names},
        "full_repository_gate": "NOT_RUN_PARTIAL_CONNECTOR_CHECKOUT", "independent_review": "PENDING"}, indent=2))

if __name__ == "__main__":
    main()
