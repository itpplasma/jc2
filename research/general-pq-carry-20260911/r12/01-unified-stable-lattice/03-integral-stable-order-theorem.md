# An integral stable-order theorem, without reducing coefficient schemes

2026-09-16. PROVED below means author proof supplied; independent review
pending. This repairs the false identification of a derivative-generated
module with an algebra. It does not manufacture a stable lattice from the
H9/H10 source equations.

## 1. Differential ideals over a literal coefficient algebra

Let R be any commutative Q-algebra and A=R[q]. If an ideal I of A is stable
under partial_q, then

    I=(I intersect R)*A.                                  (1)

For f in I, the finite Taylor identity

    f(0)=sum_(j>=0) (-q)^j/j! * partial_q^j(f)

places its constant coefficient in I. Apply the same identity to every
derivative of f to extract each coefficient. This proves (1) with no
assumption that R is a domain or reduced. With several polynomial
coordinates, apply the argument to each coordinate in succession.

A useful stronger certificate statement does not require division by the
source. Suppose kappa in R and I is stable under kappa*partial_q. If I
contains a monic polynomial h(q) of degree b, then

    (kappa*partial_q)^b h=b!*kappa^b in I,
    hence kappa^b in I.                                   (2)

The exponent b cannot be replaced by one without an additional argument.
When kappa is a unit, (2) says I=A. This is an identity in the original
ideal, not membership only in its radical.

## 2. Fitting ideals retain connections, rank drops and nilpotents

Let M be a finitely presented A-module with a connection for an R-derivation
v of A: an additive map nabla satisfying

    nabla(a*m)=v(a)*m+a*nabla(m).

No flatness or freeness of M is assumed. Every Fitting ideal of M is
v-stable.

**Proof.** Choose a finite presentation A^h --U--> A^g -> M -> 0.
Lift nabla on the g chosen generators to v+C on A^g. The relation module
is preserved, so for some h-by-h matrix B one has

    v(U)+C*U=U*B.                                        (3)

Differentiate a minor of U by the determinant product rule. By (3), its
derivative is a sum of the same-size minors obtained by row or column
replacement, with coefficients in A. Thus the ideal of minors of each
size is preserved. These are the Fitting ideals. QED.

This proof uses an actual finite presentation, not a generic kernel basis.
Fitting ideals commute with arbitrary base change of that presentation.
For example, a presentation unimodularly equivalent to diag(lambda,lambda)
has Fitt_0=(lambda^2), Fitt_1=(lambda). Neither ideal is replaced by its
radical, including after the base change lambda^2=0.

## 3. Finite stable orders are etale over a monic discriminant model

**Theorem 4 (integral stable-order theorem).** Let R be a noetherian
Q-algebra, A=R[q], and let C be a finite A-algebra. Let Delta in A be
monic. Assume C[Delta^-1] is finite etale of constant rank d over
A[Delta^-1], and that C carries an R-derivation v with v(q)=1.
Then C is finite etale of rank d over A.

**Proof.** C is finitely presented as an A-module because A is noetherian.
Its derivation is a connection. By section 2 all its Fitting ideals are
partial_q-stable. The rank-d localized module has

    Fitt_(d-1)(C)[Delta^-1]=0,
    Fitt_d(C)[Delta^-1]=A[Delta^-1].

Since Delta is monic it is a nonzerodivisor of A. The first equality
therefore gives Fitt_(d-1)(C)=0. The second implies Delta^b belongs to
Fitt_d(C) for some b. That is a monic polynomial, so (2) with kappa=1
gives Fitt_d(C)=A. The finite-presentation Fitting criterion now gives
that C is locally free of rank d.

The finite A-module Omega_(C/A) has the induced connection

    nabla(c*d c')=v(c)*d c'+c*d(v(c')).

This is well-defined: v carries A to A, so the relation d(a)=0 for a in A
is preserved. Since C[Delta^-1] is etale, Omega[Delta^-1]=0. Thus Fitt_0
of Omega contains a power of Delta. It is partial_q-stable by section 2,
so (2) makes it the unit ideal. Hence Omega=0. Finite locally free and
unramified gives finite etale, as claimed. QED.

All conclusions are module and ideal identities over R. In particular the
proof includes nonreduced coefficient rings and rank-drop candidates: it
excludes rank drops by the actual Fitting ideals, not by testing geometric
ranks. Colliding branch values are not required to remain distinct.

With v(q)=kappa instead, the same proof applies after the EXPLICIT base
localization R->R[kappa^-1]. Before this localization it gives the exact
power certificates (2) in the relevant Fitting ideals whenever their
monic annihilator powers have been supplied. It does not assert C was
etale at a nilpotent nonunit kappa.

The hypotheses include a monic discriminant model. Existence of that model
uniformly across every actual H9/H10 coefficient stratum has not been
proved here and is not smuggled into this theorem as genericity.

## 4. Repair: construct an algebra from a finite stable module

Assume R,A,Delta as above and let N be a finite locally free A-algebra of
rank d such that W=N[Delta^-1] is finite etale over A[Delta^-1]. Let v be
the R-derivation of W lifting v(q)=kappa. Suppose there is a finite
A-submodule Lambda in W with

    N subset Lambda,             v(Lambda) subset Lambda. (4)

Do NOT assume Lambda is multiplicatively closed. Define its actual
multiplicative stabilizer

    C_Lambda={z in W : z*Lambda subset Lambda}.            (5)

**Theorem 5.** C_Lambda is a finite A-algebra, is v-stable, and

    C_Lambda[Delta^-1]=W.                                 (6)

After inverting kappa it is finite etale of rank d over A[kappa^-1].

**Proof.** Because 1 is in N and therefore in Lambda, multiplication gives
an injective A-linear map C_Lambda -> End_A(Lambda). The latter is finite
as an A-module: choose finitely many generators of Lambda and inject its
endomorphisms into a finite direct sum of Lambda. A is noetherian, so the
submodule C_Lambda is finite. Its definition makes it an algebra with unit.

Choose M with Lambda subset Delta^-M N. For n in N and l in Lambda,
Delta^M*n*l belongs to N and hence to Lambda. Thus

    Delta^M N subset C_Lambda subset W,

which proves (6). For z in C_Lambda and l in Lambda,

    v(z)*l=v(z*l)-z*v(l) in Lambda.

Hence v(z) belongs to C_Lambda. After inverting kappa, kappa^-1 v is the
required derivation in Theorem 4; that theorem gives the final conclusion.
QED.

No normalization of R, fraction field of R, generic matrix pivot, or
reduction of R occurs. We do not claim that formation of C_Lambda itself
commutes with arbitrary base change. The theorem is instead valid over
every R with the specified data, and its conclusion is proved there.

## 5. Why normalization and a finite order must remain distinct

Even over a field, a finite ramified ORDER can have a finite stable
normalization: take N=K[q,s]/(s^2-q^2), whose normalization is A x A.
The latter has the coordinatewise derivative, while Omega_(N/A) is
nonzero at q=0. Thus the theorem's conclusion is about C_Lambda, not
about an arbitrary initial order N. In a genuine separable FIELD
extension, when N is the integral closure of A, a finite etale full order
is normal and must coincide with that integral closure. That extra
normalization fact is used only in the separately stated field theorem.

Likewise R10's finite contact algebra R[z]/(B), with B' a unit modulo B,
is etale over R by its contact-source Bezout identity. It is NOT the
normalization of the original generic-P map Q and its zero different
cannot be transferred to the latter without a comparison theorem.

## 6. Relation to the affine marked source

Theorem 3 of note 01 constructs an explicit nonlinear source obstruction
on monic polynomial models. Theorems 4-5 give the general integral
algebraic repair needed when the proposed bounded object is only a module.
Neither theorem makes the unchanged marked class c0+kappa*c1 equal to
kappa times a constant class. The original mark normalization, homogeneous
correction columns and nonlinear incidence equations must still be carried
through the lattice-construction map.

The missing universal producer is: obtain data satisfying (4) from those
COMPLETE literal marked equations on every retained stratum, or prove the
weaker field-valued derivative-growth bound in note 02 and give a faithful
scheme-level certificate. This is an additional theorem, not a consequence
of (3), finite normalization, the existence of the polynomial Keller frame,
or the mere fact that the raw U1 coefficient matrix is finite.

## 7. Primary mathematical references

The connection/minor and Taylor calculations above are proved in full.
Standard finite-presentation facts used are the Fitting ideal construction
and base-change rule (Stacks Project, tags 07Z6 and 07ZA), and the Fitting
criterion for finite locally free modules (tag 0C3C). Finite flat plus
unramified implies etale (the usual finite-presentation characterization).
References are background algebra, not external claims of JC2 progress.
