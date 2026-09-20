# Audit: coordinate–missing shortcut does not close the hyperbolic lane

20 September 2026. **NEGATIVE CONTROL / TERMINAL CLAIM REJECTED.**
Base inspected before integration: `main@71ecf711d02e6be634c485adf36d72946cc5cec4`.
This note audits the proposed implication

[
	ext{hyperbolic common root }G=x	ext{ or }y
Longrightarrow
	ext{no missing divisor}.
]

The implication is not proved by the supplied valuation argument. No JC2
conclusion is promoted.

## 1. Valid pieces

Let (X=operatorname{Spec}mathbf C[x,y]hookrightarrow Y) be the Zariski-main
open immersion into the finite normalization of the target in
(mathbf C(x,y)), and let (Esubset Ysetminus X) be a missing prime.

Because (P,Q) are pullbacks of target coordinates, they are regular on
(Y), hence

[

u_E(P)ge0,qquad 
u_E(Q)ge0.
]

Also at least one of (x,y) has negative (E)-value. Indeed, if both were
nonnegative, (mathbf C[x,y]subsetmathcal O_{
u_E}), so the valuation
would have a center on (X). Its image in the separated model (Y) would be
the same center as the generic point of (E), contradicting
(Esubset Ysetminus X).

These facts do not identify the endpoint valuation with a chosen hyperbolic
weight.

## 2. First fatal gap: no valuation/weight proportionality

For a hyperbolic weight
[
w(x)=-a,qquad w(y)=b,qquad a,b>0,
]
the assertion
[

u_E(x)=-at,qquad 
u_E(y)=bt
]
is an additional theorem, not a consequence of a missing divisor or of the
weighted-layer argument.

The fixed reviewed nonmonic boundary chart already gives the exact warning
[
x=z^{-2},qquad y=z^{-3}+z+z^6w,
]
so
[

u(x)=-2,qquad 
u(y)=-3.
]
Both source coordinates have poles. No nonzero scalar multiple of a
mixed-sign hyperbolic weight has these two values. The same chart has the
nonzero discrepancy excess recorded in the filtered-hyperbolic note,
(Delta_E=9).

Thus a hyperbolic Newton/weight filtration cannot be silently replaced by the
actual divisorial valuation filtration.

## 3. Second fatal gap: weight initial is not valuation initial

Even if a legal filtered reduction has
[
operatorname{in}_w(P)=alpha x^r,
]
it does not follow that
[

u_E(P)=r
u_E(x).
]

That equality requires (alpha x^r) to be the actual lowest
(
u_E)-piece of (P), with no lower-valued support and no relevant
cancellation. The weighted theorem supplies neither assertion.

Consequently the deduction
[

u_E(P)ge0Longrightarrow
u_E(x)ge0
]
is unavailable without a new adapter from the hyperbolic filtration to the
endpoint valuation.

## 4. Third fatal gap: the monomial comparison is false

Even granting
[

u_E(x)ge0,qquad 
u_E(y)<0,
]
the claim that every monomial (x^iy^j) with (j>0) is more polar than
(x^r) is false in general:

[

u_E(x^iy^j)=i
u_E(x)+j
u_E(y)
]

need not be smaller than (r
u_E(x)) when (i>r). Large positive
(x)-value can compensate a negative (y)-value. A support or Newton-face
restriction strong enough to rule this out would itself be a new theorem.

Hence one cannot conclude (P,Qinmathbf C[x]).

## 5. The fixed positive survivor is not eliminated

The positive initial algebra
[
T=mathbf C[a,b,c^2,c^3,ac,bc]
subset
ar T=mathbf C[a,b,c]/(ac^2-b^3-a^4)
]
has its degree-nine normalization defect represented by (c).

The proposed argument does not identify this positive-degree common root
with the coordinate (G) produced by a hyperbolic no-mate theorem. The two
filtrations are different, and no same-source bridge has been proved.
Therefore (R=c) remains a survivor at the recorded scope.

## 6. What can be salvaged

A genuinely valid conditional statement is much narrower.

If, for one actual missing divisor (E),

1. (G=x) and (P) has a common-root leading term (alpha x^r) with r>=1;
2. that term is also the unique lowest (
u_E)-piece of (P); and
3. (
u_E(x)<0),

then regularity of (P) on (Y) is impossible, since
[

u_E(P)=r
u_E(x)<0.
]

This is useful only after proving the missing filtration/valuation adapter.
It is not presently a terminal theorem.

## 7. Current mathematical frontier after main@71ecf711

The concurrent filtered-hyperbolic result proves a finite legal target-shear
descent when a positive maximal hyperbolic initial (H) is **not** a proper
power. Its exact stopping boundary is

[
operatorname{in}_w(P)=A^r,qquad
operatorname{in}_w(Q)=A^s,qquad
(r,s)=1,quad r,sge2,
]

because the centralizer supplies powers of (A), while the required target
shear can demand a fractional power of (P).

Therefore the highest-value live alternatives are:

- prove a legal finite descent in this coprime proper-power sector; or
- prove an actual-source endpoint adapter relating a suitable hyperbolic
  filtration to (
u_E) strongly enough to transfer leading terms and
  regularity.

The raw coordinate–missing shortcut supplies neither.

**Verdict:** terminal contradiction rejected; proper-power and
source/valuation adapter gaps remain open.
