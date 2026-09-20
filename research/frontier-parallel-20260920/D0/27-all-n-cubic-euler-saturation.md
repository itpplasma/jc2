# D0-27: every cubic pseudo-covering saturates the decoded Euler boundary budget

20 September 2026. **AUTHOR-PROOF; fresh independent Luna review required.**
No unrestricted JC2 conclusion is claimed.

## 0. Statement

Let n>=2 and suppose F,G in

    R_n=C[u,q,r]/(q^n-u-u^2r)

satisfy {F,G}=kappa in C*. Put

    E=C(F,G), K=Frac(R_n), L=C(x,y),

and assume the first non-Galois pseudo-covering degree

    [K:E]=3.                                             (0.1)

Then the decoded plane Keller map has degree

    N=[L:E]=3n.                                         (0.2)

This packet proves that its entire missing-boundary Euler budget is forced by
exactly two target curves:

1. the image D_0 of the pseudo-plane multiple fibre L_0=V(u,q), carrying
   total unramified decoder-missing weight n-1;
2. the unique cubic branch curve D, carrying total missing weight 2n.

Moreover all finite local excess terms vanish.

For n=2, D0/26 uses this saturated record plus the six-sheet block group to
derive a contradiction. For n>2 the saturated record is a new exact starting
point; no universal contradiction is asserted here.

## 1. The cyclic decoder above the multiple fibre

Let

    L_0=V(u,q) subset X_n=Spec R_n.

At its generic valuation,

    ord_(L_0)(u)=n,  ord_(L_0)(q)=1,

and the cyclic field extension L/K may be written using D=1+x^n y as

    D^n=1+ur.                                           (1.1)

The residue of the right side at L_0 is one. Hence the L_0-adic valuation
splits in L into n distinct unramified residue-degree-one valuations,
corresponding to

    D mod L_0 = epsilon,  epsilon^n=1.                  (1.2)

The branch epsilon=1 is retained by the original polynomial source x=0,
with r=n y. The other n-1 valuations are missing from A2: for epsilon!=1,

    y=(D-1)/u

has a pole along that valuation.

Thus the decoded plane finite normalization has exactly n-1 unramified
missing primes above L_0, each with relative e=f=1.

D0/24 proves that for a cubic K/E pseudo-covering the target image

    D_0=closure H(L_0)

is not a branch divisor of K/E and L_0->D_0 has e=f=1. Therefore these n-1
decoder primes are missing plane dicriticals over D_0, each with

    e=f=1.                                              (1.3)

Their total missing weight is n-1.

## 2. Every cubic branch lifts to missing plane weight 2n

D0/23, now independently reviewed with a scoped repair, proves that every
branch divisor D of the cubic finite normalization of K/E has exactly

    retained C: e=f=1,
    missing  B: e=2, f=1.                              (2.1)

Let A run over the valuations of L above B. None is retained in the original
plane: a retained plane divisor valuation is nonnegative on R_n and therefore
has a center in X_n, whereas B is a missing K-valuation.

The fundamental equality for the cyclic degree-n extension L/K is

    sum_(A|B) e(A/B) f(A/B)=n.                         (2.2)

Multiplying by the missing cubic weight e(B/D)f(B/D)=2 gives

    sum_(A|B) e(A/D) f(A/D)=2n.                        (2.3)

Thus every cubic branch curve costs exactly 2n units of decoded plane missing
weight.

By D0/24, D is distinct from D_0.

## 3. Orevkov's exact decoded-plane budget

For a plane polynomial Keller map of geometric degree N, Orevkov Lemma 4.2
gives the exact missing-boundary identity. In the finite-normalizer notation
reviewed elsewhere in the repository,

    N-1 = sum_j e_j f_j + sum_q epsilon_q,
    epsilon_q>=0.                                      (3.1)

The primary Orevkov Lemma 4.2 and Lemma 5.2 were checked directly during
D0/26. The same-source finite-normalizer translation has an independent
repository PASS at its stated boundary-classification scope.

Here N=3n. Sections 1--2 already force the lower bound

    (n-1)+2n = 3n-1 = N-1.                             (3.2)

Therefore equality is saturated.

## 4. Complete consequences of saturation

Equation (3.2) forces simultaneously:

**(a) Unique cubic branch.**
There is exactly one cubic target branch divisor D. A second one would add
another 2n>N-1 budget contribution.

**(b) No other decoded missing divisor.**
The only missing plane divisors are:
- the n-1 unramified decoder primes over D_0;
- the valuations of L above the single cubic missing prime B over D.

**(c) Zero local excess.**
Every finite local excess in (3.1) is zero:

    epsilon_q=0 for all missing-boundary q.             (4.1)

If a missing component E_j->D_i^nu has tangential local degree ell_q and
generic transverse index e_j, then its local finite multiplicity is exactly

    d_q=e_j ell_q.                                      (4.2)

**(d) No hidden codimension-one budget.**
Any additional target nonproper component must be supported by the already
listed decoder primes; it cannot introduce another missing height-one prime.

These are same-source statements for the actual decoded polynomial plane map,
not an anonymous cubic cover.

## 5. The nonproper locus has exactly the two height-one sources

The plane nonproper-value set is the union of target images of missing
height-one divisors. Hence its irreducible curve components are contained in

    D_0 union D.                                        (5.1)

Both occur: D has the cubic missing prime, and D_0 has n-1 decoder missing
primes. Since D_0!=D, the nonproper locus has exactly two irreducible curve
components,

    A_f = D_0 union D.                                  (5.2)

Codimension-two omitted target points may still occur on these curves; (5.2)
is a statement about irreducible curve components, not surjectivity.

The independently reviewed finite-cycle theorem for a noninvertible plane
Keller map then forces the finite normalization-identification graph of this
two-component curve to contain a cycle. Saturation alone does not say where
that cycle lies.

## 6. Exact shape over D_0

The cubic extension K/E is unramified over D_0. D0/24 supplies at least two
retained K-primes over D_0, one being L_0.

The generic degree-three splitting is therefore one of:

    1+1+1,                                              (6.1)
or
    1+2,                                                (6.2)

in residue degrees, with all ramification indices one.

Only the L_0 block contributes decoder missing primes: at every other retained
K-prime the generic point has u!=0, so all n cyclic decoder branches have
finite original-plane coordinates and are retained. Thus the generic decoded
plane fibre over D_0 has exactly

    n-1 missing sheets,
    3n-(n-1)=2n+1 retained sheets.                      (6.3)

This explicit count is independent of whether (6.1) or (6.2) occurs.

## 7. Exact shape over the cubic branch D

Over D the cubic extension has retained C and missing B as in (2.1).

Every cyclic decoder valuation above retained C has center in the original
plane when the generic point has u!=0; if C=L_0 this would force D=D_0,
already excluded. Hence all n decoder sheets above C are retained.

All L-valuations above B are missing. Their weighted total degree over D is
2n. Thus the generic decoded fibre over D consists of

    n retained sheets,
    2n missing weighted sheets.                         (7.1)

The actual number of missing prime divisors above B may be smaller than n if
the cyclic extension has nontrivial decomposition/ramification at B; only the
weighted equality 2n is universal.

## 8. n=2 versus n>2

For n=2, (3.2) is 1+4=5 and D0/26 completely analyzes the possible
three-block/two-sheet normal-closure groups and excludes all of them.

For n>2 the same Euler saturation is exact, but the cyclic block kernel is a
submodule of (Z/nZ)^3 rather than an F_2-vector space. A one-branch meridian
can in principle normally generate more of that kernel. Therefore the parity
argument of D0/26 must not be copied unchanged.

The next all-n target is a classification of transitive subgroups of

    C_n wr S_3

compatible with:
- one cubic branch curve only;
- pointwise-fixed retained n-block;
- saturation (4.2);
- n-1 separate unramified decoder dicriticals over D_0;
- finite-cycle topology of D_0 union D.

A group-theoretic classification without these source labels is insufficient.

## 9. Fresh-Luna obligations

1. Reconstruct the n-way unramified Kummer splitting (1.1)--(1.3), including
   why epsilon!=1 branches are missing from the polynomial source.
2. Verify all L-valuations above the cubic missing B are missing.
3. Rebuild the weight multiplication (2.2)--(2.3).
4. Check the exact hypotheses of the reviewed Orevkov finite-normalizer
   identity for this decoded plane source before promoting saturation.
5. Verify (5.2): distinguish curve components from isolated omitted points.
6. Check the generic retained counts (6.3) and (7.1), including residue-degree
   two splitting in (6.2).
7. Keep the n=2 parity/group exclusion separate from n>2.

Executed: exact valuation/Euler reasoning and live GitHub synchronization.
Not executed: CAS, Lean, repository gate, or independent review.
