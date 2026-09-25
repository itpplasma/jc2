# q>1 deck characters and the exact-J forcing

**Scope.** One admitted q>1 chart only, under the reviewed singular-normalizer adapter. This checks whether deck-character bookkeeping, together with the full source/chart membership rows, makes the nonzero exact-J forcing impossible. It does not classify all coefficient solutions or prove a W16 consequence.

## Exact source equations

Use `x=w^q`, `u=w^{-1}`, `c=w^n y+beta(w)`, `n=q+e`, with
`K_source=C(w^q,y) subset K_cover=C(w,y)` and source image
`S_source=C[w^q,y]=C[w,y]^(mu_q)`. For a source polynomial
`F(X,Y)=sum_(j=0)^d f_j(X)Y^j`, its chart pullback is

```text
F(w^q,w^(-n)(c-beta(w)))
  = sum_(ell=0)^d c^ell w^(-nd) J_ell,F(w),
J_ell,F(w) = sum_(j=ell)^d binom(j,ell) f_j(w^q)
                   (-beta(w))^(j-ell) w^(n(d-j)).
```

Thus the complete membership system is `deg_w J_ell,F <= nd` for every
`ell`, for both outputs `P` and `Q`. These rows say exactly that their
pullbacks lie in `T=C[u,c]` while descending from the invariant source ring;
they must not be weakened to `T intersect K_source`.

Set `A(u,c)=P(u^(-q),u^n(c-beta(1/u)))` and
`B(u,c)=Q(u^(-q),u^n(c-beta(1/u)))`. The source equation
`Jac_(x,y)(P,Q)=kappa != 0`, after this same substitution, is equivalent to
the full chart identity

```text
Jac_(u,c)(A,B) = -q*kappa*u^(e-1),
```

because `dx wedge dy = -q*u^(e-1) du wedge dc`. This is an exact identity,
not a first-order or selected-coefficient truncation.

## Character test

The deck action on the cover is `gamma(w,y)=(zeta*w,y)`, `zeta^q=1`, and its
invariant ring is exactly `C[w^q,y]`. It need not preserve the selected chart
ring `T`. In chart coordinates its field action is

```text
Gamma(u,c) = (zeta^(-1)u,
              zeta^n*(c-beta(1/u)) + beta(zeta/u)).
```

This preserves the source map, so `A o Gamma=A` and `B o Gamma=B`. The chart
transition determinant is `det D(x,y)/D(u,c)=-q*u^(e-1)`. Applying the
chain rule to the invariant pair gives

```text
det D Gamma = zeta^(e-1),
Jac_(u,c)(A,B) o Gamma = zeta^(-(e-1))*Jac_(u,c)(A,B).
```

The forced monomial therefore has precisely the character required of a
Jacobian coefficient under the deck change of chart. Its character is a
canonical-form/determinant factor, not the character of a source polynomial.
When `e=1 mod q` it is trivial; otherwise it is generally nontrivial and is
still compatible with invariant `A,B`. The all-`ell` membership rows enforce
source invariance of the two outputs but do not turn their chart Jacobian
coefficient into an invariant scalar. Consequently this character test
produces no forbidden-source-character contradiction, even after all
membership rows are included. It also supplies no full-pair survivor: the
coefficient system remains unsolved.

## Closest control, falsifier, and boundary

The exact q>1 intersection result gives the sharp bookkeeping control:
`u^q=1/x` lies in `T intersect K_source` and is deck-invariant, but is not in
the image of the polynomial source ring. This falsifies replacing the exact
invariant-source membership rows by field invariance or stabilizer invariance.
It is not a Keller-pair control.

The character calculation is falsified if direct differentiation of the
displayed source/chart map fails to give `-q*u^(e-1)`, or if a proposed
admitted chart has deck action incompatible with `Phi o Gamma=Phi`. A claim
that the nonzero Jacobian forcing has a forbidden source character is
falsified by the chain-rule transformation above.

**First unresolved implication:** use the coefficient content of the complete
`P,Q` membership rows and exact Jacobian together to derive a genuine
incompatibility or construct a full pair. Character weights alone do neither.
No q=1 constant-J recurrence is used. No conclusion is made about other
charts, source-wide admission, literal output-ring integrality, W16, or JC2.
