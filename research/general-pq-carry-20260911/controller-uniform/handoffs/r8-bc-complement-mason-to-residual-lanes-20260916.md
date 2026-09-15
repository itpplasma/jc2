# R8-4 handoff: complementary factor / Mason support invariant

AUTHOR PROOF, unreviewed. Branch:
`worker/r8-bc-many-point-gpt-6-astra-pro-20260916`.
Main incorporated: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
Proof commit: `d2112b9a8f65137d5fee9bfe16358a4a07c75b03`.
Checker publication: `dd468d8ff6c4ba4a1931381165c61eb630b3d862`,
normalization repair: `88de49d4a3e9b6577193b35057b736b6ab8e7998`.
Consumers: Route B, global divisor, CI/Fitting, finite-colength and MR lanes.

Scope: full normalized GGV over C, m=0, bc!=0, d>=4, both leading
roots, every complex root configuration and multiplicity. Normalize b=c=1,
put S=q/y and D=A/y. Define

    H=4D'-2(D-1)/y+3S^2.

The ORIGINAL square is exactly

    8 D H = 3yS^4+12S^2+16.

Thus H is the actual complementary factor M/y, not an auxiliary generic
polynomial. The three terms

    X=3yS^4,  Y=12S^2+16,  Z=8DH

satisfy X+Y=Z and are pairwise coprime without saturation. Mason-Stothers
therefore gives, with support counted without multiplicity,

    #Supp(S)+#Supp(3S^2+4)+#Supp(DH) >= 4d-2.

If s_q is the number of distinct nonzero q-roots and k=ord_0(q), then

    #Supp(DH) >= 2d-1-s_q >= d+k-1.

The polynomial map S has only s_q units of ramification outside its zero
fibre and infinity, so

    #Supp(3S^2+4) >= 2d-2-s_q.

This last inequality explains why a raw abc count stops: the special
quadratic fibre is generically large rather than small. The result is an
independent all-d invariant but remains compatible with squarefree D.

Checker `check_r8_bc_complement_mason.py`: repaired replay 25 PASS,
0 FAIL, 0.225 s in the author environment; committed 55-second cap.
The initial checker failure was ONLY the missing factor y in the comparison
8E/y^2 = y*(complement identity); it was recorded and repaired. The note's
factor equation was unchanged and correct. No Groebner basis or numerical
root count is used.

FIRST GAP: exploit the differential definition of H, not merely its support.
The squarefree many-point interior remains open, as does general m!=0.
No B16/JC2 promotion, independent referee, graph edit or main/max write.
