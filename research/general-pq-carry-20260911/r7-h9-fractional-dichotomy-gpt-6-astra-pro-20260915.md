# R7-4: the all-normal resonance dichotomy and the limit of cyclic absorption

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF**, unreviewed, for the
lemmas and rational controls below; **OPEN** for universal H9 and R7-4.
This continues the contact checkpoint 4a616368 without changing it.
All assertions concern an explicitly given local weight, not literal atlas
degree or an unconstructed adapted filtration. No H5 family is removed.

## Working packet

TERMINAL CLAIM: exclude the nonprimitive strict-gap and source-contact
exits of an ACTUAL marked pair at every corner, with its actual U1 E_-.
ESTABLISHED: the literal H6/U1 coordinates, both top forms, and coprime
1<m<n. The complete source correction is reproved below, rather than
assuming a pending review covers an enlarged range of slopes.
FIRST GAP: fractional rational sources exist; the complete marked pair,
not just its rational source correction, must provide an obstruction.
FALSIFIER: a missing zero-root resonance, or an integral source solution
outside the exceptional stratum; a rational fractional kernel in the
primitive physical field; failure of an all-parameter control identity.
FORBIDDEN: algebraic correction descends; averaging preserves the removed
principal part; a commuting subtraction inherits G's opposite endpoint;
positive local weight implies positive old approximate-root digits.
CHECK: check_r7_h9_fractional.py; physical derivatives, companion-matrix
trace and independent polynomial source-image matrices, under 60 seconds.

Input provenance: r6-h9-coupled-atlas-gpt-6-astra-pro-20260915.md sections
13--14, worker/r3-h9-universal-pole-lemma-gpt-6-astra-pro-20260914,
blob 706cda06e8f11f48e4e610f7cc8935bd79159630; alpha1-r-collapse-weighted-
lattice-20260914.md section 6; U1 sections 1--4. The R6 primitive theorem
has slope b>a. The extension below retains a new exception when b<=a;
it does NOT refute the theorem at its stated scope. The current main
comparison adds no H9 review since this worker's initial read.
T9's growing powers, both roots and both mu_3 strata remain untouched.
No fixed-degree computation or rational source control is promoted to B16.

## 1. Complete correction at every positive normal

In C[[delta]]((t^-1)) take the COMPLETE pair, upper degrees mW,nW and
common top coefficient root of order E, with source c(delta)t^p plus
lower t powers, p>=0, c(0)!=0. The source coefficients are regular.
At a JOINT common face use wt(delta,t)=(-a,b), a,b>0 coprime, and put

    D=bW-aE>0, T=(p+1)b-a>0, (m+n)D>T.

The actual faces are Q^m,Q^n after nonzero scalar normalization; Q is
nonmonomial polynomial, deg_t Q=W, with highest term delta^E*t^W.
This follows from the zero top bracket and weighted Euler identities:
H^n/K^m is constant, and unique factorization with gcd(m,n)=1 extracts Q.
Write Q=B^g, where g=gcd(all prime multiplicities of Q). Then B is
primitive, g|E,W, and its positive integer weight is d=D/g.

**Lemma 1.** There is a PHYSICAL rational homogeneous U in C(delta,t),
weight lambda=T-d, with J(B,U)=c(0)t^p.

*Proof.* Introduce xi and substitute delta->xi^-a*delta,t->xi^b*t in
F,G. The Jacobian in delta,t equals xi^(b-a) times the pulled-back
source, hence has leading xi exponent T. Every fixed xi coefficient
in the complete expansions has only finitely many original monomials:
i<=mW and bi-ak fixed, k>=0, bounds i below and k above.
The leading term of F_xi is xi^(mD)B^(mg). Define the COMPLETE root
S=xi^d B*(F_xi/(xi^(mD)B^(mg)))^(1/(mg)). Its normalized factor is
1+O(xi^-1). Integer powers S^j for ALL integers j have locally finite
binomial coefficients, each physical rational and homogeneous.

If a rational homogeneous R of integer weight q commutes with B,
weighted Euler implies d*B*dR=q*R*dB. Thus R^d/B^q is constant.
All prime valuations and gcd(div B)=1 imply d|q. Dividing by B^(q/d)
proves R=eta B^(q/d), including q=0 and negative q.
Starting with G_xi, subtract the corresponding COMPLETE eta*S^(q/d)
whenever its top exponent q exceeds T-mD. The largest integer exponent
strictly decreases; the process is finite. A zero remainder or a top
below T-mD cannot supply the prescribed nonzero source. At that exact
exponent a coefficient R satisfies J(B^(mg),R)=c(0)t^p.
Set U=mg*B^(mg-1)*R. QED.

The signs below are absorbed into a nonzero scalar C. Subtractions are
necessary identities in a rational field, never target automorphisms,
never a replacement of the actual marked G, and never a proof of descent.
Carry E_- for the original pair throughout, not for the new remainder.

## 2. The all-normal alternative: zero-root resonance OR fractional index

Set delta=tau^-a,t=tau^b*v and write B=tau^d A(v), U=tau^lambda N(v).
Here A is polynomial, L=deg A=W/g, l=ord_0 A>=1, and A has a nonzero
root. Direct differentiation and the determinant a*tau^(b-a-1) give

    d*A*N'-lambda*A'*N = C*v^p, C!=0.

At a root of A of multiplicity e, a pole of N of order k>=e would have
nonzero principal coefficient -d*(k+gamma*e), gamma=lambda/d>-1.
There are no poles off A=0. Thus V=A*N is polynomial, divisible by rad A,
and satisfies

    d*V'-T*(A'/A)*V=C*v^p.                              (8)

At every NONZERO root of A, V has a simple zero and d!=T*e. This follows
by comparing local orders with the nonzero right side there. At zero,
if q=ord_0 V, the first coefficient in (8) has factor d*q-T*l.

**Theorem 2.** Every such strict-gap face satisfies at least one of:

    (Z) T*l/d is an integer in {1,...,p};
    (F) r=denominator(gamma)>=2 and r | gcd(E,W)/g.        (9)

In all cases the source-order resonance T*l=(p+1)*d is impossible.

*Proof.* If q<=p, (8) forces q=T*l/d, giving (Z). If q>p+1, the left
side has too high an order to supply the source. If T*l=(p+1)d,
q<=p is impossible and q=p+1 also cancels the source, proving exclusion.

Suppose (Z) fails. Then q=p+1, and a nonzero root of A gives deg V>=p+2.
Its leading coefficient in (8) must cancel, so

    deg V=T*L/d,       deg_infinity N=gamma*L.             (10)

The physical substitution is invariant under (tau,v)->(zeta*tau,
zeta^-b*v), zeta^a=1. Thus its leading exponent k=gamma*L is an integer
and (lambda-b*k)/a is an integer. Since d=bL-aE/g, the latter is
-gamma*E/g. Hence the denominator r divides gcd(E,W)/g.
If r=1, gamma>-1 makes gamma a nonnegative integer. Subtract the unique
multiple of B^gamma from U cancelling its top infinity coefficient.
The resulting V still solves (8), is polynomial, and is divisible by
rad A. The same order argument gives degree at least p+2, so its degree
must again equal T*L/d; but precisely that coefficient was cancelled.
Contradiction. This proves (F). QED.

For b>a, the least physical monomial of B gives d<=b*l, so
T*l/d>=T/b=p+1-a/b>p. Thus (Z) is absent and the theorem recovers R6's
index result. For unit and smaller slopes it must NOT be discarded.

**Exact boundary control.** With B=t*(delta*t-1)^2 and
U=1/(delta*t-1), direct differentiation gives J(B,U)=t. Here a=b=1,
(W,E,d,T,p)=(3,2,1,1,1), A=v(v-1)^2, and T*l/d=1. The primitive
integral-resonance case really exists at this rational-source scope.
It is not a complete marked pair or a counterexample to the b>a theorem.

U2 accounting: O1 complete lower modes are retained; O2 positive deficits
refer ONLY to xi, not approximate-root digits; O3 the precise g and the
extra zero-root resonance are kept; O4 the coordinate determinant and
physical exponent lattice are explicit, with no raw-degree substitution.

## 3. Fractional absorption cannot be repaired by taking a cyclic trace

**Lemma 3.** Let K=C(delta,t), B primitive, and gamma=c/r in lowest
terms, r>=2. Then B^gamma is not in K. In L=K(B^(1/r)) it has trace zero.
Consequently the normalized trace of U-eta*B^gamma, U in K, eta in C,
is U: cyclic averaging restores the original principal part.

*Proof.* If B^gamma were rational, every prime valuation c*ord(B)/r
would be integral. Bezout with gcd(div B)=1 contradicts r>=2.
Put z=B^(1/r). If its minimal polynomial had degree e<r, its roots
would be e of the elements zeta*z. The constant coefficient would give
z^e times a complex root of unity in K, forcing r|e by the same valuation
argument. Thus [L:K]=r. All substitutions z->zeta*z are automorphisms;
they give trace(z^c)=z^c sum_(zeta^r=1)zeta^c=0. Trace fixes K after
normalization, proving the assertion. QED.

This is an obstruction to the PROPOSED absorption mechanism, not to
existence of the original marked pair. It does not exclude a different
argument using both endpoint windows. Standard Kummer background was
checked against Stacks Project, tag 09I6; the required argument is fully
proved above and uses no extra geometric hypothesis.

## 4. Rational sharpness for EVERY source order and fractional index

**Theorem 4.** For every r>=2 and p>=0 there is a primitive physical
polynomial B and a physical rational U of weights r and rp-1 under
wt(delta,t)=(-1,r), such that

    J(B,U)=t^p, gamma=p-1/r, gcd(E,W)=r.                 (11)

The correction has an actual pole off the source divisor. These are
rational-source controls only, not descended solutions of H9.

For r>=3 put

    H=delta^r*t-1, B=t*H^(r-1), X=delta/H,
    L0=(r-1)*p+r-3,
    U=B^p sum_(j=0)^L0 binom(L0,j)(-1)^(L0-j)
                           *B^j*X^(r*j+1)/(r*j+1).      (12)

Direct derivatives give J(B,X)=H^(r-3), and B*X^r-1=1/H.
Treating B,X as coordinates for this calculation,
U_X=B^p(BX^r-1)^L0. Therefore
J(B,U)=B^p H^(-L0+r-3)=B^p H^(-(r-1)p)=t^p.
The t factor of B has multiplicity one, so B is primitive;
(E,W)=(r(r-1),r). Every summand has U-weight rp-1. At H=0 its pole
order for index j is j+1-(r-1)p. The unique largest j=L0 therefore
has pole order r-2 and nonzero leading coefficient; it cannot cancel.

For r=2 put

    H=delta^2*t-1, B=t*H^3, X=delta/H^2,
    U=B^p sum_(j=0)^(3p) binom(3p,j)(-1)^(3p-j)
                           *B^j*X^(2j+1)/(2j+1).       (13)

Here J(B,X)=1, BX^2-1=1/H and t=B(BX^2-1)^3. Thus
U_X=B^p(BX^2-1)^(3p)=t^p and J(B,U)=t^p. Again B is primitive,
(E,W)=(6,4), its weight is two, and U-weight is 2p-1. The j-th
term has pole order j+2-3p; only j=3p attains the actual order two.
These direct calculations prove (11) for every r,p, not finitely many.

Thus even POSITIVE fractional gamma (p>=1) occurs; the difficulty is
not confined to negative corrections or an empty integer-kernel range.
No polynomiality or endpoint bound is inferred for U. Both zero and
nonzero higher coefficients of the original pair remain to be tested.

## First gap

The complete marked pair must rule out (Z), (F), or the source contacts
at nonzero roots left by the first checkpoint. The local trace argument
and all-parameter controls forbid simply declaring fractional absorption
successful. A useful next step is to continue the ACTUAL pair at a
nonzero root of an exposed face, where the transported source is a unit
angular coefficient. This can distinguish source-soluble rational faces
from faces admitting complete regular lifts; (12)--(13) themselves do not.

## Controls and execution

106 exact checks PASS in 5.402 seconds: direct physical derivatives for
r=2..5,p=0,1 and (r,p)=(2,2),(3,2), weights and actual poles; an independent
companion-matrix trace oracle at r=2..7; complete polynomial source-image
matrices retaining the primitive zero-root exception. P6--P8 were stated
before execution and all held. No new mathematical prediction changed.
The earlier P5 correction remains in the contact checkpoint.

Every old hostile control is restricted by the SAME complete hypotheses:
zero-source compositions cannot supply C!=0; the Abhyankar source is not
constant-angular; top/finite-row and near-Keller controls still fail full
marks or the full source. They are not falsely excluded by primitivity
alone. K1/K2 keep their distinct E_- and all negative cover coefficients
remain. No selections of roots or mu_3 values, independent review,
repository-wide gate, universal H9 closure, or JC2 conclusion are claimed.
