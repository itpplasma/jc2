# Same-source degree normalization and the first nonlinear remainder

22 September 2026. AUTHOR-PROOF, pending independent reconstruction.
This packet does not prove universal W16 degree coverage. Source revision,
frozen dependencies, ownership and consumer are in `01-frontier.md`.

## 1. Hypotheses, maps, and the reduction obtained

Use the actual Keller source and the reviewed W16 admission hypotheses:

    R=C[P,Q] subset S=C[x0,y0], L=Frac(S),
    Y=Spec(integral closure of R in L), pi:Y -> Spec(R),
    X=Spec(S) open in Y,
    V=X union M affine and smooth, M=A1 a selected missing prime.

Write `e>=1` for the normal ramification index at `M`. Residue degree one
is allowed throughout but is not needed for the new lemmas. A linear change
of the actual source coordinates leaves `S`, `R`, `V`, `M` and `pi`
unchanged. A target automorphism leaves the subring `R` unchanged; it changes
only its displayed generators and the coordinates on `Spec(R)`.

**Theorem 1 (single-root source normalization).** There are LINEAR source
coordinates `(x,y)`, nonzero constant rescalings of the displayed target
generators, and a reviewed admitted chart on the SAME `V` such that, writing
`d=deg P`, `N=deg Q` for ordinary total degrees in these source coordinates,

    deg_y P=d, deg_y Q=N, lc_y P=lc_y Q=1,
    x=u^(-q), y=u^n c-T(u), T(u)=u^n beta(u^(-1)),
    q>=1, n=q+e, beta in w C[w], 0<deg beta<n+q,               (1)
    A(c,u)=P(u^(-q),u^n c-T), B(c,u)=Q(u^(-q),u^n c-T)
          in C[c,u],
    deg_c A=d, deg_c B=N, lc_c A=u^(nd), lc_c B=u^(nN),       (2)
    J_(c,u)(A,B)=q*kappa*u^(e-1), kappa=J_(x,y)(P,Q) in C*.  (3)

In particular, arbitrary finite nonzero roots of the two leading
coefficients can be removed by a legitimate choice of the source fibration.
This does NOT make the leading coefficients constant. It can increase
the chart degrees relative to the initially chosen fibration.
The new `u` and possibly `q` belong to this newly chosen admitted chart;
no polynomial chart isomorphism from the initial `(c,u)` plane is claimed.
Integrality for this new `u` would itself suffice for the same-source
normality contradiction used by W16/RL.

Put `z=u^n c`, and use a bar for the following Laurent expressions:

    Abar(z,u)=P(u^(-q),z-T)=sum_(i=0)^d alpha_i(u) z^i,
    Bbar(z,u)=Q(u^(-q),z-T)=sum_(j=0)^N gamma_j(u) z^j.        (4)

They lie in `C[u,u^(-1)][z]`, with

    alpha_d=gamma_N=1, alpha_0,gamma_0 in C[u],
    u^(ni) alpha_i, u^(nj) gamma_j in C[u],
    ord_0(alpha_i)>=-q(d-i), ord_0(gamma_j)>=-q(N-j),         (5)
    J_(z,u)(Abar,Bbar)=q*kappa*u^(-q-1).                     (6)

The coordinate change `z=u^n c` is an isomorphism ONLY after inverting
`u`. Equation (4) is not a replacement polynomial chart and does not
license division by `u` in `C[A,B]`.

**Theorem 2 (first face and boundary bound).** Define, ignoring zero
coefficients in the maxima,

    eta=max(0, max_(i<d) -ord_0(alpha_i)/(d-i),
                   max_(j<N) -ord_0(gamma_j)/(N-j)).         (7)

Then `eta` is rational and

    q/(d+N-1)<eta<=q.                                       (8)

For the weight `wt(u)=1`, `wt(z)=-eta`, the lowest forms are

    F=in(Abar)=H^a, G=in(Bbar)=H^b,
    g=gcd(d,N)>=2, a=d/g, b=N/g,                            (9)

where `H` is a monic weighted-homogeneous Laurent polynomial of `z` degree
`g`. Its zero at `z=0` has multiplicity `m` satisfying

    1<=m<=g-1,
    denominator(eta) divides g-m,
    m(n+eta)>=eta*g.                                        (10)

The expression `H_ch(c,u)=H(u^n c,u)` is a polynomial, and

    deg_c A(c,0) <= floor(eta*d/(n+eta))
                 <= floor(q*d/(2q+e)) < d/2,               (11)
    deg_c B(c,0) <= floor(eta*N/(n+eta))
                 <= floor(q*N/(2q+e)) < N/2.               (12)

Use degree `-infinity` for a zero boundary polynomial. If equality holds
in the last inequality of (10), the two boundary degrees are exactly
`ma,mb`; otherwise the entire first face vanishes on `u=0`, and each
boundary degree is strictly below its corresponding `ma,mb`.

**Theorem 3 (nonlinear-remainder obstruction).** Suppose `a,b>=2` and put

    A_+=Abar-F, B_+=Bbar-G,
    delta_A=wt_min(A_+)+d*eta,
    delta_B=wt_min(B_+)+N*eta,
    Delta=(d+N-1)*eta-q>0.                                  (13)

Set the weight of zero to `+infinity`. Necessarily both remainders are
nonzero, both deltas are positive, and

    delta_A+delta_B <= Delta.                               (14)

There is also an exact congruence in the Laurent polynomial ring:

    J(A_+,B_+) = q*kappa*u^(-q-1)
                 modulo H^(min(a,b)-1).                    (15)

Thus an argument retaining only the terms linear in the remainders cannot
produce the required Jacobian. The first remaining case contains interacting
corrections on both sides before the explicitly specified weight `Delta`.
This is a necessary restriction, not an integrality theorem.

## 2. Proof of the same-source coordinate choice

At least one of `x0,y0` has a pole along `M`. Otherwise both are regular
on the normal `V` by the codimension-one criterion. Since
`O(V) subset O(X)=S`, this gives `O(V)=S`; affineness would imply `V=X`,
contrary to `M` being nonempty. Set

    q=max(-v_M(x0),-v_M(y0))>0.

Outside a proper linear set of choices, `x=a0*x0+b0*y0` has value `-q`.
Independently avoid the finitely many directions on which the highest
homogeneous part of `P` or of `Q` vanishes. Their nonvanishing means that,
for a complementary linear coordinate `y`, the coefficient of `y^d` in
`P` and of `y^N` in `Q` is a nonzero constant. Nonzero constant target
rescalings make these coefficients one without changing `R`.

BGV Lemma 11.1 applies to this actual polynomial coordinate projection
`x:X -> A1`, and extends it to `sigma:V -> P1`. Its restriction to `M` is
the constant infinity, because `x` has a pole there. Hence
`sigma^(-1)(A1)=X`, its finite fibres are the actual coordinate lines, and
its infinity fibre is `qM`. The proof of BGV Theorem 11.2(1),(3) and the
reviewed W16 construction apply to THIS projection. In particular the
cyclic normalization and its bundle open have not been substituted by an
abstract surface with matching numbers.

We have `v_M(y)>=-q`. If equality holds, put `h=res_M(y/x)` in `C(M)`.
The terms of total degree less than `d` in `P` have value greater than
`-qd`, so regularity of `P` on `V` gives

    P_d(1,h)=0.

Here `P_d(1,T)` is a nonzero polynomial (indeed monic of degree `d`).
Thus `h` is algebraic over the algebraically closed field `C`, hence is
a constant `lambda`. Replace `y` by `y-lambda*x`. This is a linear source
automorphism preserving the monic fibre degrees and gives `v_M(y)>-q`.
If the original inequality was strict, make no such change.

Now apply the reviewed admission construction with these source coordinates.
Its normalization of the infinity fibre coordinate gives exactly (1),
with `n=q+e`. The nontrivial affine torsor has `beta!=0`, as proved in
the admission packet. If `s=deg beta`, then

    v_M(y)=ord_u(u^n c-u^n beta(u^(-1)))=n-s.

The distinct term `u^n c` cannot cancel the highest term of `beta`.
Consequently `s<n+q`. Equations (2) and (3) follow respectively from
the monic source fibre degrees and the admitted chain rule with variable
order `(c,u)`. All source functions and both charts are on the same rings
and same selected prime throughout.

To prove (5), set `r=max(s-n,0)<q`. Then `ord_0 T>=-r`. A monomial
`x^h y^k` of `P`, with `h+k<=d`, contributes to the coefficient of `z^i`
in (4) terms of pole order at most

    q*h+r*(k-i) <= q*(d-i).

The same calculation applies to `Q`. The remaining statements in (5)
are exactly polynomiality of the original chart, including its constant
coefficients. Finally `dz wedge du=u^n dc wedge du`; dividing (3) by
`u^n` gives (6), with exponent `e-1-n=-q-1`. This division is an identity
on the overlap, not an operation in the target ring.

## 3. Proof of the first-face restrictions

At least one coefficient in (4) has a pole at `u=0`; otherwise its
Jacobian would be polynomial in `u`, contradicting (6). Hence `eta>0`,
and (5) gives `eta<=q`.

Every monomial of `Abar` has weight at least `-d*eta`, and every monomial
of `Bbar` has weight at least `-N*eta`. Their lowest forms `F,G` are
monic of degrees `d,N`, with zero constant coefficients: the constant
coefficients in (4) have nonnegative weight, whereas these lowest weights
are negative. The maximum in (7) is attained, so at least one of `F,G`
contains a nonleading term.

Differentiation shows that the Jacobian has weight at least
`-(d+N-1)*eta-1`. Equation (6) therefore gives
`(d+N-1)*eta>=q`. Equality would give

    J(F,G)=q*kappa*u^(-q-1).

But both `F(0,u)` and `G(0,u)` are zero, so their Jacobian also vanishes
at `z=0`. This contradicts the displayed Laurent unit. Thus the inequality
is strict, and the lowest Jacobian is zero: `J(F,G)=0`.

Weighted Euler identities now give

    J(F,G)=(eta/u)*(d*F*G_z-N*F_z*G).

It follows that `G^d/F^N` is constant in `z`; monicity makes that constant
one. Unique factorization in `C(u)[z]` supplies the common monic root
`H` in (9). Its coefficients belong to `C[u,u^(-1)]`: solve recursively
for the coefficients of the monic root of `F`, dividing only by the
nonzero integer `a`. Uniqueness also makes `H` weighted homogeneous.

Its zero constant coefficient follows from that of `F`. If `H=z^g`, both
faces would have only their leading terms, contrary to attainment above.
Writing `m` for its multiplicity at zero proves `1<=m<=g-1`, and in
particular `g>=2`. Each nonzero coefficient of `z^i` in `H` has the form

    h_i*u^(-eta*(g-i)), h_i in C*.

At `i=m` its exponent is an integer, proving the denominator condition.

Every term of `F(u^n c,u)` is a term of the polynomial `A(c,u)`, since
forming a lowest face selects monomials and cannot introduce a negative
power. Thus `H_ch^a` is polynomial. The Laurent polynomial `H_ch` lies
in `C(c,u)` and is integral over the integrally closed ring `C[c,u]`,
so `H_ch` is itself polynomial. Its smallest `u` exponent is

    (n+eta)*m-eta*g.

This proves (10). If this exponent is zero, its reduction modulo `u`
is `h_m*c^m`; if it is positive, its reduction is zero.

A surviving boundary term `c^i` in `A(c,0)` comes from a term
`u^(-ni) z^i` of (4). Its weight is `-(n+eta)*i`, which is at least
`-eta*d`. This gives the first bound in (11); `eta<=q`, `n=q+e`, and
`e>0` give the remaining bounds. The proof of (12) is identical.
If `(n+eta)m=eta*g`, the first face supplies the nonzero top boundary
term of degree `ma`; all higher-weight terms have smaller boundary degree.
If the inequality is strict, the bound is strictly below `ma`. This also
proves the asserted alternatives for `B`.

## 4. Proof of the nonlinear-remainder obstruction

All weights in `A_+,B_+` exceed those of their corresponding faces. Expand
the full Jacobian:

    J(Abar,Bbar)=J(F,B_+)+J(A_+,G)+J(A_+,B_+).               (16)

The first two terms are divisible by `H^(min(a,b)-1)`, because
`F=H^a,G=H^b`. Since `a,b>=2` and `z` divides `H`, that divisor is
a nonunit in the Laurent polynomial ring. Equation (6) proves (15).
In particular neither remainder can be zero.

Put `w0=-(d+N-1)*eta-1`. The last term of (16) has weight at least
`w0+delta_A+delta_B`. If `delta_A+delta_B>Delta`, it contributes nothing
to the homogeneous component of weight

    w0+Delta=-q-1.

That component of the first two terms remains divisible by
`H^(min(a,b)-1)`, since this divisor is homogeneous. But (6) says the
component is the unit `q*kappa*u^(-q-1)`. This is impossible and proves
(14). No claim is made that (14) or (15) suffices for a solution.

For context, the condition `a,b>=2` is a legitimate residual after target
degree reductions. If `d|N` and `d+N>2`, the highest ordinary homogeneous
parts of a Keller pair have zero Jacobian. Their Euler identities imply
`Q_N=lambda*P_d^(N/d)`. The target shear
`Q -> Q-lambda*P^(N/d)` lowers its ordinary degree and preserves `R`.
The analogous reduction applies with `P,Q` reversed. Repeating terminates.
A coordinate of ordinary degree one gives a polynomial automorphism
directly from the constant Jacobian. Otherwise neither degree divides
the other, so `a,b>=2`. Reselecting the generic linear source projection
after these finitely many shears is permitted by Theorem 1. None of this
forces the remaining gcd to be prime or the chart leading coefficient
to be constant.

## 5. Exact controls and a false factorization implication

All identities below are replayed over exact rational polynomial/Laurent
coefficient rings by `check_controls.py`; the receipts state what was run.

### 5.1 Boundary parametrization alone

The pair `(c^2,c^4+c)` has birational image because the second coordinate
minus the square of the first is `c`. Its degrees have gcd two. There is
no two-variable map, no Keller source, and no monomial Jacobian assertion
in this control. It only refutes inference of coprime degrees from a
birational boundary parametrization.

### 5.2 The known constant-leading (4,6) family

Keep the exact family of the frozen `CHART-gcd2/02-result.md`, section 5.
Its Jacobian has the four coefficients

    24*lambda^5*u^2 -(207/2)*lambda^4*u^5
      +(423/4)*lambda^3*u^8 -30*lambda^2*u^11.                (17)

For `lambda!=0` all four are nonzero; for `lambda=0` the Jacobian is
zero. Thus this family is not a counterexample to any monomial-J claim.
Its reviewed integrality theorem is not altered here.

### 5.3 Composite-gcd monomial-J control without the source exponent relation

Set `h=u^2*c+1`, `A=h^4+u`, `B=A^2+h`. Then

    (deg_c A,deg_c B)=(4,8),
    (lc_c A,lc_c B)=(u^8,u^16), J(A,B)=-u^2,
    u=A-(B-A^2)^4 in C[A,B].                                (18)

This is a positive integrality control with a nonconstant single-root
leading factor and composite degree gcd. Its leading exponent corresponds
to `n=2`, whereas its Jacobian exponent would give `e=3`; hence
`q=n-e=-1`. It is OUTSIDE the actual-source relation `n=q+e`, `q>=1`.
The single-root condition alone is not the source adapter.

### 5.4 Sharp (8,12) source-polynomial control

Use the W14 Part C.2 control with `e=2`, and change only the sign of its
second target generator. In original source coordinates `(s,t)` set

    g0=s^3*t+s, P=g0^2+t, Q=-g0^3.

Its smooth affine one-prime partial extension has `q=1,n=3`, boundary
values `(c^2,-c^3)`, residue degree one, and generic normal index two.
Here is a direct certificate of these control data, independent of the
refuted free-cover assertion in W14 Part A. This map is NOT Keller.

Take the affine surface

    V_ctl=Spec C[t,h,j,g]/(h^2-t*j, t*g-h*(j+1), h*g-j*(j+1)).

The principal opens `j+1!=0` and `j!=0` cover it. The first has coordinates
`(s,t)` with

    s=g/(j+1), h=s*t, j=s^2*t, g=s^3*t+s,

and is `Spec C[s,t,(1+s^2*t)^(-1)]`. The second has coordinates `(v,g)`
with

    v=h/j, j=v*g-1, h=v*(v*g-1), t=v^2*(v*g-1),

and is `Spec C[v,g,(v*g-1)^(-1)]`. The inverse substitutions follow
directly from the three relations. Thus `V_ctl` is smooth, integral and
affine. The source map `(s,t) -> (t,st,s^2*t,g0)` is an open immersion;
in the second open its image is `v!=0`, with `s=1/v`. Its entire reduced
complement is the line

    M_ctl={t=h=0,j=-1}, parameter g.

Set `U=g^2+t,W=-g^3`. The element `g` is integral over `C[U,W]`, as is
`t=U-g^2`. In the domain `O(V_ctl)` the relations give

    j*(j+1)^2=t*g^2, h^2=t*j.

Hence `j`, then `h`, is integral as well. The map `V_ctl -> A2_(U,W)`
is finite; normality and the actual source fraction field identify
`O(V_ctl)` with the finite normalization for this source polynomial map.
On the boundary its parametrization is `(g^2,-g^3)`, which is birational.
The target cusp equation pulls back to

    W^2-U^3=-t*(3*g^4+3*g^2*t+t^2).

At the generic boundary point, `t=v^2*(v*g-1)` has order two and the
second factor is a unit, proving normal index `e=2`. The chart equation
`g=s^3*t+s` gives `q=1,n=3,beta(w)=w`. This proves the geometric scope
needed by the control without relying on a sheet-count computation.

For a degree-normalized source presentation put `x=s+t,y=t`, so

    g0=(x-y)^3*y+x-y, (deg P,deg Q)=(8,12).

Both are monic in `y`. The same boundary has `v_M(x)=-1,v_M(y)=2`.
The admitted-style transition is

    x=u^(-1), Y=y=u^3*c-u^2,
    G0=(u^(-1)-Y)^3*Y+u^(-1)-Y,
    A=G0^2+Y, B=-G0^3.                                     (19)

Here `G0,A,B` are polynomials, `G0(c,0)=c`, and their leading coefficients
give exactly `(u^24,u^36)` in (2). This transition is on the same partial
extension: `x=s+t` has the same pole, and `x^3*t+x` is regular there with
boundary value `g0|M`. The old transition has volume-form order one, and
the linear change `(s,t)->(x,y)` has determinant one; hence the new bundle
transition exponent is again `n=3`. In its normalized fibre coordinate
`c0=x^3*t+beta(x)`, the difference
`(x^3*t+x)-c0=x-beta(x)` is regular along `M`. A nonzero polynomial in
positive powers of `x` would have a pole there. Therefore `beta(x)=x`,
and `c=x^3*t+x` is precisely that bundle coordinate.

Its Jacobian is exactly

    J(A,B)=3*u*G0^2*(3*(u^(-1)-Y)^2*Y+1),
    (J(A,B)/u)|_(u=0)=-6*c^2.                               (20)

Thus it fails the constant-coefficient monomial requirement, even though
it has the specified one-prime source geometry and `n=q+e`.

For the normalized Laurent pair take `wt(u)=1,wt(z)=-1`. Its lowest
forms and their common root are

    F=H^2, G=H^3, H=z*(z-u^(-1))^3,
    g=4, m=1, eta=q=1, n=3,
    H_ch=c*(u^4*c-1)^3.                                    (21)

The boundary bounds are attained: `8/(2+2)=2`, `12/(2+2)=3`, equivalently
`qd/(2q+e)=2`, `qN/(2q+e)=3`. Both first relative correction gaps are
three, so this control lies inside the nonlinear range
`delta_A+delta_B=6<=Delta=18`, not in the excluded linear range.

This gives an exact hostile test for the implication

    polynomial common-power face H_ch
       => (H_ch,u) is a polynomial change of chart coordinates.       [FALSE]

Indeed

    partial_c H_ch=(u^4*c-1)^2*(4*u^4*c-1)

is not a constant unit. Nor does the full polynomial approximate root
`G0` automatically give a target factorization: `A-G0^2=Y` has degree one
in `c`, while every nonconstant member of `C(u)[G0]` has degree divisible
by four. Thus `A` is not in `C[G0,u]`. The control refutes these inferences
from source geometry and a common face; it does NOT refute a possible
theorem that also uses the full monomial Jacobian.

### 5.5 Zero-J and deliberate mutation controls

For any nonconstant `H`, `(H^2,H^3)` has zero Jacobian. Such faces are
used in (9); they do not qualify as full pairs in (3) or (6). The checker
tests both this exclusion and the `lambda=0` mutation of (17).
It also replaces the positive control's `B` by `B+c`: the Jacobian then
depends on `c`, and the monomial-J predicate must reject it. These are
checks of the hypotheses, not computational evidence for an open theorem.

## 6. First residual, consumer, and non-claims

The result is not merely a list of unhandled bidegrees. After permissible
source and target choices, an actual remaining chart has a SINGLE
coefficient pole, total-degree support bound (5), the exact negative
Jacobian (6), a common root satisfying (8)--(10), boundary bounds
(11)--(12), and interacting remainders satisfying (14)--(15).
The first missing implication is now:

    under the exact source overlap (4), do the nonlinear corrections
    allowed by (14)--(15) force u integral over the original C[A,B],
    or admit a lawful target reduction to a reviewed class?

Neither alternative is proved. The first explicitly false shortcut is
the promotion of (21) to a polynomial coordinate/factorization. A repair
must supply the factorization for the FULL polynomials and preserve the
literal ring, or control the quadratic remainder term in (16) at the
specified weight. Taking a formal root or dividing the leading coefficient
by a power of `u` supplies neither map.

The same-source constraint must stay visible: a theorem asserting
integrality for EVERY polynomial pair with `J=const*u^(e-1)` would already
imply JC2. To see the forward implication, take an arbitrary Keller pair
`H1(c,v),H2(c,v)`, choose a linear source frame making `H1` monic in `c`,
and substitute `v=u^e`. Its Jacobian is `e*kappa*u^(e-1)`. If `u` were
integral over the literal image ring, then `v` would be integral over
`C[H1,H2]`. Monicity of `H1` makes `c` integral over that ring adjoined
`v`; hence the original Keller map would be finite, and therefore an
automorphism. This is a scope warning, not a converse theorem and not
an actual-source hostile control.

Consumer: W16/RL's literal-ring integrality input, with the same selected
smooth affine partial normalization as the admission theorem. No new
source class has been excluded; composite-gcd degree coverage is OPEN.
The new lemmas are author-level until independently reviewed. No claim
of novelty is made for the weighted-form techniques, and no new primary
literature degree exclusion is imported.
