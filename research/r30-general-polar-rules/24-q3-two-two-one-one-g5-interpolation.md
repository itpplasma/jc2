# R30 note 24 — q=3 `[2,2,1,1]` two-double-zero interpolation and `g5`

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED; independent
review pending.** The q=3 frontier and unrestricted JC2 remain **OPEN**.
Companion checker:
`check_q3_two-two-one-one_g5_interpolation.py`.

This is the next bounded checkpoint after note 22. It treats only the legal
two-double-zero stratum

```text
A0=(u-a)^2*(u-a-h)^2*(u-c)*(u-d),
B0=beta*(u-a)*(u-a-h),
```

with all four positions distinct, `lambda != 0`, the literal packet-13 bands,
the submersion hypothesis, and the fixed 24-unit polar budget. The previous
genus/delta bridge gives `I_a+I_(a+h)=24` and both contacts at least six, so
the two `g5` equations are necessary. This note derives their exact generic
position fingerprints and isolates the rank-drop `S=1` stratum. It does not
saturate or close the simultaneous-`g5` system.

## 1. Legal normalization and literal packet

Use only the weighted scaling

```text
u=h*u_tilde,   s=h^(1/2)*s_tilde,   beta=h^(7/2)*b_tilde,
```

which is legal because `h != 0`. Drop tildes and retain the rescaled absolute
position `a`; do not translate the source root to zero. Write the two simple
root offsets as `k,l` and use

```text
S=k+l,   P=k*l,   R=1-S+P=(1-k)*(1-l),   T=b^2.
```

The root-separation conditions are retained as

```text
b*P*R*(S^2-4*P) != 0.                              (1)
```

The discriminant factor is not divided out. The packet is reconstructed in
the global coordinate `u` from

```text
t=u-a,
A0=t^2*(t-1)^2*(t^2-S*t+P),
B0=b*t*(t-1),

C0=C_0+C_1*u+C_2*u^2-2*a4*u^3-2*a5*u^4-2*u^5,
D0=d_0-b*u,
E0=u^4+a5*u^3+a4*u^2-(C_2+a3)*u-(C_1+a2),          (2)
```

where `a_i` are the actual coefficients of the displayed global `A0`. The
leakage scalar is retained as

```text
lambda=b1+d0=d0-b*(2*a+1) != 0.                    (3)
```

The use of `t=u-a` in the calculation below is only a local expansion of the
global packet (2), not an assumption of translation covariance.

## 2. Exact `J2/J3` interpolation and the rank drop

At the two double roots, the local packet data are

```text
             root a                 root a+1
W=A0''/2       P                       R
A3=[x^3]A0    -2*P-S                  2*P-3*S+4
q=B0'          -b                      b.             (4)
```

After moving the fixed packet tails to the right-hand side, the four exact
equations `J2=J3=0` are affine-linear in
`(C_0,C_1,C_2,d_0)`. Their coefficient matrix is

```text
M = [ 1,       a,       a^2,          0 ]
    [ 0,   b/(2*P),     a*b/P,        1 ]
    [ 1,     a+1,     (a+1)^2,         0 ]
    [ 0, -b/(2*R), -b*(a+1)/R,         1 ].          (5)
```

The exact determinant is

```text
det(M)=b*(1-S)/(2*P*R).                              (6)
```

Thus the generic interpolation divides only by the explicitly legal factors
`b`, `P`, `R`, and `1-S`. No `a`, `a+1`, discriminant, or `lambda` factor is
divided out.

The rank-drop slice `S=1` is kept separate. Computing the four-by-four minors
of the augmented matrix `[M | rhs]` at `S=1` gives, in checker column order,

```text
a^2*b*(a+1)^2/P,
a*b*(a+1)*(2*a+1)/P,
a*b*(a+1)/P,
-a*b^2*(a+1)/(2*P^2),
0.                                                   (7)
```

On the legal rank-drop locus `b*P != 0`, compatibility therefore forces

```text
a*(a+1)=0.                                           (8)
```

The two slices `S=1,a=0` and `S=1,a=-1` require a separate later-contact
calculation; the generic solution and fingerprints below do not silently
include them.

## 3. Generic exact `g5` residuals

Assume now `S != 1` in addition to (1). Let `rho` be either `a` or `a+1`,
and expand the global packet at `u=rho+x`. If `W=[x^2]A0`,
`A3=[x^3]A0`, `q=[x]B0`, and `C1loc=[x]C0`, the first two stationary
coefficients are solved by

```text
t1=-q/(2*W),
t2=-(3*A3*t1^2+2*b*t1+C1loc)/(2*W).                (9)
```

The truncated critical graph has `Psi_u=O(s^3)`, so stationarity makes the
critical-value error `O(s^6)`. Since the order-four Euler coefficient is
resonant, the next coefficient is exactly

```text
g5=-[s^5] Psi(s,t1*s+t2*s^2).                         (10)
```

Substitute the unique generic solution of (5) into the literal packet and
factor the legal nonzero `b`. Replace `b^2` by `T`. The resulting primitive
residual polynomials, denoted `Q_a(a,S,P,T)` and
`Q_(a+1)(a,S,P,T)`, have the exact fingerprints

```text
root       total degree   terms   (deg_a,deg_S,deg_P,deg_T)
a               15         193          (4,9,10,2)
a+1             15         235          (4,9,10,2).  (11)
```

Up to nonzero rational scalar factors, the corresponding rational coefficients
have denominators

```text
g5(a)   : (S-1)^2*P^7*R^4,
g5(a+1): (S-1)^2*P^4*R^7.                            (12)
```

The packet leakage numerator after the same substitution is `b*L`, with
denominator supported on `(S-1)*P^2*R^2`; the primitive `L(a,S,P,T)` has
fingerprint

```text
total degree 6,  terms 17,  (deg_a,deg_S,deg_P,deg_T)=(2,3,4,1). (13)
```

The legal leakage condition is `L != 0`; it is retained and never inverted.
The exact generic simultaneous-contact problem is therefore the displayed
finite polynomial system

```text
Q_a=0,  Q_(a+1)=0,
b*P*R*(S^2-4*P)*(S-1)*L != 0,                      (14)
```

not an already-closed or saturated system.

## Scope and failure criterion

The checker performs an exact characteristic-zero Sage replay of (2), verifies
the packet bidegree bands, derives (5)--(8), generates (9)--(12), and checks
the leakage fingerprint (13). It uses no finite-field sampling, generic-
dimension inference, or translated normal form.

The first open step is classification of (14), together with the two legal
rank-drop slices in (8). A legal solution of (14), a missed rank-drop branch,
or a missing packet denominator is the explicit failure criterion for this
checkpoint. No claim is made about `g6` or later contacts, other multiplicity
partitions, or unrestricted JC2.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-two-one-one_g5_interpolation.py
```
