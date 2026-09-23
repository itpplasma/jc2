# R6 Nori margin at a special (multi-pair) infinity: closed formula and scan

- CLAIM: for a plane curve branch at infinity with one place, projective degree d, characteristic exponents at infinity k_1=a>k_2>...>k_h (Puiseux of p in q^(1/d)), M(end):=3d-2-sum_inf m_b = d+k_h-1 = e_{h-1}delta_h-2delta_fin; Ctilde_inf^2 = e_{h-1}delta_h. Two pairs (d,a)=(m's,m'r): M = d-1+delta_2-(s-1)a, and M<=0 iff k_2<=1-d iff delta_2<=m'(rs-r-s)+1. M>0 is FALSE in general.
- STATUS: formula AUTHOR-PROOF (s.1). Scan d<=40 EXACT-COMPUTATION-SCOPED (formula vs explicit blowup, 19822 ends, 0 mismatches). pi_1 consequence CONDITIONAL on C/06-C/11 scope and on the task's fixed-sheet step (B), not re-checked here.
- BASE: 7e9f1db6 (task named e2358d0f; no file I read differs in role). Writes only this directory.
- DEPENDS-ON: C/06 (L),(P) and s.2 genus identity (IPWS with C/11); Nori 3.27 via C/01-02 (IPWS); Abhyankar-Moh semigroup conditions (standard; used only to enumerate admissible ends).
- CONTROLS: cusp y^2=x^3: M=4, finite cost 4, fails the strict line s.3 "cost<M" (4<4 false). Nine-sheet: M=2, cost 0 (45 nodes), killed exactly by s.3 line "cost<M" (0<2), i.e. 92>90.
  C*xC: fails at s.4 "fixed source sheet from (B)" (chi(source)=0, no (B)). Fold cusp W: margin line may hold, fails only at (B) in s.4.
  RK tau_2 o (x+y^2,y) o tau_2: fails s.4 (no Theorem A, no fixed sheet). C3 control: no plane curve, s.1 (L) is undefined (needs (bar C)^2=d^2 in P^2).
  Briancon: no mate, no S_F, s.4 has no input. Henon: mu=1, S_F empty, vacuous. Danielewski etale A^2->Y: target not A^2, fails at s.1 line (L) (needs P^2 compactification of the target plane).
- FIRST GAP: M<=0 is the majority of AM-admissible two-pair end data (13293/19822 at d<=40); and every member with a non-nodal finite point at M<=2 (incl. the rigid deepest t^4+4t members, M=2, cost s-1>=6). Realizability of the M<=0 data by Keller S_F components is not checked.
- NON-CLAIMS: no R6(b)/(c) closure, no exclusion, no JC2.

## 0. Step 0 (w7r2 scripts, unchanged copies in step0/)

sha256 (step0/sha256.txt): codim_check.py c5ee7b8b..., codim_check2.py b810023b...,
codim_check3.py ac8a331c.... Re-run with timeout 120 (logs step0/*.log):
codim_check.py FAILS: `AssertionError` at line 41 (`assert len(sol) == 1`), exit 1.
codim_check2.py exit 0 (a1=2g1, b1=3g1; rank J 6; fixed-p slice codim 2).
codim_check3.py exit 0 (codim NB_2 = 4 in ambient and in the a_5=0 stratum).
w7r2 proof.md cites only codim_check2/3 for its numbers; codim_check.py is a broken earlier variant.

## 1. Formula and proof

Setting. p,q polynomials, a=deg p<d=deg q (after a linear change), d the projective degree,
one place at infinity at [0:1:0]. Local coordinates u=X/Y=p/q, w=Z/Y=1/q, L_inf={w=0}.
With tau=q^(1/d) (so t=tau(1+O(1/tau))), p=sum_k c_k tau^k; the characteristic exponents
k_1=a>k_2>...>k_h are those where e_i=gcd(e_{i-1},k_i) drops, e_0=d, e_h=1. With sigma=1/tau
the germ is w=sigma^d, u=sum c_k sigma^(d-k); set gamma_i=d-k_i (gamma_0=0).

Lemma 1 (resolution of branch + L). The global centers at infinity required by C/06 s.1
(strict transform smooth, transverse to the total boundary, at a smooth boundary point)
have multiplicities given by h Euclid blocks: block i is the Euclid algorithm of
(gamma_i-gamma_{i-1}, e_{i-1}), remainders r_j repeated q_j times, ending at e_i.
Proof. Standard Enriques/Euclid description of the good resolution of a branch in terms
of its Puiseux characteristic w.r.t. the coordinate w (textbook fact, not quote-checked
here; the lemma is instead verified by the explicit blowup of s.2). The only nonstandard point is gamma_1=d-a<e_0=d
(the branch is tangent to L): then block 1 is Euclid(d,d-a) with q_1=0 first, and the
axis L={w=0} is exactly the tangent axis, which stays through the branch point in each
chart of block 1 while the transverse axis {u=0} leaves after one blowup; since u=0 is not
boundary, it imposes nothing. After block 1 the configuration is the usual one. The
independent check is s.2 (explicit blowup, no Euclid used).

Euclid sums. For Euclid(A,e) with gcd g: sum q_j r_{j-1} = A+e-g and
sum q_j r_{j-1}^2 = A e (induction on the division step A=qe+r:
qe + (e+r-g) = A+e-g and q e^2 + e r = A e). Hence
  sum_inf m_b   = sum_i (gamma_i-gamma_{i-1}+e_{i-1}-e_i) = gamma_h + d - 1 = 2d-k_h-1,
  sum_inf m_b^2 = sum_i (k_{i-1}-k_i) e_{i-1}          (k_0:=d).
Therefore M(end) = 3d-2-(2d-k_h-1) = d+k_h-1.                                   (M1)

delta form. Put delta_1=a, delta_{i+1}=(e_{i-1}/e_i)delta_i-(k_i-k_{i+1}) (Abhyankar-Moh
delta-sequence at infinity; for polynomial curves delta_i are degrees in C[p,q]).
Then k_h=delta_h-sum_{i<h}(n_i-1)delta_i, n_i=e_{i-1}/e_i, so
  M = d-1+delta_h-sum_{i<h}(n_i-1)delta_i.                                        (M2)
C/06 (2.2) with only infinity centers gives 2delta_fin=(d-1)(d-2)-sum m_b(m_b-1)
= sum_{i<=h}(n_i-1)delta_i-d+1 (the conductor), whence
  M + 2 delta_fin = n_h delta_h = e_{h-1} delta_h = d^2-sum_inf m_b^2 = Ctilde_inf^2.   (M3)
One pair: M=d+a-1=r+s-1 (the C/1-2 bound E_fin<r+s-1). Two pairs:
  M = d-1+delta_2-(s-1)a,   Ctilde_inf^2 = m' delta_2,
  M<=0 <=> k_2<=1-d <=> delta_2 <= m'(rs-r-s)+1.
If r=1, M=m'+delta_2-1>0. For r>=2 AM admits many delta_2 below the bound (s.2).

## 2. Checkpoint computations (scripts here, sha256.txt)

margin_scan.py: every AM-admissible two-pair end with d<=40 (r<s coprime, m'>=2,
delta_2 in <r,s>, gcd(delta_2,m')=1, 1<=delta_2<m'rs): 19822 ends. For each: M by (M1)
and, independently, blowup.py applied to the sample germ w=sigma^d,
u=sigma^(d-a)+sigma^(d-k_2) (series mod 1000003, literal chart rules, stop rule of C/06):
M_blowup=3d-2-sum m_b and d^2-sum m_b^2 = m'delta_2. Result: 0 mismatches (scan_d40.log,
49.6 s). Subchecks: slow one-step blowup = block blowup for d<=10; doubled precision on a
subsample. M<=0: 13293 ends (nonpos_d40.tsv); M=1: 68; M=2: 177. Smallest M<=0 end:
(a,d)=(4,6), delta_2=3, k_2=-5, M=0, delta_fin=3 (then C[p,q] has a degree-3 element).

real_members.py (delta_2 by exact leading-term reduction in C[p,q] over QQ; blowup of the
literal germ w=1/q, u=p/q at sigma=1/t; log real_members.log):
| member | (a,d) | delta_2 | M formula | M blowup | Ctilde^2 | delta_fin | finite cost |
| nine-sheet t^12+t^7 | (12,16) | 23 | 2 | 2 | 92 | 45 | 0 (45 nodes, reviewed) |
| deepest t^4+4t, s=7 | (4,14) | 13 | 2 | 2 | 26 | 12 | A_4 at t=-1: [2,2,1,1]=6 |
| deepest t^4+4t, s=9 | (4,18) | 17 | 2 | 2 | 34 | 16 | A_6 at t=-1: [2,2,2,1,1]=8 |
| (4,6) q=t^6+2t^5-t^3+3t | (4,6) | 11 | 8 | 8 | 22 | 7 | not computed |
| (4,6) q=t^6+t^2 | (4,6) | 9 | 6 | 6 | 18 | 6 | not computed |
| cusp y^2=x^3 (one pair) | (2,3) | - | 4 | 4 | 6 | 1 | [2,1,1]=4 |
(the cusp row prints m'=3 in the log: a labelling hack for the one-pair branch.)
Nine-sheet: infinity multiplicities [4]*10+[1]*4 reproduced, M=2.
The (4,6) class: M=delta_2-3 over delta_2 in {3,5,7,9,11}, i.e. M in {0,2,4,6,8},
delta_fin=(delta_2+3)/2. I did not identify which delta_2 the I=1 class carries.
Deepest (4,2s) members: delta_2=2s-1 gives M=2 for every s (formula (M2)).

## 3. Consequence (CONDITIONAL on C/06-C/11 scope)

C/06 (L),(P) with the global center list = infinity centers + finite non-nodal centers:
Nori's component inequality holds iff  cost_fin := sum_{finite centers} m_b < M(end).
Ordinary nodes cost 0 (absorbed by -2n in (L)). Any non-nodal finite point costs >=3
(a point of multiplicity >=3 costs >=3; a double point that is not a node needs a
second center). So at M<=2 exactly the all-nodal members pass, and at M<=0 none.
Where it passes, pi_1(C^2\C)=Z by C/06 s.3-4 / C/01-02 (IPWS scope).

## 4. Use in R6 (task's step, imported, not re-verified)

With pi_1=Z every based action factors through linking number, so a transitive rho
is cyclic; the task's step (B) mu-1=sum m_i nu_i+E leaves a fixed source sheet over C,
so a cyclic rho is trivial, a contradiction at every mu in branches (b) and (c).
This step uses (B) from the A^2 source (controls C*xC, W, RK fail here).

## 5. Residual (first gap)

R6(b),(c) reduce to members with cost_fin >= M(end). Explicitly:
(i) every member whose end has M<=0 (delta_2<=m'(rs-r-s)+1; 13293/19822 admissible
data at d<=40; smallest (4,6) delta_2=3), whether nodal or not;
(ii) at M=1,2 every member with one non-nodal finite point; this contains the rigid
deepest t^4+4t members (M=2, A_(s-3) cost s-1) and hence the R6(c) smallest instance;
(iii) at M>=3, members whose non-nodal cost reaches M.
The margin line alone does not decide the I=1 (4,6) class until its delta_2 and finite
singularities are fixed. Next: (a) determine delta_2 and finite singularity types forced
on the (4,6) I=1 class; (b) test whether an M<=0 end is realized by any polynomial curve
of the S_F type (AM admissibility is necessary, realizability unchecked).
