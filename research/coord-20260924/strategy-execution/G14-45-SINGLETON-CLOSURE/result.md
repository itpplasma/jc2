# G14 singleton closure: an exact distinct-fold profile control

24 September 2026. **AUTHOR EVIDENCE; not a source-admission theorem.**

## Result

The current S10 component data and the Chau degree-ray data do not force the
G14 equal-fold profile at the level of a normalized component. The following
explicit finite birational quintic has the same degree pair and marked
infinity type, with one isolated `A4`, two isolated smooth projection folds,
and distinct critical values for all three critical parameters:

```text
p(t) = t^4 - (16/3)t^3 + 6t^2,
q(t) = p(t) + t^5.
```

It has exactly four further finite singularities, all ordinary nodes on
`p`-regular branches. This is a **component-level, non-Keller control**. It is
not the nonproper component of a constructed Keller pair, so it neither
refutes JC2 nor refutes any actual-source constraint. It does show that the
reviewed degree, birationality, infinity, critical-root, and permitted
two-branch-contact data alone cannot admit the singleton to G14's
equal-fold consumer.

The actual-source target therefore remains open. The precise gap is a
relation from the unchanged full Jacobian `J(P,Q)=c!=0` and the complete
source to the critical-value/singularity data of this component. The reviewed
Chau gate supplies global ratio `4:5` and the shared leading invariant; for
this control the normalization leading coefficients are both one, so its
invariant is `1`, which is compatible with that gate.

## Exact component checks

The derivative and critical values are

```text
p'(t) = 4t(t-1)(t-3),
p(0)=0,  p(1)=5/3,  p(3)=-9.
```

Thus all three critical roots are simple and their `p`-values are pairwise
distinct. Since `q-p=t^5`, the branch at `t=0` has local coordinates of
orders `(2,5)` after the target shear `(x,y)->(x,y-x)`, hence is `A4`.
At `t=1,3`, `q'=5t^4` is nonzero while `p'` has a simple zero, so the image
is smooth and the projection has a simple fold. The critical image fibers
are isolated: the exact gcds of `p(T)-p(c)` and `q(T)-q(c)` are `T^2` for
`c=0`, `T-1` for `c=1`, and `T-3` for `c=3`.

The map `t |-> (p(t),q(t))` is finite because `t` is integral over
`C[p,q]`, satisfying `T^5-(q-p)=0`. It is birational: `C(t)` has prime
degree five over `C(t^5)`, while `p` is not in `C(t^5)`; therefore
`C(p,t^5)=C(t)`. Its degree pair is `(4,5)`. At infinity, with `w=1/t`,

```text
x/y = p/q = w + O(w^2),     1/y = 1/q = w^5 + O(w^6),
```

so the unique place at infinity is smooth with local orders `(1,5)`, the same
coprime infinity type as the G14 `(4,5)` control. These facts place it inside
the component-level data used by the S10 gate and are compatible with Chau's
primitive ray `(4,5)`; they do not assert the original-plane source or its
marked action.

## Exact check of the remaining finite singularities

For distinct parameters `t,z`, set `s=t+z` and `r=tz`. Dividing the equal
image equations by `t-z` gives

```text
A(s,r) = s^3 -(16/3)s^2 + 6s +(16/3-2s)r = 0,
A(s,r) + s^4 - 3rs^2 + r^2 = 0.
```

Eliminating `r` gives `-s^2 H(s)/9`, where

```text
H(s)=9s^4-144s^3+472s^2-288s-324.
```

The factor `s=0` forces `r=0`, hence `t=z=0` and gives no distinct pair.
The quartic `H` is squarefree. At its roots,

```text
r = s(3s^2-16s+18)/(2(3s-8)),
(t-z)^2 = -3s(s-2)(s-6)/(3s-8).
```

The gcd of `H` with `s(s-2)(s-6)(3s-8)` is `1`; hence the four roots give
four distinct unordered pairs with `t!=z`.

There are no triple image points. If three distinct parameters had the same
image, `q-p=t^5` would put them at `t, zeta*t, zeta^k*t` for a primitive
fifth root `zeta` and `k=2,3,4`. After dividing `p(zeta*t)-p(t)` by `t^2`,
the relevant quadratic is

```text
A_zeta(t)=(zeta^4-1)t^2-(16/3)(zeta^3-1)t+6(zeta^2-1).
```

In `Q[zeta]/(zeta^4+zeta^3+zeta^2+zeta+1)`, the resultants of
`A_zeta,A_(zeta^k)` reduce respectively to

```text
20 zeta(229 zeta^2+47 zeta+229),
-20(229 zeta^2+182 zeta+229),
-20(229 zeta^3+229 zeta^2+182).
```

Each has nonzero field norm `595262404000000`, ruling out a common root.
Finally the tangent determinant at a pair is

```text
det((p'(t),q'(t)),(p'(z),q'(z))) = (t-z) J(s),
J(s) = -5 s^2(3s^2-16s+18)
       (9s^5-168s^4+994s^3-2176s^2+1152s+864)/(2(3s-8)^3).
```

The gcd of `H` with the numerator factors of `J` is `1`; each pair is
transverse. Neither parameter is critical, by the already established
single-preimage critical fibers. Thus the four points are ordinary nodes on
two smooth `p`-regular branches. Away from these pairs, the parametrization
is immersive except at `t=0`, where it is the stated `A4`; this lists all
finite singularities.

As an independent count, the image is a rational plane quintic, whose total
delta invariant is its arithmetic genus `6`. The smooth branch at infinity
has delta zero; the finite list contributes `delta(A4)+4 delta(node)=2+4=6`.
This agrees with the explicit pair calculation and leaves no singularity
budget unaccounted for.

The exact identities and gcd/norm checks replay in
`profile-check.py`. The displayed factorizations and field resultants are the
proof certificates; the script is a symbolic replay, not source-realization
evidence.

## Source boundary and next distinct attempt

This control meets only the *component-level* necessary data: a singleton
degree pair `(4,5)`, finite birational normalization, smooth infinity type
`(1,5)`, simple `p'` roots, an isolated `A4`, and only two-smooth-branch
contacts elsewhere. It has distinct critical values and therefore lies
outside G14's reviewed equal-fold subgroup consumer. No plane polynomials
`P,Q` with constant nonzero Jacobian are produced, and no based action is
claimed.

The exact first gap is unchanged from the audited admission packet: derive a
source-global restriction on the normalization data from `J(P,Q)=c` plus
complete support, or prove a different reviewed source-global consumer.
The next distinct attempt is to expand an actual degree-aligned source along
the divisor at infinity mapping onto this branch and compare the first
nonzero normal coefficient in `dP∧dQ = c dx∧dy` with the normalized
component's `p,q` jets. That calculation must retain the full source and all
boundary branches; the curve control alone supplies no such coefficient
identity. A topology-only extension to distinct fold values is not claimed.

## Provenance

- Base commit: `a3adc1d6e4ff0e5a2d5bbbeded169a9adf2bbe37`.
- Source-admission context: `C_20260924_G14_45_SOURCE_ADMISSION_AUDIT` and
  `C_20260924_G14_QUARTIC_MIXED_FOLD_CONSUMER`.
- Exact consulted source hashes are listed in `freeze.json`.
- No authority file, proof graph, plan, registry, index, commit, or push was
  changed by this package.
