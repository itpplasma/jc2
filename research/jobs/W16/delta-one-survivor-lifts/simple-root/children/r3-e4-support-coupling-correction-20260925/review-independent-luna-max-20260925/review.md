# Independent Luna review: corrected R3/E3 boundary

**Disposition: PASS WITH SCOPE.** The correction is valid for the stated root-Taylor narrowing. It correctly withdraws the former m=6 exclusion, records the value of A3(a) required by E3[x^6], and proves the ord_a(A1)=m+2 exclusion for every m>=7. The m=6 coefficient equation is compatible, but this is not a construction of a full coefficient array.

## Freeze and reproduction

The correction freeze names base commit b16ccaa51b28fce3bd21aa82c21215c774082b1b. It exists and is an ancestor of the reviewed checkout. Every correction input and output hash matches its frozen value; the candidate.patch digest equals worktree_patch_sha256. The preserved original packet hashes also match.

The exact command
python3 research/jobs/W16/delta-one-survivor-lifts/simple-root/children/r3-e4-support-coupling-correction-20260925/verify_correction.py
exited 0 and printed PASS. It retains generic A3, G2, G3 Taylor coefficients and checks m=6,7,8,12 with exact SymPy arithmetic. The symbolic factor below proves the full integer range m>=7.

## Independent coefficient reconstruction

Work in x=s-a, with p=4m, w=2m+2, A0=alpha*x^(2m), B0=beta*x^(3m), and G0=gamma*x^(m+1), where alpha, beta, gamma are nonzero. Assume the already-reviewed branch ord(A1)=m+2, with c1=[x^(m+2)]A1 nonzero. The prior rows force c22=c23=0. The first Jacobian row gives
g3=[x^3]G1=gamma*(m+1)*c1/(2m*alpha).

The exact R2 identity, using lambda*A0^3=B0^2, yields
B2=(3/2)*(B0/A0)*A2+(3/8)*(B0/A0^2)*A1^2.
At the target order x^(m+4), E2 has only the (1,1) and (2,0) pairs: the (0,2) pair starts at 2m-1>m+4 for m>=6, while 2*kappa*B1 starts at 2m+2. Its coefficient is
(2m-5)*((m-1)*c1*g3-2*(m+1)*gamma*c24)=0,
where c24=[x^4]A2. Thus c24=(m-1)*c1^2/(4m*alpha), which is nonzero.

For E3[x^6], all pairs have been checked:

- (0,3) and (1,2) have order greater than 6 for every m>=6.
- (2,1) contributes 2*(5-2m)*c24*g3.
- In (3,0), w*A3'*G0 starts at order m+1>6. The other term is -(p-3)*A3*G0'. Its constant-in-A3 part has order x^m and enters x^6 exactly at m=6, with coefficient -((4m-3)*(m+1))*gamma*A3(a)=-147*gamma*A3(a).
- Since c22=c23=0, the exact R2 expression gives B2=O(x^(m+4)); hence the E3 right side 2*kappa*B2 has no x^6 coefficient.

Consequently the complete equation is
[x^6](E3-2*kappa*B2)=2*(5-2m)*c24*g3 - 1_{m=6}*147*gamma*A3(a).

At m=6 it determines
A3(a)=-2*c24*g3/(21*gamma)=-35*c1^3/(3024*alpha^2).
This is a soluble coefficient equation. It leaves m=6 unresolved by these rows; it does not establish that the remaining rows admit a full array.

For m>=7, the A3*G0' term is above order six. Substituting c24 and g3 leaves
(5-2m)*(m^2-1)*gamma*c1^3/(4*m^2*alpha^2),
which is nonzero for every integer m>=7. Therefore ord_a(A1)=m+2 is excluded in this branch for m>=7. Together with the previously reviewed lower-valuation cuts, this leaves ord_a(A1)>=m+3 or A1=0 in the stated range.

## Boundary controls

The A1=0 branch is not covered by the c1-nonzero argument. With the prior c22=c23=0, E2 at x^(m+4) instead forces c24=0; it gives no contradiction. The branch remains open. For m=3, the separate v=4 control is coefficient-compatible: E2[x^5], E3[x^3], and E4[x] have the displayed solution c2=c1^2/(3*alpha), g20=gamma*c1^2/(9*alpha^2), and A3(a)=c1^3/(27*alpha^2). R3 then gives [x^3]B3=35*beta*c1^3/(144*alpha^3). In E4[x^3], A4(a) has multiplier -32*gamma, so that row determines A4(a); it does not force the nonzero support coefficient gamma to vanish. This is local row compatibility only.

The other m=3 survivor, v>=5 or A1=0, remains distinct: E2[x^5] and E4[x] force c2=g20=0, and E3[x^3] then forces A3(a)=0. The E4 support-order equation still determines A4(a), without excluding that branch.

The reviewed zero-J common-variable control satisfies exact power and membership rows but fails the required kappa!=0 condition. The arbitrary-jet adversarial control has nonconstant full determinant and is not an exact constant-J pair. Neither supplies or excludes a same-array solution here; no transfer from either control is used.

## Scope and reopening condition

The passed result is conditional on the selected q_chart=1, n=3, beta=s carrier; h=2, k=3; even d=2m; the reviewed simple-root leading forms; one unchanged polynomial pair; and the already-reviewed lower-row cuts. It uses exact R2 and E2/E3 coefficient rows. It is a necessary-row narrowing, not a solution or obstruction for the full R/J/H system. Membership, full-array termination, chart or source admission, universal W16 coverage, and JC2 remain outside scope.

The old packet's m>=6 exclusion remains invalid at m=6; this correction supersedes that boundary claim only. Reopening m=6 requires another exact same-array row or constraint that controls A3(a) or contradicts its displayed value. The A1=0 and higher-valuation branches likewise require further full-system input.
