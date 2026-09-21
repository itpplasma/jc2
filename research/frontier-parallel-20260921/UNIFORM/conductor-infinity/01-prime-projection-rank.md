# Prime projection: generic triple rank from infinity, not triple homogeneity

21 September 2026. Author: GPT-6 Astra Pro. AUTHOR-PROOF; independent review
pending. Unrestricted JC2 remains OPEN.

## Contract, ownership and source pin

Complementary continuation of the support-recovery session. That session's
split-handle work is not needed for the now-reviewed disjoint-divisor sector.
This packet instead attacks the projection-monodromy restriction in C/269.
Scope owned here: UNIFORM/conductor-infinity/ only. The active root-unity
six-strand calculation, heavy-profile classification and T123 balance work
are not duplicated or edited.

Initial main 9a7c86681ca51a05fab5797abe653c13430d36dc; refreshed through
a09ec8084be7f337a3b63ac5fc70ccdad94c17c6 to
416a7f0c79c9a7bef1c176fa938b5b95788ffc74 before this write. Comparisons show
no intervening changes to the mathematical inputs below.

Inputs: C/conductor-certificate-dichotomy-20260921.md, blob
83ca0d72e969b80cb7199f7ce4f5b89f2f915466, and C/269's scoped review, blob
6d5f364cd6b85a268bbc2e66f788d0da49766de4. C/268's canonical rank-two collapse
and C/193--194's pair-plus-triple criterion are imported at the scopes
reconstructed in C/269. Member transfer remains exactly the separate
C/265--266 fixed-coprime-profile input; it is not enlarged here.

New conclusion: for PRIME normalization-projection degree, the generic
pair/triple tests follow from dimension over C(p), without any hypothesis
on the projection monodromy beyond the actual polynomial map. The prime
case below is independent of any finite-simple-group classification.

## 1. Three Fourier columns with unit differences

Let r>=3 and let z_1,z_2,z_3 be distinct r-th roots of unity. If the three
integers d_0,d_1,d_2 have pairwise differences coprime to r, then

    det( z_i^(d_j) )_(1<=i<=3, 0<=j<=2) != 0.             (1)

Divide each row by z_i^d_0, and set a=d_1-d_0, b=d_2-d_0. Normalize
z_1 to 1 by dividing the other roots by z_1 and factoring nonzero column
constants. Write x=z_2/z_1 and y=z_3/z_1.
If (1) vanished, then

    (x^a-1)/(y^a-1) = (x^b-1)/(y^b-1).                   (2)

All four differences are nonzero because a,b are units modulo r and
x,y are distinct from 1. For roots on the unit circle,

    conjugate((x^a-1)/(y^a-1))
       = (y/x)^a * (x^a-1)/(y^a-1).

Conjugating (2) and dividing by its common nonzero value gives
(y/x)^(a-b)=1. Since a-b is a unit modulo r, this forces x=y, contradiction.
This proves (1) also for composite r under its stated unit conditions.
For PRIME r, any three distinct residues meet those conditions. Similarly,
any two distinct residues give a nonzero two-by-two minor in prime degree.

## 2. Polynomial modules have degree-reduced independent columns

Let p be monic of degree r, R=C[p], K=C(p), and let M be an R-submodule
of C[t]. If dim_K(K M)>=k, choose f_1,...,f_k recursively: f_j has smallest
t-degree among M outside the K-span of f_1,...,f_(j-1). Such a polynomial
exists, and the nonnegative integer degrees d_j are nondecreasing.

These degrees have DISTINCT residues modulo r. Otherwise d_j-d_i=nr
for i<j and n>=0. Subtracting the appropriate constant multiple of
p^n f_i from f_j cancels its leading term. The result still belongs to M
and still lies outside the previous K-span, but has smaller degree. This
contradicts the choice of f_j.

This is an existence proof in the polynomial module, not a claim that
f_j belongs to a degree-truncated direction space. When M=R W for a finite
polynomial space W, each f_j is an R-linear combination of elements of W;
on a p-fibre its coefficients are the SAME scalars on every row. Thus a
nonzero minor made with these f_j proves the corresponding row rank of W.
No source or degree-truncated family is replaced by M in this argument.

## 3. The generic evaluation theorem in prime degree

Assume r is prime. Let W be a finite-dimensional complex polynomial space,
let h=dim_K(K W), and evaluate W at the r roots of p(t)=u over a splitting
field of C(u).

If h>=2, restriction to EVERY pair of distinct roots has rank at least two.
If h>=3, restriction to EVERY triple of distinct roots has rank at least three.

Proof: apply section 2 to M=R W and take two or three degree-reduced columns.
For u=z^r near infinity, the r roots have convergent Laurent expansions

    t_i(z)=z*zeta_i+O(1),

where the zeta_i are the distinct r-th roots of unity. This follows by
putting t=z*w into p(t)=z^r and applying the analytic implicit-function
theorem at each simple root of w^r=1. Therefore, for the selected f_j,

    f_j(t_i(z))=lc(f_j)*z^(d_j)*(zeta_i^(d_j)+O(z^-1)).

Every selected two- or three-row determinant has leading coefficient the
product of the nonzero lc(f_j) times the Fourier minor in section 1. It is
nonzero. Hence none of these algebraic determinant functions vanishes
identically. Their zero sets on the finite root cover project to a finite
exceptional subset of the squarefree u-line. Outside it, ALL the required
row ranks hold simultaneously. R-linear combinations do not increase row
rank, so the same conclusions hold for W itself. QED.

Only orders two and three are needed. The stronger all-minors Fourier
statement is classical Chebotarev; it is not a new theorem claimed here.

## 4. Canonical conductor consequence

Use EXACTLY C/269's canonical algebra I, retaining the completed local
algebras at every finite nonnodal singularity. Assume

    deg p=r>=3 PRIME, deg q=s>r, r does not divide s,
    C(p,q)=C(t), L0=I intersect C[t]_(<=s-1), L=q+L0.

Then a C/193--194 line-arrangement certificate exists if and only if

    L0 != C[p] intersect C[t]_(<=s-1).                    (3)

For a nonrigid L0, dim_K(K L0)>=2: a polynomial in K is in R since it is
integral over the integrally closed R. Section 3 gives generic pair
separation for L0. Set W=span_C(L0,q). If dim_K(K W)<=2, it is exactly
K+Kq, and the reviewed canonical C/268 theorem puts L0 inside R+Rq.
Since r does not divide s, a polynomial A(p)+B(p)q of degree below s
must have B=0: the two possible leading degrees have different residues
modulo r and cannot cancel. That would make L0 rigid, contradiction.
Thus dim_K(K W)>=3, and section 3 supplies rank three on EVERY root triple.
The repaired pair-plus-triple criterion C/193--194 supplies one simultaneous
choice of m in L0 and q0 in q+L0 with distinct slopes and no triple
concurrence. Conversely a rigid direction space is constant on each p-fibre
and cannot separate pairs.

Crucially, no step assumed transitivity on triples, ordered or unordered.
The field-extension degree r is a normalization-projection degree, NOT the
Keller field degree mu.

The unchanged conductor codimension calculation in C/269 now gives

    delta_bad < s-1-floor((s-1)/r) => certificate.          (4)

Its universal-space argument gives pi_1(Y_L)=Z. A particular curve inherits
this only via the unchanged reviewed member-transfer hypotheses C/265--266.
At that scope a complete irreducible nonabelian Keller divisor of prime
projection degree must therefore be rigid R1 and satisfy the reverse
inequality in (4). The heavy R1 class is not excluded by this result.

## 5. Exact failures and limitations

Composite-degree independence alone does not suffice: for p=t^6 and
W=span(1,t,t^3), the K-rank is three, but the roots with labels 0,2,4 of
p(t)=u have equal t^3 values. That triple has rank two. In Fourier terms
rows (0,2,4), columns (0,1,3) have zero determinant at a primitive sixth
root. This is a control on section 3, not a canonical Keller counterexample.
C/269's actual decomposable quartic remains a separate pair-separation
countercontrol. Neither can be discarded by calling its rank large.

For general r, sections 1--3 also give a sufficient rank test whenever the
needed reduced columns have pairwise UNIT degree differences modulo r.
There is no assertion that every composite-degree module has those columns.
In even degree no three residues have all differences units; the test is
sufficient, not necessary. Further work may use the primitive polynomial
monodromy classification to remove this remaining restriction, but that is
not an input to or conclusion of this checkpoint.

## 6. Literature, checks and integration handoff

Primary source read: P. E. Frenkel, Simple proof of Chebotarev's theorem on
roots of unity, arXiv:math/0312398v3 (1 July 2004), theorem on page 1 and
proof on pages 2--3; pages 1--2 also inspected as screenshots.
https://arxiv.org/pdf/math/0312398
Section 1 above independently proves only the orders needed here, including
its stated composite-unit variant. Fourier nonvanishing is classical;
the polynomial-module/source-facing application has NOVELTY-UNRESOLVED status.

A local exact Python test checked 44,452 normalized prime three-minors for
r=3,5,7,11,13,17,19, reducing in the prime cyclotomic ring, and the displayed
sixth-root zero minor by polynomial remainder. This is bounded regression,
not the proof or an independent review. A persistent checker and receipt are
the next checkpoint. No repository gate, Lean run or independent reviewer
has been invoked in this API session.

Proposed evidence ID: C_20260921_PRIME_PROJECTION_CONDUCTOR_CERTIFICATE,
status AUTHOR-PROOF, review pending. Consumer: C/269's generic-rank step;
required source ancestors remain C/268, C/193--194 and, only for member
conclusions, C/265--266. Proposed PLAN replacement AFTER review: drop the
unordered-triple assumption for prime r, keep rigidity and the full member
scope explicit. No canonical reviewed status or universal JC2 node is
promoted by this additive packet. Canonical integration remains with Codex.
