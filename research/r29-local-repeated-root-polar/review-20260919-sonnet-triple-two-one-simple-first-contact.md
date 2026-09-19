# Cross-model independent review (Sonnet) — R29_Q3_TRIPLE_TWO_ONE_SIMPLE_FIRST_CONTACT

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

## Frozen inputs

Research repo base: `ec8c284addd7da48d581ecaacb6b23cdc4fe6095` (main, rebased).

```text
23-triple-two-one-simple-zero-first-contact.md
  f4606bdf05135599fe8c26912b78b7cfc78b6d60176f3098b052aedc6b26ad70
24-triple-two-one-simple-zero-first-contact-luna-review.md
  a96f3d27cd7cb5dcc9d098426b567cef96792e37414de0242a41a3c6be9ff80e
check_triple_root_3_2_1_simple_zero_first_contact.py
  e4e2f169bc2847ffcd012a9703c0bd2e5e5e19ec18262618f5750eef21352b46
```

## Replay

`timeout 300 python3 check_triple_root_3_2_1_simple_zero_first_contact.py`
→ PASS (exit 0), reproduced directly in this session.

## Independent derivation

Script: `review_20260919_sonnet_triple_two_one_simple_first_contact.py`
(run with `sage <file>`).

At three random rational instances (free `h,q,c,m,b,C0,C1,C2,d0`): `g1=0`,
`g4=0`, `g2=(4C0h^3q+m^2)/(2h^3q)`, and `g3=-N3/(8h^7q^3)` with the
displayed `N3`, all reproduce exactly. At two further random instances,
after forcing `C0,d0` from `g2=g3=0` and confirming `g2=g3=0` at three
independent `C2` values (`0,1,2`), `g5` was confirmed **affine in `C2`**
by exact finite difference (`g5(C2=2)-g5(C2=1) = g5(C2=1)-g5(C2=0)`), and
its slope, scaled by `128h^15q^7`, equals `16h^5mq^3*H5` exactly (`K5`).
The shared-band specialization `H5|_{m=bh} = h^2(-4C1h^2q^2-3b^2h+5b^2q+4h^5q^3)`
was checked both by direct algebraic substitution (by hand: substituting
`m=bh` into the generic `H5` and collecting terms reproduces the displayed
factored form exactly) and numerically at two instances.

## Verdict

**PASS.** Every displayed identity (`g1,g2,g3,g4`, the forced `C0,d0`, the
`K5,H5` pivot, and the shared-band `H5` specialization) reproduces by an
independent from-scratch implementation on random exact rational
instances. `R5_0` itself is not displayed in the *note* (it says so
explicitly — "the companion checker constructs and verifies its expanded
polynomial... this notation is not a numerical abbreviation"), but it
**is** given in fully explicit closed form in
`../jc2-formal/JC2Formal/R29/TripleTwoOneLaterFilter.lean`
(`def R5_0 (C1 b c h q m : K) : K := ...`, 23 monomials). This review
additionally verified that exact 23-term Lean expression against the
independently computed `g5*128*h^15*q^7` at two random rational instances,
and it matches exactly — so the one genuinely large closed-form object
this node's mathematics depends on has now been checked by a route
independent of both the research checker and the Lean author. No omitted
stratum, illegal division (`H5!=0` is used only to divide by `K5`, exactly
as stated), or quantifier drift found.

## Comparison with the Luna review

Full agreement: the Luna review's finite reductions
(`g2!=0=>I_c=2`, `g2=0,g3!=0=>I_c=3`, `g2=g3=0,g5!=0=>I_c=5`,
`g2=g3=g5=0=>I_c>=6, OPEN`) match the coefficient identities verified
here, and the coupled totals `<=5,6,7/8` are arithmetic consequences of
the already-reviewed triple-root bounds (`I_a<=2` or `<=3`) plus `I_d=0`.
No disagreement found; this review adds only the independent
re-derivation.

## Lean scope comparison

No Lean file is *named* for `R29_Q3_TRIPLE_TWO_ONE_SIMPLE_FIRST_CONTACT`,
but `../jc2-formal/JC2Formal/R29/TripleTwoOneLaterFilter.lean`
(head `f5ecf0e90300ba66ebdef8fe0d15dd5a231f524e`) in fact subsumes this
node's content: it defines `LegalFactors`, `forcedC0`, `forcedD0` (with
`g2Numerator_forcedC0`/`g3Numerator_forcedD0` proofs), `H5`, `K5`
(`K5_eq`), the fully explicit `R5_0`, `g5Numerator`, `g5`, and proves
`K5_ne_zero`/`h5_ne_zero_c2_solution` on the `H5!=0` branch and
`H5_exceptionalC1_eq_zero`/`R5_0_exceptional_eq_four_q_sq_J5` on the
`H5=0` branch — i.e. essentially all of note 23's algebra is kernel-checked
there, just filed under the later-filter module name rather than a
separate first-contact one. This is a minor naming/organization point, not
a fidelity gap: nothing in Lean claims more or less than the note.

## Exact scope

Fixed packet-13 `q=3, ell=0, r=2` cell, `[3,2,1]` partition, `ord_c B=1`
(simple-zero) chart, first contact only (through `g5`). Later contacts on
`H5!=0` and the `H5=0` exceptional branch remain open (covered partially
by `R29_Q3_TRIPLE_TWO_ONE_SIMPLE_LATER_FILTER` and the `g8`/`g9` filter
nodes). Does not close `[3,2,1]`, other partitions, other source cells,
`r>2`, `ell=1`, the immersed endpoint, or unrestricted JC2. The 24-unit
polar budget remains a CONDITIONAL inherited assumption
(`R27_Q3_SMALLEST_POLAR_BUDGET`).
