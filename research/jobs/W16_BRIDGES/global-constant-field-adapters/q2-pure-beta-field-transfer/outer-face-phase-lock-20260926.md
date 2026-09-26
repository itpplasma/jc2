# The two endpoint cancellation constants are equal

26 September 2026. AUTHOR PROOF; fresh independent mathematical review required.
Consumer W16_SCOPE_ASSEMBLY, existing q2-pure-beta-field-transfer owner.
Read base adfae802521817fec600ec55ae8caa38a5f9c7c3; refreshed at
f7b99af22720df59f829fb1a3933c6700b394ab0. No graph promotion.

This closes an explicitly named interface in two-ended-descent-20260926.md
and ramified-pure-beta-descent-20260926.md: the constants
b_plus^h/a_plus^k and b_minus^h/a_minus^k are not independent.
It does NOT eliminate the terminal coprime nondividing pair.

## 1. A polynomial face lemma, with all hypotheses stated

Let P,Q in C[x,y] have J(P,Q)=kappa!=0. For a real weight vector v=(r,s),
write d_v(F)=max_(x^iy^j in F)(r*i+s*j) and in_v(F) for the full leading
polynomial. Let U be a connected angular interval on which

    d_v(P)>0, d_v(Q)>0,
    d_v(Q)/d_v(P)=k/h, gcd(h,k)=1, h,k positive integers,
    d_v(P)+d_v(Q)>r+s.                                  (1)

Include interval endpoints only if their conditions in (1) also hold.
Then there is ONE lambda in C* such that for EVERY v in U,

    in_v(Q)^h=lambda*in_v(P)^k.                          (2)

This includes every support-tie ray, not merely the finitely many generic
monomial faces. The interval must be connected: isolated endpoint equations
alone do not imply that their constants agree.

## 2. Proof at each ray

The last inequality in (1), together with the FULL constant-J equation,
forces J(F_v,G_v)=0 for F_v=in_v(P), G_v=in_v(Q). Indeed the bracket of the
leading polynomials would otherwise occur at weight
 d_v(P)+d_v(Q)-r-s>0 in J(P,Q); all brackets involving a lower part have
strictly smaller weight. Derivatives of a leading polynomial may vanish,
but then the same conclusion J(F_v,G_v)=0 holds directly.

Contract dF_v wedge dG_v=0 with E_v=r*x*partial_x+s*y*partial_y. The weighted
homogeneity gives

    d_v(P)*F_v*dG_v=d_v(Q)*G_v*dF_v.

Using the positive ratio in (1) yields

    d(G_v^h/F_v^k)=0 in C(x,y),

so G_v^h=lambda_v*F_v^k for a unique nonzero constant lambda_v. No polynomial
root extraction or fractional target substitution is made in this step.

## 3. Propagation across all support-tie rays

There are only finitely many weight rays on which either polynomial has
more than one leading monomial. Between them the leading monomials and their
coefficients are fixed, so lambda_v is constant on each open angular cell.

At a separating ray v0, keep the WHOLE polynomials F_v0,G_v0 in the exact
power identity. Choose a sufficiently small weight perturbation toward either
adjacent cell. Taking its leading part in the identity gives the two monomial
leading terms for that cell and the SAME lambda_v0. Hence the constants on
both neighboring cells equal lambda_v0. The identical argument treats an
included endpoint by its one-sided perturbation. Connectedness propagates one
lambda over the entire interval. This proves (2).

A claimed shortcut that only compares the two end brackets would miss this
step. The nonconstant-J control P=x^2+y^2, Q=x^3+2*y^3 has proportional outer
Newton supports and commuting monomial endpoints, but their constants are 1
and 4. At the tie ray (1,1) its full leading bracket is nonzero. It fails the
FULL-J hypothesis required by the proof, not a source-admission condition.

## 4. Actual pure-beta W16 application

In the existing ramified-pure-beta carrier

    x=u^(-q), y=-u^e+u^(q+e)*c,
    gcd(q,e)=1, I=C[x,y] intersect C[u,c], w=(q,-e),

use the SAME finite pair after the legal target-shear reduction, with

    u(P)=h*a, u(Q)=k*a, l(P)=-h*b, l(Q)=-k*b,
    a,b>0, gcd(h,k)=1, h,k>=2.

Here u(F) and l(F) are maximum and minimum w-weights, not chart coordinates.
The supplied two-ended proof establishes all (1) on the open outer half-plane
 e*r+q*s>0 and at its two boundary rays w,-w: the full source Jacobian excludes
the homogeneous equality at the endpoints, and both endpoint degrees are
positive when maxima are taken with the corresponding weight.
Consequently the current lemma gives

    Q_plus^h=lambda*P_plus^k,
    Q_minus^h=lambda*P_minus^k                           (3)

with ONE lambda. The source-wide ramified selector and arbitrary mixed-beta
admission are not used or supplied by this face lemma. The original descent's
source-ring/outer-face theorem is an explicit prerequisite of this application.

## 5. One exact residual now cancels at BOTH ends and every outer face

Define, without replacing the pair,

    T=Q^h-lambda*P^k in C[P,Q] subset I.                  (4)

It is nonzero: J(P,T)=h*kappa*Q^(h-1), and Q is nonconstant. The same residual
obeys both exact identities

    J(P,T)=h*kappa*Q^(h-1),
    J(T,Q)=-lambda*k*kappa*P^(k-1).                      (5)

Let L=hk-h-k. For every weight v=(r,s) in the closed outer interval put
D_v=d_v(P)/h=d_v(Q)/k>0. The power identity (2) gives a strict upper bound;
the ordinary polynomial bracket-degree inequality applied to (5) gives

    L*D_v+(r+s) <= d_v(T) < hk*D_v.                    (6)

The coefficient signs and any negative r+s are retained. At the two w ends,
(6) becomes

    a*L+(q-e) <= u(T) < hk*a,
    -hk*b < l(T) <= -b*L+(q-e).                        (7)

All source membership rows, finite supports, and the literal target ring are
unchanged. T is a diagnostic element, NOT a legal replacement for Q: the
Jacobian in (5) is not constant for h>=2. Thus this does not revive the
reviewed approximate-root ring-preserving descent shortcut.

The new strict inequality at the lower end is justified by the common
constant (3); it was not justified by cancellation at the upper end alone.
Moreover (6) holds at every outer supporting direction, not just those two.

## 6. Consumption and limitations

The existing terminal owner may now use one lambda, one T, both identities
(5), all outer support restrictions (6), and the actual all-row membership
normal form. It should not spend another job assuming or searching for
lambda_plus=lambda_minus. It still must couple the roots and all intermediate
coefficient rows, or supply a genuinely lawful new descent.

No assertion is made that the two roots H_plus and H_minus coincide, that a
single polynomial approximate root lies in I, that T lowers the generating
pair's field degree, or that the remaining support annulus is empty. The
inequalities alone have not produced a contradiction. The pure-beta terminal
nondividing system, mixed-beta transfer and W16/JC2 remain OPEN.

The shared checker check_coprime_poles_and_phase_20260926.py (in the adjacent
all-prime-adapter-coverage directory) tests a genuine polynomial automorphism
at generic and tied rays, the two-constant hostile control, and the coprime-
pole theorem separately. It is finite corroboration, not an independent review
or a source-realization claim for the terminal nondividing case.
