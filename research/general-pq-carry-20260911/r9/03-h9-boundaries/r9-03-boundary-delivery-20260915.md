# R9-03 H9 boundaries — final worker delivery

Repository: `itpplasma/jc2`

Worker branch: `worker/r9-03-h9-boundaries-20260915`

Base `main`: `2eee20e8262c66033c8242ba76061f175d71436d`

Status: **R9-03 MISSION COMPLETE AT WORKER AUTHOR-PROOF SCOPE; INDEPENDENT REVIEW REQUIRED.** No project-level `PROVED HERE` promotion is made by this worker.

## TERMINAL CLAIM

For every actual complete marked H6 Laurent pair, close all H9 boundary sectors omitted by the old positive-defect/large-slope continuation:

- `Z<0`;
- `Z=0`;
- every relevant positive first-edge slope `<1`;
- slope `=1` with all tied terms;
- zero coefficient strata;
- repeated/nonprimitive effective-root faces.

The required closure is a finite exact marked transition into the entered positive-contact sector, preserving the same original polynomial pair, nonzero source, inverse-polynomial/source-ring marks, negative Laurent modes, zero strata, deck/root multiplicities and opposite-end data.

**Delivered.** The consolidated theorem is `r9-03-boundary-theorem-consolidated-20260915.md`.

## ESTABLISHED

### E1. Exact dictionary and provenance

`r9-03-source-ledger-20260915.md` freezes the H6/U1/H9 variables and separates the H9 root defect/slope data from unrelated GGV ODE variables.

The load-bearing external theorem is R3-H9 Theorem 1, the complete source-face theorem. The active proof graph registers it as node `direct-h9-source-face-theorem-and-cone-bound`, `PROVED-HERE-scoped-independent-review`. Its open universal-H9 conclusion is **not** imported.

H6's literal marked Laurent atlas and U1's finite marked normal form are used only at their reviewed scopes.

### E2. `Z<=0` root switch

`r9-03-root-defect-switch-20260915.md` proves from the undivided complete-source equation that every actual H6 top polynomial has a **nonzero positive-defect root**. Thus any selected `Z<=0` root, including equality `Z=0`, changes to a positive-defect root of the SAME `M` and SAME complete pair.

No division by `Z`, local-pole inference, endpoint reversal or deck quotient is used.

### E3. All positive normals, including slope <=1

`r9-03-slope-boundary-gate-20260915.md` proves

```
Z>0,
D=bW-aE>0
=> T=(p+1)b-a>0.
```

At slope one, `a=b=1` and necessarily `p>=1`, so `T=p>=1`. Therefore the complete source-face machinery is valid at strict subunit and unit slope; the old `b>a` restriction is unnecessary.

### E4. Strict commuting faces have an actual polynomial common root

`r9-03-common-power-lift-20260915.md` proves

```
J(H,K)=0
=> H=lambda Q^m,
   K=mu Q^n
```

with

```
Q=delta^k t^l psi(delta^b t^a) in C[delta,t],
k>=0,l>=1,
```

using UFD and the exact `mu_a` face character. The unreduced `Q` is retained; no primitive-root quotient is taken.

### E5. Exhaustive strict-face next choice

`r9-03-all-normal-next-choice-20260915.md` proves directly from

```
D V'-T(h'/h)V=C v^p,
rad(h)|V
```

that a strict positive-defect face always has either

```
Z0=(p+1)k-l>0
```

at its lower vertex, or a nonzero root of actual multiplicity `r` with

```
Tr-D>0.
```

The proof uses `Psi=V^D/h^T` and all finite places plus infinity; zero roots and repeated roots are retained.

### E6. Well-founded termination

The exact contact slope is

```
w_c=((m+n)E-1)/((m+n)W-p-1).
```

`r9-03-boundary-theorem-consolidated-20260915.md` proves a first event at or above this slope. Contact at equality is terminal. Above equality the face is strict and E5 supplies a successor.

After the one-time root switch:

- lower-vertex successor: `k*l<E*W`;
- nonzero-root successor: `r*D<E*W`.

Thus the lexicographic complexity

```
(badroot,EW)
```

strictly decreases at every nonterminal transition.

### E7. Infinite Laurent tails retained

The self-audit found and recorded a false intermediate inference: root recentering does not preserve literal finite support when negative Laurent modes are present.

`r9-03-failed-finite-support-and-repair-20260915.md` repairs this by proving local finiteness of competing rows above any positive threshold. `r9-03-slide-higher-row-repair-20260915.md` and `r9-03-downward-face-monotonicity-20260915.md` cover the lower-endpoint slide and prove higher spectral rows cannot re-enter a downward sweep.

The consolidated theorem incorporates these repairs.

### E8. Exact original-pair / deck / source transport

`r9-03-adapter-valuation-transport-20260915.md` proves each angular/root adapter is an exact injective field pullback. The current leading face is the actual associated-graded initial form of the **original** marked pair under the composite valuation. Negative modes remain complete regular rational/formal coefficients at selected nonzero roots.

All ramification deck orbits are retained and never averaged/quotiented; source characters therefore cannot be annihilated by a root quotient. Original polynomial-image/rectangle/face marks remain attached to their original elements.

### E9. Opposite-end gate

`r9-03-opposite-end-audit-20260915.md` computes the actual inversion `s=t^-1`:

```
J_(u,s)=h*kappa*s^(-p-2).
```

A weight `-a r+b j` becomes `-a r-b k`, not a reciprocal positive slope. Endpoint reversal is therefore not used anywhere in the proof.

### E10. Exhaustive sector partition

`r9-03-sector-partition-20260915.md` gives the full partition:

```
Z<=0
  -> positive-root switch
Z>0
  -> first event at/above w_c
     -> contact
     OR strict face
        -> positive lower vertex
        OR positive nonzero root
        -> repeat with lower EW.
```

Slope `<1`, `=1`, `>1`, zero rows and nonprimitive factors are all internal strata of this same tree, not omitted hypotheses.

## FIRST GAP

**No internal R9-03 boundary gap remains in the worker proof.**

The first external gap is the separate entered-contact mission on `worker/r9-02-h9-contact-20260915`. Its current `packet-001-open-anchor-20260915.md` explicitly remains OPEN and seeks exclusion or an H10 adapted-collapse exit for the terminal contact.

R9-03 supplies that branch an exact adapter/valuation chain and all marked data but does not fabricate its downstream closure.

## FALSIFIER

An independent review should reject this R9-03 delivery if it finds any of the following:

1. an actual H6 top `M` for which the reviewed source equation holds but all nonzero roots have `Z<=0`;
2. integers with `Z>0,D>0` but `T<=0`;
3. a strict complete face with zero bracket that does not admit the polynomial common root `Q` proved in the character/UFD lemma;
4. a solution of the complete source ODE with `Z0<=0` and `Tr-D<=0` at every nonzero root;
5. a legal successor for which the claimed positive integer `EW` fails to decrease;
6. an infinite family of rows capable of a break above the positive contact slope despite coefficient regularity and finite upper spectral degree;
7. a retained negative mode that introduces a coefficient pole at a selected nonzero recentering root;
8. loss of an original polynomial-descent mark or source character under the exact composite adapter;
9. a contact reached by the construction that is only F-source-soluble rather than the complete-pair weight component of the exact Jacobian identity.

The worker self-audit found items analogous to (6) as a proof-writing risk and repaired them explicitly; no remaining falsifier has been found.

## FORBIDDEN INFERENCES

The delivery does not use and must not be integrated using any of these inferences:

- `Z<0` local exponent means a forbidden global pole;
- divide an equality by `Z` at `Z=0`;
- reverse an endpoint and replace the slope by its reciprocal;
- delete negative Laurent modes after a nonzero-root lift;
- treat local regularity or deck invariance as original polynomial descent;
- infer primitive effective root from `gcd(m,n)=1`;
- quotient/average a deck/root orbit without proving source-character survival;
- use an F-only source completion as exclusion of the complete pair;
- infer universality from the finite checker;
- promote the unreviewed R7 positive-defect machine or the OPEN R9-02 contact lane to `PROVED HERE`.

## CHECKER

Predictions were committed before execution in `check_r9_03_h9_boundaries.py`, commit

`adebe1ab9864b593d742f5ff5728f3d4a22904dd`.

Recorded result: **PASS**.

```
positive_defect_states=2392
subunit_positive_faces=14316
unit_positive_faces=8703
identity_checks=2310308
slide_successors=387240
root_successors=1712466
```

The finite run is regression evidence only.

## NEXT ACTION

Controller / independent referee:

1. review the consolidated theorem against the stated falsifiers, starting with the root-switch P1 argument, common-power polynomial lift and `Psi=V^D/h^T` next-choice proof;
2. replay the committed checker;
3. if it passes, merge this worker branch and register the proposed scoped node from `r9-03-integration-proposal-20260915.md`;
4. feed the exact terminal contact package to R9-02 without dropping the composite valuation, negative modes, source character, repeated-root data or original polynomial marks.

## PERSISTENCE DECISION

**MISSION COMPLETE FOR R9-03; FOLLOW THROUGH BY INDEPENDENT REVIEW/INTEGRATION.** If a reviewer finds a defect, reopen at the first failing lemma and repair it; do not restore the old `Z>0`/`theta>1` hypotheses as a substitute for solving the boundary sector.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
