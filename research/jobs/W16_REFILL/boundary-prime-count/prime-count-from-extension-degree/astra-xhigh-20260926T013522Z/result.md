# Extension degree and a singleton missing boundary

AUTHOR-LEVEL; independent review pending. Worker 5.5, 26 September 2026.
Consumer: `W16_SCOPE_ASSEMBLY`. Frozen base:
`8d79d4c75b1371c08145689836c485408e20c8ab`.

**Result: genuine narrowing, with a uniform scoped countermodel.** Every
target curve of an actual polynomial Keller source has a retained prime
above it. Consequently its total missing-sheet degree is at most `mu-1`,
not merely `mu`. For a singleton boundary and `mu>1`, this gives
`e>=2` and `ef<=mu-1`. These necessary conditions still allow `r=1`.
A finite-cover family in every degree `d>=3` realizes exactly one missing
prime, normal ramification two, and `d-2` retained sheets. It even admits
the exact constant-J equation and the selected `q=1,e=2,beta=w` chart in
rational coordinates. Its failure as a Keller source is explicit: one
output has a simple pole on the retained endpoint of the proposed plane.

## Carrier and first unresolved implication

For the source theorem, keep one unchanged pair
`P,Q in S=C[x,y]`, `J(P,Q)=kappa in C*`, its literal ring
`R=C[P,Q]`, fields `K=Frac(R)`, `L=Frac(S)`, and `mu=[L:K]`.
Let `A` be the integral closure of `R` in `L`, with the reviewed open
embedding `X=Spec(S) subset Y=Spec(A)` and complete boundary
`Y\X=M_1 union ... union M_r`. The finite map is `pi:Y->Spec(R)`.
For a target prime `Gamma`, write `I_Gamma={i:pi(M_i)=Gamma}`.
Here `e_i` is normal ramification, `f_i` is residue-field degree, and
`q_i=-v_(M_i)(x)>0` in the reviewed common source frame. The missing-sheet
contribution is `e_i*f_i`; none of these is a count of target branches.

The newest two-prime continuation leaves `r>=2` unproved; its next
lower-row continuation supplies no such premise either. The reviewed
norm/discriminant ledger does not supply it. The unresolved implication
under examination is precisely whether `mu>1` forces two actual missing
source primes. The following theorem strengthens its input but does not
establish that conclusion.

## Every target divisor has a retained contribution

**Theorem.** For every irreducible target curve `Gamma`,

```text
mu = sum_(i in I_Gamma) e_i*f_i + sum_(C retained over Gamma) f_C,
sum_(C retained over Gamma) f_C >= 1.
```

In particular `sum_(i in I_Gamma) e_i*f_i <= mu-1`. This applies to
each target image separately, with coincident missing images aggregated.
The source-unit argument is already used in the reviewed source-open-ideal
result; the new application here is its complete target-fibre restriction.

**Proof.** Choose an irreducible equation `h in R` for `Gamma`. Its image
`h(P,Q)` is a nonconstant polynomial in `S`: a constant image would, by
injectivity of `R->S`, make `h` constant. It is therefore a nonunit and has
an irreducible factor. Its zero curve `C` in `X` has a closure `Cbar` in
`Y`; this is a retained height-one prime. Finiteness of `pi` preserves the
dimension of `Cbar`, so its image is `Gamma`, not a point. Since the
Keller map is etale on `X`, the ramification index at this retained
generic point is one. The complete finite-extension DVR degree formula
then gives the displayed identity and strict inequality. No Kummer cover,
prime selection, or source-coordinate change occurs. In fact the
existence of a retained prime uses only polynomiality, constant source
units, and the finite-normalizer open embedding. QED.

For clarity, the corresponding full principal-divisor identity is

```text
div_Y(h) = sum_(i in I_Gamma) e_i[M_i]
           + sum_(C retained over Gamma) [Cbar].
```

The residue degrees enter the rank sum, not the coefficients of this
pullback divisor. This is additional data to the norm of a single source
coordinate; omitting it can hide a wholly missing target fibre.

## Consequences and exact arithmetic scope for r=1

If `mu>1` and `r=1`, the sole missing prime has `e>=2`. Here is a proof
that includes isolated singularities of `Y`. If every height-one prime
of `Y` were unramified, then on its smooth locus the nonzero determinant
of `d pi` would have no divisorial zero. A nonzero function on a smooth
surface has no isolated zero, so `pi` is etale on that locus. Normality
makes the singular locus finite. Remove its finite image `T` from the
target. The resulting finite analytic map is a connected covering of
`C^2\T`. This space is simply connected: a spanning disk for a loop can
be perturbed off finitely many points in real dimension four. The cover
therefore has degree one, contrary to `mu>1`. Since all retained primes
are already unramified, a singleton missing prime must have `e>=2`.

Thus the numerical survivors of these arguments are exactly

```text
mu>=3, q>=1, f>=1, 2<=e<=floor((mu-1)/f).
```

“Exactly” here concerns these necessary arithmetic conditions, not
Keller realizability. In particular `f<=floor((mu-1)/2)`. There is no
condition on `q` from the fibre-degree identity.

These bounds remain compatible with the reviewed scalar/class ledgers.
For any surviving tuple, take a *formal* class group `Z*m`, a missing
prime of class `m` over `Gamma`, and a retained prime there of class
`-e*m`, ramification one, and residue degree `mu-ef`. Over a distinct
`Gamma_0`, place the retained zero prime `H` of class `q*m`, residue
degree one, and another retained prime of class `-q*m`, residue degree
`mu-1`. Give `x` divisor `H-q*M` and zero valuation at other primes.
Both displayed target pullback divisors have class zero; every nonzero
boundary-only multiple has nonzero class. The rank sums are `mu`, and

```text
div_R Norm(x) = [Gamma_0]-q*f[Gamma],
Delta_pi = f*(e-1)[Gamma].
```

Other target fibres can formally have one retained prime of residue
degree `mu` and class zero. This is only a compatibility witness for the
listed data, not a construction of a surface or one polynomial source.

## A uniform finite-cover countermodel with the actual prime marked

For each integer `d>=3`, let

```text
Y_d=Spec C[a,t],
pi_d(a,t)=(a,b=t^d+a*t),
s=a+d*t^(d-1),  M=(s=0),  U=Y_d\M.
```

The ring `C[a,t]` is the integral closure of `C[a,b]` in
`C(a,t)`: `t` satisfies `T^d+a*T-b=0`. This polynomial is irreducible
over `C(a,b)` (its primitive polynomial is linear in `b`), so the
extension degree is exactly `d`. The determinant is `s`; hence the map
is etale on `U`, and `M` is its only ramification prime and the only
missing prime of this specified open. No marking is inferred from a
permutation action.

On `M`, the target parametrization is

```text
a=-d*t^(d-1),  b=-(d-1)*t^d.
```

It is birational to its image `Gamma`, since
`t=d*b/((d-1)*a)` generically; thus `f=1`. At a generic parameter `tau`,
the target fibre polynomial is

```text
T^d-d*tau^(d-1)*T+(d-1)*tau^d.
```

Its root `T=tau` has multiplicity exactly two. Its other `d-2` roots
are simple: a common root with the derivative has `T=zeta*tau`,
`zeta^(d-1)=1`, and substitution forces `zeta=1`. They are constant
multiples of `tau`, so every remaining generic sheet has residue degree
one and is retained in `U`. Consequently

```text
r=1, mu=d, e_M=2, f_M=1, retained contribution=d-2>=1.
```

This is a genuine finite-cover family, not merely a degree ledger. Its
single target branch curve and its single source boundary are distinct
objects, although both happen to be irreducible in this example.

The following *rational* coordinate change tests the nonzero-J and chart
checkpoints without pretending to transport the example into the source
category:

```text
x=1/s, y=s^3*t-s^2, t=x^3*y+x=:T,
P_*=x^(-1)-d*T^(d-1),
Q_*=x^2*y+1-(d-1)*T^d.
```

These identify `U` with `Spec C[x,x^(-1),y]`. Direct exterior
differentiation gives `dP_* wedge dQ_*=-x^(-3) dx wedge dT`
and `dx wedge dT=x^3 dx wedge dy`; hence `J(P_*,Q_*)=-1` identically.
With `u=s,c=t`, the same functions have polynomial chart expressions

```text
x=u^(-1), y=u^3*c-u^2,
c=x^3*y+x,                  # q=1, e=2, n=3, beta(w)=w
A_*=u-d*c^(d-1),
B_*=u*c-(d-1)*c^d,          # J_(u,c)(A_*,B_*)=u
```

All these are identities of the same example. They satisfy its complete
constant-J equation and have a nonzero interior beta coefficient. But
`P_*` has residue `1` at its simple pole `x=0`; that whole retained
endpoint is absent from `U`. Thus `P_* notin C[x,y]`. Also `U` has
nonconstant units and its boundary ideal in `Y_d` is principal. It is
not the actual affine-plane source, and it does not satisfy the
reviewed boundary nonprincipality theorem or its derived source-degree
filters. This countermodel defeats only a proof using finite degree,
retained sheets, chart regularity, and constant J after localization.
It does not defeat the sought theorem with *all* Keller hypotheses.

Deleting the pole is not a repair: replacing `P_*` by `P_*-1/x`
makes both outputs polynomial but changes the Jacobian to
`-d*(d-1)*x*T^(d-1)`. This is nonconstant. Conversely the polynomial
Keller control `(x,y)` has constant J but fails boundary-chart regularity
because `x=1/u`. These controls keep the two endpoint obligations separate.

## Effect on existing evidence and next action

The reviewed `target-infinity-ledger-20260925` has formal rank six and,
over `Gamma_1`, only `M_2,M_3` with missing degrees `2+4=6`.
It therefore fails the retained-contribution theorem proved above. This
does not overturn its explicitly limited verdict as a scalar bookkeeping
control, nor its norm/discriminant computations. It prevents upgrading
that ledger to source compatibility. In its model `Gamma_1=(P-1=0)`,
the missing equation is particularly visible: the nonconstant source
polynomial `P-1` cannot have no retained zero divisor.

Its norm/discriminant/infinity suffix survives. As an *arithmetic*
repair, raise its formal rank to seven and add one retained unramified
degree-one prime with `v(x)=0` over each of `Gamma_0,Gamma_1`; over
other curves use rank seven. The norm and different entries do not
change, and the formerly saturated fibre now has a retained sheet.
This is a new formal control, not a modification of any actual source.
Alternatively the singleton formal ledger above satisfies the stronger
restriction directly. Neither control realizes all source geometry.

**First remaining gap:** exclude a finite normalization with the actual
open `X=A^2`, exactly one missing prime, `e>=2`, and `ef<=mu-1` by using
polynomial source regularity at *both* chart endpoints (or an equivalent
global source restriction). No degree-sum argument here does this.

**Surviving conditional suffix:** if an independent source theorem proves
`r>=2`, the reviewed common-frame and two-prime coefficient consumers
retain their stated scope; their lower equations remain open. All
reviewed norm/discriminant identities remain valid. No promotion follows.

**Strongest next discriminator:** derive a source condition linking the
complete pullback of the sole target branch equation to the retained
source divisor(s), and show it incompatible with a singleton boundary.
It must reject the entire `Y_d,U` family by its missing plane endpoint
or nonconstant units, not by its perfectly valid rank or ramification
counts. The required implication is global polynomial extension of the
same pair, not another interior cancellation calculation (lead 3 owns
that package). For degree-only work, retain the strict deficit filter
and retire attempts to infer `r>=2` from `mu>1` plus these counts alone.

The adjacent exact oracle checks the finite-cover fibre factorization,
Jacobian and endpoint identities for degrees `2,3,4,5,7,11`, with the
degree-two saturated fibre and the two mutated endpoint controls. This
is bounded verification of the displayed formulas, not a proof over all
degrees; the proofs above are uniform. `freeze.json` pins all inputs,
result bytes and the result/certificate patch against the frozen base.
No shared state, unrelated files, or git history were changed.
