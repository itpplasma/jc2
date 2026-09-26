# Fresh independent review: Theorem C410, the (4,10) cusp ceiling

Reviewer: Claude Opus (fresh; not the author). Base: origin/main `6f745727`. Object:
`research/coord-20260922/bl2-r6b-410-cusp-ceiling/proof.md` (committed in `f027aad8`,
sha256 prefix `730745bc339eba4c`), with `check_cusp_410.py`, `checks.json`, `check.log`.
Location note: the harness assigned this directory; the task text named
`bl2-r6b-410-cusp-ceiling/review-opus-bl3/`. I wrote only here, so the object directory is untouched.

## 1. Reconstruction of the ceiling (method F7)

Put the branch at t=0 and subtract constants. Multiplicity two gives min(ord p, ord q)=2, and
ord p<=4. Let x be the order-two coordinate and sigma its local deck involution (sigma=-t+...).
The branch has type (2,N) exactly when ord_t(y - y o sigma)=N. This follows from s^2=x with s/t a
unit, because y - y o sigma is twice the odd part of y in s. The cases are exhaustive:
* **A** (ord p=2, p3!=0). Normalise to p=t^2+t^3+bt^4. Here b!=0 because deg p=4.
* **A0** (p3=0). Then p=t^2+bt^4 is even, so sigma=-t exactly.
* **B** (ord p=3, ord q=2). Then y=p and N=3.
* **C** (ord p=4). Then p=t^4 and q=t^2+... .
* If both orders are at least 3, the branch is not of multiplicity two.

Birationality is used only in A0 and C. There, an even q would put p and q in C[t^2]. So some odd
coefficient c_k with k<=9 is nonzero, which gives N<=9 in A0 and N=k+2<=11 in C. In Case A the
author writes the branch condition as H(p) with rows t^11..t^(N-1). I rechecked the triangular
structure by hand:
* p^k starts at t^(2k), and [t^11]p^5=5.
* Rows 11, 12, 14, 16 and 18 solve h5..h9.
* The odd rows 13, 15 and 17 involve only h3..h8, so after substitution they are forms in (h3,h4).
* (h3,h4)=0 gives h5=...=0 and deg q<=8, which is a contradiction.

The j-refinement is needed only in Case A. A0 and C give N<=11 for every j, and B gives N=3. So
the author's extra A0/C bounds (N<=7 and N<=5) are true but not needed. The claim that y->y+beta x^2
leaves j unchanged once a1=0 is correct: w'/w-1 has odd part O(w^-5). The theorem does not need it,
because j is read off the given pair.

## 2. Independent oracle (Sage + Singular Groebner over Q; the author used sympy/H-series)

Formulation: I computed sigma_p by Newton iteration in Q[b,c][[t]] and imposed ord(q - q o sigma)>=K
as linear equations on a monic q, with b*u=1. The infinity coefficients a_i come from an explicit
reversion of W=q^(-1/10). Files: `oracle_lib.sage`, `part1_examples.sage`, `part2_caseA.sage`,
`part3_cases.sage`, log `oracle.log`. Every run used `timeout 120`, and together they took about 1 min.

| test (Case A, deg q=10) | result |
|---|---|
| N>=19 | unit ideal: **excluded** |
| N>=17 | feasible only on 20b+3=0, fibre of dimension 2 = q0+span(p,p^2): unique curve |
| N>=17 and a1=0 | unit: the N=17 curve has j=1 |
| N>=15 and a1=0 | unit: **N<=13 for j>=3** |
| N>=13 and a1=a3=0 | unit: **N<=11 for j>=5** |
| N>=13 and a1=0; N>=11 and a1=a3=0 | feasible (sharpness loci) |
| (4,6) control, deg q=10 replaced by 6 | N>=11 unit; N>=9 feasible for every b: reproduces the reviewed ceiling N<=9 |

The remaining cases, checked symbolically with general coefficients:
* A0: sigma = -t exactly.
* B: ord = 3, with leading coefficient 2p3.
* C: t^4 - sigma^4 = -4c_k t^(k+2) + ... for k = 3, 5, 7, 9, so N = k+2.
* General monic q: a1 = p3 - (2/5)p4 c9 and a3|_(p3=c9=0) = p1 - (2/5)p4 c7. This matches the
  author's formula, since p1 = 0 when ord p >= 2.

The sharp examples, re-evaluated with my oracle:
* ord(q - q o sigma) = 17, 13 and 11.
* a1, a3, a5 agree with the author's values to the digit.
* j = 1, 3, 5.
* In each case gcd((p(T)-p(S))/(T-S), (q(T)-q(S))/(T-S)) = 1 in Q[T,S], so each curve is
  birational by Lueroth.

The bounds are therefore attained, and N=19 (all j), N=15 (j>=3) and N=13 (j>=5) are refuted.

## 3. Entrance line A1 (relation (5) for (4,10))

The packet marks A1 as CONDITIONAL, but it is **quoted and checked, not assumed**. Relation (5) comes
from `R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md` s.3, eq. (9), cusp type (2,2e-1).
That theorem's hypotheses (lines 15-27) are:
* a complete irreducible nonproper divisor with A1 normalisation;
* I=1;
* a finite multibranch point;
* explicitly "no coprime coordinate degree hypothesis".

Its Luna review `review-luna-full-8037da93/review.md` (line 52) gives PASS-WITH-SCOPE for 01. The
FAIL at line 56 concerns the later composition with 03 and node-free, not the entrance. The
Luna-reviewed (4,10) j=3 extension already applies the same entrance at degree (4,10). The
normalisation A1 of D is a birational polynomial parametrisation (p,q). So C410 applies to the
unique multiplicity-two branch, and N=2e-1.

## 4. Index ranges

Take e>=2 (entrance) and N=2e-1.
* Generic (j=1): N<=17, so e in 2..9. Index e=9 is exactly the unique (2,17) curve.
* Special j=5: N<=11, so e in 2..6.
* Cross-check on the closed j=3 cell: e<=7.
Both open ranges in FA/17 s.3 R6(b)(i)-(ii) follow. No cell is excluded.

## 5. Defects (none decisive)

* D1. The STATUS/A1 wording "CONDITIONAL on the (4,6) entrance holding for (4,10)" understates the
  evidence. The entrance is the degree-free reviewed theorem 01, at its actual-source/C126/C287
  scope (s.3).
* D2. The BASE header `0e45682c` predates the commit `f027aad8` that carries the files. This affects
  provenance only.
* D3. The A0/C j-refinements and the j-invariance remark are unused surplus (s.1).

## Card

VERDICT: INDEPENDENT-PASS-WITH-SCOPE
SCOPE: every birational polynomial (4,10) curve (p,q) over C with a finite (2,N) branch has N<=17,
  N<=13 if j>=3 and N<=11 if j>=5, where j is the first odd a_i!=0 in p=sum a_i q^((4-i)/10). All
  three bounds are sharp. N=17 only on b=-3/20 in Case A, which is one curve up to y->y+h(x) with
  deg h<=2 and scalings, with j=1.
FIRST BAD BRIDGE: none. The consumer's A1 is QUOTED-CHECKED from the degree-free 01 source extension.
ORACLE: Sage/Singular Groebner on the deck-involution kernel (different engine and formulation from
  the author's sympy H-series). The (4,6) control reproduces N<=9; examples re-evaluated; oracle.log.
DEFECTS: D1 A1 labelled CONDITIONAL although it is quoted; D2 stale BASE header; D3 unused surplus.
NON-CLAIMS: no exclusion of R6(b)(i) e in 2..6 or (ii) e in 2..9; nothing about I>=2, reducible D,
  other degree types, or unrestricted JC2.
