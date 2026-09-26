# Finite invariant germs with monomial Jacobian

## Verdict and scope

The proposed finite-germ obstruction fails at the first checkpoint. For
`g=2, e=3` there is a convergent polynomial pair invariant under the required
action, with isolated common zero and exact Jacobian `lambda*u^(e-1)`.
Substitution gives an infinite family for `g=2, e=3k` with `k` odd. This
settles those local cases affirmatively. It does not settle the other allowed
`(g,e)` pairs or realize any actual source pair.

Here `e` is the original chart exponent. No Kummer index is introduced.
Variables `(u,c)` are only the smooth cover coordinates from the quotient
calculation; this construction is not a map from the original source plane.

## Exact finite control

For `g=2, e=3`, set

```text
F(u,c) = c^4 + 4uc,
G(u,c) = c^6 + 6uc^3 + 6u^2.
```

The action is `(u,c) -> (-u,-c)`, so every displayed monomial is invariant.
Direct differentiation gives

```text
F_u = 4c,            F_c = 4c^3 + 4u,
G_u = 6c^3 + 12u,    G_c = 6c^5 + 18uc^2,
J_(u,c)(F,G)
  = 24c^6 + 72uc^3 - (24c^6 + 72uc^3 + 48u^2)
  = -48u^2.
```

The common zero is isolated. Indeed, `F=c(c^3+4u)`. If `c=0`, then
`G=6u^2`, so `u=0`. If `u=-c^3/4`, then `G=-c^6/8`, so again `c=u=0`.
Thus `(F,G)` is `(u,c)`-primary and defines a finite germ to a smooth target.
For a direct multiplicity check, the two factors of `F` contribute orders 2
and 6 to `I(F,G)`, respectively, so the local degree is 8.

More generally, let `k` be any positive odd integer and take `g=2`, `e=3k`.
The required action is still simultaneous negation. Put

```text
F_k = c^4 + 4u^k c,
G_k = c^6 + 6u^k c^3 + 6u^(2k).
```

These germs are invariant because every term has even total parity. Writing
`U=u^k`, the preceding calculation gives

```text
J_(u,c)(F_k,G_k) = k*u^(k-1)*J_(U,c)(F_1,G_1)
                 = -48k*u^(3k-1)
                 = -48k*u^(e-1).
```

Finiteness follows from `F_k=c(c^3+4u^k)`: on `c=0`, `G_k=6u^(2k)`;
on `u^k=-c^3/4`, `G_k=-c^6/8`. Hence the common zero is only the origin.

## Relation to the reviewed determinant-only control

The reviewed pair `A=u^g`, `B=const*u^(e-g)c` is nonfinite because both
components vanish on `u=0`. The pair above keeps the exact monomial Jacobian
and repairs that common-zero curve at `(g,e)=(2,3)` (and at `g=2,e=3k`).
Therefore finiteness alone does not upgrade the determinant-character or
divisorial-Fitting test into an obstruction at these parameters.

## First unresolved implication

No construction here handles allowed pairs outside `g=2, e=3k` with odd
`k`; no universal obstruction for those pairs is proved either. In particular,
the first remaining question is whether the required exponent `e-1` can be
realized by a finite invariant pair for other coprime `g>1, e>=g+1`, or
whether a new local invariant excludes some of them. The exact example makes
any all-parameter no-go based only on finiteness and the exact Jacobian false.

This is strictly a local control on the quotient cover. It neither gives
polynomial `P,Q` in the original source field nor supplies source membership,
normalizer, or global Keller data. The exact quotient-point result and its
independent review remain the inputs for that distinction.
