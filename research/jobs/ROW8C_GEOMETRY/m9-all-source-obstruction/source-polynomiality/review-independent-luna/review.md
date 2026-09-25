# Independent review: source-polynomiality continuation

**Verdict: PASS WITH SCOPE (scoped no-go).** I reviewed the frozen candidate and its two cited continuation inputs. The SHA-256 values of the candidate and both inputs match `freeze.json`:

- Candidate: \`aaacf5c55ec2de9814b872154b98f1a6a2e355973882e093911b018597b15ca0\`
- Common-ring input: \`2645fd3375256c8caebdfaccae86f309d7877274a8624397b318b62fd8c3cd6b\`
- Source-intersection input: \`ae42573acc610f467e7117c3a65eb21babbd74c779fd8b96ae7d18073c43bc42\`

## Algebra checked

The exponent map is unimodular: \(x^iy^j=t^mD^a\) with \(m=3j-2i\), \(a=i-j\), and inverse \(i=m+3a,\ j=m+2a\). Thus a finite Laurent sum in \(t,D\) represents a source polynomial in \(\mathbb C[x,y]\) exactly when every nonzero term satisfies both source inequalities \(m+3a\ge0\) and \(m+2a\ge0\). The uniqueness of the lattice coordinates means these conditions are termwise, without hidden cancellation between distinct monomials.

Logarithmic differentiation gives
\[
\frac{dt}{t}\wedge\frac{dD}{D}=-\frac{dx\wedge dy}{t},\qquad dx\wedge dy=-D^{-1}dt\wedge dD.
\]
Therefore \(dP\wedge dQ=dx\wedge dy\) is exactly \(P_tQ_D-P_DQ_t=-D^{-1}\). The sign and factor in the candidate are correct.

For finite supports, differentiating termwise gives coefficient \((mb-na)p_{m,a}q_{n,b}\) at \(t^{m+n-1}D^{a+b-1}\). Grouping by the resulting exponents yields the displayed identity (1), including the target coefficient at \((\ell,r)=(0,-1)\). The rectangular min/max envelope contains every possible occupied exponent; coefficients outside it vanish. Grouping first by \(k=m+n\) gives
\[
C_k(D)=\sum_{m+n=k}(mp_mq_n'-np_m'q_n),
\]
with \(C_1=-D^{-1}\) and all other \(C_k=0\), equivalent to (1). This is a complete convolution for the one fixed pair, but it is precisely the exact Jacobian equation expressed in these coordinates.

On either chart, \(dt\wedge dD=t^2dt\wedge dw_i\). Hence the stated error condition \(dP\wedge dQ-dx\wedge dy\in t^N\mathcal O_{U_i}dt\wedge dw_i\) translates to \(J_{t,D}+D^{-1}\in t^{N-2}\mathcal O_{U_i}\). This order shift is correct.

## Scope of the conclusion

The common-ring finite-jet constructions are in \(A\) and its chartwise completion. The source intersection \(B=A\cap\mathbb C[x,y]\) result supplies boundary restrictions in \(B\), but does not place the finite-jet lifts in \(B\), nor make their Jacobian exact. Thus they cannot be used as source-supported examples satisfying the full convolution. The candidate correctly stops short of a Keller-pair obstruction or an m=9 exclusion.

No mathematical gap found in the stated scoped no-go. The next useful step is as stated: eliminate or constrain the coefficient system using the two source support inequalities, or supply a relevant exact finite source pair on which a genuinely additional source restriction can be tested. The coefficient identity alone is tautological with exact \(J=1\).
