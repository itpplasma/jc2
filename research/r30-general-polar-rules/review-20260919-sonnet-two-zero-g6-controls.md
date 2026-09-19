# Cross-model independent review — R30_Q3_TWO_TWO_TWO_TWO_ZERO_G6_CONTROLS

Cross-model independent review by Claude Sonnet; the Luna Max review is
recorded separately in the node's review field.

19 September 2026.

## Frozen inputs

```text
research/r30-general-polar-rules/17-q3-two-two-two-two-zero-genus-g6.md
  sha256: 68fa7cc4881dc45487b29f1f87bd9baeaac19a3bbe65cb10ee7976e7ffcbe104
research/r30-general-polar-rules/check_q3_two-two-two_two_zero_genus_g6.py
  sha256: 42b092ec4df278b90966820b92cc5b0b2549fb936a577b7b827d3996f5daa40c
```

Both match the Luna review's post-repair digests exactly.

## Replay

`timeout 300 python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_genus_g6.py`
→ **PASS** (3.5s), transcript identical to the recorded one.

## Independent derivation (`review_20260919_sonnet_two_zero_g6_controls.py`)

This is the load-bearing node of the chain (shared-fiber bridge to `I>=6`
both roots), so I re-derived each computational claim by a different method:

**Part A — why the bridge table holds.** Rather than trusting the checker's
`bridge_rows` dict, I derived the mechanism from scratch: writing
`G(s)=4*phi(s)-s*phi'(s)=sum_n (4-n)*phi_n*s^n` shows `phi_n=G_n/(4-n)` for
`n!=4`, so `phi_4=K` is genuinely invisible to `G` (this *is* the Euler
resonance `g4=0`, confirmed symbolically for n=0..6). From this I recomputed,
for each `I_low in {2,3,5}`, the order of `phi_low(s)-K_high*s^4` in both the
generic (`K_high != K_low`) and coincident (`K_high=K_low`) cases: results
`(order,delta)` = `(2,1),(3,1)` unconditionally, and `(4,2)` or `(5,2)` for
`I_low=5` — reproducing the note's table `(1,1,2)` exactly and explaining
*why* it is method-independent of which `K` is chosen. **PASS.**

**Part B — independent elimination cross-check of the (h,k)=(1,2)
Groebner claim.** Instead of sympy's lex-Buchberger (used by the frozen
checker), I computed `Res_T(N1,Q6a)` and `Res_T(N2,Q6a)` and took their gcd
in `a`: result `15850845241344*a*(a+1)^2`, i.e. `a*(a+1)` divides it exactly
with an extra spurious `(a+1)` factor (expected artifact of resultant
elimination, which can introduce extraneous components; it does not
contradict anything since it is a superset). This independently confirms
the `a`-locus of the ideal `(N1,N2,Q6a)` is contained in `{a=0,a=-1}`
(union possibly `T=0`), matching `[T, a*(a+1)]`. **PASS.**

**Part C — independent midpoint resolve.** `sp.solve({M0=0,M2=0})` (fresh
call, no substitution scaffolding from the checker) returns exactly
`{T=-32/3,t=4}` and `{T=0,t=2}` (the latter illegal, `T=b^2=0` forces
`b=0`); the legal solution reproduces `g6=-16/27`. **PASS.**

**Part D — third independent channel via the Lean kernel.** The Lean
consumer `JC2Formal/R30/Q3TwoTwoTwoGenericG6Certificate.lean` contains a
*kernel-checked* Bezout identity
`certificateA*N1+certificateB*N2+certificateC*Q6 = certificateScale*t`
proved by `ring`. I copied the exact coefficients (large integers, ~10^28)
out of the Lean source and independently expanded the identity in sympy:
the difference is exactly `0`. This is a genuinely independent verification
channel (Lean's kernel normalizer vs. sympy's `expand`), and it shows the
Lean file's claim is *sufficient by itself* to force `T=0` (hence `b=0`,
illegal) — the `a*(a+1)` factor is not even needed for the note's stated
conclusion. **PASS.**

## Verdict: PASS

Full agreement with the Luna review on the algebra, the shared-fiber bridge,
and the two control-slice results. I found no error and no gap beyond what
Luna already recorded (the repaired root-separation/nonzero-factor
assertions, present in the frozen checker I hashed). The Bezout-certificate
cross-check (Part D) is new evidence not present in either the Luna review
or the frozen checker; it strengthens confidence in the g6-Groebner claim
independently of sympy's Buchberger implementation.

Exact scope confirmed unchanged: conditional on packet-13 reconstruction,
submersion, and the fixed 24-unit budget; covers only the free-position
`(h,k)=(1,2)` generic control and the `(h,k)=(2,1)` midpoint control.
Arbitrary `h != 2*k`, g7 and later contacts, and full two-zero closure
remain explicitly open, as stated.

## Lean scope comparison

Three modules trace to this node (via
`docs/r27-r30-formalization-provenance.yaml`):

- `Q3TwoTwoTwoTwoZeroGenusDelta.lean` (`remaining_two_contact_sum`,
  `two_zero_contact_window`, `small_low_shared_fiber_impossible`) — pure
  integer/arithmetic consumer of the bridge; compactification, component
  bound, and contact-to-delta are all hypotheses, matching the docstring.
- `Q3TwoTwoTwoGenericG6Certificate.lean` (`certificate_identity`,
  `generic_g6_forces_t_zero`) — an explicit, kernel-checked Bezout identity
  forcing `t=0`; scalar-only, no packet/legality claim, exactly as
  documented, and independently reproduced by me in Part D above.
- `Q3TwoTwoTwoMidpointG6Control.lean` and
  `Q3TwoTwoTwoMidpointCompatibility.lean` — scalar midpoint g5/g6 algebra
  and minor-factorization interfaces respectively, both explicitly scoped
  as "does not formalize the packet reconstruction ... or the
  identification T=b^2/the J2=J3=0 matrix."

All four modules are honestly narrower than the research note (arithmetic
or scalar-algebra consumers only, geometric/packet bridges left as
hypotheses), consistent with the recorded `independent_formal_review_status`
entries. No scope inflation found in any of the four.
