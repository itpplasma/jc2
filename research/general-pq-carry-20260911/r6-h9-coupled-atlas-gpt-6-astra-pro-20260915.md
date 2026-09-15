# R3-H9 continuation: coupled Laurent cuts and the endpoint resonance index

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF** for the lemmas below;
**OPEN** for universal adapted collapse. Hypotheses throughout: the COMPLETE
marked pair of H6 section 3, its nonzero prescribed bracket, both top forms,
1<m<n coprime, and the ACTUAL opposite-endpoint record E_- of U1 sections
3--4. No endpoint type is inferred from the starting face. Every zero row,
negative mode, face scalar and marked descent constraint is retained.

This file continues sections 9--12 under review without overwriting their
recovered text. Section numbers begin at 13 for append-only integration.
Base: main e9be8323ed3bb67fe252d08ab8d52ccb5c43e3a8. No change to main/max,
PLAN, graph, or another worker's files. The fixed H5 (2,3) case stays closed.

## Working packet

TERMINAL CLAIM: endpoint-compatible adapted collapse at every marked corner.
ESTABLISHED: H6 section 3 (literal image and determinant); U1 sections 1--4
(all high/low modes and endpoint strata); the reviewed alpha1 weighted-lattice
proof, sections 2--6, as a template, not as an unproved Laurent extension.
FIRST GAP: a global adapted detector is not supplied by the local cuts;
nonintegral physical infinity resonances must not be removed as kernels.
FALSIFIER: a rational physical source completion violating a proved index
bound, a missing joint-support face, or an endpoint mode lost in correction.
FORBIDDEN: F-only detection; gcd(m,n)=1 implies a primitive effective root;
negative-mode deletion; A-adic positivity without proof; rational correction
inherits the marked endpoint; raw atlas degree equals adapted degree.
CHECK: check_r6_h9_coupled_atlas.py, definitions-based derivatives and support
oracles, under 60 seconds. Finite tests are regressions, not universal proofs.

## 13. Coupled first faces and finite source correction

### 13.1. Exact coordinates, endpoint data, and replacement for the digits

Write the H6 atlas as x=z*w^(rho-1), y=w^(-h), and then z=u*t, w=t.
Direct differentiation, including the intermediate determinant t, gives

    x=u*t^rho, y=t^-h, J_(u,t)(F,G)=-C*t^p,
    C=h*kappa!=0, p=rho-h-1>=0,
    F=M(u)^m*t^(mW)+lower, G=M(u)^n*t^(nW)+lower.       (13.1)

Here W=rho*r0-h*s0>0 and M=u^r0*product(u^h-lambda_i)^e_i.
Nonzero target scalars are normalized with the corresponding change of C.
An actual monomial u^i*t^j requires (rho*i-j)/h to be a NONNEGATIVE
integer and must satisfy every transported rectangle/face inequality.
All coefficients of the finite Laurent pair are therefore polynomial in u.
Carry E_-=(ell=ord_t F, A_-=[t^ell]F, div A_-, the permitted bottom of G,
and every negative mark). For ell<0 use U1's D_-=gcd(-ell,div A_-);
for ell>=0 keep its constant/nonconstant and inhomogeneous rank strata.
None of the following subtracted remainders is assigned this record.

U1 section 2 already proves the complete high-row form with denominator
m*gcd(W,div M), not necessarily m. Its proof does not require positive
A-adic digit valuations. For the exposed weight we replace the approximate-
root digits by a COMPLETE auxiliary scaling in 13.3. Its positive scaling
deficits are proved there, rather than borrowed from the polynomial chart.

### 13.2. The joint cut, exact weight gap, and common root

Fix a root alpha of M of multiplicity e>0, set delta=u-alpha, and put
nu_i=ord_delta f_i, eta_j=ord_delta g_j. Zero coefficients have order infinity.
Define the attained joint slope, using ALL nonzero rows below the top,

    theta=max{(m*e-nu_i)/(m*W-i), (n*e-eta_j)/(n*W-j)}. (13.2)

An empty set has maximum -infinity. Suppose theta=b/a>max(1,e/W),
a,b positive coprime. Give delta weight -a and t weight b, and set

    D=b*W-a*e>0, T=(p+1)*b-a>0, Delta=(m+n)*D-T.       (13.3)

**Lemma 13A.** The actual two weights are mD,nD. Delta<0 is impossible.
If Delta>0 the faces are H=Q^m,K=Q^n, where Q is a polynomial of weight D,
its unique highest t monomial is a nonzero multiple of delta^e*t^W,
and Q is nonmonomial. Both faces, not just F's, enter this assertion.

Proof. Inequality (13.2) bounds every monomial's weight by mD or nD,
and the two top-row leading delta terms attain those bounds. At least one
lower row attains equality. A positive-weight monomial has positive
integer t exponent, because its delta exponent is nonnegative. The full
bracket has possible weight at most (m+n)D+a-b, while its nonzero source
has weight bp; this proves Delta>=0. With strict inequality, J(H,K)=0.
The weighted Euler identities then imply H^n/K^m is constant. Unique
factorization and gcd(m,n)=1 give H=Q^m,K=Q^n, with scalar branches fixed
by the two common top coefficients. Degrees in t give deg_t Q=W and
its leading coefficient delta^e times a scalar. The attained lower face
term makes Q nonmonomial. No constant from a lower mode was discarded. QED.

At Delta=0 retain J(H,K)=-C*t^p instead of asserting commutation. In angular
coordinates delta=tau^-a, t=tau^b*v both faces are divisible by v. Therefore
Delta=0 is IMPOSSIBLE when p=0: their angular bracket is divisible by v,
whereas the source is constant. For p=1 it is a genuine alternative. Its
least angular exponents must both be 1; their physical delta orders are
(b-mD)/a,(b-nD)/a, nonnegative integers with sum 1. Since m<n they are
1,0, respectively. Thus b=nD, a=(n-m)D and primitivity gives

    p=1, Delta=0 ==> D=1, (a,b)=(n-m,n).               (13.4)

This is a contact alternative, NOT an exclusion of H10's local families.
For other p retain the entire inhomogeneous face equation.

### 13.3. The correct rational kernel and finite correction

**Lemma 13B.** Under Lemma 13A's strict gap write Q=B^g, where g is the
gcd of ALL prime multiplicities of Q in C[delta,t]. Then g divides both
e and W, B has positive integral weight d=D/g and gcd(div B)=1. For a
nonzero rational homogeneous R of weight q,

    J(B,R)=0 ==> q=k*d and R=constant*B^k, k in Z.     (13.5)

Indeed B may be scaled to have Q=B^g; it is homogeneous because the
connected scaling action fixes every prime factor of Q up to a scalar.
Its top monomial proves g|e,W. Weighted Euler plus J(B,R)=0 gives
`d*B*dR=q*R*dB`, so R^d/B^q is constant. Taking EVERY prime valuation and
using their gcd one proves d|q. Division by B^(q/d) proves (13.5), also
for q=0 or negative q. Coprimality of m,n was used to obtain Q, not to
claim g=1. A primitive B can commute with B^3 without being an integer
power of B^3. This is precisely the effective-index obstruction. QED.

**Lemma 13C.** There is a rational homogeneous U of weight lambda=T-d with

    J(B,U)=-C*t^p.                                    (13.6)

Proof. Introduce a separate formal parameter xi, not the atlas coordinate z:
F_xi=F(xi^-a*delta,xi^b*t), likewise G_xi. Their leading terms are
xi^(mD)*B^(mg), xi^(nD)*B^(ng), and their full bracket is -C*xi^T*t^p.
In C(delta,t)((xi^-1)) define

    S=xi^d*B*(F_xi/(xi^(mD)*B^(mg)))^(1/(mg)).

The factor in parentheses is 1+O(xi^-1). Every coefficient of every
integer power S^k, k positive, zero or negative, is a finite binomial sum.
This follows from strictly positive INTEGER xi deficits. No assertion
about the sign of t exponents or the old A-adic digit valuations enters.
Every coefficient of xi^q is rational homogeneous of weight q, and
J(F_xi,S^k)=0 as a COMPLETE formal identity.

Start E=G_xi and q_*=T-mD. If its leading exponent q exceeds q_*, the
source forces J(B^(mg),[xi^q]E)=0. By (13.5) q=kd and the leading term is
eta*B^k. Subtract the complete eta*S^k and keep eta in the recorded finite
sum. The largest integer exponent strictly decreases, so at most nD-q_*
subtractions reach the threshold. Falling below it, or E=0, contradicts
the nonzero source at exponent T. At the threshold its coefficient R
satisfies J(B^(mg),R)=-C*t^p. Put U=mg*B^(mg-1)*R to obtain (13.6).
This proves the finite correction with every negative/constant kernel.
It is a necessary identity in a rational field, NOT a new marked pair,
polynomial target operation, or assertion about the bottom of R. QED.

## First gap

Section 13 supplies the coupled local face and complete correction, not
universal adapted collapse. A global endpoint-safe adapted detector and the
physical infinity analysis are still required. The opposite endpoint is
carried explicitly but is not falsely imposed on the rational remainder.

## Controls and execution record

P24--P28 predicted the direct determinants, joint (3,5) face, primitive
kernels, finite source correction and all hostile defects before execution.
77 checks PASS in 1.748 seconds. The initial harness used an invalid keyword
form of SymPy subs; corrected to its positional form before successful replay.
No mathematical prediction changed. The 309-check R4 suffix was separately
reconstructed and committed as plaintext (45e8c1eeb8cc6bc0474f3f2cc5bd6e84fdf74d27),
not claimed byte-identical to the corrupted upload. The original checker
and staged note are not overwritten. No repository-wide gate is claimed.

Completion/finite-row controls miss required tops or keep later defects;
the n=5 witness and (32,48) and extreme-row pairs retain their non-Keller
sources (both quadratic roots checked). Compositions have C=0. Abhyankar
has variable angular source. Automorphisms have different prescribed tops.
K1/K2 have different actual bottom divisors; the fixed H5 negative cover
coefficient survives. The d4 literal/adapted degree distinction is checked.
The tests are necessary-scope controls, not proofs that all marked systems
are empty and not new runs of the closed H5 residual computation.
