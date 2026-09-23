# An admissible corner chain and polynomial auxiliary do not force the SLE shear gate

23 September 2026. AUTHOR-PROOF / exact control; independent review pending.
Owner: `astra_sle_uniform_chart_max`. Assignment base:
`873653dc66d5dfd13205e6b7f9ef084fa4d5bb76`. The exact freeze base, source
hashes, and worktree-patch digest are in `freeze.json`. No authority file,
shared index, commit, or remote branch is changed by this packet.

## Claim and scope

The literal E1 chart and pole bounds, original degree ratios, an admissible
complete GGHV corner chain admitting `(m,n)=(2,3)`, and a polynomial solution
of the actual last-face auxiliary equation do **not** imply the strict
`b>2a` hypothesis of the reviewed SLE lemma. The control below has

    d=42, g=21, G=56, eta=(-4,7), p/q=3/7,
    A0=(21,35), A0'=(1,0), A1=(27/7,5), l0=1, l1=7.

It satisfies the complete arithmetic chain definitions, not just a first
corner or a formal denominator ratio. Its lower face and auxiliary are
actual polynomials. It has the literal E1 poles `(2,3)`. The mandatory
centre shear makes the original eta face a monomial, so that face cannot
be used as the SLE anchor after the shear.

This is a **non-Keller control**. It does not satisfy the full conclusion
of GGHV Theorem 2.20 as a chain of actual Keller pairs: in particular, no
actual terminal type-I face or global Theorem 2.6 certificate `G0` is
claimed. It refutes only the implication from the listed necessary-chain,
face, degree, and chart data to the SLE gate. Whether every actual admitted
Keller chart satisfies that gate remains OPEN.

There is also a useful source correction: an actual type-II corner cannot
have `q=1`. GGV Theorem 7.6(8), equivalently GGHV Remark 2.24, gives
`q_t` not dividing the positive integer `d_t`. Therefore `q_t>1`.
The Low numerical `q=1` family fails this necessary condition; it is not a
surviving actual-source possibility.

## 1. One polynomial source and its literal E1 chart

Work in `C[X,Y]`, set

    t=X^7 Y^4,
    R=Y(t-1)^5,
    P=R^2+X^2,       Q=R^3+X^3.

The highest monomials of `R,P,Q` are respectively
`X^35 Y^21`, `X^70 Y^42`, and `X^105 Y^63`. Consequently

    deg_Y(P,Q)=(42,63),     deg(P,Q)=(112,168).

The common-chart numerical bounds hold: `d=2g=42`, `G=56`, and
`16<=G<=4g+1=85`. The polynomial support rectangles have upper-right
corners `(70,42)` and `(105,63)`.

Use the *same* source field and the literal chart

    X=z^-1,     Y=z^2+z^3 L,

with `L` transcendental over `C`. This is exactly
`Y=z^3 L-z^5 beta(z^-1)` with `beta(f)=-f^3`, of degree at most four,
and source translation zero. Direct substitution gives

    t=z(1+zL)^4,
    R=z^2(1+zL)[z(1+zL)^4-1]^5.

Thus `ord_z(R)=2`, `ord_z(P)=-2`, and `ord_z(Q)=-3`.
On writing the substituted outputs as polynomials in `L`, their Laurent
coefficients in `X` have degrees at most `2` and `3` respectively. These
are entire expressions, not finite-jet approximations. The usual
`-deg_Y` valuation also gives the displayed E2 degree data.

## 2. The genuine original face and its unique polynomial auxiliary

For `eta=(-4,7)`, the polynomial `R` is homogeneous of weight seven.
The added monomials `X^2,X^3` have weights `-8,-12`, so

    ell_eta(P)=R^2,       ell_eta(Q)=R^3.

The faces are genuine and have weights `14,21`. Using the SLE start
convention (largest first coordinate minus second coordinate),

    st_eta(P)=(70,42),  st_eta(Q)=(105,63),  (A,B)=(35,21).

Define

    F=XY f(t),        f(t)=(t-1)(7t-8)/16.

This is a polynomial, homogeneous of eta weight three. Direct
differentiation gives

    [F,R]/R = 7t f'(t) + f(t) - 15t f(t)/(t-1) = 1/2.

Hence `[F,R^2]=R^2`. The start of `F` is `(15,9)`, so

    st_eta(F)=(3/7)(35,21),        p=3, q=7.

This is not an arbitrary choice among auxiliary solutions. Every
polynomial of eta weight three has the form `XY h(t)`: solving
`-4i+7j=3` in nonnegative integers gives `(i,j)=(1+7k,1+4k)`, `k>=0`.
If two such polynomials solve the auxiliary equation, their difference
satisfies

    7t h' + (1-15t/(t-1))h=0.

If `h` were nonzero and `e=ord_0(h)>=0`, its leading coefficient in this
equation would be multiplied by `7e+1`, which is nonzero. Thus `h=0`.
The displayed `F` is the unique polynomial auxiliary. In particular any
hypothetical Keller pair with this original face would have this precise
polynomial auxiliary and this denominator.

Every original eta-face point of `P` is `(7j,2+4j)`, `0<=j<=10`.
Its `(1,-3)` value is `-6-5j`, never two. Also `B<A`. The failure is the
shear inequality: `7<2*4`.

## 3. The full necessary arithmetic chain

Here use the source orientation `(x,y)=(Y,X)` of GGHV. The two original
faces become

    x^2(x^4y^7-1)^10,       x^3(x^4y^7-1)^15,

with direction `(rho0,sigma0)=(7,-4)`. The auxiliary in this orientation
is `-F(y,x)`, because swapping variables reverses the Jacobian sign.
Its endpoint is `(9,15)`.

The following checks apply the primary definitions directly; they do not
invoke a table outside its cutoff.

| Necessary condition | Exact verification |
| --- | --- |
| GGHV Definition 2.2: direction and endpoints | `A0=(21,35)`, `A0'=(1,0)`, difference `(20,35)=5(4,7)`; `(7,-4)` is in `I`. The `(1,-1)` values are `-14` and `1`. |
| Definition 2.2: auxiliary lattice | `gcd(21,35)=7`, primitive vector `(3,5)`, `mu=3`; `enF=3(3,5)=(9,15)` and `7*9-4*15=3=rho0+sigma0`. Also `7` does not divide `3`, `3<7`, and `3<=14+1/5`. |
| Possible last lower corner | `(1,0)` is admitted by Definition 1.1(1). |
| Simple-edge test | `gap(7,1)=7`, whereas `v01(enF)-1=14`; thus the edge is not simple. |
| Allowed multiplicity | Definition 2.8 gives `gamma_max=min(35/7,34)=5`. Choose `gamma=5`. |
| Generated corner | `l1=7`, `a1=21*7+(5-35)*4=27`, `b1=5`; hence `A1=(27/7,5)`. |
| Admissible and final | `27/7<5` and `l1-a1/b1=7-27/5=8/5>1`. Definitions 2.11, 2.12, 2.18, 2.19 therefore give a complete chain of length one. |
| Admissibility | Definition 2.25 has no index pair `0<=h<i<=j` when `j=0`; it is satisfied. The actual face-power parameter is `d0=1`, so the extra `q0` not dividing `d0` condition also holds. |
| Terminal output ratio | For `k=1`, `b1*l1-a1=8`, `gcd(5,8)=1`, and `(2+3)*5*1-3*8=1`. Thus `(2,3)` lies in `MN_1(A1)` of Definition 3.3 / Proposition 3.2. |

The face itself realizes the stipulated root multiplicity. In
`z0=x^(4/7)y`, its first polynomial is `x^2(z0^7-1)^10`. Every nonzero
seventh root of unity has multiplicity ten, divisible by `m=2`. At the
root one, formula (2.5) gives

    (k0/m,0)+(m_lambda/m)(4/7,1)
      =(1,0)+5(4/7,1)=(27/7,5).

The cube gives the same corner using `m_lambda=15`, `n=3`. These are
actual fractional-root substitutions of the displayed faces. Since
`l0=1<l1=7`, the original last-corner index specified by Theorem 2.20(13)
is `t=0` in this necessary chain.

For completeness, the terminal endpoint arithmetic also gives
`(rho1,sigma1)=(21,-16)<(7,-4)`, common normalized endpoint
`(27/7,5)`, and candidate starts `(6/7,1)`, `(1/7,0)`. Their weights
are two and three and sum to `rho1+sigma1=5`. This is endpoint arithmetic,
not an assertion that the control's transformed pair has a type-I face.

## 4. The exact shear failure and the non-Keller certificate

The required centre removal is

    Z=Y-X^-2,        ord_E1(X)=-1, ord_E1(Z)=3.

The correction `X^-2` has eta weight eight, strictly larger than the
weight seven of `Y`. It does not preserve the face or its auxiliary
certificate. In fact the entire transformed polynomials satisfy

    ell_eta(P(X,Z+X^-2))=X^-14,
    ell_eta(Q(X,Z+X^-2))=X^-21.

Both are monomials; eta is no longer a genuine edge. This is an exact
failure of the proposed SLE anchor, not just an absent inequality.
The pole remains two because these are the same source functions.

The full Jacobian is

    [P,Q] = 6 X R R_Y (R-X)
          = 6XY(t-1)^9(21t-1)[Y(t-1)^5-X].

It vanishes along `Y=0` and is nonzero as a polynomial. Thus the control
has no constant nonzero Jacobian. In particular the face equation does
not supply the additional `G0 in C[P,Q]` and iterated-bracket certificate
of GGV Theorem 2.6 or its global edge propagation.

## 5. Source bridge, consumer, and exact remaining gap

The reviewed C42 SLE statement is in
`research/coord-20260922/bn3-chart-c42-swapped-edge-return/proof.md`, s.5,
with its independent scoped review in `review-opus/review.md`, s.4.
The actual E1 centre formula is in the reviewed
`common-chart-lower-power-pole-low/proof.md`, s.2. Both are retained.

Primary sources read at the exact version and theorem level:

- [GGHV 1708.07936v1](https://arxiv.org/pdf/1708.07936v1), Definitions
  1.1, 2.2, 2.8, 2.11, 2.12, 2.18, 2.19, 2.25; Theorem 2.20(8),(13);
  Remark 2.24; Proposition 3.2 and Definition 3.3, printed pp.2,4-5,
  7-13,17,20-21. Definition 2.2 was also inspected on the rendered page
  to distinguish barred and unbarred integers in its bound.
- [GGV 1401.1784v3](https://arxiv.org/pdf/1401.1784v3), Theorem 2.6,
  Corollary 7.4, Theorem 7.6(2),(3),(8), printed pp.8,41-42.

Actual-source bridge: a genuine original standard Keller pair supplies
its type-II last corner and an actual certificate by these theorems.
The chain supplies `q>1`; it does not by its defining arithmetic force
the original edge to survive the E1 centre shear. The displayed control
realizes all of the listed weaker inputs and fails that survival.

Closest prior control: Low's `eta=(-1,2)`, `R=Y(X^2Y-1)^13` example has
an auxiliary but no checked complete chain. The present control adds a
complete admissible chain and the terminal `(2,3)` test, at `G=56`
beyond the printed degree-150 tables. No finite search or cutoff is used
to prove this existence statement.

The first decisive checkpoint was existence of that complete chain;
sections 2-3 settle it. The consumer is the proposed all-degree SLE
producer. The exact retired implication is

    chart/degree data + admissible complete chain + polynomial face auxiliary
       => original last edge satisfies b>2a and survives the E1 centre shear.

Its actual-Keller strengthening remains OPEN. A useful next theorem must
use information missing here: the full constant Jacobian/certificate to
exclude `b<2a`, or a propagation argument through the higher-weight
integral shear. The valid SLE suffix remains usable whenever its original
anchor is supplied. No row-8c admission, all-degree chart exclusion, or
JC2 conclusion follows. The plane-specific inputs are Newton corners,
the two-variable Jacobian auxiliary, and the original E1 valuation;
there is no application to the three-dimensional control in
`docs/control-normalization.md`.

`check.py` independently expands the bivariate polynomials over exact
rationals, differentiates them, substitutes the full chart and root
shift, and checks the chain arithmetic. It also rejects a deliberately
mutated auxiliary and a wrong terminal multiplicity. Its finite checks
verify this explicit certificate; the universal polynomial-auxiliary
uniqueness argument is the order-at-zero proof above.
