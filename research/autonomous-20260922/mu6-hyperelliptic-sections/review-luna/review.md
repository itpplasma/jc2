# Independent proof audit — uniform hyperelliptic sections

Date: 2026-09-22. Review-only; no author, PLAN, graph, route-ledger, or
authoritative state was changed.

## Verdict

PASS, with one non-load-bearing scope wording repair. The frozen all-genus
section theorem and its stated actual-coordinate Keller consumer have no
unsupported load-bearing bridge in scope. The sentence claiming that every
class j(R), for arbitrary R in C(K), is an integral combination of the
classes j(P_i) is broader than the supplied affine-divisor argument. The
argument is complete for the only points used: nonconstant polynomial
sections. Narrow that sentence to polynomial points (or add a separate
denominator/boundary argument). This does not affect the theorem.

The separate ambient-adapter file also passes with scope: it refutes the
abstract-ring-to-ambient-coordinate inference, but its four-node pair is not
a full Keller-source counterexample because its companion C1 violates the
profile projection bound.

## Reviewed scope

Frozen core:

- proof: research/autonomous-20260922/mu6-hyperelliptic-sections/proof.md
- proof SHA256: 4c88514a96c92f8c37b5493c41a98c6bf9f18ec733dd6bdb9d6ba4de8b6d32cf
- base: f933fb8b79578788c4780ea97239bb391400c2ff
- single /dev/null addition patch digest:
  b11d8d8c4a5069b1b1b6070e65d165aabf7b1697f409cf7f59848cce2fd03059

The exact source consumer was checked against the frozen RED-mu6 source
02-result.md (SHA256
bab5c1350c7091362e000f73c393491cb8286b9a3c086589efc2765275ea095d) and
its scoped review (SHA256
9bf96649704cfe3365bd5a7a5e9589c4d61f78554617411ccac24227c718f549).
Lemma T's tangent-node repair is used only as that profile-specific
consumer. The C2 ambient presentation remains an explicit prerequisite, not
an inference from an abstract degree-two ring element.

Companion control:

- control: research/autonomous-20260922/mu6-ambient-adapter/control.md
- SHA256: 50bb2d4538a2eeb997731f827fcdada5eeb25b9b2eb1010d8a92222df021862f
- base: 8f64b9b5b39a5c8edc00d0f447338cb81281fada
- patch digest:
  0c2a6acd84c276a66dc72f90c7c376c86d9fb335f4ded19eede453638df80faa

The primary Jung source was read directly: Nguyen Van Chau,
arXiv:math/0408077v1, Automorphism Theorem and the degree-division proof in
sections 1–4. The Abhyankar–Moh conductor source was read directly at
arXiv:1208.0913v1, Theorem 6.4 and the proof of Corollary 6.5, printed
pages 22–23 (PDF pages 21–22).

## Evidence

1. Polynomial-point divisor generation.

   For S = Spec C[x,U,V]/(UV-f(x)), the hypersurface is integral, regular in
   codimension one, and S2, hence normal even when f has repeated roots. On
   S_U the ring is the UFD C[x,U,U^-1]. Its omitted prime divisors are
   exactly D_i=(U,x-a_i), and div(U) = sum m_i D_i.

   For a nonconstant polynomial point, U=q-t is not identically zero, and
   the graph prime in S_U is principal. The key birational check is
   t=(V-U)/2=(f(x)/U-U)/2 in its fraction field, so the graph restricts to
   the generic fibre with multiplicity one. Closure can add only D_i.
   Restricting its principal divisor and balancing degree at infinity gives
   j(R)=sum c_i j(P_i), with integer c_i. The weighted divisor of y-t gives
   sum m_i j(P_i)=0, including repeated f-roots. Subtraction gives (4),
   with integer coefficients of sum zero. No Brauer or rank argument is
   hidden here.

2. Coefficient basis, including nonreduced C[X]/(f).

   For a relation among X,...,X^g,F_0,...,F_(g-1) modulo constants and f,
   write A+integral(B f)=C f+constant. Degree comparison gives
   deg(A)<=g, deg(B)<=g-1, deg(C)<=g. With D=C'-B, differentiation gives
   A'=D f+C f'. Since

       A' + bD = h [D X h + C(h+2Xh')],

   the left side has degree below g while the right side is divisible by h;
   both vanish. Squarefreeness of h and h(0) nonzero gives
   gcd(h,h+2Xh')=1, hence h divides C. Degree and evaluation at X=0 force
   C=D=B=0 and A constant. Thus the 2g classes are a basis.

   Evaluation at distinct roots a_i, with sum d_i=0, supplies a nonzero
   coefficient in (7), even when the quotient is nonreduced: the evaluation
   functional factors through C[X]/(f), and interpolation at distinct roots
   detects all d_i.

3. Formal Jacobian expansion.

   After t=w^-n, the special fibre is Y^2=1+a^2 X^n, smooth of genus g
   with one infinity point. The invariant differentials X^k dX/(2Y),
   0<=k<g, form a basis. Direct expansion of
   (1+w^(2n) f(Z))^(-1/2) gives (9): the first block is the moment
   a_i^(k+1)-a_j^(k+1), and the next block is the primitive difference
   F_k(a_i)-F_k(a_j). The basis lemma forces a nonzero component of order
   at most 2g+2n = 3n-1. This is a finite universal stopping point, not a
   rank or arbitrary-jet inference.

4. Polynomial section and infinity orders.

   For m=deg(p)>0, n is odd and deg(f(p))=nm>2, so m is even and
   deg(q)=nm/2. On the good-reduction model, R tends to infinity. A local
   parameter xi with X=xi^-2 has order nu=(nm-2)/2>0 on R. At infinity,
   omega_k has leading term -(1/a) xi^(n-2k-3) dxi, so
   ord_w ell_k(j(R))=(n-2k-2)nu >= nu. The omitted lower-f and t^2 terms
   have positive additional w-order because nu>1.

   If all d_i in (4) vanished, formal torsion-freeness would give j(R)=0,
   contradicting injectivity of the Abel map R -> [R-infinity] for g>=1.
   Comparing the two logarithm bounds gives nu<=3n-1 and therefore m<=6.

5. Actual-coordinate source consumer.

   With the stated ambient equation C2: Y^2=X h(X)^2, the two smooth
   transverse intersections make its restriction to C1 a squarefree
   quadratic after an affine change of its normalization parameter, giving
   (1) with b nonzero.
   The section theorem gives deg(p)<=6; the independently reviewed Lemma T
   gives deg(p)>=6+g_dir. Thus the endpoint is (6,3n).

   Its projective closure has degree M=3n, one infinity branch of
   multiplicity M-6, and gcd 3. The strict positive remainder in
   Garcia Barroso–Ploski gives c < (M-1)^2 - 6(n-1). Since
   c=(M-1)(M-2)-2N, this yields
   6(n-1) < 3n-1+2N, hence N>=3g>=3.

   Each node is an opposite parameter pair; consequently p(t)-p(-t) has
   at least 2N+1>=7 zeros and p=P(t^2) is cubic. A critical point of this
   cubic gives
   two smooth vertical tangencies or contact at least four at zero. Lemma
   T(c), with its explicit tangent-node local-word repair, requires
   projection degree at least 7+g_dir, contradicting deg(p)=6. This is a
   valid conditional exclusion under the actual-coordinate hypothesis.

6. Ambient countercontrol.

   For p=t^6-2t^2=u^3-2u and q=t(2u^4-6u^2+3), the exact identity
   q^2-4p^3+4p=u=t^2 gives the same abstract ring as
   C[u,t h(u)]. Jung normal form shows every non-affine ambient
   automorphism preserves a minimum restriction degree of six: after the
   right affine factor each entry has degree 6 or 9; the first nonlinear
   triangular shear has degree at least 12, and every later factor strictly
   raises the current maximum and never lowers the other entry below 6. The
   companion cubic has restriction
   t^2-8/(sqrt(3))^3 and two transverse intersections, but as C1 it
   violates the profile N1>=6 bound. Thus this is exactly an adapter control,
   not a source counterexample.

The independent SymPy oracle in this directory reports FAILS 0 []; its
receipt records the exact commands and hashes.

## First bad bridge

None in the theorem or actual-coordinate consumer at the frozen scope. The
only repair is to narrow the unused universal wording about arbitrary
C(K)-points to polynomial points. The missing ambient adapter is an explicit
hypothesis/boundary, not an unsupported inference.

## Replacement argument

None required for the load-bearing proof. The birational graph-field check
above is the decisive clarification for the divisor step.

## Conditional suffix that survives

The full degree-six Keller exclusion survives conditionally on (i) the actual
ambient presentation C2: Y^2=Xh(X)^2, (ii) the independently reviewed
Lemma T consumer, and (iii) the stated immersed/all-ordinary-node profile.
The section theorem itself is unconditional for squarefree h, deg(h)>=1,
h(0) nonzero, arbitrary b, and repeated roots of f.

## Unnecessary dependencies

The preceding genus-one Schutt–Shioda rank calculation is not needed by this
all-genus proof; it is only a hostile sharp control. No higher-genus
Shioda–Tate theorem, integral-point finiteness theorem, recalled semigroup
classification, or arbitrary ambient-rectification theorem is used.

## Non-claims

This does not derive the ambient presentation from an abstract nodal
coordinate ring, exclude every embedding of a multiple-node C2, close the
entire mu6 profile without that adapter, or solve unrestricted JC2.

## Reopening condition

Reopen on a changed divisor-generation carrier, a changed coefficient basis
or formal-log expansion, a new source application beyond Lemma T's reviewed
scope, or a claimed ambient adapter removing the explicit presentation
hypothesis. Such a change needs a fresh integrated review.
