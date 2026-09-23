# Uniform source-S3 cap lemma: special (4,10), I=1, every level j>=9

| field | value |
|---|---|
| CLAIM | For every odd literal level j>=9 no actual complete irreducible A1-normalized (4,10), I=1 plane Keller source has finite normal index e=5 or e=6. With C410 (e<=6), reviewed e<=4 and node-free, the whole special (4,10), I=1 sector is empty at every j>=9; with j=1,3,5,7 reviewed, (4,10) I=1 is closed at every level. |
| STATUS | AUTHOR-PROOF (new: G-lemma for j=9,11,15; level range j<=15 for e>=5) + EXACT-COMPUTATION-SCOPED (two engines). j=13 is the concurrent Luna-IPWS `A/r6-j13-zero-b-low` (commit a951f82f), independently reproduced here. Unreviewed. |
| BASE | assigned `befbc3aa`; HEAD during work `9a1d5c93` (adds only the j=13 packet, LAT, d22; no conflict) |
| CELL | FA/19 s.3 R6(b)(i): special (4,10), I=1, levels j>=9 (smallest j=9, a2=11, e=5) |
| MECHANISM | Cap constants a=20-j, B=13-j, G=gcd(e,B): e in {5,6} gives G in {1,2} unless e divides B. G-lemma: G<=2 dies by sheet totals, the companion bound D<=5L/3, the q=3r Euler record and the even ordinary companion. It uses neither A nor the slope. N=1 (only j=13 here): slope h0=j d-((j-1)/2)hC gives q=gcd(L,j)=1. |
| DEPENDS | entrance (01-source-extension, reviewed); CAP-SI a=20-j plus repair R1 deg G=20-j (bb3 review-opus s.3); bridge B (3.2)-(3.4), s.5 (Luna); full source star, companion Euler equation, D<=5L/3, ordinary gcd(D,10)=1 (r6-c25-a17-e5 + extension, Luna); C410 (bl3 IPWS); node-free (IPWS); j7 slope mechanism (Luna) |
| CONTROLS | punctured-plane C*xC: no nonproper divisor with A1-normalized (4,10) component, fails at step 0 (entrance). Danielewski A^2->Y_(l+1): target is not the plane, so no CAP-SI end link or source S3; fails at step 1. Fold cusp W: proper, D empty; fails at the hypothesis. Briancon (no mate): no Keller cover of the end link; fails at step 0. 3D control: five-dim boundary, no embedded pieces in S3; fails at step 2 (homology b=0, coprime cones) and eq. (2). RK maps: no complex polynomial source; fail at step 0. Abstract j=5, e=8 cap: survives step 2 (G=8) and eqs (1)-(2), five records; it dies only at the N=1 slope (3), see s.5. |
| FIRST GAP | None inside scope. Not attempted: I>=2, reducible D, other degree types. Side question open: C410 sharper at j>=7 (e<=5)? The Groebner test timed out. |

## 0. Level range (which j can carry e>=5)

Write p=sum a_i w^(4-i), w=q^(1/10), and let j be the first odd i with a_i!=0. Repair R1 of the reviewed bb3
application gives an element G(p,q) of C[p,q] of t-degree exactly 20-j>=1, so j<=19. Hence the degree semigroup
Gamma of C[p,q] contains <4,10,20-j>, and the total finite delta is dim C[t]/C[p,q] = #gaps(Gamma), which is at most
#gaps<4,10,20-j>. An I=1 entrance point has a (2,2e-1) cusp (delta e-1) and a multibranch point; every pair of
branches adds at least 1, so the finite delta is >=e. Gap counts (both oracles): j=9:9, 11:8, 13:7, 15:6, 17:3,
19:0. So j=17 forces e<=3 and j=19 forces e=0, both inside the reviewed e<=4 and node-free theorems.
**The cells with e in {5,6} have j in {9,11,13,15}.**

**Largest level (EXACT-COMPUTATION-SCOPED + quoted).** j=15 exists: (p,q)=(t^4+t, t^10+(5/2)t^7+(15/8)t^4+(5/16)t)
is birational (gcd(p(s)-p(t),q(s)-q(t))=s-t, Sage). Exact Fraction series give a1=...=a13=0, a15=-1/320
(`level_j.py`). Independently, q^2-sum c_k p^k=(1/64)t^5+(5/256)t^2 has degree 5=20-15 (Sage linear algebra).
j=17 and 19 do not occur by the Abhyankar-Moh semigroup condition 2(20-j) in <4,10> (quoted, not reviewed). The
genus budget (27-j)/2 of the bb7 census (5 and 4) also exceeds the gap bound (3 and 0). So **the largest special
level is j=15**. Neither fact is used in the exclusion, which covers j=17,19 by the gap bound alone.

## 1. Literal cap constants

CAP-SI gives the cable C_(2,a)(T(2,5)) with a=20-j. Bridge B (0.2) with m=2, (r,s)=(2,5) then gives
c_inf=8+(a-1)=a+7 and B=2a-c_inf=a-7=13-j. Put G=gcd(e,B) (gcd(e,0)=e), N=e/G and A=B/G:

| j | a | B | e=5: (G,N,A) | e=6: (G,N,A) |
|---|---|---|---|---|
| 9 | 11 | 4 | (1,5,4) | (2,3,2) |
| 11 | 9 | 2 | (1,5,2) | (2,3,1) |
| 13 | 7 | 0 | (5,1,0) fibre filling | (6,1,0) fibre filling |
| 15 | 5 | -2 | (1,5,-2) | (2,3,-1) |

B is even for odd j, so at e=6 G is 2 or 6, and at e=5 G is 1 or 5. G=e happens only when e divides 13-j.

## 2. Equations used (all reviewed, j-independent; notation of the j5/j7 packets)

C_* has degree N(G+k), 0<=k<=G. After the k retained fillings its base has genus b, t>=1 outer boundaries and v
inherited order-two cones:

    4b+2(t-1)+v = G-k.                                           (1)

This comes from the base Euler characteristic before the missing filling, so it holds for every A, including B=0.
The filled piece lies in the actual S3 with t torus boundaries, so H1=Z^t. Its first homology is torsion-free of rank
t exactly when b=0 and the cone orders are pairwise coprime. Hence b=0 and v<=1, and v=0 if |A| is even >=2. For
B=0, bridge B s.5 gives b=0, v=0. The t companions Q_i (all retained leaves filled) have edge degree L_i, fibre degree
n_i, q_i=L_i/n_i and r_i leaves:

    D_i=n_i(q_i+r_i),  sum L_i=N(G+k),  sum D_i=2e,  7r_i=3q_i+E_i, E_i in {10,5,2,-3}.   (2)

Consequences: D_i>=L_i, with equality iff r_i=0, and then q_i=1 (E=-3). Also D_i<=5L_i/3. An ordinary companion
(r_i=0) needs gcd(D_i,10)=1.

## 3. G-lemma (new; uniform in j, sign and parity of A)

**Lemma G.** If G=gcd(e,B) is 1 or 2, the configuration is impossible.

*Proof.* The totals in (2) give 2NG<=5N(G+k)/3, so k>=G/5 and hence k>=1. They also give k<=G.
(i) k=G: then sum L_i=2e=sum D_i, so every r_i=0 and q_i=1. (1) gives t=1. The sole companion is ordinary of even
degree 2e, which is impossible.
(ii) G=2, k=1: (1) gives b=0, t=1, v=1, which is possible only for odd A. The single companion has L=3N and D=4N, so
r/q=1/3 and q=3r. Then (2) gives E=7r-9r=-2r, which is not in {10,5,2,-3} for r>=1 (r=0 would force D=L).
Impossible.
k=0 is excluded by k>=1. For G=1 the only other value k=0 is excluded the same way; a direct check gives r=q and
E=4q, which is also impossible. QED.

The lemma uses neither the slope nor the value or sign of A. So it covers j=9, 11 and 15 at e=5 and e=6
(6 cells), and more generally every odd j and e with gcd(e,13-j)<=2.

## 4. N=1 slope lemma (j=13; the reviewed j7 mechanism)

On the splice torus hC=a m0+2 ell0, d=((a+1)/2)m0+ell0 (determinant 1) and h0=10m0+ell0. Solving gives

    h0 = j d - ((j-1)/2) hC       (j=13: h0=13d-6hC).            (3)

For N=1, hC acts trivially on each outer orbit of C_*, and d is an L-cycle, so q_i=gcd(L_i,j). At j=13 we have
L_i<=sum L=e+k<=2e<=12, so q_i=1. By (2), r_i=0 and D_i=L_i, so k=G=e and (1) gives t=1: one ordinary companion
of even degree 2e. This contradiction excludes e=5 and e=6. (The same conclusion is the Luna-IPWS
`A/r6-j13-zero-b-low` (6).) Oracle A also shows that j=13, e=5 dies without (3).

## 5. The abstract j=5, e=8 control (read this before promoting)

At j=5, e=8 we have B=8, G=8, N=1, A=1. The G-lemma does not apply. Equations (1)-(2) without (3) leave five records
(`control_j5e8.log`). The reviewed j7 slope (3), h0=5d-2hC, forces q=gcd(L,5) in {1,5}; q=5 is not in (2), so q=1 and
the same even ordinary companion results. So the actual-source chain here also excludes j=5, e=8 without C410.
The ledger calls e=8 a "valid abstract cap control" (route-ledger l.7403). The repo holds no realization of it in the
source S3: it is a cap lattice that the e-not-divisible-by-4 theorem did not remove. It survives as an abstract cover,
since (2) needs the S3 embedding of each Q_i. So there is no contradiction, but the reviewer should confirm that no
S3-embedded e=8 configuration was intended. Theorem U at j=9, 11 and 15 does not use (3).

## 6. Composition (Theorem U)

Take an actual source at level j>=9. If D has no finite multibranch point, the node-free theorem applies. Otherwise
the entrance gives the cusp (2,2e-1). Because j>=5, C410 gives 2e-1<=11, so e<=6. Reviewed all-level results exclude
e<=4. For j in {17,19}, section 0 gives e<=3. For j in {9,11,15}, Lemma G removes e=5,6. For j=13, section 4 (and
the reviewed j13 packet) removes them. So j>=9 is empty. Together with the reviewed j=1 (generic), 3, 5 and 7
closures, the special and generic (4,10), I=1 sectors are empty at every level. No claim about I>=2, reducible
support, other degree types or unrestricted JC2. Dimension two enters through the source S3 with its integral
homology and through plane-curve delta/C410. The 3D control has neither.

## 7. Checks (all under `timeout 120`, exact arithmetic)

- `oracle_a.py` (Python Fractions) builds every configuration from first principles and enumerates it: covering
  Euler characteristic, cone coprimality, companion Euler characteristic with (a2,a5), and the slope as a permutation
  cycle length. Result: 0 survivors at j=9..19, e=5,6. Controls: j=5,e=5,6 and j=7,e=5,6 have 0 (reviewed); j=1,e=9
  has 2, including the reviewed degree-15 record (9,15,3,3,2), so the enumerator does not over-kill. Log:
  `oracle_a.log`.
- `oracle_b.gp` (PARI/gp) is a different formulation: integer (1), (L,D) pairs with divisor search, and the slope by
  `matsolve` and the order of alpha mod L. It gives the same zero table and the same controls (j1e9: 2). It also
  computes the gap counts and 2(20-j) in <4,10>. Log: `oracle_b.log`.
- `level_j.py` (Python) and `j15_example_check.sage` (Sage) give the j=9 and j=15 level examples.
  `j15_search.sage` found the j=15 family, which has dimension 1 at b1=1.
- Oracle B shares the model of section 2, not its code. The equations themselves are imported reviewed statements.
