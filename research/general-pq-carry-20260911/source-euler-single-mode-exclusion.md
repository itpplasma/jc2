# Source Euler rigidity excludes every single fractional-mode packet

13 September 2026. **PROVED HERE at the stated scope; independently audited.** This is a
uniform exclusion under the literal residual signed-strip hypotheses. It
allows arbitrary moving approximate root and arbitrary t-dependent digits.
It does not exclude multiple noncomposition Magnus modes or prove JC2.

## 1. Statement and precise meaning of one mode

Use the actual chart and finite packet of
`finite-magnus-transverse-packet.md`:

    n=beta*p, m=beta*q, 0<alpha<beta, Delta=beta-alpha,
    A=P(z^beta,z^(-alpha)t-kappa0*z^(-beta)),
    B=Q(z^beta,z^(-alpha)t-kappa0*z^(-beta)),
    U=sum_(r=-p)^q lambda_r A^(r/p),
    U-B=sigma*t^(1-n)+O(t^(-n)),
    sigma=kappa*z^Delta/(p*Delta), kappa!=0.

Assume p>=2, q>p and p does not divide q. All coefficients of A and B lie in
C(z), A is monic/depressed, and the actual Keller identity holds.

**Theorem.** It is impossible that the only nonzero noncomposition packet
coefficient is lambda_q. Here noncomposition means p does not divide r.
Equivalently, any surviving actual residual packet must have at least two
nonzero noncomposition exponents in the finite interval -p<=r<=q.

This is **not** the earlier one-active-D-digit classification. Here every
coefficient of the entire first polynomial is free, and D and all digits may
move. The restriction is on the number of fractional Magnus exponents, not
the number of digit polynomials.

Polynomial composition terms are removed by the explicit triangular target
change Q -> Q-h(P); it preserves the Jacobian and has polynomial inverse
(P,Q0) -> (P,Q0+h(P)). Since p does not divide q, this does not remove or
change the leading noncomposition degree m. The retained lambda_(-p)/A term
starts at t^(-n) and changes neither B nor the full pre-scalar/slope window.
Thus under the forbidden one-mode assumption it suffices to consider

    U0=lambda_q A^(q/p), B0=[U0]_+,
    U0-B0=sigma*t^(1-n)+O(t^(-n)).                       (1)

No negative mode has been incorrectly called a polynomial composition.

## 2. Euler rigidity from the exact full Jacobian

Write A=t^n+sum_(k=0)^(n-2)u_k(z)t^k and N=n+m-1. Set
G_j=[t^(-j)]U0 for 1<=j<=n-1. Their coefficient Jacobian H is invertible
by `full-carry-residue-pairing.md`, using the actual Keller Bezout identity.

Under u_k -> s^(n-k)u_k one has A(t)->s^n A(t/s), so the homogeneous
one-mode packet gives

    G_j -> s^(m+j)G_j.

At the full scalar-window state this yields

    H*((n-k)u_k)_k=N*sigma*e_last.                       (2)

Differentiation in the actual source variable gives

    H*(z*u_k')_k=Delta*sigma*e_last.                    (3)

Subtract Delta times (2) from N times (3). Invertibility gives the exact
Euler equations, for every coefficient simultaneously,

    N*z*u_k'=Delta*(n-k)*u_k.                            (4)

There is no algebraic-cover membership assumption in this argument.
A nonzero rational solution of z*f'=gamma*f has no zeros or poles away
from 0 and infinity and is c*z^ell with ell an integer and ell=gamma.
Consequently u_k!=0 requires

    N divides Delta*(n-k).                              (5)

Let g=gcd(N,Delta) and e=N/g. Thus every nonzero lower coefficient of A
has deficit n-k divisible by e. The whole polynomial is supported on the
single residue class

    powers of t in A are n modulo e.                    (6)

The selected Laurent expansion of A^(q/p) is t^m times a series in t^(-e).
Therefore the polynomial part B0 is supported on powers m modulo e as well.
No individual digit was assumed monomial or t-independent.

## 3. The actual source exponent gives the contradiction

The small source exponent is decisive. Since 0<Delta<beta,

    N-Delta*(p+q)=alpha*(p+q)-1>0,
    e=N/gcd(N,Delta)>=N/Delta>p+q.                      (7)

Also gcd(e,beta)=1 because e divides beta*(p+q)-1. Hence

    e does not divide n=beta*p,
    e does not divide m=beta*q:                         (8)

otherwise e would divide p or q, contrary to (7).

Equations (6),(8) force both A and B0 to have zero constant term in t.
Thus A_z and (B0)_z are also divisible by t. Evaluating the actual chart
Jacobian at t=0 gives

    (A_z*(B0)_t-A_t*(B0)_z)|_(t=0)=0,

contradicting kappa*beta*z^(Delta-1)!=0 in C(z). This proves the theorem.
All coefficient-zero strata are included. The contradiction uses the
source exponent and the full scalar-window inverse, not fixed-D rank or a
bounded collection of endpoint equations.

## 4. An exact forcing identity for the surviving multiple-mode problem

The same calculation remains useful without discarding any packet term.
Put C_r=([t^(-j)]A^(r/p))_(j=1,...,n-1) and

    S=sum_(r=-p)^q beta*(q-r)*lambda_r*C_r.

Weighted coefficient differentiation and actual source differentiation give

    H*((n-k)u_k)_k=N*sigma*e_last-S,
    H*(z*u_k')_k=Delta*sigma*e_last.

Therefore

    H*(N*z*u_k'-Delta*(n-k)*u_k)_k=Delta*S.              (9)

This retains every collision and every lower mode. The top r=q makes no
contribution to S; polynomial composition modes and r=-p have zero C_r.
Thus lower noncomposition modes are precisely the explicit forcing terms
that can defeat the homogeneous source-Euler contradiction.

Equation (9), together with the constructive inverse H^(-1), is a concrete
next target for a universal multi-mode argument: control this forcing using
the original-plane finite support. It is not asserted to vanish. Use the
finite initial-fibre reconstruction theorem to retain the full source
conditions when testing it, rather than again freezing D or a mode vector.

## 5. Literature and controls

Guccione--Guccione--Valqui, *A system of polynomial equations related to the
Jacobian Conjecture*, arXiv:1406.0886v3, Theorem 3.2 and Section 4, already
establish homogeneous canonical-system rigidity and homogeneous solutions
with scalar exponent n+m-1. The present result is a source-exponent exclusion
in the repository chart, proved directly by the full coefficient inverse.
It is not advertised as the first homogeneous rigidity theorem or as a new
literature degree frontier. Primary source:
https://arxiv.org/html/1406.0886v3 .

The source restriction cannot be dropped. For example

    A=t^2+z^2, B=t^3+(3/2)z^2*t,
    [A^(3/2)-B]_(t^-1)=(3/8)z^4,
    J_zt(A,B)=3z^3.

This is a valid homogeneous polynomial canonical solution with exponent
Delta=4=N, not a residual signed-strip branch with 0<Delta<beta. It is a
positive control for the classical homogeneous solutions, not a JC2 example.

The automorphism P=x+y^n, Q=y+P^k is not excluded either: after removal of
its composition terms, the second coordinate has degree one, not the
residual m=beta*q>n assumed here.

`check_full_carry_residue_pairing.py` verifies the exact multimode Euler
identity at its all-active 3:5 point, the homogeneous positive control, and
the arithmetic implication (7),(8) over a stated finite range. The proof
above, not that finite range, supplies the arbitrary-parameter conclusion.
