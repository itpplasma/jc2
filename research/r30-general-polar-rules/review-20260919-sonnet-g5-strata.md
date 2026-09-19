# Cross-model independent review — R30_Q3_TWO_TWO_TWO_G5_STRATA

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/15-q3-two-two-two-g5-strata.md
  sha256: 18b078f24cdc6ce93ff03a837b22f0eb06a51a1de4168e011f0659880ae7f12d
research/r30-general-polar-rules/check_q3_two-two-two_g5.py
  sha256: faf5df9b69f3a2b44e4b3ace0524eb03c4f4cc1ba3af02b0ef7ddae043736312
```

Both match the Luna review's post-repair digest for the note and its
recorded checker digest; no drift.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-two_g5.py`
→ **PASS**, transcript identical to the recorded one.

## Independent derivation (`review_20260919_sonnet_g5_strata.py`, this folder)

- **Part A**: re-derives the g5 formula (3) at 3 random rational instances of
  `(w,z,q,r,c1,c2,c3,d1,e1)` using order-by-order `sp.series` reversion of
  `F=Psi_u=0` (the technique from the next-contact review, extended to order
  5), independent of the checker's list-convolution (`eval_poly`/`mul_series`)
  branch construction. `c0,d0` are eliminated via `J2=J3=0` exactly as the
  note specifies. Result: **PASS 3/3**, exact rational agreement with (3).
- **Part B**: recomputes the two-simple-zero pivot determinant (6) at 3
  random rational `(a,h,k,b)` by building the same 4x4 linear system directly
  (not via `sp.linear_eq_to_matrix` symbolic factoring, but numeric
  determinant evaluation) and comparing to
  `-b*h^2*(h-2k)/(2*k^2*(h-k)^2)`. Result: **PASS 3/3**.
- **Part C**: independently confirms `gcd(27T+448,189T+160)=1` over `Q[T]` by
  hand Euclidean subtraction (`189T+160 - 7*(27T+448) = -2976`, a nonzero
  constant), rather than trusting `sp.gcd`.
- **Witness check** (not covered by the frozen checker, which only verifies
  the symbolic double-zero reduction generically, never the specific
  numbers): I independently reconstructed the full literal packet at roots
  `(alpha,c,d)=(1,2,3)`, `b=1`, `C2=0`, `d0=1`, and both claimed
  `(C0,C1)` pairs. Result: `(C0,C1)=(-168,262)` gives `C0(alpha)=C0'(alpha)=0`,
  `lambda=-1`, `g5=0`; `(C0,C1)=(-160,254)` gives `C0(alpha)=0,
  C0'(alpha)=-8`, `lambda=-1`, `g5=0`. Both match the note's Section 2 claim
  exactly, confirming the "no uniform g5 cap on the one-double-zero stratum"
  witness is genuine.

## Verdict: PASS

Full agreement with the Luna review, including the one prose-transcription
repair Luna made (missing `+` on `12*d1*q^2*w^6*z`) — I hashed the current
note and it matches the *post-repair* digest, so that repair is correctly
reflected in the frozen state I reviewed. I found one item Luna's review
text does not explicitly flag: the note's Section 2 numeric witnesses
`(roots (1,2,3), (C0,C1) in {(-168,262),(-160,254)})` are illustrative prose
only and are not exercised by the frozen checker (the checker verifies only
the generic symbolic double-zero reduction, not this instantiation). I
verified them independently above and they hold, so this is not a defect,
only a checker-coverage gap worth naming for anyone tightening the checker
later; it does not change the verdict.

Exact scope confirmed: g5 only, on the literal q=3 `[2,2,2]` nonzero-B0
strata (one double zero: no cap, explicit witnesses; two simple zeros:
generic pivot determinant (6) and one finite legal position slice `(0,1,2)`
showing the two g5 numerators are coprime in `T=b^2`). The `h=2k` rank-drop,
generic two-simple positions beyond the displayed slice, and all later
contacts remain open, exactly as stated.

## Lean scope comparison

`grep -n G5_STRATA docs/r27-r30-formalization-provenance.yaml` in
`../jc2-formal` returns no entries: this node has **no dedicated Lean
formalization module**. That is consistent with its role as an intermediate,
partly-negative result (no uniform cap found on one stratum, only a finite
slice on another) rather than a reusable closed lemma; downstream Lean work
(`Q3TwoTwoTwoTwoZeroGenusDelta.lean`, `Q3TwoTwoTwoGenericG6Certificate.lean`,
`Q3TwoTwoTwoMidpointG6Control.lean`) formalizes the *later* g6-control nodes
directly from their own notes rather than through this one. No scope
mismatch, since there is no Lean claim to compare against.
