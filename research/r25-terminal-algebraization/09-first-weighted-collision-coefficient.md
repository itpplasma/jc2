# R25 exact first conductor-weighted collision coefficient

17 September 2026. **AUTHOR-PROOF.** Terminal verdict **OPEN**.

This note performs the finite calculation isolated in
`08-terminal-defect-transport.md`. In the quadratic-cubic terminal survivor,
the true doubled collision equations admit an off-diagonal arc on which the
two source copies use the same transverse parameter. Along that arc,

```text
ord_t ((beta P+b) Delta_H+) = delta-1,
```

and the leading coefficient is explicit and nonzero.

## 1. R24 terminal normal form

Put `n=delta-1`. R24 gives

```text
P(t,W)=W^2+a_* t^n+O(t^(n+1)),
Q(t,W)=beta W^3+bW+(3/2) beta a_* W t^n+O(t^(n+1)),
```

with `a_* beta b !=0`. Let `omega` satisfy

```text
g(omega)=beta omega^2+b=0.
```

Take two source copies with the same transverse parameter and write

```text
W_1= omega+u(t),
W_2=-omega+v(t),
u(0)=v(0)=0.
```

We solve `Delta_P=Delta_Q=0`.

## 2. Equal-t off-diagonal arc

At `t=0,u=v=0`, the Jacobian of `(Delta_P,Delta_Q)` with respect to `(u,v)` is

```text
[ 2 omega    2 omega ]
[ -2 b       2 b     ],
```

with determinant `8b omega!=0`. The formal/analytic implicit-function theorem
therefore gives a unique equal-`t` off-diagonal arc near the node. Since the
forcing first occurs at order `t^n`, `u,v=O(t^n)`.

At the first nonzero order, `Delta_P=0` gives `u+v=0`. Using

```text
(beta W^3+bW)'|_(W=+/-omega)=-2b,
```

`Delta_Q=0` gives

```text
-2b(u-v)+3 beta a_* omega t^n=O(t^(n+1)).
```

Since `beta omega^2=-b`,

```text
u=-(3a_*/(4omega))t^n+O(t^(n+1)),
v= +(3a_*/(4omega))t^n+O(t^(n+1)).                    (1)
```

## 3. Target node factor

The common target value of `G=beta P+b` is, on the first copy,

```text
G
 = beta(2omega u+a_*t^n)+O(t^(n+1))
 = -(beta a_*/2)t^n+O(t^(n+1)).                       (2)
```

Therefore

```text
ord_t(beta P+b)=n=delta-1.                             (3)
```

The intrinsic boundary conductor factor itself satisfies

```text
g(W_1)=2beta omega u+O(u^2)
      =-(3beta a_*/2)t^n+O(t^(n+1)),                  (4)
```

so the exact deformation ratio is

```text
(beta P+b)/g(W_1) -> 1/3.                              (5)
```

The same limit holds on the second branch.

## 4. Weighted collision coefficient

Note 08 proves that on an equal-`t` pair the common negative terminal part of
`H_+` cancels. Hence

```text
Delta_H+
 =H_+(t,W_1)-H_+(t,W_2)
 =2c omega+O(t),       c=C'(alpha)!=0.                 (6)
```

Multiplying (2) and (6),

```text
(beta P+b) Delta_H+
 =-beta a_* c omega t^n+O(t^(n+1)).                   (7)
```

All factors in the leading coefficient are nonzero. Thus

```text
ord_t ((beta P+b) Delta_H+) = delta-1,                 (8)
```

with exact leading coefficient

```text
-beta a_* C'(alpha) omega.                             (9)
```

This discharges the previous primary finite-coefficient problem.

## 5. New sharp dichotomy

The full target conductor and retained companion have

```text
H_i(W)=g(W)K(W),
h_j(W)~g(W)K(W).
```

Equations (4)-(9) isolate the missing datum to `K` at the two node preimages.

If

```text
K(omega)K(-omega)!=0,
```

then the full companion has exactly the intrinsic simple nodal zeros there.
Its pullback along the equal-`t` arc has order `delta-1`, matching the weighted
collision order. No contradiction follows from order alone; the exact leading
scalar and retained companion branches must be compared.

If `K` vanishes at either preimage, another nonproper component meets the node
there. The full companion order is strictly larger than the intrinsic nodal
order, and that forced extra same-target meeting is the new geometric datum to
exploit.

Thus the next frontier is

```text
(A) K(+omega)K(-omega)!=0:
    compare exact companion scalars with the 1/3 deformation ratio;

(B) K(+omega)K(-omega)=0:
    classify and exploit the additional nonproper-component meeting.
```

The calculation above is exact at the first previously unsupported order. It
neither proves invertibility nor constructs a Keller counterexample. JC2
remains OPEN.
