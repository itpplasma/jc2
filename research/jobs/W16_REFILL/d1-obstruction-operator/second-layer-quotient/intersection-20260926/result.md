# (2,3) second-layer slice attached to the full finite array

26 September 2026. Consumer `W16_INTEGRALITY`. This is an exact finite
reformulation of the requested intersection, with a precise remaining block;
it is not a full-array exclusion or a compatible array.

## Scope and second-layer parameterization

Keep the selected literal source and chart from the frozen strict-membership
packet, with `d>=3`, `(h,k)=(2,3)`, `p=2d`, `q=3d`, `L=1`, `w=d+2`,
`D=5d-2`, and

```text
f=alpha*r^2, b=beta*r^3, g=gamma*r*S,
S'/S=(2/d)r'/r, alpha*beta*gamma!=0, S|r.
```

All divisibility statements are in `C[s]`. Retain the first-row ODE variable
`Z=G1/g-(w/p)A1/f` and the full arrays
`A=sum_(i=0)^p A_i z^i`, `B=sum_(i=0)^q B_i z^i`,
`G=sum_(i=0)^w G_i z^i`. The exact second-layer test already established in
the parent packet specializes to

```text
A1=r*J,
F=(w-1)/w*A1*Z + (w/p-1)/2*A1^2/f,
A2=-F+(r/S)*T,                         T in C[s].
```

Here `F` is polynomial under the stated ODE hypotheses and `r/S` is a
polynomial. This is the entire polynomial R2/J2 locus: every `T` gives the
J2-compatible `G2`, and every allowed `A2` has this form. No leading
coefficient of a jet, root factor, `kappa`, or `w-p` is inverted. The
nonzero source Jacobian parameter remains the explicit condition
`kappa!=0` in every Jacobian row and endpoint below.

The corresponding coefficients, without rational ambiguity, are

```text
B1=(3/2)(b/f)A1,
G1=g*(Z+(w/p)A1/f),
B2=(3/2)(b/f)A2+(3/8)(b/f^2)A1^2,
G2=(w/p)(g/f)A2+(w-1)/p*(g/f)A1*Z
   +(w/p)(w/p-1)/2*(g/f^2)A1^2+C*(g/S), C in C.
```

After substituting `A1=rJ` and the displayed `A2`, these are polynomials.
The parameter `C` is retained; it is not set to zero.

## Exact cap intersection

The next literal P and Q rows impose, on this same `T`,

```text
deg(s^4*A2-(p-1)*s^2*A1+binom(p,2)*f) <= 3p-2,
deg(s^4*B2-(q-1)*s^2*B1+binom(q,2)*b) <= 3q-2.
```

The next W row, when included, is

```text
deg(s^4*G2-(w-1)*s^2*G1+binom(w,2)*g) <= 3w-2.
```

Its coefficient of `C` is within this bound under `deg(r)<=3d`, as in the
reviewed packet. The earlier P caps imply `deg(A2)<=3p-4`, so the first
displayed inequality is also a finite coefficient condition on `T`; the Q
and W inequalities are finite coefficient conditions on that same `T,C`.
They must be intersected with every other literal membership row `H^P_j,
H^Q_j` of the packet.

No rows of the common-power array are dropped: require coefficientwise

```text
B^2-lambda*A^3 = z^D*G
```

through its full support, including the mandatory coefficient equation
`G2=[z^(D+2)](B^2-lambda*A^3)`. No Jacobian row is dropped either: require
for every `m>=0` through the finite support

```text
sum_(i+j=m)((w-j)*A_i'*G_j-(p-i)*A_i*G_j')
  = 2*kappa*[z^(m-1)]B,
kappa!=0.
```

Finally, in ordinary-t coefficients (so `a_l=A_(p-l)`,
`b_l=B_(q-l)`, `g_l=G_(w-l)`), retain the low ordinary-t Jacobian endpoint
and the high array endpoints:

```text
kappa=a0'*b1-a1*b0',       g0=b0^2-lambda*a0^3,
B_q^2-lambda*A_p^3=G_w,
A_p'*G_(w-1)-A_(p-1)*G_w'=2*kappa*B_q.
```

Here `g0=G_w`, so the low coefficient identity and the high array power
identity are the same power endpoint in the two index conventions. They are
both shown to make that identification explicit. The Jacobian endpoint
`kappa=a0'*b1-a1*b0'` uses ordinary-t low coefficients, while the other
Jacobian endpoint uses the displayed high array coefficients. None is
inferred from the second-layer formulas.

## Outcome and precise block

This leaves a finite coefficient system with the exact A2 residue built in:
variables are `J,T,C` and all remaining coefficients of `A,B,G`; equations
are the full R/J identities and both endpoints; inequalities are every
literal membership cap; and `kappa!=0` is preserved. The A2 slice is now
explicitly attached to those constraints without localizing at a possibly
zero coefficient. However, neither the caps nor the endpoint equations have
been eliminated against the remaining full arrays here. The universal
feasibility question for that bounded system is exactly the unresolved
same-pair coefficient problem. No claim that it is empty, nonempty, or
determines a resonance parameter follows.

**Precise block:** an exact elimination or a certified feasible/infeasible
specialization of this full bounded system is still needed to turn this
intersection into a new full-array narrowing. In particular, the present
work does not prove that a `T` satisfying the next caps extends to all R/J/H
rows and endpoints, and does not prove that none does. The literal source,
marked coordinate, all source hypotheses, both endpoints, and `kappa!=0`
remain as specified above.
