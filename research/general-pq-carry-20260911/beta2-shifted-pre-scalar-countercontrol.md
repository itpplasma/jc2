# A beta-two shifted branch survives all pre-scalar rows

12 September 2026. EXACT NEGATIVE CONTROL / AUTHOR CALCULATION; independent
review pending. Original unrestricted JC2 remains OPEN.

This is a deliberately small countercontrol for the arbitrary-(p,q)
producer. It shows that even on the (2:3) line, the zero canonical rows do
not force square composition. The example has zero forced scalar carrier, so
it is not a Keller counterexample and is not a surviving JC2 branch.

## 1. The constant-digit slice

Take

    p=2d, q=3d, beta=2, D=t^2,

and restrict every D-adic digit (C_h) to be constant in (t). Thus the
polynomial (A) is a polynomial (F(D)) in (D). Retain only the two
Magnus columns

    a_(3d)=1,  a_d=a,

with (a\in\mathbb C^*); all other columns are set to zero. Let (G(D)) be
monic of degree (d), with no (D^{d-1}) term, and put

    F(D)=G(D)^2+e,  e=-4a/3.                             (1)

Because (F-G^2) is constant, (G) is the monic approximate square root of
this (F). Since (e\ne0), the polynomial is not a square with this
approximate root.

## 2. Exact Laurent calculation

At infinity set (u=e/G^2). The selected Magnus expression is

    F^(3/2)+a F^(1/2)
      =G^3 (1+u)^(1/2) (1+u/4).                         (2)

The scalar series begins

    (1+u)^(1/2)(1+u/4)
      =1+(3/4)u+0*u^2+(1/32)u^3+O(u^4).                (3)

Since (3e/4=-a), (2) is

    G^3-aG+(1/32)e^3 G^(-3)+O(G^(-5)).                 (4)

The first two terms are polynomial in (D), while (G^{-3}) starts at
(D^{-3d}). Therefore the canonical D-adic tail satisfies

    R_1=...=R_{2d}=0.                                   (5)

In particular all (2d-1) pre-scalar rows vanish, but the digit defect
(F-G^2=e) is nonzero. The first nonzero tail coefficient occurs at order
(3d), so this restricted family also has no nonzero scalar carrier at order
(2d).

## 3. What the control says

The exact family refutes the local implication

    zero pre-scalar rows  =>  proper-power digit state.

It does not refute the full producer target, because that target also uses the
nonzero scalar row, the remaining Magnus columns, both proper-power ends, the
source character and original-plane polynomial descent. The computational
replay only checks the displayed rational Laurent models for (d=2,\ldots,6).

The useful discriminator is that a successful universal argument must explain
where the scalar carrier or the two-ended/source constraints eliminate this
constant-shift branch; extending the pre-scalar row recursion alone cannot do
so.
