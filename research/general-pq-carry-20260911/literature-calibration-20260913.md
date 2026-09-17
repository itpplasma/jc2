# Primary-source literature calibration for JC2 — 13 September 2026

Route/handoff record subordinate to `PLAN.md`; it promotes nothing. Produced
by a web verification pass (more than fifty distinct fetches, URL log at the
end) against the constraints previously quoted in
`../resonance-regularity-reformulation-20260910/reformulation.md` section 4
and in the two prior-art audits of 13 September. Confidence labels are per
item. The chart dictionary used throughout: with d=gcd(p,q), GGV's standard
corner is A0=(alpha*d, beta*d) and B=gcd(N,M)=(alpha+beta)*d.

Date of verification: 13 September 2026. Prepared for `/home/ert/proj/jc2`
(read-only). Every statement below was checked against the URL listed for
it; the confidence tag says what was actually seen.

Notation used in the "translation" lines: `N = deg P`, `M = deg Q`,
`d = gcd(N, M)`, `mu = [C(x,y) : C(P,Q)]` (geometric degree). "Keller pair" =
`P, Q in C[x,y]` with `J(P,Q)` a nonzero constant; "counterexample" = Keller
pair that is not an automorphism.

Confidence legend:

- **FT** = verified from the full text of the primary source (read by me).
- **AR** = verified from the abstract, the published review (zbMATH), or the
  statement quoted verbatim in a primary full text of a *different* paper
  (the quoting paper is named).
- **NV** = not verified (bibliographic data only, or unreachable).

Tool caveat: the fetch summarizer truncates quotations at 125 characters;
where I write "verbatim" I read the sentence myself in a PDF page rendered
by the Read tool or in a text dump produced by `helpy_pdf`.

---

## 1. Magnus (1955)

**Exact statement (paper notation).** Theorem (p. 256): "Let `u = u(z1,z2)`
and `v = v(z1,z2)` denote two polynomials of degrees `m >= 2` and `n >= 2`,
respectively, in the two complex variables `z1` and `z2`. If the Jacobian
`u_{z1} v_{z2} - u_{z2} v_{z1} = k = constant` and `m` and `n` are relatively
prime, then `k = 0` and there exists a polynomial `h` of first degree in
`z1` and `z2` such that `u` and `v` are polynomials in `h`." Introduction
(p. 255): "we settle the question in part by showing that (1) has no
polynomial solutions with `(m,n) = 1` and `m >= 2, n >= 2`." Magnus also
conjectures that all polynomial solutions come from chains of elementary
maps, "equivalent to showing that `m | n` or `n | m`".

**Translation.** A Keller pair with `d = 1` has `min(N, M) = 1`, hence is an
automorphism. So a counterexample has `d >= 2`. The "prime degree" form
(one of `N, M` prime implies automorphism) is not in Magnus's theorem
statement; Nakai-Baba (item 2, p. 403) say it "is immediately deduced" from
Magnus's results.

**Bibliography.** Arne Magnus, "On polynomial solutions of a differential
equation", Math. Scand. 3 (1955), 255-260, received 26 September 1955,
DOI 10.7146/math.scand.a-10443, zbMATH document 3114601.

**URL read.** https://journals.msp.org/mscand/article/download/2880/2879
(PDF, pp. 255-257 read); landing page
https://journals.msp.org/mscand/article/view/2880.

**Confidence.** FT.

## 2. Nakai-Baba (Osaka J. Math. 1977)

**Exact statements (paper notation).**

- Introduction (p. 403): "From his [Magnus's] results it is immediately
  deduced that Keller's problem is answered affirmatively provided one of
  `f(x,y)` and `g(x,y)` has prime degree. [...] Our results ensure that
  Keller's problem is valid provided one of `f(x,y)` and `g(x,y)` has degree
  4 or larger degree is of the form `2p` with an odd prime `p`."
- Theorem 1 (Magnus' theorem, their formulation, p. 405): "Let `f(x,y)` and
  `g(x,y)` be polynomials in two variables `x` and `y` with complex
  coefficients and let `m` and `n` be the degrees of `f` and `g`
  respectively. Assume that the functional determinant is a nonzero
  constant. If `Min(m,n) > 1`, then we have `GCD(m,n) > 1`."
- Theorem 2 (p. 406): "Under the same notations and assumptions as
  Theorem 1, we have the following: If `Min(m,n) > 2`, then we have
  `GCD(m,n) > 2`."
- Theorem 3 (p. 408): "Let `f(x,y)` and `g(x,y)` be polynomials of degrees
  `m` and `n` respectively with complex coefficients and assume that the
  functional determinant is a non-zero constant. Then we have
  `C[x,y] = C[f(x,y), g(x,y)]` in the following three cases: (1) `m` or `n`
  is a prime number; (2) `m` or `n` is 4; (3) `m = 2p >= n` where `p` is an
  odd prime."
- Proposition 4: the integer-coefficient version (`Z[f,g] = Z[x,y]`).

**Translation.** A counterexample has `d >= 3` (Theorem 2: `d = 2` forces
`min(N,M) <= 2`), neither `N` nor `M` is prime or equal to 4, and
`max(N,M) != 2p` for an odd prime `p` (case (3) requires `2p` to be the
*larger* degree). The project's paraphrase "one degree of the form
(1 or prime)*(1 or prime)" is not Nakai-Baba's statement; that is
Appelgate-Onishi (item 3).

**Bibliography.** Yoshikazu Nakai and Kiyoshi Baba, "A generalization of
Magnus' theorem", Osaka J. Math. 14 (1977), no. 2, 403-409 (received
4 May 1976).

**URL read.**
https://projecteuclid.org/journals/osaka-journal-of-mathematics/volume-14/issue-2/A-generalization-of-Magnus-theorem/ojm/1200770451.pdf
(all 7 pages read).

**Confidence.** FT.

## 3. Appelgate-Onishi (JPAA 37, 1985)

**Exact statement (zbMATH review, Zbl document 3910520).** "The authors
prove a special case of the Jacobian conjecture: if `F = (f,g): C^2 -> C^2`
is a polynomial map whose Jacobian determinant is a nonzero constant, then
`F` is invertible, provided the degree of `f` or `g` is a product of at
most two primes. The proof uses and extends ideas of Y. Nakai and K. Baba
concerning weighted graduations on the polynomial ring `C[X,Y]`."

**Translation.** In a counterexample neither `N` nor `M` is `1`, `p`, `p^2`
or `pq` (`p, q` primes). This contains Nakai-Baba's cases prime, 4, `2p`.

**What I could not verify.** I found no statement "gcd(N,M) <= 8 implies
automorphism" attributed to Appelgate-Onishi in any primary or review
source. The gcd results are Nagata's (item 4) and Abhyankar's (2008, see
item 7). GGV 2017 cite neither Appelgate-Onishi nor Nakai-Baba for gcd
results. Makar-Limanov (Serdica 2025, reference list) also cites
A. Nowicki and Y. Nakai, "On Appelgate-Onishi's lemmas", JPAA 51 (1988)
305-310, with a correction in JPAA 58 (1989) 101, which suggests the
original lemmas needed repair (not read).

**Bibliography.** Harry Appelgate and Hironori Onishi, "The Jacobian
conjecture in two variables", J. Pure Appl. Algebra 37 (1985), 215-227,
DOI 10.1016/0022-4049(85)90099-4 (Crossref record checked).

**URLs read.**
https://api.zbmath.org/v1/document/_search?search_string=Appelgate%20Onishi%20Jacobian%20conjecture%20two%20variables
and https://api.crossref.org/works/10.1016/0022-4049(85)90099-4.
Full text unreachable (ScienceDirect returns 403 to the fetch tool).

**Confidence.** AR (review); the "gcd <= 8" attribution is NV and appears
to be wrong.

## 4. Nagata (1988, 1989)

**Exact statements (zbMATH reviews).**

- "Two-dimensional Jacobian conjecture", in: Algebra and topology, Proc.
  3rd Workshop, Taejon/Korea 1988, KIT Math. Res. Center, 77-98 (zbMATH
  document 4171072). Review: "If gcd(deg(f), deg(g)) = 1 or a prime number
  then K[f,g] = K[x,y]. If deg(f) is a product of two prime numbers then
  K[f,g] = K[x,y]."
- "Some remarks on the two-dimensional Jacobian conjecture", Chinese J.
  Math. 17 (1989), no. 1, 1-7 (zbMATH document 4132310). Review:
  "K[f,g] = K[x,y] if additionally gcd(deg(f), deg(g)) =: d is prime.
  d >= 9 if J(f,g) = 1 and none of deg(f), deg(g) divides the other."

**Translation.** `d` is not prime; `d >= 9` for a counterexample (a
counterexample of minimal gcd has neither degree dividing the other, GGV
2017 Remark 4.2). So "gcd <= 8 implies automorphism" is Nagata 1989 (and,
per GGV 2017, Abhyankar, J. Algebra 320 (2008), Corollary 8.9).

**URL read.**
https://api.zbmath.org/v1/document/_search?search_string=Nagata%20two-dimensional%20Jacobian%20conjecture

**Confidence.** AR (reviews only; the KIT proceedings and Chinese J. Math.
are not online).

## 5. Moh (Crelle 340, 1983)

**Bibliography (verified).** T. T. Moh, sole author, "On the Jacobian
conjecture and the configurations of roots", J. Reine Angew. Math. 340
(1983), 140-212, DOI 10.1515/crll.1983.340.140, Zbl 0525.13011,
MR691964. The project audit file
`prior-art-audit-unrestricted-front-end-20260913.md` lists the authors as
"R. Biggers, T. T. Moh, M. Fried"; EuDML, zbMATH, and every citing paper I
read (GGV, GGHV, Makar-Limanov) give Moh alone. That author list is an error
in the audit.

**Exact statement as cited by primary full texts (Moh's own text was not
reachable: De Gruyter 405, GDZ resolver 404).**

- GGV 2017, p. 2: "Moh in [12], who succeeded in proving that for a
  counterexample (P,Q), max(deg(P), deg(Q)) > 100."
- GGV arXiv:1605.09430, p. 1: "In [15] the author finds that the only
  possible pairs (deg(P), deg(Q)) with both entries lower than 100 are
  (64,48), (50,75), (56,84) and (66,99). Then he discards these four cases
  by hand."
- GGHV arXiv:2204.14178, p. 1: "In [10] the author discards all possible
  counterexamples with max{deg(P), deg(Q)} <= 100 using approximate roots
  of polynomials in two variables, but provides a detailed proof only for
  the smallest case." Their table marks the cases with max 75, 84, 99 as
  "no detail in [10]"; the case 64 is credited to [4, section 3.5], [10]
  and Heitmann [7].
- Makar-Limanov, Serdica 2025, p. 301: "Several authors (see [12, 16, 30])
  showed that if a counterexample exists the total degree of f or g must
  exceed 100" ([12] Heitmann, [16] Moh, [30] L.-C. Wang, Taiwanese J. Math.
  9 (2005) 421-431).

**Translation.** `max(N, M) > 100`, i.e. both degrees `<= 100` is excluded
(the condition is on the maximum, not "both > 100"). Caveat: only the
(48,64) case is proved in detail in Moh; the other three were completed
later (Wang 2005; GGV/GGHV; Nguyen 2025 raises the bound to 104, see
item 15).

**URLs read.** https://eudml.org/doc/152524 ;
https://api.zbmath.org/v1/document/3832081 ; plus the quoting texts above.

**Confidence.** bibliographic FT; theorem statement AR (three independent
primary full texts quote it consistently).

## 6. Heitmann (JPAA 64, 1990)

**Exact statement (zbMATH review, document 4154589, by the reviewer).**
"Let F: C^2 -> C^2 be a map defined by the polynomials F1, F2. [...] In the
paper under review, there are given conditions and restrictions for the
existence of a counterexample. For instance it is necessary to have
gcd(deg(F1), deg(F2)) >= 16." The review also records an equivalent
condition: "Let C be the generic curve defined by F1. Then the differential
dX1/(dF1/dX2) on C can only be exact if the genus of C is zero."

**As quoted in GGV 2017 (full text, p. 2).** Heitmann's Theorem 2.24 gives
the possible corners, "where the two smallest possible corners are
(D,E) = (12,4) and (D,E) = (15,6), and D + E gives the gcd of the total
degrees of P and Q"; GGV quote Heitmann: "Nothing like this appears in the
literature but results of this type are known by Abhyankar and Moh and are
easily inferred from their published work", and add "we do not know how to
do this". GGV arXiv:1605.09430, p. 1: Heitmann's Theorem 2.25 "determines
for possible pairs (deg(P), deg(Q)) various families of the form
(a + bj, c + dj) [...] For example, the family 16(1+2j, 1+3j) yields for
j = 1 the first case found by Moh." GGV 2017 also say the B = 16 corner
(4,12) survives Heitmann's analysis ("we have no nice way to handle these
cases").

**Translation.** `d >= 16`; the two smallest admissible corner data are
`(12,4)` (`d = 16`) and `(15,6)` (`d = 21`); the generic fibre of a
component must have genus 0 for the relevant differential to be exact
(this is the rational-fibre phenomenon of item 14; Nguyen Van Chau 2011
lists Heitmann among those who re-proved Razar's theorem). No statement
about the *number of points at infinity* was located in the review or in
the quoting texts.

**Bibliography.** Raymond C. Heitmann, "On the Jacobian conjecture", J. Pure
Appl. Algebra 64 (1990), no. 1, 35-72, DOI 10.1016/0022-4049(90)90005-3,
MR1055020.

**URLs read.**
https://api.zbmath.org/v1/document/_search?search_string=Heitmann%20Jacobian%20conjecture
; full text unreachable (ScienceDirect 403, CORE 403).

**Confidence.** AR.

## 7. Guccione-Guccione-Valqui, J. Algebra 471 (2017) / arXiv:1401.1784

**Abstract (verbatim, arXiv v3).** "We improve the algebraic methods of
Abhyankar for the Jacobian Conjecture in dimension two and describe the
shape of possible counterexamples. We give an elementary proof of the
result of Heitmann, which states that gcd(deg(P), deg(Q)) >= 16 for any
counterexample (P,Q). We also prove that gcd(deg(P), deg(Q)) != 2p for any
prime p and analyze thoroughly the case 16, adapting a reduction of degree
technique introduced by Moh."

**Formalism (full text).**

- `B := infinity` if JC is true, else `B := min gcd(v_{1,1}(P), v_{1,1}(Q))`
  over counterexamples. "A minimal pair is a counterexample (P,Q) to JC such
  that B = gcd(v_{1,1}(P), v_{1,1}(Q))" (p. 14). Remark 4.2: for a minimal
  pair neither degree divides the other.
- Definition 4.3: "Let m, n in N be coprime with n, m > 1. A pair (P,Q) of
  elements P, Q in L^(l) (respectively P, Q in L) is called an (m,n)-pair
  in L^(l) (respectively in L), if [P,Q] in K^x,
  v_{1,1}(P)/v_{1,1}(Q) = v_{1,0}(P)/v_{1,0}(Q) = m/n and
  v_{1,-1}(en_{1,0}(P)) < 0. An (m,n)-pair (P,Q) is called a standard
  (m,n)-pair if P, Q in L^(1) and v_{1,-1}(st_{1,0}(P)) < 0."
  (`L^(l) = K[x^{1/l}, x^{-1/l}, y]`.)
- Proposition 4.7 (proof, p. 17): by [van den Essen, Cor. 10.2.21] there is
  an automorphism `phi` and `1 <= a <= b` with
  `(a,b) in Supp(phi(P)) subset {(i,j): 0 <= i <= a, 0 <= j <= b}` and
  `l_{1,1}(P) = lambda_P x^a y^b`, `a < b`; a minimal pair becomes an
  (m,n)-pair with the same degrees. Corollary 5.21: if `B < infinity` there
  is a standard (m,n)-pair that is a minimal pair with
  `st_{1,1}(P) = en_{1,0}(P)`.
- Corollary 6.6: "We have B >= 16." Proposition 6.7: for a standard
  (m,n)-pair with `A_0 = (u,v)` (`A_0 = (1/m) en_{rho,sigma}(P)` for the
  relevant direction), "v <= u(u-1) and u >= 4".
- Theorem 7.6: divisibility criterion on the chain of regular corners
  `(A_0,(rho_0,sigma_0)), ..., (A_k,(rho_k,sigma_k))`; in particular (7)
  `d_j | D_j` and `Omega(D_j) >= Omega(d_j) >= j - 1`, where
  `D_j = gcd(a_j, b_j, a_{j-1}, b_{j-1})` and `Omega` counts prime factors
  with multiplicity.
- Corollary 7.9: "Let (P,Q) be a standard (m,n)-pair in L. Write
  (a,b) := (1/m) en_{1,0}(P). Then (a,b) in N x N and gcd(a,b) > 2.
  Furthermore B != p and B != 2p for any prime p."
- Corollary 7.12: "We have B = 16 or B > 20."
- Corollary 7.13 (the `B = 16` shape): `Dir(P) = Dir(Q) =
  {(4,-1),(-2,1),(-1,0),(0,-1)}`, `l_{4,-1}(P) = lambda_P R_0^m` with
  `R_0 = x(xy^4 - lambda_0)^3`, `l_{-2,1}(P) = lambda_P R_1^{4m}` with
  `R_1 = y(xy^2 - lambda_1)`, `en(F) = (3,9)`.
- Remark 7.14 (list "submitted without proof"): if `B <= 50` then
  `A_0 in X := {(4,12),(5,20),(6,15),(6,30),(7,21),(7,35),(7,42),(8,24),
  (8,28),(9,21),(9,24),(9,36),(10,25),(10,30),(10,40),(11,33),(12,28),
  (12,30),(12,33),(12,36),(14,35),(15,35),(18,30)}`;
  `B_0 := (1/m) st_{1,0}(P) in X` or `B_0 = (8,40)` with `A_0 = (4,12)`;
  `B_1 := (1/m) en_{1,0}(P) in X` or in
  `{(8,32),(8,40),(6,18),(6,24),(6,36),(6,42),(9,27)}`; if `B_1 = (8,32)`
  then `B_0 = (8,28)`; if `B_1 = (9,27)` then `B_0 in {(9,21),(9,24)}`.
  GGV note this coincides with Heitmann's Theorem 2.24(1) (coordinates
  swapped) plus five extra pairs.
- Attributions in the introduction (p. 2): `B >= 16` is Heitmann [7];
  `B >= 9` is Abhyankar [3, Cor. 8.9] (J. Algebra 320 (2008)); `B != p` is
  Abhyankar [2, Lemma 6.1] (J. Algebra 319 (2008)); `B != 2p` was announced
  by Abhyankar and appears in Zoladek [15, Thm 4.12], whose Lemma 4.10 "has
  a gap", so Zoladek's `B > 16` and `B > 33` are not established.

**Translation.** `d >= 16`; `d = 16` or `d > 20`; `d` is neither a prime
nor twice a prime; after normalization `N = mB`, `M = nB` with `m, n`
coprime, `> 1`; the top form of `P` is the monomial `x^{ma} y^{mb}` with
`(a,b) = A_0`, `a + b = B`, `a < b`, `a >= 4`, `b <= a(a-1)`,
`gcd(a,b) >= 3`.

**Bibliography.** J. A. Guccione, J. J. Guccione, C. Valqui, "On the shape
of possible counterexamples to the Jacobian Conjecture", J. Algebra 471
(2017), 13-74; arXiv:1401.1784 (v3, 30 May 2016, 71 pp.).

**URLs read.** https://arxiv.org/abs/1401.1784 and
https://arxiv.org/pdf/1401.1784 (pp. 1-5, 14-19, 70-71 rendered; pp. 18-60
text-extracted and searched).

**Confidence.** FT.

## 8. Guccione-Guccione-Valqui, arXiv:1605.09430 (journal 2026)

**Abstract (verbatim).** "We prove that if the Jacobian Conjecture in two
variables is false and (P,Q) is a standard minimal pair, then the Newton
polygon H(P) of P must satisfy several restrictions that had not been
found previously. This allows us to discard some of the corners found in
[GGV, Remark 7.14] for H(P), together with some of the infinite families
found in [Heitmann, Theorem 2.25]".

**Main results (introduction, full text).** With `A' = st` of the edge
below the diagonal and `A'_0 := (1/m) A'`: Theorem 3.6: there exist a
direction `(rho,sigma)` and `(rho,sigma)`-homogeneous `G, R in L` with
`A'_0 = en_{rho,sigma}(R)` and `[G,R] = R^2` (condition (0.1)).
Consequences: (i) "We cannot discard any point below the line 2y = x as
possible A'_0 (Proposition 2.8)"; (ii) "If (a',b') is a possible A'_0, then
b' <= (a' - b' - 1)^2 (Proposition 3.26)"; (iii) "No possible A'_0 can be
of the form rho(n'+1, n') for rho, n' in N (Proposition 3.29)". Section 1
generalizes Cassou-Nogues' result that the support of a component of a
Jacobian pair cannot have an edge of slope 1.

**Bibliography.** arXiv:1605.09430 (v2, 29 Aug 2017). Journal version:
"The lower side of the Newton polygon of hypothetical counterexamples to
the plane Jacobian conjecture", Quaestiones Mathematicae (2026), 1-25,
DOI 10.2989/16073606.2026.2701437, published online 28 July 2026
(Crossref).

**URLs read.** https://arxiv.org/abs/1605.09430 ;
https://arxiv.org/pdf/1605.09430 (pp. 1-3) ;
https://api.crossref.org/works?query.title=lower+side+of+the+Newton+polygon...

**Confidence.** FT (statements as given in the introduction).

## 9. Guccione-Guccione-Horruitiner-Valqui, arXiv:2204.14178

**Abstract (verbatim).** "We list all the pairs (deg(P), deg(Q)) with
max{deg(P), deg(Q)} < 125 for any hypothetical counterexample to the plane
Jacobian Conjecture and discard them all, except the pair (72,108) (and the
symmetric pair (108,72)), thus we confirm the lower bound of 100 obtained
by Moh and raise it up to 108."

**Theorem 2.1 (verbatim).** "If (P,Q) is a counterexample to the Jacobian
Conjecture, then we have either max{deg(P), deg(Q)} >= 125, or
(deg(P), deg(Q)) in {(72,108), (108,72)}."

**Enumeration (Section 2, table).** Ten cases with `max < 125`, given as
`A_0`, `(m,n)`, max:
`(4,12),(3,4),64` [discarded: GGV Pro Math. 2013 sec. 3.5, Moh, Heitmann];
`(4,12),(5,7),112` [GGV 2013 sec. 3.5];
`(5,20),(2,3),75` and `(5,20),(3,2),75` [arXiv:1406.0886 sec. 5; no detail
in Moh]; `(7,21),(2,3),84` [no detail in Moh]; `(8,24),(2,3),96`
[arXiv:1708.07936 Prop. 6.1]; `(8,28),*(3,2),108` [open];
`(8,32),(3,2),120`; `(9,24),(2,3),99` [no detail in Moh];
`(9,27),(2,3),108`. Here `A_0 = (1/m)`(top corner of `P`), `|A_0| = B`, and
`(deg P, deg Q) = (m|A_0|, n|A_0|)`. The remaining five cases are
`(56,84), (66,99), (72,108) [twice], (80,120)`. Section 3 discards
`(80,120)` and `(56,84)`; Section 5 (Theorem 5.1, Corollary 5.7) discards
`(66,99)` and the `(9,27)` subcase of `(72,108)`; Section 6 gives a second
proof for `(56,84)`. Introduction: "For the other case with
(deg(P), deg(Q)) = (72,108) we couldn't solve the corresponding system of
polynomial equations, thus it is left open." and "With enough computing
power we would be able to raise it up from 108 to 125, since there is only
one case left."

**The surviving shape (Proposition 4.3 and its proof, verbatim).**
"Proposition 4.3 (Case (8,28)). If there is a counterexample to the
Jacobian Conjecture in the case (8,28), then there exist P, Q in L^(1) with
[P,Q] = x^2 and one of the following cases holds:
(1) N(P) = {(0,0),(1,0),(8,14),(8,16),(0,8)},
    N(Q) = {(0,0),(2,1),(12,21),(12,24),(0,12)};
(2) N(P) = {(0,0),(1,0),(8,14),(8,16)}, N(Q) = {(0,0),(2,1),(12,21),(12,24)}."
Proof, first sentence: "We first prove that the corners of the polygons of
P and Q in this case are given by {(0,0),(1,0),(8,28),(0,4)}, multiplied by
(m,n) = (3,2)." The lower-right edge `{(1,0),(8,28)}` (slope 4) carries a
leading form of type `x(xy^4 - alpha)^7` (stated in the swapped chart as
"the edge {(28,8),(0,1)} must be of the form y(x^4y - alpha)^7"); the
upper-left edge `{(8,28),(0,4)}` (slope 3) carries `lambda R^{4m}` with
`en(R) = (2,7)` (swapped `(7,2)`), i.e. `R = y(xy^3 - ...)^2`-type. After
the (non-automorphic) morphism `x -> x^{-1}, y -> x^4 y` the polygons
become the ones in (1)/(2) above with `[P,Q] = x^2`.

**Translation.** `max(N,M) >= 125` or `{N,M} = {72,108}`; in the surviving
case `d = 36`, `(m,n) = (3,2)`, and (before the non-automorphic morphism)
the degree-108 component has top monomial `x^24 y^84 = (x^2 y^7)^12`, the
degree-72 component `x^16 y^56 = (x^2 y^7)^8`; the full polygons are
`3 * {(0,0),(1,0),(8,28),(0,4)}` and `2 * {(0,0),(1,0),(8,28),(0,4)}`.
See items 22-23.

**Bibliography.** J. A. Guccione, J. J. Guccione, R. Horruitiner,
C. Valqui, arXiv:2204.14178 (v1, 29 Apr 2022, 25 pp., 11 figures). No
journal version found in Crossref (searched 13 Sep 2026).

**URLs read.** https://arxiv.org/abs/2204.14178 ;
https://arxiv.org/pdf/2204.14178 (pp. 1-13, 24-25 rendered; pp. 10-12 and
14-23 text-extracted).

**Confidence.** FT.

## 10. Orevkov (1986/87); Domrina-Orevkov (1998); Domrina (2000)

**Orevkov, "On three-sheeted polynomial mappings of C^2".** Abstract: "It is
proved that the Jacobian of a 3-fold polynomial mapping C^2 -> C^2 cannot
be constant". Theorem 1.1 (verbatim): "The Jacobian of a two-sheeted or
three-sheeted polynomial mapping C^2 -> C^2 vanishes." (p. 1: "In other
words, the multiplicity N of the above mapping cannot equal to two or
three"; multiplicity = number of preimages of a generic point.) Izv. AN
SSSR Ser. Mat. 50 (1986), no. 6, 1231-1240; Math. USSR-Izv. 29 (1987),
587-596. URL: https://www.math.univ-toulouse.fr/~orevkov/jc86.pdf (author's
English PDF, pp. 1-2 read). Confidence: FT.

**Domrina-Orevkov, "On four-sheeted polynomial mappings of C^2. I. The
case of an irreducible ramification curve".** Theorem (announced,
verbatim): "If the topological degree of a polynomial mapping
f: C^2 -> C^2 is four then the jacobian of f can not be a nonzero
constant." "In this paper we prove a particular case of this theorem,
namely when f has one dicritical component. [...] The complete proof of the
theorem will appear in the next paper." Theorem 0.2: "There is no
four-sheeted locally invertible polynomial mapping f: C^2 -> C^2 with one
dicritical component." Remark (p. 2): "it seems to be very probable that
using the methods of the present paper one could prove that the
topological degree of a potential counter-example to the Jacobian
Conjecture must be >= 9. Note that the degrees of polynomials defining the
mapping of topological degree 9 should be (48,64). These are exactly the
numbers appearing in [Moh] as the first difficult case." Mat. Zametki 64
(1998), no. 6, 847-862; Math. Notes 64 (1998), 732-744,
DOI 10.1007/BF02313031, zbMATH 1407597. URL:
https://www.math.univ-toulouse.fr/~orevkov/do.pdf (pp. 1-2 read).
Confidence: FT.

**Domrina, "On four-sheeted polynomial mappings of C^2. II. The general
case".** Abstract (Math-Net.Ru): "There are no four-sheeted polynomial
mappings of C^2 into itself whose Jacobian is a non-zero constant." Izv.
Ross. Akad. Nauk Ser. Mat. 64 (2000), no. 1, 3-36; Izv. Math. 64 (2000),
no. 1, 1-33, DOI 10.1070/im2000v064n01ABEH000273, zbMATH 1517522; short
version Math. Notes 65 (1999), no. 3, 386-389 (zbMATH 1470981). URL:
https://www.mathnet.ru/php/archive.phtml?wshow=paper&jrnid=im&paperid=273&option_lang=eng
Confidence: AR (abstract).

**Related.** G. V. Egorov, "Branched coverings over C^2 and the Jacobian
conjecture", Math. Notes 76 (2004), no. 1-2, 161-169 (Crossref; zbMATH
2121455): constructs topological (non-algebraic) coverings; no new bound
on `mu` located (review unavailable).

**Translation.** `mu != 2, 3` (Orevkov) and `mu != 4` (Domrina), hence
`mu >= 5` for a counterexample. `mu >= 9` is a stated expectation, not a
theorem. Makar-Limanov 2021 (item 11) gives an *upper* bound on `mu`.

## 11. Makar-Limanov (2021, 2025 Serdica, 2025 Israel J. Math.) and Makar-Limanov-Trakhtenberg (2024/2026)

**(a) "On the Newton polytope of a Jacobian pair", arXiv:2106.06869;
"On the Newton polyhedron of a Jacobian pair", Izv. Math. 85 (2021), no. 3,
457-467, DOI 10.1070/IM9067.** Abstract (verbatim, arXiv): "The Newton
polytope related to a 'minimal' counterexample to the Jacobian conjecture
is introduced and described. This description allows to obtain a sharper
estimate for the geometric degree of the polynomial mapping given by a
Jacobian pair and to give a new proof of the Abhyankar's two
characteristic pair case." Setting (introduction, verbatim): "there exists
an automorphism xi of C[x,y] such that the Newton polygon N(xi(f)) of xi(f)
contains a vertex v = (m,n) where n > m > 0 and is included in a trapezoid
with the vertex v, edges parallel to the y axis and to the bisectrix of
the first quadrant adjacent to v, and two edges belonging to the
coordinate axes [...] This was improved quite recently by Pierrette
Cassou-Nogues who showed that N(f) does not have an edge parallel to the
bisectrix." Minimality: "deg_y(g) > deg_y(f), and that deg_y(f) does not
divide deg_y(g) (otherwise we can replace the pair f, g by a 'smaller'
pair f, g - c f^k)". Main content (ar5iv summary, not verbatim): the Newton
polytope of the irreducible dependence `P(x,F,G) = 0` has all vertices in
the coordinate planes `FOx`, `GOx`, two horizontal right-triangle faces and
trapezoidal side faces, "no slanted edges"; geometric degree estimate
`[C(x,y) : C(f,g)] < (n - m) n b_0 / (n(a_0 + b_0) - a_0)` with
`a_0/b_0 = deg_y(f)/deg_y(g)` in lowest terms, improving Yitang Zhang's
`m + n`; consequence `n - m > 6`; new proof that a pair with exactly two
characteristic pairs cannot be a counterexample. URLs:
https://ar5iv.labs.arxiv.org/html/2106.06869 ; https://arxiv.org/pdf/2106.06869
(pp. 1-3 read). Confidence: FT for abstract/setting; AR for the theorem
details (summarizer paraphrase of the full text).

**(b) "On the shape of a counterexample to the two-dimensional Jacobian
conjecture", Serdica Math. J. 51 (2025), no. 3-4, 299-314,
DOI 10.55630/serdica.2025.51.299-314 (received 12 Aug 2025, accepted
6 Nov 2025).** Full text read. Abstract: "In this paper further information
on the shape of the Newton polygon of f if the pair f, g is a
counterexample to JC is obtained." Results: Lemma on divisibility ("If
J(rho,tau) = rho where rho, tau are w-homogeneous, w(rho) > 0, w(tau) > 0
and rho is not a monomial then w(rho) doesn't divide w(tau)"); Lemma on
dependence (leading `(alpha,beta)`-forms of `f, g` are algebraically
dependent for a counterexample); Remark 4: `deg_x(f(x,0)) > 1`; Lemma on
similarity (`N(g)` homothetic to `N(f)` with coefficient
`lambda = deg_y g / deg_y f`); definition of *admissible* right edges
(right edges with a vertex above the bisectrix); Theorem 1: "For a reduced
f there are no counterexamples with deg_y(f) = 2 deg_x(f) and vertical
edge v_1."; Theorem 2: "If f is reduced and
v_0 = (prod_{i=1}^k p_i^{delta_i})(a,b) where all p_i are prime numbers and
gcd(a,b) = 1 then N(f) has at most sum_i delta_i - 1 admissible edges."
The introduction contains no (72,108) corner data. URL:
https://serdica.math.bas.bg/index.php/serdica/article/download/300/153
(all 16 pages read). Confidence: FT.

**(c) "A Jacobian mate defines the Jacobian pair", Israel J. Math. (2025),
DOI 10.1007/s11856-025-2863-6 (online 25 Nov 2025 per search); MPIM
preprint 2022-48.** Abstract (verbatim, preprint): "A polynomial
f in C[x,y] is a Jacobian mate if the Jacobian J(f,g) = 1 for some
g in C[x,y]. [...] In this note we will check that if f is given then the
subalgebra C[f,g] is known and that g can be recovered up to a summand
which is a polynomial in f." Mechanism: expansion
`g = sum_{i<kappa} c_i f^{lambda_i} + g_kappa` in the algebra `A` of
asymptotic series in `y` with Laurent-polynomial coefficients in `x`, using
the "Lemma on radical. If r in Q is a rational number, |a| = c x^l y^k,
c in C, and |a|^r in A then a^r in A." URL:
https://archive.mpim-bonn.mpg.de/id/eprint/4771/1/mpim-preprint_2022-48.pdf
(pp. 1-4 text-extracted). Journal pagination not verified (Springer blocks
the fetch tool). Confidence: FT (preprint); journal data NV.

**(d) Makar-Limanov-Trakhtenberg, "Properties of a Jacobian mate", MPIM
Preprint 2024-33 (submitted 6 Dec 2024); Sao Paulo J. Math. Sci. 20 (2026),
DOI 10.1007/s40863-025-00520-4 (journal record from the project audit and a
search hit; not independently opened).** Abstract (verbatim): "In this note
we will assume that a counterexample to JC exists and obtain additional
restrictions on f." Content (text-extracted): Newton resolution chain
`f_0 = f, f_1, ..., f_s` with edges `e'_i -> e_i`, algebras
`A_i, B_i, C_i`; "Integrality conditions" (`k_i = c_i nu_i in Z`;
`mu'_{i+1}, mu_{i+1} in (1/Delta_i) Z`); "Lemma on radical. If r in Q and
f_i(e'_i)^r in C_i then f_i^r in A_i." (proof by the binomial series);
"Lemma on divisibility. If J(f_i(e'_i), h_i) = f_i(e'_i) then w_i(f_i)
doesn't divide w_i(h_i)."; "Lemma on sub-expansion" (the expansion of `g_i`
relative to `e'_i` is a sub-expansion of the one relative to `e'_{i-1}`);
"Corollary [...] we have the polynomiality conditions:
f_i(e_i)^{k_j/nu_j} in B_{i+1} if j > i."; "Complexity of a counterexample":
with leading vertex `(m,n)` and `D = m + n`, `f(e'_0) = phi_0^{d_0}` with
`d_0 > 1`, so "D cannot be a prime number"; `d_0 != gcd(m,n)`;
`dv(phi_0) = delta(a_0,b_0)`, `delta > 1`, `D = d_0 delta (a_0 + b_0)`
"and D is the product of at least three primes"; "if e'_i is not the
principal edge and d_i is a prime number then e'_{i+1} is the principal
edge"; an "Algorithm" section: "We can use the technique developed in the
previous sections in order to construct potential counterexamples which
this technique doesn't reject." No degree-reduction or contradiction
theorem is derived; the paper is a filter plus an algorithm. URL:
https://archive.mpim-bonn.mpg.de/id/eprint/5148/1/mpim-preprint_2024-33.pdf
(24 pages text-extracted and searched). Confidence: FT (preprint).

**Translation.** (a) upper bound on `mu` in terms of the leading vertex;
`n - m > 6` for the leading vertex `(m,n)` of the normalized `f`; two
characteristic pairs excluded. (b) restrictions on admissible right edges;
`deg_y f = 2 deg_x f` with a vertical edge excluded. (c) `g` is determined
by `f` modulo `C[f]`. (d) `N = m + n` (total degree of the normalized mate)
is a product of at least three primes; polynomiality of rational powers of
edge forms along the resolution chain.

## 12. Lee-Li, "Magnus' formula revisited" I-IV

- I: W. E. Hurst, K. Lee, L. Li, G. D. Nasr, Rocky Mountain J. Math. 53
  (2023), no. 3, 791-806, DOI 10.1216/rmj.2023.53.791; arXiv:2201.06613.
  Abstract (verbatim): "We show a more general version of Magnus' formula
  and prove a special case of the two-dimensional Jacobian conjecture as
  its application." Confidence: AR (abstract + journal page).
- II: J. Glidewell, W. E. Hurst, K. Lee, L. Li, arXiv:2205.12792 (v2, 21 Jun
  2022). Abstract (verbatim): "inspired by cluster algebras, we introduce a
  sequence of new conjectures including the remainder vanishing conjecture.
  This makes the generalized Magnus' formula become a useful tool to show
  the two-dimensional Jacobian conjecture. In the forthcoming paper(s), we
  plan to prove the remainder vanishing conjecture." Confidence: AR.
- III: Glidewell, Hurst, Lee, Li, Contemporary Mathematics 791 (2024)
  (author's homepage https://sites.google.com/view/kyungyong-lee/); no arXiv
  number found; content not read. Confidence: NV.
- IV: K. Lee, L. Li, arXiv:2408.01279 (v1, 2 Aug 2024). Abstract
  (verbatim): "Let (F,G) be a Jacobian pair with d = w-deg(F) and
  e = w-deg(G) for some direction w. A generalized Magnus' formula
  approximates G as sum_{gamma >= 0} c_gamma F^{(e-gamma)/d} for some
  complex numbers c_gamma. We develop an approach to the two-dimensional
  Jacobian conjecture, aiming to minimize the use of terms corresponding to
  gamma > 0. As an initial step in this approach, we define and study the
  inner polynomials of F and G. The main result of this paper shows that
  the northeastern vertex of the Newton polygon of each inner polynomial is
  located within a specific region. As applications of this result, we
  introduce several conjectures and prove some of them for special cases."
  Full-text (HTML) structure: Theorem 3.2 (attributed to older literature)
  gives, for a non-bijective Jacobian pair, an automorphism after which the
  augmented Newton polygon of one component has a vertex `(m,n)` and lies
  in `Rect_{m,n}`; Corollary 3.3 makes it exactly the rectangle; Theorem 5.8
  locates the NE vertex of each inner polynomial in a region bounded by
  `0 <= y < (a-1)n/a` and slope inequalities; Conjectures A-E with
  A <= B <= C <= D (D: the innermost polynomial `Z` is zero), each implying
  JC2; Conjecture 5.7 proved when `e/d > (n-m)/a - 1` (Corollary 5.11).
  URL: https://arxiv.org/html/2408.01279. Confidence: FT (structure and
  statements via the HTML), abstract verbatim.

**Translation.** No new numerical constraint on `N, M, d, mu`; a reduction
programme (rectangle normalization + remainder vanishing).

## 13. Abhyankar-Moh (1973, 1975), Abhyankar (1977, 1994, 2008), Moh (1983)

- Abhyankar-Moh, "Newton-Puiseux expansion and generalized Tschirnhausen
  transformation I, II", J. Reine Angew. Math. 260 (1973), 47-83; 261
  (1973), 29-54 (zbMATH 3427498): approximate roots and "plane curves with
  one place at infinity". Confidence: AR.
- Abhyankar-Moh, "Embeddings of the line in the plane", J. Reine Angew.
  Math. 276 (1975), 148-166 (zbMATH 3518934). Main Theorem: if
  `k[u,v] = k[Z]` with `deg u = m`, `deg v = n`, then `m | n` or `n | m`.
  The review adds: "The Jacobian condition implies that f1, f2 have at most
  two points at infinity ... if it can be deduced that the Jacobian
  condition implies that f1, f2 have at most one point at infinity, then
  the Jacobian problem has an affirmative answer." Confidence: AR.
  The geometric form is in Le-Weber 1994 (item 14): "Corollary. Let
  F = (f,g) be a polynomial map [with] F'(x) invertible [everywhere] and
  suppose that f is a locally trivial topological fibration on C. Then F is
  invertible" (proved from the embedding theorem; FT).
- Abhyankar, "Lectures on expansion techniques in algebraic geometry",
  TIFR Lectures 57 (1977), notes by Balwant Singh (zbMATH 764808): review
  records the "two characteristic pairs" case of the Jacobian problem as
  solved positively. Confidence: AR.
- Abhyankar, "Some remarks on the Jacobian question", Proc. Indian Acad.
  Sci. Math. Sci. 104 (1994), 515-542 (zbMATH 695821): same two
  characteristic pairs case, pseudo-approximate roots. Confidence: AR.
- Abhyankar, "Some thoughts on the Jacobian conjecture" I, II, III,
  J. Algebra 319 (2008), 493-548 and 1154-1248; 320 (2008), 2720-2826 (Zbl
  1139.14046, 1139.14047, 1162.14041): Jacobian pairs are automorphisms
  when the number `H` of characteristic pairs satisfies `H <= 2`, or `H = 3`
  with `d_3 <= 4` ("plus epsilon"); Part III proves shape results (Theorem
  8.1) and equivalent conditions (Theorem 5.9), preparing the "three minus
  epsilon" case; per GGV, Part II Lemma 6.1 gives `gcd != p` and Part III
  Corollary 8.9 gives `gcd >= 9`. Confidence: AR.
- Moh 1983: see item 5 (root configurations, `max(N,M) > 100`).

**Translation.** A counterexample has at most two points at infinity, at
least three characteristic pairs (two are excluded), and none of its
components has one place at infinity (Abhyankar-Moh + Le-Weber corollary).

## 14. Rational generic fibres: Razar (1979), Kaliman (1993), Le-Weber (1994/95), Le (2008), Nguyen Van Chau (2011)

- Razar, "Polynomial maps with constant Jacobian", Israel J. Math. 32
  (1979), 97-106, DOI 10.1007/BF02764906 (zbMATH 3630892, no review text).
  Statement as quoted in Nguyen Van Chau 2011 (ar5iv, introduction):
  a Keller map `(P,Q)` is invertible if all fibres of `P` are irreducible
  rational curves; "reproved by Heitmann, Le and Weber, Friedland, and
  Nemethi and Sigray". Confidence: AR (secondary).
- Kaliman, "On the Jacobian conjecture", Proc. Amer. Math. Soc. 117 (1993),
  no. 1, 45-51, DOI 10.1090/S0002-9939-1993-1106179-7, Zbl 0782.13017.
  Review (Dolgachev, verbatim): "The author proves that the Jacobian
  conjecture in dimension 2 follows from the following statement: Let
  (p,q): C^2 -> C^2 be a polynomial map with the jacobian J(p,q) = 1.
  Suppose that for each c in C the fiber {p = c} is irreducible. Then the
  mapping (p,q) is invertible." Confidence: AR.
- Le Dung Trang and C. Weber, "A geometrical approach to the Jacobian
  conjecture for n = 2", Kodai Math. J. 17 (1994), no. 3, 374-381,
  DOI 10.2996/kmj/1138040028 (zbMATH 729227). Full text pp. 374-375:
  Corollary above; and "Conjecture. Suppose that f: C^2 -> C is not a
  locally trivial topological fibration on C. Then, for any complex
  polynomial function g, the Jacobian J(f,g) cannot be a non-zero
  constant." (equivalent to JC2). Confidence: FT.
- Le Dung Trang and C. Weber, "Polynomes a fibres rationnelles et
  conjecture jacobienne a 2 variables", C. R. Acad. Sci. Paris Ser. I 320
  (1995), no. 5, 581-584 (zbMATH 817389, review by Krasinski): a new
  geometric proof that if `(f,g)` has nonzero constant Jacobian and `f` has
  only rational irreducible fibres then `(f,g)` is an automorphism.
  Confidence: AR.
- Le Dung Trang, "Simple rational polynomials and the Jacobian
  conjecture", Publ. RIMS 44 (2008), no. 2, 641-659,
  DOI 10.2977/PRIMS/1210167339 (zbMATH 5310673, review by Nollet):
  hypothesis: `f` is *simple* (the dicritical components of its
  compactification have degree one), has generically rational fibres and is
  not a locally trivial fibration; conclusion: `f` cannot belong to a
  Jacobian pair, so JC holds for `F = (f,g)` with `f` simple with
  generically rational fibres. Confidence: AR.
- Nguyen Van Chau, "Pencil of irreducible rational curves and plane
  Jacobian conjecture", Ann. Polon. Math. 101 (2011), no. 1, 47-53;
  arXiv:0905.3939v3. Abstract (verbatim): polynomial maps `F = (P,Q)` "with
  finite fibres and satisfying the condition that all of the curves
  aP + bQ = 0, (a:b) in P^1, are irreducible rational curves [...] is
  invertible if (0,0) is a regular value of F or if the Jacobian condition
  holds." Confidence: AR.

**Translation.** For a counterexample: some fibre of every component is
reducible or non-rational (Razar/Le-Weber); JC2 is equivalent to the
irreducible-fibre case (Kaliman); no component is a locally trivial
fibration (Le-Weber 1994) nor a simple polynomial with rational generic
fibres (Le 2008); the pencil `aP + bQ` contains a reducible or non-rational
member (Nguyen Van Chau 2011).

## 15. New results 2023 - September 2026

Method: arXiv full-text search for "Jacobian conjecture" (50 newest, back
to July 2021), title searches "Keller map(s)" and "Jacobian pair(s)/mate",
plus Crossref, Wikipedia, Tao's blog and The Conversation for the July 2026
events. Items with direct JC2 content first.

**Peer-reviewed / published.**

- Thuy Nguyen, "Some classes satisfying the 2-dimensional Jacobian
  conjecture and a proof of the complex conjecture until degree 104",
  Quaestiones Math. 48 (2025), no. 9, 1291-1305,
  DOI 10.2989/16073606.2025.2482655; arXiv:1902.05923 (v5, 27 Mar 2025).
  Abstract: "by Newton polygon technique, we prove that the complex
  conjecture is true until degree 104, improving Moh boundary (degree 100)
  since 1983." Consistent with GGHV (no admissible case has max in
  101..107); GGHV do not cite it. Confidence: AR.
- Makar-Limanov, Serdica 2025; Makar-Limanov, Israel J. Math. 2025;
  Makar-Limanov-Trakhtenberg, Sao Paulo J. Math. Sci. 2026: item 11.
- GGV, Quaestiones Math. 2026 (journal version of arXiv:1605.09430): item 8.
- Hurst-Lee-Li-Nasr, Rocky Mountain J. Math. 2023; Glidewell-Hurst-Lee-Li,
  Contemp. Math. 791 (2024): item 12.
- L. O. Rodriguez Diaz, "On the origin of the Jacobian conjecture",
  C. R. Math. 364 (2026), 363-370, DOI 10.5802/crmath.831;
  arXiv:2512.23614 (29 Dec 2025). Abstract (verbatim): "the statement of
  the conjecture is precisely the main result of a paper published by
  L. Kraus in 1884. Although the final step of Kraus's proof is flawed, the
  ideas he introduced anticipated approaches to the problem that would
  only emerge more than a century later. Interestingly, the root of Kraus's
  error remains the principal obstacle to algebro-geometric approaches:
  controlling the ramification at infinity." Confidence: AR (item 21).
- F. Braun, J. Gwozdziewicz, F. Fernandes, B. Orefice-Okamoto, "A sharp
  degree bound in the real Jacobian conjecture", arXiv:2605.12302 (May
  2026): *real* plane maps `F = (p,q)`; injective when `deg p <= 6`,
  non-injective example with nowhere-vanishing Jacobian at `deg p = 7`.
  Real case only; no bearing on the complex JC2. Confidence: AR (listing).
- W. Bartenwerfer, "The Cremona problem in dimension 2", Arch. Math. 119
  (2022), 53-62: a *published* claimed proof of JC2, refuted by
  S. Brzostowski and T. Krasinski, "A note on the paper 'The Cremona
  problem in dimension 2' by Wolfgang Bartenwerfer", arXiv:2306.03996
  (6 Jun 2023): "presented a flawed attempt at proving the Jacobian
  Conjecture." Makar-Limanov (Serdica 2025) calls it "the last published
  wrong proof". Status: REFUTED. Confidence: AR.

**arXiv preprints (unrefereed).**

- V. Moskowicz, "There are no Keller maps having prime degree field
  extensions", arXiv:2407.13795 (16 Jul 2024, 8 pp., no journal).
  Abstract (verbatim): "We prove that there is no Keller map with
  [k(x,y) : k(p,q)] prime." If correct this gives `mu` composite, hence
  with item 10 `mu >= 6`. UNVERIFIED CLAIM: the HTML shows the key step in
  Case 1 relies on a MathOverflow answer (cited as "Answer 2.21") to the
  author's own open question, not on a refereed source. Confidence: AR
  (abstract); status unrefereed.
- V. Ramirez, C. Valqui, "The Groebner basis and solution set of a
  polynomial system related to the Jacobian conjecture", arXiv:2506.05697
  (6 Jun 2025): Groebner basis and complete solution set of the GGV system
  (arXiv:1406.0886) in the parametric case `n = 3`, `3 !| m`, `nu_i = 0`
  for `i > 0`; the HTML introduction claims no consequence for degree
  bounds and does not treat the (72,108) system. Confidence: AR.
- T. Shaska, "Graded Keller maps and the Jacobian Conjecture",
  arXiv:2607.20210 (v2, 25 Jul 2026): equivariant (graded) Keller maps with
  positive weights are automorphisms; "in dimension two the same holds for
  every sign pattern". Confidence: AR.
- K. Kistner, T. Shaska, arXiv:2608.02863 (orbits/fields of definition of
  graded Keller maps); T. Prellberg, arXiv:2608.12543; W. Zhang,
  arXiv:2609.10180 (Keller maps and holonomic D-modules); P. Migus,
  arXiv:2607.21572 (generic degrees of real Keller maps; notes dimension
  two open); T. Kowalczyk, arXiv:2608.12294 (real JC in degree 7);
  L. Pissolato, arXiv:2608.19069 (Zariski-density of maps satisfying JC);
  Z. Jelonek, arXiv:2607.20597 and F. Xavier, arXiv:2606.22041 (components
  of Jacobian-one maps generically contain non-automorphisms for `n >= 3`);
  J. Zwart, arXiv:2511.16561 (expository, Mathieu's approach);
  Hamada-Kato-Komiya, arXiv:2502.10769 (Tate-algebra version); J. Lang,
  arXiv:2310.15199 (characteristic-p approaches); Tian-Cen,
  arXiv:2304.00508 (real, Newton diagram). None gives a new constraint on
  complex `N, M, d, mu`. Confidence: AR (listing summaries).
- Characteristic-2 "separable Jacobian conjecture" counterexamples:
  Huq-Kuruvilla, arXiv:2607.20968 (three variables) and Mondello,
  arXiv:2608.02634 (an explicit degree-two counterexample *in dimension
  two over characteristic 2*). Not over `C`; irrelevant to JC2 over `C`
  but easily misread. Confidence: AR (listing).
- Borisov-Gabber-Vasiu, "On endomorphisms of affine spaces and the
  Jacobian problem", arXiv:2609.05746 (Sep 2026): counterexamples to
  Adjamagbo's variant in dimensions `>= 3`. Confidence: AR (listing).

**The July-August 2026 counterexamples (dimension >= 3).**

- L. Alpoge posted an explicit three-variable Keller map on X on 19 July
  2026 (credited to Claude Fable 5); components of degrees (7,6,4),
  Jacobian identically `-2`, generically three-to-one
  (`F(0,0,-1/4) = F(1,-3/2,13/2) = F(-1,3/2,13/2) = (-1/4,0,0)`). Sources:
  Tao's post; Wikipedia; The Conversation. Alpoge's own arXiv author page
  lists no 2026 paper (checked https://arxiv.org/a/alpoge_l_1).
- T. Tao, "A digestion of the Jacobian conjecture counterexample", blog,
  21 July 2026: confirms `det DF = -2`, non-injectivity, and states that
  "the conjecture remains open in two dimensions". URL:
  https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/
  Confidence: FT (blog).
- S. Gao, "Counterexamples to the Jacobian conjecture in dimensions greater
  than two", arXiv:2608.00222 (31 Jul 2026): generalizes the "tangent
  sweep" mechanism (Gallagher 20 Jul, Speyer 23 Jul) to every dimension
  `> 2` with arbitrarily large geometric degree; explicit maps in
  dimensions 3-5 (3D geometric degree 4; 4D degrees 5, 10; 5D degrees 6,
  12); "the two-dimensional case remains open and is untouched by the
  counterexamples discussed here." No withdrawal/erratum on the abstract
  page. Confidence: AR (abstract + HTML intro).

**Claimed full proofs of JC2 encountered (all UNVERIFIED CLAIMS).**

- GitHub `AEjonanonymous/Jacobian-Conjecture-2D` ("Formal Resolution of the
  Two-Dimensional Jacobian Conjecture in Lean 4 via Graded Differential
  Operators", J. Reed, 2026, Zenodo deposit). The Lean file
  `JacobianConjecture2D.lean` (4.6 KB, no `sorry`/`axiom`) proves only
  `jacobian_conjecture_2d_established : coeff 0 (jacobian P Q) != 0` under
  the hypothesis that the Jacobian is the nonzero constant `c` -- a
  restatement of the hypothesis, not JC2. Status: statement vacuous
  relative to JC2; no external review.
- Yucai Su, "Proof of two-dimensional Jacobian conjecture", arXiv
  math/0512268: 31 versions 2005-2007, final version withdrawn ("This paper
  is cancelled"); re-posted on Preprints.org (DOI
  10.20944/preprints202212.0171.v1/v2, 2022-2023). Status: withdrawn from
  arXiv; not accepted.
- J.-Y. Charbonnel, "Integral curves and Jacobian Conjecture",
  arXiv:2304.14675: v5 (6 Aug 2026) withdrawn, comment "The main result is
  not true".
- Bartenwerfer 2022: refuted (above).
- Y. Xu, arXiv:2209.01451 (2022, "generalized Jacobian conjecture over the
  reals" via Brouwer degree): outside the window; no journal; not
  examined.

## 16. Abhyankar-Assi (1999, 2002)

**"Jacobian of meromorphic curves", arXiv math/9901098 (22 Jan 1999);
Proc. Indian Acad. Sci. Math. Sci. 109 (1999) (volume/pages per the
project audit, DOI 10.1007/BF02841532; not independently opened).**
Setting (p. 1, verbatim): "let F and G be meromorphic curves, i.e.,
polynomials in Y over the (formal) meromorphic series field k((X))",
`J(F,G) = F_X G_Y - F_Y G_X`; "In terms of the contact structure of F and G,
we shall produce a factorization of J(F,G)"; tools: Newton polygon,
characteristic sequences, contact sets from Abhyankar's 1977 Kyoto paper.
Abstract: "The contact structure of two meromorphic curves gives a
factorization of their jacobian." Confidence: FT (pp. 1-2).

**"Jacobian pairs", arXiv math/0209159 (13 Sep 2002, 41 pp.).** Setting:
`R = k((X))[Y]`, `k` algebraically closed of characteristic 0; "meromorphic
jacobian pairs, i.e., pairs of polynomials in one variable, with
coefficients meromorphic series in a second variable, whose jacobian
relative to the two variables depends only on the second variable"
(abstract). Invariants: intersection multiplicity `int(F,G)`, residue,
alpha/beta invariants (`alpha(F,G)` = set of relative irregular values,
`beta(F,G)` = relative excess intersection), `alphabar`, `betabar`.
Identities: beta-jacobian identity (2.1): for `F in R` `k`-monic of
`Y`-degree `N` and `G` with `GCD(F, G - c) = 1` for all `c`,
`int(F, J(E,G)) = int(F,G) + int(F, E_Y) - N + beta(F,G)`, `E = rad(F)`;
beta-derivative (2.2) and betabar-derivative (2.3) identities.
Section 7 (verbatim): "here are two meromorphic jacobian conjectures for
F, G in R of Y-degrees N and M respectively. CONJECTURE I:
J(F,G) = 0* X^{-2} => beta(F,G) = 0 not in alpha(F). CONJECTURE II:
J(F,G) = 0* X^{-2} => either M | N or N | M." (`0*` = an unspecified
element of `k^x`.) Remark (7.1): Conjecture II fails for fractional
meromorphic coefficients (`F = Y^3 + (3/2)X^{-1/2}Y`, `G = Y^2 + X^{-1/2}`,
`J = (-3/4)X^{-2}`, `M = 2`, `N = 3`). Remark (7.2)/(8.9): both conjectures
imply the algebraic JC (`J = -X^{-2} J'` after the substitution relating
`(f,g) in k[X,Y]` to `(F,G)`), and the algebraic JC is equivalent to
AJC**: "if f, g in R_2 are Y-monic of Y-degrees N > 0 and M > 0 such that
J(f,g) = 0* then either M | N or N | M". Section 8 (solved cases of
Conjecture I, all for polynomial `f, g in R_2 = k[X,Y]`): No Deficit
Intersection Theorem (8.4): `J(f,g) = 0*` and `beta(f,g;A) = 0 not in
alpha(f;A)` imply `f` is a uniline and `k[f,g] = R_2`; No Affine Irregular
Value Theorem (8.5); One Affine Irregular Value Theorem (8.6):
`|alpha(f,g;A)| - 1 = 0 not in alpha(f;A)` implies `J(f,g) not in k^x`.
Section 9-10 revisit the Newton polygon ("a parallelness property for the
Newton Polygons of two meromorphic curves whose jacobian depends only on
one of the variables"). No "coprime degrees" or "two characteristic pairs"
theorem for meromorphic pairs was located in the extracted Sections 5-11.
URLs: https://arxiv.org/abs/math/0209159 ; https://arxiv.org/pdf/math/0209159
(pp. 1-7 rendered; pp. 15-41 text-extracted). Confidence: FT.

**Coverage of the project's chart.** The project's `A, B in C((z))[t]` with
`J_{z,t}(A,B) = c z^{Delta-1}` is a meromorphic Jacobian pair in
Abhyankar-Assi's sense (Jacobian in `k((X))`), so their identities
(Sections 1-6, 9-10) apply verbatim with `X = z`, `Y = t`. Their two
*conjectures* and the solved cases of Section 8 are stated only for
`J = (unit) X^{-2}` (the exponent produced by the standard substitution
from the polynomial case) and, in Section 8, only for polynomial `f, g`;
they do not cover general `Delta`.

## 17. Nguyen Van Chau (2004, 2011)

**"Note on the Jacobian condition and the non-proper value set", Ann.
Polon. Math. 84 (2004), no. 3, 203-210 (zbMATH 2159623); arXiv
math/0305088 (6 May 2003), arXiv title "Non-proper value set and the
Jacobian condition".** Abstract (verbatim): "The non-proper value set of a
nonsingular polynomial map from C^2 into itself, if non-empty, must be a
curve with one point at infinity." Theorem 1 (verbatim): "Suppose
f = (P,Q) is a polynomial map of C^2 with J(P,Q) = const. != 0,
deg P = Kd and deg Q = Ke, gcd(d,e) = 1, P and Q are monic in y, [...]
If the non-proper value set A_f is not empty, then every irreducible
component of A_f can be parameterized by polynomial maps of the form
xi -> (A xi^{md} + lower terms in xi, B xi^{me} + lower terms in xi),
m in N." Corollary 1: `R_0(u,v) = C (A^e u^e - B^d v^d)^M + sum_{id+je<Mde}
c_{ij} u^i v^j`; Corollary 2: `A_f` "is a curve with one point at infinity
and the irreducible branches at infinity of A_f have Newton-Puiseux series
of the form u = c v^{d/e} + lower terms in v with coefficients c to be
d-radicals of B^d/A^e". Introduction cites [C] for the earlier
observation that components of `A_f` are parametrized with
`deg p / deg q = deg P / deg Q` ("degree-ratio inheritance"). "Dicritical
series" does not occur in this paper. URL: https://arxiv.org/pdf/math/0305088
(pp. 1-2 read). Confidence: FT.

**2011 paper.** Item 14.

**Translation.** For a counterexample the non-proper value set is a
nonempty curve with one point at infinity whose branches at infinity are
`u ~ c v^{d/e}` with `d/e = N/M` in lowest terms.

## 18. Chang-Wang (JPAA 119, 1997)

Hai-Chau Chang and Lih-Chung Wang, "On group structure associated to
Jacobian pairs with mixed leading forms", J. Pure Appl. Algebra 119 (1997),
no. 1, 1-11 (zbMATH 1025716, review by T. de Jong). Review (paraphrased by
the fetch tool): a transformation group acts by changes of variables on
Jacobian pairs "of mixed type" (leading forms of a particular mixed form,
the case left open by the JC); in the "A-expansion" of such pairs certain
coefficients are invariant under the group action; the paper reproves
results of Moh and works towards excluding mixed-type pairs. The exact list
of invariant Laurent coefficients could not be extracted (review truncated;
full text behind ScienceDirect). Confidence: AR (partial); the exact
invariants are NV.

## 19. Le Dung Trang (Publ. RIMS 44, 2008)

Item 14: hypothesis = `f` simple (dicritical components of degree one) with
generically rational fibres, not a locally trivial fibration; conclusion =
`f` is not a Jacobian mate. Not "one component has generic rational
fibres" alone. Confidence: AR (zbMATH review).

## 20. Makar-Limanov-Trakhtenberg, "Lemma on radical" and polynomiality

Item 11(d). Exact statements: "Lemma on radical. If r in Q and
f_i(e'_i)^r in C_i then f_i^r in A_i." (`f_i` = the `i`-th step of the
Newton resolution of the mate `f`, `e'_i` its edge, `f_i(e'_i)` the edge
form, `C_i` the algebra of Laurent-type series of the step, `A_i` the
expansion algebra); "polynomiality conditions: f_i(e_i)^{k_j/nu_j} in B_{i+1}
if j > i" (`k_j = c_j nu_j in Z`, `B_i` the polynomial/Laurent algebra of
step `i`). What they derive: `D = m + n` of the normalized mate is not
prime and is a product of at least three primes; `d_0 != gcd(m,n)`; the
edge-by-edge integrality/polynomiality filter and an algorithm that
enumerates candidates the filter does not reject. They do **not** derive a
degree reduction or a contradiction, and they do not state that the
polynomial part of `P^{g/p}` (in the project's notation) is a polynomial in
`C[x,y]`; their radicals live in the expansion algebras `A_i`/`B_i` of the
resolution chain, not in `C[x,y]`. The project's "effective root theorem"
(`(P^{g/p})_+ in C[x,y]` with the same bounded source paths as `P`) is
therefore not their theorem, though it is adjacent in mechanism.
Confidence: FT (preprint).

## 21. Rodriguez Diaz (C. R. Math. 364, 2026)

Existence confirmed: arXiv:2512.23614 (29 Dec 2025) and Comptes Rendus
Mathematique 364 (2026), 363-370, DOI 10.5802/crmath.831. Claim (abstract,
verbatim in item 15): the JC statement is the main result of L. Kraus
(1884); the last step of Kraus's proof is flawed; the flaw is the control
of ramification at infinity. Confidence: AR.

## 22. Arithmetic of the GGHV enumeration; bound beyond 125

- GGHV's bound: `max{deg P, deg Q} < 125` enumerated; result: only
  `(72,108)`/`(108,72)` survive (Theorem 2.1). Nothing in the paper goes
  beyond 125 ("With enough computing power we would be able to raise it up
  from 108 to 125").
- Two `(72,108)` subcases: `A_0 = (9,27)`, `(m,n) = (2,3)` -- discarded
  (Corollary 5.7: no `P,Q` with `[P,Q] = x`,
  `N(P) = {(0,0),(1,1),(6,16),(6,18),(0,18)}`,
  `N(Q) = {(0,0),(1,0),(9,24),(9,27),(0,27)}`); and `A_0 = (8,28)`,
  `(m,n) = (3,2)` -- open.
- The coordinator's arithmetic `(72,108) = (4*18, 4*27)`, i.e.
  `alpha + beta = 4`, `(p,q) = (18,27)`, `gcd(p,q) = 9`, corresponds to top
  monomials `(18,54) = 18*(1,3)` and `(27,81) = 27*(1,3)`, which is the
  **discarded** `(9,27)` subcase (`9*(1,3) = (9,27)`). The **surviving**
  subcase has `A_0 = (8,28) = 4*(2,7)`, i.e. `alpha + beta = 9`,
  `(p,q) = (8,12)`, `gcd(p,q) = 4`, `d = 36 = 9*4`.
- Later extensions beyond 125 (2023-2026): none found. Nguyen (Quaest.
  Math. 2025) reaches 104 (below GGHV's 108). No paper extending GGHV's
  list was located on arXiv, Crossref, or the authors' pages. The "(75,125)
  frontier by W. Strinz on GitHub" mentioned in the repository could not be
  located: three web searches for "Strinz" + Jacobian and a GitHub
  repository search returned nothing; the only 2026 JC2 repository found
  is the Lean one in item 15. Status: NV (unreachable / possibly
  misremembered).

## 23. Newton-polygon shape of the surviving (72,108) case

Source: GGHV Proposition 4.3 and proof (quoted in item 9). In their
normalization (a standard minimal `(m,n)`-pair with `(m,n) = (3,2)`, after
the automorphisms of Section 4 but *before* the non-automorphic morphism
`x -> x^{-1}, y -> x^4 y`):

- `(1/m) H(P)` and `(1/n) H(Q)` both have vertex set
  `{(0,0), (1,0), (8,28), (0,4)}`;
- the degree-108 component (`P`, `m = 3`) has Newton polygon with vertices
  `(0,0), (3,0), (24,84), (0,12)` and top form the monomial `x^24 y^84`;
- the degree-72 component (`Q`, `n = 2`) has vertices
  `(0,0), (2,0), (16,56), (0,8)` and top form `x^16 y^56`;
- edge `(1,0) -- (8,28)`: slope 4, leading form of the shape
  `x (x y^4 - alpha)^7` per unit of `m`; edge `(8,28) -- (0,4)`: slope 3,
  leading form `lambda R^{4m}` with `en(R) = (2,7)`;
- after the non-automorphic morphism the reduced polygons are those of
  Proposition 4.3 (1)/(2) with `[P,Q] = x^2`.

Matching against the coordinator's seven tuples (corner of the degree-72
component / corner of the degree-108 component):

| tuple | corners | (alpha,beta,p,q) | beta-alpha | status in GGHV |
|---|---|---|---|---|
| 1 | (32,40)/(48,60) | (4,5,8,12) | 1 | not an admissible case (excluded by Theorem 2.1's enumeration) |
| 2 | (18,54)/(27,81) | (1,3,18,27) | 2 | the `(9,27)` subcase, discarded (Cor. 5.7) |
| 3 | (12,60)/(18,90) | (1,5,12,18) | 4 | not admissible |
| 4 | (8,64)/(12,96) | (1,8,8,12) | 7 | not admissible |
| **5** | **(16,56)/(24,84)** | **(2,7,8,12)** | **5** | **the surviving `(8,28)` subcase** |
| 6 | (20,52)/(30,78) | (5,13,4,6) | 8 | not admissible |
| 7 | (28,44)/(42,66) | (7,11,4,6) | 4 | not admissible |

So the published surviving shape has `beta - alpha = 5 >= 2`; the
repository's `beta - alpha >= 2` theorem does not exclude it and is not a
new exclusion relative to GGHV. (Identification assumed: the project's
`H = x^alpha y^beta + ...` with `P_top = H^p`, `Q_top = H^q`, `(alpha,beta)`
primitive, equals the GGV top monomial `m A_0`, `n A_0` divided by
`gcd(A_0)`; GGV Proposition 4.7 guarantees the top form is a monomial
`x^a y^b`.) Neither GGV 2017 (Remark 7.14 lists only `A_0`, not the
`(72,108)` pair) nor Makar-Limanov 2025 state corner data for `(72,108)`.

Derived remark (my computation from GGV Remark 7.14): for every corner
`A_0` in the list `X` for `B <= 50`, the primitive direction
`(alpha,beta) = A_0/gcd(A_0)` has `beta - alpha >= 2` (values: (1,3):2,
(1,4):3, (2,5):3, (1,5):4, (1,6):5, (2,7):5, (3,7):4, (3,8):5, (4,11):7,
(3,5):2). The `B = 16` corner `(4,12)` has `(alpha,beta) = (1,3)`,
`beta - alpha = 2`. A shape theorem that bites on the published lists must
therefore give `beta - alpha >= 3` (which would kill `B = 16` and the
`(1,3)`-type corners `(4,12),(7,21),(8,24),(10,30),(11,33),(12,36)` and
`(18,30)`), or exclude `(2,7)` at `d = 36`.

---

## Discrepancies with the project's current statements

1. `reformulation.md` section 4: "Appelgate-Onishi are also cited for
   gcd <= 8" and "prime gcd ... Appelgate-Onishi-Nagata": the prime-gcd and
   `gcd >= 9` results are Nagata 1988/1989 (and Abhyankar 2008 per GGV);
   Appelgate-Onishi prove "deg f or deg g a product of at most two primes".
2. "Nakai-Baba: one degree of the form (1 or prime)*(1 or prime)": that is
   Appelgate-Onishi's statement; Nakai-Baba's is "prime, or 4, or the larger
   degree equals 2p with p an odd prime".
3. `prior-art-audit-unrestricted-front-end-20260913.md`: the Crelle 340
   paper is by T. T. Moh alone, not "Biggers, Moh, Fried".
4. Moh's bound is on `max(N,M)` (`> 100`), and only the `(48,64)` case is
   proved in detail in Moh's paper (GGHV).
5. The `(72,108)` survivor has `(alpha,beta,p,q) = (2,7,8,12)`, not
   `(1,3,18,27)`; see items 22-23.
6. Nothing in the literature located here extends the degree bound beyond
   GGHV's 125 enumeration; the "Strinz (75,125)" item could not be found.
7. Heitmann's `gcd >= 16` and the `mu >= 5` results are the strongest
   numerical constraints; the project's own recorded exclusions (coprime
   vertical degrees, quadratic variable, degree `(6,9)`) are inside the
   classical region: `(6,9)` has `d = 3` (prime: Nagata; `6 = 2*3`:
   Appelgate-Onishi); in GGV normal form `gcd(deg_x P, deg_x Q) = a >= 4`
   (Prop. 6.7 + Cor. 7.9), so coprime `x`-degrees are already excluded
   there; and `b >= 5` gives `deg_y P >= 10` in that normal form.

---

## Calibration table

`N = deg P`, `M = deg Q`, `d = gcd(N,M)`, `mu = [C(x,y):C(P,Q)]`. Each row
is a necessary condition on a counterexample (equivalently: its negation
implies automorphism).

| # | Constraint on a counterexample | Source | Confidence |
|---|---|---|---|
| 1 | `d >= 2` (coprime degrees with both `>= 2` impossible) | Magnus 1955, Theorem p. 256 | FT |
| 2 | `N, M` not prime, not 4; `max(N,M) != 2p` (`p` odd prime); `d = 2` impossible unless `min(N,M) <= 2`, hence `d >= 3` | Nakai-Baba 1977, Theorems 1-3 | FT |
| 3 | neither `N` nor `M` is a product of at most two primes | Appelgate-Onishi 1985 (zbMATH review) | AR |
| 4 | `d` not prime; `d >= 9` | Nagata 1988, 1989 (zbMATH reviews); Abhyankar 2008 II Lemma 6.1, III Cor. 8.9 (via GGV) | AR |
| 5 | `max(N,M) > 100` (detail only for (48,64) in Moh) | Moh 1983 as quoted by GGV 2017, GGV 2016/26, GGHV 2022, Makar-Limanov 2025 | AR |
| 5b | `max(N,M) > 104` | Nguyen, Quaest. Math. 2025 | AR |
| 6 | `d >= 16`; smallest admissible corner data (12,4) [`d=16`], (15,6) [`d=21`]; generic fibre of a component has genus 0 if the differential is exact | Heitmann 1990 (review; Thm 2.24/2.25 via GGV) | AR |
| 7 | `d >= 16`; `d = 16` or `d > 20`; `d != p, 2p`; normalized `N = mB, M = nB`, `gcd(m,n)=1`, `m,n>1`; top form a monomial `x^{ma}y^{mb}` with `a+b = d`, `a < b`, `a >= 4`, `b <= a(a-1)`, `gcd(a,b) >= 3`; for `d <= 50`, `A_0` in the list `X` of Remark 7.14; the `d = 16` shape is Cor. 7.13 | GGV 2017 (Cor. 6.6, Prop. 6.7, Cor. 7.9, Cor. 7.12, 7.13, Rem. 7.14) | FT |
| 8 | lower-side corner `A'_0 = en(R)` with `[G,R] = R^2`; `b' <= (a'-b'-1)^2`; `A'_0 != rho(n'+1,n')` | GGV arXiv:1605.09430 / Quaest. Math. 2026 | FT |
| 9 | `max(N,M) >= 125` or `{N,M} = {72,108}` with `d = 36`, `(m,n) = (3,2)`, `A_0 = (8,28)`, polygons `3*{(0,0),(1,0),(8,28),(0,4)}` and `2*{...}`; reduced form Prop. 4.3 (1)/(2) | GGHV 2022, Thm 2.1, Prop. 4.3, Cor. 5.7 | FT |
| 10 | `mu != 2, 3` | Orevkov 1986, Thm 1.1 | FT |
| 10b | `mu != 4`, hence `mu >= 5` | Domrina-Orevkov 1998 (one dicritical component, FT) + Domrina 2000 (general case, abstract) | FT / AR |
| 11a | `mu < (n-m) n b_0 / (n(a_0+b_0) - a_0)`; leading vertex `(m,n)` of the normalized mate has `n - m > 6`; two characteristic pairs impossible | Makar-Limanov 2021 | AR |
| 11b | for reduced `f`: not (`deg_y f = 2 deg_x f` with vertical edge `v_1`); number of admissible right edges `<= sum delta_i - 1` for `v_0 = (prod p_i^{delta_i})(a,b)` | Makar-Limanov, Serdica 2025, Thms 1-2 | FT |
| 11c | `g` determined by `f` modulo `C[f]`; `C[f,g]` determined by `f` | Makar-Limanov, Israel J. Math. 2025 | FT (preprint) |
| 11d | `m + n` (total degree of the normalized mate) not prime, product of `>= 3` primes; edge-form radicals satisfy integrality/polynomiality conditions along the Newton resolution | Makar-Limanov-Trakhtenberg 2024/26 | FT (preprint) |
| 12 | rectangle normalization exists; NE vertex of each inner polynomial in region of Thm 5.8; Conjectures A-E each imply JC2 | Lee-Li IV 2024 (+ I-III) | FT (HTML) |
| 13 | at most two points at infinity; at least three characteristic pairs; no component with one place at infinity / locally trivial fibration | Abhyankar-Moh 1975 (review), Abhyankar 1977/1994/2008 (reviews), Le-Weber 1994 Corollary (FT) | AR / FT |
| 14 | some fibre of each component is reducible or non-rational (Razar, Le-Weber 1995); JC2 <=> case of all fibres of `P` irreducible (Kaliman); no simple component with rational generic fibres (Le 2008); pencil `aP+bQ` has a reducible or non-rational member (Nguyen Van Chau 2011) | as listed | AR (Kaliman, Le-Weber 95, Le 08 reviews; Razar secondary) |
| 15 | dimension `>= 3` false (Alpoge 19 Jul 2026; Gao arXiv:2608.00222); JC2 open; `mu` not prime (Moskowicz 2024, UNREFEREED) | Tao blog, Gao, Moskowicz | FT / AR / unverified |
| 16 | meromorphic Jacobian pairs in `k((X))[Y]`: beta-jacobian identity; Conjectures I, II for `J = (unit) X^{-2}` imply JC2; solved cases (8.4)-(8.6) | Abhyankar-Assi 2002 | FT |
| 17 | non-proper value set (if nonempty) is a curve with one point at infinity; components parametrized by `(A xi^{md}+..., B xi^{me}+...)`, `N:M = d:e` | Nguyen Van Chau 2004, Thm 1, Cor. 1-2 | FT |
| 18 | group action on mixed-type pairs; some A-expansion coefficients invariant (exact list not extracted) | Chang-Wang 1997 (review) | AR / NV |
| 21 | JC statement already in Kraus 1884; flaw = ramification at infinity | Rodriguez Diaz 2026 | AR |

---

## What a new theorem must exceed

A result on plane Keller pairs is new relative to the verified literature
only if it does at least one of the following.

1. **Degree.** Excludes the GGHV survivor `{N,M} = {72,108}` with
   `A_0 = (8,28)`, `(m,n) = (3,2)`, top monomials `x^24 y^84` / `x^16 y^56`
   (`(alpha,beta,p,q) = (2,7,8,12)`, `beta - alpha = 5`), or proves
   `max(N,M) >= 125` outright, or produces an enumeration beyond 125.
   Anything that only re-excludes `max(N,M) <= 108` or pairs with
   `beta - alpha = 1` is already covered (GGHV Theorem 2.1 lists all
   admissible cases below 125).
2. **gcd.** Improves `d >= 16`, `d = 16 or d > 20`, `d != p, 2p`
   (Heitmann; GGV Cor. 6.6, 7.9, 7.12), e.g. by excluding `d = 16`
   (GGV Cor. 7.13 gives the exact `d = 16` shape to attack), or by
   restricting `A_0 = (a,b)` beyond `a >= 4`, `b <= a(a-1)`, `gcd(a,b) >= 3`,
   `a + b = d`, or by removing entries from the `d <= 50` list of Remark
   7.14 or from the lower-side list of GGV 2026.
3. **Geometric degree.** Improves `mu >= 5` (Orevkov + Domrina). `mu >= 9`
   is only conjectured (Domrina-Orevkov). A proof that `mu` is composite
   would supersede the unrefereed Moskowicz preprint. Any upper bound must
   beat Makar-Limanov's `mu < (n-m) n b_0 / (n(a_0+b_0) - a_0)`.
4. **Shape.** Must go beyond: subrectangular/trapezoidal normal form with
   monomial top form (Abhyankar; van den Essen Cor. 10.2.21; GGV Prop. 4.7;
   Lee-Li Thm 3.2/Cor. 3.3); no edge parallel to the bisectrix
   (Cassou-Nogues 2011, as cited by Makar-Limanov); `n - m > 6`
   (Makar-Limanov 2021); Serdica Theorems 1-2; the lower-side conditions
   of GGV 2026; Lee-Li Theorem 5.8; the "at least three primes" and
   polynomiality filters of Makar-Limanov-Trakhtenberg. In particular the
   repository's `beta - alpha >= 2` is consistent with every published
   corner (all `A_0` in Remark 7.14 and the `(72,108)` survivor have
   `beta - alpha >= 2`); to be load-bearing it must reach
   `beta - alpha >= 3` or exclude `(2,7)`.
5. **Fibres / infinity.** Must not reduce to: rational irreducible fibres
   (Razar, Le-Weber), irreducible fibres (Kaliman's reduction), simple
   rational polynomials (Le 2008), pencils of irreducible rational curves
   (Nguyen Van Chau 2011), one place at infinity (Abhyankar-Moh), two
   characteristic pairs (Abhyankar; Makar-Limanov 2021), or the non-proper
   value set structure (Nguyen Van Chau 2004).
6. **Meromorphic chart.** A theorem about `A, B in C((z))[t]` with
   `J = c z^{Delta-1}` must be compared with Abhyankar-Assi's identities
   (which apply for any Jacobian in `k((X))`) and with their Conjectures
   I/II and Section 8 theorems (which are stated for `J = (unit) X^{-2}`).
7. **Effective root.** Makar-Limanov-Trakhtenberg already prove radical
   lemmas and polynomiality of rational powers of edge forms in the
   resolution algebras; a new statement must locate the root in `C[x,y]`
   itself with a global consequence (degree drop or contradiction), which
   they do not do.

---

## Sources read (distinct URLs, 13 September 2026)

arXiv abstract pages: 1401.1784, 1605.09430, 2204.14178, 2408.01279,
2201.06613, 2205.12792, 2106.06869 (PDF), 2608.00222, math/9901098,
math/0209159, math/0305088, 0905.3939, 2512.23614, 2407.13795, 2506.05697,
2607.20210, 1902.05923, math/0512268, 2306.03996, 2304.14675.
arXiv full texts: PDFs of 1401.1784, 1605.09430, 2204.14178, math/0209159,
math/9901098, math/0305088, 2106.06869; HTML of 2408.01279, 2608.00222,
2407.13795, 2506.05697; ar5iv of 2106.06869, 0905.3939.
arXiv search listings: "Jacobian conjecture" (50 newest), "Keller map",
"Jacobian pair/mate"; author page arxiv.org/a/alpoge_l_1.
Journals / repositories: journals.msp.org (Magnus PDF); Project Euclid
(Nakai-Baba PDF; Le-Weber Kodai PDF; Rocky Mountain J. Math. page);
serdica.math.bas.bg (article page + PDF); archive.mpim-bonn.mpg.de (2022
and 2024 listings, eprints 4771 and 5148 with PDFs); mathnet.ru (Domrina
2000); EuDML doc/152524 (Moh); Orevkov's homepage and PDFs jc86.pdf,
do.pdf; ems.press (Le 2008 page); Kyungyong Lee's homepage;
terrytao.wordpress.com (21 Jul 2026); en.wikipedia.org/wiki/Jacobian_conjecture;
theconversation.com (Alpoge post); github.com AEjonanonymous repo,
its API file listing and raw Lean file.
Databases: api.zbmath.org (Heitmann, Appelgate-Onishi, Nagata, Moh,
Magnus, Domrina, Kaliman, Razar, Le-Weber, Le 2008, Chang-Wang,
Abhyankar-Moh, Abhyankar 1977/1994/2008, Nguyen Van Chau 2004, Egorov);
api.crossref.org (Heitmann, Appelgate-Onishi, Egorov, GGV Quaest. Math.
2026, GGHV, Nguyen 2025).
Blocked or empty: sciencedirect.com (403), link.springer.com (cookie
redirect loop), zbmath.org web UI (403), core.ac.uk (403), ams.org PDFs
(403), matwbn.icm.edu.pl (403), degruyterbrill.com (405), GDZ resolver
(404), export.arxiv.org API (429), Semantic Scholar (404/429).
