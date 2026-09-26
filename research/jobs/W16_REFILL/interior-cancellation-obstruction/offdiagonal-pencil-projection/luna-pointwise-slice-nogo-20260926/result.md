# Pointwise exceptional slice cannot exclude finite collisions

26 September 2026. Consumer `W16_SCOPE_ASSEMBLY`. Scoped no-go for any
exceptional-root argument that uses only the Keller coefficient equations
evaluated at that root. This is not a result about complete Keller pairs and
does not close the saturated endpoint task.

Let `c0=0`, and consider the slice polynomials and transverse derivatives

```text
p(y)=y^2-1,       q(y)=y^3-y,
u(y)=-1,           v(y)=-3y/2.
```

The slice has a genuine ordered finite collision, `p(1)=p(-1)` and
`q(1)=q(-1)`, while

```text
u q' - p' v = -(3y^2-1) + 3y^2 = 1
```

identically. Consequently, for the first-order coefficient data
`P(0,y)=p`, `Q(0,y)=q`, `P_c(0,y)=u`, `Q_c(0,y)=v`, every coefficient row of
`P_c Q_y-P_y Q_c=1` holds at `c=0`; equivalently the evaluated full row
system (K) is satisfied there. The slice derivatives are coprime, so this is
also consistent with the necessary unimodular-frame condition obtained by
evaluating (K) at an exceptional parameter.

This shows exactly why the pointwise exceptional-root consequences (including
the first row and its differentiated special cases) cannot alone imply that
the finite off-diagonal fibre is empty. It says nothing about branches at
infinity: no endpoint, simultaneous-escape, or root-of-unity branch has been
discarded or classified here. Those require the full saturated closure.

The limitation is material. The naive polynomial extensions
`P=p+cu`, `Q=q+cv` have Jacobian `1+3c/2`, not a constant. Thus these data
are not a Keller pair, do not satisfy the full coefficient identities as
polynomial identities in `c`, and are not a counterexample or a falsifier of
a theorem using all rows. They only falsify the narrower inference from
pointwise rows at `c0` to an empty finite fibre. To advance the assigned task,
one must use the off-root coefficient recurrences in (K) together with the
actual arrays, then separately retain and test every saturated projective
branch over `Sigma`.

No source or cover transfer, prime substitution, injectivity conclusion, or
promotion is made. An exact full-array relation excluding such collisions,
or a full-array no-go, remains open.
