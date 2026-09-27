# A source-coordinate projection with reduced conductor

27 September 2026. AUTHOR PROOF; independent mathematical review pending.
Read base: 5fa9aac460cf9075da5e73a20f13f789e3ab6195.
Consumer: W16_SCOPE_ASSEMBLY. Universal target: U3.
Existing owner: W16_GLOBAL/algebra/global-obstruction-descent.

## 0. Statement and exact gain

Let F=(P,Q):X=A2_C -> Y=A2_C satisfy J(P,Q)=kappa in C*.
There is a polynomial SOURCE coordinate t, obtained from linear coordinates
x,y by

    t=y+a*x^2+lambda*x, s=x,                              (1)

such that, for S=C[x,y]=C[t,s], R=C[P,Q], and B=R[t]:

1. S is finite over B, has the same fraction field, and is its normalization.
2. The finite normalization nu:X -> Z=Spec B is unramified. Outside a finite
   set of Z, each singular point has exactly two geometric preimages and is
   an ordinary transverse double point (a node times a smooth parameter).
3. The complete conductor c=(B:S) is radical. In the monic-P frame, if
   H(T,U,V) is the monic-V relation of t,P,Q and Delta=H_T(t,P,Q), then

       c=Delta*S, and Delta is squarefree up to a nonzero constant. (2)

4. The hypersurface B is seminormal, including at the finitely many exceptional
   points. No normality of B is asserted.

The choices of x, a, lambda avoid finitely many exceptions at the respective
steps. Their exceptional sets depend on F; no degree or delay bound is assumed.
The proof treats all actual source points, not a selected chart, prefix, degree
box, or finite-dimensional witness space. The original ring R inside S and its
finite normalization A in Frac S are retained. Source expressions of P,Q change,
not their underlying functions; scaling P by a constant does not change R.

This is a source-wide reduction to REDUCED DOUBLE GLUING, not a proof that such
gluing is absent. It removes conductor multiplicity and non-seminormality from
this choice of primitive projection. It does not exclude an additional class of
Keller sources, establish conductor stability, or close W16/JC2. Generic nodal
projections and seminormality are classical; no literature-priority claim is made.
The restricted, coordinate-preserving construction is proved rather than inferred
from an unrestricted generic-projective-projection theorem.

Globality contract:
- kind: theorem
- claim: Every actual complex plane Keller source admits the source-coordinate projection (1) with finite normalization and reduced conductor, ordinary double singularities in codimension one, and seminormal intermediate ring.
- quantifiers: Every polynomial Keller pair, arbitrary field degree and complete finite source supports; all source points and conductor components are retained.
- gain: Reduce the full-source conductor route to a reduced double-gluing problem without a special-source admission hypothesis. No claim that reduced gluing is impossible.
- failure: A lost triple component, failed generic-value argument, nonfinite projection, or invalid local normalization-to-node transfer defeats the reduction. Seminormality must not be promoted to normality.

## 1. Actual equal-image configurations, not abstract compatible sheets

Put K=C(P,Q), L=C(X). Since the source Jacobian is nonzero, L/K is finite
separable. For r=2,3 let E_r be the open subvariety of the r-fold fibre product
X x_Y ... x_Y X consisting of pairwise distinct points. Its maps to X and Y are
etale (after restricting to the open of distinct tuples). Consequently E_r is
smooth of pure dimension two when nonempty and has finitely many irreducible
components, all dominating Y. No finiteness or properness of F is assumed.

First choose a linear source coordinate x with L=K(x), and complete it by y.
This can be done using constant coefficients: in a normal closure there are
finitely many pairs of distinct K-embeddings. For each pair, equality on
x0+b*y0 rules out at most one b in C, since the pair cannot agree on both
original generators x0,y0. Avoid these finitely many constants.

Thus, at the generic point of every E_r component, x_1,...,x_r are distinct.
In particular their pairwise differences are not the zero functions. This is
a generic statement about the tuple varieties, NOT pointwise injectivity of
x or of F. At exceptional actual tuples equal x-values are allowed.

## 2. A quadratic shear eliminates divisorial triple identifications

Use coordinates X0=x, Y0=y+a*x^2. For a distinct triple define

    C_a=(x2-x1)*(y3-y1)-(x3-x1)*(y2-y1)
           +a*(x2-x1)*(x3-x1)*(x3-x2).                   (3)

This is the determinant testing collinearity after the shear. On each E_3
component its coefficient of a is nonzero by section 1. Hence at most one
constant a makes C_a identically zero on that component. After avoiding these
finitely many values, the collinear-triple locus has dimension at most one.
If E_3 is empty there is nothing to exclude.

We simultaneously ensure the finite-projection condition. Expand

    P(x,y)=sum p_ij*x^i*y^j, D=max{i+2j:p_ij!=0}.

The polynomial

    gamma(a)=sum_(i+2j=D) p_ij*(-a)^j                    (4)

is not identically zero: different j give different powers of a and determine
i. Avoid its finitely many roots, and also a=0 if convenient. In coordinates
(1), substituting x=s, y=t-a*s^2-lambda*s makes P a degree-D polynomial in s
with NONZERO CONSTANT leading coefficient gamma(a), independently of t and
lambda. Divide P by this scalar to make it monic. R is unchanged, and the new
source-coordinate Jacobian is the old one times the nonzero constant
-1/gamma(a). Denote it again by kappa.

Now fix such an a. For a triple with t1=t2=t3, all x_i must be distinct:
if x_i=x_j, equality of t forces y_i=y_j, contradicting distinct source points.
Such a triple is therefore in the part of C_a=0 where all x-differences are
invertible, and its common direction uniquely determines

    lambda=-(Y0_2-Y0_1)/(x2-x1).                        (5)

On this at-most-one-dimensional finite-type variety, positive-dimensional
fibres of (5) occur only at the constants taken on its finitely many
one-dimensional components on which the function is constant. Avoid those
constants. All remaining fibres are zero-dimensional finite-type schemes and
have finitely many geometric points. Thus for generic lambda the full triple
coincidence locus is finite. No bounded triple census was used.

## 3. The pair coincidence divisor is smooth and reduced

Every pair with t1=t2 also has x1!=x2. On

    U_2=E_2[(x2-x1)^(-1)]

define the REGULAR function

    rho=-(Y0_2-Y0_1)/(x2-x1).

The equation t1=t2 is (x2-x1)*(lambda-rho)=0. On any component where rho is
constant, avoid that value of lambda. On any other component, rho has only
finitely many critical values. Here is the needed characteristic-zero argument,
so no properness hypothesis is hidden in a generic-smoothness invocation:

The critical locus d rho=0 is a finite-type closed subvariety of the smooth
surface. On each irreducible component of that locus the differential of the
restricted function is zero. In characteristic zero a rational function with
zero differential over C is constant. There are only finitely many such
components, so their images are finitely many values. Away from those values,
d rho is nonzero at every point of the fibre. The Jacobian criterion gives a
smooth reduced curve (or the empty set).

Choose lambda outside these finite sets and the exceptional sets of section 2.
The complete pair coincidence scheme

    D_2={(p1,p2) in E_2 : t(p1)=t(p2)}                  (6)

is smooth and reduced of dimension one, or empty. No tuple with x1=x2 is
lost: as explained above, such a tuple cannot satisfy (6). The equations in
(6) use the unchanged full map F.

## 4. The chosen primitive projection is genuinely finite and birational

Set T0=C[t,P]. Monicity in s gives S=T0[s], finite free over T0. Since
T0 subset B=T0[Q] subset S, it also gives S finite over B. Thus the map
nu:X -> Z=Spec B is finite and surjective. The image is closed: there is no
additional boundary inside Z that could supply unrecorded normalization
branches.

Moreover Omega_(S/B)=0, being a quotient of Omega_(S/R)=0. Hence nu is
unramified. Its off-diagonal fibre product is exactly (6), as schemes; the
diagonal is open and closed for this separated unramified map. In particular
D_2 is finite over X. If the generic degree of nu were greater than one,
characteristic-zero separability would make its off-diagonal fibre product
two-dimensional. Section 3 excludes that. Thus nu is birational.

Normality of S now proves that it is the finite normalization of B in L:
an element of L integral over B is integral over S, and hence lies in S.
The ring B has dimension two, is a domain, and is the quotient of C[T,U,V]
by one irreducible equation H. It is therefore a hypersurface and satisfies S2.

One geometric preimage cannot hide a nonnormal singular point here. Over an
algebraically closed closed-point residue field, an unramified finite fibre
with just one point is that field, with no nilpotents. Nakayama applied to
the finite local normalization module says it is generated by 1 over the
local ring. The normalization map is then an isomorphism there. The same
argument applies after strict henselization at nonclosed points.

## 5. Local double gluing is transverse, not just set-theoretic

Exclude the finite image in Z of the triple locus of section 2. Every
remaining nonnormal point has precisely two geometric normalization points.
The maps from their smooth source neighbourhoods to Y are etale. In a common
etale or analytic target neighbourhood, the two branches of nu(X) are therefore
smooth graphs

    T=t_1(U,V), T=t_2(U,V).

Their coincidence equation is t_1-t_2=0. Its differential is nonzero by
section 3: on the relevant etale pair sheet, it is a unit times d(rho-lambda).
Thus the graph branches meet transversely. A reduced hypersurface with exactly
these two branches has a local equation, up to a unit,

    (T-t_1(U,V))*(T-t_2(U,V))=0.

The two graph equations are independent local coordinates, giving the completed
local form C[[u,v,w]]/(u*v) at a closed point of the double curve. At a geometric
generic point of that curve the analogous form is kbar[[u,v]]/(u*v).
This includes nonsplit nodes before the residue field extension. No assumption
that the two branches belong to two different global conductor components is
made.

For a node the normalization is the two branches, and the conductor consists
of functions vanishing on both branches at the double locus. Its order on each
normalization branch is exactly ONE. This is stronger than saying that two
set-theoretic branches exist: a tangency would have higher conductor order, and
is precisely what the smooth pair-divisor test rules out.

## 6. The complete conductor is squarefree; the projection is seminormal

For clarity the principal-conductor formula from the preceding packet is
reconstructed. Over T0, S=T0[s] and B=T0[Q] are monogenic free algebras of the
same rank D, since Frac B=L. Let H(T,U,V) be the monic-V minimal relation.
The monogenic trace-dual formulas over T0 are

    S^vee=P_s^(-1)S, B^vee=H_V(t,P,Q)^(-1)B.

Testing a*S subset B against B^vee, and using B*S=S, gives

    (B:S)=(H_V/P_s)S.

Differentiating H(t,P,Q)=0 in the complete source gives

    H_V(t,P,Q)=H_T(t,P,Q)*P_s/kappa.

Hence c=(B:S)=Delta*S, Delta=H_T(t,P,Q), up to the irrelevant nonzero
constant kappa. This is an identity on the entire source, not a localized
cancellation. The finite normalization and trace lattices are the ones just
constructed, not the normalization A of R.

Every height-one component of c has order one by section 5. Since S is a UFD
and c is principal, there are no embedded finite-point contributions to hide:
Delta is squarefree and S/c is reduced. A nonzero constant Delta is allowed.

The hypersurface B satisfies S2 and has finite normalization S. By
Greco--Traverso [GT, Theorem 2.6(c) / Corollary 2.7], seminormality can be
checked in codimension one; equivalently in this setting it follows from
reducedness of the normalization modulo the conductor. Regular points and
the double points of section 5 are seminormal, so B is seminormal EVERYWHERE.
The finite triple or other exceptional points are not discarded from this
conclusion: S2 is exactly the local-to-global input that includes them.

Seminormal means, in this characteristic-zero setting, that z in L with
z^2,z^3 in B must already be in B. It does not mean that z^2 in B alone forces
z in B, and it does not mean B=S.

## 7. The remaining gluing is concrete; reducedness is not the missing stability

At the node model write the normalization as k[[z]] x k[[z]], and the local
ring as the pairs (f,g) with f(0)=g(0). Its conductor is (z) x (z), a reduced
ideal. The element (1,-1) is not in this local ring although its square is.
This exposes why a square-root-closedness theorem cannot be obtained by simply
renaming seminormality. Likewise a transverse derivative sends (z,z) to (1,1),
not into the conductor. Reducedness does not supply derivation stability.

The entire polynomial-source control already used in the preceding packet
makes the same distinction without formal notation:

    S0=C[r,s], B0=C[r,s^2,s^3-s], conductor=(s^2-1)S0.

It is finite birational with unramified normalization, seminormal, and has a
radical nonunit conductor. The map (s^2,r+s^3-s) has Jacobian -2s and therefore
is NOT a Keller map on the whole plane. This is a falsifier only for dropping
the additional whole-Keller gluing requirement, not a counterexample to it.

For the actual Keller source, the two target derivations span Der_C(S).
As in the preceding packet, stability of c under both would force its
squarefree generator to be constant and give R=S. This theorem does not prove
that stability. It says that for a lawful source-coordinate projection the
remaining obstruction is a reduced double identification, not an unknown
conductor multiplicity or a non-seminormal singularity.

If the remaining double locus were empty, nu would be an isomorphism and the
existing monogenic inverse suffix would close W16. No emptiness, saturation of
its target images, or prohibition of all such identifications is proved here.
In particular this is NOT the weak-type-one producer of BGV, Proposition 27.5:
that criterion requires the additional source-divisor saturation condition.

## 8. Validation, citations, and review boundary

The checker tests the exact quadratic-shear determinant (3), both polynomial
coordinate compositions, the leading-coefficient formula (4), the divided
pair equation, and local reduced/nonreduced gluing controls. Positive Keller
automorphism controls check the finite projection and conductor identities.
These finite computations are falsifiers for algebra steps, not verification
of the universal geometry in sections 1-6. No AI agents, independent reviewers,
full-repository CI, or live scheduler execution are claimed.

[GT] S. Greco and C. Traverso, On seminormal schemes, Compositio Mathematica
40 (1980), 325-365. Theorem 2.6(c) and Corollary 2.7, printed pp.330-331;
section 3, printed pp.333-335, is classical generic-projection context.
Primary extracted text and page images were read. The general projective
projection theorem is NOT assumed to apply to our constrained family (1);
sections 1-5 supply that family-specific argument. The full paper's proofs
were not independently reconstructed.
https://www.numdam.org/item/CM_1980__40_3_325_0.pdf

[H] E. Hamann, Algebraic observations on the Jacobian conjecture, Journal of
Algebra 265 (2003), 539-561, DOI 10.1016/S0021-8693(03)00226-6. Publisher
abstract read, not the full paper. The intermediate normalization, principal
conductor and seminormality strategy already occur there; no priority claimed.
https://www.sciencedirect.com/science/article/pii/S0021869303002266

[BGV] A. Borisov, O. Gabber and A. Vasiu, arXiv:2609.05746v1. Definition 22.2
and Proposition 27.5 were checked to distinguish their divisor-saturated
weak-type-one criterion from the nodal/seminormal projection constructed here.
The BGV inverse criterion is not an input to sections 1-6.
https://arxiv.org/pdf/2609.05746v1

Repository input: full-source-conductor-20260927/result.md at the read base,
blob 42b3ca0b2b9c5eb640441ee3a8413ca73a21291c. Its finiteness/conductor arguments
are reconstructed; no acceptance of an unreviewed sibling is inferred.

The literature directory was inspected first. The GT PDF was not present;
a container download failed, so no local PDF archival or repository upload of
that PDF is claimed. Primary online page inspection supplied the stated read.

First independent-review checkpoints: constant-coefficient primitive choice;
all triple components and the nonzero Vandermonde coefficient; finite bad
values without properness; finiteness before the normalization argument;
transversality of both retained branches; nonsplit generic nodes; and the
precise S2 hypothesis in the seminormality import. A failure reopens only the
claims depending on that step. No authoritative graph or queue is changed.
