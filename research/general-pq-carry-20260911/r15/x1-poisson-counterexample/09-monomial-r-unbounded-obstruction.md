# Unbounded monomial-r coefficient obstruction

Status: AUTHOR-PROOF; independent review pending. This extends Theorem R of 05 to nonconstant monomial r coefficients. It is not a theorem about arbitrary mixed F and does not close JC2.

## Theorem M

For every n>=2, integer s>=0, a in C^*, and arbitrary b,c in C[q], there is no G in B_n such that

    {a q^s r+b(q)w+c(q), G}=1.

There is no bound on s, deg b, deg c, or the normal-form support of G.

## 1. Reductions and the critical-point branch

Scale F by a^{-1} and G by a, so a=1. If s=0, Theorem R in 05 applies. If s>=n, all weights of F are nonnegative, so Theorem W applies.

It remains to treat 1<=s<n. Put k=n-s>0. In B_n[q^{-1}]=C[q,q^{-1},w], define

    Z=2w-1+q^k b(q),
    H(q)=c(q)+b(q)/2-q^k b(q)^2/4.

Direct completion of the square gives

    F=Z^2/(4q^k)+H(q)-1/(4q^k).                  (M1)

If H is nonconstant, the polynomial

    4q^(k+1) H'(q)+k

is nonconstant with nonzero constant term, hence has a nonzero complex root q0. At Z=0 and q=q0, both q,w derivatives of F vanish. This is an actual point of the smooth surface, since q0!=0 and r=w(w-1)/q0^n. The Poisson tensor is nondegenerate there, so {F,G}=0 at that point for every G. This excludes that branch.

## 2. Exceptional branch: exact quadratic presentation of the literal localized ring

Suppose H=C is constant. Introduce t=F. There is an isomorphism

    B_n[q^{-1}]
      = C[t,q,q^{-1},Z]/(Z^2-1-4(t-C)q^k).       (M2)

Indeed the inverse formulas are w=(Z+1-q^k b)/2 and r=w(w-1)/q^n. This is a free rank-two module over C[t,q,q^{-1}] with basis 1,Z. Thus any putative G in B_n, viewed in the localization, has a UNIQUE form

    G=U(t,q)+V(t,q)Z,
    U,V in C[t,q,q^{-1}].

This is a statement about the literal localized ring, not an assumed rational-to-polynomial descent and not an aggregation of the two q=0 components.

We have {q,F}=q^s Z. At fixed t, the equation {F,G}=1 is equivalent to

    dG/dq=-q^(-s)/Z.

Using the free basis 1,Z and differentiating Z^2=1+4(t-C)q^k gives BOTH equations

    U_q=0,
    (1+4(t-C)q^k)V_q+2k(t-C)q^(k-1)V=-q^(-s).    (M3)

In particular U lies in C[t], not merely in C(t).

## 3. Complete finite Laurent recurrence

Set lambda=t-C. If s=1, no finite Laurent V can solve (M3): a negative lowest exponent L contributes the nonzero unmatched term L v_L q^(L-1), whose exponent is below -1; nonnegative exponents cannot contribute q^{-1}.

For s>=2, the least exponent of any solution must be L=1-s, with coefficient v_L=1/(s-1). In the residue class of L modulo k, the successive exponents are j=L+hk and the recurrence is

    v_j=-2 lambda (2j-k) v_(j-k)/j.              (M4)

A nonzero finite homogeneous solution is impossible: its lowest exponent would have to be zero, but its highest exponent J>=0 would give the nonzero unmatched coefficient 2 lambda (2J+k)v_J. Therefore no additional residue-class chain can be added to (M4).

The highest exponent J of a particular solution must satisfy 2J+k=0. Otherwise its term of exponent J+k-1 is nonzero and cannot equal the sole source term, which lies strictly below it. Consequently finite Laurent termination is possible EXACTLY when

    2(s-1)=(2ell+1)k for some integer ell>=0.      (M5)

When (M5) holds, k is even; L,L+k,...,L+ell*k=-k/2 are all negative nonzero integers. The recurrence (M4), initialized by v_L=1/(s-1), gives the unique finite solution. Its coefficients are polynomials in lambda. When (M5) fails, there is no mate even in the localized ring.

This is an all-depth recurrence, not an inference from finitely many tested s,k.

## 4. Why the terminating Laurent primitive still cannot be polynomial

In a terminating case, let G0=V(F,q)Z be the unique particular Laurent mate. Every Laurent mate has the form

    G=G0+u(F), u in C[t].                         (M6)

The first term in V is q^(1-s)/(s-1); all other terms have strictly higher q-order and coefficients polynomial in F. At each of the two distinct prime divisors

    L_e={q=0,w=e}, e=0,1,

q is a local parameter and Z has residue 2e-1. Thus G0 has a pole of EXACT order s-1 at BOTH components, with leading coefficients respectively -1/(s-1) and +1/(s-1). A polynomial u(F) is regular at both and cannot cancel either pole. Hence no Laurent mate belongs to B_n. This proves Theorem M in all cases. QED.

## 5. Explicit noncritical F with an exact rational mate but no polynomial mate

Take n=4,s=2,k=2,b=q,C=0. Then

    F=q^2 r+qw-q/2+q^4/4,
    G0=(2w-1+q^3)/q,
    {F,G0}=1 in C(S_4).

F has no critical point: on q!=0 this follows from (M1) with H=0; on q=0 its q derivative is e-1/2 on L_e, which is nonzero. Nevertheless G0 has simple poles along both L_e and Theorem M rules out every polynomial mate. F genuinely has both positive and negative weights.

There is also a point of the fibre F=0 away from these pole components:

    (q,w,r)=(1,1/2,-1/4), G0=1.

Thus even an attempted rational correction with a pole in F would create a new pole away from q=0. The literal localized-ring argument already proves the stronger classification (M6).

## 6. Positive-route handoff and scope

This example separates three properties which must not be conflated: absence of critical points of F; exactness of the induced differential on the generic fibre (here witnessed by G0); and existence of a globally regular polynomial mate (here impossible). The decisive invariant is the pair of nonzero principal parts at the actual q=0 divisors, with only polynomial-in-F freedom left for correction.

P1/P2 can use this literal quadratic-ring/finite-Laurent-recurrence mechanism whenever their ORIGINAL source data furnish the presentation (M2). No arbitrary-counterexample coverage or normalization into this monomial-r family is claimed.

Executed calibrations: scripts/check_monomial_r_family.py checks 18 terminating Laurent primitives for 2<=n<=20, the n=4 exact bracket and square relation, the two principal parts and the extra zero-fibre point. These finite calibrations are not the proof of the universal recurrence. The proof above is independent of their cutoff.
