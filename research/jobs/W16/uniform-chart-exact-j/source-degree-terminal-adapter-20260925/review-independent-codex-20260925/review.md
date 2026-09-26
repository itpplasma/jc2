# Independent review: source-degree terminal adapter

25 September 2026. **PASS WITH SCOPE.** Reviewed the exact candidate patch and its conditional source theorem. No invalid bridge found within the stated claim.

## Reviewed scope

For one hypothetical plane Keller pair in the fixed admitted source frame and any nonempty set of actual admitted charts (including a singleton with q_i>1), the top source-image rows and source Jacobian imply a finite sequence of target shears to a terminal profile with h,k>=2 and the Moskowicz source invariant G>=3. The q_i bounds use the source degrees. No q=1 lower-row or strict-array consumer is transferred.

## Reconstruction

For the actual chart x=w^q, c=w^n y+beta(w), u=w^-1, expanding F gives

`F = w^(-nD) sum_l H_(i,l,F)(w)c^l`,

with the H rows in the candidate. Membership in C[u,c] is equivalent to every H row having degree at most nD. In particular the top row is exactly f_D(w^q), including for q>1; hence q deg_x(f_D)<=nD. The source field remains C(w^q,y), properly contained in C(w,y) when q>1. This argument uses the actual chart polynomial ring and does not treat u as a source-field element. The chart Jacobian determinant is -q kappa u^(e-1), consistent with differentiating x=u^-q and y=u^n(c-beta(1/u)); the q factor does not enter the source Jacobian used below.

If an output has y-degree zero, its sole top row forces it to be constant. That contradicts the nonzero Jacobian, so both y-degrees remain positive after every permitted target shear. For leading terms a(x)y^p and b(x)y^s, the coefficient of y^(p+s-1) in P_x Q_y-P_y Q_x is s a'b-pab'. Since p+s-1>0 and the Jacobian is constant, it vanishes. Thus (a^s/b^p)'=0 and a^s/b^p is a nonzero constant in C. Writing d=gcd(p,s), p=dh, s=dk with gcd(h,k)=1, valuations at each irreducible of C[x] give a=alpha rho^h and b=gamma rho^k. Applying the exact top row separately to both outputs yields q_i h R<=n_i d h and q_i k R<=n_i d k, hence q_i R<=n_i d for each actual chart, whether there is one or several.

When h=1 (respectively k=1), the displayed triangular target shear cancels the leading y term of Q (respectively P). It preserves the generated subring, constant source Jacobian, and each actual T_i membership, since each new output is a polynomial in the old outputs. The new output cannot have y-degree zero by the top-row argument. Therefore p+s strictly decreases at each such step and the process terminates with neither h nor k equal to one; gcd(h,k)=1 then gives h,k>=2. No source-coordinate change occurs during this chart-preserving reduction.

An actual admitted chart excludes automorphy: if C[P,Q]=C[x,y], then x=H(P,Q), whose pullback would place u_i^-q_i in C[u_i,c_i], impossible. This holds for singleton q_i>1 as well as q_i=1, and does not use or assert u_i in K_source. Target shears preserve this automorphism obstruction.

For R>0, the terminal source leading coefficient degrees are U=hR,V=kR and the Moskowicz divisors are A=hG,C0=kG. Directly, U/A=V/C0=R/G, p/A=s/C0=d/G, and gcd(A,C0)=G. If G=1 or 2, the hypotheses of Theorem 2.6 (uv nonzero and both normalized equalities) hold, forcing automorphy, contrary to the chart. Thus G>=3. For R=0, G=d and the leading coefficients are constants. If d=1 or 2, precompose only for this theorem invocation by (x,y)->(x,y+x^L), with prime L larger than every x-degree of a y-coefficient. Lower y terms then have total degree <Lp and <Ls, while the leading terms have total degrees Lp and Ls. Their gcd is Ld, a prime or twice a prime, so Moskowicz Theorem 1.1 forces the precomposed map, and hence the original map, to be an automorphism. This source precomposition is not claimed to preserve chart membership. Therefore d=G>=3 in the constant-rho case too.

I checked the primary Moskowicz PDF (arXiv:1810.08202v2, hash recorded in provenance), Theorem 1.1 on printed p. 1 and Theorems 2.6–2.7 on printed p. 5; these hypotheses and conclusions match the invocations. The source/chart expansion agrees with the independently reviewed q>1 source-image criterion, and the common-frame result supplies a single linear source frame for all actual primes, including a singleton.

## Scope boundary

The result uses only top rows to get the q_i source-degree inequalities and the source Jacobian to get common leading factors. It does not identify K_source with K_cover, turn a q>1 chart into q=1 membership rows, or obtain q=1 lower-row recurrences, selected-cell conditions, or strict-array membership. A q>1 quotient point supplies no q=1 consumer. No all-row q>1 incompatibility, noninvertible example, or JC2 conclusion is established.

## Verdict

**PASS WITH SCOPE.** First invalid bridge: none in the stated conditional theorem. Surviving conclusion: terminal source profile h,k>=2 and G>=3 for every hypothetical source with at least one actual admitted chart; retain q_i R<=n_i d chart-by-chart. No authoritative status change follows.
