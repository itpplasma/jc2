# Final scoped audit: corrected E8 ribbon carrier packet

VERDICT: PASS (scoped finite-action/ribbon algebra)

## REVIEWED SCOPE

Frozen candidate `sol-e8-ribbon-producer-v2.md`, SHA-256
`30f0fd62c28318c02f16fd45296c66707c7bf682372d2904647b97a45e0ec996`.
Its imported original producer is SHA-256
`d79f34e40d84044d1baec18bec350f92bda6413123114f91c0acfa2183da207f`, and
the unchanged exact checker is SHA-256
`a98bb1c0f4b9ff0669b3680a4a2b5cf7618d25d2a0112f6d29fc7e81c2cc2cee`.
The prior carrier-repair review imported by v2 has SHA-256
`ae9e581249fcea6a7d18c5ddabaf027465cb65ed28325d3fc23001de519b22ae`.

Scope is only the two prior repairs: explicit `mu=|Omega|>1` and the
F-leaf-first carrier proof.  Sections 1--3 and 5 are treated as the frozen
original word producer; no polynomial or geometric adapter is reviewed.

## FIRST BAD BRIDGE

None remains in the corrected scope.

The singleton transitive-action counterexample is excluded explicitly by
`mu>1`.  No new hypothesis was added beyond the original C/211 finite-action
scope: transitivity, literal same-frame pairs with disjoint moved supports and
conjugate entries, and the frozen same-frame automorphism words.

## EVIDENCE: EXACT CHECKER

I reran

`python3 /home/ert/proj/jc2-scratch.WuqWEE/sol-e8-ribbon-check.py`

with exit status 0.  It reports the one-face boundary, mutual free-basis
substitutions, inverse `S,T` automorphisms, fixed boundary, the three leaf
identities, the long-arm identity, and the triangular arrow; its sign,
deleted-whisker, and inverse mutations are rejected.  This is a secondary
word oracle, not a geometric realization claim.

## EVIDENCE: CORRECTED CARRIER PROOF

For each node, `c_Q=Q^{-1}r` and the literal pair hypotheses give

`Supp(Q)=Supp(r) disjoint-union Supp(c_Q)`.

The leaves `P,A,F` include both colours.  The same leaf argument therefore
gives `u=|Supp(s)|=|Supp(t)|`, every node carrier size `2u`, and containment of
both base supports only in the three leaf carriers.  V2 states this
distinction explicitly; it does not reintroduce the rejected internal-carrier
claim.

Starting at the F leaf, `E_F` contains `s,t,F`.  The exact identities

```
E=T(F)F^{-1},       D=S(E)F E^{-1},       C=T(D)E D^{-1}
```

put `E,D,C` in `E_F`; conjugation by `s,t` preserves this set.  The exact
long-arm word gives

```
S(C)D C^{-1}=D F Z F^{-1}D^{-1},
Z=F^{-1}D^{-1}S(C)D C^{-1}D F.
```

Thus `Z` is supported in `E_F`.  Equal node-carrier cardinalities give
`E_Z=E_F`, and `DF` preserves this set, so the right side of the first
identity has support exactly `E_F`.

The P-leaf relation `S(P)=ZP` gives `Z=S(P)P^{-1}`, hence
`E_P=E_F` by equal cardinality.  The A-leaf relation
`B=T(A)A^{-1}` puts `B` in `E_A`; the exact frozen word gives

`A^{-1}S(B)A B^{-1}A=D F Z F^{-1}D^{-1}`.

Its left side is supported in `E_A`, while its right side has support exactly
`E_F`; equal cardinality gives `E_A=E_F`.  Equations (7), (10)--(13) then
cover all eight node letters and both base letters by `E_F`.

If `u=0`, the disjoint-support decomposition makes all ten generators
trivial, contradicting transitivity because `mu>1`.  Otherwise `E_F` is a
nonempty invariant subset; transitivity forces `E_F=Omega`, so `mu=2u` and

`|Supp(s)|=|Supp(t)|=mu/2`.

Every containment and equality is therefore justified without assuming that
an internal node carrier initially contains either base support.

## CONDITIONAL SUFFIX THAT SURVIVES

The corrected finite-action theorem is valid exactly at the stated abstract
scope.  It still requires a separate actual polynomial adapter supplying the
same-frame positive meridians, common face/tails, signs, and frozen based
words.  No source Euler, Keller, or unrestricted-JC2 conclusion follows.

## UNNECESSARY DEPENDENCIES / NON-CLAIMS

No new checker, finite-group enumeration, or geometric assumption was used.
The result is combinatorial and does not promote the imported ribbon marking
to an actual pencil.

## REOPENING CONDITION

Reopen only if the same-frame word table, transport convention, node-pair
premises, or transitivity scope changes; the two prior finite-carrier gaps are
closed in v2.
