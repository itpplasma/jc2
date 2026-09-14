# Prior-art scan: the chart endgame (r-collapse, triple root, residue identity)

14 September 2026. Bounded prior-art scan (Opus agent, controller-launched, web-verified quotations; the literature agent's own words follow). Nothing here is a repository theorem; literature theorem != verified applicability. Checker: `check_prior_art_chart_endgame.py` (re-verifies the two Abhyankar identities and the GGV B=16 degree table). Integrated by the controller, review pending.

14 September 2026. Bounded scan, read-only with respect to `/home/ert/proj/jc2`. **A literature
scan, not an applicability verification: no status is promoted, no blocker is closed, nothing here
shows a repository statement new or old.** Unread texts: NOT VERIFIED, with the URL tried.

**Scope note - read first.** The repository's coverage is already far denser than the briefing
suggested: `literature-calibration-20260913.md` (1188 lines),
`literature-monomial-jacobian-20260914.md` (**dated today**; already quotes GGV 2017 Thm 8.12 with
`m=3j+1, n=2j+1`), and `counterexample-target-20260910/literature/report.md` (arXiv:1310.8249 read
in full). **This scan is therefore mostly confirmation**; items not found there are flagged **NEW
HERE**. Brain recall for "Jacobian conjecture" **does** return hits
(`brain/projects/jacobian-conjecture-programme.md`), programme-level only.

## 0. Verdict summary

| # | Question | Verdict |
|---|---|---|
| 1 | Do GGV prove r-collapse / corner emptiness / exclude gcd=16? | **No.** They formulate `B=16`, reduce it to one Abel ODE of the second kind, solve it only for `deg(q1)<=4`, and state the rest as their own **open conjecture**. `B>=16` is Heitmann's. |
| 2 | Zoladek, Topology 47 (2008) | Claims JC for `gcd<=16` and topological degree `<=5`; GGV state the proof **rests on a flawed argument**, so `B>=16` stands. Coverage of this corner **NOT VERIFIED** (paywalled everywhere). |
| 3 | Is (A) "leading coefficient is a power" / (B) "triple root" a known lemma? | (A) classical **only for positive weights** (Abhyankar TIFR 57 (18.7)); **a published counterexample exists at the repository's own weight (1,0)** (Abhyankar 1994). (B) found only in GGV Cor. 7.13, already known here. |
| 4 | Name of the residue identity | Commutative (dispersionless) form of the **Adler trace / Adler-Manin residue theorem**. No numbered primary statement verified. |
| 5 | 2022-2026 arXiv; CAS emptiness certificates | No new plane corner/gcd exclusion 2022-26. **No published machine emptiness certificate for any plane chart system**; Ramirez-Valqui 2025 is by hand; GGV's own `B=16` and `(72,108)` computations ran out of power. One unlisted Aug 2026 Lean/Python artifact on `(72,108)`/gcd 3 needs a priority check. |

## 1. GGV / GGHV on r-collapse, corner emptiness and gcd = 16

### 1.1 The B=16 paper (**NEW HERE** at theorem level)

J. A. Guccione, J. J. Guccione, C. Valqui, *A differential equation for polynomials related to the
Jacobian conjecture*, **Pro Mathematica 27 (2013), no. 53-54, 83-98**; **arXiv:1310.8249** (v1 30
Oct 2013 - v3 14 Feb 2014). In `LITERATURE.md` item 9 and the counterexample-target report, with no
theorem-level entry anywhere. `B :=` infinity if JC holds, else `min gcd(deg P, deg Q)` over
counterexamples.

**Theorem 1** (verbatim): "If `B=16`, then there exist `mu0,mu1,mu2,mu3 in K` with `mu0 != 0` and
`P,Q in L := K[x,y]` such that `l_{1,-1}(P) = x^3 y + mu3 x^2`, `l_{1,-1}(Q) = x^2 y + mu3 x` and
`[P,Q] = x^4 y + mu0 + mu1 x + mu2 x^2 + mu3 x^3`. Moreover, there exists `j in N` such that ...
`en_{j,1}(P)=(0,m)` and `en_{j,1}(Q)=(0,n)`, where **`m = 3j+1` and `n = 2j+1`**." SIXTH STEP
(verbatim): "`deg(P)=16m` and `deg(Q)=16n` with `m∤n` and `n∤m`." (= GGV 2017 Thm 8.12, **already
quoted in `literature-monomial-jacobian-20260914.md`**.)

**Theorem 2** (verbatim, initial conditions omitted): "`B=16` if and only if there exist `A, q1 in
K[y]` and `mu0,mu1,mu2,mu3 in K` with `mu0 != 0`, [...] such that `6(A - q1^2/4 + mu3 q1/4 - mu2
y/6)^2 = 4 y A A' + 6(mu3 q1/4 - mu2 y/6)^2 - mu2 y q1^2 + 3 mu1 y^2 q1 - 6 mu0 y^3`" (their eq.
(3.8)). Status (verbatim): "We were not able to obtain a solution of (3) satisfying (2) with `mu0 !=
0` ... nor could we discard the existence of such a solution"; closing: "we state the following
conjecture: The only solutions of (3.8) are the solutions with `mu2 = mu1 = 0`" (this, they note,
"implies `B > 16`").

**Applicability verdict: does not prove r-collapse or corner emptiness and does not exclude gcd=16 -
the repository's first milestone is GGV's own stated open conjecture, in a different chart.** Three
comparisons, none done here:

- Their reduction bottoms out in **two polynomials `A, q1` in one variable** (verbatim: "One can
  show that `deg(A)=2deg(q1)`") - a collapse of the same flavour as r-collapse, in a different
  chart; **not the same statement**.
- Eq. (3.8) carries **no `(m,n)` or `j`**: their reduction looks `j`-uniform where the repository's
  endgame is per-`(m,n)`. If the `d=4` chart is GGV's `A_0=(4,12)` corner with the same `(m,n)`
  (degree arithmetic matches: `|A_0|=16`, `deg P = m|A_0|`, chart weight 4), H2's "every coprime
  `(m,n)`" quantifier is **larger than the gcd=16 milestone needs**: only `(m,n) = (3j+1, 2j+1)`
  occurs. This does not weaken the audited `m=2` and `(3,5)` results (stated for the chart, not for
  `B=16`) but bears on the route. **Translation NOT PERFORMED.**
- Closest analogue of the **triple root**: in the subcase `mu3=mu2=mu1=mu0=0` they argue (verbatim)
  "any irreducible factor of `A` must be `y`, since any other linear factor of `A` would have
  multiplicity `2t` on the left hand side and `2k-1` on the right hand side" - a
  parity-of-multiplicity forcing, not a residue argument, not covering `mu0 != 0`. **Related
  mechanism, different hypothesis; does not apply as stated.**

### 1.2 What GGV/GGHV do prove about gcd

- **`B >= 16` is Heitmann's** (JPAA 64 (1990) 35-72, DOI 10.1016/0022-4049(90)90007-4). GGV
  arXiv:1401.1784 = J. Algebra 471 (2017) 13-74, abstract (verbatim): "We give an elementary proof
  of the result of Heitmann in [6], which states that `gcd(deg(P),deg(Q)) >= 16` for any
  counterexample `(P,Q)`." Also "`B != 2p` for all prime `p`."
- **arXiv:2204.14178** (Guccione, Guccione, Horruitiner, Valqui, v1 29 Apr 2022), Thm 2.1: `max{deg
  P, deg Q} >= 125` or `(deg P,deg Q) in {(72,108),(108,72)}`. A **degree** bound, not a gcd bound;
  it does not exclude gcd=16. Its table credits the two gcd=16 cases with `max<125` (`A_0=(4,12)`,
  `(m,n)=(3,4)`, max 64; `(m,n)=(5,7)`, max 112) to **GGV Pro Math. 2013 sec. 3.5**, Moh and
  Heitmann. **Overlap to check: the repository's audited `(3,4)` exclusion at `d=4` coincides in
  degree data with a case GGV report as already discarded; whether they are the same statement is
  NOT VERIFIED - the single highest-value follow-up.** (Already calibration item 9.)
- **arXiv:1708.07936** (GGHV, *Some algorithms related to the Jacobian Conjecture*, 26 Aug 2017) -
  **NEW HERE**. Abstract (verbatim): "computes possible corners of hypothetical counterexamples ...
  up to a given bound, and ... the possible families corresponding to `gcd(deg(P),deg(Q)) <= 35`".
  **An enumeration of corners, not an emptiness proof**; gcd=16 corners are listed.

## 2. Zoladek, Topology 47 (2008)

H. Zoladek, *An application of Newton-Puiseux charts to the Jacobian problem*, **Topology 47 (2008),
431-469**, DOI **10.1016/j.top.2008.04.001** (PII S0040938308000207; DOI from Semantic Scholar, not
cross-checked). **NEW HERE** - the repository holds only GGV's one-sentence dismissal (calibration
note, lines 306-307). Abstract (verbatim, Semantic Scholar record): "We study 2-dimensional Jacobian
maps using so-called Newton-Puiseux charts. These are multi-valued coordinates near divisors of
resolutions of indeterminacies at infinity of the Jacobian map in the source space as well as in the
target space. ... We prove that the Jacobian Conjecture holds true for maps `(f,g)` whose
topological degree is `<= 5`, for maps with `gcd(deg f, deg g) <= 16` and for maps with `gcd(deg f,
deg g)` equal to 2 times a prime." **Shapes claimed excluded:** topological degree `<=5`; `gcd <=
16`; `gcd = 2p` (his **Theorem 4.12** on **Lemma 4.10**, per GGV).

**Correction of record.** GGV arXiv:1401.1784 (verbatim): "The same article claims to have proven
that `B>16`, and the author claims to have verified that `B>33`, but it relies on the same flawed
argument, so `B >= 16` remains up to the moment the best lower limit for `B`"; the defect: "it
claims without proof that `I_2 subset (1/m) Gamma(f_2)`, an assertion which cannot be proven to be
true." No corrigendum or erratum located.

**Applicability verdict: does not apply as stated.** The claimed `gcd <= 16` would subsume the
repository's first milestone; the community record (GGV 2014/2017; GGHV 2022 still enumerating
gcd=16 corners) treats it as not established. **Whether his charts cover the corner with top forms
powers of `r w^3` is NOT VERIFIED** - they are resolution charts at infinity, so the corner is in
scope in principle; the text could not be read (URLs in §7). **Recommended: obtain the PDF via
`helpy_library` and read sections 4.10-4.12.**

## 3. Classical sources: (A) "leading form is a power", (B) "triple root"

### 3.1 (A) is classical for positive weights

S. S. Abhyankar, *Lectures on Expansion Techniques in Algebraic Geometry*, notes by B. Singh, TIFR
Lectures **57**, Bombay 1977; Part II §18, pp. 122-133 (full text read, URL in §7).

**(18.7) Corollary**, p. 126 (verbatim): "Assume that `w_1 > 0`, `w_2 > 0`. Let `f, g` be elements
of `A` such that `f` and `J(f,g)` are `w`-related. Then there exist `w`-homogeneous elements `H`,
`G` of `A` and a positive integer `p` such that `f_w^+ = H^p` and `J(H,G) = H^s` with `s = 0` or
`1`." Related: (18.4), (18.13) (already used in `source-root-obstruction-20260909.md`), (18.15),
(18.5) p. 124. **Verdict: applies after a translation.** `f_w^+ = H^p` is what the chart's top forms
`(-rw^3)^m` already assume; it is not r-collapse. (Calibration item 13 has this book at review level
only - **theorem-level content is NEW HERE**.)

### 3.2 The generic form of (A) is FALSE at weight (1,0) - **NEW HERE**

S. S. Abhyankar (notes by M. van der Put, W. Heinzer, updated by A. Sathaye), *Some remarks on the
Jacobian question*, Proc. Indian Acad. Sci. (Math. Sci.) **104** (1994), no. 3, 515-542, DOI
10.1007/BF02867118 (open access, URL in §7).

**Lemma 3.5**, p. 529 (verbatim): "Let `0 != C` and `D` denote `(a,b)`-homogeneous elements such
that `dC ∧ dD = C dx ∧ dy`. Suppose `a > 0` and `b > 0`. Then `C` has 'at most two points at
infinity' ... `C = c x_1^i y_1^j`. Moreover `D = c x_1 y_1` and `i != j`."

**Remarks, p. 529 (verbatim):** "(1) The restriction in (3.5) given by `a > 0` and `b > 0` is
necessary as is shown in the following counterexample: `(a,b) = (1,0)`, `C = x^2 y(y+1)^3` and `D =
xy(y+1)` have the property `dC ∧ dD = C dx ∧ dy` and `C` is not a monomial in new variables `x_1,
y_1`. (2) Another example: `(a,b) = (3,-1)` and `C = x(xy^3+1)^2` and `D = xy(xy^3+1)`."

**Why this is the most useful item found** (both identities re-verified symbolically here).
r-collapse lives at weight `(a,b) = (1,0)` - exactly the weight Abhyankar flags as necessary to
exclude. So the slogan "the leading coefficient in one variable is forced to be a perfect power" is
**false as stated**, with a published counterexample at the repository's own weight, and its shape
`C = x^2 · y(y+1)^3` carries a **cube factor** - the same object as `M(w) = -(w-alpha)^3` - exactly
where the perfect-power conclusion *fails*. **This does not refute the repository's r-collapse**
(different hypotheses: `J = -kappa w`, top forms `(-rw^3)^m`, `gcd(m,n)=1`; Abhyankar normalises
`J(C,D)=C`), but **any r-collapse proof that does not visibly consume those hypotheses is wrong**,
since Remark (1) refutes it - a cheap falsifier for H2 drafts, found nowhere in the repository.

Also **Proposition 3.2(2)**, p. 526 (verbatim): "There exists a non-zero constant `c in k` such that
for every degree `(a,b)` with `a > 0` or `b > 0` one has `(f^+_{a,b})^m = c (g^+_{a,b})^n`" - prior
art for the **hypothesis** side of the chart (every positive-weight edge polynomial is a power).

### 3.3 (B) the triple root, and what is missing

Located only in **GGV, J. Algebra 471 (2017) = arXiv:1401.1784, Corollary 7.13**, backed by
**Theorem 7.11** (`gamma = 3`): `l_{4,-1}(P) = lambda_P R_0^m`, `R_0 = x(xy^4 - lambda_0)^3`.
**Already in the repository** (calibration item 7); it is R2's input - the cubic's multiplicity in
the corner data, not the residue-forced triple root of `M(w)` in the endgame.

No triple-root, multiplicity-3 or vanishing-residue conclusion was found in Moh, Nagata,
Appelgate-Onishi, Heitmann, Cassou-Nogues, Gwozdziewicz-Ploski or Domrina-Orevkov; nearest relatives
are divisibility statements about the *partner* form (TIFR 57 (18.5); Abhyankar 1994 Lemma 3.4, p.
528). **Domrina-Orevkov**, Math. Notes 64:6 (1998) 732-744, DOI 10.4213/mzm1464, Thm 1 (no
four-sheeted locally invertible polynomial map with one dicritical component; splice diagrams) -
**does not apply**; Domrina II, Izv. Math. 64:1 (2000), **NOT VERIFIED**. **Moh, Crelle 340 (1983),
§6, Props. 6.3, 6.4** - named by GGV as the ancestor of their Cor. 7.2/7.4 (`l_{rho,sigma}(P) =
R^{qm}`): **NOT VERIFIED, the one text still to obtain** (GDZ, DigiZeitschriften,
geodesic.mathdoc.fr, zbMATH fail; needs De Gruyter). Nagata, Appelgate-Onishi, Heitmann,
Cassou-Nogues, Gwozdziewicz-Ploski: nothing located (calibration items 3, 4, 6).

## 4. The residue identity `d_w Res_s(G F_s F^q) = Res_s(F^q J(F,G))` - **NEW HERE**

Derived in three lines in `finite-moment-coordinates-all-m.md`; the only question is what to cite.
**Standard name: the Adler trace / Adler-Manin residue theorem** ("res is a trace", `res[P,Q] in
Im(∂)`), in its **commutative (dispersionless / Poisson) form**. Noncommutative originals, **both
NOT VERIFIED** (attribution from secondary literature): M. Adler, Invent. Math. **50** (1979),
219-248; Yu. I. Manin, Itogi Nauki i Tekhniki 11 (1978), 5-152 = J. Soviet Math. **11** (1979),
1-122. Commutative form, verified: B. M. Szablikowski, M. Blaszak, *Meromorphic Lax representations
of (1+1)-dimensional multi-Hamiltonian dispersionless systems*, **J. Math. Phys. 47 (2006) 092701**,
DOI 10.1063/1.2344853, arXiv:nlin/0510068 - in the **proof of Lemma 3.2** (§3.3) the displayed
`res_infinity {.,.}_0 = (...)_x` ("Both reduced Poisson tensors are always local as ..."), by
integration by parts. **A step inside a proof, not a numbered standalone identity** - the closest
verified match. Not found / not applicable: **Abhyankar-Moh** (no numbered statement located; 1973
Crelle papers not read); **Dixmier**, Bull. SMF 96 (1968) 209-242 (**NOT VERIFIED**); **Lipman**
(Grothendieck residues, a different object, **does not apply**); **GGV** (none of this form in texts
read).

**Verdict: applies after a translation.** Safe citation: "the commutative form of the Adler-Manin
residue theorem (Adler 1979; Manin 1978), used here as elementary coefficient extraction". Keep the
three-line derivation; assert no numbered prior theorem until one is read.

## 5. 2022-2026 arXiv work and computer-algebra emptiness certificates

arXiv title/abstract sweep 2022-2026 (54 hits; "Puiseux" AND "Jacobian conjecture": zero) adds
nothing to calibration item 15 and `literature-monomial-jacobian-20260914.md` §4 for the *complex
plane*: no new Newton-polygon, corner or gcd exclusion after GGHV 2022 and Makar-Limanov (Serdica
2025); no plane-JC arXiv output in the window from Zoladek, Campbell, Adjamagbo, Cassou-Nogues,
Ploski, Nguyen Van Chau or van den Essen; GGV 1406.0886 revised 7 Apr 2024 ("Proposition 4.3 is
new"). The several claimed full proofs on arXiv are unrefereed (one withdrawn). Certificates:

- **V. Ramirez, C. Valqui**, *The Groebner basis and solution set of a polynomial system related to
  the Jacobian conjecture*, **Pro Mathematica 33 (65) (2025), 50-66**, DOI
  10.18800/promathematica.202401.003; arXiv:2506.05697 - Groebner basis of a partial ideal of the
  GGV system, **derived by hand; no CAS is named in the text**: a published Groebner-basis
  *argument*, **not a machine certificate** (corrects "CAS certificate" in `LITERATURE.md` item 13).
- **GGV arXiv:1310.8249 §3 is itself a CAS emptiness argument that ran out of power** - **NEW
  HERE**: the Abel system is solved for `deg(q1) = 2,3,4`; (verbatim) "For `deg(q1)=5`, after an
  hour the PC hadn't solved the resulting system." **No machine certificate published.** Likewise
  GGHV arXiv:2204.14178 on `(72,108)`: "we couldn't solve the corresponding system of polynomial
  equations, thus it is left open". An opportunity for the msolve/Singular lane, not a result.
- **No published Singular / Macaulay2 / msolve / regular-chain / SAT emptiness proof for any plane
  Jacobian-pair or Newton-polygon chart system was found.** The only machine-checked computations
  are higher-dimensional homogeneous classifications - Hubbers, MSc thesis Nijmegen 1994 (cubic
  homogeneous, dim 4, Maple; no artifact online); de Bondt, arXiv:1609.09753 (Maple 8 transcripts as
  ancillary files); Truong, arXiv:1503.08733 = Int. J. Math. (2020), DOI 10.1142/S0129167X20500500
  (Groebner injectivity checks for Druzkowski maps) - none about a plane corner.
- **Concurrent plane artifacts, priority check needed - NEW HERE, NOT VERIFIED beyond listings:**
  `github.com/dcposch/jc2-lean` (Lean 4; "strip rigidity lemma" 19 Aug, "vertex-gap obstruction for
  low-degree strip pairs" 20 Aug, "two-sheet lower-Pfaffian reduction excluding noncubes at partial
  degrees (6,9)" 26 Aug 2026; subdirs `gcd3-69-*`) and Zenodo 10.5281/zenodo.21894922 (11 Aug 2026,
  "A Vertex-Gap Obstruction for Low-Degree Strip Pairs in the Plane Jacobian Conjecture", archive
  `jc72108-paper1-artifact-v1`, Sylvester-resultant certificates at (3,3),(4,3),(5,3)). Not in
  `LITERATURE.md` §3 (Helali, wstrinz, Kakarottoooo). Overlaps the `(72,108)` and gcd-3 targets;
  read for priority.

## 6. What this scan does NOT establish

Neither novelty nor priority of any repository statement, and no blocker. Two **open translation
questions**: GGV Thm 2 of arXiv:1310.8249 vs. the repository's endgame, and GGV Pro Math. §3.5
`(4,12),(3,4)` vs. the audited `(3,4)` exclusion - until done, `(3,4)`/`(3,5)` must be described as
possibly overlapping published work. Zoladek's paper, Moh's Crelle §6 and the Posch artifact were
not read.

## 7. URLs read / refused (14 September 2026)

Read: arxiv.org/abs/{1310.8249, 1401.1784, 1605.09430, 2204.14178, 1708.07936, 1107.1115,
nlin/0510068}; ar5iv.labs.arxiv.org/html/{1310.8249, 1401.1784, nlin/0510068};
mathweb.tifr.res.in/Documents/Publications/Lectures/tifr57.pdf;
ias.ac.in/public/Volumes/pmsc/104/03/0515-0542.pdf; api.semanticscholar.org (via helpy);
arxiv.org/search/advanced (2022-2026 sweep). Refused:
sciencedirect.com/science/article/pii/S0040938308000207 (403, also via helpy);
core.ac.uk/download/pdf/82424159.pdf (301 -> fileserver-az, 404); core.ac.uk/reader/82424159 (403);
zbmath.org (403); export.arxiv.org (429); mathnet.ru (record only); GDZ / DigiZeitschriften /
geodesic.mathdoc.fr (Moh). `curl` sandboxed; helpy `web_search` down (127.0.0.1:8888 refused); helpy
`web_fetch` worked.
