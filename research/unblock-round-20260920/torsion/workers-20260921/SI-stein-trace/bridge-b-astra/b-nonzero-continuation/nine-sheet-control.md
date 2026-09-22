# A nine-sheet end-cover control with transverse equality

22 September 2026. Astra author control. **AUTHOR-PROOF / exact finite-action
candidate; independent review required.** Initial source pin:
`f0379938587ead71088bbc026b334365e7dacc1c`.

This is a genuine covering action of one actual two-pair knot exterior,
with its full peripheral gluing and both marked fillings. It is stronger
than a compatible list of Seifert degrees. It is not a finite Keller
normalization or a counterexample to JC2.

The construction has

    target J=C_(4,23)(T(3,4)), c_inf=90, B=2,
    cover degree mu=9, one missing cycle e=2, seven retained sheets,
    K_cap=unknot, n=-3,
    n+e=-1=2 tau(K_cap)-1.                              (0.1)

Thus the actual end cover, signed cap peripheral lattice, source-sphere
filling, and transverse bound alone do not force a contradiction in the
all-nonzero-edge branch. The unproved source extension is stated exactly
in Section 7.

## 1. An actual polynomial target with this end

Consider the polynomial normalization

    p(t)=t^12+t^7,
    q(t)=t^16+(4/3)t^11+(2/9)t^6-(4/81)t.               (1.1)

Let `z=p^(1/12)=t+O(t^-4)` at infinity. The polynomial `q` is the
nonnegative-power part of `p^(4/3)`. The first two discarded terms give

    q=p^(4/3)-(5/243)t^-4+(8/729)t^-9+O(t^-14),
    t=z(1-(1/12)z^-5+O(z^-10)).

Consequently

    q=z^16-(5/243)z^-4+(1/243)z^-9+O(z^-14).             (1.2)

The first gcd is `gcd(12,16)=4`; the exponent `-4` does not lower it,
and `-9` lowers it to one. Thus there are exactly two pairs, with

    (m,r,s,beta)=(4,3,4,-9), a=ms(r-1)+beta=23.

Equivalently, on a sufficiently large `p` face the twelve Puiseux strands
have three leading clusters from exponents `(12,16)` and four strands
per cluster resolved by the `z^-9` term. Lower terms can be removed
within the separation radius of those actual clusters. The companion is
`T(3,4)` and the zero-framed cable winding is `(4,32-9)=(4,23)`, in the
same convention as the reviewed two-pair input. This uses the explicit
braid of (1.2), not just its puncture permutation.

There is also a short exact birationality certificate. With
`H(X,Y)=Y^3-X^4+(5/81)XY`, direct polynomial multiplication gives

    H(p,q)=(1/81)t^23+(58/2187)t^18+(86/6561)t^13
            -(28/19683)t^8-(64/531441)t^3.              (1.3)

The field degree `[C(t):C(p,q)]` divides the degree of every nonconstant
polynomial in `C[p,q]`, hence divides `12,16,23`; it is one. The polynomial
projection makes normalization finite. The target is therefore an actual
irreducible polynomial curve with this one-ended normalization.

For later scope comparison, all its finite analytic branches are smooth:

    p'=t^6(12t^5+7), q'(0)=-4/81,
    q' modulo (12t^5+7)=80/81.

Thus `gcd(p',q')=1`. No extension of the action below across its finite
image singularities is inferred from this target calculation.

## 2. Complete based peripheral presentations

Write `E_0=E(T(3,4))`. Use

    pi_1(E_0)=<x,y | x^3=y^4=h_0>,
    m_0=x y^-1, ell_0=h_0 m_0^-12.                     (2.1)

These are the positive meridian and preferred longitude: their
abelianizations are `1` and `0`, and the regular fibre is
`h_0=m_0^12 ell_0`.

The cable space has a central regular fibre `h`, and choose the outer
section `b=m_0^6 ell_0`. The determinant equation is
`4*6-23*1=1`. A presentation retaining both boundary inclusions is

    pi_1(C)=<q_c,t,h | [q_c,h]=[t,h]=1, q_c^4=h>,
    b=q_c t,
    outer: m_0=b^4 h^-1, ell_0=b^-23 h^6,
    inner: m_1=t, ell_1=h t^-92.                       (2.2)

Here `t` is the positive meridian of the cable. To derive the presentation,
start with the companion solid torus carrying fibre `23m_0+4ell_0` and
remove an ordinary fibre. Its base becomes an annulus with one cone of
order four. The outer section is `(6,1)` in `(m_0,ell_0)`, so the
exceptional meridian relation is `q_c^4=h`. Based arcs in the punctured
base can be chosen with `b=q_c t`. Solving the unimodular section/fibre
matrix gives the two outer formulas. The inner zero framing is
`h=m_1^92 ell_1`. In abelian homology these formulas give
`m_0=4m_1`, `ell_1=4ell_0`, with the signs of the reviewed cable convention.

The full target group is the amalgam of (2.1) and (2.2) along these literal
`(m_0,ell_0)` maps. No subsequent independent basing is made.

## 3. One explicit transitive nine-sheet action

Use the sheet set `Omega={0,...,8}` and compose permutations from right
to left. Define

    x=(0 1 2)(3 4 5)(6 7 8),
    y=(1 2 3 4)(5 6 7 8),
    h_0=1,
    sigma=m_0=x y^-1=(0 1 5 6 3),
    ell_0=sigma^-12.

The companion action is already transitive on all nine sheets. On the
cable side define

    h=1, t=(0 1), q_c=(1 3 6 5),
    b=q_c t=(0 3 6 5 1)=sigma^-1.                       (3.1)

Both group relations hold: `x^3=y^4=1`, `q_c^4=h=1`. Every boundary map
also agrees:

    b^4 h^-1=sigma,
    b^-23 h^6=sigma^23=sigma^-12,
    m_1=t, ell_1=t^-92=1.

Thus this is a homomorphism of the actual amalgam, not a collection of
independent component actions. Its connected covering exterior has one
inner peripheral orbit `{0,1}` and seven singleton peripheral orbits.
The first has normal index two and residue degree one; every other
normal index and residue degree is one. Filling the normal meridians
extends this exterior to an oriented degree-nine branched cover

    Z -> S3_target, branched over J,

with exactly that missing/retained marking.

The distinguished cable orbit is `O_*={0,1,3,5,6}`. Its three retained
inner sheets are `{3,5,6}`. The other cable components are the four
singletons `{2,4,7,8}`, each extending to the actual degree-one cover of
the companion solid torus. These are the four companion leaves. All
seven retained end tubes are restored by their normal meridians.

## 4. Every peripheral lattice and restored piece

On the distinguished outer edge, the companion action has
`m_0=sigma`, `ell_0=sigma^-12`. Its full lattice in `(m_0,ell_0)` is

    Lambda_0=<M=(5,0), U=(2,1)>, index five.

The primitive lifted companion and cable fibres are respectively

    H=(12,1)=2M+U,
    h_*=(23,4)=3M+4U.                                  (4.1)

Both map with fibre degree one. The four singleton outer edges have the
full lattice `Z^2`; their restored solid-torus meridians map to `m_0`.
The three singleton retained inner boundaries in `O_*`, and the other
four singleton inner boundaries, also have full lattices: their normal
meridians map to `m_1` and their chosen longitude lifts to `ell_1`.
The latter is a target-longitude lift, not an independently asserted
preferred source longitude.

For the companion cover, `x` has three cycles of length three, so it
has no lifted cone from order three. The two length-four cycles of `y`
give ordinary preimages; its fixed sheet gives one cone of order four.
There are five boundary components, with degrees `5,1,1,1,1`. The
orbifold Euler calculation is

    9(1/3+1/4-1)=-15/4
      =2-2g-5-(1-1/4), so g=0.

Restoring the four actual leaves gives `Q`, a Seifert solid torus with
one cone of order four. Transfer retains their contribution:

    9[H]=12[M].

Writing a primitive core class as `eta`, the Seifert homology gives
`H=4eta`, hence `M=3eta`, `U=-2eta`, and `h_*=eta`. Its primitive
meridian is therefore

    s_Q=2M+3U, pi_*(s_Q)=(16,3).                        (4.2)

The determinant on the source edge is
`det((2,3),(3,4))=-1`. Thus this actual solid torus is a regular filling
for the distinguished cable fibration.

For that cable cover, `q_c` has one four-cycle and one fixed sheet on
`O_*`, hence one lifted cone of order four. Its base has four inner
boundaries and one outer boundary. Again

    5(1/4-1)=-15/4=2-2g-5-(1-1/4), so g=0.

Restore its three retained inner tubes. Its base becomes an annulus
with one cone of order four. Restoring `Q` along its actual meridian
(4.2) is regular, so the remaining missing-boundary manifold `N` has
base disk with one cone of order four. In particular `N` is a solid torus.
This conclusion is constructed before assuming a source-sphere filling.

## 5. The marked cap and the source sphere

The missing torus has full target lattice generated by

    m_M=(2,0), lambda=(-90,-1) in (m_1,ell_1).            (5.1)

The index is two, and both curves are closed in the action. The first is
the positive normal meridian of the branched missing component. The
second is exactly the prescribed marked-cap image
`-ell_1-c_inf m_1`, with `c_inf=90`. Since `B=2,e=2`, the primitive
lifted cable fibre is

    h_*=m_M-lambda.                                     (5.2)

Transfer of `m_0=4m_1` through the distinguished cable cover, followed
by its three retained fillings, gives `M=4m_M`. After gluing the actual
`Q`, Section 4 gives `M=3h_*`. Thus in the solid torus `N`,

    4m_M=3h_*=3(m_M-lambda),
    m_M=-3lambda, h_*=-4lambda.                         (5.3)

A primitive regular fibre of this one-cone solid torus has homology
multiplicity four. Therefore `lambda` is a primitive generator of
`H_1(N;Z)`. Filling by this literal slope gives `N(lambda)=S3`, and the
cap core is the unknot. The preferred longitude in the resulting source
sphere is

    ell_K=m_M+3lambda,
    m_M=ell_K-3lambda, n=-3.                            (5.4)

This longitude is primitive since `(m_M,lambda)` is a lattice basis.
The signs also match the positive source convention: their target
images are

    pi_*(lambda)=(-90,-1), pi_*(ell_K)=(-268,-3),
    det(pi_*(lambda),pi_*(ell_K))=2>0.

Orienting the cap knot by this preferred longitude makes `lambda` its
positive meridian in the inherited oriented sphere. The outgoing
branched-cover manifold is therefore the literal surgery
`Z=S3_(-3)(unknot)`. The corresponding smooth two-handle trace exists
with exactly that framing; no inference of a four-dimensional trace
from an unmarked outgoing three-manifold is being used.

Every restored retained core is still marked by its original sheet.
Drilling those seven cores returns the same nine-sheet cover of `E(J)`.
In particular their actual total linking with `K_cap` is

    sum_i lk(K_cap,R_i)=90*(-3)+2=-268.

This number follows from the map of the preferred longitude in (5.4),
or the reviewed link-complement equation. It was not an independently
assigned linking budget.

## 6. Nonzero edge and transverse equality

The sole companion has

    (D,delta,nu)=(9,5,1), Delta=25,
    X=4*3*4*5-25*9=15 !=0,
    S_edge=D delta/X=3.

The reviewed general formula independently checks the marked framing:

    n=e S_edge/(B S_edge-me)=6/(6-8)=-3.

The unknot has `tau=0`, and the usual one-strand transverse unknot has
self-linking `-1`. Hence

    n+e=-1=sl(beta_M)=2 tau(K_cap)-1.

Even the local chart arithmetic can have these values: the normal-disk
Laurent chart `x=t, y=-t^-2+c t^-3` has one strand, writhe zero,
`q=1,e=2`, and the parallel framing is `-3`. This is a local source-chart
check, not a constructed global finite map. The end obstruction cannot
discard this action merely because an independently chosen framing or
linking assignment would have violated its bound.

## 7. Exact falsified implication and missing source extension

The control falsifies the assertion that the following data alone force
a strict violation of the transverse bound:

* an actual positive two-pair end of a finite birational polynomial curve;
* one transitive action of its entire knot group, with one index-two
  residue-one missing peripheral orbit and all remaining sheets retained;
* the prescribed signed cap lattice, all companion edge maps and retained
  fillings, an actual source-sphere cap filling, and its marked knot and
  integer framing.

All these data are realized together above. They do not include a map
of the full finite target-curve complement into this action, a complete
finite normalization containing the original polynomial plane, the
finite-branch source Euler/defect records, or a globally regular Keller
coframe. None of those is supplied by this control. In particular the
polynomial target has intrinsic excess zero; it is not asserted to be
an unexcluded complete nonproper divisor of a Keller map.

Accordingly this is an **actual end-action control**, not an actual
Keller-source control. It does not refute a theorem that uses the full
literal Keller-source hypothesis. Its conclusion is that an argument
using only the complete end/action/cap package needs an additional
original-source implication. A concrete next task is to test whether
this same labelled end action extends across the finite singularities
and satisfies their reviewed source identities. A failure there would
identify the missing global relation rather than a missing cabling
calculation.

`check_nine_sheet.py` verifies the group and every boundary permutation,
the complete lattices, the exact polynomial certificate, the two base
Euler calculations, and the integral framing system. Mutated gluing,
cap, and retained-sheet controls are rejected. These exact finite
checks support the construction; the Seifert-to-filling statements and
its actual-source applicability boundary still require independent
mathematical reconstruction. No independent review, full repository
gate, Lean run, or JC2 conclusion is claimed.
