# Pure-beta frontier: actual-source Euler compression and a uniform degree obstruction

26 September 2026. AUTHOR PROOF CANDIDATE; fresh independent mathematical review required. Consumer: W16_SCOPE_ASSEMBLY, with a coefficient-obstruction handoff to W16_INTEGRALITY. Initial read base c8cb59d90312303a7aa30c6de6e89af5fa0285ed; pre-publication main 3a166f2d4b53c4d3711081718fd9ba32b0f1d007. No graph promotion. This is new source-matched mathematics, not a replacement status registry, a finite-degree census, or a claim of unrestricted W16 closure.

## 1. Exact hypotheses and conclusion

Fix n=q_chart>=2 and epsilon=(-1)^n. Keep ONE polynomial Keller pair P,Q in S=C[x,y], with J(P,Q)=kappa in C*, and the actual pure-beta, e=1 chart

    x=u^(-n),             y=u^(n+1)*c-u.                         (1)

Require A=P(1), B_out=Q(1) in C[u,c]. Here P(1) means substitution by (1), not evaluation at a point. Write R=C[P,Q], L=C(x,y), E=C(u,c). The source embedding L -> E is the displayed substitution; E=L(u), u^n=1/x, and [E:L]=n. E is never identified with L. No assertion that every hypothetical noninverse has this chart is made.

Choose positive real weights h,k (in the W16 application, coprime integers h,k>=2) and put tau=h+k. Let V be the SAME pair's polynomial Euler derivation:

    V=U partial_x+W partial_y,
    U=(h*P*Q_y-k*Q*P_y)/kappa,
    W=(k*Q*P_x-h*P*Q_x)/kappa.                                (2)

**Candidate theorem.** Under these hypotheses,

    deg_y U >= n.                                            (3)

In particular every pure-beta q=2,e=1 source whose exact Euler x-component is affine in y is excluded. For q>=3 the exclusion covers every degree <=q-1, not merely an affine ansatz. It is uniform in the degrees of P,Q and in their coefficients.

A stronger intermediate statement excludes every field in section 5 with arbitrary polynomial f(y), not just the bounded strip used to deduce (3). It is crucial that the field is obtained from (2), not selected because it resembles a solvable model.

## 2. Polynomial lift of the actual Euler field

Direct differentiation of (2) gives

    V(P)=hP,   V(Q)=kQ,   div V=tau.                          (4)

The coordinate Jacobian of (1) is -n. Hence J_(u,c)(A,B_out)=-n*kappa is a nonzero CONSTANT. Solving the two pulled-back eigenidentities for the lifted derivation divides only by that constant. The resulting lift Vtilde is polynomial in u,c and is the unique extension of V to E. Thus constant eigenvalues really are preserved here. This step is not valid for e>1 with its nonconstant chart Jacobian.

Define

    D0=(n*x partial_x-y partial_y)/(n-1).

It has divergence one and its exact lift is

    D0tilde=(-u partial_u+n*c partial_c)/(n-1).                (5)

Consequently V-tau*D0 is divergence-free on the source plane and lifts polynomially to the cover plane.

## 3. Exact Hamiltonian compression on both charts

There is a polynomial H in C[x,y], unique up to a constant, such that

    V=tau*D0+H_y partial_x-H_x partial_y.                     (6)

This is elementary polynomial integration: integrate U-tau*n*x/(n-1) with respect to y; divergence zero makes the remaining difference in the other component depend only on x, and a polynomial antiderivative removes it.

More importantly, H belongs to the ACTUAL intersection

    I_n=C[x,y] intersect C[u,c]  inside E.                    (7)

Indeed, pullback of dx wedge dy is -n du wedge dc. Contracting with the lift of V-tau*D0 gives d(H composed with (1)). Both its coefficients are polynomial because both lifted vector fields are polynomial. But H composed with (1) is a finite Laurent polynomial in u with polynomial coefficients in c. A nonzero negative u-power necessarily gives a negative u-power in its u-derivative, with nonzero coefficient in characteristic zero. No such power is possible. This proves (7), without appealing to a classification of derivations or a presumed stable curve field.

Conversely, every H in I_n produces by (6) a polynomial field on both charts with divergence tau. It need NOT have a polynomial Keller eigenpair. This distinction is used explicitly in section 7.

## 4. Complete low-y-degree membership strip

Set

    Z=x*y^n,             G=x*(Z-epsilon)=x^2*y^n-epsilon*x.

Both are in I_n: on the cover Z=epsilon*(1-u^n*c)^n and Z-epsilon is divisible by u^n. The letter G here is an intersection generator, not an inverse map.

**Strip lemma.** If 0<=D<2n, then the elements H of I_n with deg_y H<=D are exactly

    H=f(y)+a(y)*G+b(y)*Z,                                   (8)
    deg f<=D,  deg a,deg b<=D-n,

where a=b=0 when D<n. In particular, if D=n, a and b are constants.

Proof. Write H=sum_(j=0)^D h_j(x)*y^j. In the coefficient of c^0 after (1), indices j have exponent class j modulo n. For each 0<=r<n there are at most two terms, j=r and j=n+r. If the upper term is absent, absence of negative powers forces h_r to be constant. If it is present, cancellation of negative powers uniquely forces

    h_r(x)=-epsilon*(h_(n+r)(x)-h_(n+r)(0))/x+constant.

For the monomial x^m in h_(n+r), m>=1, the paired source expression is

    x^m*y^(n+r)-epsilon*x^(m-1)*y^r.

Its c^0 coefficient cancels. Its c^1 coefficient is

    n*(-1)^(n+r-1)*u^(2n+r-n*m),

which is nonzero. For m>=3 its exponent is negative since r<n. Distinct r give distinct residues modulo n, so these offending terms cannot cancel against another pair; the unpaired constant-coefficient y-powers have no negative powers. Therefore m<=2. The m=2 pairs are y^r*G, and the m=1 pairs are y^r*Z minus a scalar multiple of y^r. This is exactly (8). Conversely every expression (8) is in I_n by the generator formulas. This proof gives the complete strip, not a collection of monomials found by a search.

## 5. Uniform exclusion for constant generator coefficients

Let t=tau/(n-1)>0, and suppose that (6) has

    H=f(y)+a*G+b*Z,       a,b in C, f in C[y].                (9)

There is no degree bound on f. The complete field is

    U=n*t*x+f'(y)+n*(a*x^2+b*x)*y^(n-1),
    W=-t*y-(2*a*x+b)*y^n+epsilon*a.                          (10)

At EVERY equilibrium p of an actual field (2), differentiate (4). Since d(P,Q)_p is invertible and V(p)=0,

    d(P,Q)_p * dV_p = diag(h,k) * d(P,Q)_p.

Hence det dV_p=h*k>0. This is an algebraic similarity statement at complex points; no reality of x,y,a,b or f is assumed.

### 5a. a=0

The point y=0, x=-f'(0)/(n*t) is an equilibrium. At it the diagonal entries are n*t and -t, and the lower-left entry is zero. Thus

    det dV=-n*t^2<0,

contrary to h*k>0. This includes b=0 and arbitrary f, with all degenerations retained.

### 5b. a!=0: all equilibria, with no generic-root assumption

No equilibrium has y=0, because W(x,0)=epsilon*a. Solving W=0 for x is therefore legitimate and gives

    x_*(y)=(epsilon*a-t*y-b*y^n)/(2*a*y^n).

Define the polynomial

    E(y)=n*(a^2-t^2*y^2)+4*a*y^(n+1)*f'(y)
         -n*b^2*y^(2n)-2*n*t*b*y^(n+1).                    (11)

Exact substitution gives

    U(x_*(y),y)=E(y)/(4*a*y^(n+1)),
    det dV(x_*(y),y)=E'(y)/(2*y)-(n+1)*E(y)/(2*y^2).        (12)

Here E(0)=n*a^2!=0, and [y^2]E=-n*t^2!=0, since n>=2 and f is polynomial. In particular deg E>=2. Every root r of E is nonzero and produces an actual equilibrium (x_*(r),r) of the complete polynomial field. The similarity condition forces

    E'(r)=2*h*k*r!=0.

All roots of E are therefore simple. Over C this implies

    E divides E'-2*h*k*y.

The latter polynomial has degree strictly less than deg E. It must vanish identically. Comparing its y-coefficient gives

    h*k=[y^2]E=-n*t^2,

impossible. Repeated roots have not been discarded: the forced nonzero determinant explicitly rules them out. The argument covers every complex coefficient stratum, all polynomial degrees of f, and every positive h,k.

## 6. Source degree consequence and key-form consumer

If deg_y U<=n-1, equation (6) gives deg_y H<=n. Section 4 puts H in (9); section 5 contradicts the source eigenpair. This proves (3). The case U independent of y, or cancellation of its linear reference term, only lowers the potential degree and is included.

For the common-leading-form contract in architecture-fallbacks.md section D, retain its complete hypotheses on the SAME source:

    deg_y P=d*h, deg_y Q=d*k,
    lc_y P=alpha*r(x)^h, lc_y Q=beta*r(x)^k,
    W_power=Q^h-(beta^h/alpha^k)*P^k,
    w=deg_y W_power, L0=h*k-h-k,
    ell=w-d*L0,  deg_y U=ell-1.

Once that exact source compression has been admitted, (3) yields the new necessary inequality

    ell>=q_chart+1,
    w>=d*(h*k-h-k)+q_chart+1.                               (13)

This is not a proposed upper bound and does not establish impossibility for all ell. It excludes the full lower strip uniformly, rather than any finite P,Q-degree range. It applies to the displayed pure-beta e=1 chart whether the source has one missing prime or several; no hypothesis r>=2 is used. Separate singleton e=1 exclusion remains available and is not counted as new work here.

## 7. Exact next residual and a hostile constant-field control

The first remaining potential degree is n+1. By section 4 its COMPLETE form is

    H=f(y)+(a0+a1*y)*G+(b0+b1*y)*Z,    deg f<=n+1.           (14)

More generally the whole strip deg_y H<2n is still (8), with polynomial a(y),b(y) of degree <n. These are actual source-potential restrictions. The next owner should impose the same P,Q eigenidentities and their full chart membership on this family, not choose an unrelated energy curve.

There is already a sharp warning against declaring the remaining field family nonintegrable. For the same positive integer h,k, put

    t=(h+k)/(n-1), a1=epsilon*(k+t),
    H=a1*y*G, z=x*y^n.

This is in I_n and lies at degree n+1, just outside the excluded strip. Its field is

    U=x*(h+(n+1)*a1*z),
    W=y*(k-2*a1*z).

The origin has exactly the positive eigenvalues h,k, so the first equilibrium check passes. Moreover

    I=x^(k*(n-1))*(epsilon-z)^(k*(n+1)+2*h)
      / y^(h*(n-1))                                        (15)

is a NONCONSTANT rational first integral, verified by logarithmic differentiation using

    V(z)=(n-1)*a1*z*(epsilon-z).

Thus polynomiality on both charts, correct divergence and a positive equilibrium do not imply a trivial constant field, even at the very next strip. This is a field countercontrol, NOT a Keller-pair realization and NOT a counterexample to the theorem. It blocks a universal no-rational-first-integral claim for all necessary fields. A remaining proof must exploit polynomial eigenfunctions, complete source membership/termination, or a stricter forced subfamily.

## 8. Review contract, controls and boundaries

Independent review should reconstruct the polynomial lift in section 2, the exact potential membership in section 3, the residue-class strip proof, both equilibrium branches and every division in (12), then the SAME-source use of the common-leading-form identity in (13). Do not promote the result merely because its checker passes.

`check_pure_beta_euler.py` checks the symbolic n-dependent chart, lift, divergence, eliminant and determinant identities; calibrates generator membership and both coefficient endpoints for q=2,...,7; rejects deletion of chart membership with the genuine plane pair P=x,Q=y; checks the rational-f mutation which defeats the fixed quadratic coefficient; and checks the next-strip rational first integrals for q=2,...,5. The symbolic proof above, not that bounded calibration, supplies universal quantification. A signed-weight diagonal field demonstrates why positivity belongs to the field theorem.

No primary external theorem is used in this proof: no vector-field completeness theorem, LND classification, curve-genus criterion, one-line theorem, or identification of cover and source fields is needed. The contextual Danielewski literature was searched but is not imported as a proof premise; novelty has not been certified. Existing source references are architecture-fallbacks.md section D and research/jobs/W16_REFILL/general-q-source-intersection/e1-pure-beta-poisson/result.md; the proof rederives every chart identity it consumes.

Residuals: arbitrary higher-degree potentials; q=3 mixed-beta support; general e>1; source-quantified selection of an excluded chart; and the singleton/global-producer problem outside the independently excluded e=1 cases. There is no universal q>1, W16, literal-R integrality, or JC2 conclusion. Preserve all existing workers and graph statuses. The existing q2-pure-beta-field-transfer capsule can review and consume this result without a new scheduler, prior, or duplicate full-family solver.
