# Independent review: A1 source-area residues (c4ddf3fa)

Reviewer: fresh instance (Sonnet worker), no prior authorship of this packet.
Base revision reviewed: `c4ddf3fadd5efce67cf9d5104198c138783e484b` (as pinned
by the proof). Target file:
`research/route-A-20260922/A1-source-area-moments-c4ddf3fa/proof.md`.

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.**

Both stated theorems (AM and SC) are correctly proved as written, with the
scope the authors themselves declare. The packet does **not** close A1 or
JC2, and does not claim to; it is an exact calibration/control result, and
that self-assessment is accurate.

## Scope of the PASS

- **Theorem AM** (source-area moments are exact / zero-residue for any
  actual polynomial Keller pair, on the generic smooth fibre of `P`, on any
  finite normalized cover): reconstructed independently by hand from the
  algebraic Poincaré-lemma argument. Fully general, unconditional, holds for
  every `(P,Q) in C[x,y]^2` with `Jac(P,Q)` a nonzero constant. This is an
  elementary fact (closed polynomial 1-forms on `A^2` are exact; exact
  differentials have zero residue at every point of any curve, ramified or
  not) and I verified the derivation of (3)-(4) line by line — see
  "Manual derivation" below.
- **Theorem SC** (the explicit `h,k` family: rational-mate identity,
  submersion, no polynomial mate of any degree): reconstructed and checked
  independently, including with a from-scratch oracle (`oracle_independent.py`,
  written by the reviewer, not adapted from the author's `check_exact.py`)
  on cases *not* in the author's test list, using a numerically disjoint
  method (mpmath high-precision root isolation + limit-form residue
  extraction, vs. the author's symbolic modular-inverse trick). All checks
  passed, including complex non-cyclotomic roots (e.g.
  `h=(z-2)(z+3)(z-5), k=4`).
- **Section 5** (link to the ST oversized-root residual): the one concrete,
  checkable claim here — `2(ka+1) > d` for all `k>=1` — is elementary and
  verified. The surrounding language ("normalized first polynomial", "root
  multiplicities") borrows vocabulary from W16/ST files this packet does not
  reprove; this section is explicitly non-load-bearing for AM/SC and the
  authors disclaim any new Keller exclusion or Keller map from it. Treated
  as context, not as part of the audited theorem.
- Applicability: confirmed the carrier is the actual `C[x,y]` plane, not a
  punctured/Laurent surrogate — `P=s*h(s^k t)` is a genuine two-variable
  polynomial with `s,t` playing the role of `x,y` directly (Section 3), and
  Theorem AM is stated for actual polynomial `Q in S`. No abstract carrier
  substitution found.
- Dependency closure: the packet cites W16-DEGREE-COVERAGE/02-result.md and
  A1-face-time-source-dd6f65e5 (ST) only for *contextual* framing in
  Section 5, not as logical inputs to AM or SC, whose proofs are
  self-contained. Both cited items already carry independent reviews on
  disk (`W16-DEGREE-COVERAGE/review-luna-20260922/review.md`:
  INDEPENDENT-PASS-WITH-SCOPE; `A1-face-time-source-dd6f65e5/review-a1-astra`,
  `review-adapter-astra`, `review-cas-astra`: PASS / PASS-WITH-SCOPE,
  conditional on ST). No author-only dependency is load-bearing for AM/SC.

## Manual derivation (independent of the author's write-up)

`d(alpha_n) = -P^n dx^dy` since `dW_n/dy = P^n` by definition. Using
`dP^dQ = kappa dx^dy`: `d(P^{n+1} dQ) = (n+1)P^n kappa dx^dy`, so
`d(beta_n) = -P^n dx^dy + P^n dx^dy = 0`. The elementary construction
`H0 = int A dx`, `g(y) = B - dH0/dy` (independent of `x` by closedness),
`H = H0 + int g dy` gives a genuine polynomial primitive on `A^2` — checked
this is exactly the standard argument, not merely asserted. Restricting
`beta_n = dH_n` to `P=T` and using `P^{n+1}|_{P=T} = T^{n+1}` (constant)
gives (4) exactly. A rational function's differential has residue 0 at
*every* point of any curve (Laurent expansion `f=sum a_i z^i` gives
`df = sum i a_i z^{i-1}dz`, whose `z^{-1}` coefficient is `0*a_0=0`) —
this is the fact underlying "pullback preserves exactness."

For SC: `Jac(P,z)=s^k h(z)` and `Jac(P,I(z)/P^k) = P^{-k}I'(z)Jac(P,z)
= P^{-k}h(z)^{k-1}s^k h(z) = P^{-k}s^k h(z)^k = 1` since `P^k=s^k h(z)^k` —
reproduced by hand, matches (5). `W_n(s,t)=s^{n-k}J_n(z)` reproduced by
direct substitution `w=s^k v` in the defining integral — matches (7).
Pulling back via `s=T/h(z)` and `ds/dz=-Th'(z)/h(z)^2` gives exactly (8) —
reproduced by hand and it matches independently. At `n=k-1` the residue at
a simple root `rho` of `h` is `-I(rho)`; the "otherwise `h|I`" argument is
correct (distinct simple roots + squarefreeness give divisibility by
`h^k`, contradicted by `deg I = a(k-1)+1 < ak = deg h^k` whenever `a>=2` —
verified this inequality is exactly `a>1`, i.e. `a>=2`, sharp).

## Independent oracle results

`python3 check_exact.py` (author's script) replays exactly as claimed:
SHA-256 `534c12cc...c0c8d57b` matches, 247 checks, PASS.

`oracle_independent.py` (this review, `review-sonnet/`): fresh symbolic
cases (`h=1+z^2+z^4,k=3`; `h=(z-2)(z+3)(z-5),k=4`; `h=2+z^5,k=2`) confirm
`Jac(P,Qrat)=1` via raw `sympy.diff` (no chain-rule shortcut) and the
degree bound; numeric cases (adding `h=1+z^3,k=5`) confirm all 15 root
residues against `-I(rho)` to `<1e-15` relative error via a disjoint
computational route (mpmath polyroots + limit-form residue, not the
author's symbolic modular inverse), and confirm at least one nonzero
residue per family — all PASS.

## What is NOT established (matches the paper's own disclaimers)

No polynomial second output, no actual Keller-map counterexample, no new
Keller-class exclusion, no closure of A1's remaining open geometry, and no
claim about non-generic fibres of `P=T`. Section 6's "no universal producer
is established here" is accurate. Nothing in this review upgrades that.

## First bad bridge

None found. No FAIL, no unproved hypothesis silently used as CONDITIONAL —
AM is unconditional and SC is a fully worked, self-contained example.
