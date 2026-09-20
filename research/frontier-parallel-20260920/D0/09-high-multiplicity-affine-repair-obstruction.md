# D0-09: high multiplicities do not repair the affine constructor

2026-09-20. AUTHOR-PROOF; fresh independent Luna review required.
Author: GPT-6 Astra Pro, assigned D0 frontier continuation.
Novelty: NOVELTY-UNRESOLVED; no historical priority claim.
No polynomial Keller counterexample or unrestricted JC2 proof.

Pre-write main: 59d34294525e6227eb14ff95422c38a0f28646d1.
The comparison from 91662c538a062a749747aa0a548cb24d7e459967 contains D0/08
and concurrent A0/05 and E-SPECIAL/06 additions. No dependency in this
packet changed. The other-lane additions are not invoked as theorems.
This file is confined to research/frontier-parallel-20260920/D0/.

## Contract: a materially changed construction

D0/08 excludes moderate multiplicities of nonconstant leading coefficients.
Here the leading coefficient A(u) may have ARBITRARILY HIGH multiplicity.
The construction preserves original polynomiality by the exact cancellation

    A(u)r + (A(u)-A(0))/u = A(u)q^n/u^2 - A(0)/u.      (1)

The quotient on the left is a polynomial because its numerator has zero
constant term. The rational expression on the right is field bookkeeping
only, never a replacement for the literal polynomial on the left.

We try to correct this base by an arbitrary polynomial B(u)q. The result
is a uniform failure theorem, not a bounded support search. It also gives
an all-degree exclusion of EVERY F=A(u)r+C(u) in the maximal native ring.

SOURCE:

    R_n=C[u,q,r]/(q^n-u-u^2r), n>=2,
    {u,q}=u^2, {u,r}=nq^(n-1), {q,r}=1+2ur.

Inputs are this exact presentation and D0/04's native decoder and trace
adapter. The new proofs below are independent of the parameter-onset lemma,
the reflection-odd B_n packet, and any A0/B0/C0/E theorem.

## 1. No rational mate for the high-multiplicity base

THEOREM A. For EVERY polynomial A in C[u] with A_0=A(0)!=0, put

    F_0=A(u)r+(A(u)-A_0)/u.                            (2)

Then {F_0,G}=kappa!=0 has no solution G in Frac(R_n). There is no bound on
deg A, its number of roots, or their multiplicities. The corresponding
original polynomial P=F_0(phi_n)/n has no rational Jacobian mate in C(x,y).

### 1a. The actual cyclic generic fiber and time form

Put p=F_0, transcendental over C. On the actual generic fiber,

    q^n=R(u):=u(A_0+pu)/A(u),
    eta=du/(n A(u)q^(n-1)).                            (3)

The extension C(p)(u,q)/C(p)(u) has degree exactly n: R has valuation one
at u=0, so Z^n-R is Eisenstein there. The same argument holds after any
algebraic extension of the constant field. The generic fiber is therefore
geometrically integral. The n deck automorphisms are q->epsilon q.

A rational bracket mate would make eta exact, by dG=-kappa eta at fixed
F_0. Under the deck group eta has character epsilon, since
 epsilon^(-(n-1))=epsilon. Project a putative rational primitive to that
character. It must have the form q H(u,p), with H in C(p)(u). Dividing its
derivative by q gives the exact necessary equation

    n H' + (1/u + p/(A_0+pu) - A'/A) H
        = 1/[u(A_0+pu)].                              (4)

Here prime means differentiation in u with p fixed. All three logarithmic
terms and the actual factor pu are retained. No formal approximation is
being called a rational primitive.

### 1b. Any rational H would be polynomial in u

At u=0 or u=-A_0/p the logarithmic coefficient in (4) has residue +1.
These are distinct and are not roots of A over C(p). A pole of H of order
k>=1 would give a leading coefficient -nk+1, which is nonzero for n>=2;
the resulting pole has order k+1>=2, whereas the right side has only a
simple pole. This is impossible.

At a root alpha of A of multiplicity s_alpha, the logarithmic residue is
-s_alpha, so a pole of H of order k would have leading coefficient
-nk-s_alpha!=0. The right side is regular there, another contradiction.
A pole at any other finite u-value is likewise impossible because its
derivative gives the unique highest pole. Hence H lies in C(p)[u].

The simple-pole coefficient at zero gives

    H(0,p)=1/A_0.                                     (5)

At each root alpha of A, regularity of H in (4) gives H(alpha,p)=0.
If A is nonconstant, d=deg_u H is therefore at least one. At infinity the
logarithmic coefficient is (2-deg A)/u+O(u^(-2)), and the right side is
u^(-2)/p+O(u^(-3)). Its highest-degree comparison forces

    deg A = n d + 2.                                  (6)

If A is constant, the leading coefficient nd+2 can never vanish for any
nonzero polynomial H, already contradicting (4). Thus only the nonconstant
case needs the next step.

### 1c. Specialization p=0 is proved legal, not assumed

Clear (4) by its stated denominators:

    n u(A_0+pu)A H'
    +[(A_0+2pu)A-u(A_0+pu)A']H = A.                   (7)

Suppose some coefficient of H, a polynomial in u over C(p), had a pole at
p=0. Its leading negative-p Laurent coefficient H_-k(u) would be a nonzero
polynomial satisfying the homogeneous specialization

    n u A H_-k' + (A-uA')H_-k = 0.                    (8)

If t=ord_(u=0) H_-k>=0, the leading coefficient on the left of (8) is
A_0(nt+1) times the nonzero leading coefficient of H_-k. It cannot vanish.
Thus (8) has no nonzero polynomial solution, and H has NO p=0 coefficient
pole. Specialization in (7) is now justified.

Let H_0(u)=H(u,0). It satisfies H_0(0)=1/A_0 and vanishes at every root of
A. Thus d_0=deg H_0>=1. Equation (4) specialized at p=0 is

    n H_0' + (1/u-A'/A)H_0 = 1/(A_0 u).               (9)

At infinity its highest coefficient forces

    deg A = n d_0 + 1.                                (10)

Equations (6) and (10) imply n(d_0-d)=1, impossible for n>=2. This excludes
H and proves that eta is not exact. Theorem A follows.

This is a parameter-specialization obstruction to a supplied rational
primitive. It does not assume smoothness of the p=0 fiber or exchange a
formal generic solution with a polynomial solution. The no-pole argument
(8) is exactly the source of the legal specialization.

### 1d. Transfer to arbitrary native rational mates

Under phi_n, L=C(x,y) is a finite separable degree-n extension of
K=phi_n^*Frac(R_n). The derivation J(F_0(phi_n)/n,-) restricts to X_(F_0).
If a rational native Q were a mate, (1/n)Tr_(L/K)(Q) would be a rational
surface mate, because finite separable field trace commutes with derivations.
This contradicts the result just proved. Polynomiality of the trace is
neither assumed nor needed.

## 2. Every scalar affine-r first coordinate is excluded

THEOREM AC. For ALL A,C in C[u], the polynomial

    F=A(u)r+C(u) in R_n                               (11)

has no polynomial Poisson mate with nonzero constant bracket. Its native
pullback has no arbitrary original polynomial Jacobian mate. There is no
degree restriction on A,C or on the mate.

Proof. If A(0)=0, then dF vanishes along L=V(u,q): the tangent relation of
X_n at that line gives du=0 because n>=2, while F_r=A(0)=0. This is an
actual critical locus, including the case A=0.

Suppose A_0=A(0)!=0. On u!=0, use r=(q^n-u)/u^2. At q=0,

    F_q=0,
    F_u=[A-uA'+u^2 C']/u^2.                           (12)

Let L_C=A-uA'+u^2 C'. It has constant term A_0. If L_C is nonconstant,
it has a nonzero complex root alpha. The actual surface point

    (u,q,r)=(alpha,0,-1/alpha)

is critical by (12). It lifts to the original plane via
x^n=alpha, D=0, y=-1/alpha. Thus every native polynomial mate is excluded,
not only mates descending from R_n.

If L_C is constant, it equals A_0 and differentiation gives

    C=(A-A_0)/u+c,  c in C.

Theorem A applies; adding c does not change a bracket. This proves AC.
The rational-mate conclusion is asserted only in this last branch. A
critical point alone need not exclude a rational mate with a pole there.

CONTROL. If every root of A is multiple, F_0 in (2) has NO critical point
anywhere on X_n. Indeed on u!=0,A!=0, F_q=0 forces q=0 and then
F_u=A_0/u^2!=0. At a root alpha of A, multiplicity at least two gives
F_u=A_0/alpha^2!=0. Along L one has dF_0=A_0 dr!=0. Constant A is included.
If A has a simple root alpha, a critical point instead occurs with
q^n=-A_0/A'(alpha). Consequently the critical-free branch of Theorem A is
genuine and cannot be replaced by an assertion that all such F have a
critical point. Native phi_n is etale, so these supply native submersion
controls with no rational mate.

## 3. Arbitrary polynomial q-linear repairs when A has at most n roots

THEOREM AQ. Let A_0=A(0)!=0, and assume A has at most n DISTINCT roots,
with arbitrary positive multiplicities and no degree bound. For every
nonzero B in C[u], the literal polynomial

    F_B=A(u)r+(A(u)-A_0)/u+B(u)q                       (13)

has an actual critical point with u A(u)!=0. Therefore it has no regular
surface mate, and its native pullback has no arbitrary polynomial mate.
Together with Theorem A, (13) is excluded for EVERY B, including B=0.

The degree of B is unrestricted. This is not a low-order perturbation
argument, a finite cap, or a claim that the first coefficient of B is
nonzero. Zeros and all multiplicities of B are retained.

### 3a. Exact critical eliminant with all divided factors named

Write

    A(u)=a_s prod_(i=1)^k (u-alpha_i)^(s_i),
    D(u)=prod_(i=1)^k (u-alpha_i),
    L_A(u)=D(u) A'(u)/A(u)
          =sum_i s_i D(u)/(u-alpha_i).                 (14)

Thus D is monic and squarefree; D=1 and L_A=0 if A is constant. Every
alpha_i is nonzero. Define the following POLYNOMIALS:

    W=n u D B'+(2D-u L_A)B,
    Z=n u A B'-u A' B+2 A B=(A/D)W,
    c_0=(-1)^(n-1) n^n A_0^(n-1),
    E=c_0 A D^(n-1)+B u^(n+1) W^(n-1).                (15)

If B=b_j u^j+... at u=0, j>=0, then

    W=D(0)(nj+2)b_j u^j+...,

so W is not the zero polynomial. Also

    E(0)=c_0 A_0 D(0)^(n-1)!=0.                       (16)

On uA!=0, direct differentiation of the field expression (1)+Bq gives

    F_q=n A q^(n-1)/u^2+B,
    F_u= q Z/(n u A)+A_0/u^2  whenever F_q=0.          (17)

A root u_* of E with u_* A(u_*)!=0 automatically has B(u_*)W(u_*)!=0,
because the first term of E is then nonzero. Define

    q_*=-n A(u_*) A_0/[u_* Z(u_*)],
    r_*=(q_*^n-u_*)/u_*^2.                            (18)

Every denominator in (18) is now proved nonzero. Multiplying F_q=0 after
this substitution by u^(n+1) Z^(n-1) gives

    c_0 A^n+B u^(n+1)Z^(n-1)=0,

which is (A/D)^(n-1)E=0. Thus E=0 implies F_q=0, while the chosen q_*
makes the second equation of (17) vanish. The point (18) is an ACTUAL
critical point, not a projected root with an unverified lifting condition.

### 3b. Such an off-boundary root always exists when k<=n

Suppose, for contradiction, that all zeros of the nonzero polynomial E
lie among alpha_1,...,alpha_k. This includes the possibility of no zeros.
Then

    E=c prod_i (u-alpha_i)^(t_i),  t_i>=0.

Put Q=c_0 A D^(n-1). By (15), E-Q is divisible by u^(n+1), and Q(0)!=0.
Thus E/Q=1+O(u^(n+1)) at zero. Its logarithmic derivative is

    sum_i [t_i-(s_i+n-1)]/(u-alpha_i)=O(u^n).

Equating its first n Taylor coefficients yields the EXACT moment system

    sum_i [t_i-(s_i+n-1)] alpha_i^(-j)=0,
                   j=1,...,n.                        (19)

When k<=n the first k rows form an invertible Vandermonde matrix, since
all alpha_i are distinct and nonzero. Therefore t_i=s_i+n-1 for all i.
The value at zero then implies E=Q identically, contradicting

    E-Q=B u^(n+1)W^(n-1)!=0.

For k=0 the same conclusion follows directly: E could have no roots only
if constant, hence equal to the constant Q, again impossible. This proves
that E has a root away from the roots of A. Equation (16) makes that root
nonzero. Section 3a reconstructs its critical point and proves AQ.

### 3c. Native collision route really fails in the original ring

For u_* from section 3b choose any x_* with x_*^n=u_*. Put

    D_*=q_*/x_*,  y_*=(D_*-1)/u_*.

All coordinates are finite, and phi_n(x_*,y_*)=(u_*,q_*,r_*). The native
Jacobian J(u,q)=n u^2 is nonzero there. Thus d(F_B(phi_n)/n)=0. Its
Jacobian with ANY original polynomial Q is zero at this point. No field
trace or descended-mate assumption is used in this critical-point branch.

## 4. Single-factor certificate and rational coefficient data

For a in C*, s>=1, take A=(u-a)^s. Then A_0=(-a)^s and the exact quotient
in the literal first coordinate is

    (A-A_0)/u=sum_(j=1)^s binom(s,j)(-a)^(s-j)u^(j-1).

The eliminant (15) becomes

    W=n u(u-a)B'-[(s-2)u+2a]B,
    E=c_0(u-a)^(s+n-1)+B u^(n+1)W^(n-1).              (20)

It has a root outside {0,a} for EVERY nonzero polynomial B, irrespective
of its degree and zeros. For a and coefficients of B rational, (20) is a
literal rational-coefficient algebraic certificate. Exact algebraic roots
of E, followed by (18), certify the critical point; no numerical root is
used or needed. Taking s>n puts this family beyond D0/08's scalar-leading
multiplicity threshold, yet (20) still excludes every such repair.

At B=0 and s>=2 the polynomial is a critical-free control, excluded instead
by the rational-time contradiction (6),(10). This distinction is essential.

## 5. The precise remaining boundary and a changed next constructor

For k>n, equation (19) no longer forces every exponent difference to vanish.
This is an actual limitation of the proof, not a reason to assert that E
can have all its zeros on A. The residual necessary condition for a
critical-free candidate (13) is that its ACTUAL orders

    delta_i=ord_(u=alpha_i) E-(s_i+n-1)

are not all zero and satisfy every moment in (19). The same E from (15)
must realize them; arbitrary integers solving the moments are not a
polynomial construction or a mate.

A mandatory control for this boundary is k=n+1, with alpha_i all (n+1)-st
roots of a nonzero number and equal nonzero delta_i. Then all n displayed
moments vanish. It refutes an unqualified Vandermonde conclusion beyond
k<=n, but does NOT construct A,B giving those actual delta_i.

The materially changed next family is therefore A with at least n+1
separate roots, coupled nonmonomial B and/or higher q-level repairs, or a
genuinely q-dependent top coefficient with excessive finite multiplicity.
One must retain the complete critical eliminant and rational-time equation.
Increasing the degree or multiplicity of a SINGLE leading root, or merely
increasing deg B in (20), cannot help: those entire families are excluded.

Theorems AC and AQ narrow D0_PSEUDOPLANE_BRACKET_ONE at AUTHOR-PROOF scope.
They do not remove the arbitrary normal-form constructor, do not establish
arbitrary RNS coverage, and do not remove any universal A0/B0/C0/E parent.

## 6. Independent Luna obligations and execution boundary

1. Rebuild the generic fiber (3) from the literal polynomial (2), including
   its Eisenstein degree and character projection. Check the sign of eta
   and all factors in (4),(7); a rational mate with any nonzero constant
   rescales to the same exactness question.
2. Check every finite pole stratum for H, then the proof that p=0 has no
   coefficient poles. Independently derive both degree congruences and
   retain the constant-A case. No singular-fiber smoothness is assumed.
3. Reconstruct the critical-point/submersion dichotomy for (11) from native
   differentiation, especially u=q=0 and the repeated-root base controls.
4. Derive (15)--(18) independently from F_B, not only from the projected
   eliminant. Keep A/D, u, B, W and Z nonvanishing conditions explicit.
5. Check all n moment equations and the Vandermonde argument, including
   k=0, repeated A roots, B(0)=0, and the k=n+1 roots-of-unity control.
6. Replay rational-coefficient samples with n=2,3 and arbitrarily specified
   high s, including B vanishing at 0 and a. The proof has no degree cap;
   these would be calibrations, not its logical basis.

Executed: live GitHub synchronization and the written exact proofs. No CAS,
repository gate, Lean build, numerical root finder, or fresh review ran.
No receipts are invented. All new mathematics remains AUTHOR-PROOF and
novelty-unresolved. Integration outside this directory is proposed only.
