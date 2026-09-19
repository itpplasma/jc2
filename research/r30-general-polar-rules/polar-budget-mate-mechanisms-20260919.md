# From the primary order to the real JC2 obligation

19 September 2026. **AUTHOR DERIVATIONS / RESEARCH GUIDANCE; independent
Luna review pending.** This note is subordinate to PLAN.md. It supplies
explicit mechanisms, not a second task dashboard or an unrestricted proof.
Read with `primitive-primary-mechanism-author-proof-20260919.md` and the
shared exact checker `check_primitive_primary_mechanism.py`.

## 1. Three objects that must not be conflated

For P of total degree D, define homogeneous gradient polars of common degree
D-1 by homogenizing P_x and P_y. At [0:1:0], use

    Phi(sigma,X)=sigma^D P(X/sigma,1/sigma),
    F=Phi_X,       G=D Phi-sigma Phi_sigma-X Phi_X.

Their local intersection length is I_primary. A resultant order equals that
ONE local length only if the chosen fiber X at sigma=0 contains no other
common root and the leading coefficient needed for the finite algebra is a
unit. For a rectangle with corner coefficient one, F(0,X)=M X^(M-1) and
G(0,X)=N X^M, so these checks are immediate. They are not true for arbitrary
coordinate presentations without checking.

A terminal chart with P_hat=w^r+lambda*t^b+... is a different object. Its
Jacobian and exceptional factors relate it to the projective gradient polars.
Do not use its Euler expression unchanged in another chart. Finally, a local
fiber f_c=Psi-c*s^M uses a c-dependent equation. At a corner the derivative of
that fiber equation may differ from the fixed gradient polar.

## 2. A rectangular global-budget theorem, with its proof

Assume M,N>=2 and P is supported in [0,M] x [0,N], with
[x^M y^N]P=1. Then D=M+N and the unique top total-degree monomial is x^M y^N.
Suppose gcd(P_x,P_y)=1. The affine critical scheme is finite; write its length
as L_aff (zero if the gradient ideal is the whole ring).

The homogeneous gradient polars have degree D-1 and no common component.
Indeed an affine common component would contradict the gcd hypothesis;
the only additional possibility is the line at infinity, but neither polar
is divisible by its coordinate since their degree-(D-1) top terms are nonzero.
At infinity the common zero set is confined to [0:1:0] and [1:0:0]:

    (P_x)^h|_(Z=0)=M X^(M-1)Y^N,
    (P_y)^h|_(Z=0)=N X^M Y^(N-1).

Hence ordinary projective Bezout gives

    L_aff + I_primary + I_opposite = (D-1)^2.              (2.1)

For an actual Keller pair this properness is not a research conjecture:

    (Q_y/kappa) P_x - (Q_x/kappa) P_y = 1

is an explicit polynomial certificate. Thus L_aff=0 and the polars have no
common component. Do not try to prove properness for the entire P-only
coefficient family; the existing common-component control already refutes it.
The actual difficult steps are source coverage and the numerical boundary
constraints, not this consequence of the full Keller identity.

### Opposite point: separate the fixed exceptional contribution

Define the rectangle chart

    Psi(s,y)=s^M P(1/s,y),       H=M Psi-s Psi_s,  B=Psi_y.

At the projective opposite point, let

    F_op(s,Y)=s^(D-1) P_x(1/s,Y/s),
    G_op(s,Y)=s^(D-1) P_y(1/s,Y/s).

The literal substitution Y=s*y gives EXACTLY

    F_op(s,s*y)=s^N H(s,y),
    G_op(s,s*y)=s^(N-1) B(s,y).

The degrees in Y are N,N-1 with leading coefficients M,N at s=0; likewise
H and B have those degrees in y with unit leading coefficients at s=0.
The standard scaling/product definition of the resultant therefore gives
an exact polynomial identity, not merely an order estimate:

    Res_Y(F_op,G_op)
        =s^(N(N-1))*Res_y(H,B).                            (2.2)

At s=0 the original opposite polars have only the common root Y=0. If
A(y)=Psi(0,y), then H(0,y)=M A(y), B(0,y)=A'(y). Consequently

    I_opposite=N(N-1)+B_extra(P),
    B_extra(P)=ord_s Res_y(H,B)
             =sum_(A(alpha)=A'(alpha)=0) i_(0,alpha)(H,B). (2.3)

The norm formula includes every branch and multiplicity. A simple root of A
contributes no extra intersection. Roots colliding merely change the local
algebra; they are not removed from this identity. The leading coefficients
are units, so there is no omitted y=infinity root in this blowup chart.

Combining (2.1)--(2.3),

    L_aff=(D-1)^2-I_primary-N(N-1)-B_extra(P).              (2.4)

If the primary theorem in the companion note applies, this simplifies to

    L_aff=(M-1)(N-1)+M*k+b-B_extra(P).                     (2.5)

For M=4,N=6,k=2,b=1, the required value of B_extra for a submersion is 24.
For the sparse seed B_extra=(M-1)(N-1), leaving M*k+b affine critical length.
For M=4,N=38,k=10,b=9, the required extra capacity is 111+49=160; the primary
order 115 by itself does not exclude such a capacity.

**The remaining P-side theorem is now precise:** prove that actual native
source data cannot attain B_extra=(M-1)(N-1)+M*k+b, or use the mate to exclude
sources that do attain it. None of the preceding identities supplies that
inequality. A source-to-canonical-family implication remains separately open.

The shared checker verifies (2.2) on three exact rectangles (including a
squarefree A and the sparse q3 member) and the symbolic simplification (2.5).
The universal argument is the written resultant and Bezout derivation, not
those examples. Standard projective Bezout is an explicit classical input.

## 3. A more concrete P,Q coupling: multiplication matrices of mixed polars

Retain P's primary chart. Let d_Q=deg Q and homogenize its derivatives to
common degree d_Q-1, calling the chart polynomials F_Q and G_Q. The full
Keller equation homogenizes to

    F*G_Q-G*F_Q=kappa*sigma^S,      S=D+d_Q-2.              (3.1)

When lc_X(F) is a unit at sigma=0 and deg_X F=n, divide F by that unit and
work in the finite free algebra

    A=C[[sigma]][X]/(F/lc_X(F)),       rank(A)=n.

Modulo F, (3.1) yields a matrix factorization for literal multiplication:

    M_G * M_(F_Q) = -kappa*sigma^S I_n.                    (3.2)

In particular

    Norm(G)*Norm(F_Q)=(-kappa)^n*sigma^(S*n),
    I_primary + ord_sigma Norm(F_Q)=S*n.                 (3.3)

The equality with I_primary uses the local-root and unit-leading checks in
section 1. Equation (3.2) contains more structure than the determinant alone.
If e_1<=...<=e_n are the Smith orders of M_G over C[[sigma]], then

    0<=e_i<=S,
    SmithOrders(M_(F_Q))=(S-e_n,...,S-e_1).                (3.4)

This follows by writing M_(F_Q)=-kappa*sigma^S M_G^(-1) over C((sigma));
left/right unimodular factors preserve integral Smith orders. No branch is
replaced by a generic simple root. The identity is a necessary consequence of
Keller, NOT a new contradiction merely because it has a matrix form.

The useful next calculation is RESTRICTED IMAGE, not another scalar count:

    V_Q (actual native polynomial coefficients)
        -> A / sigma^L A,
    Q -> class of its homogenized Q_x.

The right side of (3.2) forces a specific element
-kappa*sigma^S/G whenever it is integral. First test integrality by Smith
orders; then test whether this element is in the image of the ACTUAL native
Q coefficient map, retaining common leading face, linked tails and all
previous equations. With P fixed this map is linear in Q. A left syzygy of
that image can yield a real compatibility obstruction. For parametric P,
work over the earlier coefficient quotient/localization and retain rank-drop
strata; fraction-field rank is not enough.

A finite incompatible truncation is a valid necessary-condition exclusion.
A compatible truncation does not construct Q. Even an exact solution modulo
F alone need not solve the full Keller equation: reconstruct Q and check
(3.1), or prove the remaining divisibility/remainder step. Do not invent a
mate for a P-only control. The arbitrary degree/support of Q is still a
uniformity problem, not solved by a bounded linear system.

Mandatory control: the genuine automorphism

    P=x+(y+x^2)^2,      Q=y+x^2

has n=3, S=4. The exact multiplication matrices have Smith orders
(1,4,4) for G and (0,0,3) for F_Q; their product is -sigma^4 I_3.
Replacing Q by Q^2 violates the constant-Jacobian identity, as it should.
This is checked in the companion script without applying Keller assumptions
to a shadow. Compare (3.2) with existing R17/R19/R27 calculations before
claiming a new independent restriction. R28 native polar torsion is a global
C[P]-module statement; the present local DVR algebra is a different interface,
not a substitute for its componentwise polynomial-descent obstruction.

## 4. Keep the geometry interfaces, but stop proving them repeatedly

Notes 68/69 already supply the reviewed reduced-germ formula

    2*delta=J-m+b_local,

with prescribed polar, normalized ramified branches, and fiber labels.
They also supply the conditional normalization/Riemann-Hurwitz combination
with the affine ramification correction. Use these interfaces on the actual
source when it helps bound B_extra. Do not restart their arithmetic derivation.
A fixed invariant, a parameter count, or a familiar identity is not evidence
that the remaining attainable-capacity bound holds.

When using fibers, preserve the value c and each critical value K_gamma.
The branches of the polar, the branches of the fiber, and the global fiber
components are different indexing sets. The projective formula in section 2
counts gradient intersection; applying delta additionally needs reduced fiber
equations and their normalization. Never transfer floor(N/2) to a ramified
polar branch. The existing delta=3 control remains compulsory.

## 5. Practical CAS plan: expose the mechanism before expanding

1. Build the canonical kernel by the weight-band divisibility basis in the
   companion theorem, not by a huge undifferentiated nullspace. For all edge
   components use (Z0^g-1)^s, not (Z0-1)^s. Compare with the original jet matrix
   on small instances to catch a changed definition.
2. Separate the exact projective cover sigma=t^a from the terminal source
   chart, where sigma=t^a/(1+t^(ak)*w). A unit preserves a valuation but not
   every derivative or source coefficient.
3. Factor by distinct leading clusters before Hensel expansion. Repeated
   roots within one cluster can stay in a finite local algebra. A multiplication
   determinant counts them without choosing individual Puiseux roots.
4. Normalize the relevant polynomial to monic using a PROVED unit. For a DVR,
   ord(det multiplication) is the length of its cokernel: diagonalize over the
   PID/DVR (Smith form) and sum the elementary-divisor exponents. This gives a
   direct algebraic proof of the norm/intersection adapter. Unit scaling,
   localization to the desired root cluster, and finite freeness must be proved.
5. Preserve leading resultant coefficients, not only their orders. The theorem
   supplies an explicit coefficient proportional to lambda^(a(r-1)); a
   different value is a strong diagnostic for cover, branch, or sign errors.
6. Exact generic coefficient examples are controls only. Perturbations with
   all basis coefficients nonzero are still single points, not proofs on the
   full parameter space. A one-component nonprimitive control is not an
   all-component control. A large source weight is not a certified Keller
   passport.
7. Do not run repeated whole-ideal lexicographic eliminations while a norm,
   low-degree subresultant, or a coefficient-linear Q problem is available.
   Record the predicted implication, the ideal/ring/localization, exact input,
   output assertion and degree-drop strata. No-real-root output is not complex
   emptiness; a timeout is not a result.

## 6. Luna handoff and review priorities

First assign a fresh Luna Max mathematical reviewer to the canonical proof.
Ask specifically for an independent all-root argument, not only the checker.
A second Luna may derive it by local finite-algebra norms rather than Puiseux
roots. If valid, register the exact author theorem and its reviewed scope in
the canonical graph and connect it to note 70. Do not promote translated or
arbitrary-RNS applicability with it.

In parallel review the rectangular-budget identity and connect it directly
to the existing opposite chart. Then choose between a genuinely prefix-uniform
source normal form (companion section 7), an attainable B_extra bound, or the
actual-Q restricted-image test. Do not open another partition catalogue merely
because the primary theorem is now better understood.

A useful failure is an exact source violating a stated intermediate theorem;
record the smallest such control and repair the statement. An incompatibility
between a convenient parameterization and all-source coverage should lead to
an enlarged family, not silently stronger hypotheses. Escalate to Astra only
under AGENTS.md's repeated-failure or architecture-pivot rule. All new claims
return to fresh Luna review; Astra is not the referee.

For ../jc2-formal, prioritize: the weight-band kernel equivalence; generic
resultant scaling; the finite-free norm/length adapter; moving-center derivative
cancellation; the explicit opposite-resultant identity; and the mixed-polar
matrix identity. They are reusable regardless of whether JC2 closes. State
source-existence, complete-branch and global curve hypotheses explicitly.
Do not encode the eventual B_extra bound, or membership of arbitrary RNS
sources in the canonical family, as an axiom or a hidden provider.

## 7. Provenance and limits

Repository basis: notes 09, 44/45, 60/61, 64/66, 68/69, 70/71 and the
uniform-bridge guide; R28 `02-native-polar-torsion.md`. During preparation,
main advanced to 6ce4739: notes 73/75 repaired the cofactor spelling, notes
74/76 added a CONDITIONAL leading-face coupling, and notes 74/77 added further
primitive controls. Preserve them. The new face inequalities and finite-root
hypothesis remain unconstructed; none of this handoff erases that gap.

Primary-source interfaces inspected: Gwozdziewicz--Lenarcik--Ploski,
arXiv:0901.1552v1 section 1.2 and Lemma 2.1/Property 2.4;
https://arxiv.org/html/0901.1552v1
Stacks Project 0C1B (Riemann-Hurwitz, nonconstant/generically etale maps) and
0C1R (normalization quotient and delta lengths):
https://stacks.math.columbia.edu/tag/0C1B
https://stacks.math.columbia.edu/tag/0C1R
These are classical inputs, not claimed new obstructions. The new family proof,
rectangular scaling and mixed-polar deductions above are author work requiring
review. No literature novelty audit or complete Lean port is claimed.
