# Complete boundary ideal and its joint dual-derivation defect

2 October 2026. Actual-source boundary-object producer.
Outcome: a canonical nonzero ideal of the COMPLETE omitted locus, a
finite torsion module with that exact support, and a finite joint stability
defect. Every omitted height-one prime makes this defect nonzero, including
unramified primes. Polynomiality on X does not give boundary stability.

## Frozen inputs and public context

HEAD: `a85f42fba21617d29fa86724766b9cb65f26665a`.
Full tracked `git diff --binary HEAD` SHA-256, including staged changes:
`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
Input hashes recorded before writing:

* Mathematical contract:
  `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
* Agent rules, including lead synthesis:
  `d827ebef2317620b937739ed55c33dd7573f15cc5bfe5bbe30dd6bf713f685f2`.
* Own noncommensurate valuation note:
  `f0da47e8d7d55c80c0f2e5c35e94d23abbdc67dc1ad02a0fe2028ab3e2d4492d`.
* Own affine-family note:
  `89d36bd47c6d7ef4171a5310bb9a9d35a429ab63bf2910081ca5da3397f55f16`.

The input paths above were tracked at this freeze; no untracked candidate
was used as an additional premise. Public `proof_context.py status` and
`dispatch` were read. Dispatch supplied no capsule ID, so this is the
direct root obligation, not an invented queue job. Lead synthesis and
the source-transfer contract were reread; B0's architecture was located.

## 1. Arbitrary actual source and exact carrier

Let P,Q in S=C[x,y] satisfy J(P,Q)=kappa!=0. Let R=C[P,Q], K=Frac(R),
L=Frac(S), and A be the integral closure of R in L. Then A is finite over
R and A is contained in S: its elements are integral over R, hence over
the normal source ring S. Normal quasi-finite factorization gives

    X=Spec S open in Y=Spec A,
    pi:Y->Spec R finite,
    Z=Y\X closed.

The actual dual derivations D_P,D_Q preserve S and restrict to partial_P,
partial_Q on R. They are derivations of L. Preservation of A is NOT a
premise or consequence of their coefficients being polynomial on X.

## 2. A finite denominator module constructs the complete boundary

Define the finite fractional A-module and its denominator ideal

    M=A+Ax+Ay inside L,
    N=M/A,
    D=Ann_A(N)=(A:M)={a in A: ax,ay belong to A},
    I=sqrt(D).

D is nonzero: a common denominator in A for x and y clears M. N is a
finite torsion A-module. This is a denominator ideal for the FINITE module
M, not a conductor of the nonfinite extension A subset S.

For each p in Spec A, finite-module localization gives

    D_p=A_p iff M_p=A_p iff x,y belong to A_p iff p belongs to X.

For the last implication, x,y in A_p define a map S=C[x,y]->A_p.
Its restriction to A is the actual inclusion, so the resulting source
point maps to p. Conversely the open immersion identifies local rings
at points of X, where x,y are regular. Thus, EXACTLY,

    Supp_A(N)=V(D)=V(I)=Z.                             (FULL)

Consequently I is the intrinsic radical ideal of Z. Although M uses the
given source coordinates, I is independent of that finite generating
choice. This retains every omitted prime and every closed boundary point;
no ramification condition or retained-cycle selection enters (FULL).

If Z is nonempty, N is nonzero and I is a nonzero proper ideal. If Z is
empty, A=S, N=0 and I=A. In particular this construction does not collapse
to a zero ideal whenever a source coordinate has a pole.

## 3. Canonical finite joint stability defect, without extending the derivations

Define inside L/I

    T=(I+A D_P(I)+A D_Q(I))/I.                         (DEF)

This is a well-defined finite torsion A-module even if the derivations
do not preserve A. To see finiteness, take finite R-module generators
a_l of A and finite A-ideal generators i_j of I. Since both derivations
preserve R, their values on A lie in

    A+sum_l A delta(a_l).

Leibniz then puts A delta(I) inside the finite fractional module generated
by I, the products i_j delta(a_l), and delta(i_j). Quotienting by the
nonzero rank-one ideal I gives a finite torsion module.

The definition uses the full I and both ACTUAL dual derivations, not a
chosen list of boundary valuations. It has the exact interpretation

    T=0 iff D_P(I) subset I and D_Q(I) subset I.

There is no induced connection on I or N asserted before this condition
holds. On X, the ideal localizes to A and the derivations are regular;
hence Supp(T) is contained in Z.

## 4. Stability itself already forces absence of boundary

If a derivation delta of L preserves the nonzero ideal I, then for every
a in A and i in I,

    delta(a)i=delta(ai)-a delta(i) belongs to I.

Thus delta(a) belongs to (I:I). Normality gives (I:I)=A: scalar
endomorphisms of the finite faithful ideal I are integral over A by the
determinant trick, and A is integrally closed. Consequently stable I
forces delta(A) subset A; this is derived, not smuggled into (DEF).

If both dual derivations preserve I, its contraction J0=I intersect R
is nonzero. For a nonzero i in I, its integral equation over R has a
nonzero constant coefficient belonging to iA subset I, proving this.
The contraction is stable under partial_P and partial_Q. In characteristic
zero the polynomial ring R has no nonzero proper ideal stable under both
partials: a nonzero element of least total degree has all nonzero partials
of smaller degree, so it must be constant. Hence 1 belongs to I and I=A.

Therefore the exact global equivalence is

    T=0 iff Z is empty.                               (ZERO)

The reverse direction uses A=S when Z is empty, so the actual polynomial
derivations preserve A. This is NOT a source-produced vanishing theorem.
It identifies precisely what vanishing of the constructed defect means.

## 5. Every omitted height-one prime forces a local defect, even a=1

Let q be ANY omitted height-one prime of A, w its DVR valuation and tau
a uniformizer. Put

    n_q=max(0,-w(x),-w(y)).

Because x,y generate the actual source, an omitted q has n_q>0 by the
local characterization in Section 2. DVR arithmetic gives

    M_q=tau^(-n_q)A_q,
    D_q=tau^(n_q)A_q,
    I_q=tau A_q.

The contraction of q to R is a height-one target divisor (f=0). At its
generic smooth point at least one of f_P,f_Q is a unit modulo f. Choose
the corresponding ACTUAL target translation delta=D_P or D_Q. Let a be
the normal ramification index. In the tame completed DVR, after absorbing
a unit and making an unramified coefficient extension, pi^*f=tau^a and

    w(delta(tau))=1-a.

Choose a GLOBAL element i of I with w(i)=1, which exists since I_q=(tau).
Writing i=u tau with u a DVR unit, the normal leading term of delta(i)
is u delta(tau); the term tau delta(u) has strictly larger valuation.
Tangential coefficient derivatives are regular at this generic point.
Thus

    w(delta(i))=1-a<1,
    delta(i) does not belong to I_q.

This proves T_q!=0. The generator is global; no unjustified localization
of a derivation preserving A was used. For a=1 the derivative has order
zero, so an omitted UNRAMIFIED prime is detected just as decisively as
a ramified prime. A missing fixed cycle is still missing.

Likewise a global d0 in D with w(d0)=n_q satisfies

    w(delta(d0))=n_q-a<n_q.

So the finite denominator ideal D itself is not stable at this prime.
Taking its radical cannot repair stability. The result is about the
time-parametrized derivation, not a saturated foliation.

We use only the safe support statement Supp(T) subset Z and detection
of every omitted height-one prime. The complete-support statement (FULL)
belongs to N and I and does not need a boundary-purity hypothesis.

## Exact producer/no-go boundary

The source produces an intrinsic nonzero complete-boundary ideal I,
a finite module N with EXACT omitted-locus support, and a finite joint
defect T. It does not produce a stable ideal: if any boundary remains,
the actual dual translations necessarily violate stability at every
omitted height-one prime, including the unramified ones.

Thus the first missing source-global implication is T=0, or an independent
contradiction to its forced local leakage. Polynomial derivation coefficients
on X cannot be cited as that implication. Replacing N by the conductor
of A subset S would lose the boundary object; replacing full I by a
ramification ideal would lose unramified missing primes. Neither shortcut
is used here. No finite-integral lattice, algebraic action, completeness,
marked sign, or graph promotion is supplied.
