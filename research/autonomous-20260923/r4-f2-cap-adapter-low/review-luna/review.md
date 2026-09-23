# Independent Luna audit: R4 higher-residue smooth-prime cap adapter

23 September 2026. Fresh independent audit of the frozen Astra Low packet.

## Freeze and verdict

**VERDICT: PASS WITH SCOPE. FIRST BAD BRIDGE: none in the stated peripheral-cap adapter.**

The reviewed input is the exact packet over base
`c575a723da6686c02a6961dcc6f6066e5fdde9e0`. The candidate patch SHA-256 is
`aa5be1add4f507636ae83517bcaac01ef3933f2dc00adfd02a8e55f7f7ceec37`; its
`proof.md` SHA-256 is
`f6b3c59b29d34bd32b07d96acf16863a7c6b57cf1c2d8b8d698fd064dbf63c6f`.
The recorded dependency hashes in `freeze.json` were rechecked and all match.
The checkout is at that base, six commits behind `origin/main`; I used the
frozen local source and did not sync or edit authoritative files.

The pass covers the following actual-source implication. Let
`X=A^2` be the original Keller source, `Y` its full finite normalizer over the
target, and `M` an actual missing prime with `M ~= A^1`, normal index `e`,
global residue degree `f`, and smoothness along all of `M`. For its individual
target end with normalization degrees `0 <= n1 < n2`, the compactified selected
source torus and its disk-cap meridian satisfy

    pi_*(m_M) = e m,
    pi_*(lambda) = -f ell - ( f(c-1) + 1 ) m,
    c = w_Q - n2 + 1.

The image lattice has index `ef`. For an adjacent primitive target fibre
`h=t m+ell`, with `B=t-c`, the primitive positive lift is

    h_* = (fB+f-1)/g m_M - e/g lambda,
    g = gcd(e,fB+f-1),    fibre degree = ef/g.

For R4's selected `e=3,f=2` component this is exactly (3) of the author
packet. This is a necessary peripheral map and an actual-source cap
identification, not an exclusion or a one-prime trace.

## Actual-plane hypotheses and the finite-contact issue

The source scope is supplied by the reviewed actual Keller-source interface
C/201--202 and the reviewed C/126 branch-separation theorem. C/201--202 gives
the original open immersion `X -> Y`, no isolated omitted points, and the
full reduced SNC boundary of the same source plane with plumbing boundary
`S^3`. The source theorem C3, with its reviewed ADM/BGV local contract,
applies to the actual global residue polynomial of an index-three missing
component: its degree is `1` or `2`, and when it is `2` the selected component
is smooth along all of itself. Thus the adapter's `M ~= A^1`, `e=3,f=2`, and
smooth-selected-prime inputs are actual-source inputs, not a local cusp model
promoted to a global map.

The proof's sentence that `Mbar` meets no other finite boundary component
cannot be justified by smoothness alone. The missing step is, however,
explicitly supplied by C/126 §2 and its scoped Luna review: under the full
SNC source boundary and `H_1=0` (here the stronger actual `S^3` boundary), the
dual graph is a rational tree; the pullback of target infinity has connected
support; every missing prime attaches to that connected infinity subtree;
and two missing branches meeting over a finite point would create a second
path in the tree. Therefore **distinct missing primes are disjoint at finite
points**. Smoothness of the selected `M` separately ensures that no
resolution exceptional curve lies over a singular point on `M`. Singular
other primes and their exceptional curves stay in the full boundary away
from the selected finite disk. The cap argument retains those pieces.

This dependency should be cited at the finite-separation sentence: the
mathematical assertion is valid at the frozen scope, while smoothness by
itself would not imply it. No contact term from another missing prime enters
the selected adjunction pairing, and no other boundary piece is removed
when the selected cap is inserted.

## Corner, adjunction, and the correction term

By C/126, `Mbar` is a one-ended `P^1` and attaches to the connected infinity
support once. Since its map to the target normalization is a degree-`f`
polynomial, it is totally ramified at that end. After an analytic coordinate
choice along `Mbar`, `u=v^f`. The target tube coordinates are actual
coordinates near the selected end, so the target `Q` pulls back as
`v^(-f n2)` along `Mbar`; taking a root of the unit in a corner chart makes
it so throughout that chart while preserving `Mbar`. The smoothness of `Y`
along `M` and Keller etaleness on `X` leave only the `M` ramification factor
at this corner. Integrating its normal derivative and absorbing a holomorphic
unit into the normal coordinate gives

    Q = v^(-f n2),
    P = v^(-f n1) ( A0(v^f) + v^k w^e ),
    A = k - f(n1+n2) - 1,
    div(dP wedge dQ) = A B_infinity + (e-1) Mbar
        locally at the corner.

Writing `Mbar^2=-b`, curve adjunction gives

    A - (e-1)b = K_V.Mbar = -2 - Mbar^2 = b-2,
    A=eb-2,
    k=eb+f(n1+n2)-1.

In particular the correction contains `f(n1+n2)`, but adjunction contributes
`-2` once, since the compactified selected component is one `P^1`. It would
be incorrect to multiply the entire residue-one formula by `f`.

## Signed peripheral map and primitive lift

On the selected torus, the positive normal meridian is `h0`, and the disk-cap
meridian is `lambda=d0-b h0`, where `d0` is the positive `v`-circle. From
`u=v^f` and `eta=v^k w^e`,

    pi_*(h0)=e m,
    pi_*(d0)=-f h_eta+k m.

The sign is fixed because a positive source `v` turn gives a positive `u`
turn, whereas `h_eta` was defined as a negative fixed-`eta` `u` turn. The
reviewed Bridge B linking computation applies to this actual target tube:
the diagonal parallel contributes `n1`, and the off-diagonal differences
contribute the braid exponent sum `w_Q`. Hence

    h_eta = ell + (w_Q+n1)m.

Using the adjunction value of `k` gives

    pi_*(lambda)
      = -f ell + [ f(n1+n2)-1-f(w_Q+n1) ]m
      = -f ell - [ f(c-1)+1 ]m.

The coefficient `+1` in the bracket is the surviving adjunction correction.
For the lift, a class `a m_M+b lambda` mapping to `d(t m+ell)` must have
`d=fq`, `b=-q`, and `e a=q(fB+f-1)`. Its primitive positive solution has
`q=e/g`; the two resulting coefficients are coprime. This also covers the
zero numerator case (`g=e`, `h_*=-lambda`, degree `f`). No monodromy premise
is needed for this lattice calculation.

The actual cap is a disk in `Mbar` after deleting its sole infinity disk.
The collar is taken in the full compactification and fixes the selected
corner; all other infinity and finite exceptional boundary pieces are
retained. The disk bundle of this disk has the displayed attaching torus
and slope. Filling all pieces recovers the full source boundary `S^3` by
C/201--202, rather than a manifold selected from an abstract determinant.
The same argument remains valid with arbitrary singularities on other
missing primes because those loci are in the retained compact interior or
other boundary components, disjoint from the selected corner and disk.

## Controls and finite check

At `f=1`, the map becomes `pi_*(lambda)=-ell-cm`; the lift becomes
`(B/g)m_M-(e/g)lambda` with degree `e/g`, agreeing with the independently
reviewed residue-one Bridge B formula.

For the degree-12 finite-map control, `e=3`, `f=2`, `(n1,n2)=(3,5)`,
`w_Q=12`, hence `c=8`, `B=7`, and `fB+f-1=15`. Thus `g=3`,
`pi_*(lambda)=-2ell-15m`, `h_*=5m_M-lambda`, and the fibre degree is `2`.
The control has nonconstant Jacobian, and its etale complement and boundary
are not the original Keller plane's `A^2` and `S^3`; it demonstrates that the
peripheral identity by itself does not exclude `f=2`.

I ran the frozen exact checker. It reports the exact Jacobian/control
identities, `16,758` bounded lattice rows, and rejection of a changed `f=2`
correction. This is a finite arithmetic regression only; it does not certify
the universal corner argument, link computation, or cap topology.

## Scope limit

No full covering-piece gluing, central fibre on the full target complement,
simultaneous filling obstruction, or contradiction for the actual Keller
source follows. In particular, R4's `f=2` cell remains open. The degree-12
control shows why that downstream bridge must use the retained original
`S^3` source boundary.
