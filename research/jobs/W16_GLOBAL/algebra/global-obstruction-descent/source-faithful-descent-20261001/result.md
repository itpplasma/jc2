# Source-faithful monomial parameter descent

1 October 2026. Controller candidate; independent review pending.
Existing consumer W16_SCOPE_ASSEMBLY / U3. No JC2 claim.

## Exact source and chart contract

Let P,Q in S=C[x,y] have J_xy(P,Q)=kappa in C*. Put R=C[P,Q],
K=Frac(R), L=Frac(S), and N the integral closure of R in L.
Use the actual open immersion X=Spec(S) into Z=Spec(N) supplied by the
reviewed source-normalizer adapter. Choose one linear source frame (x,y)
such that v_M(x)<0 for EVERY height-one prime M of Z outside X.
The common-source-frame result supplies this simultaneous choice; no missing
prime, including an unramified prime, is omitted.

Consider any complete chart in E=C(u,c) with

    x=u^(-q), y=u^n*(c-beta(1/u)),
    n=q+e, q,e>=1, beta(w)=sum_j b_j*w^j in w*C[w],
    A=P(x,y), B=Q(x,y) in C[u,c].

The literal R and source field L are embedded by these formulas.
The exact pulled-back Jacobian is J_uc(A,B)=-q*kappa*u^(e-1).
The cover E/L is cyclic of degree q: E=L(u), u^q=1/x, and the valuation
at the source prime x=0 proves irreducibility. Let

    h=[C(c)(u):C(c)(A,B)],
    g=gcd(q,e,{j:b_j!=0}),

where empty beta support gives g=gcd(q,e). The independently reviewed
monomial-parametrization theorem gives h|e and A,B in C[u^h,c].

## Theorem

More generally, every integer d>=1 with A,B in C[u^d,c] divides q, e,
and every exponent in the support of beta. Consequently h=g exactly.
The descended chart with U=u^h preserves the actual embedded source field:

    x=U^(-q/h),
    y=U^((q+e)/h)*(c-betabar(1/U)),
    beta(w)=betabar(w^h),
    A=Abar(U,c), B=Bbar(U,c),
    J_Uc(Abar,Bbar)=-(q/h)*kappa*U^(e/h-1).

This is a chart-field reduction, not an identification C[U,c]=S.
For the u=0 valuation, write v_u|L=s*v_M with v_M normalized. Then h|s.
If q=-v_M(x) (the original pole-order Kummer chart), s=1 and h=g=1.
If the admitted chart has e=s*e_M, its descended exponent is
(e/h)=(s/h)*e_M. In particular an intrinsically ramified M with e_M>=2
cannot descend to exponent zero in the Jacobian.

## 1. Finite field automorphisms force commutation

It suffices to prove the first statement for d; write H_eta(u)=eta*u,
H_eta(c)=c for eta^d=1. These automorphisms fix A,B, hence K.
Differentiating the invariance identity and comparing the exact power
Jacobian gives eta^e=1 for all eta, so d|e.

For zeta^q=1 the source deck action D_zeta is

    D_zeta(u)=zeta*u,
    D_zeta(c)=zeta^(-n)*c
        + beta(zeta^(-1)/u)-zeta^(-n)*beta(1/u).

Direct substitution shows that it fixes x,y and K. The fields E/L and
L/K are finite, so Aut_K(E) is finite. Each H_eta,D_zeta is affine in c
and scales u. Their commutator fixes u and has c-multiplier one, hence
is a translation c -> c+t(u), t in C(u). A nonzero translation has
infinite order in characteristic zero. Therefore H_eta and D_zeta commute.
Since L=E^{mu_q}, H_eta preserves L; denote its restriction by sigma.

## 2. Scaling the common pole coordinate preserves the source ring

Sigma fixes R and therefore N (monic integrality is preserved). It permutes
the height-one primes of Z. Also sigma(x)=a*x with a=eta^(-q) in C*.
Thus it preserves the sign of v_T(x) at every such prime T.
Precisely the missing height-one primes have negative sign: all of them
were included in the common pole choice, and x is regular at every prime
of X. Sigma consequently permutes the height-one primes lying in X.
Their local DVRs are exactly the height-one localizations S_p.

The UFD identity S=intersection_{height(p)=1} S_p inside L follows by
writing a rational function in relatively prime numerator/denominator
form: each irreducible denominator gives a negative valuation.
Sigma preserves this intersection, hence sigma(S)=S. This step uses the
complete boundary and the actual source open, not just the selected prime.

## 3. The triangular source symmetry must be trivial

Since eta^e=1, eta^n=eta^q=a^(-1), and the formula for y gives

    sigma(x)=a*x, sigma(y)=a^(-1)*y+r(x).

Indeed sigma(y)-a^(-1)y lies in C(u) and in L, so lies in
C(u)^{mu_q}=C(x). Preservation of S further gives r in C[x].
Sigma has finite order. If a!=1 it fixes the source point
(x,y)=(0,r(0)/(1-a^(-1))). Since (P,Q) composed with sigma equals (P,Q),
the invertible Keller differential at this point forces Dsigma=Id.
Its x derivative a contradicts that identity. If a=1, finite order of
(x,y)->(x,y+r(x)) forces r=0 in characteristic zero. Thus sigma=Id.

For every eta^d=1, sigma(x)=x now gives eta^q=1, hence d|q.
Then eta^n=1, and sigma(y)=y gives beta(eta^(-1)/u)=beta(1/u).
Coefficient comparison gives d|j for every b_j!=0. This proves the claim.

## 4. Exact degree and valuation bookkeeping

Apply the preceding result to d=h: h|g. Conversely the source formulas
are invariant under u->eta*u for eta^g=1, so A,B in C[u^g,c]. The tower
C(c)(A,B) subset C(c)(u^g) subset C(c)(u) gives g|h. Hence h=g.
The displayed complete polynomials descend by grouping their exponents;
the chain rule proves the descended Jacobian without altering literal R.

Because all H_eta fix L, L lies in C(u^h,c). Its u=0 valuation takes
values in h*Z. Since its value group is s*Z, h|s. Also v_u(x)=-q means
q=s*(-v_M(x)); if the original normalized source pole order equals q,
s=1. When e=s*e_M is part of admission, e/h=(s/h)*e_M as claimed.

## Scope and next gap

This supplies an actual-source-preserving reduction and distinguishes
original pole-order charts from inflated covers. It neither makes a chart
finite over R nor bounds the degrees of the primitive pair. All boundary
primes survive and the original unrestricted target stays OPEN.
The next obstruction must concern the primitive source-faithful chart with
complete A,B and the retained source line, not arbitrary power-Jacobian pairs.

## Frozen mathematical premises

- common frame: research/jobs/W16/strategy-astra-max-20260925/children/shared-linear-frame/result.md
  (use repository-absolute path in the freeze; the relative hint is not an import).
- monomial descent: ../monomial-parametrization-descent-20260930/result.md,
  Theorem 1 and its independent Luna MAX review.
- original admission and exponent bookkeeping: W16_SOURCE_CHART_COVERAGE_PARTITION
  in the authoritative graph. The assertions involving s,e_M are conditional
  on its exact valuation interface, never on equating cover and source fields.
