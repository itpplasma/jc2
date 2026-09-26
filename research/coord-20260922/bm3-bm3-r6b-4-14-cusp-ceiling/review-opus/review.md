# Review: Thm C414, the (4,14) I=1 cusp ceiling (fresh independent reviewer, not the author)

| field | value |
|---|---|
| VERDICT | INDEPENDENT-PASS-WITH-SCOPE for Thm C414 (s.1-3): the Case A/A0/B/C ceiling N<=23/21/17/15/13 at j>=1/3/5/7/9, the level table j<=21, and the line-E ceiling e<=12/11/9/8/7. s.4 (G-lemma at T(2,7)) stays CONDITIONAL, with its arithmetic checked. |
| FROZEN INPUT | proof.md sha256 3f3df41d..., caseA_sympy.py e091bf90..., levels_h7free.py ca12a78d..., singular log ea49bfac..., m2.log 2bf90dda...; checkout HEAD 19640000 (author base cb36594a) |
| DECISIVE CHECK | My own oracle on a different code path confirms every emptiness claim, including j>=9 => N<=13. It uses the deck involution at infinity plus linear algebra over Q[b], with no approximate root and no Groebner basis. |
| UPGRADE | The j>=9 bound is no longer Singular-only. It now has a second, independent formulation and engine (SymPy DomainMatrix over QQ[b]). |
| SCOPE | Pure polynomial algebra for birational (4,14) curves. Line E uses the reviewed degree-free I=1 entrance. It gives no exclusion of any (4,14) source cell by itself. |
| CONDITIONAL | s.4 needs (i) the literal CAP-SI cable C_(2,28-j)(T(2,7)); (ii) Bridge B s.0-5 at (2,2,7); (iii) the a17-extension homology and the ordinary-companion lemma with cone orders 2 and 7. None is reviewed at T(2,7). |
| FIRST BAD BRIDGE | None in s.1-3. Non-decisive: the s.4/s.5 statement that "abstract caps survive exactly at G>=3" is overstated (see D1). |
| CONTROLS | Pass. The ceiling holds for every birational polynomial curve, so controls pass it harmlessly. Exclusions need line E (an actual plane source) and the S3 companion calculus. The 3D control has no plane curve. |
| OWED | A review of the T(2,7) transplant inputs (i)-(iii) before s.4 is used, and a check of D1 by another agent. |
| NON-CLAIMS | No whole-cell (4,14) exclusion, no I>=2, nothing about JC2 |

## 1. Reconstruction of s.1 (levels, delta, level range)
* Infinity branch (10;14,14+j): 2delta = 8*13 + 1*(13+j) = 117+j. The degree-14 genus is 78, so the finite delta is (39-j)/2. Correct.
* The approximate square root has degree 28-j. I rederived this independently: the conjugate roots of q in tau = p^(1/4)
  differ first at tau^(14-k1), and k1 = j by series inversion. The greedy remainder reaches this degree because
  {p^k, q p^k} reduce every even degree >= 12.
* Finite delta is at most #gaps<4,14,28-j>. My own gap counter (`oracle_glemma.log`) gives equality for j<=21,
  and 6, 3, 0 < 8, 7, 6 at j = 23, 25, 27. Correct.

## 2. Reconstruction of s.2 (the ceiling)
* The cases are exhaustive: min ord = 2 and ord p <= 4. The normalization p = t^2+t^3+bt^4 with b != 0 is correct.
  Setting h1..h3 = 0 is legitimate: the plane automorphism y -> y - phi(x) with deg phi <= 3 keeps N, birationality and j.
  I checked the level-invariance computation, whose odd part starts at j+2.
* A0 and C: I rederived N = k_min and N = k_min+2 by hand. Since q(s)-q(t) = -2 sum_{k odd} c_k tau^(14-k), j = 14-k_max.
  Line C1 is correct.
* **Independent oracle** (`oracle_deck.py/.log`). The condition "N >= 2m+1" means that the coefficients t^15..t^(2m) of
  sum_{k=4..12} h_k p^k vanish. The condition "j >= J" means that the coefficients t^13..t^(15-J) of q(s)-q(t) vanish,
  with s = -t + eps(1/t) the deck series of p at infinity (asserted to order 12). Both conditions are linear in h.
  Emptiness then means full column rank over Q(b), with exceptional b among the roots of the gcd of the maximal minors:

| (J, N>=) | rows x unknowns | gcd of maximal minors | author (Singular/M2) |
|---|---|---|---|
| (1,25) | 10x9 | 13110 b^4 | unit / unit |
| (1,23) | 8x8 | 603060 b^4 (336b^2+152b+29) | det -(603060/7) b^4(...) |
| (3,23) | 10x8 | 4370 b^2 | unit / unit |
| (5,19) | 8x6 | 7904456 b^2 | unit / unit |
| (7,17) | 8x5 | 31979584 b^3 | unit / unit |
| (9,15) | 8x4 | 236487680 b^6 | unit / M2 timeout |

  Since b != 0, every claimed empty cell is empty. The nonempty controls agree with the author's dimension column:
  at (3,21) the rank can drop only at b = -3/28, consistent with a finite set; (5,17) and (7,15) have a one-dimensional kernel with c14 not in the row
  span. My first level row is (4b^3+34b^2, 30b^2+190b+35, 30b+105, 7), identical to the author's A1 factor, and it
  comes from a different algorithm.
* Sharpness (`oracle_sharp.log`): at b = (-19 +/- 2 sqrt(-62))/84, the exact kernel is one-dimensional, c14 != 0,
  row t^23 != 0 (so N = 23 exactly), and the t^13 level row is nonzero (so j = 1). p is decomposable only at b = 1/4,
  so the curve is birational. Confirmed.

## 3. Line E and s.4
* e <= min((N0+1)/2, (39-j)/2) gives 12, 11, 9, 8, 7. Correct. The finite delta is >= e because of the (2,2e-1) cusp
  and the multibranch point.
* The T(2,7) companion Euler equation, derived from the orbifold Euler characteristic d(-5/14) = chi(capped) - r, is
  9r = 5q+E with E in {14,7,2,-5}. The maximum (q+r)/q is 7/4, at (4,3) and (8,6), and the only r=0 record is q=1.
  In the ordinary one-boundary lemma, only -5/14 is negative, so d=1, the fibre is a D-cycle and gcd(D,14)=1.
  The G-lemma steps k>=1, k=G and (G,k)=(2,1) with E=-6r are all correct.
* Brute-force enumeration of eqs (1)-(2): b=0, v<=1, v=0 at B=0 or at even |A|>=2 (the bm2 s.2 rule).
  The enumerator is calibrated in `oracle_glemma_t25ctl.log`: at T(2,5) it reproduces all six reviewed bm2 counts,
  j5e8:5, j13e5:0, j13e6:4, j7e6:5, j3e5:0, j1e9:2. At T(2,7) it finds 0 records for every G<=2 cell. Closing
  j=15 and j=19 is therefore arithmetically right, conditional on (i)-(iii).

## 4. Defects (non-decisive)
* **D1.** The "20 survivors" in s.4 over-approximate what the author's own conditional equations leave. My
  enumeration finds no abstract (1)-(2) record for 14 of the 20 cells, including the named first gaps (5,3), (11,3)
  and (17,3..7). Only (1,8), (5,4), (5,8), (11,6), (13,4) and (21,4) keep records. The line "abstract caps survive
  exactly at G>=3" should be corrected. This is a reviewer computation that is itself CONDITIONAL on (i)-(iii) and
  unreviewed; it is not a closure.
* D2. The STATUS line can drop "j>=9 Singular only" (§2).
* D3. In `levels_h7free.py`, `P[(d-14)//4]` wraps to a negative index for d<=10. It is not exercised, since upto=11.
