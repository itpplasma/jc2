# All-row generating function and exact diagonal recurrence

17 September 2026. Status: AUTHOR-PROOF; independent review required.
This note gives the all-j mechanism behind notes 08--09. It is an identity in
formal series over `C(y)`, derived from the NATIVE Jacobian. It does not replace
the source by a formal algebraic coordinate.

Put

    t=x^(-1),
    P=x^(ru)*p(t,y),     p=sum_(j>=0) p_j(y)t^j,
    Q=x^(su)*q(t,y),     q=sum_(j>=0) q_j(y)t^j,

with `p_0=a^r`, `q_0=beta*a^s`. Let `D=t*d/dt`. A direct differentiation in
x,y gives

    J(P,Q)=x^(ru+su-1) * Jedge,

    Jedge=(ru*p-Dp)*q_y-p_y*(su*q-Dq).                         (1)

For a Keller pair this is exactly

    Jedge=kappa*t^N,       N=u*(r+s)-1.                         (2)

## 1. Formal common root without a source transformation

There is a unique series

    h=p^(1/r) in C(y)[[t]],      h(0,y)=a(y),

obtained recursively by division only by the nonzero integer r and powers of
a. Define the unit

    K=h/a in 1+t*C(y)[[t]]

and the tangent-to-identity parameter

    z=t*K^(-1/u)=t+O(t^2).                                     (3)

All fractional powers of K here are ordinary binomial series of a unit with
constant coefficient one. No assertion is made that h, z, or any fractional
power is a polynomial source coordinate.

Because z=t+O(t^2), composition with z gives an automorphism of `C(y)[[t]]`.
There is therefore a UNIQUE series

    Theta(z,y)=sum_(j>=1) T_j(y) z^j                            (4)

such that

    q=beta*h^s+K^s*Theta(z,y).                                  (5)

The coefficients `T_j` are rational functions of y. `T_1,T_2,T_3` are exactly
the corrected residuals in notes 08--09.

## 2. Single differential equation for the whole tower

Set `F=q/h^s`. Since `p=h^r`, substitution into (1) cancels all common-power
terms and gives

    Jedge=r*h^(r+s-1)*((u*h-Dh)*F_y+h_y*D F).                   (6)

Using

    F=beta+a^(-s)*Theta,
    D z/z=(u*h-Dh)/(u*h),
    z_y/z=-(1/u)*(h_y/h-a'/a),

all `h_y*Theta_z` terms cancel. The result is the exact generating identity

    Jedge=M(t,y) * [
       u*a*Theta_y-a'*(su-z*d/dz)*Theta
    ]_(z=z(t,y)),                                                (7)

where

    M(t,y)=r*h^(r+s-1)*(u*h-Dh)/(u*a^(s+1))                    (8)

is a unit in `C(y)[[t]]` with

    M(0,y)=r*a^(r-1).                                           (9)

Equations (2),(7) are the requested full lower-row equation. They contain all
mixed native rows; no edge coefficient has been thrown away.

Define

    L_j=u*a*T_j'-(su-j)*a'*T_j.                                 (10)

Then (7) is simply

    M(t,y) * sum_(j>=1) L_j(y) z(t,y)^j = kappa*t^N.            (11)

Since M is a unit and z=t+O(t^2), coefficient comparison yields the exact
all-row diagonal theorem

    L_j=0                     for 1 <= j < N,                   (Ej)

and the first inhomogeneous endpoint

    r*a^(r-1)*L_N=kappa,                                      (12)

or explicitly

    u*a*T_N'+(ru-1)*a'*T_N=kappa/(r*a^(r-1)).                  (13)

Thus the diagonalization is not a pattern inferred from E1,E2,E3: it follows
for every j<N from one native generating identity.

## 3. Complete homogeneous kernel

For j<N, a nonzero rational solution of (Ej) is

    T_j=c*a^(s-j/u).                                            (14)

Let `g=gcd(u,j)` and `d=u/g`. Rationality of (14) is equivalent to every root
multiplicity of a being divisible by d, equivalently (for monic a)

    a=t0^d

for a unique monic polynomial t0. On that stratum

    T_j=c*t0^((su-j)/g).                                       (15)

For `j<=su`, the exponent in (14) is nonnegative. Since every coefficient T_j
from (4) can have finite poles only at roots of a, (Ej) then proves

    T_j in C[y]              for 1 <= j <= su.                 (16)

This includes the polynomiality arguments used for T1,T2,T3. For `j>su`, a
nonzero homogeneous channel can genuinely be rational with poles; it must not
be silently promoted to a polynomial.

The endpoint (13) has integrating-factor form

    ( a^(r-1/u)*T_N )'
       = kappa/(r*u) * a^(-1/u).                               (17)

This makes the final-row obstruction precise. It is not automatically
impossible: for example, if `a=y^m` with `m!=u`, then

    T_N = kappa/(r*(u-m))*y^(1-r*m)                             (18)

solves (13). The resonant local multiplicity `m=u`, by contrast, produces the
usual logarithmic obstruction. Hence the endpoint supplies genuine local and
global constraints, but not an all-a contradiction by itself.

## 4. Why polynomial finite support does NOT terminate the T tower

The native sequences p_j,q_j end because P,Q are polynomials in x. The
corrected sequence T_j need not end. The operations

    h=p^(1/r), K^(-1/u), t <-> z

normally have infinite formal tails even when p and q are finite polynomials.
Consequently the implication

    nonzero T_j => nonzero T_(j+1) => ... => contradiction with polynomiality

is INVALID. A proof of RNS cannot use corrected-series nontermination as a
proxy for native support termination.

What is finite is the native equation (2): every coefficient below x-degree
zero vanishes and the unique constant-Jacobian source appears at j=N. Formula
(13), not artificial termination of Theta, is the correct bottom endpoint.
Any bottom-up proof must combine (13) with polynomiality of the original
p_j,q_j, the opposite edge, or an external U2/conductor consumer.

## 5. Third-row expansion and native off-shell coefficients

Expanding (11) through order three gives exactly note 09. In particular the
coefficient multiplying L1 in the second native row is
`(r+s-2/u)*delta1`, not the stale coefficient currently present in one
checker assertion. At order three the off-shell row is

    r*a^(r-1) * (
      L3+(r+s-3/u)*delta1*L2
      +((r+s-3/u)*delta2
        +(r+s-3/u)*(r+s-1-1/u)/2*delta1^2)*L1 ).       (19)

Independent native differentiation checks are added with this note. The
symbolic proof of all j is (1)--(11); finite CAS expansions are calibration and
falsification only.

## 6. Immediate consequences and remaining gap

For `(r,s)=(2,3)`, note 09 combines E2 and E3 to force the literal divisor
`a|p1`, closing the repeated-root survivor of note 08. For arbitrary coprime
r<s, (Ej) gives an exact valuation tower and identifies every arithmetic
resonance stratum, but the original p_j are coupled nonlinearly inside the
change (4)--(5). No proof is yet given that all these native polynomial rows
satisfy the full U2 BP divisibilities.

The exchanged highest-y edge has the identical theorem with x,y and u,v
interchanged. Coupling its endpoint and low-order divisibilities to the x-edge
is therefore the next global route; it is not assumed in this note.

Terminal verdict at this checkpoint: OPEN.
