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
      spectral half-factor of the explicit norm polynomial; D and H can
      never share the branch point.
    FIRST GAP: exclude the possible spectral half-factor, or exclude the
      complementary nonbranch multiple-root locus when gcd(D,H)!=1.
    FALSIFIER: failure of the original-square identity, an additional
      common sheet root, or incorrect branch multiplicity bookkeeping.
    FORBIDDEN: infer that D and H are coprime; infer that P is squarefree;
      positivity of complex roots; reduction of m!=0 to this cover.
    CHECK: check_r8_bc_quadratic_cover.py, symbolic original-square oracle,
      resultant/gcd certificate, branch derivative and leading-degree check.

Branch: worker/r8-bc-many-point-gpt-6-astra-pro-20260916.
Main read: 4a7add6104d021c2f2f3b0e903f66d15096b56c9.

## 1. The exact complementary equation from the original square

With A=yD and q=yS, direct substitution in the ORIGINAL corrected square
at m=0 gives

    E = -(y^3/8) * (8 D H - R),
    R = 3yS^4+12bS^2+16bc.                               (2)

Thus every full solution satisfies

    8 D H = 3yS^4+12bS^2+16bc.                           (3)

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

Define the explicit polynomial

    P(z) = 2b + (3b/(4c))(1-z) S(y(z))^2.                 (6)

Since S has degree d-1, P has degree 4d-3. Equivalently, with
W=yS^2=q^2/y,

    (1+z)P(z)=W+2b+2bz,
    (1-z)P(-z)=W+2b-2bz.                                 (7)

Multiplying (3) by y gives

    8yDH = 3W^2+12bW+16bcy
          =3(W+2b+2bz)(W+2b-2bz).                        (8)

Since y=(3b/(4c))(1-z^2), cancellation of 1-z^2 in (7)-(8) gives

    P(z) P(-z) = (2b/c) D(y(z)) H(y(z)).                  (9)

No root configuration, squarefreeness or genericity assumption enters.

## 3. Sheet coprimality and the branch point

**Lemma 1.** In C[z],

    gcd(P(z),P(-z)) is 1 or z.                            (10)

It is z exactly when P(0)=0. In that case P'(0)=2b!=0.

Proof. Subtraction gives

    P(z)-P(-z)=-(3b/(2c)) z S(y(z))^2.                   (11)

A common nonzero root would force S=0, whereas (6) then gives P=2b.
Thus only z=0 is possible. If P(0)=0, then
S(y(0))^2=-8c/3 !=0. Equation (11) already shows the common factor is
at most z. More precisely dy/dz=0 at z=0, so differentiating (6) there
uses only the explicit factor 1-z and gives

    P'(0)=-(3b/(4c))S(y(0))^2=2b.                        (12)

Hence the branch root of P is simple. QED.

Let y0=3b/(4c), the branch value.

**Corollary 2.** D and H never have a common root at y0. If D(y0)H(y0)=0,
then exactly one of D,H has a SIMPLE root at y0.

Proof. If P(0)!=0, (9) shows D(y0)H(y0)!=0. If P(0)=0, (12) says
P(z)P(-z)=P(z)^2 has order exactly two at z=0. Since y-y0 is a nonzero
constant times z^2, the right side of (9) has order two exactly when the
sum of the y-multiplicities of D and H at y0 is one. QED.

Thus every common D-H root lies on the unramified part z!=0 of the cover.

## 4. Spectral splitting when D and H are coprime

Set N=2d-1.

**Theorem 3.** Assume gcd(D,H)=1 in C[y]. Then there are U,V in C[z]
and nonzero constants delta,eta,kappa such that

    deg U=N,       deg V=N-1,
    D(y(z)) = delta U(z)U(-z),
    H(y(z)) = eta   V(z)V(-z),
    P(z)    = kappa U(z)V(z).                             (13)

The factors retain every multiplicity of D and H; squarefreeness is not
needed.

Proof. Let alpha be a degree-e root of D. If alpha!=y0, its two cover
preimages are unramified. The right side of (9) has multiplicity e at
each, and Lemma 1 says exactly one sheet polynomial vanishes at either
preimage. Choose the signed preimage at which P vanishes and put that
factor with multiplicity e into U; reflection supplies the other sheet
in U(-z). If alpha=y0, Corollary 2 and coprimality say D has a simple
root there; P has the simple root z=0, which is put into U. Repeating
with every D root gives deg U=deg D=N.

Do the same for H and call the selected product V; deg V=N-1. Every zero
of P lies over a zero of D or H by (9), and the selected multiplicities
exhaust

    N+(N-1)=4d-3=deg P.

Thus P=kappa UV. Reflection and (9) give the two norm identities up to
nonzero constants. QED.

For squarefree D in this coprime sector, U has one simple selected root
over every D-location. The local CRT data are therefore replaced by one
global degree-N factor-selection problem for P.

## 5. Exact fallback when D and H are not coprime

**Corollary 4.** Every common root alpha of D and H satisfies alpha!=y0.
At exactly one of the two cover points over alpha, P has a multiple root
of multiplicity ord_alpha(D)+ord_alpha(H)>=2.

Proof. The branch exclusion is Corollary 2. Away from the branch the cover
is unramified and P,P(-z) are coprime by Lemma 1. If D,H have
multiplicities e,f, the norm (9) has multiplicity e+f at each preimage;
therefore exactly one sheet has multiplicity e+f. QED.

Consequently Route B has a sharp exhaustive dichotomy:

1. gcd(D,H)=1: prohibit the degree-N spectral factor U in (13);
2. gcd(D,H)!=1: prohibit the explicit NONBRANCH multiple-root locus of P.

No common-root case remains hidden at the cover branch.

## First gap

Use the differential definition of H to constrain U. The norm identity
alone permits factor selections. Differentiating D=delta U(z)U(-z) at a
selected root expresses D'(alpha) by U'(zeta)U(-zeta), while
P=kappa UV supplies the complementary value. This gives a
Bethe/Stieltjes-type root equation. A global sum, discriminant or
resultant of those equations still has to be proved nonzero. In the
second branch, one must instead show the special polynomial P cannot have
the required nonbranch multiple roots. General m!=0 is outside this cover.

## Controls

The checker derives (2) from the original square, proves (9), computes
the resultant of P and P-P(-z) with respect to S^2, checks (12), and
checks (4) modulo the leading equation. Latest replay: 11 PASS, 0 FAIL.
The triangular automorphism, Jacobian-zero composition and Abhyankar
brackets are executed and remain outside the hypotheses. The completion,
finite-row, near-Keller and extreme-row controls have no asserted map to
this normalized ODE and remain scope-only. No rational Groebner basis,
independent review, repository-wide gate or status promotion is claimed.
