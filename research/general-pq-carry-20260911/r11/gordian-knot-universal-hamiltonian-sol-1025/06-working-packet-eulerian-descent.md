# Chunk 6: Eulerian operators and the terminal formal eigenmode

2026-09-16. Status: OPEN synthesis packet.

Current main re-fetched unchanged at `4e547206fa4cb54efb3dbe521851959da1bd8575`.

Sibling refresh: `worker/r12-05-review-sol-no-global-eigenfunction-20260916` now gives an independent-review PASS for the Sol no-global-eigenfunction theorem at its exact scope (freeze/gate integration still pending). `worker/r12-04-globalize-terminal-eigenfunction-20260916` proves finite algebraization of the terminal formal eigenfunction and a genuine auxiliary affine ramification divisor, but rational descent remains OPEN.

Repository search found no existing file mentioning `Eulerian operator`, so the connection below is not a textual duplicate in jc2. Literature audit found Bass/van den Essen's 1987--1993 Weyl/Eulerian strategy and van den Essen's theorem that diagonal Euler polynomials are Eulerian exactly under a lattice-zero condition.

## CHUNK DECISION

**INVENT NEW PATH**, but explicitly calibrate it against the classical Bass/van-den-Essen route.

## NEXT EXECUTABLE TARGET

Show that the H9 operator

    V+c = m P D_P+n Q D_Q+c

is a shifted weighted Euler operator in target coordinates. Prove directly that on BOTH ordinary target completions

    C[[P,Q]]

and inverted monomial completions

    C[[U,V]], U=P^-1, V=Q^-1,

its diagonal symbol has only finitely many resonant monomials, hence it is Eulerian in van den Essen's sense. Then identify the exact reason this does not yet terminate the H9 radial series: the formal eigenfunction lives on a nontrivial finite source/constant cover rather than in a target completion.

Attempt to formulate the missing H9+H10 bridge as a single DESCENT statement:

    complete marked system => terminal eigenmode belongs to a target formal completion.

If true, classical Eulerianity would force rational/polynomial termination and the reviewed Sol theorem would contradict it.

## FALSIFIERS

1. An inverted weighted Euler operator with infinitely many nonnegative resonances. For m,n,c>0 the equation `mi+nj=c` has only finitely many solutions, so this should not occur.
2. A formal algebraic branch such as sqrt(1+U) showing that algebraicity in a source completion does not imply target-rationality.
3. R12-04's finite constant-cover theorem: the actual terminal eigenmode may have degree >=mE over L and affine ramification; the new route must not erase this.
4. A deck-character formal series on which V+c is diagonal but which is not a series in target monomials.
5. The classical fact that universal Eulerian/torsionfree statements strong enough for all Keller maps are themselves JC-equivalent.

## FORBIDDEN INFERENCES

- source radial completion = C[[P^-1,Q^-1]];
- finite algebraic extension = rational target completion;
- finitely many resonances => no resonance;
- Eulerianity on the target completion => Eulerianity on every finite algebraic cover;
- Bass/van den Essen partial torsion-freeness => JC2.

## DESIRED OUTPUT

A precise commutative diagram separating:

1. source-boundary formal eigenmode;
2. finite algebraic constant cover (R12-04);
3. target formal completion;
4. Eulerian termination;
5. Sol rational no-go.

This should state exactly what H10 would need to prove to close H9 at once.
