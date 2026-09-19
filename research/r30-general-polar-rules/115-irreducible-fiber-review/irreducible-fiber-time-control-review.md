# Independent review: target-sheared irreducible-fibre control

19 September 2026. Independent review of
`114-irreducible-fiber-lane/irreducible-fiber-time-control.md`.

## Frozen input and verdict

**VERDICT: PASS WITH SCOPE.** The displayed target-sheared family, its fibre
normalization, generic time form, projective valuation, field degree, and
absence of finite-valued boundary ends are correct. The note also identifies
the first unsupported arbitrary-source implication at the right place. It
does not use, or silently recover, an RNS support/degree/approximate-root
hypothesis.

The review was made against the current shared worktree with
`HEAD=6b54d27bfbd56c31a28c56933a2341a2014f767f`. The reviewed note was
untracked at review time; its SHA-256 was

```text
f79600133f056fed83bc944381c31b2024766909d83c6ee7d24c4f24832bb932
```

The note's historical header names `main@a3cedb1...`; that is not the current
HEAD, so the digest above is the reproducibility anchor for this review. This
is bookkeeping only and does not affect the mathematics below.

## Exact replay

A one-off SymPy 1.14.0 calculation used a generic degree-four

```text
h(T)=a0+a1*T+a2*T^2+a3*T^3+a4*T^4
```

and independently formed the displayed expressions. It returned

```text
J(P_h,Q_h) = 1;  J_(u,y)(P_h,Q_h) = 1
P_h(x(U,V),y(U,V))-U = 0
Q_h(x(U,V),y(U,V))-V = 0
x(U=P_h,V=Q_h)-x = 0
y(U=P_h,V=Q_h)-y = 0
P_h(t-(c-psi(t))^2,c-psi(t))-c = 0
(t-(c-psi(t))^2)+(c-psi(t))^2-t = 0.
```

These are only spot checks; the proof is the direct polynomial calculation,
which does not depend on the degree of `h` and therefore covers degree drops
in `psi_h` as well.

## Algebra and fibres

Writing `u=x+y^2`, `psi_h(T)=T^2+h(-T)`, one has

```text
P_h=y+psi_h(u),  Q_h=-u.
```

In `(u,y)` coordinates, `P_u=psi_h'(u)`, `P_y=1`, `Q_u=-1`, and `Q_y=0`,
so the Jacobian is exactly `1`. The inverse in the note,

```text
u=-V,  y=U-psi_h(-V),  x=-V-(U-psi_h(-V))^2,
```

has both compositions correct. Thus this is an actual polynomial
automorphism, not a rational or truncated control.

For every `c in C`, the source-coordinate change identifies

```text
C[x,y]/(P_h-c) = C[u,y]/(y+psi_h(u)-c) ~= C[u].
```

Hence every affine fibre is smooth, irreducible, geometrically integral, and
reduced. The parametrization in the note is the closed graph isomorphism

```text
t |-> (x,y)=(t-(c-psi_h(t))^2, c-psi_h(t)),
```

with inverse `t=x+y^2`; no RNS chart or external normalization theorem is
being used.

## Generic time and complete boundary

With `K=C(p)`, the generic fibre has coordinate ring `K[t]`, function field

```text
L=K(t),  u=t,  y=p-psi_h(t),  Q_h=-t.
```

The relative derivation is `delta(t)=-1`, hence `delta(Q_h)=1`, and the
canonical relative time form is `eta=dQ_h=-dt`. On the smooth projective
model `P^1_K`, put `z=1/t`; then

```text
eta=z^(-2) dz,  ord_infinity(eta)=-2,
E=max(-ord(eta)-1,0)[infinity]=[infinity],  nu=deg(E)=1.
```

The only boundary point is `infinity`, where `Q_h` has a simple pole. Thus
`[L:K(Q_h)]=1`, there are no finite-valued boundary ends, and the strict
plane budget specializes to `sum e_beta <= nu-1=0` over each finite value.
With `g=0`, `b_p=1`, and `b_f=0`, the stated Riemann--Hurwitz check is
`0=1+2*0+1-2`. The kernel of `delta=-d/dt` is `K`, so every rational time is

```text
R=-t+a(p),  a(p) in K,
```

and has the same single simple pole at infinity. The note is therefore right
that adding a function of `P_h` cannot create or remove a generic-fibre end.

## Scope and first open bridge

The first unsupported implication is correctly stated as the attempted
promotion, for an arbitrary transformed Keller pair,

```text
all affine fibres P-c irreducible and J(P,Q)!=0
    ==> one-place normalized generic fibre with Q of degree one.
```

Irreducibility of affine fibres alone does not supply the genus, number of
points at infinity, time pole divisor, or degree of `Q` on the normalized
generic fibre. The explicit family gets all four facts from its polynomial
coordinate inverse, not from irreducibility. The Kaliman target-shear warning
is used only as a scope control; no RNS support, coprime degree sector,
passport, approximate-root ladder, minimality, or RNS-to-chart bridge enters
the calculation. The note consequently makes no universal irreducible-fibre
theorem or JC2 conclusion.

No mathematical repair is required. The historical-HEAD/digest discrepancy
should merely remain visible if the note is later frozen or promoted.
