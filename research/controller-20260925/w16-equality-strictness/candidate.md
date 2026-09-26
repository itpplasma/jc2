# Candidate: strictness of the W16 first key-form degree floor

25 September 2026. **AUTHOR-CANDIDATE; independent review required.**
This is a proposed extension of the reviewed positive-M equality exclusion,
not an accepted graph theorem. In particular M=0 is NOT marked closed by this
packet. The queue gives a fresh Luna reviewer the complete argument below.

## Frozen inputs and precise claim

Input revision: `d8e6952f4591741faedeaf6854de2a6246be9545`.
The starting proof is
`research/coord-20260924/queue/w16/first-loss-membership-coupling/result.md`
(blob `1efa8eebb76e13f70202718f4111aed3d9a49a1c`).
Its positive-M conclusion is retained; no historical proof is changed.

Work over C. Let P,Q belong to C[s,t], with
J(P,Q)=P_s Q_t-P_t Q_s=kappa in C*. Suppose

    deg_t(P)=p=dh, deg_t(Q)=q=dk,
    d>=1, h,k>=2, gcd(h,k)=1,
    [t^p]P=alpha*r^h, [t^q]Q=beta*r^k,

where alpha,beta are nonzero constants and r is ANY nonzero polynomial in s.
Here q is a polynomial degree; it is not the quotient-chart parameter.
Put L=hk-h-k, lambda=beta^h/alpha^k, W=Q^h-lambda*P^k.
The proposed statement is

    deg_t(W) != dL+1.                                      (C)

When combined with the separately reviewed lower floor, (C) would give
`deg_t(W)>=dL+2`. No bound on deg_s(r), root count, or I-membership is used
in this proposed extension. The key-form reduction supplying these leading
hypotheses remains a separate input. Nothing here supplies chart admission,
q_chart>1 coverage, literal target integrality, or JC2.

## 1. Equality forces a one-term Wronskian

Assume w=deg_t(W)=dL+1. Let z=t^-1 and write

    P=t^p A(s,z), Q=t^q B(s,z), W=t^w G(s,z),
    N=p+q-1=d(h+k)-1,
    a0=alpha*r^h, b0=beta*r^k, gamma=G(s,0) != 0.

A,B,G are polynomials in z with degrees at most p,q,w. Since dhk=N+w,

    B^h-lambda*A^k=z^N G.

In C(s)[[z]], X=B^h/(lambda*A^k) has constant term 1 and
X-1=z^N G/(lambda*A^k). Therefore, for

    D(s,z)=k A_z B-h A B_z,

we have `D/(AB)=-(log X)_z`. Thus D has order N-1 in z and first coefficient

    Delta(s)=-N*a0*gamma/b0^(h-1) != 0.

Its degree in z is at most N, and the coefficient of z^N cancels because
kp=hq. Consequently the EXACT polynomial identity is

    D(s,z)=Delta(s)*z^(N-1),      Delta in C[s], Delta != 0. (1)

This proves polynomiality of Delta before division by any factor of r is
used. Define also

    E=A_s*(qB-zB_z)-(pA-zA_z)*B_s.

The full, not truncated, Jacobian gives

    E(s,z)=kappa*z^N.                                      (2)

## 2. A polynomial differential identity

J(P,W)=h*kappa*Q^(h-1). Comparing its leading t coefficient and dividing
only the nonzero polynomial identity in C(s) yields

    w*r'*gamma-d*r*gamma'
        =(kappa*beta^(h-1)/alpha)*r^(L+1).

By (1), `gamma=-(beta^(h-1)/(N*alpha))*Delta*r^L`.
Substitution, using w-dL=1, gives the polynomial identity

    d*r*Delta'-r'*Delta=N*kappa*r.                         (3)

If Delta were a nonzero constant, (3) would equate a nonzero constant
multiple of r' with a nonzero constant multiple of r. This is impossible
for any nonzero polynomial r, including constant r. Hence Delta is
nonconstant. Choose s0 with Delta(s0)=0.

## 3. All four special-fibre cases contradict exact J

Write A0(z)=A(s0,z), B0(z)=B(s0,z). By (1),
`k A0' B0-h A0 B0'=0`.

### Both A0 and B0 are nonzero

In C(z), A0^k/B0^h is constant. Unique factorization and gcd(h,k)=1 imply

    A0=a R^h, B0=b R^k, a,b in C*, R in C[z], deg(R)<=d.

Any nonzero root rho of R makes A0,B0 and both their z derivatives vanish,
since h,k>=2. Then E(s0,rho)=0, contradicting (2).
All roots of R must therefore be zero, so R=c z^m with 0<=m<=d, including
m=0 for constant R. It follows that

    P(s0,t)=a*c^h*t^(h(d-m)),
    Q(s0,t)=b*c^k*t^(k(d-m)).

If m=d both are constant; otherwise both powers are at least two.
In either case P_t(s0,0)=Q_t(s0,0)=0, contradicting J=kappa.
This case does not assume r(s0)=0 and therefore includes constant r.

### Both A0 and B0 vanish identically

Then s-s0 divides both P and Q. Their Jacobian vanishes on s=s0,
contradicting J=kappa.

### A0=0 and B0 is nonzero

On s=s0, `P_s Q_t=kappa`. Both factors are nonzero constant polynomials
in t. Thus Q(s0,t)=ct+e and P_s(s0,t)=kappa/c with c!=0. Hence

    A_s(s0,z)=(kappa/c)z^p,
    B0(z)=z^(q-1)(c+ez).

Differentiate (1) in s. Since A0 and its z derivative are zero,
substitution gives

    D_s(s0,z)=h*kappa*z^(N-1),
    Delta'(s0)=h*kappa.                                   (4)

Also r(s0)=0, since a0(s0)=0. Let m>=1 be its multiplicity. Equation (4)
makes Delta have a simple zero. Taking the lowest coefficient at s0 in
(3) gives `(d-m)h=N`. But

    N-h(d-m)=dk+hm-1>0,

a contradiction.

### B0=0 and A0 is nonzero

Similarly P(s0,t)=ct+e, Q_s(s0,t)=-kappa/c and differentiation of (1)
gives `Delta'(s0)=k*kappa`. The lowest coefficient of (3) now requires
`(d-m)k=N` with m>=1, impossible because `N-k(d-m)=dh+km-1>0`.

These cases exhaust A0,B0 and establish the proposed contradiction.

## Review and downstream boundary

The fresh reviewer must check the exact coefficient of (1), cancellation
of its z^N term, the sign in (3), both one-output-zero computations, and the
constant-R subcase. The old positive-M proof assumed a root of r; this
extension instead obtains a root of the polynomial Delta using (3).

`check_candidate.py` replays polynomial identities and specialization signs
on exact symbolic controls. It does not certify this universal argument,
source admission, or novelty. In particular no bounded search is a proof.

On a positive scope-matched independent review, the controller may register
(C), retire the M=0 equality queue, and replace the equality floor by its
strict integer successor in the coefficient programme. On failure, release
only the exact surviving equality tasks. Strict-degree cases and all
universal source/scope obligations remain open in either event.
