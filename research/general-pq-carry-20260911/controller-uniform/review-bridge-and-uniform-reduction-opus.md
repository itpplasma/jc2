# Adversarial independent review

Target repository `/home/ert/proj/jc2`, branch `chris`, commit `d7aef41`
(read-only; no repository file was touched and no state-changing git command
was run).  The repository advanced concurrently to `6d20596` during this
review; `git diff d7aef41 6d20596` is **empty** on every file used here
(both reviewed notes, both checkers, and
`ggv-literal-chart-corner-theorem.md`, `active-gap-two-finite-source-model.md`,
`type-one-pole-exclusion-moving-chart.md`,
`unrestricted-minimal-source-front-end.md`,
`chart-polygon-consequences.md`), so the review applies unchanged at HEAD.  All artifacts of this review live in
`/tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-review-bridge/`.

Reviewed:

* **(A)** `research/general-pq-carry-20260911/bridge-lemma-b-greater-than-20.md`
  with `check_bridge_lemma_b_gt_20.py`
* **(B)** `research/general-pq-carry-20260911/uniform-chart-reduction-and-n5-witness.md`
  with `check_uniform_chart_reduction.py`

Independent oracle: `review_oracle.py` (this directory).  It imports nothing
from the supplied checkers and re-implements every algorithm from the
mathematical statement:

* root projections `[F^(j/m)]_+` are built from an explicit truncated
  binomial series in `u = 1/w` (the author's checker uses a Newton/Euler
  coefficient recurrence `((alpha+1)i-k)c_i g_{k-i}`);
* descent is tested by literally substituting `r = x y^3 - c y`, `w = 1/y`
  and demanding membership in `C[x,y]` (the author's checker tests
  divisibility of each weight slice by `(t+c)^ceil(h/2)`);
* the high-row solution space is obtained by brute-force linear algebra over
  Q in the full coefficient space of `G`, not by exhibiting `P_j`;
* all Jacobians are direct differentiations of fully expanded polynomials.

Reproduction of the supplied checkers on this machine (SymPy 1.14.0,
Python 3.14): `check_bridge_lemma_b_gt_20.py` -> `PASS: 232 exact assertions`
(0.6 s); `check_uniform_chart_reduction.py` -> `PASS: 545 exact checks` (43 s).
Both counts match the notes.

GGV source used: the local TeX at
`.../scratchpad/gpt-LA/ggv-v3.tex` (arXiv:1401.1784v3).  Theorem numbering in
that file is offset by one from a naive `\section` count because the
Introduction is starred; with that offset the repository's citations land
exactly: Prop. 4.7 at TeX line 1665, Prop. 5.20 at 2997, Cor. 5.21 at 3058,
Thm. 7.11 at 4653, Cor. 7.12 at 4775, Cor. 7.13 at 4831.  **All GGV
citations in both notes are accurate as to number, statement and page.**

---

## Part (A): the bridge lemma `B > 20`

### A.0 What the note claims

> If for every coprime `(m,n)`, `n > m >= 2`, the exact literal `d = 4` chart
> system is empty, then GGV's `B` is not 16, hence `B > 20`.

together with (i) an audit that degree-sum minimality is used in
`unrestricted-minimal-source-front-end.md` in exactly four places, and (ii)
the assertion that a GGV degree-**gcd**-minimal `B = 16` pair supplies every
input of the chart system, with descent coming from the minimality-free
integrality theorem (`g = 1`) and the Type I pole exclusion (`g = 2`).

### A.1 Claim: GGV's "minimal pair" is gcd-minimality, not degree-sum minimality — **PASS**

Verified verbatim in the TeX (section 4 preamble, TeX line 1473):
`B := min gcd(v_{1,1}(P), v_{1,1}(Q))` over counterexamples and *"A minimal
pair is a counterexample `(P,Q)` to JC such that `B = gcd(v11(P), v11(Q))`."*
`v_{1,1}` is the total degree for plane polynomials, so GGV-minimality is
exactly "attains the minimum degree gcd", which is automatic for a pair
realising `B`.  The note's central distinction is therefore correct, and so is
its blacklisting of the weaker inference (A.9 below).

### A.2 Claim: the audit of degree-sum-minimality uses in the front end is complete — **PASS for that file, FAIL as an audit of the bridge's dependency set**

Grepping and reading `unrestricted-minimal-source-front-end.md` end to end,
degree-sum minimality is invoked at exactly the four places the note lists:
lines 9/75 (choice of the minimiser), 93–94 (`deg P | deg Q` excluded by the
target shear), 173 (`u = 1, v >= 2` excluded by the source automorphism), and
369–372 (the section 8 summary).  Sections 4–6 (primitive multiplicities,
rectangle, arbitrary-gcd alignment, signed strip, depression, marked descent)
contain no further use; line 214 says so explicitly and the text bears it out.

However, the bridge's own argument does **not** run inside that one file.  Its
descent step imports `universal-finite-contact-active-gcd.md`,
`all-polar-window-and-effective-root.md`, `g2-delta2-higher-root-reduction.md`,
`integral-characteristic-magnus-contact.md`,
`logarithmic-root-trace-primitive-elimination.md` and
`horizontal-corner-comparison.md`.  None of these is audited in the note.  I
grepped all of them: only `g2-delta2-higher-root-reduction.md` uses global
degree-sum minimality, and only in its §5 immersed reduction (line 205),
which the bridge correctly declares unused.  So the *conclusion* survives, but
the note's phrase "audit of minimality uses" over-states what was audited.

**Repair.** Extend the audit table with one row per imported note, stating
where in each the hypothesis "globally degree-sum-minimal counterexample"
appears in the ESTABLISHED block but is not used by the proof
(`g2-delta2-higher-root-reduction.md` line 14 vs. line 205 is the only real
case).

### A.3 Claim: GGV Props. 4.7 + 5.20 supply "coprime `1<m<n`, ordinary degrees `(16m,16n)`, the rectangle corner `(4m,12m)`, monic top forms and the full polygon data" — **FAIL (over-attribution); the substance is supplied by Cor. 5.21 + Thm. 7.11 + Cor. 7.13, which the note does cite later**

Read literally, this is false.  Prop. 4.7 produces an `(m,n)`-pair with the two
strict successor inequalities; Prop. 5.20 makes it *standard* and preserves
`v_{1,1}`, `en_{1,0}` and the successors (and stays in `Aut(L)` when
`P,Q in L`).  Neither yields `A_0 = (4,12)`, the corner `(4m,12m)`, the faces,
or `Dir(P)`.  Those come from Prop. 6.1(9) + Thm. 7.11 (which forces
`v_{1,1}(A_0) > 20` or `A_0 = (4,12)`, `(rho,sigma) = (4,-1)`, `gamma = 3`),
assembled in Cor. 5.21 and Cor. 7.13.  The note's body does say "or directly
Corollary 7.13" and "Equivalently Corollary 7.13 already supplies the two
faces", so this is a citation defect, not a logical one.

**Repair.** In the header paragraph and in the audit table replace
"Propositions 4.7 and 5.20" by "Corollary 5.21 (built from Props. 3.7, 4.7,
5.20) together with Theorem 7.11 and Corollary 7.13".

### A.4 Claim: the GGV `B = 16` polygon supplies rectangle, monic top forms, unique signed-strip endpoint and `[x^p y^{3p-1}]P = 0` — **PASS (and the note under-claims)**

GGV Cor. 7.13 gives `Dir(P) = Dir(Q) = {(4,-1),(-2,1),(-1,0),(0,-1)}`,
`st_{4,-1}(P) = (m,0)`, `en_{4,-1}(P) = (4m,12m)`, `en_{-2,1}(P) = (0,4m)` and
`P(0,0) != 0`, i.e. `H(P) = conv{(0,0),(m,0),(4m,12m),(0,4m)}`.  Oracle section
`[A1]` enumerates every lattice point of that polygon for `m = 2..13` and
confirms, with `p := 4m`:

| consequence | status |
|---|---|
| `Supp(P) subset [0,4m] x [0,12m]`, corner `(p,3p)` present | PASS |
| `max(i+j) = 16m` attained only at `(4m,12m)`, so `ell_{1,1}(P)` is the **monomial** `(x y^3)^p`, i.e. `(alpha,beta) = (1,3)` | PASS |
| `max(j-i) = 8m` attained only at `(4m,12m)`: the **unique signed-strip endpoint** | PASS |
| `i = 4m` occurs only at `j = 12m`, so `[x^p]P = lambda_P y^{3p}` and hence `[x^p y^{3p-1}]P = 0` | PASS |
| `j = 12m` occurs only at `i = 4m`, so `[y^{3p}]P = lambda_P x^p` (the aligned top-`y` row / pure highest-`x` face) | PASS |
| **no support point at all has `j = 12m-1`**, so `[y^{n-1}]P = 0` identically and `kappa0 = 0` **without** the residue theorem | PASS |

The last row is stronger than what the note claims and is worth recording: the
front end obtains `kappa0 = 0` from the separately audited actual-source
residue theorem, whereas for a GGV `B = 16` pair it is a one-line consequence
of the polygon.  Equivalently (oracle `[A3]`) the unique strip endpoint gives
`Ahat(0,w) = w^{3p}` directly, i.e. `ord_x y_i > -1` — exactly the
"monomial endpoint / attachment" hypothesis that
`universal-finite-contact-active-gcd.md` takes as ESTABLISHED.

The note's alternative justification of the unique strip endpoint through
"Proposition 4.7's strict successor inequalities, preserved by Proposition
5.20" is also correct: `(-1,1) < Succ_P(1,0)` says `(-1,1) notin Dir(P)` and
that `en_{1,0}(P)` is the unique maximiser of `j - i`.

### A.5 Claim: "`[x^p y^{3p-1}]P = 0` is obtained by a constant `y`-translation" — **FAIL as stated; harmless because the second clause is the operative one**

A constant `y`-translation `y -> y + s` *raises* `v_{4,-1}`: it creates
`x^{4m} y^{12m-1}` with `v_{4,-1} = 4m+1 > 4m`, destroying the `(4,-1)` face
and the corner data `A_0 = (4,12)` that the corner theorem and the chart
system both need.  So this operation must **not** be applied after Cor. 7.13
(or after `ggv-literal-chart-corner-theorem.md` step 3).  The note's own second
clause — "after the full GGV face it is automatic because `[x^p]P = y^{3p}`" —
is correct and is what A.4 confirms; the corner theorem's step 4 likewise
concludes `tau = 0`.  Checker prediction P4 (`check_bridge_lemma_b_gt_20.py`)
verifies the arithmetic of an operation the bridge does not need.

**Repair.** Delete the `y`-translation clause from the audit table row, or
restrict it explicitly to the stage *before* the `(4,-1)` face is read off.

### A.6 Claim: the literal-chart corner theorem uses no degree-sum minimality — **PASS**

`ggv-literal-chart-corner-theorem.md`'s "direct regular-corner theorem" has
hypotheses "actual polynomial Keller pair in the literal `(1,3)` rectangle,
`p = 4m`, `q = 4n`, `gcd(m,n) = 1`, `m,n > 1`, monic top forms, and
`[x^p y^{3p-1}]P = 0`", all of which A.4 supplies, and its proof (steps 1–4)
uses only Prop. 5.20, Prop. 6.1(2)–(4),(9), Thm. 7.11 and Prop. 6.4.  The one
subsection that does use minimality ("The initial automorphism is affine in
the minimal case") uses **gcd**-minimality via `B = aM + bN >= a + b >= B`,
and is a commentary on tracking Prop. 4.7, not an input of the theorem.

### A.7 Claim: descent for `g = 1` from the integrality theorem, minimality-free — **PASS**

`active-gap-two-finite-source-model.md` §§1–3 contains no occurrence of
"minimal".  Its hypotheses are the chart hypotheses of
`universal-finite-contact-active-gcd.md` §§1–5 plus `g*Delta = 2`; with
`Delta = beta - alpha = 2` this is `g = 1`.  The extra restriction `g < d` is
used only for the *strictness* of the projection drop (§3, "Here `g<d`, so
`p_star>=2` and this is a strict source projection reduction"), not for
integrality.

The step from integrality to descent is clean and I verified its two
ingredients (oracle `[A5]`): `x = c w^2 + r w^3 in C[r,w]`, so
`C[x,R] = C[x,r] subset C[r,w]`; `C[r,w]` is a polynomial ring, hence
integrally closed; and the chart is birational, so `P in C(r,w)`.  Therefore
"`P,Q` integral over `C[x,R]`" already forces `P,Q in C[r,w]`.

### A.8 Claim: descent for `g = 2` from the Type I pole exclusion, minimality-free — **PASS, with an evidence-class caveat**

`type-one-pole-exclusion-moving-chart.md` contains no occurrence of "minimal";
its inputs are the Type I root form (`g2-delta2-higher-root-reduction.md` §4),
the banked pole-equivalence and valuation-ratio theorems
(`all-polar-window-and-effective-root.md` §§2–4, which also contains no
"minimal"), the pure `x`-leading edge `[x^p]P = y^{3p}` (automatic here by
A.4), and the Keller determinant.  `g2-delta2-higher-root-reduction.md` §5
then derives `F,G in C[r,w]` from `a = 0` plus integrality plus normality —
exactly the argument of A.7 — and uses global minimality only afterwards, in
the immersed Keller reduction (line 205), which the bridge correctly excludes.

Caveat: the header of the Type I note is "AUTHOR PROOF / Astra one-shot,
self-reviewed; controller arithmetic check PASS; independent Astra-max audit
PASS".  The bridge's conclusion inherits that evidence class for the `g = 2`
half, which the note does not say.

### A.9 Claim: the weaker inference "the degree-sum minimiser has gcd != 16, therefore `B != 16`" is invalid — **PASS**

Correct, and this is the most valuable observation in the note.  `B` is a
minimum over a different index set; nothing forces the degree-sum minimiser to
realise it, and the repository's own reductions (the immersed quotient) are
not proved to preserve degree gcd 16.

### A.10 Claim: "the only other `B = 16` sector is `g = 2` Type I" — **FAIL (unproved premise inside the note; true, but only by results the note neither states nor cites)**

This is the one place where the note asserts coverage it does not establish.
The descent step is a case split on the *actual active gcd* `g`, and the note
simply names two cases.  Exhaustiveness needs three further facts:

1. `g | d` (the leading Magnus mode `r = q` is active, so `g | q`, and `g | p`
   by definition) and `1 <= g < d`
   (`universal-finite-contact-active-gcd.md` §6, equation (13)), whence
   `g in {1,2}` because `d = gcd(4m,4n) = 4` (oracle `[A1]`);
2. at `g = 2`, `Delta = 2` the only shapes are `(alpha,beta) = (1,3)` Type I
   and `(3,5)` Type II (`g2-delta2-higher-root-reduction.md` §2), and Type II
   is excluded here because GGV forces `alpha = 1, beta = 3` (A.4);
3. at `g = 1` the surviving `d = 4` leading stratum is the triple-root cubic
   (the corner theorem's "Consequence for the fourteen leading strata").

Fact 1 rests on a **QUOTED/CHECKED external theorem** (Makar-Limanov, *On the
Newton polyhedron of a Jacobian pair*, Izv. Math. 85:3 (2021), §§7.2, 8) reached
through a repository bridge.  The bridge lemma's own theorem statement lists
its quoted inputs as "GGV `B=16 or B>20`, Propositions 4.7 and 5.20, and
Theorem 7.11 / Corollary 7.13" — the Makar-Limanov exclusion is missing, yet
without it `g = 4` is not ruled out and there is **no** proved descent route.
The repository knows this: `chris-wave-handoff-20260913.md` §3a states
*"The cubic chart at d=4 (GGV's B=16) has ... `g in {1,2}` ... so `B=16` is
covered by the cubic model plus the `g=2` Type I family"*, and
`gcd16-corner-normalization-and-controls.md` calls the coverage of every
gcd-16 pair "an additional obligation".

**This is the first materially incomplete step of (A).**  It is a missing
premise, not a false one: I could not find any way for the omitted facts to
fail, and they are minimality-free.  **Exact repair:** insert, immediately
before "The only non-formal bridge is polynomial descent", the paragraph

> *Active-gcd sector.* For the GGV pair `d = gcd(p,q) = gcd(4m,4n) = 4`.  The
> actual active gcd satisfies `g | p` by definition and `g | q` because the
> leading Magnus mode `r = q` is active, so `g | d`; and `g < d` by
> `universal-finite-contact-active-gcd.md` §6 (13), which invokes the
> QUOTED/CHECKED Makar-Limanov two-characteristic-pair theorem through the
> polynomial-key bridge.  Hence `g in {1,2}`.  With `Delta = beta - alpha = 2`
> this is `g*Delta = 2` (the cubic model) or `g*Delta = 4` with
> `(alpha,beta) = (1,3)`, i.e. Type I — Type II is `(3,5)` and is excluded by
> `ell_{1,1}(P) = (x y^3)^{4m}`.

and add "the Makar-Limanov two-characteristic-pair theorem as consumed in
`universal-finite-contact-active-gcd.md` §6" and "the Type I pole exclusion at
its AUTHOR-PROOF evidence class" to the theorem's assumption list.

### A.11 The chart-exclusion theorem's hypothesis list — **PASS (no hidden gap found)**

Conditions 1–4 do not separately demand monicity of `F` in `r`; that is not a
gap, since `F^top = H^m = r^m(r - lambda_0 w)^{3m}` has `w^0`-part `r^{4m}`,
so `[r^p w^0]F = 1` follows.  Oracle `[A5]` also shows that this forces the
second GGV face: the unique weight-`4m` slice `r^{4m}` descends to
`(y(x y^2 - c))^{4m}`, i.e. GGV (7.25) with `lambda_1 = c`.  Conversely GGV's
(7.25) pins the chart parameter `c` — worth stating in the note, because the
chart certificates quantify over `c != 0`.

The normalisation `c = lambda_0 = 1` is legitimate: `a_s^2 = c*lambda_0`,
`b_s = a_s/lambda_0` gives `a_s b_s = c` and `lambda_0 b_s / a_s = 1`, and
`H -> a_s^4 R(R-W)^3` (oracle `[A2]`), with the new scalar
`kappa a_s^{1-4m-4n} b_s^2 != 0`.

### A.12 Arithmetic of the supplied checker — **PASS (but it is bookkeeping only)**

All 232 assertions reproduce and each is independently correct:
`gcd(16m,16n) = 16`; `J_{x,y}(r,w) = -y` so `J_{r,w}(F,G) = -kappa w`; the four
descent-generator images `r, rw, w(c+rw), w^2(c+rw)`; the polygon functional
values `(0,-m,8m,4m)` with a unique maximum; the depression binomial identity.
The note says so itself: "the universal bridge is the source audit and proof
above, not finite computation".  The checker tests nothing about descent, the
active gcd, or the corner theorem.

### (A) — overall verdict

**CONDITIONAL PASS.**  The mathematical core is sound: emptiness of the exact
literal `d = 4` chart systems for all coprime `(m,n)` does yield `B != 16`,
hence `B > 20`, via a GGV *degree-gcd*-minimal representative, and the
existential form of GGV Cor. 7.13 makes universal coverage unnecessary.  I
verified independently that the GGV `B = 16` polygon supplies every *chart*
input (rectangle, monomial `(1,1)`-top form, unique signed-strip endpoint,
`[x^p]P = y^{3p}`, `kappa0 = 0`, both `(4,-1)` and `(-2,1)` faces, and
`ord_x y_i > -1`), and that the two descent routes are free of degree-sum
minimality.

Three defects must be fixed before promotion:

1. **A.10 (material).** The note assumes without statement or citation that
   `g in {1,2}` and that Type II does not occur.  Add the active-gcd paragraph
   above and add the Makar-Limanov theorem to the hypothesis list.  Until then
   the note's theorem is not self-contained and its evidence class is
   QUOTED/CHECKED + AUTHOR PROOF, not "GGV + universal emptiness".
2. **A.3 (citation).** Re-attribute the normalisation to Cor. 5.21 +
   Thm. 7.11 + Cor. 7.13.
3. **A.5 (wording).** Remove the `y`-translation route for
   `[x^p y^{3p-1}] P = 0`; it invalidates the `(4,-1)` face if actually used.

Scope reminder that the note respects and that must survive promotion: the
theorem is **conditional** on a universal emptiness statement that is proved
only for `(2,3)`, `(2,5)`, `(2,7)`.  It proves nothing about JC2.

---

## Part (B): the uniform chart reduction and the `n = 5` witness

The note is explicitly a *negative* result with durable positive by-products.
I attacked both halves.  Nothing in it is false; the substantive risk was that
the "uniform reduction for arbitrary `m`" would turn out to be an extrapolation
from `m = 2, 3`.  It is not: the proof is genuine, and I reconstruct it below
because "for arbitrary `m`" cannot be settled by examples.

### B.1 Claim: for arbitrary `m`, every root projection `P_j = [F^(j/m)]_+` is polynomial in `(r,w)`, lies in the descent ring, has total degree `4j`, top form `H^j` and top `w`-row `(-r)^j` — **PASS (proof independently reconstructed and found valid)**

First I re-derived the descent condition from scratch, without using the note.
With `t = rw`, a weight `-h` slice of `F` is `w^h phi_h(t)`, whose literal
image is `y^{-h} phi_h(x y^2 - c)`; expanding in `u = x y^2` this lies in
`C[x,y]` iff `phi_h^{(i)}(-c) = 0` for `i < ceil(h/2)`, i.e. iff
`(t+c)^{ceil(h/2)} | phi_h`.  Different `h` cannot interfere because
`h = 2 deg_x - deg_y` on monomials.  So the note's (D) and the author checker's
`descent()` are the correct condition.  (My oracle does not use this at all —
it substitutes and tests membership in `C[x,y]` directly.)

The lemma's proof then goes through, and I verified every step:

* total degree `<= 4m` and `deg_w F = 3m` give `deg_t phi_h <= min(2m - ceil(h/2), 3m-h)`;
  with `(t+c)^{ceil(h/2)} | phi_h` this forces `phi_h = 0` for `h > 2m`, so the
  minimal weight of `F` is `-2m` and `Ftilde(r,t) = r^{2m} F(r,t/r)` is a
  polynomial;
* `f_0(t) = (-1)^m t^{2m} (t+1)^m`, an exact `m`-th power, with
  `deg_t f_k <= 3m - k/2`, **strictly** below `3m` for `k >= 1`;
* `t^{max(0,2m-k)} (t+1)^{max(0,m-floor(k/2))} | f_k`, using subadditivity
  `sum floor(k_i/2) <= floor(k/2)`;
* in the `r`-adic expansion `Ftilde^{j/m} = sum_k r^k q_k(t)`, a term with `s`
  factors `f_{k_1}..f_{k_s}` and `f_0^{j/m-s}` has `t`-order `>= 2j-k`, pole
  order `<= 0` at `t = 0` and at `t = -1` when `k <= 2j` (so `q_k in C[t]` there),
  and `deg_t q_k <= 3j - k/2` always.

The last bound is the crux, and it settles the exchange of expansions that the
note flags in its self-audit: for a **fixed** `t`-degree `l`, only the finitely
many `k <= 2(3j-l)` can contribute, so each coefficient `c_l(r)` of
`Q_j = [Ftilde^{j/m}]_{+,t}` is a *polynomial* in `r` of degree `<= 6j-2l`, not
merely a power series.  Then `t^{2j-k} | q_k` for `k <= 2j` gives
`k + l >= 2j` on every monomial `r^k t^l` of `Q_j`, so
`P_j(r,w) = r^{-2j} Q_j(r, rw)` has no negative power of `r`; and the weight
`-h` slice of `P_j` is `q_{2j-h}`, divisible by `(t+1)^{j - floor((2j-h)/2)} = (t+1)^{ceil(h/2)}`,
which is exactly (D).  **The lemma is correct as stated.**

Oracle `[B1]` confirms the conclusion on the fully generic seven-parameter
`m = 2` family `A^2 + B` (with the constrained remainder `B = U + K w + r W w^2`,
`K = W(0) + r V`), on the `n = 5` witness input, on two `m = 3` inputs (one of
them `A^3 + tau w^5 (1+rw)^3`, which is *not* presented as `A^3` plus a small
remainder), and on an `m = 4` input, for `j` up to 7: polynomiality, `deg = 4j`,
`deg_w = 3j`, top form `H^j`, top row `(-r)^j`, and descent by literal
substitution — all PASS.

By-products I checked by hand and confirm: the `m = 2` remainder really is
`B = U + K w + r W w^2` with `K(0) = W(0)` (this *is* the `h = 1` descent
condition) and `deg(U,V,W) <= (7,5,4)`, giving `7 + 19 = 26` retained
coefficients; the `m = 3` count `7 + 19 + 31 = 57` is likewise right.

### B.2 Claim: every high-row solution is `G = P_n + sum_{j<n} lambda_j P_j` — **PASS**

The written proof is correct.  Independently: for `g` a difference of two
solutions with highest nonzero `w`-row `k`, the `w^{3m+k-1}` row of `J(F,g)` is
`m(-r)^m/r (k g_k - 3 r g_k')` (oracle `[B5]`, symbolic in `m` and `k`); its
kernel is `C r^{k/3}`, polynomial exactly when `3 | k`; subtract the
corresponding multiple of `P_{k/3}` (which lies in the prescribed support since
`k/3 <= n`) and descend; at `k = 0` the equation is `g_0' = 0`.

Brute-force confirmation, oracle `[B4]`: building the linear map
`G -> (rows s >= 3m-1 of J(F,G))` column by column on the *entire* admissible
coefficient space and taking the rank modulo `2^31-1` (rank mod p `<=` rank over
Q, so the computed nullity is an upper bound for the true one, while the `n+1`
explicit solutions give a lower bound, pinning it exactly):

| `(m,n)` | ambient dim | solution dim | predicted `n+1` |
|---|---|---|---|
| (2,3) | 85 | 4 | 4 |
| (2,5) | 216 | 6 | 6 |
| (2,7) | 407 | 8 | 8 |
| (3,4) | 143 | 5 | 5 |
| (3,5) | 216 | 6 | 6 |

with `P_0..P_n` verified to lie in the support and to annihilate every high
row.  No extra solution exists and no kernel constant is lost.

### B.3 Claim: the residual rows are exactly `w^0 .. w^{3m-2}` — **PASS**

Independent derivation: with `S = sum lambda_j F^{j/m}`, `J(F,S) = 0` formally,
so `J(F,G) = -J(F,T)` with `T = S - G = sum_{l>=1} t_l w^{-l}`.  Expanding
`F_r T_w - F_w T_r` gives
`[w^s] J(F,G) = sum_{i=s+2}^{3m} ((i-s-1) f_i' t_{i-s-1} + i f_i t_{i-s-1}')`,
which is the note's (R) verbatim; the index constraints `1 <= i-s-1` and
`i <= 3m` give exactly `0 <= s <= 3m-2`, i.e. `3m-1` rows, and identically zero
above.  Oracle `[B3]` confirms both halves (rows `>= 3m-1` vanish, and (R)
reproduces rows `0..3m-2` exactly) for `(m,n) = (2,3), (2,5), (2,7), (3,4),
(3,5), (4,5)` using my own tail coefficients.  The claim "this is not an
arbitrary truncation" is justified.

### B.4 Claim: the rational Euler recursion has resonances exactly at tail indices `3,6,...,3m-3` — **PASS**

Two independent confirmations (oracle `[B5]`):

* the homogeneous row operator is `k g_k - 3 r g_k'`, whose kernel `C r^{k/3}`
  is polynomial exactly when `3 | k`;
* `F^{-j/m}` has leading negative-tail index exactly `3j`, so the `m-1` free
  constants `nu_1..nu_{m-1}` of (E) enter at tail indices `3,6,...,3(m-1) = 3m-3`.
  Computed leading indices: `m = 2 -> [3]`, `m = 3 -> [3,6]`, `m = 4 -> [3,6,9]`,
  matching the prediction exactly.

The realisability claim is also confirmed (oracle `[B7]`): `F = A^3 + b`,
`G = A^4 + (4/3) b A` has full support, top forms, descent and `J = 0` for
every `b`, with `t_3 = 0` and `t_6 = 2b^2/(9r^2) != 0` — so the index-6 kernel
genuinely cannot be killed by a polynomial-Euler argument, exactly as the note
says.

### B.5 Claim: the forced coefficients `q_m`, `h_m` of (E), and (E2) for `m = 2` — **PASS**

Oracle `[B6]`: `h_m = (15m-9)r/5 + (2m-1)a/2 - (m-1)/r` solves
`3 r h' + 2 h = (3m-2) A_2' + (1-m) A_2/r` **symbolically in `m`**, and the
displayed row-1 and row-0 identities hold for `m = 2..6`.  Oracle `[B10]`
recomputes the `m = 2` tails of `F^{-1/2}` at six free symbols and confirms
every term of (E2): `t_3 = c_0/r`, `t_4 = c_0 A_2/r^2 - kappa/(2r)`,
`t_5 = c_0(A_1/r^2 + A_2^2/r^3) + kappa(-21/10 - 3a/(4r) + 1/(2r^2))`.

### B.6 Claim: the closed forms for `P_3, P_5, P_7` and the quotient identities — **PASS**

Oracle `[B12]`, at six free coefficient symbols `a2,a1,a0,W,K,U`: my binomial
projection reproduces `P_1 = A`, `P_3 = A^3+(3/2)AB+(3/8)C`,
`P_5 = A^5+(5/2)A^3B+(15/8)AB^2+(5/16)Q_3`,
`P_7 = A^7+(7/2)A^5B+(35/8)A^3B^2+(35/16)AB^3+(35/128)Q_4-(7/256)Q_5`, and
`Sigma = B^2 - AC`, `C = [B^2/A]_+`, `Q_3 = [B^3/A]_+`, `Q_4 = [B^4/A]_+`,
`Q_5 = [B^5/A^3]_+` by polynomial division.

### B.7 Claim: the exact `n = 5` witness — **PASS in every detail**

`A = r(r-w)^3-(w-r)^2`, `B = r(w-r)+1/3`, `F = A^2+B`,
`G = P_5 - (5/24) A`.  Oracle `[B2]`, all by direct differentiation with my own
projection:

* `P_1 = [F^{1/2}]_+ = A`, and `P_5 - (5/24)A` equals the note's closed form
  `A^5+(5/2)A^3B+(15/8)AB^2-(5/16)r^2-(5/24)A`;
* `F`: total degree `8 = 4m`, `deg_w = 6 = 3m`, top form `H^2`, top row `r^2`;
* `G`: total degree `20 = 4n`, `deg_w = 15 = 3n`, top form `H^5`, top row `-r^5`;
* descent: both `F(x y^3-y, 1/y)` and `G(x y^3-y, 1/y)` are literally in
  `C[x,y]`;
* `J_{r,w}(F,G) = 5 r^2 / 8`, so **every** positive `w`-row vanishes, while
  `R_2 = [w^2](B^2 - AC) = r^2 != 0` (here `W = 0`, `C = 0`);
* it is not a Keller chart pair: `J` has no `w`-term at all, so both row 0 and
  the nonzero row-1 scalar fail.

Oracle `[B9]` adds a check the note asserts but does not display: pulled back
to the original plane through `R = x y^3 - y`, `V = x y^2`, the pair really
satisfies the GGV data for `m = 2`: support inside
`conv{(0,0),(2,0),(8,24),(0,8)}` with the corner present,
`ell_{4,-1}(F) = x^2(x y^4-1)^6`, `ell_{-2,1}(F) = (y(x y^2-1))^8`,
`ell_{1,1}(F) = (x y^3)^8`, and `[y^{23}]F = 0` identically.  So the witness
satisfies *both* GGV faces, the literal rectangle, the unique strip endpoint and
`kappa0 = 0`: its only failure is the determinant.  That is precisely what makes
it a decisive falsifier of the proposed reuse of the `n = 3` row-4/row-3
elimination.  Oracle `[B11]` confirms the mechanism at six free symbols: the
first tail of the fully retained odd combination is
`t_1 = -(5/16) D_2/r + (5/128) r W^4 - (3/8) lambda_3 R_2/r - (1/2) lambda_1 W`,
which at `lambda_3 = 0` constrains `D_2` and `W`, **not** `R_2`.

The restricted repair is also confirmed: for `A -> A + D(r)` with the same `B`
and odd constants, `J_2 = -(15/8) r^2 (r D' + 2 D)`,
`J_1 = (5/4) r(3r^2-1)(r D' + 2 D)`,
`J_0 = -(5/8) r^2((3r^3-2r)D' + (6r^2-4)D - 1)`, so row 2 forces `D = 0` among
polynomials and then `J_0 = 5r^2/8` again.

### B.8 Claim: `m = 3` binomial producer and the two-digit control — **PASS**

Oracle `[B7]`: `[F^{4/3}]_+ = A^4+(4/3)A^2B_1+(4/3)A+(2/9)B_1^2-(4/81)r` for
`F = A^3 + A B_1 + 1`, `B_1 = r w^2 + w`; its residual row 7 is
`(8/27) r^2 (21 r^2 + 5) != 0`; and the finite producer
`P_n = sum_k binom(n/m,k) [A^{n-mk} E^k]_+` reproduces `P_4` exactly.

### B.9 Scope statements — **PASS**

Every negative statement in the note is accurate and appropriately scoped: the
arbitrary-odd-`n` exclusion at `m = 2` is declared OPEN; the `n = 5` witness is
declared *not* a Keller pair; the three named hostile controls are rejected on
hypotheses they actually violate (Max's family on the leading form, the
(32,48) near-Keller pair on the used high row `J_11 = 486 r^4`, the extreme-row
control on `J_2(0) = 36(9 tau - 5)` for both roots of `6 tau^2 - 5 tau + 324`);
the supplied checker reproduces all of these, and I re-ran it here.  The note
does not claim any of the four forbidden promotions (fixed-system to universal,
fraction-field to polynomial descent, zero-stratum deletion, leading-form
replacement).

### B.10 Defects found in (B) — minor, all presentational

1. In §1 the bound `deg(phi_h) <= 3m-h` is quoted where
   `min(2m - ceil(h/2), 3m-h)` is available; the conclusion `h <= 2m` is the
   same either way, but the sharper bound is what makes `f_0` the *exact* `m`-th
   power `((-1) t^2 (t+1))^m`, which the proof then uses.  Worth stating.
2. The step that actually settles the "dangerous exchange of the `r`-adic and
   `w`-inverse expansions" is `deg_t q_k <= 3j - k/2`, which makes each
   `t`-coefficient a *finite* sum over `k`.  The note argues this only in prose
   in its final self-audit ("bounded upper `t`-degree").  **Repair:** move the
   degree bound `deg_t f_k <= 3m - k/2` (strict for `k >= 1`) into the body of
   the lemma's proof and draw the conclusion
   `deg_r c_l <= 6j - 2l` explicitly; that turns the prose into a proof.
3. Item 3 of the summary says the witness "satisfies descent, the rectangle and
   both prescribed leading faces"; the two faces are only verified in the
   later "Rectangle/polygon scope audit", and not in the checker.  Oracle
   `[B9]` supplies the missing verification (it passes); adding it to
   `check_uniform_chart_reduction.py` would close the gap between the summary
   and the evidence.
4. The `m = 2` multinomial tail formula of §3 is stated "for every odd `n`" but
   verified (by the author, and independently by me through `P_1,P_3,P_5,P_7`)
   only for `n <= 7`.  The derivation sketch is convincing; the note should say
   which part is proof and which is verification, as it does elsewhere.

### (B) — overall verdict

**PASS.**  Every claim I was asked to check holds:

* the uniform root-projection lemma is proved for arbitrary `m`, and the proof
  survives the one exchange-of-expansions objection (B.1);
* the high-row solution space is exactly `G = P_n + sum lambda_j P_j`, confirmed
  both by the written descent argument and by brute-force linear algebra on the
  full coefficient space for five `(m,n)` (B.2);
* the residual rows are exactly `w^0..w^{3m-2}`, with the exact closed formula
  (R) (B.3);
* the resonance indices are exactly `3,6,...,3m-3`, and the `m = 3` index-6
  resonance is realised by an explicit descended control (B.4);
* the `n = 5` witness verifies in every asserted detail by direct
  differentiation, including descent, the rectangle, *both* GGV faces and
  `R_2 = r^2 != 0` with all positive rows zero, and `J(F,G) = 5 r^2/8` (B.7).

The four defects in B.10 are presentational.  The note's own headline —
"the arbitrary-odd-`n` exclusion at `m = 2` is NOT proved" — is the correct
status, and the `n = 5` witness is a genuine, decisive falsifier of the
`R_2 = R_1 = 0` shortcut, not merely an unverified obstruction.

---

## First invalid step (both parts)

There is **no invalid mathematical step** in either note.

The single materially incomplete step is **A.10**: the bridge's descent
coverage silently assumes that the active gcd of a `B = 16` pair lies in
`{1,2}` and that the `g = 2` shape is Type I.  The exact repair is the
active-gcd paragraph given in A.10, plus adding the Makar-Limanov
two-characteristic-pair theorem (as consumed in
`universal-finite-contact-active-gcd.md` §6) and the AUTHOR-PROOF Type I pole
exclusion to the theorem's stated assumptions.  Two further repairs are
required for accuracy but change no conclusion: A.3 (re-attribute the GGV
normalisation to Cor. 5.21 + Thm. 7.11 + Cor. 7.13) and A.5 (delete the
`y`-translation route, which would destroy the `(4,-1)` face if used).

## Promotion recommendation

* **(A)** Not yet promotable to PROVED HERE as written: the theorem is not
  self-contained (A.10) and its evidence class is inherited from a
  QUOTED/CHECKED external theorem and an AUTHOR-PROOF pole exclusion.  After
  the three repairs, the correct label is
  *PROVED HERE (conditional), relative to GGV Cor. 7.12/7.13, the Makar-Limanov
  active-gcd exclusion, the audited `g=1` integrality theorem and the `g=2`
  Type I pole exclusion*.  The headline consequence "universal `d=4` emptiness
  gives `B > 20` directly, with no minimality adapter" stands.
* **(B)** Promotable to PROVED HERE for its four positive items (root
  projection, high-row normal form, residual-row count with (R), resonance
  indices) and for the `n = 5` falsifier, at exactly the scope the note
  states.  It proves no exclusion; PLAN section 3 (H1, H2) is unaffected.

Neither note affects the status of JC2, which remains **OPEN**.

## Reproduction

```
cd /tmp/claude-1000/-home-ert-proj-jc2/1921d3ff-205c-4b94-934e-be184602f9d8/scratchpad/opus-review-bridge
python3 -B review_oracle.py                # all sections
python3 -B review_oracle.py A1 A4 B2 B4    # individual sections
```

Result of the full run that produced this review: **75 checks, 0 failures**
(log: `oracle_full.log`, this directory).  Environment: Python 3.14,
SymPy 1.14.0.  Every FAIL verdict recorded above is a verdict on a *claim in
the prose*, established by reading the sources; no oracle check failed.
