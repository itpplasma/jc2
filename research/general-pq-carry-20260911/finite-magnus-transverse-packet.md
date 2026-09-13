# A finite scalar-window Magnus packet and a transverse pole detector

12 September 2026; independently reviewed 13 September. **PROVED HERE at
the displayed chart and conditional-detector scopes**; see
`finite-packet-and-suffix-independent-review.md`. The actual regularity
producer and unrestricted JC2 remain OPEN. The finite checker is supplementary
behavioral evidence, not the independent proof review.

## 0. What changes

An arbitrary completed formal constant need not be algebraic. That does not
make algebraicity of *every completion* a prerequisite for attacking the
forced scalar carrier. In the actual monic signed-strip chart one can
construct a finite constant-coefficient Magnus packet which retains the
polynomial second coordinate and the entire scalar window. Multiplication
by the first coordinate makes this packet integral on an explicitly attached
Kummer cover of the original source plane.

The old one-generator consumer remains correct at its stated conditional
scope. For this replacement packet, however, algebraicity, integrality,
cover identification, and the literal original-source fixed group are no
longer missing constructions. Transverse regularity is still missing. We
replace its unspecified all-affine form by one exact, bounded-order local
criterion. This criterion is not itself a proof of that regularity.

## 1. Freeze the actual chart, not an abstract carrier

Let P,Q in C[x,y] satisfy

    J_xy(P,Q) = kappa != 0.

Assume the recorded residual chart is literally

    x = z^beta,
    y = z^(-alpha)t - kappa0*z^(-beta),
    Delta = beta-alpha > 0,
    gcd(alpha,beta)=1, beta>=2,
    A(z,t)=P(x,y), B(z,t)=Q(x,y).

Assume A is monic and depressed in t, deg_t A=n=beta*p, and

deg_t B=m=beta*q, with p>=2 and q>p. These are explicit front-end
hypotheses, not consequences proved here of an arbitrary Keller map.
There is **no multiplication of P by a nonconstant source factor** in A.
The existing application is `signed-strip-keller-chart-application.md`.
The chain rule gives

    J_zt(A,B) = kappa*beta*z^(Delta-1) =: c(z).           (1)

The actual source deck action is

    tau(z,t)=(zeta*z,zeta^alpha*t), zeta^beta=1,
    tau(A)=A, tau(B)=B.                                 (2)

All coefficients of A and B lie in C(z). No condition on the number of
active D-adic digits, their degrees, their zero strata, or discriminants is
made in the next argument. The approximate root D may move with z.

## 2. Finite constant-coefficient extraction from the full Keller equation

In C(z)((t^(-1))) choose the monic root

    Z=A^(1/n)=t+O(t^(-1)).

Formal inversion gives t=Z+O(Z^(-1)). Expand the actual B uniquely as

    B(z,t(z,Z)) = sum_(i<=m) b_i(z) Z^i.                 (3)

Every b_i belongs to C(z). Holding Z fixed, the chain rule is

    partial_z B(z,t(z,Z))
      = -c(z)/n * Z^(1-n) * partial_Z t(z,Z).            (4)

Since partial_Z t=1+O(Z^(-2)), comparison of individual Laurent powers
in (4) proves

    b_i' = 0 for i>1-n,
    b_(1-n)' = -c(z)/n,
    b_(-n)' = 0.                                       (5)

The constants of d/dz in C(z) are C. Thus the coefficients in the first
and third statements of (5) are complex constants. This is a finite
Magnus extraction, not an algebraicity assertion about an arbitrary
infinite completion.

Monicity gives tau(Z)=zeta^alpha Z. Uniqueness of (3) then gives

    b_i(zeta*z)=zeta^(-alpha*i)b_i(z).                   (6)

For constant b_i, (6) forces b_i=0 unless beta divides i. Consequently the
constant part with i>1-n uses exactly a subset of the allowed indices

    i=beta*r, 1-p<=r<=q.                                (7)

This uses the actual source action on **complete root powers**. It does not
revive the retracted inference about polynomial parts at a nonprimitive
endpoint, and it excludes no additional endpoint-dependent column.

Equation (5) at the exceptional index and (6) force

    b_(1-n) = -kappa/(p*Delta) * z^Delta.                (8)

Indeed integration initially adds a complex constant; its nontrivial
character zeta^Delta forces that constant to vanish. Equation (5) alone
makes b_(-n) constant. The exact-antiderivative argument now proved in
`integral-characteristic-magnus-contact.md`, section 3, strengthens this
to b_(-n)=0 for the actual polynomial B. The separately chosen a_(-p)
below remains arbitrary; no scalar-representative stratum is deleted.

Put Y=Z^beta, so Y^p=A and Y=t^beta+O(t^(beta-2)). For 1-p<=r<=q put

a_r=b_(beta*r), and retain an arbitrary a_(-p) in C. Define

    U_box = sum_(r=-p)^q a_r Y^r.                       (9)

The index -p is important: a_(-p)/A is not polynomial and controls the
constant scalar coefficient. Negative multiples of p must not be removed
by calling all composition columns polynomial.

Equations (3)-(8) and depressedness show exactly

    U_box - B = sigma*t^(1-n) + rho*t^(-n)
                + O(t^(-n-1)),
    sigma = kappa/(p*Delta)*z^Delta != 0,
    rho = a_(-p)-b_(-n) in C.                           (10)

In particular [U_box]_+=B. If D is the monic approximate p-th root of A,
its degree is beta and it is depressed. Canonical monic division converts
(10) into

    R_1=...=R_(p-1)=0,
    R_p=sigma*t+rho.                                    (11)

Every later coefficient is the actual coefficient of U_box-B, not zero by
fiat. Because (9) is a function of A with complex constants,

    J_zt(A,U_box)=0,
    J_zt(A,U_box-B)=-c(z)                               (12)

as complete Laurent identities. Thus the negative bracket equations are
not being replaced by finite numerical checks.

**Finite-packet theorem.** Every actual branch satisfying the precise chart
hypotheses of section 1 supplies (9)-(12), for arbitrary moving D and every
multi-digit/zero/discriminant stratum. The polynomial map P,Q is unchanged.
This proves a finite complete object at the G0-to-G1 interface; it does not
prove global digit-defect vanishing or degree loss.

## 3. Safe projection of a pre-existing completion

Suppose instead that a chosen formal Magnus completion has fixed constants
and is written as

    U_infty=sum_(r<=q) a_r Y^r.

Retain, rather than assert the vanishing of, its lower component

    G_low=sum_(r<-p) a_r Y^r,
    U_infty=U_box+G_low.                                (13)

Each term of G_low has t-degree at most -beta*(p+1)<-n. Therefore it has
zero polynomial part and zero canonical blocks 1,...,p. The finite packet
has the **same R_1,...,R_p**, including both sigma and rho, as U_infty-B.
This follows from actual t-order and uniqueness of canonical monic division,
not from leading D-degree of a raw unnormalized coefficient.

Nothing in this projection proves a_r=0 for r<-p. Nor does it preserve
separately prescribed later tail coefficients or arbitrary endpoint pole
budgets of U_infty. The replacement's own cover and pole data are computed
below. Endpoint hypotheses about the actual P,Q themselves are unchanged.
This distinction is mandatory for any application.

## 4. Integralization on a literal original-source cover

Let S=C[x,y], L=Frac(S), R=C[P,Q], and now regard Y as a root of

    Y^p=P                                                     (14)

in an algebraic extension of L. Its selected Laurent embedding is the root
used in (9). Define

    V=P*U_box=sum_(r=-p)^q a_r Y^(r+p).                  (15)

All exponents in (15) are nonnegative, so V is integral over C[P] and over R.
A concrete monic annihilator of degree p is

    det(Z0*I - multiplication_by_V on C[P][Y]/(Y^p-P)). (16)

Equivalently use Res_Y(Y^p-P,Z0-V), first reducing V modulo Y^p-P.
The minimal polynomial may have smaller degree; no coefficient or
resultant is inverted to force degree p for V.

The cover (14) is not an arbitrary algebraic constant field. To see its
exact relation to the original source, first note that P=0 is reduced. A
repeated irreducible factor of P would divide both P_x and P_y, contradicting
J(P,Q)=kappa. At the DVR S_(pi) of any irreducible pi dividing P, v_pi(P)=1,
so Y^p-P is Eisenstein. It is irreducible over L. Therefore

    [L(Y):L]=p,
    Gal(L(Y)/L)=mu_p, acting by Y -> xi*Y,                (17)

and its fixed field is literally L. This group is not identified with the
source-root group or the Keller-sheet group.

The affine hypersurface S[Y]/(Y^p-P) is smooth: when Y=0, at least one of
P_x,P_y is nonzero, and when Y!=0 its Y derivative is nonzero. Hence it is
normal. Its map to Spec(S) is etale away from P=0 and totally ramified over
each generic component of P=0. Every V in (15) is affine-regular on this
cover. Interior ramification over P=a!=0 in an arbitrary vertical extension
is not an additional unknown for this chosen packet.

The degree and normalized different of the *generated subfield* can still
be computed by the existing full Kummer stabilizer lemma. A discriminant of
a nonmaximal monogenic order can have extra index zeros; these are not extra
branch divisors. No arbitrary-completion theorem is asserted here.

## 5. A bounded transverse pole detector

Use the actual coordinate derivations

    D_P = kappa^(-1)(Q_y*partial_x-Q_x*partial_y),
    D_Q = kappa^(-1)(P_x*partial_y-P_y*partial_x).

Then D_P(P)=1, D_P(Q)=0 and D_Q(P)=0, D_Q(Q)=1. They extend uniquely to the
separable field L(Y). In particular

    D_P(Y)=1/(p*Y^(p-1)), D_Q(Y)=0, D_Q(V)=0.           (18)

Set

    K=floor(q/p)+2.

Thus p+q<K*p. Repeated differentiation of (15) gives the exact identity

    p^K * Y^(K*p) * D_P^K(V)
       = sum_(r=-p)^q c_(p,K)(r)*a_r*Y^(r+p),           (19)
    c_(p,K)(r)=product_(j=0)^(K-1)(r+p-j*p).

In this finite index interval,

    c_(p,K)(r)=0  iff  p divides r.                     (20)

For every surviving term in D_P^K(V), the exponent r+p-K*p is strictly
negative. At a normalized divisor E above any generic component of P=0,
v_E(Y)=1, and every nonzero complex coefficient has valuation zero. The
surviving exponents are distinct, so their least valuation cannot cancel.

Consequently the following are equivalent:

    (a) D_P^K(V) is regular at one such divisor E;
    (b) D_P^K(V)=0;
    (c) every a_r with p not dividing r is zero;
    (d) V is in C[P];
    (e) V is in the original source field L.             (21)

For (e), use the exact Galois group (17). Collecting powers by their residue
modulo p expresses V in the L-basis 1,Y,...,Y^(p-1). A nontrivial residue
coefficient is a polynomial in the transcendental P with complex
coefficients. It vanishes only when all its separate a_r vanish.

If (21) holds, U_box=V/P is a polynomial in P plus at most a_(-p)/P. The
last term begins at t^(-n), not t^(1-n). It follows that sigma=0, contrary
to (10). Equivalently its polynomial part B is a polynomial in P and has
zero Jacobian with P.

In the whole degree-ratio band p<q<2p, **K=3**. Thus a single
third-transverse-derivative regularity statement at an affine P=0 divisor
would suffice in that band. No all-orders derivative-closure assertion,
whole-normalization stability, or arbitrary interior different calculation
is needed for this conditional implication.

**Important:** (19) is a detector, not a producer. Its diagonal coefficient
matrix being injective on noncomposition modes does not imply that the
upstream equations force condition (a). That would repeat the old
fixed-D-invertibility error in a different basis.

## 6. Exact hostile controls: where an attempted proof must stop

### 6.1 Integrality does not imply transverse regularity

For every n>=2 and k>=1, take the actual polynomial automorphism

    P=x+y^n, Q=y+P^k, J(P,Q)=1.

Its exact monic root expansion supplies

    U=P^k+P^(1/n), [U]_+ in y = Q,
    U-Q=(x/n)y^(1-n)+binom(1/n,2)x^2*y^(1-2n)+... .

The integral packet is V=P^(k+1)+P^(1+1/n). At K=k+2 its polynomial term
has vanished but

    D_P^K(V)=(1+1/n)_falling(K)*P^(1+1/n-K)             (22)

has a pole at P=0 and a nonzero coefficient. Thus full Keller, genuine
finite Magnus origin and integrality do not imply the required regularity.
This automorphism is not a residual nondividing two-line counterexample;
it kills only proofs which omit those additional residual hypotheses.

### 6.2 First derivative or second derivative alone is insufficient

On Y^2=P take V=Y^5. Then

    D_P(V)=(5/2)Y^3,
    D_P^2(V)=(15/4)Y,
    D_P^3(V)=15/(8Y).                                   (23)

Hence first-order *regularity of the generator* is weaker than stability of
its monogenic order. Do not replace D_P(V) in R[V] in the old consumer by
D_P(V) regular on a larger normalization. Criterion (21) avoids this gap.

### 6.3 Seidenberg is not automatic stability after adjoining a root

Seidenberg's 1966 theorem is about the integral/quasi-integral closure in
the **same quotient field** of an already derivation-stable ring. Applying
it to R and its closure in L(Y) drops an essential hypothesis. The direct
control Y^p=P, D_P(Y)=1/(pY^(p-1)) disproves that extension immediately.
It can be used after an order containing the desired generator is proved
stable, not to produce that stability for free.

### 6.4 Discriminant zeros are not automatically ramification

For Y^2=P and V=Y(P-a)^M with a!=0,

    disc(V)=4P(P-a)^(2M).

The normalized cover branches at 0 and infinity, not at a. The arbitrary
interior multiplicity belongs to the chosen order's index. The existing
normalized-different distinction remains binding.

## 7. Exact remaining research target and executable handoff

For an actual normalized residual pair, with packet V constructed by
sections 1-4, prove from the *additional residual/source/two-ended and full
polynomial data* that

    v_E(D_P^K(V))>=0                                    (24)

at one generic divisor above P=0, or obtain degree loss/contradiction by a
different invariant before (24). A target translation is allowed only with
all coordinate and packet transformations written explicitly.

This is still a genuine mathematical gap. The theorem does not make a
missing globalization proof into routine row algebra. It does eliminate
avoidable work on algebraicity of arbitrary completions, unknown auxiliary
covers, and unspecified integralization when only the scalar carrier is
needed.

Small auditable work packages now exist:

* Formalize section 2, including the sign in (4), the missing Z^(-n)
  derivative coefficient, and the actual source action. The formal inverse
  is a tool, not the terminal inverse.
* Formalize safe projection (13) using actual t-order and canonical
  division, keeping G_low rather than asserting its vanishing.
* Formalize the Eisenstein/fixed-field construction and the polynomial
  identity (19)-(21), with all zero modes retained.
* Attack (24) through the full original polynomial ideal and an explicit
  comparison of the selected infinity expansion with the affine P=0
  divisor. First show exactly where the nondividing degree and two-ended
  hypotheses exclude (22). Failure to distinguish that control means the
  producer is still missing.

An arbitrary Newton face, another numerical full-rank matrix, or another
finite row budget is not a substitute for (24). The independent G0 route
can instead seek uniform tied-kernel elimination/degree loss, but must use
the full coupled source state and all zero/discriminant strata.

## 8. Literature check and provenance

The finite constant-coefficient extraction is classical Magnus machinery in
a literal monic chart. Compare Lee--Li, *On the two-dimensional Jacobian
conjecture: Magnus' formula revisited, IV*, arXiv:2408.01279v1, Appendix B,
Theorems 10.1--10.4. Those statements have a finite degree window; they do not
assert rationality of an arbitrary completed tail. Section 2 supplies its
own chain-rule proof rather than importing an unverified stronger statement.

    https://arxiv.org/html/2408.01279v1#S10

Kummer theory away from the zero divisor is recorded in the Stacks Project,
Section 59.28, tag 03PK. Here original-source attachment, irreducibility and
ramification at P=0 are proved directly by Eisenstein and the Jacobian
calculation, not inferred from an endpoint deck action.

    https://stacks.math.columbia.edu/tag/03PK

A. Seidenberg, *Derivations and integral closure*, Pacific J. Math. 16 (1966),
167--173, especially the theorem on p. 168: the quotient field is fixed.
The same-field restriction was checked in the publisher's PDF.

    https://msp.org/pjm/1966/16-1/pjm-v16-n1-p16-s.pdf

No historical novelty is claimed for these ingredients. The repository delta
is the scalar-window representative, explicit pole-clearing and finite
transverse detector assembled into a faithful G0/G1 handoff. It does not
use any claimed 2026 fixed-degree exclusion as a premise.

Replay: `check_finite_magnus_transverse_packet.py`. Its bounded ranges are
reported by the script and do not establish the all-parameter statements;
the written arguments above are the author proofs. Neither an independent
review nor a Lean-kernel certification nor terminal JC2 closure is claimed.
