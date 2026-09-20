# B0 — Triangular Euler exclusion

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED**. This is an all-degree vector-field lemma and its exact RNS consumer, not a bounded passport calculation or a B0 closure.

Pre-write live main: `b9f8d3b956b8cb9ae30d0ece1be9a58f13678727`. The comparison from `87802390459787e3087105f937149e2b8cb41c16` changed no RNS source dependency; concurrent A0/D0 files are not inputs here.

## 1. Polynomial triangular Euler lemma

**Theorem 7.** Let P,Q in C[x,y] have everywhere nonzero Jacobian. Let r,s be positive real constants. Suppose a polynomial vector field

    X=A(x,y) partial_x-B(y) partial_y

satisfies

    X(P)=rP, X(Q)=sQ, div X=r+s.                            (1)

Then B cannot have degree at least two.

**Proof.** The divergence identity yields

    A(x,y)=(r+s+B'(y))x+C(y)                                (2)

for a polynomial C. Fix a root b of B and set a=r+s+B'(b).

If a=0, restriction of (1) to y=b gives, with p_b(x)=P(x,b), q_b(x)=Q(x,b),

    C(b) p_b'=r p_b,   C(b) q_b'=s q_b.

A polynomial satisfying c f'=lambda f with lambda!=0 is zero: for c=0 this is immediate, and otherwise a nonzero f would have unequal degrees on the two sides. Thus both p_b and q_b vanish identically. Then y-b divides both P and Q, making their Jacobian vanish along that line. Contradiction.

Hence a!=0. At z_b=(-C(b)/a,b), X vanishes, so (1) implies P(z_b)=Q(z_b)=0. Differentiate (1) at z_b. Since d(P,Q) is invertible there, the source linearization of X is similar to diag(r,s). By (2) it is triangular, with eigenvalues

    r+s+B'(b),   -B'(b).

Consequently

    B'(b) belongs to {-r,-s}.                              (3)

In particular every root of B is simple. If deg B>=2, partial fractions give

    1/B(y)=sum_(B(b)=0) [1/B'(b)]/(y-b).

The coefficient of y^(-1) at infinity on the left is zero. On the right it is

    sum_(B(b)=0) 1/B'(b).

By (3) every summand is either -1/r or -1/s, a negative real number. Their nonempty sum cannot be zero. Contradiction. QED.

No global surjectivity, flow completeness or local finiteness is assumed. The required preimages of (0,0) are supplied explicitly by the finite zeros of X in the argument. Repeated roots and the potentially vanishing coefficient a are handled, not discarded.

An interchange of the source axes gives the corresponding statement when the x component of X depends only on x. A coordinate interchange changes the sign of the Jacobian but not its nonvanishing or the eigenvalue argument.

## 2. Exact all-parameter RNS consumer

Use note 01:

    d=gcd(u,v), p=u/d, q=v/d, M=x^p y^q,
    c=rs-r-s, T=Q^r-beta^r P^s,
    in_w T=gamma M^k, ell=k-cd,
    X=A_E partial_x-B_E partial_y,
    div X=r+s, X(P)=rP, X(Q)=sQ.

The proved closed rectangles are

    supp A_E subset [0,ell p] x [0,ell q-1],
    supp B_E subset [0,ell p-1] x [0,ell q],

and both displayed northeast coefficients in note 01 are nonzero.

**Corollary.** Every original RNS Keller pair must satisfy

    ell*min(p,q) >= 2.                                    (4)

Equivalently, if min(u/d,v/d)=1, then

    k >= (rs-r-s)d+2.                                    (5)

**Proof.** If ell p=1, then ell=p=1. The B_E rectangle makes B_E a polynomial of y alone and its nonzero corner gives deg B_E=q>=2, since p!=q. Theorem 7 contradicts the exact Euler identities. If ell q=1, interchange the axes and apply the same lemma. These are exactly the cases where the positive integer ell*min(p,q) would be one. QED.

This retains all r,s and all d; no upper degree bound or primitive-H assumption occurs. The remaining cases ell>=2 when a primitive exponent is one, and all permitted ell when p,q>=2, are not excluded.

## 3. Mechanism and precise stopping point

The two evaluations of the same object are explicit:

    polynomial B of degree >=2 with simple roots
      forces sum_b 1/B'(b)=0,

whereas a polynomial Keller eigenpair for the triangular Euler field forces

    sum_b 1/B'(b)=-n_r/r-n_s/s < 0.

Here n_r+n_s=deg B, and each is a nonnegative integer. The contradiction is global over all finite roots of one actual polynomial B. It is not a separate choice of jets on unrelated branches.

The mechanism does NOT automatically extend to the nontriangular Euler rectangles. There B_E depends on both source variables, so the displayed one-variable partial-fraction identity has no supplied replacement. Discarding that dependence or projecting to an axis would change the original vector field and is not justified. This is the exact first defect in extending this lemma to all ell,p,q.

## 4. Finite Luna obligations and controls

1. Check the restriction-to-y=b argument when a=0, including C(b)=0 and repeated roots of B.
2. Check the derivative conjugacy at z_b without presuming surjectivity or the existence of other preimages of (0,0).
3. Verify the partial-fraction coefficient at infinity for arbitrary squarefree B of degree at least two; derive the sign contradiction from r,s>0.
4. Verify the precise source rectangles and the nonzero B_E or A_E corner supplied by note 01; include nonprimitive H.
5. Symbolic control: for B=y^2-1 and A=(r+s+2y)x, divergence is r+s, but B'(1)=2 and B'(-1)=-2 cannot both satisfy (3) for positive r,s. This field is not asserted to have a Keller eigenpair.
6. The rational equality control of note 01 has linear B_E and is not ruled out by this triangular lemma. Non-Keller prefix examples do not have the constant divergence in (1).

The finite items are proposed review tests, not execution receipts. No CAS, repository gate, Lean or independent review was run for this note.
