# Equivariant retained sets for the canonical quartic

21 September 2026. Bounded source-label derivation at `jc2@51f49ac4`, using
C/21, C/30 and C/31. **Conditional source composition.** C/59 independently
requires the cusp compatibility premise stated below; its actual geometric
verification remains pending.

## Theorem

Let `rho:B4->Sym(Omega)` be the monodromy of an actual canonical-quartic
source candidate in the C/21 root marking, with standard meridians `a,b,c`.
Let

    R_a=R subset Fix(a)

be the retained sheet set over the chosen smooth normal basepoint. Assume
the C/21 peripheral calculation

    Gamma=<a,c,ba^2b>=C_B4(a).                             (1)

Then there is a well-defined `B4`-equivariant family `R_s` indexed by all
conjugate meridians `s`, satisfying

    R_s subset Fix(rho(s)),       |R_s|=d:=|R|.            (2)

For the three standard meridians put

    R_a=R_1,       R_b=R_2,       R_c=R_3.

Assume also that the C/30 common-frame paths transport the unique analytic
cusp branch consistently: for each cusp pair `(s,t)`, its C/31 branch set
`S_q` satisfies, with `L_q=Fix(rho(<s,t>))`,

    L_q intersect S_q = L_q intersect R_s
                     = L_q intersect R_t.                 (C)

This is a geometric compatibility premise, not a consequence merely of
`R_s subset Fix(s)`. It says that two slice meridians test the same analytic
branch on sheets fixed by the whole local group. Under this premise the
actual C/30/C31 local retained counts are

    n_- = |R_a intersect R_b|,
    n_+ = |R_b intersect R_c|,
    n_0 = |R_a intersect R_c|.                             (3)

If the action is transitive of degree `mu>1`, then

    R_a intersect R_b intersect R_c=empty,                (4)

and the exact quartic source Euler equation becomes

    1 = |Omega \ (R_a union R_b union R_c)|.              (5)

Consequently

    |Omega \ (Fix(a) union Fix(b) union Fix(c))| <= 1.    (6)

Thus the “at most one sheet moved by all three ordinary meridians” condition
holds without full retention. Equality in (6) is not asserted: the unique
sheet outside the retained union may still be a missing fixed sheet of one
of the meridians.

## 1. Algebraic construction and independence

For a conjugate meridian `s=gag^-1`, define

    R_s := rho(g) R.                                      (7)

If also `s=g'a(g')^-1`, then `(g')^-1g` centralizes `a`. By (1), this
element belongs to `Gamma`. The actual retained set is `Gamma`-invariant,
so

    rho((g')^-1g)R=R,

and (7) is independent of the conjugator. Moreover

    rho(s)R_s=rho(gag^-1)rho(g)R=rho(g)rho(a)R=R_s,

because `R subset Fix(rho(a))`. This proves (2).

The construction is equivariant: for `h in B4`,

    rho(h)R_s=R_(hsh^-1).                                 (8)

This is the precise role of the full centralizer equality. Invariance merely
under a proper peripheral subgroup would not make (7) independent of an
arbitrary conjugating path.

## 2. Why these are the geometric retained labels

Retained sheets along the smooth locus form a finite local system: they are
the unramified degree-one branches whose limiting points lie in the affine
source. Transporting the chosen normal meridian and sheet labels along a
path represented by `g` conjugates `a` to `gag^-1` and transports `R` to
`rho(g)R`. Therefore (7) is not a newly imposed group-theoretic label; it is
exactly the geometric parallel transport used in C/31.

Two paths carrying the same oriented meridian differ by an element of its
centralizer. C/21 identifies that centralizer with the image of the actual
normal-circle peripheral group, under which the retained local system has
monodromy. Hence the geometric transport is path-independent in precisely
the sense needed here.

This argument uses irreducibility of the canonical quartic component and
the common oriented normal framing. It would not automatically identify
labels on different irreducible components or oppositely oriented
meridians.

## 3. Compatibility with the exact C/30 connectors

Write

    e=c^-1bc.

C/30 gives the branch-marked local pairs

    cusp -:   (a,b),
    cusp +:   (eae^-1,e),
    node:     (a,c)                                      (9)

in the common root frame (the two node connector descriptions generate the
same marked pair). At a node C/31 tests both analytic branch labels.
At a cusp it tests one analytic branch, and premise (C) identifies that
test with both slice-meridian tests on local-group-fixed sheets. Since
`R_s intersect R_t` is already contained in `Fix(rho(<s,t>))`, the retained
point count in either case is

    |R_s intersect R_t|.                                 (10)

The first cusp and node immediately give `n_-` and `n_0` in (3). For the
second cusp, equivariance gives

    n_+ = |R_(eae^-1) intersect R_e|.

Applying `rho(e^-1)` preserves cardinality and yields

    n_+ = |R_a intersect R_e|.                            (11)

Now `cR_a=R_a` because `c in Gamma`, and `e=c^-1bc`, so conjugation by `c`
identifies the intersection in (11) with `R_a intersect R_b`. Equivalently,
the braid rotation `delta=abc` conjugates the first adjacent pair `(a,b)`
to `(b,c)`. By equivariance,

    |R_a intersect R_e|
      =|R_a intersect R_b|
      =|R_b intersect R_c|.                               (12)

This proves all three formulas (3), including their actual transported
labels rather than only their local subgroup fixed sets.

## 4. Inclusion--exclusion is exactly source Euler

If a sheet lies in all three retained sets, it is fixed by `a,b,c` and hence
by the whole monodromy image. Transitivity with `mu>1` proves (4).

All three retained sets have cardinality `d`. Let

    k=|R_a intersect R_b|=|R_b intersect R_c|,
    n=|R_a intersect R_c|.

Inclusion--exclusion and (4) give

    |Omega \ (R_a union R_b union R_c)|
       =mu-3d+2k+n.                                      (13)

C/31's exact canonical-quartic Euler equation, together with (3), is

    1=mu-3d+2k+n.                                        (14)

Equations (13)--(14) prove (5). Finally `R_a subset Fix(a)` and similarly
for `b,c`, so

    Omega \ (Fix(a) union Fix(b) union Fix(c))
      subset Omega \ (R_a union R_b union R_c),

which proves (6).

## 5. Centralizer input and read depth

C/21 records (1) as the standard Artin half-twist centralizer lemma plus its
exact word identification for the root frame. A primary source for the
centralizer of an Artin generator is R. Fenn, D. Rolfsen and J. Zhu,
*Centralisers in the braid group and singular braid monoid*, Enseign. Math.
(2) 42 (1996), 75--96. A later explicit statement is Remark 4.5 of E. Liberman
and M. Teicher, *Artin covers of the braid groups*, J. Knot Theory
Ramifications 21 (2012), which lists generators for `C_Bn(sigma_1)`.

The primary 1996 article was located but its scanned theorem text was not
machine-readable in this pass. The exact specialization
`C_B4(a)=<a,c,ba^2b>` is consumed from the project-local C/21 assertion,
whose geometric words were independently produced there. Thus a fresh
review should check the elementary equivalence between C/21's three
generators and the published centralizer generating set; this packet does
not claim a new primary-source verification of that word equivalence.

## Scope and first barrier

The theorem is source-labelled: it uses the actual normal-circle retained
local system and the exact C/30 connector paths. For an arbitrary abstract
`B4` action with a chosen `Gamma`-invariant subset, the algebraic family
(7) still exists, but calling it the source's retained labels requires the
geometric transport argument above.

MODE / RESULT: DISCOVER / exact retained-three-set bridge.

FIRST GAP: none after accepting C/21's centralizer equality and the C/30--31
source adapters. The next independent problem is the group-theoretic
classification/exclusion of transitive C4 actions with at most one sheet
moved by all three standard meridians.

NON-CLAIMS: Equation (6) does not say the unique retained-complement sheet
is moved by all ordinary meridians, nor that the ordinary common-moved set
is nonempty. No C4 descent, subgroup enumeration, or JC2 conclusion is
claimed.
