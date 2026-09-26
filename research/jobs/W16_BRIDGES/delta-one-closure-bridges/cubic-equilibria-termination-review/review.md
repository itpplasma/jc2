# Independent review: cubic equilibrium and termination bridge

## Verdict and scope

**Pass, conditional on the exact source compression and chart-adapter hypotheses in sections 2.1–2.2.** Sections 2.3–2.4 correctly eliminate every coefficient stratum of the resulting cubic vector field and force a nonterminating coefficient chain in either eigenfunction. I found no failed equilibrium or resonance stratum for arbitrary coprime integers `h,k >= 2`. The proof itself only uses their positivity (and hence `tau=h+k>0`, `sigma=hk>0`), not coprimality.

The selected edge is `W16_BRIDGES / W16_INTEGRALITY`: exclusion of the cubic `[3]` profile in the selected `q_chart=1,n=3,beta=s,delta=1` carrier, after admission of the same-source Euler field and chart restrictions. The separate source-compression review is a live dependency: this review does not establish `V(P)=hP`, `V(Q)=kQ`, `div(V)=tau`, `A=alpha1*x^3`, the polynomial chart restrictions on `b,c`, or `alpha1 != 0` from an actual source pair. If that review fails, this pass applies only to fields satisfying those exact inputs; it cannot be transferred to an unrelated field or to `q>1`.

## Equilibrium audit, retaining complex coefficients

Write `x=s-a`, `A=alpha1*x^3` with `alpha1 != 0`, `b=B3*x^3+B2*x^2+B1*x+B0`, and `c=-B3`. The field is

`V(x)=A*t+b`, `V(t)=-(3/2)*alpha1*x^2*t^2+(tau-b')*t+c`.

For `x != 0`, the first equilibrium equation has the unique solution `t=-b/A`. Substitution into the second gives the stated equilibrium polynomial condition `F(x)=0`, where

`F=alpha1*c*x^4+x*b*b'-tau*x*b-(3/2)*b^2`.

At such a point direct differentiation and substitution give `det(DV)=-F'(x)/x`. At every equilibrium, differentiating `V(P)=hP`, `V(Q)=kQ` gives `D(P,Q) DV = diag(h,k) D(P,Q)` because `P=Q=0` there and the source Jacobian is invertible. Thus `det(DV)=sigma`, so every nonzero root of `F` satisfies `F' + sigma*x=0`. This also proves roots are simple. If `F` were identically zero, every `x != 0` would give an equilibrium and this determinant identity would say `0=sigma`, so `F` is not zero.

For `B0 != 0`, `F(0)=-(3/2)B0^2 != 0`; all roots are nonzero. Over `C`, the simple-root condition at all roots implies `F | (F'+sigma*x)` (including the root-free constant case). If `deg(F)>2`, the latter polynomial has smaller degree than `F`, while it cannot be zero: its leading term is that of `F'` for degree greater than two. Hence `deg(F)<=2`. In degree one the root condition gives `F=ell*x+d0`, `ell^2=sigma*d0`; in degree two it gives `F=-(sigma/2)*x^2+d0`; degree zero is `F=d0`. Here always `d0=-(3/2)B0^2`.

For `B0=0`, first treat the omitted `x=0` fiber directly. There `V(x)=0` and `V(t)=(tau-B1)t+c`. If `B1 != tau`, its unique zero is an equilibrium and its Jacobian determinant is `B1*(tau-B1)`, forcing `B1` to be `h` or `k`, since the roots of `z*(tau-z)=sigma` are exactly `h,k`. If `B1=tau,c!=0`, the fiber has no equilibrium; if `B1=tau,c=0`, it is an equilibrium line with zero determinant, impossible. These cases account for the absent-equilibrium fiber rather than dividing by its coefficient.

Now `F=x^2 G`, with `G(0)=-(B1^2/2)-tau*B1<0` in every allowed case (`B1=h,k`, or `B1=tau`). Thus no root of `G` is zero. For positive degree `n=deg G`, its roots are simple by the same determinant identity and satisfy `rG'(r)+sigma=0`; hence `G | xG'+sigma`. Comparing leading coefficients and degrees yields `xG'+sigma=nG`, so at zero `sigma=nG(0)<0`, contradiction. Degree zero is retained for the coefficient comparison below.

The coefficient of `x^6` in `F` is `(3/2)B3^2`; therefore `B3=0` over the complex field and then `c=0`. The coefficient of `x^4` is `(1/2)B2^2`; therefore `B2=0`. No reality assumption on `B0,B2,B3` is used. The remaining identity is

`F=-(B1^2/2+tau*B1)*x^2-B0*(2B1+tau)*x-(3/2)B0^2`.

If `B0 != 0`, the degree-zero and degree-two possibilities require the linear coefficient to vanish, hence `B1=-tau/2`; the quadratic coefficient is then `3*tau^2/8`, which is neither zero nor `-sigma/2` because both `tau,sigma` are positive real numbers. The degree-one possibility requires its quadratic coefficient to vanish, so `B1=0` or `B1=-2*tau`. Its spectral relation `ell^2=sigma*d0` becomes respectively `tau^2=-(3/2)sigma` or `9*tau^2=-(3/2)sigma`, both impossible. Thus `B0=0`.

The no-equilibrium fiber case had `B1=tau,c!=0`, already contradicted by `c=0`. The remaining case has `{B1,tau-B1}={h,k}`. Set `beta=B1`, `gamma=tau-beta`; the field is exactly

`V=beta*x*d/dx+gamma*t*d/dt+alpha1*x^2*t*(x*d/dx-(3/2)*t*d/dt)`.

## Termination audit

The origin is an equilibrium, so `P=Q=0` there; the source Jacobian is invertible. Its linear part conjugates `diag(beta,gamma)` to `diag(h,k)`. Since `h != k` (coprime integers both at least two cannot be equal), the eigenfunction among `P,Q` with weight `beta` has a nonzero `x`-linear coefficient. Call that polynomial `H` and denote by `c_n` the coefficient of `x^(1+2n)*t^n` in it. Then `c_0 != 0`.

The diagonal part acts on this monomial by `beta+n*(2*beta+gamma)`. The nonlinear part maps only its predecessor `x^(1+2(n-1))*t^(n-1)` to it, with multiplier `alpha1*(n+1)/2`. Equating the coefficient in `V(H)=beta*H` gives, for each `n>=1`,

`n*(2*beta+gamma)*c_n + alpha1*(n+1)/2*c_(n-1)=0`.

There is no other predecessor monomial: the nonlinear derivation shifts exponents by `(3,1)`. Both multipliers are nonzero (`alpha1 != 0`, `2*beta+gamma>0`), so induction forces every `c_n != 0`. A polynomial `H` has finite support, contradiction. This uses the full eigenfunction equation, without setting any higher coefficient such as `G2` or `G3` to zero and without a degree census.

## Hostile falsifier and divisions

A natural attempted escape is a multiple equilibrium root, including one at `x=0`, where dividing by `x` could hide a stratum. At nonzero `x`, the nonzero source Jacobian forces `det(DV)=sigma`, so the formula `-F'/x` excludes multiple roots. At `x=0`, the proof separately computes the entire fiber, including the no-equilibrium case; it never divides by `x` there. The subsequent `G` argument divides only conceptually at roots `r` already proved nonzero, and `G(0)<0` excludes a zero root. In the nonzero-`B0` argument, division by `B0` occurs only after `B0 != 0` is fixed, and the quadratic spectral comparisons cancel only `B0^2 != 0`. The only use of positivity is for integer `h,k`, `tau,sigma`, and the forced allowed values of `B1`; all polynomial coefficients remain in `C`.

## Boundary

This is a cubic-profile exclusion conditional on same-source compression and its admitted chart endpoints. It does not prove source admission, universal W16 closure, or JC2. It does not cover a different chart carrier or import this eigenfunction argument into `q>1`.
