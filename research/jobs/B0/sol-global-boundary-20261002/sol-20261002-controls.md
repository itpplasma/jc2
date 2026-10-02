# Full-plane finite control with positive canonical boundary

2 October 2026. Task 5/7. Author proof; fresh independent review pending.
Outcome: exact scoped falsifier, not a Keller source or a graph promotion.

## Quantified scope and carrier

The false bridge is: EVERY smooth affine rational surface Y containing the
FULL original X=A² as an open, finite over a target A², with constant units,
free missing-prime classes and a globally free finite target algebra, has
torsion canonical class. No degree cutoff is part of this proposed bridge.
The example below falsifies it even with one missing A¹, degree three, an
explicit finite multiplication algebra and effective positive canonical
class. It does not falsify any assertion retaining constant nonzero source
Jacobian. All its data belong to ONE surface and ONE polynomial source.

Use coordinates a,b on X and define the domain

    A=C[x,y,z,w] ⊂ C[a,b]=S,
    x=a, y=ab, z=b(ab−1), w=b²(ab−1).

An exact presentation is

    xz=y(y−1),   xw=yz,   (y−1)w=z².                 (1)

Let Y=Spec A. On y−1≠0, eliminate w; this is the corresponding open of
the smooth surface xz=y(y−1). On y≠0, eliminate z and obtain

    C[x,y,y⁻¹,w]/(x²w−y²(y−1)).                     (2)

This is smooth: if x≠0 the w derivative is nonzero; if x=0 then y=1,
where the y derivative is −1. The two charts cover, are irreducible and
overlap, so (1) is a smooth integral affine surface, not an unsaturated
presentation containing an extra component.

The entire complement of the image of X is

    E={x=0,y=1,z=0},   w arbitrary,   E≅A¹.          (3)

On Y\E the inverse coordinates are a=x and b=y/x where x≠0,
or b=z/(y−1) where y−1≠0. These opens cover Y\E and agree.
Thus j:X→Y is exactly the full-plane open immersion.

This Y is the affine modification in sol-20261002-units.md: blow up
(0,1,0) on xz=y(y−1), then delete the strict transform of {x=0,y=1}.
Indeed w=yz/x has poles only on that divisor. On y≠0 it is precisely
the chart z=xw/y of the modification; the other chart is unchanged.

## Canonical class and all missing-prime valuations

The canonical form on the initial quadric is

    Ω=dx∧dy/x=dx∧dz/(2y−1),   Ω|X=da∧db.

Near E, using z=xw/y and y−1=x²w/y², it becomes

    Ω=x dx∧dw/[y(3y−2)].                            (4)

The denominator is a unit along E; hence div_Y Ω=E. Since A⊂S,
A*=S*=C*. Localization at X gives Cl(A)=Z[E], with no relation:
a principal divisor supported on E restricts to a unit on X and is
therefore a constant. In particular K_Y=[E] is nonzero, effective,
Cartier and nontorsion. This includes every missing prime: there is one.

At its generic point v_E(x)=1, v_E(y)=0, v_E(z)=1, v_E(w)=0;
thus v_E(b)=−1, while y−1=x²w/y² has valuation two.

## Explicit finite target, normalization and multiplication

Put R=C[r,t] with r=x+w and t=y. The map π:Y→Spec R is finite:

    x³−r x²+t²(t−1)=0,   w=r−x,
    z²=(t−1)(r−x).                                  (5)

More strongly, A is free of rank three over R, with basis 1,x,z.
The complete multiplication rules are

    x²=r x−t z,   xz=t(t−1),   z²=(t−1)(r−x).        (6)

These span every monomial. Their generic independence follows because
the rational map r=x+t²(t−1)/x² over C(t) has degree three; equivalently
its defining cubic in (5) is irreducible over C(r,t). Since
z=(r x−x²)/t in the fraction field, 1,x,z are independent there.
Thus there are no hidden target relations or extra module relations.

The source and cover fields agree: Frac A=C(a,b), since b=y/x.
Normality plus finiteness therefore makes A the FULL integral closure
of R in that source field, not an unrelated cover. It also equals the
integral closure of R inside S. This is the exact finite-normalizer
carrier, with the single Keller hypothesis removed.

In this basis the trace pairing is

    [ 3  r           0           ]
    [ r  r²          3t(t−1)      ],
    [ 0  3t(t−1)     2r(t−1)      ]

whose determinant is

    Δ=(t−1)(4r³−27t²(t−1)).                         (7)

Hence finite global freeness, an explicit multiplication table, and
the finite-duality module Hom_R(A,R) do not force A-triviality or
torsion of the canonical A-module. The latter is locally invertible
because Y is smooth but has class [E]≠0.

## Exact Keller failure, retained ramification and target factorization

On the same full X the polynomial target map is

    F=πj=(a+b²(ab−1),ab),
    J(F)=a−2ab³+2b²=x−2w=3x−2r.                    (8)

The Jacobian vanishes on the retained curve H={J(F)=0}; for example
(a,b)=(0,0) is a critical point. The polynomial is irreducible: it is
linear in a, and gcd(1−2b³,2b²)=1. Its closure Hbar is the reduced
divisor of the regular function x−2w on Y, and E is not a component.
Consequently

    div_Y(π*(dr∧dt))=E+Hbar,   [Hbar]=0.             (9)

On E, π=(w,1), so residue degree f_E=1 and normal ramification e_E=2.
For the target equation t−1, its full divisor is

    div_Y(t−1)=C+2E,
    C=closure_X{ab−1=0},   [C]=−2[E].              (10)

Here C is retained and has generic ramification index one. In S the
same target factorization is just Q−1=ab−1; its missing valuation is
two, exactly as (10) requires. Thus the factorization/missing-prime
class ledger is realized on this ONE finite carrier.

The norm of the retained Jacobian is

    N_{Frac A/Frac R}(x−2w)=4r³−27t²(t−1).          (11)

The other discriminant factor t−1 in (7) is the omitted E contribution.
In particular the retained critical curve cannot be discarded to recover
a full-plane Keller source. Although F is quasi-finite, it misses (0,1):
the entire reduced π-fiber there is the point x=z=w=0,y=1 in E.
No source properness premise has been assumed or inferred.

## First unsupported bridge, residual and gain

Before this control, the positive-canonical modification only falsified
the open-plane geometry premise. It now falsifies the stronger geometry
PLUS finite-normalizer multiplication/global R-freeness premise. The
gain is an exact same-source scope separator, with explicit discriminant,
boundary index and source Jacobian; it removes no Keller obligation.

For an arbitrary unbounded-degree Keller source, the remaining producer
must use J(P,Q)=κ≠0 to exclude retained ramification and then derive
global canonical torsion or an equivalent genuine additional relation.
Freeness of A over R and finite multiplication alone cannot do that.
The first unsupported bridge is passing from those module facts to
torsion of the rank-one A-module ω_A. The surviving suffix is the
already-known torsion-canonical terminal criterion; this control does
not prove its missing torsion premise.

Exact arithmetic cross-check: symbolic expansion of (8), commuting
multiplication matrices from (6), their defining identities, trace
determinant (7), cubic characteristic polynomial (5) and norm (11).
These check the displayed identities, not an independent theorem oracle.
The proof above supplies the carrier, normality and full-plane geometry.
Fresh independent mathematical review is still pending.
