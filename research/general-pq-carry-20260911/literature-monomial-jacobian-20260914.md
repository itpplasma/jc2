# Literature: monomial Jacobians, fractional-power tails, folds, degree bounds (T6)

14 September 2026. Technical package T6 (Opus agent, controller-launched; web-verified quotations). QUOTED items are marked by the agent; remarks are the agent's; nothing here is a repository theorem. Report and full list follow.

## Report

# T6 report: monomial Jacobians and fractional-power tails

14 September 2026. Deliverable: `literature-monomial-jacobian.md`, same
directory. Read-only; nothing in `/home/ert/proj/jc2` touched.

**(1) Monomial Jacobian.** No classification exists for plane pairs with
`J(F,G)` a monomial, and none can: GGV 2017 (arXiv:1401.1784, Intro, p. 1)
record `[phi(P),phi(Q)] = phi([P,Q])[phi(x),phi(y)]`, so every Keller pair
pulled back along a monomial map has a monomial Jacobian, and `J(w^2,r) = -2w`
already realises the project's right-hand side. arXiv/zbMATH searches for
"monomial Jacobian" return only Epure-Schulze on Jacobian *ideals*. The two
occurrences of a non-constant chart Jacobian are GGV 2017 Thm 8.12
(`[P6,Q6] = x^4 y + mu0 + mu1 x + mu2 x^2 + mu3 x^3`, `mu0 != 0`, at `B=16`)
and GGV arXiv:1406.0886 Sec. 5 (`[P1,Q1] = x^2`, degrees 10 and 15, then
Laurent charts with `[P,Q] = mu y^k (x-G)^2`): normal-form ancestors of R3 for
fixed cases, excluding nothing.

**(2) Fractional-power tails.** Captured verbatim: the generalized Magnus
formula (Hurst-Lee-Li-Nasr Thm 1.1, with Lemma 2.1's
`G_(e-mu) = sum c_gamma [(F_d + F_(d-1)t + ...)^((e-gamma)/d)]`), their
Thm 1.3 (`a=2`, generic boundaries `=> F = P^2 + u_0`), the remainder
vanishing conjecture (Magnus II, Conj. C: `F^o = 0`), and GGV's system
(Prop. 1.7, Thm 1.9, system (1.10), Cor. 1.17, Thm 2.3, Cor. 2.4). All assume
`J in K^x`; GGV's finiteness needs `AP' + BQ' = 1`, Keller coprimality, which
fails when `J` vanishes on `w=0`. Two calibration points: zero-dimensionality
is not emptiness, and the homogeneous instance `S(n,m,Y^(m+n-1))` always has a
solution, so the lower Magnus constants carry the obstruction - matching the
rule that no lower fractional mode be dropped. GGHV arXiv:1708.09367 report
the approximate-root formula `I_m` as only an inequality, leaving infinite
families undiscarded.

**(3) Folds.** Farnik-Jelonek-Ruas (arXiv:1503.00017) need `F` proper and
one-generic; a map with `J = -kappa w` is 2:1 along the fold line, hence not
proper, and its critical set is a line, not their genus-`(d1+d2-3)(d1+d2-4)/2`
curve. Only their generalized-cusp inequality applies unconditionally; at
`(m,n)=(2,3)` it reads `sum mu_a <= 383`: no constraint. Jelonek's
non-properness theorem and Nguyen Van Chau's Newton-Puiseux description say
nothing here.

**(4) Bounds.** Unchanged: Moh `>100`, Nguyen 104, GGV `B>=16` with `B=16` or
`B>20`. One correction for PLAN section 8: GGHV arXiv:2204.14178 is titled
*...from 100 to 108*, and its abstract discards every pair with `max < 125`
**except `(72,108)`**; the "125 except (2,7,8,12)" phrasing needs reconciling.
Every 2026 degree-bound preprint found is real-case (2605.12302, 2608.12294,
2607.21572); no new complex bound.

## Full list

# T6 literature: monomial Jacobians, fractional-power tails, folds, degree bounds

14 September 2026. Complement to
`research/general-pq-carry-20260911/literature-calibration-20260913.md`
(cross-referenced, not repeated). Promotes nothing. Blocks split into
**QUOTED** (verbatim, section/page given) and **Remark** (mine). Confidence:
**FT** read in the source text; **AR** abstract/review/quotation elsewhere;
**NV** not verified.

Obstruction under test: no `F in C[r,w]` with leading form `H^m`,
`H = r(r-lambda w)^3`, in `A = C[x, xy, xy^2, xy^3-cy]`, admits `G` with
`J_(r,w)(F,G) = -kappa w`, `kappa != 0`.

---

## 1. Polynomial pairs with a monomial Jacobian

### 1.1 A monomial Jacobian is not by itself a hypothesis

**QUOTED** (GGV, *On the shape of possible counterexamples to the Jacobian
Conjecture*, arXiv:1401.1784v3 = J. Algebra 471 (2017) 13-74, Introduction,
p. 1): "we use the following very simple expression of the change of the
Jacobian under an endomorphism `phi : L -> L` (or `L -> L^(l)`, or
`L^(l) -> L^(l)`): `[phi(P), phi(Q)] = phi([P,Q])[phi(x), phi(y)]`." (FT.)

**Remark.** This identity is the source of every monomial Jacobian in the
area: for `phi(x)=x^a y^b, phi(y)=x^c y^d`,
`[phi(x),phi(y)] = (ad-bc)x^(a+c-1)y^(b+d-1)`, so any Keller pair pulled back
along a monomial map has a monomial Jacobian. So `J(F,G)=r^a w^b` alone
carries no information: `J(x^2,y^2)=4xy`, and `J(w^2,r)=-2w` is exactly the
project's right-hand side with `kappa=2`. Any item constraining
monomial-Jacobian pairs as such would be false.

### 1.2 Search outcome: no classification exists

Searched 14 Sep 2026: arXiv title/abstract `"monomial Jacobian"` (one hit,
Epure-Schulze, Bull. LMS 54 (2022) 1067-1081, on Jacobian **ideals** of one
power series, not pairs; AR); zbMATH on Jacobian + monomial + plane; web
searches on "Jacobian pairs with monomial Jacobian", "polynomial maps with
Jacobian a coordinate", `J(f,g)=x^a y^b`, Laurent/torus versions. **No
classification or structure theorem for pairs with monomial `J(F,G)` was
found.** Items a reader might expect, and what they say (all AR): Nagata
(1988, 1989), `gcd(deg f, deg g)` for Keller pairs (calibration item 4);
Nowicki, Nagoya Math. J. 109 (1988) 151-157, the equation `J(f,g)=0`, i.e.
algebraic dependence; Nowicki-Nakai, JPAA, Keller case; Kaliman, Proc. AMS 117
(1993) 45-51, one may assume every fibre of `p` irreducible;
Cassou-Nogues-Maugendre (Ann. Inst. Fourier 53 (2003) 399-428) and
Cassou-Nogues-Daigle (arXiv:1809.02462), Jacobian quotients and Newton trees
at infinity (section 3 material). None concerns a monomial Jacobian.

### 1.3 The genuine literature occurrences of a non-constant chart Jacobian

**QUOTED** (GGV 2017, Theorem 8.12, p. 64): "Assume that `B = 16` ... Then
there exists `j in N` such that `m = 3j+1` and `n = 2j+1`. Furthermore
performing on `(P,Q)` a series of operations ... we obtain `P6, Q6 in L` and
`mu0, mu1, mu2, mu3 in K` with
`mu0 != 0` such that `[P6,Q6] = x^4 y + mu0 + mu1 x + mu2 x^2 + mu3 x^3`,
`l_(1,-1)(P6) = x^3 y + mu3 x^2`, `l_(1,-1)(Q6) = x^2 y + mu3 x`, ... ."
Remark 8.13: "we have managed to reduce the degrees of `P, Q` from
`16m, 16n` to `m, n`." Hypotheses: `B=16`, `(P,Q)` a standard minimal
counterexample pair as in Cor. 7.13. (FT.)

**QUOTED** (GGV, *A system of polynomial equations related to the Jacobian
Conjecture*, arXiv:1406.0886v3, Section 5, p. 21): "Proceeding as in
[4, Section 8] we obtain a pair `(P1,Q1) in K[x,y]`, such that
`[P1,Q1] = x^2`, `deg(P1) = 10` and `deg(Q1) = 15`." Then, after the monomial
automorphism `x -> x y^3, y -> y^(-2)` (resp. `x -> x y^2, y -> y^(-3)`) and a
shear, `(P,Q) in K[x,y,y^(-1)]` with (a2) "`[P,Q] = mu y^6 (x-G)^2`, for some
`G in K[y,y^(-1)]`" (resp. (b2) "`[P,Q] = mu y^2 (x-G)^2`"), and (a1)
"`P = C^2` and `Q = C^3 + lambda C^(-1) + F`". Hypotheses: a hypothetical
counterexample with `(deg P0, deg Q0) = (50,75)`, `A0 = (5,20)`,
`gamma in {2,3}`. (FT.)

**Remark.** `[P1,Q1] = x^2` is a literature instance of a *polynomial* pair
with a *monomial* Jacobian, arising exactly as the project's R3 chart does: a
degree-reduction endomorphism applied to a Keller pair. GGV use it as a normal
form for one fixed case, not as a hypothesis they classify. Contrast: GGV's
`B=16` Jacobian `x^4y+mu0+...` and their Laurent-chart Jacobians
`mu y^k (x-G)^2` are not monomials and have a non-reduced critical divisor,
whereas `-kappa w` is reduced. Normal-form ancestry, not a theorem about the
residual obstruction.

---

## 2. Polynomial part of fractional powers

### 2.1 Magnus (1955)
Calibration item 1 (verbatim, p. 256). Hypothesis: `J(u,v)` constant.

### 2.2 Generalized Magnus formula (Lee-Li I)

**QUOTED** (Hurst, Lee, Li, Nasr, *Magnus' formula revisited, I*,
arXiv:2201.06613v1 = Rocky Mountain J. Math. 53 (2023) 791-806, Theorem 1.1,
p. 3): "Suppose `[F,G] in K`. For any direction `w=(u,v) in W`, let
`d = w-deg(F_+)` and `e = w-deg(G_+)`. ... Then there exists a unique sequence
of constants `c_0, ..., c_(d+e-u-v-1) in K` such that `c_0 != 0` and [(1.1)]
for every integer `mu in {0,...,d+e-u-v-1}` ... Furthermore, `c_gamma = 0` if
`r(e-gamma)/d not in Z`, where `r in Z_(>0)` is the largest integer such that
`F_d^(1/r) in K[x,y]`." Lemma 2.1, p. 4, rewrites (1.1) as
`G_(e-mu) = sum_(gamma=0)^mu c_gamma [(F_d+F_(d-1)t+F_(d-2)t^2+...)^((e-gamma)/d)]_(t^(mu-gamma))`.
Definition 1.2 / Theorem 1.3, pp. 3-4: "`(F,G)` has generic boundaries if it
satisfies (1) and (2) in Conjecture A, and the polynomial `F_+^(1/a)` is not
divisible by the square of any polynomial in `T` for any direction `w in W`."
/ "If `(F,G)` has generic boundaries with `a = 2`, then Conjecture A is true.
More precisely, we have `F = P^2 + u_0` ... In particular `[F,G] = 0`." (FT.)

**Remark.** Theorem 1.1 is the literature form of "`G` is a combination of
polynomial parts of fractional powers of `F`", matching R4's
`G = sum_k c_k [F^(k/m)]_+`. Every hypothesis is `[F,G] in K`: the formula is
derived from a **constant** Jacobian and says nothing for `J = -kappa w`.
Theorem 1.3 is a close structural cousin of the project's `m=2` square-root
normal form and of Lemma T of `uniform-two-n-emptiness-author-proof.md`, but
concludes `F = P^2 + u_0` with `u_0` a *constant*, needs genericity of
`F_+^(1/a)` in **every** direction, and is a `J in K` statement. It does not
transfer.

### 2.3 Remainder vanishing conjecture (Lee-Li II)

**QUOTED** (Glidewell, Hurst, Lee, Li, *Magnus' formula revisited, II*,
arXiv:2205.12792v2, Definition 2.11(iii), p. 8: "Let `F^o = F - alpha^o(E^o)`.
This `F^o` will be called the remainder."; Conjecture C, p. 8): "Assume that
`F` and `G` satisfy the conditions (1)-(5) in Conjecture B. Then any of the
following equivalent statements is true. (i) ... (ii) There is `alpha in T`
such that `F - alpha(E^o) = 0`. ... (iv) `F^o = 0`." Conjecture B's condition
(5) is "`[F,G] in C`", with (1) "`N^0(F) = T_(m,n)`" and (2), (3) binomial
divisibility conditions (p. 3). (FT.)

**Remark.** The sharpest published "the negative tail must vanish" statement,
and a *conjecture*, only for `[F,G] in C` with `N^0(F)` a prescribed
trapezoid. Papers III (Contemp. Math. 791, 2024; NV) and IV (arXiv:2408.01279,
calibration item 12) do not prove it.

### 2.4 GGV's negative-tail system (arXiv:1406.0886)

**QUOTED** (abstract): "We prove that the Jacobian conjecture is false if and
only if there exists a solution to a certain system of polynomial equations.
We analyse the solution set of this system. In particular we prove that it is
zero dimensional." Proposition 1.7, p. 4 (from van den Essen, Lemma 10.2.11):
"Assume `P` has a Jacobian mate `Q in R` of degree `> 1` and let
`Q~ in R~_(P_+)` be such that `[P,Q~] in K^x`. If `deg(P)+deg(Q~)-2 > 0`, then
there exists `j in Z` and `lambda in K^x` such that `C^j in R~_(P_+)` and
`deg(Q~ - lambda C^j) < deg(Q~)`." Theorem 1.9, p. 4, conditions: "`C = x + C_(-1)x^(-1) + ...` with each
`C_(-i) in K[y]`; `deg(C)=1` and `deg(F)=2-n`; `F_+ = x^(1-n)y`; `C^n = P` and
`Q = sum_(i=0)^(m+n-2) lambda_i C^(m-i) + F`." Remark 1.13, p. 7, system
(1.10): "`(Z^n)_(-k) = 0`, for `k = 1,...,m-1`;
`(sum_i lambda_i Z^(m-i))_(-k) = 0`, for `k = 1,...,n-2`;
`(sum_i lambda_i Z^(m-i))_(1-n) + F_(1-n) = 0`." Corollary 1.17, p. 8: "There
exists a counterexample `(P,Q)` to JC with `(deg(P),deg(Q)) = (m,n)` if and
only if there exist `lambda_1,...,lambda_(m+n-2) in K` such that the standard
system `S_t(n,m,(lambda_i),y)` has a solution in `K[y]^(m+n-2)`."
Theorem 2.3, p. 10: "Assume that `D` is an integral domain over `K`. If there
exist `A, B in D[x]` such that `AP' + BQ' = 1`, then the matrix `J|_v` ... is
invertible." Cor. 2.4 / Remark 2.5, p. 12: "... Then `S(n,m,(lambda_i),F_(1-n))` has
finitely many solutions." / "If `F_(1-n) = y` and `(P,Q)` is a counterexample
to JC, then the hypothesis of Theorem 2.3 are fulfilled with `A := dQ/dy` and
`B := -dP/dy`." Section 3, p. 12: "Propositions 4.1 and 4.3 show that the
system `S(n,m,Y^(m+n-1))` has always a solution." (FT.)

**Remark.** Closest published analogue of R4/R5: `Q` is forced (Prop. 1.7) to
be a combination of integer powers of the `n`-th root `C` of `P`, and the
residual content is that the negative tail vanishes down to one prescribed
term. Three obstacles to transfer: (i) `[P,Q] in K^x` throughout, not
`-kappa w`; (ii) the root lives in `K[y]((x^(-1)))` in the original
coordinates, not in a descent ring after a birational chart; (iii) finiteness
(Cor. 2.4) needs `AP'+BQ'=1`, precisely Keller coprimality (Remark 2.5),
unavailable when `J` vanishes on `w=0`. Calibration: zero-dimensionality is
**not** emptiness, and the homogeneous instance `S(n,m,Y^(m+n-1))` (all
`lambda_i=0` for `i>0`) *always* has a solution - so the `lambda_i`, the lower
Magnus constants, carry the obstruction, matching the project's rule that
every lower fractional mode be retained.

### 2.5 Approximate roots and intersection numbers

**Definition** (Abhyankar-Moh; standard form, AR): for `f` monic of degree `n`
over `R` and `d | n` with `d` invertible, the `d`-th approximate root is the
unique monic `g` of degree `n/d` with `deg(f - g^d) < n - n/d`.

**QUOTED** (GGHV, *The Jacobian Conjecture: approximate roots and intersection
numbers*, arXiv:1708.09367v2, abstract and p. 1): "We translate the results of
Yansong Xu into the language of [5], obtaining nearly the same formulas for
the intersection number of Jacobian pairs, but with an inequality instead of
an equality." / "we obtained the same formula for `I_M`, but for `I_m` we
obtained only an inequality, consequently we cannot discard the infinite
families as desired." (FT.)

**Remark.** Calibration only: the approximate-root route to discarding
infinite families is currently unavailable.

---

## 3. Folds, cusps, non-properness

**QUOTED** (Farnik, Jelonek, Ruas, *Effective Whitney theorem for complex
polynomial mappings of the plane*, arXiv:1503.00017v3, abstract, p. 1): "We
show that the set `C(F)` of critical points of `F` is a smooth connected
curve, which is topologically equivalent to a sphere with
`(d1+d2-3)(d1+d2-4)/2` handles and `d1+d2-2` points removed. Moreover, the
discriminant of `Delta(F) = F(C(F))` ... has only cusps and nodes as
singularities and it has `c(F) = d1^2 + d2^2 + 3d1d2 - 6d1 - 6d2 + 7` simple
cusps ... Finally let `F=(f,g) : C^2 -> C^2` be an arbitrary polynomial
mapping with `deg f <= d1` and `deg g <= d2`. Assume that `F` has generalized
cusps at points `a_1,...,a_r`. Then `sum_(i=1)^r mu_(a_i) <= c(F)`."
Theorem 2.3, p. 3: "Let `F` be one-generic. ... there is an open and dense subset
`U subset C(F)` such that for every `a in U` the germ `F_a` is holomorphically
equivalent to a two-fold." Definition 2.2, p. 3: "We say that `F` is
one-generic if `F` is proper and `j^1(F)` is transversal to `S_1^1`." (FT.)

**Remark.** Hypotheses fail twice for the project's pair: a map with
`J = -kappa w` is 2:1 near the critical line, hence **not proper**, so not
one-generic; and its critical set is the line `w=0`, not a curve of genus
`(d1+d2-3)(d1+d2-4)/2`. Only the last sentence applies unconditionally, and it
is an *upper* bound on cusps: at `(m,n)=(2,3)`, `d1=8`, `d2=12` it reads
`sum mu_a <= 383`. **No constraint.** Whitney's models `(x,y)->(x,y^2)` and
`(x,y)->(x,y^3-xy)` are the right vocabulary for a reduced critical line, but
are normal forms, not exclusions.

**Jelonek** (*The set of points at which a polynomial map is not proper*, Ann.
Polon. Math. 58 (1993) 259-266): for a dominant `f : C^n -> C^n` the
non-properness set `S_f` is either empty or a uniruled hypersurface, with a
degree bound of shape `(prod_i deg f_i - mu(f)) / min_i deg f_i`. (AR; the
bound verified only from secondary statements. arXiv:1909.07016 restates:
"`S_f` is a semi-algebraic set that is ruled by polynomial curves, with
`dim S_f <= n-1`".) **Remark.** The Keller corollary (`S_F = empty` iff
proper, hence automorphism) needs `J in C^x`; for `J = -kappa w` the map is
ramified and `S_F != empty` is expected. Consistent with, and silent about,
the residual system.

**Nguyen Van Chau**, arXiv:0710.5212 (2007), abstract: "Some properties of the
relation between the singular point set and the non-proper value curve of
polynomial maps of `C^2` are expressed in terms of Newton-Puiseux
expansions." (FT-abstract.) **Remark.** Descriptive, not exclusionary.

---

## 4. Degree bounds and corner results, 14 September 2026

- Moh 1983: `max(deg P, deg Q) > 100`, detailed proof only for `(48,64)`
  (calibration item 5; AR).
- Nguyen Thuy, Quaest. Math. 48 (2025) 1291-1305, arXiv:1902.05923v5: "the
  complex conjecture is true until degree 104". (AR.)
- **GGHV, arXiv:2204.14178**, title *Increasing the degree of a possible
  counterexample to the Jacobian Conjecture from 100 to 108*; abstract
  (QUOTED, AR): "list all the pairs `(deg(P),deg(Q))` with
  `max{deg(P),deg(Q)} < 125` for any hypothetical counterexample to the plane
  Jacobian Conjecture and discard them all, except the pair `(72,108)`."
  **Remark.** PLAN section 8 records this as "deg >= 125 except the shape
  (2,7,8,12)"; the paper's headline is 108, with `(72,108)` the one surviving
  pair below 125. Worth reconciling.
- GGV 2017: `B = gcd >= 16`; `B = 16` or `B > 20`; `B != 2p`. (FT.)
- 2025-2026: Ramirez-Valqui arXiv:2506.05697 (Groebner basis of the GGV system
  for `n=3`); no new complex degree bound. All 2026 degree-bound preprints
  found are **real**: arXiv:2605.12302 (sharp real bound: injective for
  `deg p <= 6`, non-injective example at 7), arXiv:2608.12294 (real, degree
  7), arXiv:2607.21572 (real Keller maps, non-dense image). Alpoge's July 2026
  counterexample is in dimension 3; the plane is untouched. (AR.)

---

## 5. What none of this says about the residual obstruction

1. No classification of monomial-Jacobian pairs exists, and none can: the
   condition is monomial-pullback stable and satisfied by `(w^2,r)`.
2. Every fractional-power/tail theorem found (Magnus; Lee-Li I-IV; GGV
   1406.0886; van den Essen 10.2.11) assumes `J in K^x`; GGV use the Keller
   condition twice (Prop. 1.7; the `AP'+BQ'=1` hypothesis of Thm 2.3).
3. The only literature statements with a non-constant chart Jacobian (GGV 2017
   Thm 8.12; GGV 1406.0886 Sec. 5) are normal forms for fixed cases.
4. Fold/cusp and non-properness results constrain only generic or proper maps,
   or bound cusps from above; vacuous here.
5. Nothing found supersedes the calibration: `B > 20` remains the first
   improvement of GGV's corner result since 2017.

## Sources read (14 September 2026)

arXiv PDFs read: 1406.0886v3 (pp. 1-12, 21-26); 2201.06613 (1-4); 2205.12792v2
(2-10); 1401.1784v3 (1, 3, 62-65); 1708.09367v2 (1-2); 1503.00017v3 (1-3).
Abstracts: 2204.14178, 1605.09430, 2408.01279, 1909.07016, 2101.04069,
1902.05923, 0710.5212. Plus arXiv/zbMATH searches and the eudml record for
Jelonek, Ann. Polon. Math. 58 (1993) 259-266.
