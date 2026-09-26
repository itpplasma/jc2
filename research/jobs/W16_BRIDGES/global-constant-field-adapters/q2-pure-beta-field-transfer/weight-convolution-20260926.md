# q=2 pure-beta: exact membership normal form and Jacobian weight convolution

26 September 2026. **AUTHOR NARROWING; fresh independent review required.**
Consumer: `W16_SCOPE_ASSEMBLY`, existing job
`W16_BRIDGES/global-constant-field-adapters/q2-pure-beta-field-transfer`.
No graph promotion, source-wide chart selector, or W16 conclusion.

## 1. Scope

Keep one unchanged polynomial source pair in the admitted pure-beta
`q_chart=2,e=1` chart. Write source coordinates `X,Y`, put

    z = X Y^2,
    B = X(z-1),

and retain the source Poisson bracket `{X,Y}=1`. The reviewed chart
intersection is the B2 ring

    I_2 = C[X,Y] intersect C[u,c]
        = C[Y,z,B]/(Y^2 B-z(z-1)).

This note does not identify the source field with the Kummer cover. It only
rewrites the exact source membership and Jacobian equations inside `I_2`.

## 2. Exact all-weight membership parametrization

Give `C[X,Y]` the integer grading

    wt(X)=2,   wt(Y)=-1,   wt(z)=0.

For every integer `nu` define

    a_nu = max(0, ceil(nu/2)),
    b_nu = 2*a_nu-nu >= 0.

Thus `2*a_nu-b_nu=nu`; for `nu>0`, `b_nu` is 0 or 1, while for
`nu<=0`, `a_nu=0` and `b_nu=-nu`.

**Normal-form theorem.** Every `F in I_2` has a unique finite decomposition

    F = sum_nu F_nu,
    F_nu = X^a_nu Y^b_nu (z-1)^a_nu f_nu(z),            (NF)

with `f_nu in C[z]`. Conversely every finite sum (NF) lies in `I_2`.

Proof. Decompose the source polynomial into its ordinary weight-homogeneous
parts. For fixed weight `nu`, every source monomial is

    X^(a_nu+l) Y^(b_nu+2l)
      = X^a_nu Y^b_nu z^l.

For `nu<=0`, the exact pure-beta membership theorem imposes no condition.
For `nu>0`, its criterion says that the fixed-weight polynomial in `z` is
divisible by `(z-1)^ceil(nu/2)=(z-1)^a_nu`. This proves existence.
Distinct weights cannot cancel and the remaining polynomial in `z` is unique.
The converse follows from `Y,z,B=X(z-1)` being chart-regular generators.

Equivalently, if the weight-`nu` source coefficient polynomial before
membership is

    R_nu(z)=sum_l c_(a_nu+l,b_nu+2l) z^l,

then the complete membership map is

    f_nu(z)=R_nu(z)                         (nu<=0),
    f_nu(z)=R_nu(z)/(z-1)^a_nu              (nu>0),       (M_nu)

with divisibility of the numerator exactly the old `W_nu` condition. Thus
all `W_nu` rows are solved simultaneously by the `f_nu` parameters; no
bounded source-degree ansatz is introduced.

## 3. Exact one-variable bracket operator

Let

    F_nu=X^a Y^b phi(z),    G_mu=X^c Y^d psi(z),
    nu=2a-b,                mu=2c-d.

Direct differentiation in the original source gives

    {F_nu,G_mu}
      = X^(a+c-1) Y^(b+d-1)
        [ (a*d-b*c) phi psi
          + z( nu phi psi' - mu phi' psi ) ].            (B)

In the chart intersection use

    phi=(z-1)^a_nu f_nu,
    psi=(z-1)^a_mu g_mu.

Formula (B) is the full source Jacobian contribution of those two weight
components. It is homogeneous of weight `nu+mu-1` and automatically lies in
`I_2`; apparent negative prefactor exponents are cancelled by the displayed
bracket polynomial, because the left side is a source polynomial.

Consequently, for finite decompositions

    P=sum_nu P_nu,   Q=sum_mu Q_mu,

`J(P,Q)=kappa in C*` is **equivalent** to the finite family of one-variable
polynomial identities

    sum_(nu+mu-1=r) {P_nu,Q_mu} = 0        for r != 0,
    sum_(nu+mu=1)   {P_nu,Q_mu} = kappa   for r = 0.      (C_r)

This is not a new necessary prefix: (C_r) is exactly every source Jacobian
row after the membership equations have been parametrized. It therefore
removes the previous interface block that the `C_nu` maps were unavailable.

## 4. Boundary determinant laws from the weight-zero equation

For the weight-zero equation put `mu=1-nu`. Its contribution has source
prefactor `z^A_nu`, where

    A_nu=a_nu+a_(1-nu)-1 >= 0.

If `nu` is outside `{-1,0,1,2}`, then `A_nu>=1`, so that contribution
vanishes at `z=0`. The `nu=0,1` contributions also contain an explicit `z`
and vanish there. Hence evaluating `(C_0)` at `z=0` gives the exact law

    p_-1(0) q_2(0) - p_2(0) q_-1(0) = kappa.            (E0)

At `z=1`, every contribution except `nu=-1,2` contains a surviving
`(z-1)` factor after the at-most-one derivative in (B). Thus

    p_2(1) q_-1(1) - p_-1(1) q_2(1) = kappa.            (E1)

Here `p_nu,q_nu` are the normal-form coefficient polynomials of P,Q.
`(E0)` is the source-origin Jacobian calibration in weight coordinates;
`(E1)` is its second B2-boundary analogue on the same pair. In particular,
nonzero Jacobian forces nontrivial weight `-1/2` data at both boundary ends;
this is a same-source condition, not an independently chosen boundary pair.

Equivalently the full weight-zero equation reduces modulo `z(z-1)` to the
sum of just the `(-1,2)` and `(2,-1)` cross terms.

## 5. A sharp homogeneous no-pair consequence

No two nonzero homogeneous elements of complementary weights can have
nonzero constant bracket.

For weights summing to one, contributions with `A_nu>0` vanish at `z=0`;
weights `0,1` have an explicit factor `z`. Only `nu=-1,mu=2` (or the
reversed orientation) remains to test. Write

    F=Y f(z),   G=B g(z)=X(z-1)g(z).

Then

    {F,G}=(1-2z) f g - z(z-1)(f g' + 2 f' g).            (H)

If `deg f=m`, `deg g=n`, the coefficient of degree `m+n+1` is

    -(2+n+2m) lc(f) lc(g),

which is nonzero. Thus (H) is never a nonzero constant. Reversing F,G only
changes the sign.

Therefore, if `alpha=min wt(P)` and `beta=min wt(Q)`, then

    alpha+beta < 1,                                      (L)

because `alpha+beta>1` leaves no weight-zero bracket at all, while equality
would make the unique lowest contribution a forbidden homogeneous
constant-bracket pair. The lowest component therefore obeys

    {P_alpha,Q_beta}=0.

Similarly, if `A=max wt(P)` and `B=max wt(Q)`, then

    A+B > 1,                                             (U)

and the highest components satisfy `{P_A,Q_B}=0`.

The commuting extreme components are the exact next interface to the existing
proper-power/key-form machinery; no divisibility of their exponents is
assumed here.

## 6. What this advances and what remains

The previous q=2 packet stopped because it had the all-row Jacobian recurrence
but not explicit simultaneous membership coefficient maps. Sections 2-3 now
supply those maps and replace the two-dimensional `J_m + W_nu` system by a
finite convolution of one-variable polynomial equations on the same source
pair. Sections 4-5 add endpoint and extreme-weight constraints.

This does **not** solve the remaining convolution. A zero bracket of the two
extreme homogeneous pieces gives algebraic dependence/proper-power structure,
but a target shear can only remove an extreme term after its exact exponent
and membership compatibility are proved. Do not assume divisibility or import
a q=1 key-form argument.

**Next discriminator:** combine the commuting lowest/highest weight components
with the already reviewed common-leading-form powers and the pure-beta Euler
barrier `deg_Y U>=3` (`ell>=4`). Either prove that a legal target shear raises
the lower weight or lowers the upper weight while preserving `I_2`, and
iterate to a contradiction with (L)/(U), or exhibit the first nondividing
extreme-power pair and impose the adjacent `(C_r)` equations on it. This is
now a one-variable finite-support problem; no further expansion of the old
membership rows is needed.

Hostile falsifier: choose unrelated solutions of the boundary equations or
of separate weight equations. All `(C_r)` identities must use the SAME finite
families `p_nu,q_nu` and the unchanged polynomial pair.
