# Constant residues of fixed polynomial adjoints

22 September 2026. Author: constant_adjoint_residues_low, Astra Low.
Status: AUTHOR-PROOF, awaiting fresh independent review.
Base: 6e2009f43879cb7ca42826fbc6b2611b4dae53b5.

The reader is the independent mathematical reviewer. The original carrier
is S=C[x,y], with an actual polynomial Keller pair (u,v),
du wedge dv=kappa dx wedge dy, kappa in C*. Put B=C[u], K=C(u),
d=deg u, alpha=-dx/u_y=dy/u_x as a relative differential, and
V_d=C[x,y] of total degree at most d-2. Thus du wedge alpha=dx wedge dy.
Let D be the complete reduced mate-pole marking on the smooth complete
generic u-fibre. Set W={a: a alpha is logarithmic along D} and
U0=W intersect V_d. The reviewed constant-adjoint theorem gives
W=K U0 and M=W intersect S=B U0.

**Theorem.** For every a in U0 and every actual mate-pole section D_i,
the generic curve residue Res_(D_i)(a alpha) belongs to C.
This includes every genus and all mate poles under the reviewed actual
source-section hypotheses. Consequently, when (g,k)=(0,3), the EXACT
residue-normalized coefficients A,B in the reviewed triad adapter satisfy

    deg A <= d-2,   deg B <= d-2,   deg(B-A) <= d-2.

These are the same A,B for which delta(h)=Jac(u,h) and

    B delta(A)-A delta(B)=AB(B-A),
    t=B/(B-A),  C(u,t)=C(x,y),  (A,B)=S.

No change of basis over K and no unproved new residue isomorphism is used.
The residue constancy is the claim. The triad degree bounds are already
consequences of its exact polynomial identity, as explained in Section 5;
they supply no new triad restriction, source class, or JC2 conclusion.

## 1. Exact reviewed inputs

The fixed-adjoint theorem and its independent PASS are
../adjoint-constancy-max/proof.md and review-astra/review.md.
Its construction uses a smooth projective rational surface Y obtained
by point blowups outside the original A2, resolving both u and v.
The full source boundary is SNC; put

    F_infinity=u^*(infinity),
    R=Supp(u^*(infinity)) union Supp(v^*(infinity)),
    A_R={a: a dx wedge dy is in H0(Y,omega_Y(F_infinity+R))}.

The reviewed proof gives A_R subset V_d and W=K A_R on this same source.
We may take a common boundary resolution; the reviewed argument applies
to any such fixed resolution and retains the connected reduced R.

The all-genus theorem ../unrestricted-producer-next/proof.md, with its
review-astra/review.md PASS WITH SCOPE, supplies the ACTUAL normalizer
Z of A1_u x P1_v in C(x,y), its disjoint smooth polar sections D_i,
and the coefficient module E of H0(Z,omega_(Z/A1)(D)). For g+k-1>0,
E is saturated in S and its generic localization is W. It is embedded
by the exact same equation du wedge eta=a dx wedge dy. The review
explicitly reconstructs the exterior-cover argument without genus or
number-of-sections restrictions. Thus the all-genus assertion here is
not inferred from the older two-section theorem alone.

The (0,3) residue isomorphism and normalization are already reviewed in
../two-polar-source-sections/rational-residue-triad-max.md, Section 2,
and review-triad-astra/review.md. They identify E with the triples in
B^3 whose sum is zero, and their coefficients A,B correspond respectively
to (1,0,-1) and (0,1,-1).

## 2. The fixed surface space equals U0

A C-basis of V_d is independent over K in the source function field.
Here is the elementary degree argument. If a nontrivial B-linear relation
between its basis vectors existed, divide all coefficients by their
common power of u-c for a chosen c until at least one coefficient is
nonzero at c. Reducing the relation modulo u-c gives a nonzero element
of V_d divisible by u-c. This is impossible: its degree is at most d-2,
whereas a nonzero multiple of u-c has degree at least d. Clearing
denominators proves K-independence.

Extend a C-basis of A_R to one of V_d. K-independence shows
(K A_R) intersect V_d=A_R by comparing coordinates in that basis.
As W=K A_R, this proves

    U0=A_R.                                            (1)

In particular EVERY fixed low-degree adjoint has the global two-form
bound supplied by the connected-boundary construction. Merely knowing
that A_R spans W over K would not have been sufficient without this
independence argument. For d=1 the carrier is zero and the claim is vacuous.

## 3. Finite residues in the original frame

For g+k-1>0, generic base change identifies K E=W. Saturation of E in S
implies E=W intersect S: if a in W intersect S, some nonzero q(u) has
q a in E, and saturation cancels q. Thus E=M and every a in U0 supplies
a global relative logarithmic section on Z. Its residue along each
D_i is a global regular function on D_i=A1_u. Therefore

    r_i(u):=Res_(D_i)(a alpha) belongs to B.             (2)

If g+k-1=0, then g=0,k=1, W=0 and there is nothing to prove.

For comparison with Y, the maps to the target product have the same
function field. Over finite u the map from the smooth normal Y to that
product factors through its normalization Z: integral target functions
pull back to functions integral over each normal local ring of Y and
therefore are regular. This yields the common birational comparison.
The divisorial valuation of each D_i has a strict transform H_i on Y;
one can also choose a common resolution explicitly. Residue fields are
C(u), because the actual section is degree one over the base. The closure
H_i is a smooth boundary component, and u:H_i->P1 has degree one.
It is thus an isomorphism, with a unique point p_i over infinity.

All residues used here are computed at that same generic divisorial
valuation. Boundary blowups over finite u can change the neighborhood
or add vertical components; they do not change this residue in C(u).
Consequently (2) remains the finite regularity statement on the common
resolution, even if its strict section acquires new finite intersections.
No assertion that the two logarithmic sheaves agree everywhere under
those blowups is needed.

## 4. The pole bound at infinity

Fix a in U0=A_R and write theta=a dx wedge dy. Since H_i is horizontal
for u and is a pole component for v, it occurs in R with coefficient one
and not in F_infinity. Taking its two-form residue and using adjunction
therefore gives a meromorphic one-form

    beta_i=Res_(H_i)(theta)
      in H0(H_i,omega_(H_i)(F_infinity|_(H_i)
                                +(R-H_i)|_(H_i))).     (3)

This can be checked locally: with H_i given by z=0, a section of the
indicated sheaf is dz/z wedge a rational one-form along H_i, with poles
bounded by the restrictions of the other divisors. Its residue is that
one-form. No self-intersection term remains, by adjunction.

Because u:H_i->P1 is an isomorphism,

    F_infinity|_(H_i)=p_i

as a Cartier divisor, including its multiplicity. At p_i the full boundary
is SNC on a smooth surface. At most one other boundary component meets
H_i there, and its intersection multiplicity is one. The divisor R is
reduced, so the coefficient of (R-H_i)|_(H_i) at p_i is at most one.
Equation (3) thus bounds the pole order of beta_i at p_i by two.

The sign can be fixed at a generic finite point. Use local coordinates
(u,z), with H_i={z=0}, and write the relative logarithmic differential as

    a alpha=r_i(u) dz/z + regular terms.

Then theta=du wedge (a alpha), and with the residue convention
Res((dz/z) wedge eta)=eta|_(H_i),

    beta_i=-r_i(u) du.                                 (4)

Since (2) says r_i is a polynomial and du has pole order two at infinity,
a nonzero polynomial r_i of degree n would make beta_i have pole order
n+2. The bound of two forces n=0. The zero residue is constant as well.
This proves the theorem for every actual mate-pole section separately.

## 5. The original three-polar normalization

Assume g=0,k=3. The reviewed map

    res:M -> {(r0,r1,rinf) in B^3: r0+r1+rinf=0}

is a B-linear isomorphism in the fixed source coefficient frame. A C-basis
of U0 has two members, since M=B U0 has rank two and the degree carrier is
K-independent. The theorem makes its residue columns constant vectors.
Their K-independence follows from the generic residue isomorphism, hence
they form a C-basis of the constant residue plane. Inverting their constant
two-by-two matrix expresses the unique preimages of (1,0,-1) and
(0,1,-1) as CONSTANT linear combinations of the U0 basis. These preimages
are exactly the reviewed A and B. Thus A,B,B-A belong to V_d.

For completeness, the three labels fix t with values 0,1,infinity, and
alpha0=dt/t, alpha1=dt/(t-1). The definitions give

    alpha0=A alpha, alpha1=B alpha,
    A=delta(t)/t, B=delta(t)/(t-1).

The differential alpha is dual to delta on the generic curve: dh=delta(h)
alpha. This follows by wedging with du. Thus there is no kappa multiplier
in the triad identity. The mate relation is dv=kappa alpha on the generic
curve, equivalently delta(v)=kappa, and changing to dv as the coefficient
frame would introduce kappa. We have not made that change.
Differentiating t=B/(B-A) gives the exact positive-sign identity stated
above. The argument preserves the original residue labels and never
replaces the canonical A,B by an arbitrary GL2(K) transform.

The degree bounds themselves do not add information to the old triad.
Writing C=B-A, the three exact identities are

    B delta(A)-A delta(B)=ABC,
    C delta(A)-A delta(C)=ABC,
    B delta(C)-C delta(B)=-ABC.

For a nonzero polynomial h, deg(delta(h))<=d+deg(h)-2 whenever
the derivative is nonzero. Comparing degrees in these three equations
gives respectively deg C<=d-2, deg B<=d-2, and deg A<=d-2.
Zero individual derivatives only lower the degree of the left side.
Thus the independent residue argument verifies the canonical normalization
but does not reopen the triad degree attack.

## 6. Scope and next consumer

The first meaningful checkpoint was compatibility of polynomial residues
with the fixed surface numerator; Sections 2–4 give that bridge.
The information beyond the closest abstract source-module control is the
order-two bound on a residue differential along a degree-one boundary
section, together with literal finite regularity from the actual source.
An arbitrary fixed polynomial subspace generating the unit ideal has no
such section-residue geometry. The old triad calibration alone supplies
neither the Keller source nor this bound on its canonical coefficients.

This proof uses surface SNC adjunction to a P1 section and residue of a
two-form. The three-dimensional control in docs/control-normalization.md
has surface fibres and supplies no corresponding curve-section residue
argument or inverse conclusion. No dimension-free invertibility inference
is made. No CAS calculation, formal verification, novelty audit, or fresh
independent mathematical review is claimed by the author.

The canonical triad specialization requires no extra unreviewed residue map beyond
the cited reviewed (0,3) isomorphism. The bounds already follow
from the old identity and yield no new triad consumer. Higher-genus residue kernels
remain possible, and the theorem supplies no unit member of U0.
Only this assigned directory is written; authority, index, commits and
pushes remain with the controller. Source hashes and the exact added-file
patch digest are recorded in freeze.json for independent review.
