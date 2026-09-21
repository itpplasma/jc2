# Independent audit: actual E6 quartic marked geometry (v2)

21 September 2026. Scratch review only; no repository or Git state changed.

## Verdict and frozen scope

**VERDICT: REPAIR.** The polynomial and real-ribbon geometry check out in
scope, but the first load-bearing based-label bridge is asserted rather than
constructed. The free-word certificate assumes precisely that bridge.

Frozen candidate:

    /home/ert/proj/jc2-scratch.WuqWEE/astra-e6-quartic-marked-producer.md
    SHA-256 f55c4a0d946444db1c2e549d233309a8e70bdfdbd835c79d47de1ca54f306306

Frozen algebra certificate:

    /home/ert/proj/jc2-scratch.WuqWEE/astra-e6-marking-certificate.py
    SHA-256 8031aca1c3b905f4618ec100f6d52baa74910e20aab01b916c4b864d3d391b86

I audited the real four-hole double, actual minimum/saddle arcs, positive
node convention, common-face tails, and the ribbon-word interface. I did not
re-review the abstract triangular support theorem or C31/C126 composition.

## First unsupported bridge: common based meridians

The candidate's corrected section is valid:

    v(tau)=sqrt(3(-R-3/2)+sqrt(tau-G(-R-3))).

In the local node chart `uv=epsilon`, the displayed calculation correctly
gives, for a chosen positive `u`-circle,

    q=m_u m_v^{-1},       m_v=q^{-1}m_u.                 (1)

But (1) does not identify `m_u` with the *same* based element `s` for all
three nodes on `D_-`, or with the same `t` for all three nodes on `D_+`.
The sentence that the complementary trivialization makes `m_u` “the SAME
stable letter” is the first unsupported bridge. A meridian at a different
branch, based by an unrecorded whisker, is generally only `g s g^{-1}`.
Irreducibility gives conjugacy, not equality. The common face and the free
word script do not by themselves specify the required paths in the smooth
divisor/tubular boundary. This matters because (5.1), and hence the support
consumer, requires three literal pairs with one common `s` and three with one
common `t`.

## Exact based-path repair

For each sign `i`, take a small disk around the critical value and disjoint
Milnor collars around its three nodes. After deleting the collars and the
infinity section, the proper family over the disk is a smooth bundle. Choose
the path from the base value to this disk, and in one reference fibre choose
arcs from the section point to the selected branch side of each collar. The
arcs must be the midpoint tails used in the ribbon marking; the common
annular face supplies them simultaneously without crossings.

Now transport the positive normal meridian from the section point along each
arc through the smooth total-space bundle (equivalently, along a chosen path
in the connected smooth locus of the irreducible exceptional divisor and its
tubular boundary). The meridian circles form an annulus over the path, so
with these *defined* whiskers the based element at every selected first
branch is literally the same `s` (or `t`), not a conjugate. In each collar,
choose `u=0` to be that first branch and orient `q` with the left-tail rule;
(1) then supplies the second positive meridian as `q^-1s` (or `q^-1t`).
This is the missing geometric lemma. It must be stated as part of the
producer, or the word table must be recomputed for whatever conjugating
whiskers are actually chosen.

## Geometry independently checked

The critical equations

    K_x=3x^2-9/4-6v^2,
    K_v=4v(v^2-3(x-3/2))

give exactly the six listed critical points and values `-c,+c`. At nonzero
`v`, `K_vv=8v^2` and the Hessian Schur complement is `6(x-3)`, yielding the
three minima at `-c` and three saddles at `+c`; the diagonal `v=0` Hessians
have the corresponding nonzero signs.

The homogenized quartic has only `[1:0:0]` at infinity and `F_Z=1` there.
Generic fibres are irreducible by Bezout and this smooth one-branch point;
each exceptional fibre has three ordinary nodes, is irreducible, and has
genus-zero normalization with one affine puncture. The proper family with
the infinity section therefore supports the claimed finite-value bundle
after Milnor collars are removed.

At value zero, the equation

    v^2=3(x-3/2) +/- sqrt(-G(x-3))

has one unbounded real component over `x<=-3/2` and three compact ovals:
central over `[0,3/2]`, upper/lower over `[3,9/2]`. The three minima
transport to exactly the compact ovals. The compact real fibre has four fixed
circles, and its quotient is the orientable four-holed sphere. The three
saddle thimbles are actual arcs joining outer-to-central,
central-to-upper, and central-to-lower. Separating the two coincident
central endpoints by a small boundary isotopy gives a disjoint Y-tree.
Doubling yields the claimed five-intersection graph and no extra crossings.

The stated intersection matrix has determinant one. The six curves thus
span genus three; their regular neighbourhood has Euler characteristic `-5`,
genus three, and one boundary, leaving an annulus in the genus-three
one-boundary affine fibre. This supplies a genuine common face for the tails,
provided the based-path repair above is made.

## Positive signs and ribbon words

With the complex orientation `uv=epsilon`, a positive loop in `epsilon`
gives the positive Picard--Lefschetz twist. Under the packet's traversal
convention, conjugation by the lifted base loop is inverse transport, so a
positive crossing inserts the inverse vanishing curve. The local equation
(1) fixes the branch order; reversing a core orientation exchanges the two
branches, and the left-tail choice fixes the selected order. These signs are
consistent with the listed raw insertion rules once the literal whiskers
are supplied.

The frozen Python certificate runs with exit 0 and checks mutual basis
inverses, inverse automorphisms, six raw insertion words, leaf identities,
boundary preservation, and deliberate algebraic controls. It certifies
free-group algebra only: it does not prove the real arcs, node collars,
positive local transport, or equality of the six first meridians.

## Conditional suffix and reopening

After the explicit tubular based-path construction, the six pairs in (5.1)
and the table (4.2) are an actual producer interface. The subsequent
original-source Euler contradiction remains conditional on the separately
reviewed C31/C126 hypotheses; it is not promoted here.

Reopen if the producer cannot align the midpoint ribbon tails with the
tubular whiskers, if the two central saddle endpoints cannot be separated
through an actual vanishing-cycle isotopy, or if a consumer permits only
independent conjugates rather than common `s`/`t` labels.
