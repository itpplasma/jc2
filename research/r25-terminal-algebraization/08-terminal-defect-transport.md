# R25 transport of the terminal normalization defect to the full conductor

17 September 2026. **AUTHOR-PROOF.** Terminal verdict **OPEN**.

This note consumes the negative equalizer result of
`07-terminal-embedding-obstruction.md` one step further.  Two pieces of the
previously abstract transport can be made exact:

1. the actual doubled-source difference `Delta_H+` has valuation zero on the
   quadratic-cubic nodal collision at the terminal boundary;
2. the intrinsic nodal conductor factor `g=beta W^2+b` divides the **full**
   target conductor on that nonproper component, and the boundary-to-
   normalization map has degree one.

Thus the remaining gap is no longer to identify either the collision class or
its conductor support.  It is to compute the first positive-order term after
multiplying the unit collision defect by the target factor that vanishes at
the node, and compare that term with the retained companion of the same map.

## 1. Negative terminal coefficients of H_+ are independent of W

Retain the strongest R24 hypotheses and write

```text
z=h(t)+t^delta W,          h(0)=alpha,
H_+(t,W)=sum_(j=0)^(delta+1) t^(j-delta)
                         d_j(h(t)+t^delta W).             (1)
```

Every `d_j` occurring here is regular at `alpha`.

### Lemma

There is a Laurent polynomial/series `S_-(t)` containing only negative
`t`-powers and constants `a,c in C`, with `c=C'(alpha)!=0`, such that

```text
H_+(t,W)=S_-(t)+a+cW+O(t).                              (2)
```

The entire negative part is independent of `W`.

### Proof

In the Taylor expansion of row `j`, a term involving `W^m`, `m>=1`, carries
power at least

```text
j-delta+m delta = j+(m-1)delta >=0.                     (3)
```

Therefore no negative coefficient can depend on `W`.  At order zero,
`W`-dependence requires equality in (3), hence `j=0,m=1`.  Since `d_0=C`,
its coefficient is `C'(alpha)`.  Terms independent of `W` form `S_-+a`.
QED.

Unlike the conditional lemma in note 07, this statement does **not** assume
that `H_+` descends to the target.  Individual values of `H_+` may still have
a common divergent part; the difference of two terminal values does not when
the same transverse parameter is used on both source copies.

## 2. Exact valuation on an equal-t terminal pair

Fix the **same transverse parameter `t` on both source copies** and let two
terminal sections have

```text
W_1(t)=w_1+O(t),        W_2(t)=w_2+O(t),
w_1!=w_2.
```

Subtracting (2) gives

```text
H_+(t,W_1(t))-H_+(t,W_2(t))
   = c(w_1-w_2)+O(t).                                  (4)
```

Hence

```text
ord_t Delta_H+ = 0                                     (5)
```

on every such equal-`t` distinct terminal pair.  This does not yet assert the
same valuation on an arbitrary two-parameter off-diagonal arc with different
`t_1,t_2`; the equal-`t` collision arc is constructed in the next packet.

For the `(r,s)=(2,3)` nodal survivor,

```text
A=W^2,
B=W(beta W^2+b),
g=beta W^2+b,
```

let `omega` satisfy `g(omega)=0`.  On an equal-`t` pair tending to the two
normalization points `+omega,-omega`, equation (4) becomes

```text
Delta_H+ = 2 c omega + O(t),       2c omega !=0.         (6)
```

Once the doubled collision equations are solved with equal `t`, this is a
unit on that completed off-diagonal arc.

## 3. W is the target normalization coordinate

Let `D_i` be the nonproper target component swept out by this terminal
boundary.  Its coordinate ring in the quadratic-cubic case is

```text
R_i=C[A(W),B(W)].
```

R24 gives `C(A,B)=C(W)`.  Also `W` is integral over `C[A]`; therefore the
integral closure of `R_i` in its fraction field is

```text
R_i^nu=C[W].                                            (7)
```

Thus `W` is a global affine coordinate on the normalization `D_i^nu`.

For the boundary component `E_j` represented by this terminal chart, the
factorization `E_j -> D_i^nu -> D_i` restricts on the terminal chart to the
identity parameter `W`.  Hence its function-field degree is one.  In the
notation of `docs/conductor-companion-intersection.md`,

```text
f_j=1.                                                  (8)
```

After affine choices of coordinates we may take

```text
psi_j(W)=W,       psi_j'=1.                             (9)
```

This is a boundary-map statement, not a polynomial automorphism of the
original source plane.

## 4. The intrinsic node factor divides the full target conductor

For `R_i=C[W^2,W(beta W^2+b)] subset C[W]`, note 07 proved

```text
Cond(R_i,C[W])=g(W)C[W],       g=beta W^2+b.            (10)
```

Let `H_i(W)` be the full reduced nonproper-curve conductor generator on the
normalization of `D_i`.  The full branch conductor exponent is the intrinsic
one plus intersection orders with other reduced target components.  The node
has intrinsic exponent one at both `+omega` and `-omega`; therefore

```text
g(W) divides H_i(W).                                    (11)
```

Write

```text
H_i(W)=g(W) K(W).                                       (12)
```

The extra factor `K` records meetings with other nonproper components.  Using
(9), the proved companion identity becomes, up to a nonzero scalar,

```text
h_j(W)=H_i(W)=g(W)K(W).                                 (13)
```

Consequently the retained companion meets this same boundary component at
both node preimages, with any excess multiplicity measured by `K`.

## 5. The sharp next coefficient

At either node preimage the target polynomial `G=beta P+b` has zero terminal
constant term, while the equal-`t` difference above has nonzero constant term.
To turn this into an actual valuation of `G Delta_H+`, one must first prove
that the true doubled collision equations admit an off-diagonal arc with the
same transverse parameter on both copies.

That is the next finite calculation.  It uses the R24 normal form through
order `delta-1` and the transverse-node implicit-function theorem.  Once such
an arc is constructed, the explicit leading coefficient—not mere
nonvanishing—is the useful datum.

Do **not** replace this doubled-source calculation by the one-copy expression
`(beta P+b)(H_+-a)-cQ`: because `H_+` may have a common negative terminal
part, multiplying one copy by a vanishing target factor can mix that negative
part into the coefficient being measured.  The doubled difference is the
safe object: its common negative part cancels when the two copies use the same
`t`.

## 6. Exact next attack

Use

```text
P=W^2+a_* t^(delta-1)+O(t^delta),
Q=beta W^3+bW+(3/2) beta a_* W t^(delta-1)+O(t^delta)
```

on both source copies.  Set the same transverse parameter `t`, start at the
two node points `W=+omega,-omega`, and solve `Delta_P=Delta_Q=0` for the two
`W`-corrections.  Then compute the first nonzero coefficient of

```text
(beta P+b) Delta_H+.
```

Compare its order with the pullback of the actual companion generator
`h_j=gK`.  An incompatibility gives the desired same-map contradiction;
compatibility supplies the next exact constructive collision datum.

No polynomial inverse and no genuine polynomial Keller counterexample is
obtained here.  JC2 remains OPEN.
