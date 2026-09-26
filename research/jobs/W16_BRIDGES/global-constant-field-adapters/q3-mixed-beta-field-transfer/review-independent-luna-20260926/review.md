# Independent Luna review of the corrected q=3 chart result

**Verdict: PASS WITH SCOPE.** The `t!=0` source-chart exclusion in the
corrected result is valid, conditional on the exact admitted chart, source
map, and beta normalization stated there. This does not prove source-wide
coverage or close W16.

I independently substituted the pivot map
`x=u^(-3)`, `y=u^4*c-a*u^2-b*u-t/u` into
`H=y^3+t^3*x-3*t*b*y+3*t^2*a`. The negative, constant, and `u` terms
cancel; the leading term is `3*t*(t*c-a*b)*u^2`, so `v(H)=2` over
`C(c)` for `t!=0`, while `v(y)=-1`. The unique expansion in polynomial
coordinates `(y,H)` has monomial weights `-i+2j`. At a fixed minimum
weight, distinct `j` give distinct powers of `c-a*b/t`; these cannot cancel.
Therefore `I=C[x,y] intersect C[u,c]=C[H,yH,y^2H]`. Its elements restrict
to constants on the actual source line `H=0`, so any two have zero
Jacobian there, contradicting `kappa!=0`.

The first bad bridge is in the prior review, whose displayed substitution has
`-b*u^3` instead of the pivot's `-b*u`. That different chart creates its
reported `u^(-1)` term for `b!=0`. Its `b=0` calculation is unchanged,
since the two formulas then agree.

The `t=0,b!=0` and `t=b=0,a!=0` strata remain open for the same-source
Jacobian/field-transfer task. Their intersection rings alone supply neither
a full-array contradiction nor a stable curve field with `D(T)=1`. No
controller promotion is recommended.
