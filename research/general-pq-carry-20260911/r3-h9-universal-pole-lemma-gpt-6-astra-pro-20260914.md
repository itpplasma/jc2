# R3-H9: a Laurent source-face lemma, and the exact adapted-cone gap

14 September 2026. GPT-6 Astra Pro. **CONDITIONAL** for universal adapted
collapse on the explicit AS(c;E_-) lemma of section 7, which remains **OPEN**.
**AUTHOR PROOF**, unreviewed, for sections 2--5. No status promotion, H5
emptiness, fully marked counterexample, or proof of unrestricted JC2 is claimed.

## Working packet

TERMINAL CLAIM: for every marked atlas corner c and coprime 1<m<n,
prove the intended adapted Laurent-root collapse, retaining every source
mark and endpoint stratum. Literal atlas z-degree and adapted transverse
degree are distinguished in section 1; they are not equivalent definitions.
ESTABLISHED: H6 sections 2--3 (marked atlas, auxiliary face equation);
U1 sections 2--4 (all high modes and rank-stratified opposite endpoint);
H5 sections 1--4 (the delivered two-face system, with its reviewed support
hypothesis); the reviewed d=4 cone proof, Opus sections 2--3, and the two
reviewed d=4 proofs of Lemma P. No collapsed endgame is used.
FIRST GAP: a marked, endpoint-safe adapted cone alternative AS(c;E_-)
beyond d=4. The starting weight cannot supply its exclusion: H6's required
auxiliary polynomial constructs a rational solution of the source equation
there. Even its first deficit-T correction is automatically soluble.
FALSIFIER: failure of complete-kernel subtraction or the radical pole bound;
a fully marked noncollapsed pair with the nonzero prescribed bracket would
refute collapse. The rational completions here are NOT such pairs.
FORBIDDEN INFERENCES: deleting negative modes; coprime (m,n) implies coprime
effective indices; positive Laurent-digit valuations; literal degree equals
adapted degree; a rational source completion descends; first-source
solubility implies the full marked system is soluble; the endgame proves
collapse; finite tests prove a universal assertion.
CHECK: `check_r3_h9_gpt_6_astra_pro.py`; direct source derivatives, complete
high/low series with independent finite-binomial oracles, the delivered
18-row H5 window, and every named hostile control. No Groebner computation.

## 0. Provenance and scope of this delivery

Read AGENTS, the shared preamble, R3-H9, target, main PLAN and branch
comparisons. Initial chris pin: c09e1f03c191df93f38511f0521f05470eaaefde.
A subsequent comparison reported main=chris at
00bccfb3d283f8450b05c0f2bdab99510fd2cc56. The packet's reviewed notes were
read on main. On resumption U3 and its Opus review are present at that pin
and were read: U3 sections 2--5 supply necessary conditions only, with the
reviewed H5 support hypothesis retained. Only these two deliverables change.

Abbreviations below denote files in this directory:
H6=`h6-uniform-coverage-astra-20260914.md`;
U1=`u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md`;
U2=`u2-universal-pole-lemma-gpt-6-astra-pro-20260914.md`;
H5=`h5-laurent-d6-gpt-6-astra-pro-20260914.md`;
Opus=`h2i-rcollapse-family-opus-20260914.md`;
Astra=`h2i-rcollapse-family-astra-20260914.md`.
Also read H3=`h3-uniform-corner-residual-opus-20260914.md` and
`../../docs/audits/b16-two-route-audit-20260914.md`, especially section 8.
The primary GGV v3 HTML, arXiv:1401.1784v3, was checked for the auxiliary
identity's provenance; no fresh audit of all GGV applicability is claimed.
The local arguments below use H6's explicit equation, not a new quotation.

Direct git cloning still fails on DNS. On resumption the authorized GitHub
connector exposes Git-object and ref writes. Delivery uses that connector,
on `worker/r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914`, based on
`chris@00bccfb3d283f8450b05c0f2bdab99510fd2cc56`, with non-force ref updates.
No repository-wide gate is claimed without a complete checkout; the packet
checker is standalone. The controller's integration gate remains required.

## 1. The marked coordinates, degree issue, and endpoint input

H6 (4)--(7) give x=z*w^(rho-1), y=w^-h and
J_(z,w)(F,G)=-h*kappa*w^(rho-h-2). Set z=u*t, w=t and write

    T=rho-h>0, W=rho*r0-h*s0,
    M=u^r0 product_i(u^h-lambda_i)^e_i,
    F=M^m*t^(mW)+lower t-powers,
    J_(u,t)(F,G)=-h*kappa*t^(T-1).                         (1)

Here r0>s0>=0; lambda_i are distinct nonzero numbers. The transformation
on original exponents is (a,b)->(a,rho*a-h*b). Its inverse requires
b=(rho*a-j)/h to be a nonnegative integer, not merely deck invariance.
All rectangles, both prescribed faces where present, and other marked
inequalities stay imposed on the entire F and G, as in H6/U1.

**Degree warning.** H6's literal map preserves the x exponent. The required
nonzero top monomial and rectangle imply deg_z F=mU, whereas

    deg_z H^m=m(r0+h sum_i e_i).

Thus the literal equality is the numerical equality U=r0+h sum_i e_i.
At the d=4 top corner it is 4m=4m, and at H5 it is 18m=18m, before using
the bracket. It is not the reviewed sheared d=4 assertion deg_r F=m.
A meaningful universal adapted assertion must supply the adapted variable,
the image ring/pole divisors, and the transported degree filtration. A
shear w->w+r takes w^-1 to (w+r)^-1, outside C[r,w,w^-1]. This is a genuine
coordinate obligation, not an identification made by this note.

**Opposite-endpoint hypothesis carried, not derived.** Work on every U1
stratum with its ACTUAL datum

    E_-=(ell=ord_t F, A_-=[t^ell]F, div_(P^1)(A_-),
         allowed lower bound for G, all negative coefficient/face marks).

For ell=-a<0 put D_-=gcd(a,{ord_xi A_-}), delta=a/D_-; U1 section 3
then supplies its complete negative projections. For ell>=0 retain U1
section 4's rank-stratified low compatibility equations, including the
source row. No hypothesis ell<0 is silently added to all corners.
The controls K1=R0+y^4, K2=R0+x*y^8, R0=x(x*y^4-1)^3, have the same
starting face but F=K_i^m has bottom t^-4m coefficients 1 and u^m:
D_-=4m and m. Therefore starting data alone cannot prescribe this divisor.
For H5 the second face DOES prescribe ell=-3m, A_-=(-4c^3)^(3m), D_-=3m;
at (2,3) the eight free negative constants of U1/H5 remain retained.

## 2. A source-weight theorem for arbitrary Laurent endpoint modes

Let K=C(u)((t^-1)). Suppose F,G in K have finite upper t-degree, with

    F=A(u)t^s+lower, A in C[u] nonconstant, s>0,
    J_(u,t)(F,G)=-c*t^(T-1)+lower, T>0, c in C*.           (2)

All exponents are integers. In the application F,G are actual finite
Laurent polynomials, but their commuting subtractions need not be.
Let Z be the monic radical of A, d=deg A, and r=deg Z.

**Theorem 1.** There is R in C[u] satisfying

    L_(s,T,A)(R):=s Z R'+(s Z'-T Z A'/A)R=c.              (3)

If r>=2, a necessary condition is

    j=T*d/s-r is an integer >=0.                         (4)

When (4) holds, existence in (3) is exactly a finite linear image test
on polynomials of degree <=j. In particular, (4) alone is not sufficient.
There is no coprimality assumption on m,n, and no digit-valuation bound.

*Proof, complete resonances.* Put g=gcd(s,{ord_xi A}), including infinity,
and choose B in C[u] with B^g=A. The full binomial series U=F^(1/g) is in
K, of degree s/g and leading coefficient B. Every integer power U^k,
including negative k, commutes with F. Set q*=T-s. If V, obtained from G
by finitely many commuting subtractions, has leading term phi(u)t^q with
q>q*, its highest possible bracket term gives

    s A phi'-q A'phi=0.                                  (5)

For nonzero rational phi, logarithmic residues imply s | q ord_xi A
at every place. Bezout with s and these orders gives (s/g)|q. Conversely
all rational solutions are phi=C B^k, k=q/(s/g): divide by B^k in (5).
Subtract the COMPLETE C U^k, including its negative tail. Its Jacobian is
zero and the upper integer degree strictly decreases. Finitely many
integers lie between the original degree and q*, so this terminates with
V of degree <=q*. Coefficient extraction at t^(T-1) gives

    s A phi'-(T-s)A'phi=c, phi=[t^q*]V in C(u).            (6)

The absent-coefficient possibility phi=0 would contradict c!=0. No
endpoint constant was set to zero; no projection was applied to U^k.

*Pole bound.* At a point where A!=0, a pole of phi leaves an uncanceled
pole of one higher order from phi' in (6). At a root of A of multiplicity
e, a pole phi~b(u-alpha)^(-k) has leading coefficient proportional to
s(e-k)-T e at order e-k-1. For k>=e this coefficient is nonzero since
T>0 and s>0, and the order is negative. Thus k<=e-1 at every such root.
It follows that R=A phi/Z has no finite poles, hence is a polynomial.
Substituting phi=ZR/A into (6) proves (3); Z A'/A is polynomial.

*Degree bound.* For nonzero R of degree j0, the coefficient at degree
j0+r-1 in (3) is lc(R)*(s(j0+r)-T d). If r>=2, that degree is positive;
a constant nonzero image requires j0=T d/s-r. Therefore (4) is necessary
and every possible solution lies in degree <=j. Substitution of a general
polynomial of that degree gives the exact finite test, with all coefficient
strata retained. For r=1 a nonresonant constant R may have constant image;
(4) is deliberately NOT asserted in that case. QED.

This proves a Laurent squarefree-face mechanism: negative endpoint modes
and nonpositive lower weights cause no failure of the complete subtraction.
For A=M^m, s=mW, the operator divided by m is

    W Z R'+(W Z'-T Z M'/M)R=c/m,                         (7)

independent of m except for the nonzero source scale.

**Corollary 2 (all squarefree-off-zero starting faces excluded).** In (1),
if M=u^r0 P(u), P(0)!=0 is squarefree and deg P=k>=1, no full pair exists.
Indeed W=T r0+h(r0-s0)>T r0. Hence the candidate degree is
T(r0+k)/W-(1+k)<1+k/r0-(1+k)<=0, strictly. Theorem 1 excludes the
nonzero source, for every m and every n. This is only a face exclusion;
it does not say that noncollapse necessarily exposes such a face.

## 3. Why the actual starting weight cannot close H9

H6 section 2 retains an auxiliary Eaux=xy*f(x^h*y^rho) satisfying
J_(x,y)(Eaux,R_source)=R_source. In spectral coordinates Eaux=a(u)t^T,
a=u*f(u^h), R_source=M t^W. The same coordinate determinant as in (1)
gives, by differentiating these two homogeneous expressions,

    W a'-T(M'/M)a=-h.                                    (8)

**Theorem 3 (automatic starting-source solubility).** For every face
satisfying H6's auxiliary equation and every m>=1,

    F0=M^m*t^(mW),
    G0=phi*t^(T-mW), phi=-kappa*a/(m M^m)                 (9)

satisfy J_(u,t)(F0,G0)=-h*kappa*t^(T-1) exactly.
Indeed the negative of the bracket coefficient is
m M^m[W phi'-(T-mW)(M'/M)phi]=h*kappa by (8).
At each zero of M, (8) forces a to vanish, since otherwise its logarithmic
term has an uncanceled simple pole. Thus Z divides a, and
R=-kappa*a/(mZ) is the polynomial solution of (7).

Consequently (3) at the prescribed starting face is ALREADY satisfied by
an input of the atlas. It cannot be the missing contradiction, even though
kappa!=0 enters it correctly. The rational pair (9) is a control, not a
marked pair: G0 generally has poles in u and forbidden t-support, and lacks
the prescribed n-face. This is not a refutation of H9 or a Keller example.
The conclusion also explains why Corollary 2 is consistent with H6's
multiplicity restrictions rather than a new classification of all corners.

## 4. Recovery of both reviewed d=4 Lemma P conclusions

For h=1,rho=4 use the AUDITED polynomial root-coordinate bridge followed
by w_old=w+r. The actual source becomes -kappa(r+w); the root A and
remainder E satisfy Opus (H1)--(H3). This adapter is an extra established
d=4 input; it is not the literal degree equality of section 1.
Opus Theorems 2.3, 3.1 expose, successively, the faces

    (a,b)     D       M(u)            prior parameters zero
    (3,2)     9       e-u^3           none
    (2,1)     5       b0*u-u^3        e
    (3,1)     6       f-u^3           e,b0.

At each nonzero-parameter branch M is squarefree and F has face M^m.
Put r=t^a,w=t^b*u. Reversing coordinates from (t,u) to (u,t), the highest
source in (2) has c=-a*kappa and T=2a+b, while s=mD. The possible degrees
in (4) are respectively -1/3, 0, and 1/2. The first and third are impossible.
In the middle case T=D, and the degree-zero operator is identically zero
because A=M^m and Z is a constant multiple of M. It cannot give c!=0.
Thus e=b0=f=0, uniformly in every m. The repaired infinity stratum of
Opus Theorem 3.1 then gives deg_r E<=m; A is linear in r and its nonzero
(-r)^m w^(3m) term gives deg_r F=m. This uses the reviewed cone proof's
coprime (m,n) hypothesis, not an effective-index substitution. It recovers
the conclusion of Astra section 3 and U2 sections 3--4 without reusing
their polynomial-digit positivity or any collapsed residue endgame.

## 5. H5 (2,3): explicit survival at the source and first lower slice

Use H5's reviewed support hypothesis (the cited Type II support with
p=4m replaced by p=6m), both faces, c*lambda*kappa!=0. In x=u*v^2,y=v^-1,

    B=u(u-lambda)^5, M=B^3, W=6, T=1,
    F=B^6*v^12+lower, ord_v F=-6,
    G has permitted rows -9..18, J_(u,v)=-kappa.

Here r=2,d=36,s=12 in Theorem 1; (4) gives j=1, not an exclusion.
Direct substitution into (8) gives

    a=-u(u-lambda)(2u-3lambda)/(9lambda^2),
    phi=kappa(2u-3lambda)/(18lambda^2*u^5*(u-lambda)^29),
    J_(u,v)(B^6*v^12,phi*v^-11)=-kappa.                  (10)

The rational G in (10) lies BELOW the permitted bottom -9 and has poles
at both roots. It is NOT admissible. However this is no contradiction
for the actual G: the complete commuting subtractions of Theorem 1 may
create lower exponents and poles even when the original G has neither.
Imposing G's original support on the subtracted remainder is invalid.

**Proposition 4 (the first deficit-T is automatically soluble).** Write
q=T-s and work modulo epsilon^2. For any C in C(u), if (6) holds, put

    F_e=A t^s+epsilon C t^(s-T),
    G_e=phi t^q+epsilon psi t^(q-T),
    psi=(q/s)*C*phi/A.                                  (11)

Then J(F_e,G_e)=J(A t^s,phi t^q) modulo epsilon^2. The coefficient of
epsilon, at exponent -1, is -s(A psi)'+q(C phi)', which vanishes by (11).
This is an exact identity for every C, not an asymptotic guess.
For H5, T=1, so this is the actual first lower slice f_11. Its prescribed
polar leading coefficient is -36c*u^34, from
v^-6(u^2 v-c)^12(u^2 v-4c)^6. Even that nonzero coefficient is compatible
with (11). Higher deficits and simultaneous marked reconstruction are NOT
proved soluble. Thus neither the first source nor this first correction
forces the Laurent root's asserted collapse.

**Integrated U3 cross-check.** U3 section 2 (5) writes the remainder as
h_11=kappa*N/(12B^6), N=2u(u-lambda)(2u-3lambda)/(3lambda^2).
This is exactly phi in (10); the coefficient of its complete root sum S
has the opposite sign. Direct differentiation checks both this identity
and the exact pole orders 5,29 with their nonzero leading coefficients.
U3 sections 3--4 prove (u-lambda)^16 | f_11; orders 16,...,28 remain open.
That necessary cut neither supplies AS nor justifies imposing the actual
G endpoint on the completely subtracted remainder.

The checker also tests the DELIVERED finite system, not just (10).
At c=lambda=1 it constructs F from the original two faces minus their
shared x^36*y^60 monomial. It computes every T_k (0<=k<=9) and N_k
(1<=k<=9) using exact value/derivative jets at u=2, independently checked
against finite binomial expansions. All lower high and negative constants
are chosen nonzero. Direct brackets vanish outside the delivered window
-7..10, but ALL 18 middle residuals are nonzero at this sample, kappa=1.
A second fixture replaces f_11 by -36u^18(u-1)^16, preserving both source
faces and support and satisfying U3's strict cut at order exactly sixteen.
The same complete endpoint replay leaves nonzero middle rows. Neither
fixture imposes U3's five periods or all remaining marks on G. These are
endpoint-elimination regressions, not a certificate or collapse verification.

## 6. U2's four obstructions, individually

Negative endpoint modes are bookkeeping for Theorem 1: the whole G enters,
with all complete commuting kernels retained. They remain a genuine global
compatibility issue for collapse; (10) displays why endpoint bounds cannot
be imposed on the subtracted remainder. E_- is carried as in section 1.

Nonpositive digit valuations genuinely defeat U2's strict lower-mode
comparison. Theorem 1 needs no digit valuation and bypasses this issue for
its local conclusion. This does NOT prove a new positive valuation bound
for the full marked problem or an adapted cone statement.

Noncoprime effective indices are handled in Theorem 1 by the actual
primitive denominator g=gcd(s,div A), not by gcd(m,n). H5 has g=6 and
effective top index 9. The exact control (z^3+c)^2,(z^3+c)^3 retains zero
negative tail although the first polynomial is not z^6. No false no-gap
lemma for indices (6,9) is used, and no mode is erased.

Literal atlas degree versus adapted collapse is a genuine geometric gap.
The exact formulas in section 1 and the compulsory negative H5 cover row
prevent identifying these degrees or repeating a polynomial shear inside
the original Laurent ring without transporting its pole divisor.

## 7. The exact conditional consumer: AS(c;E_-)

Fix the intended adapted transverse degree and leading-form threshold,
with an explicitly recorded coordinate/filtration map. For every actual
marked solution in every endpoint stratum E_- whose adapted degree exceeds
that threshold, AS(c;E_-) asserts that one can exhibit a transported exposed
weight with finite upper integer degrees, leading F=A(u)t^s (A polynomial,
s>0), and first source -c0*t^(T-1), c0!=0,T>0, such that

    c0 is NOT in L_(s,T,A)(C[u]).                         (AS)

The coordinate map must retain all marked conditions and prove the stated
support/degree facts; auxiliary subtractions must leave the complete
Jacobian unchanged. For rad-degree >=2, (4) and then the finite coefficient
map (3) specify the exact test, including all zero strata. AS is a geometric
existence lemma for a detecting weight, NOT permission to declare such a
weight exists. Theorem 1 proves AS => adapted collapse. At d=4, the reviewed
cone reduction and section 4 establish AS. At H5 and on the general atlas,
AS is unproved; section 3 proves that the unchanged starting weight cannot
be its witness. This is the precise conditional scope of the terminal claim.

## 8. Computation record

P1--P7 were recorded before the initial run; all 119 checks replayed on
resumption. P8 was recorded before adding the integrated-U3 comparison and
cut-compatible H5 fixture. Final result: 162 PASS in 3.164 s, SymPy 1.14.0.
No mathematical outcome differed from a prediction; both H5 samples have
all eighteen middle rows nonzero, strengthening the at-least-one prediction.
No random search, Groebner basis, saturation, or run over a minute was used.
These checks are regressions, not universal proofs or independent review.
The repository-wide gate is not claimed; only the worker branch is updated.

## First gap

Prove AS(c;E_-) with an actual adapted marked filtration for every corner
and every retained endpoint stratum, or replace it by a stronger mechanism
that controls the repeated faces and endpoint reconstruction. The first
unsupported transfer would be that the prescribed starting face already
has an obstructed nonzero source: (8)--(10) disprove that intermediate
assertion, and (11) removes the first deficit-T as a substitute obstruction.
No complete marked noncollapsed Keller pair has been produced. In particular
neither H5 collapse nor H5 emptiness has been established by this delivery.

## Controls

The completion control F=r^8+alpha*w has the required linear bracket with
its supplied G but fails top form/descent; the finite-row family retains
higher defects and misses a required top coefficient. Both are differentiated
in full. The n=5 witness gives J=5r^2/8, not the prescribed source. The
(32,48) control has J_11=486r^4 and J_2(0)=-1683/8; the extreme-row control
has J_2(0)=36(9tau-5), nonzero at BOTH roots of 6tau^2-5tau+324. These fail
the actual full source premise, not an invented leading-coefficient test.
Jacobian-zero compositions keep noncollapsed F and commuting modes until
c0!=0 is invoked. The repeated cubic M=-u^3 admits a rational source and
correctly escapes the squarefree obstruction. Abhyankar's pair has J=C,
not the required low-degree constant-angular source. P=x+y^16,Q=y+P^2
has J=1 but not the normalized coprime face/adapter data. Direct substitution
transports each source defect by the nonzero chart determinant, so it
cannot turn into a valid identity after a cover. K1/K2, effective (6,9),
and H5's nonzero negative endpoint are retained as in sections 1,5,6.
