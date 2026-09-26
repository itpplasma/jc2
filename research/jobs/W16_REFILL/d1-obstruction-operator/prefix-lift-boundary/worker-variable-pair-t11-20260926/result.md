# Variable-pair boundary-class discriminator and the `t^11` row

**Result: exact narrowing for one variable-`P` member; no class-wide exclusion or source pair.** This test adds the literal source monomial `(st)^4` to vary the second coefficient and adds the shared generator `c=s^3*t+s` to satisfy the low endpoint. It keeps the prescribed first-face locus and has nonzero finite and boundary principal parts. The complete polynomial arrays and exact checks are in `verify.py`.

Set `H=s^6*t^3+t^2`, `E=s^2*t*c^3`, `P0=H^2+E`, and `Q0=H^3+(3/2)HE`. The tested complete pair is

```text
P=P0+(st)^4+c,   Q=Q0+t.
```

Both arrays are literal members of the unchanged ring `I=C[t,st,s^2*t,c]`; the full `H_j` membership check has no negative powers for any row (`0<=j<=6` for `P`, `0<=j<=9` for `Q`). Their degrees are exactly `(6,9)`. The top coefficients remain `P_6=s^12`, `P_5=2s^6`, `Q_9=s^18`, and `Q_8=3s^12`, so the common first-face polynomial is `U=1`.

The complete `t^4` coefficient is `A_2=1+s^4+s^11`, hence

```text
V=(A_2-U^2)/(2s^6)=s^-2/2+s^5/2,
V_inf=u^3*V(1/u)=1/(2u^2)+u^5/2.
```

The finite pole has order `2<=6-1`, and the boundary pole has order `2=3-1`. Thus this single global polynomial realizes both nonzero summands of the allowed common-root principal-part class; no rootwise constants were chosen.

For this actual polynomial pair the complete power residual has degree `16`, while the required defect degree is `w=3*(2*3-2-3)+2=5`. The actual prohibited rows are exactly `t^16,...,t^6`; `t^18,t^17` vanish. The first missing row is `t^16` with coefficient `-3s^28` (the first failed shifted row, `R_2` under the prior indexing). The requested `t^11` coefficient is

```text
-9s^31-15s^28-6s^26-(81/2)s^24-6s^21-(9/2)s^20
-18s^19-45s^17-18s^15-18s^13.
```

The exact low Jacobian endpoint is `J_t0=1`. The defect endpoint coefficient `W_t5` is also nonzero (fully printed by the reproducer). However the exact Jacobian is nonzero and nonconstant: it has 53 monomials, `J_t1=3s^2+5s^4`, and `J_t12=-36s^21`. Therefore this pair passes literal membership and both tested endpoints but is not a Keller source.

To audit the `t^11` identity without picking constants at roots, `verify.py` also recursively forces the unique formal coefficients of `Q` from `t^18` down through `t^11` for this same fixed `P`. The rows hold exactly in `C(s)`, but the forced `q_4` already has a pole `-3s^-4/8` at the `t^13` row; the formal prefix is not a polynomial lift. Continuing the Laurent recurrence to `t^11` forces

```text
q_2=-9s^13/16+15s^10/2+3s^9/16+3s^8/4-27s^6/4+3s^3/4
    +45s^2/16+9s/4-45s^-1/16-3s^-2/8+45s^-5/16-3s^-9/4
    +3s^-12/16-3s^-16/8.
```

This is an exact fixed-`P` obstruction from the successive full power rows, not an all-order lift. It does not say that another `P` in the class cannot make the forced coefficients polynomial. The first unresolved bridge remains a uniform consequence (or a compatible full same-pair witness) for arbitrary allowed `P`, after imposing all power rows, constant-Jacobian rows, literal memberships, and both endpoints together. No `q=1` profile exclusion, chart-admission conclusion, source-to-cover transfer, or W16 result follows.

Reproduce with `python3 verify.py`; this self-contained exact sparse-polynomial check uses rational coefficients and checks the full arrays and rows above.
