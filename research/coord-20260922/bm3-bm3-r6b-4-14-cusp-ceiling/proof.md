# C414: cusp ceiling and index table for the (4,14), I=1 birational profile

| field | value |
|---|---|
| CLAIM | (Thm C414) A birational polynomial curve (p,q) of degrees (4,14) with a finite (2,N) branch has N<=23 (level j=1), N<=21 (j=3), N<=17 (j=5), N<=15 (j=7), N<=13 (j>=9). Literal levels are j in {1,3,...,21}, with a=28-j, B=17-j, c_inf=39-j, delta_inf=(117+j)/2, finite delta (39-j)/2. At the I=1 entrance (N=2e-1), and with the T(2,7) transplant of the reviewed G-lemma, only 20 (j,e) cells survive (s.4). |
| STATUS | Ceiling: AUTHOR-PROOF plus EXACT-COMPUTATION-SCOPED. Decisive emptiness: Singular and Macaulay2, except j>=9,N>=15, which is Singular only (M2 timed out). The two-engine fallback there is N<=15. Level table: AUTHOR-PROOF. G-lemma transplant: CONDITIONAL (s.4). Unreviewed. |
| BASE | `cb36594a` (HEAD b852c277 at write time; the intervening commits do not touch R6(b)) |
| CELL | FA/20 s.3 R6(b)(i): (4,14), I=1, all literal levels j (FA/08 row R6(b)) |
| MECHANISM | F7/C410 Puiseux-order method: q = deg<=14 truncation of H(p), odd rows linear in (h4,h5,h6); level constraints come from the approximate-root remainder. The G-lemma is then run with T(2,7) companion constants 9r=5q+E, E in {14,7,2,-5}, D<=7L/4. |
| DEPENDS-ON | Lemma: polynomial algebra only. Application: degree-free I=1 entrance (01-source-extension, reviewed: mu=2e, cusp (2,2e-1)); node-free exclusion (IPWS); for s.4 also CAP-SI and Bridge B at (m,r,s)=(2,2,7), plus the a17-extension companion calculus transplanted to T(2,7) |
| CONTROLS | C*xC, Danielewski, Briancon, RK: fail at line E (no actual plane Keller source with the M=A1 entrance). Fold cusp: N=3, consistent (Case B). Non-birational even pair: line C1. 3D control: line E (no plane curve D). Abstract caps: survive exactly at G>=3 (s.4). |
| FIRST GAP | 20 cells: (1,4),(1,8),(1,12),(3,7),(5,3),(5,4),(5,6),(5,8),(5,9),(7,5),(9,4),(11,3),(11,6),(13,4),(17,3..7),(21,4). All have G=gcd(e,17-j)>=3, or B=0 at j=17. The (4,10) census for e<=4 does NOT transfer. |
| NON-CLAIMS | No whole-cell exclusion of (4,14); no I>=2, reducible D, (6,9), or uniform (4,4k+2) statement; nothing about JC2 |

Novelty: the registry has ceilings only for (4,6) (line 403) and (4,10) (C410); FA/20 s.4: none yet for (4,14).

## 1. Literal levels, B and the infinity delta (checkpoint a)

Write u=q^(-1/14) and p=u^(-4)A(u), A(0)=1. The level j is the first odd index with a nonzero coefficient in A. In the chart
X=p/q=u^10 A(u), Y=1/q=u^14, set s=u A^(1/10), so that X=s^10. The first odd exponent of Y(s) is 14+j, and the even ones before
it keep gcd 2. The characteristic exponents are (10;14,14+j) with gcd chain 10,2,1, so

    2 delta_inf = (10-2)14 + (2-1)(14+j) - 10 + 1 = 117+j.

The projective closure has degree 14, so its arithmetic genus is 78. Birationality (rational normalization, one place at
infinity) gives **finite delta = (39-j)/2**. This is the (4,10) computation of `r6-remaining-j-uniform-low` s.2 (Luna IPWS)
with 10 replaced by 14. The repair R1 of `bb3/review-opus` s.3 transports as follows. The approximate square root G of the
monic Y-degree-4 relation has t-degree delta2 = 2*14 - j = 28-j >= 1, so the degree semigroup contains <4,14,28-j>. The
finite delta is therefore at most #gaps<4,14,28-j>. This caps j at 27. At j=23,25,27 the conductor value (8,7,6) exceeds
the gap count (6,3,0), so **these levels are impossible**. For j<=21 the two numbers agree (`table_py.log`). No
Abhyankar-Moh quote is needed. The bridge-B constants (0.2) at (m,r,s)=(2,2,7), beta=14-j are:

    a = 14+beta = 28-j,  c_inf = 2*1*6 + (a-1) = 39-j,  B = 2a - c_inf = 17-j   (even; B=0 iff j=17; B<0 iff j>=19).

The entrance adds e-1 (cusp) plus at least 1 (multibranch point) to the finite delta. Hence **e <= (39-j)/2**.

## 2. Theorem C414 and proof (checkpoint b)

Move the finite point to t=0 and subtract constants. Multiplicity two forces min(ord p, ord q)=2, and deg p=4 gives
ord p<=4. N is the largest t-order of q-H(p) (or of p-H(q)), H in C[[x]].

**Case A: ord p=2, p3!=0.** Scale so that p=t^2+t^3+b t^4, with b!=0 because deg p=4. If N>=15>deg q, then q is the
degree<=14 truncation of H(p)=sum h_k p^k, and the t^15..t^(N-1) coefficients of H(p) vanish. The powers p^k with k<=3
have degree <=12, so they only give the span(p,p^2,p^3) ambiguity. By the invariance below they also leave j unchanged,
and we set h1=h2=h3=0. Now p^k starts at t^(2k) with coefficient 1, and p^7 has t^15 coefficient 7. Row 15 fixes h7, and
row 2k fixes h_k for k=8..12. The odd rows 17..25 are then linear forms r_m in (h4,h5,h6). If (h4,h5,h6)=0, then
deg q<=12, a contradiction. The exact results (`caseA_sympy.log`, independently in `sharp23.log`, PARI) are:

* r17 has coefficient gcd 19 and (r17,r19) has 2x2-minor gcd 437, so N>=19 is a plane and N>=21 a line at every b.
* N>=23 needs det(r17,r19,r21) = -(603060/7) b^4 (336b^2+152b+29) = 0 (two complex conjugate roots).
* N>=25 needs every 3x3 minor of r17..r23 to vanish; their gcd is b^4, impossible. **Case A: N<=23.**

Sharpness: at 336b^2+152b+29=0 the kernel is 1-dimensional, c14!=0, and the deck-involution order is exactly 23
(PARI, over the quadratic field). p is decomposable only at b=1/4, where p=(t^2+2t)^2/4, so the curve is birational.

*Level invariance.* Replace q by q+beta p^k with k<=3. Then p^k/q ~ w^(4k-14) is even, and its odd part starts at index
j+2. So j and a_j are unchanged, as in C410's y->y+beta x^2 remark.

*Level constraints (Case A).* The greedy approximate-root remainder of q^2 by {p^k, q p^k} is a pseudo-reduction. It
gives A_i, the t^(28-i) coefficient for odd i. By definition j is the first odd i with A_i!=0. For example,
A1 = -b^6 c14 (4b^3h4+34b^2h4+30b^2h5+190bh5+30bh6+35h5+105h6+7h7) on the h7-free family. The ideals
<rows, A1..A_(j-2), c14 z-1, b u-1> (`ceiling_levels2_singular.log`, both parametrizations) are unit ideals exactly at:

| j>= | 1 | 3 | 5 | 7 | 9 |
|---|---|---|---|---|---|
| first empty N>= | 25 | 23 | 19 | 17 | 15 |
| Case A ceiling | 23 | 21 | 17 | 15 | 13 |
| M2 unit-ideal replay (`m2.log`) | yes | yes | yes | yes | timeout |

Nonempty ones have the expected dimensions (j>=3,N>=21: finite up to scaling; j>=5,N>=17: a curve).

**Case A0: ord p=2, p3=0.** Then p=t^2+b t^4 is even, and its deck involution is exactly t->-t. So N = k_min, the least
odd k with c_k!=0. By the expansion at infinity, j = 14-k_max, where k_max is the largest such k. **Line C1:** if q has no
odd coefficient, then p,q lie in C[t^2], and the curve is not birational. Hence **N <= k_max = 14-j**.

**Case B: ord p=3, ord q=2.** Then N=3. **Case C: ord p=4.** Then p=t^4 and q=t^2+.... By the deck-involution computation, N = k_min+2, where k_min is the least
odd k with a nonzero coefficient of q, and j = 14-k_max. Birationality needs such a k. Hence **N <= 16-j**.

The three relations are C410 s.2 with 10->14, checked on random rational data (`cases_gp.log`). The cases are
exhaustive: N0(j) = 23, 21, 17, 15 for j=1,3,5,7 and 13 for j>=9. Birationality enters only in C1, Case C and s.1. QED.

## 3. Consequence at the I=1 entrance

**Line E (entrance).** The degree-free entrance gives mu=2e, an isolated (2,2e-1) cusp and a separate multibranch
point. So N=2e-1. Together with s.1:

    e <= min((N0(j)+1)/2, (39-j)/2) = 12, 11, 9, 8 (j=1,3,5,7), and 7 (j=9,...,21).

e=12 occurs only at j=1 on the N=23 conjugate pair. The node-free complement is NODE_FREE_EXCLUSION (IPWS, any degree).

## 4. Surviving (j,e) cells (checkpoint c). The G-lemma is CONDITIONAL.

**Low index does not transfer.** The (4,10) e<=4 exclusion rests on C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION
and on the e=2,3 class enumerations. Both are scoped to the (4,6) and (4,10) ends. For (4,14) they would need new
permutation-class data on the C_(2,28-j)(T(2,7)) end, so here they are **not available**.

**G-lemma, transplanted to T(2,7).** The cable-piece equation (1) of bm2 s.2 depends only on m=2, so it is unchanged. The
companion Euler equation becomes 14(1-a2/2-6a7/7) = -5(q+r)+14r, that is **9r=5q+E, E in {14,7,2,-5}**. The largest
ratio is r/q=3/4, at (q,r)=(4,3) and (8,6), so **D_i<=7L_i/4**. The only r=0 record is q=1, E=-5, which is an ordinary
companion, and embedding in S3 needs gcd(D,14)=1 (`companion27.log`, python and gp).

The bm2 proof then runs word for word: 2NG <= 7N(G+k)/4 gives k>=1; k=G gives an ordinary companion of even degree 2e;
G=2, k=1 gives q=3r, and then E=-6r, which has no solution.

So **every cell with G=gcd(e,17-j)<=2 is excluded** (gcd(e,0)=e). The lemma uses neither A nor the slope, and at B=0 bridge B s.5 gives b=v=0. Since B is even, this includes **e=2 at every level**.

CONDITIONAL on (i) CAP-SI's literal cable C_(2,28-j)(T(2,7)); (ii) Bridge B s.0-4 at (2,2,7) (stated for general
(m,r,s)); (iii) the a17-extension homology and ordinary-companion lemma with cone orders 2, 7 (reviewed only for T(2,5)).

Surviving cells (`table_py.log` and independent `table_gp.log`, identical list of 20):
| j | B | e range | excluded by G<=2 | survivors (G) |
|---|---|---|---|---|
| 1 | 16 | 2..12 | 2,3,5,6,7,9,10,11 | 4(4), 8(8), 12(4) |
| 3 | 14 | 2..11 | all but 7 | 7(7) |
| 5 | 12 | 2..9 | 2,5,7 | 3(3), 4(4), 6(6), 8(4), 9(3) |
| 7 | 10 | 2..8 | all but 5 | 5(5) |
| 9, 13, 21 | 8, 4, -4 | 2..7 | all but 4 | 4(4) |
| 11 | 6 | 2..7 | 2,4,5,7 | 3(3), 6(6) |
| 15, 19 | 2, -2 | 2..7 | all | none: **levels 15 and 19 close, conditionally** |
| 17 | 0 | 2..7 | 2 (G=e=2) | 3..7 (G=e, N=1): these need the fibre-filling slope lemma |

## 5. Controls

* **C*xC, Danielewski, Briancon, RK.** C414 holds for their curves; consequences stop at **line E** (no actual plane Keller
  source with the M=A1 entrance; Danielewski: no plane target/CAP-SI link; Briancon: no mate; RK: no complex source).
* **Fold cusp W:** (2,3) cusp = Case B, N=3, consistent. **Non-birational even pair** (q in C[t^2]): stops at **line C1**.
* **3D control** (`docs/control-normalization.md`): nonproper set is a surface, no rational plane (4,14) curve; stops at
  **line E**, proves no invertibility, and has no source S3 for the G-lemma.
* **Stein-trace-alone no-go (B!=0, model Y=A^2 u A^1) and abstract caps.** The G-lemma uses the embedded homology Z^t in
  the actual source S3 and the full sheet totals, not the trace alone. Abstract caps with G>=3 survive its equations,
  which is exactly why s.4 leaves the G>=3 cells. Polynomial birationality enters only through C1, Case C and s.1.

## 6. Files (all runs under timeout 120)

Engine 1 (SymPy): `caseA_sympy.py/.log`, `levels_sympy.py`, `levels_h7free.py` -> `levels*.json`. Elimination: `gen_sing*.py`
-> `ceiling_levels*.sing`, `*_singular.log`; `gen_m2.py` -> `ceiling_check.m2`, `m2.log`. Independent PARI: `sharp23.gp/.log`
(rows, minors, N=23 oracle), `cases.gp`, `cases_gp.log`. Tables: `table.py/.gp`, `companion27.py/.gp` (logs alongside);
`hashes.txt`. Level polynomials are generated by engine 1 only; the row determinant is regenerated in PARI.

---
CLAIM: Thm C414 as in the card, plus the level table (j<=21, B=17-j, finite delta (39-j)/2) and the index ceiling e<=12/11/9/8/7. Conditionally, all cells with G<=2 are excluded, which closes j=15 and j=19.
STATUS: AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED for the ceiling (two engines, except j>=9,N>=15, which is Singular only). The G-lemma transplant is CONDITIONAL. Unreviewed.
BASE: cb36594a
CELL: FA/20 R6(b)(i), (4,14), I=1
MECHANISM: the F7/C410 Puiseux-order ceiling, then the G-lemma with T(2,7) companion constants
DEPENDS-ON: I=1 degree-free entrance; node-free; (conditional) CAP-SI, Bridge B and the companion calculus at T(2,7)
CONTROLS: line E for C*xC, Danielewski, Briancon, RK and the 3D control; line C1 for the non-birational pair; Case B for the fold cusp; abstract caps survive at G>=3
FIRST GAP: the 20 cells of s.4, smallest e first: (5,3), (11,3), (17,3). Next step: the T(2,7) N=1 slope lemma at j=17, and a G>=3 companion enumeration.
NON-CLAIMS: no whole-cell exclusion, no I>=2, no (6,9), no uniform (4,4k+2), nothing about JC2
