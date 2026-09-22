# A1: an all-degree common-face exclusion from the exact source time form

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: GPT-6 Astra Pro. **NOVELTY-UNRESOLVED.**
Task-start main: `dd6f65e5a781ef523952dc18635db448064e4171`.
Pre-write main: `c7307765403ec04acf50539f8a392af6524b4509`.
Their comparison changes no common-face or singular-chart dependency.
This packet does not change PLAN, the proof graph, or another author's files.

## 1. Exact result and its limit

Keep the actual W16 source and conventions of
`research/frontier-prompts-20260922/W16-DEGREE-COVERAGE/02-result.md`
and its scoped independent review. In particular,

    P,Q in C[x,y],  Jac_xy(P,Q)=kappa in C*,
    P,Q monic in y,  deg_y(P)=d, deg_y(Q)=N,
    x=u^(-q), y=u^n c-L(u), n=q+e, q,e>=1,
    Abar(z,u)=P(u^(-q),z-L(u)), z=u^n c,
    Bbar(z,u)=Q(u^(-q),z-L(u)).

Here `L(u)=u^n beta(u^(-1))` is a Laurent polynomial. It is not a
source coordinate or a target-ring element asserted to be regular.
The reviewed weight is `wt(u)=1, wt(z)=-eta`, with `eta>0`, and

    in(Abar)=H^a, in(Bbar)=H^b,
    d=ag, N=bg, g=gcd(d,N), deg_z(H)=g.

After adjoining fractional powers of u merely to describe the weight,
write

    H(z,u)=u^(-eta*g) h(u^eta*z),  h in C[Z] monic.

Equivalently substitute `u=t^ell`, where `ell*eta` is an integer;
then `t^(ell*eta*g) H(t^(-ell*eta)*Z,t^ell)=h(Z)`.
No fractional power is adjoined to the literal target algebra.
Let `m_i` be the multiplicities of ALL distinct roots of h, including zero.

**Theorem CF.** No actual plane Keller pair has this common-face data if

    (q+eta)*m_i <= eta*g     for every root i.            (CF)

There is no bound on d, N, g, q, e, the lower correction layers, or their
number. Equality in (CF) is INCLUDED. Thus a necessary strict alternative
for an actual A1 survivor is

    some m_i > eta*g/(q+eta).                            (1)

When `eta=q`, one root must have multiplicity STRICTLY greater than g/2.
It is then unique. In particular all balanced and all squarefree common
faces of degree g>=2 are excluded at eta=q.

This is a direct source contradiction, not a monic eliminant. It does not
prove (CF) for every source, does not remove the oversized-root residual,
and does not prove universal A1 or JC2. The known `(8,12)` control has
multiplicities `(1,3)` in h of degree four and is deliberately not excluded.

The theorem uses a global fact absent from an arbitrary Laurent chart:
P is monic in an ORIGINAL polynomial source coordinate. That accounts for
every finite-source place, including the retained line x=0. A chart-only
analogue without that source hypothesis is not asserted.

## 2. A single-output theorem, stronger than CF in mate scope

The following result is independent of a missing prime, a finite
normalizer, or the existence of a second output.

Let P in C[x,y] be monic of y-degree d>=1. Fix an integer q>=1, a Laurent
polynomial L(u), and a positive rational eta such that

    Abar(z,u)=P(u^(-q),z-L(u))

has every monomial of weight at least `-eta*d` for
`wt(u)=1, wt(z)=-eta`. Let f(Z) be its monic degree-d initial polynomial,
so after clearing the denominator of eta,

    f(Z)=[t^(ell*eta*d)
          P(t^(-ell*q),t^(-ell*eta)*Z-L(t^ell))]_(t=0).

Let s_i be the multiplicities of all roots of f.

**Theorem ST.** If

    (q+eta)*s_i <= eta*d    for every i,                 (ST)

there is no Q in C(x,y) satisfying `Jac_xy(P,Q)=kappa` for any kappa in C*.
There is also no such mate in any finite algebraic extension of C(x,y),
where the Hamiltonian derivation is extended uniquely.

This permits arbitrary lower terms in the exact polynomial P. Their support
is constrained only by the stated weight bound and actual source polynomiality.
The theorem makes no assertion that a proposed arbitrary polynomial in the
chart variables descends to P in C[x,y].

### 2.1 The unchanged generic source curve

Let T be transcendental over C and k an algebraic closure of C(T).
Work on the generic fibre P(x,y)=T, and then on a geometric component of
the finite cover obtained by adjoining t with `x=t^(-ell*q)`.

The generic affine source fibre is smooth. Indeed on any positive-dimensional
component of the critical locus `P_x=P_y=0`, P is constant: its restriction
has zero differential in characteristic zero. There are finitely many such
components and finitely many isolated critical points. Their values lie in C
and are avoided by T. This also proves geometric smoothness after base change.
No smoothness of a finite surface normalization is being substituted here.

On the smooth generic source fibre the rational differential

    omega=dx/P_y=-dy/P_x                                 (2)

is regular everywhere. The second expression is used when the first has an
apparent zero denominator. It is nonzero. Monicity ensures x is nonconstant
on every geometric component: a constant-x component would require a monic
polynomial in y to vanish identically.

If a rational mate existed, restriction to this curve would give

    dQ=-kappa*omega.                                    (3)

This follows directly from dP=0, not from an assumed complete Hamiltonian flow.

### 2.2 The exact ramified equation and time form

Choose ell>=1 with `v=ell*eta` an integer, and put

    r=ell*q, m=v*d,
    K(t,Z)=t^m P(t^(-r),t^(-v)*Z-L(t^ell)).              (4)

The weight bound says precisely that `K in C[t,Z]`. It is monic of
Z-degree d and `K(0,Z)=f(Z)`. The exact generic equation is

    K(t,Z)=T*t^m.                                      (5)

No truncation of K is used. The cover field is the original generic source
field with t adjoined; the inverse coordinate relation is the displayed
formula for y in (4).

Differentiating with t fixed gives `P_y=t^(-m+v) K_Z`, while
`dx=-r*t^(-r-1)dt`. Consequently the pullback of (2) is

    omega=-r*t^(m-v-r-1) dt/K_Z.                       (6)

The scalar and exponent in (6) are both retained. The sign in (3) is for
`Jac(P,Q)=P_x Q_y-P_y Q_x`.

### 2.3 All points over t=0: finite parameter onset

Take a point of the smooth projective normalization of a component of (5)
over t=0. Since K is monic, Z is finite there and has value z0 in C, a root
of f. Let s be its multiplicity.

Choose a uniformizer tau so that `t=tau^b`, b>=1. A unit factor can be
absorbed by a b-th root in k[[tau]]. Write the resulting expansion of Z
in powers of t^(1/b). Some coefficient lies outside C, because otherwise
substitution into K, whose coefficients lie in C, could not give T*t^m.
There is a FIRST such coefficient: the exponent set is discrete and bounded
below. Thus

    Z=gamma(t)+t^lambda*(c+terms of positive order),
    lambda>0, c in k-C,                                (7)

where gamma is a finite Puiseux polynomial over C and gamma(0)=z0.
Because C is algebraically closed, c is transcendental over C.

Expand the finite polynomial

    K(t,gamma(t)+t^lambda W)

in powers of t^(1/b). Its smallest exponent is m. If it were smaller,
its nonzero leading coefficient polynomial over C would vanish at c,
which is impossible. If larger, it could not supply T*t^m. At exponent m
its polynomial C_m(W) satisfies `C_m(c)=T`; hence it is nonconstant and
`C_m'(c)!=0`.

It follows, by differentiating this same finite expansion, that

    E=ord_t(K_Z)=m-lambda.                             (8)

There is no hidden infinite differentiation or fixed-jet argument: the
finite object expanded is K composed with the finite prefix gamma.

The coefficient of W^s is

    t^(s*lambda) * K_(Z^s)(t,gamma(t))/s!.

The second factor is a unit at t=0, by the exact root multiplicity s.
Since the smallest exponent of the full expansion is m,

    m <= s*lambda,   E <= m-m/s.                       (9)

This treats repeated roots and all further clusters above them at once.

From (6), (8), and `ord_tau(dt)=b-1`,

    ord_tau(omega)
       = b*(m-v-r-E)-1
       >= b*(m/s-v-r)-1.                             (10)

Condition (ST) is exactly `m/s>=v+r`. Therefore omega has a pole of
order at most one at EVERY point above t=0. A strict inequality gives
regularity there. Equality need not be holomorphic and is not called so.

### 2.4 All remaining places, including the retained source line

At every finite nonzero value of t, the original coordinate x is finite
and nonzero. Since P is monic in y and P=T, y is integral over k[x].
Thus y is finite at every such place. It maps to an actual point of the
smooth affine source fibre; (2) is regular there and remains regular after
pullback to a ramified normalized curve.

Exactly the same argument applies at t=infinity: there x=0, and monicity
again forces y finite. These are retained-source points, not unspecified
chart boundary points. They are not discarded by working only in the
localization t!=0. Formula (2), rather than the potentially singular
expression in Z, proves regularity of omega there.

These alternatives exhaust every point of the complete normalized curve.
The nonzero form omega has no poles of order two or higher anywhere.

### 2.5 Contradiction and algebraic extension

In characteristic zero, if a rational function has a pole of order j>=1,
its differential has a pole of order j+1>=2. By (3) such a Q can have no
pole. A globally regular function on a complete integral curve is constant,
contradicting the nonzero form omega. This proves the rational-mate claim
on every geometric component, without assuming generic geometric connectedness.

For a finite algebraic field extension E/C(x,y), the derivation
`D=Jac(P,-)` extends uniquely in characteristic zero and commutes with field
trace. This can be proved by extending it to a normal closure and summing
over field embeddings. A mate G in E with D(G)=kappa would give the rational
mate `Tr(G)/[E:C(x,y)]`. Therefore no such algebraic mate exists either.
This uses no regularity of the trace.
