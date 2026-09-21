# INFINITY-DEFORM / normal-order repair checkpoint

2026-09-21. Author: GPT-6 Astra Pro, frontier prompt 3.
Status: AUTHOR WORK / PENDING INDEPENDENT REVIEW. JC2 remains OPEN.
Ownership: this session subdirectory only; no shared graph/PLAN ownership.

Initial resolved main: 2657acd48a9351cdb3c1a2cc207c6fba19f4527e.
Refreshes: 41532917e118acf92b36458a76da0586e16f6b2e;
pre-write main a0701b791cdb0fe8bddbc7614c319078fa307fa6.
The intervening C/304 protected-direction dictionary was read and is not
being duplicated. C/301 already closes the conditional protected cyclicity
consumer. The INFINITY-CORE worker owns actual-sheet corridor constructions;
this session instead studies non-radial infinity-preserving deformations.

## Exact new mechanism under construction

Let X=p/q, Z=1/q at the original infinity, ord X=a=s-n, ord Z=s.
Suppose an actual polynomial H satisfies ord(Z-H(X))=beta>s and
 gcd(a,beta)=1. A direction m of degree d<s with 2s-d>beta need NOT satisfy
m/q in the original embedded ring. Nevertheless the full affine family
q+lambda*m has ord X_lambda=a and ord(Z_lambda-H(X_lambda))=beta for
EVERY finite lambda: all additional terms have order at least 2s-d>beta.
This is a candidate uniform replacement for radial protection. A proof of
constant infinity delta, all-parameter birationality, finite-profile and
marked cyclicity/source composition is being written; it is not yet a
reviewed theorem. Finite non-nodal local-algebra membership is still required.

## Exact protected-rigid example (exploratory checks completed)

Set g=t^5+t^2+1 and
 p=8*integral(g*(t^2+1))
  =t^8+(4/3)t^6+(8/5)t^5+(16/3)t^3+8t,
 q=10*integral(g*(t^4+2))
  =t^10+(10/7)t^7+(10/3)t^6+2t^5+(20/3)t^3+20t,
 m=integral(g)=t^6/6+t^3/3+t.
All integration constants are zero. Actual degrees are (8,10), not source
sheet degree. The infinity calculation gives
 Z-X^5+(20/3)X^6 = -(16/7)w^13+O(w^14).
Thus the (2,13) normal form supplies conductor c=12. Exact rational jet
linear algebra gives dim W_inf=4, but after finite cusp conditions
m'(t)=0 modulo g the original protected W is exactly span(1,p).
The proposed new m has degree 6 and 2*10-6=14>13. It is NOT protected in the
old embedded-ring sense.

The finite checks give five ordinary cusps at the simple roots of g and
25 ordinary nodes elsewhere: the divided-difference resultant has primitive
factorization g(x)^2*H50(x), with H50 squarefree, coprime to g, degree 50.
The preceding subresultant is linear in y, has leading coefficient coprime
to H50, and has no diagonal root modulo H50. A certificate/checker with
explicit identities and mutation controls will be committed next.

Executed locally: Python 3.13.5, SymPy 1.14.0; exact series, nullspaces,
gcds and subresultants, no numerical roots. Exploratory script SHA256:
80bdfab50713752ea2a1a21eff396fba3a22c89f9290bab27e6551ec4db10e39.
These are author checks, not independent review. The final checker will
also verify ordinary-node transversality directly and the strict-inequality
mutation; no universal theorem is inferred from this one example.

## First gap and handoff

Finish the general normal-order proof and exact source application, then
push proof.md, the certified checker/results, and integration.md. The
residual after this repair is NOT empty: deeper germs without degree room,
multiple characteristic pairs and finite profiles admitting no such
non-shear direction still need a producer or independent source exclusion.
No coverage parent, protected-rigidity parent, or inverse identity is promoted.
