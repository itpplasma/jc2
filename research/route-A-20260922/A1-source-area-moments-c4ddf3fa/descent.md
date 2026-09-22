# A1 continuation: exact finite residue descent for a rational mate

22 September 2026. **AUTHOR-PROOF; independent review required.**
Author: GPT-6 Astra Pro. **NOVELTY-UNRESOLVED.**
Frozen mathematical dependency: sibling `proof.md`, committed in
`51df239398ecf357d2e7220cacaac56e4c00b9c7` on top of live main
`9b5eb29b08ef2eecbf51b024f8115d09451912c4`.
No independent review or universal A1 closure is claimed.

## 1. The finite theorem and the carrier

Let `S=C[x,y]`, `L=C(x,y)`, and let `P in S` be a submersion. Assume P is
primitive in the explicit sense that C(P) is algebraically closed in L.
Equivalently here, its geometric generic fibre is integral. Suppose an
ACTUAL rational function `R in L` satisfies

    D(R)=kappa in C*,     D=Jac(P,-).

For each n>=0 use the ORIGINAL source polynomial one-form from `proof.md`:

    alpha_n=(integral_0^y P(x,v)^n dv) dx,
    d alpha_n=-P^n dx wedge dy.

Let M be the largest pole order of R along any affine prime divisor of S;
set M=0 if R has no affine pole. Let Cbar be the smooth projective model of
the geometric generic source curve P=T, over k=algebraic closure of C(T).
All residues below are taken at EVERY point of Cbar, not a selected face,
a partial compactification, a numerical cycle list, or a chart-only curve.

**Theorem FD (finite descent).** The following are equivalent:

1. P has a polynomial mate Q with Jac(P,Q)=kappa.
2. For every `0<=n<M`, alpha_n has zero residue at every point of Cbar.
3. For every `0<=n<M`, alpha_n restricts to an exact rational differential
   on Cbar.

When these hold, there is an explicit `psi in C(T)` such that

    Q=R-psi(P) in S.                                      (FD)

The theorem does not bound M independently of the given rational mate.
It does not confuse zero residues with exactness on a general positive-genus
curve: that implication is proved here using the rational mate and the
original rational surface. The assertion is vacuous but correct at M=0,
when R is already polynomial by the affine height-one criterion.

**Sharper statement (first obstruction).** For every finite value c and
EVERY irreducible component E of P=c, write the constant principal part
of R in the local parameter p=P-c as

    R = sum_(j>=1) a_(E,j) p^(-j) + regular at E.          (1)

The existence and constancy of these coefficients are proved below; absent
coefficients are zero. Only finitely many coefficients are nonzero. Let j0
be the smallest positive j for which, for some c, the vector a_(E,j) is NOT
constant across all components of that fibre. If no such j exists, R can be
corrected by a function of P to a polynomial mate. Otherwise

    alpha_n is rationally exact for every n<j0-1,
    alpha_(j0-1) has a nonzero residue somewhere on Cbar.  (2)

Thus the first area-moment obstruction is exactly the first non-diagonal
principal-part coefficient. In particular `j0<=M`. Common poles can be
removed first by subtracting functions of P; the non-diagonal data do not
depend on the choice of normalized rational mate.

This is an all-degree rational-to-polynomial mate theorem, not a theorem
that P is a polynomial coordinate. In the actual A1 problem the original
polynomial mate already exists. Applying FD with that mate gives M=0 and
DOES NOT produce literal u-integrality or exclude a missing prime.

## 2. Every affine pole is vertical

Suppose R has a pole of order j>0 along an irreducible f in S. In the DVR
S_(f), write R=f^(-j) a with a a unit. Since D is a polynomial derivation,
D(a) is regular there. If D(f) were a unit, the term
`-j*a*D(f)*f^(-j-1)` in D(R) could not cancel the term `f^(-j)D(a)`.
This contradicts D(R)=kappa. Hence f divides D(f).

Thus D is tangent to the curve f=0. The identity D(P)=0 shows that P is
constant on that curve: on its function field the induced derivation is
nonzero, because the Hamiltonian vector field of the submersion P vanishes
nowhere. A nonzero derivation of a one-variable function field over C has
constant field C in characteristic zero. Therefore f divides P-c for some
c in C. This proves that all affine poles occur on finitely many fibres.

Every fibre P=c is reduced and smooth, since P is a submersion. Its distinct
irreducible components are disjoint: an intersection would be a singular
point of the fibre. In the DVR at any component E, p=P-c is a uniformizer
and D(p)=0. For the highest pole term, p^j R is regular, and

    D(p^j R)=kappa*p^j.

Reduction modulo p shows that its residue is a constant a_(E,j) in C.
Subtract a_(E,j)*p^(-j), which does not change D(R), and repeat. This yields
(1) with constants at every order. At a component where R is regular all
these constants are zero. Inclusion of such components is essential.

The constant-field fact just used has an elementary proof. If a
nonconstant function h on an integral curve is killed by a derivation,
its function field is finite algebraic over C(h). In characteristic zero
a derivation zero on C(h) has the unique zero extension to this finite
field. A nonzero curve derivation therefore kills only C.

## 3. Closed rational one-forms on the original plane

We need the following elementary form of rational integration.

**Lemma LR.** Every closed rational one-form beta on C(x,y) can be written

    beta=dH + sum_f lambda_f df/f,                       (3)

where H is rational, the f are finitely many irreducible polynomials,
`lambda_f in C`, and only actual pole divisors of beta need appear. The
coefficient lambda_f is the constant logarithmic residue of beta along f.

Here is a proof, to avoid importing a rational-integration theorem with
unread hypotheses. Write beta=A dx+B dy and first work over the algebraic
closure of C(y). Take partial fractions of A in x. At a finite algebraic
root r(y), let a_1(y) be the coefficient of (x-r)^(-1). The equation
A_y=B_x forces a_1'(y)=0: differentiation of every other principal-part
term contributes only poles of order at least two, and B_x has no simple
pole term. The constant field of any finite algebraic extension of C(y)
is C for this derivation, by the argument at the end of Section 2.
Consequently every a_1 belongs to C. Galois conjugate roots have the same
residue. For each irreducible polynomial f in C[x,y] containing such roots,
subtract the corresponding constant multiple of df/f.

The remaining x-coefficient has no simple-pole residues. Polynomial parts
and higher-order partial fractions have a rational x-primitive. Its
Galois-invariant average yields H in C(y)(x), so subtraction of dH leaves
a form B0(y)dy: closedness forces its x derivative to vanish. Ordinary
one-variable partial fractions integrate B0 rationally plus constants times
dlog(y-c). This proves (3). Any apparent extra log divisor introduced in
the construction has coefficient zero if beta had no pole there, because
dH has zero logarithmic residue. This also proves the final support claim.
All operations occur in the SAME source function field.

Apply LR to the closed rational form

    beta_n=alpha_n + P^(n+1) dR/(kappa*(n+1)).            (4)

Its closedness is the calculation in AM. Its affine poles occur only on the
vertical components from Section 2. Include all components of each such
fibre, assigning coefficient zero to a component on which beta_n is regular.
If f_E is an irreducible equation of E, then

    beta_n=dH_n + sum_(c,E) lambda_(n,E) df_E/f_E.        (5)

Taking the coefficient of dp/p using (1) gives exactly

    lambda_(n,E) = -1/kappa * sum_(j=1)^(n+1)
                     binom(n,j-1) c^(n+1-j) a_(E,j).   (6)

Coefficients beyond the actual pole order are zero. Indeed the j-th term
of dR is -j*a_(E,j)*p^(-j-1)dp; multiplication by
`(c+p)^(n+1)/(kappa*(n+1))` uses its p^j coefficient. The identity
`j*binom(n+1,j)/(n+1)=binom(n,j-1)` proves (6), including the sign.
The regular part of R and the polynomial alpha_n contribute no residue.

On the generic fibre, (4) differs from alpha_n by an exact rational form,
since P=T is constant. Thus (5) identifies the ENTIRE nonexact part of
alpha_n with the displayed logarithmic combination. This is more than
computing a few local residues of an arbitrary curve differential.

## 4. The kernel of all generic-curve residues

Let I be the finite index set of components of the complete pole fibres
from Section 2, including components without poles. Each f_E restricts to
a nonzero rational function on Cbar. Form the integer matrix

    V_(b,E)=ord_b(f_E|Cbar),                             (7)

using all points in the union of their complete divisors. This is a finite
matrix. It includes every infinity point and all zeros and poles; a selected
submatrix is not sufficient for the argument.

**Lemma VK.** The kernel of V over C consists exactly of the vectors that
are constant across all components of each fibre P=c, independently for
each c.

For one direction, reducedness gives, up to a nonzero constant,

    product_(E in components(P=c)) f_E=P-c.

On Cbar its value is T-c, so its divisor is zero. Every fibre-wise constant
vector is in the kernel.

For the reverse direction, an integer matrix has a rational basis for its
kernel, so it suffices to examine integer vectors b in its kernel. The
rational function g=product_E f_E^(b_E) has zero divisor on the smooth
complete integral curve Cbar. Hence it is a nonzero constant in k. But g
belongs to the original L, and k is algebraic over C(P). Primitivity of P
therefore implies g belongs to C(P)^*. Factor this rational function as
`a*product_c(P-c)^(b_c)`, with finitely many integer exponents. Unique
factorization in C[x,y], and the reducedness of every fibre, show that
b_E=b_c on every component of P=c. Values c not originally in the index
set cannot appear, as their nonempty fibres would give additional source
prime factors. This proves VK over Q and then over C.

By (5), the complete residue vector of alpha_n is exactly V*lambda_n.
Consequently

    all residues of alpha_n vanish
      iff lambda_(n,E) is constant on each complete fibre. (8)

In that event its logarithmic part is a sum of constants times dlog(P-c),
which restricts to ZERO on P=T. Hence alpha_n is rationally exact there.
This is the promised justified zero-residues-to-exactness implication. It
uses the rational source, the rational mate, complete divisors, and
primitivity; it is false as a claim about arbitrary curve differentials.

## 5. Triangular decoding and literal polynomial descent

Assume condition 2 of FD. For n=0, (6) and (8) imply that a_(E,1) is
constant across each fibre. For n=1 they imply the same of a_(E,2), since
the earlier coefficient is already constant there. Continuing through
n=M-1 gives fibre-wise constants a_(c,j) for every j<=M. The matrix of this
induction for a fixed c has entries

    B_(n,j)=binom(n,j) c^(n-j),  0<=j<=n<M,

and is unit lower triangular. Define the ACTUAL rational base function

    psi(T)=sum_c sum_(j=1)^M a_(c,j)/(T-c)^j.            (9)

By Section 2 and (1), R-psi(P) has no pole along any affine prime of S.
Normality, or elementary coprime numerator/denominator factorization in the
UFD S, gives R-psi(P) in S. Since D kills every function of P, its Jacobian
with P is still kappa. This proves 2 implies 1, with the displayed decoder.
Condition 3 implies 2 because rational exact differentials have zero
residues. Condition 1 implies 3 by AM, regardless of the rational mate R
used to define M. This proves FD, including M=0.

For the sharper first-obstruction assertion, let j0 be as in Section 1.
For n<j0-1, every coefficient occurring in (6) is fibre-wise constant;
(8) and (5) give rational exactness. At n=j0-1, the coefficients with j<j0
still contribute only fibre-wise constants, whereas the coefficient of
`a_(E,j0)` is exactly -1/kappa. For at least one fibre the vector lambda
is therefore not constant. VK implies a nonzero residue vector. This
proves (2), not just an unspecified finite upper bound.

Finally any two rational mates with the same kappa differ by C(P): their
difference is killed by the nonzero one-dimensional relative derivation D,
so is algebraic over C(P), then belongs to C(P) by primitivity. Indeed,
a transcendental killed h would make L finite over C(P,h), forcing D=0
by unique extension in characteristic zero. Subtracting
such a function changes each principal-part coefficient only by a common
constant on a fibre. Thus the non-diagonal data and j0 are intrinsic to P
and the normalized bracket, not an artifact of a deliberately enlarged
rational denominator.

A useful immediate special case is that a rational mate of a submersion
with EVERY affine fibre irreducible always descends to a polynomial mate:
there is only one coefficient per fibre at each order in (1). This is a
mate statement, not an invertibility conclusion.

## 6. A complete area-moment characterization of polynomial mates

Under the same submersion and primitivity assumptions, a polynomial mate
exists if and only if alpha_n is rationally exact on Cbar for EVERY n>=0.
The forward implication is AM. For the reverse implication no rational
mate need be supplied initially:

Exactness of alpha_0 gives a primitive G on Cbar. It is defined over a
finite extension of C(T), and averaging its field conjugates descends a
primitive G0 to L. Primitivity makes the geometric generic field a genuine
scalar extension of L; alternatively use the normalized trace, which
commutes with the relative derivation in characteristic zero. In
Omega^1_(L/C), relative exactness says

    alpha_0-dG0=R dP,  for some R in L.

Differentiate and use d alpha_0=-dx wedge dy. This gives
`dP wedge dR=dx wedge dy`, that is Jac(P,R)=1. The obtained rational mate
has some finite affine pole order M. The assumed moment exactness includes
the finite prefix required by FD, so R descends to a polynomial mate.

This is a characterization, not a proof that the moments are exact for
arbitrary P and not a replacement of the Jacobian conjecture by a finite
search. Checking alpha_0 alone is insufficient, as SC with k>=2 proves.

## 7. Sharpness, exact replays, and the remaining A1 bridge

The family SC from `proof.md` satisfies the present hypotheses: its generic
source field is C(T)(z), P is a submersion, and the rational mate has pole
order k. At the fibre P=0 its components include s=0, where the mate is
regular, and s^k t=rho for each root of h. At the latter components the only
principal coefficient is a_(E,k)=I(rho). The proof that some I(rho) is
nonzero makes this vector nonconstant across the COMPLETE fibre. Thus
j0=k and FD's first obstruction is precisely alpha_(k-1), agreeing with
the direct source pullback oracle rather than with a restatement of FD.
This proves sharpness for arbitrarily large pole order.

The unchanged sibling `check_exact.py` passed 247 exact checks. Among them,
for M=1,...,6 it extracts dp/p directly from the finite Laurent expression
in (4) and compares with (6); it also verifies the decoder determinant and
the actual source-fibre examples. The companion `check_descent.py` adds
**71** exact checks: its generic divisor matrix is recovered from actual
source functions, its residues are computed from the pulled-back source
primitive including infinity, and a several-fibre artificial-pole example
is corrected back to its literal polynomial mate. Its executed SHA-256 is
`d5b9aaaa29c5dad3653f693d13d135955890a5f1b92f9135d10b3e3c66d7aae8`.
Those finite computations do not prove LR, VK, or the all-degree theorem.
Their paper proofs above are AUTHOR-PROOF and require fresh independent
reconstruction. No Lean proof is asserted.

Two additional scope controls explain indispensable hypotheses. First,
`P=s(st-1), R=t/(st-1)` has Jac(P,R)=1. Its complete zero fibre includes
s=0, where R is regular, and st=1, where its P^(-1) coefficient is one.
The coefficient vector is (0,1), not constant. With z=st its actual generic
area form is `-z/(z-1) dz`, with residue -1 at z=1. Keeping only the pole
component would incorrectly make the principal coefficient look diagonal.

Second, `P=s^2 t, R=1/s` has Jac(P,R)=1 and a primitive generic field,
but P is NOT a submersion and P=0 has a multiple component. On P=T every
area form is

    alpha_n=T^(n+1)/((n+1)*s^2) ds,

which is exact. There is nevertheless no polynomial mate because both
partial derivatives of P vanish on s=0. Here p=P is not a uniformizer
along that component. This directly refutes FD with its submersion guard
removed, rather than silently extending its scope to singular source fibres.

A genuine application that shortens A1 must still supply, on the original
source and complete generic fibre, a nonzero area residue (or a failure of
rational exactness) forced by the missing-prime/common-face geometry. The
actual polynomial Q has no affine pole, so FD alone cannot manufacture
such a contradiction. The new results rigorously settle the rational-mate
repair step of this mechanism and its exact detection depth; they do not
settle universal u-integrality in C[A,B], lawful target degree descent,
the oversized-root residual in its full coupled hypotheses, or JC2.

No authoritative PLAN/graph status or previous review is changed. Historical
novelty is unresolved. The limited literature comparison in `proof.md` is
background only; LR and VK were derived here on the stated carriers rather
than imported under unchecked hypotheses. The decisive use of curve
function fields and complete divisors does not extend to the repository's
three-dimensional surface-fibre control.
