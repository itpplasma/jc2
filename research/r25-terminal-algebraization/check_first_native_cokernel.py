#!/usr/bin/env python3
"""Exact first-native-boundary computation for R25.

Scope: the (u,v;r,s)=(2,3;2,3), delta=4 terminal sector only.
This verifies the coefficient-space calculation at terminal order n=6,
the prefix-stratified restricted Bezout ranks, and the constant-prefix
inhomogeneous obstruction.  It is not an unrestricted JC2 proof.
"""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import sympy as S

W = S.symbols("W")
A, B, beta, b, astar = S.symbols("A B beta b astar")
checks = []

def check(name, cond):
    checks.append({"name": name, "pass": bool(cond)})

def polyvec(p, deg=4):
    p = S.Poly(S.expand(p), W)
    return [p.nth(j) for j in range(deg+1)]

def monomial_coeff(i, k, power, a, c):
    """Coeff of t^power after x=t z, y=t^-2/z,
       z=1+a*t^2+c*t^3+t^4*W."""
    q = i - 2*k
    e = i - k
    d = power - q
    if d < 0:
        return S.S.Zero
    ans = S.S.Zero
    for na in range(d//2 + 1):
        for nc in range(d//3 + 1):
            rem = d - 2*na - 3*nc
            if rem < 0 or rem % 4:
                continue
            nw = rem//4
            m = na + nc + nw
            ans += (
                S.binomial(e, m)
                * S.factorial(m)
                / (S.factorial(na)*S.factorial(nc)*S.factorial(nw))
                * a**na * c**nc * W**nw
            )
    return S.expand(ans)

def fresh_space(imax, kmax, a, c, n=6):
    mons = [(i,k) for i in range(imax+1) for k in range(kmax+1)]
    minq = min(i-2*k for i,k in mons)
    rows = []
    for power in range(minq, n):
        polys = [S.Poly(monomial_coeff(i,k,power,a,c), W) for i,k in mons]
        deg = max((p.degree() if not p.is_zero else -1) for p in polys)
        for d in range(deg+1):
            rows.append([p.nth(d) for p in polys])
    M = S.Matrix(rows)
    ns = M.nullspace()
    imgs = []
    for v in ns:
        p = S.expand(sum(v[j]*monomial_coeff(*mons[j],n,a,c)
                         for j in range(len(mons))))
        if p != 0:
            imgs.append(p)
    dmax = max(S.Poly(p,W).degree() for p in imgs)
    I = S.Matrix([[S.Poly(p,W).nth(d) for p in imgs]
                  for d in range(dmax+1)])
    basis = []
    for col in I.columnspace():
        basis.append(S.expand(sum(col[d]*W**d for d in range(col.rows))))
    return basis, I.rank()

def same_span(got, expected, deg=4):
    G = S.Matrix.hstack(*[S.Matrix(polyvec(p,deg)) for p in got])
    E = S.Matrix.hstack(*[S.Matrix(polyvec(p,deg)) for p in expected])
    return G.rank() == E.rank() == S.Matrix.hstack(G,E).rank()

def bezout_rank(VP, VQ):
    Aprime = 2*W
    Bprime = 3*beta*W**2 + b
    imgs = [S.expand(u*Bprime) for u in VP]
    imgs += [S.expand(-Aprime*v) for v in VQ]
    M = S.Matrix.hstack(*[S.Matrix(polyvec(p,4)) for p in imgs])
    return M.rank(), M

def direct_terminal(expr, prefix, x, y, t, order=7):
    z = prefix + t**4*W
    return S.series(expr.subs({x:t*z, y:t**-2/z}, simultaneous=True),
                    t, 0, order).removeO().expand()

# 1. Constant prefix A=B=0.
P0, rp0 = fresh_space(4,6,S.S.Zero,S.S.Zero)
Q0, rq0 = fresh_space(6,9,S.S.Zero,S.S.Zero)
check("constant_prefix_P_space",
      rp0 == 2 and same_span(P0,[W,W**2]))
check("constant_prefix_Q_space",
      rq0 == 4 and same_span(Q0,[1,W,W**2,W**3]))
r0, M0 = bezout_rank([W,W**2],[1,W,W**2,W**3])
check("constant_prefix_bezout_rank_4", r0 == 4)
check("constant_prefix_image_has_zero_constant",
      all(S.Poly(S.expand(p),W).nth(0)==0
          for p in [u*(3*beta*W**2+b) for u in [W,W**2]]
          + [-2*W*v for v in [1,W,W**2,W**3]]))

# The full n=6 recurrence.  In the normalized nodal jet only a_3=astar
# and b_3=(3/2) beta astar W are nonzero below order 6.
F6 = S.expand(3*astar*S.diff(S.Rational(3,2)*beta*astar*W,W))
check("constant_prefix_F6", S.factor(F6-S.Rational(9,2)*beta*astar**2)==0)
# kappa*t^2/(1+t^4 W) has no t^5 coefficient, so RHS = -F6.
check("constant_prefix_endpoint_not_in_image",
      S.Poly(-F6,W).nth(0) != 0)

# 2. h=1+A t^2, A != 0.
PA, rpA = fresh_space(4,6,A,S.S.Zero)
QA, rqA = fresh_space(6,9,A,S.S.Zero)
expPA = [W-2*A**2,(W-2*A**2)*(W+A**2)]
expQA = expPA + [1,(W-A**2)**3]
check("t2_prefix_P_space", rpA == 2 and same_span(PA,expPA))
check("t2_prefix_Q_space", rqA == 4 and same_span(QA,expQA))
rA, MA = bezout_rank(expPA,expQA)
check("t2_prefix_bezout_surjective", rA == 5)
minorA = S.factor(MA[:,[0,2,3,4,5]].det())
check("t2_prefix_nonzero_minor", S.factor(minorA + 32*A**2*b)==0)

# 3. h=1+B t^3, B != 0.
PB, rpB = fresh_space(4,6,S.S.Zero,B)
QB, rqB = fresh_space(6,9,S.S.Zero,B)
check("t3_prefix_P_space", rpB == 2 and same_span(PB,[1,W**2]))
check("t3_prefix_Q_space", rqB == 4 and same_span(QB,[1,W,W**2,W**3]))
rB, MB = bezout_rank([1,W**2],[1,W,W**2,W**3])
check("t3_prefix_bezout_surjective", rB == 5)

# 4. Generic h=1+A t^2+B t^3 with B != 0.
PAB, rpAB = fresh_space(4,6,A,B)
QAB, rqAB = fresh_space(6,9,A,B)
q2 = W**2 - 4*A**2*W + 4*A**4 + 3*A*B**2
check("generic_prefix_P_space",
      rpAB == 2 and same_span(PAB,[1,q2]))
check("generic_prefix_Q_space",
      rqAB == 4 and same_span(QAB,[1,W,W**2,W**3]))
rAB, MAB = bezout_rank([1,q2],[1,W,W**2,W**3])
check("generic_prefix_bezout_surjective", rAB == 5)

# 5. Direct native witnesses, an independent substitution oracle.
x,y,t = S.symbols("x y t")
wits0 = [
    (x**2*(x**2*y-1), W, 4,6),
    (y*(x**2*y-1)**2, W**2, 4,6),
    (x**6, 1, 6,9),
    (y**3*(x**2*y-1)**3, W**3, 6,9),
]
for j,(f,target,ix,iy) in enumerate(wits0):
    pol = S.Poly(S.expand(f),x,y)
    check(f"constant_witness_{j}_rectangle",
          all(i<=ix and k<=iy for (i,k),cc in pol.terms() if cc))
    ser = direct_terminal(f, S.S.One, x,y,t)
    check(f"constant_witness_{j}_lower_vanish",
          all(S.expand(ser).coeff(t,n)==0 for n in range(-20,6)))
    check(f"constant_witness_{j}_t6",
          S.expand(ser).coeff(t,6) == target)

witsA = [
    (x**2*(x**2*y-x**2-1), W-2, 4,6),
    ((x**2*y-x**2-1)*(x**2*y**2+x**2*y+x**2-y-2),
     (W-2)*(W+1), 4,6),
    (x**6, 1, 6,9),
    ((x**2*y**2-y-1)**3, (W-1)**3, 6,9),
]
for j,(f,target,ix,iy) in enumerate(witsA):
    pol = S.Poly(S.expand(f),x,y)
    check(f"t2_witness_{j}_rectangle",
          all(i<=ix and k<=iy for (i,k),cc in pol.terms() if cc))
    ser = direct_terminal(f, 1+t**2, x,y,t)
    check(f"t2_witness_{j}_lower_vanish",
          all(S.expand(ser).coeff(t,n)==0 for n in range(-20,6)))
    check(f"t2_witness_{j}_t6",
          S.expand(ser).coeff(t,6) == S.expand(target))

failed = [c for c in checks if not c["pass"]]
report = {
    "status": "FAIL" if failed else "PASS",
    "checks": len(checks),
    "passed": len(checks)-len(failed),
    "failed": failed,
    "scope": "(u,v;r,s)=(2,3;2,3), delta=4, first native terminal boundary n=6 only",
}
try:
    report["checker_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
except Exception:
    pass
print(f"{report['status']}: {report['passed']}/{report['checks']} exact checks")
for f in failed:
    print(f)
if __name__ == "__main__":
    out = Path(__file__).with_name("first-native-cokernel-verification.json")
    out.write_text(json.dumps(report, indent=2)+"\n")
    raise SystemExit(bool(failed))
