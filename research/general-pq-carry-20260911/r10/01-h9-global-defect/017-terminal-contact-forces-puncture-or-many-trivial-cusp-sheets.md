# Terminal contact valuation in the radial cover: corrected original-field consequence

Status: AUTHOR PROOF for section 1 only; all compactification-surjectivity
conclusions from earlier versions are **RETRACTED**. Independent review pending.
Decision: PIVOT back to the marked incidence after hostile multi-sheet control.

## 1. What a terminal B-root really gives

In the actual radial cover write

    F=h(z)t^(mD)+lower,
    G=k(z)t^(nD)+lower,
    Delta=t^(mnD)(B(z)+lower powers of t^-1),

with `B=k^m-Lambda*h^n` and `(B,B')=(1)`. For any root alpha of B, putting
`tau=t^-1` gives a unique formal branch

    z=alpha+O(tau).

The contact Bezout identity implies `h(alpha),k(alpha)` are nonzero. For the
global cusp parameter s on the normalization, `F=s^m,G=mu*s^n`, so in this
radial-cover valuation w

    w(s)=-D,       w(y)=H>0.                             (1)

Let v be the normalized restriction of w to the original source function
field and let `e_chart>=1` be its ramification index in the radial cover.
Because s and y belong to the original field,

    v(s)=-D/e_chart,       v(y)=H/e_chart.               (2)

Thus every selected terminal B-root produces a genuine original boundary
valuation of the global defect normalization at which s has a pole and y has
a zero. This statement survives deck identifications; distinct radial roots
are NOT asserted to restrict to distinct original valuations.

## 2. RETRACTED root-counting inference

The earlier version claimed that all `deg B` roots give distinct original
boundary points of pole order D. False: the radial chart is a finite field
cover and deck/ramification orbits can identify roots downstairs. Therefore
no geometric-degree sum may count the roots before quotienting by the actual
cover.

## 3. RETRACTED surjective-etale compactification lemma

The earlier version also claimed

    pi:X->A^1 etale and pi(X)=A^1  ==>  X=A^1.          (FALSE)

Counterexample:

    X=A^1_z \ {1,-1},       pi=z^3-3z.

The derivative is `3(z^2-1)`, so pi is étale on X, yet it is surjective. The
removed ramified point z=1 over -2 is accompanied by the retained simple point
z=-2; similarly z=-1 over 2 is accompanied by z=2. Thus a finite branch value
of the compactification need not be omitted by the affine étale component.

Hence (1)--(2) do NOT imply a finite puncture/nonproper target value. A
compensating pole of y or a removed ramification point can lie over a finite
s-value also attained by another sheet.

## 4. Exact surviving boundary statement

On the projective completion of the original normalization component, the
point supplied by (2) contributes a positive zero of y and a pole of s.
The divisor of the nonzero rational function y therefore has compensating
poles elsewhere. Their target s-values and companion points are unrestricted
by the present theorem.

This literal divisor datum is the whole surviving normalization consequence.
A universal contradiction must control the complete fibres or return to the
full marked source incidence. No finite-puncture, degree-one-sheet,
nonproper-value, irreducibility or geometric-degree conclusion is retained.
