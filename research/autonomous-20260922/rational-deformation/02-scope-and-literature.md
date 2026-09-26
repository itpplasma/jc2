# Scope and literature corollaries for the Danielewski endpoint

22 September 2026. AUTHOR ADDENDUM; fresh review required. This note does not
change the frozen intersection proof or checker.

Retain its notation

    a=-4/27,
    B=C[P,v,W]/(P^2W-v(v-a)),
    Y=Spec B,

and the surjective etale map

    phi:A2 -> Y-{o},       o=(P,v,W)=(0,a,0),           (1)

of generic degree three.

## 1. Exact BGV and old D0 identification

The scaling

    X=P,       Z=2v/a-1,       R=4W/a^2                (2)

identifies `Y` with the old D0/04 covering surface

    X^2R=Z^2-1.                                         (3)

It also identifies `Y` with the `l=1` member of Borisov--Gabber--Vasiu's
family. Their definition is

    S^2_(f,g,K)=Spec K[x,y,z]/(x f(x)+y g(y)z).

For `f(t)=t-1`, `g(t)=t^l`, and specifically `l=1`, the substitution

    x=v/a,       y=P,       z=-W/a^2                    (4)

turns the defining equation into

    (v(v-a)-P^2W)/a^2=0.

Thus, over `C`,

    Y ~= S^2_(t-1,t,C).                                 (5)

In Remark 25.5 of A. Borisov, O. Gabber, A. Vasiu, *On endomorphisms of
affine spaces and the Jacobian problem*, arXiv:2609.05746v1, printed p. 115,
the authors state that in characteristic zero they do not know, for
`l in N`, whether there are etale maps

    A2_K -> S^2_(t-1,t^l,K)

with finite complements. Equations (1), (4), and (5) answer this existence
question over `C` for `l=1`: the complement is the single point

    (x,y,z)=(1,0,0).                                    (6)

Nothing here treats `l!=1`, classifies such maps, or proves the plane
Jacobian conjecture.

The degree-three cover (1) is generically non-Galois. Its field extension is

    C(s,t)/C(P,v),       k^3-k^2-v=0.

The cubic is irreducible by the frozen proof. Its discriminant is

    Delta=-v(4+27v)=-27v(v-a)=-27P^2W.                 (7)

This is not a square in `C(P,v)`: its valuation at `v=0` is one. Hence the
irreducible cubic has normal-closure group `S_3`, rather than being Galois.
This agrees with BGV Remark 25.5, which cites a nonexistence theorem only for
generically Galois maps of the indicated kind.

## 2. The target degree is at least three

Suppose `F,G in B` satisfy `{F,G}=1`, and set

    H=(F,G):Y -> A2,       E=C(F,G),
    delta=[Frac(B):E].                                     (8)

The frozen proof gives `B^*=C^*`. Since `H` is etale, Miyanishi's Lemma
2.5.1 applies with `Pic(A2)=0`: `H` is an affine pseudo-covering, i.e. its
image has finite complement. The primary statement is M. Miyanishi,
*Lectures on Geometry and Topology of Polynomials -- Surrounding the
Jacobian Conjecture*, arXiv:1504.07179v1, Section 2.5, printed pp. 104--106.

The paragraph immediately after that lemma states that for a Galois affine
pseudo-covering of smooth affine varieties, normalization of the target in
the source field is finite etale. Its codimension-one input is retained
unramified divisors; Galois transitivity makes every divisor above them
unramified, and purity removes codimension-two branching. Thus if
`Frac(B)/E` were Galois, normalization would give a connected finite etale
cover of `A2`. Over `C` such a cover is trivial, so `delta=1`.

But `delta=1` is impossible: composition with (1) would be a polynomial
Keller map of geometric degree three, contrary to Orevkov's Theorem 1.1.
Therefore

    Frac(B)/C(F,G) is not Galois.                         (9)

Characteristic zero makes every quadratic extension separable and Galois.
Consequently `delta!=2`; together with the preceding exclusion,

    delta>=3,        [C(s,t):C(F,G)]=3delta>=9.          (10)

No proper case is hidden here. If `H` were proper, etale and quasi-finite
would make it finite etale, hence an isomorphism with `A2`. Yet `Y` is not
isomorphic to `A2`: projection to `P` gives

    Y_(P!=0) ~= G_m x A1,

while the fiber `P=0` is the disjoint union of the two affine lines `v=0`
and `v=a`. Additivity and multiplicativity of compactly supported Euler
characteristic give

    chi_c(Y)=0+2=2 != 1=chi_c(A2).                       (11)

Hence every hypothetical bracket-one `H` is a nonproper, non-Galois affine
pseudo-covering of degree at least three. This is the precise endpoint for
this surface; it neither constructs such an `H` nor excludes all of them.
