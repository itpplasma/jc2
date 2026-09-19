# Luna Max review 158: Y7 q=3 chart adapter

20 September 2026. **PASS WITH SCOPE.** Clean-room independent review of the
Y7 elementary chart-adapter packet and its H1/H2 source-bridge inputs. No
PLAN, proof-graph, or frozen-registry edit was made.

## Frozen inputs

```text
Y7 note:       6938f33fbdde4361bd82e15c1e6d806f8748efdc8545d628c36ea7ce03ef2c17
Y7 checker:    ded29191f8b091c38a8416c31607081bbe0948fc299bf2f0fbe42fbfe5a708f0
Y7 receipt:    437e6ac262e811b4a310e3de6e1b8fb5283ef48b462eceee05c5ca84d7cd7181
140 note:      b98e9f069d9514adc6a715514a545e178a293f372303fe490e30247253541663
140 checker:   8f06dc44d7ce3e1d3e954a76fe72c1592f74b3df727e07e5de9bbd4f941c4a58
140 receipt:   ea6aef88bc3b13ee09502d5b7e6f25e204acd8b9cf77fe49557c08bccee6dd80
141 review:    74c504ebf5dd16309175eb6dd70278f671ce0a9831d94efd680c900ddb76f2cf
107 note:      f047d66d164b5d84e2b8341379a7a478e15f1d049ca37aba36e5298356dcb0d0
107 checker:   ce700d4e58f25affcb3a0c93ed3600477430cba5271f79ab2a9fdbfcd1341746
111 review:    8e165d0efa20e5802f76f4c577ee746c5246b6dbe678851418ab5ee44eaa103a
review base:  fdf929ee63dd548de0b2dd13a9b9a1bf2fa72796
```

The frozen-input review confirms that 140/141 supply only the conditional
matched front-end H1/H2 lemma and the chart warning, while 107/111 supply the
independent exact non-Keller controls separating support, prefix, residual,
submersion, and target-shear conditions.

## Independent replay

The Y7 checker returned
`PASS_SCOPED_ELEMENTARY_CHART_NO_GO_WITH_REMAINING_ROUTE_OPEN`.
Independent symbolic reconstruction, without importing checker functions,
verified:

* the literal packet-13 support lies in `[0,4] x [0,6]`, has corner
  coefficient one, and has selected coefficients `(1,-2,1)` at
  `(0,4),(2,5),(4,6)`;
* the selected `j-i` values are `4,3,2`, so the first two violate the
  matched front-end bound `j-i <= 2`;
* diagonal scaling and arbitrary y-translation preserve the marked nonzero
  coefficients and the strip violations;
* an x-translation with nonzero translation parameter creates the unique
  `X^3 Y^6` term `4*a^3*c*b^6`, violating the strip;
* nonconstant x- and y-triangular shears have leading degrees
  `6+4*deg(f)` and `4+6*deg(g)`, respectively, so they leave the fixed H1
  box;
* for an invertible general linear mixing, avoiding both pure degree-ten
  terms leaves only diagonal or anti-diagonal cases; anti-diagonal sends the
  top corner to `X^6 Y^4`, outside `[0,4] x [0,6]`;
* a target triangular shear preserves the Jacobian and leaves P unchanged,
  so it cannot remove the P-side strip violations.

The existing 140 and 107 checkers also replay successfully. The finite tests
are consistent with the note's leading-term arguments; they are not being
promoted as an exhaustive classification of composed polynomial
automorphisms.

## Verdict and first unsupported bridge

There is no load-bearing algebraic error within the elementary operation
scope. **PASS WITH SCOPE** is appropriate for the stated no-go controls.

The first unsupported implication remains

```text
literal packet-13 q=3 RNS source
  -> the same matched minimal-source front-end chart with its marked
     coordinates, signed strip, and H1/H2 data.
```

The packet does not derive H3, the 24-unit budget, or a universal adapter for
composed polynomial automorphisms.

## Minor metadata repair

The Y7 receipt's control field says `c_zero_reduces_to_diagonal`. This is too
strong when the simultaneous translation is `x -> aX+c, y -> bY+d`: the
`c=0` branch is the already audited y-translation branch, and it is diagonal
only on the further subbranch `d=0`. The note's prose already says
“diagonal/(y)-translation cases,” so this is a receipt-wording repair, not a
mathematical change. Before promotion, rename the field to something like
`c_zero_is_y_translation_branch` and record `d_zero_is_diagonal_subbranch`.

## Conditional suffix and nonclaims

If a source-faithful chart identification and matched H1/H2 hypotheses are
later supplied, the elementary no-go controls remain valid as a restriction
on the allowed coordinate operations. They do not supply H3 or close q=3.
No packet-to-front-end theorem, q=3 closure, Keller counterexample, inverse,
or JC2 conclusion follows from this review.

## Post-repair addendum

The receipt metadata repair was replayed after integration. The receipt now
uses `c_zero_is_y_translation_branch` and `d_zero_is_diagonal_subbranch`,
with no remaining `c_zero_reduces_to_diagonal` field. The checker and frozen
note/checker hashes still agree:

```text
receipt:  ca720ad65018329cb7317054faa276a5068b6dcceaaa7cddd899d1ced00b12dd
checker:  ded29191f8b091c38a8416c31607081bbe0948fc299bf2f0fbe42fbfe5a708f0
note:     6938f33fbdde4361bd82e15c1e6d806f8748efdc8545d628c36ea7ce03ef2c17
```

`PASS_SCOPED_ELEMENTARY_CHART_NO_GO_WITH_REMAINING_ROUTE_OPEN` still holds.
The verdict remains **PASS WITH SCOPE**; the first chart-adapter bridge and
all H3/non-JC2 nonclaims are unchanged.
