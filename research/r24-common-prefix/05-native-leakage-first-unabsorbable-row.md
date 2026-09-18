# R24/R27 packet 05 — first unabsorbable native row for the degenerate-cusp control

18 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** Terminal verdict: **JC2 OPEN**. Checker: `check_native_leakage_frontier.py`.

This packet continues packet 04's literal native degenerate-cusp control. Packet 04 showed that native support can absorb the first post-endpoint mismatch and shadow the constant-Jacobian terminal equation through every row `k<10`. Here the finite native row system is solved one step farther. The result is sharp for this fixed `P`: there are native `Q`'s that match through row `k=10`, but **no** `Q` in the full literal rectangle can match row `k=11`. The obstruction is a forced `x^9 y` coefficient in one nine-step toric chain.

This is a named-control theorem, not an unrestricted leakage-divisibility theorem.

## 1. Fixed native source polynomial and exact toric row operators

Put

```text
z=x^2 y,
H=y^2(z-1),
c in C*,
P=H^2+2 c x.
```

The RNS cell is the same as packet 04:

```text
(u,v;r,s)=(2,3;2,5),    delta=4,
Q-support rectangle [0,10] x [0,15].
```

Use the toric chart before the terminal zoom,

```text
x=t z,    y=t^-2 z^-1.
```

Then

```text
P=t^-8 phi(z)+2 c t z,
phi(z)=z^-4 (z-1)^2.
```

Write an arbitrary literal-rectangle polynomial `Q` as

```text
Q=sum_e t^e q_e(z),
q_e in V_e,
V_e=span{z^(i-j): 0<=i<=10, 0<=j<=15, i-2j=e}.
```

For one summand `t^e q(z)`, a direct Jacobian calculation gives

```text
J_xy(P,t^e q)
 = t^(e-7) L_e(q) + t^(e+2) M_e(q),                 (1)

L_e(q)=z[-8 phi q' - e phi' q],
M_e(q)=2 c z[z q' - e q].                           (2)
```

Thus, if

```text
J_xy(P,Q)-15 c^3 = sum_n t^n R_n(z),
```

then

```text
R_n=L_(n+7)(q_(n+7))+M_(n-2)(q_(n-2))
    -15 c^3 delta_(n,0).                            (3)
```

The native recurrence splits into chains with step nine. The constant target lies in the chain

```text
n = ...,-36,-27,-18,-9,0,9,...
```

and uses exactly

```text
q_-29, q_-20, q_-11, q_-2, q_7, q_16, ... .        (4)
```

The rectangle has `max e=10`, so

```text
q_16=0.                                              (5)
```

This missing incoming mode is the eventual obstruction.

## 2. Translate terminal matching into exact Hermite conditions at z=1

Now perform the terminal zoom

```text
z=1+t^4 W.
```

A term `t^n R_n(z)` whose zero at `z=1` has order `nu` first appears at terminal order

```text
n+4 nu.
```

Moreover

```text
J_(t,W)(P,Q) = t^2 z^-1 J_xy(P,Q).
```

Therefore agreement with the constant-Jacobian equation

```text
J_(t,W)=15 c^3 t^2/z
```

through every terminal row `k<=10` is equivalent to

```text
ord_t (J_xy(P,Q)-15c^3)|_(z=1+t^4 W) >= 9.          (6)
```

On the target chain (4), condition (6) requires

```text
ord_(z=1) R_-36 >= 12,
ord_(z=1) R_-27 >= 9,
ord_(z=1) R_-18 >= 7,
ord_(z=1) R_-9  >= 5,
ord_(z=1) R_0   >= 3.                               (7)
```

No condition on `R_9` is yet imposed by (6).

The relevant native spaces are only

```text
V_-29 = <z^-14>,
V_-20 = <z^-10,...,z^-5>,
V_-11 = <z^-5,...,z^-1>,
V_-2  = <z^-1,...,z^4>,
V_7   = <z^7,z^8>.                                  (8)
```

## 3. Exact solution of the target chain

Solving (3),(7) in the finite spaces (8) gives, with two harmless free scalars `A,B`,

```text
q_-29 = 0,

q_-20 = z^-10 (z-1)^5,

q_-11 = 5 c z^-5 (z-1)^3,

q_-2  = (15/2)c^2 (z-1)
       + z^-1 (z-1)^4 [ A + B(z+4) ],

q_7   = (2865/154)c^3 z^7 - (315/22)c^3 z^8.        (9)
```

The checker solves the 36 exact Hermite equations independently and recovers (9). In particular, **both coefficients of `q_7` are forced** by all preceding native rows; neither is a late free parameter.

The coefficient of `z^8` is the native monomial `x^9 y`, since

```text
i-2j=7,  i-j=8   =>   (i,j)=(9,1).
```

## 4. Row 11 is unavoidable

Because `q_16=0`, equation (3) at the next member of the target chain is simply

```text
R_9=M_7(q_7).
```

The `z^7` mode is killed by the Euler factor `z d/dz-7`, but the forced `z^8` mode is not. Substituting (9),

```text
boxed:
R_9(z)=-(315/11)c^4 z^9.                            (10)
```

Hence

```text
R_9(1)=-(315/11)c^4 != 0.                           (11)
```

No contribution from another nine-step chain can cancel its constant-in-`W` term: any contribution at the same terminal `t^9` order coming from `n=9-4j` with `j>0` carries `W^j`. Therefore every literal-rectangle `Q` satisfying all earlier terminal equations has

```text
J_(t,W)(P,Q)-15c^3 t^2/z
 = -(315/11)c^4 t^11 + O(t^12) + terms with W at t^11.   (12)
```

In particular:

```text
boxed:
there is no Q in [0,10]x[0,15] that matches the Keller terminal row k=11.
```

A fortiori this fixed `P` has no constant-Jacobian mate inside the required RNS rectangle.

This is the first literal native-support obstruction for the packet-04 leakage control. Packet 04's `k=10` mismatch was absorbable; row `k=11` is not.

## 5. Sharpness: an explicit Q matching through k=10

The preceding result is not an artifact of overconstraining earlier rows. Set

```text
Q_* = H^5
    + 5 c x H^3
    + (15/2)c^2 x^2 H
    + (2865/154)c^3 x^7
    - (315/22)c^3 x^9 y.                            (13)
```

Every monomial lies in the full literal `Q` rectangle and the northeast corner coefficient is one. Direct differentiation gives

```text
J(P,Q_*)-15c^3
 = (15c^3/11) [
     (z-1)^3 (525z^3+99z^2+55z+11)
     -21c x^9
   ].                                                (14)
```

After `z=1+t^4W`, the first bracketed term has order `t^12`, while `x^9=t^9z^9`. Therefore

```text
J_(t,W)(P,Q_*)-15c^3 t^2/z
 = -(315/11)c^4 t^11 + O(t^12).                     (15)
```

So (13) matches **all** terminal rows through `k=10`, and (10)-(12) prove that no other allowed native choice can do one row better.

## 6. What was learned

Packet 04 established that the higher-degeneracy leakage class is not killed by native support, the endpoint, or the first post-endpoint correction. The present packet locates the exact first native wall for that control:

```text
support shadow survives through k=10,
first impossible row = k=11,
mechanism = forced q_7[z^8] with no native q_16 incoming mode.
```

This is a useful model for the unrestricted leakage branch. The correct universal question is no longer whether `Wr(a,b)(omega)=0` can occur—it can—but whether the corresponding native nine-step (more generally lattice-step) recurrence always reaches a missing incoming mode before a genuine Keller solution is possible.

The next universal calculation should therefore preserve the lattice grading of the literal rectangle. For a general first leakage row, identify the congruence chain containing the nonzero endpoint class, solve only its Hermite jets, and compare its forced outgoing exponent with the largest native exponent admitted by the `Q` rectangle. The present packet supplies the exact control and the pattern a universal argument must reproduce.

## 7. Scope

Established here at AUTHOR-PROOF scope: equations (1)-(15), the finite-chain derivation, the exact first impossible row for this fixed native `P`, and the no-mate statement **within the stated Q rectangle**.

The checker supplies finite exact corroboration of the Hermite solve, support, factorization and row-11 coefficient. It is not an independent review of the universal statements.

Not established: exclusion of every degenerate-cusp leakage class, a universal missing-mode theorem, a polynomial inverse, or a Keller counterexample.
