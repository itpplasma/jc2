# Equal-pole chart comparison

**Disposition: scoped no-go for improvement by the second chart.** On a
source-valid equal-pole profile, the $x$- and $y$-chart inequalities are
identical after the regular coordinate change on their overlap. They give

\[
q\le 2M-r\le 2M-1,
\]

where $r\ge1$ is the common contact order. The second chart does not improve
the bound to $q\le2M-2$, or to $A_E\ge2M$.

## Calculation

Assume $-v_E(x)=-v_E(y)=M>0$, and that $P|_E$ is finite and nonconstant
while $Q$ has pole order $q>0$. In the $x$-chart put

\[
u=1/x,\qquad v=y/x,
\]

and let the closed center be $(u,v)=(0,c)$. Equal pole orders imply
$v_E(v)=0$, hence $c\ne0$. Set $r=v_E(v-c)\ge1$. The volume identity
and the smooth-point discrepancy bound give

\[
\operatorname{ord}_E(dx\wedge dy)=-q-1=-3M+A_E-1,
\qquad q=3M-A_E,
\]

\[
A_E\ge v_E(u)+v_E(v-c)=M+r,
\qquad q\le2M-r.
\]

In the $y$-chart put $w=1/y, z=x/y$. The center is
$(w,z)=(0,c^{-1})$, and on the overlap

\[
w=u/v,\qquad z=1/v,\qquad
z-c^{-1}=-\frac{v-c}{cv}.
\]

Since $v$ is a unit along $E$, $v_E(w)=M$ and
$s:=v_E(z-c^{-1})=r$. The transition is a local isomorphism, so the log
discrepancy in these coordinates is the same $A_E$. Directly,

\[
dx\wedge dy=w^{-3}\,dw\wedge dz,
\]

which yields again $-q-1=-3M+A_E-1$, hence $q=3M-A_E$. The smooth-center
bound is again $A_E\ge M+s=M+r$. Thus the second inequality repeats the
first exactly; adding them only repeats the same lower bound on $A_E$.
Because $r\ge1$, the already known strict bound $q\le2M-1$ follows, with
no further decrement unless an additional theorem forces $r\ge2$ (or stronger).

## Scope and control

This computation does not prove $A_E\ge2M$ for actual Keller sources: that
would require $r\ge M$, which the two chart inequalities do not supply.
The rational full-J control
$P=y/x, Q=-x^2/2$ has $J=1$, and on the strict line at infinity
$M=1, A_E=1, q=2$. It shows why a universal claim for arbitrary rational
full-J maps is invalid. It is outside the source-valid argument: $P$ has an
affine pole along $x=0$, and the strict line has a generic rather than a
closed center in the chart used above. It is not a counterexample for
polynomial Keller sources.

Inputs: `research/jobs/UFC/global-differentials/volume-poles/continuation-20260925/result.md`
and `research/jobs/UFC/pointwise-gamma/affine-poles/result.md`. Consumer:
`UFC_SIGN`. No shared state or graph status is changed.

## This capsule's next-test disposition

The source-valid equal-pole hypothesis gives only that the common chart
coordinate $v=y/x$ is a unit with residue $c\ne0$. Under the $y$-chart change,
$z-c^{-1}=-(v-c)/(cv)$, so its contact valuation is exactly the same
$r$, with no added vanishing forced by polynomial extension. The discrepancy
and volume identities also remain invariant under this regular coordinate
change. Thus combining the two charts cannot force $r\ge2$ or improve the
bound. No independent source theorem forcing $r\ge2$ is obtained here; this
is a scoped no-go for the proposed chart-symmetry mechanism, not a no-go for
all source-derived arguments.

Evidence status: this capsule addresses **T1** (universal divisorwise sign)
only, through the equal-pole subcase. It establishes neither T1 nor a source
counterexample to T1. **T2** (sign implies generic degree one) is untouched.

## Source-valid obstruction to the `rho >= 2` test

The stronger proposed next test, a source-uniform reason for `rho >= 2`, is
false even for a polynomial Keller automorphism. Take
`P=x+y`, `Q=y`, so `dP wedge dQ=dx wedge dy`. In the original `x`-chart at
infinity, put `u=1/x`, `v=y/x`, and blow up the closed point
`(u,v)=(0,-1)`. In the blowup chart `v+1=u*t`, the exceptional divisor is
`E=(u=0)` and

```
P = x+y = t,       Q = y = t - 1/u.
```

Thus `P|E=t` is finite and nonconstant, `q=-v_E(Q)=1`, and
`v_E(x)=v_E(y)=-1`, so `M=1`. The contact coordinate is
`xi=v+1=u*t`, hence `rho=v_E(xi)=1`. This is an actual polynomial Keller
source and a closed-center divisorial valuation satisfying the capsule's
equal-pole hypotheses, but it has `rho=1`, not `rho>=2`. Its log discrepancy
is `A_E=2`; accordingly `q=3M-A_E=M`, so it has no positive gradient gap.

This rules out proving `rho>=2` uniformly on the stated source-valid
equal-pole class. It does not falsify a stronger condition restricted to
positive-gap profiles (`q>M`), and it supplies no such condition: by the
existing inequality, those profiles have `rho<M`, while no additional
source-derived lower bound on `rho` is established here. The positive-gap
subcase remains open. T1 and T2 remain unchanged.
