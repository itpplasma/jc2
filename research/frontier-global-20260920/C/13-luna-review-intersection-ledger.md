# Luna review: complement intersection ledger

20 September 2026. **REPAIR.** Independent proof audit of C/09 and its
companion oracle; no author edits, PLAN/graph changes, commit, push, stash,
reset, or switch.

## Frozen review inputs

The review packet was frozen at research `HEAD`
`57ca9d90bafb3f8b7829813444f93d20a051cc57`.

* Candidate note SHA-256:
  `fc5cfe21b1956f789735b01c9caf0aaf09e4b055920de814b89b9f5095cbc558`;
  Git blob `5fc0bdde806a7c1d330effebb746e9a6aef4fb18`.
* Candidate checker SHA-256:
  `258c9f1b820584a2f2a28a1e4120a8dec9eaba5296f8fca4320a50cf6790cc26`;
  Git blob `69e1861e929768bd7eda057ee788586bb4e50ad2`.
* Checker command: `python3 -I
  research/frontier-global-20260920/C/check_complement_intersection_ledger.py`.
  Python `3.14.7`, SymPy `1.14.0`, exit status 0, stdout SHA-256
  `32c0e4617a113ac19250f38b4b7a7df3fb8b7213336e05b6b3d9f3e5a5b429cd`.

## Verdict and reviewed scope

**VERDICT: REPAIR.** The central rational rank identity (RD) is correct for
the stated compact oriented 4-manifold decomposition, including disconnected
regular neighborhoods, nonzero first homology, degenerate or isotropic `V`,
and no `H_1` vanishing assumptions.  The exact checker and independent hand
examples agree.

The first downstream error is in the scope-guard rewrite of the boundary rank
in terms of `2c - chi(Sigma)`: if `W` denotes the target compact core and
`M = W~` its degree-`mu` cover, the displayed calibration

    chi(W) = 1 - chi(Sigma)

has the wrong object/scaling.  The needed source relation is

    chi(M) = 1 - chi(Sigma),

or, using the actual finite cover,

    chi(Sigma) = 1 - mu*chi(W).                         (E)

If `W` was intended to denote the source core, it must be renamed `M` and
must not simultaneously be used as the target core in `chi(M)=mu chi(W)`.
This is an exact notation/hypothesis repair, not a defect in (RD).

## Reconstruction of (RD)

Let `k=Q`, let `X` be closed oriented of dimension four, let `N` be a
compact oriented codimension-zero submanifold (rounding corners if it is a
regular neighborhood of an SNC divisor), and put

    W = X minus int(N),       Y = partial N = partial W.

Set

    a : H_2(N;k) -> H_2(X;k),
    b : H_2(W;k) -> H_2(X;k),
    V = im(a),                 U = im(b).

The long exact sequence of `(X,N)` and excision give

    rho : H_2(X;k) -> H_2(X,N;k) ~= H_2(W,Y;k),
    ker(rho) = V.                                      (1)

Poincare--Lefschetz duality and UCT over the field `k` give a perfect pairing

    H_2(W,Y;k) x H_2(W;k) -> k.                         (2)

Naturality of excision and intersection says, up to the harmless common
boundary-orientation sign,

    <rho(x),z>_W = Q_X(x,b(z)).                          (3)

Thus `rho(x)=0` exactly when `Q_X(x,U)=0`, so (1)--(3) imply

    V = U^perp.                                         (4)

The closed-manifold intersection form `Q_X` is nonsingular over `k`; hence

    U = (U^perp)^perp = V^perp.                          (5)

Under PL duality, the canonical map
`iota_W:H_2(W;k)->H_2(W,Y;k)` corresponds to the absolute intersection
pairing on `H_2(W;k)`.  For `z,z'` in `H_2(W;k)`,

    q_W(z,z') = Q_X(b(z),b(z')).                        (6)

Since `b` surjects onto `U`, pulling back `Q_X|_U` along `b` adds only a zero
kernel and preserves rank.  Therefore

    rank(iota_W) = rank(Q_X|_U) = rank(Q_X|_{V^perp}).   (7)

Write `n=b_2(X)`, `d=dim(V)`, and
`e=dim(V intersect V^perp)`.  Since `Q_X` is nonsingular,

    dim(V^perp)=n-d,
    rad(Q_X|_{V^perp})
       = V^perp intersect (V^perp)^perp
       = V^perp intersect V.

Taking dimension minus radical in (7) gives exactly

    rank(iota_W) = n-d-e.                               (RD)

The proof is valid componentwise if `N`, `W`, or `Y` is disconnected: PL
duality and the relative pairing are direct sums.  A boundary orientation
choice can change (3) by `-1`, never its orthogonal subspace or rank.  No
simple connectivity and no vanishing of `H_1(X)`, `H_1(N)`, or `H_1(W)` is
used.  The SNC description is needed to construct the regular neighborhood,
not for this algebraic identity.

## Matrix and checker audit

For a full-column-rank basis matrix `S` of `V`, the Gram matrix
`G=S^T Q S` satisfies

    dim(V intersect V^perp) = dim ker(G).

The checker independently computes a nullspace basis `P` of `S^T Q`, so its
columns span `V^perp`, and ranks `P^T Q P`.  Its second route pulls that
restricted form back along `[P 0]`, explicitly modeling an arbitrary kernel
of `b:H_2(W)->V^perp`; the closed expression is checked separately.  It
uses exact rational arithmetic, redundant generators, isotropic restrictions,
and nonsingular forms rather than only the displayed formula.

Replay passed 528 deterministic exact cases:

    PASS: exact complement rank identity, isotropic and nondegenerate
    subspaces, rational-form control, and topological calibrations.
    Oracle replayed 528 deterministic arbitrary-form/subspace cases;
    SymPy 1.14.0; coefficients are exact Q.
    Scope: rational linear algebra only; no Euler/C3 adapter, source cover
    claim, positivity theorem, or integral torsion conclusion.

Independent hand checks, not calls into the candidate checker, were:

* `CP^2` split by a `+1` projective-line disk bundle: `n=1,d=1,e=0`,
  so a `B^4` complement has rank `0`.
* `S^2 x S^2` split by a tubular neighborhood of a square-zero factor:
  `Q=H`, `V=V^perp` isotropic, `n=2,d=1,e=1`, rank `0`.
* A ball removed from `S^2 x S^2`: `V=0`, so the punctured complement has
  rank `2`.
* `diag(1,-1)` with a nondegenerate line: `n=2,d=1,e=0`, rank `1`.
* `H direct-sum [1]` with `V` one isotropic hyperbolic line: `n=3,d=1,e=1`,
  rank `1`; this tests a degenerate restriction with a surviving nondegenerate
  summand.
* For a disconnected divisor neighborhood in a connected sum of two
  `S^2 x S^2`'s, take `Q=H direct-sum H` and `V` the span of one isotropic
  factor in each summand.  Then `n=4,d=2,e=2`, rank `0`.
* `X=(S^1 x S^3)#CP^2` with a ball neighborhood has `H_1(X;Q) != 0`,
  `V=0`, and rank `b_2(X)=1`, confirming that nonzero first homology is
  irrelevant to (RD).

These examples also check the two extreme cases `V=0` and `V=V^perp`.

## First bad bridge in the boundary-rank suffix

For a connected compact `4`-manifold `M` with connected boundary, `H^3(M;k)=0`,
and intersection map `I=iota_M`, the pair sequence and PL duality give

    b_1(partial M) = b_1(M) + b_2(M) - rank(I).          (8)

If `b_1(M)=c`, connectedness gives
`b_2(M)=chi(M)-1+c`, hence

    2c - chi(Sigma) - b_1(partial M)
      = rank(I) + 1 - chi(Sigma) - chi(M).               (9)

Therefore the advertised deficit equals `rank(I)` only after the independent
Euler relation `chi(M)=1-chi(Sigma)` is established.  When `M=W~` is a
degree-`mu` finite cover of a target core `W`, multiplicativity gives
`chi(M)=mu chi(W)`, so the equivalent plane-source relation is (E), not
`chi(W)=1-chi(Sigma)`.

This is the exact repair to C/09's scope guard.  C3 (`b_1(M)=c`) alone does
not supply (E), and retained-orbit counts do not determine the Euler
characteristic.  Singular points, punctures, special fibres, and the actual
source identification must be handled by a separate Euler proof.  The
candidate correctly warns that this is a separate obligation; its displayed
calibration needs the object/scaling correction above.

## PB and surviving conditional suffix

The plane-boundary statement (PB) is also a separate geometric input.  Once
`M` is genuinely identified with a compact core in `A^2` (or the relevant
source plane), its intersection map vanishes because compact 2-cycles map to
`H_2(A^2;k)=0`; the full integral PB theorem additionally controls the
integral boundary homology.  A zero rational rank supplied by (RD) for an
abstract cover is not itself PB, does not imply integral torsion-freeness,
and does not identify a source filling.

The valid conditional suffix is therefore:

    source-labelled cover + independently proved Euler relation (E)
      + PB/source embedding
      => boundary deficit = rank(I), and a positive deficit rejects that
         source realization.

The C/09 Kulikov paragraph is not needed for (RD) and was not promoted here
as an independently verified geometric application; its matrix controls do
not establish the missing source/Euler adapter.

## Audit disposition

**REPLACEMENT ARGUMENT:** retain all of C/09 Sections 1--5 and replace the
scope-guard calibration by (E), explicitly distinguishing target `W` from
source `M=W~`.  Then equation (9) proves the stated boundary deficit exactly.

**CONDITIONAL SUFFIX THAT SURVIVES:** under source-label, finite-cover,
Euler, and PB hypotheses, positive `rank(iota_M)` is incompatible with a
plane-source complement.

**UNNECESSARY DEPENDENCIES:** SNC geometry, `H_1` vanishing, and the Kulikov
example are unnecessary for (RD); only a compact oriented codimension-zero
split, field coefficients, and closed-manifold Poincare duality are used.

**NON-CLAIMS:** no universal positivity theorem for actual marked covers; no
C incompatibility or JC2 conclusion; no integral-lattice conclusion from the
rational identity; no source realization from an abstract matrix/passport.

**REOPENING CONDITION:** re-review any application only after it supplies the
actual source-labelled compact core, proves `chi(M)=1-chi(Sigma)` (equivalently
`chi(Sigma)=1-mu chi(W)` for a target cover), and verifies the integral PB
hypotheses separately.

## Dated repair verification — 20 September 2026

The author repaired C/09 exactly at current research `HEAD`
`7cf23e639dedb5273adde41c59afaa6227d23604`.  The repaired note has SHA-256
`c989fab506cf55fda01dce9a794cd238cf9861368228ba5893e8d85f9857ff64`.
The prior frozen C/09 blob was
`5fc0bdde806a7c1d330effebb746e9a6aef4fb18`; an exact diff against it changes
only the two-line Euler calibration:

    (chi(W)=1-chi(Sigma)), or the exact replacement appropriate to the
    chosen compact core;

to

    (chi(M)=1-chi(Sigma)) for the source core (M=\widetilde W),
    equivalently (chi(Sigma)=1-mu chi(W)) for the target core (W);

with no change to the rank derivation, hypotheses, or non-claims.  The
repaired statement is exactly the replacement argument required above.

The unchanged checker was rerun with
`python3 -I research/frontier-global-20260920/C/check_complement_intersection_ledger.py`:
Python `3.14.7`, SymPy `1.14.0`, exit status 0, stdout SHA-256
`32c0e4617a113ac19250f38b4b7a7df3fb8b7213336e05b6b3d9f3e5a5b429cd`, and
the same 528 exact cases.  The checker remains an arithmetic oracle only;
the repaired Euler relation remains a separately required source theorem.

**FINAL SCOPED VERDICT: PASS.**  C/09 is now correct at the rational
intersection-ledger scope and its boundary-deficit suffix is correct
conditional on the explicitly stated source Euler, finite-cover, connectedness/
vanishing, and PB inputs.  The original `REPAIR` verdict is retained as the
history of the now-verified correction.  No Kulikov imported geometry was
reviewed or promoted here.
