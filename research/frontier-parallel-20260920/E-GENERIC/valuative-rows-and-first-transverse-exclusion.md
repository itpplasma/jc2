# Full valuative rows and first-transverse Keller exclusions

20 September 2026. **AUTHOR-PROOF; fresh Luna review pending.** Authoring route: GPT-6 Astra Pro. Novelty: **NOVELTY-UNRESOLVED**; the equal-order argument extends the reviewed C1 zero-row mechanism, not a historical-priority claim.

Initial main: `0b29f37d47a931aa0812acb6a8a42151d15ba253`. Checkpoints: `5155446c36db146749d78f0799d5e78ea391e542`, `8204ce5d8c3a968da60839b9d68c44b20f7b3012`. A create attempt met a genuine 409 concurrent-main conflict and did not commit. Retry source: `ae47b92d20fa5045735058d0c11aef3262f94418`; its rewritten AGENTS and the new PLAN/E-V boundary-normalization warning were read. The intervening C0 integration does not change this proof. No shared dashboard is changed.

No CAS, repository gate, independent review, or Lean run is claimed. This environment has the preceding attachment directory, not a full repository checkout. The evidence offered here is the complete written argument and the exact controls below.

## 1. Quantified source and result

Let S=C[x,Y], where Y=y-c is a LEGAL affine translation of a source coordinate. Let v be a normalized divisorial valuation of L=C(x,Y), trivial on C, with

    v(x)=-a<0, v(Y)=b>0, g=gcd(a,b), A=a/g, B=b/g.

Choose integers r,s with B*s-A*r=1. In the SAME original source field set

    tau=x^B Y^A, rho=x^r Y^s,
    x=tau^s rho^(-A), Y=tau^(-r) rho^B.

Assume res_v(tau)=c0 in C*. Put

    delta=tau-c0, sigma=v(delta)>0,
    d=gcd(g,sigma), z=delta^(g/d) rho^(-sigma/d).

The first-visible-transverse hypothesis is that z0=res_v(z) is NONCONSTANT, hence transcendental over C. This is an explicit hypothesis, not a consequence of having a missing divisor. It is the visible sector of E-GENERIC/09. Deeper constant corrected residues are not included.

Define the ENTIRE regular source subring S_v={F in S:v(F)>=0}.

**Theorem VR.** Under these hypotheses:

* d=1 and kappa(v)=C(z0), with no assumption that an affine boundary component is normal;
* S_v has the exact all-row coefficient ideals in Section 3;
* if a=b, no P,Q in S_v have nonzero constant Jacobian;
* if 0<e_star=b-a+sigma<g, no P,Q in S_v have nonzero constant Jacobian.

For an ACTUAL polynomial Keller missing prime, Section 7 proves e_E=e_star, its normal ramification index. A first-visible survivor must consequently satisfy

    a!=b, gcd(g,sigma)=gcd(g,e_E)=1, e_E>=g.

If g>1 the final inequality is strict: e_E>=g+1. For g=1 the numerical bound alone says e_E>=1; it is not a new exclusion. Equal opposite valuations are excluded independently of the size of e_E.

These are source-forcing exclusions within a stated sector. No logarithmic lift, source-velocity identity, boundary-ring normality, or source-to-sector universality is assumed.

## 2. Complete valuation and generic residue field

The unimodular formulas give L=C(tau,rho)=C(delta,rho). In a finite polynomial in delta,rho, a monomial delta^u rho^j has value sigma*u+g*j. Monomials tied at the least value have exponent differences that are multiples of (g/d,-sigma/d). Factoring one leaves a nonzero Laurent monomial times a nonzero polynomial in z. Its residue cannot vanish because z0 is transcendental. Thus the least value does not cancel.

Taking ratios shows that every value on L* belongs to d*Z. Normalization v(L*)=Z gives d=1. For a rational function of value zero, the same leading-monomial argument expresses its residue as a rational function of z0. Conversely z0 is a residue. Hence

    kappa(v)=C(z0).

This removes the possible generic residue-field extension left open in E-GENERIC/09 at the FIRST visible layer. It does not assert C[E]=C[z0] for a possibly singular affine component E, and does not use the stronger boundary-ring premise flagged in current PLAN for notes 10--12.

A Laurent power tau^u=(c0+delta)^u has a delta-adic Taylor expansion even for u<0. At any chosen valuation bound, only finitely many Taylor terms in each of the finitely many source rows can contribute. The finite no-cancellation argument therefore applies to the least nonzero Taylor layer. No series termination or convergence assumption is used.

## 3. Every source row and its exact divisibility

Use the rho-exponent j as the row index. The original exponents of tau^u rho^j are

    x-exponent=B*u+r*j, Y-exponent=A*u+s*j.

Define

    u_j=max(ceil(-r*j/B),ceil(-s*j/A)),
    n_j=max(0,ceil(-g*j/sigma)), M_j=tau^(u_j)rho^j.

M_j is an actual source monomial. Every source monomial lies in exactly one row, and

    S=direct_sum_(j in Z) rho^j tau^(u_j) C[tau].          (3.1)

All elements have finite row support. For a nonzero coefficient f_j in tau^(u_j)C[tau], the least value is g*j+sigma*ord_(c0)(f_j). Tied least values in different rows cannot cancel: their residues, after a common factor, are distinct powers of z0. Therefore

    v(sum_j rho^j f_j)=min_j(g*j+sigma*ord_(c0)(f_j)).     (3.2)

Since tau^(u_j) is a unit at c0, the COMPLETE regular source algebra is

    S_v=direct_sum_(j in Z)
        rho^j tau^(u_j)(tau-c0)^(n_j) C[tau].             (3.3)

This controls ALL source polynomials, including coefficients invisible under restriction to the boundary. There is no guessed generating set, finite degree cap, omitted axis term or hidden saturation. The ceiling is essential: in general n_j is not |j| times one first-row exponent.

## 4. Original Poisson bracket in those rows

The original volume is

    dx wedge dY=tau^(s-r-1)rho^(B-A-1) d tau wedge d rho.

Put ell=B-A. Direct differentiation gives

    {rho^i f(tau),rho^j h(tau)}
      =rho^(i+j-ell)tau^(1+r-s)[j f'h-i f h'].            (4.1)

The bracket remains J_(x,Y), not a substituted toric bracket. For source-polynomial inputs the result is a source polynomial; apparent Laurent factors cancel. Its row-zero component is in C[tau], because the original weight-zero monomials are exactly tau^n, n>=0.

Only i+j=ell contributes to row zero. A nonzero constant Jacobian must survive the tests on the FULL row-zero sum below. No claim is made that row zero determines all other coefficients.

S_v need not itself be Poisson closed when the source volume vanishes at the added divisor. The following functionals are defined on the AMBIENT ring S, so Poisson closure is unnecessary.

## 5. Equal opposite valuations: complete zero-row obstruction

If a=b, then A=B=1. Take r=0,s=1, tau=xY, rho=Y. Formula (3.3) reads

    S_v=C[tau]
      +sum_(n>=1)Y^n C[tau]
      +sum_(n>=1)x^n(tau-c0)^(ceil(g*n/sigma)) C[tau].     (5.1)

These are distinct rows. Every negative row contains at least one tau-c0, but the exponent need not be n or a fixed multiple of n.

Write P=sum rho^i f_i, Q=sum rho^j h_j. Formula (4.1) gives

    {P,Q}_0=Theta'(tau),
    Theta=sum_(i!=0)(-i) f_i(tau)h_(-i)(tau).             (5.2)

Each product contains tau^|i|(tau-c0)^(ceil(g*|i|/sigma)), so

    Theta in tau*(tau-c0)*C[tau].                        (5.3)

If {P,Q}=kappa!=0, then Theta=kappa*tau+c. Evaluation at 0 gives c=0, and evaluation at c0 gives kappa*c0=0, a contradiction.

Equivalently, take the row-zero coefficient H_0(tau) of any H in S and define

    T(H)=integral_(0 to c0) H_0(T) dT.

The integral means algebraic antiderivative and endpoint evaluation. It is not an analytic path choice. Equations (5.2)--(5.3) give T({P,Q})=0 for all P,Q in S_v, while T(1)=c0!=0. Thus 1 is not even a finite C-linear sum of these brackets.

Comparison: the reviewed C1 theorem treats C[tau,xA(tau),YB(tau)] by a derivative of a principal ideal. Here the ACTUAL valuation derives the full ceiling-indexed ideals (5.1), and the argument still works when they are not powers of a single row generator. That larger source adapter is the changed scope.

## 6. Subcritical normal ramification

Suppose 0<e_star=g*ell+sigma<g. Necessarily ell<=0. Evaluate the row-zero coefficient at tau=c0. We check every pair i+j=ell in (4.1).

If i,j<0, both coefficients have a delta factor. One derivative removes at most one factor, so the bracket expression still vanishes at c0.

If i=0,j<0, the term differentiating the negative coefficient has multiplier i=0 and disappears. The remaining term contains that negative coefficient itself, hence delta. The j=0 case is symmetric; i=j=0 gives zero.

If j>=1, then i=ell-j<0 and

    -g*i=-g*ell+g*j=sigma-e_star+g*j>sigma.

Thus n_i>=2, and differentiating it once still leaves delta. The symmetric case is identical. These possibilities exhaust the indices. The prefactor tau^(1+r-s) is a unit at c0.

Consequently

    {P,Q}_0(c0)=0 for every P,Q in S_v.                  (6.1)

The same functional takes the value kappa on a constant kappa, proving the exclusion. It also excludes 1 from the C-linear span of all brackets from S_v. This is a consequence of the full coefficient ideals, not an isolated numerical inequality.

## 7. Exact adapter to a finite-normalization missing prime

Let P,Q be a literal polynomial Keller pair and suppose a missing prime has the translated-coordinate and visible-transverse data of Section 1. The target coordinates are regular on the finite normalization, so P,Q belong to S_v. No global boundary-coordinate lift is required for this adapter.

In a uniformizer u of v, write

    delta=u^sigma(T0(w)+O(u)), rho=u^g(R0(w)+O(u)),
    z0=T0(w)^g/R0(w)^sigma.

The first possible coefficient of d delta wedge d rho, at order sigma+g-1, is

    sigma*T0*R0'-g*T0'*R0=-T0*R0*z0'/z0.

It is nonzero in characteristic zero because z0 is nonconstant. Therefore the volume formula gives

    v(dx wedge dY)=b-a+sigma-1.                          (7.1)

At the generic smooth point of the target image divisor, tame characteristic-zero normal ramification of index e_E gives

    v(dP wedge dQ)=e_E-1.                               (7.2)

The generic tangential field extension is separable, so its derivative is nonzero and changes no normal order in (7.2). The Keller identity yields e_E=b-a+sigma. Thus gcd(g,e_E)=1 by Section 2; Section 6 gives e_E>=g; and Section 5 excludes a=b. If g>1, e_E=g violates the gcd condition, hence e_E>=g+1.

This is a height-one argument: it never replaces an affine boundary curve by its normalization. Neither genus nor an exceptional-value connection theorem is needed. It can be used by E-V or any lane supplying the same actual source valuation.

## 8. Controls and failure boundaries

Ceiling control: a=b=1,sigma=2 gives x^n(tau-c0)^(ceil(n/2)) in the negative rows. The polynomial x^2(tau-c0) is admitted but is not the second power of x(tau-c0). The larger algebra is still excluded by (5.2).

Normalization control: a=b=2,sigma=2 and nonconstant first corrected residue would force v(L*)=2Z. It is not a normalized valuation of the stated field.

Subcritical control: a=6,b=3,g=3,sigma=4 gives e_star=1<g. Every row-zero bracket term vanishes at c0 by Section 6. These numbers are not asserted to arise from a Keller source; they test the quantified exclusion.

Deeper-resonance countercontrol: in C(u,w), let x=u^-1 and Y=c0*u+u^2+w*u^3. Then tau=c0+u+w*u^2, rho=Y, g=sigma=1, and res((tau-c0)/rho)=1/c0 is CONSTANT. The actual source polynomial

    x^2(tau-c0)-x=w

is regular, despite separate negative rows violating (3.3). The chart is birational: u=1/x and w is the displayed source polynomial. Thus the visible-transverse hypothesis cannot be dropped or replaced by a finite cancellation prefix. This chart is not a polynomial Keller pair.

Identity/shear control: (x,Y) is not contained in S_v, since x has negative value. A divisor at infinity of an automorphism is not a finite missing prime. No automorphism is excluded by the source adapter.

The proof does not force a regular affine direction, treat both-polar primes, justify a polynomial recentering through deeper keys, or prove the generic lift in the nonconstant-moduli case.

## 9. Finite Luna obligations and parent effect

Reconstruct all source exponent inequalities and (3.2), including negative u_j and tied Taylor values; verify normalized value-group and residue-field equality; check the Poisson row shift and all index-sign cases; replay the ceiling and deeper-resonance controls; verify the generic volume order independently from the original source coordinates; compare the C1 scope before any novelty attribution.

Proposed integration after fresh review: the first-visible-transverse actual missing sectors a=b and 0<e_E<gcd(a,b) are excluded. The complementary visible sector has a!=b, gcd(g,e_E)=1 and e_E>=g, strictly >g for g>1. This narrows E-V but does not close the full E parent, E-GENERIC lift existence, or JC2.

The proofs are self-contained elementary valuation and polynomial algebra. The normalizer height-one adapter and the old C1 comparison are reused at their exact scopes. The reviewed E-GENERIC/08 is needed only when deriving the initial constant primitive residue; the present theorem can also take that residue as an explicit hypothesis. No new external theorem is imported, and no review or computation receipt is invented.