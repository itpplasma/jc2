# A complete three-power stratum, not the full mixed-power system

10 September 2026. AUTHOR PROOF; independent review pending. This is a
scoped diagnostic theorem. It does not promote the all-parameter first
crossing to an excluded family. No historical novelty is claimed.

## Statement

Let K be a characteristic-zero field, beta>=2, D in K[t] monic of degree
beta, A=D^6+R, and deg R<2beta. Allow arbitrary lambda,mu in K and set

    S=A^(3/2)+lambda A^(1/2)+mu A^(-1/2),
    T_l=[t^-l]S.

Additional polynomial columns a_6 A+a_0 make no difference. Then

    T_1=...=T_(6beta-2)=0 implies T_(6beta-1)=0.          (1)

If deg R>0, already the high-tail system is impossible. Every coefficient
of D and R is retained. The omitted mixed fractional-power columns ARE a
restriction: this theorem does not show that their coefficients vanish in
an arbitrary solution. In particular it is not an all-parameter improvement
of the repository's deg R<3beta/2 theorem.

## Proof

Put Z=D^3, of degree 3beta. The formal expansion is

    S=Z^3+(3/2)ZR+lambda Z+U/Z+V/Z^3+later terms,
    U=(3/8)R^2+(lambda/2)R+mu,
    V=-(1/16)R^3-(lambda/8)R^2-(mu/2)R.                 (2)

For positive delta=deg R<2beta, the first possible order from V/Z^3 is
9beta-3delta>3beta. All later terms have strictly lower degree than that
term. The negative part of U/Z, if nonzero, has a first negative order at
most 3beta: divide U by the monic Z and use the nonzero remainder of degree
less than 3beta. The required high tails include all these rows, since
3beta<=6beta-2 for beta>=2. Hence

    Z divides U.                                       (3)

U has leading coefficient (3/8)lc(R)^2 and degree 2delta. Therefore either
2delta>=3beta, or (3) is already impossible. In the remaining case V has
nonzero leading coefficient -(1/16)lc(R)^3 and degree 3delta. The U/Z term
is now polynomial, so the first nonzero negative coefficient of S is

    T_(9beta-3delta)=-(1/16)lc(R)^3 !=0.                 (4)

Its index is greater than 3beta and at most (9/2)beta, which is at most
6beta-2 for beta>=2. Terms from the next odd denominator Z^5 begin later:
their leading possible numerator degree is 4delta, and the order difference
from (4) is at least 6beta-delta>0. Subsequent terms are later still.
This contradicts the high tails and proves the positive-degree assertion.

If R is constant (including zero), the first possible negative block U/Z
starts at 3beta. High-tail vanishing makes U=0. The next block starts at
9beta, after the required scalar position 6beta-1. Thus the latter is zero,
proving (1). No coefficient of R was inverted in this constant case.

## An exact family testing the cancellation and its obstruction

Let M(t) be ANY monic polynomial of degree m>=1 and let c in K. Put

    D=t M^2, R=t^2 M^3-c,
    beta=2m+1, delta=3m+2,
    lambda=(3/2)c, mu=(3/8)c^2.

Then U=(3/8)(R+c)^2=(3/8)t D^3. The entire first negative-denominator
block is polynomial, not merely zero at one selected row. Nevertheless

    T_(9m+3)=-1/16,

and all preceding tails vanish. This retains nonzero lambda and mu and
arbitrary inner coefficients; it is not a scalar survivor or Keller pair.
For m=4 and 5 it gives exact controls in the assigned beta9/degree14 and
beta11/degree17 families, respectively. Their failure orders are 39 and 48.

The independent rational checker verifies these controls and retains the
existing genuine beta2 scalar point with its additional mixed-power
coefficients. That point does not satisfy the restricted three-power
hypothesis and must not be excluded by this theorem.

## Relevance and limit

This separates a fully proved part of the new regime from the unresolved
mixed-power part. It shows that a first-crossing full scalar survivor, if
present, must use at least one of the other fractional-power columns. It
does not give a zero chart, a generic-rank shortcut, or a license to remove
those columns from proof.md's eight-block system. That system still retains
them all, including a_5=0 with the other mixed powers nonzero.

All statements are over fields and concern normalized tails. No original
polynomial-descent bridge, original universal radical certificate, independent
review, or terminal JC2 theorem is supplied by this stratum calculation.
