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

## 14. Principal poles, the physical lattice, and the exact resonance index

All strict-gap hypotheses of 13A are retained. Put Q=B^g, d=D/g,
lambda=T-d and gamma=lambda/d>-1. In delta=tau^-a, t=tau^b*v write
B=tau^d*A(v), U=tau^lambda*N(v). Here A is polynomial of degree W/g,
with a zero at v=0 and at least one nonzero root: all face t exponents
are positive and Q is nonmonomial. The coordinate determinant is
`a*tau^(b-a-1)`. Consequently (13.6), with its exact sign, becomes

    d*A*N' - lambda*A'*N = a*C*v^p.                   (14.1)

**Theorem 14 (endpoint resonance index).** A joint first edge in the
strict-gap region necessarily satisfies

    r=denominator(gamma)>=2, r | gcd(e,W)/g.           (14.2)

In particular it is impossible when gcd(e,W)=1, or when g=gcd(e,W).
No squarefreeness, nonzero lower digit, or chosen effective mode is assumed.

Proof, finite poles. A pole of N away from A=0 has an uncanceled derivative
pole in (14.1). At a root of A of multiplicity h, a pole of N of order L
has principal coefficient `-d*(L+gamma*h)` times nonzero units. If L>=h,
then L+gamma*h>=h*(1+gamma)>0, so a nonzero pole remains, impossible.
Thus L<=h-1 at EVERY root. Local resonances with 0<L<h remain allowed.
Set Z=rad A, H=A/Z. Then H*N is polynomial and V=A*N is polynomial
divisible by Z. Equation (14.1) is equivalently

    d*V' - T*(A'/A)*V = a*C*v^p.                     (14.3)

Proof, the zero source order. Put l=ord_0 A>=1 and q=ord_0 V>=1.
The least physical monomial of B is delta^k*t^l, k>=0, so
`d=b*l-a*k<=b*l`. Hence `T*l/d>=T/b=p+1-a/b>p` since b>a.
If q<=p, the degree-(q-1) coefficient in (14.3) must vanish, forcing
q=T*l/d>p, a contradiction. If q>p+1 the source cannot occur. Therefore

    ord_0 V=p+1, (p+1)*d!=T*l.                        (14.4)

At each nonzero h-fold root of A, V has a SIMPLE zero and d!=T*h;
otherwise the left side has a zero there but the source does not.
In particular deg V>=p+2. Its infinity coefficient now forces

    deg V=T*(W/g)/d=T*W/D, an integer >=p+2.           (14.5)

Thus k_inf=deg_infinity N=gamma*(W/g) is an integer. Physical rationality
is essential: under (tau,v)->(zeta*tau,zeta^-b*v), zeta^a=1, the original
delta,t do not change. The leading angular exponent must therefore obey
`a | lambda-b*k_inf`. Since d=b*(W/g)-a*(e/g), this says gamma*(e/g)
is integral too. Consequently r divides gcd(e/g,W/g), proving the
DIVISIBILITY part of (14.2), but not yet excluding r=1.

Proof, integral resonance and no gap. If r=1, gamma is a nonnegative
integer. Subtract the unique multiple of the PHYSICAL kernel B^gamma
from U that cancels N's leading infinity term. It adds no finite pole;
the new source is still nonzero. The new infinity exponent is no longer
gamma*(W/g), so (14.1) forces it to be p+1-W/g. Reapply (14.4) to the
new V. If s is the number of distinct roots of A, then H*N is divisible
by v^p and nonzero. But the polynomial

    v^-p*(A/rad A)*N

has degree `(W/g-s)+(p+1-W/g)-p=1-s<0`, since s>=2.
This contradiction excludes r=1 and completes the proof. QED.

This is the exact Laurent replacement for the template's infinity step.
The template has endpoint valuation one, so its resonance is integral.
Here a fractional resonance with denominator dividing gcd(e,W)/g is a
real alternative; it cannot be subtracted as an integer power of B.

### 14.1. Sharpness: a genuine rational source for EVERY index r>=2

These controls are rational pairs, NOT complete marked polynomial/Laurent
pairs. They prove that merely extending the rational no-gap argument cannot
exclude all the remaining indices. For an integer r>=3 set

    H=delta^r*t-1, B=t*H^(r-1), X=delta/H,
    U=sum_(j=0)^(r-3) binom(r-3,j)*(-1)^(r-3-j)
                         *B^j*X^(r*j+1)/(r*j+1).      (14.6)

Direct differentiation gives J(B,X)=H^(r-3) and B*X^r-1=1/H.
The partial derivative of the displayed polynomial U(B,X) with respect
to X is (B*X^r-1)^(r-3). Therefore J(B,U)=1 for EVERY r>=3.
For r=2 instead put B=t*(delta^2*t-1)^3,
U=delta/(delta^2*t-1)^2; direct differentiation gives J(B,U)=1.
With weights (-1,r), in all cases wt B=r, wt U=-1, p=0,
gamma=-1/r, and gcd(e,W)=r. B is primitive because its t divisor has
multiplicity one. For r>=3, (e,W)=(r(r-1),r); for r=2 it is (6,4).
Each U has an ACTUAL pole at H=0 (order r-2 for r>=3, order 2 for r=2).
Thus no marked descent is claimed. The pole budget is attained exactly.
These uniform controls make the denominator bound sharp as a rational
source lemma. The independent checker differentiates the physical pairs.

For the H5 endpoint itself a useful additional control is
B=t*(delta^3*t-1)^5 and
U=delta*(v^2-7*v/3+14/9)/(v-1)^4, v=delta^3*t.
It has J(B,U)=14/9, gamma=-1/3, (e,W)=(15,6), and an actual fourth-order
pole. It is not a marked (3,5) solution and does not reopen closed (2,3).

## First gap

Sections 13--14 prove coupled extraction, complete correction and the exact
endpoint resonance index, not universal adapted collapse. A global adapted
detector remains missing, and the fractional-index/source-contact sectors
must be tested against the ACTUAL pair and both endpoints. The rational
sharpness controls show why an F-only or rational-source test cannot finish
that step. E_- is not falsely assigned to a subtracted remainder.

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

P29--P32: 130 additional checks PASS in 0.572 seconds in
`check_r6_h9_endpoint_index.py`, including every r=2,...,7 sharpness fixture.
The all-r proof is (14.6), not an extrapolation. No prediction changed.
Section 13 was committed as d27327fb1d14fb24daa256f94ececdca9b629e67,
reconciling main 9bb6bfc696543c6b90a19ca5d91aee8d8e787953 with two parents.
