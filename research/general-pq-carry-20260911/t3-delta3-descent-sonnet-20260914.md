# T3: descent per chart for the thirteen Delta=3 alpha=1 types

Reviewed twice 14 September (GPT Luna, max effort; logs `controller-uniform/reviews/t3-sonnet.md` FAIL on a one-witness-per-type argument, an overstated equivalence and an overgeneralized alpha>1 claim, escalated to Opus; `t3-opus.md` CONDITIONAL-PASS): Lemma 1 (the per-stratum g-forcing from the printed ranges) and the beta=4 chart arithmetic proved in full; C = y^4 on every alpha=1 stratum except (1,II, h=1) and (2,A, h=1); descent CONDITIONAL on v_0(R) >= 0 for every Delta=3, beta=4, g>=2 corner (not proved anywhere) and on the front-end hypotheses; the two g=1 strata OPEN (1 < h_K < p); alpha>1 scoped to the cited cover. Status: CONDITIONAL.

14 September 2026. Worker packet T3 (`PLAN.md` section 4, feeds H4), slug
`t3-delta3-descent`, model Sonnet, escalated to Opus the same day after
the GPT Luna review (FAIL, `coord/reviews/t3-sonnet.md`). Status:
**CONDITIONAL** on v_0(R)>=0 for every alpha=1 stratum with nu>=2 (C=y^4
proved there), **OPEN** for the two strata (1,II,h=1) and (2,A,h=1) at
g=1 (H4's own 1<h_K<p question), scoped Laurent statement for alpha>1.
Nothing here settles an emptiness or existence question; original
unrestricted JC2 remains OPEN. Checker: `check_t3_delta3_descent.py`
(predictions P1-P6, 44 checks, all PASS, 3.3 s).

**Escalated to Opus 14 September.** What changed against the Sonnet
text: (1) the g-forcing lemma is now proved for EVERY alpha=1 stratum of
every type from the classification's own multiplicity ranges (Lemma 1,
per-type ranges displayed, Type VI's 0<j<2v, j!=v handled by "the only
multiple of v in (0,2v) is v"), not for one witness per type; it also
shows that Types II and A force g>=2 on all their strata with h>=2, so
the open g=1 strata are exactly two: (1,II,h=1) and (2,A,h=1). (2)
"descent, i.e. h_K=1" is replaced by the one-way Lemma 6 implication;
C=y^4 and descent are handled separately (Theorem 2, Corollary 5); the
g<=6 tables are cited only as admissible face data. (3) The alpha>1
section is restricted to the cited Type II (3,5) cover (which is Delta=2)
plus a conditional face identity (Lemma 3) on a pure cover chart, with no
universal Delta=3 Laurent claim. (4) The checker enumerates 440 strata
in a finite window, uses a generic symbolic B, and the actual types'
monomials at alpha>1.

```
TERMINAL CLAIM: for every alpha=1 stratum of each of the thirteen
Delta=3 types (delta=3h-K, beta=4): the chart (D-b_0,1/y), the descent
ring A of H4, and the descent decision, namely (a) on every stratum
except (1,II,h=1) and (2,A,h=1): C(y)=y^4 for every actual Keller pair
of the front end whose maximal face lies on that stratum, and F,G in A
CONDITIONAL on v_0(R)>=0; (b) on the two exceptional strata: the same
when the actual g>=2; at g=1, descent <=> C(y)=y^4, h_K=1 => C(y)=y^4,
and 1<h_K<p OPEN. For alpha>1: the chart is not birational and the
only audited cover statement is the Delta=2 Type II (3,5) one. Nothing
about emptiness.

ESTABLISHED (each at its own scope; "g" is the active gcd of the full
Magnus window of the actual source pair, the same object in the two
notes cited, both quoting the full-window theorem):
delta-three-maximal-face-classification.md (PROVED HERE at face scope,
audited CONDITIONAL-PASS): the thirteen types; corner arithmetic (7)
alpha*delta=3h-K, beta*delta=3e-K; nu=p/gcd(p,r,S_1..S_s) (8) and nu|g;
the K=1 multiplicity table with (9), the even-delta branch with (10),
the K=2 table, with their integer ranges; (11),(12); "Polynomial
primitive root" (D in C[x,y]); "Exactly when the chart is birational"
([C(x,y):C(D,y)]=alpha, the alpha=1 stratum (17) delta=3h-K, the
nonnegative-l conditions per type); the g<=6 lists as admissible face
data only. h4-uniform-descent-support-opus-20260914.md (PROVED HERE at
scope): Theorem 1 (i)-(iii), Theorem 2 (F,G Laurent => C_0=1), Theorem
3 (A=C[g_0..g_mu]), Proposition 4, Corollary 5 (C=y^beta and v_0(R)>=0
=> F,G in A), Lemma 6 (h_K=1 => C=y^beta), section 3 "Consequences"
(C=(A^{1/p})_+, A=[x^p]P). horizontal-corner-comparison.md (10)
(alpha>1 or g>1 => [x^{alpha p}]P=y^{beta p}). alpha-greater-than-one-
cover-chart-test.md sections 1-2 (the Type II (3,5) cover only).

FIRST GAP: (i) v_0(R)>=0 for R=(P^{g/p})_+ at a Delta=3, beta=4, g>=2
corner is not established by any audited note; (ii) C(y)=y^4 at g=1 on
(1,II,h=1) and (2,A,h=1) is open for 1<h_K<p, h_K|gcd(p,q) (H4 section
8). Both are used, not closed.

FALSIFIER: an alpha=1 stratum of a type other than (1,II,h=1),
(2,A,h=1) whose multiplicity data, built from the tables, has nu=1; a
built face whose top x-row is not y^{4p}; a stratum with l>=0 that
Lemma 1's case analysis does not reach; an element with C=y^4 that the
substitution oracle accepts into C[r,w] despite a w=0 pole.

FORBIDDEN INFERENCES: g>=2 alone does not give F,G in A (Corollary 5
needs v_0(R)>=0); the face's own top row [x^p]F=y^{4p} is not the pure
edge [x^p]P=y^{4p} of the full P (that is (10) at g>1, or Lemma 6 at
h_K=1); h_K=1 => C=y^4 is one-way, descent is not "h_K=1"; admissible
face data at g<=6 is not an actual Keller pair; Laurent polynomiality
and fraction-field finiteness are not descent (Theorem 1); a finite
stratum window is a regression, the proof is Lemma 1.

CHECK: check_t3_delta3_descent.py. Independent oracle: every stratum's
face is built from (h,e,l,r,S_i) by direct expansion, p and [x^p]F are
read off, nu is recomputed from (8); Lemma 1's gcd facts by brute force;
descent decided by literal substitution with generic symbolic B and
cancel(); the alpha>1 identity on the actual types' face monomials;
the (3,5) cover replayed from its displayed root. No Groebner basis,
no run over 60 s.
```

## 1. Common chart setup (beta=4 on every alpha=1 stratum)

By (7), alpha=1 means delta=3h-K, hence e=h+delta=4h-K and
beta*delta=3e-K=12h-4K=4*delta, so beta=4 on every alpha=1 stratum of
every type. D=(P^{1/p})_+ is in C[x,y] ("Polynomial primitive root"),
deg_x D=1 with leading term x*y^4 ("Exactly when..."), so D=x*C(y)+B(y),
C monic of degree 4, deg B<=4, and the chart of H4 (1) is

    r=D-b_0, w=1/y, Ct(w)=w^4*C(1/w), Bt(w)=w^4*(B(1/w)-b_0),
    x=(r*w^4-Bt(w))/Ct(w), y=1/w.

Write mu=ord_{y=0}C, C=y^mu*C_0(y), C_0(0)!=0. Two separate statements
are used below and never merged: by Theorem 2, F,G in C[r,w] (or even
in C[r,w,w^-1]) forces C_0=1, i.e. C=y^4; by Corollary 5, C=y^4 together
with v_0(R)>=0, R=(P^{g/p})_+, gives F,G in A=C[g_0,...,g_4],
g_k=r*w^k-[w^k*B(1/w)]_{>=0} (Theorem 3 at mu=4), for whatever B the
corner has (B needs the full root D and is not computed here). At g=1,
R=D=r+b_0 and v_0(R)=0 with no computation; at g>=2 the pole condition
is a genuine per-corner question (checker P3: with generic symbolic B,
D^2+y has C=y^4 and v_0=-1, D^2+x has v_0>=0; C=y^4 decides nothing).

## 2. Lemma 1: nu on every alpha=1 stratum

The strata are the integer multiplicity data of the classification's
tables restricted by (17). Throughout, S=sum S_i, p=l+h*S (alpha=1),
and nu=p/gcd(p,r,S_1,...,S_s) by (8); the table's nu column is quoted
per type, and every nu entry is proved in the classification from (8)
("This proves every nu entry"). The arithmetic facts used:

    (G1) 0<k<v  => v does not divide k => gcd(v,k)<=v/2 => v/gcd(v,k)>=2.
    (G2) 0<j<2v, j!=v => v does not divide j (the multiples of v in the
         open interval (0,2v) are exactly {v}) => v/gcd(v,j)>=2.
    (G3) gcd(v,j,k) divides gcd(v,j); so 0<j<v gives v/gcd(v,j,k)>=2.
    (G4) delta0(3h-1)=(3h-1)/gcd(3h-1,2) equals 1 iff h=1 (3h-1=2);
         for h>=2, 3h-1>=5 and delta0>=(3h-1)/2>=5/2, so delta0>=3.

**Lemma 1.** On every alpha=1 stratum of every one of the thirteen types,
nu>=2, except exactly the strata (K,type,h)=(1,II,1) and (2,A,1), on
which nu=1 for every scale. In particular, on every other stratum an
actual face forces g>=2 (nu|g, g a positive integer).

**Proof, K=1** (delta=3h-1>=2, e=4h-1, h>=1). Types with (9): v=p/delta,
j=(r-l)/delta, l=hj-v, r=ej-v, l>=0 required.

- I: j=2v, S=(v), l=(2h-1)v>=0 for all h. nu=delta>=2.
- III: j=v, S=(v,v), l=(h-1)v>=0. nu=delta>=2.
- IV: j=2v, S=(k,v-k), 0<k<v, l=(2h-1)v>=0. nu=delta*v/gcd(v,k)>=2delta
  >=4 by (G1).
- V: j=v, S=(v,k,v-k), 0<k<v, l=(h-1)v>=0. nu=delta*v/gcd(v,k)>=4 by
  (G1).
- VI: S=(v,2v-j), 0<j<2v, j!=v, l=hj-v>=0 (at h=1: v<j<2v; at h>=2 the
  range is the printed one cut at j>=v/h). nu=delta*v/gcd(v,j)>=2delta
  >=4 by (G2). This is the stratum family the Sonnet text did not
  cover (its witness j=3 > v=2 is in this range).
- IX: S=(v,v,v-j), 0<j<v, l=hj-v>=0 (so h>=2, delta>=5).
  nu=delta*v/gcd(v,j)>=2delta>=10 by (G1).
- X: S=(v,v,k,v-j-k), j>0, k>0, j+k<v, l=hj-v>=0 (so h>=2).
  nu=delta*v/gcd(v,j,k)>=2delta>=10 by (G3).

Types with (10): epsilon=gcd(delta,2), delta0=delta/epsilon, V=p/delta0,
v=V/epsilon (a half-integer when delta is even), S_c=2v,
l=(h-1)v-ht, r=(e-1)v-et, l>=0 required.

- II: t=0, S=(2v), l=(h-1)v>=0 for all h. nu=delta0. By (G4), nu=1 iff
  h=1 (delta=2, e=3, the face (xy^4-cy)^p of (11)), and nu>=3 for every
  h>=2 (delta=5: nu=5; delta=8: nu=4; in the checker window the minimum
  at h>=2 is 4).
- VII: S=(2v,t), t integer, 0<t<v; l=(h-1)v-ht>=0 forces h>=2 (at h=1,
  l=-t<0), so delta>=5 and delta0>=3 by (G4). Since 0<t<v<=V, V does
  not divide t and V/gcd(V,t)>=2 by (G1) with V in place of v.
  nu=delta0*V/gcd(V,t)>=2delta0>=6.
- VIII: S=(2v,k,t-k), k and t-k positive integers, t<v; l>=0 forces
  h>=2 as in VII. gcd(V,k,t-k) divides gcd(V,k) and 0<k<t<v<=V, so
  V/gcd(V,k,t-k)>=2 by (G3). nu>=2delta0>=6.

**Proof, K=2** (delta=3h-2 odd, so h odd; e=4h-2). v=p/delta,
j=(r-l)/delta, l=hj-2v, r=ej-2v.

- A: j=2v, S=(v), l=2(h-1)v>=0 for all odd h. nu=delta=3h-2: equal to 1
  iff h=1 (delta=1, e=2, the face (xy^4-cy^2)^p of (15)); h>=3 gives
  nu>=7.
- B: j=v, S=(2v), l=(h-2)v>=0 requires h>=2, so h>=3 (odd), delta>=7.
  nu=delta>=7.
- C: S=(2v,v-j), 0<j<v, l=hj-2v>=0 requires h*j>=2v, impossible at h=1
  (j<v), so h>=3, delta>=7. nu=delta*v/gcd(v,j)>=2delta>=14 by (G1).

Every case of every table is covered, and nu=1 occurs only at (1,II,1)
and (2,A,1). QED.

Remarks. (i) The source bound (13), h*ell0<=gK, corroborates the h>=2
strata: g>=h/K there, so g>=2 for K=1, h>=2 and for K=2, h>=3; Lemma 1
does not use it. (ii) Checker P1 enumerates all 440 strata with K=1,
h<=4, V or v<=6 and K=2, h in {1,3,5}, v<=6, builds each face by
expansion, reads off p and [x^p]F, recomputes nu from (8) and finds
nu=1 exactly on (1,II,1) and (2,A,1); the minimal nu per type in that
window is I 2, II 1 (h=1) and 4 (h>=2), III 2, IV 4, V 4, VI 4, VII 10,
VIII 20, IX 10, X 20, A 1 (h=1) and 7 (h>=3), B 7, C 21, all as
predicted before the run. The window is a regression; the proof is
above. (iii) The g<=6 lists of the classification are admissible face
data, consistent with Lemma 1 (Type III at g=1 has alpha=2 only, Type B
at g=1 has alpha=4 only, Types II and A are the only ones listing
alpha=1 at g=1); they are not realized Keller pairs and are not used.

**Corollary 2 (C=y^4 on the nu>=2 strata).** Let (P,Q) be an actual
Keller pair of the front end satisfying the classification's hypotheses
(degree-sum-minimal, nonmonomial actual maximal face, full-window power
theorem, source bound, strict-slope theorem), with a Delta=3 corner at
alpha=1 whose maximal face lies on a stratum other than (1,II,1) and
(2,A,1). Then [x^p]P=y^{4p} and C(y)=y^4.

**Proof.** nu|g (classification, (8) and the quoted full-window theorem,
at exactly these hypotheses) and nu>=2 (Lemma 1) give g>=2. Then (10)
of horizontal-corner-comparison.md, at alpha=1 and g>1, gives
[x^p]P=y^{beta p}=y^{4p}. By H4 section 3 ("Consequences for item (b)"),
C=(A^{1/p})_+ with A=[x^p]P, so C=y^4. QED.

Corollary 2 uses no pole computation and no Kummer degree; it is
unconditional in g on those strata because g=1 is excluded by nu|g. It
says nothing about F,G in A.

## 3. Descent decision per stratum

**(a) Every stratum with nu>=2** (all strata of I, III, IV, V, VI, VII,
VIII, IX, X, B, C, and the h>=2 strata of II and A). C(y)=y^4 by
Corollary 2, so C_0=1, mu=4, and the descent ring is A=C[g_0,...,g_4] of
section 1 for the corner's own B. F,G in A holds CONDITIONAL on
v_0(R)>=0 for R=(P^{g/p})_+ (Corollary 5, whose hypotheses C=y^beta and
v_0(R)>=0 are then both needed, the first proved, the second not).
Since g>=2 on these strata, R is a higher root, never D itself, and no
audited note computes v_0(R) for a Delta=3, beta=4 corner: the only
audited pole computations are Delta=2, beta=3, g=2 (g2-delta2 Type I,
v_0(R)>=0 after the a=0 exclusion; Type II, v_0(R)=-1 and descent
fails). Neither transfers. The gap is real, not a formality (checker P3
with generic symbolic B).

**(b) The strata (1,II,h=1) and (2,A,h=1).** Their faces are
(xy^4-cy)^p resp. (xy^4-cy^2)^p and nu=1, so nu|g imposes nothing on g.
Two cases, by the actual g of the pair (unknown here):

- g>=2: exactly as in (a): C=y^4 by (10) and H4 section 3, F,G in A
  conditional on v_0(R)>=0.
- g=1: R=D=r+b_0, v_0(R)=0, so Corollary 5 reads "C=y^4 => F,G in A",
  and Theorem 2 reads "F,G in A => C=y^4". Hence at g=1

      descent (F,G in A)  <=>  C(y)=y^4.

  What is known about C(y)=y^4 there: Lemma 6 gives the ONE-WAY
  implication h_K=1 => C=y^4 (h_K=[C(y,a):C(y)], a=A^{1/p},
  A=[x^p]P); by horizontal-corner-comparison.md section 3, h_K|p and
  h_K|gcd(p,q), h_K<p when p does not divide q, and C!=y^4 forces
  tau!=0, a_{1-p}!=0, consistent with g=1. So the open strata are
  exactly 1<h_K<p, h_K|gcd(p,q), where no audited note forces C=y^4 and
  the ODE alone cannot (H4's control, the h=p family). Type 2,A at h=1
  is the K=e=2 equality case of "Polynomial primitive root", which
  proves D in C[x,y] and nothing about C(y). **OPEN.** If C!=y^4 on such
  a pair, then x itself is not Laurent in the chart (Theorem 1(i),
  checker P4 with C=y^3(y-c)) and no Keller pair descends there
  (Theorem 2); non-existence of such a pair is not asserted.

No inference from the g<=6 tables enters (a) or (b).

## 4. alpha>1: scoped statement

For alpha>1 the chart (D,1/y) has field degree [C(x,y):C(D,y)]=alpha>1
("Exactly when...", proved in full), so membership in C[D,1/y] is not
descent in birational coordinates and any descent statement must be
posed on a cover (H4 section 7). The only audited cover computation in
the repository is the Type II (3,5) cover of alpha-greater-than-one-
cover-chart-test.md, sections 1-2: it is a Delta=2 corner (beta-alpha
=2), with the cover root r=x*t^5 exactly (strict-slope theorem at its
support), and compulsory poles ord_w F=-3p/2, ord_w G=-3q/2 at its
scope (g=2, even p, first live d=6). That statement is quoted at its
scope and not extended: no Delta=3, alpha>1 corner has an audited cover
root, an audited B(t)=0, or an audited compulsory negative row, and none
is claimed here (checker P6 replays the cited root and the rows w^-3,
w^-2 of R from the displayed D as a regression).

The one exact Delta=3 statement available from the definitions is a
face identity on a pure cover, conditional on purity:

**Lemma 3 (face image on a pure cover chart).** Let a Delta=3 corner
have data (h,e,K,delta,alpha,beta) with (7), face F=x^l*y^r*prod(u-c_i)
^{S_i}, u=x^h*y^e, S=sum S_i. Under the monomial substitution
x=r*w^beta, y=w^{-alpha},

    u -> r^h*w^K,   x^l*y^r -> r^l*w^{-K*S},
    F -> r^l*w^{-K*S}*prod_i (r^h*w^K-c_i)^{S_i},

so the image of the face has lowest w-row w^{-K*S} with coefficient
r^l*prod(-c_i)^{S_i}!=0 and highest w-row w^0 with coefficient
r^{alpha p}.

**Proof.** beta*h-alpha*e=[(3e-K)h-(3h-K)e]/delta=K(e-h)/delta=K by
(7). With l=alpha*p-h*S and r=beta*p-e*S (the corner relations),
beta*l-alpha*r=-S(beta*h-alpha*e)=-K*S. The product expands with lowest
term at every factor's constant -c_i and highest term at r^{hS}w^{KS}.
QED. (Checker P5 at the smallest alpha>1 stratum of each of the
thirteen types in the window, actual monomials, random levels.)

Scope of Lemma 3: it is an identity about the FACE under the PURE chart.
It becomes a statement about the literal transforms F only if (i) the
cover root is pure (no B(t)-term, proved only for the (3,5) support) and
(ii) the row w^{-K*S} is not cancelled by non-face terms of P, which
requires the support polygon of P at that corner. Neither is decided
here; no Delta=3 alpha>1 corner is asserted Laurent or polynomial.

## 5. First gap

1. On every nu>=2 stratum (section 3(a)): C=y^4 is proved (Corollary 2),
   F,G in A is CONDITIONAL on v_0(R)>=0 for the higher root
   R=(P^{g/p})_+, g>=2, not established for any Delta=3, beta=4 corner.
2. On (1,II,h=1) and (2,A,h=1) at g=1: C=y^4 is OPEN for 1<h_K<p,
   h_K|gcd(p,q); at g>=2 gap 1 applies.
3. For alpha>1: nothing beyond non-birationality and the cited (3,5)
   cover; Lemma 3 is conditional on purity and says nothing about F.

## 6. Controls

| Control | Effect on this note |
|---|---|
| Abhyankar C=x^2y(y+1)^3, D=xy(y+1), dC^dD=C dx^dy | Lemma 1 is gcd arithmetic on multiplicity ranges, no Jacobian; Corollary 2 rests on nu\|g and (10), both proved at actual-source scope with the Jacobian used there, not on a perfect-power inference; its top row y(y+1)^3 is not a square (h_K=2), Lemma 6 is silent, as in H4's control table. J(C,D)=C is not constant, so it is outside every cited theorem. |
| g2-delta2 Type II (Delta=2, beta=3, g=2), v_0(R)=-1 | Confirms gap 1 is genuine in an audited g>=2 example; nothing here claims the Delta=3 analogue is regular. |
| Type II (3,5) cover, compulsory poles | Section 4 quotes it at its own Delta=2 scope; Lemma 3 reproduces only the face part of the mechanism and is conditional on purity. |
| Completion f+alpha*w, finite-row family, (32,48), extreme-row | Row-system controls; no passage from rows to descent is made here. |
| Automorphisms P=x+y^n, Q=y+P^k | Outside the Delta=3 corner hypotheses; on a pure chart y^n maps to w^{-n}: birationality is not descent, consistent with sections 1 and 4. |
| Jacobian-zero compositions | Satisfy face data but J=0; Corollary 2 needs the Keller hypothesis through (10) and the full-window theorem, so they do not instantiate it. |
| P_good=(xy^4-y^2)^2+y^3+y+1 (classification's own) | C=y^4, polynomial D, yet D^2+w^-3+w^-1+1 has v_0=-3: the pattern of checker P3 with generic B; gap 1 in one line. |
| Synthetic C=y^3(y-c) (checker P4) | Illustrates the open branch of 3(b) only; not asserted for an actual pair. |
