# Degree-one and all four inverse identities: complete assembly, conditional input

2026-09-16. AUTHOR-PROOF of the elementary assembly; independent review pending.
CONDITIONAL INPUT: C(x,y)=C(P,Q). This lane has NOT proved that input for
an arbitrary prepared polynomial Keller pair. This file is not a final
degree-one theorem disguised by its title.

## 1. Coprime target polynomials remain coprime after Keller pullback

Let phi:C[U,V]->C[x,y] send U to P and V to Q, with J(P,Q)=kappa!=0.
The nonzero Jacobian implies algebraic independence, hence phi is injective.
For completeness, a nonzero polynomial relation of minimum total degree
would, after differentiating and inverting the Jacobian matrix, yield two
relations from its partial derivatives of smaller degree. Characteristic
zero then forces the original relation to be a nonzero constant, impossible.

**Lemma CP.** If a,b in C[U,V] are coprime and nonzero, their pullbacks
are coprime in C[x,y].

**Proof.** If an irreducible r divided a(P,Q) and b(P,Q), the contraction
phi^-1((r)) would be a prime containing a,b. It cannot have height zero
or one, since a,b are coprime in the two-dimensional UFD C[U,V]. It is
therefore maximal, and over C has form (U-u,V-v). Thus r divides BOTH
P-u and Q-v. Writing P-u=rP1,Q-v=rQ1 shows that r divides
J(P,Q), contradicting its nonzero constant value. QED.

This is stronger than a dominant-map claim: the Keller constant forbids
a common contracted divisor. For P=x,Q=xy the conclusion fails, exactly
as its nonconstant Jacobian x allows.

## 2. Construct the polynomial inverse from the degree-one input

Assume explicitly L=C(P,Q). Express x and y as reduced rational functions
in the algebraically independent target generators:

    x=a(P,Q)/b(P,Q),     y=c(P,Q)/d(P,Q),
    gcd(a,b)=gcd(c,d)=1.                                   (1)

Their existence follows from the stated field equality. Coprimeness after
pullback and the fact that x,y are polynomials imply that b(P,Q),d(P,Q)
are units. Injectivity of phi then forces b,d to be nonzero constants.
Define the actual polynomials

    A(U,V)=a(U,V)/b,      B(U,V)=c(U,V)/d.                  (2)

Equations (1)-(2) prove the two LEFT identities separately:

    A(P,Q)=x,              B(P,Q)=y.                        (3)

Now form C(U,V)=P(A(U,V),B(U,V))-U. Its substitution at (P,Q) equals
P(x,y)-P(x,y)=0 by (3). Injectivity of phi forces C=0. Separately the
same argument for D(U,V)=Q(A(U,V),B(U,V))-V gives D=0. Thus

    P(A,B)=U,              Q(A,B)=V.                        (4)

All four polynomial identities follow, with no rational inverse substituted
for a polynomial one and without assuming a right inverse from a left one.

For a pair given by exact computable coefficients, the expressions may be
recovered by the graph ideal (U-P(x,y),V-Q(x,y)): a lexicographic Groebner
basis eliminating x,y yields x-A(U,V),y-B(U,V) once the degree-one input
has been established. This is a constructive assembly, not a claimed
algorithm deciding the missing unrestricted field equality.

## 3. Explicit infinite family with the four identities already produced

For any integers n,k>=1 and kappa in C*, take

    P=x+y^n,       Q=kappa*y+P^k.

Then the polynomials

    B(U,V)=(V-U^k)/kappa,
    A(U,V)=U-B(U,V)^n

satisfy A(P,Q)=x, B(P,Q)=y, P(A,B)=U and Q(A,B)=V separately by direct
substitution. These are controls, not prepared counterexamples. Arbitrarily
large n,k are allowed; no degree cap is used in the displayed proof.

## 4. Exact terminal status

Notes 01-04 establish local cancellation, an exact individual transverse
residue image, polynomial boundary values, full higher-moment actions and
an original-field eigenfunction falsifier. They do not prove T empty or
[L:C(P,Q)]=1 for arbitrary prepared pairs. Accordingly no polynomials A,B
for an unspecified arbitrary pair are claimed to have been produced here.
The unconditional formulas in section 3 and the conditional construction
in section 2 have deliberately different evidence scopes.

`check_eigen_inverse.py` checks 30 nonunit-kappa composed-shear examples,
all four identities separately, coprime pullbacks, an exact graph-ideal
Groebner assembly, and the non-Keller denominator countercontrol. The
combined eigenfunction/inverse suite has 221 assertions PASS. A finite
checker does not certify the missing field-degree hypothesis.
