# Verdict: is the Kaliman transfer available, blocked, or missing an input?

17 September 2026. Status: **BLOCKED**, needing inputs this repository and
the read literature do not supply. The unrestricted transfer claim is
**REFUTED** outright (explicit counterexample). The RNS-restricted transfer
is **OPEN**. Task 1's compatibility question is **REFUTED** independently.
Checker: `check_transfer.py`, independent oracle per claim (see section 4).

## 1. Two independent blockers, not one

The task asked for a single transfer (irreducible `P`-fibres to non-composite
`D`). Investigation surfaced **two separable obstructions**, either one
sufficient to block the route as currently framed:

- **(00) Compatibility.** Kaliman's reduction is the explicit shear `(P,Q)
  -> (P+h(Q), Q)` (after a possibly-trivial linear step), with `deg(h)`
  existentially guaranteed but never bounded by RNS data. Generically it
  drives the transformed pair's own exponent pair to `(deg h, 1)` -
  `s_new=1`, the forbidden degenerate regime - and even when it does not, the
  approximate root of the transformed `P` is a different polynomial from
  `D`. So Kaliman's free hypothesis is never literally a fact about the RNS
  survivor `P` itself, only about some other, uncontrolled polynomial.
- **(01) Transfer.** Even granting "the RNS survivor's own `P` has every
  fibre irreducible" as a hypothesis in its own right (sidestepping 00
  entirely, as a hypothetical), the unrestricted implication to "`D` not
  composite" is **false**: `P = x+(y^2+y)^2`, `Q=y` is an honest Keller pair
  (in fact an automorphism) with every `P`-fibre irreducible and `delta_2(P)
  = y^2+y = (y+1/2)^2-1/4` composite.

Both must be closed to use this route; 00 blocks even a hypothetical proof of
01's restricted form from reaching the RNS survivor.

## 2. The exact missing statements

Neither is present in `docs/literature-statements.yaml`, `AM73-CHARPAIRS`,
or `MOH75-POWER` as read (primary text, this packet):

- **(M1)** *"For a Keller pair with ordinary RNS leading form (`u,v>0`,
  `gcd(r,s)=1`, `r,s>1`), if every fibre of `P` is irreducible then `P` has
  one place at infinity."* Not found; the hostile control shows the
  unconditional version of this sentence is false (its `P` has one place at
  infinity only because it is secretly a coordinate in disguise, which the
  RNS mixed-corner hypothesis is designed to exclude). Whether the *RNS*
  version is true is open.
- **(M2)** *"...and, when it does, the RNS ratio `r = deg P / gcd(deg
  P,deg Q)` is a term of `P`'s Abhyankar-Moh characteristic-number GCD
  ladder."* Not found. Moh 1975 Theorem 1 (transcribed in full in
  `01-transfer-routes.md` section 2, correcting the "not transcribed"
  caveat on `MOH75-POWER`) shows this ladder is intrinsic to `f`, not a free
  choice - so (M2) is a genuine, non-vacuous, unverified claim about how the
  RNS integer `r` relates to that intrinsic data.
- **(M3)**, for task 1 specifically: *"Kaliman's reduction can be chosen with
  `deg(h) <= (r-1)/s` (or any other explicit bound tying the shear's degree
  to `r,s,g`)."* Not found, and the construction (finitely many tangency
  conditions on `Gamma`'s dual curve, `Gamma` itself unrelated to `r,s,g`)
  gives no reason to expect one.

Any one of (M1)+(M2) (route a/b) or a direct RNS-constrained construction
(route c, section 4 of `01-transfer-routes.md`) would settle task 2; (M3) or
an unconditional argument bypassing Kaliman's reduction entirely would settle
task 1.

## 3. Recommendation

This route is not ready to feed the RNS row-algebra argument. It should stay
recorded as OPEN/blocked in the same sense as `R19_APPROXIMATE_ROOT_FRAME`'s
own open gap (`E_{s-1}=0`) - a sharp, named, finite target, not a dead end:
either construct an RNS-shaped (`u,v>0`, `r,s>1` coprime) composite-`D`
counterexample (closing task 2 negatively, independent of task 1), or prove
(M1)+(M2) for the RNS shape specifically (never via Kaliman's reduction,
because of 00 - directly, for `P` in place). The natural next step is the
one flagged and left open in `01-transfer-routes.md` section 4: does a
composite `D` with monomial leading form `x^{u'}y^{v'}` (`u',v'>0`,
proportional to `u,v`) exist under `deg phi>=2`, and can it be completed to
an RNS-shaped `P=D^r+R` with every fibre of `P` irreducible.

## 4. Checker

`check_transfer.py`, sympy, independent oracle per claim (direct
factorization vs. root-product reconstruction for the compositeness lemma;
explicit inverse-map composition for the automorphism claim; a structural
unit-leading-coefficient argument plus sampled `factor_list` calls for the
hostile control's fibre irreducibility; the AM73-APPROXROOT-DEF inequality
checked directly on the candidate `D`, not assumed). Runtime well under 5
minutes. Result: see `verification.json`, produced by running the script;
report the PASS count in the final summary rather than re-deriving it by
hand here.

## 5. Non-claims

- Nothing here proves or refutes JC2 or the RNS survivor's non-existence.
- The hostile control is not a counterexample to any conjecture: it is a
  genuine automorphism, used only to falsify the *unrestricted* transfer
  statement.
- Gaps 1/2 of route (a) are proved facts about the *gap*, not about whether
  (M1)/(M2) are true or false for the RNS shape specifically - that remains
  open.
- `finite computation != universal proof`: the checker verifies the stated
  lemma on explicit examples and the hostile control exactly; it does not
  and cannot certify (M1)/(M2)/(M3) one way or the other.
