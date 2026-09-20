# B0 — Special cancellation gradient ideal and exact cusp algebra

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.** B0 remains OPEN.

This packet couples the translation-stable generic RNS frame to the first target cancellation.

## 1. Generic centered RNS frame

Use packet 25 to choose a target point c=(c1,c2) in the finite-etale open and
one source point above it, then translate/recenter so c becomes (0,0). The pair
remains literal RNS and the zero fibre consists of exactly mu distinct points.

For notation below simply write the centered components again as P,Q.

Define the special cancellation

    T=Q^r-beta^r P^s.                                    (1)

The northeast terms cancel because the RNS leading forms are H^r and
beta H^s.

## 2. Exact gradient ideal

The target derivatives of t(U,V)=V^r-beta^r U^s are

    t_U=-beta^r s U^(s-1),
    t_V=r V^(r-1).

By the chain rule,

    [T_x,T_y]^T
      = d(P,Q)^T
        [-beta^r s P^(s-1), r Q^(r-1)]^T.                (2)

The Jacobian matrix d(P,Q) is polynomially invertible because its determinant
is one. Therefore the generated ideals are exactly equal:

    BOXED:
    (T_x,T_y)=(P^(s-1),Q^(r-1)).                          (3)

This is an ideal equality in the original polynomial source, not only equality
of zero sets or radicals.

## 3. Exact affine critical scheme

Since the centered generic fibre P=Q=0 consists of mu reduced points, local
coordinates P,Q identify the quotient at each one with

    C[[P,Q]]/(P^(s-1),Q^(r-1)).

Its length is (s-1)(r-1). Hence

    dim_C C[x,y]/(T_x,T_y)
      =mu(r-1)(s-1).                                      (4)

There are no other affine critical points of T, and the complete affine
critical scheme is the disjoint union of mu identical monomial complete
intersections.

At every fibre point the curve T=0 has local analytic equation

    q^r-beta^r p^s=0,

which is an irreducible (r,s)-cusp because gcd(r,s)=1. Its Milnor number is

    (r-1)(s-1),

matching (4), and its delta invariant is half that number.

## 4. T is squarefree

If an irreducible polynomial h occurred with multiplicity at least two in T,
then h would divide both T_x and T_y. By (3), the curve h=0 would be contained
in P=Q=0, impossible because that fibre is finite. Thus

    T is squarefree.                                      (5)

The statement holds in any centered fibre, not only the generic one, as soon
as the fibre is finite.

## 5. Exact projective/toric defect formula

Let d_T=deg T. Since T_x,T_y have no common affine curve, projective Bezout
gives

    I_infinity(T_x,T_y)
      =(d_T-1)^2-mu(r-1)(s-1),                            (6)

provided both derivatives have degree d_T-1; if one degree drops, replace the
product by the literal two derivative degrees. The right-hand side is therefore
nonnegative.

Without using B0/01 one already has d_T<rs(u+v), because the degree-rs(u+v)
northeast homogeneous term cancels.

If the B0/01 central-corner theorem is consumed at author scope,

    T=gamma M^k+lower rectangle,
    M=x^p y^q,

then d_T=k(p+q), and the P1xP1 compactification yields the sharper literal
bidegree identity

    I_boundary^tor(T_x,T_y)
      = 2 k^2 p q-k(p+q)+1
        -mu(r-1)(s-1),                                    (7)

again with actual bidegree drops handled separately.

Equations (6),(7) are interfaces, not contradictions.

## 6. Componentwise function-field interpretation

Factor the squarefree source curve

    T=prod_i T_i.

The target cusp prime V^r-beta^r U^s is irreducible. At its generic point,
the etale source extension is unramified, so the residue-field degrees f_i of
the primes T_i satisfy

    sum_i f_i=mu.                                         (8)

On projective normalizations, each component gives a finite map of degree f_i
to the normalization P1 of the target cusp. It is unramified over every finite
target point where the original plane map remains proper; any extra finite
branching can only be supplied by source points at infinity mapping to finite
target values.

At the chosen generic centre t=0 lies in the finite-etale target open. Hence
component i contains exactly f_i of the mu affine cusps over t=0, each
unramified on normalization.

This statement retains nonproper points elsewhere; it does NOT assert f_i=1.

## 7. Immediate genus budget

Let d_i=deg T_i. Since T_i is irreducible and contains f_i affine cusps of
delta=(r-1)(s-1)/2,

    f_i(r-1)(s-1)
      <= (d_i-1)(d_i-2).                                  (9)

This follows from the arithmetic-genus formula after discarding all other
nonnegative singularity and normalization-genus contributions.

Summing (9) gives a componentwise degree obstruction stronger than treating
all cusps as anonymous singularities of one reducible curve. It is not by
itself a universal contradiction.

## 8. Exact next consumer

The special cancellation now has three simultaneously source-faithful
descriptions:

1. literal lowered RNS support;
2. exact affine critical algebra of length mu(r-1)(s-1);
3. component covers of the target cusp with degrees summing mu.

A closing theorem may attack the infinity defect in (6)/(7), or prove that a
surviving resonant negative face forces too little boundary capacity for the
critical algebra (4).

This avoids the false step of inferring polynomiality from an all-order formal
pair: the critical scheme is computed from the actual P,Q.

## 9. Review obligations

1. Rebuild ideal equality (3) from the chain rule and polynomial inverse
   Jacobian.
2. Check local length (4), including r<s and all mu fibre points.
3. Verify squarefreeness (5).
4. Treat ordinary/projective degree drops explicitly in (6).
5. Verify the P1xP1 bidegree product in (7) before using the author-level
   central corner.
6. Audit the component residue-degree statement (8) without assuming properness
   of the affine restriction.
7. Check genus inequality (9) for reducible T component by component.

No CAS/gate/Lean or independent review is claimed.