# The finite critical-point correction does not bound the marked defect

2026-10-05. Author proof; independent audit is recorded separately.
Read base: `e67aeef48bde8d3c359a44572355a68515beaf49`.
JC2 and the original Keller upper bound remain OPEN. This packet changes no
theorem status, shared queue, or strategy.

## 1. The proposed implication and its exact scope

For a complete reduced centred cusp pullback
`T=(Q-b)^r-beta^r*(P-a)^s`, let `d=deg T`. Retain ALL source-boundary branches
`B_fin` with finite nonzero target cusp parameter. Let `ell_p` be the
infinity-line order and `c_p` the TOTAL plane conductor, including every
local self- and cross-factor contact. Write

    D_fin=sum_B_fin ((d-3)*ell_p-c_p).

Let `M_off` be the length of the entire finite critical scheme of T outside
`T=0`, equivalently the length of `S/((T_x,T_y):T^infinity)` when it is finite.
The attempted polynomial-source producer was

    D_fin <= (s-2)*(mu-1)+M_off.                         (B)

The proposed hypotheses were a whole polynomial plane, literal RNS support,
its actual smooth finite normalization, one complete retained-etale centre,
and complete clean cusp geometry. The constant-Jacobian hypothesis was to
enter the consumer by making `M_off=0` and `D_fin=R_fin`.

That conditional consumer is valid. The affine critical-scheme identity
`(T_x,T_y)=((P-a)^(s-1),(Q-b)^(r-1))` for a Keller pair was already banked in
`research/jobs/B0/sol-global-critical-20261002/sol-20261002-critical-scheme.md`.
It is not new input by itself; the new attempted arrow is the quantitative (B).

Nearest failures: the preceding marked-conductor packet refutes the bound
without the `M_off` correction; the earlier critical-family packet obtains
cover monodromy but no new infinity allocation. A first cheap screen finds
extra critical points on the preceding control's nonzero fibres, rather than
a falsifier of (B). The single construction below then refutes (B). It satisfies neither the
Keller premise nor a minimum-source premise. It does not refute the original
Keller bound.

## 2. One whole polynomial source and its full normalization

In the unchanged `S=C[x,y]`, set

    f(y)=y^3-1,       U=x+f(y)*x^7,
    P=U^2,           Q=U^3+y.                          (1)

Their literal RNS rectangles have corners `(14,6)` and `(21,9)`, both with
coefficient one: `r=2`, `s=3`, `u=7`, `v=3`, and `beta=1`. There is no
degree cutoff or claim of minimality.

First use the intermediate target `R0=C[y,U]`. In
`P1_[xi:upsilon] times Spec(R0)`, take the closed surface

    f(y)*xi^7+xi*upsilon^6-U*upsilon^7=0.              (2)

The chart `upsilon=1` is exactly the whole original plane, with `xi=x`
and U as in (1). The other chart has `u=upsilon/xi=1/x` and equation

    f(y)=U*u^7-u^6.                                   (3)

These TWO charts cover the entire surface. At `u!=0`, differentiation in U
makes the second chart smooth. At `u=0`, its three roots `y=zeta`,
`zeta^3=1`, have `f'(zeta)!=0`; this chart is smooth there too.
The entire complement of the original plane is the disjoint union

    M_zeta={u=0,y=zeta},       each M_zeta ~= A1_U.     (4)

Projection of (2) to Spec(R0) is projective and has finite fibres: its
homogeneous degree-seven equation is never identically zero, since the
coefficient of `xi*upsilon^6` is one. It is finite by
[Stacks, Lemma 37.44.1](https://stacks.math.columbia.edu/tag/02LS).
This is the exact adapter to that lemma, not an assumption of properness
of the original plane map. The surface is integral and smooth, with fraction
field `C(x,y)`. Hence its affine ring N is the FULL integral closure of R0
in that field. An element integral over R0 is integral over N, and normality
then puts it in N.

The equation `f(y)*x^7+x-U=0` is primitive and linear in U over C(y), so
Gauss's lemma proves irreducibility and field degree seven. The finite ring
is free of rank seven: the exact hypersurface sequence on P1 has
`H^0(O)=R0`, `H^1(O)=0`, and `H^1(O(-7))=R0^6`, giving a split exact
sequence `0 -> R0 -> N -> R0^6 -> 0`. The latter cohomology can be read
directly from the six negative-power Cech classes on the two P1 charts.

The target change `(U,y)->(U^2,U^3+y)` is finite free of rank two:
`U^2=P`, `y=Q-U^3`. Thus the SAME N is the full smooth finite normalization
over `R=C[P,Q]`, free of rank fourteen, and

    mu=[C(x,y):C(P,Q)]=14.                            (5)

The original map is quasi-finite as the restriction of this finite map to
its actual plane open. Original source units are exactly C*.

## 3. The fixed centre and every missing cusp branch

Fix `(a,b)=(1,3)` and `T=(Q-3)^2-(P-1)^3`. Its centre preimages have
`(U,y)=(1,2),(-1,4)`. Here `f(2)=7`, `f(4)=63`. The equations
`x+f(y)*x^7=U` each have seven distinct nonzero roots. A repeated root
would require `x=7U/6` and `f(y)=-6^6/(7^7*U^6)`, which these values exclude.
None lies on a missing component or the target-change fold. Thus the
centre has all fourteen source points, all etale.

On M_zeta the missing image is `(P,Q)=(U^2,U^3+zeta)`. Its full cusp
intersection is

    h_zeta(U)=3U^4+2(zeta-3)U^3-3U^2+(zeta-3)^2+1.

Its resultant with its U derivative is
`-1296*(zeta-4)^3*(zeta-2)^3*(zeta^2-6zeta+10)`, nonzero for `zeta^3=1`.
Exact resultants also exclude U=0, U^2=1 and U^3+zeta=3. Thus each M_zeta
has FOUR simple contacts, all with finite nonzero parameter
`z=(U^3+zeta-3)/(U^2-1)`.

Since (4) is the entire finite-normalizer complement, these TWELVE points
exhaust B_fin. A place with finite target values extends to N: its monic
integral equations force nonnegative valuations. A missing such place
therefore lands on one of (4). Simple h_zeta makes the pulled-back curve
smooth in the normalizer at every mark, so no extra curve place is hidden.

The full target branch support consists of P=0, the three missing cusps,
and the image of the retained curve `C={1+7x^6 f(y)=0}`. The exact checks
exclude T=0 at their cusps and pairwise intersections, and at self-crossings
of the retained image. Section 5 verifies transversality on C. No singular
boundary point or critical-curve contact is silently selected away.

## 4. Total plane conductors and an independent residue calculation

Expansion gives

    T=3U^4+2U^3(y-3)+(y-3)^2-3U^2+1,
    d=40.                                             (6)

The unique top term is `3x^28*y^12`. At `[1:0:0]`, use original projective
coordinates `u=1/x`, `V=y/x`. At a mark `(zeta,U_i)`, (3) and the simple
cusp intersection give

    y=zeta-u^6/f'(zeta)+U_i*u^7/f'(zeta)+O(u^12),
    V=zeta*u-u^7/f'(zeta)+U_i*u^8/f'(zeta)+O(u^13).

Every branch is smooth with ell=1. Branches in the SAME group M_zeta have
pairwise contact eight. Branches from DIFFERENT groups have contact one.
The homogeneous local equation at u=0 is `3V^12`; hence these twelve
graphs exhaust all branches at this source point. There are no additional
contacts there from another global factor.

For smooth branches the conductor on one branch is the sum of its contacts
with all other branches. Thus EACH total conductor is

    c_p=3*8+8*1=32,
    sum c_p=384,       sum ell_p=12,
    D_fin=12*(40-3-32)=60.                            (7)

This includes cross-component and cross-factor contacts, independent of
global factorization of T.

Differentiating (3) on the second chart gives

    dx wedge dy = -u^5/f'(y) * du wedge dU.

On each marked curve branch, T_U=h'_zeta(U_i)!=0. The affine residue
`dx/T_y` therefore has order five, independently confirming (7).
Its order is `(d-3)*ell_p-c_p`, not a selected intrinsic conductor.

The original source Jacobian is

    J(P,Q)=2U*(1+7x^6 f(y)),
    J on the second chart = 2U*(7Uu-6).               (8)

It is NONCONSTANT on the original plane, but has order ZERO at every mark.
The normal missing index is six, since `y-zeta` has order six and the
finite target change is etale there. Thus actual `R_fin=12*(6-1)=60` too.
Unlike the preceding control, this example needs no marked Jacobian-pole
correction. It still has retained source ramification.

## 5. The COMPLETE finite critical scheme outside T=0

Equation (8) locates all possible extra critical points. Off its zero set,
the chain rule makes every critical point of T a preimage of (1,3), where
it is one of the fourteen ordinary cusps on T=0. The two retained critical
divisors are U=0 and C. They are disjoint: on C, `U=6x/7!=0`.

On U=0, the old map `(x,y)->(U,y)` is etale, including x=0. The critical
condition is precisely y=3. There are seven points, from
`x*(1+26x^6)=0`. The quadratic terms of T at `(U,y)=(0,3)` are
`(y-3)^2-3U^2`. Thus these are seven nondegenerate critical points, EACH
of Milnor multiplicity one, and EACH has T=1.

On C put `q=6/7`, and retain the exact restriction

    phi(x,y)=3q^4*x^4+2q^3*x^3(y-3)+(y-3)^2-3q^2*x^2+1,
    G=6 f(y)*phi_y-x f'(y)*phi_x.                      (9)

Here x and f(y) are units, `C_x=-6/x`, and y is a local coordinate.
Differentiating C shows that its critical condition is exactly G=0.
The resultant `Res_x(C,G)` has degree 36 in y, is squarefree, and is
coprime to f. Its leading coefficients cause no excluded finite roots.
An independent exact Groebner computation has leading monomials `x,y^36`,
so `dim_C C[x,y]/(C,G)=36`. Moreover

    (C,G,phi)=(1),
    (C,G,det d(C,G)/d(x,y))=(1).                       (10)

These certificates put ALL thirty-six points off T=0 and make every
tangent critical point simple. At each, `T_U!=0`: otherwise the old-target
gradient of T would vanish, requiring a centre point or U=0, both excluded
on C. Since `U_xx=-6/x!=0` on C, the old map is an ordinary fold there.
The nonzero normal quadratic term and simple tangent critical point make
each source critical point nondegenerate, of Milnor multiplicity one.

There is a separate count not using elimination. Complete the curve
`x^6*(y^3-1)=-1/7`. It has three punctures over the roots of f, with
`ord(x)=-1`, `ord(y-zeta)=6`, and three over y=infinity, with
`ord(x)=1`, `ord(y)=-2`. There are no other punctures. Phi has pole order
four at EACH of these six points. The orders of dy are respectively five
and minus three, while dphi has order minus five in both cases. Hence
`dphi/dy` has pole orders ten at the first three and two at the last three.
On the affine curve dy never vanishes and phi is regular. The principal
divisor therefore has exactly `3*10+3*2=36` finite zeros, with multiplicity.
This independently verifies the entire critical-curve count in (9)--(10).

No other finite critical point can remain: off (8) only the centre occurs;
on U=0 all seven were counted; on C (9) counts the entire scheme. Thus

    M_off=7+36=43.                                    (11)

All affine singularities of the zero fibre are the fourteen inherited
ordinary cusps, so T is reduced. The complete finite critical length is
`14*2+43=71`; points on other fibres were included rather than estimated
from the singularities of T=0 alone.

## 6. The exact failure and the surviving Keller question

Equations (5), (7), and (11) give

    D_fin=60 > (3-2)*(14-1)+43=56.                    (12)

Thus (B), with coefficient ONE on the complete M_off term, is REFUTED by
one actual polynomial RNS map with a smooth finite free normalization and
one clean fixed centre. Neither missing branches nor extra finite critical
points were omitted. The marked Jacobian orders are all zero.

The original Keller inequality remains UNSUPPORTED, not refuted. Our source
Jacobian has the two retained zero divisors in (8); it is not a Keller map.
For an actual Keller source, M_off=0, and (B), IF proved at that restricted
scope, would still contradict the reviewed missing-ramification lower bound.
The affine critical identity alone supplies no such upper estimate.

The complete projective polar count may contain contributions at infinity
that the finite M_off count does not dominate. This packet disproves the
proposed domination; it does not assert a new formula for those corrections.
Reopening requires an independently derived inequality accounting for them,
or a genuinely additional use of the full constant-Jacobian source premise.
No automatic larger coefficient, case census, or successor route is launched.

The exact verifier uses rational arithmetic, a resultant and a quotient-length
oracle, direct branch contacts and residue orders, an actual automorphism,
and an invalid-centre control. `freeze.json` pins the candidate and nearest
sources. The independent review has its own scoped verdict; no theorem is
accepted by a completed computation, review, or commit.
