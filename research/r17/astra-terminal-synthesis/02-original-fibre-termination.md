# Arbitrary-rank termination in an original cyclic fibre

17 September 2026. AUTHOR-PROOF, independent review pending. This is an unbounded sector theorem, not unrestricted JC2. No novelty claim is made. The independent checker is `verify_terminal_synthesis.py` in this directory.

## Theorem S

Let d>=2 and let f in C[x] be nonconstant. Then

    P=x+f(x)y^d

has no polynomial Q in C[x,y] with J(P,Q)=kappa!=0, with no bound on the degree of Q.

More strongly, existence of a RATIONAL mate implies

    deg(f) = 1 modulo d, and deg(f)>=d+1.             (S0)

Thus when gcd(deg(f),d)>1 there is not even a rational mate. Applied to the RNS slice P=(x^u y^v)^r+x, d=rv and deg(f)=ru have a common divisor r>1. This excludes that entire slice, with unrestricted mate support. It does not exclude arbitrary lower U.

## 1. Keep the actual field and project one cyclic character

Put p=P and K=C(p). The original function field is

    L=K(x)[y],  y^d=(p-x)/f(x).

The relation is irreducible: at the place x=p of K(x), its right side has valuation one; the polynomial f(p) is nonzero in K. Eisenstein at that place gives degree exactly d. This is the original field C(x,y), not an auxiliary root cover.

For each d-th root of unity zeta, P(x,zeta*y)=P(x,y). If J(P,Q)=kappa, then J(P,Q(x,zeta*y))=zeta*kappa. Consequently the character-one projection

    Q1=(1/d) sum_(zeta^d=1) zeta^(-1) Q(x,zeta*y)

still satisfies J(P,Q1)=kappa. It has the form Q1=y*q(x,p), with q in K(x). In the polynomial case, writing Q1=sum_(k>=0)b_k(x)y^(1+dk) gives the stronger literal membership

    q=sum_(k>=0)b_k(x)(p-x)^k/f(x)^k
      in C[p,x,f(x)^(-1)],                          (S1)

with a finite sum. This extra condition will be essential.

## 2. The exact scalar connection, at every rank d

Differentiating at fixed p,

    y_x/y=(1/d)*[-1/(p-x)-f'/f],
    (Q1)_x=-kappa/P_y=-kappa*y/[d(p-x)].

Hence the exact equation for q is

    d*f*(p-x)*q_x - [f+(p-x)*f']*q = -kappa*f.       (S2)

No highest row, denominator or resonance parameter has yet been discarded. This is the character-one restriction of the integrated U2 original-field connection M v'+N v=-kappa e0.

## 3. Every rational solution is polynomial in x over K

Work over an algebraic closure of K to inspect every possible finite pole of q.

At a root a of f of multiplicity m>=1, p-a is a unit. If ord_a(q)=ell<0, the two lowest-order terms on the left of (S2) have combined leading coefficient proportional to

    d*ell-m,

which is nonzero. Their order is m+ell-1<m, the order of the right side. This is impossible. Thus q has no pole there. Moreover the coefficient of order m-1 forces q(a)=0 when q is regular.

At x=p, a pole of order ell<0 would give a nonzero leading coefficient proportional to d*ell+1. Since d>=2 and ell is an integer, it cannot vanish. The right side is regular, so there is no pole there either.

At any other finite point, the coefficient of q_x is a unit. Differentiation of a pole yields the uniquely lowest-order term, again impossible. Thus q belongs to K[x]. Since every root of nonconstant f is a zero of q and q!=0, L=deg_x(q)>=1.

Set M=deg(f). The coefficient of x^(M+L) in the left side of (S2), above the right side's degree M, is proportional to

    M-1-d*L.

It must vanish. Therefore d*L=M-1. This proves (S0) for rational mates. The proof includes repeated roots of f and all zero lower-coefficient strata.

## 4. Original polynomiality is incompatible with the last p-row

For a polynomial mate, combine (S1) with q in K[x]. Their intersection inside C(p,x) is

    C[p,x,f^(-1)] intersect C(p)[x] = C[p,x].        (S3)

For completeness, if q=A/f^N with A in C[p,x], division by the scalar-monic polynomial f^N in C[p][x] gives a remainder that must vanish after passage to C(p)[x], hence vanishes already in C[p][x]. Thus no denominator in p was introduced or silently removed.

Write q=sum_(j=0)^N p^j q_j(x), with q_N!=0. The coefficient of p^(N+1) in (S2) is

    d*f*q_N' - f'*q_N = 0.

Thus the derivative of q_N^d/f vanishes, so q_N^d=c*f for a nonzero complex constant c. In particular d divides M.

But section 3 gave d divides M-1. Since d>=2, this is impossible. This closes every rank in this exact cyclic sector. QED.

## 5. Sharp rational control: both finite-pole checks pass, polynomiality fails

For every d>=2, put

    P=x+x^(d+1)y^d,
    Q0=y/(1+x^d*y^d)=x*y/P.

Direct differentiation gives J(P,Q0)=1. In the actual generic fibre q=x/p, which is polynomial in x over K and satisfies (S2). Here M=d+1 satisfies (S0). However q is not in C[p,x], so the highest-p-row argument cannot be applied. The poles of Q0 on P=0 are genuine. This is a rational control, NOT a polynomial Keller counterexample.

The nonconstant-f guard is equally necessary. For f=c in C*, P=x+c*y^d and Q=y give J=1 and the polynomial inverse A(U,V)=U-c*V^d, B(U,V)=V. All four identities hold. Nothing in this theorem prohibits ramification of the x-projection for such an automorphism.

## 6. Hostile multi-row control and the exact missing composition

The polynomial automorphism P=x+y^d+y^(2d), Q=y has J=1. The character-one projection still exists, but the equation for y^d on the original fibre is no longer the single linear relation (p-x)/f. Replacing its multi-row companion system by (S2) would be false.

For general RNS, P=H^r+U need not be invariant under y -> zeta*y at all. Even when it is invariant, several powers of y^d may occur, producing a higher-rank invariant field and a coupled connection rather than this scalar equation. The current positive-fan and rectangle statements do not remove those terms by a proved legal source transformation. This is the exact unproved transfer, not a hidden assumption in Theorem S.

## 7. Computation contract fixed before the checker

Hypothesis: the character projection, scalar equation and the two incompatible highest-degree conditions are correct at every d in the stated class.
Expected checks: direct Jacobian differentiation agrees with an independent monomial-bracket oracle; polynomial examples with nonconstant f have no mate in each declared finite test space; the rational family above solves the scalar equation and original Jacobian identically; constant-f automorphisms satisfy four inverse identities; the hostile multi-row example is not falsely excluded.
A failed exact identity defeats its proof step. A finite no-mate matrix certificate proves only that finite test space; the unrestricted mate-degree conclusion comes from sections 1-4, not the tests. Any rational solution outside (S0), or polynomial Keller pair inside Theorem S, is an immediate falsifier.

No whole-repository gate, Lean build, independent review or terminal promotion is claimed.
