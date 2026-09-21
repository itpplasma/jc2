# Independent audit: §§5--6 contact controls

VERDICT: PASS (scoped exact contact countercontrol; resolution theorem remains
conditional)

## Frozen inputs and scope

Primary candidate reviewed:
`/tmp/astra-cyclic-infinity-wall-source-adapter.md`, SHA-256
`dd4749c385fbc1d87ed06d404b33d8f591599f8efb01c01c297e450fddff2b22`.
The corrected computational import used by §5 is
`/tmp/sol-cyclic-union-infinity-control-v2.md`, SHA-256
`a56edecedcab4c968ebe1ad3518b5c37e56de2df3a640083fde1f8938694542f`.
The obsolete v1 discriminants are not used. This review audits only the exact
finite/node and projective-infinity controls in §§5--6. The simultaneous
resolution argument, imported Nori theorem, actual source-action transport,
and any resolution-to-Keller implication are outside this verdict.

## Exact family and intrinsic geometry

For `a != 0`, I independently eliminated `t` from

    p_a=t^3+a*t,
    q_a=t^5+(5/3)*a*t^3+(5/9)*a^2*t

and obtained, up to the nonzero factor `-1/729`,

    F_a=5*a^6*x-9*a^5*y+135*a^3*x^3+729*x^5-729*y^3.

The parametrization is birational (coordinate degrees 3 and 5 are coprime).
The derivative equations and tangent determinant give, for a double parameter
pair `t != u`, with `s=t+u`, `v=tu`,

    v=s^2+a,       s^4+a*s^2+a^2/9=0,

and

    p'(t)q'(u)-p'(u)q'(t)
      =-(5/3)(t-u)(t+u)(2*a^2+3*a*t^2+3*a*u^2+9*t^2*u^2).

Writing `Y=s^2/a`, the second equation is `Y^2+Y+1/9=0`; its two roots
and two choices of `s` give four distinct unordered pairs. On them the last
factor is `2*a*(3*s^2+2*a)`, nonzero. Thus each component has exactly four
ordinary affine nodes and no cusp/hidden affine singularity. These checks also
establish the intrinsic-node polynomials used below.

## b=2 wall controls

For `D_1` and `D_(2,c):u |-> (p_2(u),q_2(u)+c)`, exact elimination gives

    Res_u(p_1(t)-p_2(u),q_1(t)-q_2(u)-c)=-R_c(t)/729,

with the displayed `R_c` of the v2 import. Direct exact discriminants of the
primitive `c=0` and `c=1` factors are respectively

    1296190862096829959814748307610795648000000,
    -97105890183715664114967311323128931616846952931242336990000000000,

both nonzero. Hence the affine resultant has 9 distinct roots for `c=0`
(`R_0=t*f_0`, with `f_0(0)=160`) and 10 for `c=1`.

For the smooth-point check, the intrinsic-node parameter polynomials are,
up to units,

    N_1=81*t^8+243*t^6+234*t^4+72*t^2+1,
    N_2=81*u^8+486*u^6+936*u^4+576*u^2+16.

Exact gcd replay gives `gcd(R_c,N_1)=1` and the corresponding reversed
resultant gcd with `N_2` equal to 1 for each `c=0,1`. Together with the
nonzero resultants' discriminants, every finite mutual point is smooth on
both components and transverse. There is no common component. Therefore
Bezout gives the exact infinity multiplicities

    I_inf(1,2; c=0)=25-9=16,
    I_inf(1,2; c=1)=25-10=15.

On the `D_1` normalization at infinity,

    X=z^2+z^4,  Y=1+(5/3)z^2+(5/9)z^4,  Z=z^5,

and the homogeneous difference is exactly

    5*(b^6-1)*X*Z^4 - 9*(b^5-1)*Y*Z^4
      +135*(b^3-1)*X^3*Z^2.

For `b=2,c=0`, its first term of lowest order is `945*z^16`; for a
nonzero relative vertical shift, the replacement `Y -> Y-cZ` contributes
`2187*c*z^15` first. Thus the claimed orders 16 and 15 are independently
reproduced, not inferred from a numerical braid or a guessed Puiseux term.

With `r=3,s=5`, `A=s(s-r)=10`, `nu=(r-1)(s-1)/2=4`, and `r+s-1=7`.
The corresponding `lambda=I_inf-A` values are 6 and 5, so the margins are
1 and 2. These are valid finite-good controls on each side of the wall; they
do not require transporting a simultaneous resolution across the wall.

## Primitive-cube-root boundary control

Let `zeta^3=1`, `zeta != 1`, and use `D_1 union D_zeta` without translation.
The exact equation difference is

    F_zeta-F_1=-9*(zeta^2-1)*y.

Thus affine intersections have `y=0` and

    h(x)=x*(729*x^4+135*x^2+5)=0.

The quadratic in `x^2` has discriminant 3645 and nonzero constant, while
`x=0` is simple; exact gcd replay gives `gcd(h,h')=1`. At all five points,
`F_(a,y)=-9*a^5 != 0`. The common x derivative is

    F_(a,x)=5+405*x^2+3645*x^4,

which is 5 at zero and `-10*(27*x^2+2)` at a quartic root. Substitution of
`x^2=-2/27` into the quartic gives `-1`, so the derivative cannot vanish.
The tangent determinant is therefore `-9*(zeta^2-1)*F_(a,x) != 0`.
No intrinsic node lies on `y=0`, since `F_(a,y) != 0` there. The complete
union is consequently nodal: four self-nodes on each component and five
transverse mutual nodes, with no triple point.

In the projective difference above, the `b^6-1` and `b^3-1` terms vanish.
The remaining leading term is

    -9*(zeta^2-1)*z^20,

nonzero for primitive `zeta`. Equivalently, Bezout gives `I_inf=25-5=20`.
Hence `lambda=10`, `C_i^2=5`, and the margin is `5-8=-3`.

## Scoped conclusion and boundary

The calculations PASS as the intended exact countercontrol: finite ordinary
nodality and component noncoincidence do not impose a universal upper bound
on projective infinity contact. In particular, the primitive-cube-root pair
is a concrete negative-margin target for any claimed universal contact-based
transport rule.

This does **not** prove that the root-of-unity union has nonabelian complement,
does not provide actual retained source labels or a Keller source, and does
not refute the separate resolution theorem. The first remaining implication
is exactly the one assigned to the separate resolution reviewer: whether an
adequate constant-infinity simultaneous SNC/source-action hypothesis can be
obtained or used. Reopen this scoped PASS only if the candidate changes the
finite-good hypothesis, the infinity-contact calculation, or promotes the
conditional resolution/Keller suffix without that missing input.

No repository or authoritative research state was edited or promoted.
