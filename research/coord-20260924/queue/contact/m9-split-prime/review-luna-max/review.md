# Independent review: split-prime m=9 ledger

**VERDICT: PASS WITH SCOPE.**

## Freeze and reviewed scope

- Result SHA-256: `bc5da39bd4487b5191205afa058eb0c1b02129e5298ee37b7025a8afebe8ee30`
- Base commit: `3450a34d4f6a132eb9520a61b72d3ab3b33fd60b`
- Candidate addition patch SHA-256: `a099bb0ac0f0aae550f15f42a44269c3b6b5cbd22a8f72d83d6458aaacadd414` (Git binary diff for the new result file against the base; the file is absent from that commit).
- All 14 input hashes listed in `freeze.json` match.

Reviewed: the m=9 target roots; both complete finite root fibers for each of the two degree-three maps; every pointwise ((e,m,k,\rho,\beta,S,T)) row; the four per-slot divisor sums; the two separate RH ledgers and their union identity; the exact scope of the source-tree non-pairing result; and the conditional generic-DVR degree consequence.

## Independent reconstruction

The frozen target data give
[
\varphi_0=\frac7{16}z^2(8z^2+1),\qquad
\varphi_1=\frac{56z^4+7z^2+1}{16}.
]
Thus (Z_0) consists of (0) with multiplicity two and the two simple roots (\pm i/(2\sqrt2)); (Z_1) has four simple roots (the two nonzero distinct roots of (56w^2+7w+1), with (w=z^2)). The sets are disjoint since (\varphi_1-\varphi_0=1/16). Also (\nu_3'(z)=(2z,3z^2+1)) never vanishes, so (k=m-1): ((m,k)=(1,0)) at simple roots and ((2,1)) at the double root.

For (q_0(u)=a+u^3), with (a\in Z_0) simple, the fiber over (a) is one point of index 3; every other finite value has three points of index 1. For (q_1(v)=b+v^3), with (b\in Z_1), the same holds over (b). These are degree-three maps (\mathbb P^1\to\mathbb P^1), with index 3 at infinity as well. Their affine restrictions are finite. In particular the complete root-fiber counts are (1+3+3=7) points over (Z_0) and (4\cdot3=12) over (Z_1) on (B_0); they are (3+3+3=9) over (Z_0) and (1+3+3+3=10) over (Z_1) on (B_1).

At each marked simple point, (e(m-k)=3=\rho+1-\beta), and (S=em=3=3I(M_i)+T) with (I=1,T=0). At each unmarked simple point, (1=0+1) and (S=T=1). At each double-root preimage, (1(2-1)=0+1) and (S=T=2). Thus the pointwise rows retain the double-root multiplicity and no term is moved between slots.

The complete sums are correct:
[
B_0: Z_0\;3+3+6=12,\quad Z_1\;4\cdot3=12;
\qquad
B_1: Z_0\;3+3+6=12,\quad Z_1\;3+9=12.
]
Each equals (\delta d_i=3\cdot4), with the marked contact wholly from (3I(M_i)) and every other point's full contact assigned to its residual (T).

For the RH rows, (K_i=\sum_{\alpha\in Z_i}k_i(\alpha)), (\nu_i=|q^{-1}(Z_i)|), (R_i=3n_i-\nu_i). The independently checked entries are:

| Slot/index | ((K_i,\nu_i,\rho_i,\beta_i,R_i)) | ((R_i^{\mathrm{out,fin}},R^\infty)) | Eq. (2) | Eq. (4) |
|---|---|---|---|---|
| (B_0,0) | ((1,7,2,0,2)) | ((0,2)) | (9=2+7) | (0+2+0+2=4) |
| (B_0,1) | ((0,12,0,0,0)) | ((2,2)) | (12=0+12) | (0+0+2+2=4) |
| (B_1,0) | ((1,9,0,0,0)) | ((2,2)) | (9=0+9) | (0+0+2+2=4) |
| (B_1,1) | ((0,10,2,0,2)) | ((0,2)) | (12=2+10) | (0+2+0+2=4) |

Here the first Eq. (4) term is (3(n_i-d_i+K_i)). The finite branch value is in the corresponding (Z_i) for (B_0,i=0) and (B_1,i=1); it contributes (R_i=2) there. For the other index on each slot it is outside that root set and contributes (R_i^{\mathrm{out,fin}}=2). Infinity contributes 2 on every slot. For (Z_0\sqcup Z_1), each slot has (3(7-8+1)+\rho+R_Z^{\mathrm{out,fin}}+R^\infty=0+2+0+2=4), counting the finite branch point once.

## Source-tree scope and first unsupported bridge

The source-tree result correctly excludes one actual (C_B) meeting both (M_0) and (M_1): the two primes arise over distinct smooth points of (E); boundary blowups preserve the tree; the only possible common neighbor is (E); and ((\operatorname{ord}_E P,\operatorname{ord}_E Q)=(-2,-3)) excludes (E) from the finite normalizer. The split ledger places one mark on each of two separate slots, so it does not violate that same-prime prohibition. The cited result supplies no across-prime prohibition. This is combinatorial compatibility with that scoped no-go, not a realization of two vertices or primes in an actual source tree.

The conditional DVR consequence is valid. For the finite separable extension of function fields over the generic DVR of (\Gamma_3), the degree formula is (\mu=\sum_{B\mid\Gamma_3}\epsilon_B f_B), and (f_B=[\kappa(B):\kappa(\Gamma_3)]=\delta_B). If two distinct actual primes have (\delta_{B_0}=\delta_{B_1}=3), their terms alone give (\mu\ge3+3=6), since each (\epsilon_B\ge1). This does not show that either prime exists or that (\mu\ge6) unconditionally; no (\mu<6) bound is supplied.

**FIRST BAD BRIDGE:** None in the claimed equation-level ledger or the conditional degree consequence. The first unsupported transfer is replacing the two rational-map slots by distinct actual finite-normalizer primes with those residue degrees, marked incidences, and all listed actual ((\rho,T,\beta,k)) data.

**CONDITIONAL SUFFIX THAT SURVIVES:** Both complete degree-three curve fibers satisfy the reviewed pointwise, full-contact, per-prime RH, and non-pairing constraints. If realized by two distinct actual primes, the profile forces (\mu\ge6).

**NON-CLAIMS:** No actual normalizer primes, Keller source, actual component decomposition producing the assigned residual sums, across-prime source-incidence theorem, (m=9) exclusion, or JC2 conclusion is established.
