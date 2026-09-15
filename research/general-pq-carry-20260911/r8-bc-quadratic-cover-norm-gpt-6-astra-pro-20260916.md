# R8-4: quadratic-cover norm and spectral divisor splitting

**Hypotheses and scope.** Work over C in the FULL corrected normalized GGV
system with m=mu3=0, b*c!=0, d>=4, q monic of degree d,
q(0)=q'(0)=0, deg A=2d, A(0)=0, A'(0)=b and [y^2]A=c.
Both roots of F_d(a)=(6-8d)a^2-3a+3/8 are retained. Put

    D=A/y,                 S=q/y,
    H=4D'-2(D-b)/y+3S^2.                                  (1)

Every result below is **AUTHOR PROOF, unreviewed**. The terminal bc!=0
exclusion is not claimed.

    TERMINAL CLAIM: no full bc!=0 solution for every d>=4, both roots
      and both m strata.
    ESTABLISHED: the corrected original square and the m=0 complementary
      factor identity; previous Mason and rational-map budgets.
    NEW CLAIM: the full m=0 equation is an exact norm on a quadratic
      cover; the two sheets are coprime away from the unique branch
      point; when gcd(D,H)=1 the divisor D has an exact degree-(2d-1)
      spectral half-factor of the explicit norm polynomial.
    FIRST GAP: exclude the possible spectral half-factor, or exclude the
      complementary multiple-root locus when gcd(D,H)!=1.
    FALSIFIER: failure of the original-square identity, an additional
      common sheet root, or incorrect branch multiplicity bookkeeping.
    FORBIDDEN: infer that D and H are coprime; infer that P is squarefree;
      positivity of complex roots; reduction of m!=0 to this cover.
    CHECK: check_r8_bc_quadratic_cover.py, symbolic original-square oracle,
      resultant/gcd certificate and leading-degree check, <55 seconds.

Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

## 1. The exact complementary equation from the original square

With A=yD and q=yS, direct substitution in the ORIGINAL corrected square
at m=0 gives

    E = -(y^3/8) * (8 D H - R),
    R = 3yS^4+12bS^2+16bc.                               (2)

Thus every full solution satisfies

    8 D H = 3yS^4+12bS^2+16bc.                           (3)

This re-derives the complementary identity without a quotient argument.
The apparent pole in (1) is removable because D(0)=b and D'(0)=c.
Moreover deg D=2d-1. The leading coefficient of H is

    (8d-6)a+3.

The leading equation gives

    a((8d-6)a+3)=3/8,                                    (4)

so deg H=2d-2 at BOTH roots.

## 2. Pass to the discriminant cover

Introduce the quadratic cover

    z^2 = 1 - (4c/(3b)) y,
    y = (3b/(4c))(1-z^2).                                (5)

It is legitimate because bc!=0. Define the explicit polynomial

    P(z) = 2b + (3b/(4c))(1-z) S(y(z))^2.                 (6)

Since S is a polynomial of degree d-1, P has degree 4d-3. Equivalently,
with W=yS^2=q^2/y,

    (1+z)P(z)=W+2b+2bz,
    (1-z)P(-z)=W+2b-2bz.                                 (7)

The right side of (3), after multiplication by y, factors as

    3W^2+12bW+16bcy
      =3(W+2b+2bz)(W+2b-2bz).                            (8)

Using y=(3b/(4c))(1-z^2), cancel the factor 1-z^2 in (7)-(8).
This proves the global norm identity

    P(z) P(-z) = (2b/c) D(y(z)) H(y(z)).                  (9)

No root configuration, squarefreeness or genericity assumption enters.
Equation (9) is the promised global object on the double cover.

## 3. The two sheets have only one possible common root

**Lemma 1.** In C[z],

    gcd(P(z),P(-z)) is 1 or z.                            (10)

It is z exactly when P(0)=0.

Proof. Subtract the two sheets:

    P(z)-P(-z)=-(3b/(2c)) z S(y(z))^2.                   (11)

If a common root zeta is nonzero, (11) forces S(y(zeta))=0. But then
(6) gives P(zeta)=2b!=0, contradiction. Hence every common root is z=0.
If P(0)=0, (6) gives S(y(0))^2=-8c/3, which is nonzero. Substitution in
(11) gives P(z)-P(-z)=4bz+O(z^2), so the common factor has order exactly
one. QED.

This is stronger than saying the product in (9) is even: it says all
nonbranch roots choose a UNIQUE sheet.

## 4. Spectral splitting when D and H are coprime

Set N=2d-1 and y0=3b/(4c), the branch value z=0.

**Theorem 2.** Assume in addition gcd(D,H)=1 in C[y]. Then there are
polynomials U,V in C[z] and nonzero constants delta,eta,kappa such that

    deg U=N,       deg V=N-1,
    D(y(z)) = delta U(z)U(-z),
    H(y(z)) = eta   V(z)V(-z),
    P(z)    = kappa U(z)V(z).                             (12)

The factors retain every multiplicity of D and H. No squarefreeness is
needed.

Proof. Let alpha be a root of D of multiplicity e. Since D and H are
coprime, H(alpha)!=0. If alpha!=y0, the cover has two distinct preimages
+zeta,-zeta and y-y(alpha) is a local parameter at each. Hence the right
side of (9) has multiplicity e at each preimage. By Lemma 1 the two sheet
polynomials are coprime there, so exactly one of P(z),P(-z) has a zero of
multiplicity e at +zeta. Choose the corresponding signed preimage and put
(z-zeta)^e into U. Its reflected factor in U(-z) supplies the other
preimage. If alpha=y0, D(y(z)) has order 2e at z=0. Equation (9) and the
coprimality of D,H give ord_0 P=e; put z^e into U. Thus each degree-e root
of D contributes exactly e to deg U, and deg U=deg D=N.

Perform the identical construction for roots of H, putting their chosen
sheet factors into V. It gives deg V=deg H=N-1. Every zero of P occurs
above a zero of D or H by (9), and the multiplicities just constructed
exhaust

    deg U+deg V=N+(N-1)=4d-3=deg P.

Therefore P=kappa UV. Reflecting and comparing (9) gives the two norm
identities in (12), up to nonzero constants. QED.

For squarefree D in this coprime sector, U has one simple selected root
over every D-location. Thus the many-simple-root problem becomes a
factor-selection problem for the ONE explicit polynomial P, rather than
independent local CRT data.

## 5. Exact fallback when D and H are not coprime

**Corollary 3.** If alpha is a common root of D and H, then at a preimage
of alpha the polynomial P has a multiple root. If alpha!=y0, exactly one
of the two sheets over alpha is a multiple root of P. At alpha=y0,
P has multiplicity ord_alpha(D)+ord_alpha(H)>=2 at z=0.

Proof. Away from z=0 the sheet polynomials are coprime by Lemma 1. If D
and H have multiplicities e,f>=1 at alpha, the right side of (9) has
multiplicity e+f at each preimage. Hence one sheet has that multiplicity.
At z=0, y-y0 is a unit times z^2, so the right side has order
2(e+f)=2 ord_0 P. QED.

Consequently Route B has a sharp dichotomy:

1. gcd(D,H)=1: prove the degree-N spectral factor U in (12) cannot occur;
2. gcd(D,H)!=1: attack the explicit multiple-root locus of P.

Neither branch is silently assumed empty here. The second branch is a
strictly smaller discriminant locus and can be fed to multiplicity /
ramification methods; the first is the natural global-divisor problem.

## First gap

Use the differential definition of H to constrain the spectral factor U.
The norm identity alone permits arbitrary factor selections. A promising
next invariant is the logarithmic derivative of U at its selected roots:
differentiating D=delta U(z)U(-z) converts D'(alpha) into
U'(zeta)U(-zeta), while P=kappa UV supplies the complementary value.
The full equation then becomes a Bethe/Stieltjes-type equation for the
selected roots. A global sum or resultant of those equations must still
be shown nonzero. General m!=0 remains outside this cover.

## Controls

The checker derives (2) from the original square, not from (3), proves
(9) symbolically, computes the resultant of P and P-P(-z) with respect to
S^2, and checks the branch multiplicity coefficient. Equation (4) is
checked modulo the leading equation. Replay: 10 PASS, 0 FAIL, 0.071 s.
The triangular automorphism, Jacobian-zero composition and Abhyankar
brackets are executed and remain outside the hypotheses. The completion,
finite-row, near-Keller and extreme-row controls have no asserted map to
this normalized ODE and remain scope-only. No rational Groebner basis,
independent review, repository-wide gate or status promotion is claimed.
