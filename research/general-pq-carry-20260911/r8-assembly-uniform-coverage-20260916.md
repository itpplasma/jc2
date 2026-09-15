# R8-7: uniform marked coverage and the translated U1 interface

Hypotheses: characteristic zero over C; an actual B-attaining prepared standard polynomial Keller witness supplied by the reviewed H6 section 1, with 1<m<n coprime, source rectangles [0,rU]x[0,rV] for r=m,n, 0<U<V, nonzero top coefficients, and the strict upper-successor inequality. Its actual starting corner has primitive normal (rho,-h), rho>h>=1, native lower endpoint (r0,s0), r0>s0>=0, and common factor R=x^r0*y^s0*p(x^h*y^rho). All coefficients, root partitions and source markings are retained. Status: **AUTHOR PROOF of assembly**, independent review pending; the H6, U1 and R7 bridge results cited below keep their independently reviewed scopes. Base branch 5d318ba; latest main READ and reconciled for this note: 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc. No main/max write or status promotion.

## 0. The main update which changes the endpoint status

During this lane main acquired commit 17df06392b04125b6ff92dbf9012905360b02c09. The node r7-jc2-universal-bridge-author-proofs is now PROVED-HERE-scoped-independent-review, with Opus's CONDITIONAL-PASS under reviewed H6 section 1 and U1 sections 2,3,5. The review is

    controller-uniform/reviews/r7-jc2-universal-bridge-opus.md

relative to this directory. It records 87 independent oracle checks. The old AUTHOR PROOF header in docs/jc2-universal-bridge.md was not updated, but the current graph, review and PLAN explicitly record the promotion. This note follows that current reviewed status, not the stale header.

The review does NOT prove H9's AS(c;E_-), an H5 polygon for every corner, or H10 emptiness. It proves a new two-projection form on a translated chart; U1's old original-chart corner-only form remains conditional. Our earlier handoff's review-pending statement is superseded by this explicit reconciliation.

## 1. Quantifiers and the role of alpha>1

The following statements must not be confused:

(A) Every already prepared standard pair, with its actual starting corner fixed, has the exact marked H6/U1 representation below.

(B) If any polynomial counterexample exists, some B-attaining prepared standard counterexample exists, and (A) applies to it.

(C) An arbitrary corner of an arbitrary unprepared nonminimal pair is preserved by preparation.

We prove the composition (A)+(B). We neither need nor assert (C). Minimal B exists by well ordering of positive degree gcds, not because the initial counterexample is minimal. The preparatory representative theorem is the quoted GGV 4.7/5.21 input of H6 section 1; its tracked translations are reviewed. The new E3 proves the required y-standardization step, but not the original GGV 4.7 existence theorem.

Write d=gcd(U,V), alpha=U/d, beta=V/d, p=dm and q=dn. No proof below uses alpha=1 or any bound on d,m,n,alpha,beta. In particular the construction covers all alpha>1 cases satisfying the actual front-end hypotheses. The starting endpoint A0 need not equal T=(U,V); the reviewed A0=(6,15), T=(6,30) case is retained. Statements about coverage by the old narrow polynomial charts are not substituted for (A).

The coordinate construction itself works for any supplied supporting face. For the starting-corner input consumed by the present H9/H10 interface, S2 and A1--A2 supply the native common face and its arithmetic. We do not silently assert that every other edge satisfies the same r0>s0 starting-corner condition.

## 2. Exact coverage on the raw H6 atlas

Set W=rho*r0-h*s0 and factor p as c product_i(w-lambda_i)^e_i, with all distinct nonzero lambda_i and positive e_i, sum e_i=L. The constant c is absorbed into the two nonzero face scalars. By H6 section 3 (already reviewed), the substitution

    x=z*w^(rho-1), y=w^-h

is injective on source monomials and has exact image

    0<=i<=rU,
    (rho-1)*i-h*rV <= k <= (rho-1)*i,
    k=(rho-1)*i mod h,

for each component r=m,n. The inverse is x^i*y^j with j=((rho-1)*i-k)/h. Every original support inequality, face equality and zero coefficient is transported, not replaced by deck invariance.

The same reviewed theorem gives

    J_(z,w)(F,G)=-h*kappa*w^(rho-h-2),
    ell(F)=a_m*H^m, ell(G)=a_n*H^n,
    H=z^r0*w^((rho-1)*r0-h*s0-h*L)
      *product_i(z^h-lambda_i*w^h)^e_i,
    deg_(1,1) H=W.

Both directions of reconstruction are proved in H6; we cite that theorem rather than reprove its monomial calculation. Consequently every such actual pair belongs to the full marked finite system L(c;m,n), and every solution of that full system reconstructs a polynomial Keller pair with the stated marks. This is exact system equivalence, not residual emptiness.

When retaining H6's smaller numerical envelope C_N, its extra GGV numerical filters remain quoted inputs unless separately replaced. Alternatively one may define a larger raw necessary envelope using S2/A1--A2 alone. Every actual starting corner still belongs to that larger envelope, but a consumer proved only for the smaller one cannot be transferred without checking its hypotheses. No such transfer is used here.

## 3. The actual opposite endpoint is now supplied

Use the reviewed R7 bridge on this SAME source pair, not a newly selected local completion:

    F_r(u,t)=P_r(1+u*t^rho,t^-h),       r=m,n.

H6's strict successor implies the pure highest-y row [y^(rV)]P_r=tau_r*x^(rU), tau_r!=0. The reviewed translation theorem then gives

    deg_t F_r=rW,
    [t^(rW)]F_r=a_r*M(u)^r,
    M(u)=u^r0 product_i(u^h-lambda_i)^e_i,
    ord_t F_r=-h*rV,
    [t^(-hrV)]F_r=tau_r in C^*,
    J_(u,t)(F_m,F_n)=-h*kappa*t^(rho-h-1).

Thus, on the translated chart, the endpoint datum is

    E_-=(ell=-hmV, A_-=tau_m, div A_-=0, ord_t G=-hnV,
         EVERY inverse-binomial source mark).

There is no remaining opposite-endpoint existence hypothesis at this scope. The word 'conditional' in the review refers to its declared H6/U1 premises, not to a further unproved endpoint on each corner.

For clarity, if b_(k,j)=[u^k t^j]F_r, the original source coefficient is

    [x^i y^j]P_r = sum_(k=i)^(rU)
        (-1)^(k-i)*binom(k,i)*b_(k,rho*k-h*j).          (M)

The monomial cone for the translated source plus (M) carries the original rectangle, strict strip, faces and coefficient zeros. A naive unshifted cone would not do this. The reviewed bridge proves this inverse and the converse source reconstruction.

## 4. U1: complete endpoint modes on every stratum

Set S=mW, a=hmV, gamma=gcd(W,r0,e_1,...,e_t) and

    chi=gcd(gamma,s0)=gcd(r0,s0,e_1,...,e_t).

The cover degree h, gamma, chi and the active Magnus gcd are different objects. The raw U1 high theorem gives every high mode with denominator m*gamma. The low theorem applies because A_-=tau_m is a nonzero constant: D_-=a and its kernel spacing is one. The R7 bridge's exact deck-character selection then gives the unique representation

    G = sum_(k=0)^(n*chi) C_k [F^(k/(m*chi))]_(t>=0,infinity)
      + sum_(j=1)^(n*V)   D_j [F^(j/(m*V))]_(t<0,zero).  (U)

All lower modes and all integration constants are retained. The leading and bottom constants are fixed by the prescribed nonzero face scalars on the chosen root branches. There are n*chi+n*V-1 unfixed endpoint constants BEFORE source/face/middle equations. This count is not a dimension, a generic-rank assertion, or a count after descent.

By U1 and the reviewed bridge, the remaining full Jacobian residual is supported in

    -a-1 <= j <= S-2.                                 (R)

No prefix is substituted for (R). The equivalent complete residue/moment family has indices -a,...,S-1, including every negative and zero index. Every mark (M) is imposed on the WHOLE G in (U), not on each projected summand separately.

The cited U1 proof already handles all rank and zero strata. The translated bridge specializes its endpoint theorem without asserting constant rank of the original all-strata matrix. Both the source multiplier and the polynomial-in-u membership used by the general H9/H10 equations follow from the displayed definitions. We do not infer any adapted collapse, source-germ graph, or endgame from those input checks.

## 5. Coverage theorem and its precise remaining consumer obligations

Let C_N be the retained necessary envelope, with its explicitly quoted filters, and impose all original marks. For every N, c in C_N and coprime 1<m<n, define U_tr(c;m,n) by (M), (U), (R), both faces and kappa!=0. Then every B-attaining prepared witness at N=B determines a point of U_tr(c;m,n) for its ACTUAL c. Conversely every solution reconstructs the marked source Keller system. This follows by composing the bijective reconstructions in sections 2--4; no new local existence assumption appears in that composition.

Therefore, if H9 proves its all-corner adapted alternative on every such actual marked point, and H10 proves the corresponding all-corner residual contradiction under that alternative, no polynomial counterexample exists. H9 must use the COMPLETE pair and preserve the marks; H10 must address the COMPLETE middle residual and both endpoints. Those are the two outstanding mathematical consumers, not consequences of the normal form.

The H5-only second face, H5 family-C exclusion, fixed-degree C_d computations, and the B16 residual theorem are not substituted for these universal consumers. No unpublished finite-table extrapolation is used. The imported GGV preparation and narrow-envelope filters remain explicit in docs/jc2-assembly.md, including their remaining Lean proof interfaces.
