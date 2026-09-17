# R25 selected-component pullback and exact meaning of the extra conductor factor

17 September 2026. **AUTHOR-PROOF.** Terminal verdict **OPEN**.

This note consumes only the current quadratic-cubic terminal survivor and the
already banked full-conductor theorem. It computes the pullback of the selected
nonproper component itself. The result removes an ambiguity in the current
`K`-dichotomy: `K` is, up to one global nonzero scalar, literally the product
of the other reduced nonproper-component equations restricted to the nodal
normalization. In particular its values at the two nodal preimages are equal,
and the proposed first-order scalar comparison in the unit-`K` branch is
locally compatible rather than contradictory.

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

If the value is zero, at least one other reduced nonproper component passes
through the *same target node*. It therefore meets both normalization branches
of `D_i` there (possibly with different intersection multiplicities). There is
no one-sided `K`-zero case.

## 5. Unit-`K` branch: the first scalar comparison is compatible

Along the equal-`t` collision arc from note 09,

```text
g(W_1)=g(W_2)=-(3/2) beta a_* t^n+O(t^(n+1)),
G:=beta P+b=-(1/2) beta a_* t^n+O(t^(n+1)),
G/g(W_k) -> 1/3.
```

If `K(omega)!=0`, then (6), (8) imply

```text
h_j^raw(W_1)=h_j^raw(W_2)
 =(3/2) beta a_*^2 b R_i(omega)t^n+O(t^(n+1)).         (11)
```

Thus both nodal branches have the same first companion coefficient, exactly as
the same `1/3` deformation ratio on both branches requires. Moreover the
absolute scalar in (11) changes when the defining equation of any target
component is rescaled. Therefore an absolute first-order comparison between
the companion scalar and `1/3` is not a scaling-invariant contradiction.

A possible invariant branch-to-branch ratio gives `1` on both sides at this
order. Hence the present first-order data do **not** eliminate the unit-`K`
case.

This is a useful negative result: do not spend another run trying to extract a
contradiction from the absolute leading companion scalar alone.

## 6. Revised frontier

The full-conductor problem is now more concrete:

1. **Meeting branch.** Prove or exploit
   `d_rest(omega^2,0)=0`. Then another actual nonproper component passes through
   the nodal target point and necessarily contributes on both nodal branches.
   Use its global polynomial parametrization, the one-point-at-infinity theorem,
   and the complete intersection matrix rather than a one-sided local factor.

2. **Isolated-node branch.** If `d_rest(omega^2,0)!=0`, first-order companion
   scaling is compatible. A new invariant is required: e.g. a higher jet/logarithmic
   derivative in which the common rescaling cancels, or a global intersection-at-
   infinity restriction on distinct nonproper components. Repeating the scalar
   comparison from note 09 cannot close this branch.

3. Equation (3) should be retained in either branch: the relevant source
   boundary has exact ramification index `delta-1`. Any global boundary formula
   used next must respect that index.

No polynomial inverse and no polynomial Keller counterexample is obtained.
