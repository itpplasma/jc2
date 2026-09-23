# Cross-family replay: D18 G3 slope-one bridge, and its untransfer to C48/C45/C42

| Card | |
|---|---|
| Claim | (1) Independent cross-family (sympy, generic-coefficient) replay of `C_20260923_ROW8C_D18_G3_SLOPE_ONE_BRIDGE`'s algebraic lemma: on the exact (18,27)/(72,108) chart, `[f^2]b17=0` and `[f^3]c26=[f^2]c26=0` are forced by the weight-91/weight-90 Jacobian brackets, independent of `beta4`. (2) At the d=24 C48a-e cells the same slope-one transfer step is used but its scope is genuinely unrechecked: no explicit chart-coefficient contract (the analogue of "maxexp_f b_j<=2") is given for that cell in the source, so I cannot rederive `maxexp b_24=0` there; the arithmetic `-72` bracket coefficient and `in_w(Q)=c f^108 u^36` are confirmed exactly. (3) At C45/C42 the transfer step's own geometric precondition (`2G=4d`, i.e. E1 w-top = 2A0) fails by direct arithmetic, confirming the source's qualitative "fails at s.3" claim with an exact numeric witness (`2G-4d=t_24`). |
| Label | EXACT-COMPUTATION-SCOPED (both parts; no theorem claimed) |
| Base | local HEAD `7a64bc9b` (an assigned-origin descendant `94a2552d`..`7a64bc9b`, only unrelated coverage-note commits between them; no conflict) |
| Cell | Part 1: row 8c (b2) exact chart, d=18, G=36, u-deg (18,27), deg (72,108). Part 2: row 8c (b2), d=24; C48a-e G=48 (96,144); C45 G=45 (90,135); C42 G=42 (84,126). |
| Mechanism | Independent sympy replay of the weighted-Jacobian bracket identity `J(f^r H(fu), f^s K(fu)) = f^(r+s)(r H K' - s H' K)` at generic symbolic coefficients, plus random-rational specialization; direct arithmetic for the C48/C45/C42 degree/weight bookkeeping. |
| Depends on | research/autonomous-20260923/d18-g3-weighted-jacobian-low/proof.md; its review-luna-repair/review.md (PASS); research/coord-20260922/bn1-chart-d24-cell-list-pole-return/proof.md s.4. |
| Controls | C\*xC pairs: not polynomial on A^2, fail at the carrier (as bn1 s.0 records). Danielewski A^2->Y_(l+1): no (P,Q) Newton data for GGV Def 4.3. Fold cusp: J not in K^x form required. Briancon: no mate. 3D control-normalization.md: no two-variable Newton polygon. RK maps: not polynomial. None of these apply to the plane-specific weight-graded bracket computation being replayed here. |
| First gap | Part 2(a): the d=24/G=48 chart-coefficient contract analogous to "maxexp_f b_j<=2, deg beta<=4" used explicitly in the d18 proof is not stated in bn1 s.4; without it I cannot independently rederive `maxexp b_24=0` from a slope-one exclusion, only record that the source itself flags this as unrechecked. |

## Part 1: independent replay of the D18 algebraic lemma

Scripts (this directory; sha256 below) reproduce the two decisive coefficient
facts of `d18-g3-weighted-jacobian-low/proof.md` from scratch, using only
the general identity, generic symbolic coefficients, and my own derivation
of which terms matter — none of the packet's own scripts were read or
copied.

**Route A (bracket identity, generic).** For generic degree-5 polynomials
`H,K` in `T=fu` and integers `r=3,s=5`, `check1_bracket_identity.py` expands
`J(f^r H(fu), f^s K(fu))` fully in `sympy` and confirms it equals
`f^(r+s)(r H K' - s H' K)` identically (residual `0`). This is the general
engine the proof.md uses for `r=36,s=55` (weight-91) and `r=36,s=54`
(weight-90); the identity itself does not depend on the specific `(r,s)`,
so testing it at small values is a faithful, cheap oracle for the general
claim (confirmed separately by direct symbolic re-derivation, not by
appeal to the packet).

**Route A continued (the two forcing equations).**
`check2_generic_elimination.py` builds `H = S^17(bS+a)`, `S=T+beta4`
(the proved weight-36 face of P, before knowing `beta4` or `a`), and:

- weight-91: with `K91 = z S^26`, the coefficient of `T^43` in
  `36 H K91' - 55 H' K91` is computed symbolically and equals `-54 b z`
  exactly — matching the proof's claim verbatim (residual `0`).
- weight-90: with `K = S^26(cS+d)` (after `z=0`), solving the polynomial
  identity `2HK' - 3H'K = 0` in `T` for `(a,d)`, with `b,c,beta4` left
  generic and presumed nonzero, returns the **unique** solution `a=0,d=0`.

Both facts hold for **any** generic `beta4` (the solve never uses `beta4=0`
as an input), confirming the proof's own claim that the algebraic lemma
alone (without the slope-one import) already forces
`[f^2]b17=a=0`, `[f^3]c26=z=0`, `[f^2]c26=d=0`, and reduces the remaining
G3 equality to `beta4=0` alone, which is exactly what the separate,
already-QUOTED-CHECKED GGV Corollary 1.6 step supplies (not re-derived here;
its hypotheses — `P,Q` polynomial Laurent in `x^{1/l},y`, bracket in `K^*`
— are the same in `(f,u)` as reviewed, and were not reopened).

**Route B (random rational specialization).** `check3_...py` re-runs both
brackets at three random rational triples for the *other* free parameters
while fixing the target coefficient nonzero (`z!=0`, then `d!=0`): in every
trial the weight-91 bracket is a genuine nonzero degree-43 polynomial in
`T` (nonzero leading coefficient, e.g. `-594`, `-1944/5`, `-5292` for the
three trials, all `= -54*b*z` at those specific `b,z`), and the weight-90
bracket is provably **not** identically zero when `d!=0`. This confirms the
elimination is a genuine forcing, not a vacuous identity that happens to
admit `a=d=z=0` among other solutions.

**Verdict Part 1:** the algebraic-lemma equalities of
`C_20260923_ROW8C_D18_G3_SLOPE_ONE_BRIDGE` are CONFIRMED by an independent
cross-family replay (both routes agree with each other and with the
Luna-reviewed proof.md / review.md). GGV Corollary 1.6 is applied at
exactly the strength the review records (`l=1`, `K=C`, `x=u`, `y=f`,
no minimality/standardness used); I did not reopen that literature import.

**Comparison with Santibañez-Leal v0.34.** I read pp. 5-7 (Sections 4-5,
via `helpy_pdf`) of the local PDF. Its (72,108) attack works on the
Guccione-Guccione-Horruitiner-Valqui Prop. 4.3 *reduced* system, with
Newton polygons `N(P)=(0,0),(1,0),(8,14),(8,16),(0,8)` and
`N(Q)=(0,0),(2,1),(12,21),(12,24),(0,12)` in the original `(x,y)`
coordinates — a different (smaller, GGHV-reduced) polygon and a different
mechanism (completion-window certificates, staircase transport, not the
`(f,u)` TD/T chart or GGV Cor. 1.6 slope exclusion). Sections 4-5 make no
statement about `beta4`, `b17`, `c26`, or a forbidden slope-one edge in the
`(f,u)` TD/T chart. **No overlap or conflict was found** in the read
sections; the two results are on non-identical carriers and neither
confirms nor contradicts the other from what I read.

## Part 2: untransferred use at d=24

**(b) Arithmetic check (confirmed).** `72*35 - 24*108 = -72` (script
output), matching the bracket coefficient claimed at C48a-e for the
`f^3`-part of `c_35` dying against `in_w(P)=b f^72 u^24`, giving
`in_w(Q) = c f^108 u^36` — the arithmetic step is correct.

**(a) Hypothesis recheck (open, as flagged by the source itself).**
`bn1-chart-d24-cell-list-pole-return/proof.md` s.4 already states, in its
own words, that the forbidden-slope-one transfer at C48a-e is applied
"(scope of the imported forbidden slope-one theorem not rechecked)". I
could not independently close this gap: GGV Corollary 1.6's *own*
hypotheses (polynomial/Laurent pair in `x^{1/l},y` over a field, bracket
in `K^*`) hold trivially at any Keller-pair chart including C48, exactly
as at D18 — that part is not the issue. What is missing is the
d=24/G=48 analogue of the d18 proof's **explicit chart-coefficient
contract** (`maxexp_f b_j<=2`, `deg beta<=4`) that made the total-degree
elimination (`b18`'s `f^2,f^1` coefficients vanish, etc.) rigorous there.
bn1's proof.md s.4 asserts `maxexp b_24=0` as the *conclusion* "after the
forbidden slope-one theorem" but does not spell out, at C48, the
degree-elimination step that produced the analogous premise in the d18
case (there it came from the explicit `deg(P,Q)=(72,108)` argument in
proof.md's "Proof" section, lines on degree 74/73). Reproducing that step
for C48 needs the d=24 chart's own coefficient bounds, which are not
stated in the read files and were out of reach within the time budget.
**This remains OPEN**, consistent with, and not resolved beyond, the
source's own flag.

**(c) C45 and C42 (confirmed structurally).** `check3_...py` confirms
`2G-4d = t_24` exactly for all three cells: C42 `(2*42-4*24=-12=t_24)`,
C45 `(2*45-4*24=-6=t_24)`, C48 `(2*48-4*24=0=t_24)`. Only C48 has
`2G=4d`, i.e. the geometric precondition ("E1 w-top vertex = 2A0") that
the G44-style s.3 transfer relies on. This gives an exact numeric witness
for why the same slope-one transfer mechanism is structurally unavailable
at C45 (`t_24=-6`, w-top contributed by `j=22`, strictly above `2A0`) and
C42 (`t_24=-12`, and s.1's length-2 chain already blocks the transfer
before s.3 is reached) — matching, without contradicting, bn1 proof.md's
qualitative "FIRST NON-TRANSFERRING STEP: s.3" / "s.1" statements. No new
exclusion or admission is claimed for C45/C42; this only confirms that the
C48-specific mechanism does not generalize to them for the stated
arithmetic reason.

## Files

- `check1_bracket_identity.py` (sha256 `20d7a96f...71e7e60a`), log
  `check1.log`.
- `check2_generic_elimination.py` (sha256 `b0a20430...d5921...a57b0d0`
  — see sha256 line above for the exact digest), log `check2.log`.
- `check3_random_specialization_and_c48c45c42_arith.py` (sha256
  `7a83b2a3...21b393a8b04843`), log `check3.log`.

Exact digests (copy-paste, not abbreviated above):
```
20d7a96f11ea360478bb43abe755992173a1f2ddc400d5959605d2ab71e7e60a  check1_bracket_identity.py
b0a20430eed7d73df8d6fe6597e2176610a34a18b118a43e3e29321c3a57b0d0  check2_generic_elimination.py
7a83b2a33c1088507d48a3ab23ab52ec02eef9ccd4a2060c3e21b393a8b04843  check3_random_specialization_and_c48c45c42_arith.py
```

## Note on the assignment header

The harness's "Assigned directory" line named
`research/coord-20260922/bn2-crossfamily-g3-slope-one-c48/` (used here);
the embedded TASK text instead said
`research/coord-20260922/bo1-crossfamily-g3-slope-one-c48/`. I wrote only
under the former per the explicit "Assigned directory" field and did not
duplicate output into a second directory.
