# R8-4 continuation handoff: a forced support band and two-drop exclusion

**Scope:** corrected normalized GGV over C; m=mu3=0, bc!=0,
q monic degree d>=4, k=ord_0 q>=2, deg A=2d, A(0)=0,
A'(0)=b, c=[y^2]A. BOTH leading roots and every A-root configuration
and multiplicity are retained. **AUTHOR PROOF, not independently reviewed.**
The unrestricted bc!=0 target, including m!=0, is OPEN.

Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
First continuation commit: 0b9a6a7e3346b0322ca732a5825a78f1c2df54ab.
Reconciled main: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Consumers: Route B, CI/MR, high-band/two-low-coordinate Fitting workers,
and the corrected-system contract lane. No main/max write was made.

## Actual new all-degree exclusion

For EVERY 4<=r<s and d>=s+2, the complete normalized system has NO
bc!=0 solution with

    m=0, q=y^d+u*y^(d-r)+v*y^(d-s).

All complex u,v, including zero-coefficient boundaries, are covered.
There is no coprimality restriction and no extra lower bound on k.
This is NOT merely a necessary condition or a finite-degree computation.
It is nevertheless only this support sector, not all bc!=0 solutions.

Examples: drops {4,5}, every d>=7; drops {4,7}, every d>=9.
These can have many simple A roots; none is assumed repeated or real.
The exact d=12 high-row controls in the checker have 23 distinct nonzero
A roots at BOTH rational leading roots, and still fail the full residual.

## Load-bearing mechanism

1. The original square has, at m=0,

       E-E(q=0)=(-3A+3by/2)q^2+3q^4/8,

   of exact order 2k+1, leading coefficient -3b*q_k^2/2. Therefore the
   rows through 2k force EVERY A_j, 1<=j<=2k-1, to be nonzero:

       A_j=(-1)^(j-2)f_(j-1)c^(j-1)/b^(j-2), j>=2,
       f_1=1, f_n=(n-1)/(2n-1)*sum_(i=1)^(n-1) f_i*f_(n-i)>0.

   This is a universal recurrence with a proof of strict nonvanishing,
   not an extrapolation of the previous R8 j=3,4,5 formulas.

2. The REVIEWED high-row polynomial construction has wt(A_j)=2d-j.
   Let Delta be the active q-drop indices, Gamma=<Delta>, s=max Delta=d-k.
   Every full m=0,bc!=0 solution must satisfy the whole interval

       [2s+1,2d-1] intersect Z subset Gamma.

   A missing weight w forces A_(2d-w)=0, contradicting step 1. After
   preceding origin rows vanish, the explicit failing row is

       R_(4d-j-1)=2(2j-3)(-1)^(j-2)f_(j-1)c^(j-1)b^(3-j), j=2d-w.

   When j=1 or 2, the high rows already force b=0 or c=0.

3. For two drops 4<=r<s, the first THREE required weights cannot all
   occur: a representation 2s+h=i*r+j*s, h=1,2,3, has j<=2; j=2
   would require r|h and is impossible. Only residues 0 and s modulo r
   remain, whereas the three required weights have distinct residues.
   This closes this entire sector for every admissible degree.

General additional exclusion: any support with
min Delta>(2 max Delta+1)/3 is impossible. General conductor consequence:
if 2k-1>=min Delta, the semigroup contains EVERY integer >=2s+1.
Neither conclusion assumes anything about the locations of A roots.

## Files / checks / exact scope

Paths relative to research/general-pq-carry-20260911/:

    r8-bc-origin-window-gpt-6-astra-pro-20260916.md
    r8-bc-support-band-exclusions-gpt-6-astra-pro-20260916.md
    check_r8_bc_origin_support.py

Actual final checker: 66 PASS, 0 FAIL, 1.037 s; 55-second cap.
Original-square coefficient extraction is independent of the proposed
recurrence; exact high-row elimination and squarefreeness are checked at
both d=12 roots. No Groebner bases, external CAS, or modular promotion.
The earlier R8 checker also replays successfully (203 PASS).

Do NOT confuse geometric c with the miner's free c_res=m, weight d.
This result is on c_res=0 with the DERIVED a_(2d-2)=c_geom nonzero.
No fixed exponent in d is claimed. No full polynomial-system points
with bc!=0 have been constructed; the checker controls fail E=0.
The four chart-side hostile families remain scope-only and are not
claimed as executed ODE tests. Repository-wide gate and independent
review remain with the controller.

Remaining first gap: supports containing the entire required interval
(for example active drop 1), and the general m!=0 many-point sector.
No CI_d, MR_d, B16 or unrestricted bc exclusion is claimed.
