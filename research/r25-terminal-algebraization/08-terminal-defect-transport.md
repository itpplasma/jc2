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
a common divergent part; the difference of two terminal values does not.

## 2. Exact valuation of the collision difference

Let two terminal sections have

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

on every such distinct terminal pair.

For the `(r,s)=(2,3)` nodal survivor,

```text
A=W^2,
B=W(beta W^2+b),
g=beta W^2+b,
```

let `omega` satisfy `g(omega)=0`.  The two normalization points
`w_1=omega`, `w_2=-omega` have the same target value.  Therefore the actual
off-diagonal class has

```text
Delta_H+ = 2 c omega + O(t),       2c omega !=0.         (6)
```

It is a unit in the completed local off-diagonal collision branch at the
terminal point.  This is stronger than merely knowing that the global class
is nonzero.

## 3. W is the target normalization coordinate

Let `D_i` be the nonproper target component swept out by this terminal
boundary.  Its coordinate ring in the quadratic-cubic case is

```text
R_i=C[A(W),B(W)].
```

R24 gives `C(A,B)=C(W)`.  Also `W` is integral over `C[A]` (after scaling
the leading coefficient of `A`, it satisfies the monic equation obtained from
`A(T)-A(W)`).  Therefore the integral closure of `R_i` in its fraction field
is exactly

```text
R_i^nu=C[W].                                            (7)
```

Thus `W` is a global affine coordinate on the normalization `D_i^nu`.

For the boundary component `E_j` represented by this terminal chart, the
factorization

```text
E_j -> D_i^nu -> D_i
```

restricts on the terminal chart to the identity parameter `W`.  Hence its
function-field degree is one.  In the notation of
`docs/conductor-companion-intersection.md`,

```text
f_j=1.                                                  (8)
```

After affine choices of the two `A^1` coordinates we may take

```text
psi_j(W)=W,       psi_j'=1.                             (9)
```

This is a statement about the boundary map, not a polynomial automorphism of
the original source plane.

## 4. The intrinsic node factor divides the full target conductor

For

```text
R_i=C[W^2,W(beta W^2+b)] subset C[W],
```

note 07 proved

```text
Cond(R_i,C[W])=g(W)C[W],       g=beta W^2+b.            (10)
```

The full reduced nonproper curve may have other components.  Let `H_i(W)` be
the target-conductor generator on the normalization of `D_i`, in the notation
of the conductor/companion theorem.

At each normalization branch of a singularity of `D_i`, the full-curve
conductor exponent equals the intrinsic branch conductor exponent plus the
intersection orders with the other reduced target components.  This is
exactly the branchwise content behind equation (C11) of the conductor packet.
The node has intrinsic exponent one at both `+omega` and `-omega`.  Therefore

```text
g(W) divides H_i(W).                                    (11)
```

Write

```text
H_i(W)=g(W) K(W).                                       (12)
```

The extra factor `K` records meetings with other nonproper components (and is
a unit at the node when no such component passes through it).

Using (9), the proved companion identity becomes, up to a nonzero scalar,

```text
h_j(W)=H_i(W)=g(W)K(W).                                 (13)
```

Consequently the retained companion meets this same boundary component at
both node preimages.  Its scheme multiplicity there is at least one, with any
excess measured exactly by `K`.

## 5. The sharp next coefficient

Equations (6) and (11) place the two relevant objects on opposite sides of the
valuation boundary:

```text
ord_t Delta_H+ = 0,
ord_t (beta P+b) >= 1                                  (14)
```

at either node preimage, because `beta A(±omega)+b=0`.

On the doubled collision branch the target values agree, so multiplication by
the target polynomial is unambiguous:

```text
(beta P+b) Delta_H+.                                   (15)
```

Its constant terminal coefficient vanishes, while `Delta_H+` itself is a
unit.  Flatness forbids (15) from vanishing identically in the doubled source,
because that would be a nonzero target annihilator of `Delta_H+`.

Therefore (15) has a **finite positive first valuation** on any actual
off-diagonal branch through the node.  Determining that valuation and its
leading coefficient is now the first unsupported same-map step.

Equivalently, on one source copy the terminal conductor relation

```text
g(h_0-a)=cB                                             (16)
```

suggests examining the actual polynomial

```text
R=(beta P+b)(H_+-a)-cQ.                                (17)
```

Its terminal constant coefficient vanishes.  Formula (17) is not asserted to
be a target polynomial and is not a legal target shear; it is a concrete
original-ring observable whose first nonzero terminal coefficient measures
the failure of the intrinsic conductor identity to extend off the boundary.

## 6. Exact next attack

Compute the first nonzero terminal coefficient of either (15) on the true
off-diagonal collision branch or, equivalently after tracking the two source
copies, the defect (17).  Then compare it with the order of the actual
companion generator `h_j=gK`.

There are only two useful outcomes:

- the coefficient/order forced by the Keller equations is incompatible with
  the companion intersection multiplicity, giving the desired same-map
  contradiction;
- it is compatible, in which case its exact value becomes the next
  constructive datum for solving the surviving global collision system.

Do not replace this calculation by a generic conductor argument.  The new
information is precisely that the collision observable is a unit while the
full conductor contains the explicit nodal factor.

No polynomial inverse and no genuine polynomial Keller counterexample is
obtained here.  JC2 remains OPEN.
