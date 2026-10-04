# A full-normalization countercontrol for canonical classes and all volume moments

2026-10-04. **AUTHOR PROOF; independent mathematical review NOT RUN.**
Initial repository read: `6f154b66737ba13be80ae573367fdab66d1a9f23`.
Integration-base read: `dce50504982d5a9c357e3130e1418327c9684cb2`.
No mathematical acceptance, proof graph, queue, or strategy change is requested.
This is a negative theorem about a specified weakened implication, NOT a
polynomial Keller counterexample and NOT a proof of JC2.

## 1. Result and why this is not another equivalent formulation

For every integer n >= 2 define, on the unchanged source S = C[x,y],

    p = x + x^(n+1)y,       q = y,
    P = p^n,               Q = q,
    R0 = C[p,q],           R = C[P,Q],       L = C(x,y).

Let A be the full integral closure of R in L, and Y = Spec(A).
The following properties hold simultaneously for this one map and this one
normalization; they are not borrowed from different controls.

**Theorem.**

1. Y is smooth and affine. A is free of rank n(n+1) over R. The original
   X = Spec(S) = A2 is an open subset of Y, with complement exactly one
   reduced affine line E. The original map X -> Spec(R) is surjective and
   quasi-finite, has field degree mu = n(n+1), and is not proper.
2. All source units are constant, all global units of Y are constant, and
   S intersect Frac(R) = R. The divisor class group is freely generated
   by the actual missing line: Cl(Y) = Z[E].
3. The ORIGINAL source form omega = dx wedge dy extends regularly to Y,
   with

       div_Y(omega) = (n-1)E,        [K_Y] = (n-1)[E].

   For the SAME finite map pi:Y -> Spec(R), the missing line has normal
   ramification index e = n and residue-field degree f = n. In particular
   the actual boundary canonical-class expression is satisfied:

       [K_Y] = sum_missing (e_D-1)[D] = (n-1)[E].

4. For EVERY h in C[U,V], not a finite prefix of moments,

       h(P,Q) omega is exact in the algebraic de Rham complex of Y.

   Its primitive is a global regular one-form on the FULL normalization.
   This is not exactness only on the source or a selected boundary chart.
   Nevertheless p^(n-1) omega is NOT exact on Y. Thus the moment condition
   is not vacuous and the entire de Rham obstruction has not vanished.
5. For every real lambda > 0 and every real s >= 0,

       integral_X |x|^(2s) exp(-lambda(|P|^2+|Q|^2)) dV < infinity
             if and only if s < n.

   Consequently, for every prescribed integer N >= 0, choosing n > N
   makes every source polynomial of total degree <= N square-integrable
   with this weight, although x is not integral over R.
6. The exact source Jacobian is

       J(P,Q) = n p^(n-1) (1+(n+1)x^n y),

   and is NOT constant. The retained critical divisor is an effective,
   nonempty PRINCIPAL divisor on Y. Its class is zero. Thus passing to
   the canonical class erases this affine ramification even while keeping
   the genuine missing ramification indices.

Items 1--5 therefore do NOT force the missing boundary to be empty. This
remains false with arbitrarily large field degree, arbitrary positive
boundary canonical coefficient, ALL algebraic joint polynomial volume
moments, and any fixed finite collection of positive source moments.

The theorem does not refute a statement retaining the exact pointwise
Keller identity or a polynomial lifted target-coordinate frame. The displayed
map fails those hypotheses. In particular the degree-dependent critical
positive moment test for ACTUAL Keller pairs in the new Gaussian-integrality
packet is not refuted: the x moment already diverges at exponent n, and
mu-1 = n(n+1)-1 is larger.

## 2. Construct the entire normalization, not a host surface

Inside P1_[X:T] x Spec(C[p,q]) set

    Y0 = {q X^(n+1) + X T^n - p T^(n+1) = 0}.          (1)

The projection to Spec(C[p,q]) is proper. No fiber polynomial vanishes
identically: the coefficient of X T^n is one. Every fiber is therefore
zero-dimensional, and the projection is quasi-finite. Proper plus
quasi-finite implies finite.

Both standard projective charts can be computed without normalization
software. On T != 0, put x = X/T. Equation (1) becomes

    p = x + q x^(n+1).

Eliminating p identifies this WHOLE chart with Spec(C[x,q]) = A2; here
q=y and this is the original source. On X != 0, put t=T/X and z=p. Then

    q = t^n(tz-1),                                    (2)

so this WHOLE chart is Spec(C[t,z]) = A2. The transition is

    x = 1/t,        y = t^n(tz-1),        p=z.          (3)

Their nonempty intersection is C* x C. Thus Y0 is integral and smooth,
not just generically smooth. Its function field is L=C(x,y). Since Y0
is finite over the affine plane, it is affine; write its coordinate ring
as A0. A0 is the FULL integral closure of R0 in L: it is integral over
R0, normal, and has this same fraction field. An element of L integral
over R0 is also integral over A0 and hence belongs to A0.

For completeness, freeness is uniform in n. On P1_R0, multiplication by
the homogeneous equation in (1) gives

    0 -> O(-n-1) -> O -> O_Y0 -> 0.

The two-chart Laurent calculation for the projective line gives
H0(O(-n-1))=0, H1(O)=0, and H1(O(-n-1))=R0^n. Thus

    0 -> R0 -> A0 -> R0^n -> 0.

The quotient is free, so the sequence splits as R0-modules. A0 is free
of rank n+1. This is not a complete-intersection assertion about the
AFFINE coordinate ring; the hypersurface used above lies in a projective
line bundle.

Now R0 is free of rank n over R=C[p^n,q], with basis 1,p,...,p^(n-1).
Therefore A0 is free of rank n(n+1) over R. It remains normal with
fraction field L, so the same integrality argument proves A=A0. In
particular Y=Y0 is the full normalization for (P,Q), not merely a partial
open of an unknown larger normalizer.

The source complement is exactly

    E = {t=0} in Spec(C[t,z]),

an affine line. The source map is quasi-finite: given (P,Q)=(u,v), first
choose one of the finitely many roots p of p^n=u and then solve
x+v x^(n+1)=p. The latter is always a nonconstant polynomial in x. Over C
it always has a root, so the source map is also surjective. Since Y is
the full normalization, X is a strict dense open in it, and the source
map cannot be finite/proper. Equivalently, t -> 0 with fixed z != 0 in
(3) escapes in x while (P,Q) tends to (z^n,0).

## 3. Source saturation, all boundary marks, and the canonical divisor

The following saturation proof deliberately retains the source. Write a
rational target function as a(P,Q)/b(P,Q), with coprime a,b in C[U,V].
If b has a nonconstant irreducible factor h, then h(P,Q) is a nonconstant
nonunit of S. Choose a source prime factor of it. Quasifiniteness makes
that source divisor dominate V(h), rather than map to a point. Coprimality
then prevents a(P,Q) from vanishing at its generic point. The target
rational pole is a source pole. Hence a(P,Q)/b(P,Q) is not in S. This
proves S intersect Frac(R)=R.

Every unit of A restricts to a unit of S, hence to a nonzero constant.
Divisor localization shows that [E] generates Cl(Y), because Cl(X)=0.
If div_Y(f)=m E for a rational f, restriction to X makes both f and 1/f
regular there. They are source units, hence constants, so m=0. Therefore
Cl(Y)=Z[E], with no relations or torsion.

Under (3),

    omega = dx wedge dy = -t^(n-1) dt wedge dz.         (4)

It is nowhere zero on X and has exactly order n-1 along E. It is regular
on both full charts, so div_Y(omega)=(n-1)E as a divisor, not merely as a
class.

On the boundary chart the actual finite map is

    (P,Q) = (z^n, t^n(tz-1)).                          (5)

At the generic point of E, Q has order n and tz-1 is a unit. The residue
map is C(z^n) subset C(z), of degree n. Thus e_E=n and f_E=n. For a
generic target point of Q=0, the retained source fiber y=0 has n points
x^n=P. The missing contribution is e_E f_E=n^2, agreeing with
mu-n = n(n+1)-n. No retained sheet, residue degree, or index-one omission
has been silently substituted for another.

## 4. Every joint volume moment is exact, by an explicit global primitive

There is a regular C* action on Y given on the two charts by

    (x,y) -> (lambda x, lambda^(-n)y),
    (t,z) -> (lambda^(-1)t, lambda z).

The formulas agree under (3). Let its global infinitesimal generator be

    V = x partial_x - n y partial_y
      = -t partial_t + z partial_z.

The weights of p,q,P,Q,omega are respectively 1,-n,n,-n,1-n. For any
integers a,b >= 0 put

    w_ab = n(a-b)+1-n.

This integer is congruent to 1 modulo n, hence NEVER zero for n>=2.
Cartan's identity on the smooth surface gives the explicit primitive

    alpha_ab = i_V(P^a Q^b omega) / w_ab,
    d alpha_ab = P^a Q^b omega.                        (6)

There is no hidden pole in (6). On the source,

    i_V omega = x dy + n y dx,

and on the other FULL chart,

    i_V omega = t^n dz + t^(n-1) z dt.                 (7)

Both are regular, as are P and Q; the only denominator in (6) is the
nonzero constant w_ab. Finite linear combinations prove exactness for
EVERY polynomial h(P,Q). This is an all-degree proof, not evidence from
checking finitely many moments.

The mechanism is important: all these periods vanish by a weight/character
selection rule, NOT because the pair is symplectic. The weights carried by
the target subalgebra miss the resonant weight of the actual source form.

Here is an exact test showing that the de Rham obstruction itself survives.
For the form p^(n-1) omega, a polynomial source primitive is

    alpha_X = -(p^n-x^n)/(n x^(n+1)) dx.

The quotient is polynomial in x,y by binomial expansion. On the overlap
this becomes

    alpha_X = (t^(n-1)z^n - t^(-1)) dt / n.

A polynomial primitive on the other chart is

    alpha_W = t^(n-1)z^n dt/n.

Their difference has residue -1/n:

    alpha_X-alpha_W = -dt/(n t).                       (8)

If a global regular primitive existed, its differences from these local
primitives would be exact polynomial one-forms on the respective affine
planes. On the overlap (8) would be the differential of a rational
function. Such a differential has zero residue, a contradiction. Thus
p^(n-1) omega is not exact. For n=1 this same calculation says omega itself
is not exact; the excluded resonant case really is different.

There is also a short linearized-bracket warning. Set b=xy and c=1+x^n y.
Both are in A: on the second chart b=t^(n-1)(tz-1) and c=tz. For the
ordinary source bracket {f,g}=f_x g_y-f_y g_x,

    {p,q}=1+(n+1)x^n y,
    {b,c}=-(n-1)x^n y,
    1 = {p,q} + (n+1)/(n-1) {b,c}.                     (9)

Thus omega is already a sum of two wedges of differentials of global
regular functions. This does NOT construct one pair with bracket one.
No Poisson closure of all of A is assumed: the identity concerns these
particular source brackets and the corresponding regular two-forms.

## 5. Exact positive-moment threshold on the original plane

This section concerns positive Lebesgue integrals, NOT the algebraic
periods in Section 4. First use the unpowered map F0=(p,q). At fixed x,
completing the square in the complex variable y gives

    integral_C exp(-lambda(|x+x^(n+1)y|^2+|y|^2)) d^2y
      = pi/[lambda(1+|x|^(2n+2))]
        * exp(-lambda |x|^2/(1+|x|^(2n+2))).            (10)

Consequently, for real s>=0,

    I_s(F0) = (2 pi^2/lambda) integral_0^infinity
       r^(2s+1)/(1+r^(2n+2))
       * exp(-lambda r^2/(1+r^(2n+2))) dr.             (11)

There is no divergence at zero. At infinity the exponential tends to one
and the radial power is r^(2s-2n-1). Therefore I_s(F0) is finite exactly
when s<n; at s=n the divergence is logarithmic.

For the actual map of the theorem F=(p^n,q), the scalar inequality
u^(2n) >= u^2/2-C for u>=0 implies

    exp(-lambda(|p|^(2n)+|q|^2))
       <= C' exp(-(lambda/2)(|p|^2+|q|^2)).

Equation (11) proves finiteness when s<n. For necessity, use the second
chart with 1<=|z|<=2 and t near zero. The Gaussian stays bounded above and
below by positive constants, |x|=|t|^(-1), and by (4) the source volume
measure is |t|^(2n-2) d^2t d^2z. The transverse integral is

    integral_0^epsilon r^(2n-2s-1) dr,

which diverges exactly when s>=n. This proves the claimed threshold for
F, globally, for every positive lambda.

Finally q=y. Absorb |y|^(2j) into a Gaussian with smaller positive lambda
and apply the same comparison and (11) to |x|^(2i). Every monomial x^i y^j
with i<n is square-integrable. A finite sum and Cauchy--Schwarz show that
EVERY source polynomial of total degree <=N<n is square-integrable.
Yet x=t^(-1) has a genuine pole along E and is not in A.

This strengthens a bounded-test control to the literal polynomial plane;
it does not extend the constant-Jacobian mass formula to this non-Keller
map. In particular no value mu*pi^2/(|kappa|^2 lambda^2) is asserted here.

## 6. The exact information discarded by the attempted bridge

Let c=1+x^n y=tz. Direct differentiation gives

    J(P,Q)=n p^(n-1)((n+1)c-n).                        (12)

All its factors are regular on Y. The generic value on E is
-n^2 z^(n-1), so E is NOT a component of its zero divisor. On the source
it vanishes, for example, on x=0. Let C=div_Y(J(P,Q)); it is a nonzero
effective principal divisor whose components have generic points in X.
They are retained ramification, not additional omitted components.

As ACTUAL DIVISORS,

    div_Y(dP wedge dQ) = (n-1)E + C.                  (13)

As CLASSES, [C]=0, and (13) reduces to exactly the boundary expression
[K_Y]=(n-1)[E]. The free basis on the missing boundary prohibits
cancellation among missing classes; it does NOT prohibit a principal
critical divisor in the affine source. The genuine Keller equation would
remove C pointwise, not merely set its class to zero.

This loss is visible even before the power postcomposition. For F0=(p,q),
J(F0)=(n+1)c-n, whose nonempty critical curve is disjoint from E and is
principal on the whole normalization. Power postcomposition adds the
principal divisor (n-1)div(p) and arranges the all-moment vanishing.

The failed proposed bridge was:

    whole source + full finite normalization + free boundary classes
    + the actual boundary canonical-class formula + regular exact volume
    + exactness of every target-polynomial volume moment
    (+ any fixed finite list of positive source moments)
       ==> no missing boundary.

The theorem refutes precisely this implication. It is not a new formulation
of JC2: it gives explicit models satisfying the antecedent and violating
the conclusion, without assuming the Keller identity.

The unsupplied step toward JC2 is still a new consequence of the POINTWISE
polynomial coframe dP wedge dQ=kappa dx wedge dy, beyond the projections
just falsified. No such consequence eliminating the boundary is proved
here. In particular a lifted target derivation need not act polynomially
on this control's source. The codifferent is also allowed poles at its
retained critical divisor; the actual-Keller inclusion A^vee subset S
must NOT be claimed for this example. The nonproper curve is a line,
another known obstruction at genuine Keller scope. These are explicit
scope losses, not hidden hypotheses.

## 7. Controls, provenance, and novelty boundary

The proof uses the original source throughout. Its positive and hostile
checks are recorded in verify.py and verification.json. The finite list
supports the identities; the arguments above, not that list, carry the
unrestricted quantifiers. No independent reviewer or formal kernel ran.

* Polynomial automorphisms of arbitrary degree: a=x+y^m, P=a,
  Q=y+a^k, with inverse y=V-U^k, x=U-(V-U^k)^m. Direct substitution gives
  BOTH compositions. Their normalization is the plane and has no E.
* Full-J punctured control: P=1+x^(-r), Q=-x^(r+1)y/r, r>=2, has
  J=1 but loses polynomiality of P and constant units of the source.
  It is not substituted for the present whole-plane family.
* The repository's three-variable polynomial Keller map is rechecked
  for determinant -2 and its three exact colliding points. It refutes
  dimension-free closure, not this explicitly two-dimensional theorem.
* Resonant n=1: (8) has nonzero residue for omega itself, so omitting the
  nonzero-weight check would give a false statement.
* The map F0 is already known in the repository, up to swapping source
  and target coordinates, as F_m=(x,xy^m+y). No novelty is claimed for it.
  The n=2 two-chart surface is also the one used in the earlier frontier
  moment control. General ruled-surface geometry is not a priority claim.

The specific added calculation is the SIMULTANEOUS choice of the full
finite normalization, boundary indices, canonical class, entire joint
moment-null target algebra, nonzero resonant class, and exact positive
coordinate-moment thresholds. The boundary in this packet is complete.
It is not a selected component of an unspecified larger normalization.
The finite cone control already has many of these ingredients, but its
retained ramification contributes a nonzero boundary class; in this
packet that retained contribution is principal and invisible to the class.

Selective archaeology, rather than an assertion of exhaustive reading:

- Required current instruction and target files were read at the initial
  base. They leave the proof architecture open; no old route is assumed.
- docs/finite-boundary-carrier.md: original-source boundary class basis,
  canonical/ramification formula, codifferent, and the distinction between
  regular source derivations and preservation of the normalization.
- research/jobs/B0/sol-global-dmodule-20261002/sol-20261002-synthesis.md:
  saturation, acyclic holonomic quotient, and the still-open trace/domain
  producer. These are not re-proved as new universal theorems here.
- docs/reviews/ed7c4-audit-20260920.md: the F_m source and its retained
  ramification; it explicitly warns against calling its frame Keller.
- research/a1-20260922/frontier-max/proof.md: all joint period conditions
  and arbitrarily many transverse jets on a selected actual boundary
  open; the full normalization can contain further missing primes.
- research/autonomous-20260922/arbitrary-bracket-surface/poisson-trace.md:
  a moment-null transcendence-two subalgebra and the need for a genuine
  unit-Jacobian bridge. No claim that the general lesson is new.
- research/jobs/B0/failure-synthesis-20261003/result.md: host, Laurent,
  and finite-free-map controls must not be spliced into a synthetic source.
- research/jobs/B0/structural-global-20261003/positive-euler-normalizer/
  transfer-audit-20261003/result.md: the finite-free cone deformation and
  its retained ramification contribution to the canonical class.
- docs/boundary-heights-residue-20261004.md: arbitrary exact primitives
  differ from the actual action; all conductor components matter.
- research/experiments/source-first/gaussian-moment-integrality-20261004/
  result.md, newly present at the integration-base read: positive absolute
  moments are not algebraic moment cancellation. Section 5 maintains that
  distinction and does not refute its actual-Keller integrality criterion.

Repository searches covered the configured idea-reservoir terminology and
selected old proof/result packets: Laurent controls, de Rham saturation,
canonical classes, ruled normalizers, Poisson traces, moments and finite
normalizations, symplectic ideas, Bezoutians, dynamics, and source coordinates.
No global literature-priority claim follows from this duplicate screen.

## 8. Publication and acceptance boundary

Only this focused research subtree is proposed. No shared instruction,
strategy, queue, review status, or acceptance record is edited. The GitHub connector was used for repository reads and the focused packet
was subsequently published directly to main under this isolated research
subtree. No shared mathematical acceptance or strategy file was changed. The check log is an author run,
not independent mathematical acceptance. JC2 remains unproved by this packet.
