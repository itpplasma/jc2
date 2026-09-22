# Independent contraction audit

22 September 2026. Fresh Astra Low review, no escalation.

VERDICT: PASS.

REVIEWED SCOPE: The intrinsic nonconstant-unit obstruction in Section 2,
the explicit morphism and its entire contraction/image description in
Section 1, and the distinction between the general failed producer and
the still-open three-specified-fibres producer in Section 3.

FIRST BAD BRIDGE: none.

## Frozen input and dependency scope

Candidate: `../contraction-countercontrol-max.md`, writing base
`08cd5b15e16ce2ead2d14c17cf7a79fda9b77767`.
Independently verified SHA-256:

```text
candidate: 5eded084e5c5d53d658d935ac17d8927eff06f43499d6577afe41cf7f9da5dfe
/tmp/jc2-triad-contraction-countercontrol-max.patch:
307d0da0c62e148252376e8159c4ab23700545b510cc4260f9b1bf1dd9191819
```

The patch adds the candidate alone. Review checkout HEAD was
`0dd51d4ca81e2820c3aa1071427fe3afff118790`; the frozen candidate hashes
matched despite that advancement. I read PLAN, the frontier context,
the candidate, and the exact algebraic adapter in
`../../two-polar-source-sections/rational-residue-triad-max.md` with its
`review-triad-astra/review.md`. The existing source-adapter review is
reused unchanged; no new audit of its proper-family dependencies is
claimed. Neither main theorem here needs that adapter to be valid.
The linked `low-handoff.md` is background only: neither the unit
obstruction nor the explicit countercontrol depends on a claim from it.
That handoff is excluded from this review's evidence scope.

## Reconstruction of the intrinsic argument

Let D=Jac(u,-). Comaximality makes A,B,W pairwise comaximal. The identity
gives D(A)=Aa and D(B)=Bb, with a-b=W, and consequently
D(W)=W(b-A). For any irreducible factor p of one of these three
polynomials, write that polynomial p^m h with p not dividing h.
Dividing its logarithmic-derivative equation by p^(m-1) and reducing
modulo p gives m h D(p)=0. Characteristic zero yields p dividing D(p),
including every multiplicity m.

The induced derivation on C(E) is nonzero. Otherwise D(x),D(y) both
vanish modulo p, contradicting the unit gradient ideal. Its constants
are C: if a nonconstant f were killed, C(E)/C(f) would be finite
separable and a derivation zero on C(f) would be zero on C(E).
Thus u=c on E.

Write u-c=pH. At every point z of E, du(z)=H(z)dp(z) is nonzero.
Therefore H has no zeros on E, p has multiplicity one in u-c, and E
is smooth. In particular H restricts to a unit. Distinct components
of a fixed fibre cannot meet: their product factorization would make
du zero at an intersection. Components from different fibres cannot
meet either. These facts justify disjointness without assuming
irreducibility of fibres.

If p divides A and A=p^m H_A, every irreducible factor of H_A is
vertical by the preceding argument, hence disjoint from E. Therefore
H_A|E is a unit, and B|E is a unit by comaximality. Suppose all units
of O(E) are constant. Then H,H_A,B restrict to nonzero constants.
The exact polynomial identity D(p)/p=Jac(H,p) follows from u-c=pH.
Since H-h0 belongs to (p), Jac(H,p) vanishes modulo p. Tangency of D
likewise shows D(H_A) and D(B) vanish modulo p. In the localization
along E,

```text
a = m D(p)/p + D(H_A)/H_A,
b = D(B)/B.
```

Both restrict to zero, contradicting a-b=W and W|E=B|E nonzero.
Thus the argument works for arbitrary multiplicity in A, without
confusing that multiplicity with the reduced u-fibre multiplicity.
Swapping A,B negates both sides of the original identity. Replacing
(A,B,u) by (W,B,-u) also preserves it, with new difference A.
This proves the same assertion for factors of B and W. In particular
none of these curves is A1. Birationality, rational generic fibres,
and the existence of a polynomial mate were not used.

For the actual rational source adapter, rationality of the complete
special-fibre components is already part of its reviewed dependency
scope. A smooth rational affine curve with a nonconstant unit must
have at least two missing points in its smooth completion. That is
the scope in which the puncture consequence is needed here.

## Independent reconstruction of the countercontrol

Put w=xy-1. The identity xy-w=1 proves [w:y] is defined everywhere.
The gradient certificate expands to
-(2xy+1)(2xy-1)+4x^2y^2=1.

An independent direct inverse calculation on the s=y/w chart is
particularly decisive. Since U=xw,

```text
Us=xy,    Us-1=w,
x=U/(Us-1),    y=s(Us-1).
```

Conversely, these expressions give xy=Us and w=Us-1, proving a
scheme isomorphism between the source w!=0 and the target s-chart
with Us!=1. The s-chart is precisely P1 minus t=0; Us=1 there is
precisely t=U. The complementary source curve w=0 has xy=1 and
therefore y!=0, and maps to (U,t)=(0,0). This proves the exact image
and proves that every contracted curve is w=0, without relying on a
critical-locus test alone. Its coordinate ring is C[x,x^-1], so it
is C*. The inverse also proves birationality. On the finite t chart,
substituting s=1/t gives the two displayed formulas in (8).

Direct derivatives give

```text
Jac(u,w/y)=(2xy-1)/y^2-x^2=-(xy-1)^2/y^2=-t^2,
Jac(u,y/w)=1.
```

The second identity also follows by differentiating s=1/t on the
overlap and extending the regular identity. On x=0, [w:y]=[-1:y],
so that line maps injectively, with U=0; it is not contracted.
The two omitted curves are A1 sections t=0 and t=U, meeting once.
Their union has compactly supported Euler characteristic 1. Its
complement has characteristic 1, and the source adds a C* of
characteristic zero, consistently giving chi(A2)=1.

For U=c!=0, x is nonzero and y=(c+x)/x^2, so the generic u-fibre is
C*. At t=1, y(x-1)=1 and u=x/(x-1) is nonconstant. At t=infinity,
y=0 and u=-x. Thus this example fails the stipulated contraction
of three fixed projective fibres. These exact hand calculations
are independent verification; no author computation run is being
reported as an independently executed oracle.

## Consumer and limits

For a triad, [B:W] is everywhere defined, and
Jac(u,B/W)=(B D(A)-A D(B))/W^2=AB/W.
All components over 0,1,infinity are vertical by the intrinsic proof
and are therefore contracted. On their complement this Jacobian is
nonzero. Consequently these are exactly the contracted curves when
the map is birational (indeed the noncontraction assertion away from
them does not require birationality).

REPLACEMENT ARGUMENT: none required. The calculations above expand
the existing proof and independently certify its maps and multiplicities.

CONDITIONAL SUFFIX THAT SURVIVES: If the particular nonsingular
birational triad must have an A1 component among its three specified
projective fibres, the unit obstruction excludes it. That producer
remains unproved.

UNNECESSARY DEPENDENCIES: Abhyankar--Moh, contraction classification,
and any general Euler-characteristic obstruction are unnecessary.
The unit theorem needs neither birationality nor a polynomial mate.

NON-CLAIMS: This is not a nonsingular triad example, a Keller example,
an exclusion of the actual three-polar source, or a JC2 proof. The
countercontrol invalidates only the broader A1-contraction producer.
No authoritative state, source proof, or existing review was changed.

REOPENING CONDITION: A changed candidate or a concrete defect in the
arguments above. The narrower producer requires input that uses the
three specified fibres or the Hamiltonian identity beyond the broader
geometry realized by this control.
