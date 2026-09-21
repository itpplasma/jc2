# Independent proof audit: first `I=2` boundary-conductor packet

Date: 2026-09-21. Reviewer: fresh independent audit at
`main@2cfa527ea5a43c26be36e6f446013eb5218bd8a2`.

## VERDICT

`PASS` in the reviewed local/source scope, with the following explicit
boundary. The source-count reduction, local coefficient
identity, and the finite triple normalizer control. The packet does not prove
the global polar-tail/infinity obstruction. Its claimed first remaining
bridge is correctly identified only after adding the actual source boundary
hypotheses that make `M^nu` an affine line with one point at infinity and make
the residual divisor a globally defined reduced divisor. Those hypotheses are
not all restated in the packet's local contract and must remain explicit in any
consumer.

## REVIEWED SCOPE

I independently reconstructed:

1. `mu=3e-1`, `d=2e-1`, `c=1` on `I=2,J=e-1,L=0`, and all five displayed
   finite source-count profiles;
2. the isolated triple orbit arithmetic, including missing degree `e`, local
   orbit size `3e-2`, index `e-1`, and zero cycle surplus, conditional on the
   reviewed C/126 orbit-to-defect interface;
3. the local factorization `h(P,Q)=u^eG` and the Jacobian order
   `J_Phi=u^(e-1)j` in a smooth actual chart;
4. the sign and coefficient extraction in
   `eG_0=-lambda*j_0+Pi_(e-1)`;
5. the normal/tangential frame behavior and target-equation-unit behavior of
   `Pi_(e-1)`;
6. the all-`e` polynomial triple normalizer and its finite residual
   divisibility.

I did not treat the finite normalizer as a source realization, and I did not
   audit or promote any authoritative PLAN/graph status.

## 1. Equality-face arithmetic and isolated triple counts

Substitution in the reviewed source identity gives

```text
mu-1 = e + 2(e-1) = 3e-2,
mu = 3e-1,
d = mu-e = 2e-1,
c = e-(e-1) = 1.
```

For a finite value with branch count `b_y` and excess `I_y`, the stated
interface gives

```text
n_y = 3e-1 - b_y e - (e-1) I_y.
```

The listed rows check directly:

* isolated unibranch triple: `b=1,I=2,n=1`;
* isolated unibranch double: `b=1,I=1,n=e`;
* double plus smooth: `b=2,I=1,n=0`;
* two doubles or triple plus another branch: `n=1-e`;
* two smooth branches: `n=e-1`.

For an isolated triple, C/126's distinguished local orbit notation gives one
assigned missing point, `a=e`, `j=e-1`, and (with `L=0`)

```text
r = (3-1)(e-1) = 2e-2,
|O| = a+r = 3e-2.
```

Equivalently each of the three based meridional generators has index `e-1`
on the orbit, so the sum of indices is `3e-3=|O|-1`; this is the zero-surplus
case. The three generators are local vanishing-puncture meridians of the
single analytic triple branch, not three analytic branches. Their individual
fixed sets need not coincide; otherwise the action would not be transitive.
The separate retained source point accounts for `n_y=1`. This distinction is
important: the finite triple model below realizes the `3e-2` missing orbit;
the retained identity germ is an additional local component, not part of the
displayed polynomial map.

## 2. Local factorization and Jacobian order

At a smooth point of the actual finite normalization along `M`, the generic
normal index gives the DVR factorization

```text
h(P(u,t),Q(u,t)) = u^e G(u,t).
```

The residual `G_0=G(0,t)` is not identically zero because the residual
divisor has no `M` component. Since the actual Keller differential is
nonzero on `X=Y\\M`, the Jacobian in smooth coordinates has no zero divisor
outside `M`. The tame characteristic-zero different at the generic divisor
therefore gives order `e-1`, hence

```text
J_Phi = u^(e-1) j(u,t),   j_0(t) != 0.
```

If `j_0` vanished at a special smooth point without another factor of `u`,
the principal zero divisor of `J_Phi` would contain a curve other than `M`
through that point and would meet `X`, contradicting the constant Jacobian.
This is valid at the stated smooth-chart scope; it is not a statement about a
singular point of `Y` where `(u,t)` is unavailable.

The residue-degree-one and full-source-interface premises also matter here:
the later compactification to `P^1` with a *single* added point requires the
actual boundary/tree consequence `M^nu ~= A^1`, not merely a local residue
degree at one finite target point. If that consequence is not imported from
C/126 plus the reviewed actual-source interface, the packet has not yet
earned the phrase “the unique missing point at infinity.”

## 3. Sign, coefficient extraction, and frame behavior

The branch relation

```text
h_U(p,q)=-lambda q',   h_V(p,q)=lambda p'
```

has the displayed sign because `h(p(t),q(t))=0`. With

```text
J_Phi=P_u Q_t-P_t Q_u,
S=grad(h)(Phi).Phi_u + lambda J_Phi,
```

differentiate the factorization:

```text
grad(h)(Phi).Phi_u = e u^(e-1)G + u^e G_u.
```

The coefficient of `u^(e-1)` is `eG_0`, while the coefficient of
`lambda J_Phi` is `lambda j_0`. By definition the coefficient of `S` is
`Pi_(e-1)`, so exactly

```text
eG_0 = -lambda j_0 + Pi_(e-1).
```

The decomposition in (2.6a) is also sign-correct:

```text
grad(h)(Phi).Phi_u + lambda J
 = (grad(h)(Phi)-grad(h)(nu)).Phi_u
   + lambda[P_u(Q_t-q')-Q_u(P_t-p')].
```

I independently checked the identity in the finite triple model and under the
invertible frame change `v=2u`, `s=t+u`. The order coefficient transforms by
`Pi_new=2^(-e) Pi_old` (with the branch parameter rewritten), a unit factor
as required for a section/divisor statement. Replacing `h` by `(1+U)h`
scales `G_0` and `Pi` by the restriction of `1+U` to the target branch. The
independent oracle and output are in `execution.md`.

For a general change preserving the boundary, the inverse has
`u=alpha(s)v+O(v^2)`, `t=tau(s)+O(v)`, with `alpha` a unit. Since both
`grad(h)(Phi).Phi_u` and `J_Phi` start in order `e-1`, while the terms from
the tangential shear start in order at least `e`, the coefficient transforms
by the unit `alpha^e` (and by the corresponding target-equation unit). Thus
the local representative is frame-dependent but its divisor/order data are
well-defined after the line-bundle frame is specified.

The packet is right not to set `Pi=0` at a singular target value. At a smooth
branch point one can formally choose tangent/normal coordinates to kill the
representative; no such normal-form deletion is available at a singular
value without an extra theorem.

## 4. Triple normalizer control

For

```text
c_(3,e) = integral_0^1 (a^3-1)^(e-1) da,
H_(3,e)(X,Z) = c_(3,e)^(-1) integral_0^Z (zeta^3-X)^(e-1)d zeta,
```

`c_(3,e)` is nonzero, `H_Z=(Z^3-X)^(e-1)/c_(3,e)`, and
`H(t^3,t)=t^(3e-2)`. Therefore `(X,H)` is finite of degree `3e-2` in
the second coordinate, with smooth critical prime `D=Z^3-X` of normal index
`e`, and its critical image is `V^3=U^(3e-2)`.

The numerator `H^3-X^(3e-2)` vanishes to exactly order `e` along `D`: it
vanishes on `D`, and its `Z` derivative is
`3H^2D^(e-1)/c`, whose leading coefficient on the generic point of `D` is
nonzero. Weighted homogeneity gives the nonzero restriction of the quotient
on `D` order `6e-6`, matching
`lambda=t^(2(3e-2)-2)=t^(6e-6)`.

The displayed map realizes only the missing orbit of size `3e-2`. Adding the
one retained identity germ gives the local fibre count `3e-1`, but that is a
disjoint local augmentation and is explicitly not an actual global Keller
normalization. The packet's non-Keller disclaimer is therefore necessary and
correct.

## FIRST BAD BRIDGE

No invalid algebraic bridge was found in the local result. The first
unsupported implication is global: the packet has not computed the degree or
infinity order of the line-bundle section represented locally by `G_0` or
`Pi_(e-1)`, nor proved that `Pi_(e-1)` extends across every singular point of
`M`/`Y` in a single compactified frame. The proposed next task is therefore
genuinely a global source/infinity adapter, not another finite monodromy
enumeration. It should be stated as two obligations:

1. import/prove the actual-source boundary result giving `M^nu ~= A^1` (or
   replace `P^1` by the correct compactification if this is unavailable);
2. descend the local polar-tail coefficient to the resulting line bundle and
   calculate its finite divisor and added-point order using the original
   `dx wedge dy` frame.

Only after those are done can a finite polar/contact mass be compared with an
infinity bound.

## CONDITIONAL SUFFIX THAT SURVIVES

The finite triple profile is a genuine local control, and the coefficient
identity is exact in every smooth actual chart. The packet supplies no
contradiction for the isolated triple, no source realization of its local
normalizer, no global R1 coverage, and no JC2 proof.

## UNNECESSARY DEPENDENCIES

The finite checks do not need an abstract Hurwitz census, an independent
whiskering, or the model surface controls. A proof of the coefficient identity
uses only the local actual factorization, the branch polar relation, and the
Jacobian order; global monodromy is needed only for the equality/orbit input.

## NON-CLAIMS

No claim is made that `Pi_(e-1)=0`, that the finite normalizer globalizes, that
the source degree is bounded, or that all `I=2` profiles are excluded. The
two-cusp and cusp-plus-smooth profiles remain outside the triple control.

## REOPENING CONDITION

Reopen if a consumer drops the smooth-chart/Jacobian-order hypotheses, uses a
reduced support while silently discarding residual multiplicities, treats the
three local generators as three analytic branches, or invokes a unique
infinity point without the actual boundary/A1 normalization adapter.
