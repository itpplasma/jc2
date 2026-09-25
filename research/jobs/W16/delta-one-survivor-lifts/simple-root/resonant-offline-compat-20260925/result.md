# Resonant simple-root: first off-line compatibility and a prefix control

**Disposition:** the first coupled off-line test is compatible in one exact
`d=6,h=2,k=3` control. It does not provide a full solution: the constructed
same-source pair next fails the global power row at `t^33` (and Jacobian at
`s^2 t^0`). No parameter-uniform obstruction was found.

## Scope and general first-order relations

Use the reviewed actual carrier `S=C[s,t]`,
`I=C[t,st,s^2*t,c]`, `c=s+s^3*t`, with one unchanged pair `P,Q in I`.
For the resonant simple-root branch set `x=s-a`, and write its Taylor data
at the actual affine line `L_a=V(s-a)` as

```text
P=p+x*r+x^2*U+...,   Q=q+x*v+x^2*V+...,
W=Q^h-lambda*P^k=W0+x*W1+x^2*W2+... .
```

Here `W0=q^h-lambda*p^k` and
`W1=h*q^(h-1)*v-lambda*k*p^(k-1)*r`. The full Jacobian equations at
orders `x^0,x^1` are

```text
r*q' - p'*v = kappa,
2*U*q' - 2*p'*V + r*v' - r'*v = 0.                 (J0,J1)
```

The first normal coefficient of the exact bracket identity
`P_s*W_t-P_t*W_s=h*kappa*Q^(h-1)` gives the compatibility relation

```text
r*W0' - p'*W1 = h*kappa*q^(h-1).                   (C0)
```

At the next order it gives

```text
2*U*W0' + r*W1' - r'*W1 - 2*p'*W2
    = h*kappa*(h-1)*q^(h-2)*v.                     (C1)
```

These are exact polynomial identities in the unchanged source coordinate
`t`; they follow by differentiating the same-pair power identity and using
the full Jacobian, not by separately choosing a mate. The first off-line
support test is also exact: the ODE gives
`W0` degree at most `w-1`, and its top coefficient is
`G0(s)=const*(s-a)^(m*L+1)` where `L=hk-h-k>=1`, `m=d/2>=3`. Hence
`G0'(a)=0`, so `[t^w]W1=0` is required. In a solution the stronger complete
conditions are `deg_t(W0+x*W1+...)<=w` coefficientwise at every order.

The `J1` identity alone is not the support equation: `J1` contains `U,V`,
while `[t^w]W1=0` contains `r,v`. Relation (C0) couples the normal first
derivatives to the first power coefficient; (C1) is the next exact bridge
involving the `J1`-determined second jets and the next power coefficient.

## Exact prefix control at `a=0`

Take `d=6,h=2,k=3,n=4,N=2`, so `w=8`, `D=28`, and `lambda=1`:

```text
p=t^4+t^3-t+31/64,
q=t^6+(3/2)t^5+(3/8)t^4-(25/16)t^3+t/16,
r=-4*(876t^2+1713t+1052)/2641,
v=-3*(7008t^4+17208t^3+14392t^2-571t-3872)/10564.
```

The line has a collision at `t=1,-1`, with `(p,q)=(95/64,11/8)` at both
points. Exact identities give

```text
W0=q^2-p^3, deg(W0)=7;
W1=2*q*v-3*p^2*r
   =3*(1994944t^5+5677600t^4+4156672t^3-1628084t^2
       -2404239t+1010972)/2704384, deg(W1)=5;
r*q'-p'*v=1;
r*W0'-p'*W1=2*q.
```

Thus the line power identity, `J0`, (C0), and the first off-line support
condition `[t^8]W1=0` all hold. Choose

```text
T=3069504t^5+12772080t^4+22111068t^3+19865535t^2+9266128t+1508011,
U=24*(876t^2+1713t+1052)*T/18420660721,
V=9*(7008t^4+17208t^3+14392t^2-571t-3872)*T/36841321442.
```

Direct exact multiplication verifies `J1=0`. Realize this same jet and the
high leading forms in the literal chart ring by

```text
P=p+c*r+s^6*t^12+c^2*U,
Q=q+c*v+s^9*t^18+c^2*V,     c=s+s^3*t.
```

All literal membership rows hold, since `p,q,U,V in C[t]`, the terms
`c*r,c*v,c^2*U,c^2*V` lie in `(c)`,
`s^6*t^12=(s^2*t)^3*t^9`, and
`s^9*t^18=(s^2*t)^4*(s*t)*t^13`. Thus `P,Q in I` exactly, not just modulo a
finite jet. The same pair has the stated line restriction and Taylor jets.

An exact expansion gives `J-1` coefficients of `s^0` and `s^1` identically
zero, but `[s^2*t^0](J-1)=-70424856/6974881`. Also `Q^2-P^3` has `t`-degree
33 and

```text
[t^33](Q^2-P^3)=-193599756288*s^18/18420660721 != 0,
```

with all coefficients of `t^34,t^35,t^36` zero. Since the full identity
requires `deg_t(Q^2-P^3)<=w=8`, this is the first nonzero forbidden global
power coefficient in descending `t` degree for this extension. The control
passes the first coupled off-line test, but is not a full `R/J/H` solution.

## Verification and limits

`verify_prefix.py` uses exact rational SymPy arithmetic and checks the line
collision, `W0/W1`, `J0/J1`, (C0), all-row `I` membership certificates,
and the two stated next failures. It passes. This is a finite prefix
control, not a Keller pair, not a uniform construction, and not evidence
that the full resonant system is consistent. The same-line injectivity
route remains unavailable by the separately reviewed divisibility no-go.

Inputs: the reviewed simple-root full-array statement and the frozen
`resonant-line-nogo-20260925` packet. See `freeze.json` for exact hashes.
