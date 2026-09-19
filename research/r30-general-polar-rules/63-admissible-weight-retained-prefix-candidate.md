# (u,v)=(2,19), q=3 retained-prefix sparse control — bounded candidate

19 September 2026. **EXACT-COMPUTATION-SCOPED; the source bridge, Keller
applicability, and JC2 remain OPEN.** Companion checker:
`check_admissible_weight_retained_prefix.py`.

This is a higher-weight mechanism control, not a native Keller construction.
The working-tree base observed for this replay is
`b4a6029d63625b9309390851aba57ba5fcbbdbe3`. No PLAN or proof-graph edit is
made here.

## Frontier packet and hypotheses

The exact target is the retained-prefix/resultant calculation for the sparse
weight data

```text
(a,b,k,r)=(2,9,10,2),  (u,v)=(a,k+b)=(2,19),  q=1+a*(k-1)/b=3.
```

The source object is the literal one-coordinate sparse polynomial

```text
H=x^2*y^19-y^10,
P_beta,lambda=(H+beta*x)^2+lambda*x,   lambda != 0.
```

Its native support is contained in `[0,4] x [0,38]`, and its leading
coefficient `[x^4*y^38]P` is one.  The displayed coefficient image is

```text
x^4*y^38 - 2*x^2*y^29 + y^20
 + 2*beta*x^3*y^19 - 2*beta*x*y^10 + beta^2*x^2 + lambda*x.
```

No polynomial mate `Q` is supplied.  Thus this is a P-only sparse control,
not a Keller pair; no Keller-only identity or source-to-normal-form bridge is
used.  In particular, the fact that `(u,v)` is in the recorded hard-core
weight range does not make this displayed control an admissible RNS source.
That applicability implication is the first open bridge.

The falsifier for this lane is an exact reconstruction mismatch, an omitted
prefix branch, or failure of the resultant order below.  A successful replay
only supplies a reusable control for the retained-prefix mechanism.

## Retained-prefix chart and coefficient image

Use a chart parameter `t` with source coordinate `x=t^9` and set

```text
y=t^(-2) - (beta/9)*t^27 + (w/9)*t^18.
```

For `q=w-beta*t^9` and

```text
A=1+(t^20/9)*q,
```

the cancellation is exact:

```text
H=t^(-20)*(A^19-A^10)
 = (q/9)*A^10*(1+A+A^2+...+A^8).
```

Consequently `H+beta*t^9=w+O(t^20)`, and direct substitution gives

```text
P_hat = w^2 + lambda*t^9 + (28/9)*w^3*t^20 + O(t^29)
       = w^2 + lambda*x + O(x^2)
```

in the chart valuation (`x=t^9`, so `t^20` is beyond `x^2=t^18`).  The
coefficient `-(beta/9)t^27` is a nonconstant retained prefix.  The chart
Jacobian is `det d(x,y)/d(t,w)=t^26`; it is a ramified local chart at `t=0`,
not a claimed polynomial source automorphism.

## Primary polar resultant

Here `M=ar=4`, `N=(k+b)r=38`, and `D=M+N=42`.  Homogenizing in the primary
projective chart `x=X/sigma`, `y=1/sigma` gives

```text
Phi=(X^2-sigma^11+beta*X*sigma^20)^2 + lambda*X*sigma^41,
F=Phi_X,
G=42*Phi-sigma*Phi_sigma-X*Phi_X
  =2*(19*X^2-10*sigma^11)*(X^2+beta*X*sigma^20-sigma^11).
```

The exact resultant in `X` is

```text
Res_X(F,G) = -8*lambda^2*sigma^115 * (
    12960 - 36556*beta^2*sigma^29
    - 15884*beta*lambda*sigma^39
    - 6859*lambda^2*sigma^49
    + 14440*beta^4*sigma^58).
```

Therefore the selected primary polar order at `[0:1:0]` is exactly `115`
for every specialization of this displayed two-parameter control with
`lambda != 0`; its leading coefficient is `-103680*lambda^2`.  This agrees
with the recorded sparse prediction

```text
M*(D-k-1)-b = 4*(42-10-1)-9 = 115,
```

For the unshifted sparse member `beta=0`, the recorded affine critical-count
formula gives `a*k*r+b=2*10*2+9=49`.  The retained `beta=1` deformation is
checked for the chart and primary order only; no affine critical count is
silently transferred to it.  The checker evaluates both `beta=0` (the sparse
control) and `beta=1` (the explicit nonconstant-prefix control).  No claim is
made about the opposite projective chart, global polar properness, or a
larger native coefficient image.

## q=3 control and OPEN boundary

The existing exact q=3 replay remains the small control:

```text
python3 research/r30-general-polar-rules/check_q3_prefix_retaining_family.py
```

It verifies the enlarged `[0,4] x [0,6]` family by direct substitution into
`y=x^(-2)+beta*x+(gamma+w)*x^2+delta*x^3`, including

```text
lambda_q3=d0+b1+beta*c2+2*beta*a3-beta^3-2*gamma*delta,
P_hat=w^2+lambda_q3*x+O(x^2),
```

and its explicit nonconstant-prefix control has primary order `27`.  That
checker reports `uniform-primary-27 ... OPEN`, and this note preserves that
label.  The higher-weight factorization above is uniform only inside the
displayed square-completed P-only control; extending it to the full native
RNS coefficient image, constructing a Keller mate, or transporting every
source prefix to this chart remains OPEN.

## Exact replay

```text
python3 research/r30-general-polar-rules/check_admissible_weight_retained_prefix.py
```

Expected output includes `PASS`, normalized rows
`P_hat = w^2 + lambda*t^9 + O((t^9)^2)`, primary order `115`, and the
explicit `OPEN` source/Keller boundary.
