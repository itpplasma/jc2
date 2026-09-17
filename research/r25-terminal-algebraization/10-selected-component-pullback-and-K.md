# R25 selected-component pullback and exact meaning of the extra conductor factor

17 September 2026. **AUTHOR-PROOF.** Terminal verdict **OPEN**.

This note consumes only the current quadratic-cubic terminal survivor and the
already banked full-conductor theorem. It computes the pullback of the selected
nonproper component itself. The result removes an ambiguity in the current
`K`-dichotomy: `K` is, up to one global nonzero scalar, literally the product
of the other reduced nonproper-component equations restricted to the nodal
normalization. In particular its values at the two nodal preimages are equal.
It also gives explicit target-polynomial lifts of the conductor and shows that
the previously observed `1/3` deformation ratio is forced by those lifts in
the unit-`K` branch, rather than being a prospective contradiction.

## 1. Terminal data

Use the current `(r,s)=(2,3)` terminal normal form

```text
A(W)=W^2,
B(W)=W(beta W^2+b),
g(W)=beta W^2+b,
beta*b!=0.
```

Put `n=delta-1`. The R24 endpoint expansion is

```text
P=A+a_* t^n+O(t^(n+1)),
Q=B+(3/2) beta a_* W t^n+O(t^(n+1)),
a_*!=0.
```

The selected target component is the nodal cubic

```text
d_i(X,Y)=Y^2-X(beta X+b)^2=0.                         (1)
```

Indeed `d_i(A(W),B(W))=0`, and `C[A,B]` is the normalization image already
used in notes 07--09.

## 2. Exact first transverse coefficient of the selected target equation

Write `epsilon=t^n` and keep its linear coefficient. Since

```text
B=Wg,
Q^2=B^2+3 beta a_* W B epsilon+O(epsilon*t,epsilon^2),
(beta P+b)^2=g^2+2 beta a_* g epsilon+O(epsilon*t,epsilon^2),
```

we obtain

```text
P(beta P+b)^2
 =W^2 g^2+a_* g^2 epsilon+2 beta a_* W^2 g epsilon
  +O(epsilon*t,epsilon^2).
```

Therefore

```text
d_i(P,Q)
 =a_* g(beta W^2-g) t^n+O(t^(n+1))
 =-a_* b g(W) t^n+O(t^(n+1)).                         (2)
```

Here `O(t^(n+1))` is coefficientwise for fixed boundary coordinate `W`.
Because `a_* b g` is not the zero polynomial, the generic vanishing order of
`d_i(P,Q)` along this boundary divisor is exactly

```text
e_j=n=delta-1.                                         (3)
```

This agrees independently with the terminal Jacobian
`J_(t,W)(P,Q)=kappa*t^(delta-2)/z`: the ramification coefficient is
`e_j-1=delta-2`.

Equation (3) is a divisorial statement. It must not be re-evaluated after
specializing `W` to a conductor zero, where extra `t`-order can appear.

## 3. The full companion coefficient and `K`

Factor the fixed reduced nonproper equation as

```text
d=d_i*d_rest,
```

where `d_rest` is the product of the other distinct reduced components (and is
`1` if there are none). Set

```text
R_i(W)=d_rest(A(W),B(W)).                              (4)
```

At the generic point of `D_i`, `R_i` is nonzero. Multiplying (2) by

```text
d_rest(P,Q)=R_i(W)+O(t)
```

gives the exact leading coefficient of the full pullback:

```text
d(P,Q)
 =-a_* b g(W) R_i(W) t^(delta-1)+O(t^delta).           (5)
```

Thus the retained-companion generator produced directly by the fixed target
equation `d` restricts to

```text
h_j^raw(W)=-a_* b g(W)R_i(W).                          (6)
```

The conductor-companion theorem gives, because the represented boundary maps
to the target normalization with degree one,

```text
h_j(W) ~ H_i(W)=g(W)K(W).
```

Comparing with (6) proves the concrete identification

```text
K(W) ~ R_i(W)=d_rest(A(W),B(W)).                       (7)
```

The scalar ambiguity is one nonzero constant on the whole component, not an
independent scalar at the two nodal branches. Formula (7) is also the local
content of the general factorization underlying conductor formula (C11), now
pinned to the actual R24/R25 terminal coordinates and transverse coefficient.

## 4. The two node values are simultaneous

Let `omega` satisfy `g(omega)=0`. Then

```text
(A(omega),B(omega))=(A(-omega),B(-omega))=(omega^2,0).
```

Hence (4) gives the exact equality

```text
R_i(omega)=R_i(-omega)=d_rest(omega^2,0).              (8)
```

After any fixed normalization of `K`,

```text
K(omega)=K(-omega).                                    (9)
```

Consequently the old product dichotomy sharpens to

```text
K(omega)!=0  iff K(-omega)!=0,
K(omega)=0   iff K(-omega)=0.                           (10)
```

In fact, because on `D_i`

```text
A=W^2, B=Wg,
```

reduction modulo `g` gives

```text
R_i(W)=d_rest(A,B) == d_rest(-b/beta,0)  (mod g).       (11)
```

Thus if the common value in (8) is zero, `g` divides `R_i` and therefore the
full conductor `gK` contains at least `g^2` up to a scalar. Geometrically at
least one other reduced nonproper component passes through the *same target
node* and contributes on both normalization branches (possibly with different
higher intersection multiplicities). There is no one-sided `K`-zero case.

## 5. Explicit target-polynomial conductor lifts

The identification (7) gives concrete representatives in the target ring,
without an abstract lifting argument. Define

```text
G_i(X,Y)=(beta X+b)d_rest(X,Y),
T_i(X,Y)=Y d_rest(X,Y).                                (12)
```

On the selected normalization,

```text
G_i(A,B)=g(W)R_i(W),
T_i(A,B)=B(W)R_i(W)=W g(W)R_i(W).                      (13)
```

On every other reduced nonproper component, `d_rest` vanishes. Hence modulo
the full reduced curve these are exactly the conductor vectors supported on
component `D_i`, representing `H_i` and `W H_i` up to the single scalar already
present in (7).

This also makes the conductor action on the terminal affine trace
`h_0=a+cW` explicit:

```text
[a G_i+c T_i](A,B)=g(W)R_i(W)(a+cW).                   (14)
```

No target-membership assertion for `H_+` is used here.

## 6. Unit-`K` branch: the one-third ratio is forced, not contradictory

Along the equal-`t` collision arc from note 09,

```text
g(W_1)=g(W_2)=-(3/2) beta a_* t^n+O(t^(n+1)),
G:=beta P+b=-(1/2) beta a_* t^n+O(t^(n+1)),
G/g(W_k) -> 1/3.
```

If `K(omega)!=0`, then `R_i(omega)!=0` and

```text
d_rest(P,Q)=R_i(omega)+O(t).
```

The explicit lift in (12) therefore satisfies

```text
G_i(P,Q)
 =-(1/2) beta a_* R_i(omega)t^n+O(t^(n+1)),             (15)
```

whereas its boundary-conductor value is

```text
g(W_k)R_i(W_k)
 =-(3/2) beta a_* R_i(omega)t^n+O(t^(n+1)).             (16)
```

Consequently the scaling-invariant comparison is exactly

```text
G_i(P,Q)/(g(W_k)R_i(W_k)) -> 1/3                       (17)
```

on **both** branches. Thus the `1/3` coefficient is the target/interior
transverse deformation of the explicit conductor lift itself. It is required
by the actual formulas and cannot supply a first-order contradiction.

Equivalently, from (6),

```text
h_j^raw(W_1)=h_j^raw(W_2)
 =(3/2) beta a_*^2 b R_i(omega)t^n+O(t^(n+1)).         (18)
```

The absolute scalar in (18) also changes under rescaling defining equations.
A branch-to-branch ratio is `1`, compatible on both sides. Therefore the
absolute first companion coefficient and the invariant `1/3` ratio are both
fully consumed: do not repeat this producer.

If `K(omega)=0`, equation (11) forces at least a second factor `g` in the full
conductor. The first-order unit calculation above no longer applies; the
additional component meeting is genuine geometric data rather than a scalar
mismatch.

## 7. Revised frontier

The full-conductor problem is now more concrete:

1. **Meeting branch.** Prove or exploit
   `d_rest(omega^2,0)=0`. Then another actual nonproper component passes through
   the nodal target point and necessarily contributes on both nodal branches;
   algebraically `g|K` up to scalar. Use its global polynomial parametrization,
   the one-point-at-infinity theorem, and the complete intersection matrix.

2. **Isolated-node branch.** If `d_rest(omega^2,0)!=0`, the exact first-order
   conductor lift produces the observed `1/3` ratio and is compatible. A new
   invariant is required: e.g. a higher jet/logarithmic derivative in which
   common rescaling cancels, or a global intersection-at-infinity restriction
   on distinct nonproper components.

3. Equation (3) should be retained in either branch: the relevant source
   boundary has exact ramification index `delta-1`. Any global boundary formula
   used next must respect that index.

No polynomial inverse and no polynomial Keller counterexample is obtained.
