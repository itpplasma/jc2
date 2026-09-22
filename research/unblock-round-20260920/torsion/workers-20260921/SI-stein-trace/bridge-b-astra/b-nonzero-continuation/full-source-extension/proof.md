# The nine-sheet end action fails the finite-complement relation

22 September 2026. Astra author packet, **AUTHOR-PROOF; independent review
required**. Base: `0ce464e80ac210e7d4d30244b19a061a627f4cc8`.
The input is the independently reviewed nine-sheet end-action control;
its end connector, sheet labels, and peripheral words are unchanged.

The finite polynomial curve in that control has exactly 45 ordinary
nodes. Resolving its actual infinity point gives a strict curve of
self-intersection 92, so Nori's criterion makes its affine complement
group infinite cyclic. Consequently the literal end inclusion kills

    w=m_0 m_1^(-4)=x y^(-1) t^(-4),                       (0.1)

whereas the frozen action sends this word to `(0 1 5 6 3)`. The action
therefore does not extend to the full finite-curve complement. It cannot
be the action of an original finite normalization with this complete
target divisor, before any Keller coframe or source Euler test.

Equation (0.1) is an exact relation in the global finite complement,
proved from its actual compactification. It is not asserted to be one
individual node relator. No separate rebasing of local groups and no
transport of the source to a model curve are used.

## 1. Frozen polynomial and finite singularities

Use the same normalization as the reviewed control:

    p(T)=T^12+T^7,
    q(T)=T^16+(4/3)T^11+(2/9)T^6-(4/81)T.               (1.1)

Its finiteness, birationality, and immersion were independently reviewed
in `../nine-sheet-control.md`, Section 1. They can also be checked directly.
The polynomial `q^3-p^4+(5/81)pq` has degree 23, so the generic
normalization degree divides 12, 16, and 23 and is one. The parameter is
integral over `C[p,q]` from its monic degree-12 equation. Finally

    p'=T^6(12T^5+7), q'(0)=-4/81,
    q' modulo (12T^5+7)=80/81.

Every finite normalization branch is smooth. It remains necessary to
prove that every multiple image is exactly a transverse double point.

### 1.1 All off-diagonal pairs

Suppose `p(T)=p(S)` and `q(T)=q(S)` with `T!=S`. Neither parameter is zero:
if `p(S)=0` and `S!=0`, then `S^5=-1` and `q(S)=(5/81)S!=0`. Put

    z=S/T, u=T^5.

Then `z!=0,1`. The first equality gives

    (1-z^12)u+(1-z^7)=0,
    u=(z^7-1)/(1-z^12).                                  (1.2)

The denominator cannot vanish: `z^12=z^7=1` would imply `z=1`.
After substituting (1.2), the second equality has numerator

    (z-1)^4 (z+1)^5 (z^2+1)^5 F(z),                       (1.3)

up to the nonzero factor `81(1-z^12)^3`, where

    F(z)=5z^18-z^17-4z^16+25z^14-5z^13-2z^12
           +27z^11+30z^10-15z^9+30z^8+27z^7-2z^6
           -5z^5+25z^4-4z^2-z+5.                         (1.4)

The factors outside `F` in (1.3) are excluded by the preceding denominator
and off-diagonal conditions. Exact polynomial gcds give

    gcd(F,F')=1,
    gcd(F,z(z-1)(1-z^12)(z^7-1))=1.                      (1.5)

Thus every one of the 18 distinct roots of `F` supplies a nonzero `u`
and five distinct choices of `T`, with `S=zT`. Conversely these are all
the off-diagonal pairs. There are exactly 90 ordered pairs.

### 1.2 Transversality and no triple image

On the localization just specified, `(T,S)` to `(u,z)` is an etale
coordinate change. The first equation solves `u` with nonzero derivative
`1-z^12`, and (1.3)--(1.5) make the second reduced. The two equations
`p(T)-p(S),q(T)-q(S)` consequently have nonzero Jacobian at every pair.
This Jacobian is the wedge of the two branch tangent vectors, up to
sign. Every pair is transverse.

The checker also verifies this directly: writing

    Q_1(v)=16v^3+(44/3)v^2+(4/3)v-4/81,

it substitutes (1.2) into

    (12u+7) Q_1(z^5u)-z^6(12z^5u+7) Q_1(u)

and checks that its numerator and denominator are both relatively prime
to `F`. This is the actual tangent wedge divided by the nonzero `T^6`.

To exclude three or more parameters over one image, compute

    R(u)=Res_z(F(z), u(1-z^12)-(z^7-1)).                 (1.6)

It has degree 18, content 135, and squarefree primitive part. Its leading
coefficient after removing the content is `1853020188851841` and its
constant coefficient is `12800000`. The complete polynomial and exact
squarefreeness computation are in the executable certificate.

Since `F` has 18 distinct roots and `1-z^12` is nonzero at each, (1.6)
is a nonzero scalar times the product of their 18 linear factors
`u-u(z)`. Squarefreeness says that all 18 values `u(z)` are different.
For a fixed nonzero first parameter `T`, therefore, there is exactly
one possible partner `S`. Three parameters over one image would give
two partners for that same `T`, which is impossible. The 90 ordered
pairs are the two orderings of 45 different image points. Together with
immersion, this proves that the entire affine curve has exactly 45
ordinary nodes and no other singularities.

## 2. The actual infinity resolution

Let `Cbar` be the projective closure in `P^2`. It has degree 16 and
normalization `P^1`, with its only infinity point `[0:1:0]`. In the chart
`(a,b)=(p/q,1/q)` there, set `v=1/T` and

    A(v)=1+(4/3)v^5+(2/9)v^10-(4/81)v^15,
    a=v^4(1+v^5)/A(v), b=v^16/A(v).                     (2.1)

The initial boundary is `b=0`. Resolve this literal branch and the full
infinity boundary together. In a chart with positive orders `(a,b)`,
if `ord(a)<=ord(b)` blow up by `(a,b/a)`, then subtract the constant
value of the second coordinate. The new exceptional component is
`a=0`; an old component of the second coordinate remains through the
curve exactly when the subtracted constant is zero. Use the symmetric
rule for `ord(b)<ord(a)`. These are actual rational chart maps, not a
degree passport.

The following table records the orders immediately before each blowup;
`a`, `b`, or `a,b` identifies the reduced boundary components through the
curve in that chart. The last row is the terminal chart, not a blowup.

| Step | Orders | Boundary through the branch | Blowup multiplicity |
|---|---|---|---|
| 0 | `(4,16)` | `b` | 4 |
| 1 | `(4,12)` | `a,b` | 4 |
| 2 | `(4,8)` | `a,b` | 4 |
| 3 | `(4,4)` | `a,b` | 4 |
| 4 | `(4,20)` | `a` | 4 |
| 5 | `(4,16)` | `a` | 4 |
| 6 | `(4,12)` | `a` | 4 |
| 7 | `(4,8)` | `a` | 4 |
| 8 | `(4,4)` | `a` | 4 |
| 9 | `(4,5)` | `a` | 4 |
| 10 | `(4,1)` | `a` | 1 |
| 11 | `(3,1)` | `a,b` | 1 |
| 12 | `(2,1)` | `a,b` | 1 |
| 13 | `(1,1)` | `a,b` | 1 |
| 14 | `(1,5)` | `a` | stop |

Every entry follows by division and cancellation of the rational
functions (2.1); the checker executes these chart maps exactly. In the
terminal chart the strict curve is smooth and transverse to its sole
boundary component at a smooth boundary point. The four final
multiplicity-one blowups are required and have not been omitted.

Let `Sbar` be the resulting smooth projective surface, `E` the full reduced
infinity boundary, and `Ctilde` the strict curve. No affine blowup was
performed, so the map is the identity on the entire original affine pair:

    Sbar\E = C^2,
    Sbar\(Ctilde union E) = C^2\C.                     (2.2)

The multiplicity list is ten fours followed by four ones. Consequently

    sum m_b=44, sum m_b^2=164,
    Ctilde^2=16^2-164=92,
    delta_infty=sum m_b(m_b-1)/2=60.                     (2.3)

The genus identity independently checks the finite census:
`(16-1)(16-2)/2-60=105-60=45`. It does not replace the no-triple and
transversality proof above.

## 3. Full complement and its based end inclusion

The imported premise is Nori, *Zariski's conjecture and related problems*,
Ann. Sci. ENS (4) 16 (1983), Proposition 3.27, printed page 331
([primary text](https://www.numdam.org/article/ASENS_1983_4_16_2_305_0.pdf)),
already registered as `NORI83-P327`. Its statement and proof on pages
330--331 were reread for this application. For a nodal curve `D` on a
smooth projective surface, transverse to a second curve `E`, the kernel
of the complement map to the complement of `E` is abelian when every
irreducible component satisfies `D_i^2>2*nodes(D_i)`.

All hypotheses are now supplied on one actual surface. The curve
`Ctilde` is irreducible and has the 45 affine nodes of Section 1; it is
smooth at infinity and meets `E` transversely by Section 2. Moreover

    Ctilde^2-2*nodes(Ctilde)=92-90=2>0.                 (3.1)

The base complement in (2.2) is simply connected. Thus Nori's kernel
is the whole group `G=pi_1(C^2\C)`, and `G` is abelian. Meridians of
the smooth locus normally generate `G`: a bounding disk in `C^2` can
be made transverse to the smooth part of the curve and disjoint from
its finitely many singular points. Irreducibility makes these meridians
conjugate. Hence `G` is cyclic. The reduced defining polynomial induces
a map to `C*` taking a positive meridian to winding number one, so

    G=Z, with positive generator m.                     (3.2)

Keep the end exterior `E(J)`, basepoint, and based presentation from the
frozen control. A sufficiently large representative of that same end
has the literal inclusion

    j:E(J) -> C^2\C.

All compactification changes occurred outside this open affine pair.
The map `j_*` is therefore unchanged; it sends its positive meridian
`m_1` to `m`. Since both abelianizations are `Z` with this generator,
the complete topology-to-presentation map is

    j_*(g)=m^(lk(g,J)) for every g in pi_1(E(J)).         (3.3)

Here linking is the usual homomorphism on the **same** based end group.
The relevant images in its frozen generators are

| Frozen generator or peripheral word | Image under `j_*` |
|---|---|
| `m_1=t` | `m` |
| `m_0=x y^(-1)` | `m^4` |
| `x` | `m^16` |
| `y` | `m^12` |
| `h_0=x^3=y^4` | `m^48` |
| `q_c` | `m^23` |
| `h=q_c^4` | `m^92` |
| `b=q_c t` | `m^24` |
| `ell_0,ell_1` | `1` |

These exponents follow from the actual cable maps: `m_0=4m_1` in
abelian homology, `h_0=12m_0+ell_0`, and `h=92m_1+ell_1`.
They are not assigned by changing the connectors. Equation (3.3)
implies the exact kernel relation (0.1).

## 4. Failure of the frozen action and reusable criterion

The reviewed action, with right-to-left composition, has

    rho(m_1)=(0 1),
    rho(m_0)=rho(x y^(-1))=(0 1 5 6 3).

Therefore

    rho(w)=rho(m_0) rho(m_1)^(-4)=(0 1 5 6 3)!=1.       (4.1)

If an action `rho_aff:G->S_9` restricted to the frozen end action, it
would send `j_*(w)=1` to (4.1), a contradiction. This proves failure of
factorization through the full complement, even before transitivity or
the retained/missing interpretation is imposed. There are consequently
no literal finite local branch orbits or source defect ledger belonging
to an extension of this action; assigning such records would create a
different object.

The reusable statement is the following application of Nori, not a new
version of his theorem. If an actual irreducible one-ended affine curve
has a smooth projective compactification where its strict transform is
nodal, meets the full infinity divisor transversely, and satisfies
`Ctilde^2>2*nodes(Ctilde)`, then an action on its based end group extends
to the affine complement **if and only if** it factors through linking
number. The forward direction is (3.2)--(3.3). Conversely any action of
`Z` gives an extension using (3.2).

This uses the actual finite singularities together with the actual infinity
resolution. End-cover data alone did not supply the nodal hypothesis.
For the present curve the needed margin is exactly two. Tangencies,
triple points, singular analytic branches, or an omitted terminal
boundary blowup cannot be substituted into this argument without a
new intersection calculation.

The reviewed nine-sheet end control remains valid as an end control;
its full-source extension is now excluded at author level. The first
gap for the factorization question is **none**, conditional only on the
quoted Nori theorem and the explicit calculations proved above. A
decomposition of (0.1) into a word-by-word product of individual finite
van Kampen relators is not produced or needed for the inclusion proof.
No general special-infinity coverage, Keller counterexample, new
coframe theorem, or unrestricted JC2 result is claimed.
