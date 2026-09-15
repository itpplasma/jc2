# H10: exact source germs at both calibration ratios and their forced infinite tails

**AUTHOR PROOF; independent review pending. Terminal H10 A/B OPEN.**
GPT-6 Astra Pro, 15 September 2026.
Base main: `4a7add6104d021c2f2f3b0e903f66d15096b56c9`.
Requested branch: `worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915`.
Existing branch read at `6503b86270347529e7d483a354dd588629e522da`.

## Working packet

TERMINAL CLAIM: the full marked R6 system (18) is empty on A and B.
ESTABLISHED INPUTS: R6 full-window equivalence at its literal H5 scope;
reviewed H9 simple-root gap only for p=W-1,W; family C excluded.
FIRST QUESTION: can the simple nonzero root on A, or its W=2 child,
be excluded using only regularity, upper Laurent degrees and the source?
ANSWER: NO. The exact regular formal systems at (2,7) and (3,7) below
are nonempty. A proposed p=W-2 extension of the gap is refuted.
FIRST REMAINING GAP: the actual finite, same-coefficient, two-ended
polynomial system, which is not identified with any germ in this note.
FALSIFIER: an error in the exact source, a finite rational inverse h,
or a missing negative Laurent row in the truncation calculation.
FORBIDDEN: call a formal algebraic germ a marked polynomial solution;
replace finite Laurent support by an infinite tail; infer full H10
nonemptiness or emptiness from these controls.
CHECK: `check_r7_h10_formal_source_termination.py`; direct derivatives,
independent inverse recursion, explicit first omitted Jacobian row.

## 1. An exact construction, uniform in its integer parameters

Let m>=2, d>=1, n=dm+1, W>=1. Thus gcd(m,n)=1. Set

    B=binom(n/m,d), a=B/(d+1), Psi(v)=v+a*v^(d+1).       (1)

All quantities are in characteristic zero and B,a are nonzero. Because
Psi(0)=0 and Psi'(0)=1, there is a unique h(s) in s C[[s]] with

    h+a*h^(d+1)=s.                                     (2)

Uniqueness and existence also follow recursively: the coefficient of
s^j in h occurs with coefficient one, while the nonlinear term at that
order uses only preceding coefficients. No variable coefficient is inverted.
Define the actual algebraic formal functions

    f(X,s)=X^m+h(s),
    g(X,s)=sum_(k=0)^d binom(n/m,k) h(s)^k X^(n-mk)+X.   (3)

**Theorem 1.** The complete functions in (3) satisfy J_(X,s)(f,g)=-1.
Consequently the complete Laurent germs

    F(u,T)=f(u*T^W,1/T), G(u,T)=g(u*T^W,1/T)             (4)

belong to C[u]((T^-1)) and satisfy exactly

    J_(u,T)(F,G)=T^(W-2),
    F=u^m T^(mW)+lower T powers,
    G=u^n T^(nW)+lower T powers.                        (5)

In particular their common leading coefficient root is SIMPLE and every
Laurent coefficient is regular at u=0. Lower source terms are zero.

*Proof.* First use v instead of h(s) in (3), and write the resulting
polynomials as f0,g0. For each k<d the identity

    m(k+1)binom(n/m,k+1)=(n-mk)binom(n/m,k)

cancels the corresponding terms of
m X^(m-1) (g0)_v-(g0)_X. The last exponent is n-md=1.
The last term and the added X leave precisely

    J_(X,v)(f0,g0)=-(1+B*v^d)=-Psi'(v).                (6)

Differentiate (2): Psi'(h)h'=1. The chain rule proves the first
assertion. Independently the Jacobian of X=u T^W, s=T^-1 is
-T^(W-2), proving the exact sign and source in (5). In every term of
(3), h(1/T) has strictly negative T order. Hence no term raises either
prescribed upper degree; the added X is strictly lower because n>1.
Coefficients are polynomials in u, not meromorphic coefficients. QED.

This neither contradicts nor strengthens the reviewed H9 theorem:
p=W-2 is outside its scope p in {W-1,W}. At W=3 the new source is
T; at W=2 it is a nonzero constant; at W=1 it is T^-1. Thus applying
a W=2 constant-source simple-root impossibility theorem to an A-child
would be an invalid proof step in the upper-bounded FORMAL category.

## 2. The two remaining calibration ratios, explicitly

At (m,n)=(2,7) take d=3:

    B_A=35/16, a_A=35/64,
    h+(35/64)*h^4=s,
    f=X^2+h,
    g=X^7+(7/2)*h*X^5+(35/8)*h^2*X^3+(35/16)*h^3*X+X. (7)

At (m,n)=(3,7) take d=2:

    B_B=14/9, a_B=14/27,
    h+(14/27)*h^3=s,
    f=X^3+h,
    g=X^7+(7/3)*h*X^4+(14/9)*h^2*X+X.                 (8)

Equations (7),(8) decide the indicated regular formal germ systems:
BOTH ARE NONEMPTY, with exact constant source after the W=2 substitution,
or exact linear source after W=3. They do NOT decide R6 system (18).
Their global angular forms are u, not H_A or H_B. In particular they
have neither the prescribed full infinity face nor the full H5 descent
and support. These missing hypotheses are not silently supplied.

## 3. Polynomial termination is impossible, with an exact tail formula

**Theorem 2.** In (2), h is algebraic of degree exactly d+1 over C(s),
is not rational in s, and has the infinitely many nonzero coefficients

    h(s)=sum_(j>=0) (-1)^j/(dj+1) * binom((d+1)j,j)
                         * a^j * s^(dj+1).             (9)

Every other coefficient is zero. In particular (4) is NOT a finite
Laurent polynomial pair: the u^0 coefficient of F alone is h(1/T).

*Proof.* The equation s=v+a v^(d+1) is degree d+1 in v. It is
irreducible in C(s)[v]: in C[s,v] it is linear in s with constant
coefficient of s, and its quotient is C[v]. Gauss's lemma then applies.
Thus [C(s,h):C(s)]=d+1>1 and h is not rational. If h were a polynomial,
deg Psi(h)=(d+1)deg h could not be one, giving an independent termination
obstruction. The nonzero linear coefficient excludes constant h.

For completeness (9) follows directly by formal residues, rather than
from a numerical expansion. For N>=1 the change of variable s=Psi(v)
and integration by parts give

    [s^N]h(s)=(1/N)[v^(N-1)](1+a v^d)^(-N).

The derivative of any formal Laurent series has zero residue, which
justifies the integration by parts. The indicated coefficient is zero
unless N=dj+1. In that case the binomial expansion gives (9). Every
listed coefficient is nonzero. QED.

The new obstruction here is termination of a genus-zero algebraic
inverse. It is not the positive-genus rectification obstruction of the
previous checkpoint, and the two auxiliary fields must not be confused.

## 4. An arbitrarily delayed but exact failure of the negative block

Write h_K for the finite sum of (9) with 0<=j<=K. Put f_K,g_K equal
to (3) with h replaced by h_K, then make (4).

**Theorem 3.** These are finite Laurent polynomial pairs, with the same
simple top root, the same upper degrees, and

    J_(u,T)(F_K,G_K)
       =T^(W-2) [1+D_K*T^(-d(K+1))+higher inverse powers],
    D_K=(-1)^K binom((d+1)(K+1),K+1)*a^(K+1) != 0.     (10)

Thus every homogeneous Laurent Jacobian row above that first omitted
row, including the source scalar, is exact. Nevertheless the full
Jacobian identity fails at T^(W-2-d(K+1)). The negative tail needed
for a solution cannot terminate in this entire construction.

*Proof.* Formula (6) remains exact for an arbitrary h_K, so the bracket
in (10) is Psi'(h_K)h_K'. Let p=d(K+1)+1 and let c be the coefficient
of s^p in (9). Since h=h_K+c s^p+O(s^(p+1)) and Psi'(h(0))=1,

    Psi(h_K)-s=-c s^p+O(s^(p+1)).

Differentiation gives Psi'(h_K)h_K'-1=-pc s^(p-1)+higher powers.
The value of -pc from (9) is D_K, proving the assertion and its
nonvanishing. No higher coefficient can alter this lowest defect. QED.

Adding ANY polynomial in F_K to G_K changes no Jacobian, and therefore
cannot repair this termination defect. The known composition gauge and
its zero constants do not evade the obstruction. This is a proved
statement about this construction, not a normal form for all solutions.

For A the first defect is T^(W-2-3(K+1)); for B it is
T^(W-2-2(K+1)). Increasing K tests arbitrarily long prefixes but also
increases the lower support. R6's full-window theorem remains intact:
its exact finite support and both marked endpoints are absent here.

## First gap

The full marked (2,7),(3,7) systems and uniform A/B exclusion remain
OPEN. No theorem puts an arbitrary solution of (18) into (3). The
finite-tail theorem decides this entire explicit family; it is not
permission to delete its analogues among mixed-order coefficients.
The next proof must use genuine polynomial termination/shared marks,
not a false simple-root obstruction in the formal category.

## Controls and prediction record

Predictions P1 in WORKING_PACKET.md: the displayed formal source exists,
and it cannot terminate. Confirmed by the exact identities, independent
inverse-coefficient recursion, and first-defect checks. The attempted
stronger p=W-2 source gap is REFUTED by Theorem 1; the reviewed gap for
p=W-1,W is unaffected. Neither full calibration was predicted nonempty.

The checker's triangular automorphism has J=1 and is not excluded.
Abhyankar's C=x^2*y*(y+1)^3, D=x*y*(y+1) has J=C and is outside the
constant-source assumptions. Zero-source compositions are also kept.
The explicit truncations are hostile controls for missing negative rows,
not substitutes for the repository's separately marked near-Keller and
extreme-row fixtures. Those legacy fixture scripts are not claimed rerun.
Every proof above is symbolic in its integer parameters; finite loops
check it but do not establish the quantifiers. No Groebner basis,
independent referee, or repository-wide gate is claimed.

Validation: 156 exact checks; the literal printed calibration polynomials
are parsed and compared with a separately reconstructed binomial seed.
A changed calibration coefficient is explicitly rejected.

Publication reconciliation: main remains 4a7add6. The requested branch
advanced to e0cbd81d15aeaf16803b8d381aac87ed5b49eeac during this work.
Its new nonseparated rational monomialization note was read; it does
not decide the full A/B systems and is not used as a hypothesis here.
No existing file on that branch is changed by this delivery.
