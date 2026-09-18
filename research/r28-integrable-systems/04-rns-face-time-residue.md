# R28 packet 04 — the canonical time residue vanishes on the R24 face-root branches

18 September 2026. **AUTHOR-PROOF.** Terminal verdict: **JC2 OPEN**. This packet tests packet 03 on the live R24/R27 terminal chart and records a negative control: the first residue coordinate of the canonical generic time form does **not** see the split nonzero face-root branches.

## 1. Literal R24 chart

Use the established maximal-span R24 chart

```text
x=t z,
y=t^(-2) z^(-1),
u=2d,
v>u,
delta=2v-u=2(v-d),
F(t,z)=t^(r delta) P(tz,t^(-2)z^(-1)).
```

The face coefficient is

```text
C(z)=z^(d-v) f(z),
deg f=d,
f(0)!=0,
```

and every nonzero root `alpha` of `f` is simple in this packet. On the generic fibre write `P=p`, with `p` transcendental over `C`; equivalently

```text
F(t,z)=p t^(r delta).                                 (1)
```

The R24 common-prefix theorem gives a degree-`r` local Weierstrass factor at every such `alpha`, centered at `zbar(t)`, whose nontrivial coefficients start in the weighted orders `k delta`. After the scaling

```text
z=zbar(t)+t^delta xi,                                 (2)
```

the leading local equation is a monic degree-`r` polynomial

```text
Phi_p(xi)=xi^r+A_2 xi^(r-2)+...+A_r-c p.              (3)
```

Here `c!=0`; the exact `A_k` are irrelevant.

Because `p` is transcendental, `Phi_p` is separable. Indeed its discriminant is a polynomial in `p` which is not identically zero: translating only the constant term of a monic degree-`r` polynomial cannot make every member of the pencil inseparable in characteristic zero. Consequently the `r` roots in (2) are distinct at leading order. For each generic-fibre branch `z_i(t)`, therefore,

```text
ord_t(z_i-z_j)=delta       (i!=j),
ord_t F_z(t,z_i(t))=delta(r-1).                       (4)
```

This is the only branch-splitting input used below.

## 2. Exact chart formula for the canonical time differential

Packet 03 defines the `P`-only differential `eta_P` by

```text
eta_P(J(P,-))=1,
```

equivalently `dP wedge eta_P=dx wedge dy`.

The toric chart has exact Jacobian

```text
dx wedge dy = t^(-2) z^(-1) dt wedge dz.              (5)
```

Since `P=t^(-r delta)F`, differentiation at fixed `t` gives

```text
P_z=t^(-r delta)F_z.                                  (6)
```

Restricting to a branch of the generic fibre and using `t` as local parameter,

```text
boxed:
eta_P = - t^(r delta-2) z^(-1) / F_z  dt.             (7)
```

This formula is exact; it does not use a putative polynomial mate.

## 3. Face-root residue is forced to vanish

At a nonzero simple face root `alpha`, `z_i(t)` tends to `alpha`, so `z_i^(-1)` is a unit. Insert (4) into (7):

```text
ord_t eta_P
 = r delta-2-delta(r-1)
 = delta-2.                                            (8)
```

In the R24 sector `u=2d>0` and `v>u`, hence

```text
delta=2(v-d)>=2(d+1)>=4.                              (9)
```

Therefore every such branch satisfies

```text
boxed:
ord_t eta_P >= 2,
Res_(z_i)(eta_P)=0.                                   (10)
```

So the first residue filter of packet 03 is **automatically silent** on precisely the split nonzero face-root branches which drive the R24 common-prefix/leakage analysis.

This is a useful negative result: the generic-time route survives as a global mechanism, but it cannot close the current terminal survivor by merely re-reading the same face roots with `eta_P`.

## 4. What remains of the generic-time route

Equation (10) leaves two genuinely different possibilities.

1. **Other infinity places.** The generic fibre can have toric endpoint/other-face places not represented by the nonzero roots of `f`. Their residues must be computed before declaring the residue stage empty.

2. **Second-kind class.** Even if every infinity residue vanishes, `eta_P` can represent a nonzero class in the second-kind part of `H^1_dR` of the compact generic fibre. Packet 03 already warns that zero residues are not equivalent to rational exactness.

Thus the best next use of R28 is not another face-root residue calculation. It is to construct the compactified generic-fibre divisor of `eta_P` from the **full** Newton boundary, including `z=0`, `z=infinity`, and every other face, and then perform Hermite/de-Rham reduction. This is global and is not refuted by the arbitrary-depth finite-row saturation controls.

## 5. Interaction with the R27 primary

R27 packet 08 has already reduced first leakage to `ell in {0,1}`; the native `q=3` chain is a valid remaining local problem. The present calculation says something different: the most obvious new R28 residue observable is identically zero on the R24 face-root cluster and therefore should **not** displace the q=3 native chain unless the missing endpoint/second-kind computation produces a genuinely instance-varying obstruction.

For the `(r,s)=(2,3)` terminal sector, leakage is already absent. Packet 04 therefore points to a clean fork for its immersed `g=1` survivor:

```text
(A) compute eta_P at the remaining infinity places / second-kind class;
(B) continue the existing immersed endpoint geometry.
```

Repeating the nonzero face-root residue calculation is retired by (10).

## 6. Scope

Established here at **AUTHOR-PROOF** scope, conditional on the already-bankable R24 local Weierstrass/common-prefix setup:

- exact chart identity (7);
- generic leading separation (4) over `C(p)`;
- the universal face-root order `ord_t eta_P=delta-2`;
- residue vanishing (10) in the live R24 sector.

Not established: residue vanishing at all infinity places, rational exactness of `eta_P`, vanishing of its second-kind class, polynomial descent of a rational time, closure of the immersed `(2,3)` endpoint, a polynomial inverse, or a Keller counterexample.
