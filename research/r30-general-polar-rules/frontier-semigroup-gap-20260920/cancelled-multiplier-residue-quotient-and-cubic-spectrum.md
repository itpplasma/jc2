# Cancelled multiplier residues and the exact cubic target spectrum

20 September 2026. **AUTHOR-PROOF CANDIDATE; fresh independent review required.**
Initial session main: `4616b2bd0ed5840670e9a8a2b3bb51aa6cc52166`.
The concurrent notes01 and02 in this directory were read through
`31cf7618f85b3977e3968ee42803f38d85b9276f`. A further main comparison
before this write found only the new Y1/Euler review packet and dashboard
changes; those concurrent files are preserved. This is not their review.

CLAIM: a residue obstruction for arbitrary polynomial target multipliers,
not only common-power multipliers; and a complete all-degree determination
of the signed-weight spectrum after the primitive 2:3 cubic reduction.
SOURCE: ONE original pair of polynomials in C[x,y], retaining its entire
support. No rational target multiplier is represented as polynomial.
FIRST OPEN IMPLICATION: force a violating applicable multiplier in the
remaining general cases, or rule out the global polynomial extension of
the cubic/source-line data by a DIFFERENT mechanism. The spectrum theorem
below proves that the missing weight cannot be filled once the stated
cubic reduction has occurred.

No unrestricted JC2 proof, independent review, or repository gate pass is
claimed. The isolated exact computations at the end supplement the written
proofs; they are not a proof of the source-to-chart or coverage hypotheses.

## 1. A finite quotient retaining every face-root residue

Fix coprime a,b>0 with b>a, and set delta=b-a. Give x signed weight a and
y signed weight -b. Suppose P,Q are polynomials with J(P,Q)=kappa!=0.
Let the highest part of P be

    P_top=x^alpha y^beta f(t), t=x^b y^a,
    wt(P)>0, f(0)!=0, deg f>=1.

No squarefreeness of f is assumed. For an ACTUAL polynomial target
multiplier M=Psi(P,Q), suppose its highest weight after all cancellations
is delta. All polynomial monomials of this weight have the form

    x^(b*l-1) y^(a*l-1), l>=1.

Indeed a(i+1)=b(j+1), and i,j>=0 force l>=1. Consequently there is a
unique nonzero h(t) in C[t] with

    M_top=x^(b-1)y^(a-1)h(t).

Put B(t)=integral_0^t h(s)ds and s_f=rad(f), the monic squarefree part.

**Theorem 1 (arbitrary-multiplier residue quotient).** Necessarily

    B(t)=0 in C[t]/(s_f).                                 (1)

Thus a nonzero exact remainder of B modulo s_f is a no-mate certificate
at the stated source hypotheses. It retains all distinct face roots in
one algebra and does not select a possibly blind endpoint.

**Proof.** Define the ORIGINAL SOURCE polynomial

    L(x,y)=integral_0^y M(x,s)ds,
    A(U,V)=integral_0^U Psi(u,V)du.

The polynomial one-form A(P,Q)dQ/kappa+L dx is closed, hence is the
differential of a polynomial on A2. On every normalized branch of the
actual fibre P=0 its first summand is zero, even when Q is meromorphic
on the normalized branch. Therefore Res(L dx)=0 on each such branch.

The highest part of L is exactly x^-1 B(t)/a. This expression is a
polynomial, since B has zero constant term. Every other term has signed
weight strictly below -a. For EACH nonzero root c of f, Newton--Puiseux
factorization of the actual equation P=0 supplies a branch

    x=z^(-aN), y=lambda z^(bN)+higher powers,
    lambda^a=c, N>=1.

One direct interface is xi^wt(P) P(xi^-a,xi^b W), a polynomial in xi,W
whose specialization at xi=0 is W^beta f(W^a). Each nonzero root lambda
lifts to a Puiseux root; repeated roots may increase N, but do not remove
all lifts. On this branch lower-weight terms cannot affect the residue,
and direct substitution gives

    Res(L dx)=-N B(c).

Thus B(c)=0 for every distinct root c of f, which is exactly (1). QED.

This is a necessary criterion, not a claim that vanishing in the finite
quotient supplies Q, or that arbitrary local residue data come from a
polynomial target multiplier. It applies to arbitrary h, not only to
h=t^(ell-1) f^k as in the common-power argument.

## 2. A new counting obstruction when the multiplier is not a pure power

Let s=deg s_f. Set

    mu0=ord_0(h),
    mu_c=ord_c(h) for roots c of f,
    off(h;f)=deg h-mu0-sum_(f(c)=0) mu_c.

The nonnegative integer off(h;f) counts zeros of h outside the origin
and the face roots, with multiplicities.

**Corollary 2 (off-face critical-root budget).** Under Theorem 1,

    off(h;f)>=s.                                         (2)

**Proof.** Since B'=h and B(0)=0, the zero of B at 0 has order mu0+1.
At a root c of f, (1) implies that B has order mu_c+1. All these points
are distinct because f(0)!=0. Counting zeros of B therefore gives

    deg h+1=deg B >= mu0+1+sum_c(mu_c+1),

which rearranges to (2). QED.

For example, if h=t^mu f^k g with gcd(g,t f)=1 and deg g<s, the source
pair is excluded. This permits an additional factor g; it is not limited
to an exact common-power multiplier. A root-free implementation computes
mu0 and the degree of gcd(h,s_f^D), where D=max(1,deg h), to evaluate
(2). The finite quotient test (1) is stronger and should also be kept.

The bound is sharp as a residue constraint: take

    f=(t-1)(t-2), B=t(t-1)(t-2), h=3t^2-6t+2.

Then B mod f=0, gcd(h,t f)=1, and off(h;f)=2=s. This is a scalar
compatibility control, not a polynomial Keller pair or a realization of
any required multiplier. Merely reaching equality does not solve JC2.

## 3. The first cubic gap cannot be filled by any further polynomial multiplier

Now use the cubic reduction from note01 of THIS directory at its explicit
AUTHOR-PROOF scope. Its data are

    wt(H)=D=b-a>0,
    P_top=H^2, q_top=beta H^3, beta!=0,
    T=q^2-g(P), wt(T)=0, T_top=S(t), deg S>=1,

where g is cubic with leading coefficient beta^2. The following theorem
needs only these algebraic hypotheses and algebraic independence of P,q;
it does not itself require J(P,q) constant. The use of note01 to produce
the data for a Keller source remains a separately reviewable dependency.

**Theorem 3 (complete target weight spectrum).** Every element R of
C[P,q] has a unique expression

    R=A(P,T)+q B(P,T), A,B in C[U,W].                     (3)

For R!=0 its EXACT signed weight is

    wt(R)=D*max(2 deg_U A, 2 deg_U B+3),                  (4)

with absent summands omitted. Consequently

    {wt(R):0!=R in C[P,q]}={0,2D,3D,4D,5D,...}.          (5)

In particular there is NO polynomial target multiplier of weight D,
of any degree, and no nonzero element of negative weight. The entire
weight-zero subalgebra is exactly C[T].

**Proof of (3).** The source pair is algebraically independent. Abstractly
write its target algebra as C[U,V] and W=V^2-g(U). The presentation

    C[U,W,V]/(V^2-g(U)-W)

is isomorphic to C[U,V] by eliminating W. The displayed monic quadratic
relation gives the unique basis 1,V over C[U,W]. This gives (3). It is
polynomial division, not fraction-field descent or a formal expansion.

Write A(U,W)=sum_i a_i(W)U^i. Since S is nonconstant, every nonzero
coefficient a_i has nonzero specialization a_i(S(t)). Thus

    top(a_i(T)P^i)=a_i(S(t))H^(2i), wt=2iD.

The different i have different weights. The analogous terms of qB have
weights (2j+3)D and nonzero highest parts beta b_j(S(t))H^(2j+3).
The even and odd sets are disjoint. There can be no cancellation between
the two top summands, proving (4). Powers of P and q realize every
nonnegative multiple of D except D itself; polynomials in T realize
weight zero. This proves (5) and the final assertion. QED.

A useful equivalent algebra statement is

    gr_wt C[P,q]=C[S,H^2,beta H^3]
      ~= C[W,U,V]/(V^2-beta^2 U^3),                      (6)

with degrees 0,2D,3D. There are no further relations: H and S are
algebraically independent, since powers of H have distinct positive
weights while every nonzero polynomial in the nonconstant S has weight
zero. This is the cusp algebra times an affine line as an INITIAL
algebra, not a singularity assertion about the original target A2.

## 4. Why this is a real stop condition, not a search heuristic

Before note01's reduction, a cancelled target polynomial can expose a
missing weight and Theorem 1 may exclude it. Once the exact cubic T of
weight zero exists, Theorem 3 proves that no larger search over
Psi(P,q) can fill weight D at this SAME direction. A new target shear
or other polynomial expression remains inside C[P,q] and cannot evade
(5). Allowing rational multipliers changes the ring and requires a new
pole analysis; it is not a repair of this polynomial argument.

Theorem 3 does NOT refute note01's multiplier proof: that proof uses a
weight-D term to force its coefficient to vanish, thereby establishing
wt(T)=0. The theorem explains what becomes true AFTER that vanishing.
It also does not refute a contradiction from another source direction,
other branch data, a global source law, or an independent use of the full
Jacobian equation. Those are precisely the remaining mathematical routes.

A valid continuation of the cubic lane therefore has to address the
simultaneous original-source extension of the cubic, nodal source line,
and marked critical-value data in note02, rather than repeatedly seeking
an impossible polynomial multiplier at the same missing weight.

## 5. Explicit polynomial control for the spectrum theorem

At weights (1,-2), let t=x^2 y, choose f in C[t] nonconstant with f(0)!=0,
and put

    H=x f(t), R0=xy,
    P=H^2+R0,
    q=H^3+(3/2)H R0.

Then

    T=q^2-P^3=-(3/4)H^2 R0^2-R0^3,
    T_top=-(3/4)t^2 f(t)^2, wt(T)=0,
    J(P,q)=-(3/2)t(f(t)+t f'(t)).                        (7)

The Jacobian is not identically zero, so P,q are algebraically independent,
but it is nonconstant. Hence Theorem 3 genuinely occurs for original
polynomials and is not by itself a Keller contradiction. In particular
one must not claim that the missing weight or the nonnormal initial
algebra proves that the target algebra cannot be a polynomial algebra.
The original C[P,q] is a polynomial algebra in this control.

For f=1+t, a direct symbolic calculation gives

    J(P,q)=-(3/2)t(1+2t),

and verifies the exact cubic identity. Example normal forms P, q, T,
T^2+3T+1, P*T+q*T^2 have respective signed weights 2,3,0,0,3.
These are checks of (7) and selected examples, not substitutes for the
all-degree division proof.

## 6. Dependencies, controls, and fresh review

The exact-form/Newton--Puiseux background is classical; primary HTML
checked: Guccione--Guccione--Valqui, arXiv:1605.09430v2, section 1,
Proposition 1.4 and Theorem 1.5:
https://arxiv.org/html/1605.09430v2
No historical novelty is asserted for that background. The statements
and proofs above specify their complete source hypotheses directly.

Theorems 1--2 do not rely on the cubic reduction, global Euler identity,
Kummer source adapter, or disjoint missing-prime classification. Theorem 3
needs the displayed exact cubic/leading data, not their unreviewed global
coverage. The nonmonic nonlinear-jet algebra from the neighboring directory
is not automatically this signed-face model.

Keep these controls: repeated face roots; nonzero off-face factors; the
sharp scalar example in section 2; polynomial automorphisms outside the
simultaneous hypotheses; localized J=1 maps outside the polynomial source;
the coherent blind-endpoint family, which is non-Keller; and the actual
non-Keller polynomial control (7). No finite moment check establishes
uniform target-algebra vanishing, and no successful scalar screen is a
Keller construction.

Fresh Luna review should check the arbitrary weight-delta monomial shape,
the EACH-root Puiseux interface, the residue sign and unaffected lower
terms, the zero-multiplicity count, and the monic quadratic division plus
even/odd no-cancellation argument. It must distinguish the source spectrum
from the target multiplier spectrum and author results from reviewed
inputs. No final graph node should be promoted by this author note.

The complete same-source contradiction, unrestricted positive-essential
coverage, and Keller trace-regularity endgame remain OPEN. This note makes
a residue test stronger while replacing an unbounded, futile multiplier
search in the cubic subcase by an exact all-degree theorem.
