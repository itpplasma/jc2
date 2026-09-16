# Global polynomial approximants retaining an actual ramified missing end

2026-09-16. AUTHOR-PROOF / exact negative control; independent review pending.
Use P=x(1+x^e y), W=1+x^e y, H=W^e/e from note 01, e>=1.
The general invisibility of torsion in finite base thickenings is ALREADY in
one-shot 04-universal-plane-torsion-module.md. This note gives explicit native
polynomials realizing that phenomenon while preserving the actual end index e.

## 1. Arbitrarily deep jets at a nonzero fibre

For N>=0 define

    T_N(p)=sum_{j=0}^N (-1)^j binom(e+j-1,j)(p-1)^j,
    Q_N=T_N(P)H.

These are actual polynomials in the original x,y. Since DP=0,

    J(P,Q_N)=P^e T_N(P)=1 mod (P-1)^(N+1).           (1)

This is the binomial expansion of p^-e at p=1. The coefficient of
(p-1)^(N+1) in the error is (-1)^N binom(e+N,N+1), which is nonzero.
Thus the Jacobian is NOT identically one, at any finite N.
On the original fibre P=1, the true parameter z=1/x gives Q_N=z^e/e exactly.
The finite missing end has index e, including all e>1.

## 2. Explicit Hermite interpolation across BOTH components of P=0

For a positive integer N, introduce a polynomial variable u and set

    E_N(u)=(1-u)^N sum_{j=0}^{N-1} binom(N+j-1,j)u^j,
    f0_N(u)=-(1/e)sum_{j=0}^{N-1}u^j,
    f1_N(u)=(1/e)sum_{j=0}^{N-1}(-1)^j binom(e+j,j+1)(u-1)^j,
    f_N=E_N f0_N+(1-E_N)f1_N,
    Qbad_N(x,y)=y f_N(W).                            (2)

Then

    J(P,Qbad_N)=1 mod P^N,                          (3)

and on the ORIGINAL generic fibre P=p,

    Qbad_N=z^e/e+O(z^(e+1)).                        (4)

In particular the same finite missing end z=0 has EXACT index e for every N;
this is not merely a calculation on the special fibre P=0.

Proof of (3): direct original differentiation gives, for every polynomial f,

    J(P,y f(W))=(L_e f)(W),
    L_e f=((e+1)u-e)f+u(u-1)f'.                    (5)

The rational functions

    r0(u)=1/(e(u-1)),
    r1(u)=(1/e)sum_{i=1}^e u^-i

both satisfy L_e r_i=1. The first is regular at u=0, the second at u=1.
f0_N and f1_N are their respective Taylor polynomials through order N-1;
the coefficient of (u-1)^j in r1 is
(-1)^j binom(e+j,j+1)/e, by summing the binomial coefficients for u^-i.
Furthermore E_N=1 mod u^N and E_N=0 mod (u-1)^N. Therefore f_N matches
r0 at 0 and r1 at 1 to those orders.

The differential operator L_e preserves both ideals (u^N) and ((u-1)^N),
because its derivative coefficient is u(u-1). Consequently

    L_e f_N-1=u^N(u-1)^N S_N(u), S_N in C[u].       (6)

After u=W, the product on the right equals

    W^N(W-1)^N=P^N x^((e-1)N)y^N.

This proves (3) as a polynomial identity in the ORIGINAL plane.
For (4), substitute W=pz and y=pz^(e+1)-z^e, and use f_N(0)=-1/e.

The error in (6) never vanishes identically: if f has degree d and nonzero
leading coefficient a, L_e f has degree d+1 and leading coefficient
(d+e+1)a. Hence no nonzero polynomial f solves L_e f=1. This checks directly
that (2) is not being passed off as an exact Keller pair.

## 3. A coherent formal primitive on the entire exceptional fibre, but no algebraization

The f_N are coherent: f_(N+1)-f_N is divisible by u^N(u-1)^N, because they
match the same two rational functions to order N at both points. Thus
Qbad_(N+1)-Qbad_N belongs to P^N A. They define an element

    Qhat in completion_(P)(A),     D Qhat=1.        (7)

D is continuous because D(P)=0. This is exact equality in the completion,
not only a sequence of unrelated finite-jet solutions.

The ideals (x) and (W) are comaximal. The P-adic completion consequently
splits as completion_(x)(A) times completion_(W)(A). Its two components are
precisely the regular expansions of the local primitives of note 01:

    q-1/(e P^e) near x=0,          q near W=0.

Those are different rational functions; they cannot be identified as a single
element of C(x,y). Their difference is the nonzero gluing class 1/(e P^e).
Equation (8) of note 01 proves that (7) is not represented by any polynomial.
This exposes the exact algebraization failure, even after using the WHOLE
exceptional fibre rather than selecting just one of its components.

## 4. Every prescribed finite collection of base jets can be matched

For ANY nonconstant b(p) in C[p], there is a polynomial Q_b in A such that

    J(P,Q_b)=1 mod b(P),                            (8)

and the original generic P-fibre still has a finite Q_b-valued missing end
of exact index e at z=0. For e>1 none of these is a Keller pair.

Here is an explicit construction. Factor b=p^m b1 with b1(0)!=0, absorbing
nonzero constants. If m=0, find T in C[p] with p^e T=1 mod b1 by Bezout and
use Q_b=H T(P). If b1 is constant, use Qbad_m. Otherwise take a in C[p] with

    a=1 mod p^m,      a=0 mod b1,

again by polynomial CRT, choose p^e T=1 mod b1, and set

    Q_b=a(P)Qbad_m+(1-a(P))H T(P).                  (9)

Its Jacobian is the same scalar combination of the two Jacobians because
D(a(P))=0. Reduction modulo the two coprime factors proves (8).
Its leading generic end term is

    Q_b=[a(p)+(1-a(p))p^e T(p)] z^e/e+O(z^(e+1)).

The bracketed polynomial is 1 modulo b, so is not zero. Therefore the
end index is exactly e. The degenerate cases m=0 and constant b1 have the
same conclusion by their displayed formulas. Equation (8) prescribes
arbitrarily many fibres and arbitrarily high orders simultaneously.

## 5. The precise invalid quantifier exchange

For this one fixed submersion P and each e>1 we have

    for every finite base thickening, there exists a global polynomial
    approximant with the correct Jacobian there and a ramified finite end;

but there is NO polynomial Q with J(P,Q)=1 on the entire original plane.
Neither this statement nor (7) contradicts the global Keller equation.
If the SAME polynomial Q satisfied J(P,Q)=1 on the transcendental generic
P-fibre, then the injective localization A -> C(P) tensor A would force the
identity globally. That case has not been modeled or constructed.

The no-affine-line-component results cannot be applied to the polynomial
approximants as Keller maps: their Jacobians are nonconstant. The exact
rational model is not a global polynomial map either. Both missing
hypotheses are explicit.

## 6. Evidence

scripts/check_finite_end.py compares (1) with an independent integer binomial
convolution, (5) with an independent rational-coefficient operator oracle,
and (3)-(4) with literal native differentiation and Laurent substitution.
It also checks the scalar CRT construction on multiple exceptional and
nonexceptional jets. Finite tests do not replace the all-N/all-b proofs.
