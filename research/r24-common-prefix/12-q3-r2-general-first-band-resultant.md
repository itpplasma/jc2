# R27 packet 12 — the general r=2 first-band q=3 source is not a submersion

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains **OPEN**. Companion checker: `check_q3_r2_general_first_band.py`.

Packet 11 excludes every separable/rank-one first transverse band. The smallest genuinely nonseparable case occurs at source exponent `r=2`. In the natural native generators

```text
z=x^2y,
H=y^2(z-1),
F=z^2(z-1),
```

the complete terminal-order-one band inside the literal `[0,4] x [0,6]` rectangle is linear in `1,H,z`. This packet treats that entire band at once.

## 1. Source and q=3 passport

Let

```text
P = g H^2 + c + x Phi(H,z),
g != 0,
Phi(H,z)=A+B H+C z,                                   (1)
```

and assume

```text
A+C != 0.                                             (2)
```

Every displayed monomial lies in `[0,4] x [0,6]`. In the R24 chart

```text
x=tZ,
y=t^-2 Z^-1,
Z=1+t^4 W,
```

one has `H=W/Z^2`, `z=Z`, so

```text
[t^0]P = g W^2+c,
[t^1]P = A+C+B W.
```

Thus the derivative gcd has a simple root at `W=0`, the first transverse row is nonzero there by (2), and

```text
e=1,
ell=0,
m=1,
Delta=4,
q=3.
```

So (1) is the full linear/nonseparable first-band extension of packet 09 at `r=2` within the `(H,z)` native algebra.

This packet does **not** include independent terminal-order `t^2,t^3,t^4,...` bands; those remain the next deformation problem.

## 2. Critical equations

On `x!=0`, use `(x,z)` and `H=F/x^4`. For a general first band `Phi(H,z)`, packet 11's differentiation gives

```text
C_1(H,z)=(F' Phi+4F Phi_z)/z,
D(H,z)=Phi-4H Phi_H,                                  (3)
```

where division by `z` is exact because `F=z^2(z-1)`. A critical point with `H F !=0` is obtained from a common zero of

```text
C_1(H,z)=0,
E(H,z)=F(z) D(H,z)^4-256 H^5 G'(H)^4=0.              (4)
```

Here `G(H)=gH^2+c`, hence `G'=2gH`; therefore

```text
C_1
 = 7C z^2 +(3A+3BH-6C)z-2A-2BH,                     (5)

D=A-3BH+Cz,                                           (6)

E=z^2(z-1)(A-3BH+Cz)^4-4096 g^4 H^9.                (7)
```

If `H!=0`, equation (7) itself excludes `z=0,1`, because at either point

```text
E=-4096 g^4 H^9 !=0.                                  (8)
```

Thus every nonzero-H common zero of (5),(7) is automatically in the admissible torus.

## 3. Exact resultant

Assume first `C!=0`. Then (5) has fixed degree two in `z` with leading coefficient `7C`, while (7) has fixed degree seven with leading coefficient `C^4`; specialization cannot create a spurious zero of the resultant merely by degree drop.

Let

```text
R(H)=Res_z(C_1,E).
```

Exact elimination gives a degree-18 polynomial. The two coefficients needed for the argument are

```text
[H^0]R = 1024 A^6 C^4 (A+C)^5,                       (9)

[H^18]R = 1024*13492928512 C^7 g^8.                  (10)
```

### Case A != 0

Under `C!=0`, `g!=0` and (2), both (9) and (10) are nonzero. Hence `R(H)` is nonconstant with nonzero constant term. Over `C` it has a root

```text
H_* !=0.
```

Because both z-degrees are fixed, `R(H_*)=0` gives a finite common root `z_*` of (5),(7). By (8), `F(z_*)!=0`.

### Case A=0, B!=0

Condition (2) gives `C!=0`. Exact elimination factors

```text
R(H)=H^6 S(H),                                        (11)
```

where `deg S=12` and

```text
S(0)=1024*625 B^6 C^9 !=0,

[H^12]S=1024*13492928512 C^7 g^8 !=0.                (12)
```

Therefore `S` has a nonzero root, again giving an admissible common zero of (5),(7).

### Remaining cases

If `C=0`, then `Phi=A+BH` is separable (`a(H)=A+BH`, `f(z)=1`) and packet 11 applies; (2) gives `A!=0`.

If `A=0=B` and `C!=0`, then `Phi=Cz` is separable (`a(H)=1`, `f(z)=Cz`) and packet 11 applies.

These cases exhaust (2).

## 4. Recover the affine critical point

At a nonzero-H common root of (5),(7), put

```text
D_*=A-3B H_*+C z_*.
```

Since `G'(H_*)=2gH_* !=0`, equation (7) implies `D_*!=0`. Define

```text
x_* = 4H_* G'(H_*)/D_*.
```

Equation (7) is exactly the fourth-power compatibility

```text
x_*^4=F(z_*)/H_*.
```

Then `y_*=z_*/x_*^2`. Equations (3)-(4) give

```text
P_x(x_*,y_*)=P_y(x_*,y_*)=0.
```

Therefore every source (1) satisfying (2) has an affine critical point and cannot be a Keller component.

## 5. What has actually been closed

The new statement is stronger than packet 11 in one useful direction: at `r=2` it allows the genuinely nonseparable first band

```text
A+B H+C z
```

with `BC!=0`. Thus **no source consisting only of the zeroth native row and the complete first transverse row can be a submersion in the smallest q=3 source exponent.**

The first possible escape now requires at least one independent higher native band (`t^2` or later) that changes the global critical equations. This is exactly where the submersion problem should be attacked next. For the `[0,4] x [0,6]` rectangle, the natural generator monomials beyond packet 12 begin with

```text
x^2, x^2 z, x^2 H, x^3, x^4,
```

and with zeroth-row expressions whose `z-1` factor makes them enter at order `t^4`.

A high-value next calculation is therefore a falsification-first rank test: add the complete `t^2` band to (1), compute the critical resultant, and determine whether its no-critical-point locus is empty under `A+C!=0`. If it is nonempty, construct one exact submersion and send it immediately to the R28 generic-time / vertical-polar test. If it is empty, continue one band at a time while tracking a degree/intersection invariant rather than enumerating isolated coefficient supports.

## 6. Scope

**AUTHOR-PROOF:** the reduction (3)-(8), the resultant coefficient argument (9)-(12), the case split, and the resulting affine critical point.

**EXACT-COMPUTATION-SCOPED:** the companion checker reconstructs (5)-(7), computes the symbolic resultant, checks exactly the coefficients (9)-(12), verifies fixed z-degrees and the R24 passport, and replays sample gradient ideals. The universal theorem is the algebraic argument above, not the finite samples.

**Still open:** addition of higher native bands, `r>2` nonseparable bands, the `ell=1` q=3 passport, the immersed `g=1` endpoint, polynomial inverse, or counterexample.