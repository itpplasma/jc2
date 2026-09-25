VERDICT: REPAIR

REVIEWED SCOPE:
The frozen candidate `research/jobs/ROW8C_GEOMETRY/m9-all-source-obstruction/nonlinear-rh/result.md`, under its stated conditional same-source adapter: one actual retained irreducible plane factor (f_Bmid G(P,Q)) with multiplicity one, (J(P,Q)=1), (q_B:ar B	omathbb P^1_z) finite and induced by ((P,Q)=(z^2,z^3+z)). I verified the candidate SHA-256 and every input SHA-256 in `freeze.json`; all match. The candidate's scope is conditional and does not construct a Keller pair.

FIRST BAD BRIDGE:
The passage from the divisor identity (1) to the pointwise identity (2) assigns coefficient (1) to (E_++E_-) at a point over a node. Since (E_pm=q_B^*[pm i]), its coefficient at (b) is the ramification index (e_b), not (1). The claim that the complete fibers retain multiplicity is correct in the prose but not in (2).

EVIDENCE:
The reviewed adapter applies at the stated conditional scope. The source chain rule gives (J(P,G(P,Q))=G_Q(P,Q)=2Q); restricting (dG=d(f_BK_B)) to (f_B=0) gives (K_BJ(P,f_B)=2Q). With (d_BP=J(P,f_B)eta_B=2z,dz), cancellation of the nonzero function (2z) gives (K_Bdz=(z^2+1)eta_B). Pullback divisors satisfy
[
operatorname{div}(dz)=R_q-2Xi,qquad
operatorname{div}(z^2+1)=E_++E_--2Xi,
]
where the coefficient of (E_++E_-) at (b) is (e_b) if (q_B(b)=i) or (-i), and zero otherwise. Thus the candidate's global divisor identity
[
operatorname{div}(eta_B)-operatorname{div}(K_B)=R_q-E_+-E_-
]
is correct.

The plane formulas also have the stated signs and retain all intersections: (operatorname{div}(eta_B)=(d-3)H-A) and (operatorname{div}(K_B|_{ar B})=Z_K-kH). Substitution therefore proves the global equality
[
R_q+A+Z_K=E_++E_-+(d+k-3)H.
]
But its correct coefficient at (b) is
[
e_b-1+a_b+c_b=
egin{cases}
e_b+(d+k-3)h_b,&q_B(b)in{i,-i},\
(d+k-3)h_b,&q_B(b)
otin{i,-i}.
end{cases}
]
In particular, at an affine node point it gives (a_b+c_b=1), not (e_b-1+a_b+c_b=1). The candidate's node-fiber pointwise ledger and the asserted “three nonnegative integer contributions sum to exactly one” are unsupported. At affine points away from the two node fibers, it correctly gives (e_b=1), (a_b=c_b=0). At marked points outside the node fibers, the corrected equation is still (2+a_b+c_b=(d+k-3)h_b); hence the stated infinity conclusion for those marks follows whenever (d+k-3>0), as in the intended plane-degree scope. At every infinity point the node case must likewise retain its (e_b) term. The complete degree check is unchanged: (deg E_++deg E_-=2delta), so it still reduces to plane adjunction and adds no degree bound.

REPLACEMENT ARGUMENT:
Replace the candidate's (n_b) by (e_b,mathbf 1_{{q_B(b)in{i,-i}}}) in (2). This follows directly from the pullback definition of (E_pm). Then the node and non-node cases are exactly the piecewise pointwise formula displayed above. No strengthened hypotheses are needed.

CONDITIONAL SUFFIX THAT SURVIVES:
The retained-factor adapter, reviewed differential identity, both plane-divisor formulas, and global divisor equality (1) survive. The pointwise consequences away from the node fibers survive; the marked-point formula survives because the marks lie outside those fibers. The degree reduction remains exactly the genus/adjunction identity. The conclusion that no infinity order/global partition has been supplied, and hence no m=9 exclusion follows, also survives. Any use of the claimed node formula must be replaced by (a_b+c_b=1) at affine node points and by the corrected (e_b)-weighted equation at node points over infinity.

UNNECESSARY DEPENDENCIES:
None identified for the surviving global equality. The detailed source-ring continuation is not needed for this divisor audit.

NON-CLAIMS:
No actual Keller pair is constructed; no infinity ledger, retained-prime partition, m=9 exclusion, or JC2 conclusion is obtained. The error does not invalidate the global divisor relation or its degree reduction.

REOPENING CONDITION:
For the pointwise ledger, use the multiplicity-corrected coefficient (e_b) on each complete node fiber. Any subsequent source-wide obstruction still needs the same-source values or bounds for (H,A,Z_K), including all infinity points and cofactor intersections.
