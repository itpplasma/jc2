# Coprime-degree nodal exclusion and finite-singularity cost

20 September 2026. **AUTHOR-PROOF; independent review pending.**
Source: `652646b217f6748d09d2be31ade145601738b25e`.
Author: this Codex session, without delegation.
Novelty: classical Nori criterion with an explicit application to the current C
families; no claim of a new general theorem in the literature.

The four nodal families in the cover table belong to an all-degree class whose
complement group is cyclic. This removes the need to enumerate covers to exclude
that class as a complete Keller nonproper set. It also gives a necessary lower
bound on the singularities of any remaining irreducible component of coprime
parametrization degrees, when that component is the entire nonproper set.

## 1. Statement

Let `D` be the image of a polynomial parametrization

    nu: A1 -> A2,  t -> (p(t),q(t)),
    deg p=r, deg q=s, 1<r<s, gcd(r,s)=1.

If every affine singularity of `D` is an ordinary node, then

    pi_1(A2 \ D) = Z.                                      (1)

Consequently a polynomial Keller map cannot have this nonempty `D` as its
**complete** nonproper set. The conclusion holds for all `r,s` as above and all
covering degrees `mu>1`, including every `(2,3),(3,4),(2,5),(3,5)` nodal family
in `research/unblock-round-20260920/torsion/02-cover-homology-table.md`.

More generally, leave ordinary affine nodes untouched and resolve every other
affine singular point by point blowups until the strict curve is smooth there
and transverse to the reduced exceptional divisor at its smooth points. At
these finite centers let `m_b` be the multiplicity of the current strict curve;
include the final multiplicity-one blowups needed for this transversality. Put

    E_fin = sum_b m_b.

For any such resolution the following sufficient condition holds:

    E_fin < r+s-1  ==>  pi_1(A2 \ D)=Z.                    (2)

Thus an actual complete irreducible Keller nonproper set of this type must
satisfy `E_fin >= r+s-1` for every permitted resolution. In particular, if its
only affine singularities are nodes and `c` ordinary cusps, the standard cusp
resolution gives

    4c >= r+s-1.                                          (3)

These conclusions do not assert that an actual nonproper set is irreducible,
has `m'=1`, or has only nodes or ordinary cusps.

## 2. Imported theorem

Use Nori, *Zariski's conjecture and related problems*, Ann. Sci. ENS (4) 16
(1983), 305--344, Proposition 3.27, printed p. 331
([primary scan](https://www.numdam.org/article/ASENS_1983_4_16_2_305_0.pdf),
PDF page 28, one-based). In the needed form: on a smooth projective surface,
if a nodal divisor `C` meets a second divisor `E` transversely and each
irreducible component `C_i` has `C_i^2>2*nodes(C_i)`, then the kernel of
`pi_1(X\(C union E))->pi_1(X\E)` is abelian.

The original statement and its proof were read, including the reduction to
positive degree of the normal bundle of the normalization. The scan SHA256 is
`1b848c19dcaaa016ff8070a7843cfd89db70cbbec3ce13cd9de080074739cc45`.
Neumann--Norbury, *The Orevkov invariant of an affine plane curve*,
[Theorem 2.1](https://arxiv.org/html/math/0110286v1#S2), also
states the affine application. Nori is the imported premise here; the
application and all intersection calculations are supplied below.

## 3. Resolution at infinity

The parametrization is birational onto its image. Indeed its generic degree
divides both degrees `r` and `s` of the coordinate maps, so that degree is one.
It extends to the normalization `P1 -> Dbar`, whose unique point at infinity
is `[0:1:0]`. A generic projective line pulls back to a degree-`s` polynomial,
hence `deg Dbar=s` and `Dbar^2=s^2` on `P2`.

In the chart at infinity with coordinates `(u,v)=(P/Q,1/Q)`, putting `z=1/t`
gives orders

    ord_z u = a=s-r,  ord_z v=b=s,  gcd(a,b)=1.

The branch and the line `v=0` are resolved by the subtractive Euclidean
algorithm. At each unequal pair `(a,b)` blow up with strict-curve multiplicity
`m=min(a,b)` and replace the larger order by its difference with the smaller.
At `(1,1)` one final multiplicity-one blowup separates the curve from the
boundary crossing (or its tangent boundary component). The curve then meets
one smooth boundary component transversely. Higher terms do not change these
orders or the final nonzero tangent direction.

If `m_1,...,m_l` are these multiplicities, induction gives

    sum m_j^2 = ab,      sum m_j = a+b-1.                  (4)

For example, when `a<b`, the square sum obeys
`S(a,b)=a^2+S(a,b-a)=ab`; the final value is `S(1,1)=1`.
The corresponding linear identity has final value one and the same induction.

Blow up only these infinity centers, leaving all affine singularities intact.
Write `C` for the strict curve and `E_infty` for the reduced boundary. Then

    C^2 = s^2-s(s-r)=rs.                                 (5)

The infinity delta invariant, also obtained from (4), is

    delta_infty = sum m_j(m_j-1)/2
                = (s-r-1)(s-1)/2.

Since the normalization is rational, the plane arithmetic-genus formula gives

    2 delta_aff = (s-1)(s-2)-2 delta_infty
                = (r-1)(s-1).                            (6)

For a nodal affine curve, `delta_aff` is precisely its number of nodes.
Combining (5)--(6),

    C^2-2*nodes(C) = rs-(r-1)(s-1)=r+s-1>0.               (7)

All hypotheses of Nori now hold: `X` is smooth projective, `C` is nodal,
and its sole boundary intersection is transverse at a smooth point of
`E_infty`. Also `X\E_infty=A2` is simply connected. The whole complement
group is therefore abelian. The first homology of the complement of a reduced
irreducible affine plane curve is `Z`, generated by a meridian, proving (1).

## 4. Resolution of non-nodal affine singularities

Perform the additional finite blowups in Section 1 and include their reduced
exceptional divisor in `E`. The complement `X\(C union E)` is still
`A2\D`. In contrast, `X\E` is `A2` minus the finite set of original
non-nodal singular points, and is still simply connected.

Let `n` be the number of ordinary nodes left unresolved. The plane-curve delta
transformation under a point blowup gives

    2(delta_aff-n) = sum_b m_b(m_b-1).

Each blowup decreases the strict curve's self-intersection by `m_b^2`. Hence
on the final surface,

    C^2-2n = rs-sum_b m_b^2-2n
           = r+s-1-sum_b m_b = r+s-1-E_fin.               (8)

The strict curve is nodal and meets `E` transversely. If (8) is positive,
Nori applies again and proves (2). For an ordinary cusp the three resolution
multiplicities are `2,1,1`, so its contribution to `E_fin` is four, proving (3).

## 5. Keller application and checks

Use the independently reviewed abelian-complement theorem
`UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM`. Briefly, the covering
monodromy is transitive and abelian. Every target component meridian has a
retained fixed sheet. In a transitive abelian action an element fixing one
sheet fixes every sheet; normal generation by meridians forces `mu=1`.

The companion arithmetic checker resolves actual implicit polynomial curves
at infinity and compares with the genus and canonical-divisor calculations.
It also checks the cusp equality case and rejects a non-coprime degree pair.
Those finite checks support the implementation; the all-degree assertion is
the induction (4), the application of Nori, and the reviewed Keller suffix.

An ordinary affine cusp with parametrization `(t^2,t^3)` is an essential
negative control: `E_fin=4=r+s-1`, so the strict inequality fails. One cannot
discard non-nodal singularities. For several components, resolving their
mutual contacts at infinity introduces additional self-intersection losses;
(5) cannot be used unchanged. For `m'>1`, additional Puiseux data can change
the infinity calculation. No universal C or B0 conclusion is asserted.

Executed: `python3 research/frontier-global-20260920/C/check_nori_resolution.py`
with SymPy 1.14.0, exit zero. It checked 349 coprime degree pairs with `s<=35`,
four implicit-curve blowup calculations, the nodal/cusp controls and the stated
mutations. This is an arithmetic replay by the author, not an independent review.
