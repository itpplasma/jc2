#!/usr/bin/env python3
"""Local repeated-root polar multiplicity I_alpha. Not a JC2 proof.

Packet-13 family, in the GLOBAL packet-13 coordinates:

    Psi(s,u) = A0(u) + s B0(u) + s^2 C0(u) + s^3 D0(u) + s^4 E0(u)
    A0 = u^6 + a5 u^5 + a4 u^4 + a3 u^3 + a2 u^2 + a1 u + a0
    B0 = b0 + b1 u + b2 u^2
    C0 = c0 + c1 u + c2 u^2 - 2 a4 u^3 - 2 a5 u^4 - 2 u^5
    D0 = d0 - b2 u
    E0 = u^4 + a5 u^3 + a4 u^2 - (c2 + a3) u - (c1 + a2)
    lambda = b1 + d0 != 0

    F = dPsi/du,   G = 4 Psi - s dPsi/ds

For a root alpha of A0 of multiplicity m,

    I_alpha = dim_C C[[s,v]] / (F(s,alpha+v), G(s,alpha+v)),  v = u - alpha.

SCOPE RULE, enforced by construction. The repeated root is NOT translated to
the origin. alpha stays symbolic and the a_i are DERIVED from the factored
A0, then substituted into C0 and E0. Translating u -> u + alpha and reusing
the packet-13 coefficient relations is invalid: `check_translation_scope.py`
exhibits the exact obstruction. Notes 14 and 15 set A0 = u^6 and u^5(u-r),
i.e. alpha = 0, and their conclusions do not transport to general alpha.

The local multiplicity is computed by Singular in the local ring (ds
ordering) over a rational function field in the free parameters.
"""
from __future__ import annotations

import shutil
import subprocess
import tempfile
from pathlib import Path

import sympy as sp

u, v, s_ = sp.symbols("u v s")
A_COEFFS = sp.symbols("a0 a1 a2 a3 a4 a5")
b0, b1, b2, c0, c1, c2, d0 = sp.symbols("b0 b1 b2 c0 c1 c2 d0")
alpha = sp.Symbol("alpha")


def a_from_factored(A0):
    """The packet-13 a_i read off a chosen monic degree-six A0."""
    P = sp.Poly(sp.expand(A0), u)
    if P.degree() != 6 or P.LC() != 1:
        raise ValueError("A0 must be monic of degree exactly 6")
    co = list(reversed(P.all_coeffs()))  # a0 .. a6, a6 == 1
    return dict(zip(A_COEFFS, co[:6]))


def psi(A0):
    """Psi with C0 and E0 rebuilt from THIS A0's coefficients."""
    a = a_from_factored(A0)
    B0 = b0 + b1*u + b2*u**2
    C0 = c0 + c1*u + c2*u**2 - 2*a[A_COEFFS[4]]*u**3 - 2*a[A_COEFFS[5]]*u**4 - 2*u**5
    D0 = d0 - b2*u
    E0 = (u**4 + a[A_COEFFS[5]]*u**3 + a[A_COEFFS[4]]*u**2
          - (c2 + a[A_COEFFS[3]])*u - (c1 + a[A_COEFFS[2]]))
    return sp.expand(A0 + s_*B0 + s_**2*C0 + s_**3*D0 + s_**4*E0)


def polars(A0):
    P = psi(A0)
    F = sp.expand(sp.diff(P, u))
    G = sp.expand(4*P - s_*sp.diff(P, s_))
    return F, G


def _sing(expr) -> str:
    return str(expr).replace("**", "^")


def I_alpha(A0, root, params=("alpha", "b0", "b1", "b2", "c0", "c1", "c2", "d0"),
            subs=None, timeout=600):
    """Local intersection multiplicity of F, G at (s, u) = (0, root).

    `params` are carried as transcendentals in the coefficient field, so the
    answer is the GENERIC value on the stratum that `A0` and `subs` define.
    Returns an int, or -1 for a non-isolated (infinite) local intersection.
    """
    if shutil.which("Singular") is None:
        raise RuntimeError("Singular not found")
    F, G = polars(A0)
    if subs:
        F, G = sp.expand(F.subs(subs)), sp.expand(G.subs(subs))
    Fv = sp.expand(F.subs(u, v + root))
    Gv = sp.expand(G.subs(u, v + root))
    free = {str(x) for x in (Fv.free_symbols | Gv.free_symbols)} - {"s", "v"}
    pars = [p for p in params if p in free]
    ringpars = ("(0," + ",".join(pars) + ")") if pars else "0"
    script = f"""ring r={ringpars},(s,v),ds;
poly F = {_sing(Fv)};
poly G = {_sing(Gv)};
ideal I = F,G;
ideal J = std(I);
int d = vdim(J);
d;
quit;
"""
    with tempfile.NamedTemporaryFile("w", suffix=".sing", delete=False) as fh:
        fh.write(script)
        path = fh.name
    try:
        out = subprocess.run(["Singular", "-q", path], capture_output=True,
                             text=True, timeout=timeout)
        for line in reversed(out.stdout.strip().splitlines()):
            line = line.strip()
            if line.lstrip("-").isdigit():
                return int(line)
        raise RuntimeError(f"no vdim in Singular output: {out.stdout[-400:]} "
                           f"{out.stderr[-400:]}")
    finally:
        Path(path).unlink(missing_ok=True)
