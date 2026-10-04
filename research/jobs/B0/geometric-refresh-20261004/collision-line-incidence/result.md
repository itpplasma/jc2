# Complete source-line incidence: a compactness obstruction, not a new sign law

2026-10-04. AUTHOR ARGUMENT / EXECUTED GEOMETRIC TEST.
Read base: `6a43359de796a06f836c8c5915d499244a82b02d`.
Consumer: `B0_NEW_GLOBAL_INPUT`. Independent mathematical reconstruction NOT RUN.
No JC2 completion, source-class exclusion, or mathematical gate acceptance.

## 0. What is reused and what is tested

The September 26 curve review already proves that every actual source-line
restriction of a polynomial Keller map is finite birational onto its image,
that a fixed-divisor collision slice has dimension at most one, and that a
parallel collision pencil can escape with a nontrivial common root of unity.
Those facts are reused, not claimed as discoveries. The existing one-line
inverse criterion is Gwozdziewicz's Theorem 1.1, not a new theorem here.

This test changes the parameter space from a single affine pencil or a finite
normalizer defect to ALL affine source lines, including complete projective
pencils. It writes the collision-to-line map, computes its differential, and
proves that any hypothetical noninverse Keller map must have escaping collisions
in EVERY complete pencil. An exact all-parameter localized cubic calculation
shows why a dense image or an elimination ideal is not enough to decide whether
one good line exists. Historical novelty is not asserted.

The new compactness condition is a conditional inverse criterion, NOT a proof
that the condition holds. We do not replace a missing conductor sign with an
unproved assertion of properness.

## 1. The actual source and the space of lines

Let X=Spec S=A2_C, S=C[x,y], F=(P,Q), J(P,Q)=kappa in C*.
Use a second point w=(u,v) of this SAME source. Define

    Z_F = (X x_F X) minus Delta_X.

Since F is etale and separated, its diagonal is both open and closed. Thus Z_F
is an affine smooth scheme, empty or of pure dimension two; first projection
Z_F -> X is etale. It need not be finite. Its individual components need not be
planes. Neither the whole-plane hypothesis nor a degree-decreasing Keller map
is transported to them.

The parameter space of affine source lines is

    L = (P2_source)^dual minus {[0:0:1]}.

The removed point represents the line at infinity, not a missing affine line.
There is a regular morphism

    lambda: Z_F -> L,
    ((x,y),(u,v)) |-> [y-v : u-x : xv-yu].                 (1)

The coordinates cannot vanish simultaneously for two distinct affine points.
Their line contains both endpoints. On u-x != 0 it is y=a x+b with

    a=(v-y)/(u-x),  b=y-a*x.

These charts cover all nonvertical lines; the other chart retains verticals.
Define Bad(F)=lambda(Z_F) as the ACTUAL constructible image, not its Zariski
closure. A line is outside Bad(F) exactly when F restricted to that complete
source line is injective.

```mermaid
flowchart LR
  Z["Two distinct ORIGINAL source points z,w"] --> E["F(z)=F(w)"]
  E --> L["Joining line lambda(z,w) in dual plane minus infinity point"]
  L --> B["Actual constructible bad-line image"]
  B --> Q["Find one line outside the image"]
  Q --> T["Known one-line theorem: polynomial inverse"]
```

This is a conceptual diagram, not an additional proof-status registry.

## 2. Finite fibres: use the old source-line lemma, not dimension guessing

For an affine parametrization i:A1_t -> X of a source line, put p=P o i,
q=Q o i. At least one is nonconstant, and (p',q') never vanishes: the nonzero
direction of i is acted on by an invertible source Jacobian.

For completeness, the following reconstructs the previously reviewed lemma.
The map A1 -> its affine image C is finite, because t is integral over C[p]
when p is nonconstant (use q otherwise). Factor through the normalization of C.
Its projective completion is dominated by P1, hence is P1; all points above its
affine complement have preimages at the single source point infinity, so that
complement consists of one point. After a coordinate choice the normalization
map from the source is a polynomial h(t). The coordinate functions p,q are
polynomials in h; therefore h' divides both p' and q'. It has no zeros, forcing
deg h=1 in characteristic zero. Thus A1 is the normalization of C.

Off-diagonal pairs occur only over the finite singular set of C. Every such
fibre is finite. Consequently lambda has finite fibres, hence is quasi-finite.
This does NOT imply properness or a closed image. It does not reduce the full
two-dimensional collision space to a one-dimensional fixed-divisor slice.

Gwozdziewicz's Theorem 1.1 now gives, conditionally on its exact whole-plane
Keller hypotheses,

    F noninverse  =>  Bad(F)=L.                              (2)

Dominance alone is weaker than (2). Proving the existence of a missing line is
still the substantive source theorem, not a consequence of (1).

## 3. A complete-pencil obstruction missing from an affine-pencil argument

Fix ANY point o=(o1,o2) of the source plane. All affine lines through o form

    P_o = {[A:B:C] : A*o1+B*o2+C=0} ~= P1.

This entire projective line is contained in L: it does not contain [0:0:1].
Let Gamma_o=lambda^{-1}(P_o). It is CLOSED in the affine Z_F, hence affine.

**Conditional compactness theorem.** If Gamma_o -> P_o is proper for even one
o, then F is a polynomial automorphism.

Proof. Its composite with P_o -> Spec C is proper. An affine proper finite-type
scheme over C is finite (Stacks 01WN). Thus its image in P_o is a finite set.
Choose a line of P_o outside that set; it is a complete source line with no
collision. The known one-line theorem applies to the original F. Conversely,
for an automorphism Z_F is empty and this properness condition holds vacuously.
No assumption that Z_F is connected, rational or finite over X occurs.

Hence every hypothetical noninverse Keller source satisfies

    for EVERY o in A2, Gamma_o -> P1 is nonproper.           (3)

In a projective closure of the graph of this pencil map, (3) requires boundary
points over directions of that COMPLETE pencil. Geometrically: collisions must
escape while their joining lines still pass through the fixed finite point o.
The missing point at vertical direction in an affine slope chart must be kept.

```text
                 complete pencil P_o = P1
                 /          |           \
              slope a     other slopes   vertical direction
                 ^          ^           ^
                 |          |           |
          affine collision curve Gamma_o
                 |
       properness would make Gamma_o affine AND proper,
       hence finite, leaving a good source line.

       Noninverse hypothesis therefore forces boundary escape.
       No theorem excluding that escape has been obtained.
```

This is stronger than the invalid inference that a proper map of an affine
parallel-pencil collision curve to A1 must have rank zero. Such a finite cover
of A1 can have positive rank. The use of the COMPLETE P1 pencil is essential.
It still supplies only a conditional suffix and a necessary escape condition.

## 4. Differential of the all-line map

Locally on Z_F write w=psi(z). Set A=Dpsi=DF(w)^{-1}DF(z), d=w-z and d1=u-x.
Etaleness gives this derivative; det A=1 because the two Jacobians equal kappa.
With ell=(-a,1), differentiation gives

    da=ell*(A-I)*dz/d1,  db=ell*dz-x*da,
    lambda^*(da wedge db) = det(d,A*d)/d1^3 * dx wedge dy.   (4)

Thus lambda is critical precisely when the two image tangent vectors DF(z)d
and DF(w)d are parallel, on this chart. This is a polynomial/rational identity,
not a sign: over C, det A=1 does not constrain the sign of det(d,A*d).
There is no assertion that all source-line self-intersections are transverse.
The vertical chart must be used when d1=0.

The source Jacobian condition is essential in producing local inverse branches,
but it does not make the joining-line map etale or proper. That would be a new
premise, not an implication of the displayed differential.

## 5. Exact constructible-image control: closure would lose the good lines

Keep the old localized cubic source separate from X=A2:

    X'=Spec C[t,(t^2-1)^(-1),y],
    h(t)=t^3-3t, P=h(t), Q=y/[3(t^2-1)], J(P,Q)=1.

It is not the whole polynomial plane. On the nonvertical ambient line y=a*t+b,
ordered distinct collision endpoints t,v obey

    C=t^2+t*v+v^2-3=0,
    a*(t*v+1)+b*(t+v)=0,
    (t-v)*(t^2-1)*(v^2-1) != 0.                            (5)

These follow by dividing the exact two differences, without discarding the
stated source exclusions. Let sigma=t+v, pi=t*v. Then

    pi=sigma^2-3,
    a*(sigma^2-2)+b*sigma=0,
    sigma not in {1,-1,2,-2}.                              (6)

Indeed the discriminant of the endpoint quadratic is 12-3*sigma^2 and
(t^2-1)(v^2-1)=(sigma^2-1)(sigma^2-4). Thus (6) is an exact equivalence,
not only necessary elimination equations.

For a!=0 the two roots of the quadratic in (6) have product -2. Both are in
the excluded set only for pairs {1,-2} or {-1,2}, giving b=a or b=-a.
For a=0,b!=0, sigma=0 is admissible. For a=b=0 there are infinitely many
admissible sigma. Therefore the bad-line image in this chart is exactly

    A2_(a,b) minus {a!=0 and (b=a or b=-a)}.                (7)

It is dense but not surjective. Its Zariski closure is all A2, so the ordinary
elimination ideal in C[a,b] is zero although there are good lines.
Specialization must retain the invertibility conditions in (5); a resultant
or an elimination ideal recording only the image closure loses the answer.

At (a,b)=(0,0) the collision fibre is positive-dimensional. This exposes where
the complete-source-line normalization lemma fails on this localized model.
For instance y=t+1, after deleting t=+/-1, is injective for this F but is not
a complete affine line contained in X'. It cannot be fed to the whole-plane
one-line theorem. Vertical t=c lines with c!=+/-1 are also injective; the
ambient map still does not extend as a polynomial Keller pair to all A2.

A second geometric control is the disjoint union of the two standard affine
charts A2 of L mapping by open immersions onto L. It is an affine smooth
quasi-finite etale surjection. Thus affineness plus quasi-finiteness (even
etaleness) is not itself a contradiction to surjecting onto this line space.
No claim is made that this abstract cover is a collision space of a Keller map.

## 6. Escape outside degree-drop directions: explicitly reused information

Let nonvertical line parameters (a_j,b_j) converge to (a0,b0), where the leading
coefficients of P(t,a*t+b) and Q(t,a*t+b) are nonzero of fixed positive degrees
p,q. Suppose a sequence of distinct collision endpoints escapes.
Then BOTH t_j,v_j go to infinity. One bounded endpoint would have bounded
image while the other has unbounded P image by the uniform nonzero leading
coefficient. Equal P values force v_j/t_j, after a subsequence, to tend to a
nonzero root zeta with zeta^p=1; equal Q values give zeta^q=1. The divided
P-difference divided by t_j^(p-1) excludes zeta=1, since its limit would be
p times the nonzero leading coefficient. Consequently

    zeta != 1,  zeta^gcd(p,q)=1.                           (8)

This is the earlier reviewed parallel-pencil escape calculation, extended by
the same uniform leading-coefficient argument to moving slopes. It is not a
new coprime-degree theorem. It excludes this escape only when gcd(p,q)=1;
a minimum RNS source has no reason to satisfy that condition. At every
degree-drop direction, and in the vertical chart, (8) must be replaced by the
actual local equations. No finite list of roots eliminates their arbitrary
lower-order contact data or proves a finite terminal classification.

## 7. Result and next discriminators

Executed: the whole-source incidence construction, its complete-pencil
compactness implication, its exact critical-locus differential, and the full
constructible bad-line image of a hostile control. Known normalization and
root-of-unity lemmas are identified as reused. This does not produce a good
line, proper pencil, conductor sign, or polynomial inverse for arbitrary F.

The next admissible construction must analyze the actual projective graph of
Gamma_o -> P1 for a variable finite centre o and use the FULL P,Q equations
to exclude all its escape for at least one o, OR directly exhibit a line
outside the actual constructible bad-line image. It must handle degree-drop
and vertical directions as well as nontrivial roots in (8). A closure-only
elimination, dimension count for the unrestricted two-dimensional Z_F, or
assumed properness is insufficient.

This direct source-line route can bypass the present B0 upper/vanishing/finite-
cover alternatives. Those are current proof architectures, not an exhaustive
classification of all possible JC2 proofs. The canonical graph retains a
separate OPEN producer and review-gated candidate route. No old theorem status
or gate is changed. This is the precise stopping point of the favorite test.
