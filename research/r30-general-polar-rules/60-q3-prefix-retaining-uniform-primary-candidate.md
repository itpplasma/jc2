# q=3 retained-prefix family — uniform primary polar order candidate

19 September 2026. **AUTHOR-PROOF / EXACT-COMPUTATION-SCOPED; fresh
independent Luna review required.** Companion checker:
`check_q3_prefix_retaining_uniform_primary.py`.

This note addresses only the primary projective gradient-polar intersection
of the exact enlarged coefficient family in note 58. It makes no
passport-to-chart assertion, constructs no Keller mate, and makes no JC2
claim. The family is the literal `[0,4] x [0,6]` family of note 58 at
current main `0dad57d359e3080a4d06d35262433559f5298ae5`.

## Claim and scope

For every specialization of the displayed family, over characteristic zero,
with

```text
lambda = d0+b1+beta*c2+2*beta*a3-beta^3-2*gamma*delta != 0,
```

the local intersection multiplicity of the two degree-nine homogeneous
gradient polars at the y-axis point represented by the chart
`Phi(sigma,X)=sigma^10 P(X/sigma,1/sigma)` is exactly `27`. We use the
`[0:1:0]` label and coordinate convention of notes 13, 58 and 59.

The statement is local. A global common component away from this point is a
separate proper-intersection issue; an explicit such boundary is checked
below. A common component through the primary point is impossible when
`lambda != 0`, since the local resultant has a nonzero leading coefficient.

## Exact weighted calculation

Let

```text
Phi(sigma,X) = sigma^10 P(X/sigma,1/sigma),
F = Phi_X,
G = 10*Phi-sigma*Phi_sigma-X*Phi_X.
```

The fixed northeast coefficient `[x^4 y^6]P=1` implies, for every value of
all lower parameters,

```text
deg_X F=3,  deg_X G=4,
```

with leading coefficients `4` and `6` at `sigma=0`; hence no lower-parameter
degree-drop split is needed in this cell. Put

```text
sigma=t^2,  X=t^3 U.
```

Direct exact substitution gives `F=t^9 f(t,U)` and `G=t^12 g(t,U)`. The
coefficients needed through order `t^9` are:

```text
k   [t^k]f                                         [t^k]g
0   4*U*(U-1)*(U+1)                                 2*(U-1)*(U+1)*(3*U^2-2)
2   4*U*a5*(U-1)*(U+1)                              a5*(U-1)*(U+1)*(5*U^2-3)
3   -2*beta*(3*U^2-1)                               -2*U*beta*(4*U^2-3)
4   4*U*(U^2*a4-a4-gamma)                           2*(2*U^4*a4-3*U^2*a4-3*U^2*gamma+a4+2*gamma)
5   -2*(3*U^2-1)*(a5*beta+delta)                    -2*U*(3*U^2-2)*(a5*beta+delta)
6   2*U*(2*U^2*a3+c2)                               3*U^4*a3+2*U^2*c2-a3+beta^2-c2
7   3*U^2*b2-b2+2*beta*gamma                        U*(2*U^2*b2-b2+2*beta*gamma)
8   2*U*(2*U^2*a2+c1)                               U^2*(2*U^2*a2+c1)
9   3*U^2*b1+d0                                     U^3*b1.
```

All omitted coefficients in this range are zero. In particular, `a0`, `a1`,
`b0`, and `c0` first occur after the coefficient that controls the result.
The special parameter relations in the family, including the beta/gamma/delta
prefix, are retained in this table.

At `t=0`, the three roots of `f` are `0,+1,-1`, all simple. Let
`U_0(t),U_+(t),U_-(t)` be their unique formal lifts. For a compact exact
certificate define

```text
N6 = 4*a3+4*a5*gamma-3*beta^2+2*c2
N7 = 2*a4*beta+2*a5*delta+b2
N8 = 4*a2-4*a3*a5+4*a4*gamma-4*a5^2*gamma
     -2*a5*c2-6*beta*delta+2*c1+gamma^2
N9 = 6*a3*beta-4*a4*a5*beta+4*a4*delta-4*a5^2*delta
     -2*a5*b2+3*b1-beta^3+beta*c2+d0-2*delta*gamma.
```

Substitution into `f=0`, through `O(t^10)`, gives

```text
U_+ = 1 + beta*t^3/2 + gamma*t^4/2 + delta*t^5/2
        - N6*t^6/8 - N7*t^7/4 - N8*t^8/8 - N9*t^9/8 + O(t^10),

U_- = -1 + beta*t^3/2 - gamma*t^4/2 + delta*t^5/2
        + N6*t^6/8 - N7*t^7/4 + N8*t^8/8 - N9*t^9/8 + O(t^10).
```

The same exact substitution into `g` gives

```text
g(t,U_0(t)) = 4+O(t),
g(t,U_+(t)) = -lambda*t^9/2+O(t^10),
g(t,U_-(t)) = +lambda*t^9/2+O(t^10).
```

The first line follows already from `f(0,0)=0` and `g(0,0)=4`; the two
displayed branch substitutions are the bounded symbolic calculation in the
companion checker. Since the leading coefficient of `f` in `U` is
`4+O(t^2)`, a unit in the formal parameter ring,

```text
Res_U(f,g)
 = (4+O(t))^4 * (4+O(t))
   * (-lambda*t^9/2+O(t^10))*(lambda*t^9/2+O(t^10))
 = -256*lambda^2*t^18+O(t^19).
```

Thus `lambda != 0` gives a nonzero resultant and rules out a common local
component through the primary point. No genericity assumption on the other
parameters is used.

Finally, the resultant scaling identity for degrees `(3,4)` is

```text
Res_U(F(t^2,t^3 U),G(t^2,t^3 U)) = t^36 Res_X(F(t^2,X),G(t^2,X)),
```

while the two displayed factors contribute `t^(9*4+12*3)=t^72`. Therefore

```text
Res_X(F,G)|_{sigma=t^2}
 = t^36 Res_U(f,g)
 = -256*lambda^2*t^54+O(t^55)
 = -256*lambda^2*sigma^27+O(sigma^28).
```

The primary order is consequently exactly `27` for every legal
`lambda != 0` specialization.

## Required strata and controls

* **Lower-band/degree drops.** The coefficient `x^4 y^6=1` fixes total degree
  ten and the degrees `(3,4)` of `(F,G)` in this chart. Vanishing any lower
  coefficient does not change the unit leading coefficient of `f` or the
  scaling calculation.
* **`lambda=0`.** The hypothesis is load-bearing. For
  `beta=gamma=delta=0`, `a0=1`, `b1=d0=0`, all other free coefficients zero,
  the exact primary resultant is

  ```text
  4096*sigma^30*(2*sigma^6-1)^2,
  ```

  so the order is `30`, not `27`.
* **Common components.** The family can have a global common component away
  from the primary chart even with `lambda != 0`. For example, set
  `beta=1`, `a3=1`, and set all other free parameters to zero (in particular
  `a0=a1=a2=a4=a5=b0=b1=b2=c0=c1=c2=d0=gamma=delta=0`). Then

  ```text
  P=x^4(y^6+y^3)-2*x^3*y^4-2*x^2*y^5+2*x*y^3+y^4,
  lambda=1,
  gcd(P_x,P_y)=y^2.
  ```

  Its primary-chart resultant is still
  `-16*sigma^27*(729*sigma^6-362*sigma^3+16)`, with order `27`; the
  opposite chart detects the shared component and has identically zero
  resultant. This is why the result here is explicitly local. If “legal” is
  defined to require a globally proper polar intersection, this control is
  outside that legal subset, while the uniform primary calculation remains
  valid on the subset and proves that no shared component passes through the
  primary point when `lambda != 0`.

## Research boundary

**CONSUMER:** a future source-to-chart bridge may use the order-27 primary
budget for this exact retained-prefix family.

**FIRST OPEN IMPLICATION:** proving that every intended q=3 RNS/Keller source
admits this family and chart, with the stated parameter relations and no
omitted passports/collisions. This note supplies no such bridge.

**REVIEW REQUEST:** a fresh Luna Max agent that did not author notes 58/59
should independently verify the weighted substitution, the two formal branch
lifts, the resultant scaling, and the interpretation of common components.
