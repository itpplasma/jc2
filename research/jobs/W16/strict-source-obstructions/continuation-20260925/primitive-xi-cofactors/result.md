# Reduced derivative Bézout cofactors: exact form and denominator gap

**Disposition: exact reduction, no vertical-pole obstruction.** In the strict
selected-chart carrier, the unique reduced Bézout pair for `P_t,Q_t` is
obtained by one division of `Q_s` by `Q_t`. Its denominators can occur only
over roots of the common leading polynomial `r`. Those are precisely places
where the global `t`-degrees drop, so a cleared denominator vanishing there
does not contradict the specialized Jacobian. The full power, Jacobian, and
membership rows remain coupled; this calculation does not eliminate them.

## Scope and exact setup

Assume the reviewed strict Wronskian carrier over `C`:

```text
P,Q in I=C[t,st,s^2*t,c], c=s^3*t+s,
J_(s,t)(P,Q)=kappa in C*,
p=d*h, q=d*k, d>=1, h,k>=2, gcd(h,k)=1,
[t^p]P=a0=alpha*r(s)^h, [t^q]Q=b0=beta*r(s)^k,
alpha,beta in C*, r in C[s] nonzero.
```

For `F=P_t` and `G=Q_t`, the exact Jacobian identity is the polynomial
Bézout identity

```text
(-Q_s/kappa)*F + (P_s/kappa)*G = 1.                       (1)
```

Thus `F,G` are coprime in `C(s)[t]`. Since `deg_t F=p-1` and
`deg_t G=q-1`, there is a unique reduced pair `(u,v)` satisfying

```text
u*F+v*G=1,  deg_t(u)<q-1,  deg_t(v)<p-1.                 (2)
```

These are the standard Euclidean degree bounds. Under the stated setup,
`p,q>=2`, so `deg_t(P_t)=p-1>=1` and `deg_t(Q_t)=q-1>=1`.

## Exact computation of the reduced pair

Perform polynomial long division over `C(s)`:

```text
Q_s = H*Q_t + R_Q,       deg_t(R_Q)<q-1.
```

The quotient has degree at most one. Define

```text
u = -R_Q/kappa,
v = (P_s-H*P_t)/kappa.                                  (3)
```

Substitution into `J=P_sQ_t-P_tQ_s=kappa` gives `uP_t+vQ_t=1` exactly.
By construction `deg_t u<=q-2`. The leading coefficient of `H` is
`b0'/(q*b0)=r'/(d*r)`. Since `a0'/a0=h*r'/r` and `p=dh`, the degree-`p`
terms in `P_s-H P_t` cancel, so `deg_t v<=p-1`. In (3), if `v` had degree
`p-1`, then `vQ_t` would have degree `p+q-2`, while `uP_t` has degree at
most `p+q-3`; this contradicts their sum being 1. Hence `deg_t v<=p-2`.
Thus (3) is the reduced pair in (2); uniqueness follows by subtracting two
solutions, whose difference is `(K*Q_t,-K*P_t)` for some `K in C(s)[t]`.

For an explicit quotient, write
`Q_s=sum_(j=0)^q b_j'(s)t^(q-j)` and
`Q_t=sum_(j=0)^(q-1) (q-j)b_j(s)t^(q-j-1)`. Then

```text
H=H1*t+H0,
H1=b0'/(q*b0),
H0=(b1'-(q-1)*b1*H1)/(q*b0).                            (4)
```

The remainder is exactly `R_Q=Q_s-H Q_t`. Equations (3)-(4) are a complete
symbolic computation, not a finite-prefix approximation.

## Comparison with the polynomial cofactors and exact rows

The polynomial pair in (1) and the reduced pair satisfy

```text
u=-Q_s/kappa + (H/kappa)*Q_t,
v= P_s/kappa - (H/kappa)*P_t.                            (5)
```

The correction is a syzygy of `(P_t,Q_t)`. Therefore reducing cofactor
degrees does not produce a new identity: it changes the explicit
polynomial cofactors by the exact derivative syzygy (5). Differentiating
(1) in `s` and `t` gives the cross-derivative rows

```text
P_ss*Q_t + P_s*Q_st - P_st*Q_s - P_t*Q_ss = 0,
P_st*Q_t + P_s*Q_tt - P_tt*Q_s - P_t*Q_st = 0.         (6)
```

They also follow by differentiating `uP_t+vQ_t=1` after inserting (5); they
are consequences of the same constant-J equation, not additional
constraints.

The complete strict system still includes every coefficient of
`B^h-lambda*A^k=z^D G`, every source-Jacobian row, both cross-Jacobian
identities with `W`, and every literal membership row. In the notation
`F=t^M sum_m f_m(s)z^m`, the membership rows for each of `P,Q,W` are, for
all `0<=r0<=M` and integers `ell>=1`,

```text
sum_(m=0)^r0 (-1)^(r0-m)*binom(M-m,r0-m)
       *[s^(3*M-r0-2*m+ell)] f_m(s) = 0.                 (7)
```

Rows (7) constrain the original coefficient arrays. They do not assert that
the rational cofactors (3) lie in `I`, nor do they cancel denominators in
(4). The polynomial cofactors `-Q_s,P_s` need not themselves satisfy the
membership rows; membership is required of `P,Q,W`, not of their
derivatives.

## Denominator clearing and first gap

The only divisions in (4) are by `b0=beta*r^k`; hence a common denominator
for (3) is supported on roots of `r` (indeed the displayed two-step division
uses at most `b0^2`). Any reduced denominator `delta(s)` can therefore be
chosen with zeros only among roots of `r`. If `r(s0)=0`, both leading
coefficients `a0(s0),b0(s0)` vanish, so both global `t`-degrees drop on
that vertical fibre. Clearing denominators yields

```text
delta*u*P_t + delta*v*Q_t = delta.                       (8)
```

At `s=s0`, if `delta(s0)=0`, (8) reduces to `0=0`. This is consistent with
the degree drop. Meanwhile the original exact identity still gives
`P_s(s0,t)Q_t(s0,t)-P_t(s0,t)Q_s(s0,t)=kappa`; in particular the specialized
derivatives have no common affine root. A fibre-specific reduced Bézout pair
exists, but its degree bounds use the smaller specialized degrees and need
not be the specialization of (3). Thus denominator vanishing alone supplies
no impossible vertical pole.

The primitive-Xi hypothesis says the content of `Xi` in `C[s]` is a unit.
By the reviewed content theorem, no fibre has exactly one output identically
zero. It does not remove the possible roots of `r`: at each such root the
leading terms of both outputs vanish, while neither output is identically
zero. Consequently it does not repair the specialization gap in (8).

**First unresolved bridge.** One needs a new same-pair consequence of the
full convolution, all Jacobian/cross-Jacobian rows, and all membership rows
that controls the specialization or pole order of the reduced cofactors at
each root of `r` and contradicts the fiber-specific Bézout identity. No such
consequence follows from the reduced Euclidean identity or its denominator
clearing alone.

No pair is constructed or excluded. No selected-chart admission, transfer
to another chart, target-ring integrality, W16, or JC2 conclusion follows.
