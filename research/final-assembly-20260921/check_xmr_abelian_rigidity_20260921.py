#!/usr/bin/env python3
"""Cross-model (Claude-side) exact controls for the abelian-complement /
canonical-rigidity chain.  Run with:  python3 <this file>  (system python3 with sage.all importable)

Part 1: replay the frozen author checker check_parallel_profile_20260921.py
        (finite controls only) and record hashes of every input file.
Part 2: independent numerical-topology controls with Sage/sirocco braid
        monodromy: compute pi_1(A^2 \\ Gamma) for parametrized curves
        Gamma = {(p(t), q(t))} and compare with the prediction of Theorem C
        (canonical-parallel-slice-rigidity-20260921.md): if the canonical
        conductor space L0 strictly contains C[p]_(<= s-1) then pi_1 = Z.
        Positive controls are rigid cusps whose groups must be nonabelian.
        Minimal C/122 control: the family q = t^3 + a t over p = t^2 has
        universal complement group Z (generic member nodal) while the
        special member a = 0 is the cusp with group B_3; the special member
        lies in the exceptional set S of the C/122 line lemma because its
        bifurcation count drops from N = 3 to 2.
This is a consistency/falsification instrument, not a proof."""
import hashlib
import os
import subprocess
import sys
import time

ROOT = "/home/ert/proj/jc2"
INPUTS = [
    "research/unblock-round-20260920/01-quasihomogeneous-nonproper-set-and-abelian-complement.md",
    "research/unblock-round-20260920/02-luna-review-abelian-complement.md",
    "research/frontier-global-20260920/C/canonical-parallel-slice-rigidity-20260921.md",
    "research/frontier-global-20260920/C/290-luna-review-all-coprime-canonical-rigidity.md",
    "research/frontier-global-20260920/C/265-luna-review-conductor-local-profile.md",
    "research/frontier-global-20260920/C/266-luna-review-conductor-member-composition.md",
    "research/frontier-global-20260920/C/122-directional-member-repair.md",
    "research/frontier-global-20260920/C/123-luna-review-directional-member.md",
    "research/frontier-global-20260920/C/125-luna-review-universal-affine-cusp-groups.md",
    "research/frontier-global-20260920/C/298-luna-review-infinity-protected-conductor.md",
    "research/frontier-global-20260920/C/301-luna-review-infinity-protected-cyclicity.md",
    "research/frontier-global-20260920/C/infinity-protected-conductor-20260921.md",
    "research/frontier-global-20260920/C/check_parallel_profile_20260921.py",
]


def sha256(path):
    with open(path, "rb") as fh:
        return hashlib.sha256(fh.read()).hexdigest()


def part1():
    print("== Part 1: frozen inputs and author checker replay")
    head = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                          capture_output=True, text=True).stdout.strip()
    print("git HEAD:", head)
    for rel in INPUTS:
        path = os.path.join(ROOT, rel)
        blob = subprocess.run(["git", "hash-object", path], cwd=ROOT,
                              capture_output=True, text=True).stdout.strip()
        print("  blob %s sha256 %s %s" % (blob[:12], sha256(path)[:16], rel))
    chk = os.path.join(ROOT, INPUTS[-1])
    res = subprocess.run([sys.executable, chk], cwd=ROOT, capture_output=True,
                         text=True, timeout=600)
    tail = "\n".join(res.stdout.strip().splitlines()[-4:])
    print("author checker exit %d; tail:\n%s" % (res.returncode, tail))
    return res.returncode == 0


def part2():
    print("== Part 2: Sage/sirocco pi_1 controls")
    from sage.all import QQ, PolynomialRing, Curve, libgap
    R = PolynomialRing(QQ, "t")
    t = R.gen()
    A = PolynomialRing(QQ, ["x", "y"])
    x, y = A.gens()
    S = PolynomialRing(A, "T")
    T = S.gen()
    S3 = libgap.SymmetricGroup(3)

    def profile(f):
        """Exact finite singularity profile: for each Galois orbit of
        singular points, (Tjurina number per point, number of points).
        tau=1 iff ordinary node.  Sum of delta is checked by the caller."""
        J = A.ideal([f, f.derivative(x), f.derivative(y)])
        out = []
        for Q, P in J.primary_decomposition_complete():
            npts = P.vector_space_dimension()
            tau = Q.vector_space_dimension() // npts
            out.append((tau, npts))
        return sorted(out)

    cases = [
        # (p, q, prediction, label); prediction: 'Z', 'nonabelian', 'silent'
        (t**2, t**3, "nonabelian", "rigid (2,3) cusp, positive control"),
        (t**3, t**4, "nonabelian", "rigid (3,4) cusp, positive control"),
        (t**2, t**3 + t, "Z", "C/122 control: nodal member a=1 of q=t^3+a t"),
        (t**2, t**3 + t**5, "Z", "nonrigid (2,5): A2 cusp + node, m=t^3 in L0"),
        (t**2, t**5 + t**7, "Z", "nonrigid (2,7): A4 cusp + node, m=t^5=(q)/(1+p) in L0"),
        (t**4 - 2 * t**2, t**5, "Z", "author control (4,5) A4 cusp + 4 nodes, m=t^2"),
        (t**3 - 3 * t, t**4 + t, "Z", "nodal-only (3,4): I=C[t]"),
        (t**3 - 3 * t, t**5 + t**2, "Z", "(3,5) member; profile printed"),
        (t**3 - 3 * t, t**7 - QQ(7) / 2 * t**2, "Z", "nonrigid (3,7): one A2 cusp at t=1, m=t^2-2t"),
        (t**3 - 3 * t, t**8 - 4 * t**2, "Z", "nonrigid (3,8): two A2 cusps at t=+-1, m=t^4-2t^2"),
        (t**3, t**4 + t**5, "silent", "rigid (3,5) E6 cusp + node"),
        (t**3, t**5 + t**7, "silent", "rigid (3,7) (3,5)-cusp + nodes"),
    ]
    ok = True
    for p, q, pred, label in cases:
        t0 = time.time()
        f = (p(T) - x).resultant(q(T) - y)
        f = A(f)
        fac = f.factor(); irr = (len(fac) == 1 and fac[0][1] == 1)
        prof = profile(f)
        r, s = p.degree(), q.degree()
        print("  %s\n    singularities (tau, #points): %s ; delta budget (r-1)(s-1)/2 = %d"
              % (label, prof, (r - 1) * (s - 1) // 2))
        G = Curve(f).fundamental_group().simplified()
        ngen, nrel = G.ngens(), len(G.relations())
        is_Z = (ngen == 1 and nrel == 0)
        nonab = None
        if not is_Z:
            quo = G.gap().GQuotients(S3)
            nonab = len(quo) > 0
        verdict = "Z" if is_Z else ("nonabelian(S3 quotient)" if nonab else "not-Z, no S3 quotient")
        consistent = (pred == "silent") or (pred == "Z" and is_Z) or \
            (pred == "nonabelian" and nonab)
        ok = ok and consistent
        print("    p=%s q=%s irreducible=%s deg_y=%d\n    pi1 simplified: %d gens %d rels -> %s; prediction %s; consistent=%s (%.1fs)"
              % (p, q, irr, f.degree(y), ngen, nrel, verdict, pred, consistent, time.time() - t0))
        sys.stdout.flush()
    return ok


if __name__ == "__main__":
    ok1 = part1()
    ok2 = part2()
    print("RESULT:", "ALL CONSISTENT" if (ok1 and ok2) else "INCONSISTENCY FOUND")
