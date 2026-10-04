# First derivatives survive the Gaussian measure; second derivatives need not

2026-10-04. One bounded proof attempt. Author result; independent review is
separate. No JC2 solution, mathematical promotion, or priority claim.
Initial read: `9dda591848129a3715b90f4317cff5d7e10c0867`.
Integration read: `2ae79f08ea405fe662aca4b76b836760eee423f3`.

The proposed contradiction was analytic: a Keller map pulls the Euclidean
metric back to a flat metric with positive Gaussian weighted curvature.
Multiple retained sheets yield small Rayleigh quotients. A global Gaussian
Poincare inequality would contradict them. The calculation below proves a
universal first-order regularity theorem but locates a genuine second-order
boundary obstruction to that inequality's proposed proof.

## Exact source, measure, and derivatives

Fix `S=C[x,y]`, `P,Q in S`, `J(P,Q)=kappa != 0`, and `F=(P,Q)`.
Let `R=C[P,Q]`, `K=Frac(R)`, `L=Frac(S)`, `mu=[L:K]`, and `A` be the
integral closure of `R` in `L`. Use the actual open immersion
`X=Spec(S) -> Y=Spec(A)` and finite map `pi:Y -> C^2`.

The commuting source derivations are

    D_P=(Q_y*partial_x-Q_x*partial_y)/kappa,
    D_Q=(-P_y*partial_x+P_x*partial_y)/kappa.

They are polynomial operators on the ORIGINAL source. For `c in C^2`
and `lambda>0`, put `rho=exp(-lambda*|F-c|^2)` and

    ||h||_(lambda,c)^2 = integral_X |h|^2*rho*dV.

No integral is declared finite merely because `h` is polynomial.
Let `g=F^*g_Euclidean`, a positive flat real metric on all of `X`.
Its volume is `dV_g=|kappa|^2*dV`; for holomorphic `h`,

    |grad_g h|^2=2*(|D_P h|^2+|D_Q h|^2).

Real and imaginary parts are summed in this complex gradient norm.
The mass is `mu*pi^2/(|kappa|^2*lambda^2)` by change of variables.
The finite positive carrier from the preceding Gaussian packet is

    M={h in S: integral_(F^-1(C)) |h|^2*dV < infinity
                  for every compact target set C}.

## Universal theorem and exact limitation

**Theorem.** For every actual polynomial Keller pair above:

1. For EVERY `f in A`, both `D_P f` and `D_Q f` belong to `M`, and
   `||f||_(lambda,c)`, `||D_P f||_(lambda,c)`, and `||D_Q f||_(lambda,c)`
   are finite for EVERY `lambda>0` and EVERY center `c`.
2. If a missing prime of the SAME finite normalization has normal index
   `e>1`, there exist `f in A` and `j in {P,Q}` such that

       ||D_j^2 f||_(lambda,c)=infinity

   for EVERY `lambda>0` and EVERY `c`. The first-order conclusions in
   part 1 still hold for that `f`.
3. If `mu>1`, such a missing ramified prime exists, so part 2 applies.

Thus the new first-order inclusion is

    D_P(A)+D_Q(A) subset M.

The preceding packet proves `M` finite over `R` and `M subset A^vee`.
No stability of `A` or `M` under derivations follows. In particular, the
first-order theorem does not justify a second-order integration by parts.

## Proof of first-order regularity at every target point

Let `f in A`. The characteristic polynomial of multiplication by `f`
on `L/K` is monic of degree `mu` with coefficients in `R`: its
coefficients lie in `K`, are integral over `R`, and `R` is normal.
Its roots, with multiplicities, are the values on the generic sheets.
Define on the ENTIRE target

    H_f(w)=sum_(roots of that polynomial at w) |root|^2.

Continuity of polynomial roots as a multiset makes `H_f` continuous.
The monic root bound gives `H_f(w)<=C*(1+|w|)^D`. Outside an algebraic
exceptional set the roots are holomorphic sheet functions, so `H_f` is
plurisubharmonic there. It remains plurisubharmonic everywhere: on a
complex line not contained in the exceptional set, bounded subharmonic
functions extend across its isolated points; continuity supplies that
extension. Lines contained in the exceptional set are obtained as
limits of parallel generic lines, and the submean inequality passes
to the limit by continuity. Consequently `Delta H_f` is a positive
locally finite distributional measure on real four-dimensional target.

On the finite-etale target open, with inverse sheet functions `f_i`,

    Delta H_f=4*sum_i (|partial_p f_i|^2+|partial_q f_i|^2).

The exceptional set and its source inverse image have Lebesgue measure
zero. Change of variables on local inverse charts therefore gives, for
nonnegative target weights `b`,

    integral_X b(F)*(|D_P f|^2+|D_Q f|^2)*dV
      <= (1/(4*|kappa|^2))*integral b(w)*d(Delta H_f).    (1)

The inequality allows any measure on the exceptional set; none is silently
discarded. Local finiteness immediately proves membership in `M`.

For `b=exp(-lambda*|w-c|^2)`, take smooth cutoffs `chi_R` equal to one
on the radius-`R` ball and zero outside the radius-`2R` ball, with
first and second derivatives bounded by `C/R` and `C/R^2`. Positivity,
distributional integration by parts, and polynomial growth give

    integral chi_R*b*d(Delta H_f)=integral H_f*Delta(chi_R*b)*dV.

The absolute values of the right sides are uniformly bounded in `R`;
Gaussian decay controls both the interior polynomial and the annular
cutoff terms. Fatou's lemma makes `integral b*d(Delta H_f)` finite.
Equation (1) proves the derivative claims, including singular closed
points. The same monic bound and mass formula prove `||f||<infinity`.

## Proof of second-order divergence on the actual polynomial source

Let `E` be a missing prime of normal index `e>1`. The DVR `A_E` has
a uniformizer `a/b`, with `a,b in A` and `b not in E`. Thus `a in A`
has valuation one at `E`; choose `f=a`.

At a general smooth point of this prime and its target image, choose
analytic coordinates with

    pi(t,z)=(u,v)=(t^e,z),   f=t*b_0(t,z), b_0(0,z)!=0.

Every neighborhood with `t!=0` here lies in the ORIGINAL source after
shrinking away the other missing and exceptional sets. Its volume
density is comparable to `|t|^(2e-2)*dV_(t,z)` by the Keller identity.
At least one of the two fixed target directions `partial_p,partial_q`
is transverse to `u=0` on a smaller patch. Choose that direction `j`.
The leading term of its second derivative is a nonzero unit times

    partial_u^2 f=(1/e)*(1/e-1)*b_0(0,z)*t^(1-2e)+higher terms.

Target-coordinate change coefficients are analytic; their derivatives
and tangential terms have smaller pole order, so cannot cancel it.
The target and Gaussian factor remain bounded above and below locally.
Hence the squared norm contains a positive radial integral comparable to

    integral_0^epsilon r^(1-2e) dr=infinity.

Because `A subset S` and `D_j(S) subset S`, both `f` and `D_j^2 f`
are genuine source polynomials, despite this divergent integral.

Finally, if all height-one indices of `pi` were one, characteristic-zero
residue extensions would be separable and the map would be unramified
at every height-one point. Purity of the branch locus makes the finite
map from the normal surface to the regular plane etale everywhere.
Its connected analytification is then a finite covering of simply
connected `C^2`, so `mu=1`. Contraposition gives a ramified prime when
`mu>1`. It is missing because the original source map is etale.

## Following the proposed contradiction to its first gap

The weighted Ricci tensor for `g` and potential `lambda*|F-c|^2`
is pointwise `2*lambda*g`: `g` is locally Euclidean in target coordinates.
The hoped-for global inequality was

    integral |grad_g h|^2 dnu >= 2*lambda*Var_nu(h),     (2)

where `dnu` is the normalized Gaussian measure.

If `mu>1`, (2) fails for actual-source compactly supported test functions
at large `lambda`. Choose a center `c` and a target ball `B_R(c)` whose
closure misses the nonproper set. Its source preimage consists of `mu`
inverse balls. Choose a smooth target bump `chi`, one on `B_r(c)` and
supported inside `B_R(c)`, where `0<r<R`. On each inverse ball place
one copy `h_i=chi(F)` and extend it by zero. These are smooth COMPACT
source functions. Their Gaussian means, squared norms, and energies are
equal, and their supports are disjoint. For coefficients with `sum a_i=0`,
`h=sum a_i*h_i` has mean zero. As `lambda->infinity`, its squared norm
is bounded below by a positive constant times `sum |a_i|^2/mu`, whereas

    integral |grad_g h|^2 dnu
       <= C*lambda^2*exp(-lambda*r^2)*sum |a_i|^2/mu.

The estimate uses the mass formula and that all bump gradients occur
outside `B_r`; no bound on source-coordinate growth is used. Thus a
`mu-1` dimensional space of trial functions has exponentially small
Rayleigh quotients. No existence of discrete eigenvalues is asserted.

For compact test functions the local integrated Bochner identity itself
is valid. The unsupported bridge is extending its second-order control
to the global operator domain to deduce (2). A form core does not thereby
become an operator core. Part 1 of the theorem supplies finite scalar
and first-order energy, while parts 2-3 exhibit divergent second-order
energy on polynomials of the hypothetical original source.

## Exact hostile control: conservative scalar theory is insufficient

For an integer `e>=2`, use the explicitly WEAKENED source

    X'=C*_z times C_t,
    p=z^e,  q=t/(e*z^(e-1)),  J_(z,t)(p,q)=1.

Its finite normalization is `C[z,q]` over `C[p,q]`. Both output
functions are regular on `X'`, but the second is not polynomial on the
whole plane; `z` is a nonconstant source unit. All sheets over `p=0`
are missing. Thus this is not an actual plane Keller counterexample.

In coordinates `(z,q)`, the pulled-back metric and volume are

    g=e^2*|z|^(2e-2)*|dz|^2+|dq|^2,
    dV_g=e^2*|z|^(2e-2)*dV_(z,q)=dV_(z,t).

It is flat and has weighted Ricci tensor `2*lambda*g` for potential
`lambda*(|z|^(2e)+|q|^2)`. Its Gaussian mass is `e*pi^2/lambda^2`.
Its missing end has zero scalar Dirichlet capacity. Indeed with
`r=|p|`, a cutoff rising from zero at `r=epsilon^2` to one at
`r=epsilon` with derivative `1/(r*log(1/epsilon))` has energy
`O(1/log(1/epsilon))`. Standard Gaussian cutoffs at infinity finish a
sequence of compact source functions converging to one in form norm.
Smooth approximations of the logarithmic cutoffs have the same bounds.

Consequently the constant belongs to the closed scalar Dirichlet form
with zero energy. If `A_F` is its nonnegative Friedrichs operator,
`A_F(1)=0`, so its semigroup preserves one. This is conservativeness in
the precise scalar semigroup sense, not a claim about deterministic flow.

Nevertheless `h=Re(z)` has mean zero and the exact Rayleigh quotient

    integral |grad_g h|^2 dnu / integral h^2 dnu
          = 2*lambda/e < 2*lambda.                    (3)

For clarity, with the normalized measure,

    E(|z|^2)=lambda^(-1/e)*Gamma(1+1/e),
    E(|grad_g z|^2)=(2/e^2)*lambda^(1-1/e)*Gamma(1/e).

The gamma recurrence proves (3); real-part factors cancel. Logarithmic
cutoffs also approximate `z` in form norm, since its extra cutoff energy
is `O(epsilon^(2/e)/log(1/epsilon))`. Its Hessian norm diverges:
in local flat `p` coordinates, the nonzero second derivative of
`p^(1/e)` gives a radial integral `integral r^(2/e-3) dr` at zero.
Equivalently,

    D_p(z)=1/(e*z^(e-1)),
    D_p^2(z)=(1-e)/(e^2*z^(2e-1)).

This falsifies the inference from positive local curvature, finite
Gaussian mass, finite first-order energy, and scalar conservativeness
to the global Gaussian gap (2). The omitted end has finite metric
distance; zero scalar capacity did not remove its second-order defect.
For `e=1`, the second derivative vanishes and the same quotient is
`2*lambda`, an unramified positive control.

The loss of every sheet over one target divisor is not essential to this
no-go. A stronger control is `p=z^3-3z`, `q=t/(3z^2-3)` on
`(C minus {1,-1}) times C`. Its Jacobian is one, its normalization is
`C[z,q]`, and it is surjective: each critical value has a double missing
root and a simple retained root `z=2` or `z=-2`. Every other value has
unramified roots. The same logarithmic cutoffs give scalar
conservativeness. At center zero its three inverse balls give the small
Rayleigh quotients proved above, violating (2) for large `lambda`.
Its source still has nonconstant units and its second output is not a
polynomial on the whole plane. The underlying cubic cover is already in
`research/jobs/B0/sol-global-dmodule-20261002/worker2.md`, Section 4;
here its critical source divisors are removed and its volume is corrected.

## Outcome, verification, and provenance

The new all-source statement is first-order Gaussian regularity of
EVERY element of `A`, including closed singular target points, together
with its sharp failure at second order in a hypothetical counterexample.
This combines positive integration with the actual normalization and
polynomial Keller derivations. It is stronger than a generic-DVR estimate;
it does not make `A=S`, `A=R`, or any derivation-stable finite lattice.

The attempted curvature proof stops at its domain-extension bridge.
Conservativeness cannot repair that bridge by itself. A genuinely new
restriction imposed by the whole polynomial plane would still be needed
to control the second-order boundary or force degree one. Neither an
unrestricted inverse nor either inverse composition was constructed.

`verify.py` checks 96 exact identities: hostile-control Jacobians and frames,
Gaussian radial formulas, four sampled derivative orders, three degree
choices from an all-degree automorphism family, and a mutated derivative.
It does not replace the distributional and universal proofs above.

The prior positive-moment packet is
`research/experiments/source-first/gaussian-moment-integrality-20261004/result.md`.
The generic-connection no-go already warned that `D_P(A) subset A`
does not follow; the new conclusion is the weaker, globally proved
`D_P(A)+D_Q(A) subset M`. Searches for Gaussian spectral gaps, Brownian
motion, Dirichlet forms and Sobolev regularity found no earlier version
of this theorem in the retrieved reservoir. No exhaustive priority audit
is claimed. The conical control is elementary, not a new geometric example.

The integration pull supplied
`research/experiments/source-first/full-normalizer-moment-control-20261004/result.md`.
Its whole-plane, full-normalization control has nonconstant Jacobian and
retained critical curves. The present theorem uses the pointwise Keller
identity to identify source Lebesgue measure with pulled-back metric volume;
its first-order conclusion is not transferred to that different measure.

Purity was checked at the full hypotheses of [Stacks Lemma 58.21.4,
tag 0BMB](https://stacks.math.columbia.edu/tag/0BMB): normal source,
regular target, finite equal-dimensional morphism, and unramified
height-one specializations. No surface-boundary classification is used.
An external search on weighted curvature and conical metrics supplied
no theorem used in this argument; the countercontrol is calculated here.
