# Limits of canonical secant residues

22 September 2026. **AUTHOR-PROOF; independent review pending.**
Author: `big_picture_strategy_max`. Base:
`bd4c254e5d3f308c486f79cba26493db8985df54`.
The exact source-area identity is independently reviewed in the
[preceding checkpoint](../secant-residue-defect-low/review-astra/review.md).
The new statements below are a plane-automorphism calibration and an
all-degree rational-source control. Neither proves unrestricted JC2.

## The proposed implication and its first gap

For a plane pair with Jacobian one, restrict to the line `y=mt+b` and put

```text
p(t)=P(t,mt+b), q(t)=Q(t,mt+b), h=t-s,
f=(p(t)-p(s))/h, g=(q(t)-q(s))/h,
J0=det(d(f,g)/d(t,s)).
```

At an isolated simple off-diagonal collision, the canonical residue is
`1/(h J0)`. The reviewed identity identifies the trace of source area on
the collision surface with `-T_1 dm wedge db`, where

```text
T_H = sum H(t,mt+b)/(h J0)
```

and `T_1` denotes the constant numerator. This is a residue trace, not
the trace of the identity endomorphism of the finite collision algebra.
Its terms can cancel. In this note all displayed sums have simple support;
the corresponding local residue definition allows nonreduced support.

The attempted producer was to deduce emptiness of the collision scheme
from a global vanishing or extension theorem for this canonical trace.
Two exact obstructions delimit that attempt:

1. Even for a polynomial plane automorphism, diagonal and infinity
   contributions to a global residue calculation can both be nonzero.
2. On a punctured plane, a constant-Jacobian two-output map can have
   nonempty finite generic collision fibres while every canonical trace
   moment of any prescribed bounded polynomial degree is zero.

Thus dropping either boundary term is invalid, and scalar vanishing
(even with any fixed finite collection of polynomial moments) supplies
no collision detector under the second control's hypotheses. A producer
would have to use global polynomial source data to overcome this gap.

## The diagonal term for an actual polynomial Keller pair

Let `Jac(P,Q)=kappa != 0`. Work on a line for which `p'` is squarefree.
At a diagonal point `t=s=alpha` with `p'(alpha)=0`, immersion implies
`q'(alpha)!=0`. Regard the meromorphic form as having ordered denominator
functions `f,hg`. Its simple diagonal residue is

```text
Res_alpha [dt wedge ds/(f h g)] = -1/(p''(alpha) q'(alpha)).       (1)
```

Indeed the two rows of the denominator Jacobian at that point are
`(p''/2,p''/2)` and `(q',-q')`, of determinant `-p''q'`.
The identity `p' Q_y-q' P_y=kappa` then gives

```text
D(m,b) = (1/kappa) sum_{p'(alpha)=0} P_y(alpha,m alpha+b)/p''(alpha)
       = (1/kappa) [t^-1] P_y(t,mt+b)/p'(t).                    (2)
```

The last equality is the partial fraction formula for a squarefree
denominator; any polynomial part contributes no coefficient of `t^-1`.
These statements are restricted to the stated squarefree-line locus.
They neither assert that this locus is always nonempty nor discard
multiple diagonal intersections outside it.

## Nonzero boundary terms on a polynomial automorphism

Take the actual polynomial plane automorphism

```text
H=x+y^2, P=H^2+y, Q=-H;                 Jac(P,Q)=1.
```

On `y=x`, write `H(t)=t+t^2`. Then

```text
p=t^4+2t^3+t^2+t, q=-t^2-t,
f+g(H(t)+H(s))=1.
```

There are no affine off-diagonal collisions. Also `p'` is squarefree,
and (2) gives `D=-1/2`. An independent calculation uses the rational
function `1/((2t+1)p'(t))`: its residues at the roots of `p'` are
exactly (1), its extra pole at `t=-1/2` has residue `1/2`, and its
residue at infinity is zero.

The infinity contribution can be computed without assuming a residue
vanishing theorem. Set `t=1/r, s=z/r`. Define

```text
G=-(1+z+r),
F=1+z+z^2+z^3+2r(1+z+z^2)+r^2(1+z)+r^3,
L=1+z^2+r(1+z).
```

Then `F+GL=r^3`, and the meromorphic form becomes

```text
-r^2 dr wedge dz / ((1-z) F G).
```

The only common infinity point of the homogenized ordered divisors
`f` and `hg` is `(r,z)=(0,-1)`. Here `1-z` is a unit. Replacing
`F` by `F+GL=r^3` has determinant one. Eliminate `G` using
`z=-1-r` and `G_z=-1`. The residue is therefore

```text
Res_{r=0} dr/(r(2+r)) = 1/2.
```

The nonzero diagonal term and nonzero infinity term cancel exactly.
This example does not refute vanishing of the off-diagonal canonical
trace for polynomial Keller pairs: that trace is zero here because the
pair is an automorphism. It refutes the attempted proof step that
either of these other terms vanishes automatically.

## A constant-Jacobian control with invisible collisions

For any integer `r>=1`, write `n=2r` and let

```text
X=Spec C[x,x^-1,y],
P=x^2, Q=y/(2x)+x^(-n-1).                              (3)
```

These are regular functions on the original carrier `X`, with
`Jac(P,Q)=1`. The map has degree two: for any target value with
`P!=0`, both square roots `x` give a unique `y`. It is finite étale
over that target open. The source Liouville difference is exact on X:

```text
P dQ-x dy = d(-xy/2 + (n+1)/(n-1) x^(1-n)).             (4)
```

Neither Q nor the primitive in (4) extends polynomially across `x=0`.
This is a rational control on a punctured plane, not a polynomial
plane Keller counterexample.

On the source line `y=mx+b`, for `b!=0`, distinct collisions are exactly

```text
s=-t,                    b t^n+2=0.                  (5)
```

There are `n` ordered simple collisions, all in `X`. To see this,
`p=t^2` gives `f=t+s`, and on `s=-t`,

```text
g(t,-t)=(b t^n+2)/(2t^(n+2)).
```

Since `J0=g_s-g_t=-d g(t,-t)/dt`, equation (5) gives

```text
J0=n/t^(n+3),
1/(h J0)=t^(n+2)/(2n).                                (6)
```

This also follows directly from the source area, independently of
divided differences. Parametrize the collision surface by `(t,m)`:
`b=-2t^-n`, `x=t`, `y=mt-2t^-n`. Then

```text
dx wedge dy=t dt wedge dm,
dm wedge db=2n t^(-n-1) dm wedge dt.
```

The coefficient of source area is `-t^(n+2)/(2n)`, as required by the
reviewed sign convention.

For numerator `x^k`, (6) yields the exact moment formula

```text
T_(x^k) = (1/(2n)) sum_{t^n=-2/b} t^(n+2+k)
        = 0,                         if n does not divide n+2+k,
        = (1/2)(-2/b)^((n+2+k)/n),    otherwise.       (7)
```

The root-sum identity follows by multiplying one root by all nth roots
of unity. In particular:

* For `r=1`, the constant moment is `T_1=2/b^2`.
* For every `r>=2`, `T_1=0` although the collision fibre has `2r` points.
* For `0<=k<n-2`, all `T_(x^k)` vanish. The first nonzero nonnegative
  moment occurs at `k=n-2` and equals `2/b^2`.

If `N<n-2`, any polynomial `H(x,y)` of total degree at most N restricts
on the line to a polynomial of degree at most N in t. Thus all its
moments vanish, identically as rational functions of `(m,b)`.
Given any fixed finite collection of polynomial weights, choosing
`n` larger than their degree bound plus two defeats their joint use
as a collision detector on this class of sources.

At `b=0` the collision fibre is empty; the points escape to infinity as
`b` tends to zero. For `r>=2` the scalar trace extends as the zero form
across that value, despite the nonproper collision projection. Hence
scalar trace extension is not equivalent to properness even for these
exact-symplectic two-dimensional sources.

## Scope, verification and the surviving gap

The proof is uniform in r; no finite search establishes its quantifier.
[check.py](check.py) verifies the automorphism and its diagonal/infinity
terms exactly. For `r=1,...,5`, it independently checks (3)--(6) from
the original rational outputs and from the collision parametrization.
It also compares (7) with matrix traces in the quotient
`Q(b)[t]/(t^n+2/b)`, including the first nonzero moment. A deliberately
wrong constant-moment prediction is rejected at `r=1`, and a wrong
zero prediction at the first surviving moment is rejected for every r.
All arithmetic is exact over rational function fields.

The reviewed sheared-surface calculation shows that the Keller weight
can detect a defect invisible to the control's own volume weight.
The present controls show why that distinction is not yet a global
inverse theorem. No degree bound, positivity, properness, or residue
vanishing for actual noninvertible polynomial Keller pairs is proved.
Nor is there a dimension-free inversion argument that evades the C3
control: the missing step is precisely a global polynomial plane-source
restriction on the entire residue pairing, beyond its scalar trace or
any source-independent finite list of moments.

An effective degree bound on separating weights would still need a
Keller-specific theorem forcing those moments to vanish. Proving
nondegeneracy of the full residue pairing alone is a general complete
intersection fact and supplies no new producer. Likewise assuming
regular extension of every trace across escaping secants would simply
rename the unresolved extension problem. This checkpoint stops at
that exact gap; it does not assign an equivalent reformulation as a
new proof task.
