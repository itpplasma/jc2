# Independent audit: original-source delay-one slope barrier

26 September 2026. Audit at `origin/main` `075839cf83adaedef6a47540453b9ad72e1af460`.

## Disposition

**PASS WITH SCOPE, conditional on the stated original-source delay-one
hypotheses.** I found no failed implication in the Euler compression, the
degree-at-most-five slope exclusions, the actual-chart coefficient bound, or
the equality descent. This is an independent mathematical audit, not the
required fresh Luna review and not a promotion. It gives no exclusion for
higher source delay and no unrestricted q=2/q=3 or W16 conclusion.

## Reconstruction

For the same source pair, the field numerators
`N_U=hP Q_y-kQ P_y`, `N_Z=kQ P_x-hP Q_x` satisfy
`V(P)=hP`, `V(Q)=kQ`, `V(W)=hkW` after dividing by `kappa`; their
divergence is `h+k`. The full identity
`Q^(h-1)N_U=P W_y-kW P_y` and the nonzero leading coefficient
`w-kp=-D` give `U=a(x)y+b(x)`, with `a` nonzero and
`Z=-a'y^2/2+(h+k-b')y+c`. The leading equation for P gives
`2a r'=d a'r`, hence `r^2=C a^d`. The next y-coefficient equation for a
degree-M eigenfunction is
`a f'+a'f/2=M?` in normalized form precisely
`a f'+(a'/2)f = weight-M*(tau-b'+ba'/(2a))`.
Subtracting the W and P equations with their actual source degrees yields
`2aH'+a'H=2D/(dw)`, a nonzero constant. This is the rational ODE used in
the exclusions; no polynomiality of H is assumed.

A simple root of a forces even d=2m and the exact local orders
`mh,mk,mL+1`; the local-unit powers cancel in lambda. These are the complete
same-pair arrays of the cited simple-root result. Its independent Newton
audit covers arbitrary local units and both fibre alternatives, so the
adapter is in original source coordinates and valid here. At a double root,
the Laurent-order cases `j<=-2`, `j=-1`, and `j>=0` in the ODE give,
respectively, a pole, a vanishing constant term, or a zero at the root. A
quadratic a has the same three-case contradiction at infinity. Thus degree 2
and multiplicities 1 or 2 are excluded.

For constant a, the shear `v=y+b/a` gives
`V=a partial_x+(tau*v+C(x))partial_v`. At each equilibrium the invertible
Jacobian of the same P,Q conjugates the linearization to eigenvalues h,k.
Thus every root of C is simple and satisfies `-a C'=hk`. A nonconstant C
divides `C'+hk/a`, forcing degree one; C=0 gives an equilibrium line. A
nonzero constant C conjugates the field to a translation plus a positive
Euler field, which has no polynomial eigenfunction of weight strictly between
0 and tau. For linear C the diagonal weights are h,k; coprimality and
`h,k>=2` make the weight-h and weight-k eigenfunctions linear, contradicting
the assumed source y-degrees `dh,dk>=2`. This covers an empty equilibrium
scheme without assuming a root exists.

For pure powers `a=alpha*x^m`, m=3,4,5, the legal polynomial shear reduces
b to degree <m without changing the same pair, its Jacobian, or y-degrees.
The equilibrium determinant gives the stated polynomial F and the exhaustive
N0/N1/N2 strata when `b(0)!=0`; with `b(0)=0`, the invariant-line eigenvalue
alternatives and `G(0)<0` rule out degree(F)>2. The coefficient of x^m
forces `b_(m-1)=0`. For m=3,4 this then gives c=0 and reduces to linear b;
the signs in N0/N1/N2 eliminate `b(0)!=0`, and polynomial termination of
the remaining Euler eigenfunction gives the contradiction.

For m=5 I checked the high coefficient equations
`c=-B3^2/(2 alpha)`, `B3(B1+tau)+B2^2/2=0`, and
`2B3B0+B2(2B1+tau)=0`, followed by the N0/N1/N2 split. In N2 the
exceptional branch really has `f2=-31 tau^2/32`; matching
`f2=-hk/2` would require `hk/tau^2=31/16`, impossible because
`hk/(h+k)^2<=1/4`. The N1 normalization yields either z=0,-2/3 or the
quadratic `15z^2+20z+6=0`; its discriminant is 40, so z is real, whereas
the spectral equation requires `(4z+1)^2=-(5/2)hk/tau^2<0`. The exceptional
ratio is retained and correctly excluded. Consequently every degree <=5
case is covered: remaining degrees 3,4,5 with no simple/double root are pure
powers; degrees 0,1 are covered by the constant/simple-root cases.

For an admitted actual chart `x=u^-q`, `y=u^(q+e)(chi-beta(1/u))`,
polynomiality of the chi coefficient of the lifted original-source field
forces `q deg(a)<=2(q+e)`. Combined with `deg(a)>=6`, this gives `e>=2q`
for every beta. At equality, degree(a)=6. In the constant chart coefficient,
each nonzero beta exponent outside residue class 0 mod q produces a
noncancellable term of degree above 6q, since b contributes only class 0;
thus beta=beta0(w^q). Full deck invariance then puts both unchanged outputs
in C[u^q,chi] and gives the actual source coordinate v=u^q with
`J_(v,chi)=-kappa*v`. The source shear removes the cubic part of beta0 and
preserves source y-degrees and the same W-degree. The closed polynomial form
`P dQ-kappa*x dy` has a polynomial primitive; its restriction to chi=0
forces b2=0 by the residue of x dy. If b1 also vanished, both outputs would
be constant on the source line, contradicting the nonzero Jacobian. Scaling
therefore gives exactly the selected q_chart=1,n=3,beta=x chart while
retaining the same source degrees.

## Equality consumers and scope

I inspected both [6] consumers: the selected-sextic source-field
classification is independently reviewed PASS WITH SCOPE, and the normalized
weight-2/3 polynomial-eigenpair exclusion is independently reviewed PASS.
Their conjunction rules out the descended [6] profile conditional on the
selected source hypotheses. I also inspected the [3,3] all-weight
two-cubic result and freeze. Its independent review is PASS WITH SCOPE and
explicitly repairs the affine fibre-scaling notation; the conclusion remains
conditional on actual selected-chart admission. Thus equality is conditionally
excluded after these scoped inputs, yielding `e>2q` only when their exact
hypotheses are met. Neither consumer supplies universal chart admission.

The required checker passes 110 named exact checks with SymPy 1.14.0 under
`uv run --with sympy`; system `python3` alone lacks SymPy. These checks
calibrate identities and controls, not the proof's universal steps. The
decisive source arguments above were separately reconstructed.

## Frozen inputs

- Barrier: SHA-256 `19f8fa85d205468e40b18ee82b23f7064790aadc9a16ff81dc53e9a955a984ed`.
- Checker: SHA-256 `0cebd25c4a7f336b308177509a99313775ab26ca5497e4221321270f373c8d39`.
- Selected-sextic classification: SHA-256 `25d4eb6205969248618054db52b59e0fac3a8ae96b777a694b8c3713293316e1`.
- Normalized eigenpair review: SHA-256 `5b5b6286274bb8d59f5813ab76c7bb02e81957447ccf197ebcb6d9a93bb82b15`.
- Two-cubic review: SHA-256 `07199de016c6349d727ea15ed5c5696097cad20df36310bd429e7ebd38a7b1e0`; freeze SHA-256 `78cf37667bddb7200d274d3959671ff88562c174e41a3351d9be87c7c961da67`.

**Non-claims:** no higher-delay exclusion; no proof every source has a simple
root or degree-six equality shape; no full q=2/q=3 exclusion; no universal
source-chart admission, literal-ring integrality, W16, or JC2 conclusion.
