# Finite bottom descent for the cubic-residue family

Candidate proof for independent Luna review; no promotion is claimed.
Consumer: `POISSON_CANDIDATE_ADMISSION`.
Capsule: `POISSON/cubic-residue-defects/semigroup-termination`.
Reader: an independent reviewer reconstructing the all-degree implication.
Mode: REPAIR / proposed uniform no-go and canonical remainder theorem.

## Claim and carrier

The cubic family cannot have a bracket-one mate in the polynomial Laurent
ring, hence cannot have a native mate. Its two top fractional-root classes
do not defeat the bottom descent: subtraction raises the minimum exponent
in a bounded number of steps, even when it raises the maximum exponent.

Work over C in R=C[q,q^-1,w], with

    {F,G}=q^2(F_q G_w-F_w G_q).
    T=w(w-1),  B2=C[q,w,r]/(q^2 r-T) -> R,  r |-> T/q^2.

This map is injective: q^2 r-T is primitive and irreducible as a polynomial
linear in r over C[q,w], and localization at q gives R. Every native element
has a finite Laurent expansion with polynomial w coefficients. More precisely,
its q^j coefficient is divisible by T^max(0,ceil(-j/2)); this follows by
expanding monomials q^a w^b r^c, and the converse follows by setting
c=max(0,ceil(-j/2)). No localization in w is used.

The dispatched family has

    F=q^-2 H + E + qAC + q^2 A^2 B + q^3 A^3,
    H=lambda*w^3(w-1), A=w-v, B=aw+b,
    deg C<=2, deg E<=3, lambda*v*C(0)!=0.

Its bottom term is lambda*r*w^2, so F belongs to B2. The proof uses only
lambda!=0 and the displayed bottom; all other coefficients and degree
constraints may be arbitrary. In particular it retains every parameter
stratum in the capsule, including the excluded one-generator corner.

## Canonical remainder theorem

Let H be a nonconstant polynomial having a root of odd multiplicity, and let

    F=q^-2 H + sum_{i=-1}^m q^i f_i(w),  f_i in C[w],

have finite support. Then, as C-vector spaces,

    {G in R : {F,G} in C[q,w]} = C[F] direct-sum q C[q,w].       (1)

Thus each such G has a unique decomposition G=P(F)+R_+, with all exponents
of R_+ positive, or R_+=0. The statement is a vector-space decomposition;
q C[q,w] is not asserted to be a C[F]-module.

Proof. Write k=min supp_q(G), with g_k!=0. A term q^i f_i and a term q^j g_j
contribute q^(i+j+1)(i f_i g_j'-j f_i' g_j). If k<1, the smallest possible
bracket exponent is k-1<0 and its only contribution is

    -2H g_k' - kH' g_k = 0.                                  (2)

Equivalently (g_k^2 H^k)'=0 in C(w). At a root of H of multiplicity h,
with g_k having multiplicity b, this gives 2b+kh=0. An odd h forces k even;
since H is nonconstant and b>=0, k<=0. Put k=-2s, s>=0. Equation (2) then
gives (g_k/H^s)'=0, so g_k=c H^s for a constant c!=0.

Subtract cF^s, including subtraction of a constant when s=0. The bracket
is unchanged, the coefficient at k is canceled, and no lower exponent is
introduced because min supp_q(F^s)=-2s. The new minimum strictly increases.
If it remains below 1, the same argument makes it a nonpositive even integer.
Starting at k=-2s0, there are therefore at most s0 subtractions with s>0
and at most one constant subtraction. The result is zero or has minimum>=1.
This proves existence; positive-q polynomials have bracket with F in C[q,w].

For uniqueness, a nonzero polynomial P(F) of degree d has minimum -2d,
including minimum 0 for a nonzero constant. Its lowest coefficient cannot
cancel against a lower power of F. It cannot belong to q C[q,w]. This
proves (1). If the original minimum is already >=1, P=0. QED.

## Exact support and step bounds

For the dispatched cubic family max supp_q(F)=3. If the initial minimum is
-2s0 and its maximum is M, every residual in the algorithm has support in

    [-2s0, max(M,3s0)].                                      (3)

Indeed every power subtracted has exponent range [-2s,3s] with 0<=s<=s0.
After t negative-power subtractions, the remaining minimum, if nonpositive,
is at least -2s0+2t. Degree P<=s0, with at most s0+1 nonzero coefficients
subtracted. This is a bound depending on the given G, not an absolute search
cutoff or an assumption on the degree of a possible mate.

Both bounds can be attained in the canonical-remainder problem. For any s0,
G=sum_{s=0}^{s0} F^s+q requires every one of the s0+1 subtractions and has
remainder q. For s0>=1, let G be the part of F^s0 with exponents <=0. Then
{F,G} is polynomial in q, while subtraction of F^s0 leaves a positive-q
remainder with highest exponent 3s0 and nonzero coefficient -A^(3s0).
Thus raising the top is a real phenomenon accommodated by (3).

## The source row

Suppose {F,G}=1. Equation (1) leaves a nonzero remainder R_+ with the same
bracket. If min supp_q(R_+)>1, every bracket exponent is positive, which is
impossible. If the minimum is 1, only the bottom of F and q*g_1 contribute
to the constant row, which would require

    L_H(g_1):=-2H g_1'-H' g_1=1.                              (4)

For H=lambda*w^3(w-1), H and H' are divisible by w^2. Consequently the
left side belongs to w^2 C[w] and cannot equal 1. A zero remainder also
has zero bracket. This covers every possible terminal state.

There is a slightly broader degree version: for any H of degree d>=2 and
nonzero polynomial g of degree e, L_H(g) has degree d+e-1>=1, since its
leading coefficient is -(2e+d) lc(H)lc(g), which is nonzero over C. Thus
every nonsquare H of degree>=2 gives the same no-mate theorem. A repeated
root supplies a local divisibility certificate but is not necessary.

## Exceptional cases and controls

1. The odd-multiplicity hypothesis controls the semigroup. If H=T^2,
   F=T^2/q^2=(qr)^2 and G=T/q=qr are native and {F,G}=0. The minimum -1 of
   G cannot be raised by subtracting any polynomial in F: every nonconstant
   such polynomial has even negative minimum. This refutes (1) with the
   odd-multiplicity hypothesis removed; it does not construct a mate.
2. Degree>=2 controls the inhomogeneous row. With H=w, F=w/q^2 and G=-q
   are finite polynomial Laurent elements and {F,G}=1. The bottom H is
   nonsquare, but L_H(-1)=1. This example changes native membership:
   w/q^2 is not in B2 because T does not divide w.
3. Polynomial w coefficients matter independently. For the original H,
   F0=H/q^2 and G0=-q/(lambda*w^2) satisfy {F0,G0}=1 in C(w)[q,q^-1].
   F0 is native, G0 is not; its pole at w=0 defeats the divisibility in (4).
4. H=0 (including lambda=0) changes the lowest exponent and is outside
   the theorem. Nonzero constant H has no odd-multiplicity root and also
   falls outside its semigroup premise. Neither exception is silently
   covered by the proof. Characteristic zero is used for the constant
   field of differentiation and the nonvanishing leading coefficients.

## Formal series and source transfer

The no-mate argument needs a global lower bound on Laurent exponents and
polynomial w coefficients; a finite upper bound is unnecessary. The same
proof works in C[w]((q)), with (1) replaced by the corresponding decomposition
over q C[w][[q]]. The finite bound (3) applies to finite Laurent inputs.

A series at q=infinity can have exponents unbounded below and need not have
the first coefficient required in (2). Native q-adic completions at w=0
or w=1 also do not automatically embed in C[w]((q)): after r=T/q^2,
unbounded r degree can destroy the global lower bound. Neither top formal
jets nor separate endpoint formal solutions furnish the required carrier.
This identifies a precise source premise rather than promoting a finite jet.

## Evidence and remaining review

The argument above proves the universal claim; `certificate.py` checks
the bracket convention, the three controls, and exact recovery of a chosen
canonical remainder by direct differentiation and exact polynomial arithmetic.
Its named finite cases check implementation and signs, not universal scope.
No literature theorem is imported. The proposal is used for the family,
ring, and bracket conventions, not for its author obstruction theorems.

First mathematical gap identified by this worker: none. Fresh independent
Luna review is still required before controller promotion. Review should
attack the unique lowest-row claim, the subtraction count, and the precise
carrier distinction for formal endpoint series.

Non-claims: no unrestricted JC2 result; no exclusion of every native F;
no claim that arbitrary plane polynomial mates of a decoded F lie in the
decoder image; no claim that the square-H control has a bracket-one mate.

Next distinct test: independent review of the frozen proof and then a
source adapter showing whether any still-relevant actual pair must enter
this bottom profile. Repeating finite support searches is unnecessary.

Base commit, exact input hashes, artifact hashes, and patch digests are
recorded in `freeze.json`. No shared state, Git index, or remote was changed.
