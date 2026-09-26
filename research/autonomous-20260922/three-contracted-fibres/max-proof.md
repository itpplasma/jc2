# Primitive units on triad components

22 September 2026. Astra Max author continuation. Writing base:
`c0543bc10febd93180a422ae7bdc968cfc4346c0`.
Owner: `three_contracted_fibres_max`.
**AUTHOR-PROOF of the local valuation theorem below. The complete
three-fibre producer and the nonsingular-triad contradiction remain OPEN.**

This note is for the coordinator and the independent reviewer. The exact
triad identity gives more information than the existence of a nonconstant
unit on each contracted component: a prescribed leading quotient is a
unit that generates the entire component function field. This identifies
which exceptional valuations the global producer must exclude. It does
not supply that exclusion.

The unchanged inputs are the [residue adapter](../two-polar-source-sections/rational-residue-triad-max.md)
and its [review](../two-polar-source-sections/review-triad-astra/review.md),
and the [unit obstruction and contraction control](../darboux-triad/contraction-countercontrol-max.md)
with its [review](../darboux-triad/review-contraction-astra/review.md).
The [Low control](low-handoff.md) is an exact calibration of the remaining
global gap. No classification theorem or literature claim is used below.

## The exact implication

Work on the original plane `X=Spec S`, where `S=C[x,y]`. Suppose

```text
u,A,B in S,    (A,B)=S,    (u_x,u_y)=S,
W=B-A,        ABW != 0,
B Jac(u,A)-A Jac(u,B)=ABW,
t=B/W,        C(u,t)=C(x,y).
```

For every irreducible component `E` of `ABW=0`, let `u|E=c`, and choose
the target coordinate vanishing on its designated projective fibre:

```text
E in B=0:  tau=t;
E in A=0:  tau=t-1;
E in W=0:  tau=1/t.
```

Let `m=ord_E(tau)>0`. Then the rational function

```text
R_E = (tau/(u-c)^m)|E
```

is a regular unit on the whole affine curve `E`, and

```text
C(E)=C(R_E).
```

Consequently `R_E` identifies `E` with `Gm` minus a finite set. Its
smooth completion has distinct missing points `R_E=0` and `R_E=infinity`.
Equivalently, in the target field coordinates `U=u-c`, `T=tau`, the
divisorial valuation of `E` is precisely the monomial valuation

```text
v_E(U)=1,   v_E(T)=m,
v_E(sum c_ab U^a T^b)=min {a+mb : c_ab != 0}.
```

The statement applies to every component that exists; it does not assume
that each of the three polynomials is nonconstant. Birationality is used
to prove that the unit is a degree-one coordinate. The reviewed unit
obstruction alone did not use birationality and did not give this
degree-one assertion.

## Proof

Write `D=Jac(u,-)`. The reviewed source calculation gives

```text
D(A)=Aa,   D(B)=Bb,   a-b=W,   D(W)=W(b-A).
```

In characteristic zero, each irreducible factor of `ABW` therefore
defines a `D`-invariant curve. The induced derivation on its function
field is nonzero, because the gradient of `u` generates the unit ideal.
Its constants are `C`; hence `u` is constant on that curve. Every fibre
of `u` is smooth and reduced, so these curves are smooth, and any two
distinct components of `ABW=0` are disjoint. Components in different
`u`-fibres are disjoint, while intersecting components in one fibre
would make `du` vanish.

Fix `E={p=0}`. There is a factorization

```text
u-c=p H,              H|E in O(E)^*.
```

The order of `u-c` along `E` is one. Write `tau=N/M` in the relevant
chart, where `(N,M)` is respectively `(B,W)`, `(A,W)`, or `(W,B)`.
The denominator `M` is a unit on `E` by comaximality. If
`N=p^m N_0`, every irreducible factor of `N_0` defines another component
of `ABW=0`, so `N_0|E` is also a unit. Thus

```text
R_E = (N_0/(M H^m))|E
```

is a regular unit everywhere on `E`. This assertion concerns the
restriction to `E`; the displayed rational function need not be regular
elsewhere on the original plane.

The identity fixes the Jacobian order, with no unspecified factor:

```text
Jac(u,t)   = AB/W,
Jac(u,t-1) = AB/W,
Jac(u,1/t) = -AW/B.
```

In each of the corresponding cases its order along `E` is exactly `m`.
Set `w=u-c`, a uniformizer at the generic point of `E`, and write
`tau=w^m r`, with residue `r|E=R_E`. At a smooth generic point choose
a second local parameter `z` along `E`. Since `du` is nonzero,
`dw wedge dz` differs from `dx wedge dy` by a unit. Differentiation gives

```text
du wedge d tau = w^m dw wedge dr.
```

If `R_E` were constant, the tangential derivative of `r` would vanish
modulo `w`, and the displayed Jacobian would have order at least `m+1`.
Its exact order `m` proves that `R_E` is nonconstant. Characteristic
zero ensures that a nonconstant element of `C(E)` has nonzero
differential.

It remains to use the birational field condition. It identifies the
whole source field with `C(U,T)`, where `U=w` and `T=tau`. For a
nonzero polynomial `F(U,T)`, let

```text
d=min {a+mb : the coefficient c_ab of U^a T^b is nonzero}.
```

Substituting `T=U^m r` shows that the residue of `U^(-d)F` is

```text
sum_(a+mb=d) c_ab R_E^b.
```

This is a nonzero polynomial in `R_E`: for fixed `d` and `b` there is
only one possible `a`, and `R_E` is transcendental over `C`. Hence
`v_E(F)=d`. This proves the monomial formula without any assumed
factorization of the morphism into blowups.

For a rational function `F/G` with value zero, the two lowest weights
coincide and its residue is a quotient of the corresponding nonzero
polynomials in `R_E`. Every residue therefore belongs to `C(R_E)`.
Conversely the residue of `T/U^m` is `R_E`, so the residue field is
exactly `C(R_E)`. The residue field of the source divisorial valuation
is `C(E)`, which proves the field equality.

Finally, the smooth completion of the smooth rational curve `E` is
`P1`. The field generator `R_E` is a degree-one coordinate on that
completion. Its restriction is regular and invertible on `E`, so both
its zero and its pole are absent. Since an affine curve differs from
its smooth completion by finitely many points, `E` is `Gm` with
possibly further points removed. This completes the proof.

The argument is specific to a birational map of surfaces: the residue
field of a contracted prime is a one-variable field, and the two target
coordinates exhaust the source field. The three-dimensional Keller
control in `docs/control-normalization.md` has no such birational
two-coordinate presentation. This theorem makes no inference from
smoothness or a coframe alone.

## A whole hyperbola fibre is excluded

As a consequence, no such triad has

```text
A=lambda (xy-1)^m,     lambda in C*,   m>=1.
```

The same conclusion holds when `B` or `W` has this form, by the two
mark permutations already checked in the residue-adapter review.
This is an all-degree exclusion of a specific branch; arbitrary
hyperbola factors in a reducible marked fibre are not covered.

Here is the complete additional argument. Put `p=xy-1` and `E={p=0}`.
Its ring is `C[x,x^-1]`. The restrictions of `B` and of the cofactor
in `u-c=p H` are units, so write

```text
b=B|E=beta x^k,   h=H|E=gamma x^ell,
beta,gamma in C*,   k,ell in Z.
```

The tangential derivation `Jac(p,-)` on `E` is `-x d/dx`.
Substitute `A=lambda p^m` and `u=c+p H` into the identity, divide by
`lambda p^m`, and restrict to `E`. The resulting equality is

```text
m b x h' + h x b' = b^2.
```

Indeed `D(p)=p Jac(H,p)` and `D(B)|E=h Jac(p,B)|E`.
Comparing the two Laurent monomials gives

```text
ell=k,   (m+1)k gamma=beta,   k!=0.
```

The primitive unit from the theorem is therefore

```text
R_E=lambda/(b h^m)=constant * x^(-(m+1)k).
```

But `C(x)/C(x^(-(m+1)k))` has degree `|(m+1)k|>=2`, contradicting
`C(E)=C(R_E)`. The assertion about the degree follows, for example,
from the distinct automorphisms `x -> zeta x` for roots of unity of
that order, together with the polynomial equation for `x` over the
subfield. This proves the corollary.

The parallel CAS worker supplied the `m=1` normal-jet calculation in
a message during this continuation. The proof above includes its
derivation, treats every `m>=1`, and uses no bounded CAS result as a
premise. It is part of the author candidate requiring fresh review.

## Calibration against the controls

For the reviewed sole-`C*` contraction put

```text
p=xy-1,   u=xp,   t=p/y.
```

At `E={p=0}`, one has `m=1`, but

```text
t/u=1/(xy)=1/(1+p),
(t/u)|E=1,
Jac(u,t)=-t^2.
```

The leading quotient is constant and the Jacobian order is two.
This is the precise local feature excluded by the theorem. The
existing review remains valid; the example still refutes the broader
affine-line contraction claim.

The Low three-fibre control passes this new local test on all three
designated components. With

```text
z=xy,   f(z)=(z-1)(z-2)(z-3),
u=x f(z),   t=(1-z)/(z-3),
```

the three components are `E_a={z=a}` for `a=1,2,3`. The choices of
`tau` above give

```text
R_(E_1)= 1/(4x),
R_(E_2)=-2/x,
R_(E_3)=-1/(4x).
```

Each is a degree-one unit coordinate on its `C*` component. These
formulas follow by substituting `z=a+p`, cancelling `p`, and setting
`p=0`. The additional contracted line `x=0` is still present, and the
identity still has the extra factor `x` recorded in the Low handoff.
Thus the primitive-unit conclusion alone cannot remove that factor or
establish the global producer.

These are exact algebraic calculations over `C`, with no degree cutoff
or numerical experiment. No independent audit is claimed by the author.

## The remaining global implication

The unproved geometric producer still asks for a constant-unit component
when `du` is nowhere zero and all and only the three specified projective
fibres are contracted. No counterexample satisfying those exact
hypotheses has been obtained. The complete polynomial triad has likewise
not been proved inconsistent.

For an identity-based attack the producer can now retain the stronger
local information: every contracted valuation is monomial in
`(u-c,t-t0)`, with weights `(1,m)`, or in the corresponding infinity
chart. A global exclusion of such a morphism would finish the triad
step. An exceptional divisor with a constant leading ratio, as in the
reviewed countercontrol, cannot refute that refined statement.

The first unsupported bridge in this attempt is from those local
monomial valuations to a restriction on the **entire** missing target
divisor. There may be additional missing curves besides the three fixed
sections. Their intersections with a resolution of the exceptional
curves account for further punctures of `E`. The argument above neither
classifies these curves nor proves that one exceptional component has
only one puncture. Omitting them from an Euler calculation would repeat
the recorded failure. No properness, finite-map extension, or source lift
has been assumed.

The next distinct action is an independent audit of the local theorem,
followed by a boundary argument that retains every missing curve and
the weights `(1,m)`. The reviewed residue adapter and unit-obstruction
consumer remain unchanged. No PLAN, graph, route ledger, formal source,
commit, or push is part of this worker's output.
