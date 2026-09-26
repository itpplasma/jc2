# Uniform Jacobian-image question: exact reduction and remaining block

**Scoped no-go for this capsule; the requested uniform decision remains open.**
This note keeps the exact q=1 common-source setup of the preceding fixed-P fibre theorem. It makes no claim about q>1 covers, chart admission, or JC2.

## Exact finite-space reduction

Fix one complete polynomial P in I=S∩T, with its full coefficient array, and fix the stated source t-degree q, leading coefficient B₀, residual degree w, and nonzero residual leading coefficient G₀. Let V_P be the finite coefficient space after imposing all literal source/chart membership rows, retaining the distinct marked endpoints and any endpoint restrictions actually prescribed by the capsule. Let F_P⊆V_P be the locus satisfying the complete residual identity

$$
Q^h-λP^k=W,\qquad \deg_t W=w,\quad [t^w]W=G₀.
$$

The map L_P(Q)=J(P,Q) is linear on the ambient coefficient space, while F_P is cut out by the full power equations and degree/endpoint constraints. The exact question for this fixed array is whether

$$
κ\in L_P(V_P)\quad\text{for some }κ\in\mathbb C^*,
\qquad\text{and, more strongly, whether }L_P^{-1}(κ)\cap F_P\ne\varnothing.
$$

The first statement is finite linear compatibility; the second is the full nonlinear compatibility. A kernel computation alone answers neither.

Assume a point Q₀∈F_P with J(P,Q₀)=κ₀≠0 exists. The reviewed same-source centralizer result gives ker(J(P,−):S→S)=C[P]. If Q∈F_P also has nonzero constant Jacobian, subtract (J(P,Q)/κ₀)Q₀. The difference is in that kernel. Since both residual branches have the same B₀, source degrees p=dh and q=dk, and gcd(h,k)=1 with h≥2, the scalar must be one: otherwise the difference has degree q, whereas a nonconstant polynomial in P has degree divisible by p, and p∤q. Hence J(P,Q)=κ₀ and Q−Q₀=f(P).

For nonzero f of degree j, the first binomial term in (Q₀+f(P))^h−Q₀^h has unique top source t-degree (h−1)q+jp, with nonzero coefficient hB₀^(h−1)lc(f)A₀^j. Keeping the full residual degree and its leading coefficient fixed is therefore exactly jp<δ−p+1, or j<N=floor(δ/p). Thus each nonempty fixed-P solution fibre is precisely

$$
Q₀+\{f(P):\deg f<N\},
$$

intersected with the endpoint equalities. If the endpoints are required to equal those of Q₀, they impose f(P_src)=f(P_miss)=0 as polynomial identities on the two distinct marked lines. Either nonconstant endpoint restriction forces f=0; if both are constant, f must be divisible by the product of the distinct corresponding linear factors. This applies the endpoints exactly and does not identify the lines.

Consequently the residual power-degree condition and endpoints can only shrink the conditional affine fibre. They do not decide whether the nonzero constant class was in the Jacobian image to begin with. Varying ODE resonance constants independently would discard the fact that, once the complete P-array is fixed, there is at most this one truncated f(P)-fibre.

## Uniformity obstruction to this capsule

No coefficient values for a particular complete P-array are supplied by this reduction. In particular, the class of 1 in the cokernel of J(P,−)|V_P depends on all entries of that array and on all literal membership and endpoint rows. A profile-wide answer would require either (i) a uniform rank/valuation relation proving that this class is absent for every allowed P, or (ii) one fully terminated P,Q satisfying the actual rows and full residual identity. Neither follows from the classified kernel, from a finite prefix, or from a zero-J resonance control.

This is a precise block rather than a finite-prefix result: the unresolved implication is

$$
\text{allowed complete P-array}
\ \Longrightarrow\ ?\ \text{constant-class compatibility in }J(P,V_P),
$$

followed by nonlinear membership in F_P. Any progress must eliminate or realize the coefficients of P and Q together, preserving the nonzero Jacobian and both actual marked-line conditions. The imported full-kernel review explicitly confirms that fixed-P fibre classification proves no nonemptiness and supplies no dimension bound as P varies (review: research/jobs/W16_REFILL/delayed-cohomology-return/two-chart-primitive-compatibility/astra-xhigh-20260926T013522Z/review-astra-xhigh-kernel/review.md, §§3,5 and reopening condition).

**Disposition:** no universal image verdict established. Do not promote this as an obstruction to any W16 source profile. The exact next input needed is a coefficient-level uniform cokernel certificate or an actual complete finite witness, with source t-degrees and q=1 source/chart field kept literal.
