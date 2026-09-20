# E-GENERIC 10: normalization surjection makes the corrected transverse residue an affine boundary coordinate

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.**
Authoring route: GPT-5.6 Sol. Novelty: **NOVELTY-UNRESOLVED**.
No CAS, repository gate, Lean run, or independent review is asserted.

This continues E-GENERIC/08--09. Pre-write main:
`675f6a128afd8b57974513572ec2c8ead86aa9d8`.
The concurrent E continuation handoff was read; it explicitly preserves notes
08--09 and does not change their hypotheses.

## 0. Exact strengthening

Retain the setting of E-GENERIC/09 at a missing component
[
Esubset Xsetminusmathbf A^2,
]
where (X=operatorname{Spec}A) is the finite normalization of
[
R=mathbf C[P,Q]subset L=mathbf C(x,y).
]

Assume one affine-linear source direction is regular at (E), so after the
source change E-GENERIC/08 gives
[
v_E(x)=-a<0,qquad v_E(y-c)=k>0,
]
and the primitive zero-weight residue is constant. Assume further that the
first corrected transverse residue (z_0) of E-GENERIC/09 is nonconstant.

E-GENERIC/09 proves
[
mathcal R_E=mathbf C[z_0]
]
for the restriction algebra of all source polynomials regular at the generic
point of (E).

The additional normalization input now upgrades this to:

**Theorem AC (affine-coordinate theorem).**
The element (z_0) is an actual affine coordinate on the missing line:
[
oxed{mathbf C[E]=mathbf C[z_0]simeqmathbf C[T].}   	ag{AC}
]

Hence every regular function on (E), not only every restriction already
visible in a chosen source support calculation, is a polynomial in the
corrected transverse parameter.

In particular, if
[
p_E=P|_E,qquad q_E=Q|_E,
]
then
[
p_E=p(z_0),qquad q_E=q(z_0),
]
with (p,qinmathbf C[T]), and (z_0) is a normalization parameter for
the ACTUAL missing component (Esimeqmathbf A^1).

Combined with E-GENERIC/09,
[
e_E=k-a+sigma.
]

This removes the previously stated possible intermediate field
(mathbf C(z_0)subsetneqmathbf C(E)): that intermediate degree is
impossible in the actual finite-normalization source.

## 1. The finite normalization ring sits inside the original polynomial ring

The source ring
[
S=mathbf C[x,y]
]
is integrally closed in (L) and contains (R=mathbf C[P,Q]).

Every element of (A), the integral closure of (R) in (L), satisfies a
monic polynomial with coefficients in (Rsubset S). Thus it is also
integral over (S). Since (S) is integrally closed,
[
oxed{Asubset S.}                                      	ag{1.1}
]

This is the ring-theoretic form of the reviewed open immersion
[
operatorname{Spec}S=mathbf A^2hookrightarrow X=operatorname{Spec}A.
]

No finiteness of (S) over (A) is asserted; the open immersion is obtained
by localization on suitable affine charts. Only the inclusion (1.1) is used.

## 2. Every regular boundary function is the restriction of a source polynomial

The missing component (E) is a closed irreducible curve in the affine
normal surface (X). The reviewed normalization-boundary package identifies
its reduced coordinate ring with a polynomial ring:
[
mathbf C[E]simeqmathbf C[w].
]

Let (I_Esubset A) be its prime ideal. By definition,
[
A/I_E=mathbf C[E].
]
The quotient map
[
Alongrightarrow A/I_E
]
is surjective.

Using (Asubset S), every class in (mathbf C[E]) therefore has a lift
which is an **actual polynomial in the original source coordinates**.

Moreover that lift is regular on the whole normalization (X), hence in
particular regular at the generic point of (E). Therefore its restriction
belongs to the algebra (mathcal R_E) used in E-GENERIC/09.

Thus
[
mathbf C[E]subseteqmathcal R_E.                       	ag{2.1}
]

The reverse inclusion need not hold for an arbitrary generic-point
restriction algebra: a source polynomial with zero divisorial pole along
(E) can in principle fail to be regular at an isolated point if one works
without the normalization package. We do not need that reverse inclusion.
Instead E-GENERIC/09 supplies the much stronger containment
[
mathcal R_E=mathbf C[z_0]subsetmathbf C(E).           	ag{2.2}
]

Combining (2.1)--(2.2),
[
mathbf C[E]subseteqmathbf C[z_0].                     	ag{2.3}
]

## 3. The corrected residue has no finite pole

Choose an affine coordinate (w) on (E), so
[
mathbf C[E]=mathbf C[w],qquad
mathbf C(E)=mathbf C(w).
]

By construction (z_0inmathbf C(w)). Equation (2.3) gives
[
w=F(z_0)
]
for some polynomial (Finmathbf C[T]).

Suppose (z_0) had a finite pole at (w=w_*). Then every nonconstant
polynomial (F(z_0)) would have a pole at (w_*), because its leading term
has strictly largest pole order. But (F(z_0)=w) is regular at every finite
point of (Esimeqmathbf A^1). Therefore (F) would have to be constant,
contradicting that (w) is nonconstant.

Hence (z_0) is regular on all of (E):
[
z_0inmathbf C[w].                                      	ag{3.1}
]

Now
[
mathbf C[w]subseteqmathbf C[z_0]subseteqmathbf C[w],
]
so
[
mathbf C[w]=mathbf C[z_0].
]
An endomorphism of (mathbf C[T]) inducing equality of these polynomial
subrings has degree one. Thus
[
z_0=alpha w+eta,qquad alphainmathbf C^*.
]

This proves Theorem AC.

## 4. Source-visible coordinate lift

There are now two useful lifts of the boundary coordinate.

First, E-GENERIC/09 explicitly constructs a source polynomial (H_0) of
valuation zero with residue a nonzero scalar multiple of (z_0).

Second, the normalization quotient gives an element
[
Zin Asubset S=mathbf C[x,y]
]
whose restriction is exactly (z_0):
[
Z|_E=z_0.                                                	ag{4.1}
]

The second lift is regular on all of (X), not merely at the generic point
of (E). It is integral over (R=mathbf C[P,Q]).

Therefore the corrected transverse coordinate is simultaneously:

* an affine coordinate on (E);
* the restriction of an original source polynomial;
* the restriction of an element integral over the target ring.

This triad is the next source-global object. It is substantially stronger
than a formal Newton coefficient or a generic residue-field generator.

## 5. Consequence for the target image and normalization degree

Let (D=pi(E)) and let (widetilde Dsimeqmathbf A^1_t) be its
normalization. Since (z_0) is an affine coordinate on (E),
[
p_E=p(z_0),qquad q_E=q(z_0)
]
are literal polynomials.

The function-field tower is
[
mathbf C(D)=mathbf C(p(z_0),q(z_0))
subseteq mathbf C(z_0)=mathbf C(E).
]
The degree
[
f_E=[mathbf C(E):mathbf C(D)]
]
is exactly the tangential degree already appearing in the reviewed boundary
budget. No extra intermediate field remains.

Thus the two independent integers attached to the generic missing branch are
now visibly:

* normal ramification
  [
  e_E=k-a+sigma;
  ]
* tangential degree
  [
  f_E=[mathbf C(z_0):mathbf C(p(z_0),q(z_0))].
  ]

Their product (e_E f_E) is the generic sheet cost of this missing component.

If (f_E=1), (z_0) is the normalization parameter of (D). The target
curve can still be singular because
[
mathbf C[p(z_0),q(z_0)]subsetneqmathbf C[z_0]
]
may be a proper subring. No affine-line target component is inferred merely
from (f_E=1).

## 6. A monic integral key

Because (Zin A), it is integral over (R). Hence there is a monic
polynomial
[
M(T)in R[T]
]
with
[
M(Z)=0.
]

At the generic point of the target curve (D), reduce the relation modulo
the height-one prime of (D). The residue of (Z) is (z_0), which
generates (mathbf C(E)). Therefore the irreducible factor of the reduced
polynomial containing (z_0) has degree exactly
[
f_E=[mathbf C(E):mathbf C(D)].
]

Thus the source geometry supplies an actual **monic target-integral key**
whose boundary residue is the affine coordinate of (E).

This is not the previously rejected inference that an arbitrary
normalization automatically supplies the particular monic low-index key
needed by another lane. Here the element (Z), its residue, and the degree
(f_E) are constructed from the E-GENERIC transverse filtration and the
actual boundary quotient. No bound such as (f_Ele e_E) is asserted.

## 7. Interaction with the Chau affine-line obstruction

If in addition
[
mathbf C[p(z_0),q(z_0)]=mathbf C[z_0],
]
then (Dsimeqmathbf A^1) as an affine curve. The classical nonproper-set
restriction for a nonsingular plane polynomial map excludes an affine-line
component in a hypothetical noninvertible Keller map.

Therefore a surviving Keller missing component in the visible-transverse
sector must satisfy the strict ring inclusion
[
oxed{
mathbf C[p(z_0),q(z_0)]subsetneqmathbf C[z_0]
}                                                        	ag{7.1}
]
whenever that classical affine-line consumer is invoked at its checked scope.

Equation (7.1) means the target image has an affine normalization defect
(collision and/or nonimmersion). This is a concrete finite algebraic defect,
not merely an anonymous statement that the nonproper set is singular.

The proof of AC itself does not depend on the external affine-line theorem;
(7.1) is an optional downstream consumer.

## 8. Exact next problem

The one-integral-direction / first-nonconstant-transverse sector is now in
the following normal form:

[
E=mathbf A^1_z,qquad
P|_E=p(z),qquad Q|_E=q(z),
]
[
e_E=k-a+sigma,
]
and there is
[
Zin Asubsetmathbf C[x,y],qquad Z|_E=z,
]
integral over (mathbf C[P,Q]).

The next E problem is no longer to discover a boundary parameter. It is:

> Couple the monic integral relation for (Z), the first transverse
> (s)-layer of (P,Q,Z), and (J(P,Q)=kappa) to force either
> the source-velocity equation, (f_E=1) plus the affine-line exclusion,
> or a contradiction with the (e_Ef_E) boundary budget.

The other surviving branch remains deeper resonance, where the first
corrected residue is constant and another key layer is required.

Fresh Luna obligations:

1. verify the elementary but load-bearing inclusion (Asubsetmathbf C[x,y]);
2. check that the reviewed boundary theorem indeed gives
   (A/I_Esimeqmathbf C[w]) at the stated scope;
3. audit the inclusion (mathbf C[E]subsetmathcal R_E) against the exact
   definition of (mathcal R_E);
4. check the finite-pole argument forcing (z_0inmathbf C[w]);
5. verify the monic residual degree is (f_E), not (e_E) or (e_Ef_E);
6. keep the affine-line consumer separate from the proof of AC.

No universal regular-direction theorem, deeper-key termination theorem, SV
theorem, or unrestricted JC2 conclusion is claimed here.
