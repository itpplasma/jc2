# Independent review: pure-beta Euler field transfer

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Verdict: accept the stated
conditional pure-beta `e=1` field theorem and source consequence, with the scope
limits below. This does not alter the pre-existing capsule result or freeze.

I reconstructed the source-field derivation and the affine-generator argument
from the two candidate notes. The key distinction is respected throughout:
`C(x,y)` embeds in `C(u,c)` by the displayed Kummer substitution, and the
cover is never treated as the source field. No Fermat potential, stable-curve
form, rational-integrability prohibition, or chart-coverage conclusion is
needed for this result.

## Source bridge and complete strip

For the actual substitution `x=u^-n`, `y=u^(n+1)c-u`, differentiating gives
`J_(u,c)(x,y)=-n`. Thus for the unchanged source pair,
`J_(u,c)(P∘lambda,Q∘lambda)=-n*kappa`. The pulled-back Euler eigenidentities
therefore determine a unique polynomial lifted vector field by inverting a
constant matrix. This is an extension to the finite Kummer field, not an
identification with it; its eigenvalues are preserved because the multiplier
is constant. The lift of `D0=(n*x*d_x-y*d_y)/(n-1)` is
`(-u*d_u+n*c*d_c)/(n-1)`, so the difference from the Euler field is
divergence-free on both charts.

Polynomial integration gives the source potential `H` in
`V=tau*D0+H_y*d_x-H_x*d_y`. Contracting on the chart shows that both partial
derivatives of `H∘lambda` are polynomial in `(u,c)`. Since this pullback is a
finite Laurent polynomial in `u`, every negative power would survive its
`u` derivative in characteristic zero. Hence `H` belongs to the actual
intersection `C[x,y] ∩ C[u,c]`.

The strip proof is complete for `deg_y H<2n`: grouping the `c^0` terms by
residue `j mod n` pairs only `j=r` with `j=n+r`. For a term `x^m y^(n+r)`,
the forced companion is `-epsilon*x^(m-1)y^r`; its `c^1` coefficient is
`n*(-1)^(n+r-1)u^(2n+r-n*m)`. For `m>=3`, this is a negative power since
`r<n`. Distinct residues cannot cancel it. The surviving `m=2` and `m=1`
pairs give respectively `y^r G` and `y^r Z` up to a polynomial in `y`;
conversely those generators lie in the intersection. This establishes the
whole claimed strip, not just membership of selected monomials.

## Field exclusion and source degree

For constant `a,b`, I checked both strata. If `a=0`, the stated equilibrium
on `y=0` has determinant `-n*t^2`, contradicting the determinant `hk>0`
forced by the source eigenpair. If `a!=0`, no equilibrium is lost by solving
`W=0`, because its numerator has nonzero constant term `epsilon*a`; the
resulting eliminant `E` has `E(0)=n*a^2` and `[y^2]E=-n*t^2`, so degree at
least two. Every root is nonzero and yields an actual equilibrium. The
Jacobian similarity gives `E'(r)=2hk*r`, hence all roots are simple and
`E | (E'-2hk*y)`. The divisor has smaller degree, so it vanishes identically,
forcing `hk=-n*t^2`, impossible. The divisions and every equilibrium branch
are accounted for.

For the strengthened arbitrary-polynomial theorem, the analogous eliminant
`F` and determinant formula follow by substituting `x=-q/(2A)` only when
`A=a*y^n != 0`. At `a(0)!=0`, the nonzero constant term of `F` excludes zero
as a root. For nonconstant affine `a`, a root `r` of `a` cannot also have
`q(r)=0`: otherwise `y=r` is invariant and the tangential quadratic
derivation has no nonzero polynomial eigenfunction of nonzero eigenvalue;
both eigenfunctions would vanish there, contradicting the constant
Jacobian. Thus `F(r)=r*a'(r)*q(r)^2 != 0`. All zeros used in the determinant
argument are genuine equilibria, so `F` is squarefree and the divisibility
argument is valid globally.

For `a(0)=0`, the line restriction and the `beta=0` alternative are handled
without dividing by `beta`. In the `beta!=0` branch, similarity at the line
equilibrium forces its diagonal entries to be `{h,k}`. With weights
`wt(x)=-n`, `wt(y)=1`, the displayed degree shifts show every term beyond
`a'(0)y` strictly raises weight. The least-weight component of the required
`gamma` eigenfunction is `y^delta r(z)`, `z=xy^n`. To make the small arithmetic
step explicit: a monomial `x^i y^j` in this component would satisfy
`beta*i+gamma*j=gamma`, with `i,j>=0` integers. If `i>=1`, then
`beta*i<gamma` is necessary and `j=1-beta*i/gamma` must be integral. Since
`gcd(beta,gamma)=1`, this would force `gamma|i`, which makes
`beta*i>=2*gamma`, a contradiction. So `i=0,j=1`; the remaining polynomial
equation has top coefficient `-((n-1)N+2)` on a degree-`N` polynomial and
cannot vanish. This closes the polynomial-eigenfunction obstruction even
though the grading has negative `x` weight.

The nonconstant-affine calculation correctly separates `n>=3` from `n=2`.
For `n>=3`, the actual coefficient `f3` forces `a1^2=t^2`; the quadratic
coefficient is nonzero and the constant/leading comparisons imply negative
`hk`. For `n=2`, the proof does not use the invalid cubic coefficient: the
quadratic stratum yields `a1^2=18t^2/11`, `hk=-125t^2/22`; the linear stratum
uses `f2=0`, `a1^2=t^2/2`, and the root condition yields
`hk=-125t^2/24`. The constant stratum is excluded by `f1!=0`. For squarefree
`a` of degree `m>=2`, the argument is restricted to `3m<=n`, where the
nonzero `y^(3m)` coefficient contradicts `deg F<=m+2`; no extension to
repeated roots or larger `m` follows.

Combining the source strip with the field theorem gives
`deg_y U>=n+1`, and under the same-source common-leading-form contract
`ell=deg_y U+1>=q_chart+2`. In particular q=2 pure-beta `e=1` leaves
`ell>=4`. This is a necessary field-degree obstruction on an actually
admitted source chart; it neither bounds `deg_y P,Q` individually nor proves
that all hypothetical sources admit this chart.

## Rational-integral hostile control and exact residual

The hostile control in the earlier frontier survives. For
`a1=epsilon*(k+t)`, `a=a1*y`, `b=f=0`, and `z=xy^n`, direct differentiation
gives `V(z)=(n-1)*a1*z*(epsilon-z)`. Logarithmic differentiation verifies
that
`x^(k(n-1))*(epsilon-z)^(k(n+1)+2h)/y^(h(n-1))` is a nonconstant rational
first integral. For `n=2,3`, the recorded `y/(epsilon-z)^(2/(n-1))` is a
rational `k`-eigenfunction. It is not polynomial; for all `n` its expansion
has an infinite nonzero tail. The polynomial eigenfunction argument above
therefore remains necessary. This control defeats an inference that the
remaining fields have no rational first integrals; it is not a Keller pair
and does not refute the source theorem.

For the next strip, the complete family is
`H=f(y)+(a0+a1*y)G+(b0+b1*y)Z`, `deg f<=n+1`. The reviewed theorem excludes
it when `a0=0` (arbitrary `a1,b0,b1,f`) or when `a1=0` (including
`a0!=0`), and also treats the overlap; hence every affine `a` is excluded.
For q=2, the lower strip is exhausted and the remaining potential begins at
`deg_y H>=4`. In the quadratic-in-`x` representation below `2n`, unresolved
cases have `a(0)!=0`, `deg a>=2`; squarefree `a` with `3 deg(a)<=n` is further
excluded. Repeated roots need automatic eliminant factors accounted for,
and at `deg_y H>=2n` the additional intersection generators must be retained.
These statements provide no exclusion for arbitrary higher potentials and
do not imply Fermat or stable-curve form, chart coverage, mixed-beta or e>1
results, literal-ring integrality, or JC2.

The prescribed checker passes under the repository Nix development shell:
SymPy 1.14.0, 163 named exact identity/control checks. Its own scope statement
is correct: it corroborates identities and finite controls, not the universal
proof or source realization. The independent reasoning above is the basis of
this review.
