# C45 clause and pole audit

23 September 2026. Independent source reconstruction; no authority status
claimed. Base read: `d23f3842787691667a51614eedc15eee6fb96887`. The audited
shared packet was `research/coord-20260922/bn2-chart-c45-e1-return/proof.md`
(SHA-256 `84fe170623500eec6a3fb77cc5008ba619ec175aec2faadd13aeb14e625465f9`)
and its Opus review (SHA-256
`fd0325044f397f684ccbe82d2fdad02bd1cb7a479ce1d4bf0e827a0948175987`).
This note addresses only the exact admitted d=24, G=45 C45 chain.

## Theorem 2.20 and the lower face

In the standard `(2,3)` pair, the printed chain is
`((A0,A0'),A1)` with `A0=(12,33)`, `A1=(11/3,8)`, and `l0=1`. Since
`A1` is nonintegral, clause (7)'s type-II.a case (`A1=A0'` in the original
integer lattice) is impossible. In clause (8), orthogonality to
`A0-A1=(25/3,25)` gives `(rho,sigma)=(3,-1)` and `l1=lcm(3,1)=3`.
The printed formula (2.5) then reads

    A1 = (k0/2,0) + (m_lambda/2)(1/3,1),

so `m_lambda=16` and `k0=2`. Clause (13) has `t=0` because `l1=3`, and
therefore makes `A0'` the actual last lower corner of the original pair.
Its positive `(1,-1)` value selects `A0'=(1,0)`. The original face in
`(U,V)=(u,f+lambda)` consequently has endpoints `(2,0),(24,66)` and is

    ell_(3,-1)(P) = U^2 q(UV^3),   deg(q)=22,   q(0) != 0.

The selected nonzero root of `q` has multiplicity exactly 16, because
`z -> z^3` is unramified at the selected `lambda != 0`. The leading
bracket vanishes (weight `6+9-2>0`); the `(2,3)` relation gives
`q=(t-alpha)^16 s1(t)^2`, with `deg(s1)=3` and `s1(0)s1(alpha)!=0`.
Thus the earlier proposed full face `(UV^3-alpha)^22` is not a consequence
of Theorem 2.20: it would encode `m_lambda=22` and give `A1=(14/3,11)`.

## Auxiliary and preserved E1 valuation

After swapping to `(X,Y)=(V,U)`, the face is `Y^2 q(X^3Y)` with
`eta=(-1,3)`, value 6, and starts `(66,24),(99,36)`. Theorem 2.6's
weight-2 auxiliary has the form `c X^-2 + XY h(X^3Y)`. The nonzero
constant coefficient `q(0)` forces `c=0`; the top coefficient equation
forces `deg(h)=7` (degree zero would require a monomial face). Hence
`st(F)=(22,8)=(2/3)(33,12)`. Corollary 7.4 therefore propagates sixth
powers from this edge. This calculation uses only `deg(q)=22`, not the
residual factor `s1`.

Keep the original source `C[f,u]` and its actual normalized divisor
valuation `nu=ord_E1`. With `X=f+lambda` and
`u=z^3 L-z^5 beta(z^-1)`, the Laurent coordinate

    Z = u + beta4 X^-1 + (beta3+lambda beta4) X^-2

satisfies `nu(X)=-1`, `nu(Z)=3`, and
`res(X^3 Z)=res(L)-beta2-2 lambda beta3-lambda^2 beta4`, which remains
transcendental. This is a Jacobian-one Laurent shear in the same source
field. Its correction terms have `eta`-weights 1 and 2, below the `Y`
weight 3, so the actual lower face, the bracket, and the auxiliary
certificate are preserved. Transcendence makes `nu` monomial on
`C[X,X^-1,Z]`; for `omega=(1,-3)`, `v_omega(P)=-nu(P)=2`.

## Power-pole contradiction

The `omega`-maximal vertex just counterclockwise of `omega` has value 2.
Every point of the `eta` face has `omega`-value `-6`, so this vertex is
off that face and the first intervening Newton edge occurs strictly
between `omega` and `eta`. The proof's split into cones around `(0,1)`
shows positive support throughout this interval, including the boundary
case `eta=-omega` where the older strict-cone argument does not apply.
Corollary 7.4 makes that edge a sixth power in the integral Laurent
lattice. Its endpoint must lie in `6 Z^2`, so its `omega`-value is
divisible by 6, contradicting the actual E1 value 2.

The multichart support family and the quadratic-field bracket-`x` face
control do not refute this step: the former has no Keller mate, and the
latter has nonconstant bracket and no E1 pole. Both fail the actual Keller
pair input to Theorem 2.6/Corollary 7.4. The C45 exclusion is therefore
sound at the stated admitted-cell scope; this audit gives no arbitrary
row-8c admission result or unrestricted JC2 conclusion.
