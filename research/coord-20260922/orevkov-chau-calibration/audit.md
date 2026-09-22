# Orevkov / Chau quote-check and mu=2,3 budget calibration

22 September 2026. Base revision `40603d4d` (origin/main). Author: Sonnet
worker (round-6 assignment). No independent review. Writes only under this
directory.

Evidence status by item: quotes in Part 1 are QUOTED-CHECKED (primary text
read directly by this worker, not by a summarizer, except where flagged).
The calibration in Part 2 is AUTHOR-PROOF for the case-split arithmetic
(it is Orevkov's own published proof, reread), and CONDITIONAL for its
transplant into the repository's `pi: X -> A^2` normalizer setting, which
has not been separately checked here.

## Part 1: quote-checks

### 1.1 Orevkov, "On three-sheeted polynomial mappings of C^2"

**File identity note.** `literature/orevkov-1986-degree-2-3.pdf` (10 pp.,
`jc86.dvi`, matching the URL `math.univ-toulouse.fr/~orevkov/jc86.pdf` cited
in `docs/literature.md` under "Orevkov 1986") is titled, in the PDF itself,
"ON THREE-SHEETED POLYNOMIAL MAPPINGS OF C2", by S.Yu. Orevkov. This is the
paper the task asks about (published Izv. Ross. Akad. Nauk Ser. Mat. /
Russian Acad. Sci. Izv. Math., 1990); the repository's "1986" filename and
literature-table label are the preprint year, not a different paper. The
file `orevkov-1990-example-ramanujam.pdf` ("jc-example.pdf" in
`docs/literature.md`) is a DIFFERENT Orevkov paper (uses Ramanujam's
theorem on C^2), not read here.

**Theorem 1.1, exact statement (QUOTED-CHECKED, read via `helpy_pdf`
raw text, p.1):**

> "Theorem 1.1. The Jacobian of a two-sheeted or three-sheeted polynomial
> mapping C~2 -> C2 vanishes. In other words, the multiplicity N of the
> above mapping cannot equal to two or three."

Hypothesis: f = (f1,f2): C~2 -> C2 a *locally invertible* polynomial
mapping, i.e. Jac(f1,f2) = nonzero constant, with N defined as the number
of preimages of a generic point (equivalently deg[C(x1,x2):C(f1,f2)]).
This is exactly a plane Keller pair; "geometric degree 3" = N = 3.

**At-infinity data.** The paper contains no explicit polynomial example at
infinity; it is a pure nonexistence proof. The only "example" mentioned is
cited as a *warning*, not a construction: "Vitushkin [3] constructed an
example of a three-fold simplicial (not analytic) branched covering of C2
satisfying all the above conditions except the condition that K is
algebraic" (p.1) -- i.e. purely topological arguments (pi_1 obstructions)
that kill N=2 do NOT extend to N=3, which is why Orevkov needs the extra
algebraic machinery (Secs 2-5: resolution at infinity, the tree L, the
components LC/LF, Lemma 4.2's degree identity, then Abhyankar-Moh). The
"at-infinity" data actually used is the regularization apparatus of Sec 2:
X~ = compactify-then-blow-up-at-infinity-only, L = X~ - C~2, L_inf =
f^{-1}(boundary of the target compactification), LFC = L - L_inf, with LC
(f constant) and LF (f nonconstant) its constant/nonconstant parts. LF is
the object that plays the role of "missing curve" below.

**Proof structure of the N=3 exclusion (all QUOTED-CHECKED, pp.6-10):**

- Lemma 4.2 (the degree identity, p.6-7), exact:
  `sum_{l subset LF} mu_l f* + sum_{l} sum_{x in pi(l)-{inf}} (mu_x f* - mu_l f*) = N - 1`
  where `mu_l f*` is the generic local multiplicity along a component `l`
  of `LF`, and `mu_x f*` the multiplicity at a special point `x`. Corollary
  4.3: `sum_l mu_l f* <= N-1`, equality iff no special points.
- N != 2: "by Corollary 4.3 the multiplicity of f* at every point of
  pi(LF) except infinity is equal to one, hence f* is a two-fold unbranched
  covering of C2, which is a contradiction" (p.9) -- uses only pi_1(C2)=1.
- N = 3, Lemma 4.2 forces exactly 3 cases; cases 1-2 (two components, or one
  component with one extra ramification point) are killed immediately
  because they would make f* an unbranched 3-fold cover of the simply
  connected C2 or C2 minus a point (p.9-10) -- again only pi_1 = 1.
- Case 3 survives: LF irreducible, `mu_x f* = 2` at every finite point of
  pi(LF) -- i.e. a SINGLE missing curve of local multiplicity 2, no excess.
- Lemma 5.1-5.2 (local, pp.8-9): a Mumford/Milnor plumbing-graph computation
  of the local fundamental group at the singular point of pi(LF), plus
  Milnor's "commutator subgroup of the local link group is free of even
  rank" theorem and a theorem of Zariski, show the branch f(l) is in fact
  NONSINGULAR (the local link group is already Z, forcing the knot trivial).
- Lemma 5.3 (p.9): the constant-multiplicity identity (2)/(4) itself forces
  `f|l'` (l' = LF minus infinity) to be INJECTIVE: if `f(x)=f(y)` for
  distinct x,y, then `mu_x f* + mu_y f* = 2N-2 > N`, contradicting constant
  multiplicity N. So `f(l')` is a nonsingular curve isomorphic to l' = C^1.
- **The one new global import** (p.10): Abhyankar-Moh's embedding theorem
  [8] ("if l is a curve in C2 isomorphic to C1 then there is a polynomial
  automorphism alpha with alpha(l) a line") is applied to `f(LF)`. This
  makes `C2 - f(LF)` homotopy-equivalent to a circle, so it has a UNIQUE
  (up to equivalence) 3-fold unbranched cover, uniquely extending to a
  branched cover of C2 with branching order exactly 3 along `f(LF)`. This
  contradicts the assumed local multiplicity 2. QED.

### 1.2 Nguyen Van Chau 2003, Corollary 3

Ann. Polon. Math. 82 (2003) 39-44, "Two remarks on non-zero constant
Jacobian polynomial maps of C2" (title as printed); arXiv:math/0408048.
No PDF is in `literature/`; read directly from the arXiv HTML source
(`https://arxiv.org/html/math/0408048`, fetched and raw-text-extracted by
this worker, not summarized) -- QUOTED-CHECKED.

**Corollary 3, exact:**

> "Corollary 3. The exceptional value set of a polynomial map of C2 with
> non-zero constant Jacobian can not be a simply connected curve."

Hypothesis is only "non-zero constant Jacobian" (= Keller map; no
properness, injectivity, or degree assumption). E_f (the "exceptional value
set") is defined earlier in the paper as `E_f = (critical value set of f)
union A_f` (the nonproper value set). For a Keller pair the Jacobian never
vanishes, so the critical value set is empty and `E_f = A_f` exactly --
this equivalence is elementary from the definitions plus the Keller
hypothesis, not a separately quoted Chau statement.

**The "no line component" remark, exact (end of Sec. 3, following the proof
of Lemma 6, before "4. Proof of Theorem 2"):**

> "Remark. From Lemma 6 (ii) and Lemma 5 one can easy see that the
> exceptional value set E_f of nonsingular polynomial map f can not
> contains an irreducible component isomorphic to a line."

(Sic on the grammar; verbatim from the source.) Same hypothesis
("nonsingular polynomial map" = Keller map).

**Correction to a repository conflation.** `docs/literature-statements.yaml`
id `CHAU07-LINECOMP` attributes an almost identical "no line component"
statement to a DIFFERENT paper -- Nguyen Van Chau, arXiv:0710.5212 (2007),
"corollary preceding Theorem 1.2, p.3" -- not to the 2003 Corollary 3/Remark
quoted above. Both statements are independently QUOTED-CHECKED (this note
for 2003; the existing registry entry for 2007) and say the same thing, so
no repository result that cites `CHAU07-LINECOMP` needs correction, but a
citation naming this as "Chau 2003 Cor. 3" for the line-component claim
(e.g. `docs/literature.md` line 330, which folds both the simple-connectivity
and the line-exclusion claims into one "Corollary 3" cell) should say
"Corollary 3 + end-of-Sec.3 Remark" to be precise: Corollary 3 itself only
excludes simple connectivity, not lines.

## Part 2: calibrating identity (B) against Orevkov's mu=2,3 exclusions

### 2.1 The identity is the same identity

`research/coord-20260922/genus-drop-attack/proof.md`'s identity (B),

    mu - 1 = sum_i m_i + sum_{x in Z} (d_x - m_{i(x)}),                (B)

and Orevkov's Lemma 4.2 (p.7, quoted above),

    sum_{l subset LF} mu_l f* + sum_l sum_{x in pi(l)-{inf}} (mu_x f* - mu_l f*) = N-1,  (4)

are the same statement under the dictionary `mu <-> N`, `Z_i <-> l (subset
LF)`, `m_i <-> mu_l f*`, `d_x <-> mu_x f*`. Orevkov derives (4) from
Lemma 4.1 (a Riemann-Hurwitz-type Euler-characteristic count for a
constant-multiplicity simplicial map of the ONE-POINT-COMPACTIFIED,
resolved-at-infinity source and target); the repository derives (B) from
chi_c and the algebraic finite normalizer `pi: X -> A^2`. The two source
objects (Orevkov's resolved `X~*`; the repository's normalizer `X`) are
different constructions and are not asserted equal here -- but they carry
the same combinatorial identity, which is why the calibration below can be
read off directly from Orevkov's own case analysis.

### 2.2 mu = 2: reproduced with ZERO extra global facts

Both sides get this for free from (B)/(4) plus pi_1(C^2) = 1:
if mu=2 every summand of (B) is forced to 0 except a single `m_i=1`
(`(B1)` in `proof.md`: "Otherwise pi would be unramified in codim 1 ...
etale, hence trivial, since pi_1(C^2)=1"), which makes `pi` (resp. `f*`)
an unramified 2-fold self-cover of the simply connected C^2 -- impossible.
`proof.md`'s own (B1) already states this correctly and needs nothing
beyond what Theorem A already proves. **Calibration verdict: mu=2 needs no
additional import; (B) alone (plus pi_1(C^2)=1, not a "fact" anyone
disputes) reproduces Orevkov's N != 2.**

### 2.3 mu = 3: reproduction needs exactly one additional quoted fact

Follow Orevkov's own route, transplanted term-by-term:

1. (B2) is already the correct translation of Orevkov's case-3 survivor:
   mu=3 forces (via the same case-split Orevkov performs on (4)/Lemma 4.2,
   using pi_1(C^2)=1 -- and pi_1(C^2 - pt) = 1 -- to kill the other two
   cases exactly as in Sec.4 pp.9-10) a single missing curve Z with m=2
   and d_x=2 at every point, i.e. NO excess. This step is free: it reuses
   only pi_1(C^2)=1, already spent on mu=2.
2. `Z` already has normalization A^1 by Theorem A/(A3) of `proof.md` --
   this is the repository's OWN theorem, and it is *stronger* than what
   Orevkov has to prove by hand in his Lemmas 5.1-5.2 (a local
   Mumford-plumbing-plus-Milnor-commutator-plus-Zariski argument to get
   nonsingularity of the branch germ). So this ingredient, which is a real,
   nontrivial import for Orevkov, is ALREADY PAID FOR in the repository's
   setting and does not need to be re-imported.
3. Injectivity of `pi|_Z` on the missing curve: Orevkov's Lemma 5.3 gets
   this for free from the no-excess arithmetic of case 3 itself (if
   `pi(x)=pi(y)` for distinct x != y on Z, the local degrees would add to
   `2*m > mu` when `mu=3, m=2`, contradicting the constant-multiplicity
   budget (B) with equality/no excess). This is pure algebra on (B)/(4)
   and needs no new fact; it must be re-derived once for the normalizer
   setting (the repository does not currently carry this injectivity
   lemma), but it is a direct copy of Orevkov's one-paragraph argument, not
   a new import.
4. Given 1-3, `pi(Z)` is an affine curve abstractly isomorphic to `A^1`,
   embedded (injectively parametrized) in `A^2`. **The one genuinely new
   global fact needed is the Abhyankar-Moh embedding-of-the-line theorem**
   (Abhyankar, Moh, J. reine angew. Math. 260 (1973) 47-83, cited in
   `docs/literature-manifest.yaml`; this is exactly reference [8] in
   Orevkov's own paper): a curve in `C2` isomorphic to `C1` is equivalent,
   under a polynomial automorphism of `C2`, to a straight line.
5. With `pi(Z)` a line, `C2 - pi(Z)` is homotopy-equivalent to a circle, so
   it has a UNIQUE 3-fold unbranched cover (elementary covering-space
   classification, `pi_1 = Z`, again free, same toolbox as step 1), which
   extends uniquely to a branched cover of `A^2` with branching order
   exactly 3 along `pi(Z)`. This contradicts `d_x = m = 2` from (B2).
   Contradiction closes the mu=3 case.

**Calibration verdict.** `proof.md` Sec.7 item (B3) speculated correctly:
"Orevkov's classical mu=3 theorem should follow from (B2) plus one more
global fact." That one fact is precisely the Abhyankar-Moh embedding
theorem -- nothing else needs to be imported beyond what Theorem A/(B)
already supply, PROVIDED the injectivity-of-`pi|_Z` step (item 3 above) is
carried out in the normalizer setting; that step is CONDITIONAL here (not
yet written in `proof.md`), since it has only been checked in Orevkov's
different (resolved-at-infinity, topological-multiplicity) model, not
literally re-derived for the algebraic finite normalizer `pi: X -> A^2`.
The two are structurally parallel (same identity (B)=(4), same constant
`d_x`-vs-`m_i` budget) but a literal transcription has not been written
down and checked, so this note does not upgrade (B3) to AUTHOR-PROOF -- it
identifies exactly the one missing lemma (injectivity of `pi|Z_i` at
mu=3,no-excess) and the one missing import (Abhyankar-Moh) that would
close it.

**What this does NOT do.** mu=3 is the lowest nontrivial case (mu>=3 forced
by (B1)); this calibration says nothing about mu=4 (Domrina-Orevkov 1998 /
Domrina 2000, not read here) or about the genus-drop budget (D)/(D5) that
is the actual target of `genus-drop-attack/proof.md`. It is a sanity check
on the method, not a new exclusion.

## Reproduction

No script; this is a literature/logic calibration. Primary sources: `helpy_pdf`
raw-text reads of `literature/orevkov-1986-degree-2-3.pdf` (pp.1-10, all
pages read) and a direct `curl` + tag-strip of
`https://arxiv.org/html/math/0408048` (saved locally at calibration time,
not kept in this directory since it is not this worker's own output).
