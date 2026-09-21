#!/usr/bin/env python3
"""Bilinear Keller search inside the chart ring O(Y(q,n,beta)).

Target system (exact): P in V_{<=a}, Q in V_{<=b} (V = O(Y) cap C[x,y] with
bounded y-degree; the x-degree bound Dx = floor(n*Dy/q) is forced, see
02-result.md Lemma 2), Jac_(x,y)(P,Q) = 1 (kappa != 0 normalised to 1 by
scaling P; translations normalised by P(0,0) = Q(0,0) = 0).  By the transport
identity (controls.py C4) this is the same as Jac_(c,u)(Pi) = q u^(e-1) for
Pi = (P,Q) o theta.  Solved by a reduced Groebner basis (msolve, -g 2) over
F_p (p = 32003 or 1073741827) or over Q (p = 0); GB = [1] means EMPTY.

Modes (solver controls):
  full   : regularity imposed on both P and Q            (target; expected empty)
  none   : no regularity (all polynomials)               (must be NONEMPTY: automorphisms)
  Ponly  : regularity on P only                          (must be NONEMPTY: (y, -x))
  Qonly  : regularity on Q only                          (must be NONEMPTY)
The solution set (if any) is a union of GL_2-type orbits; emptiness is unaffected.
"""
import sys, subprocess, os, time, argparse
from fractions import Fraction
from math import lcm
from chart_ring import regular_subspace, jac, fmt

def basis(q, n, beta, Dy, regular):
    Dx = (n * Dy) // q
    if regular:
        B, mons = regular_subspace(q, n, beta, Dx, Dy)
    else:
        mons = [(i, j) for j in range(Dy + 1) for i in range(Dx + 1)]
        B = [{m: Fraction(1)} for m in mons]
    B2 = []
    for P in B:
        P = {k: v for k, v in P.items() if k != (0, 0)}  # translation normalisation
        if P:
            B2.append(P)
    return B2

def build_equations(q, n, beta, a, b, mode):
    BP = basis(q, n, beta, a, mode in ("full", "Ponly"))
    BQ = basis(q, n, beta, b, mode in ("full", "Qonly"))
    NA, NB = len(BP), len(BQ)
    # Jac(P,Q) = sum_ij a_i b_j Jac(g_i, h_j); collect by monomial
    eqs = {}  # monomial -> {(i,j): coeff}
    for i, g in enumerate(BP):
        for j, h in enumerate(BQ):
            J = jac(g, h)
            for m, v in J.items():
                eqs.setdefault(m, {})[(i, j)] = v
    return BP, BQ, eqs

def msolve_input(BP, BQ, eqs, char):
    NA, NB = len(BP), len(BQ)
    vars_ = [f"a{i}" for i in range(NA)] + [f"b{j}" for j in range(NB)]
    lines = [",".join(vars_), str(char)]
    polys = []
    allmons = set(eqs) | {(0, 0)}
    for m in sorted(allmons):
        terms = dict(eqs.get(m, {}))
        const = Fraction(-1) if m == (0, 0) else Fraction(0)
        den = 1
        for v in terms.values():
            den = lcm(den, v.denominator)
        den = lcm(den, const.denominator)
        parts = [f"{int(v * den):+d}*a{i}*b{j}" for (i, j), v in terms.items()]
        if const != 0:
            parts.append(f"{int(const * den):+d}")
        if parts:
            polys.append("".join(parts).lstrip("+"))
    lines.append(",\n".join(polys))
    return "\n".join(lines) + "\n", NA, NB

def run(q, n, beta, a, b, mode, char, timeout, workdir, threads=1):
    BP, BQ, eqs = build_equations(q, n, beta, a, b, mode)
    src, NA, NB = msolve_input(BP, BQ, eqs, char)
    tag = f"ks_q{q}_n{n}_b{'_'.join(f'{k}-{v}' for k, v in beta.items()) or '0'}_a{a}_b{b}_{mode}_p{char}"
    fn = os.path.join(workdir, tag + ".ms")
    fo = os.path.join(workdir, tag + ".out")
    with open(fn, "w") as f:
        f.write(src)
    t = time.time()
    r = subprocess.run(["timeout", str(timeout), "msolve", "-g", "2", "-t", str(threads), "-f", fn, "-o", fo],
                       capture_output=True, text=True)
    dt = time.time() - t
    status = "TIMEOUT/ERROR"
    if r.returncode == 0 and os.path.exists(fo):
        body = "".join(l for l in open(fo) if not l.startswith("#")).strip()
        if body.replace(" ", "").startswith("[1]"):
            status = "EMPTY"
        elif body:
            status = f"NONEMPTY(GB size={body.count(',')+1})"
    print(f"q={q} n={n} e={n-q} beta={ {k: str(v) for k, v in beta.items()} } (a,b)=({a},{b}) mode={mode} char={char} NA={NA} NB={NB} neqs={len(eqs)}: {status}  [{dt:.1f}s]", flush=True)
    return status, dt

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--q", type=int, default=1)
    ap.add_argument("--n", type=int, default=3)
    ap.add_argument("--beta", type=str, default="1:1")  # k:b_k,k:b_k  ('' for beta=0)
    ap.add_argument("--a", type=int, default=2)
    ap.add_argument("--b", type=int, default=1)
    ap.add_argument("--mode", type=str, default="full")
    ap.add_argument("--char", type=str, default="32003")
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--workdir", type=str, default="/mnt/storage/claude-scratch/jc2/one-prime")
    A = ap.parse_args()
    beta = {int(t.split(":")[0]): Fraction(t.split(":")[1]) for t in A.beta.split(",")} if A.beta else {}
    run(A.q, A.n, beta, A.a, A.b, A.mode, A.char, A.timeout, A.workdir, A.threads)
