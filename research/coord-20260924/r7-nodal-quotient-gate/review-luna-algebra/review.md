# Independent algebra review: uniform trigonal nodal deformation

Date: 24 September 2026.

## Frozen input

Reviewed `proof.md`, §§1–3 only, at base commit
`f1911d2ffbfff5848133ab08b5ece90c9b4b7866`.
Proof SHA-256:
`d1ada349b903a29f4111b323d74453bdce589ec247346c59b9472db91675bb78`.
Candidate patch SHA-256:
`cf969e20a834769d67fb9ad058dd262ba6758f6412d9495605249f11fc5782b6`.
The proof and patch hashes match `freeze.json`; all entries in
`sources.sha256` verify. The source-set digest is the one recorded in
`freeze.txt`. No authoritative project state was changed.

## Verdict

**PASS-WITH-SCOPE: §§1–3.** The collision parametrization, polynomial
Wronskian, degree/cusp budget, saturated auxiliary member, and generic-pencil
return to the original exact cusp profile are valid under the stated
hypotheses. The result establishes the claimed nodal deformation. This review
does not pass §§4–5 or their topological and actual-source applications.

## Independent algebra check

For distinct roots of `t^3+t^2=x`, put `u=t+z`. The equality of the
quadratic factor gives `tz=u(u+1)`, hence `x=-u(u+1)^2` and
`(t-z)^2=-u(3u+4)`. Reducing `q=tB(p)+t^2C(p)` gives
`(q(t)-q(z))/(t-z)=B(x)+uC(x)`. The two endpoint factors therefore encode
the required odd jets, with orders `a,b`.

The coefficient-space dimensions are `N=2m+1` for `s=3m+1` and
`N=2m+2` for `s=3m+2`. Differentiating the three root values on the
unramified cubic cover and reducing modulo `t^3+t^2-x` gives the stated
Wronskian polynomial

`J=2B^2-(9x+2)BC+6xC^2+x(4-27x)(BC'-B'C)`.

The leading terms give `deg J<=N-1`; in the `s=3m+2` row the top terms of
`BC'-B'C` cancel. Nonvanishing follows because the root-difference pair
carries the irreducible standard representation of the transitive `S3`
monodromy. A zero Wronskian would make the pair lie in a constant line;
continuation would make that line invariant, unless all three values agree
identically, which forces `B=C=0`.

At a simple branch value, the colliding difference has order
`x^(k+1/2)`, the Vandermonde has order `1/2`, and the third-sheet difference
is bounded. The Wronskian consequently has order at least `k`. Thus
`x^a(x-4/27)^b` divides nonzero `J`, and `a+b<=N-1`.

Choose `a*>=a,b*>=b` with `a*+b*=N-1`. The `N-1` homogeneous jet
conditions have a nonzero solution. Degree and nonvanishing force its
Wronskian to be exactly a nonzero multiple of
`x^a*(x-4/27)^b*`. A dropped top degree would reduce the coefficient-space
Wronskian bound by one and contradict this degree. The same exact Wronskian
forces exact endpoint cusp orders: if the third value joined an endpoint
cusp, its analytic difference from the pair average would vanish there and
raise the Wronskian order. Away from the endpoints, a repeated pair contact
or triple image makes the Wronskian vanish. Thus the auxiliary member has
only ordinary residual nodes.

Let the residual collision polynomial of the original member and that of
the auxiliary member be `R` and `R*`. The latter has only simple roots
away from the diagonal endpoints; `R` is nonzero at those endpoints by the
original isolated-cusp hypothesis. Hence `gcd(R,R*)` is squarefree. After
dividing by this gcd, the two remaining pencil members are coprime; their
ratio is a nonconstant rational function unless they are proportional.
Only finitely many pencil parameters then give a repeated root. In the
proportional case the common polynomial is squarefree, so the general member
is squarefree as well. Exact cusp coefficients, degree, and endpoint
separation persist for sufficiently small parameter. This yields arbitrarily
nearby members with the original exact cusp orders and simple residual
collisions.

## Scope qualification

The final no-triple assertion for the nearby member is a separate openness
step. It is valid provided the cited C/258 residual-incidence argument is
applied specifically to the triple-image incidence near the given member:
fixed nonzero cusp jets control the endpoint limits, and coprimality of the
degrees controls escape to infinity. It does not require the original
higher contacts to be ordinary nodes. The proof text states this restricted
use, so it does not create a gap in §§1–3.

The exact oracle and mutation record in the frozen packet are consistent
with the displayed identity; they are corroborative only, not the universal
proof. I did not assess the Artin quotient, marked transport, or source/Euler
contradiction.
