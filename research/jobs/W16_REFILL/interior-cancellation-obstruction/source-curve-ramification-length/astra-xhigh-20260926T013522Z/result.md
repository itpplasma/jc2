# Generic source lines separate denominator zeros from conductor

26 September 2026. **AUTHOR-LEVEL; independent review required.**
Consumer: `W16_SCOPE_ASSEMBLY`. Result: genuine narrowing and a scoped
no-go for charging the forced interior denominator zeros to curve
ramification or conductor length. No source exclusion is claimed.

## Exact carrier and new delta

Fix the same hypothetical polynomial Keller map `F=(P,Q):X=A² -> Z=A²`,
`S=C[x,y]`, `R=C[P,Q]`, `J(P,Q)=kappa != 0`, and the actual finite
normalization `R subset A subset S`, `X open in Y=Spec(A)`. Retain **all**
missing primes `M_i`, their actual indices, and the source field `Frac(S)`.
Fix once and for all the boundary generating list and its reviewed nonzero
common denominator `D_b in A subset S`. No list or source is replaced below.
In the nonempty-boundary carrier the reviewed ramification argument makes
`D_b` nonconstant.

For a Zariski-generic actual affine source line `ell`, set
`d_ell=D_b|ell`. Let `Gamma=F(ell)` with its reduced structure and let
`c_ell C[t]` be the conductor of `C[Gamma] subset C[t]`, extended to its
normalization `ell=A¹`. Then

```text
ell is closed in Y and ell intersects no M_i;
length Omega_(C[t]/C[Gamma]) = 0;
gcd(d_ell,c_ell) = 1.                                      (1)
```

In particular, every zero of `d_ell`, with its full multiplicity, lies over
a **smooth** point of `Gamma`. Its ramification and conductor contributions
are both exactly zero. This applies to any fixed source divisor, not just
`D_b`, and is uniform in all chart profiles `q_i,e_i,beta_i`.

The normalization/degree-one part is already proved for the retained line
in the reviewed coordinate-norm packet; its argument applies to every
source line. Repeating that part alone would be dominated work. The new
implication is the generic disjointness in (1), together with the exact
residual-pullback expression for the remaining conductor below.

## Proof of (1), including the genericity quantifier

Every source line has nonconstant image and is closed in `Y`. For example,
the restriction algebra `B=im(A -> C[t])` contains a nonconstant polynomial
`b(t)`, since the map into `Y` is injective. The ring `C[t]` is finite over
`C[b(t)]`, hence finite over `B`. Thus the locally closed immersion
`ell -> Y` is finite, and is a closed immersion. In particular, no missing
boundary point appears when this line is closed in the affine normalizer.

Write its parametrization as `(p(t),q(t))`. The invertible source Jacobian
implies `(p'(t),q'(t)) != (0,0)` at every `t`, equivalently
`gcd(p',q')=1`. At least one coordinate is nonconstant, so
`ell -> Gamma` is finite. Its lift to the smooth normalization of `Gamma`
is finite and unramified: a zero tangent map there would force both displayed
derivatives to vanish. It is therefore finite etale. Multiplicativity of
compactly supported Euler characteristic gives
`1 = degree * chi_c(normalization(Gamma))`, so its degree is one. This is
the reviewed retained-line argument, without its special choice of line.
Thus `ell` itself is the normalization. Also
`Omega_(C[t]/C[Gamma]) = C[t]dt/(p'dt,q'dt) = 0` directly.
Every local branch of `Gamma` is smooth, although distinct branches may
meet or be tangent.

Now let `C=V_X(D_b)_red`. The map `F` is etale, hence quasi-finite. Form

```text
E_C = { (a,b) in C x X : F(a)=F(b), a != b }.
```

Projection to `C` is quasi-finite, so `dim E_C <= 1`. The map sending an
ordered pair of distinct affine points to its joining line is regular into
the two-dimensional variety of affine lines. The closure of its image has
dimension at most one. Choose `ell` outside that closure. If `a in ell cap C`
had the same image as a distinct `b in ell`, their joining line would be
`ell`, a contradiction. Hence the fiber of `ell -> Gamma` over `F(a)`
contains exactly one point. Its one branch is smooth by immersion; thus
`Gamma` is smooth at `F(a)` and its conductor is a unit there.

Intersect this nonempty open set of lines with the usual open set having
`D_b|ell != 0` and full degree `deg(D_b)`. This proves the asserted single
Zariski-open genericity statement and coprimality, including repeated factors
of `D_b`. No injectivity away from `V(D_b)` is inferred.

## Exact conductor object on the same source

Choose affine linear coordinates `(s,t)` with `ell=(s=0)`. This only
re-expresses the same source and outputs; put
`kappa_ell=J_(s,t)(P,Q) in C*`. Let `phi(U,V)` be a reduced irreducible
equation of `Gamma`. Its source pullback factors as

```text
phi(P,Q) = s H(s,t),          s does not divide H.           (2)
```

The factor `s` has multiplicity one because the map is etale and `Gamma`
is smooth at its generic point. On the line, differentiation gives
`phi_U(p,q)p' + phi_V(p,q)q'=0`. Since `p',q'` are coprime, there is a
nonzero polynomial `c(t)` such that

```text
phi_U(p,q)=c(t)q'(t),    phi_V(p,q)=-c(t)p'(t),
H(0,t)=kappa_ell*c(t).                                      (3)
```

The ideal `(c)` is exactly the extended conductor. Here is a local proof
that retains collisions and contact multiplicities. At a finite image point
write the completed reduced plane equation as a unit times
`f_1 ... f_r`, with all branches `f_j=0` smooth. In the normalization,
a vector supported only on branch `j` belongs to the curve ring precisely
when its component is divisible by
`(product_(k != j) f_k)|_(f_j=0)`. Indeed, vanishing on all the other
branches means divisibility by their product in `C[[U,V]]`, a UFD. Those
component ideals are exactly the conductor. Under the etale local source
to target isomorphism at the point of `ell` on branch `j`, the same product
is `H|ell`, up to a unit. Therefore

```text
(c_ell)=(c)=(H(0,t)),
ord_(t_j)(c_ell)=sum_(k != j) I(f_j,f_k),
length C[t]/(c_ell)=2 sum_(z in Gamma) delta_z(Gamma).         (4)
```

The last equality follows also by successively adjoining smooth branches:
the normalization defect increases by their intersection length. Each
unordered branch pair contributes once to `delta_z`, and once on each of
its two branches to conductor length. Coincident images are therefore
aggregated, not counted as additional ramification.

## All lengths and endpoints retained

For a generic line the exact affine lengths are therefore:

| Object on `ell` | Length / contribution |
| --- | --- |
| Zero scheme of `D_b|ell` | `deg(D_b)>0` |
| Relative ramification of `ell -> Gamma` | `0` |
| Actual missing-boundary different restricted along `ell -> Y` | `0` |
| Conductor supported at zeros of `D_b|ell` | `0` |
| Entire affine conductor | `deg_t H(0,t)=2 delta_aff(Gamma)` |

Boundary ramification over a target point of `Gamma` occurs on other
points/sheets of `Y`; it is not ramification of `ell`. This remains so when
several missing primes have coincident images. The statement does not
remove them from the full normalization or its discriminant.

The projective normalization of `Gamma` is `P¹` with exactly one point
above target infinity. Put `n=max(deg p,deg q)`; birationality makes `n`
the degree of the projective plane image. Its normalization exact sequence
and plane arithmetic genus give

```text
deg_t H(0,t) = 2 delta_aff
             = (n-1)(n-2) - 2 delta_infinity.               (5)
```

Here `delta_infinity` is the normalization defect at that one projective
image point. It includes every singularity contribution there; no smooth
infinity assumption is made. Equation (5) is an identity, not a new upper
bound on `D_b`, image degree, or allowed infinity behavior. There is no
missing genus hypothesis: genus zero is already forced. The absent input
would have to constrain residual contact or the infinity defect using the
**full same polynomial pair**.

The complete reviewed numerator identities remain valid. Writing
`N_(alpha,epsilon)=D_b delta_epsilon(g_alpha) in A`, their line restrictions
are exactly

```text
N_(alpha,epsilon)|ell = d_ell * (delta_epsilon(g_alpha)|ell).
```

The second factor is a polynomial because the original source is Keller.
Thus its vanishing length is at least that of `d_ell`; this is regular
cancellation at smooth image points, not a positive ramification/conductor
charge. No target-infinity estimate for these numerators has been proved.

## Hostile controls and bounded oracle

The reviewed scalar target-infinity ledger and boundary-class control are
not contradicted: (1) supplies new incidence information, not an inequality
in their scalar orders. The reviewed three-jet control already warns that
source-line immersion need not give injectivity. Our theorem retains that
distinction; only the finitely many denominator-zero points are separated.

An all-`m>=1` line control makes the remaining conductor explicit:

```text
p=t², q=t^(2m+1)-t,
phi(U,V)=V²-U(U^m-1)²,
c_ell=1-t^(2m),      D_test|ell=t.
```

Its image has `m` ordinary nodes, pairing the `2m` roots of `t^(2m)=1`
by `t <-> -t`; all its branches are immersed. The denominator-test zero
`t=0` is a smooth image point, disjoint from its conductor of length `2m`.
These statements follow for every `m` from the displayed formulas. Even
the source-line Jacobian can be made exactly one by the same polynomial pair

```text
P=t²-s,
Q=t^(2m+1)-t-((2m+1)/2)*s*t^(2m-1),
J_(s,t)=1+((2m+1)(2m-1)/2)*s*t^(2m-2).
```

**This is not a Keller source**: the full Jacobian is nonconstant.
`D_test` is an arbitrary divisor for the curve control, not a constructed
boundary denominator. It only falsifies a conductor bound from immersion,
line-J, and denominator-zero counts alone. It supplies neither chart
admission nor a compatible full array. Replacing `D_test|ell` by
`t^(2m)-1` shows why the generic-line qualification cannot be deleted.

`verify_curve_control.py` uses exact rational arithmetic, independent
resultant elimination, derivative ideals, and the collision equation for
`m=1,2,3,5`. All pass. It also checks a genuine Keller shear with an arbitrary
test divisor, and a deliberately nonimmersive double parametrization
`(t²,t⁴)`, whose image is smooth but whose normalization map has degree two
and ramification length one. These finite computations test the stated
oracles only; the proof of (1)--(4) is uniform and independent of them.
Run: `timeout 120 python3 verify_curve_control.py` from this directory.

## First gap, surviving suffix, and next action

**First unsupported bridge:** a positive conductor or ramification
contribution cannot be charged to the zeros of `D_b|ell`. For generic lines
that contribution is identically zero. This does not assert that the entire
conductor vanishes or that no global relation between the two lengths exists. Consequently an upper/lower comparison charging those zeros to these
lengths cannot be the missing W16 obstruction.

**Surviving conditional suffix:** forcing `H(0,t)` to be a nonzero constant
on even one actual source line makes its conductor trivial. Since every
branch is smooth, this is equivalent to injectivity of the restriction to
that line. That is the exact input of the project's reviewed injective-line
consumer; all its global Keller hypotheses must still be kept. Nothing
here produces this constant residual restriction.

**Strongest next discriminator:** study the actual residual incidence
`V(H) cap ell`, or equivalently the secant map from
`(X x_Z X) minus diagonal` to the variety of affine source lines. Prove from
the full same-pair equations that some line is outside its image. The fixed
`D_b` slice of that incidence is already at most one-dimensional and is
avoided generically; the unrestricted incidence can be two-dimensional,
which is the precise remaining gap. No dominance or surjectivity is assumed.
This changes the next action from denominator/genus length budgets to
same-source residual-contact exclusion. The proof and object transfer to
all admitted `q,e,beta` profiles without substituting a Kummer field or
mixing unrelated sources. No shared state, commits, or pushes were made.
