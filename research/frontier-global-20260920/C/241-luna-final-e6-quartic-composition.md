# Final faithful composition audit: canonical E6 quartic exclusion

VERDICT: PASS (scoped to the complete affine pair `K^{-1}(-c) union
K^{-1}(+c)` and generic degree `mu>1`)

## Frozen inputs

The canonical C235--C240 chain is:

- C235 producer, SHA-256
  `f55c4a0d946444db1c2e549d233309a8e70bdfdbd835c79d47de1ca54f306306`;
- C236 collar repair, SHA-256
  `2913682e7c1b2198bac09be2c12d768df73b6f825fa097ef828eae222294b5d8`;
- C237 first geometry-gap review, SHA-256
  `d44ff9e0613b611a977656c70c0662a505e8cf07cb3b23cc8bd273ef965166d1`;
- C238 fresh collar-application review, SHA-256
  `7de27af3ad4e0655fb069ab781bb524dbbb37dd35bfde9458d0bd69092e01d27`;
- C239 algebra/source review, SHA-256
  `dfbce14c69975ae55698c8b8865f9641cc92b698eecb797d5c0d02c5bcd6864c`;
- C240 checker, SHA-256
  `8031aca1c3b905f4618ec100f6d52baa74910e20aab01b916c4b864d3d391b86`.

The imported actual-source interfaces are C31 SHA-256
`426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`, C126
SHA-256 `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`,
and the actual-Keller boundary interface C201/C202 with SHA-256
`1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` and
`ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.

I audited composition only.  C239 algebra is consumed at its exact scope,
and C237/C238 geometry is consumed at its repaired PASS scope; neither is
re-proved here.  No universal E6-diagram theorem or JC2 claim is made.

FIRST BAD BRIDGE: none after C236/C238's common-meridian collar repair.

## Faithful producer-to-word interface

C237 identifies the sole prior gap: the three first branch meridians on each
exceptional fibre were initially only independently conjugate, whereas C235
needs literal common `s` and `t`.  C236 constructs the proper nodal collar
bundle after removing the infinity collar and node polydisks, extends the
actual beta-face tails, and uses endpoint sections
`(epsilon/v0,v0)` to identify the first branch loop literally with the
section meridian.  C238 checks that this construction applies to the actual
quartic section, selected tails, left-tail orientation, and positive local
node relation.  Thus the six actual pairs are exactly

    (s,Z^-1s), (s,A^-1s), (s,D^-1s),
    (t,P^-1t), (t,B^-1t), (t,C^-1t).

The C240 oracle was executed directly and exited 0, reporting mutual basis
inverses, inverse automorphisms, fixed boundary, all six insertion words,
and sign/wrong-whisker controls.  C239's triangular support theorem then
applies without the withdrawn strict-arm hypothesis: for the original
transitive action it gives

    |Fix(s)|=|Fix(t)|=mu/2.

The C239 hypothesis that each pair consists of positive conjugate meridians
with disjoint moved supports is supplied here by the C238 actual marking and
the C126 node interface, not by the free-word certificate alone.

## Actual-source hypotheses and Euler composition

Assume for contradiction that a polynomial Keller map has generic degree
`mu>1` and that its COMPLETE reduced nonproper-value divisor is precisely

    D_- = K^{-1}(-c),   D_+ = K^{-1}(+c),

with no omitted affine component.  C201/C202 supply the exact original-source
interface: the actual source `X=A^2` embeds in its finite normal
normalization `Y`, the complement is divisorial with no isolated omissions,
the source-side full reduced SNC boundary has connected plumbing boundary
with rational `H_1` (indeed `S^3`), and the restriction over the affine
complement is the connected finite etale degree-`mu` cover.  Therefore C31
and C126 apply to the ORIGINAL sheet action and retained labels, not to an
auxiliary quotient or reconstructed filling.

C235/C238 supply the remaining target inputs: `D_-` and `D_+` are disjoint
affine irreducible reduced quartics, each with exactly three ordinary nodes,
and all six branch pairs are actual positive pairs.  C126 gives disjoint
moved supports and the node fixed-sheet count `2d_i-mu` for a node on
component `D_i`; C31 gives the literal retained degrees `d_-`,`d_+` and the
source Euler ledger.  The normalization of each component is `A^1`, so its
smooth stratum has Euler characteristic `1-6=-5`, while

    chi(U)=chi(A^2 minus (D_- union D_+))
          =1-(-2)-(-2)=5.

Consequently the actual source identity is

    1 = 5mu - 5(d_-+d_+)
        + 3(2d_--mu) + 3(2d_+-mu)
      = d_-+d_+-mu,

so `d_-+d_+=mu+1`.  C31 retained labels satisfy
`d_- <= |Fix(s)|` and `d_+ <= |Fix(t)|`; C239 gives the opposite bound
`d_-+d_+ <= mu`.  This is a contradiction.

## Scope and non-claims

The composed conclusion is only: the displayed complete affine pair cannot
be the complete nonproper-value divisor of a Keller map of generic degree
`mu>1`, conditional on the stated actual-source C31/C126 hypotheses and the
canonical C235--C240 chain.  Degree one is outside scope.  This does not
classify arbitrary E6 diagrams, arbitrary quartic pairs, all Keller maps, or
JC2.  No source file, repository state, or Git index was edited.
