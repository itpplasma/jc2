# R3-H9: universal local cone cuts and the surviving repeated-face obstruction

14 September 2026. GPT-6 Astra Pro. **OPEN** for universal adapted collapse;
**CONDITIONAL** on AS(c;E_-) in section 6. **AUTHOR PROOF**, unreviewed, for
the source-face theorem, the universal local cone bound, and the H5 cuts
and necessary slope classification below. No project status is promoted.

## Working packet

TERMINAL CLAIM: collapse on every marked atlas corner and every coprime
1<m<n, with an actual adapted filtration, all marks and endpoint strata.
Literal atlas degree is not substituted for adapted collapse.
ESTABLISHED: H6 sections 2--3; U1 sections 2--4; H5 sections 1--4 with its
reviewed support hypothesis; U3 sections 2--5 at necessary-condition scope;
the reviewed d=4 cone proof and both reviewed proofs of Lemma P.
FIRST GAP: the new uniform cone bound does not exclude the repeated faces
that have rational source completions. An endpoint-safe adapted cone
alternative AS(c;E_-) is still missing beyond d=4.
FALSIFIER: a failed pole/divisibility bound; an omitted first-edge slope;
a full marked noncollapsed solution with the nonzero prescribed bracket.
A homogeneous rational source completion is NOT such a solution.
FORBIDDEN INFERENCES: deleting negative modes; coprime (m,n) implies coprime
effective indices; Laurent digits have positive weight; literal degree =
adapted degree; subtracted tails inherit G's support; finite checks prove
universality; a source completion descends; using the endgame for collapse.
CHECK: `check_r3_h9_gpt_6_astra_pro.py`; predictions P1--P12 precede their
runs, independent source derivatives and series oracles, all endpoint
modes, all 18 H5 residual rows, and every named hostile control.

## 0. Provenance

Continuation of this worker's `92dc5032a4c7e12339ed42d0027a4340f0f72b6b`;
`chris` remains `00bccfb3d283f8450b05c0f2bdab99510fd2cc56` when rechecked.
Read AGENTS, preamble, R3-H9, target, PLAN and the branch comparisons.
Abbreviations name files in this directory:
H6=`h6-uniform-coverage-astra-20260914.md`;
U1=`u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md`;
U2=`u2-universal-pole-lemma-gpt-6-astra-pro-20260914.md`;
H5=`h5-laurent-d6-gpt-6-astra-pro-20260914.md`;
U3=`u3-h5-residual-23-gpt-6-astra-pro-20260914.md`;
Opus=`h2i-rcollapse-family-opus-20260914.md`;
Astra=`h2i-rcollapse-family-astra-20260914.md`.
Also read U3's integrated Opus review, H3's Opus residual note, and
`../../docs/audits/b16-two-route-audit-20260914.md` section 8. All cited
scopes are retained. No fresh GGV applicability or independent review is
claimed. DNS still prevents cloning; only these two worker files are
written through GitHub, with non-force ref updates. No repository-wide
gate is claimed without a complete checkout; the integration gate remains.

## 1. Marked coordinates and the opposite endpoint

H6 (4)--(7), followed by z=u*t,w=t, gives

    x=u*t^rho, y=t^-h, p=rho-h-1>=0, W=rho*r0-h*s0,
    M=u^r0 product_i(u^h-lambda_i)^e_i,
    F=M^m*t^(mW)+lower, J_(u,t)(F,G)=-h*kappa*t^p.        (1)

All coefficients of the ACTUAL finite Laurent F,G are polynomials in u.
The inverse exponent map requires b=(rho*a-j)/h to be a nonnegative
integer; deck invariance alone is insufficient. Every rectangle, face and
other mark of H6/U1 is retained on the entire pair.
The literal map preserves x-exponents: deg_z F=mU, whereas deg_z H^m=
m(r0+h sum e_i). Their equality is numerical. At d=4 it is 4m=4m, at
H5 18m=18m, before the bracket is used; neither is adapted r-collapse.
A shear w->w+r carries w^-1 to (w+r)^-1, with a different pole divisor.

Carry U1's ACTUAL endpoint datum E_-=(ell=ord_t F, A_-=F_ell, div A_-,
allowed bottom of G, all negative marks). For ell=-a<0 use
D_-=gcd(a,{ord_xi A_-}) and every U1 negative projection. For ell>=0
keep U1 section 4's rank strata and inhomogeneous low compatibility rows.
No uniform ell<0 hypothesis is imposed. The same d=4 starting face permits
K1=R0+y^4, K2=R0+x*y^8, R0=x(x*y^4-1)^3; for F=K_i^m the bottom
coefficients are 1,u^m at t^-4m, so D_-=4m,m. Thus the starting corner
does not determine E_-. H5's SECOND face does: ell=-3m,
A_-=(-4c^3)^(3m), D_-=3m; all eight negative constants at (2,3) remain.

## 2. Complete source-face theorem, including polynomial angular sources

**Theorem 1.** Let K=C(u)((t^-1)), and suppose

    F=A(u)t^s+lower, A in C[u] nonconstant, s>0,
    J_(u,t)(F,G)=-C(u)t^(T-1)+lower, T>0, 0!=C in C[u].  (2)

Integer t-exponents and finite upper degrees are assumed; lower degrees
need not be positive or bounded below. Put Z=monic rad(A), d=deg A,
r=deg Z. Then there is R in C[u] such that

    L(R):=s Z R'+(s Z'-T Z A'/A)R=C.                    (3)

If C is a nonzero constant and r>=2, a necessary condition is

    j=T*d/s-r in Z_{>=0}; every solution has degree j.   (4)

Thus substitution of a general polynomial of degree <=j is an exact
finite image test; the integer condition is not sufficient.

**Proof.** Put g=gcd(s,{ord_xi A}), including infinity; choose B^g=A.
The complete binomial series U=F^(1/g) belongs to K and has leading term
B*t^(s/g). Every U^k, k in Z, commutes with F. If a remainder V of G has
leading phi*t^q above q*=T-s, its top bracket must vanish:
s A phi'-q A'phi=0. Logarithmic residues give s | q ord_xi A at every
place, hence (s/g)|q by Bezout. All rational solutions are C0*B^k,
k=q/(s/g). Subtract the COMPLETE C0*U^k, including negative k and tails.
The upper integer degree decreases; finitely many subtractions reach q*.
Extracting t^(T-1) gives

    s A phi'-(T-s)A'phi=C, phi=[t^q*]V in C(u).          (5)

This retains, rather than deletes, every resonant constant. It makes no
claim that the subtracted remainder retains G's original endpoint bounds.
A pole of phi outside A=0 produces an uncanceled derivative pole in (5).
At a root of A of multiplicity e, a pole of order k>=e produces a pole
with nonzero leading factor s(e-k)-Te, since s,T>0. Therefore k<=e-1.
Consequently R=A phi/Z has no finite pole and is polynomial. Substitution
gives (3). For R of degree j0, its degree-(j0+r-1) coefficient is
lc(R)*(s(j0+r)-Td). For a constant source and r>=2 that degree is positive,
so it must vanish; this is (4). The zero-rank case of the coefficient
map is retained. For r=1, (4) is NOT asserted. QED.

For A=M^m,s=mW, (3) divided by m is
W Z R'+(W Z'-T Z M'/M)R=C/m. No gcd(m,n) or positive-digit assumption
is used. A repeated face is tested by its radical, not called squarefree.

## 3. New uniform local cone bound on the entire marked atlas

**Theorem 2.** Let F=sum_(i<=S) f_i(u)v^i and G be finite Laurent
polynomials in v with coefficients regular at u=alpha, S>0, f_S!=0,
J_(u,v)(F,G)=-c*v^p, c!=0, p>=0 integral. Write

    e=ord_alpha f_S>0, nu_i=ord_alpha f_i,
    theta=max_(i<S,f_i!=0) (e-nu_i)/(S-i),
    B0=max(1,e/S,(p+2)*e/S-1).                           (6)

An empty maximum is -infinity. Then theta<=B0, equivalently
nu_i>=e-B0(S-i) for every nonzero lower row. In (1), e/S is the
multiplicity of the chosen root of M divided by W: the bound is uniform
in m,n and applies separately on EVERY opposite-endpoint stratum.

**Proof.** Suppose theta>B0, write theta=b/a with coprime positive
integers, and substitute u=alpha+t^-a, v=t^b*z. Then

    F=A(z)t^s+lower, s=bS-ae>0, deg A=S,
    J_(z,t)(F,G)=-a*c*z^p*t^(T-1), T=(p+1)b-a>0.        (7)

Each exponent i on the face satisfies bi-a*nu_i=s>0; hence i>=1.
At least two face terms occur by the attained definition of theta.
Thus A has a zero at z=0 and at least one nonzero root, so r=deg rad A>=2.
All lower/negative rows remain in the Laurent completion; no truncation
or projected-mode claim was used. Theorem 1 gives L(R)=a*c*z^p.
Let e0=ord_0 A. Its face monomial has s=b e0-a nu_0<=b e0, so
T e0/s>=T/b=p+1-a/b>p. If R had order l<p at zero, the coefficient
at order l in L(R) would have nonzero factor s(l+1)-T e0. This is
incompatible with the source order p. Thus R=z^p R0 with R0 polynomial.
The transformed operator is

    s Z R0'+(s Z'+p*s*Z/z-T*Z*A'/A)R0=a*c.             (8)

Here Z/z is polynomial. Its top-degree coefficient forces

    deg R0=T*S/s-p-r >=0.                              (9)

But T*S/s-p=1+a*((p+1)e-S)/s<2 when
b/a>(p+2)e/S-1. This contradicts r>=2. QED.
The same proof gives the exact integer condition (9) at ANY first edge
with theta>max(1,e/S), not just a violating edge. Local regularity is
used essentially; individual rational U1 projections cannot replace G.

## 4. H5 calibration: stronger cuts and all first slopes above 5/2

Use EXACTLY H5 (1)--(4), with its reviewed p_source=4m -> 6m support
hypothesis and both prescribed faces. At (m,n)=(2,3), put delta=u-lambda,
B=u(u-lambda)^5. Then f_12=B^6, g_18=B^9, ord_v F=-6,
ord_v G=-9, J_(u,v)=-kappa, and coefficients are polynomial in u.
At u=lambda, Theorem 2 has (S,e,p)=(12,30,0) for F and (18,45,0)
for G, giving B0=4 in BOTH cases. Therefore every solution satisfies

    ord_delta f_i >= max(0,4i-18),
    ord_delta g_j >= max(0,4j-27).                       (10)

In particular f_11=u^6*delta^26*H(u), deg H=2, lc H=-36c.
Thus U3's orders 16,...,25 are excluded; only 26,27,28 remain, not a
generic nonunit-b family. The seven new F-row orders at i=5,...,11 are
2,6,10,14,18,22,26. They impose 98 independent linear conditions before
other equations: for a row u^L times a polynomial of fixed leading term,
the first k jets at lambda have a k-by-k minor lambda^(kL) on the first
k free coefficients, since det(binomial(L+j,l))_(l,j=0..k-1)=1.
Enough free coefficients exist in each H5 row. This is NOT a dimension
claim for solutions; U3's five periods and every residual row remain.

**Theorem 3 (necessary first-edge alternatives).** If theta in (6) for F
exceeds 5/2, then

    theta in {4,3,8/3,13/5}.                            (11)

At theta=4 the normalized face is exactly one of
z^8(z-beta)^4, z^10(z-beta)^2, beta!=0. At theta=8/3 and 13/5 it is,
respectively, z^6(z^3+eta)^2 and z^2(z^5+eta)^2, eta!=0.
At theta=3 retain EVERY square degree-twelve face with positive least
exponent and its exact test (3); no generic root choice is made.
These are necessary candidates, not realized marked solutions.

**Proof.** Put theta=b/a, s=12b-30a>0, T=b-a>0. Let q be the leading
weight of the ACTUAL G. Its fixed top coefficient gives q>=3s/2>0.
The leading faces A,K are polynomials divisible by z, of degrees 12
and at most 18. If s+q<T, the source has too high a weight; if s+q=T,
the leading bracket is divisible by z and cannot equal a nonzero constant.
Thus s+q>T. Its homogeneous bracket vanishes, giving s A K'-q A'K=0.
Degrees give q/s=deg K/12<=3/2, hence q=3s/2. Root multiplicities in
K^2=const*A^3 prove that A is a square. Also T<5s/2.
Theorem 1 gives ell=12T/s integral and ell>=r>=2, hence

    theta=(5ell-2)/(2ell-2), ell<30.                     (12)

All exponents of A are congruent to 12 modulo a. Its nonzero roots
therefore occur in a-orbits. Since A is square and divisible by z^2,
2a+2<=12, so a<=5, and r>=a+1. The reduced denominator in (12) is
(2ell-2)/g with g=gcd(5ell-2,2ell-2) dividing 6. For g=1,2,3,6,
the inequalities a<=5 and ell>=a+1 leave respectively no value,
ell=2,6; ell=7; ell=4,10,16. This is an exhaustive bounded arithmetic
argument, not an extrapolation from fixed samples.

The candidate data and decisions of (3) are:

    ell   theta   (s,T)   normalized nonmonomial square face A
      2       4   (18,3)  z^e0(z-beta)^(12-e0), e0=6,8,10
      4       3   (6,2)   all square faces; retain exact image test
      6    14/5   (18,9)  z^2(z^5+eta)^2: EXCLUDED
      7    11/4   (12,7)  z^4(z^4+eta)^2: EXCLUDED
     10     8/3   (6,5)   z^6(z^3+eta)^2: source-soluble
     16    13/5   (6,8)   z^2(z^5+eta)^2: source-soluble.

The lattice and square condition force the displayed shapes for a>1;
zero eta gives a monomial and is not an attained first edge. At ell=2,
r<=2 and the least exponent is at least ceil(s/b)=5; thus its square
multiplicity e0 is 6,8,10. Here R has degree zero and L(R)=
3(e0-6)beta*R: only e0=6 is excluded. At ell=6, A=Z^2 and s=2T,
so L=18 Z d/dz and the required degree-zero image is zero.
At ell=7, deg R=2 and
L(z^j)=(12j-24)z^(j+4)+(12j-16)eta*z^j. A nonzero constant source
requires R(0)!=0, but its uncancelable z^4 coefficient is -24R(0).
This excludes ell=7 and proves (11). For the two other a>1 faces,
the following R solve L(R)=1, verifying that exclusion would be false:

    ell=10: R=-1/(24eta)+z^3/(4eta^2)+3z^6/(8eta^3),
    ell=16: R=-1/(10eta)-3z^5/(10eta^2)-9z^10/(50eta^3).

Their associated G=(Z R/A)t^(T-s) are rational SOURCE completions;
they are not the prescribed high-degree G or descended marked pairs. QED.
At theta=4 the two surviving faces force ord_delta f_11=26. Order 27
therefore requires theta=3; order 28 still allows a vanishing z^11 face
coefficient, the smaller slopes in (11), or theta<=5/2.

## 5. Starting-weight survival and the reviewed d=4 instance

H6's auxiliary Eaux=xy*f(x^h y^rho) becomes a(u)t^T, T=rho-h,
a=u*f(u^h). Its defining bracket, transported by (1), is

    W a'-T(M'/M)a=-h.                                   (13)

Thus F0=M^m*t^(mW), G0=-kappa*a*t^(T-mW)/(m*M^m) have EXACT bracket
-h*kappa*t^(T-1). Equation (13) forces rad M | a, so (3) is already
soluble at EVERY prescribed starting weight. It cannot witness AS.
For H5 this is the rational coefficient
phi=kappa(2u-3lambda)/(18lambda^2*u^5*delta^29) at v^-11, equal to
U3 (5)'s remainder h_11=kappa*N/(12B^6), with the opposite sign in S.
Its pole orders are 5,29, and v^-11 is below G's allowed -9; imposing
G's endpoint on this subtracted remainder is invalid.
The first deficit-T also gives no contradiction: with q=T-s, arbitrary
C0 in C(u), and epsilon^2=0, put
F_e=A t^s+epsilon C0 t^(s-T),
G_e=phi t^q+epsilon (q/s)(C0 phi/A)t^(q-T).
Its epsilon bracket is -s(A*(q/s)C0 phi/A)'+q(C0 phi)'=0.
Higher deficits are not declared automatically soluble.

At h=1,rho=4 use the AUDITED root-coordinate bridge and w_old=w+r;
(1) alone is not that adapter. The source is -kappa(r+w). Opus sections
2--3 expose the squarefree cubics at (a,b)=(3,2),(2,1),(3,1), with
D=9,5,6 and M=e-u^3, b0*u-u^3, f-u^3, successively. In coordinates
r=t^a,w=t^b u, (2) has s=mD,T=2a+b,c=-a*kappa. Equation (4) gives
-1/3,0,1/2. The first and third are impossible; in the middle case T=D
and A=M^m, so constants map to zero. Consequently e=b0=f=0 for EVERY m.
Opus's repaired infinity stratum then gives deg_r E<=m, and the retained
(-r)^m w^(3m) term proves deg_r F=m. This consumes exactly the reviewed
cone hypotheses, including coprime (m,n), and recovers both reviewed
Lemma P conclusions without using the collapsed endgame.

## 6. Four obstructions and the exact remaining conditional consumer

Negative endpoint modes are bookkeeping in Theorems 1--2: actual G and
complete kernels enter, including every negative mode. They remain a
genuine global compatibility issue for adapted collapse. E_- is carried,
not derived from an insufficient starting label.
Nonpositive digit valuations genuinely defeat U2's old separation step;
Theorems 1--2 need no positivity of individual digits. Regularity of the
ACTUAL coefficient functions is used and follows from marked descent.
Noncoprime effective indices are handled by g=gcd(s,div A), not gcd(m,n).
The effective (6,9) control (z^3+c)^2,(z^3+c)^3 remains nonmonomial with
zero tail. No false coprime no-gap assertion is used.
Literal degree versus adapted degree remains geometric: section 1 names
the exact inequivalence, and a new adapter must track its pole divisors.

Fix an explicitly recorded adapted coordinate/filtration and threshold.
AS(c;E_-) says that EVERY noncollapsed marked solution on that endpoint
stratum exposes a transported weight satisfying (2), for which the
actual C is NOT in L(C[u]). Its map must prove the stated regularity,
finite upper degrees and source, and retain all marks. Theorem 1 proves
AS => adapted collapse. The reviewed d=4 cone argument supplies AS there.
Theorem 2 is now a universal partial cone construction, with the sharper
H5 alternatives in section 4; it does NOT establish AS. Starting weights
and the explicit soluble repeated faces cannot simply be called witnesses.

## 7. Computation record

Final validation: 298 PASS in 8.089 s, SymPy 1.14.0.
The previous 162 checks are retained. P9--P12 were written before their new
runs. Direct homogeneous brackets independently build the source matrices;
integer support points independently enumerate all possible H5 first edges.
All local cuts have source-defined jet minors. Two additional H5 fixtures
preserve both original faces, every F cut (10), f_11=-36u^8*delta^26,
and respectively the allowed faces z^8(z-9)^4 and z^10(z-18)^2.
All endpoint modes are replayed; their outside rows vanish, while all 18
middle rows fail at u=2,kappa=1. They impose neither the five periods nor
all remaining G marks, and are not solutions. No computation proves the
universal assertions; the proofs are above. The full gate is not claimed.
Initial probe harness repair: an expected zero matrix made max(empty)
raise; the explicit zero-rank case was added before the successful replay.
An exploratory slope list omitted the radical filter; the final independent
enumeration includes it. No mathematical prediction was contradicted.

## First gap

Prove AS(c;E_-) or an endpoint-compatible replacement, not just the local
cut (6). At H5 the repeated source-soluble faces in (11), the theta<=5/2
strata, and complete two-endpoint/marked reconstruction still require a
new argument. The order-sixteen cut is no longer the frontier of this
AUTHOR PROOF: (10) forces order at least twenty-six. But neither H5
collapse nor H5 emptiness nor universal H9 collapse is established.

## Controls

Completion F=r^8+alpha*w has the linear source but fails top/descent;
the finite-row family misses a top coefficient and retains later defects.
The n=5 witness gives J=5r^2/8. The (32,48) control gives J_11=486r^4,
J_2(0)=-1683/8; the extreme-row defect 36(9tau-5) survives BOTH roots
of 6tau^2-5tau+324. Full derivatives, not selected rows, are replayed.
Compositions retain noncollapsed F and kernels until kappa!=0 is used.
The full two-face H5 composition R^2+1,R^3 has f_11=-36u^19*delta^15
and J=0: it correctly violates (10) when the nonzero source is removed.
Repeated M=-u^3 has a rational source and is not falsely excluded.
Abhyankar's pair has J=C, not the required constant-angular source;
P=x+y^16,Q=y+P^2 has J=1 but lacks the normalized face/adapter data.
An injective chart transports each defect by its nonzero determinant.
K1/K2, the effective-index control and the compulsory H5 negative cover
row remain. The new local theorem requires regular ACTUAL coefficients;
rational completions in section 4 intentionally fail that hypothesis.

## 8. R4 route (b): complete classification of the surviving H5 source face

AUTHOR PROOF, unreviewed. Hypotheses: Theorem 1 with constant nonzero C;
for the H5 specialization, exactly the two-face marked support of H5 and
R3-H5 sections 1--4, including its proved single edge (12,30)->(2,0).
No AS hypothesis, opposite-endpoint construction, or collapsed endgame is
used. Read the H9 Opus review first (blob 67157492b3cac0498da3811acb48032be13cf0e6).
Its first gap is not repaired by merely reapplying the first source test.
This continuation starts from b52b54da6fc582ce795b9b64d5e041a06ef83ffe and
preserves all earlier bytes. R3-H5 means
`r3-h5-decide-23-gpt-6-astra-pro-20260914.md`, blob
7da54680d9f9670d499adde5b4cecadc74d7afa6. All its support hypotheses remain.

**Theorem 4 (uniform source-residue classification).** In Theorem 1 let
C be constant and A have at least two distinct roots. Put V=A*phi=Z*R.
Then V is squarefree, every root of A is a root of V, and
N=deg V=T*deg(A)/s is an integer >=2. Normalize V to be monic, rescaling
C to c0!=0. Label ALL its distinct roots beta_1,...,beta_N, including
roots not in A; put e_i=ord_(beta_i)(A)>=0 and w_i=s-T*e_i. Then

    w_i!=0,  sum_i w_i beta_i^j=0 (0<=j<=N-2),
    sum_i w_i beta_i^(N-1)=c0,   sum_i e_i=deg A.          (14)

Conversely (14), with distinct beta_i, integer e_i>=0, and c0!=0,
constructs the entire solution: V=product(z-beta_i),
A=a0*product(z-beta_i)^e_i (a0!=0), phi=V/A. Thus unused roots and
all zero multiplicities are part of the classification, not discarded.
Proof: Theorem 1 gives polynomial V divisible by rad A and
s*V'-T*(A'/A)*V=C. At any multiple zero of V both terms vanish,
including at a zero of A, contradicting C!=0. At a root beta_i the
constant equation is (s-T*e_i)V'(beta_i)=C. The infinity comparison gives
N=T*deg(A)/s. For monic V, partial fractions of c0/V give residues
c0/V'(beta_i)=w_i; expansion at infinity proves (14). Conversely the
moments make sum_i w_i/(z-beta_i) have numerator the constant c0 over
V: its degree is at most N-1 and its first N Laurent coefficients are
fixed by (14). Multiplication by V proves the ODE. This proves all
quantifiers without enumerating degrees. QED.

**Corollary 4.1 (exact H5 list).** Write the single-edge F face as
lambda^6*h(z)^2, h monic of degree six, ord_0 h=1. Apart from a nonzero
scale h(z)=beta^6*h_type(z/beta), the following table is exhaustive.
R_type is monic; k_type is the nonzero constant
6*R_type'-4*(h_type'/h_type)*R_type.

    type h_type                         R_type                         k_type
    I    z(z-1)^5                       z(z-1)(z^2-7z/3+14/9)          -28/9
    II   z(z-1)^4(z-b)                  z(z-1)(z-b)(z-(5-b)/3)        -5(b+1)/3
    III  z(z-1)^3(z-3)^2                z(z-1)(z-2)(z-3)              -12
    IV   z(z-1)^3(z^2-3z+3)             z(z-1)(z^2-3z+3)               -6

For II retain BOTH roots of 2b^2-5b+5=0. Proof: apply Theorem 4 with
s=6,T=2,A=h^2,N=4. The multiplicities of h at the four R roots are
(1;e1,e2,e3), with e1+e2+e3=5, including zeros. Up to permutation the
last three are (5,0,0),(4,1,0),(3,2,0),(3,1,1),(2,2,1).
The weights are 6-4e. Put the highest-multiplicity nonzero root at 1.
For I the other roots have sum 7/3 and product 14/9. For II, labeling
b the other h root and d the unused R root, the first two moments give
d=(5-b)/3 and 2b^2-5b+5=0. For III they give the unused root d=1 or 2;
d=1 is a collision, hence d=2 and the double h root is 3. For IV the
other roots have sum 3 and product 3. In the last partition put the
double roots at a,b and the remaining simple root at d. The moments give
d=a+b and 4ab=0, contradicting distinct nonzero roots. Every displayed
R is squarefree and every source is nonzero; substitution proves
sufficiency for the SOURCE EQUATION, not for the marked Keller system.
Their h5 coefficients are -5,-(4+b),-9,-6, all nonzero, recovering the
order-27 necessity without assuming a single repeated-root orbit. QED.

The actual leading jets now obey, for j=2,...,12,
[delta^(3j-6)]f_j=lambda^6*[z^j]h^2, and the analogous G jets come
from lambda^9*h^3. In R3-H5 (14), h5=(B0-36c*lambda)/2. Thus the scale
beta is fixed by this coefficient in each of the four types; beta=0
is excluded by the nonzero source, not by a generic-coefficient choice.
The angular source remainder has exact pole order 2e-1 at every e-fold
h root, since V has simple zeros. These are the poles a lift must cancel.

### R4 checkpoint A: first gap and controls

The classification is complete, but all four types really pass the source
ODE; none is an H5 solution. The next obligation is polynomial lifting of
these faces with the complete resonant remainder and all original marks.
It is not AS renamed. No adapted-collapse or terminal status is promoted.
P13 predicted this exact list, its fifth-partition collision and both
quadratic roots before computation. Direct brackets and independent
weighted moments agree; no mathematical prediction changed. The original
298 checks and hostile controls are preserved and rerun. K1/K2 are not
identified, negative kernels are not removed, and the squarefree assertion
concerns V, NOT h. The zero-source compositions do not satisfy C!=0;
Abhyankar's variable source does not meet Theorem 4's constant-source
hypothesis. The old (6,9) noncoprime control remains valid.
