# No affine-plane fiber after any target shear b -> b-a*theta(c)

9 September 2026. Based on `itpplasma/jc2@532d4988afe112df2d4aa1777cd2807d844daac4`, cross-referenced with `itpplasma/dc2@429b98f71d3fbae7fccc7bc1795d8460319ec12e`.

**PROVED HERE, complete author argument; independent review and historical priority certification pending.** This is a new-to-this-wave, unbounded-degree exclusion of a nonlinear extraction mechanism on the fixed original three-variable control. It is neither a plane Keller counterexample nor a proof of unrestricted JC2.

## 1. Exact statement and what it excludes

Keep the ORIGINAL polynomial map T=(a,b,c) on A^3 with

    h=1+x*y,
    a=h^3*z+y^2*h*(4+3*x*y),
    b=y+3*x*h^2*z+3*x*y^2*(4+3*x*y),
    c=2*x-3*x^2*y-x^3*z.

The exact determinant is -2. The three points (0,0,-1/4), (1,-3/2,13/2) and (-1,3/2,13/2) have common image (-1/4,0,0). These identities are recomputed in the checker; the attribution and cubic field certificate remain in `control-normalization.md`.

For ANY polynomial theta in C[c] and ANY scalar d, define

    H_theta=b-a*theta(c),
    V_(theta,d)={H_theta=d} subset A^3.

**Theorem NS.** No irreducible component of V_(theta,d) is isomorphic to A^2. There is no degree bound on theta and no genericity restriction on its coefficients or on d. Reducible fibers and their individual components are included.

The target map (a,b,c) -> (a,b-a*theta(c),c) is a genuine polynomial automorphism, with inverse (a,H,c) -> (a,H+a*theta(c),c). Every target level H=d is therefore an actual affine plane. The theorem proves that its required source components are not affine planes, even after arbitrary polynomial coordinate identifications of those components.

It does not rule out a non-isomorphic dominant parametrization from A^2, or a different nonlinear target coordinate. Such a parametrization would need its own Keller and descent proof. No such map is constructed or assumed here.

This goes beyond DC2's affine FE theorem and the affine section proof in JC2 when theta is nonconstant. It is outside DC2's NC theorem as well: H is a PURE FUNCTION, of differential order zero, whereas NC's hypothesis is positive differential order. Constant theta overlaps the existing affine exclusion and is credited as such.

## 2. A literal graph decomposition of every fiber

Because H_theta is a target coordinate and JT is invertible everywhere, dH_theta never vanishes. Thus every V_(theta,d) is a smooth, reduced hypersurface of pure dimension two. Any distinct irreducible components are disjoint.

On x!=0 use the actual coordinate change

    t=y+1/x,      c=2*x-3*x^2*y-x^3*z.

It identifies that source chart with G_m,x times A^2_(c,t): set y=t-1/x and solve the last equation for z. The previously verified rational identities, or direct substitution, give

    b=2/x-3*c*t^2+4*t,
    a=-c*t^3+t^2+t/x.

Hence, for the ENTIRE arbitrary polynomial theta,

    H_theta=A(c,t)/x+B(c,t),
    A=2-t*theta(c),
    B=4*t-(3*c+theta(c))*t^2+c*theta(c)*t^3.             (NS1)

Over A!=0 and B!=d there is one graph point x=A/(d-B), with x!=0. Over A=0,B=d the fiber is G_m. Over a point where exactly one of A and B-d is zero there is no source point. This is an exact constructible decomposition, not a claim that the original nonproper map is a finite covering.

The original stratum x=0 is also retained. There

    a=z+4*y^2,       b=y,       c=0,
    H_theta=y-theta(0)*(z+4*y^2).

Its intersection with every fiber is A^1: if theta(0)!=0 solve uniquely for z in terms of y; otherwise y=d and z is free. Thus this stratum always has Euler characteristic one.

## 3. All zero levels: a nonconstant unit on EVERY component

On h=0, one has x!=0, a=0 and b=2/x. Therefore H_theta=2/x is never zero, for EVERY theta. Thus h is an everywhere nonzero regular function, and hence a unit, on V_(theta,0).

It remains essential to prove that h is nonconstant on each component, not merely on the whole fiber. Suppose a two-dimensional irreducible component has h=gamma, with gamma!=0.

If gamma!=1, it must be the entire irreducible cylinder xy=gamma-1 with free z: both it and the component have dimension two. On this cylinder x is invertible, t=gamma/x, and c is an independent coordinate in place of z. Formula (NS1) becomes

    H_theta=(2+4*gamma)/x-3*c*gamma^2/x^2
          +theta(c)*c*gamma^3/x^3
          -theta(c)*gamma*(gamma+1)/x^2.                (NS2)

If theta is nonconstant of degree n>=1, the degree-(n+1) coefficient in c is nonzero, so this cannot vanish identically. If theta is a constant K, the coefficient of c is gamma^2*(-3*x+K*gamma)/x^3, again not identically zero in x. This includes K=0.

If gamma=1, then xy=0 and the component must be one of the planes x=0 or y=0. Neither is contained in H_theta=0:

    H_theta|_(x=0)=y-theta(0)*(z+4*y^2),
    H_theta|_(y=0)=z*[3*x-theta(2*x-x^3*z)].              (NS3)

The first is visibly nonzero. For nonconstant theta the second varies nontrivially with z inside the bracket; for constant theta the term 3*x prevents its vanishing identically.

Thus h restricts to a nonconstant unit on every component of V_(theta,0). The only units in the coordinate ring of A^2 are the nonzero scalars. This proves Theorem NS at d=0, including the reducible theta(c)=c example.

## 4. Nonzero levels are irreducible

Assume d!=0. If theta is the zero polynomial, A=2 and has no zeros. Otherwise A=0 is the graph

    t=2/theta(c),    theta(c)!=0,

and its B-value is

    B|_(A=0)=4*(theta(c)-c)/theta(c)^2.                  (NS4)

This is never identically the nonzero constant d. If theta is nonconstant, the hypothetical identity

    d*theta(c)^2-4*theta(c)+4*c=0

has a nonzero highest coefficient of degree 2*deg(theta), a contradiction. If theta is a nonzero constant, the remaining c term is nonconstant. Consequently the intersection A=0,B=d is finite.

The graph over A*(B-d)!=0 is a nonempty irreducible open surface. All the exceptional fibers in the x!=0 chart lie over finitely many points and have dimension one. The missing x=0 stratum also has dimension one. Since V_(theta,d) is smooth and pure of dimension two, no other irreducible component can be supported on those strata. Thus V_(theta,d) is irreducible for d!=0.

## 5. The required Euler-characteristic inequality

We use compactly supported complex algebraic Euler characteristic, with chi(A^1)=chi(A^2)=1 and chi(G_m)=0. The decomposition in Section 2, with the finite intersection proved in Section 4, gives

    chi(V_(theta,d))
      =2-chi({A=0})-chi({B=d})+#({A=0,B=d}).             (NS5)

The G_m fibers contribute zero; the original x=0 stratum contributes one. Repeated factors in A or B-d do not affect these underlying constructible sets and are not assumptions of squarefreeness in the defining surface equation.

Here is the curve fact needed to control (NS5). If a reduced affine curve has a regular invertible function t which is nonconstant on EVERY irreducible component, then its Euler characteristic is at most zero. Indeed normalize each component and complete it to a smooth projective curve. The nonconstant unit has at least one zero and at least one pole in the removed set, so at least two points are removed. The Euler characteristic of each smooth affine normalization is therefore 2-2g-r<=0. Finite normalization identifications subtract the number of extra branches at singular points, and intersections between distinct components likewise only decrease the total Euler characteristic. This proves the assertion without a smoothness assumption on the original affine curve.

For C={B=d}, d!=0, the function t is a unit since B is divisible by t. Its restriction could be constant on an irreducible component only if the entire line t=t0, t0!=0, were a component. Substitution and division by t0 give exactly the polynomial identity

    (c*t0-1)*theta(c)=3*c-4/t0+d/t0^2.                 (NS6)

For nonconstant theta, the left side has degree at least two, so (NS6) is impossible. For constant theta=K!=0, it holds precisely when t0=3/K and d=3/K. For theta=0 it never holds. These are all exceptions, not a generic-coefficient argument.

## 6. Exhaustion of every nonzero level

If theta is nonconstant, let r>=1 be its number of distinct complex roots. Then {A=0} is A^1 minus those r points, with Euler characteristic 1-r. Section 5 gives chi(C)<=0. With N=#({A=0,B=d})>=0, equation (NS5) gives

    chi(V)=1+r-chi(C)+N >= 2.

Such an irreducible V cannot be A^2.

If theta=0, the curve B=d is explicitly G_m: t!=0 and c=(4*t-d)/(3*t^2). The set A=0 is empty, and (NS5) gives chi(V)=2, again excluding A^2.

If theta=K!=0 and d!=3/K, the set A=0 is an affine line and (NS4) gives exactly one intersection point with B=d. The function t is nonconstant on every component of C. Thus (NS5) gives chi(V)=2-chi(C)>=2.

Finally suppose theta=K!=0 and d=3/K. The polynomial

    h-3*x/K

is an everywhere nonzero function on V. At x=0 it equals one. At x!=0, its vanishing would mean t=3/K. But then A=-1 and B=3/K=d in (NS1), forcing H_theta=d-1/x!=d. This is impossible.

This unit is nonconstant. On the dense graph from Section 2 its expression is

    A(t-3/K)/(d-B).

The numerator is a nonzero function of t, whereas the denominator has a genuinely nonzero c coefficient t^2*(3-K*t). Cancelling the common factor t-3/K still leaves a nonzero c coefficient. Thus the ratio is not constant in C(c,t), the function field of V. Scalar units on A^2 exclude this last case. The proof of Theorem NS is complete.

## 7. Scope, controls and cross-reference

The zero-level unit argument and the nonzero-level graph/Euler argument cover all degrees and all parameters of theta. Finite tests in `research/check_cubic_shear_bridge.py` only regress the identities and selected factorizations. The universal reduction is the proof above, not an extrapolation from those tests.

This addresses a literal original source: no hypersurface has been replaced by its localization, its normalization, or a dominant parametrization. The target shear and its inverse are polynomial. The first failed implication in an extraction using this family is now proved to be the required identification of a source-fiber component with A^2. Nothing here excludes all nonlinear target automorphisms or proves that an arbitrary finite normal surface cannot support a Keller map.

The affine subset of this result overlaps `docs/all-affine-target-sections.md` and DC2's FE theorem. The nonconstant-theta family is outside their affine hypotheses. It is also outside DC2's positive-differential-order NC theorem; the present proof neither imports NC under an order-zero input nor claims the stronger FE nonembedding statement in the Euler-characteristic cases. See `hc4-dc2-frontier-transfer.md` for the exact refreshed repository pins.

Imported inputs: the original three-variable formula and field-coordinate identities, the polynomial Jacobian submersion criterion, scalar units on A^2, and additivity and normalization formulas for Euler characteristic of affine complex curves. All uses of these facts, including irreducibility and exceptional levels, are spelled out. The original control is attributed in the base repository to Gao, arXiv:2608.00222; its literal determinant and collisions are checked independently here. No whole-preprint correctness, independent mathematical review, or historical first-presentation claim is inferred.
