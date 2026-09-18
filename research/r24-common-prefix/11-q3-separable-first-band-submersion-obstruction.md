# R27 packet 11 — separable first-band q=3 sources always have an affine critical point

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**. Companion checker: `check_q3_separable_first_band.py`.

Packet 09 showed that a fixed `q=3`, `ell=0` leaking source can shadow arbitrarily many literal native Keller rows while failing the mandatory Keller-component condition `(P_x,P_y)=(1)`. Packet 10 checked that the banked Briançon / Artal–Cassou-Noguès–Luengo submersions do not enter the finite-nonzero-face-root passport. This packet attacks the new submersion-coupled frontier directly and excludes an infinite native deformation class.

## 1. Native class

Put

```text
z = x^2 y,
H = y^2(z-1),
F(z)=z^2(z-1).
```

Then on `x != 0`,

```text
H = F(z)/x^4.
```

Consider

```text
P = G(H) + x a(H) f(z),                              (1)
```

where `G,a in C[H]`, `f in C[z]`, with

```text
deg G = r >= 2,
G'(0)=0,
a(0) != 0,
f(1) != 0.
```

For literal rectangle membership `[0,2r] x [0,3r]`, impose on every monomial `H^i z^j` occurring in `a(H)f(z)`

```text
1+2i+2j <= 2r,
3i+j <= 3r.                                          (2)
```

The northeast corner comes from the leading term of `G(H)`. In the R24 chart

```text
x=tZ,
y=t^-2 Z^-1,
Z=1+t^4 W,
```

one has

```text
H=W/Z^2,
z=Z,
P=G(W/Z^2)+t Z a(W/Z^2)f(Z).
```

Hence the terminal zeroth row is `A(W)=G(W)` and the first transverse row is

```text
A_1(W)=a(W) f(1).
```

At `W=0`, if `e=ord_0 G' >= 1`, then `ord_0 A_1=0`, so `ell=0`, `m=1`, `Delta=4`, and therefore

```text
q=(Delta-1)/m=3.
```

Thus (1) is a genuine infinite family inside the live `q=3`, `ell=0` passport, not merely a support control.

The factorization `a(H)f(z)` is the rank-one/separable first transverse band. Packet 11 excludes this entire band.

## 2. Critical-point equations

Use `(x,z)` as coordinates on `x != 0`; the change `(x,y)->(x,z=x^2y)` has Jacobian `x^2`, so a critical point in `(x,z)` is an affine critical point in `(x,y)`.

Write

```text
A(H)=a(H)-4H a'(H),
C(z)=f(z)F'(z)+4F(z)f'(z).                            (3)
```

Since `H_x|_z=-4H/x` and `H_z|_x=H F'/F`, exact differentiation gives

```text
P_x|_z = A(H)f(z) - 4H G'(H)/x.                      (4)
```

There is also the exact syzygy

```text
4F P_z|_x + x F' P_x|_z = x a(H) C(z).               (5)
```

Therefore it is enough to find `H,z,x` with

```text
C(z)=0,
x A(H)f(z)=4H G'(H),
x^4=F(z)/H.                                         (6)
```

## 3. A nonzero critical z-value is unavoidable

Set

```text
R(z)=F(z) f(z)^4.
```

Then

```text
R'(z)=f(z)^3 C(z).                                    (7)
```

The polynomial `R` has at least the two distinct roots `0` and `1`. If its distinct roots have multiplicities `m_1,...,m_k`, then the roots of `R'` sitting on `R=0` contribute exactly

```text
sum_i (m_i-1) = deg R-k
```

with multiplicity. But `deg R'=deg R-1`. Hence `R'` has exactly `k-1 >= 1` residual zeros, counted with multiplicity, away from `R=0`.

Choose one such zero `alpha`. By (7),

```text
C(alpha)=0,
F(alpha) != 0,
f(alpha) != 0.                                       (8)
```

This is the key point: the same two-root geometry `F=z^2(z-1)` that creates the finite face root forces a nontrivial critical value for every separable first band.

## 4. The H-equation always has a solution

Fix `alpha` as in (8). Equations (6) are compatible exactly when

```text
E_alpha(H)
 = F(alpha) f(alpha)^4 A(H)^4
   -256 H^5 G'(H)^4
 =0.                                                  (9)
```

Let `m=deg a` and `n=deg G'`. Because the leading coefficient of

```text
A(H)=a(H)-4Ha'(H)
```

is multiplied by `1-4m`, one has `deg A=m`. The two terms of (9) have degrees

```text
4m                  and                  5+4n,
```

which are incongruent modulo four. They cannot cancel at the top degree. Thus `E_alpha` is nonconstant.

Moreover

```text
E_alpha(0)=F(alpha)f(alpha)^4 a(0)^4 != 0.            (10)
```

By algebraic closedness choose a root `H_*` of `E_alpha`; (10) gives `H_* != 0`.

If `A(H_*)f(alpha) != 0`, define

```text
x_* = 4H_*G'(H_*)/(A(H_*)f(alpha)).                   (11)
```

Equation (9) gives `x_*^4=F(alpha)/H_*`. If `A(H_*)=0`, (9) also forces `G'(H_*)=0`; then choose any fourth root of `F(alpha)/H_*`. In either case equations (6) hold.

Finally set

```text
y_* = alpha/x_*^2.
```

Then `x_* != 0`, `z(x_*,y_*)=alpha`, and (4)-(5) give

```text
P_x(x_*,y_*)=P_y(x_*,y_*)=0.                          (12)
```

Therefore

```text
boxed:  every P of the form (1) has a nonempty affine critical locus.
```

In particular no such `P` can be a component of a Keller pair.

## 5. Consequence for the live q=3 programme

This eliminates all `q=3`, `ell=0` sources whose first native transverse band has tensor rank one in the natural `(H,z)` generators:

```text
A_1(H,z)=a(H)f(z).
```

It strictly contains packet 09's source `H^r+lambda x`, allows arbitrary lower `H`-terms in `G` consistent with `G'(0)=0`, and allows nonconstant native `H`- and `z`-dependence in the first transverse band, subject to (2).

The next hostile class is therefore genuinely nonseparable:

```text
P = G(H) + x Phi(H,z) + higher native t-bands,
```

with tensor rank of `Phi` at least two (or a higher band essential to removing the critical locus). For a general `Phi`, the same differentiation still yields the necessary critical equation

```text
F'(z) Phi(H,z) + 4F(z) partial_z Phi(H,z)=0,           (13)
```

and the companion equation

```text
F(z) (Phi-4H partial_H Phi)^4
 =256 H^5 G'(H)^4.                                    (14)
```

Equations (13)-(14) are the exact next finite algebraic target. The separable proof works because (13) loses all `H`-dependence and (14) becomes a nonconstant one-variable polynomial. The next step should determine whether the two curves (13)-(14) must intersect in the admissible torus for a general native `Phi`, or produce an explicit critical-point-free `q=3` control.

A bounded failed search is not a proof. A single exact critical-point-free control retires this submersion route and should immediately be sent to R28's generic-time / vertical-polar obstruction.

## 6. Scope and evidence

**AUTHOR-PROOF:** equations (3)-(14), the derivative-counting argument for `R`, the modulo-four degree separation in `E_alpha`, and the resulting no-submersion theorem for the separable class.

**EXACT-COMPUTATION-SCOPED:** `check_q3_separable_first_band.py` replays the coordinate derivatives and syzygy, checks the residual-root count for representative nonconstant `f`, verifies literal support/passport data in representative native samples, and checks the algebraic critical-point construction. The checker corroborates the displayed identities; it is not a substitute for the universal argument.

**Not proved:** the nonseparable rank-`>=2` first band, arbitrary higher native bands, the `ell=1` passport, the immersed `g=1` endpoint, a polynomial inverse, or a counterexample.