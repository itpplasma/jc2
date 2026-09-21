# Independent review: SI-stein-trace Theorem T (chart trace identity)

22 September 2026. Fresh hostile reviewer (Fable/Claude, Opus 5), no prior
context. **REVIEW ONLY: no authoritative status is changed; no git commands
were run; the candidate was not edited.** Files written: this review,
`review_check_theorem_T.py` (reviewer oracle), `review-theorem-T-receipt.txt`.
Scratch: `/mnt/storage/claude-scratch/jc2/review-SI-stein-trace/`.

## Frozen inputs

HEAD at review: `4a07c2e39d85dc9a484c7df7f88e2e2e74c1c6f5` (`git rev-parse HEAD`).
The candidate directory is untracked at this HEAD (`git status`); the blob
ids below are `git hash-object` of the working-tree bytes (first 12 hex),
and the sha256 of the four packet files equal those listed in the
candidate's own `receipt.txt` section 4.

| blob | file |
|---|---|
| `540d2b58aed2` | SI-stein-trace/02-result.md (candidate; sha256 `5e0ef805...`) |
| `0ef4a1eb34cf` | SI-stein-trace/01-target-and-bridge.md (sha256 `1c4ab401...`) |
| `44e3ef71aa1e` | SI-stein-trace/README.md |
| `b984effeb839` | SI-stein-trace/receipt.txt |
| `777f571f55d9` | SI-stein-trace/linking_framing_check.py (sha256 `3e3ea7dc...`) |
| `08ea71d2cd0a` | SI-stein-trace/chart_trace_identity.py (sha256 `b7fccfcc...`) |
| `3263f78261b0` | R1-TUBE/rank-zero-source-ee44446a-astra/proof.md (Theorem S, ss.0-6 read) |
| `a93228260adf` | .../review-stein-trace-20260921/review.md (PASS-WITH-SCOPE at H1-H2) |
| `573706a21bfc` | R1-embedding-E-in-Y/02-result.md (Part A.1-A.7 read) |
| `fb0ee7cd5d8c` | .../review-fable-chart-normal-form-20260921.md (A.1-A.5 PASS-WITH-SCOPE, repairs R-a, R-b) |
| `dbd4723bc9a3` | docs/literature-statements.yaml (MPV17-STEIN-TRACE-TAU, OS03-TORUS-TAU-MIRROR) |
| `de4fa08a07b7` | docs/target.md |

Also read: `CLAUDE.md` (scope/review and computational-trust sections),
`docs/agent/research-workflow.md` section 6. Not read: BGV dossier, T123/05,
T123/07, torsion/30/35/42, SI-crossed-corridor (used by the candidate only
in its target-side Section 1 and residual Section 5).

## VERDICT per claim

**T1 (framing identity `n = w(beta_M) - q - e`): PASS.** Reconstructed
independently as the self-intersection of the generator `Sigma` of
`H_2(Y) = Z` normalised by `M.Sigma = 1` (an intrinsic invariant of `Y`, so
it is the same integer as Theorem S's framing without any core comparison);
the linking-number formula for two closed `q`-braids was derived and
confirmed by an independent crossing-count oracle on all seven candidate
cases plus five reviewer controls, sign-anchored by the zero section of
`O(-N_c)`.

**T2 (`n + |c_1.Sigma| = sl(beta_M) - 1`): PASS-WITH-SCOPE.** Correct for
`N_c >= q + 1` (equivalently `K_Y` effective), which holds for every Keller
normalisation (`N_c = q + e`, `e >= 1`); for a general sphere-like chart
with `N_c <= q` the identity reads `w - q - 1 + 2(q + 1 - N_c)`, so the
candidate's "ALL smooth sphere-like `Y`" scope is overstated by exactly this
clause.

**T3 (`<= 2 tau(K_cap) - 2`, hence MPV with slack `>= 2`): PASS-WITH-SCOPE.**
Valid for the knot `K_cap^c := closure(beta_M)` in the polydisc/round `S^3`
of the source, conditional on the two named standard imports (Bennequin's
`sl = w - q` for closed braids; Plamenevskaya's `sl <= 2 tau - 1`), which
are correctly stated; no Stein structure on the trace is used or needed.

**"K_cap^c is the attaching knot of Theorem S, so W_Y = X_n(K_cap^c) and
MPV can never fail for the actual trace" (2.2, 3.1, 3.2): PASS-WITH-SCOPE,
conditional on one UNLISTED import.** `n` and `c_1.Sigma` are intrinsic and
agree unconditionally, but the knot type of the normal circle is computed
by the candidate in the polydisc sphere and by Theorem S in the plumbing
sphere `partial N(B u Mbar)` of `V`; their equality is asserted, not argued
(Section 4 below gives the exact repair: link-at-infinity invariance under
good compactification, Durfee/Neumann).

**Re-reading of Theorem S (3.2): PASS-WITH-SCOPE.** With the import above,
Theorem S's contradiction is exactly "the end arithmetic (0.1) is not
chart-realisable" and the Floer input is identical; without it the
import-free part survives: (0.1) forces `w(beta_M) = q + 2g - 1 > 0`, hence
`y|_M = infinity`, and `tau(closure(beta_M)) >= g >= 1`.

**Section 1 (target link `K_inf` at special infinity): PASS-WITH-SCOPE.**
The characteristic exponents `[10,-1]` and `[6,-3]` were recomputed exactly;
the EN cabling formula is an unverified import as declared; two deep
coefficients printed by `chart_trace_identity.py` are truncation artefacts
(`c_{-8}` of the (4,10) member is exactly 0, not `-385/8`; `c_{-12}` of the
C/280 case is 0, not `-231/32768`), not load-bearing.

**Consequences (ii) route retired / (iii) Bridge B residual: PASS-WITH-SCOPE
as re-scoping, no proof content.** The universal producer "MPV fails at
special infinity" is refuted for every chart (given the import); the
surviving mechanism is an end-versus-chart incompatibility, and Bridge B's
description of the branched cover (index-`e` component, `mu - e` unbranched
sheets) is author-level and was not verified here.

## 1. Reconstruction of Theorem T

### 1.1 Same object? (protocol 1a)

Theorem S (ss.1-3) takes `W_Y = V \ int N(B)`, `Delta = Mbar n W_Y`, the
normal disk bundle `N_Delta = D^2_t x D^2_z`, `W_X = W_Y \ int N_Delta` (a
`B^4` by Lemma 1.1), and reads `W_Y = W_X u N_Delta` as one 2-handle with
core the normal disk `D^2_z`, attaching knot `K_cap^S = {t_0} x S^1_z` in
`partial W_X = partial N(B u Mbar)`, framing = product framing. The
candidate takes `W_X^c` = polydisc `{|x| <= R, |y| <= R'}` in the plane
coordinates of the chart, `N_Delta^c = pi({|c| <= T, |u| <= eps})`,
`eps^{-q} = R`, and `K_cap^c = partial D^c`, `D^c = pi({c = c_0, |u| <= eps})`.
Both `K_cap` are boundaries of small holomorphic normal disks of `M` at a
finite point; the framing is the product framing in both. The two
constructions agree in the following intrinsic sense, which I verified:

* `H_2(Y) = Z` (Thom isomorphism for the smooth curve `M` plus
  `H_1(A^2) = H_2(A^2) = 0`), and the class with `M.Sigma = 1` is the
  generator. Theorem S's `Sigma = F^S u D^S` and the candidate's
  `Sigma^c = F u D^c` both have `M.Sigma = 1` (one transverse positive
  point on the normal disk), hence are the SAME class and
  `n^S = Sigma.Sigma = n^c`, `<c_1(T_Y), Sigma^S> = <c_1, Sigma^c>`.
  So the comparison of Chern evaluations (protocol 1c) is valid: the two
  `Sigma`'s are not the same surface but the same class, which is all that
  the evaluation needs.
* `Sigma^c . Sigma^c = F . F' = lk(K_cap^c, K'_cap^c)` in `partial(polydisc)`
  with the boundary orientation of the complex orientation: `D^c` meets the
  polydisc only in `K_cap^c`, `D^c n D'^c = empty` and `pi` is injective on
  `N_Delta^c` for `eps` small (for `d != 0` the `mu_q`-translate of
  `(c_0, u)` has `c`-coordinate `~ b_k u^{-k} -> infinity` by
  separatedness), so the only intersections are the `F n F'` points in the
  ball; `F . F' = lk(partial F, partial F')` is standard and its sign is
  fixed by the positive Hopf link of the complex axes.

What is NOT shown by the candidate is that `K_cap^c` and `K_cap^S` have the
same KNOT TYPE in `S^3`: the two spheres `partial(polydisc)` and
`partial N(B u Mbar)` are different cores of `X = A^2`, and Theorem S's
Lemma 1.1 isotopy (through regular neighbourhoods along a common
resolution) is not shown to keep the punctured normal disk `Gamma`
transverse to the intermediate spheres. This is the only bridge that the
consequence "MPV holds for the ACTUAL trace `W_Y = X_n(K_cap^S)`" needs
beyond T1-T3 (Section 4). The candidate's sentence "`K_cap = partial Gamma`
is the attaching knot of Theorem S" (2.2) is a normal-circle statement, not
a knot-type statement.

### 1.2 Consistency with Theorem S's numbers (protocol 1a, chirality)

For `T(A,B)`, `2g - 2 = AB - A - B - 1`. Theorem S: `n + |c_1.Sigma| =
(1 - AB) + (2AB - A - B - 2) = AB - A - B - 1 = 2g - 2`; (4.2) is
`2g - 2 <= 2 tau(T(A,-B)) = -2g`. Candidate (T2): `sl(beta_M) = n + e =
AB - A - B = 2g - 1`, and (T3) reads `2g - 2 <= -2g - 2`, i.e. Theorem S's
(4.2) with the right side lowered by 2 (the "slack 2"); the candidate's
phrase "shifted by one" refers to `n + |c_1| = sl - 1`. Both are the same
Floer input `tau(T(A,-B)) = -g` (OS03). Checked for all coprime
`2 <= A < B <= 12` (`review_check_theorem_T.py` part 3): the classical
Bennequin bound `sl <= 2g(K) - 1` is met with EQUALITY by the (0.1) data,
so the classical bound alone does not obstruct; only the chirality-sensitive
`tau` bound does, exactly as Theorem S s.4 says. Chirality conventions are
consistent: the candidate's writhe sign is calibrated so that complex
intersection `+1` = positive rotation = positive crossing, under which the
link of `y^2 = x^3` is the closure of `sigma_1^3` (right trefoil,
`tau = +1`, `sl = 1 = 2 tau - 1`), so `sl = w - q` and Plamenevskaya's bound
are applied in the standard orientation; finite-`y|_M` charts give negative
braids (mirrors of algebraic knots), e.g. (2,5,w^2) gives `sigma_1^{-3}`,
`T(2,-3)`, `sl = -5` = the known maximal self-linking of the left trefoil.
The mirror mutation `y -> conj(y)` flips every sign in the candidate's
oracle (replayed). One harmless orientation remark the candidate omits:
`K_cap = partial D` with the complex orientation of `D` runs with
`arg u` increasing, i.e. `arg x` DEcreasing, so it is the REVERSE of the
positively transverse closed braid; `tau`, `g`, `w` and `Sigma.Sigma` are
reversal-invariant, so nothing changes.

### 1.3 Independent derivation of T1 (protocol 1b)

Let `K = {(t^q, Y(t)) : |t| = rho}`, `K' = {(t^q, Y'(t))}` with
`Y' - Y = (c_1 - c_0) t^{-N_c}`, on the face `{|x| = R} x D_y` of the
polydisc, which is an unknotted solid torus in `S^3` with axis
`{x = 0} x partial D_y`. In the annulus projection `(arg x, Re y)` with
height `Im y`, a crossing between a strand of `K` and a strand of `K'`
occurs exactly where `Re(Y(zeta^i t) - Y'(zeta^j t)) = 0`, two per full
rotation of the difference, all of one sign per rotation; summing over the
`q` difference curves `Y(s) - Y'(zeta^d s)`, `d = 0..q-1` (each closed
under `s -> zeta s` over one circuit of the closed curve),

    lk(K, K') = sum_{d=0}^{q-1} wind_{|s| = rho}(Y(s) - Y'(zeta^d s)),

and for `rho` large the winding of a Laurent polynomial is its top
exponent. `d = 0` gives `-N_c` exactly; `d != 0` gives `M_{0d}` (the top
exponent of `Y(s) - Y(zeta^d s)`, which is `> -N_c` because every `b_k`
has `k >= 1`, and exists by separatedness). The writhe of `beta_M` is the
same sum over `d != 0` (self-crossings, each unordered strand pair once).
Hence `n = -N_c + w(beta_M)`; with A.3 (`N_c = q + e`, Keller) this is (T1).
Sign anchor (protocol 1b "redo the calibration"): for `q = 1`, `beta = 0`,
`Y(1, N_c, 0)` is the total space of `O(-N_c)` over `P^1` (transition
`c = w^{N_c} y`), `M` is a fibre, `Sigma` the zero section with
`Sigma^2 = -N_c` (for `N_c = 1` the exceptional curve of a blowup); the
formula gives `-N_c + 0`. This anchors the sign without the Hopf link. The
Hopf calibration of the candidate (`lk` of the complex axes `= +1`) and its
rotation control (`y = 0` versus `y = 0.3 x^3`: `+3`) are the same
convention; my oracle reproduces them with the opposite raw sign of a
different projection and the same calibrated values.

### 1.4 Chern class (protocol 1c)

`dx ^ dy = -q u^{N_c - q - 1} du ^ dc` (A.3, reviewed) is a holomorphic
2-form on `Y` with divisor `(N_c - q - 1)M`; Keller gives
`N_c - q - 1 = e - 1 >= 0`, `K_Y = (e-1)M`, `c_1(T_Y) = -(e-1)[M]`,
`<c_1, Sigma> = -(e-1)(M.Sigma) = -(e-1)`. This is Theorem S (3.1)-(3.2)
verbatim, evaluated on the same class (1.1). The candidate's remark that
(T2) holds for "every smooth sphere-like `Y`" silently uses
`|N_c - q - 1| = N_c - q - 1`; see T2's scope. The parity check
`n - c_1.Sigma = w - q - 1 = 0 (mod 2)` for a braid closing to a knot is
correct (Wu formula consistency).

### 1.5 The Bennequin import and the boundary sphere (protocol 1d)

Exact statements used: (B1) Bennequin 1983: every transverse link in
`(S^3, xi_std)` is transversely isotopic to a closed braid, and a closed
`q`-braid in braid position has `sl = w - q`; (B2) Plamenevskaya, AGT 4
(2004): `sl(T) <= 2 tau(K) - 1` for every transverse `T` of type `K`.
The candidate declares both as unverified imports and states them
correctly (I did not re-read the papers; both are standard). The
load-bearing point in the protocol, "is `beta_M`'s closure transverse to
`xi_std`?", is a red herring: (T3) only needs SOME transverse
representative of the knot type `K_cap^c` with `sl = w(beta_M) - q`, and
the closed braid `beta_M` scaled into braid position (`y -> lambda y`, an
isotopy of knots preserving the braid word) is one. The sphere on which
Bennequin is applied is `partial W_X^c = partial(polydisc)`, radially
isotopic to the round sphere of `C^2` with the complex orientation, i.e.
the standard `(S^3, xi_std)` for every `m'`; the outgoing boundary
`partial W_Y = S^3_n(K_cap)` (a graph manifold at special infinity) never
enters. Theorem S's Seifert structure on `partial W_X` (two exceptional
fibres, `m' = 1`) is likewise not needed: the source sphere is the sphere
at infinity of the literal `A^2` in both. The transversality remark
"leading term `|t|^{2q}` dominates" is imprecise when `y|_M = infinity`
with top exponent `>= q` (then `|y|` dominates), but transversality of
`Gamma` to large star-shaped levels holds regardless, and it is not used
by the intrinsic argument of 1.1.

## 2. Applicability to Theorem S's setting

Theorem T's hypotheses (smooth `Y`, one prime `M = A^1`, the reviewed BGV
chart with repairs R-a/R-b, and `N_c = q + e` from Keller + residue degree
one) are contained in H1-H2; the reviewed chart applies at the evidence
class of its weakest ancestor (DERIVED smoothness of `Y`). Theorem T does
NOT contradict Theorem S's PASS-WITH-SCOPE: under H1-H2 both hold for the
same `Y`, and combining the intrinsic `n^S = n^c` with (0.1) gives
`w(beta_M) = q + AB - A - B = q + 2g - 1 >= q + 1`, hence (import-free)
`y|_M = infinity` and, by (B2), `tau(closure(beta_M)) >= g`; the reviewed
contradiction then needs `closure(beta_M) = K_cap^S = T(A,-B)`, i.e. the
knot-type identification of Section 4. Theorem T REFINES Theorem S: the
MPV inequality for the trace is implied by transverse-knot theory for the
cocore boundary (the structural reason for consequence (i)), so Theorem
S's contradiction is between the end-derived chirality/framing and the
chart, not a failure of a Stein inequality. This is a correct re-reading,
not a misreading, at the scope stated. No status change of
`C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION` is warranted; the
candidate's proposal "evidence dependency, not a change of status" is the
right level.

## 3. Computation replay and reviewer mutations (protocol 3)

Commands and outputs are in `review-theorem-T-receipt.txt`.

* `timeout 600 python3 linking_framing_check.py 2500`: exit 0, 5 s; Hopf
  raw `-1.00000` (sign factor `-1`), rotation `+3.0000`, seven cases PASS
  with the mirror values negated; identical to the candidate's receipt.
* `timeout 600 python3 chart_trace_identity.py`: exit 0; sections A-C
  byte-identical to `receipt.txt` (diff empty), D identical.
* `review_check_theorem_T.py` (new, independent implementation: signed
  crossing counting in the annulus projection, seam handled by
  parametrising the closed curve over `[0, 2 pi q)`, global sign anchored by
  `O(-1)`): all 12 cases PASS, `lk` and writhe exactly integers. Reviewer
  controls beyond the candidate's list:
  - `(1, 4, 0)`: `O(-4)` zero section, `lk = -4 = Sigma^2` (textbook anchor
    independent of the Hopf calibration);
  - `(2, 5, w^4)`: same `(q, e) = (2, 3)` as the candidate's `(2,5,w^2)` but
    `K_cap` = unknot, `n = -6` (not `-8`), `w = -1`: (T1) is sensitive to
    `beta`, not only to `(q, e)`; MPV holds with `-4 <= 0`;
  - `(2, 5, w^2 + w^3)` and `(3, 5, w + w^2)`: same `(q, e)` and same
    dominant term as the candidate's cases, same `n` (`-8`, `-13`);
  - exact Puiseux expansion at infinity by a convergent fixed point
    (`p(t) sigma^{n_1} = 1` verified symbolically): characteristic exponents
    `[10, -1]`, `[6, -3]` confirmed; the candidate script's `c_{-8}` (4,10)
    and `c_{-12}` (C/280) are truncation artefacts (exact values 0).
* Oracle artefact noted: with an even sample count divisible by 16 three
  pure-monomial cases returned half-integers because a sample landed on a
  crossing; an odd count fixes it. This is my script, not the candidate's.

## 4. First bad bridge with exact repair

**Bridge:** 02-result 2.2/3.1, "`K_cap = partial Gamma` is the attaching
knot of Theorem S ... so `K_cap` is the closure of `beta_M` in
`S^3 = partial W_X`", used to conclude "MPV ... can never be violated" for
the ACTUAL trace `W_Y = X_n(K_cap^S)`. The knot type of the normal circle of
`Mbar` is computed in `partial(polydisc)` (candidate) and in
`partial N(B u Mbar) subset V` (Theorem S); no argument identifies them.
Everything else in T1-T3 is intrinsic to `(Y, M)` or lives in the polydisc.

**Exact repair (citation-level, no new mathematics):** add the explicit
import "the link at infinity of an affine plane curve is independent of the
good neighbourhood: for an SNC compactification `V` of `A^2` in which the
closure of the curve meets the boundary divisor transversally at smooth
points, the curve's intersection with the boundary of a rounded plumbing
(rug-function) neighbourhood of the divisor is isotopic in `S^3` to its
intersection with a large round sphere" (Durfee, Neighborhoods of algebraic
sets, Trans. AMS 276 (1983), relative neighbourhood statement; Neumann,
Complex algebraic plane curves via their links at infinity, Invent. Math.
98 (1989), s.2). Apply it to the curve `Gamma_0 = {c = c_0}` in `Y`, whose
`u -> 0` place is a transverse intersection with `Mbar` at a smooth point
of `B u Mbar` (the normal disk), noting that the further blowups needed at
its other place (`u -> infinity`, `x -> 0`, `y -> infinity`) are away from
`Mbar`, so the `u -> 0` component of the link at infinity of `Gamma_0` is
the normal circle in both spheres. Alternatively, prove directly that the
Lemma 1.1 isotopy of cores can be chosen through spheres transverse to
`Gamma_0` near `Delta` (locally all are `{|u| = r_s(c)}`). Until one of
these is written, consequences 3.1 and the `T(A,-B)` clause of 3.2 are
conditional on it; T1, T2, T3 (for `closure(beta_M)`), and the import-free
part of 3.2 are not.

No other bad bridge was found. Non-load-bearing defects: the two
truncation artefacts in `chart_trace_identity.py` Section A; the
`Sigma~_i . Sigma~_j = -m_{ij}` sign in the cyclic-cover cross-check (2.3)
was not verified (its definition of `m_{ij}` is not given); the `D_n`
identification with `Y(n, n+1, w^n)` and its plumbing graph are asserted
(a magnitude check only); the "`{A,B} = {q, j_1}`" remark 3.2(ii) and the
multi-prime remark 3.3 are author-level and unreviewed.

## 5. Verdict on the candidate's consequences (protocol 4)

(i) "MPV17 can never fail on the chart side": TRUE at the scope of
Section 4, and the structural reason is not that the chart trace is
automatically Stein (no Stein structure is used) but that the triple
`(K_cap, n, c_1.Sigma)` of ANY smooth sphere-like `Y = A^2 u M` with
`K_Y` effective is realised by a holomorphic normal disk whose boundary is
(the reverse of) a transverse closed braid, and the relative adjunction
identity `n + |c_1.Sigma| = sl - 1` turns the transverse Bennequin bound
into MPV with slack 2. This is a genuine, reusable exact control: any
end-arithmetic producing `(n, e)` for a smooth one-prime `Y` must satisfy
`n + e = sl(beta_M) <= 2 tau(closure(beta_M)) - 1`, and `n + e >= 1` forces
`y|_M = infinity` and `w(beta_M) = n + q + e`.

(ii) "route retired for special infinity": correct as the retirement of the
universal producer "the Stein-trace inequality fails" (statement 4 of
01-target) for every chart and every `m'`; the mechanism survives only as
an incompatibility between source-end data and the chart, which at
`m' = 1` is (0.1) versus (T1)-(T3) and at `m' >= 2` is unformulated.

(iii) Bridge B as the residual: a correctly scoped re-statement with a
precise unknown (`n + e` from the actual `mu`-fold branched cover
`S^3_n(K_cap) -> S^3` over `C_{m', a_2}(T(r,s))`), not a theorem; its
branched-cover description was not verified here, and "no Seifert
transfer" at special infinity is the candidate's reading of T123/05/07
which I did not re-review.

## Exact scope boundary and non-claims

Reviewed and passing: T1 as an identity for the intersection form of a
smooth affine `Y = A^2 u M` with the reviewed chart (any `q >= 1`, `beta`
of arbitrary degree, `eps` small); T2 for `N_c >= q + 1` (all Keller
normalisations); T3 for the knot `closure(beta_M)` given (B1)-(B2); the
consistency of Theorem S's (0.1) numbers with (T2); the refinement
`n + |c_1| <= 2 tau - 2`; the replayed computations. Conditional on the
Section 4 import: identification with Theorem S's attaching knot,
consequences 3.1 and 3.2's `T(A,-B)` clause. Not reviewed: Section 1's
EN/Neumann framework beyond the two recomputed characteristic sequences;
the multi-prime remark; the `D_n` chart identification; the H1'-H2'
existence of the marked cap at special infinity (assumed by the candidate,
as by its assignment); any statement about singular `Y`, residue degree
`> 1`, or several primes. No Keller class is excluded by Theorem T; nothing
here is a JC2 statement, and no promotion is proposed.

## Reopening condition

Reopen if: (a) the Section 4 import is written or refuted (the latter would
separate `closure(beta_M)` from Theorem S's `K_cap^S`; then (i) would hold
only for the chart trace and Theorem S's contradiction would need its own
knot); (b) a chart with `N_c <= q` is shown to be a Keller normalisation
(impossible by A.3, but would void T2's scope); (c) any frozen blob above
changes in A.1-A.3, Theorem S ss.1-3, or 02-result ss.2-3; (d) an
independent reading of Plamenevskaya (2004) or Bennequin (1983) finds a
convention mismatch with the complex-orientation calibration (the
`T(2,-3)`, `sl = -5` and `O(-N_c)` anchors would then have to be
re-derived).
