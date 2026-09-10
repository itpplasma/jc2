# What a square-free proof would actually have to establish for JC2

10 September 2026. AUTHOR PROOF, independent review pending. This is an exact
interface for auditing an external argument, NOT a newly solved producer or a
request to reopen the existing nodal-line programme. It is subordinate to
PLAN.md and preserves the concurrent Magnus/Laurent work.

## 1. Two cofactors, with the original plane retained

Let F=(P,Q):C^2->C^2 be a polynomial Keller map of degree at most d. Let q_x
and q_y be irreducible equations for the Zariski closures of the images of
the ORIGINAL lines x=0 and y=0, respectively. These are curves: the invertible
Jacobian makes the derivative of each line restriction nonzero everywhere.
The divisor-block proposition in squarefree-audit.md gives

    q_x(P,Q)=x c_x(x,y),     q_y(P,Q)=y c_y(x,y),               (1)

where neither cofactor is zero, x does not divide c_x, and y does not divide
c_y. Each pullback is square-free; its other factors are not thereby excluded.

**Proposition CL.** F is a polynomial automorphism if and only if BOTH
c_x and c_y are nonzero constants.

**Proof.** If the cofactors are constants, put

    g_1(U,V)=q_x(U,V)/c_x,     g_2(U,V)=q_y(U,V)/c_y.

Then g_1(P,Q)=x and g_2(P,Q)=y. Substitute (P,Q) into
P(g_1(U,V),g_2(U,V))-U and Q(g_1(U,V),g_2(U,V))-V. Both substitutions are
zero. Pullback C[U,V]->C[x,y] is injective, so both target polynomials are
zero. These are all four required inverse identities, without properness
or a field inverse being assumed. Conversely, under an automorphism the
source line x=0 maps to the curve defined by its inverse first coordinate;
that coordinate is irreducible, being the image of an irreducible under a
ring automorphism. Thus q_x(P,Q) is a nonzero scalar times x. The same
argument applies to y.

One may take deg q_x, deg q_y <= d. Indeed each image has a polynomial
parametrization of degree at most d. Homogenizing that parametrization to its
actual maximum degree gives a morphism P^1 onto the projective curve; it is
base-point-free because at least one coordinate has that degree. Pulling back
a general line gives

    (degree of parametrization onto its image) * (degree of image) <= d.

This proves the bound without assuming the parametrization injective.
Consequently CL produces an inverse of degree at most d directly.

Square-free preservation says only that the blocks in (1) have multiplicity
one. Square-free extraction recovers an entire block, not the selected x or y
factor. A proposed argument must supply the missing **constant-cofactor**
conclusion (or another genuinely sufficient statement), not repeat either
automatic property. No proof of constant cofactors for arbitrary F is given
here. CL is an equivalence with an unresolved premise, not terminal progress.

## 2. Exact interface to the coefficient-ring producer

Normalize F(0)=0, DF(0)=Id. In the full rational coefficient ring C_d, let I_d
contain every coefficient of det DF-1, let G_[d] be the formal inverse cutoff,
and set r_d=[V^(d+1)](F(G_[d])-Y)_2.

If a plane-specific external theorem proved CL's constant cofactors for
EVERY degree-at-most-d normalized Keller pair, its constructed inverse would
have degree at most d by Section 1. Formal uniqueness identifies it with
G_[d]; hence r_d vanishes on every complex zero of I_d. The Nullstellensatz
then implies r_d belongs to radical(I_d C). Since all input polynomials have
rational coefficients, a finite identity r_d^N=sum a_beta J_beta over C
can be descended to Q: on its finite coefficient support this is a consistent
linear system with rational coefficients and right-hand side, and rational
row reduction produces a rational solution.

This explains how an ACTUAL global plane theorem would feed our exact
first-tail producer. It does not manufacture that theorem, a certificate
exponent, or reducedness of the universal coefficient quotient. The converse
from all-degree first-tail certificates is already the native JC2 core and
is not re-proved or strengthened by this adapter.

## 3. No need to complete unrestricted HC4 first

For any polynomial two-sided plane inverse g of F, write

    Phi(X,U)=grad(U dot F(X))=(DF(X)^T U,F(X)),
    H(p,Y)=(g(Y),Dg(Y)^T p).

The chain-rule identities Dg(F(X)) DF(X)=Id and DF(g(Y)) Dg(Y)=Id give
H(Phi(X,U))=(X,U) and Phi(H(p,Y))=(p,Y). Both maps are polynomial. The
Legendre polynomial is L(p,Y)=p dot g(Y), whose gradient in target order
(p_1,p_2,Y_1,Y_2) is H.

Conversely, a polynomial inverse H of Phi gives a plane inverse from its
first two components at p=0: Phi(X,0)=(0,F(X)) gives one composition and
Phi(H(0,Y))=(0,Y) gives the other. Thus this doubled sector is exactly the
JC2 mission. Other HC4 sectors are not prerequisites. This elementary
adapter is re-derived here for completeness; no historical novelty is claimed.

## 4. Another caution when reading the companion claims

Matrix nilpotence and the Keller condition of a cubic-linear map must not
be conflated. For example

    B=[[2,-1],[4,-2]],       B^2=0,
    F_B(x,y)=(x+(2x-y)^3, y+8(2x-y)^3)

satisfies

    det DF_B=1-18(2x-y)^2,

not a nonzero constant. Generally DF_B=Id+3 diag((BX)_i^2) B; nilpotence of
B alone is insufficient. This is an exact two-variable countercontrol to
that shortcut, NOT a Keller counterexample. Since the 2026 SSRN text was
not retrieved, no claim is made that its author actually commits this error.
Check the full hypotheses, quantifiers, and ambient ring before using it.

## Evidence and provenance

Run `python check_squarefree_controls.py`. The original script replays the
split-divisor control, the nilpotent-matrix countercontrol, and all four plane
and eight doubled inverse identities for a nonlinear two-shear automorphism.
Its 60 checks are finite calibrations, not proofs of the universal premise.
The general arguments above were self-checked only. Sources for the older
square-free/factorial distinction are recorded in squarefree-audit.md; no
external code or proof prose is copied. The inaccessible 2026 leads remain
quarantined. The current mathematical producer is still arbitrary-degree
mixed-layer polynomial compatibility, as stated in the live JC2 dashboard.
