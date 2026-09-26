# Full-array slope-degree discriminator

**Disposition: repeated roots are excluded within the dispatched strict
delta-one source profile.** The exact top `t`-coefficient row of the
same-pair Euler pullback forces the affine Wronskian slope to be linear.
Its only root is the marked profile root, with multiplicity one. Thus neither
repeated-root fiber branch occurs for a source satisfying this complete
profile. This does not exclude repeated roots for a more general affine
Wronskian source without the fixed top-array profile.

## Exact same-source calculation

Retain the dispatched unchanged pair `P,Q in I=C[t,st,s^2*t,c]`,
`c=s+s^3*t`, with `J(P,Q)=kappa!=0`, coprime `h,k>=2`, and the complete
strict delta-one arrays and actual degrees

```text
P=t^p A(s,1/t),  Q=t^q B(s,1/t),
p=d*h, q=d*k, d=2m>=6,
A_0(s)=alpha*(s-a0)^(m*h),
B_0(s)=beta*(s-a0)^(m*k), alpha,beta!=0.
```

Here `A_0=[t^p]P`, `B_0=[t^q]Q`, and these are the actual leading
coefficients, not coefficients of a truncated proxy. Keep all indices
`0..p`, `0..q`, `0..w`, all exact power and Jacobian rows, and every literal
membership row `H^P_j,H^Q_j` in the marked coordinate. The full-array
adapter gives, on this same pair,

```text
K=k*P_t*Q-h*P*Q_t=A(s)*t+B(s),
u=-K/kappa=F(s)*t+g(s),  F=-A/kappa,
D=u*d_s+V*d_t,  D(P)=hP,  D(Q)=kQ,
u_s+V_t=h+k.
```

The adapter also certifies that the slope is nonzero; this is not inferred
from the differential equation below. Set
`W=Q^h-lambda*P^k=t^w Gamma(s,1/t)`, with its actual nonzero leading
coefficient `Gamma_0(s)=c_0*(s-a0)^(m*L+1)`, where
`L=hk-h-k` and `c_0!=0`. The exact power identity and exact Jacobian give

```text
J(P,W)=h*kappa*Q^(h-1),
U0=-K=kappa*u=h*P*Q_t-k*Q*P_t,
Q^(h-1)*U0=P*W_t-k*W*P_t.
```

Here `deg_t(P*W_t-k*W*P_t)=p+w-1`: its leading coefficient is
`(w-k*p)*A_0*Gamma_0`, which is nonzero since
`w-k*p=-(p+q-2)!=0`. Also
`deg_t(Q^(h-1))=(h-1)q` and `p+w-1=(h-1)q+1`. Degree additivity in
`C[s][t]` therefore gives `deg_t U0=1`, hence `deg_t u=1` and `F!=0`. This uses the actual
nonzero endpoints `A_0,Gamma_0` and the full same-pair identities.

Integrating the divergence identity `u_s+V_t=h+k` in `t` gives
`V=-F'(s)*t^2/2 + (h+k-g'(s))*t + C(s)` for a polynomial `C`.
In the coefficient of `t^(p+1)` in `D(P)=hP`, only `F*t*d_s` and
`-F'*t^2/2*d_t` contribute. Therefore the exact highest row is

```text
F*A_0'-(p/2)*F'*A_0=0.                                  (1)
```

Since `p=2mh` is even and `A_0` is nonzero, (1) in `C(s)` gives
`A_0=c_P*F^(p/2)` for some `c_P!=0`. Comparing polynomial degrees,
`deg_s(A_0)=mh=p/2`, so `deg_s(F)=1`. Comparing zero divisors in this
identity gives

```text
F(s)=c_F*(s-a0),  c_F!=0.
```

The independent top row from `D(Q)=kQ` is
`F*B_0'-(q/2)*F'*B_0=0`; it yields
`B_0=c_Q*F^(q/2)`, consistent with the same actual root and degree.
Consequently the slope `A(s)=-kappa*F(s)` cannot have a repeated root
anywhere. This conclusion is before splitting according to `B(a0)=0` or
`B(a0)!=0`; both proposed repeated-root branches are absent in this profile.

## Scope and exact gap beyond it

The contradiction uses a coefficient of the complete same-pair derivation,
the actual degree endpoints `p,q`, and the fixed nonzero profile endpoints
`A_0,B_0`. No transverse germs are chosen. No literal membership condition
is dropped or replaced: every `H^P_j,H^Q_j`, including `j=0,p` and `j=0,q`,
remains imposed on these same arrays, as do all power/Jacobian rows. Those
conditions need not be separately eliminated because the same-source
highest-row consequence already forces a simple slope. No source-to-cover
transfer or change of the marked coordinate is used.

For a general polynomial pair with affine `K` but without
`A_0=alpha*(s-a0)^(p/2)` (and the corresponding actual-degree constraint),
(1) only gives `A_0=c_P*F^(p/2)` when `p` is even. It does not by itself
contradict `ord_a(F)>=2`; the exact missing implication there is a
profile-specific bound incompatible with `deg_s(A_0)=(p/2)deg_s(F)`, or a
separate elimination of the resulting full `R/J/H` system. This result makes
no generic repeated-root claim and does not change W16 status.
