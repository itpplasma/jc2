# B0 — Binomial dominant-face classification

20 September 2026. **AUTHOR-PROOF; independent Luna review required.**

Let

    h=x^A y^B+alpha x^k,
    A>k>=1, B>=1, alpha!=0.

We classify exactly when there is

    R in C[x,y,1/h], J(h,R)=1.

## Theorem

If B=1, a localized rational time always exists:

    R=x^(1-A)/(A-1).

Assume B>=2 and define

    nu=(A-k+(k-1)B)/(kB).

Then

    exists R in C[x,y,1/h] with J(h,R)=1
      iff nu is a positive integer.

Equivalently

    A-k=B[1+k(nu-1)].

When the condition holds, put T=x^(A-k)y^B and

    G(T)=1/k sum_(j=0)^(nu-1)
         binom(nu-1,j) alpha^(nu-1-j) T^j/(Bj+1).

Then

    R=x^(1-k)y G(T)/(T+alpha)^nu

satisfies J(h,R)=1 and lies in C[x,y,1/h].

## Proof

Use the minimum weight w=(-B,A-k). Weight projection followed by the finite character projection y -> zeta y, zeta^B=1, reduces any localized time to

    R=x^(1-k)y F(T),
    F in C[T,(T+alpha)^(-1)].

Direct differentiation gives the exact ODE

    kB T(T+alpha)F'
      +([A+(k-1)B]T+k alpha)F=1.                 (1)

A polynomial F is impossible by its highest-degree coefficient. Hence F has a pole at T=-alpha. If its order is n, the leading polar coefficient in (1) gives

    kBn+k-A-(k-1)B=0,

so n=nu and nu must be a positive integer.

Conversely substitute F=G/(T+alpha)^nu. Equation (1) becomes

    kB T G'+kG=(T+alpha)^(nu-1),

whose coefficient solution is exactly the displayed G. This proves sufficiency as well.

## B0 consumer

For the same canonical potential S as the reviewed Euler consumer, packet 13 constructs a localized rational time for every strictly dominant minimum Hamiltonian face. Therefore, conditional on that AUTHOR-PROOF source-to-face producer, any actual binomial minimum face of the displayed form must satisfy the integer resonance condition.

In particular, for B>=2,

    A-k<B

is impossible, since then 0<nu<1.

The resonant branch is genuine and must be retained. If A=k+B, then nu=1 and

    R=x^(1-k)y/[k(T+alpha)]

is an exact localized time.

This theorem does not claim that every actual RNS face is binomial, does not discard tied intermediate monomials, and does not turn the rational time into a polynomial mate of the original pair. Monomial and resonant faces survive.

## Review obligations

A fresh reviewer should reconstruct the character projection, derive (1) in original coordinates, audit B=1 separately, retain nonprimitive gcd(A-k,B), and directly differentiate the displayed resonant solution. No CAS/gate/Lean or independent review is claimed.