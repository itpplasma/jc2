# U1: a terminating all-residue normal form with the original source-end test retained

26 September 2026. **AUTHOR PROOF; independent mathematical review pending.**
Job: `W16_GLOBAL/ramified/mixed-residue-normal-form`.
Consumer: `W16_INTEGRALITY`; universal target: `U1`.
Read base: `91b938751a052672cebf5c0bf1478ed816e536a6`.

This supplies the normal-form part of the existing U1 job for arbitrary finite
beta, composite q, nonprimitive supports, and arbitrary finite source degrees.
It does NOT prove the terminal nondividing obstruction, a lawful reduction of
the actual Keller pair, or U1/W16/JC2 closure. The finite termination below is
termination of a valuation-basis computation, NOT termination of a proof of JC2.

## 1. Quantifiers and unchanged source

Fix any q,e >= 1, n=q+e, and beta in w*C[w]. In the same chart field C(u,c),
with c transcendental, put

    x=u^(-q),   y=phi(u)+u^n*c,
    phi(u)=-u^n*beta(1/u),   S=C[x,y],   A0=C[x,x^(-1)].        (1)

Every exponent of the finite Laurent polynomial phi is strictly below n.
The valuation nu is the u-adic Gauss valuation; it is NOT silently normalized
on the original source field. Write

    I = S intersect C[u,c] inside C(u,c).                     (2)

For a hypothetical actual Keller source retain the SAME P,Q, literal
R=C[P,Q], all other actual primes, and J_(x,y)(P,Q)=kappa != 0. The algebraic
normal-form theorem below does not require kappa or the residue beta_e=0;
those restrictions remain additional equations on a Keller pair. No auxiliary
curve defined by setting c=0 is represented as an actual Keller source.

Let g_phi=gcd(q,{ell : coefficient of u^ell in phi is nonzero}), with the
empty-set convention g_phi=q, and let D=q/g_phi. This g_phi is a polydromy
stabilizer, NOT the target residue degree, actual normalizer ramification,
or generic source-field degree. Let phi_1=phi,...,phi_D be its DISTINCT
conjugates under u -> zeta*u, zeta^q=1. Then

    N(x,Y)=product_(a=1..D)(Y-phi_a(u)) in A0[Y]               (3)

is monic of Y-degree D and irreducible over C(x). Indeed, the stabilizer of
phi in the cyclic extension C(u)/C(u^q) has exactly g_phi elements.
When phi=0, D=1 and N=Y. Repeated conjugates must not be included in (3).

For a!=b set t_ab=nu(phi_a-phi_b)<n. Cyclic symmetry gives the same sum
C0=sum_(b!=a)t_ab for every a. Define

    Delta=sum_(a<b)t_ab=D*C0/2,     sigma=n+C0.                (4)

These integers may be negative. Empty sums are zero.

## 2. Finite monic basis and an explicit decreasing integer

**Theorem 1.** There is a finite algorithm constructing monic polynomials
B_j in A0[Y], deg_Y B_j=j, 0<=j<D, with B_0=1, such that

    v_j=nu(B_j(u^(-q),phi(u)))

are pairwise distinct modulo q. No source-output degree or delay enters
this algorithm.

Start with B_j=Y^j. All their evaluations are nonzero, since j<D and N
is minimal. If v_i==v_j mod q for i<j, write their leading coefficients
as a_i,a_j in C*, set m=(v_i-v_j)/q, and replace

    B_j <- B_j - (a_j/a_i)*x^m*B_i.                          (5)

The exponent m may be NEGATIVE. This is an operation in A0[Y], not a
polynomial source automorphism. It preserves the monic Y-degree j and
strictly raises v_j. All other v_i are unchanged.

To prove termination, evaluate the entire basis at the D conjugates.
Its determinant is the Vandermonde determinant

    det(B_j(x,phi_a))_(a=1..D,j=0..D-1)
       = product_(a<b)(phi_b-phi_a),                         (6)

up to the harmless ordering sign. The monic triangular changes preserve
it exactly. Every entry in column j has valuation v_j: substitution by a
root of unity fixes x and sends one evaluation to another. Consequently

    sum_j v_j <= Delta.

The integer

    M = Delta - sum_j v_j >= 0                              (7)

STRICTLY decreases under every operation (5). Thus the algorithm stops
after at most its initial M steps. At termination no residue collision
remains. In fact sum_j v_j=Delta: all v_j are multiples of g_phi, and the
D distinct classes modulo q give the full set of D characters of the
cyclic quotient; the leading coefficient matrix in (6) is an invertible
Fourier matrix times nonzero column scalars. This equality is not needed
for termination but is an independent useful check.

This proves the assertion for arbitrary interacting beta residues and
noncoprime leading pole orders. It does not assume that the B_j have
polynomial x-coefficients.

## 3. Stability under the actual c perturbation

Theorem 1 was computed on phi. The following step is essential before
using it for the actual chart (1).

**Lemma 2.** For every nonzero H in A0[Y] of Y-degree less than D,

    nu(H(x,phi+u^n*c)) = nu(H(x,phi)),

and the leading coefficient is the same nonzero constant, independent of c.

For D=1 this is immediate, since H is independent of Y. Otherwise use
Lagrange interpolation at the D distinct conjugates:

    H(x,Y)=sum_a H(x,phi_a)*L_a(Y),
    L_a(Y)=product_(b!=a)(Y-phi_b)/(phi_a-phi_b).

At Y=phi_1+u^n*c, L_1=1+terms of strictly positive u-order. For a!=1,
the numerator contains u^n*c; all other factors have their unchanged
constant leading terms. Its valuation is n+C0-t_1a, while the denominator
has valuation C0. Thus nu(L_a)=n-t_1a>0. Every H(x,phi_a) has the same
valuation, so the a=1 term alone supplies the leading coefficient. QED.

The same factorization gives

    N(x,phi+u^n*c)=eta*c*u^sigma + higher u orders,
    eta=product_(a!=1) lc_u(phi_1-phi_a) != 0.               (8)

For D=1 the product is 1. In particular the leading coefficient is
LINEAR in the transcendental c, even when the leading source poles are
noncoprime. The subgroup of coinciding leading terms is accounted for by
the complete contact sum C0, not discarded.

## 4. Exact all-degree normal form and no leading cancellations

**Theorem 3.** Every F in A0[y] has a unique FINITE expansion

    F=sum_(a in Z, 0<=j<D, k>=0) f_ajk*x^a*B_j(x,y)*N(x,y)^k,
    f_ajk in C.                                           (9)

For nonzero F its actual chart valuation is exactly

    nu(F)=min_(f_ajk!=0)(-q*a+v_j+sigma*k).                (10)

Existence and uniqueness follow first from repeated division by the monic
polynomial N, then from the monic triangular A0-basis B_0,...,B_(D-1).
All operations are finite on every complete finite source polynomial.

The leading coefficient of a summand in (9) is a nonzero constant times
c^k, by Lemma 2 and (8). Among terms of a fixed k and proposed valuation,
two different pairs (a,j) would require v_j==v_j' mod q. Theorem 1 forces
j=j' and a=a'. Therefore tied terms have DISTINCT k, and their leading
coefficients are distinct powers of c with nonzero constant coefficients.
They cannot cancel. This proves (10), without a cutoff on F, beta, q, e,
source degrees, root multiplicities, or delay.

In particular, for the ORIGINAL source polynomial F in S,

    F in I iff EVERY nonzero coefficient in (9) satisfies
                   -q*a+v_j+sigma*k >= 0.                  (11)

Pullback is a finite Laurent polynomial in u with coefficients in C[c],
so nonnegative Gauss valuation is equivalent to membership in C[u,c].
There are no additional poles at finite nonzero u to check for such an F.

For coefficient construction rather than testing an already-known F in S,
the exact original-source interface is the conjunction

    (i)  all inequalities (11);
    (ii) after reconstructing (9), every negative-x coefficient vanishes.
                                                               (12)

Condition (ii) is applied to the COMPLETE reconstructed polynomial. It is
neither omitted nor imposed termwise on the displayed summands. Thus

    I = { finite sums (9) satisfying (11) } intersect C[x,y].

This is an exact normal form with an explicit source-end constraint. It is
not a finite-generation proof for that intersection and not a decision
procedure for the existence of unbounded-degree Keller pairs.

## 5. Two necessary source-end falsifiers

In the actual selected q=1,e=2,beta=w chart,

    phi=-u^2,     N=y+x^(-2),     D=1,     sigma=3.

Here y=N-x^(-2) is a polynomial in the ORIGINAL source and belongs to I.
Neither displayed summand is a polynomial in that source. A rule requiring
termwise source polynomiality incorrectly discards y.

Conversely x^(-1) has nonnegative chart order but is not in S. A rule
retaining only (11) incorrectly admits a retained-source pole. Both errors
would erase the principal unresolved U1 constraint. The normal form does
not identify C(u,c) with C(x,y) and supplies no literal-R integrality.

A separate cancellation falsifier is q=4 and phi=u^(-6)+u^(-5). The raw
basis has nu(y^2)=nu(x^3)=-12, but nu(y^2-x^3)=-11. Formula (10) is false
before the collision operation. The terminating corrected basis is

    1, y, y^2-x^3, y^3-x^3*y,
    valuations 0,-6,-11,-17.

Thus noncoprime leading poles genuinely require the all-residue reduction.

## 6. Polynomial-key obstruction interface

**Corollary 4 (conditional all-degree exclusion).** Suppose the computed
N and every B_j are actually in S, and v_j<0 for every j>=1. Then I has
no pair with nonzero constant source Jacobian, for ANY value of sigma.

Monic division now occurs entirely over C[x], so (9) has only a>=0 for
F in S. If sigma<0, (11) allows only constants. If sigma=0, it allows
only j=a=0, hence I=C[N]. If sigma>0, every regular nonconstant monomial
has k>=1, so I is contained in C+N*S. In this last case write
P=p0+N*U and Q=q0+N*V. Then

    J(P,Q)=N*(U*J(N,V)+V*J(U,N)+N*J(U,V)).                  (13)

The nonunit N divides the Jacobian, a contradiction. The first two cases
have dependent differentials. No smoothness assumption on N=0 is needed.

This generalizes the one-key cancellation-free interface to arbitrary
polydromy and composite leading poles. It is only an explicit sufficient
predicate. The remaining charts can have Laurent denominators in N or
B_j, or positive v_j. Those cases are not excluded by this corollary.
For example the selected q=1 chart fails N in S, and the pure-beta q=2,e=1
chart has N=y^2-x^(-1) and v_1=1; neither is spuriously declared solved.

## 7. Finite exact algebra/derivation interface, not a new Keller pair

The normal form identifies A0[y] with

    A0[Z,Y]/(N(x,Y)-Z),                                   (14)

a free rank-D module over A0[Z]. Multiplication is exact reduction modulo
the monic relation N(x,Y)-Z. Representatives have Y-degree less than D,
but their x and Z supports are not artificially bounded.

For a representative Ftilde(x,Y,Z), original source derivatives are

    partial_x F = (Ftilde_x + N_x*Ftilde_Z)|_(Y=y,Z=N),
    partial_y F = (Ftilde_Y + N_Y*Ftilde_Z)|_(Y=y,Z=N).       (15)

These are well defined on the quotient: both derivations kill N(x,Y)-Z.
Equivalently {x,Y}=1, {x,Z}=N_Y and {Y,Z}=-N_x. Therefore the full constant
Jacobian identity can be expressed without discarding any row, alongside
BOTH conditions (12). A leading derivation, constant-cofactor assumption,
or replacement (P,Q)->(P,Q^h-lambda*P^k) is not authorized by (14)-(15).

## 8. Exact progress and remaining obligation

Before: the U1 mixed-residue interface asked for arbitrary-beta membership,
nonprimitive residue interactions, and a proof that its normal-form process
terminates. Existing pure-beta and coprime-pole packets did not provide the
basis formula (10) for arbitrary composite interacting records.

After this AUTHOR theorem: one finite monic basis, the integer defect (7),
and (10)-(12) give an exact interface for EVERY finite beta and EVERY finite
source polynomial. The conditional obstruction (13) is available whenever
its explicitly computable polynomial-key predicate holds. No case-by-case
beta-support descendants are needed merely to obtain the membership formula.

What is NOT removed: the original-source cancellation condition (12)(ii),
the complete nonzero-J equations (15) on unbounded x/Z supports, the terminal
nondividing Keller pair, and a source-wide selector into a proved obstruction
or lawful further descent. In particular a finite valuation basis is not a
finite proof of nonexistence. U1, W16_INTEGRALITY, W16_SCOPE_ASSEMBLY and JC2
remain OPEN. Do not promote any parent from this packet.

First falsifier for review: check (6)-(7) for a negative m in (5), reconstruct
Lemma 2 on a nonprimitive support, and test the two opposed source-end errors
in section 5. If (10) passes, do NOT infer that (12)(ii) is automatic.

## 9. Provenance, checks, and relation to the literature

Inputs read at the pinned base:
- W16_BRIDGES/global-constant-field-adapters/q2-pure-beta-field-transfer/
  ramified-pure-beta-descent-20260926.md and
  outer-face-scalar-synchronization-20260926.md;
- W16_BRIDGES/global-constant-field-adapters/all-prime-adapter-coverage/
  mixed-beta-source-reductions-20260926.md,
  mixed-beta-coprime-poles-20260926.md, and
  primitive-residue-exact-contact-20260926.md;
- docs/agent/rules.md, mathematical-contract.md, repo-safety.md.

The companion `check_normal_form.py` uses exact characteristic polynomials,
Laurent arithmetic, triangular conversion, and complete source derivatives.
It was run with SymPy 1.14.0. Nine deliberately selected controls include
composite leading poles, a nonprimitive g_phi=2 support, the two principal
old residuals, zero beta, a polynomial-key contraction, and negative-x basis operations. It also checks
mutated no-cancellation/source-end rules. These are finite falsifiers and
identity checks, NOT an independent mathematical review or universal proof.
The proof in sections 2-4, not the number of tests, supplies the quantifiers.

Valuation/key-form and integral-basis constructions are classical; no claim
of general-method novelty is made. Primary bibliographic context: Pinaki
Mondal, arXiv:1510.00998, and Simon Abelard, arXiv:2005.03964. Only abstracts
were checked in this pass (the former HTML full-text fetch failed). No theorem
from either paper is imported; the W16 adapter above is proved here directly.
Independent review must still check every step before mathematical promotion.
