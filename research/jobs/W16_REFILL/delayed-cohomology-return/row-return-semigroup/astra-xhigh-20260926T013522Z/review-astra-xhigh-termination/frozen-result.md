# Polynomial termination forces an approximate-square return

**AUTHOR-LEVEL; independent Astra xhigh review required.** Consumer
`W16_INTEGRALITY`; capsule `W16_REFILL/delayed-cohomology-return/row-return-semigroup`.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

For lead 4: this is a uniform narrowing, not a W16 exclusion. In the full
Kummer-degree `(h,k)=(2,3)` sector, polynomial termination reduces every
possible mate to four constant coefficients, only one of which affects the
Jacobian. It then excludes a whole approximate-square sector at every degree:
for `U=[sqrt(P)]_+` computed over `C(s)`, a Keller mate of degree `3d`
requires `ceil(d/2) <= deg_t(P-U^2) <= d-1`. Below that threshold a monic
cubic forces U into both actual chart rings, and the Jacobian factors.

## Scope and current evidence

Keep the same source `C[s,t]`, chart `u=1/s, c=s^3*t+s`, and intersection
`I=C[s,t] intersect C[u,c]`. The actual hypotheses are `P,Q in I`,
`J(P,Q)=P_s Q_t-P_t Q_s=kappa in C*`, the complete power identity, and every
membership row at both endpoints. No source, target ring, or chart is replaced.
For the general reduction put `p=deg_t P>=2`, `q=deg_t Q`,
`A0=lc_t P`, and `K=C(s,A0^(1/p))`, with `e=[K:C(s)]`.
In the normalized strict profile `p=dh,q=dk,A0=R^h`, this is

    e = d/gcd(d, all finite root multiplicities of R).

For constant `R`, set `e=1`. The source-degree screen `G=gcd(d,deg R)>=3`
is retained when invoking a residual source profile. The main exclusion
below assumes `h=2,k=3,e=d` and normalized leading coefficients `R^2,R^3`.
It imposes no upper bound on the delay. In particular it covers the residual
family `R=s^(d+1)(s-1)^(d-1), d>=4`, where `e=G=d`.

The reviewed common-root network already gives the complete row recurrence
and first exactness classification. The reviewed next-Kummer packet already
gives the `delta+2` condition for `w=2d,delta=d-1`; neither is repeated here.
The latest frozen `d=2` elimination/nilpotence continuations have no full-system
verdict and are source-screened. Their binomial elimination of Q also means
that reconstructing Q merely from the `D>q` power prefix is not new. The new
step here uses the full constant Jacobian and polynomial termination for
**all delays**, including `D<=q`, and obtains the exclusion in Section 3.

## 1. Finite constant spectrum of a polynomial mate

For `0<=m<=q` divisible by `e`, define the polynomial part at `t=infinity`

    F_m(P) = [P^(m/p)]_+ in C(s)[t].

Choose one branch with leading coefficient `A0^(m/p)`; the brackets retain
all nonnegative powers of `t`. They do not discard any coefficient of the
actual pair. Then every polynomial mate with constant Jacobian satisfies

    Q = sum_(0<=m<=q, e|m) c_m F_m(P),       c_m in C.          (1)

**Proof.** Write `z=1/t`, `P=t^p A(s,z)`, and set
`xi=z A(s,z)^(-1/p)`. Thus `P=xi^(-p)` and the formal inverse has
`t=(1/T)xi^(-1)+O(1)` in `K((xi))`, with `T=A0^(1/p)`.
In the coordinates `(s,xi)`, the exact source Jacobian gives

    partial_s Q|xi = -kappa/P_t
                  = (kappa/p) xi^(p+1) partial_xi t.         (2)

The right side starts at `xi^(p-1)`. Consequently, every coefficient of
`Q(s,t(s,xi))` with exponent below `p-1` is constant in `s`. The constants of
the one-variable function field `K` are exactly `C`. Since `p>=2`, taking
the polynomial part in `t` leaves precisely
`sum_(m=0)^q c_m [P^(m/p)]_+`; terms with positive powers of `xi` have
strictly negative `t` degree. This establishes (1) before its divisibility
restriction. The cyclic group of `K/C(s)` multiplies `T` by an `e`th root
of unity, and hence multiplies `F_m` by its `m`th power. Distinct `F_m` have
distinct degrees `m`. Invariance of Q therefore forces `c_m=0` unless
`e|m`. Conversely those columns have rational `s` coefficients. This proves
(1), using polynomial termination rather than a finite-jet assumption.

For fixed P, (1) is an exact finite-dimensional mate test: impose source
polynomiality and the full `I` membership of the **combined** expression,
then impose its full Jacobian and the prescribed power profile. All these
are finite rational/polynomial identities, linear in `c_m` except the power
profile. A common denominator can be cleared without declaring its zeros
absent. Pole cancellation between columns must be retained. Individual
`F_m` need not belong to `C[s,t]` or `I`.

This criterion is necessary and sufficient for that fixed P and specified
profile: a successful combination is the literal Q. It supplies no existence
or exclusion for the remaining unknown P arrays by itself.

## 2. One effective mate parameter for full Kummer degree

When `p=2d,q=3d,e=d`, put

    U=F_d(P)=[sqrt(P)]_+,  V=F_(3d)(P)=[P^(3/2)]_+.

The normalized leading terms and (1) give

    Q = V + aP + bU + c0,                  a,b,c0 in C,
    J(P,Q) = J(P,V) + b J(P,U).                              (3)

Thus only one scalar can change the Jacobian, uniformly in d and the delay.
Both source polynomiality and membership are still imposed on `V+bU` as a
whole, since `aP+c0` already belongs to I. In particular a pole of U does
not justify rejecting it before testing cancellation with V.

For orientation, the strict leading arithmetic with `e=d` forces `d|w`.
For this degree pair and `delta>=2`, the allowed values are `w=2d,3d,4d,5d`
whenever their delays satisfy the stated bound. Formula (3) gives:

- `a!=0`: `w=5d` and leading residual `2a R^5`.
- `a=0,b!=0`: `w=4d` and leading residual `2b R^4`.
- `a=b=0,c0!=0`: `w=3d` and leading residual `2c0 R^3`.
- `a=b=c0=0`: any strict survivor has `w=2d`.

Indeed `V-P^(3/2)=O(t^-1)` and `U-P^(1/2)=O(t^-1)`, so the listed
terms cannot cancel. The last case uses `w>d+1` and `d|w`.
These are necessary branches, not claimed realizations. In the already
reviewed `w=2d` family, (3) reduces to `Q=V`; the new compression is also
valid on the three larger-delay branches.

## 3. Uniform approximate-square exclusion

**Claim.** Under the hypotheses of Section 2, put `H=P-U^2` in `C(s)[t]`.
Then no nonzero constant Jacobian is possible if `H=0` or `deg_t H<d/2`.
No prior polynomiality or chart membership of U or H is assumed.

The definition of U always gives `deg_t H<=d-1` over `C(s)` (with zero H
allowed). In the proposed excluded sector the full binomial expansion has

    sqrt(P)=U+O(t^(deg_t H-d)),
    P^(3/2)=U^3+(3/2)UH+O(t^(2 deg_t H-d)).

The last exponent is negative. Therefore the complete polynomial part is
exactly `V=U^3+(3/2)UH`, with no omitted nonnegative powers. Formula (3)
then rearranges into the monic identity

    U^3-(3P+2b)U+2(Q-aP-c0)=0.                               (4)

Thus U is integral over the literal `C[P,Q]`. It belongs to `C(s,t)`,
the common fraction field of the two actual chart rings. Each of
`C[s,t]` and `C[u,c]` is integrally closed and contains `C[P,Q]`, so (4)
forces `U in I`. Consequently `H=P-U^2 in I` as well. This handles all
possible cancellations between rational coefficients before making any
polynomial factor argument. It does not assert `U in C[P,Q]`: U has not
been proved to lie in that ring's fraction field.

Applying the chain rule to the same P and Q now gives, in `C[s,t]`,

    J(P,Q) = ((3/2)H+b) J(H,U).                              (5)

If H is constant, the right side is zero. If H is nonconstant, its first
factor is a nonunit for every scalar b; a product with it cannot be a
nonzero constant. The claim follows, including `H=0`.

Every residual pair in this full-Kummer `(2,3)` sector must consequently have

    ceil(d/2) <= deg_t(P-[sqrt(P)]_+^2) <= d-1.               (6)

The degree is computed in `C(s)[t]`; rational coefficient poles do not escape
the lower bound. This is a uniform termination obstruction, proved from the
entire mate spectrum. No finite computed prefix proves it, and no replacement
of `(P,Q)` by `(P,U)` or target-ring descent is asserted. The integral element
U is an approximate root, not the reciprocal source coordinate required by
the terminal W16 integrality consumer.

## 4. Hostile controls and exact checks

The source-member controls `U=R t^d`, `H=c=s^3 t+s`, `P=U^2+H`, with
`R=s^(d+1)(s-1)^(d-1),d>=4`, satisfy the excluded degree bound. Both U and H
belong to I: in chart coordinates they are
`(1-u)^(d-1)(uc-1)^d` and c. Set `V=U^3+(3/2)UH` and
`Q=V+aP+bU+c0`. Choosing `(a,b,c0)=(1,0,0),(0,1,0),(0,0,1)` gives exact
power profiles `w=5d,4d,3d`, respectively, and full membership on the same
polynomial pair. Their Jacobians are nonzero polynomials but factor as (5).
Thus power, endpoint membership, and the strict leading profiles genuinely
survive on these controls; the constant-J requirement rejects them.

The old zero-J controls are also rejected by (3)-(5): a zero determinant
never becomes evidence for `kappa!=0`. As a separate warning about replacing
termination by differential exactness, take `P=R^2 t^(2d)` and set

    Qrat=(Rt^d)^3 + 1/(2Rt^d)
         - kappa*s(s-1)/(2R^2*t^(2d-1)).                     (7)

Direct differentiation gives `J(P,Qrat)=kappa`. The rational residual has
leading term `R^2 t^(2d)` and its first forced term is
`-kappa*R*s(s-1)*t^(d+1)`, the reviewed `delta=d-1` coefficient. With
`T^d=R`, `v=T/(s(s-1))` gives `ds/T=d dv`; the inverse t expansion has only
its `xi^-1` term, so all later inverse-coefficient exactness tests vanish.
Nevertheless Qrat has an unavoidable pole at `t=0`. It is a rational
control, not a full source pair: it drops polynomial termination and literal
Q membership. The exclusion above detects the actual polynomial problem;
(7) only falsifies inferring termination from all those differential tests.

`verify.py` uses exact SymPy arithmetic. Its independent positive oracle is
`P=s+t^2,Q=t+P^2`, a known polynomial automorphism followed by a target shear.
It checks the fractional-power column and rejects the mutant that drops it.
A symbolic chain-rule calculation in independent variables verifies (4)-(5).
For `d=4,5,7` it checks the rational nonzero-J control, its forced residual,
endpoint pole, the full chart substitution for P, and deliberate Jacobian
mutants. It also checks the source-member controls above in all three delay
branches and a nonzero return quotient against direct binomial expansion,
including a mutant that omits the return term. These finite checks test identities and adversaries; the uniform
proofs are Sections 1-3. Run `timeout 120 python3 verify.py` from this folder.

## First gap and next discriminator

There is a single explicit term preventing the factor proof in the surviving
band. Define the polynomial quotient over `C(s)`

    Cret=[H^2/U]_+,          deg_t Cret<=d-2.

All binomial terms from `H^3/U^3` onward have negative degree because
`deg_t H<=d-1`. Therefore the **entire** mate formula is

    V=U^3+(3/2)UH+(3/8)Cret,
    kappa=((3/2)H+b)J(H,U)+(3/8)J(P,Cret).                   (8)

The first gap is excluding cancellation in (8) when `Cret!=0`, while imposing
the full source and chart polynomiality of P and `V+bU` and the prescribed
power profile. Formula (8) is not a common exclusion. It exposes the exact
return term that must offset the nonunit factor; all its coefficients and
poles come from the same P. No positivity or leading-valuation argument has
been established against that cancellation.

The strongest next discriminator is to compute this one quotient, its root
principal parts, and the two full Jacobian columns for the residual band,
and ask whether one **constant** b can give a nonzero constant while the
combined expression lies in I. For the `w=2d` branch b is already zero.
Do not introduce independent rootwise coefficients for Cret or integration
constants. A proof that a candidate profile forces `Cret=0` now has an exact
exclusion suffix, including lawful same-field integrality and all endpoints.

This changes the next action from extending forced rows or tracking their
pole orders to a uniform polynomial-division and one-scalar problem. Transfer
Sections 1-3 to other full-Kummer `(2,3)` root profiles, including the reviewed
positive-genus exactness survivor when it has `e=d`. If its output ordering
is `(h,k)=(3,2)`, swap `(P,Q)` to `(Q,P)`: this preserves I and literal
`C[P,Q]`, changes only the sign of kappa, and negates the normalized power
residual. The proof uses no rational parametrization or first-exactness
special form. For `e<d`, (1)
has extra columns and the one-scalar exclusion has not been proved. For other
`h,k`, (1) still applies but Section 3 does not. Actual chart admission,
`q_chart>1`, the residual band, reciprocal integrality, W16, and JC2 remain
open. New mathematics here stays AUTHOR-LEVEL until independent review.

`freeze.json` records the base, exact input/result hashes, and the digest
of the reproducible review patch; `verify.py` is the bounded exact oracle.
