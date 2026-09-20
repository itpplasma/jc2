# D0 checkpoint 3: rational time and a genuinely changed constructor

2026-09-20. AUTHOR-PROOF / explicit failed constructions; fresh Luna review
pending. Novelty unresolved. No polynomial Keller counterexample is produced.
Latest live read before this packet: 9bb084063710bc6f58dba2f2850232ec18a80c4b.
Comparison with 52a8ef04c880e50d637ef9ae34dcad4b21f93bf3 retains the D0/02
commit and concurrent A/B/C/E work. The new dicritical-terminality control
190 was read; no compactification terminality assumption is used here.

## 1. Extension of U4, with the overlap explicitly credited

The existing r16-u4-weighted-jung-20260916/01-negative-end-reciprocal-
obstruction.md already proves the n=2, POLYNOMIAL-mate endpoint argument,
the two-root reciprocal lemma, and the polynomial endpoint certificate.
The statement below extends that argument to every n>=2 and to ARBITRARY
RATIONAL mates. It does not claim the existing n=2 argument as new.

THEOREM RT. Let F=sum_(i=-a)^b q^i f_i(w) in B_n, a>=1, with
H=f_(-a)!=0. If G in C(q,w) satisfies {F,G}=kappa!=0, then

    omega=dw/zeta^(n-1),   zeta^a=H,

is exact in the actual algebraic function field E=C(w,zeta). The degree of
E/C(w) is not assumed to be a. Arbitrary intervening and positive layers
of F are retained.

Proof. Set F=t^(-a) and solve q=t*zeta*h with h(0,w)=1. The cleared equation
is

    h^(-a)+sum_(i>-a) t^(a+i) zeta^i h^i f_i=1.

Its h derivative at t=0,h=1 is -a, so coefficient recursion uniquely produces
h in E[[t]]. A nonzero polynomial in q with coefficients in E has a nonzero
lowest t term after this substitution; hence every rational function in q,w
has a well-defined Laurent expansion in E((t)), bounded below. This is the
step extending the old polynomial-mate argument to rational G.

Differentiation at fixed t, equivalently fixed F, gives the EXACT identity

    partial_w Ghat = kappa/(q^n F_q)
      =-(kappa/a) zeta^(1-n) t^(a+1-n)+O(t^(a+2-n)).     (1)

The coefficient of t^(a+1-n) in Ghat is an element of E whose derivative is
-(kappa/a)zeta^(1-n). This proves RT. No formal coordinate is asserted to be
an original polynomial coordinate, and no converse from a finite jet is used.

## 2. A polynomial certificate, and a uniform forbidden stratum

Exactness of omega in E is equivalent to existence of a polynomial A(w)
satisfying

    a H A'-(n-1)H' A=a H.                              (2)

To prove the nontrivial direction, average an algebraic primitive over the
actual cyclic group E/C(w), projecting to the character of zeta^(1-n).
Its component has the form A(w)/zeta^(n-1), initially with A in C(w).
Differentiating gives (2). At a finite pole of A of order k, and a root of
H of multiplicity m>=0, the leading multiplier on the left is
-ak-(n-1)m, which is nonzero and occurs at a lower order than the right.
Thus A has no finite poles and is polynomial. Conversely, (2) directly
gives the primitive A/zeta^(n-1).

At every root alpha of H of multiplicity m, A has a simple zero and

    a!=(n-1)m,   A'(alpha)=a/(a-(n-1)m).                (3)

Any zero of A away from H is simple with derivative 1. Because H has at
least the two roots 0,1, deg A>=2. Leading-degree comparison in (2) gives

    a deg A=(n-1)deg H.                               (4)

These are necessary conditions for a rational mate, not a sufficiency claim
for the entire F. Equation (2) can hold on root curves of positive genus;
no genus-zero conclusion is drawn.

COROLLARY. If H^(n-1) is an a-th power in C[w], then F has no rational
mate. In particular this excludes every depth a dividing n-1, uniformly
in all higher layers.

Indeed write H^(n-1)=R^a. Then zeta^(n-1) is a nonzero constant multiple of
R, and R has at least two distinct roots. Tracing a primitive from E to
C(w) would give a rational primitive of 1/R. Such a primitive is impossible:
a simple root of R gives a nonzero residue; if every root has multiplicity
m_i>=2, a primitive would have finite poles of total order M-s, but after
subtracting its finite value at infinity it would have a zero of order M-1.
Here M=deg R and s>=2 is the number of distinct roots. The zero order exceeds
the degree M-s of that rational function. This is the existing U4 reciprocal
lemma, reused with its full two-root hypothesis.

Controls: dw/w^m has a rational primitive when m>=2, so one root is not
enough. In B_2, F=w^2 r and G=-q/w^2 have bracket 1 rationally; in B_3,
F=wr and G=-q/w do too. These have genuine poles and do NOT contradict
(2)--(4). For the latter, H=w^2(w-1), a=3,n=3 and A=3w(w-1) solve (2).
The simple-bottom POLYNOMIAL descent of D0/02 must not be misreported as a
no-rational-mate theorem.

## 3. Correct native rational transfer

Let L=C(x,y)=C(q,D), K=C(q,D^n), D=1+x^n y. The extension L/K has degree n.
For P=F(phi_n)/n, the derivation J_xy(P,-) restricts to {F,-} on K by the
exact decoder chain rule. If ANY Q in L satisfied J(P,Q)=1, then

    G=(1/n)Tr_(L/K)(Q)

would satisfy {F,G}=1 in K. To justify commutation, extend the derivation
uniquely across the separable algebraic field extension, and compute the
trace as the sum over the n substitutions D->epsilon D; each commutes with
that unique extension. Consequently every no-rational-mate case from RT
excludes all native rational mates, including polynomial ones not descending
from B_n. No polynomiality of the trace is claimed: the explicit y trace
in D0/02 is a countercontrol to that stronger assertion.

## 4. Why killing all critical points is still insufficient

For arbitrary n>=2 and odd m>=3 put h=(m-1)/2 and

    C_m(w)=2m sum_(j=0)^h binom(h,j)(-1)^(h-j)
                         w^(h+j+1)/(h+j+1),
    F_m=q^(-1)T^m+C_m(w)+q
       =q^(nm-1)r^m+C_m(w)+q.                          (5)

All coefficients are rational. This is a control of the critical-point
method, NOT a new viable search family: depth 1 was already excluded in
B_2 by U4 and is excluded for rational mates at every n by RT.

Nevertheless F_m has NO critical point anywhere on B_n. On q!=0 a critical
point would satisfy q^2=T^m and (T^m)'+q C_m'=0. T cannot vanish. Squaring
would give

    ((T^m)')^2-T^m(C_m')^2
       =m^2 T^(2m-2)((2w-1)^2-4T)
       =m^2 T^(2m-2)!=0,

a contradiction. On q=0, the differential of the last expression in (5) is
dq: nm-1>=2, while dw=0 on the tangent space. Thus F_m is a submersion.
The decoder is etale everywhere: use J(q,w)=nq^n on q!=0, and
J(q,r)=n(2w-1)!=0 when q=0. Therefore F_m(phi_n)/n is a literal polynomial
submersion on A^2, but it has no rational Jacobian mate by RT.

This separates the two obstructions exactly. The m=1 case is not claimed;
for n=2 it has exceptional boundary behavior.

## 5. Actual next construction: asymmetric layers with a compatible bottom

To escape the balanced family, retain TWO negative layers. For every
b>=2 and lambda,mu in C* try

    F=q^8 r^6+lambda r+mu q^b
     =q^(-4)T^6+lambda q^(-2)T+mu q^b       in B_2.     (6)

This has weights -4,-2,b. It is not in D0/02's balanced family. Its minimum
depth 4 and leading coefficient T^6 pass the existing exact endpoint test:
on zeta^2=T^3,

    d[-2T(2w-1)/zeta]=dw/zeta.

Moreover along both q=0 boundary components dF has the nonzero coefficient
lambda dr. Thus the simplest boundary-critical test does NOT reject it.
This is not a claim that it passes every repository filter or shear-orbit
test. It is a source-polynomial construction, not a row-system survivor.

Its exact unavoidable defect is found on the reflection curve w=1/2.
There r=-1/(4q^2) and the restriction of F is

    rho(q)=q^(-4)/4096-lambda q^(-2)/4+mu q^b.

Every nonzero root of the explicit polynomial

    1024 b mu q^(b+4)+512 lambda q^2-1=0               (7)

is a genuine Hamiltonian critical point of F on that curve. Such a root
exists for all allowed b,lambda,mu: the polynomial is nonconstant and its
constant term is -1, so none of its roots is zero. Setting w=1/2 and
r=-1/(4q^2) reconstructs the point exactly. All n=2 native lifts exist,
so (6) has no arbitrary native polynomial mate after decoding.

The all-support mechanism is broader: if A(q,r) is ANY polynomial and

    rho(q)=A(q,-1/(4q^n))

has at least one positive and one negative Laurent exponent, then A has a
critical point on w=1/2 in B_n. Indeed in the q,w chart its w derivative
vanishes there, while its q derivative is rho'. Removing the lowest power
from q*rho' gives a nonconstant polynomial with nonzero constant term.
This is a uniform reflection-curve obstruction, not an expanded support cap.
It excludes regular mates, not rational mates with a pole at that point.

## 6. A changed repair and the first honest remaining gap

A reflection-odd term removes the entire observable used in (7). Put

    F_sigma=q^8r^6+lambda r+mu q^b+sigma(2w-1),
    b>=2, lambda*mu*sigma!=0.                           (8)

At w=1/2 its derivative with respect to w at fixed q is 2sigma, so the old
critical points genuinely disappear. This is not an invertible target
change or a claim that all critical points disappear.

The complete critical-point equations with q!=0 are exactly

    b mu q^(b+4)=4T^6+2lambda T q^2,
    (4T+1)(6T^5+lambda q^2)^2=4sigma^2 q^8.             (9)

Any solution has T!=0 and 6T^5+lambda q^2!=0. Thus there are no hidden
forbidden divisions in reconstructing

    z=-2sigma q^4/(6T^5+lambda q^2),
    w=(z+1)/2, r=T/q^2.

Conversely these formulas reconstruct a critical point from every solution
of (9) with q!=0. No assertion is made here that (9) is empty for any
parameter choice. Establishing or excluding that emptiness is the first
remaining construction test; even emptiness would not produce a mate.

For an actual mate G=sum q^j g_j(w), every g_j must satisfy the literal
membership T^max(0,ceil(-j/2)) | g_j and only finitely many g_j may be
nonzero. With H=T^6, L=lambda T and C=sigma(2w-1), the FULL row at weight ell
is

    -4H g'_(ell+3)-(ell+3)H' g_(ell+3)
    -2L g'_(ell+1)-(ell+1)L' g_(ell+1)
    -2sigma(ell-1)g_(ell-1)
    +b mu g'_(ell-b-1) = kappa [ell=0].                 (10)

Missing indices mean zero. This retains all cross-rows and all endpoint
conditions. A finite truncation of (10) is not an exact candidate. The
literal native polynomial is obtained by the finite decoder substitution
in (8), with division only by the scalar 2.

## 7. Finite Luna obligations and receipts boundary

Reconstruct (1) for rational, not merely Laurent polynomial G, and for root
extensions of smaller degree. Check the character projection, (2)--(4),
all root resonances and both rational controls. Verify native trace
commutation without assuming trace regularity. Independently check (5)'s
submersion statement including q=0. Derive (7) from direct native
differentiation for sample b, but keep the displayed all-b proof as the
certificate. Rebuild both directions of (9), then (10), including sigma=0
as a mandatory negative control. Review excluded shear orbits before
spending resources on (8).

Executed here: symbolic reasoning on paper and live GitHub operations.
NOT executed: CAS, gate, Lean, numerical roots, independent review. There
are no new execution receipts. These are author proofs and exactly stated
construction defects; unrestricted POISSON_BRACKET_ONE and JC2 remain open.
