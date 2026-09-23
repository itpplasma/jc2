# Row 8c: pole-to-total-degree transfer excludes the first nonquadratic AM-stuck family

23 September 2026. **AUTHOR-PROOF; fresh independent review required.**
Initial dossier: main@c2defdd1fc577e92ab70a1f9e5265fe0cca2394b.
Pre-publication refresh: main@0660817f77c50ea3dbf20cdd39398bc5d64024c3;
the intervening commit adds only the R6 a17 README, not a changed dependency.
Owner/mechanism: connector; actual polynomial degree transfer, not a cubic-fibre recursion.
Carrier: the same original plane S=C[f,u], R=C[P,Q] inside S.
Scope: exact original-plane bb2 chart; no universal production of this chart.
Consumer: FA/13 row 8c(b), notably p_N=38, z=(1,6,1) and its higher-u-degree siblings.
No authoritative graph status is changed. This is not unrestricted JC2.

## 1. A degree-transfer lemma, including arbitrary lawful beta

Suppose S0 is a nonzero polynomial in C[f,u], r=deg_u S0, and beta in C[f]
has degree at most four (including beta=0). In the actual E1 chart put

    f=z^(-1),  u=z^3 lambda-z^5 beta(z^(-1)).                 (1)

Assume its Laurent expansion has no power of z below -a, where a>=0.
Then, in the GLOBAL polynomial coordinates (f,u),

    deg S0 <= a+4r.                                        (2)

Proof. In the Laurent ring C[f,f^(-1),lambda] write

    T(f,lambda)=S0(f,f^(-3)lambda-f^(-5)beta(f))
               = sum_(j=0)^r b_j(f) lambda^j.

Since lambda is transcendental on E1, the assumed pole bound says that
each Laurent polynomial b_j has largest f exponent at most a. No cancellation
between different lambda powers can alter this conclusion. Substituting back,

    S0(f,u)=sum b_j(f) (f^3 u+f^(-2)beta(f))^j.              (3)

Give a Laurent monomial f^i u^k total weight i+k, allowing negative i.
Then b_j has weight at most a, f^3u has weight four, and f^(-2)beta
has weight at most two. Every summand in (3) therefore has weight at most
a+4j<=a+4r. Cancellations cannot create a term of greater weight.
Because S0 is polynomial, this Laurent weight bound is its ordinary total
polynomial degree bound. This proves (2). In particular no false raw E1
ray for u is used. The bound is sharp at beta=0, S0=f^(a+3r)u^r.

Lawful normalization: for y'=c f^5u+beta(f), c!=0, scaling u and subtracting
the polynomial quotient of beta by f^5 give (1) with deg beta<5. These are
polynomial automorphisms of the SAME source. The degree in (2) is measured
AFTER this normalization; it is not identified with degrees in an earlier
source coordinate system. The E1 valuation is transported with the chart.

## 2. The classical gcd bound gives a one-output degree threshold of 32

Import H16: every noninvertible complex plane Keller pair (F,G) satisfies

    gcd(deg F,deg G)>=16.

This is Heitmann's 1990 bound, with an independent proof in Guccione,
Guccione and Valqui, arXiv:1401.1784v3, Corollary 6.6 (printed pp.34-35),
where B is defined on printed p.2 as the minimum over ALL counterexamples.
The primary PDF's definition, statement, and surrounding argument were read;
pp.1,2,34 were also visually checked. No minimality of our pair is assumed.
The older repository receipt is research/r18-literature-constraints/
02-heitmann-corner-and-kaliman.md, section 1. Its corrigendum caveat is retained:
we use the gcd bound, not Heitmann's corrected exact-differential theorem.

**Lemma.** If (F,G) is a plane Keller pair and deg F<32, it is invertible.
There is NO bound on deg G.

Proof. Otherwise put m=deg F. For m<16, H16 is already impossible.
For 16<=m<32 every proper divisor of m is at most 15; hence H16 forces
m to divide n=deg G. The homogeneous leading forms H=F_m, K=G_n satisfy
J(H,K)=0 since m+n-2>0. Euler's identities yield

    n K dH = m H dK,

so K^m/H^n is constant. If n=km, this gives K=c H^k for c in C*.
Replace G by G-cF^k. Its degree strictly decreases; its Jacobian with F
and the literal ring C[F,G] are unchanged. It is again a noninvertible
Keller pair, so H16 again forces its degree to be a positive multiple of m.
A strictly decreasing sequence of positive multiples of m cannot continue.
Equivalently, choose a mate of least degree in G+C[F] and obtain an immediate
contradiction. A constant mate is impossible because the Jacobian is nonzero.
This proves the lemma. All target shears used here have polynomial inverses.

## 3. Actual marked-source consequences

For a noninvertible pair in the chart (1) with E1 pole p1=2, (2) and the
lemma imply

    deg_u P>=8.                                           (4)

Thus the entire deg_u P<=7 sector is impossible, not merely the cubic
checkpoint. This holds for arbitrary lawful beta and arbitrary mate degree.
It needs no N-leading proper-power assumption and no new fibre ODE theorem.

For the reviewed bb2 twig, let m0=ord_M P>=0 and z_i>=0 be the complete
horizontal-zero intersection counts, including corner defects. Its equations are

    p2=2+m0+z1=deg_u P,
    pN=6+7m0+7z1+4z2+z3.

Consequently

    deg_u P <= floor((pN+8)/7),
    deg P <= 2+4 floor((pN+8)/7).                         (5)

Every such source with pN<=47 is excluded: its P degree is at most 30.
In particular pN=38 gives deg_u P<=6 and deg P<=26. This excludes ALL
pN=38 realizations satisfying this actual chart/twig contract, including
z=(1,6,1), (2,4,2), (3,2,3), (4,0,4), not just the known quadratic sibling.
The stated z list is the m0=0, root m=u family; (5) does not require m0=0.
At pN=48, this bound allows degree 34, so it supplies no exclusion there.
For Q, q1=3 gives analogously deg Q<=3+4 floor((qN+12)/7); qN<=43 is excluded.

## 4. Applicability, controls, checks, and handoff

The input is C[f,u] equal to the original whole source polynomial ring,
NOT a Laurent chart, cyclic extension, partial open, formal neighborhood,
or new plane carrying different functions. A hypothetical counterexample
remains noninvertible after the lawful source normalization above. H16 is
applied only to the resulting ordinary polynomial pair with constant Jacobian.
The intermediate Laurent ring in (3) is used solely to calculate its degree.
No inverse theorem is applied to a nonconstant-Jacobian chart map.

Dependency scope: row8c-e1-face-low/proof.md sections 1-2 and its Luna review
supply (1) and the E2 degree identity; bb4-r8c-am-reduction-twig and the
row8c-am-stuck-quadratic-low packet supply the twig equations. This proof
states these inputs explicitly, so its implication remains checkable without
promoting their applicability to all residual row-8c sources.

A direct exact-rational kernel oracle on generic source polynomials passed
40 cases (a=2,3; r=1..5; beta=0,f^2,f^4,f+2f^3-3f^4). It imposed the
negative-z coefficient equations from (1), not the claimed degree inequality,
and verified that all coefficients above the bound vanish on the kernel.
Positive controls F=f+u^2, G=u+F^n for n=2,17,61 retain J=1 under the
leading-degree shear; this guards against introducing a mate-degree bound.
These checks are diagnostic only; the proofs above establish all degrees.
No fresh independent review was performed by this author.

The C3 control has neither a two-variable Keller pair nor H16; the J=0
AM-stuck source model fails the Keller hypothesis; a rational mate on a
punctured plane fails S=C[f,u]. None contradicts this implication.

Review request: reconstruct (2), the fixed-F descent from H16, the normalized
GLOBAL-source coordinate assertion, and (5). If passed, remove the pN=38
family from the CHART-SCOPED residual queue and replace it by (4)-(5).
Universal chart production, higher pole ranges, all other row-8c leaves,
R6/R7 and unrestricted JC2 remain OPEN. No novelty claim is made for H16 or
its elementary degree-descent corollary; the contribution is their exact
marked-source adapter.
