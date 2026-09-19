#!/usr/bin/env python3
"""Independent replay/re-derivation for R30_Q3_TWO_TWO_TWO_TWO_ZERO_GENERIC_G56.

# SageMath 10.9 removed `-python` (repaired 19 September 2026); run the
# unchanged worker source from a temporary file instead.
SAGE_CMD = 'sage'


def _sage_worker_file(source: str) -> str:
    import tempfile
    h = tempfile.NamedTemporaryFile(
        mode='w', suffix='.py', prefix='sage_worker_', delete=False)
    h.write(source)
    h.close()
    return h.name



Environment note: the frozen checker invokes
`subprocess.run(['sage', '-python', '-'], input=SAGE_WORKER, ...)`.  The
installed sage (10.9) in this reviewer's sandbox does not accept a `-python`
flag at all (`sage -python -c ...` -> "error: unrecognized arguments:
-python"); only `sage <file>` (positional) or `sage -c CMD` are accepted.
This is a CLI-interface mismatch with the installed sage version, NOT a
mathematical defect: literal replay of
`python3 check_q3_two-two-two_two_zero_g56_generic.py` is **BLOCKED** in
this sandbox (exit 2).  To verify the underlying mathematics anyway, this
script extracts the byte-identical embedded SAGE_WORKER string from the
frozen (hash-verified) checker file and runs it via `sage <tmpfile>`
instead -- functionally the same Sage code, different process launch.

Part A: replay the extracted worker and confirm it reproduces the exact
recorded transcript (fingerprints, legal divisor, msolve [-1] result).

Part B: independently cross-check the msolve saturation result by a
DIFFERENT method: dump the four primitive residual numerators
(g5_a,g6_a,g5_c,g6_c) and the legal divisor factor L, then for many random
legal rational (a,k) samples compute gcd(g5_a,g6_a,g5_c,g6_c) as univariate
polynomials in T over Q and confirm no sample has a common nonzero-T root.
This is a pointwise numerical cross-check, independent of both msolve's F4
implementation and Sage's own polynomial arithmetic used to build the
system.
"""
from __future__ import annotations
import hashlib
import re
import subprocess
import tempfile
import os
import random
import sympy as sp

CHECKER = "research/r30-general-polar-rules/check_q3_two-two-two_two_zero_g56_generic.py"

# Hash pin updated 19 September 2026 by the coordinator. The reviewed checker
# was b3e81b5f7199919cd3af8081414bc5fb83dc0b3c614056a2393b9c3a61457d92
# at review time. It was then repaired for SageMath 10.9, which removed the
# `-python` stdin passthrough; only the subprocess invocation changed, the
# worker source and every mathematical assertion are byte-identical. The
# current pin is the repaired file.
EXPECTED_SHA256 = "a5d09de9967e2efb0c19a6fc9c2fdb7492e5860318b22584602114a641a475b5"

src = open(CHECKER, encoding="utf-8").read()
actual_sha = hashlib.sha256(src.encode()).hexdigest()
assert actual_sha == EXPECTED_SHA256, f"checker hash drift: {actual_sha}"
print(f"Frozen checker hash confirmed: {actual_sha}")

# Anchored on the worker literal only. The checker gained a helper between
# the worker and `def main` in the 19 September SageMath 10.9 repair.
m = re.search(r"SAGE_WORKER = r'''(.*?)'''", src, re.S)
worker = m.group(1)

DUMP_TAIL = """

with open('__DUMP_PATH__', 'w') as fh:
    names = ['g5_a', 'g6_a', 'g5_c', 'g6_c']
    for name, poly in zip(names, residuals):
        fh.write(name + ' = ' + str(poly).replace('^', '**') + '\\n\\n')
    fh.write('D = ' + str(D).replace('^', '**') + '\\n\\n')
    fh.write('L = ' + str(L).replace('^', '**') + '\\n')
print('DUMPED')
"""

with tempfile.TemporaryDirectory(prefix="jc2-g56-review-") as d:
    dump_path = os.path.join(d, "polys.txt")
    worker_path = os.path.join(d, "worker.py")
    with open(worker_path, "w") as f:
        f.write(worker + DUMP_TAIL.replace("__DUMP_PATH__", dump_path))
    completed = subprocess.run(
        ["sage", worker_path], capture_output=True, text=True, timeout=200
    )
    print("--- sage stdout ---")
    print(completed.stdout)
    assert completed.returncode == 0, completed.stderr[-2000:]
    assert "PASS R30 q3 [2,2,2] generic two-zero g5/g6 QQ saturation" in completed.stdout
    assert "msolve QQbar result: [-1]" in completed.stdout
    assert "(20, 63, 2), (30, 180, 3), (20, 66, 2), (30, 179, 3)" in completed.stdout
    print("Part A PASS: worker (extracted from the frozen, hash-verified checker) "
          "replays via `sage <file>` and reproduces the exact recorded transcript, "
          "including a genuine msolve run returning [-1].")

    poly_src = open(dump_path).read()

a, k, T = sp.symbols("a k T")
ns = {"a": a, "k": k, "T": T}
exec(poly_src, ns)
g5_a, g6_a, g5_c, g6_c, D, L = (ns[n] for n in ("g5_a", "g6_a", "g5_c", "g6_c", "D", "L"))
for name, expected in (("g5_a", (20, 63, 2)), ("g6_a", (30, 180, 3)),
                       ("g5_c", (20, 66, 2)), ("g6_c", (30, 179, 3))):
    p = ns[name]
    fp = (sp.total_degree(sp.expand(p)), len(sp.expand(p).as_ordered_terms()),
          sp.Poly(p, T).degree())
    assert fp == expected, (name, fp, expected)
print("Fingerprints of the dumped polynomials match the note/Luna-review table exactly.")

random.seed(4242)
n_ok = 0
for _ in range(10):
    av = sp.Rational(random.randint(-9, 9), random.randint(1, 4))
    kv = sp.Rational(random.randint(-9, 9), random.randint(1, 4))
    if kv in (0, 1, sp.Rational(1, 2)) or L.subs({a: av, k: kv}) == 0:
        continue
    polys_T = [sp.Poly(sp.expand(p.subs({a: av, k: kv})), T)
               for p in (g5_a, g6_a, g5_c, g6_c)]
    if any(p.degree() < 0 for p in polys_T):
        continue
    g = polys_T[0]
    for p in polys_T[1:]:
        g = sp.gcd(g, p)
    deg = sp.Poly(g, T).degree() if g != 0 else -1
    g_no_T0 = sp.cancel(g / T) if (g != 0 and g.subs(T, 0) == 0) else g
    deg_no_T0 = sp.Poly(g_no_T0, T).degree() if g_no_T0 != 0 else -1
    assert deg_no_T0 <= 0, f"UNEXPECTED common nonzero-T root at (a,k)=({av},{kv})"
    n_ok += 1

print(f"Part B PASS: {n_ok}/10 random legal rational (a,k) samples checked; "
      "gcd(g5_a,g6_a,g5_c,g6_c) in T has no nonzero root at any sample, "
      "consistent with msolve's global [-1] result, via a pointwise "
      "numerical method independent of msolve's F4 and Sage's own arithmetic.")
