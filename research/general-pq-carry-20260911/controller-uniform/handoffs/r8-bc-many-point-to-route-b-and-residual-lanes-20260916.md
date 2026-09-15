# R8-4 handoff: many-point origin traces

**Scope.** Corrected normalized GGV over C, monic q degree d>=4,
deg A=2d, q(0)=m, q'(0)=0, A(0)=-m^2/4, A'(0)=b, c=[y^2]A,
bc!=0, both leading roots. All NEW results below are **AUTHOR PROOF,
not independently reviewed**. The unrestricted bc!=0 exclusion is OPEN.

Branch: `worker/r8-bc-many-point-gpt-6-astra-pro-20260916`.
Mathematical checkpoint: `3f908b7a87ef69d85ec130cb4089c9eb3938e277`.
Incorporates reviewed main `4a98d94ac3fbdbed7f4b4995c687e3870386e9bc`
through merge `edb71beaa10759f3cd557deaa18961f8b2f8eedb`.
Consumers: Route B geometric/global workers, residual CI/MR lanes,
corrected-system contract and coefficient/sector-CAS workers.

## Urgent dictionary correction

In r5-resj-miner-astra-20260914.md, the FREE variable called c is
m=q(0), of weight d. Geometric c=[y^2]A is the DERIVED reverse
coefficient a_(2d-2), of weight 2d-2. Consequently the requested
bc!=0 sector is b*a_(2d-2)!=0, NOT b*c_res!=0. Its m=0 part lies on
c_res=0. Saturating c_res would incorrectly discard that stratum.
Also E_l=[y^l]E corresponds to R_(4d-l); E_4 is R_(4d-4), not R_(2d).

## New usable theorems

1. m=0, only E_4=0: put D=A/y and T=multiplication by -y^(-1) on
   C[y]/(D), counting algebraic multiplicities. Then

       3 Tr(T^2)=5 (Tr T)^2.

   The elementary quadratic Q_beta(z)=beta*(sum z)^2-sum z^2, beta>1,
   cannot vanish when all z_i lie in a closed half-plane through zero
   with at least one point off the boundary. Hence zero is in the
   RELATIVE INTERIOR of the convex hull of the roots of D. This is an
   all-degree exclusion of a many-simple-root sector, not a multiplicity
   budget. It uses the original row E_4=-6b*a3-2c^2.

2. m=0, FULL E=0: NO collinear D (line through marked zero) is possible,
   both leading roots, all d>=4, all multiplicities. New part: after
   reality descent, c<0 is excluded by E_4=E_5=0 and the real norm
   inequality s3^2<=s2^3, because

       s2=(5/3)(c/b)^2,
       s3=(14/5)(c/b)^3-9*[y^2]q^2/(20b).

   Here [y^2]q^2 in the LAST display means the SQUARE OF THE COEFFICIENT
   u=[y^2]q, namely u^2, NOT the coefficient [y^2](q^2).
   Equivalently, write the second formula unambiguously as

       s3=(14/5)(c/b)^3-9*u^2/(20b), u=[y^2]q.

   The c>0 part cites R7 Astra Theorem 3, independently
   CONDITIONAL-PASSed in controller-uniform/reviews/
   r7-route-b-lanes-opus.md at the exact scope used. It is NOT reproved.

3. Combining 1 and 2, every hypothetical FULL m=0 solution must have
   zero in the TWO-DIMENSIONAL INTERIOR of conv(roots D). There is no
   residual collinear boundary case in that conclusion.

4. m=0, ord_0 q>=3, E_4=E_5=E_6=0 additionally force

       875 Tr(T^4)=1489 (Tr(T^2))^2.

   The same quadratic argument applied to inverse-root squares puts
   zero in relint(conv{alpha_i^2}). Two opposite angular sectors of
   opening pi/2, with some squared point off the boundary, are excluded.

5. BOTH m strata, FULL E=0: real A implies real m,q. For fixed
   A,m,b,c and either allowed leading root there is at most one monic
   degree-d q. Proof uses the depressed quartic in z=q-m/2 and the
   nonzero leading factor 2-8a (F_d(1/4)=-d/2). This is a field/reality
   descent theorem, NOT an m!=0 many-point exclusion.

6. Failed normalization, proved exactly: for m=0 the standard marked
   projective action translating inverse roots by s cannot preserve
   BOTH E_4=E_5=0 unless s=0. With N=2d-1 the only nonzero fourth-row
   candidate is s=-2c/(Nb), and its fifth row is

       -4c^3*(14N^2-25N+10)/(3N^2*b) != 0.

   Thus one cannot manufacture the half-plane hypothesis by this
   projective action. No claim about all possible GGV chart moves.

## Files and checker

All paths relative to research/general-pq-carry-20260911/:

- r8-bc-many-point-gpt-6-astra-pro-20260916.md
- r8-bc-many-point-higher-traces-gpt-6-astra-pro-20260916.md
- r8-bc-many-point-projective-control-gpt-6-astra-pro-20260916.md
- check_r8_bc_many_point.py

Run: python3 research/general-pq-carry-20260911/check_r8_bc_many_point.py
Actual replay: 203 PASS, 0 FAIL, 0.658 s; 55 s hard cap. All algebraic
identities are computed from the original square; multiplication traces
are independently computed as matrices. No rational Groebner bases or
external CAS. Both leading roots, nonreduced algebras, m!=0 partial-row
controls, and genuine b=c=0 solutions are retained. Four chart-side
controls are scope-only and NOT counted as executed. The repository-wide
gate and an independent R8 referee have NOT been run.

SHA256, at the checkpoint above:

    main note: 5acc4316da75dccbde4143318ac52dbf5610fee7790f654289e5f498b1a5446a
    higher traces: adce20f6dfd0e9327e8ac64ead885e2f0b02adb775f5b7e0db24a564aeec3356
    projective control: acb5759e9dd9a3e64251c8e763d29fcbe612d5cf93874f9c1f9202d8ac3fe210
    checker: 3645a9e2cc1f40e08787e99a9cf4bd7efadafcd881b59617875f8c2da98498a3

## Remaining first gap / do not promote

No contradiction has been obtained for general complex root configurations
surrounding zero (m=0), or the general m!=0 many-point sector. No row has
been proved to contradict squarefreeness over the full high-row locus.
The complete R7 derivative-trace family merely repackages residual rows;
the R7 Mason controls remain valid. The present results do not revive
those failed shortcuts, prove CI/MR, or prove B16.

The checker includes exact squarefree controls at d=4,5,12, both roots,
with jets and E_4=E_5=E_6=0 but E_7=368/63!=0 AND a failed high row.
They are partial-row controls only, not solutions and not points of the
full descending presentation. A separate all-degree m!=0 control has
many simple positive A roots and E_4=0 by solving its quadratic in u;
it proves that the m-dependent terms of E_4 cannot simply be omitted.
