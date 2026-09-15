# R8 CI: rank-six, rank-eight and rank-seven actual free covers

**Hypotheses and scope.** Characteristic zero, integer d>=4 and
integer d/2<r<=d-2, the exact corrected R5 descending GGV rows, BOTH
leading-root factors and EVERY coefficient-zero stratum. Set u=q_r,
B=K[q_i:1<=i<=d-2,i!=r] and R=B[u,c]. The conclusion concerns two
ACTUAL rows with all B-dependent coefficients retained, not their
coordinate-plane restriction. Every new theorem is **AUTHOR PROOF**,
unreviewed. Full CI_d and the non-origin support exclusion remain OPEN.

Branch: worker/r8-ci-regular-sequence-gpt-6-astra-pro-20260916.
Initial read head: 8b04921d198d498e08f3dd576579e0343c59f1c0.
Concurrent head inspected: acc034f04941e5a98b94f74f7a3378492a2d2b49.
Main read at 4a7add6104d021c2f2f3b0e903f66d15096b56c9.
Publication continuation after a33137352f604cce3f73a4f3ad555ae915cdef89.
The previous plaintext package is now published through the connector;
its section inputs are at 18f9555 and its builder at 9577208.

    TERMINAL CLAIM: CI_d, all d>=4, both roots, every free stratum.
    ESTABLISHED: R5 unit eta and exact homogeneous rows; the newly
      delivered half-band section Theorems 1-3; the previously committed
      free-cover normal-form/pairing proof; concurrent central-cover note.
    FIRST GAP: all remaining actual rows must exclude non-origin support
      over B; finite free over B does not imply finite colength over K.
    FALSIFIER: a top selected-weight term omitted from a section, a
      nonunit scalar, or failure of an S-pair standard representation.
    FORBIDDEN: replacing full rows by section rows; inverting a B-mode;
      combining different finite covers by intersecting their bases.
    CHECK: check_r8_ci_half_band_covers.py, original-square builder in
      the two supplied sibling checkers, <58 seconds, no GB search.

## 1. Relationship to the concurrent half-degree work

While this continuation was being prepared, the branch acquired
`r8-ci-halfdegree-section-gpt-6-astra-pro-20260916.md` and
`r8-ci-central-free-cover-gpt-6-astra-pro-20260916.md` in commits
53c45f4e7ae41142b646ad40c796d32a1946bd3a and
acc034f04941e5a98b94f74f7a3378492a2d2b49. Both were read. They prove,
at AUTHOR PROOF scope, the r=d/2 section and a rank-ten actual free
cover, with explicit monic S-pair identities. They are credited as
prior work, not a new contribution of this publication.

This note treats the STRICT range r>d/2. Its scalar inputs are the
published half-band section theorem (18f9555). The same leading-form
lifting idea, with the explicit simpler S-pairs below, yields different
actual free covers. Together with the concurrent theorem, every
r>=d/2 has a two-row free cover; this sentence is not full CI_d.

## 2. Nonboundary ranges: monic pairs of coprime pure powers

Suppose 3r!=2d. Put k=3 if 3r>2d, and k=4 if 3r<2d. Set

    F=R_(2d), G=R_(kr),
    p=F/eta_d, g=G/Gamma_(d,r),                              (1)

where Gamma is the nonzero pure u^k coefficient proved in the half-band
section theorem. Its source-resonant formula at 3r=2d-1 is included.
The other theorem's name is not used to discard the c!=0 stratum.

**Theorem 1.** The ACTUAL p,g form a monic Groebner basis over the full
polynomial base B, with initial ideal (c^2,u^k). In particular F,G are
a regular sequence and R/(F,G) is free over B of rank 2k, with basis

    {u^i*c^epsilon:0<=i<k,0<=epsilon<2}.                     (2)

Proof. Assign selected weight r to u, d to c and zero to every B-variable,
then break ties by any monomial order. The section result says

    p=c^2+p_-, g=u^k+g_-,
    deg_sel(p_-)<2d, deg_sel(g_-)<kr.                       (3)

Indeed every omitted term has a B-variable of positive NATURAL weight;
its selected weight is strictly smaller than the full natural row weight.
This argument applies to the full polynomials, with no assumption that
a B-coordinate is nonzero. Their leading monomials are monic and coprime.
The exact product S-pair identity is

    u^k*p-c^2*g=p_-*g-g_-*p,                               (4)

whose right-hand products lead strictly below u^k*c^2. This proves the
monic product criterion over B. Unique normal forms give the free basis
(2). The pair has height two in the polynomial ring R, hence is regular;
alternatively the leading-monomial argument in the earlier free-cover
note proves injectivity of the second multiplication directly. QED.

The relative ranks are six or eight. Every geometric fiber has this
length, including all discriminant and coefficient-zero strata. The
Hilbert numerator is (1+t^d)*sum_(i=0)^(k-1)t^(ir); the denominator is
prod_(i!=r,1<=i<=d-2)(1-t^i). No uniform terminal support statement is
being deduced from these exact relative invariants.

## 3. Boundary range: three monic polynomials in a two-row ideal

Suppose d=3h,r=2h,h>=2, and put F=R_(6h), G=R_(7h). With the nonzero
scalar coefficients eta,gamma,delta of the half-band theorem, define

    alpha=gamma/eta,
    p=F/eta, g=G/delta,
    p0=c^2+alpha*u^3, g0=u^2*c,
    k=(u^2*p-c*g)/alpha.                                   (5)

Use selected weights 2h,3h for u,c, and zero for B, breaking ties by
c-exponent first (larger leading). Then

    deg_sel(p-p0)<6h, deg_sel(g-g0)<7h,
    k=u^5+terms of selected weight <10h.                    (6)

**Theorem 2.** The three actual monic polynomials p,g,k form a Groebner
basis of the actual two-row ideal (F,G), with

    in(F,G)=(c^2,u^2*c,u^5).

Thus F,G are a regular sequence and R/(F,G) is free over B of rank seven,
with the explicit basis

    1,u,u^2,u^3,u^4,c,u*c.                                  (7)

Proof. The leading terms follow from (6), itself a consequence of natural
homogeneity and the section shapes, exactly as in Theorem 1. The first
and third nontrivial S-pairs have the exact standard representations

    u^2*p-c*g=alpha*k,
    alpha*(u^3*g-c*k)=-(p-p0)*g+p*(g-g0).                   (8)

For the first identity u^5 has smaller c-exponent than u^2*c^2 at the
same weight. The second identity's right side has selected weight
strictly below13h, the weight of the lcm u^5*c. The remaining pair p,k
has coprime leading terms and the product representation

    u^5*p-c^2*k=(p-c^2)*k-(k-u^5)*p.                        (9)

This proves the monic Buchberger criterion over B. The polynomial k
already lies in (p,g) by (5), so no extra equation has been imposed.
Division gives exactly (7), freely over B. Height two then proves
regularity as in Theorem 1. QED.

This is the same standard-representation pattern as the concurrent
central-cover proof, with a u^2*c boundary row instead of u^3*z. No
abstract generic-flatness assertion replaces the identities (8)-(9).
The relative Hilbert numerator is 1+t^(2h)+t^(3h)+t^(4h)+t^(5h)+t^(6h)
+t^(8h); the denominator is the Hilbert denominator of B. The B-origin
fiber has socle weight8h. A relative length-seven algebra is NOT the
full d=3h prefix quotient.

## 4. Perfect pairings and exact small-matrix presentations

For Theorem 1 use the coefficient of Omega=u^(k-1)*c in normal form.
The complementary-monomial pairing is triangular with diagonal1, by
strict decrease in selected weight, as in the earlier free-cover theorem.
It is therefore perfect over all B, without a polynomial denominator.

For Theorem 2 use coefficient of Omega=u^4. In the basis (7), the
complementary pairs u^i,u^(4-i) have coefficient1, while c,u*c and
u*c,c have coefficient -alpha. Every other pairing entry below the
complementary degree is zero: reduction never increases selected weight.
The seven basis weights are distinct, and the top weight is8h. Thus,
after rescaling the last two complementary vectors by -1/alpha, the
Gram matrix is triangular with diagonal1. It is again perfect over B.
This is a scalar rescaling only; both leading roots are retained.

For either case, take the d-3 remaining raw prefix rows and their
multiplication matrices on the displayed basis. Their concatenation is
an exact polynomial presentation of R/J_d over B. The size of each
multiplication matrix is 6,8 or7, uniformly in d for the chosen r.
The normalized joint-annihilator criterion v_Omega=1 from the earlier
free-cover note applies: the perfect pairing proves it loses no nonzero
quotient fiber. Its unit-ideal conclusion is not asserted here.

Different covers have different bases. The concurrent central note's
control K[x,z]/(z^2-x^2) is finite free over K[x] and over K[z], but is
not finite-dimensional over K. It forbids intersecting these bases to
claim terminal finiteness. The boundary-cascade note instead supplies
an actual cofactor identity retaining all higher modes, followed by a
compatible single global order; it is not this invalid shortcut.

## 5. Checks and first gap

`python3 check_r8_ci_half_band_covers.py`: 71 PASS, 0 FAIL, 2.298 s in the publication replay,
58-second cap. Original-square construction is replayed at d=4..13,
both roots. Every q coefficient remains symbolic at d=4..7; the strict
upper-half range is empty at d=4, where construction alone is checked.
Larger regressions retain q_1,q_r,q_(d-2),c. At d=5..7 the perfect-pairing
determinants are also reconstructed from actual products at zero and dense
base points. Both d=12 boundary identities
are also replayed over Q, with tau=6,-6. These are regression checks,
not a substitute for the all-d support and S-pair proof. No rational
Groebner basis or independent referee review was run.

First gap: the remaining d-3 matrices must have no non-origin quotient
fiber over B, uniformly. The actual free-cover theorem neither proves
that support assertion nor identifies two different cover bases. The
full CI_d/B16/JC2 statements stay OPEN. Both leading roots, every zero
stratum, and the original source-resonance correction remain in the
proof. Hostile brackets and the d=3 exception are replayed in the
companion half-band checker; all other upstream dictionary controls
retain their scope, with no new descent or coverage claim.
