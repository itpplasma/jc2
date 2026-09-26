# The extra-root prime and the marked 54-sheet companion piece

23 September 2026. AUTHOR-PROOF for the scoped arithmetic below;
source-placement diagnosis, not a complete-cover counterexample.
Owner: astra_row8c_global_bridge. No authority files are changed.

The proposed exclusion is that the extra prime produced from a visible
GI1 face must attach to the selected companion piece of fibre degree
nine, while the prime has ramification index two. The reviewed
54-sheet control does not establish either premise. Its exact data
give the restrictions below, and leave the actual placement open.

## Carrier and the implication being tested

The intended carrier is one original polynomial Keller map
`F=(P,Q):A2->A2`, its finite normalization Y, and its complete marked
cover in the live row-8c `(N)/(1,9), j=2, mu>54` sector. On the SAME
source let

    t=xy, B=x^(m+1)y^m, E: B=c+ts, M: s=ell+tw.

The frozen author-level Theorem R in `../positive/proof.md` produces
a distinct actual missing prime Z_d above a distinct nonzero leading
root d. It gives `e_d>=2`; it does not give its target component,
residue degree, attaching cap, or depth in the covering decomposition.

The extra-root corollary applies only to a VISIBLE leading face:
`r=mD`, `ord_0(a)=D`, and fractional multiplicity at c. The repaired
GI1--GI7 face `m=2,r=6,a=B^6(B-1)^4` is not visible: its visible B
exponent would be 3, whereas `ord_0(a)=6`. It has only the one nonzero
root c=1. Nothing in this packet assigns it a second prime.

The exact proposed implication is

    same-source visible GI1 extra root d
      + actual row-8c complete cover with selected o=9 companion Qtilde
    ==> Z_d is one of Qtilde's inner missing caps.        (PLACE)

To obtain the proposed contradiction one would separately need

    Z_d is the ordinary first blowup at (t=0,B=d),
    maps nonconstantly to the affine target, and hence e_d=2.  (FIRST)

Both (PLACE) and (FIRST) remain unproved. A primitive root multiplicity
ratio of one does not assert the all-layer regularity in (FIRST).

## The reviewed cover used as the first hostile control

Retain the EXACT witness in
`../../row8c-two-level-transport-low/{proof.md,witness.json}` and its
fresh Luna review. Its selected connected P2 cable cover Qtilde has
54 sheets, fibre degree nine and inner menu

    R9, R9, M36.                                        (1)

Its three outer torus lattices, in the same target (x,y) marking, are

    Lambda_T = <(9,0),(3,1)>,
    Lambda_2 = <(18,0),(14,1)>,
    Lambda_3 = <(9,0),(1,3)>.

The target fibres are `h1=(3,2)` and `h2=(2,3)`.
The witness retains the V meridian, the corrected boundary-2 filling,
and the pinned `(23,15)` transport. In particular M36 is present and
is not replaced by M2 or by an anonymous extra component.

The control supplies a genuine finite cover of this one cable piece
and topological S3 completions. Its complementary P1/P2 covers are
explicitly **not constructed**. Their absence is the recorded scope
limit of the reviewed result, not evidence that they are empty.

## Exact cap and neighbour restrictions

For a missing cap in the literal residue-one `(2,3)` contract, the
reviewed relation is `m^4=h` on its e-cycle. Therefore its source fibre
degree is

    o=e/gcd(e,4).                                       (2)

If o=9, write g=gcd(e,4), with g in {1,2,4}. Equation (2) gives
`e=9g`, and all three values pass their gcd check. Thus every missing
cap on an o=9 piece has index in `{9,18,36}`. The actual witness (1)
chooses 36. Theorem R's output `e_d>=2` is compatible with this index.
Neither the lower bound nor the existence of a second prime excludes
the selected piece.

The orders of the transverse fibre h1 on the SAME outer lattices are

| outer torus | index of its lattice | order of h2 | order of h1 |
| --- | ---: | ---: | ---: |
| T | 9 | 9 | 3 |
| 2 | 18 | 9 | 18 |
| 3 | 27 | 9 | 27 |

For example, membership in `<(a,0),(b,c)>` is exactly
`c | v_y` and `a | v_x-b v_y/c`. Applying it to n h1 gives the
three orders 3,18,27. The independent witness oracle obtains the same
orders by following h1 cycles on the three marked sheet orbits.

In any complete cover extending this literal Q restriction, a connected
P1 piece immediately across these tori has respective fibre degree
3,18,27. Centrality of the fibre and transitivity on each connected
piece make the degree constant on that whole piece. In particular these
three degrees cannot be replaced by nine just because their pieces are
adjacent to Qtilde. The corresponding residue-one cap menus from (2)
are `{3,6,12}`, `{72}`, and `{27,54,108}`.

Consequently, **if** a distinct ordinary first-blowup prime of index
two is produced in a complete extension with the stated residue-one
two-cubic cap contract, it is attached neither to Qtilde nor to any
of those immediately adjacent P1 pieces. Its fibre degree would be
`2/gcd(2,4)=1`. It must occur on a deeper piece, at graph distance at
least two from Qtilde, inside an as-yet-unconstructed complementary
region. This is a conditional placement restriction; it does not
construct such a region or prove that it can be filled in the same S3.

The conclusion is restricted to the literal reviewed lattices above.
It does not classify other two-level patterns, all U0/Kc completions,
or all possible companion restrictions in the j=2 sector.

## The first-blowup premise needs all output layers

Write the exact source Laurent expansions

    P=sum_k t^k a_k(B),     Q=sum_l t^l b_l(B).

The first free blowup at d has chart `B=d+tz`. The reviewed multichart
criterion with pole budget zero states that P and Q are both regular
there if and only if

    ord_d(a_k)>=max(0,-k) for EVERY k,
    ord_d(b_l)>=max(0,-l) for EVERY l.                    (3)

If the leading P coefficient has `ord_d(a_-r)=r`, it contributes a
nonzero z^r term to the restriction. Lower t-layers can only contribute
smaller powers of z to that same coefficient, so (3) then makes the
restriction nonconstant. The first exceptional divisor has source
two-form order one; under full Keller its normal index is e=2.

Theorem R and GI1 do not prove (3). Theorem R uses a finite resolution
above the root and leaves the eventual affine dicritical unspecified.
The earlier frozen polynomial family in `../proof.md` is a countermodel
to deriving (3) from GI1/GI2 and marked E/M data alone, but it is not
Keller. It therefore does not refute a future full-J proof of (3).

Even if (3) is proved in an actual source, identifying the resulting
prime's cap with the selected Qtilde is an additional global step.
The common source point on D0 does not by itself identify a node of
the marked JSJ decomposition or either target nonproper component.

## Falsifier outcome and stopping point

The first falsifier was the reviewed Q54 control. It defeats the
numerical shortcut `additional prime with e>=2 => incompatible with
o=9`: M36 is an allowed existing cap. It does not refute the full
actual-source assertion (PLACE), because it carries no original
polynomial valuation Z_d and lacks its complementary finite covers.

For an e=2 prime, the same control yields an exact exclusion from the
selected piece and its immediate neighbours. It leaves a possible
location deeper in the missing complementary data; **possible here
means not ruled out by these restrictions**, not a realized cover.
Attaching an arbitrary M2 cap to the existing topological completion
would not supply the required covering map. No such synthetic source
is used.

There is therefore no full-source no-go or row-8c exclusion in this
packet. The next producer would have to prove (3) from the full Keller
identity and identify its prime in the actual complete cover, or give
a different index/placement theorem. Following the controller's
checkpoint, this branch stops here pending the positive theorem's
independent review. No broad complementary-cover search was started.

This is a surface-covering scope statement. It gives no dimension-free
inversion argument and has no JSJ analogue on the three-variable
control's source link S5.

## Evidence

`check.py` independently reads the frozen permutation witness, verifies
the marked cable relation and inner menu, and computes h1/h2 orders by
sheet orbits. A second exact calculation computes the same orders
directly from the integer lattice membership conditions. Cap menus are
derived from the three possible gcd values, without an index cutoff.
The provenance file pins both the reviewed Q inputs and the separate
author-level positive root theorem. No fresh independent mathematical
review is claimed.
