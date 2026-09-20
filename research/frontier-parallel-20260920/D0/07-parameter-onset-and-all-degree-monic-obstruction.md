# D0-07: parameter onset excludes all degrees of the monic constructor

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, D0 frontier continuation.
Novelty: NOVELTY-UNRESOLVED. Local expansions and the exact/holomorphic
obstruction are classical ingredients; no historical priority is claimed.
No polynomial Keller counterexample or unrestricted JC2 proof.

Pre-write main: 45599b0bd01e7a7c440d14d69092974f8aa6ea78.
Earlier continuation heads: 33a38cdbc37166321b371a668c277231a94923b1,
dec41ba71e26579dd005ded3639607fa19f90c8e,
960c4d094956e18c360c61300573358e44c906f0.
Their comparisons were read. Concurrent D0/06-reflection-odd-asymmetric-
closure.md now supplies an AUTHOR-PROOF exclusion of the earlier reflection-
odd repair. That note was read and is not used as a dependency here.
The last ledger change concerns other lanes' source/period controls; none is
used here. This packet changes only the assigned D0 directory.

## Contract and mechanism

CLAIM: every first coordinate monic in r in the exact reduced normal form
of R_n has NO RATIONAL Poisson mate, with no bound on its r-degree, the
u-degrees of its coefficients, or the mate. The same method extends the
old B_n monic-cubic/simple-finite-root obstruction to EVERY chart degree.

SOURCE: R_n=C[u,q,r]/(q^n-u-u^2r), n>=2, bracket {u,q}=u^2,
{u,r}=n q^(n-1), {q,r}=1+2ur. The native polynomials are D0/04's phi_n.

NEW OBJECT: the largest Laurent exponent at which a root of the full generic
fiber polynomial first depends on the transcendental fiber parameter p.
Monicity bounds that exponent without classifying root clusters. It controls
ALL infinity places, including arbitrarily repeated leading clusters.

INPUTS: the literal R_n presentation/decoder (D0/04; its divisor adapter also
has a separate author proof in D0/06-torsion-divisors-and-no-pole-repair.md).
The bound below is proved directly. No unreviewed positive-degree descent,
monic-key existence, RNS source adapter, or compactified flow is assumed.

CONSUMER: excludes the whole monic-r constructor on R_n; broadens
U1_CUBIC_NATIVE_FIBRE at its explicit monic/simple-root scope; supplies a
conditional source-faithful time-form criterion to A/B/E. It does not prove
that any arbitrary surviving source satisfies the monicity/finite-place
hypotheses. Those hypotheses may NOT be inferred from normalization alone.

## 1. A uniform parameter-onset lemma

LEMMA PO. Let H_0(u,z) in C[u,z] be monic of degree N>=1 in z, let m>=1,
and let p be transcendental over C. On any branch over u=infinity of

    H_0(u,z)=p u^m,                                     (1.1)

write E for the leading u-exponent of H_(0,z). Then

    E >= m(1-1/N).                                     (1.2)

The assertion is branchwise, not an average discriminant bound. There is
no squarefree-leading-polynomial or single-cluster assumption.

### Proof from the first parameter-dependent coefficient

Work over k=algebraic closure of C(p), and on the smooth projective
normalization of any geometric component. At a point above infinity choose
a local parameter t with u=t^(-e), e>=1. This can be done exactly: first
write u=s^(-e) times a unit and absorb an e-th root of that unit into s.
The root exists as a formal power series in characteristic zero. Expanding
z in k((t)) gives

    z=sum_j c_j u^(j/e),

with exponents bounded above and decreasing in steps of 1/e.

At least one coefficient is not in C. Otherwise substituting the series in
H_0, whose coefficients are in C, could not produce the coefficient p of
u^m. Let lambda be the largest exponent whose coefficient c is not in C.
Only finitely many terms precede it. Their sum is a finite Laurent
polynomial beta in u^(1/e) with coefficients in C, and

    z=beta+u^lambda(c+lower powers of u),  c not in C.   (1.3)

Since C is algebraically closed, c is transcendental over C, even though it
is algebraic over C(p).

Expand the FINITE polynomial

    H_0(u,beta+u^lambda Z)

in powers of u^(1/e), with coefficients in C[Z]. Let M be its largest
exponent and let P_M(Z) be its nonzero leading coefficient polynomial.
The coefficient of Z^N is exactly u^(N lambda), so

    M >= N lambda.                                    (1.4)

If M>m, substitution of (1.3) into (1.1) gives P_M(c)=0. That contradicts
the transcendence of c over C. If M<m, the left side cannot have a term
p u^m. Thus M=m and

    P_m(c)=p.                                         (1.5)

In particular P_m is nonconstant and P_m'(c) is nonzero: its derivative is
a nonzero polynomial over C and c is transcendental. Differentiating the
finite expansion with respect to z therefore gives

    H_(0,z)(u,z)=u^(m-lambda)(P_m'(c)+lower powers).

Hence E=m-lambda. From (1.4), lambda<=m/N, proving (1.2). QED.

This is not an assertion that the Laurent expansion terminates. Only the
finite prefix before its FIRST parameter-dependent coefficient is used.
The expansion is that of the ACTUAL full generic-fiber equation. No
finite-jet survivor is used as a substitute for a polynomial source.

## 2. Exact-time consumer with a general Poisson power

Let the field bracket in actual rational coordinates satisfy

    {u,z}=u^h,  h>=1,
    F=H_0(u,z)/u^m,

where H_0 is monic of degree N in z. A nonzero scalar leading coefficient
can be removed by a constant rescaling. On the actual generic F-fiber,

    H=H_0-pu^m=0,
    eta=u^(m-h) du/H_(0,z).                            (2.1)

If {F,G}=kappa, direct differentiation at fixed F gives

    dG=-kappa eta.                                     (2.2)

At an infinity place with u=t^(-e), Lemma PO yields

    ord_t eta=e(E-(m-h)-1)-1
              >= e(h-1-m/N)-1.                        (2.3)

Therefore, if

    m <= N(h-1),                                      (2.4)

eta has at most a simple pole at each infinity place. If the inequality is
strict, eta is regular there: its actual order is an integer, while the
right expression is strictly greater than -1.

THEOREM TC. If (2.4) holds and eta extends regularly at EVERY finite-u
place of the smooth projective generic-fiber normalization, then eta has
no rational primitive and F has no rational Poisson mate.

Proof. The differential is nonzero. An exact differential dG of a rational
function has a pole of order k+1>=2 at each pole of G of order k>=1 in
characteristic zero. It can never have a genuine simple pole. Since eta is
regular at all finite places and has at most simple poles at all infinity
places, a rational primitive would have no poles anywhere. On the complete
curve it would then be constant, contradicting eta!=0. QED.

The finite-place premise is load-bearing. It cannot be inferred from the
infinity inequality, from a local bracket, or from smoothness of only one
selected chart. The next two applications verify it separately.

## 3. All-degree monic-r theorem on the MAXIMAL native ring

THEOREM MR-NM. Let n>=2 and M>=1. Let a in C* and let b_(j,e)(u) be
arbitrary polynomials for 0<=j<M and 0<=e<n. Then the literal element

    F=a r^M + sum_(j=0)^(M-1) sum_(e=0)^(n-1)
                   b_(j,e)(u) q^e r^j                (3.1)

of R_n has NO G in Frac(R_n) with {F,G}=kappa in C*.
Consequently its original polynomial P=F(phi_n)/n has no rational Jacobian
mate in C(x,y), hence no polynomial mate of any degree.

The r-leading coefficient is a nonzero CONSTANT. There is no bound on M,
on n, on any coefficient's degree in u, or on the support of a prospective
mate. Every lower r-level and every allowed q residue class is retained.

### 3a. Literal cleared polynomial

Replace F by F/a and b by b/a, so a=1. This only changes a nonzero bracket
constant by a nonzero scalar. On u!=0, r=(q^n-u)/u^2, and

    H_0(u,q)= (q^n-u)^M
       +sum_(j<M,e<n) b_(j,e)(u)
                       u^(2(M-j)) q^e (q^n-u)^j       (3.2)

satisfies F=H_0/u^(2M). Each lower summand has q-degree

    nj+e <= n(M-1)+(n-1)=nM-1.

Thus H_0 is monic in q of degree N=nM, and the generic equation is EXACTLY

    H_0(u,q)-p u^(2M)=0.                              (3.3)

No denominator has been cleared by changing F: (3.2)--(3.3) are field
bookkeeping, while (3.1) and phi_n remain the actual regular source maps.
The bracket power is h=2, the parameter exponent m=2M, and

    m/N=2/n <=1=h-1.                                  (3.4)

### 3b. Every finite place really belongs to the same source

The generic F-fiber of the smooth surface X_n is smooth. One may justify
this directly: every curve in the critical locus of a nonconstant regular
function has constant function value in characteristic zero; there are
finitely many irreducible critical components and finitely many isolated
critical points. The transcendental value p avoids all their values.
This remains true after algebraic closure of C(p).

Its entire coordinate ring is

    k[u,q,r]/(q^n-u-u^2r, F-p),  k=overline(C(p)).      (3.5)

In this ring q is integral over k[u] by the monic equation (3.3), and r is
integral over k[u,q] by the monic degree-M equation (3.1)-p. Hence (3.5) is
finite over k[u]. Every normalized place with u finite therefore lies on
this actual affine generic fiber. In particular, no branch at u=0 is
silently omitted. The singular cleared plane model at (u,q)=(0,0) is NOT
substituted for the smooth original surface fiber.

Equivalently, a valuation with u>=0 forces q>=0 by (3.3); then the monic
r-equation forces r>=0. Thus all three source coordinates are regular
there. This provides the same finite-place check without assuming that a
rational expression for r is regular merely because u tends to zero.

The Poisson bivector on X_n is everywhere nondegenerate. At any point where
u=q=0, {q,r}=1; elsewhere the displayed generator brackets give a nonzero
local pair. On a smooth generic fiber the unit-time form of X_F is regular
and nowhere zero. On u!=0 it agrees with

    eta=u^(2M-2) du/H_(0,q),                           (3.6)

by direct differentiation. Therefore (3.6) extends regularly to ALL finite
places of (3.5), including u=0. This checks the finite-place premise of TC
on the SAME source; no boundary jet or abstract curve replaces it.

### 3c. Every infinity branch, with no cluster classification

Lemma PO gives

    E >= 2M-2/n,
    E-(2M-2) >= 2-2/n.                                (3.7)

For n>=3 the time form is holomorphic at every infinity branch. For n=2
it has at most simple poles there. Theorem TC excludes a rational primitive
in both cases and proves (3.1). The proof makes no assumption about the
number, multiplicity, or ramification of the leading root clusters.

### 3d. Original native mates need NOT descend from R_n

Let L=C(x,y) and K=phi_n^*Frac(R_n). The extension L/K is finite separable
of degree n. For P=F(phi_n)/n, D_P=J_xy(P,-) restricts to phi_n^*X_F on K,
by the three native bracket identities in D0/04.

If ANY rational Q in L satisfied D_P(Q)=kappa, then

    (1/n) Tr_(L/K)(Q)

would be a rational mate in K: derivations commute with finite separable
field trace. To verify this, uniquely extend the derivation to an algebraic
closure and sum over the field embeddings in the trace. This contradicts
MR-NM. No polynomial trace regularity is assumed. This proves the full
native no-rational-mate conclusion, not just a descended-mate exclusion.

## 4. All chart degrees on the OLD B_n surface

Let B_n=C[q,w,r]/(q^n r-w(w-1)), n>=2, with {q,w}=q^n.

THEOREM BM-NM. Suppose F in B_n and

    H_0(q,w)=q^n F in C[q,w]

is monic in w of degree d>=2, with H_0(0,w) squarefree. Then F has no
rational Poisson mate in C(q,w), and F(phi_n)/n has no arbitrary original
rational Jacobian mate.

Proof. The literal generic equation is H_0(q,w)-p q^n=0. On q!=0 it is
the actual generic F-fiber, hence smooth. At q=0 the squarefree hypothesis
makes EVERY point smooth, including roots not represented by an original
q=0 component of B_n. Monicity captures all finite-q places. The form

    eta=dq/H_(0,w)

is regular there: where H_(0,w)=0, use -dw/H_q. It is nonzero. In TC take
m=h=n, N=d. The inequality n<=d(n-1) holds for all n,d>=2, with equality
only for n=d=2. Thus eta has at most simple infinity poles (none when the
inequality is strict), and no rational primitive. Native transfer is the
same normalized-trace argument as in section 3d. QED.

For d=3 this includes the constant-leading cubic/simple-finite-root theorem
in research/general-pq-carry-20260911/r15/u1-gordian-synthesis/
10-cubic-native-fibre-obstruction.md. It extends its infinity proof to ALL
d>=2, without relying on a cubic discriminant identity or a degree cap.
The squarefree q=0 guard and constant leading coefficient remain explicit.
Repeated finite roots and variable leading coefficients are NOT dismissed.

## 5. Exact controls and sharp failure boundaries

(A) Equality case is not holomorphic. For n=2,M=1,F=r, the generic curve is

    q^2=u+p u^2,
    eta=du/(2q).

Its two infinity branches have q~plus/minus sqrt(p)*u. The residues of eta
are respectively -1/(2sqrt(p)) and +1/(2sqrt(p)), both nonzero. Therefore
"holomorphic for every n" would be false, while the at-most-simple-pole
argument gives the correct no-rational-mate conclusion.

(B) Degree one in q is not excluded by the exponent test. The equation

    q-u=p u^2

has H_(0,q)=1 and eta=du, with rational primitive u. Here N=1,m=2,h=2
violates m<=N(h-1). It is an exact algebraic control, not a JC2 counterexample.

(C) A smaller parameter exponent can restore a primitive. For N>=2,

    z^N-u=p u,
    du/(N z^(N-1))=dz/(p+1).

The form is exact. The parameter exponent is 1, not 2. The estimate gives
E=1-1/N and correctly does not exclude it. Do not replace the actual p*u^m
term by a scalar parameter when transferring the theorem.

(D) Variable leading coefficient creates missing finite places. In the
field C(u,q), the rational first coordinate

    F=q^2-1/u

has {F,q}=1 for {u,q}=u^2. Clearing the generic equation gives

    u^2 q^2-u-pu^2=0.

The q-leading coefficient is u^2, not a unit. On the actual u!=0 component
u=1/(q^2-p), the corresponding form is

    u^0 du/(2u^2q)=-dq,

an exact differential. At q=infinity one has u=0, so these are precisely
finite-u places missed by the nonmonic affine model. This rational pair is
NOT regular on X_n and is NOT a plane Keller example. It tests the exact
hypothesis whose loss breaks the argument.

(E) Repeated finite roots in BM-NM cannot be ignored. The existing B_3
control F=w*r, G=-q/w has bracket one rationally, while q^3F=w^2(w-1) is
monic with a repeated root at q=0. It violates the finite-place hypothesis,
not the new infinity bound. Its mate has a genuine boundary pole.

(F) Arbitrary source-monicity is not established. A general reduced
F=sum_(e<n,j<=M) b_(j,e)(u)q^e r^j has top r-coefficient
sum_e b_(M,e)(u)q^e, usually nonconstant. Dividing by it is not a legal
polynomial normalization and can create exactly the missing finite places
in (D). Neither RNS data nor finite normalization supplies a monic-r adapter.

## 6. Materially changed next construction

The intrinsic nonbirational constructor remains the target after D0/06's
pole-repair exclusion. It must now escape the ENTIRE monic-r family, not
merely raise r-degree or add more lower terms. The changed class is

    F=A(u,q)r^M+lower r-levels,

with a genuinely nonconstant top coefficient, retaining every zero of A.
At those zeros the finite-place analysis must be done before any claimed
rational-time or polynomial-mate construction. A first coordinate in
C[u,q] (r-degree zero) is another class outside MR-NM, not an asserted
survivor or a claimed construction. Existing controls still apply.

No proof of a polynomial mate or polynomial descent is supplied for the
remaining class. The exact red parent narrowed is the sufficient
D0_PSEUDOPLANE_BRACKET_ONE construction problem; BM-NM additionally narrows
POISSON_BRACKET_ONE beyond the existing cubic node. No unrestricted
A0/B0/C0/E implication is closed without its missing source adapter.

## 7. Finite Luna review contract

1. Reconstruct Lemma PO from the first coefficient outside C. Check that
   beta is FINITE, P_M is a nonzero polynomial, c is transcendental over C,
   and P_m'(c)!=0. Try roots with several tied/repeated clusters and long
   parameter-independent prefixes; no discriminant-average substitution.
2. Recompute the canonical time form and all signs in (2.1)--(2.3). Verify
   the equality case produces at most SIMPLE poles, not automatic regularity.
3. From the full normal form (3.1), rebuild (3.2), prove degree exactly nM,
   and check BOTH integrality steps capturing all finite-u places. The
   cleared plane model is often singular; use the original smooth fiber.
4. Verify normalized field-trace transfer to arbitrary native rational
   mates, without imposing polynomiality of trace.
5. Rebuild the B_n adapter including extra finite q=0 roots. Preserve the
   squarefree and constant-leading guards. Compare explicitly with the
   older cubic note and its rational repeated-root controls.
6. Replay controls (A)--(E) and sample full native polynomials for n=2,3,4,
   M=1,2,3. Such replays calibrate identities, not the quantified bound.
7. Review and record first unsupported source adapters separately. Do not
   promote all-source JC2, universal monic-key existence, or any F2/RNS
   coverage on the basis of this conditional time-form criterion.

Executed: live connector synchronization, current D0/RO and ledger reads,
and the symbolic proofs written here. No CAS, repository gate, Lean build,
or fresh independent review was executed. There are no claimed receipts.
A targeted public-source search did not establish historical novelty; the
result remains novelty-unresolved. The local series representation above
is derived from a smooth-curve uniformizer, rather than importing an
unverified specialized Puiseux or compactification theorem.
