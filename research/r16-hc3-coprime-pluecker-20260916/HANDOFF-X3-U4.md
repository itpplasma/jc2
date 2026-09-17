# R16-HC3 handoff to X3 / U4

Branch: worker/r16-hc3-coprime-pluecker-20260916.
Ring: B2=C[q,w,r]/(q^2*r-w*(w-1)). Depths (b,d) mean minimum weights (-b,-d), not positive top weights.

U4: the exact negative-part recurrence g_-j=[q^-j] sum_(k=1)^d c_k F^(k/b) excludes (b,d)=(2,3),(3,4),(3,5) with arbitrary finite positive tails and arbitrary polynomial coefficient degrees. The proof is in 01-exact-eliminations.md. In the (3,5) case, the marked-point requirement forces h=3m+2,v=4m+3, whereas g_-1 has a unique pole of order -5m-2 for every m>=0. This is a symbolic all-index theorem, AUTHOR-PROOF pending independent review, not a finite census.

X3: the top-(2,3), bottom-(-4,-5) producer is reduced exactly to bracket rows k=-3,-2,-1,0,1,2 plus ALL polynomial divisibilities and nonvanishing guards. The expanded numerators/denominators are in result-4-5.json. Retain E_j in T^ceil(j/2) C[w]; inverting H in the field does not discharge these constraints. Pluecker is enforced identically by p_ab=F_a*G_b-F_b*G_a.

The repeated-root stratum ord(H,D3,D2)=(2,5,2) has genuine resonances tau=(3+/-sqrt(2))/8; do not discard it by rational-only search. The named ten-variable bounded specialization in box-4-5-input.json is excluded by (-1/48)*[q^0*w^15]({F,G}-1)=1. This does NOT exclude the full (4,5) residual or higher-degree intermediate coefficients.

No exact bracket-one pair appears in this packet. No native plane counterexample validation is claimed. The prefix coverage of arbitrary actual top-(2,3) pairs uses the one-shot note 03 at 7574fda5ad0636b89e988bd2ee53bc2959aa42d2; that upstream theorem was not independently re-proved here.
