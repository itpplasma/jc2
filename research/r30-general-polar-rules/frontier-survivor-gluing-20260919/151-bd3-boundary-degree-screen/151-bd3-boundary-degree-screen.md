# BD-3: exact `Y_a` boundary-restriction and degree screen

19 September 2026. **EXACT-COMPUTATION-SCOPED; independent Luna Max review
pending.** This is the bounded CAS task requested by packet 08. It reuses the
existing `check_surface_component.py` controls and does not run a generic mate
solver.

## Claim and scope

Under the finite `Y_a` reconstruction contract from
`frontier-cross-domain-20260919/08-boundary-degree-versus-sheet-degree.md`,

\[
 E=\{q=w=0,r=a\}\simeq\mathbb A^1_s,\qquad z|_E=s,
 \]

and

\[
 N=3+C,\quad C\geq1,\qquad
 \deg(P|_E),\deg(Q|_E)\geq N-1\geq3
\]

for a finite Keller normalizer. The checker establishes the following finite
consequences:

1. The complete 15-monomial basis of coordinate-degree at most two in
   `q,w,r,z` restricts to degree at most two on `E`, for `a=1,2,-1`.
   A zero/constant restriction is already disallowed by the contract's
   nonconstant-coordinate requirement; a nonconstant restriction of degree at
   most two violates the degree bound.
2. Two explicit regular boundary pairs have a legal target shear that lowers
   one boundary degree to two or one. The checker verifies the shear preserves
   the original-plane Jacobian, and the resulting coordinate violates the
   finite bound.
3. The packet's monomial cusp controls
   `A=s^m, B=s^(m+1)` for `m=2,...,7` satisfy `C=m-1`, hence `N=m+2`, while
   projection to `A` gives `N<=m+1`; each is an exact contradiction at the
   packet's stated local finite-map input.
4. The old cubic control `(P,Q)=(q,z)` on `Y_1` has generic fiber degree three
   but Jacobian `3*x*y^2+2*y-1`, so it is explicitly non-Keller. Its boundary
   degrees are recorded only as a non-Keller calibration.

## Literal source and reused controls

The surface is checked with

\[
 q=x,\quad w=1+xy,\quad r=y(1+xy),\quad
 z=y\bigl(y(1+xy)-a\bigr),
\]

and the three existing surface relations from
`frontier-native-fiber-trace-20260919/check_surface_component.py`. That
checker is loaded and executed first; its exact status is
`PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW` at the recorded source hash
`2354f4fb5c6fc2a0960d9d8ee0fa3a7bc2fece26d34e192e317c25fcae6170b4`.

The new checker substitutes `q=0,w=0,r=a,z=s` into the relations, forms the
complete basis

\[
1,q,w,r,z,q^2,qw,qr,qz,w^2,wr,wz,r^2,rz,z^2,
\]

and checks all degree statements over exact SymPy expressions. The target
shear controls are

\[
 A=s^3+2s,\quad B=A^2+s^2+1,
 \qquad B\mapsto B-A^2=s^2+1,
\]

and

\[
 B=s^3+1,\quad A=B^2+s,
 \qquad A\mapsto A-B^2=s.
\]

The corresponding target shears preserve the source Jacobian by direct exact
differentiation.

## Replay and evidence

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/151-bd3-boundary-degree-screen/check_bd3_boundary_degree.py
```

The replay receipt is `bd3-boundary-degree-screen.json`; it reports
`PASS_EXACT_BD3_BOUNDARY_SCREEN_WITH_SCOPE`, Python 3.14.6, SymPy 1.14.0,
the base checker digest above, and the new checker digest
`90947816746b592731547a2d8c41750467911a90427f3072494783cc10e9b87b`.

## First unsupported implication and non-claims

The first unsupported bridge is applying the finite-normalizer `Y_a` contract
to an arbitrary hypothetical JC2 source, or covering all degree-at-least-three
non-monomial boundary profiles on `Y_a`. The checker consumes that contract; it
does not derive it, classify all normalizers, prove a finite Keller normalizer
exists, or establish unrestricted JC2. The monomial cusp computation uses the
packet's local mapping-degree/Euler input; the derivative gcd is an exact
replay control, not a source-uniform cusp theorem.

No PLAN, proof-graph, or frozen-check registry file is changed by this task.
