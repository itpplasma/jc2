# Retained normalizations: the missing finite/end compatibility

21 September 2026. Independent T123 AUTHOR-PROOF; fresh review pending.
Source refresh 9af5891ff9ef7c2df751ef615d2a967ecfed854a. The changes since
1b2703f9 are separate uniform/geometry work; this lane's inputs are unchanged.
This packet closes a bookkeeping ambiguity, not unrestricted JC2.

## 1. The actual normalized pullback, not a selected curve model

Let F:X->A2 be the ACTUAL smooth etale open source of the normal finite
map pi:Y->A2. Fix a complete reduced target component D_i, with finite
normalization nu_i:C_i->D_i and C_i=A1. Set Sigma_i=F^-1(D_i), with its
reduced structure. Since the pullback is etale over the reduced curve D_i,
it is already reduced. Then

    normalized(Sigma_i) = X x_(A2) C_i.                       (1)

Proof: the right side is finite over Sigma_i, and is normal because it is
etale over the smooth curve C_i. Over the smooth locus of D_i the map is an
isomorphism, and every component dominates D_i since F is quasi-finite.
Thus it is finite and birational, and is the normalization. This also follows
from Stacks, Lemma 37.19.3 (normalization and smooth morphisms), applied to
Sigma_i->D_i. Its noetherian hypotheses hold for these algebraic curves.
The primary statement and proof were read at https://stacks.math.columbia.edu/tag/081J.

Consequently the normalized retained curve is an ETale quasi-finite curve
over A1, of total generic degree d_i. Decompose its connected components
as C_(i,a), of respective positive degrees f_(i,a), so sum_a f_(i,a)=d_i.
Normalize A1 in each function field to obtain a finite smooth curve
B_(i,a)->A1. Zariski's main theorem for normal curves identifies C_(i,a)
with an open subset of B_(i,a); its complement is a finite set of points.
Complete B_(i,a) to a smooth projective curve and extend the map to P1.
These missing points on retained normalizations are NOT the missing
prime curves M_j in the surface; the two kinds of missing data must be kept
separate.

## 2. Weighted finite loss is an exact source invariant

For t in C_i above target p, the fibre of (1) over t has exactly n_p points,
one tuple (x,t) for each x in X with F(x)=p. It is unramified. The complete
finite curve cover has total fibre degree d_i, so its deleted points above
t carry total multiplicity

    L_(i,t)=d_i-n_p.                                       (2)

Multiplicity here is the ramification degree of the finite curve cover.
It is NOT the number of deleted points. Off the finite singular strata
there are no additional lost points, by the actual local-source interface:
at a smooth branch each local cover is cyclic and the retained fixed-sheet
section extends. This is the same no-extra-smooth-exception hypothesis used
by C/31 and the higher-singularities packet.

If b_(i,p) counts analytic branches of D_i over p, the total weighted
finite loss is therefore

    L_i=sum_p b_(i,p)*(d_i-n_p).                           (3)

Because the normalized retained curve is etale on its whole open part,
Euler gives chi(normalized(Sigma_i))=d_i-L_i.

Combining (3) with the branch-defect identity yields, at each p,

    L_p := sum_i b_(i,p)*(d_i-n_p)
         = Delta_p+(b_p-1)*(mu-n_p).                       (4)

Thus Delta_p=0 at an ordinary node does NOT mean that the retained
normalizations lose no points there. The second term of (4) is precisely
the loss caused by the other analytic branches. For an irreducible D,
with m=mu-d, the same identity reads

    L_p=b_p*((b_p-1)*m+Delta_p).                          (5)

These equations apply to higher singularities and reducible divisors; no
product group or full Seifert exterior is needed for (1)--(5).

## 3. What trivial regular-fibre monodromy actually implies

Now impose the separately stated whole-Seifert exterior hypotheses used
in T123/04 and actual-gluing/05. The actual regular fibre has longitudinal
winding one, its monodromy is trivial, and actual target-end tori are supplied.
Then every lifted torus orbit has tangential degree one. For a retained
prime, each such orbit gives one place over infinity of its normalized
curve map. Therefore a component of GLOBAL residue degree f_(i,a) has

    exactly f_(i,a) distinct places over infinity,
    each with ramification degree one.                  (6)

In contrast, a missing prime has one infinity place by the rational-tree
source-boundary theorem, so the same local statement forces its GLOBAL
residue degree to be one. Retained primes are not in that deleted boundary
tree. There is no justification for imposing the missing-prime one-place
property on them.

In particular N=1 does NOT imply f_(i,a)=1 for every retained prime. Any
argument using that stronger statement must supply a separate one-place
or residue-degree theorem.

## 4. Exact Riemann--Hurwitz coupling

Let c_i be the number of retained normalized components, G_i the sum of
their projective genera, and q_i the number of deleted FINITE points on
all B_(i,a), counted without multiplicity. Since the open maps are etale,
all finite ramification lies at those deleted points. Its total is

    R_fin,i=L_i-q_i.                                      (7)

There is no infinity ramification under (6). Riemann--Hurwitz on the
smooth projective finite covers therefore gives

    L_i-q_i=2*d_i+2*G_i-2*c_i,
    L_i-2*d_i+2*c_i=q_i+2*G_i >=0.                       (8)

This is a joint retained-source/finite-defect/end constraint. It can consume
c_i from an actual peripheral-orbit source-component theorem, not an
arbitrary chosen count. In the irreducible case, (5) and
sum_p Delta_p=d-1 give

    q+2G = m*sum_p b_p*(b_p-1)-d-1+2c
                            +sum_p (b_p-1)*Delta_p.      (9)

A negative right side excludes that source record. Satisfying (8) or (9)
is not a construction of the retained curves or the ambient source.
No genus bound is silently imported; q and G remain nonnegative invariants
of the actual curves.

## 5. A direct geometric control of the local/global distinction

The finite map of smooth projective curves

    P1 -> P1,  t |-> t+1/t,

has degree two and two simple poles at 0 and infinity. Its infinity
monodromy is trivial, but its global degree is two. Its only ramification
points are 1,-1, with ramification degree two and finite values 2,-2.
Remove 0,infinity,1,-1 from the domain to obtain an etale map to A1.
For this open cover d=2,c=1,G=0,q=2,L=4, and (8) reads 4-2=4-2.
Its Euler characteristic is -2, not 1. This is a curve control, not a
Keller source or a claim of a full target-exterior realization.

The equations follow directly from tau=(t^2+1)/t and
 d tau/dt=(t^2-1)/t^2. They show why several unramified ends cannot be
mistaken for degree one or for an unramified finite cover of A1.

At a smooth transverse target node, a normal local cover germ whose
unique missing branch has ramification e and maps to the first branch
has, after killing the other branch meridian, the model

    (u,v) |-> (u^e,v).

The other, retained branch v=0 then has a deleted point of TANGENTIAL
degree e in its completed normalized map. Thus its global residue degree
is at least e. Under (6) it must have at least e distinct infinity places.
This is another finite/end coupling; it is not valid to exclude it by
asserting that all retained global degrees were one.

## 6. Remaining consumer and provenance

These are exact constraints for the ACTUAL retained curve normalization.
They prevent omission or double counting of cross-branch punctures in the
T123 gluing and source-Euler calculation. Classical inputs are normalization
under etale base change, normal-curve Zariski main, and Riemann--Hurwitz.
The counting and degree distinctions are proved explicitly above.

The universal source-forcing step remains OPEN. Higher-singularity defect
allocations can meet the arithmetic constraints, and zero/one-cone or
proper-divisor-cone Seifert ends can remain. A complete proof still needs
an exclusion of the actual realization of every such residual, rather
than another identification of necessary integers.

Proposed evidence: T123_RETAINED_NORMALIZATION_END_COUPLING,
AUTHOR-PROOF, review pending. The base-change theorem is classical; novelty
of this combined source consumer is unresolved. No independent mathematical
review, checker run, Lean run, or full repository gate is claimed in this file.
