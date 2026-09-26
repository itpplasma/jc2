# B16: the gcd-16 corner exclusion, consolidated paper proof (conditional)

14 September 2026, consolidated from `main` at 0778437 (chris lane, technical
writer). This document is the upstream source that the Lean formalization in
`itpplasma/jc2-formal` (`B16/README.md`, modules 0-8) follows: the paper is
upstream, Lean follows and never changes the mathematics. It records the B16
checkpoint theorem as it stands today, step by step, with for every step the
exact statement and hypotheses, the evidence class and review status as
recorded in `docs/proof-graph.yaml` and `PLAN.md` section 1, the note and
section where the proof is, the checker, and what the step consumes. It
writes no new proof and paraphrases none: statements are quoted from the
notes and cited. Where PLAN, the graph and a note disagree, the disagreement
is listed in section 7 and not resolved here.

Evidence classes are those of `AGENTS.md`: PROVED HERE (frozen candidate,
checker with independent oracle, written review by someone other than the
author), QUOTED-CHECKED (literature statement re-quoted from the primary
source and checked), CONDITIONAL (a proved implication whose hypothesis is
open), AUTHOR PROOF (complete argument, review pending), EXACT (a finite
computation on a fixed system, a proof of that system only), REFUTED, OPEN.
Every node named below is frozen in `scripts/frozen-checks.yaml` with result
PASS on 14 September 2026 (checker commands are quoted from that file; every
checker runs from `research/general-pq-carry-20260911/`).

Not part of the proof (PLAN section 1, "Not mandatory for the B16 paper"):
the uniform m=2 theorem and the (2,n) certificates, the (3,5) exclusion, the
special (3,4) endgame, the outside-R classification beyond the lemmas used,
the H3 generalization, H4-H6 beyond the d=4 chart, minimality adapters,
immersion and cusp arguments, the ODE fixed-d batches and the dictionary.
They are regression controls. Never removed: lower modes, resonant
constants, zero strata, descent constraints.

## 0. Notation and the two meanings of d

- B := min gcd(deg P, deg Q) over polynomial Keller pairs (P,Q) over C that
  are not invertible (B = infinity if there is none). GGV's dichotomy
  (arXiv:1401.1784v3, Corollary 7.12, QUOTED-CHECKED in
  `bridge-lemma-b-greater-than-20.md`): B = 16 or B > 20. "Non-invertible"
  cannot be omitted: P = x + y^16, Q = y + P^2 is an automorphism with
  Jacobian 1 and gcd(deg P, deg Q) = 16 (`docs/audits/b16-two-route-audit-20260914.md`,
  section 1).
- d_source := gcd(p,q) = 4 for the literal (alpha,beta) = (1,3) chart with
  p = 4m, q = 4n, gcd(m,n) = 1, 1 < m < n. Ordinary degrees of the GGV pair:
  (deg P, deg Q) = (16m, 16n); the chart polynomials F, G have total degrees
  (4m, 4n) (`chart-polygon-consequences.md` section 2; audit section 1).
- d_ODE := deg q_1 in GGV's ODE (3.8) (arXiv:1310.8249v3). The reviewed
  dictionary identifies d_ODE = j + 1 on the family (m,n) = (2j+1, 3j+1)
  (`h2ii-family-resj-astra-20260914.md`, (12)).
- The family: (m,n) = (2j+1, 3j+1), j >= 1, i.e. 3m - 2n = 1; chart degrees
  (4m,4n) = (12,16), (20,28), (28,40), (36,52), (44,64) and ordinary degrees
  (48,64), (80,112), (112,160), (144,208), (176,256) for j = 1..5.
- Charts. Literal cubic chart r = x y^3 - c y, w_old = 1/y; the shear
  w_old = w + r gives the shifted chart (r,w) with J_(r,w)(F,G) = -kappa (r + w),
  kappa != 0 (`h2i-rcollapse-family-opus-20260914.md` section 1). Under
  r-collapse, v = w - alpha, M = -v^3, s = M r + T_0, and I_j := Res_s(G F_s F^(-j/m))
  are the moments (`h2ii-general-m-endgame-opus-20260914.md`, section 3).
- Descent ring at d=4: A = C[r, rw + c, w(c + rw), w^2(c + rw)]
  (`h4-uniform-descent-support-opus-20260914.md`, Theorem 3), equal to
  C[x, xy, xy^2, xy^3 - cy] in the original coordinates
  (`bridge-lemma-b-greater-than-20.md`, Theorem).

## 1. The theorem

### 1.1 The hypothesis (Res_j)

The single open statement. Stated exactly as the reviewed dictionary note
`h2ii-family-resj-astra-20260914.md` (node direct-h2ii-resj-ggv-dictionary,
PROVED-HERE-scoped-independent-review for the dictionary) states it in its
working packet:

> TERMINAL CLAIM: for every j>=2, m=2j+1, n=3j+1, nu=n/m, BOTH roots
> x of b_4(nu)=0, and all complex free modes, R_e=0 (2j+2<=e<=4j)
> implies P_1=0, where P_1=[v^-3]I_1 after the homogeneous pivots.
> The free modes are c_(3j),...,c_(2j+2),c_(2j), with weights
> 1,...,j-1,j+1, including every zero-coefficient stratum.

Here b_4(nu) = c_4(nu; 1, x) = C(nu,4) + 3 C(nu,3) x + C(nu,2) x^2 is the
leading equation of the tied configuration (`h2ii-family-uniform-fable-20260914.md`,
section 1: Phi_0(u) = 1 + t + x t^2, t = delta u^j / v). The defining note is
`h2ii-family-equality-endgame-opus-20260914.md`, section 4, with the review
correction applied at integration:

> **Definition ((Res_j)).** Let x be a root of c_4(nu; 1, x) and assume (Piv_j). The residue
> forms are the 2j-1 polynomials R_i(gamma) := [v^-1] I_i restricted by the elimination
> (2 <= i <= 2j), at delta = 1, in the free modes gamma = (c_(3j), ..., c_(2j+2), c_(2j)); they are
> weighted homogeneous with weights n - k; (Res_j) is understood, after the review's
> correction at integration, with the residue forms taken as EVERY surviving post-pivot
> constraint (at (j,x) = (2,1/5) the checker uses [v^-2] I_2 after [v^-1] I_4 is consumed
> as a pivot, so the uniform definition must include such rows, not only [v^-1] I_i).
> (Res_j) holds at x if on every common zero of the
> R_i the tail part P_1 of [v^-3] I_1 vanishes identically.

(Piv_j) is PROVED HERE for every j >= 2 at both roots (section 2.5 below), so
the definition is unconditional on the family. The reviewed dictionary gives
the equivalent GGV form (`h2ii-family-resj-astra-20260914.md`, section 4,
(14)):

> Define **(C_d)**: every solution of (9) and (11) with q,A in C[y],
> mu0,...,mu3 in C, and q=B monic of degree d has A'(0)=0.
> Sections 1-4 prove
>
>     (Res_j) at both leading roots  <=>  (C_(j+1)),   j>=2.       (14)

where (9) is the corrected normalized GGV equation (3.8) and (11) the
corrected initial conditions B(0)=mu3, B'(0)=0, A(0)=-mu3^2/4, A'(0)=mu2,
mu3*A''(0)=-6mu1 (section 3.1 below). (C_d) is GGV mu_2-rigidity at degree
d = j + 1. The dictionary "has a polynomial converse, so its coefficient
rigidity does not conceal a smaller family of ODE solutions" (same note,
section 4). Its scope: "under (Piv_j) (reviewed on main), r-collapse and the
audited chart inputs for the chart implication" (graph review line).

### 1.2 Statement

**Theorem (B16, conditional).** Assume (Res_j) for every j >= 2 at both
leading roots x of c_4(nu; 1, x), nu = (3j+1)/(2j+1), as defined in 1.1.
Then no non-invertible polynomial Keller pair (P,Q) over C has
gcd(deg P, deg Q) = 16, i.e. B != 16; by GGV's dichotomy (Corollary 7.12), B > 20.

Status: CONDITIONAL (PLAN section 1, A6 "conditional", B3 "conditional").
The proof is Route A (section 2) assembled in section 5; Route B (section 3)
is the equivalent formulation whose last obligation is the same statement on
the family degrees. What is known about (Res_j) is collected in section 4:
(Res_2), (Res_3) are proved exactly; (Res_4), (Res_5) are decided by a
characteristic-zero unit-ideal computation whose Nullstellensatz cofactors are
pending; j = 1, 2 are also disposed of in the literature (GGHV 2022, Theorem
2.1, as quoted in `ggv-family-literal-chart-opus-20260914.md`); so the
hypothesis is load-bearing for j >= 4 only, and unsupported for j >= 6.

## 2. Route A: the chart machine, steps A1-A6

Each step lists (i) the statement with its hypotheses, (ii) the evidence
class and review as recorded (graph node: status; review line; PLAN section
1 line), (iii) note and section, (iv) checker (frozen command), (v) what it
consumes.

### 2.1 A1: family coverage

(i) Statement. A1 is an assembly of five reviewed statements; PLAN section 1
records it as "A1 family coverage: B=16 gives an actual descended
literal-chart pair in the family, with the active-gcd split (Makar-Limanov
key construction, g=1 integral model, g=2 Type I pole exclusion) and the
tracked shear w_old = w + r exposed. available (assemble)". The components:

(A1a) The GGV representative and the chart inputs. From
`bridge-lemma-b-greater-than-20.md` (header, repaired 14 September):

> For B=16
> take instead a GGV degree-gcd-minimal pair: Corollary 5.21 (built from
> Propositions 3.7, 4.7 and 5.20) together with Theorem 7.11 and Corollary
> 7.13 supplies coprime 1<m<n, ordinary degrees (16m,16n), the rectangle
> corner (4m,12m), monic top forms and the full polygon
> conv{(0,0),(m,0),(4m,12m),(0,4m)}; the unique signed-strip endpoint, the
> identity [x^p]P=lambda_P y^(3p) (hence [x^p y^(3p-1)]P=0) and even
> [y^(3p-1)]P=0 (so kappa_0=0 without the residue theorem) are all read off
> that polygon (review oracle A1); no y-translation is used after the
> (4,-1) face is read off, since it would destroy that face; the literal
> corner theorem uses no degree-sum minimality.

(A1b) The literal-chart corner theorem, `ggv-literal-chart-corner-theorem.md`:

> **Theorem (literal-chart corner theorem).** Let P,Q be an actual polynomial
> Keller pair in the literal (alpha,beta)=(1,3) chart with p=4m, q=4n,
> gcd(m,n)=1, monic top forms (xy^3)^p, (xy^3)^q, rectangle, unique
> signed-strip endpoint and [y^(3p-1)]P=0. Then
>
>     [x^p]P=y^(3p),  [x^q]Q=y^(3q),
>     ell_(4,-1)(P)=x^m(xy^4-lambda_0)^(3m),  ell_(4,-1)(Q)=x^n(xy^4-lambda_0)^(3n)
>
> for some lambda_0!=0; hence the effective-root cubic is C=(A_p^(1/p))_+=y^3
> and all thirteen squarefree leading strata of
> `squarefree-cubic-leading-data-d4.md` are excluded for an actual Keller
> pair at d=4.

(A1c) The family restriction, `ggv-family-literal-chart-opus-20260914.md`:

> TERMINAL CLAIM: for an actual polynomial Keller pair over K = C in the
> literal (alpha,beta)=(1,3) chart with p=4m, q=4n, q>p, p does not
> divide q, gcd(m,n)=1 (hence n>m>1), monic top forms
> (xy^3)^p,(xy^3)^q, rectangle, unique signed-strip endpoint and
> [x^p y^(3p-1)]P=0 (the hypotheses of the literal-chart corner theorem,
> including its audited corner and upper-face hypotheses (et1)-(et4)),
> there is j>=1 with (m,n)=(2j+1,3j+1) (repository order m<n), obtained by
> replaying GGV Section 8 on the literal pair through tracked changes of
> coordinates only.

(A1d) The active-gcd split and descent, from the bridge note (same header):

> Active-gcd sector: for the
> GGV pair d=gcd(4m,4n)=4; the actual active gcd satisfies g | p by
> definition and g | q because the leading Magnus mode r=q is active, so
> g | d, and g<d by `universal-finite-contact-active-gcd.md` section 6 (13),
> which invokes the QUOTED-CHECKED Makar-Limanov two-characteristic-pair
> theorem through the polynomial-key bridge; hence g in {1,2}. With
> Delta=2 this is g*Delta=2 (the cubic model) or g*Delta=4 with
> (alpha,beta)=(1,3), i.e. Type I; Type II is (3,5) and is excluded by
> ell_(1,1)(P)=(xy^3)^(4m). Descent is the only non-formal point: for g=1 the
> theorem that P,Q are integral over C[x,R] does not use minimality, and for
> g=2 the Type I pole exclusion gives the identical polynomial chart;

The descent ring and the two descents, `h4-uniform-descent-support-opus-20260914.md`,
Theorem 3 (A = C[x,y] cap C[r,w] = C[g_0, ..., g_mu], "at d=4 exactly
C[r, rw+c, w(c+rw), w^2(c+rw)]") and Corollary 5 ("If v_0(R)>=0 (R regular
along w=0), then F,G in C[r,w], equivalently P,Q in A"), with its two
instances: "g=1 (the cubic, triple-root chart ...): R=D=r+b_0, so v_0(R)=0
with no computation; Corollary 5 gives P,Q in A" and "g=2 Type I ...: the
audited a=0 (type-one-pole-exclusion-moving-chart.md, even p) gives
v_0(R)>=0 and Corollary 5 is exactly section 5 of g2-delta2, now with the
ring named: F,G in A=C[r, rw+c, w(c+rw), w^2(c+rw)]". The Type I input
(`type-one-pole-exclusion-moving-chart.md`, "Complete author proof"): "Under
the actual Type I hypotheses in the packet, with arbitrary even p,q and
actual active g=2, the coefficient a in the full effective root is zero."

(A1e) The chart data and the shear. `chart-polygon-consequences.md` section 2:
with p=4m, q=4n and the (4,-1)-faces of (A1b), "deg_total F = p, F^top(r,w)
= r^m (r-lambda_0 w)^(3m) = H^m, deg_total G = q, G^top(r,w) = r^n
(r-lambda_0 w)^(3n) = H^n, H := r (r-lambda_0 w)^3", "deg_w F = 3m, deg_w G
= 3n, F_(3m) = (-lambda_0)^(3m) r^m, G_(3n) = (-lambda_0)^(3n) r^n, deg_r F_j
<= p-j, deg_r G_j <= q-j (all j>=0)", and J_(r,w)(F,G) = -kappa w "a FINITE
system of 3m+3n rows". The normalization c = lambda_0 = 1
(`uniform-chart-reduction-and-n5-witness.md` section 1: "an invertible
diagonal source/target scaling and preserves all zero strata"). The shear
(`h2i-rcollapse-family-opus-20260914.md` section 1): "w_old = w + r ... a
polynomial automorphism of C[r,w] with Jacobian 1", giving top forms
(-r w^3)^m, (-r w^3)^n and J_(r,w)(F,G) = -kappa (r + w); "the (1,-1)-weight
slices of the literal chart are NOT preserved by the shear".

(ii) Evidence. PLAN section 1: "available (assemble)". Graph:
direct-bridge-lemma-b-greater-than-20: PROVED-HERE-scoped; "independent Opus
review CONDITIONAL PASS, three repairs applied (active-gcd sector with the
Makar-Limanov exclusion, attribution to Corollary 5.21 with Theorem 7.11 and
Corollary 7.13, no y-translation after the face); conditional on universal
emptiness and relative to the quoted GGV and Makar-Limanov inputs and the
audited Type I pole exclusion". direct-ggv-literal-chart-corner-theorem:
PROVED-HERE-scoped; "independent Astra-max adversarial audit PASS (lane R-A,
fresh oracle with 386 exact assertions ...)"; external_dependency "GGV
arXiv:1401.1784v3 Theorem 7.11, Propositions 5.20, 6.1, 6.4, Corollary 7.2
(QUOTED-CHECKED)". direct-ggv-family-literal-chart:
PROVED-HERE-scoped-independent-review; "GPT Luna (max effort)
CONDITIONAL-PASS 14 September 2026 with the hypotheses q>p, p not dividing q,
K=C and the audited corner and upper-face hypotheses written into the
statement". direct-h4-descent-ring-adapted-chart:
PROVED-HERE-scoped-independent-review ("Theorems 1-3, Proposition 4 and
Lemma 6 judged proved in full"). direct-type-one-pole-exclusion:
PROVED-HERE-scoped; "independent Astra-max audit PASS at the Type I scope
relative to the two banked source theorems (lane R5, 90 fresh oracle
checks)"; execution "DONE-INPUT (no further work; the g=2 chart input of the
bridge lemma)". direct-all-polar-effective-root (g=1 integrality, "R is
integral over C[x,P] and P,Q over C[x,R]"): PROVED-HERE-scoped;
"independent-Astra-max-PASS". direct-unrestricted-active-gcd-obstruction:
PROVED-HERE-with-QUOTED-CHECKED-consumer. direct-chart-polygon-consequences:
AUTHOR-PROOF-review-pending ("controller note; its input, the literal-chart
corner theorem, is now audited PASS; 247 exact checks").

(iii) Notes. `bridge-lemma-b-greater-than-20.md` (Theorem and "Bridge
proof"); `ggv-literal-chart-corner-theorem.md` (Theorem; "PROVED HERE: direct
regular-corner theorem"); `ggv-family-literal-chart-opus-20260914.md`
sections 3-6; `h4-uniform-descent-support-opus-20260914.md` sections 4, 6;
`type-one-pole-exclusion-moving-chart.md` "Complete author proof";
`all-polar-window-and-effective-root.md` (12), (13);
`universal-finite-contact-active-gcd.md` section 6 (13);
`chart-polygon-consequences.md` sections 1-2.

(iv) Checkers. `check_bridge_lemma_b_gt_20.py`; `check_ggv_literal_chart_corner.py`;
`check_ggv_family_literal_chart_opus.py` and `check_ggv-b16-translation-and-ode.py`;
`check_h4_uniform_descent_support_opus.py` and `check_h4_uniform_descent_support.py`;
`check_type_one_pole_exclusion.py`; `check_general_effective_root.py`;
`check_chart_polygon_consequences.py`.

(v) Consumes. Literature only (GGV 1401.1784v3 Theorem 7.11, Propositions
4.7, 5.20, 6.1, 6.4, Corollaries 5.21, 7.12, 7.13, Section 8 Propositions
8.1, 8.3, Corollary 7.4, Theorem 2.6; Makar-Limanov's two-characteristic-pair
theorem) and the front-end nodes listed in (ii). Output: an actual pair
F, G in C[r,w] (descended, F, G in A), total degrees 4m, 4n, top forms
(-r w^3)^m, (-r w^3)^n after the shear, J_(r,w)(F,G) = -kappa (r + w),
kappa != 0, with (m,n) = (2j+1, 3j+1) for some j >= 1.

### 2.2 A2: exhaustive finite normal form

(i) Statement. `uniform-chart-reduction-and-n5-witness.md`, section 1:

> **Lemma.** Suppose F in C[r,w] has total degree 4m, top form H^m, H=r(r-w)^3, w-degree 3m and top w-row (-r)^m, and satisfies all descent slices (D). For every integer j>=0 define
>
>     P_j = [F^(j/m)]_+,
>
> where the root at w=infinity has leading term (-r)^j*w^(3j), and + retains nonnegative w-powers. Then P_j is in C[r,w], satisfies (D), has total degree 4j and top form H^j, and has top w-row (-r)^j. Here P_0=1. No coefficient parameter is inverted.

Section 2: "For arbitrary m,n the complete solutions of the high-row
subsystem J_s(F,G)=0 for s>=3m-1 with the prescribed G support and top form
are precisely G=P_n+sum_(j=0)^(n-1) lambda_j P_j, lambda_j in C." "Only
nonzero numerical Euler eigenvalues are divided out. This proves
exhaustiveness in every stratum." Section 3: the residual rows are exactly
w^0..w^(3m-2), with resonances at tail indices 3,6,..,3m-3. A = P_1 is the
seven-parameter root, in the shifted chart "A = -r w^3 + (a r - 1) w^2 +
(b r^2 + d r + a) w + e r^3 + f r^2 + g r + h" and "E := F - A^m has
deg_w E <= 3m-4" (`h2i-rcollapse-family-opus-20260914.md`, section 1).

(ii) Evidence. PLAN section 1: "A2 exhaustive finite normal form
(projections, high rows, cutoff, kernel constants). PROVED HERE". Graph
direct-uniform-chart-reduction-n5-witness: PROVED-HERE-scoped; "independent
Opus review PASS (fresh oracle, 75 checks, brute-force rank confirmation for
(2,3),(2,5),(2,7),(3,4),(3,5))".

(iii) Note: `uniform-chart-reduction-and-n5-witness.md` sections 1-3 and
"Complete remainder structure". The s-adic form of the same normal form:
`s-coordinate-reduction.md` section 2, "Lemma (high rows)": "The s^i rows of
J_{s,w}(F,G) with i>=m-1 vanish iff G = sum_{k=0}^n c_k P_k with constants
c_k in C" (node direct-s-coordinate-reduction, PROVED-HERE-scoped,
"controller derivation with checker (15 blocks, symbolic D_j)").

(iv) Checker: `check_uniform_chart_reduction.py`;
`controller-uniform/check_s_coordinate_reduction.py`.

(v) Consumes: A1's chart data (total degree, top form, descent slices (D));
nothing else.

### 2.3 A3: uniform r-collapse on the family

(i) Statement. Two parts. The cone reduction, `h2i-rcollapse-family-opus-20260914.md`,
under "(H1) F = A^m + E with A as displayed (seven complex parameters,
every zero stratum retained), deg_w E <= 3m-4, every monomial of E of total
degree <= 4m-1. (H2) G = P_n + sum_(k<n) lambda_k P_k ... (H3) J_(r,w)(F,G)
= -kappa (r + w); only its weight is used ... gcd(m,n) = 1, m >= 2, n > m":

> **Theorem 2.3 (cut lemma).** Assume (H1)-(H3), gcd(m,n) = 1, and fix positive integers
> (a,b) with (C1) wt(A) <= D ... (C2) wt(E) <= mD. Then face_(mD)(E) = 0, i.e. wt(E) < mD.

> **Theorem 3.1 (no boundary point of T in C_A).** Under (H1)-(H3), gcd(m,n) = 1:
> rho(E) < 1/r_A, i.e. for every (i,j) in supp E with i > m,  r_A (i - m) < 3m - j.
> [Repair at integration, from the review: ... in the stratum r_A = infinity (b = e = f = 0) the inequality is
> read as rho(E) <= 0, i.e. deg_r E <= m ...]

> **Corollary 3.2 (r-collapse is equivalent to A linear in r).** Under (H1)-(H3):
> deg_r F = m if and only if b = e = f = 0.

Lemma P, first proof, `h2i-rcollapse-family-astra-20260914.md`, section 3:

> **Theorem (squarefree-face exclusion).** Fix positive integer weights
> (a,b) in {(3,2),(2,1),(3,1)}, D=a+3b, an integer m>=1, and a squarefree
> cubic M in C[v]. There are no polynomials F,G in C[r,w] such that
>
>     F(s^a,s^b v)=s^(mD) M(v)^m + terms of smaller s-degree,
>     J_(r,w)(F,G)=-kappa(r+w),  kappa in C*.

(The assembly of section 4 there applies it at (3,2) with M = -v^3+e, then (2,1) with
M = -v^3+bv, then (3,1) with M = -v^3+f, "Hence e=b=f=0, including every
initially zero branch", and concludes "deg_r F=m, deg M_0=3 and deg N=2,
uniformly for j>=2"). Second, independent proof:
`u2-universal-pole-lemma-gpt-6-astra-pro-20260914.md`, sections 2-4 ("Thus
deg_r F=m for EVERY coprime 1<m<n under the audited descended d=4 chart and
complete high-row hypotheses, including every family member (2j+1,3j+1)").

(ii) Evidence. PLAN section 1: "A3 uniform r-collapse on the family (deg_r F
= m, every stratum and lower mode retained). PROVED HERE 14 Sep 19:50 for
every coprime (m,n), m >= 2, under the audited chart inputs". Graph:
direct-h2i-rcollapse-cone-reduction: PROVED-HERE-scoped-independent-review;
"GPT Luna (max effort) CONDITIONAL-PASS ... under the shifted d=4 chart, the
audited inputs, the r_A = infinity repair of Theorem 3.1 (applied at
integration) and Lemma P as hypothesis". direct-h2i-rcollapse-uniform-d4:
PROVED-HERE-scoped-independent-review; "Claude Opus (independent, 128-check
oracle from the definitions) PASS 14 September 2026 at scope; every hostile
control survives, including the n=5 witness, the (32,48) control, the
Jacobian-zero compositions and the Abhyankar pair".
direct-h2i-rcollapse-uniform-d4-second-proof:
PROVED-HERE-scoped-independent-review; "Claude Opus (independent,
38-instance oracle from the definitions) CONDITIONAL-PASS ... under the chart
inputs, the transported root projection and the reviewed cone reduction".

(iii) Notes: `h2i-rcollapse-family-opus-20260914.md` sections 1-3;
`h2i-rcollapse-family-astra-20260914.md` sections 3-4;
`u2-universal-pole-lemma-gpt-6-astra-pro-20260914.md` sections 1-4.

(iv) Checkers: `check_h2i_rcollapse_family_opus.py`;
`check_h2i_rcollapse_family_astra.py`; `check_u2_universal_pole_lemma.py`.

(v) Consumes: A2 ((H1), (H2)); A1 ((H3), the top forms, gcd(m,n)=1, the
descent through the shear, `h4-uniform-descent-support-opus-20260914.md`
Theorem 3). Output: deg_r F = m, i.e. "A=r M_0(w)+N(w), M_0=-w^3+aw^2+dw+g,
N=-w^2+aw+h".

### 2.4 A4: collapsed moments, triple root, leading order, the surviving equality-order system

(i) Statement, in four reviewed pieces, all under the hypothesis
deg_r F = m supplied by A3 (they were proved before A3 closed and keep
r-collapse as a named hypothesis).

(A4a) Consequences of r-collapse, `s-coordinate-reduction.md` section 1:
"(a) F_m = M(w)^m with M a cubic, M = -w^3+lower, and deg_r G = n with
[r^n]G = c M^n ... (b) With s = M r + T_0, T_0 = F_{m-1}/(m M^{m-1}) in C(w),
the Tschirnhausen form F = s^m + sum_{j<=m-2} D_j(w) s^j holds with D_j in
C[w,1/M], and G in C(w)[s] is a polynomial of degree n in s. (c) J_{r,w} = M
J_{s,w}, and -kappa(r+w) = -kappa((s-T_0)/M + w), so the required
J_{s,w}(F,G) is -kappa s/M^2 - kappa(w/M - T_0/M^2)".

(A4b) Moment coordinates and the triple root, `finite-moment-coordinates-all-m.md`
section 2: for m>=3, F=s^m + sum_(i=0)^(m-2) D_i(w) s^i, G past the high rows,
I_j = Res_s(G F_s F^(-j/m)): "for any prescribed polynomial K(s,w) of
s-degree at most m-2, J(F,G)=K iff I_j'=Res_s(F^(-j/m)K), j=1,...,m-1. (3)",
hence "I_1'=b, I_2'=a, I_j'=0 for 3<=j<=m-1. (4) ... These are all the
residual rows, not a selected subset." Section 3: "If M is a cubic, this
forces a triple root ... The only remaining multiplicity pattern is
M=c(w-alpha)^3. The normalized cubic in the repository has c=-1." "This
implication is now proved for ALL m ... The conclusion is necessary, not
sufficient".

(A4c) The leading-order endgame, `h2ii-general-m-endgame-opus-20260914.md`:
section 3, with v = w - alpha, M = -v^3, "a = -kappa/M^2 = -kappa v^-6, b =
kappa ( (v+alpha) v^-3 + T_0 v^-6 )", "I_2 = kappa/(5 v^5) + const, so
ord(I_2) = 5 exactly (kappa != 0)"; section 4, Lemma 4.2 (valuation lemma),
Key Lemma 4.5 "Not all of I_1^loc, ..., I_(m-1)^loc vanish", and the
integrality bridge inserted at integration ("for every tied index d_i =
(m-i) lambda = ord(D_i) is an integer ... when lambda W is not an integer the
corresponding local homogeneous polynomial is identically zero"), giving
(4.1) "ord(I_j) = (n+m-j) lambda exactly" for some j; section 6:

> **Theorem 6.2 (leading-order endgame, m >= 4; AUTHOR PROOF, conditional on r-collapse
> and the audited inputs).** Let R := (S1) u (S2) u (D1) u (D2). For every m >= 4 and n > m
> coprime to m with (m,n) not in R, the residual system (3.1) has no solution with
> kappa != 0. For (m,n) in R every solution has theta = 0, T_0 = N, every D_j of pole order
> at most two, lambda = 5/(n+m-2), and the tied local polynomial of pattern (P): for (S1),
> (S2) a single D_j (j = 1 resp. 2) with a simple pole; for (D1), (D2) D_(j_1) with a simple
> pole and D_(j_2) with a double pole, delta_(j_2)/delta_(j_1)^2 one of the two roots of c_4.

with R = {(m,4m-3), 3 not dividing m} u {(m,4m-8), m odd} u {(2j+1,3j+1),
j>=2} u {(4i,6i-3), 3 not dividing i} (graph result line); "(D1) is precisely
GGV's gcd=16 family (2j+1, 3j+1)" (Remark (GGV)). On the family: "theta = 0,
T_0 = N, J* = {1, j+1}, ord D_1 = 2, ord D_(j+1) = 1, lambda = 1/j, x =
delta_1/delta_(j+1)^2 a root of c_4(n/m; 1, x)" (equality note, ESTABLISHED).

(A4d) The surviving system on the family, `h2ii-family-equality-endgame-opus-20260914.md`
sections 1-3: Lemma 2.1 (regularity at infinity: "every D_i lies in C[v^-1]"),
the graded next-order system with "the constant translation d_{0,0} = 0
normalized, the lower modes c_k are the free parameters and are essential"
(graph result), Lemma 3.3 ("Dropping the lower modes would therefore prove
the claim in one line; they cannot be dropped").

(ii) Evidence. PLAN section 1: "A4 collapsed moments, triple root,
leading-order valuation with the integrality bridge, the exact surviving
equality-order system. PROVED HERE (necessary only)". Graph:
direct-s-coordinate-reduction: PROVED-HERE-scoped (controller, checker).
direct-finite-moment-coordinates-all-m: PROVED-HERE-scoped-independent-audit;
"Opus adversarial review PASS (2544-check oracle importing nothing from the
lane; pairing matrix unit triangular m=2..12, triangular relation m=3..9,
triple root m=2..8, the m=2 exception confirmed)".
direct-h2ii-general-m-endgame-leading-order:
PROVED-HERE-scoped-independent-review; "GPT Luna (max effort)
CONDITIONAL-PASS 14 September 2026 under r-collapse, the audited
root-projection, high-row and finite-moment inputs, and the claim restricted
to coprime m<n outside R; the one requested repair (the tied-weight
integrality bridge before (4.1)) inserted at integration".
direct-h2ii-family-equality-endgame (sections 1-3):
PROVED-HERE-scoped-independent-review (see 2.5).

(iii) Notes: `s-coordinate-reduction.md` section 1;
`finite-moment-coordinates-all-m.md` sections 1-3;
`h2ii-general-m-endgame-opus-20260914.md` sections 1-6;
`h2ii-family-equality-endgame-opus-20260914.md` sections 1-3.

(iv) Checkers: `controller-uniform/collapsed_endgame_m3.py 4` and
`controller-uniform/check_s_coordinate_reduction.py`;
`check_finite_moment_coordinates.py` and
`controller-uniform/review-m3-opus/review_oracle.py`;
`check_h2ii_general_m_endgame_opus.py` and `check_h2ii_general_m_endgame.py`;
`check_h2ii_family_equality_endgame_opus.py`.

(v) Consumes: A3 (deg_r F = m); A2 (G = sum c_k P_k, the seven-parameter A
and deg_w E <= 3m-4 for the pole bounds of section 1 of the general-m note);
A1 (kappa != 0, the Jacobian target). The family has m = 2j+1 >= 5 for j >= 2,
so Theorem 6.2 (m >= 4) applies; j = 1 is (3,4), m = 3, handled separately
(`m3-weighted-collapse-and-pole-endgame.md`, audited) and by GGHV 2022.

### 2.5 A5: equality-order family exclusion for kappa != 0

(i) Statement. `h2ii-family-equality-endgame-opus-20260914.md`, section 4:

> **Theorem 4.3 (reduction; AUTHOR PROOF).** Let j >= 2 and assume r-collapse and the audited
> inputs. If (Piv_j) and (Res_j) hold at both roots x of c_4(nu; 1, x), then the residual system
> at (2j+1, 3j+1) has no solution with kappa != 0.

with (section 3) "(Piv_j) the free parameters are exactly c_(3j), ...,
c_(2j+2), c_(2j) (j of them)", and (Res_j) as in 1.1. (Piv_j) for every j,
`h2ii-family-uniform-fable-20260914.md`, section 4:

> **Theorem 4.1 ((Piv_j), AUTHOR PROOF).** For every j >= 2 and both roots x of c_4(nu; 1, x),
> every pivot minor of section 3 is nonzero; the free parameters of the graded elimination are
> exactly c_(3j), ..., c_(2j+2), c_(2j), and every solved unknown is a weighted homogeneous
> polynomial in them vanishing at c = 0.

and section 5:

> **Theorem 5.1 (CONDITIONAL on (Res_j)).** Let j >= 2 and assume r-collapse and the audited
> inputs. If (Res_j) holds at both roots of c_4(nu; 1, x), then the residual system at (2j+1, 3j+1)
> has no solution with kappa != 0.

The mechanism (Theorem 4.3, proof): "gamma is a common zero of the R_i, so
by (Res_j) P_1(gamma, 1) = 0, while the inhomogeneous row [v^-3] I_1 =
kappa/3 requires P_1(gamma,1) delta^(1/j) = kappa/3 != 0. Contradiction."
Fixed cases: (5,7) and (7,10), i.e. (Res_2), (Res_3), proved at both roots
(sections 5, 6 of the equality note; x in {1/5, 2/5} and (6 +- sqrt 3)/21).

(ii) Evidence. PLAN section 1: "A5 equality-order family exclusion for kappa
!= 0. OPEN uniform in j, rank 2A, H2(ii): (5,7), (7,10) PROVED HERE under
r-collapse (reviewed 14:10); (9,13), (11,16) char-0 unit ideal (18:20,
cofactors pending); (Piv_j) PROVED HERE for every j; (Res_j) for all j the
remaining step, and by the reviewed dictionary (19:30,
direct-h2ii-resj-ggv-dictionary) it is the SAME statement as B2 at d = j+1".
Graph: direct-h2ii-family-equality-endgame:
PROVED-HERE-scoped-independent-review; "GPT Luna (max effort)
CONDITIONAL-PASS 14 September 2026 under r-collapse, the audited inputs and
the all-j properties (Piv_j), (Res_j); two repairs applied at integration".
direct-h2ii-family-pivots-uniform: PROVED-HERE-scoped-independent-review;
"(Piv_j) proved for every j >= 2 by the displayed norm identities and
positivity inequalities". direct-h2ii-resj-ggv-dictionary:
PROVED-HERE-scoped-independent-review ("the dictionary and its converse
proved at scope"). t9-family-residue-constraints-j4-j5:
EXACT-COMPUTATION-SELF-AUDIT; "GPT Luna (max effort) CONDITIONAL-PASS ... with
the certificate step unsupported until the cofactors land".

(iii) Notes: `h2ii-family-equality-endgame-opus-20260914.md` sections 3-6;
`h2ii-family-uniform-fable-20260914.md` sections 1-5;
`h2ii-family-resj-astra-20260914.md` sections 1-5;
`h2ii-family-res-certificates-sonnet-20260914.md`.

(iv) Checkers: `check_h2ii_family_equality_endgame_opus.py`;
`check_h2ii_family_uniform_fable.py`; `check_h2ii_family_resj_astra.py`;
`check_h2ii_family_res_certificates.py` (with `formal/h2ii-family/certificates/res4.ms`,
`res5.ms`, `res4_msolve_gb.txt`, `res5_msolve_gb.txt`).

(v) Consumes: A4 (Theorem 6.2's tied configuration on (D1), the rows (3.1)
with their right-hand sides, Lemma 2.1, the graded system); A3 (r-collapse);
the hypothesis (Res_j). Output: for every j >= 2 with (Res_j) at both roots,
the shifted descended d=4 chart system at (2j+1, 3j+1) has no solution with
kappa != 0.

### 2.6 A6: conclusion

(i) Statement. `bridge-lemma-b-greater-than-20.md`:

> **Theorem (conditional).** If for every coprime pair (m,n) with n>m>=2
> the exact literal d=4 chart system is empty (F,G in the descent ring
> A=C[x,xy,xy^2,xy^3-cy] with the support bounds, leading forms H^m, H^n,
> H=r(r-lambda_0 w)^3, all zero strata retained, J_(r,w)(F,G)=-kappa*w with
> kappa!=0), then GGV's B is not 16, hence B>20 by their dichotomy
> (Corollary 7.12).

With A1c the universal quantifier over coprime (m,n) reduces to the family
(2j+1, 3j+1), j >= 1: every pair reaching the chart system lies in the
family, and the bridge's proof ("Hence B=16 would produce a forbidden
system") uses emptiness only for the pair actually produced.

(ii) Evidence. PLAN section 1: "A6 conclusion B != 16, then B > 20 by GGV.
conditional". Graph direct-bridge-lemma-b-greater-than-20: as in 2.1;
boundary "conditional on the emptiness theorem".

(iii) Note: `bridge-lemma-b-greater-than-20.md`, Theorem and "Bridge proof".
(iv) Checker: `check_bridge_lemma_b_gt_20.py`.
(v) Consumes: A1 (the representative and the chart system), A5 (emptiness
on the family for j >= 2), the j = 1 case ((3,4): `m3-weighted-collapse-and-pole-endgame.md`,
audited, and GGHV 2022 Theorem 2.1), GGV Corollary 7.12.

## 3. Route B: GGV's ODE, the equivalent formulation (B1-B3)

### 3.1 B1: corrected necessary reduction

(i) Statement. `ggv-b16-ode-opus-20260914.md`, section 0: "GGV
(arXiv:1310.8249v3, Theorem 2): with P = x^3 y + x^2 p2 + x p1 + p0, Q = x^2 y
+ x q1 + q0 and [P,Q] = x^4 y + mu0 + mu1 x + mu2 x^2 + mu3 x^3, A := y p1 -
q1 p2 + (3/4) q1^2 satisfies

    6 (A - q1^2/4 + mu3 q1/4 - mu2 y/6)^2
      = 4 y A A' + 6 (mu3 q1/4 - mu2 y/6)^2 - mu2 y q1^2 + 3 mu1 y^2 q1 - 6 mu0 y^3.   (3.8)

Their Section 3 also fixes q1(0) = mu3, q1'(0) = 0 ... and A(0) = -mu3^2/4,
A'(0) = mu2." Section 1: "(3.8) <=> A * M = V, M := 4 y A' - 6 A + L, L := 3
q1^2 - 3 mu3 q1 + 2 mu2 y, V := (3/8) q1^4 - (3/4) mu3 q1^3 + (3/2) mu2 y q1^2
- 3 mu1 y^2 q1 + 6 mu0 y^3." Section 2, the corrected third initial
condition and the residue identities: "mu3 A''(0) = -6 mu1 is FORCED by (3.8)
itself when mu3 != 0 (consistent with E2, the corrected third condition, and
inconsistent with the printed one unless q1''(0) = 0)"; "on every solution
with mu3 != 0: mu0 = mu2 a_2/3 = mu2 A''(0)/6 and ... mu3 mu0 = -mu1 mu2";
"So mu0 != 0 requires mu2 != 0 and (mu3 != 0 => mu1 != 0)". Monicity is the
scaling "E(A/c^2, q1/c, mu0/c^4, mu1/c^3, mu2/c^2, mu3/c) = E(A, q1, mu)/c^4"
(header); the audit (section 3, B.1) fixes the necessary direction: "the
NoB16 paper needs only 'B = 16 => a solution of the corrected necessary
system'", with d = 0, 1 and the zero polynomial handled separately.

(ii) Evidence. PLAN: "B1 corrected necessary reduction: B=16 gives a
solution of (3.8) with the five corrected conditions, mu0 != 0, monicity, d
= 0, 1 handled. available (reviewed)". Graph direct-ggv-b16-ode-cascade:
EXACT-COMPUTATION-SELF-AUDIT; "GPT Luna (max effort) CONDITIONAL-PASS ... as a
result about the GGV-normalized subsystem (q1(0)=mu3, q1'(0)=0, q1 monic,
d>=2); ... E1, the corrected initial condition (E2), the residue identity (E4)
and the resonance argument (E5) accepted as proved in full". The
B=16 -> normal form arrow is QUOTED-CHECKED (audit, section 3 table; GGV
1310.8249 Theorems 1 and 2).
(iii) Note: `ggv-b16-ode-opus-20260914.md` sections 0-2.
(iv) Checker: `check_ggv_b16_ode_opus.py`.
(v) Consumes: GGV 1310.8249v3 Theorems 1, 2 and Section 3 (quoted); nothing
from Route A.

### 3.2 B2: universal polynomial exclusion (OPEN)

(i) Statement (audit, section 4, rank 1B): "Uniform corrected-ODE
nonexistence: every polynomial solution of the normalized system has mu_0 =
0. ... Every degree, both mu_3 = 0 and mu_3 != 0 branches." Restated by the
Route B worker as the target b = mu2 = 0 (`r3-resj-uniform-astra-20260914.md`,
section 1: "[D], (14), identifies (Res_j) with b=0, NOT just mu0=0. Therefore
excluding bc!=0 alone leaves b!=0,c=0"; with m=mu3, b=mu2, c=[y^2]A:
"mu1=-mc/3, mu0=bc/3").

What is proved. (a) Necessary all-d structure
(`ggv-ode-all-d-astra-20260914.md`, node direct-ggv-ode-all-d-support-and-germs,
PROVED-HERE-scoped-independent-review): "a weighted support-semigroup
condition necessary for any polynomial solution ...; formal solutions at the
origin with mu0 != 0 for every d, so local origin conditions and
zero/infinity residue reciprocity cannot exclude B = 16". (b) The middle
block (`u4-ode-dense-termination-astra-20260914.md`, node
direct-ggv-ode-dense-middle-block, PROVED-HERE-scoped-independent-review as
an OPEN-status record): "the all-degree exclusion reduces to one statement:
the middle residual R of the note's (3) is nonzero whenever b c != 0,
uniformly in d, on the full high-row/initial-condition matching locus". (c)
The separated sector (`r3-resj-uniform-astra-20260914.md` Theorem 4 and
`r3-resj-uniform-astra-c1-20260914.md` Theorem, node
direct-resj-route-b-separated-sector-exclusion,
PROVED-HERE-scoped-independent-review): "**Theorem 4.** A solution with
b!=0,c=0 and gcd(g,K)=1 must have m!=0, d=3r^2 with r>=3, and
a=-1/[4(2r-1)] (the negative leading root)" and (C1) "**Theorem.** The
separated-gcd sector has no polynomial solution at any integer d>=3,
retaining both leading roots and both m strata." Review: "Claude Opus
(independent, own 57-check oracle ...) CONDITIONAL-PASS 14 September 2026
under the reviewed GGV inputs". (d) Fixed degrees
(t9-ggv-ode-fixed-degree-certificates, EXACT): d=6 charts 2-5 with
Nullstellensatz cofactors; d=5 chart q4 != 0, d=6 charts 0-1, d=7, 8 as
char-0 msolve unit ideals only; d <= 4 and d=5 with q4=0 exact in
`ggv-b16-ode-opus-20260914.md` section 4.

(ii) Evidence. PLAN: "B2 ... OPEN, rank 1B, external packet; evening: the c
= 0 separated sector (gcd(g,K) = 1) is empty for every d >= 3 ...; open
sectors: bc != 0 (all d) and c = 0 with a shared root of g and K". Graph
boundary of direct-resj-route-b-separated-sector-exclusion: "(Res_j) for all
j, equivalently (C_d) for all d, stays OPEN: the bc != 0 stratum is untouched
(the representation excludes nothing) and the c = 0 contact sector gcd(g,K)
!= 1 ... is described, not excluded; d = 7 with c = 0 lies in the contact
sector".
(iii) Notes as named in (i). (iv) Checkers: `check_ggv_ode_all_d.py`;
`check_u4_ode_dense_termination.py`; `check_r3_resj_uniform_astra.py`,
`check_r3_resj_uniform_astra_c1.py`, `oracle_r3_resj_uniform_astra_b_opus.py`;
`check_ggv_b16_ode_certificates.py`.
(v) Consumes: B1 (the corrected normalized system); the dictionary (2.5) for
the identification with (Res_j).

### 3.3 B3: conclusion

B2 for every d (mu0 = 0) contradicts B1's mu0 != 0, so B != 16, then B > 20
(audit section 3: "Universal nonexistence -> B != 16, CONDITIONAL: The
necessary direction of the normalization theorem suffices"; "B != 16 -> B >
20, QUOTED-CHECKED"). PLAN: "B3 conclusion. conditional". Relation to Route
A: (C_d) => mu0 = 0 at degree d ("The y^3 coefficient of (9) gives
mu0=mu2*A''(0)/6. It proves that (C_d) implies Route B's mu0=0; it does not
prove the reverse implication", dictionary note section 4); so the Theorem's
hypothesis, (Res_j) = (C_(j+1)) for all j >= 2, implies B2 at every degree
d >= 3, and Route B closes under the same hypothesis. Route B needs no
r-collapse and no chart; Route A needs no ODE.

## 4. What is known about the hypothesis (Res_j)

- Shape (`h2ii-family-uniform-fable-20260914.md`, section 5): "for each j,
  the j free modes gamma = (c_(3j), .., c_(2j+2), c_(2j)) with weights (1,
  .., j-1, j+1), the 2j-1 weighted homogeneous constraints R_e of weights e
  = 2j+2, .., 4j ..., and the source row [v^-3] I_1: P_1(gamma) delta^(1/j)
  = kappa/3 with P_1 of weight 2j+1. (Res_j): V(R_(2j+2), .., R_(4j)) is
  contained in V(P_1)." Equivalently E = 0 for the scalar E of the
  dictionary note (its Corollary, section 3: "All R_e vanish iff E=0").
- j = 2, 3 ((5,7), (7,10)): PROVED at both roots, exact linear pivots,
  resultants and gcd certificates (`h2ii-family-equality-endgame-opus-20260914.md`
  sections 5-6; reviewed); re-verified with an own oracle in the Fable note
  section 6 and by the cubic certificate of the dictionary note section 5
  ("A proposed quadratic certificate is refuted already at j=3; a cubic
  certificate proves that fixed case").
- j = 4, 5 ((9,13), (11,16)): "msolve in characteristic 0 returns the unit
  ideal (0.56 s and 39 s locally)" for the systems "at both roots at once in
  Q[x]/(c_4)" with "the tail P_1 saturated"; "the Nullstellensatz cofactors
  are PENDING (Singular liftstd, acluster 21750545, scluster 2713947); a
  char-0 unit ideal is exact for the fixed files but not an independent
  certificate under the repository standard" (graph
  t9-family-residue-constraints-j4-j5). PLAN section 1 counts these as
  "decided"; see section 7.
- j = 1 ((3,4)) is outside the definition (j >= 2) and is closed by the
  audited m=3 endgame and by GGHV 2022 Theorem 2.1 (with (5,7)).
- Route B sectors (3.2): the c = 0 separated sector gcd(g,K) = 1 is empty
  for every d >= 3; open are bc != 0 for all d, and c = 0 with a common
  root of g and K (contact sector), "d = 7 with c = 0 lies in the contact
  sector".
- Controls the hypothesis must respect (audit section 8; equality note
  FORBIDDEN INFERENCES): "keep both roots of the family's leading
  quadratic, lower modes that re-enter below leading order, all moment
  integration constants, and the separate H != 0, H = 0 != alpha, H = alpha
  = 0 cases"; "P_1^2 outside the ideal is NOT" a falsifier (dictionary
  note: "a prediction mismatch at j = 3 (P_1^2 outside the residue ideal,
  ranks 18 -> 19) is recorded").

## 5. Assembly of the proof (Route A)

Assume B = 16 and (Res_j) for every j >= 2 at both roots.

1. (A1a) Choose a GGV degree-gcd-minimal non-invertible Keller pair; its
   Corollary 5.21 normalization gives the literal (1,3) chart with p = 4m,
   q = 4n, 1 < m < n coprime, the polygon and the inputs of (A1b).
   QUOTED-CHECKED + PROVED HERE (bridge note).
2. (A1b) The literal-chart corner theorem: the (4,-1)-faces are
   x^m (x y^4 - lambda_0)^(3m), x^n (x y^4 - lambda_0)^(3n), C = y^3, all
   thirteen squarefree strata excluded. PROVED HERE (audited).
3. (A1c) The family restriction: (m,n) = (2j+1, 3j+1) for some j >= 1.
   PROVED HERE (reviewed). j = 1 is disposed of by the audited (3,4)
   exclusion and GGHV 2022; henceforth j >= 2, m = 2j+1 >= 5.
4. (A1d) Active gcd g in {1,2}; descent F, G in A for g = 1 (integrality,
   Corollary 5 of H4) and for g = 2 (Type I, a = 0). PROVED HERE (reviewed
   / audited), Makar-Limanov QUOTED-CHECKED.
5. (A1e) Chart data: total degrees 4m, 4n, top forms H^m, H^n, w-degrees
   3m, 3n, the finite row system J = -kappa w; normalization c = lambda_0
   = 1; shear to J = -kappa (r + w), top forms (-r w^3)^m, (-r w^3)^n.
   PROVED HERE / AUTHOR PROOF (chart-polygon note, review pending).
6. (A2) Root projections P_k polynomial and descending; G = P_n +
   sum lambda_k P_k with every constant; residual rows w^0..w^(3m-2);
   F = A^m + E, deg_w E <= 3m-4. PROVED HERE (audited).
7. (A3) deg_r F = m: the cone reduction (Theorems 2.3, 3.1, Corollary 3.2)
   plus Lemma P at (3,2), (2,1), (3,1) (two independent proofs). PROVED
   HERE (reviewed).
8. (A4) M cubic, s = M r + T_0, F = s^m + sum D_i s^i; the m-1 moment rows
   I_1' = b, I_2' = a, I_j' = 0; M = -(w - alpha)^3; ord I_2 = 5; the
   valuation lemma, Key Lemma and integrality bridge; on the family the
   tied configuration Phi_0 = 1 + t + x t^2 with x a root of c_4; the
   graded next-order system with the lower modes as free parameters.
   PROVED HERE (audited / reviewed), necessary conditions only.
9. (A5) (Piv_j) for every j (Theorem 4.1, Fable); Theorem 4.3 with (Res_j):
   the residual system at (2j+1, 3j+1) has no solution with kappa != 0.
   CONDITIONAL on (Res_j).
10. (A6) The bridge lemma: the pair of step 1 would produce a nonempty
    chart system at some family member, contradicting step 9; so B != 16
    and B > 20 by Corollary 7.12. CONDITIONAL.

Hostile controls survived at each step (AGENTS.md; audit section 8):
the completion control f + alpha w, the finite-row family, the (32,48)
near-Keller control (fails J_11 = 0; has both GGV faces), the extreme-row
control, the Jacobian-zero compositions (kappa = 0, "(3) reads 0 = 0" in
Lemma P), the automorphisms P = x + y^n, Q = y + P^k, the Abhyankar pair
C = x^2 y (y+1)^3, D = x y (y+1) (nonconstant source), and the n = 5
witness A = r (r-w)^3 - (w-r)^2, B = r (w-r) + 1/3 (e = b = f = 0, satisfies
A3's conclusion, fails row 0).

## 6. Map to the Lean modules (`jc2-formal/B16/README.md`, brief of 14 September 20:15)

| Step | Module (README number) | Note(s) followed | Hypotheses exposed in Lean |
|---|---|---|---|
| A1e (chart, shear, descent ring) | 1 `Corner/ChartSystem.lean` | `h4-uniform-descent-support-opus-20260914.md` Theorem 3; `uniform-chart-reduction-and-n5-witness.md` section 1 | none (support-only remainder dimension 3(m-1)(5m+4)/2 as a check) |
| A4b (moments, triple root) | 2 `Corner/Moments.lean` | `finite-moment-coordinates-all-m.md` (2), (3), (5), section 3 | `algebraic-analysis` main d675d7c pinned |
| A3 (cone reduction) | 3 `Corner/ConeCut.lean` | `h2i-rcollapse-family-opus-20260914.md` Theorem 2.3, Theorem 3.1 (r_A = infinity repair), Corollary 3.2 | none |
| A3 (Lemma P) | 4 `Corner/LemmaP.lean` | `h2i-rcollapse-family-astra-20260914.md` (first choice); `u2-universal-pole-lemma-gpt-6-astra-pro-20260914.md` (fallback) | none |
| A1b, A1c (corner theorem, family) | 5 `Corner/GGVCorner.lean` | `ggv-literal-chart-corner-theorem.md`; `ggv-family-literal-chart-opus-20260914.md` | GGV Theorem 7.11, Propositions 5.20, 6.1(9), 8.1, 8.3, Corollary 7.4, Theorem 2.6 as interfaces |
| A4c, A4d, A5 | 6 `Corner/LeadingOrder.lean` | `h2ii-general-m-endgame-opus-20260914.md`; `h2ii-family-equality-endgame-opus-20260914.md` Theorem 4.3; `h2ii-family-uniform-fable-20260914.md` Theorem 4.1 | `ResidueConstraintsUniform` := (Res_j) for all j >= 2 at both roots (section 1.1) |
| A1a, A1d, A6 | 7 `Corner/BridgeB16.lean` | `bridge-lemma-b-greater-than-20.md` | Makar-Limanov active-gcd input, g=1 / g=2 descent split, GGV Corollary 7.12 as interfaces; `noB16_of_residueConstraints`, `bGreaterThan20_of_residueConstraints` |
| Theorem (1.2) | 8 `B16/Challenge.lean`, `B16/Solution.lean` | this document | `NoB16`, `BGreaterThan20` with the interface hypotheses spelled out |
| Route B (B1-B3) | not formalized ("the ODE fixed-degree batches and the dictionary" are supplements); module 12 `Atlas/Endgame.lean` relates the d=4 family instance to `ResidueConstraintsUniform` | | |

A2 (the high-row normal form and the root projections) is consumed by
modules 1, 3 and 4 as the hypotheses (H1), (H2); the README's first list
(item 4, `UniformResidual.lean`, with `GeneralRCollapse` as a hypothesis)
predates the closure of A3 and is superseded by the brief's modules 3-4
(section 7, item 6).

## 7. Discrepancies (recorded, not resolved)

1. j = 4, 5 "decided". PLAN section 1 (A5 line, and the H2 exit line
   "(Res_j) for all j") and `jc2-formal/B16/README.md` ("j <= 5 done") count
   (Res_4), (Res_5) as decided; the graph node
   t9-family-residue-constraints-j4-j5 (EXACT-COMPUTATION-SELF-AUDIT) and
   its note record a char-0 msolve unit ideal with "the Nullstellensatz
   cofactors ... PENDING" and "not an independent certificate under the
   repository standard". `formal/h2ii-family/certificates/` holds only the
   `.ms` inputs and the msolve outputs at 0778437.
2. "A5-uniform = B2 on the family degrees". PLAN section 1 and the graph
   result line of direct-h2ii-resj-ggv-dictionary say (Res_j) and B2 at d =
   j+1 are "the same statement"; the dictionary note proves (Res_j) <=>
   (C_(j+1)) (mu2 = 0) and only "(C_d) implies Route B's mu0=0; it does not
   prove the reverse implication"; the Route B note restates the target as
   b = mu2 = 0 for this reason ("NOT just mu0=0").
3. Boundary line now corrected. The graph node
   direct-h2ii-family-equality-endgame's boundary line records "(Piv_j) is
   proved for every j (direct-h2ii-family-pivots-uniform) and (Res_j) for
   all j is OPEN, so the uniform-in-j exclusion is OPEN", consistent with
   direct-h2ii-family-pivots-uniform, which records (Piv_j) PROVED HERE for
   every j >= 2 (PLAN agrees); the two nodes no longer disagree.
4. The equality-order (Res_j) definition. The equality note's Definition
   uses the 2j-1 rows [v^-1] I_i extended at integration to "EVERY surviving
   post-pivot constraint"; the dictionary note's terminal claim and the
   Fable note section 5 use "R_e=0 (2j+2<=e<=4j)" and "V(R_(2j+2), ..,
   R_(4j))", the cokernel per degree. They coincide under (Piv_j) (the
   dictionary's Corollary "All R_e vanish iff E=0" is stated for its
   pencil); no note states the identification of the two index sets
   explicitly.
5. A1e's chart-data note. `chart-polygon-consequences.md` is
   AUTHOR-PROOF-review-pending in the graph and in PLAN section 2, while
   PLAN section 1 lists A1 as "available (assemble)" and the audit table
   classifies the descent/chart arrow PROVED HERE; the README puts its
   "degree and w-depth bounds" in module 1 "when its review lands".
6. Lean README. Its first module list (item 4, `UniformResidual.lean`,
   "the open steps as hypotheses: `GeneralRCollapse` (A3)") and its brief
   (modules 3-4 prove A3; "every item of the B16 skeleton is PROVED HERE ...
   except one statement") disagree; the brief is dated later (20:15).
7. Scope wording of the dictionary review: the review line reads "(C_d),
   i.e. A'(0) = 0 for every polynomial solution ... at degree d >= 5, is by
   (14) a verbatim restatement of (Res_(d-1))" while (14) is stated for j
   >= 2, i.e. d >= 3; the difference is only which cases are open.
8. GGHV's small-degree result. PLAN section 1 says "(5,7) excluded in the
   literature (GGHV 2022, max degree 112 < 125; in this machine still to
   do)" in the Narrowing paragraph and, in the same section, "(5,7), (7,10)
   PROVED HERE under r-collapse"; the family note's boundary says "(3,4) and
   (5,7) are excluded in the literature (GGHV 2022 Theorem 2.1)". The
   literature exclusion is unconditional, the repository's is conditional
   on the chart inputs; both are cited, neither is re-quoted here.
